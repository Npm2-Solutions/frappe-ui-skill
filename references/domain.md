# The shared domain and the companies: the recipes (decision 0053)

Paths, pieces, live pages and decisions are NPM2's boilerplate's ([npm2-frappe-boilerplate](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate)).

**Contents**
- [1. A document with lines, VAT and totals](#1-a-document-with-lines-vat-and-totals)
- [2. A record of a company](#2-a-record-of-a-company)
- [3. A Link to a party: its role and its kind](#3-a-link-to-a-party-its-role-and-its-kind)
- [4. Words](#4-words)

Items, price books, tax rates, payment terms, units and the trade profile of a party live in npm2_core's module `trade`; a product
offers it (`Module("trade", shared=True)`) and never makes a DocType of its own for them. In Italian, for people: `docs/DOMINIO.md`.

## 1. A document with lines, VAT and totals

1. Its lines' child DocType has `qty`, `rate`, `discount_percent`, `tax_rate` (Link `Tax Rate`), `tax_percent`, `tax_nature` (read
   only) and `amount` (read only, Currency with `options: "currency"`); `line_id` and `kind` as decision 0024 asks.
2. The document has `currency`, `split_payment` (when it may), the totals it shows among `net_total`, `tax_total`, `total`,
   `rounding`, `grand_total`, `due`, and a table `taxes` of `Trade Tax Line` (the core's).
3. Its controller: `npm2_core.trade.totals.apply(self, lines="items", date_field="…")` in `validate`. Nothing else counts money.
4. Its API answers the figures as text with the currency's decimals (`npm2_core.trade.money.precision`), never floats; the page
   shows them with `formatCurrency`, and **never sums** (no `computeTotals`, no `totals: 'vat'` on a real document's lines: they
   are for the showcase in memory; a real document declares `totals: false` and shows the server's figures).
5. The lines on the page ([kit-lists.md › A document's lines](kit-lists.md#a-documents-lines)): `DataTable :lines` with `useLines(declaration, { draft })` over a `useDraft` whose door posts the lines to
   the module's API (the whole wiring below; the product's real one: `frontend/src/pages/quotes/QuoteRecord.vue`); the amount column is `readonly` with «Calculated by the server when the lines are
   saved.»; the add bar's catalogue is the items, their price comes on Save from the price book.
6. Test: the server's figures for a case with two rates, a discount, split payment (`boilerplate/tests/test_quotes.py`).

### The lines' wiring, whole

One record page, two surfaces (founding rule 12): the conditions written at once (`useRecordEdit`), the lines under
their own heading kept with «Save lines» (`useDraft` + `EditBar`). In `pages/<resource>/<resource>.ts`:

```ts
export const quoteLines = (currency: () => string | null) => defineLines({
  key: 'quotes.lines', table: 'items', label: __('Lines'), main: 'description', idField: 'line_id',
  totals: false,                                      // the totals are the server's, in their own part
  fields: [
    { key: 'description', label: __('Description'), type: 'text', priority: 1, required: true, pin: 'left' },
    { key: 'item', label: __('Item', null, 'Catalogue'), type: 'link', doctype: 'Catalog Item', priority: 2 },
    { key: 'qty', label: __('Qty'), type: 'float', priority: 1, required: true },
    { key: 'rate', label: __('Price'), type: 'currency', priority: 1, currency },
    { key: 'amount', label: __('Amount'), type: 'currency', priority: 1, pin: 'right', currency,
      readonly: () => __('Calculated by the server when the lines are saved.') },
  ],
  roles: { amount: 'amount', qty: 'qty', price: 'rate', code: 'item' },
  newLine: () => ({ item: null, description: '', qty: 1, rate: null }),
})

/** «Add from the price list…»: words, code and unit; the price comes on Save. */
export const catalogueOf = (items: { name: string; item_name: string; uom: string | null }[]): LinesCatalogItem[] =>
  items.map((i) => ({ code: i.name, label: i.item_name, hint: [i.name, i.uom].filter(Boolean).join(' · '),
    values: { item: i.name, description: i.item_name, uom: i.uom, qty: 1 } }))

/** Why the lines no longer change, or null while they may: one sentence, shown above the table. */
export const linesLocked = (q: Row | null) =>
  !q || q.status === 'Draft' ? null
    : q.status === 'Sent' ? __('Sent: the customer has these lines. Put it back to draft to change them.')
    : __('The customer answered: these lines no longer change.')
```

In the record page (`<script setup>`, beside `useRecord`; the conditions' door is `RecordPage`'s own, or
`useRecordDoor(view)` when the page writes a field itself):

```ts
const totals = ref<Totals | null>(null)                 // the server's figures, as text with the currency's decimals
const draft = useDraft<{ items: Row[] }>({
  name: () => props.name, what: __('the lines of the quote'),
  initial: () => ({ items: JSON.parse(JSON.stringify(doc.value?.items ?? [])) }),  // a copy, never the record's rows
  tables: { items: { key: 'line_id' } },               // a child table, matched by line id
  guard: true,                                          // «Leave without saving?»
  door: {                                               // the module's method: @require_capability, replaces the lines, returns the totals
    async save({ values }) {
      try { totals.value = await post<Totals>('api.quotes.save_lines', { name: props.name, lines: values.items }) }
      catch (e) { return { ok: false, error: errorMessage(e) } }
      await view.reload(true)
      return { ok: true, name: props.name }
    },
  },
})
const catalogue = useList({ doctype: 'Catalog Item', fields: ['name', 'item_name', 'uom'], filters: { disabled: 0 }, limit: 500 })
const declaration = quoteLines(() => doc.value?.currency ?? null)
const lines = useLines(declaration, {
  draft,                                                // its table, its errors on the cells, its conflicts above them
  readOnly: () => linesLocked(doc.value),               // a reason string: the table turns to text and says it
  catalog: () => catalogueOf(catalogue.data ?? []),
})
// what the server holds comes in while the person has changed nothing; the totals follow each save
watch(() => doc.value?.modified, async () => {
  if (doc.value && !draft.dirty.value) draft.reset()
  totals.value = await get<Totals>('api.quotes.totals', { name: props.name })
}, { immediate: true })
```

```vue
<template #part-lines>
  <!-- the conflicts above the lines, the lines, «Add line» under them (gone while readOnly): the table draws all three -->
  <DataTable :lines="lines" :label="__('Lines')" />
  <TotalsSummary v-if="totals" :rows="totalRows" :currency="currency" />  <!-- the server's figures, never summed here -->
  <EditBar v-if="draft.dirty.value || draft.state.value.status !== 'idle'" :draft="draft"
           :outcomes="[{ key: 'save', label: __('Save lines'), primary: true }]" />
</template>
```

The server method is the lines' one door: it checks the capability and the item's permission, replaces the child
rows, lets `npm2_core.trade.totals.apply` count, and answers the figures (`totalRows` turns them into `TotalsSummary`
rows: taxable, VAT by rate, total). Live: `frontend/src/pages/quotes/QuoteRecord.vue` on the real DocType; the same
wiring in memory, with `totals: 'vat'` (allowed there) and lines read-only by state, at `/examples/types/object-page`
(`pages/examples/types/JobPage.vue`).

## 2. A record of a company

1. A Link `company` to `Party` on the DocType (empty: the group's), with
   `"link_filters": "[[\"Party Role Link\", \"role\", \"=\", \"own_company\"], [\"Party\", \"kind\", \"=\", \"Organization\"]]"` (§3).
2. Declare it once in `hooks.py`: `npm2_companies = [{"doctype": "<DocType>", "field": "company"}]`.
3. Nothing else: npm2_core narrows its rows on every door (`registry/companies.py`), fills a new record with the current company and
   refuses one the person does not work for. A print says its company in `print.company`; a number with the «Company» piece gets the
   company's counter.
4. Test: a member allowed one company sees its rows and the group's, not the other's (`test_quotes.py`,
   `test_a_member_sees_only_the_quotes_of_their_companies`).

## 3. A Link to a party: its role and its kind

A customer field that offers suppliers and people is the bug people notice first ([decision
0111](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0111-chi-e-cliente-e-chi-e-fornitore.md)). So every Link to `Party` says, **on its DocField**,
the role and the kind it wants, in Frappe's own `link_filters` (a JSON string):

| The field | `link_filters` |
|---|---|
| A customer, a supplier, a subcontractor | `[["Party Role Link", "role", "=", "customer"], ["Party", "kind", "=", "Organization"]]` |
| A company of the group | `[["Party Role Link", "role", "=", "own_company"], ["Party", "kind", "=", "Organization"]]` |
| A person (who did, signed, attended) | `[["Party", "kind", "=", "Person"]]` |
| Any company | `[["Party", "kind", "=", "Organization"]]` |
| Truly anyone (who issued a certificate) | none |

1. A role is a code declared in `npm2_registry["party_roles"]` (`{"code", "label", "plural", "description"}`); the product
   declares its own (`subcontractor`) and never a Select or a check box «Is customer» on its DocTypes.
2. Nothing else to write. The kit reads the field's filters from the meta (the record's panel, a declared form, a column);
   the core's search puts those with the role first and, under «Not yet customers», those who match without it; saving gives
   the role to whoever was chosen (never `own_company`, given in the registry only) and refuses the wrong kind; «Create
   “Rossi Srl”» from the field makes a company that is a customer.
3. A page's own `filters` on the field narrow it further (`{ disabled: 0 }`), never instead of the role.
4. A list «of customers» filters on the line of roles: `queues: [{ filters: ['role_line:is:customer'], … }]` — never on
   `roles.role`, a table.

## 4. Words

The core's DocTypes and options carry their Italian in the core; a page says `Catalogue` / `Catalogue item` (the product's «Items» is
another word), the payment modes with `modeLabel` (`pages/trade/modes.ts`), never a bare MP code.

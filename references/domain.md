# The shared domain and the companies: the recipes (decision 0053)

Items, price books, tax rates, payment terms, units and the trade profile of a party live in npm2_core's module `trade`; a product
offers it (`Module("trade", shared=True)`) and never makes a DocType of its own for them. In Italian, for people: `docs/DOMINIO.md`. Paths, the kit's pieces and the example are NPM2's boilerplate's ([npm2-frappe-boilerplate](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate)).

## 1. A document with lines, VAT and totals

1. Its lines' child DocType has `qty`, `rate`, `discount_percent`, `tax_rate` (Link `Tax Rate`), `tax_percent`, `tax_nature` (read
   only) and `amount` (read only, Currency with `options: "currency"`); `line_id` and `kind` as decision 0024 asks.
2. The document has `currency`, `split_payment` (when it may), the totals it shows among `net_total`, `tax_total`, `total`,
   `rounding`, `grand_total`, `due`, and a table `taxes` of `Trade Tax Line` (the core's).
3. Its controller: `npm2_core.trade.totals.apply(self, lines="items", date_field="…")` in `validate`. Nothing else counts money.
4. Its API answers the figures as text with the currency's decimals (`npm2_core.trade.money.precision`), never floats; the page
   shows them with `formatCurrency`, and **never sums** (no `computeTotals`, no `LinesTotals` on a real document: they are for
   the showcase in memory).
5. The lines on the page: `DataTable :lines` with `useLines` + `useLinesSource` over a `useDraft` whose door posts the lines to the
   API (the example: `frontend/src/pages/quotes/QuoteRecord.vue`); the amount column is `readonly` with «Calculated by the server
   when the lines are saved.»; the add bar's catalogue is the items (`itemsCatalogue`), their price comes on Save from the price book.
6. Test: the server's figures for a case with two rates, a discount, split payment (`boilerplate/tests/test_quotes.py`).

## 2. A record of a company

1. A Link `company` to `Party` on the DocType (empty: the group's).
2. Declare it once in `hooks.py`: `npm2_companies = [{"doctype": "<DocType>", "field": "company"}]`.
3. Nothing else: npm2_core narrows its rows on every door (`registry/companies.py`), fills a new record with the current company and
   refuses one the person does not work for. A print says its company in `print.company`; a number with the «Company» piece gets the
   company's counter.
4. Test: a member allowed one company sees its rows and the group's, not the other's (`test_quotes.py`,
   `test_a_member_sees_only_the_quotes_of_their_companies`).

## 3. Words

The core's DocTypes and options carry their Italian in the core; a page says `Catalogue` / `Catalogue item` (the product's «Items» is
another word), the payment modes with `modeLabel` (`pages/trade/modes.ts`), never a bare MP code.

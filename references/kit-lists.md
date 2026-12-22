# Lists: one declaration, the page, the table, columns and cells

Paths, pieces, live pages and decisions are NPM2's boilerplate's ([npm2-frappe-boilerplate](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate)).

**Contents**
- [Before any list: seven questions](#before-any-list-seven-questions)
- [Which one](#which-one)
- [The declaration: defineList](#the-declaration-definelist)
- [Queues, the archive, saved filters](#queues-the-archive-saved-filters)
- [The pieces: parts](#the-pieces-parts)
- [The list page](#the-list-page)
- [The address and the filters](#the-address-and-the-filters)
- [The table: rows inside a page](#the-table-rows-inside-a-page)
- [Rows: title, leading, tone, acts](#rows-title-leading-tone-acts)
- [The column declaration (Column)](#the-column-declaration-column)
- [Rows under rows: sub-rows](#rows-under-rows-sub-rows)
- [Widths and pins of a table's columns](#widths-and-pins-of-a-tables-columns)
- [One value: drawing a cell](#one-value-drawing-a-cell)
- [The text of a value](#the-text-of-a-value)
- [Rich cells' data: one call per column](#rich-cells-data-one-call-per-column)
- [Changing a value where it stands](#changing-a-value-where-it-stands)
- [A document's lines](#a-documents-lines)
- [Constants](#constants)
- [Gotchas](#gotchas)

A list's whole story, read from the code (`kit/lists`, the one table; `kit/collection`, the list page; `kit/cells`;
`kit/rows`; `kit/grid/lines`): where docs/LISTA-E-MODI.md or docs/CELLE.md differ, the code is right. Which page and
whether a list has queues: [page-types.md](page-types.md). The modes (board, calendar, Sheet…), trees and dragging:
[kit-modes.md](kit-modes.md). `RecordPane`, `peek`: [kit-record.md](kit-record.md). Founding rules 1, 15, 22, 30.
Live (under `/boilerplate`): `/kit/list`, `/kit/list-cases`, `/kit/one-list`, `/kit/datatable` (`?case=row|dialog|acts|page`,
`&state=loading|empty|filtered|error|readonly|many|conflict|saving`), `/kit/cells`, `/kit/data`, `/kit/lines`.

## Before any list: seven questions

Decision 0112. Before you write or change a list, answer these and write the answers in a comment above `defineList`;
the review compares the comment with the declaration ([review-checks.md](review-checks.md) C6–C8).

1. **Where does it live?** A section's page (a whole-page list), inside a record or a page (a list in the page), a
   Settings list.
2. **Has each row a page of its own?** Yes: the click opens it (`open`). No: the click opens the row's window (the
   kit's, from the columns and `edit.fields`; `window` for one of the page's).
3. **What do people do here?** They look and open: `use: 'browse'`. They change one thing at once: `use: 'gesture'`,
   and which column (`edit: true` on that one). Their work is typing rows: `use: 'fill'`, with the work that asks for
   it (a comment) and its columns, at most 6.
4. **What shape do the things have?** Dates, states that flow, resources in time, parent and children, messages: the
   view that says it (`modes`). Otherwise the List alone — the default; the Feed only for records read as messages.
5. **Do people act on many rows together?** Only then the selection, with the act (`on: 'selection'` or `'both'`) or
   `bulkEdit`. The export takes the filtered list: no boxes for it.
6. **Which columns?** At most 7 beside the title; the rest lives in the page or the window.
7. **Does someone change many records at once?** Only then the Sheet view (`{ kind: 'sheet' }`), never the first.

| `use` | When | A click on the row | Written in the row | At rest |
|---|---|---|---|---|
| `browse` | they look and open: nearly every list | its page; without one, **its window** (the fields to read or change) | nothing | text to read |
| `gesture` | one thing changes often and at once: the status, who is assigned, done or not, the star | as `browse` | **one column**, with its control (`edit: true`) | that control on every row |
| `fill` (the exception, inside a page) | the work **is** writing rows: a document's lines, a stock count, measured results | on a cell: types it; the ⤢ at the row's end opens its window | **at most 6 shown columns** (`edit.fields`; the rest `dialogOnly`) | gray boxes on every row, a pencil on their headers; Tab goes on, Enter goes down |

`use` replaces `edit.mode` (still read for a list not moved yet: `'row'` is `fill`, `'dialog'` is `browse`). A list
without `use`, a `gesture` with no column or with two, a `browse` with a gesture column, a `fill` on a whole page or with
more than 6 shown columns typed: `useProblems(decl)` says it in the console in development. A table whose every row is
whole on screen and changes only by its gesture or its act (a toggle per area, a sum per model) may say
`parts: { peek: false }` with that reason in a comment: the one exception to «a click always opens something».

## Which one

Every list is written one way: `defineList` (decision 0073, founding rule 22). Only where the rows come from changes.

| Ask | Use |
|---|---|
| A list page of one kind of records | `useCollection(defineList({ key, doctype, … }))` + `<CollectionPage :list frame>`, in a `.ts` factory ([the list page](#the-list-page)) |
| Rows inside a page (a record's tab, a panel, a dialog): read, changed in place, with a band, modes or a popup | [`defineList`](#definelist)`({ key, rows: 'page', … })` + `<DataTable v-bind="list" :rows :loading :error>` |
| A short list to scan, no headers (a dashboard's last five) | the same, with `modes: [{ kind: 'feed' }]` |
| A document's lines (quote, invoice, timesheet) | `defineLines` + `useLines` + `DataTable :lines` ([below](#a-documents-lines)) |
| A row that opens into rows under it | `subRows` ([below](#rows-under-rows-sub-rows)); a draggable hierarchy: the `tree` mode or [`TreeView`](kit-modes.md#treeview) |
| People and their reports | [`OrgChart`](kit-modes.md#orgchart) |
| Some items and their order | [`PickList`](kit-forms.md#picklist) (no order: `ChoiceField multiple`) |
| Nested and/or conditions | [`FilterBuilder`](kit-forms.md#filterbuilder) |

**Old names and retired pieces** (this is their one list). `defineCollection` and `defineTable` are `defineList`'s old
names, and `oldNames(decl)` gives each old word of a declaration its new one (`views` → `queues`, `tableKey` → `key`,
`rowRoute` → `open`…): `list-one-way.spec.ts` refuses them outside the kit. `ChoiceFace` is `ValueFace`'s old name (decision 0076 §8,
[kit-display.md](kit-display.md#valueface)), the same component. Retired, never recreate (guard specs fail on them):
`FeedList`, `SelectionBar`, `ListFooter`, `BulkAction`, `TableColumn`, `CellValue`, `DocListView`, `useDocList`,
`usePagedDocList`, `EditableTable`, `RowDialog`, `ColumnSettings`, `Pagination`, `TreeTable`, `expandable`, `FilterBar`;
and `DocForm`, gone from the kit (an import fails the type check; a declared form is `defineForm`). The Excel-like `DataGrid` is no piece of a page: it is the
list's Sheet mode, `{ kind: 'sheet' }` (decision 0068, [kit-modes.md](kit-modes.md#sheetmode)), a whole-page list's and,
where the table has `edit`, a `DataTable`'s inside a page (decision 0079, [kit-modes.md](kit-modes.md#the-sheet-inside-a-page)).

## The declaration: `defineList`

### `defineList`

One list, one declaration (decision 0073, founding rule 22): the same words whether the list is a whole page or a table
inside a page; only where the rows come from changes. A DocType's list (`doctype`) returns what `useCollection` reads,
declared in a `.ts` factory, never in a `.vue` (`one-way.spec.ts` calls every `*Collection()`); a page's (`rows: 'page'`,
or `'server'`) returns the props `<DataTable v-bind>` reads, with the rows, `loading` and `error` passed live. Neighbour:
`defineLines` for a document's lines.

```ts
import { defineList, useCollection } from '@/kit'

// a whole page, in a .ts factory
const list = useCollection(defineList({
  key: 'instruments', doctype: 'Boilerplate Instrument', title: __('Instruments'),
  columns: [{ field: 'title' }, { field: 'maker' }],
  archive: { filters: ['disabled:is:1'], label: __('Show the ones out of use') }, // no queues: no work to sort
  empty: { firstUse: __('No instruments yet'), none: __('No instruments match these filters') },
}))
// <CollectionPage :list="list" frame="menu" />

// inside a page — fill: the work here is writing the prices of the list
const prices = defineList<Price>({
  key: 'shop.prices', rows: 'page', use: 'fill',
  columns: [{ field: 'item' }, { field: 'price', kind: 'currency' }, { field: 'status' }],
  edit: { fields: ['price'], editable: (p) => (p.contract ? __('Set by the contract.') : true), door },
  empty: { firstUse: __('No prices yet') },
})
// <DataTable v-bind="prices" :rows="rows" :loading="loading" :error="error" />
```

Words for both: `key` (required, stable: the address, the person's choices, the console), `use` (what people do:
[the seven questions](#before-any-list-seven-questions)), `columns`, `open` (a route, or
`{ run(row) }` for the page's own act), `window`, `titleOf`, `subtitleOf`, `leading`, `tone`, `searchFields`,
`quickFilters`, `filterFields` (`true`: every field), `sort`, `acts`, `bulkEdit`, `empty` (`firstUse`, `firstUseText`,
`whoCreates`, `none`), `subRows`, `parts`, `modes` and `opens` (the views:
[kit-modes.md › Choosing a page's views](kit-modes.md#choosing-a-pages-views)). A DocType's adds the keys of the
table below. A page's adds `rowKey`,
`doctype` (the fields' kinds), `edit`, `readOnly`, `pageSize`, `searchLabel` (the search's word) and `noun` (the count's:
«12 work orders»; both take effect only with `searchFields` or `quickFilters`, which make the band), `address` (where the
band lives in the address; `false`: nowhere, a dialog's), `modes`/`opens` (unsaid, the List alone; the views a table
cannot draw are said there), `layout` (`stickyTop`, `stickyHeader`,
`maxHeight` — a box of its own only when wanted —, `fold`, `label`, `density: 'compact'` for a planner's dense rows),
`fields` (the fields' types for rows that are no DocType's: kinds and funnels from them), `change` (the door of a
gesture and a `patch` act), `lockedReason(row)`, `empty.icon`, and its groups: `groupRows: { by(row), label(value, rows), order?, noneLast?,
from? }` (the table builds, counts, opens and closes them), or `groupChoices: [{ key, label, grouping }]` when the person
picks the grouping in «Display › Group by» (kept in the address; «No groups» too). Never `TableGroup`s built by hand.

**A DocType's list** (`doctype`):

```ts
export const notesCollection = () => defineList({
  key: 'notes', doctype: 'Boilerplate Note', title: __('Notes'), columns: [{ field: 'title' }, { field: 'status' }],
  // no work queues: a note done is the archive, «Pinned» a quick filter (decision 0074)
  archive: { filters: ['status:is:Done'], label: __('Show the done ones') }, quickFilters: ['pinned'],
  modes: [{ kind: 'table' }, { kind: 'board', laneField: 'status', moves: 'free' }], record: notesRecord(),
  create: { can: 'notes.create', form: noteForm() }, canChange: 'notes.write', bulkEdit: ['status'],
  empty: { firstUse: __('No notes yet'), none: __('No notes match these filters') },
})
```

| Key | What it does (default) |
|---|---|
| `key`, `doctype`, `title` | required; `key` keeps the person's saved filters and choices: stable |
| `parent` | `{ label, route }`: a trail before the title, the phone's ‹ |
| `columns` | required: `Column[]` ([below](#the-column-declaration-column)) or `'auto'` (title, up to six In List View fields, `modified`) |
| `scope` | `() => string[] \| null`: **where the page stands** (`folder:is:<id>`); rows are read and created with it, but it is not the person's filter (not in Filter, the address, «Clear filters»); `null`: not known yet. A set-up list's part of its DocType: its section in Settings reads and creates within it too (decision 0089 §3) |
| `queues` | the work queues, tabs over the list: `{ key, label, filters, sort?, group?, empty, tone? }[]` (`filters` as in the address). **Not required** (most lists have none): [below](#queues-the-archive-saved-filters) |
| `archive` | `{ filters: [one condition], label }`: the rows hidden until the person turns on its switch ([below](#queues-the-archive-saved-filters)) |
| `modes`, `opens` | exactly the views offered, in this order, and the one that opens first (decision 0077 §1; unsaid: List and Feed): [kit-modes.md › Choosing a page's views](kit-modes.md#choosing-a-pages-views) |
| `open(row)` | where a row opens (the record's route) |
| `record` | `defineRecord`: the row's page, the cards' facts, the preview |
| `peek` | `true \| ModeKind[]`: the preview beside (default board, timeline, calendar, agenda, matrix; a list **replaces** them; `table`: the List's popup); off with `parts: { peek: false }` |
| `window` | the List's popup sections (with `peek: ['table']`); slot `#window-<key>` |
| `empty` | required: `{ firstUse, firstUseText?, whoCreates?, none }` |
| `titleField`, `titleOf`, `subtitleOf`, `leading`, `tone` | the title and the row's look |
| `subRows` | rows that open into sub-rows in the List |
| `searchFields` | title field and `name` |
| `fields` | more fields to fetch; `'link.field as alias'` joins |
| `quickFilters` | the page's quick filters (admins may change them) |
| `filterFields` | fields «Filter» offers (every readable one); never a quick filter's |
| `groupBy`, `sort` | «Group by» choices (Table, Grid); default order `field`/`-field` |
| `create` | `{ form, can? }`: the one «New …», the kit's (decision 0076 §13) — the window over the declared form with its `words`, its button and ⌘K entry (named by `form.words.title`), `?new` in the address, then the record's page or the list (`form.then`); defaults from a lane, a slot or the filters. Or `{ label, can?, start(defaults) }`: a window of the page's own (a quick create with a pick list, a detour) |
| `acts` | `Act[]` on selection and/or row ([acts](#rows-title-leading-tone-acts)) |
| `lockedReason(row)`, `canChange`, `readOnly` | why a record does not move; who may change by gesture; the list's own reason not to change |
| `bulkEdit` | «Edit…» fields on a selection, one undo step |
| `export`, `import` | `CapabilityCheck` (`export` may be `true`); Excel/CSV (memory: CSV); import → `/import/<DocType>` |
| `pageSize` | 50 (the person picks 25/50/100) |
| `source` | records not of a DocType: [`memorySource`](#memorysource) |
| `parts` | `'bare' \| ListParts`: the pieces taken away, one by one ([the pieces](#the-pieces-parts)); unsaid, every piece is there |

Guards `one-way.spec.ts`, `kit-rules.spec.ts`, `collection-scope.spec.ts`; `oneWayCollection` (dev) says a piece asked
for and taken away by `parts`. Live `/kit/list`, `/kit/doc/<DocType>`, `/kit/list-cases` («Pieces of the list»),
`pages/notes/collection.ts`. Gotchas: it only types (a wrong `field` draws nothing); `scope` is a function, never a
constant array nor a filter pushed into the address.

On a page's list: `sort` (`field`, `-field`) is the order the table opens in; `readOnly` (with or without `edit`) stops
every write, a cell's gesture included; the first use says `firstUseText` where the person may add a row (`edit.add`
with `insert`, the tools shown), else `whoCreates`; the boxes come only for an act on the selection the person may run
(its `can`) or `bulkEdit`.

**Rows the server reads** (`rows: 'server'`: a page of a long register, a method's answer): the same words, the band
always drawn; the table filters nothing — the page reads `v-model:filters` and `v-model:search`, brings the rows and
passes how many there are in all as a live prop beside them (`<DataTable v-bind="docs" :rows :loading :error
:total="count">`); a quick filter's values say their `count`.

`edit`: `fields` (column names, or `TableField`s; typed in the row with `use: 'fill'`, in the row's window otherwise), `editable(row, field)` (`true`, a reason, `{ blank }`),
`locked(row)`, `door`, `errors(row, field)`, `title(row)`, `what` («the price»), `add: { label, values? }`,
`insert(values, place) → key`, `remove(keys) → restore` (throw to refuse), `subRow: { label, values?(parent) }`,
`duplicate: { skip? } | false`. `TableField`: `field`, `label`, `type`, `options`, `doctype`, `required`, `currency`,
`precision`, `validate`, `wide`, `dialogOnly`, `check: { on }`, `more(row)`, `locked`. A field naming no column lives
only in the window (with `window`, put it in a section); `fill` needs one column field that is not `dialogOnly`.
`mode` (`'row'`, `'dialog'`) is `use`'s old word, read only where a list says no `use`.

**What comes by itself** (decisions 0073 §5, 0112 §5): the boxes to choose rows where an act is on the selection
(`on: 'selection'` or `'both'`) or `bulkEdit` is set — never for the export alone, which takes the filtered list (a
hand-picked few: Display › Select records); «Filter» and the funnels with `filterFields`; the pages with `pageSize`; the column
chooser where the table has its band (search, quick filters) or columns hidden by default; the resize handles and the
header menu (pin, fit). The person's columns, widths, pins and rows per page are kept under `key` on the server, on every
device, the same way for both kinds of list: their choices with the declaration they were made on (`columnState.ts` v2,
`preferences.grids[key]`; a DocType list's under `list:<key>`, its rows per page with its list preferences), so a column
the product adds later reaches who chose their columns too. `parts` takes any piece away.

In development the console says, once per list, what breaks the one way: an old name and the word to use instead
(`oldNames`), the queues' problems (`queueProblems`), the table's (`tableProblems`, [below](#the-table-rows-inside-a-page)); it changes nothing
at run time. **Gotcha:** declared inside a `computed` (words that change with the page's state) it is rebuilt with it.
**Live** `pages/notes/collection.ts`, `pages/instruments/collection.ts`, `settings/panels/MembersFirstSteps.vue`,
`/kit/one-list`, `/kit/list-cases`.

## Queues, the archive, saved filters

What a queue is, when a list has queues (most have none) and what is never a queue: [page-types.md › Worklist](page-types.md#worklist)
(decision 0074), their one statement. The mechanics, all the DocType list's:

- `queues`: tabs over the list in band 1, each with its count (`queueCounts`), at most 4, each with `empty`; «All» is the
  kit's, first and where the list opens; a queue without `filters` only sets its order and group. In the address as `view=<key>`; a queue's
  conditions are never written in `f` nor counted in «Filter». The one menu of the queue in force: «Open the list here» /
  «Stop opening the list here» (`setOpening`). `queueProblems(decl)` (dev console) says what breaks the policy.
- `archive: { filters: [one condition], label }`: the rows hidden until the person turns on its switch, first in «Display»
  (`label`, «Show the disabled»; every mode, the phone too; the band keeps the filters), off by default, `archive=1` in
  the address. A yes/no field is turned by its value (`disabled:is:1` hides with `disabled:is:0`); `is`/`not` take comma
  lists.
- **Saved filters** («Saved ▾»): the person's own, on the server (`Boilerplate User Settings`, ≤ 20 per list), each with
  the queue it was saved on; `view=mine:<id>`. A saved filter the person changed shows «“…” changed · Undo · Save
  changes» in band 1.

## The pieces: `parts`

The pieces of a list, taken away one by one (decision 0071, «la lista nuda»): one key, `parts`, the same in every
`defineList`, a whole page or a table in a page (`kit/collection/parts.ts`). The kit reads it (`partsOf(parts) →
ResolvedParts`: every key a boolean, plus `modes`, `tools`, `bare`); a page only declares.

```ts
defineList({ ..., parts: { quickFilters: false, filter: false, columns: false } })   // no filters, no column chooser
defineList({ ..., parts: 'bare' })                                                // the headers and the rows
```

| The piece | Key |
|---|---|
| Search, quick filters, «Filter», the count | `search`, `quickFilters`, `filter`, `count` |
| «Display», whole (with it the groups, export and import) | `display` |
| › Sort, the columns (a card's fields), Compact, the mode's settings | `sort`, `columns`, `compact`, `modeSettings` |
| › «Select records», «Customise quick filters» | `select`, `customize` (also off with `quickFilters: false`) |
| The header's order, its menu (pin, fit), the resize handles, the funnel | `headerSort`, `headerMenu`, `resize`, `funnels` |
| The pages, the boxes and their bar, the totals row, the popup or preview | `pager`, `selection` (with it `select`), `totals`, `peek` |

- `false` takes the piece away; unsaid or `true`, it is as the kit draws it. `true` never turns a piece on: groups need
  `groupBy`, export `export`, a table's boxes an act on the selection. Four pieces have no key, their own declaration is the one
  switch: groups (`groupBy`), export/import, «Add a row» (`edit.add`), the mode switch (one mode: no switch). `'bare'`
  turns every key off and draws none of the four (first mode only).
- **Hiding is not losing**: a piece taken away takes its state with it — an old `?q=`, a «Filter» condition, an order, a
  group, `?page=`, the mode in the address or the person's view; the person's columns, density, page size, widths and
  pins are not read. A queue's own conditions, order and group stay (they are the page's). Ignored, never deleted.
- **Never rows hidden in silence**: with `pager: false` the list reads the first page and says «50 of 220 · Load more»
  under the rows (`ListCount`), even with `count: false`; a reload keeps what was loaded. With the pager and
  `count: false` the footer keeps only the pages and the rows per page (never «12 rows» or «1–50 of 1,284»); one page,
  no footer.
- **No empty band**: a band with no piece left is not drawn (`bandDraws`), on the phone too; a bare list on the phone is
  its cards.
- `partsProblems(parts, asked)` (dev, through `oneWayCollection` and `tablePartsProblems`):
  `searchFields` with `search: false`, `quickFilters` with `quickFilters: false`, `filterFields` with `filter: false`,
  `groupBy` or `export` with `display: false`, `bulkEdit` or a selection act with `selection: false`, `window`/`peek` with
  `peek: false`, several modes with `'bare'`.
- On a page's table, `tablePartsProblems(decl)` also says: a piece the declaration has and `parts` takes away — `searchFields` with `search: false`, `quickFilters` with `quickFilters: false`, `filterFields` with `funnels: false`, `bulkEdit` or a selection act with `selection: false`, `pageSize` with `pager: false`, `edit.add` with `'bare'`, two modes with `'bare'`; funnels kept while a table with a band takes «Filter» away; a band whose every piece `parts` takes away. Logged once per table and problem in development.
- Gone (use `parts`): `peek: false`; on a table `head.search: false`, `head.filter`, `window: false`, the `totals` prop.

Live `/kit/list-cases`, row «Pieces of the list» (every piece, no filters nor chooser, bare), in both places.

## The list page

`CollectionPage` + `useCollection(defineList({ doctype, … }))`: every list page of one kind of records (decision 0025).

### `useCollection`

The common list's state, from `defineList({ doctype })`, drawn by `CollectionPage`. Call once per page in `setup`.

```ts
const list = useCollection(notesCollection())   // <CollectionPage :list="list" frame="menu" />: «New …» is its create: { form }
```

| Group | Members |
|---|---|
| Declaration | `decl`, `ready`, `setupError`, `retrySetup()`, `fields`, `labelOf`, `titleOf`, `routeOf`, `columnOf`, `lockedReason`, `mayChange`, `readOnlyWhy` |
| Address | `state`, `conditions` (the person's, never `scope`), `scoped`, `narrowed`, `summary`, `filterCount`, `sort`, `group`, `setConditions`, `setSearch`, `setSort`, `setGroup`, `clearFilters()` |
| Queues, saved filters, archive | `tabs` («All» first, then the queues), `activeTab`, `queueCounts` (each queue's count), `activeChoice` (the queue or the saved filters in force), `choose(key)` (a queue, or saved filters `mine:<id>`), `setOpening(key \| null)`, `isOpening(key)` (which the list opens with); `savedFilters` (the person's, «Saved ▾»), `activeSaved`, `changed`, `undoChanges`, `saveFilters(label)`, `saveFilterChanges`, `renameSaved`, `moveSaved`, `deleteSaved`, `leaveSaved()`; `archive` (`{ label, shown } \| null`), `setArchive(show)` |
| Modes | `offered`, `mode`, `modeDecl`, `reader`, `setMode`, `setModeState`, `draggingActive` |
| Data | `rows`, `unplaced`, `groups`, `loading`, `error`, `total` (`{ n, over }`), `counting`, `range`, `loadMore(lane?)`, `refresh()`, `cellData`, `serverTotals` |
| Columns | `shownColumns`, `setColumns`, `page`, `setPage`, `pageSize`, `density`, `quickFields`, `setQuick` |
| Selection, writes | `selection`, `selectAll()` (≤ 500), `runAct(act, names?)`, `setOn`, `change(row, patch, opts?)`, `pageUndo`, `create(defaults?)`, `mayCreate`, `exportRows(format)` |

- `change` → `{ ok } | { ok: false, error }`: on screen at once, then `frappe.client.set_value`; a refusal puts the row
  back with the server's words; one undo step. Offline: refused at once.
- `runAct`: the kit's one runner ([`useActs`](kit-record.md#useacts), decision 0076 §6) with the list as its place:
  `can` first, `to` navigates, `confirm` asks (kit `ask`, the act's name on the answer), `delete` deletes with Undo
  through the list's door, `patch` goes through `setOn` (one step of the page's undo: «Mark done: done for 12 · Undo»,
  or «…done for 10, not for 2. Why»), `run` then the selection cleared (when it acted on it) and `refresh()`; a rule
  that stops a `run` sent with `postAct` opens the one «Go ahead anyway», and closing it is nothing done, in silence.
- **An act the server owns on the rows chosen** (decision 0087: a check row by row, a question — a date, a reason —, a
  row that fails rolled back alone, past 25 rows in the background by chunks): declared in the module's
  `boilerplate.bulk.Acts` and named in the product's `<app>_bulk_acts` hook by place; the list's act is
  `{ key: 'close', label: __('Close'), run: serverAct('quality.nc', 'close', __('Close')) }`. `serverAct` opens the
  kit's window (`ServerActDialog`, internal): the plan from `api.bulk.plan` («It touches {0} of the {1} rows chosen.»,
  what it skips and why), the fields asked, «{0}: {1} rows»; the result in a toast («Done {0} of {1}», «{0} were
  already done»), in the background a task's toast (`loadTask`). A page's own act on its record with nothing to ask:
  `await runServerAct(place, act, [name])` (throws the row's why). Pure helpers: `planServerAct`, `sendServerAct`,
  `serverActWords`, `serverActErrors`. Tests `tests/unit/server-acts.spec.ts`, server `boilerplate/tests/test_bulk.py`.
- Readers: `page` (Table, Grid, Matrix), `lanes` (Board: 20 per lane), `window` (Calendar, Timeline, Agenda: ≤ 500, plus
  «Unscheduled» 50 at a time), `tree` (≤ 1,000 matches, then ancestors), `all` (a product mode with `reads: 'all'`, ≤ 500).
- Realtime: `list_update`, debounced, held while a mode drags or writes.

Gotchas: with `create.form`, `create()` opens the kit's window (`asked`, drawn by `CollectionPage`); without, it
calls `decl.create.start`. A page never builds «New …» by hand (a `showNew` ref, a `FormDialog`, `useCommands`, `?new`).
`selectAll()` does nothing past 500 or when the count is capped.

### `CollectionPage`

The page of a kind of records: band 1 (title, the work queues as tabs with their counts if the list has queues, «“…”
changed · Undo · Save changes» for a saved filter the person changed, the one «New …»), band 2 (Search, quick filters,
modes, Filter, «Saved ▾», Sort, Columns, Display), the mode, the states, the count, the floating selection,
the preview. Every list page stands on it (0025). Not a block in a page. Each piece goes with `parts`
([the pieces](#the-pieces-parts)); band 2 with nothing left is not drawn. The Table's headers are a table's in a page that keeps
its columns: a click sorts, the handle between two headers sets a width (drag, ←/→, double click fits), the ⋮ menu pins
left or right, fits, resets the width; widths and pins are the person's, kept with their columns on the server as a
table's are (`grid.save_columns` under `list:<key>`, with the declaration they were made on: a column the product adds
later reaches them too), and «Reset» in Display › Columns forgets them. The menu never repeats the order or
the columns (0025 D6). In «Display» the order is the field, then its direction (as Frappe's sort selector).

```vue
<CollectionPage :list="list" frame="menu" :title="pageTitle" :queues="!recordTabs">
  <template #intro><p class="text-p-base text-ink-gray-7">{{ __('€ 3,420 to collect') }}</p></template>
  <template v-if="recordOf" #instead><RecordDocumentList v-bind="recordOf" /></template>
</CollectionPage>
```

Props: `list` (required); `title` (where the page stands, instead of the declaration's); `queues` (`true`; `false`: no
queue tabs, where the page stands inside a record with tabs of its own); `trail` (`PageCrumb[]`, `{ label, to? }`: the way
above where the page stands, before its title in band 1 — «Jobs / Pressure vessel / Drawings» — each step with `to` a link
back up, one without a word; long steps cut with the whole on hover; on a phone the header's back arrow goes to the nearest
step with a link. Never a line of its own under the head: the trail is the head). Slots: `#actions` (band 1, before the
one solid button: the page's quiet ways out of where it stands, ghost buttons — a record's folder's «Open JOB-…»; never a
second solid one, never what belongs in More), `#intro` (before band 2), `#first-use` (more next steps in the first-use state),
`#empty` (with a `scope` and nothing narrowed: the page's own empty state), `#instead` (drawn in place of the list under
the same title: no band 2, mode, foot, queues or «New …»), `#window-<key>`. No events.

It draws (the page draws none of it): the queues and the one menu of the queue in force («Open the list here» /
«Stop opening the list here»); «Saved
▾» (the person's filters: apply, open the list with these, rename, delete, «Save these filters…»); the states (skeletons, first use, a view empty by nature,
no results with «Clear filters», errors with Retry, read-only once above, a stale saved filter, window capped); the foot
(`TablePager`, or `ListCount` with «Load more» when `parts.pager` is off); the selection bar (other modes choose from Display › «Select records»); «Edit…»; the
preview (`?peek=`); the record's ‹ 3 of 48 ›.

Phone: the shell's head; filters in a bottom sheet; modes in Display (List and Feed one entry, «List»); no boxes, preview, or `phone: false` mode.

Guards `collection.spec.ts`, `one-way.spec.ts`, `kit-rules.spec.ts`. Live `/kit/list`, `pages/notes/NotesList.vue`,
`pages/examples/Pipeline.vue`. Gotchas: never wrap it in a page header, tabs or a second toolbar; never a filter row, pill tabs, radios or figures
that repeat the queues above it ([page-types.md › Worklist](page-types.md#worklist)); `#empty` shows only with a `scope`;
its box must let it grow (`min-h-full`).

### `memorySource`

A list page whose records are in memory: everything the list does, answered from the records. Not rows in a page.

```ts
source: memorySource<Customer>({ records: () => db.customers, row: (c) => ({ ...c, name: c.id }),
  write: (c, patch) => Object.assign(c, patch) /* throw to refuse */, remove: drop, restore: undo }),
```

Options: `records()` (required, reactive), `row?(r)` (`name` is the key), `fields?` (`{ field, type, label?, options?,
filterable?, writable? }`), `imageField?`, `write?`, `remove?` (without it no delete), `restore?`. The person's saved filters stay in the browser;
export CSV only, no import. Live `pages/examples/customers.ts`.
Gotcha: `write` must mutate the record `records()` returns.

## The address and the filters

The list's state is in the address (`kit/collection/query.ts`):
`?view=open&mode=board&q=boiler&f=status:is:Open&f=date:before:@today&sort=-modified&group=status&page=2`, plus the
modes' keys (`lane`, `cards`, `empty`, `colour`, `rows`, `cal`, `date`, `scale`) and a product mode's. `@me` (the user),
`@person` (their person in the core, for a Link to `Party`: «My work orders» where a mechanic is a person), `@today` and
`@now` (the instant, in the site's zone: `due_by:before:@now`) mean the reader; `f=` empty means «no filters». Other keys stay untouched. Operators (`OPERATORS`): text `has is not set unset`
· choice/link `is not set unset` · date `on before after set unset` · number `is lt gt set unset` · check `is`; `is`/`not`
take comma lists. `view` names the queue or a saved filter ([above](#queues-the-archive-saved-filters)); `archive=1` shows the archive. A
table inside a page keeps its band under its `key` ([`DataTable`](#datatable), «The band»). A page rarely calls these:
tests, a link to a list, a tool.

A quick filter and a Filter condition's value are the fields' own pickers (decision 0070): `ChoicePick` (several values:
`multiple`, the same rows with boxes; «All» on top with its count) and `DatePick`, with the same words and colours as the
cells. A Link filter offers the values the records hold, with their counts (`loadValues`), not a search of the DocType.

**A line of names** (`ListField.line`, `boilerplate/name_lines.py`): a Small Text whose `options` name a DocType that
exists — the server says so (`line` in `get_list_page`), the browser never guesses — and whose value lists names
between commas (`,Gas,Gas safety,`; a name has no comma: `names_line` refuses it) — how a product keeps a record's many
links where the list can filter on them (the skills a job needs). It is filtered as a link, on whole names (`is` only:
«Gas» never finds «Gas safety»; several names, the rows holding each), the same in the reports; its quick filter offers
the names the readable records hold, one each (`listing.line_names`); its cell is `tags`, an export writes the names.
The product's server writes the line from the child table it summarises (`names_line`).

Helpers (`kit/collection/query.ts`, `fields.ts`, `declaration.ts`):

- `readState(query, prefix?) → ListState` (`{ view, mode, q, f, sort, group, page, extra }`; `prefix`: a table's key). `LIST_KEYS`, `MODE_KEYS`.
- `writeState(state)`: back to query keys. A link: `{ name: 'Notes', query: writeState({ ...emptyState, f: ['status:is:Open'] }) }`.
- `modeKeys() → string[]`: kit and product mode keys.
- `parseCondition('status:is:Open') → { field, op, value } | null`.
- `formatCondition(c) → string`.
- `toFrappeFilters(conditions, fields, { user, today })`: a condition on an unknown field or operator is **dropped**.
- `conditionWords(c, fields)`: «Status is Open».
- `filterSummary(state, fields)`: «Search “boiler” · 3 filters active: Status, Priority, Date».
- `opWords()`: the operators in words.
- `autoColumns(info)`: what `columns: 'auto'` becomes.
- `stripHtml(value) → string`.
- `oneWayCollection(decl) → string[]`: a selection act writing a `bulkEdit` field, a quick filter also in `filterFields`, two acts with one name. Asserted by `one-way.spec.ts`.
- `oneWayListActs(decl) → Act[]`: an act writing a `bulkEdit` field becomes `on: 'row'`.
- `writesBulkField(act, decl) → boolean`.

## The table: rows inside a page

### `DataTable`

The kit's one flat table: rows inside a page, a feed, rows changed in place, a list inside a page with the list's band, a
document's lines (`:lines`); the common list's Table mode is this table. Not a list page (`CollectionPage`); never
`frappe-ui/list` or `<table>` in a page (founding rule 30). It does not fetch.

```vue
<DataTable v-bind="prices" :rows="rows" :loading="loading" :error="error" v-model:selection="chosen" @retry="reload" />
<!-- prices = defineList<Price>({ key: 'shop.prices', rows: 'page', columns, edit, empty }) -->
```

**What a page passes** (`list-one-way.spec.ts`, read in the pages and in the kit's own pieces): the declaration with
`v-bind` first, then only what changes while the page lives — `rows`, `loading`, `error`, and `total` for rows the server
reads — its events, `v-model`s and slots (and `ref`, `class`, `key`). Every other option is a
[`defineList`](#definelist) key. A document's lines take `:lines` instead, with their own words (`label`, `row-actions`,
`group-by`). A `<CollectionPage>` takes `list`, its `frame` (required, chosen with the page as `AppPage`'s, decision
0099 §1: `menu` most lists; `expand` «Full page» in band 1 for a planner or a board people want whole at times; `full`
✕ before the title), and where the page stands (`title`, `queues`).

**What the kit wires** (props `CollectionPage`, the modes and the kit's pieces pass; a page never): `runAct`,
`cellData`, `serverTotals`, `filterInfo`, `filterValues`, `filterChips`, `sortRows`, `banner`, `preview`, `phone`,
`groups` (the common list's own groups, read on the server), and the props `defineList` writes from its keys (`tableKey`
from `key`, `rowRoute`/`rowOpen` from `open`, `head` from `searchFields`/`quickFilters`/`rows: 'server'`/`address`,
`filterable` from `filterFields`, `selectable` from the acts, `change` from `change` or `edit.door`, `canChange` from
`readOnly`, `fields`, `lockedReason`, `density` from `layout.density`, `emptyTitle`… from `empty`,
`stickyTop`… from `layout`). Only the pieces that wire the table (`kit/collection`, `kit/lists`) pass them; the one page
still listed in `frontend/tests/unit/list-one-way-exceptions.boilerplate.json` says why (the catalogue's demo of the
boxes alone). It is no recipe: a new one fails, and the list only shrinks. The table takes a phone's cards by itself below `sm` or under
560 px of its own room (`phone` only forces them; nothing turns them off).

**Models** `sort`, `selection`, `selecting` (phone), `columnSizing`, `columnPinning`, `expanded`, `filters`, `page`,
`search`, `mode`. **Events** `folded`, `toggleGroup`, `moreInGroup`, `act(act, names)` (done, after its question),
`restored(names)` (records deleted through the table's door came back with Undo), `retry`. **Slots**
`#cell-<field>` (escape hatch, say why), `#window-<key>` (`#window-fields`: a declared form), `#more`, `#empty`,
`#footer`. **Exposed** `resetWidths`, `fit(column)`, `focusCell(row, field)`, `apply(ops, label)`, `writeRow(key, values,
seen?)` (a page's own act, one ↶ step), `addRow(place?)` (a page's own «Add ▾»).

**A click opens** one thing (`windowProblems` refuses two), and always one (decision 0112 §2): `open` (the row's page,
or `{ run }`), or `window`, else the kit's window — with a band, with `edit`, or for a list that says `use: 'browse'`
or `'gesture'`: the columns, then the fields that change. `parts: { peek: false }` only for the exception above.

**How rows change** (`use`): `browse` and `gesture` in the row's window (and the gesture's one column in its cell);
`fill` typed in the row.
- `fill`: gray boxes on every row for the cells typed, a pencil beside their columns' names, the chevrons and calendars
  of the other editors always seen — the list says it is written before any click. Click, Enter, F2 or a key edits; Tab across rows; Enter writes and goes down; Escape puts back; arrows
  (`role="grid"`); Mod+Z undo. A locked cell says why on hover, focus or click. Lock once per column header
  (`TableField.locked`) or row (`edit.locked`); computed columns take `why`; `editable → { blank }` draws an empty cell;
  `TableField.check`, `TableField.more` (Alt+Enter, `#more`). The ⤢ opens the popup only for fields no column shows.
- Saving: `edit.door` (`LinesDoor`) writes each change at once with the value seen; marks saving/saved/refused/offline/
  conflict («Keep theirs · Keep mine»). Without a door, into the rows (the page's draft and Save). One ↶ per change.
  Quick acts: Duplicate, «Add a sub-row», Delete with Undo, «Edit…» on a selection, «Add …» (`edit.add` + `insert`).

**The band** (the common list's, decision 0030): `searchFields` (default the title's), `searchLabel`, `quickFilters`
(fields, or `{ field, label?, options: [{ value, label, match?, count? }] }`), `noun(n)`, «Filter» with `filterFields`.
Kept in the address under the list's `key` (`shop.prices.q`, `shop.prices.f`, `shop.prices.mode`; a key longer than 24
characters under its last word and a short stable mark of the whole, `customers~1k3f.q`), or under `address: 'plan'`
(`plan.q`); `address: false` keeps it while the table lives (a table with a band inside a dialog). The codec is the
common list's (`readState(query, prefix)`), so the same keys mean the same things; an old link under the key's last word
still opens the table as it was. The quick filters are the common list's model too (`quickValue`, `setQuickValue`: a
field and the one condition its kind writes).
**`modes`** and `opens`: the views a whole-page list offers, save those a table cannot draw ([kit-modes.md › Choosing a
page's views](kit-modes.md#choosing-a-pages-views)); a gesture writes through `edit.door`, a view's method through it
too; the Sheet types through `edit` (its door, or the page's draft: [kit-modes.md › The Sheet inside a
page](kit-modes.md#the-sheet-inside-a-page)).
**`window`**: `title(row)`, `subtitle(row)`, `sections: [{ key, label?, text?, columns?, filled?, wide?, fields?, side?,
visible? }]` (`fields` written at once through `edit.door`; `filled`: only the values the row has, no line of «—»;
`side`: what the row is seen as — its file, its photo — beside the other parts from `md` up, first on the phone; one part
at most), `related: { label, load, columns, acts, noun, empty, limit }`, `pager` (J/K), `size` (`2xl`; `4xl` with
related or a `side` part: a file beside its facts).

**`parts`** ([the pieces](#the-pieces-parts)): `false` takes a piece of the band (`search`,
`quickFilters`, `filter`, `count`, `display` and its tools `columns`, `select`) or of the table (`headerSort`,
`headerMenu`, `resize`, `funnels`, `pager`, `selection`, `totals`, `peek`) away, with the state it holds (the words and
conditions in the address, the person's columns, widths, pins and page size are ignored). `'bare'`: headers and rows, no
band. `true` turns nothing on: each piece comes from what the declaration has ([`defineList`](#definelist), «What comes
by itself»). A band with nothing left is not drawn. Never rows hidden in silence: without pages a table in memory shows
every row.

```ts
defineList({ key: 'job.parts', rows: 'page', columns, searchFields: ['part'], noun, empty, parts: { quickFilters: false, columns: false } })
defineList({ key: 'job.checks', rows: 'page', columns, empty, parts: 'bare' })   // the headers and the rows
```

**Room** (0030): one scroll with the page; the header sticks; columns fold by priority (never the title, a 1, a total, or
one the person touched), their values on the title's second line; the foot (totals, bar, pages) holds the window's bottom.

**A long table** (decision 0089 §1): the first 60 rows (a group's head counts as one) are drawn at once, 80 more in each
next frame until all are there (`useDrawnInParts`, `lists/table/drawnInParts.ts`): hundreds of groups or thousands of
rows show their top at once, and a few frames later every row is in the page (the browser's find, print, focus). Only the
drawing: selection, totals (a group's are its whole rows'), keys and counts read every row. Nothing to declare.

**States it draws** (never the page's own): loading, error with Retry, filtered to nothing («Clear filters», «Clear the
search»), empty (first use shows «Add …») — the empty ones with the common list's `ListEmpty`, read-only once above, locks, save marks, a group or rich cell loading or failed.

**Phone**: each row a card: leading, title, second line, one trailing thing (status, level, `phone: 'trailing'`, a
priority-1 figure), three meta texts, ⋯ into an `ActionSheet` (writing cells become entries). Never another component.
The kit switches below `sm`, or when the table's own room is under 560 px.

**Guards**: `list-one-way.spec.ts` (what a page passes; the old names), `define-list.spec.ts`, `kit-rules.spec.ts` (no
`<table>`, table roles, `frappe-ui/list` in a page), `one-way.spec.ts`, `one-way-sources.spec.ts`, `lines-sources`,
`sub-rows-sources`, `table-head-sources`; dev warnings `noiseProblems` (per row ≤ 1 mark, 2 graphics, 1 control, 1 act;
≤ 7 columns beside the title at 1280 px), `toneProblems`, `tableProblems` (below). **Live** `/kit/datatable`
(`pages/kit/datatable/`), `pages/notes/RecentNotes.vue` (a feed).

**Gotchas**: a column without `field` draws nothing. `delete: true` without `doctype` needs the page's `run` (asked
first, no Undo); with `doctype` and no `run` it goes at once with Undo. `edit.add` needs `edit.insert`. Text,
numbers and dates are typed only in a list to fill (`use: 'fill'`) or in the row's window.

### `TablePager`

The pages under rows: «1–50 of 1,284», rows per page, ‹ 1 2 … ›; «‹ 1 of 26 ›» on a phone. Drawn by `DataTable`
(`pageSize`) and the list; a report's footer too. Not appending rows ([`ListCount`](#listcount)).

```vue
<TablePager v-model:page="page" :total="count" :size="size" :capped="over" @size="(n) => (size = n)" />
```

Props `total`, `size` (required; nothing at 0), `capped` («of 10,000+»), `phone`, `sizes` (`true`), `counting`, `count`
(`true`; `false`: the list took its count away with `parts.count` — only the pages and the rows per page, and a footer of
one page with no size to choose is not drawn). Model `page`. Event `size(n)`. Gotcha: sizes are 25/50/100 (`PAGE_SIZES`).

### `ListCount`

The count under rows that do not page: «50 of 10,000+», counting, failed with Retry, «Load more». Not pages.

```vue
<ListCount :text="__('{0} of {1}', [formatNumber(n), formatNumber(total)])" :more="hasMore" @more="loadMore" />
```

Props `text` (required, translated), `counting`, `failed`, `more`, `loadingMore`. Events `more`, `retry`. `role="status"`.

Checks (pure; `defineList` logs them in development, a product's tests may call them):

- `tableProblems(decl) → string[]`, pure, over a page list's props: an act named «Open»/«Edit»/«View»/«Details»; two `primary`; «Edit…» on a field not in `edit.fields`; a row mode changing no column or typing a linked title; `add`/`subRow` without `insert`; band and mode problems; `tablePartsProblems` ([the pieces](#the-pieces-parts)); `windowProblems`. `defineList` logs it in development; use it in a product's tests.
- `windowProblems(decl) → string[]`: `window` beside `open`; an empty window; a duplicated section key; a written field not in `edit.fields`; a changing field shown as a value; a popup-only field missing; related without columns.

## Rows: title, leading, tone, acts

```ts
const acts: Act[] = [
  { key: 'dup', label: __('Duplicate'), icon: 'lucide-copy', on: 'row', primary: true, run: duplicate },
  { key: 'done', label: __('Mark done'), patch: { status: 'Done' } },
  { key: 'del', label: __('Delete'), theme: 'red', delete: true },   // a DocType's rows (`doctype`): at once, with Undo
]
const tone = (row): Tone | null => (row.late ? { tone: 'danger', label: __('Late') } : null)
const leading: Leading = { kind: 'avatar', field: 'customer_name', image: 'logo', shape: 'square' }
```

- `titleOf(row)` (default the first column), `subtitleOf(row)`.
- `Leading`: `kind: avatar|image|icon`, `field`, `icons`, `iconField`, `image`, `shape: circle|square` (square).
- `Tone`: `danger|warning|success` draw a 2 px edge; `muted` grays the row; `bold` the title. `label` is said to readers.
  Never an edge that repeats a status column (`toneProblems`). Classes `TONE_INK`, `TONE_EDGE`, `DOT`: import, never re-spell.
- `Act`: `key`, `label`, `icon`, `theme: gray|red`, `on: row|selection|both` (both), `primary` (shown in the row; the
  rest in ⋯), `can`, `visible(row)`, `confirm(rows)`, `patch` (through the list's `change`), `delete`, `run(names)`,
  `to(row)`. No «Open»/«Edit»/«View» act: the title is the link. A `patch` writing a `bulkEdit` field is row-only.
- **Every act runs the kit's one way** ([`useActs`](kit-record.md#useacts), decision 0076 §6), on a whole-page list and in
  a table inside a page alike: `can` checked first («You are not allowed to do this.»); `confirm` asked with the kit's
  `ask` (the question as the title, the act's name on the answer, red for a red act); `patch` through `change` as **one
  step of the page's undo**, said «Mark done: done for 3 · Undo» (a door that answered `false` said why itself: not said
  again); `delete` with Undo through the records' door — a table with `doctype` deletes them at once with «Deleted X ·
  Undo» (hidden at once, back with Undo; the table emits `act`, then `restored` for the page to read again); a table of
  the page's own rows deletes with the act's `run`, which cannot come back, so it asks first («Delete X? This cannot be
  undone.», `confirm` as that question's title); `run(names)` then `act`. A `run` that calls a method a rule may stop
  sends it with `postAct`: the one «Go ahead anyway» answers the block.
- **Writes go through the list's one door.** On a whole-page (`doctype`) list the kit wires `change`: `patch` acts and
  gesture columns (`edit: true`: toggle, star, rating, level, status, person) write through it. On a page's list they write
  through the declaration's `change` (`(row, patch) => Promise<boolean>`, a thrown error said in a toast), or, unsaid,
  through the table's editor with `edit.door` — refused as a typed cell is (`readOnly`, `edit.locked`, `editable`) and
  one step of the page's undo; with neither a `patch` act does nothing and gesture columns draw read-only. `readOnly`
  stops every write, a gesture's included; `edit.locked` turns a locked row's gesture cells off, with its reason.

## The column declaration (`Column`)

```ts
import type { Column } from '@/kit'
const columns: Column[] = [
  { field: 'customer' },                    // first column = the row's title (a real link)
  { field: 'status' },                      // Select named status → badge
  { field: 'amount', aggregate: 'sum' },    // Currency → money, and a total
  { field: 'priority', kind: 'level', options: { themes: { High: 'red', Low: 'gray' } } },
]
```

Write `{ field }` alone unless the type gives the wrong look. `options` is typed per `kind` (`vue-tsc` fails a wrong one).

| Key | What it does (default) |
|---|---|
| `field` | required; also `name`, `owner`, `_assign`, `_user_tags`, `_liked_by` |
| `kind`, `options` | the drawing (from the field: `kindOfField`, [below](#one-value-drawing-a-cell)) and its options |
| `label`, `width` (rem, `'minmax(16rem, 1fr)'`), `align` | the kind's; the title always flexes |
| `priority` | `1\|2\|3`: 1 never folds; 3s fold first, rightmost first |
| `sortable`, `hidden` (in «Columns», off), `pin` (`left\|right`) | |
| `aggregate` | `sum\|avg\|min\|max\|count`: group rows and the bottom |
| `phone` | `title\|meta\|trailing\|false` |
| `can` | who sees the column |
| `tone(row)` | colours this cell's text, its `label` in the tooltip |
| `edit` | gesture kinds only: `true`, or `(row) => reason \| null` |
| `value(row)`, `text(value, row)` | a computed column; a text of one's own |

`DataTable` also reads `hideBelow` (`sm|md|lg`), `minWidth`/`maxWidth` (64/640 px), `resizable`, `pinnable`, `why`
(row mode: why a computed column is not typed), `open()` (the header is a button «Open {0}»; not on a sortable column),
`hint` (a quieter second header line). Without `:fields`, Frappe's own names keep their kinds, an all-numbers column is
`number`, the rest `text`: write `kind: 'date'` or `'currency'` there.

### Kinds from the field type

Defaults: align · width · priority (weight when it counts: per row at most 1 `mark`, 2 `graphic`, 1 `control`).

| Kind | From | Options | Defaults, looks |
|---|---|---|---|
| `title` | the first column | — | flex · 1 |
| `text` | Data, Select (not status), Autocomplete, Read Only | `context`, `lines: 1\|2`, `source` | 10rem · 3 |
| `longtext` | Small Text, Text, Long Text, editors | `max` (200) | 14rem · 3, one line |
| `code` | `name`, Barcode | `copy` | 8rem · 3 |
| `link` | Link, Dynamic Link | `to(name, row)`, `card: RecordDecl\|'auto'\|false` | 9rem · 3, the title (`<field>__title`) |
| `person` | Link to User, `owner`, `modified_by` | `pick`, `people`, `emptyable` | 10rem · 2, name from `__<field>_name`, else read by `useFace` |
| `people` | `_assign`, Table MultiSelect of User | `max` (3) | 7rem · 2 · graphic; names and faces by `useFaces` |
| `tags` | `_user_tags`, Table MultiSelect | `colours`, `max` (2) | 10rem · 3 |
| `number` | Int, Long Int, Float | `precision`, `unit` | end · 6rem · 2 |
| `currency` | Currency | `currency`, `currencyField`, `currencyOf(row)`, `precision` | end · 8rem · 2 |
| `percent` | Percent | `precision`, `ratio` | end · 5rem · 2 |
| `date`, `datetime`, `relative`, `time` | Date, Datetime, `creation`/`modified`, Time | — | end · 7/9/8/5rem · 2 |
| `duration` | Duration (s) | `unit` | end · 6rem · 2 |
| `check` | Check | — | center · 5rem · 3 |
| `status` | Select named `status` | `themes`, `icons`, `context`, `pick` | 8rem · **1** · trailing · mark |
| `level` | an ordered Select (chosen) | `look: dot\|bars\|stars`, `themes`, `context`, `pick` | 7rem · 1 · mark |
| `rating` | Rating | `stars` (5), `count` | 6rem · 2 · control |
| `colour`, `image`, `file` | Color; Attach Image, Signature; Attach | `lightbox` (image) | 7/4/9rem |
| `email`, `phone`, `url` | Data options; Phone | `label` (url) | 12/8/10rem · 3 |
| `json`, `location` | JSON, Code, `_comments`; Geolocation | — | 6/9rem · 3 |
| `favourite` | `_liked_by` | `field` (a shared Check) | center · 5rem · 2 · control |

### Kinds you choose

| Kind | Reads | Options |
|---|---|---|
| `due` | a date | `done(row)` (gray, the date alone), `warnDays` (0: days ahead that read amber, «soon»), `expires` (the day something runs out — a validity, a certificate — not work owed: «Expires in 4 days», «Expired 3 days ago» instead of «In 4 days», «3 days late»): late red, today and soon amber, past a month the date; priority 1 |
| `delta` | a number vs a reference | `previousField`, `target`/`targetField`, `goodWhen`, `as: percent\|amount` |
| `trend`, `sparkline` | a series | `goodWhen`, `label`, `source`; sparkline `type: line\|area\|bar\|winloss`, `reference` |
| `progress` | a number on a total | `max`/`maxField`, `as: bar\|ring`, `limit`, `invert`, `text: percent\|amount` |
| `icon` | a value and a map | `icons` (required, written out), `showLabel` |
| `counter` | records pointing at the row, or a number/list | `source` (required), `one`/`other` (`{0}`), `zero` (`''`), `to(row)` |
| `activity` | the next open ToDo | `source` (`{ todo: true }`) |
| `toggle` | Check | `look: switch\|check`; writes with `edit` |
| `actions` | the row's `acts` | — (the acts where the column stands) |
| `handle` | the rank field (Float) | — (a grip: drag or Space/↑/↓/Enter; only unsorted and ungrouped, else off with why) |

A column with `lead: true` (any kind) stands **before the title**, as `handle` does: the box that chooses a matrix's row
(every crossing of its object), with `label: ''` shown only to a screen reader. The first column is always the row's
title otherwise: a box put first without `lead` becomes the title and is drawn as its words.

Never draw a value by hand in a `#cell-` slot: add a kind ([`registerCellKind`](#registercellkind)).

## Rows under rows: sub-rows

The one way a row opens into rows under it (0027), in every table: `defineList({ subRows })` (a whole page or a table in a
page), a document's sub-lines. `kit/lists/subRows.ts`.

```ts
const parts: SameSubRows<Part> = { kind: 'same', of: (p) => p.children, sums: { cost: 'sum', lead: 'max' } }
const jobs: RelatedSubRows<Customer, WorkOrder> = {        // a compact table, read when the row opens
  kind: 'related', count: (c) => c.open_jobs, load: (c, { limit }) => readJobs(c.name, limit), // → { rows, total }
  columns: [{ field: 'subject' }, { field: 'status' }], noun: (n) => __('{0} work orders', [n]),
  empty: __('No work orders yet'), all: (c) => ({ name: 'WorkOrders', query: { customer: c.name } }),
}
```

| Kind | Keys |
|---|---|
| `SameSubRows` | `of(row)` (null/[] = none), `sums?` (`string[]` or `{ field: 'sum'\|'min'\|'max' }`, all the way down), `noun?(n)` |
| `RelatedSubRows` | `load(row, { limit })`, `columns`, `noun(n)`, `empty` (required); `count?(row)`, `fields?`, `rowKey?`, `rowRoute?(sub, parent)` or `rowOpen?(sub, parent)`, `titleOf?`, `subtitleOf?`, `acts?`, `all?(row)` («Show all N»), `label?`, `limit?` (5) |

Drawn: a chevron with the count before the title (a click toggles, never opens the row); → / ← open and close;
`v-model:expanded`. Same kind indents 1.5 rem per level (`SUB_INDENT`); a parent shows its children's `sums`; the totals
row adds only the table's own rows. Related: `SubTable.vue`, read once, with skeleton, error and Retry, `empty`; a row the page reads again (a refresh after a save) reads its open related rows again, in place. Phone:
«3 parts ▾» opens sub-cards. Memory filters keep a matching child's parent (gray).

Guard `sub-rows-sources.spec.ts`: no `TreeTable`, `expandable`, or nested rows drawn by hand (`v-for` over `children`,
`sub_items`…). Live `/kit/data`, `pages/examples/complex/BomTree.vue`. Gotchas: `sums` replace a parent's value only
when it has children; a row met twice is drawn once (the second place silently dropped).

Helpers (`kit/lists/subRows.ts`; for a kit piece, a page never walks `children` itself):

- `flattenSubRows(rows, { of, keyOf, open, order? }) → FlatSubRow[]` (`{ row, key, depth, parent, count, open }`): rows as drawn, depth first.
- `subRowSums(rows, of, keyOf, sums) → Map<key, Record<field, number | null>>`: each parent's summed fields; an empty child is left out; leaves are not in the map.
- `toggleOpen(open, key, show?) → string[]`: the open keys after toggling one (`show` forces it).

## Widths and pins of a table's columns

Every table has them, from its `key` (not a document's lines, `DataTable :lines`): the resize handle between two headers (drag, or ←/→ by 8 px, Shift 32, Home/End,
Enter or double-click fits) and the header's ⋮ menu (pin left or right, fit, reset the width; in the Sheet too — order and
columns live in «Display», 0025 D6). The person's widths and pins are kept under the list's `key` on the server, with
their columns, on every device; «Reset» in Display › Columns forgets them. A column's `pin`, `minWidth`, `maxWidth`,
`resizable: false`, `pinnable: false` are the declaration's; `parts: { resize: false }` / `{ headerMenu: false }` take them
away. Left pins first in pin order, then the rest, then right pins. No virtual rows. The pure geometry below
(`kit/lists/columnSizing.ts`, `kit-data.spec.ts`) is the kit's; a page declares, it never calls it.

The geometry:

- `fitWidth(measured, min = 64, max = 640) → number`: the width showing the widest cell whole.
- `stepWidth(width, key, shift, min?, max?) → number | null`: one key on a resize handle.
- `setPin(pinning, key, side: 'left' | 'right' | null) → TablePinning`.
- `orderColumns(keys, pinning) → string[]`: left pins, the rest, right pins.
- `pinOffsets(tracks, { gap, insetStart, insetEnd }) → { left, right, lastLeft, firstRight }`: sticky offsets and the pins that draw the shadow edge.
- `readSizing(storage, tableKey, known?) → Record<field, px>`: widths kept in the browser, for a kit table without a `key` (the Sheet's own, `storageKey`); `{}` when none or storage refused. Never throws. A page's table keeps them on the server.
- `writeSizing(storage, tableKey, sizes) → boolean`: `false` when storage refused.
- `sizingStorageKey(tableKey)` → `kit-data-table:<tableKey>:widths`.

## One value: drawing a cell

### `Cell`

One value drawn by its column's kind on any surface. A page writes a `Column`; it mounts `Cell` only in a piece of its own
(a custom card), never a formatter of its own. A label and value: `CellField`.

```vue
<Cell :column="resolveColumn({ field: 'amount', kind: 'currency' }, fields)" :row="row" surface="card" :loaded="cells.loadedOf(col, row)" />
```

Props: `column` (resolved), `row` (required); `surface` (`table|card|phone|field|grid`), `density`, `loaded`
(`{ state: loading|ready|failed, value?, error? }`), `write(next)`, `locked`, `rowTone`, `rowTitle`, `purpose`. Empty is
`EmptyValue` («—», «Empty» to readers), never an invented zero; a server-read value shows a skeleton, then «—» with «Could
not be read». A status, a level and a person are `ValueFace`'s drawing ([kit-display.md](kit-display.md#valueface)), as in
a picker and on a `StatusBadge`; dates, moments, times and money read in the named styles of `kit/format.ts`.
Gotchas: an unresolved `Column` breaks it; a rich column without `loaded` stays a skeleton.

### `CellField`

A column's label and its cell: a card's line (`surface="card"`, one line) or a read-only field (`surface="field"`,
label above, up to three lines). A block of pairs: `DescriptionList`; a changing field: `EditField`.

```vue
<CellField :column="resolveColumn({ field: 'customer' }, fields)" :row="order" surface="card" />
```

Props: `column` (resolved), `row`, `surface: 'card' | 'field'` (`field`), `density`. No slots or events.

### `registerCellKind`

A product's own kind of cell for every list, card, popup and grid (or its look for a built-in kind), when no kind draws
the value. Not status colours (`registerStatusThemes`), not a text tweak (`Column.text`). Register once at start-up.

```ts
declare module '@/kit/cells' { interface CellKindOptions { stock: { warehouse?: string } } }
registerCellKind({ name: 'stock', component: StockCell,   // defineProps<CellProps<'stock'>>()
  text: (value) => __('{0} in stock', [formatNumber(Number(value))]),
  defaults: { align: 'end', width: '7rem', priority: 2, sortable: true }, phone: 'meta', card: 'field', weight: 'graphic' })
```

`CellKind`: `name`, `component`, `text(value, row, options, ctx)` (pure: copy, CSV, aria, search), `describe?`,
`isEmpty?`, `phoneText?`, `defaults`, `phone: title|meta|trailing|sheet|hidden`, `card: field|chip|hidden`,
`weight: text|mark|graphic|control`, `needs?`, `source?`, `write?`, `compare?`. Gotcha: an unknown `kind` draws as text,
warned only in development.

The registry and the columns (`kit/cells`):

- `cellKind(name)`: the registered kind; unknown → `text` with a dev warning.
- `isCellKind(name) → boolean`: is it registered.
- `kindOfField(field: FieldInfo) → kind`: the one place that decides a field's look. `name` code; `owner`/`modified_by` person; `creation`/`modified` relative; `_assign` people; `_user_tags` tags; `_liked_by` favourite; `_comments` json; Data with Email/Phone/URL; Select `status` → status, other Selects text; Link to User → person, other Links link; Table MultiSelect of User → people, else tags; long texts longtext; numbers, Currency, Percent, dates, Duration, Check, Rating; Color colour; Attach Image/Signature image; Attach file; JSON/Code json; Geolocation location; Barcode code; else text.
- `resolveColumns(columns, fields?, rows?) → ResolvedColumn[]`: declaration + DocType fields → columns ready to draw (label, kind, merged options, width, align, priority, sortable, phone, `fieldtype`, `choices`, `link`, `writable`). `rows` lets an in-memory column find out it holds numbers. `Cell`, `cellText`, `sortRows` take resolved columns.
- `resolveColumn(column, fields?, rows?) → ResolvedColumn`: the same for one column.
- `fieldsToRead(columns) → string[]`: the fields a page must fetch for its columns (plus a currency field, a person's name).

## The text of a value

One text per value for the screen, a copy, an export, a reader, the search; never format a list's value yourself.
Purposes: `display` («—» when empty), `copy`/`export` (site's date format, nothing when empty, «1h 30m», ratings as
numbers: texts that read back), `aria` («Empty», «4 out of 5»), `search`. Tests `cells-text`, `cells-kinds`.

One function per need:

- `textContext(ctx?) → TextContext`: `purpose` (`display`), `locale`, `timeZone`, `today`, `now`, `loaded`, `field`.
- `cellValue(column, row, loaded?)`: the computed value, the loader's, a `{ field }` source's, else the row's field.
- `cellText(column, row, ctx?) → string`: a cell's text; `Column.text` wins. `cellText(c, r, { purpose: 'export' })` → «24-11-2026».
- `valueText(column, value, row, ctx) → string`: the text of a value apart from its row (a total). `ctx` complete.
- `cellDescribe(column, row, ctx?) → string`: a sentence for a reader («Rising from 3 to 7 over 8 weeks»).
- `phoneText(column, row, ctx?) → string`: the words in a phone row's meta; a ticked check says its column's name.
- `isEmptyCell(column, row, loaded?) → boolean`: nothing to show; a counter with nothing is 0, not empty.
- `compareRows(column, a, b) → number`: empty last, the kind's `compare`, else numeric collation.
- `sortRows(rows, column, direction = 'asc')`: a new array, empties at the bottom. `DataTable` sorts by `v-model:sort`.
- `personNameKey(field)` → `__<field>_name`: a person's name beside the id; rows a page builds must carry it.
- `linkTitleKey(field)` → `<field>__title`: a linked record's title; without it the cell shows the name.
- `themeOfValue(value, themes?) → Theme`: the column's map, else the app's status words. A page never computes a badge theme (`StatusBadge`).
- `starsOf(value, stars = 5, count = false) → number | null`: stars to the half (Frappe keeps 0.6 = 3 of 5).
- `ratingValue(stars, of = 5) → number`: 3 of 5 → 0.6. Never `stars / 5` by hand.
- `isFavourite(value, row, field?) → boolean`: liked by the reader (`_liked_by`) or a shared Check.
- `likedWith(value, add, user?) → string`: `_liked_by` with the person added or removed, as `toggle_like` writes it.
- `counterText(n, options) → string`: `zero`, else `one`/`other` with `{0}`; already translated.
- `countOf(value) → number | null`: a number, or a list's length (`_comments`).

## Rich cells' data: one call per column

A value not in the row comes from `options.source`:

| Source | What | Server |
|---|---|---|
| `{ field: 'orders_12w' }` | already in a field (a JSON series) | none |
| `{ count: { doctype, link, filters } }` | records pointing at the row | `frappe.client.get_list` grouped, the person's permissions |
| `{ todo: true }` | the next open ToDo and how many | none |
| `{ method, args?, namesAs? }` | a product's method: GET with `names` (JSON), answering `{ name: value }` | `@frappe.whitelist(methods=["GET"])`, `@require_capability`, `readable(...)`, one grouped query (`boilerplate/cells.py`) |

Names on screen are gathered for 50 ms, at most 200 per call (`MAX_NAMES`), one call in flight per column, cached while
the list lives, shared by columns with the same source; realtime (`list_update`) and Refresh re-read keeping the old value.
Comments: `{ method: 'boilerplate.cells.comment_counts', args: { doctype } }` (v16 refuses `_comments` in `get_list`). A
costly series is precomputed into a JSON field. A text column takes a method too (words composed by the server; its
`field` is a name of the page's own like `__control`, not read from the row). Tests `cells-data`, `cell-method-source`.

### `useCellData`

The rich-cell loader of a list. The common list owns one; a `DataTable` without `cellData` makes its own. A page needs it
only to share one loader across its pieces, or to draw `Cell`s outside a table.

```ts
const cells = useCellData(() => resolved.value, () => rows.value, { doctype: 'Customer' })
cells.loadedOf(column, row)     // undefined | { state: 'loading' } | { state: 'ready', value } | { state: 'failed', error }
cells.invalidate(['CUST-0001']) // re-read; no names: all
```

Args: `columns()`, `rows()` (each with `name`), `{ doctype?, fetch? (fetchSource), realtime? (on) }`. Returns
`{ loadedOf, invalidate, store }`. Gotchas: call in setup; rows without `name` are never asked; a `todo` source without
`doctype` answers nothing.

Behind it:

- `createCellStore({ fetch, doctype?, delay = 50, max = 200, describeError? })` → `{ want, get, held, put, invalidate, invalidateDoctype, watchedDoctypes, dispose, version }`: the pure cache and batching behind `useCellData`.
- `wantAll(store, columns, rows)`: asks every server-read column for these rows.
- `fetchSource(source, names, doctype?) → Promise<Record<name, value>>`: the kit's fetcher for `count`, `todo`, `method`.
- `countFilters(['status:not:Done']) → [field, op, value][]`: a count's conditions as Frappe filters.
- `sourceOf(column) → CellSource | null`: the declared source, else the kind's (`activity` → `{ todo: true }`).
- `remoteSourceOf(column) → RemoteSource | null`: the source to load, `null` when the value is in the row.

## Changing a value where it stands

Only these cells write in a list, by one gesture, with `edit: true` (or a per-row reason): `toggle`, `favourite`
(`toggle_like`, needs only read), `rating`, `level` with `pick` (or stars), `status` with `pick`, `person` with `pick`.
One column a list, the list's `use: 'gesture'` (decision 0112 §1: two gesture columns are one too many; a list that
says `browse` reads them). Through the whole-page list's one door (`list.change`; on a `rows: 'page'` list its `change`,
else `edit.door` for a field among `edit.fields`, [above](#rows-title-leading-tone-acts)): at once, put back on
refusal; when the person may not, drawn off with the reason. On a phone they are ⋯ entries (`writeEntries`, below),
except the trailing status. The editors below are the cell registry's (0029): a page never mounts them; it declares the
column or `edit.fields`. Only `typed` values get the gray box. Tests `cell-editors`, `cells-writes`.

**One picker per field type, everywhere** ([decision 0070](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0070-un-tipo-un-modo-di-sceglierlo.md)):
a Select, a status, a level, a Link, a Dynamic Link and a person are `ChoicePick`; a date is `DatePick` — in a table's cell,
on a record's page (`EditField`, `LinkField`), in the Sheet (`PickEditor`), in a form and a row's pop-up (`GridField`),
in «Edit…» and in a filter. Their values come from the list's declaration (`columnChoices`, `fieldChoices`), a Link's
search is `linkSearch`/`columnSearch`. A Datetime is typed by parts (`DateField` + `TimeField`, kit-forms.md). Never a `Select`, a `Combobox`, a `DatePicker` or a `Dropdown` of values of one's
own for a field's value.

### `ChoicePick`

The one picker of a value chosen from a list: frappe-ui's `Combobox` in button mode (search on top, each value drawn as
everywhere by `ValueFace`, the current one ticked, «—» last where it may be emptied); `MultiSelect` with the same rows
for several values (`multiple`); a bottom sheet on a phone for a short list (`sheet`). Where it sits decides only its
trigger (`ground`): `table` (a cell: the value as drawn, a light chevron; a status's badge carries it inside), a field's
ground (`panel`, `form`, `gray`, `filter`: the gray box of 0023), `grid` (the Sheet's cell: the list open at once, Enter
writes and goes down, Tab right, Shift+Tab left, Escape puts back).

```vue
<ChoicePick :value="row.status" :options="columnChoices(column, row)" look="status"
            :name="__('Status: {0}', [title])" @pick="(v) => write(v)" />
<ChoicePick :value="form.customer" :search="linkSearch('Customer')" ground="form" :name="__('Customer')" @pick="set" />
```

Props: `name` (required); `value` / `values` + `multiple`, `text` (the value's words when the list has not them),
`image`, `options` (`Choice[]`: `{ value, label, description?, theme?, icon?, image?, count? }`), `search(text, ask?)`
(`ChoiceSearch`; `ask.start` for «Show more»), `doctype` (a link's: its recents lead the list, its title is read when
no `text` gives it), `look: text|status|level|person` (`lookOf(kind, link)`), `ground` (`table`), `editable`, `locked`
(reason in a tooltip), `emptyable`, `required` (no «—», `aria-required`), `tabbable`, `seed`, `end`, `size: sm|md`,
`fieldSize`, `sheet`, `create(text)` + `createLabel`, `narrowed` (the field's words for what its filters keep: a gray
line at the foot), `partial` (a filter's first 200 values: a line says to search), `placeholder`, `invalid`,
`disabled`, `id`, `describedby`, `loading`, `notFound`, `history`, `width`/`height` (grid). Model `open`. Events
`pick(value | null, how: click|enter|tab|back-tab, choice)`, `update:values`, `cancel` (closed without a pick on the
`grid` ground), `history`.

**Its numbers and states** (decision 0093, `PICK` in `kit/edit/choices.ts`, never a number of one's own): up to 8
values without a search box; a search on top beyond 8, always for a link and where it may create; the server asked
250 ms after the last key, 20 rows and «Show more» for the next 20; opened without typing, up to 5 recents of the kind
lead; a filter's values the first 200. Searching keeps the last results, lighter; nothing found, the search failed
(«Try again»), narrowed and «Choose the document type first» (a Dynamic Link) stay in the list's foot, under the rows,
with «Create “…”», «Show more» and «—». Several values: chips with «+3», the list stays open, «3 chosen», «Clear».
⌘S/⌘Enter in its search reach the window's save. Default slot `{ choice, text }`: the cell's own drawing in the trigger
(a level's bars). Gotchas: on a field's ground a value without `text` asks `search(value)` once for its title (never in
a cell); `pick` does not fire for the same value except on the `grid` ground (Enter must still move).

Each value, in the trigger and in each row, is drawn by `ValueFace` ([kit-display.md](kit-display.md#valueface)), as the
cells and `StatusBadge` draw it.

### `PeoplePick`

Several people chosen in a field (signers, a team): pills with face, name and ×, then «Add a person» («Choose a
person» when none) opening a `Combobox` of those not chosen. The plural of `ChoicePick`'s person, for a form or window. Never a `MultiSelect` of ids.

```vue
<PeoplePick v-model="step.people" :people="team" :label="__('The people who sign')" :error="errors.people" />
```

Props: `people` (required, everyone who may be chosen), `label` (`''`; the group's name), `error` (`null`), `disabled`
(`false`: pills only). Model `string[]` (ids in order; added last). No slots, no other events. Everyone chosen: no
button. An id `people` no longer holds keeps a pill named by its id (`peoplePicked`, below). No loading state
or server search: the page reads the people first. Live: `kit/files/control/RouteDialog.vue`. Gotchas: keep `people` holding everyone the model may name; do not wrap it in a
`FormControl` (it draws its label and error); it checks no count (the form's `validate` does).

### `DatePick`

The one picker of a date: frappe-ui's `DatePicker` in the site's format (`pickerFormat()`). On a field's ground the gray
box («—» at rest on a panel); in a cell (`table`) its text with a small calendar on the row under the pointer, the picker
once open; in the Sheet (`grid`) the cell's box, open at once.

Props: `value` (`YYYY-MM-DD`), `name` (required); `text`, `ground` (`table`), `open`, `tabbable`, `seed`, `end`,
`fieldSize`, `placeholder`, `invalid`, `disabled`, `id`, `width`/`height`. Events `pick(value | null, how)` (a day
picked, or the text the picker read), `type(text, how)` (a cell: Enter or Tab on the text typed, read by the cell in the
site's format), `typing(text)`, `cancel` (Escape in a cell), `update:open`. Default slot: the cell's drawing at rest.
Gotcha: no `editable`/`locked`: the place decides whether to mount it.

Behind the pickers and the gestures:

- `editorKind({ type, kind?, options?, doctype? })` → `status | person | choice | date | check | typed` (only `typed` is a gray box).
- `lookOf(kind, link) → 'text' | 'status' | 'level' | 'person'`: how a choice's values are drawn (a Link to User is a person).
- `withCurrent(choices, value, current)`: the value held now first when the list does not hold it.
- `peopleOfSearch(rows) → PersonChoice[]`: `search_link` rows for User as people.
- `peoplePicked(all, chosen) → { chosen, left }`: behind `PeoplePick`; an unknown id is `{ value: id, label: id }`.
- `personImageKey(field)` → `__<field>_image`.
- `writesByGesture(column) → boolean`: one of the gesture kinds above.
- `writeLock(column, row, { door, canChange?, lockedReason?, selecting? })` → `null` (does not write), `{ locked: reason }` or `{ locked: null }` (may). The person's own like ignores `canChange`.
- `writeOf(column, row, next, ctx?) → CellWrite`: the kind's patch and save, else `{ patch: { [field]: next } }`.
- `writeEntries(columns, row, rules) → WriteEntry[]`: a phone row's ⋯ entries for its writing cells.
- `columnChoices(column, row?) → Choice[]`: a column's values as every picker offers them — the list's words (the kind's text, in the field's context), a status's or level's colour (`themeOfValue`), its icon; a person column's `people`. The one derivation (0070): the table's cells, the Sheet, «Edit…», `meta.ts` and the record's page read it.
- `fieldChoices(fieldInfo) → Choice[]`: the same for a field without a list (a record's page, a declared form).
- `choicesOf(column) → string[]`: a Select's options, else the `themes` keys (in memory `pick` needs one of them).
- `isPersonal(column) → boolean`: the `_liked_by` star, the person's own.

## A document's lines

`kit/grid/lines`, the engine behind `DataTable :lines` (decisions 0024, 0027, 0029; one declaration and one entry,
decision 0076 phase 2 item 9; founding rule 22). A page writes the
declaration, one `useLines` and one `<DataTable :lines>`: the table draws the conflicts above the lines, «Add line» and
the totals under them, from the declaration. Never fields in a `v-for` over `lines`/`items`, `DataTable :rows` of lines,
`EditableTable`, `DataGrid`, `LinePanel`, nor a source, an add band, totals or conflicts of the page's own
(`lines-sources.spec.ts`): each lost the phone's pop-up, the keyboard, the conflicts or the errors on the cell. **The
whole wiring on a real document** (the catalogue, `useDraft` `tables`, `useLines`, `EditBar`, the server's
`TotalsSummary` with `totals: false`, lines read-only by state): [domain.md](domain.md) §1, «The lines' wiring, whole». Live `/kit/lines`
(`?mode=row`), `pages/examples/WorkOrderForm.vue`, `complex/TimesheetEdit.vue` (row mode), `complex/InspectionReport.vue`
(at once).

**How `<DataTable :lines>` draws them** (no `columns`/`rows`; optional `label`, `row-actions`, `group-by`), everything from
the declaration:
**the conflicts above** the lines (what someone else saved while the person wrote, «Keep theirs · Keep mine» back to the
draft), **the cells**, sections with subtotals, notes, sub-lines, groups («3 of 4 done»), the table's totals row
(`totals: 'grid'`, the default), **the add band under them** («Add line» or the declaration's `add.label`, a section, a
note, the price list, a code; never while read-only, never for lines at once) and **the totals under them**
(`totals: 'vat'` or the document's own rows). `parts: { totals: false }` takes the totals away, `parts: 'bare'` the band,
the conflicts and the totals. A page never draws an «Add» or a total beside the table (`lines-sources.spec.ts`).

**A click or Enter opens the line's pop-up** (`LineDialog.vue`: every field, locked ones with why; Save writes into the
draft or the door; a sheet on a phone). The row's ⋯: Duplicate, Move up/down, Add a sub-line, `rowActions`, Delete with
Undo. A `gesture` field writes in its cell. Read-only: the reason once above. `table.focusCell(row, field)`,
`table.apply(ops, label)`.

**Typed in the row** (`defineLines({ mode: 'row' })`: a timesheet, a budget): the row mode above on the lines; sums and
computed figures are text with their why; a column no line changes has one header lock. On a phone: cards, a tap opens
the pop-up.

**Saved at once** (`useLines(decl, { rows, door })`): each cell and its line carry a mark (`LineMark`: a spinner past
300 ms, «Saved» for `SAVED_MS`, a red Retry, the cloud while it waits for the network, amber in a conflict) and the
table says «Saving…», «1 change not saved», «Saved at 10:42» above the lines; the engine is [`useLines`](#uselines)'s.

### `defineLines`

Declares a document's lines once (quote, invoice, expense report; `mode: 'row'` a timesheet): what they are, how a line
comes in, what they add up to. Not page rows (`defineList` with `rows: 'page'`). In development the console says what does
not hold together (`linesProblems(decl)`, as `defineList` does): a field named twice, a `main`, role, sub-line field, sum
or `afterSubmit` field that is no field, `totals: 'vat'` without the roles it reads, a `currency` without totals
under the lines, a `kindField` where the lines have no sections nor notes, a kind field (`kind` by default) that is
also one of their fields, an old name
(`totalsRow`, `parentField`).

```ts
// in memory, as the showcase: the page adds up. A real document's lines declare `totals: false`, an amount the server
// computes and shows its figures (domain.md §1: the server sums, never the page)
export const quoteLines = defineLines({
  key: 'quote.lines', table: 'items', label: __('Lines'), main: 'description', sections: true, notes: true,
  fields: [
    { key: 'description', label: __('Description'), type: 'text', priority: 1, required: true },
    { key: 'qty', label: __('Qty'), type: 'float', priority: 1 }, { key: 'price', label: __('Price'), type: 'currency', priority: 1 },
    { key: 'amount', label: __('Amount'), type: 'currency', priority: 1, sum: true,
      compute: (r) => roundMoney(r.qty * r.price), why: __('Calculated: quantity × price.') },
  ],
  roles: { amount: 'amount', qty: 'qty', price: 'price', vat: 'vat', code: 'code' },
  sublines: { table: 'sub_items', fields: ['description', 'qty', 'price', 'amount'], sums: { price: 'amount' } },
  totals: 'vat', currency: 'EUR',                       // under the lines: subtotal, VAT by rate, total
  add: { label: __('Add line') },                       // false: the page brings lines its own way
  locked: (row) => (row.invoice ? { word: __('Invoiced'), reason: __('Invoiced: it no longer changes.') } : null),
})
```

`LinesDeclaration`: `key`, `label`, `main`, `fields` (required); `table?` (the document's field, `items`; for lines at
once the name their errors carry), `idField?` (`line_id`: sub-lines name it, doors find a line by it), `mode?`
(`dialog|row`), `sections?`, `notes?`, `sublines?` (`{ table = 'sub_items', fields, sums? }`; **none unless declared**),
`totals?` (`'grid'` the table's totals row, the default; `'vat'` under the lines with VAT by rate, the table's row off —
only for lines in memory: a real document's figures are the server's, `false` [domain.md §1](domain.md);
`{ rows(lines) → TotalsRow[], note? }` a document's own, such as an expense report's «To reimburse»; `false`),
`currency?` (the totals under the lines), `add?` (`{ label? }` or `false`), `lineName?(row, index)`, `newLine?(kind)`,
`locked?(row)` (`{ word, reason }`), `roles?` (`amount`, `qty`, `unit`, `price`, `discount`, `vat`, `code`),
`afterSubmit?` (`{ kinds?, fields? }`), `noCopy?`, `emptyText?`, `meta?(row, text)`, `kindField?`. **A row's kind**
(`line`, `section`, `note`) exists only where the lines have `sections` or `notes`: then the kit reads it from, and writes
it on every line it adds to, `kind` — or the field `kindField` names, where the DocType's own `kind` means something else
(a day sheet's Travel or Waiting: `kindField: 'line_kind'`). Lines without sections and notes have no kinds: every row
is a line, and the kit writes no kind field at all, so a field of the lines called `kind` is the DocType's own (declare
it as any field). A sub-line's line is `parent_line`.

`LineField`: `key`, `label`, `type` (`CellType`: `data int float currency percent check select link dynamic-link date
datetime time duration rating color text html attach readonly`), `priority` (1 column, 2 folds first, 3 pop-up only)
required; `width?`, `pin?`, `align?`, `required?`, `options?`, `doctype?`, `currency?`, `precision?`, `compute?(row)`
(stored; recompute on the server), `why?`, `sum?`, `format?`, `parse?`, `validate?` (blocks Save), `warn?` (amber),
`readonly?(row)`, `aggregate?`, `kind?`, `kindOptions?`, `tags?(row)`, `open?`, `gesture?` (written at once in its cell).
`tags(row)` (`GridTag[]`: `{ label, theme?, icon?, title? }`) are words with a colour beside the value — «From
UT-2026-00042», the report a line was composed from; «Expired 12 days ago» —, the same at the desk and on the phone: in
the table after the cell's value, **the line's name too** (`main`: after the description, at most half the cell, each
cut past 12rem with its words in the tooltip), with their icon; on a card under the line's name.

Server: the lines' DocType has `line_id`, and `kind` (or the `kindField`) where it has sections or notes; sub-lines
`line_id` and `parent_line`; `validate` calls
`boilerplate.lines.check_sublines(doc, lines, sublines)`. Gotcha: it only types: a key the rows lack draws empty cells.

### `useLines`

The lines' handle `DataTable :lines` binds: one call, three ways.

```ts
// saved with the document: the draft's table (`table`, and `sublines.table`), its errors on the cells, its conflicts
// above the lines with «Keep theirs · Keep mine» back to the draft, counted by `EditBar`
const d = useDraft({ doctype: 'Quote', initial: () => quote, tables: { items: {}, sub_items: {} }, validate })
const lines = useLines(quoteLines, { draft: d, readOnly: () => reason, catalog: () => priceList })
// each cell at once, through a door (`memoryLinesDoor`, or a whitelisted method that checks the capability)
const checks = useLines(checkLines, { rows: () => report.value.checks, door, readOnly: () => reason })
// only read (a review page)
const stored = useLines(expenseLines, { rows: () => report.value.lines, readOnly: reason })
// <DataTable ref="table" :lines="lines" :label="__('Lines')" />
```

**Read-only by state.** `readOnly` takes a reason, not a boolean: return a sentence while the lines may not change (the
document was sent, approved, invoiced) and `null` while they may. The table turns to text, the add band goes, the
sentence is shown above the lines:

```ts
readOnly: () => (doc.value?.status === 'Draft' ? null
  : __('Sent on {0}: the customer has these lines. Put it back to draft to change them.', [formatDate(doc.value.sent_on)])),
```

With a `draft`, `rows` are the stored lines shown while nothing changes (read-only, nothing after submit), when the draft
may be behind them. One line locked while the rest may change is the declaration's `locked(row)` instead.

Options `draft?` (a `useDraft`), `rows?`, `door?` (`LinesDoor`), `readOnly?` (a reason or `null`), `errors?` (the page's
own, beside the draft's: `<table>.<line id>.<field>`), `catalog?` (`{ code, label, hint?, values }[]`), `can?`. Returns
`rows`, `rowOf`, `rowName`, `columns`, `fieldOf`, `readonlyOf`, `problemOf`, `lockedOf`, `subRows`, `open`, `toggle`,
`openRow(key, field?)`, `add(kind?)` (opens a new line's pop-up), `addSubline`, `addFromCatalog`, `addByCode(text)`,
`totals` (`{ subtotal, discount, vatGroups, total }`), `totalRows`, `subtotals`, `lineCount`, `conflicts`,
`keepTheirs`, `keepMine`, `adds`, `atOnce`, `markOf`, `retry(key)`, `flush()` (the writes on their way land and what
waits for the network goes: a sign-off waits for it). Gotcha: it does nothing until a `DataTable :lines` binds it.

**At once, one engine.** Lines that save at once write through the table's one engine (`useTableEdit`, the same as a
list's `edit.door`): one change after the other, the cell's and the line's mark, «Saved» for `SAVED_MS`, Retry, the
change kept on its cell while the network is away (one step of the ↶ when the person acted, none when it goes; an undo
without the network is refused; a discarded change's step does nothing) and sent when it is back. A write with no answer
in `NO_ANSWER_MS` is «not saved: the server does not answer» with Retry, and the next writes go on; a late answer still
counts. Never «Saved at» while a write is on its way. Values compare as the server's `same_value` does (`sameValue`: 5 and "5" are one, 0 is never empty).
They add and remove no lines (cells only).

### `LineMark`

**Internal**: a line's save mark for lines saved at once, drawn by `DataTable :lines` and the phone cards (the guard's
`INTERNAL`). Spinner past 300 ms, a check for 3 s, a red Retry, offline, conflict. Props `mark`, `rowKey`, `name`,
`inGrid?`; emits `retry`.

Also:

- `memoryLinesDoor({ rows, lines?, key?, me?, why?, fieldWhy?, validate?, written? })`: the kit's one door in memory (`memoryDoor`) over a page's lines, a line found by `lines.idField` (or `key`, for rows that are no document's lines: `name`). It answers as the server does (refusals; a conflict when the stored value moved since the person saw it); `behind(line, field, value, by)` simulates a colleague. For examples and tests.
- `lineMarkOf(cells, state?) → { status, text }`: conflict, error, offline, saving, saved, idle (the worst first).

## Constants

`BULK_LIMIT` 500 (a selection) · `WINDOW_CAP` 500 · `TREE_CAP` 1000 · `MAX_NAMES` 200 (a rich cell's call) · `PAGE_SIZES`
25/50/100 · `STICKY_TOP_VAR` · `LIST_KEYS`, `MODE_KEYS`, `OPERATORS` · `TONE_INK`, `TONE_EDGE`, `DOT` (import, never
re-spell). The modes' own: [kit-modes.md](kit-modes.md#constants).

## Gotchas

- An unknown `kind` draws as text and warns only in development.
- Icons written out in full (`'lucide-truck'`), never built from a variable. Badge themes: `gray blue green amber red violet`.
- `#cell-<field>` only for what no kind draws, with a comment; never a writing control.
- `Cell`, `CellField`, `cellText`, `sortRows` take resolved columns.
- A `person` or `link` cell shows the raw id unless the row carries `__<field>_name` / `<field>__title`.
- `DataTable` is controlled: an event the page does not apply changes nothing.
- The list page and a table in a page share `Column`, `Act`, `Tone`, `Leading`; the page's Table mode is `DataTable`.
- **Every write goes through `list.change` / `list.runAct`** (a table in a page: its `change` or `edit.door`), or the undo
  step is lost and a refusal may put values back.
- **Filters on unknown fields are dropped**, not errors.

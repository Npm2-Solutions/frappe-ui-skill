# Lists, cells, data, trees and moving by hand: `@/kit` in depth

Paths, pieces, live pages and decisions are NPM2's boilerplate's ([npm2-frappe-boilerplate](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate)).

**Contents**
- [Which one](#which-one)
- [The column declaration (Column)](#the-column-declaration-column)
- [The table: rows inside a page](#the-table-rows-inside-a-page)
- [Rows under rows: sub-rows](#rows-under-rows-sub-rows)
- [Widths and pins of a table's columns](#widths-and-pins-of-a-tables-columns)
- [One value: drawing a cell](#one-value-drawing-a-cell)
- [The text of a value](#the-text-of-a-value)
- [Rich cells' data: one call per column](#rich-cells-data-one-call-per-column)
- [Changing a value where it stands](#changing-a-value-where-it-stands)
- [Walking a hierarchy: the tree](#walking-a-hierarchy-the-tree)
- [People and their reports: the org chart](#people-and-their-reports-the-org-chart)
- [Choosing some of many, writing conditions](#choosing-some-of-many-writing-conditions)
- [Moving things by hand](#moving-things-by-hand)
- [The lines of a document: DataTable :lines](#the-lines-of-a-document-datatable-lines)
- [Gotchas across these folders](#gotchas-across-these-folders)

`kit/lists` (the one table), `kit/cells` (columns, kinds, texts, editors), `kit/data`, `kit/tree`, `kit/dnd`, read from
the code. Which piece for what: [kit-map.md](kit-map.md). The common list, its modes and lines: [kit-collection.md](kit-collection.md).
Founding rules 1, 22, 30, 31; decisions 0020, 0027, 0029, 0030, 0047, 0048. Live: `/kit/datatable` (`?case=row|dialog|acts|page`,
`&state=loading|empty|filtered|error|readonly|many|conflict|saving`), `/kit/cells`, `/kit/data`, `/kit/tree`, `/kit/lines`.

## Which one

| Ask | Use |
|---|---|
| A list page of one kind of records | `CollectionPage` + `useCollection(defineCollection(...))` ([kit-collection.md](kit-collection.md)) |
| A document's lines (quote, invoice, timesheet) | `DataTable :lines` ([below](#the-lines-of-a-document-datatable-lines)) |
| Rows inside a page a person changes | [`defineTable`](#definetable)`({ edit: { mode: 'row' \| 'dialog' } })` + `<DataTable v-bind>` (0029) |
| A list inside a page (a record's tab) with search, filters, modes | `defineTable({ head, modes, window, edit, acts })` + `<DataTable v-bind :rows>` (0030) |
| A few rows, or rows that are not records | `DataTable :columns :rows` |
| A short list to scan, no headers | `DataTable look="feed"` |
| A row that opens into rows under it | `subRows` ([below](#rows-under-rows-sub-rows)); a draggable hierarchy: the `tree` mode or [`TreeView`](#treeview) |
| People and their reports | [`OrgChart`](#orgchart) |
| Some items and their order | [`PickList`](#picklist) (no order: `MultiSelect`) |
| Nested and/or conditions | [`FilterBuilder`](#filterbuilder) |

Gone, never recreate (guard specs fail on them): `FeedList`, `SelectionBar`, `ListFooter`, `BulkAction`, `TableColumn`,
`CellValue`, `DocListView`, `useDocList`, `usePagedDocList`, `EditableTable`, `RowDialog`, `ColumnSettings`, `Pagination`,
`TreeTable`, `expandable`, `FilterBar`. The Excel-like `DataGrid` is no piece of a page: it is the common list's Sheet
mode, `{ kind: 'sheet' }` (decision 0068, [kit-collection.md](kit-collection.md#sheetmode)).

---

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
| `kind`, `options` | the drawing (from the field: [`kindOfField`](#kindoffield)) and its options |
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
| `person` | Link to User, `owner`, `modified_by` | `pick`, `people`, `emptyable` | 10rem · 2, name from `__<field>_name` |
| `people` | `_assign`, Table MultiSelect of User | `max` (3) | 7rem · 2 · graphic |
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

Never draw a value by hand in a `#cell-` slot: add a kind ([`registerCellKind`](#registercellkind)).

### Rows: title, leading, tone, acts

```ts
const acts: Act[] = [
  { key: 'dup', label: __('Duplicate'), icon: 'lucide-copy', on: 'row', primary: true, run: duplicate },
  { key: 'done', label: __('Mark done'), patch: { status: 'Done' } },
  { key: 'del', label: __('Delete'), theme: 'red', delete: true, run: remove },   // always confirmed
]
const tone = (row): Tone | null => (row.late ? { tone: 'danger', label: __('Late') } : null)
const leading: Leading = { kind: 'avatar', field: 'customer_name', image: 'logo', shape: 'square' }
```

- `titleOf(row)` (default the first column), `subtitleOf(row)`.
- `Leading`: `kind: avatar|image|icon`, `field`, `icons`, `iconField`, `image`, `shape: circle|square` (square).
- `Tone`: `danger|warning|success` draw a 2 px edge; `muted` grays the row; `bold` the title. `label` is said to readers.
  Never an edge that repeats a status column (`toneProblems`). Classes `TONE_INK`, `TONE_EDGE`, `DOT`: import, never re-spell.
- `Act`: `key`, `label`, `icon`, `theme: gray|red`, `on: row|selection|both` (both), `primary` (shown in the row; the
  rest in ⋯), `can`, `visible(row)`, `confirm(rows)`, `patch` (through `change`), `delete` (asks), `run(names)`, `to(row)`.
  No «Open»/«Edit»/«View» act: the title is the link. A `patch` writing a `bulkEdit` field is row-only.

---

## The table: rows inside a page

### `DataTable`

The kit's one flat table: rows inside a page, a feed (`look="feed"`), rows changed in place (`edit`), a list inside a page
with the list's band (`head`), a document's lines (`:lines`); the common list's Table mode is this table. Not a list
page (`CollectionPage`); never `frappe-ui/list` or `<table>` in a page (founding rule 30). It does not fetch.

```vue
<DataTable :columns="[{ field: 'subject' }, { field: 'status' }]" :rows="orders"
           :row-route="(o) => ({ name: 'Order', params: { name: o.name } })" />
<DataTable v-bind="table" :rows="docs" :groups="groups" v-model:selection="chosen" />  <!-- table = defineTable({...}) -->
```

**Props** (generic over `T`):

| Prop | What it does (default) |
|---|---|
| `columns`, `rows`, `rowKey` (`name`), `fields` | the first non-`handle` column is the title; `fields` gives kinds |
| `rowRoute(row)` | the row is a real link |
| `titleOf`, `subtitleOf`, `leading`, `tone`, `acts` | [rows](#rows-title-leading-tone-acts) |
| `runAct(act, names)` | who runs acts (the list passes its own) |
| `change(row, patch, write?)` | the one door for gesture writes: at once, put back on `false`, a throw is a toast |
| `canChange` (`true`), `lockedReason(row)` | cells off with why |
| `doctype` | the rows' DocType (to-dos, the star) |
| `cellData`, `serverTotals` | the list's loader ([`useCellData`](#usecelldata)); totals over every match |
| `look` (`table\|feed`), `density` (`comfortable\|compact`), `phone`, `fold` | looks; `phone` default below `sm` or under 560 px of own room |
| `groups` | `{ value, label, count, rows, open?, more?, loading?, error? }[]` |
| `sortRows` (`true`; `false` when the server sorted), `banner` (`true`) | |
| `stickyTop`, `stickyHeader` (`true`), `maxHeight`, `rowHeight` | a box with its own scroll only when wanted |
| `loading`, `error`, `emptyTitle`, `emptyDescription`, `emptyIcon`, `emptyNone` | states |
| `selectable`, `bulkEdit`, `pageSize` (`25\|50\|100`) | boxes; «Edit…» fields; pages in memory |
| `resizable`, `pinnable`, `storageKey` | [widths and pins](#widths-and-pins-of-a-tables-columns) |
| `subRows`, `rowOpen(row)` | [sub-rows](#rows-under-rows-sub-rows); the page's pop-up |
| `lines`, `label`, `rowActions`, `groupBy` | [a document's lines](#the-lines-of-a-document-datatable-lines) |
| `edit` | how rows change ([`defineTable`](#definetable)) |
| `filterable`, `filterInfo`, `filterValues`, `filterChips` (`true`) | funnels per header, chips above |
| `tableKey`, `chooser` | the person's columns kept on the server; «Columns» without a key |
| `head`, `modes`, `window`, `preview` | the list's band; other modes; the row's window; popup with «Open the page» |
| `parts` | the pieces taken away, the common list's key ([`partsOf`](kit-collection.md#partsof)): `{ totals: false }`, `{ peek: false }`, `'bare'` |

**Models** `sort`, `selection`, `selecting` (phone), `columnSizing`, `columnPinning`, `expanded`, `filters`, `page`,
`search`, `mode`. **Events** `folded`, `toggleGroup`, `moreInGroup`, `act(act, names)`, `retry`. **Slots**
`#cell-<field>` (escape hatch, say why), `#window-<key>` (`#window-fields`: a declared form), `#more`, `#empty`,
`#footer`. **Exposed** `resetWidths`, `fit(column)`, `focusCell(row, field)`, `apply(ops, label)`, `writeRow(key, values,
seen?)` (a page's own act, one ↶ step), `addRow(place?)` (a page's own «Add ▾»).

**A click opens** one thing (`windowProblems` refuses two): `rowRoute`, `window`, `rowOpen`, else in a page (with `head`
or `edit`) the kit's popup; `parts: { peek: false }` nothing.

**How rows change** (`edit.mode`): none; `'row'` typed in the row; `'dialog'` the row's popup.
- Row mode: a plain list at rest; the hovered or focused row shows text cells as gray boxes and other values with their
  editor. Click, Enter, F2 or a key edits; Tab across rows; Enter writes and goes down; Escape puts back; arrows
  (`role="grid"`); Mod+Z undo. A locked cell says why on hover, focus or click. Lock once per column header
  (`TableField.locked`) or row (`edit.locked`); computed columns take `why`; `editable → { blank }` draws an empty cell;
  `TableField.check`, `TableField.more` (Alt+Enter, `#more`). The ⤢ opens the popup only for fields no column shows.
- Saving: `edit.door` (`LinesDoor`) writes each change at once with the value seen; marks saving/saved/refused/offline/
  conflict («Keep theirs · Keep mine»). Without a door, into the rows (the page's draft and Save). One ↶ per change.
  Quick acts: Duplicate, «Add a sub-row», Delete with Undo, «Edit…» on a selection, «Add …» (`edit.add` + `insert`).

**`head`**: `search` (the fields it reads; the title's by default), `searchLabel`, `quick` (fields or `{ field, label?, options: [{ value, label, match?, count? }] }`),
`rows: memory|server` (server: the page reads `v-model:filters`/`search`, gives `count` and `total`), `total`,
`address` (prefix of `q`, `f`, `mode`; `false` in a dialog), `noun(n)`.
**`modes`**: `{ kind: 'table' }` first, then `calendar`, `timeline` or `board` ([kit-collection.md](kit-collection.md));
a drag writes through `edit.door`.
**`window`**: `title(row)`, `subtitle(row)`, `sections: [{ key, label?, text?, columns?, filled?, wide?, fields?, side?,
visible? }]` (`fields` written at once through `edit.door`; `filled`: only the values the row has, no line of «—»;
`side`: what the row is seen as — its file, its photo — beside the other parts from `md` up, first on the phone; one part
at most), `related: { label, load, columns, acts, noun, empty, limit }`, `pager` (J/K), `size` (`2xl`; `4xl` with
related; `3xl` with a `side` part).

**`parts`** (decision 0071, [`partsOf`](kit-collection.md#partsof)): `false` takes a piece of the head (`search`,
`quickFilters`, `filter`, `count`, `display` and its tools `columns`, `select`) or of the table (`headerSort`,
`headerMenu`, `resize`, `funnels`, `pager`, `selection`, `totals`, `peek`) away, with the state it holds (the words and
conditions in the address, the person's columns, widths, pins and page size are ignored). `'bare'`: headers and rows, no
`head`. `true` turns nothing on: boxes still need `selectable`, pages `pageSize`, funnels `filterable`, the chooser
`tableKey` or `chooser`, «Add a row» `edit.add`, the mode switch a second mode. A band with nothing left is not drawn.
Never rows hidden in silence: without pages a table in memory shows every row; server rows (`head.rows: 'server'`) with no
count in view say «50 of 220» under the table. Gone (use `parts`): `head.search: false`, `head.filter`, `window: false`,
the `totals` prop.

```ts
defineTable({ tableKey: 'job.parts', columns, head: { noun }, parts: { quickFilters: false, filter: false, columns: false } })
defineTable({ columns, parts: 'bare' })   // the headers and the rows
```

**Room** (0030): one scroll with the page; the header sticks; columns fold by priority (never the title, a 1, a total, or
one the person touched), their values on the title's second line; the foot (totals, bar, pages) holds the window's bottom.

**States it draws** (never the page's own): loading, error with Retry, filtered to nothing («Clear filters»), empty
(first use shows «Add …»), read-only once above, locks, save marks, a group or rich cell loading or failed.

**Phone**: each row a card: leading, title, second line, one trailing thing (status, level, `phone: 'trailing'`, a
priority-1 figure), three meta texts, ⋯ into an `ActionSheet` (writing cells become entries). Never another component.

**Guards**: `kit-rules.spec.ts` (no `<table>`, table roles, `frappe-ui/list` in a page), `one-way.spec.ts`,
`one-way-sources.spec.ts`, `lines-sources`, `sub-rows-sources`, `table-head-sources`; dev warnings `noiseProblems` (per
row ≤ 1 mark, 2 graphics, 1 control, 1 act; ≤ 7 columns beside the title at 1280 px), `toneProblems`,
[`tableProblems`](#tableproblems). **Live** `/kit/datatable` (`pages/kit/datatable/`), `pages/notes/RecentNotes.vue`.

**Gotchas**: a column without `field` draws nothing. `delete: true` only asks. A `patch` act needs `change`. Server-sorted
rows with `sortRows` on are re-sorted. `head.rows: 'server'` never calls `match`. `edit.add` needs `edit.insert`. The
phone switch follows the table's own width. Text, numbers and dates are typed only in row mode or a popup.

### `defineList`

One list, one declaration (decision 0073, founding rule 22): the same words whether the list is a whole page or a table
inside a page; only where the rows come from changes. A DocType's list (`doctype`) returns what `useCollection` reads; a
page's (`rows: 'page'`) returns the props `<DataTable v-bind>` reads, with the rows, `loading` and `error` passed live.
Neighbours: `defineCollection` and `defineTable`, its old names (they still work while pages move); `defineLines` for a
document's lines.

```ts
import { defineList } from '@/kit'

// a whole page
const list = useCollection(defineList({
  key: 'instruments', doctype: 'Boilerplate Instrument', title: __('Instruments'),
  columns: [{ field: 'title' }, { field: 'maker' }],
  archive: { filters: ['disabled:is:1'], label: __('Show the ones out of use') }, // no queues: no work to sort
  empty: { firstUse: __('No instruments yet'), none: __('No instruments match these filters') },
}))
// <CollectionPage :list="list" />

// inside a page
const steps = defineList<Row>({
  key: 'settings.members.first-steps', rows: 'page',
  columns, rowKey: 'id', titleOf: (r) => r.name, acts,
  empty: { firstUse: __('No members yet.') },
})
// <DataTable v-bind="steps" :rows="rows" />
```

Words for both: `key`, `columns`, `open` (a route, or `{ run(row) }` for the page's own act), `window`, `titleOf`,
`subtitleOf`, `leading`, `tone`, `searchFields`, `quickFilters`, `filterFields` (`true`: every field), `sort`, `acts`,
`bulkEdit`, `empty` (`firstUse`, `firstUseText`, `whoCreates`, `none`), `subRows`, `parts`, `modes` (default the table).
A DocType's adds the common list's keys (`doctype`, `title`, `queues`, `record`, `peek`, `create`, `readOnly`,
`canChange`, `export`, `import`, `source`…). A page's adds `rowKey`, `doctype` (the fields' kinds), `edit` (as `defineTable`'s), `readOnly`, `pageSize`, `searchLabel`
(the search's word), `noun` (the count's: «12 work orders»), `look` (`'feed'`), `layout` (`stickyTop`, `stickyHeader`,
`maxHeight`, `fold`, `label`), `empty.icon`. Groups of a page's own rows: `groupRows: { by(row), label(value, rows), order?, noneLast?, from? }` (the table builds,
counts, opens and closes them), or `groupChoices: [{ key, label, grouping }]` when the person picks the grouping in
«Display › Group by» (kept in the address; «No groups» too). Never `TableGroup`s built by hand. Rows read from the server with their band (`rows: 'server'`, `total`,
`address`) still pass `head` as a prop.

Queues (decision 0074): `queues` are the list's work queues, the only tabs over it. **Not required**: only where the list
really has work to sort (to do, to approve, late), else none and no tab row; most lists have none. At most 4, each with
`empty` (its words when empty), `tone: 'red'` only for a delay; «All» is the kit's, last. A kind of record is a quick
filter, the archive is `archive: { filters, label }` (a switch, off by default), a person's filters are «Saved ▾»; a
queue's conditions are the queue's, never counted in «Filter». A tab never changes page.

What comes by itself (decision 0073 §5): the boxes to choose rows where an act is on the selection (`on: 'selection'` or
`'both'`) or `bulkEdit` is set; «Filter» and the funnels with `filterFields`; the pages with `pageSize`; the column chooser,
with the person's columns kept under `key`, where the table has its band (search, quick filters) or columns hidden by
default. `parts` takes any of them away.

Gotchas: a page list's declaration is the table's props, so a page passes nothing else but `rows`, `loading`, `error`, its
events and slots (`v-bind` first). The old names (`views`, `tableKey`, `rowRoute`, `rowOpen`, `filterable`, `emptyTitle`,
`emptyNone`, `selectable`, `chooser`…) still work and the console says, once per list, the word to use instead
(`oldNames`). Declared inside a `computed` (words that change with the page's state) it is rebuilt with it.

### `defineTable`

Declares a page's table once for `<DataTable v-bind>` (0029, founding rule 22), in a `.ts` factory. Not the common list
(`defineCollection`), not lines (`defineLines`). Keys: the `DataTable` props (`columns` required). Returns the declaration;
logs [`tableProblems`](#tableproblems) in development.

```ts
const prices = defineTable<Price>({
  tableKey: 'shop.prices',
  columns: [{ field: 'item' }, { field: 'price', kind: 'currency' }, { field: 'status' }],
  edit: { mode: 'row', fields: ['price'], editable: (p) => (p.contract ? __('Set by the contract.') : true), door },
})
```

`edit`: `mode`, `fields` (column names, or `TableField`s), `editable(row, field)` (`true`, a reason, `{ blank }`),
`locked(row)`, `readOnly`, `door`, `errors(row, field)`, `title(row)`, `what` («the price»), `add: { label, values? }`,
`insert(values, place) → key`, `remove(keys) → restore` (throw to refuse), `subRow: { label, values?(parent) }`,
`duplicate: { skip? } | false`. `TableField`: `field`, `label`, `type`, `options`, `doctype`, `required`, `currency`,
`precision`, `validate`, `wide`, `dialogOnly`, `check: { on }`, `more(row)`, `locked`.

Gotchas: it changes nothing at run time (a reported problem still renders). A field naming no column lives only in the
popup (with `window`, put it in a section). Row mode needs one column field that is not `dialogOnly`.

### `tableProblems`
`tableProblems(decl) → string[]`, pure: an act named «Open»/«Edit»/«View»/«Details»; two `primary`; «Edit…» on a field not
in `edit.fields`; a row mode changing no column or typing a linked title; `add`/`subRow` without `insert`; head and mode
problems; [`tablePartsProblems`](#tablepartsproblems); [`windowProblems`](#windowproblems). Use it in a product's tests.

### `tablePartsProblems`
`tablePartsProblems(decl) → string[]`, pure (decision 0071): a piece asked for and taken away by `parts` — `head.search`
with `search: false`, `head.quick` with `quickFilters: false`, `filterable` with `funnels: false`, `selectable`,
`bulkEdit` or a selection act with `selection: false`, `pageSize` with `pager: false`, `chooser` with `columns: false`,
`pinnable` with `headerMenu: false`, `resizable` with `resize: false`, `edit.add` with `'bare'`, two modes with `'bare'`;
funnels kept while a table with a head takes «Filter» away; a head on rows in memory whose band has no piece left.
`defineTable` logs it in development, and `DataTable` itself when it is given `parts` (once per table and problem).

### `windowProblems`
`windowProblems(decl) → string[]`: `window` with `rowOpen` or `rowRoute`; an empty window; a duplicated section key; a
written field not in `edit.fields`; a changing field shown as a value; a popup-only field missing; related without columns.

### `TablePager`

The pages under rows: «1–50 of 1,284», rows per page, ‹ 1 2 … ›; «‹ 1 of 26 ›» on a phone. Drawn by `DataTable`
(`pageSize`) and the list; a report's footer too. Not appending rows ([`ListCount`](#listcount)).

```vue
<TablePager v-model:page="page" :total="count" :size="size" :capped="over" @size="(n) => (size = n)" />
```

Props `total`, `size` (required; nothing at 0), `capped` («of 10,000+»), `phone`, `sizes` (`true`), `counting`. Model
`page`. Event `size(n)`. Gotcha: sizes are 25/50/100 (`PAGE_SIZES`).

### `ListCount`

The count under rows that do not page: «50 of 10,000+», counting, failed with Retry, «Load more». Not pages.

```vue
<ListCount :text="__('{0} of {1}', [formatNumber(n), formatNumber(total)])" :more="hasMore" @more="loadMore" />
```

Props `text` (required, translated), `counting`, `failed`, `more`, `loadingMore`. Events `more`, `retry`. `role="status"`.

---

## Rows under rows: sub-rows

The one way a row opens into rows under it (0027), in every table: `<DataTable :sub-rows>`, `defineTable({ subRows })`,
`defineCollection({ subRows })`, a document's sub-lines. `kit/lists/subRows.ts`.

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
row adds only the table's own rows. Related: `SubTable.vue`, read once, with skeleton, error and Retry, `empty`. Phone:
«3 parts ▾» opens sub-cards. Memory filters keep a matching child's parent (gray).

Guard `sub-rows-sources.spec.ts`: no `TreeTable`, `expandable`, or nested rows drawn by hand (`v-for` over `children`,
`sub_items`…). Live `/kit/data`, `pages/examples/complex/BomTree.vue`. Gotchas: `sums` replace a parent's value only
when it has children; a row met twice is drawn once (the second place silently dropped).

### `flattenSubRows`
`flattenSubRows(rows, { of, keyOf, open, order? }) → FlatSubRow[]` (`{ row, key, depth, parent, count, open }`): rows as
drawn, depth first. For a kit piece; a page never walks `children` itself.

### `subRowSums`
`subRowSums(rows, of, keyOf, sums) → Map<key, Record<field, number | null>>`: each parent's summed fields; an empty child
is left out; leaves are not in the map.

### `toggleOpen`
`toggleOpen(open, key, show?) → string[]`: the open keys after toggling one (`show` forces it).

---

## Widths and pins of a table's columns

`DataTable` with `resizable`, `pinnable`, `storage-key`, `v-model:column-sizing`, `v-model:column-pinning`, a column's
`pin`, `minWidth`, `maxWidth`, `resizable: false`, `pinnable: false`. Handle: drag, or ←/→ by 8 px (Shift 32), Home/End,
Enter or double-click fits. Left pins first in pin order, then the rest, then right pins. Pure geometry in
`kit/lists/columnSizing.ts` (`kit-data.spec.ts`); a page uses the props. No virtual rows. **On by default** wherever the
table keeps the person's columns: a `tableKey` or `chooser` table, and the common list's Table (its widths and pins with
the person's list preferences); elsewhere only with `resizable` / `pinnable`. `parts.resize` / `parts.headerMenu` take
them away. The menu holds pin, fit and reset width only, in the Sheet too: order and columns live in «Display» (0025 D6).

### `fitWidth`
`fitWidth(measured, min = 64, max = 640) → number`: the width showing the widest cell whole.

### `stepWidth`
`stepWidth(width, key, shift, min?, max?) → number | null`: one key on a resize handle.

### `setPin`
`setPin(pinning, key, side: 'left' | 'right' | null) → TablePinning`.

### `orderColumns`
`orderColumns(keys, pinning) → string[]`: left pins, the rest, right pins.

### `pinOffsets`
`pinOffsets(tracks, { gap, insetStart, insetEnd }) → { left, right, lastLeft, firstRight }`: sticky offsets and the pins
that draw the shadow edge.

### `readSizing`
`readSizing(storage, tableKey, known?) → Record<field, px>`: kept widths; `{}` when none or storage refused. Never throws.

### `writeSizing`
`writeSizing(storage, tableKey, sizes) → boolean`: `false` when storage refused.

### `sizingStorageKey`
`sizingStorageKey(tableKey)` → `kit-data-table:<tableKey>:widths`.

---

## One value: drawing a cell

### `Cell`

One value drawn by its column's kind on any surface. A page writes a `Column`; it mounts `Cell` only in a piece of its own
(a custom card), never a formatter of its own. A label and value: `CellField`.

```vue
<Cell :column="resolveColumn({ field: 'amount', kind: 'currency' }, fields)" :row="row" surface="card" :loaded="cells.loadedOf(col, row)" />
```

Props: `column` (resolved), `row` (required); `surface` (`table|card|phone|field|grid`), `density`, `loaded`
(`{ state: loading|ready|failed, value?, error? }`), `write(next)`, `locked`, `rowTone`, `rowTitle`, `purpose`. Empty is
«—» («Empty» to readers), never an invented zero; a server-read value shows a skeleton, then «—» with «Could not be read».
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

### `cellKind`
`cellKind(name)`: the registered kind; unknown → `text` with a dev warning.

### `isCellKind`
`isCellKind(name) → boolean`: is it registered.

### `kindOfField`
`kindOfField(field: FieldInfo) → kind`: the one place that decides a field's look. `name` code; `owner`/`modified_by`
person; `creation`/`modified` relative; `_assign` people; `_user_tags` tags; `_liked_by` favourite; `_comments` json; Data
with Email/Phone/URL; Select `status` → status, other Selects text; Link to User → person, other Links link; Table
MultiSelect of User → people, else tags; long texts longtext; numbers, Currency, Percent, dates, Duration, Check, Rating;
Color colour; Attach Image/Signature image; Attach file; JSON/Code json; Geolocation location; Barcode code; else text.

### `resolveColumns`
`resolveColumns(columns, fields?, rows?) → ResolvedColumn[]`: declaration + DocType fields → columns ready to draw (label,
kind, merged options, width, align, priority, sortable, phone, `fieldtype`, `choices`, `link`, `writable`). `rows` lets an
in-memory column find out it holds numbers. `Cell`, `cellText`, `sortRows` take resolved columns.

### `resolveColumn`
`resolveColumn(column, fields?, rows?) → ResolvedColumn`: the same for one column.

### `fieldsToRead`
`fieldsToRead(columns) → string[]`: the fields a page must fetch for its columns (plus a currency field, a person's name).

---

## The text of a value

One text per value for the screen, a copy, an export, a reader, the search; never format a list's value yourself.
Purposes: `display` («—» when empty), `copy`/`export` (site's date format, nothing when empty, «1h 30m», ratings as
numbers: texts that read back), `aria` («Empty», «4 out of 5»), `search`. Tests `cells-text`, `cells-kinds`.

### `textContext`
`textContext(ctx?) → TextContext`: `purpose` (`display`), `locale`, `timeZone`, `today`, `now`, `loaded`, `field`.

### `cellValue`
`cellValue(column, row, loaded?)`: the computed value, the loader's, a `{ field }` source's, else the row's field.

### `cellText`
`cellText(column, row, ctx?) → string`: a cell's text; `Column.text` wins. `cellText(c, r, { purpose: 'export' })` →
«24-11-2026».

### `valueText`
`valueText(column, value, row, ctx) → string`: the text of a value apart from its row (a total). `ctx` complete.

### `cellDescribe`
`cellDescribe(column, row, ctx?) → string`: a sentence for a reader («Rising from 3 to 7 over 8 weeks»).

### `phoneText`
`phoneText(column, row, ctx?) → string`: the words in a phone row's meta; a ticked check says its column's name.

### `isEmptyCell`
`isEmptyCell(column, row, loaded?) → boolean`: nothing to show; a counter with nothing is 0, not empty.

### `compareRows`
`compareRows(column, a, b) → number`: empty last, the kind's `compare`, else numeric collation.

### `sortRows`
`sortRows(rows, column, direction = 'asc')`: a new array, empties at the bottom. `DataTable` sorts by `v-model:sort`.

### `personNameKey`
`personNameKey(field)` → `__<field>_name`: a person's name beside the id; rows a page builds must carry it.

### `linkTitleKey`
`linkTitleKey(field)` → `<field>__title`: a linked record's title; without it the cell shows the name.

### `themeOfValue`
`themeOfValue(value, themes?) → Theme`: the column's map, else the app's status words. A page never computes a badge
theme (`StatusBadge`).

### `starsOf`
`starsOf(value, stars = 5, count = false) → number | null`: stars to the half (Frappe keeps 0.6 = 3 of 5).

### `ratingValue`
`ratingValue(stars, of = 5) → number`: 3 of 5 → 0.6. Never `stars / 5` by hand.

### `isFavourite`
`isFavourite(value, row, field?) → boolean`: liked by the reader (`_liked_by`) or a shared Check.

### `likedWith`
`likedWith(value, add, user?) → string`: `_liked_by` with the person added or removed, as `toggle_like` writes it.

### `counterText`
`counterText(n, options) → string`: `zero`, else `one`/`other` with `{0}`; already translated.

### `countOf`
`countOf(value) → number | null`: a number, or a list's length (`_comments`).

---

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

### `createCellStore`
`createCellStore({ fetch, doctype?, delay = 50, max = 200, describeError? })` → `{ want, get, held, put, invalidate,
invalidateDoctype, watchedDoctypes, dispose, version }`: the pure cache and batching behind `useCellData`.

### `wantAll`
`wantAll(store, columns, rows)`: asks every server-read column for these rows.

### `fetchSource`
`fetchSource(source, names, doctype?) → Promise<Record<name, value>>`: the kit's fetcher for `count`, `todo`, `method`.

### `countFilters`
`countFilters(['status:not:Done']) → [field, op, value][]`: a count's conditions as Frappe filters.

### `sourceOf`
`sourceOf(column) → CellSource | null`: the declared source, else the kind's (`activity` → `{ todo: true }`).

### `remoteSourceOf`
`remoteSourceOf(column) → RemoteSource | null`: the source to load, `null` when the value is in the row.

---

## Changing a value where it stands

Only these cells write in a list, by one gesture, with `edit: true` (or a per-row reason): `toggle`, `favourite`
(`toggle_like`, needs only read), `rating`, `level` with `pick` (or stars), `status` with `pick`, `person` with `pick`.
Through the one door (`list.change`, `DataTable :change`): at once, put back on refusal; when the person may not, drawn
off with the reason. On a phone they are ⋯ entries ([`writeEntries`](#writeentries)),
except the trailing status. The editors below are the cell registry's (0029): a page never mounts them; it declares the
column or `edit.fields`. Only `typed` values get the gray box. Tests `cell-editors`, `cells-writes`.

**One picker per field type, everywhere** ([decision 0070](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0070-un-tipo-un-modo-di-sceglierlo.md)):
a Select, a status, a level, a Link, a Dynamic Link and a person are `ChoicePick`; a date is `DatePick` — in a table's cell,
on a record's page (`EditField`, `LinkField`), in the Sheet (`PickEditor`), in a form and a row's pop-up (`GridField`),
in «Edit…» and in a filter. Their values come from the list's declaration (`columnChoices`, `fieldChoices`), a Link's
search is `linkSearch`/`columnSearch`. Never a `Select`, a `Combobox`, a `DatePicker` or a `Dropdown` of values of one's
own for a field's value.

### `ChoicePick`

The one picker of a value chosen from a list: frappe-ui's `Combobox` in button mode (search on top, each value drawn as
everywhere by `ChoiceFace`, the current one ticked, «—» last where it may be emptied); `MultiSelect` with the same rows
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
`image`, `options` (`Choice[]`: `{ value, label, description?, theme?, icon?, image?, count? }`), `search(text)`
(250 ms), `look: text|status|level|person` (`lookOf(kind, link)`), `ground` (`table`), `editable`, `locked` (reason
in a tooltip), `emptyable`, `tabbable`, `seed`, `end`, `size: sm|md`, `fieldSize`, `sheet`, `create(text)` +
`createLabel`, `placeholder`, `invalid`, `disabled`, `id`, `describedby`, `loading`, `notFound`, `width`/`height`
(grid). Model `open`. Events `pick(value | null, how: click|enter|tab|back-tab, choice)`, `update:values`, `cancel`
(closed without a pick on the `grid` ground). Default slot `{ choice, text }`: the cell's own drawing in the trigger
(a level's bars). Gotchas: on a field's ground a value without `text` asks `search(value)` once for its title (never in
a cell); `pick` does not fire for the same value except on the `grid` ground (Enter must still move).

### `ChoiceFace`

One value of a choice as every picker draws it, in its trigger and in each row: a status its `Badge`, a level its dot and
word, a person their `Avatar` and name, else its words (and icon); empty «—» (a person's dashed face). Props `choice`
(`Choice | null`), `look`, `size: xs|sm|md`, `chevron` (a status's, inside its badge), `badgeClass`, `mark` (the mark
alone). Not a cell: a list draws a value with `Cell`; this is the picker's.

### `PeoplePick`

Several people chosen in a field (signers, a team): pills with face, name and ×, then «Add a person» («Choose a
person» when none) opening a `Combobox` of those not chosen. the plural of `ChoicePick`'s person, for a form or window. Never a `MultiSelect` of ids.

```vue
<PeoplePick v-model="step.people" :people="team" :label="__('The people who sign')" :error="errors.people" />
```

Props: `people` (required, everyone who may be chosen), `label` (`''`; the group's name), `error` (`null`), `disabled`
(`false`: pills only). Model `string[]` (ids in order; added last). No slots, no other events. Everyone chosen: no
button. An id `people` no longer holds keeps a pill named by its id ([`peoplePicked`](#peoplepicked)). No loading state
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

### `editorKind`
`editorKind({ type, kind?, options?, doctype? })` → `status | person | choice | date | check | typed` (only `typed` is a
gray box).

### `lookOf`
`lookOf(kind, link) → 'text' | 'status' | 'level' | 'person'`: how a choice's values are drawn (a Link to User is a person).

### `withCurrent`
`withCurrent(choices, value, current)`: the value held now first when the list does not hold it.

### `peopleOfSearch`
`peopleOfSearch(rows) → PersonChoice[]`: `search_link` rows for User as people.

### `peoplePicked`
`peoplePicked(all, chosen) → { chosen, left }`: behind `PeoplePick`; an unknown id is `{ value: id, label: id }`.

### `personImageKey`
`personImageKey(field)` → `__<field>_image`.

### `writesByGesture`
`writesByGesture(column) → boolean`: one of the gesture kinds above.

### `writeLock`
`writeLock(column, row, { door, canChange?, lockedReason?, selecting? })` → `null` (does not write), `{ locked: reason }`
or `{ locked: null }` (may). The person's own like ignores `canChange`.

### `writeOf`
`writeOf(column, row, next, ctx?) → CellWrite`: the kind's patch and save, else `{ patch: { [field]: next } }`.

### `writeEntries`
`writeEntries(columns, row, rules) → WriteEntry[]`: a phone row's ⋯ entries for its writing cells.

### `columnChoices`
`columnChoices(column, row?) → Choice[]`: a column's values as every picker offers them — the list's words (the kind's
text, in the field's context), a status's or level's colour (`themeOfValue`), its icon; a person column's `people`.
The one derivation (0070): the table's cells, the Sheet, «Edit…», `meta.ts` and the record's page read it.

### `fieldChoices`
`fieldChoices(fieldInfo) → Choice[]`: the same for a field without a list (a record's page, a declared form).

### `choicesOf`
`choicesOf(column) → string[]`: a Select's options, else the `themes` keys (in memory `pick` needs one of them).

### `isPersonal`
`isPersonal(column) → boolean`: the `_liked_by` star, the person's own.

---

## Walking a hierarchy: the tree

### `TreeView`

A tree a page holds itself (categories, folders, a BOM's assemblies): open, tick, move (drag, keys, «Move to…»), lazy
branches. It shows; it never fetches or saves (`nodes` in, `move` out). Built on Reka UI's tree. Not a DocType's records
(the `tree` mode draws `TreeView`), not sub-rows, not a field (`TreeSelect`), not people (`OrgChart`).

```vue
<TreeView v-model:expanded="open" v-model:selection="chosen" :nodes="nodes" :label="__('Catalogue')"
          :load-children="(n) => readChildren(n.key)" selectable movable reorder :root-label="__('Catalogue')"
          @move="(node, to) => save(node, to.parent, to.index)" />  <!-- nodes = buildTree(rows, {...}).roots -->
```

Props: `nodes`, `label` (required); `routeOf(node)` (a real link), `loadChildren(node)`, `loading`, `error`, `retry`,
`emptyText`, `selectable`, `checks: cascade|own` (cascade: tri-state parents), `movable`, `reorder`, `rootLabel`
(`false`: no new roots), `actions(node)` (`{ key, label, icon?, theme?, disabled?, run }`), `current`, `pick` (a picker,
`v-model:picked`), `phone` (drill-down), `dropTarget` (`{ key, refused? }`, files dragged over).
`TreeViewNode`: `key`, `label`, `group`, `children` (`undefined` = lazy), `icon`, `meta`, `muted`, `locked` (why it cannot
move), `lockQuiet` (no lock drawn when that is the node's nature), `dropLocked`, `disabled`, `checkable`, `data`.
Models `expanded`, `selection`, `picked`. Events `open(node)`, `move(node, { parent, index })`. Exposed `expand`,
`collapse`, `reload`, `focusRow`, `reveal`, `moving()`. States: loading, error, empty, lazy group loading or failed,
refused move. Keys: one Tab stop, arrows, typeahead, Enter opens, Space ticks, Shift+Space lifts, Enter drops, Escape
cancels; «Move to…» (Shift+F10) opens [`TreeMoveDialog`](#treemovedialog). Live `/kit/tree`.
Gotchas: `move` changes nothing until applied (`moveNode`, or save and re-read); lazy needs `children: undefined`, not
`[]`; `lockQuiet` needs `locked`; cascade ticks only loaded nodes.

### `TreeMoveDialog`

«Move to…»: a new parent picked among the groups (never the moved items or their insides; «Here now» where they are).
`TreeView` opens its own. It also picks any place in a tree (`title`, `hint`, `confirmLabel`, `moving: []`). A Documents folder: [`FolderPickDialog`](kit-domain.md#folderpickdialog).

```vue
<TreeMoveDialog v-model:open="moveOpen" :nodes="nodes" :moving="[node]" :current-parent="parentKey"
                :root-label="bom.title ?? false" :refusal="refusalFor" @pick="(parent) => move(node, { parent })" />
```

Props: `nodes`, `moving`, `currentParent`, `rootLabel` (required); `loadChildren`, `phone`, `reveal`, `refusal(parent)`,
`title` («Move “{0}” to…»), `hint` («Choose where it goes.»), `confirmLabel` («Move here»), `loading` (opens on the
skeleton). Model `open`. Event `pick(parent | null)`. A place is off, with why, when moved,
`dropLocked` or refused. Live `pages/examples/complex/BomTree.vue`.

### `buildTree`
`buildTree(rows, { keyOf, parentOf, toNode, isGroup?, compare? }) → { roots, orphans }`: an adjacency list as a tree;
cycles broken.

### `missingParents`
`missingParents(rows, parentField, known, asked?) → string[]`: parents a filtered list must still read.

### `indexTree`
`indexTree(roots, extra?) → { byKey, parentOf, childrenOf }`.

### `ancestorsOf`
`ancestorsOf(parentOf, key) → string[]`: top down to the parent.

### `descendantsOf`
`descendantsOf(index, key) → TreeViewNode[]`: loaded nodes under `key`.

### `isGroupNode`
`isGroupNode(node) → boolean`: `group`, else has `children`.

### `isInside`
`isInside(parentOf, key, ancestor) → boolean`: strictly under.

### `wouldNestInItself`
`wouldNestInItself(parentOf, moving, parent) → boolean`.

### `checkStates`
`checkStates(index, selected) → Map<key, 'checked' | 'mixed' | 'unchecked'>`: cascade boxes.

### `toggleChecked`
`toggleChecked(index, selected, key) → string[]`: a cascade click.

### `ownCheckStates`
`ownCheckStates(index, selected) → Map`: `checks: 'own'`, never mixed.

### `toggleOwn`
`toggleOwn(index, selected, key) → string[]`.

### `moveNode`
`moveNode(roots, key, { parent, index }) → TreeViewNode[]`: a moved copy; apply a `move` in memory.

### `stepInOutline`
`stepInOutline(children, parentOf, isGroup, from, direction) → { parent, index } | null`: a keyboard step when order
counts.

### `stepAmong`
`stepAmong(places, from, direction) → string | null | undefined`: a keyboard step when only the parent counts.

### `dropZone`
`dropZone(top, height, y, { before, inside, after })` → `before | inside | after | null`.

---

## People and their reports: the org chart

### `OrgChart`

People and their reports as cards, top down; a pill under a manager opens and closes the team; fitted to the width,
pans, zooms (− % + Fit, Ctrl/⌘ + wheel). Not a tree of things (`TreeView`); not a list of people (`DataTable`).

Props: `nodes` (`{ key, name, role?, image?, meta?, children?, data? }[]`), `label` (required); `routeOf`, `current`,
`loading`, `emptyText` («Nobody here yet»), `phone` (an indented list), `height` (`32rem`), `fit` (`true`). Models
`collapsed`, `zoom` (0.25–2). Event `open(node)`. Exposed `expandAll`, `collapseAll`, `fitWidth`, `zoomIn`, `zoomOut`,
`focusCard`. Keys: ↓ first report, ↑ manager, ←/→ same level, Space toggles the team. Live `/kit/data`. Gotchas: no virtual rows; a key met twice is drawn once.

### `layoutOrgChart`
`layoutOrgChart(roots, { nodeWidth, nodeHeight, gapX, gapY, collapsed? })` → nodes, segments, size, levels.

### `orgStep`
`orgStep(layout, from, direction) → key | null`: the card an arrow goes to.

### `orgRows`
`orgRows(roots, collapsed)`: the phone's list.

### `managersOf`
`managersOf(roots, fromDepth = 0) → string[]`: keys with reports.

### `clampChartZoom`
`clampChartZoom(zoom, min = 0.25, max = 2) → number`.

### `stepChartZoom`
`stepChartZoom(zoom, 1 | -1, min?, max?) → number`: ×1.25.

### `fitChartZoom`
`fitChartZoom(contentWidth, boxWidth, min?, max?) → number`: never above 1.

### `zoomAround`
`zoomAround(scroll, point, from, to) → { left, top }`: keeps the pointer's point still.

---

## Choosing some of many, writing conditions

### `PickList`

Available and Selected lists, to choose some items **and order them** (a report's columns, a team). Not choosing
without order (`MultiSelect`); not a table's columns («Columns»).

```vue
<PickList v-model="chosen" :options="fields" :available-label="__('Fields')" :selected-label="__('Exported, in order')" />
```

Props: `options` (required: `{ value, label, description?, icon?, locked? }[]`), `availableLabel`, `selectedLabel`,
`searchable` (`true`), `reorder` (`true`), `listHeight` (`18rem`), `phone`, `disabled`. Model: chosen values in order. No
events or slots. Keys: Space marks, Shift ranges, Ctrl/⌘+A, Enter sends
across, Alt+↑/↓ reorders; drag too; each move announced. Live `/kit/data`. Gotcha: a model
value with no option is dropped silently.

### `availableItems`
`availableItems(options, selected)`: not chosen, in options' order.

### `selectedItems`
`selectedItems(options, selected)`: chosen, in chosen order.

### `filterPickItems`
`filterPickItems(items, query)`: every word, accents and case folded.

### `addValues`
`addValues(selected, values, at = null) → string[]`.

### `removeValues`
`removeValues(selected, values) → string[]`.

### `moveValuesTo`
`moveValuesTo(selected, values, index) → string[]`.

### `reorderValues`
`reorderValues(selected, marked, 'up' | 'down' | 'top' | 'bottom') → string[]`.

### `canReorder`
`canReorder(selected, marked, direction) → boolean`.

### `markRange`
`markRange(order, anchor, target) → string[]`.

### `toggleMark`
`toggleMark(marked, value) → string[]`.

### `FilterBuilder`

A rule of nested and/or conditions (a saved filter, a rule's scope): Frappe's `ConditionBuilder` (`@framework/ui`) with
the kit's words, loaded lazily. Not a list's filters.

```vue
<FilterBuilder v-model="rule" doctype="ToDo" reorderable />  <!-- or :fields; toConditionExpression(rule, { fields }) -->
```

Props: `labels`; passed through `doctype`, `fields`, `operatorsForField`, `columns`, `maxDepth` (4), `newCondition`,
`readonly`, `bordered`, `reorderable`, `expression`, `fieldPrefix`, `label`, `description`, `error`, `required`. Model
`ConditionGroup | null`. Event `update:expression`. Slots `#condition`, `#condition-value`, `#group`, `#empty`,
`#condition-where`, `#condition-conjunction`, `#condition-actions`, `#add-condition`. Gotcha: it is controlled.

## Moving things by hand

`kit/dnd`: the kit's shared dragging (pointer, touch, keyboard, spoken steps), used by the board, tree, pick list,
gallery, resource timeline, folders and `handle`. A product uses it only in a piece of its own; every drag has a keyboard
way and says each step. Live `pages/examples/complex/ProjectTasks.vue`. From `@/kit` or `@/kit/dnd`.

### `usePointerDrag`

Dragging with Pointer Events: a mouse lifts after 4 px, a touch after a 250 ms hold; buttons and fields never drag; edges
auto-scroll; Escape cancels. The data does not move until drop: the consumer draws the ghost and the slot from `state`.

```ts
const drag = usePointerDrag<string, string, Spot>({
  source: (el) => (el.closest('[data-task]') as HTMLElement)?.dataset.task ?? null,
  targets: () => rowEls().map((el) => ({ key: el.dataset.row!, el })),
  onMove: ({ y, target }) => (target ? spotOver(target, y) : null),
  onDrop: ({ item }, at) => moveTo(item, at),
})   // <div @pointerdown="drag.onPointerDown">
```

Options: `source`, `targets`, `onDrop` (required); `lockedReason`, `hitTest` ([`hitTestRects`](#hittestrects)), `onMove`,
`samePreview`, `onLift`, `onCancel`, `onRefuse`, `onEnd`, `scrollers`, `settleTo`, `ignore`, `disabled`,
`mouseThreshold` (4), `touchHoldMs` (250), `driftTolerance` (8), `edge` (48), `maxSpeed`, `settleMs`. Returns `{ state,
onPointerDown, cancel }`. Pair it with [`useKeyboardMove`](#usekeyboardmove) and [`useAnnouncer`](#useannouncer).

### `hitTestRects`
`hitTestRects(targets, x, y) → DropTarget | null`: the default hit test.

### `useKeyboardMove`

The same move by keyboard: Space (or Enter) lifts, arrows move (Home/End), Enter or Space drops, Escape or Tab cancels.
The mode decides positions (`positionOf`, `step`) and what each step says.

```ts
const keys = useKeyboardMove<Task, Spot>({ positionOf: place, step: nextSpot, onDrop: (t, at) => moveTo(t.id, at),
  onLift: (t, at) => announce(moveMessages.lifted(t.title, { where: phaseTitle(at.phase) })) })
// @keydown="keys.onKeydown($event, task)"
```

Options: `positionOf`, `step`, `onDrop` (required); `lockedReason`, `refuseAt`, `same`, `onLift`, `onMove`, `onEdge`,
`onCancel`, `onRefuse`, `onNavigate` (arrows while nothing is lifted), `liftKeys` (Space, Enter; a link item lifts with
Space only), `dropKeys`. Returns `{ moving, lift, step, drop, cancel, onKeydown }`. Gotchas: modifier keys are never
ours; re-focus a re-created item in `onMove`.

### `keyCommand`
`keyCommand(event, lifted, liftKeys?, dropKeys?)` → `{ type: lift|step|navigate|drop|cancel, direction? } | null`.

### `useAnnouncer`

The app's one polite live region for moving gestures («Moved to Done, position 2 of 5»). Call it in setup so the region
exists before the first message. Returns `{ announce }`. Not for toasts or errors.

### `announce`
`announce(message)`: a translated message; said again even when repeated.

### `announcerRegion`
`announcerRegion() → HTMLElement | null`: `[data-announcer]`, `aria-live="polite"`.

### `moveMessages`

The shared sentences of a move (`Place = { where, position?, total? }`): `lifted`, `grabbed`, `moved`, `dropped`,
`unchanged`, `cancelled`, `locked`, `cannotMove`. Use them; never write new ones.

---

## The lines of a document: `DataTable :lines`

The table side of a document's lines (0027, founding rule 22); the declaration and sources are in
[kit-collection.md](kit-collection.md). `<DataTable ref="table" :lines="lines" :label="__('Lines')" />` (no `columns`/`rows`; optional `row-actions`,
`group-by`). It draws the cells, sections with subtotals, notes, sub-lines, groups
(«3 of 4 done»), a totals row unless the page has `LinesTotals`. **A click or Enter opens the line's pop-up**
(`LineDialog.vue`: every field, locked ones with why; Save writes into the draft or the door; a sheet on a phone). The row's ⋯: Duplicate, Move up/down, Add a sub-line, `rowActions`, Delete with
Undo. A `gesture` field writes in its cell. Read-only: the reason once above. `table.focusCell(row, field)`,
`table.apply(ops, label)`.

**Typed in the row** (`defineLines({ mode: 'row' })`: a timesheet, a budget): the row mode above on the lines; sums and
computed figures are text with their why; a column no line changes has one header lock; saved into the draft or at once
through `useLinesAtOnce`. On a phone: cards, a tap opens the pop-up.

Guard `lines-sources.spec.ts`: no `<DataGrid>` in a page (the list mounts it as its Sheet), no `v-for` of fields over `lines`/`items`, no `DataTable :rows` of lines, no
`EditableTable`. Live `/kit/lines`, `pages/examples/WorkOrderForm.vue`, `pages/examples/complex/TimesheetEdit.vue`.

---

## Gotchas across these folders

- An unknown `kind` draws as text and warns only in development.
- Icons written out in full (`'lucide-truck'`), never built from a variable. Badge themes: `gray blue green amber red violet`.
- `#cell-<field>` only for what no kind draws, with a comment; never a writing control.
- `Cell`, `CellField`, `cellText`, `sortRows` take resolved columns.
- A `person` or `link` cell shows the raw id unless the row carries `__<field>_name` / `<field>__title`.
- `TreeView`, `PickList`, `OrgChart`, `DataTable` are controlled: an event the page does not apply changes nothing.
- The common list shares `Column`, `Act`, `Tone`, `Leading`; its Table mode is `DataTable`.

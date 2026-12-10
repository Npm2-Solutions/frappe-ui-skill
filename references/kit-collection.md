# The common list, its modes, its Sheet and the grid's engine: `kit/collection`, `kit/modes`, `kit/grid`

Paths, pieces, live pages and decisions are NPM2's boilerplate's ([npm2-frappe-boilerplate](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate)).

**Contents**
- [The contract between the list and its modes](#the-contract-between-the-list-and-its-modes)
- [The page of a kind of records](#the-page-of-a-kind-of-records)
- [The modes](#the-modes)
- [A product's own mode](#a-products-own-mode)
- [Time helpers for a tool](#time-helpers-for-a-tool)
- [The address and the filters](#the-address-and-the-filters)
- [A document's lines](#a-documents-lines)
- [The grid's engine (internal)](#the-grids-engine-internal)
- [Constants](#constants)
- [Gotchas across the list](#gotchas-across-the-list)

Read from the code (`kit/collection`, `kit/modes`, `kit/grid`): where docs/KIT.md or docs/LISTA-E-MODI.md differ, the code
is right. Which piece for what: [kit-map.md](kit-map.md). Columns, cells, acts, `DataTable`, `TreeView`, `kit/dnd`:
[kit-lists.md](kit-lists.md); `RecordPane`, `peek`: [kit-record.md](kit-record.md); `ResourceTimeline`:
[kit-domain.md](kit-domain.md). Founding rules 1, 22, 30, 31. Live routes are under the app's base (`/boilerplate/kit/…`).

## The contract between the list and its modes

`kit/collection/types.ts`. The list owns views, query, selection, count, writes and realtime. A mode lays rows out and
turns a gesture into a patch; **it never fetches and never saves**. It gets `ModeProps` (`decl`, `rows`, `unplaced?`,
`context?` (greyed ancestors), `loading?`, `titleOf`, `routeOf`, `columnOf?`, `loadedOf?(column, row)`, `lockedReason?`,
`mayChange?`, `laneCounts?`, `range?`, `selection?` (only while choosing), `phone?`, `more?`, `modeState?`) and emits
`ModeEmits` (`change(row, patch, how?)`, `create(defaults)`, `range(from, to)`, `more(lane?)`, `update:selection`,
`update:modeState`). Its first row sticks at `var(--mode-sticky-top)`.

Rules every mode keeps (a product's too): (1) no row disappears by changing mode (`unplaced` shown in «Without …» or
«Unscheduled (N)», counted); (2) every gesture has a keyboard path (Space lifts, arrows, Enter drops, Esc cancels, each
step announced; «Move to…» / «Reschedule…» in the menu); (3) a record that cannot change says why; (4) every item is a
real link; (5) dates go through `kit/time.ts` (Datetime in the site zone in data, the person's zone on screen); (6)
phones re-lay, they do not shrink.

---

## The page of a kind of records

### `defineCollection`

The old name of [`defineList`](kit-lists.md#definelist) with `doctype` (decision 0073): write `defineList`; the keys below
are the same, with `queues` for `views` and `archive` (decision 0074). Declares a list page once: what it lists, columns,
its work queues (if any), quick filters, modes, acts, «Edit…», preview, export, import. In a `.ts` factory, never in a
`.vue` (`one-way.spec.ts` calls every `*Collection()`). Not rows in a page (`defineList` with `rows: 'page'`), not a
document's lines (`defineLines`).

```ts
export const notesCollection = (start: (defaults: Record<string, unknown>) => void) => defineList({
  key: 'notes', doctype: 'Boilerplate Note', title: __('Notes'), columns: [{ field: 'title' }, { field: 'status' }],
  // no work queues: a note done is the archive, «Pinned» a quick filter (decision 0074)
  archive: { filters: ['status:is:Done'], label: __('Show the done ones') }, quickFilters: ['pinned'],
  modes: [{ kind: 'table' }, { kind: 'board', laneField: 'status' }], record: notesRecord(),
  create: { label: __('New note'), can: 'notes.create', start }, canChange: 'notes.write', bulkEdit: ['status'],
  empty: { firstUse: __('No notes yet'), none: __('No notes match these filters') },
})
```

| Key | What it does (default) |
|---|---|
| `key`, `doctype`, `title` | required; `key` keeps the person's views and choices: stable |
| `parent` | `{ label, route }`: a trail before the title, the phone's ‹ |
| `columns` | required: `Column[]` ([kit-lists.md](kit-lists.md)) or `'auto'` (title, up to six In List View fields, `modified`) |
| `scope` | `() => string[] \| null`: **where the page stands** (`folder:is:<id>`); rows are read and created with it, but it is not the person's filter (not in Filter, the address, «Clear filters»); `null`: not known yet |
| `queues` (`views`) | the work queues, the only tabs over the list (decision 0074): `{ key, label, filters, sort?, group?, empty, tone? }[]` (`filters` as in the address). **Not required**: only where the list really has work to sort, else none and no tab row. At most 4, each with `empty`; `tone: 'red'` only for a delay. «All» is the kit's, last (a view without `filters` sets its order and group). A queue's conditions are read with the rows, never the person's filters: «Filter» does not count them. The tabs show each queue's count. A kind of record is a quick filter, the archive is `archive`, a person's filters are «Saved ▾». The console says what breaks it (`queueProblems`) |
| `archive` | `{ filters: [one condition], label }`: the rows hidden until the person turns on its switch, first in «Display» (`label`, «Show the disabled»; every mode, the phone too — the band keeps the filters); in the address as `archive=1`. A yes/no field is turned by its value (`disabled:is:1` hides with `disabled:is:0`); `is`/`not` take comma lists |
| `modes` | the first is the default (`defineList`: the table when unsaid); Feed follows `table` by itself (decision 0047) unless `{ kind: 'table', feed: false }` — then a list with one mode shows no mode switch |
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
| `create` | `{ label, can?, start(defaults) }`: the one «New …»; defaults from a lane, a slot or the filters |
| `acts` | `Act[]` on selection and/or row ([kit-lists.md](kit-lists.md)) |
| `lockedReason(row)`, `canChange`, `readOnly` | why a record does not move; who may change by gesture; the list's own reason not to change |
| `bulkEdit` | «Edit…» fields on a selection, one undo step |
| `export`, `import` | `CapabilityCheck` (`export` may be `true`); Excel/CSV (memory: CSV); import → `/import/<DocType>` |
| `pageSize` | 50 (the person picks 25/50/100) |
| `source` | records not of a DocType: [`memorySource`](#memorysource) |
| `parts` | `'bare' \| ListParts`: the pieces taken away, one by one ([`partsOf`](#partsof)); unsaid, every piece is there |

Guards `one-way.spec.ts`, `kit-rules.spec.ts`, `collection-scope.spec.ts`; `oneWayCollection` (dev) says a piece asked
for and taken away by `parts`. Live `/kit/list`, `/kit/doc/<DocType>`, `/kit/list-cases` («Pieces of the list»),
`pages/notes/collection.ts`. Gotchas: it only types (a wrong `field` draws nothing); `scope` is a function, never a
constant array nor a filter pushed into the address.

### `partsOf`

The pieces of a list, taken away one by one (decision 0071, «la lista nuda»): one key, `parts`, the same in
`defineCollection`, `defineTable` and on `DataTable` (`kit/collection/parts.ts`). `partsOf(parts) → ResolvedParts` reads
it (every key a boolean, plus `modes`, `tools`, `bare`); the kit calls it, a page only declares.

```ts
defineCollection({ ..., parts: { quickFilters: false, filter: false, columns: false } })   // no filters, no column chooser
defineCollection({ ..., parts: 'bare' })                                                // the headers and the rows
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
  `groupBy`, export `export`, a table's boxes `selectable`. Four pieces have no key, their own declaration is the one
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
- `partsProblems(parts, asked)` (dev, through `oneWayCollection` and [`tablePartsProblems`](kit-lists.md#tablepartsproblems)):
  `searchFields` with `search: false`, `quickFilters` with `quickFilters: false`, `filterFields` with `filter: false`,
  `groupBy` or `export` with `display: false`, `bulkEdit` or a selection act with `selection: false`, `window`/`peek` with
  `peek: false`, several modes with `'bare'`.
- Gone (use `parts`): `peek: false`; on a table `head.search: false`, `head.filter`, `window: false`, the `totals` prop.

Live `/kit/list-cases`, row «Pieces of the list» (every piece, no filters nor chooser, bare), in both places.

### `useCollection`

The common list's state, always with `defineCollection`, drawn by `CollectionPage`. Call once per page in `setup`.

```ts
const list = useCollection(notesCollection(startNew))   // <CollectionPage :list="list" />
function onCreated() { list.refresh() }
```

| Group | Members |
|---|---|
| Declaration | `decl`, `ready`, `setupError`, `retrySetup()`, `fields`, `labelOf`, `titleOf`, `routeOf`, `columnOf`, `lockedReason`, `mayChange`, `readOnlyWhy` |
| Address | `state`, `conditions` (the person's, never `scope`), `scoped`, `narrowed`, `summary`, `filterCount`, `sort`, `group`, `setConditions`, `setSearch`, `setSort`, `setGroup`, `clearFilters()` |
| Views | `tabs`, `activeView`, `changed`, `pressView`, `undoView`, `saveAsView`, `deleteView`, `setDefaultView` |
| Modes | `offered`, `mode`, `modeDecl`, `reader`, `setMode`, `setModeState`, `draggingActive` |
| Data | `rows`, `unplaced`, `groups`, `loading`, `error`, `total` (`{ n, over }`), `counting`, `range`, `loadMore(lane?)`, `refresh()`, `cellData`, `serverTotals` |
| Columns | `shownColumns`, `setColumns`, `page`, `setPage`, `pageSize`, `density`, `quickFields`, `setQuick` |
| Selection, writes | `selection`, `selectAll()` (≤ 500), `runAct(act, names?)`, `setOn`, `change(row, patch, opts?)`, `pageUndo`, `create(defaults?)`, `mayCreate`, `exportRows(format)` |

- `change` → `{ ok } | { ok: false, error }`: on screen at once, then `frappe.client.set_value`; a refusal puts the row
  back with the server's words; one undo step. Offline: refused at once.
- `runAct`: `to` navigates, `confirm` asks, `delete` deletes with Undo, `patch` goes through `setOn` («Done for 12 · 2
  refused»), `run` then `refresh()`.
- Readers: `page` (Table, Grid, Matrix), `lanes` (Board: 20 per lane), `window` (Calendar, Timeline, Agenda: ≤ 500, plus
  «Unscheduled» 50 at a time), `tree` (≤ 1,000 matches, then ancestors), `all` (a product mode with `reads: 'all'`, ≤ 500).
- Realtime: `list_update`, debounced, held while a mode drags or writes.

Gotchas: `create()` calls `decl.create.start` without checking `create.can` ([gotchas](#gotchas-across-the-list)).
`selectAll()` does nothing past 500 or when the count is capped.

### `CollectionPage`

The page of a kind of records: band 1 (title, the work queues as tabs with their counts if the list has queues, «“…”
changed · Undo · Save changes» for a saved filter the person changed, the one «New …»), band 2 (Search, quick filters,
modes, Filter, «Saved ▾», Sort, Columns, Display), the mode, the states, the count, the floating selection,
the preview. Every list page stands on it (0025). Not a block in a page. Each piece goes with `parts`
([`partsOf`](#partsof)); band 2 with nothing left is not drawn. The Table's headers are a table's in a page that keeps
its columns: a click sorts, the handle between two headers sets a width (drag, ←/→, double click fits), the ⋮ menu pins
left or right, fits, resets the width; widths and pins are the person's, kept with their columns on the server
(`set_list_prefs`: `widths`, `pins`), and «Reset» in Display › Columns forgets them. The menu never repeats the order or
the columns (0025 D6). In «Display» the order is the field, then its direction (as Frappe's sort selector).

```vue
<CollectionPage :list="list" :title="pageTitle" :views="!recordTabs">
  <template #intro><p class="text-p-base text-ink-gray-7">{{ __('€ 3,420 to collect') }}</p></template>
  <template v-if="recordOf" #instead><RecordDocumentList v-bind="recordOf" /></template>
</CollectionPage>
```

Props: `list` (required); `title` (where the page stands, instead of the declaration's); `views` (`true`; `false`: no
queue tabs, where the page stands inside a record with tabs of its own). Slots: `#intro` (before band 2), `#first-use` (more next steps in the first-use state),
`#empty` (with a `scope` and nothing narrowed: the page's own empty state), `#instead` (drawn in place of the list under
the same title: no band 2, mode, foot, views or «New …»), `#window-<key>`. No events.

It draws (the page draws none of it): the queues and the one menu of the queue in force («Open with this view»); «Saved
▾» (the person's filters: apply, open the list with these, rename, delete, «Save these filters…»); the states (skeletons, first use, a view empty by nature,
no results with «Clear filters», errors with Retry, read-only once above, a stale saved view, window capped); the foot
(`TablePager`, or `ListCount` with «Load more» when `parts.pager` is off); the selection bar (other modes choose from Display › «Select records»); «Edit…»; the
preview (`?peek=`); the record's ‹ 3 of 48 ›.

Phone: the shell's head; filters in a bottom sheet; modes in Display; no boxes, preview, Feed, or `phone: false` mode.

Guards `collection.spec.ts`, `one-way.spec.ts`, `kit-rules.spec.ts`. Live `/kit/list`, `pages/notes/NotesList.vue`,
`pages/examples/Pipeline.vue`. Gotchas: never wrap it in a page header, tabs or a second toolbar; a tab never changes page (decision
0074: another list is a menu entry of its section); never a filter row, pill tabs, radios or figures that repeat the queues
above it; `#empty` shows only with a `scope`; its box must
let it grow (`min-h-full`).

### `memorySource`

A list page whose records are in memory: everything the list does, answered from the records. Not rows in a page.

```ts
source: memorySource<Customer>({ records: () => db.customers, row: (c) => ({ ...c, name: c.id }),
  write: (c, patch) => Object.assign(c, patch) /* throw to refuse */, remove: drop, restore: undo }),
```

Options: `records()` (required, reactive), `row?(r)` (`name` is the key), `fields?` (`{ field, type, label?, options?,
filterable?, writable? }`), `imageField?`, `write?`, `remove?` (without it no delete), `restore?`. Views stay in the browser;
export CSV only, no import. Live `pages/examples/customers.ts`.
Gotcha: `write` must mutate the record `records()` returns.

---

## The modes

Declared in `defineCollection({ modes })` (or `defineTable({ modes })`); never mounted by a product's page. Table, Feed,
Grid and Sheet come with the list; the others are registered once in `kit/modes/register.ts` (imported by `main.ts`).

| Kind | Offered for | The gesture writes | Display | Address | Phone |
|---|---|---|---|---|---|
| `table` | always | cells with `edit` | Compact, Columns, Group by | — | the kit's cards |
| `feed` | after `table`, unless `feed: false` | — | — | — | not offered |
| `grid` | a picture or a face | — | Card data (3) | — | 1 column, 2 from 600 px |
| `sheet` | work that changes many rows and fields at once (0068) | typed, pasted, filled cells | Columns, Sort | — | not offered |
| `board` | a Select/Link with few values | lane, `rankField` | Columns by, empty lanes, Card fields | `lane`, `cards`, `empty` | a lane at a time |
| `calendar` | a Date/Datetime | start, end; create in a slot | Colour by | `cal`, `date`, `colour` | Agenda first |
| `timeline` | start and end; a resource | start, end, resource | Rows by resource | `scale`, `date`, `rows` | a list by day or resource |
| `agenda` | a Date/Datetime and whose | start, end, resource | Colour by | `cal`, `date`, `colour` | Day and Month |
| `tree` | a Link to the same DocType | parent, `rankField` | Open/Close all | — | drill-down |
| `matrix` | rows × an axis of records | a square | — | `date` (with `day`) | a card per row |

Sort is offered only where there is no header (not Calendar, Timeline, a ranked Board); Group by only in Table and Grid.
Every `*ModeDecl` also takes `module?` and `can?`.

### `TableMode`

**Internal** (`CollectionPage` mounts it for `table` and `feed`; the guard's `INTERNAL`). It is `DataTable` on the list's
rows: server sort, folding columns, groups, tones, acts, sub-rows, cells writing through `list.change`, server totals,
funnels writing `f`, the pages in its foot. Declare `{ kind: 'table' }`; never import it.

### `GridMode`

Records known by their picture or face: cards of one height. Not files (`MediaGallery`), not comparing values (`table`).

```ts
{ kind: 'grid', imageField: 'thumbnail_url', fullImageField: 'file_url', lightbox: true, cardFields: ['file_size'] }
```

`GridModeDecl`: `imageField?` (the DocType's image field), `cardFields?` (≤ 3; the record's `facts`, else the List's
columns), `initialsField?` (whose initials without a picture), `lightbox?` (`false`), `fullImageField?`. Without a picture,
initials on a colour from the name. Live
`/kit/list?mode=grid`. Gotcha: more than three `cardFields` are cut silently.

### `SheetMode`

**Declared, never imported** (`kit/collection/SheetMode.vue`, decision 0068): `CollectionPage` mounts the kit's Excel-like
`DataGrid` over the list's rows for `{ kind: 'sheet' }`, «Sheet» beside List and Feed. For work that changes **many rows
and fields at once**, each row with values of its own (a register to put in order, a control plan, a price list pasted
from a file). Not for one value to many rows (the selection's «Edit…»), nor a value at a time (`edit: true` in the List),
nor a document's lines (`DataTable :lines`). Never the first mode: the list opens on the List.

```ts
modes: [{ kind: 'table' }, { kind: 'sheet' }]
```

- **The same rows**: the page the list read, with its view, filters, search, sort and pages. The columns are the ones the
  head shows (`sheetColumns`, `kit/collection/sheet.ts`): the type from the field (typing and paste read by it), the look
  from the list's kind; a column read elsewhere (`remoteSourceOf`: a count) and the drag handle are left out.
- **The head is the list's** (`DataGrid in-list`): no grid toolbar for sort, group or columns, no column drag, one count.
  No insert, delete or move of rows; the row menu's «Open» goes to the record's page.
- **The gestures**: arrows, ranges, type to replace, paste from Excel or Google Sheets (Italian numbers read), fill down
  (handle, Ctrl+D), copy, find and replace, the Σ of the cells chosen, the sheet's own ↶ (a whole gesture at a time).
- **One door**: every cell writes with `list.change(row, patch, { quiet: true, ownUndo: true })` through
  `useListSource` (`kit/grid/sources/list.ts`), as the table's cells: `lockedReason`, refused offline, the server's
  words on the cell. `ownUndo`: no step on the page's undo (the sheet keeps its own). Before writing it reads the rows
  touched in one call (`readMany`): a value someone else changed is a conflict (who, when, «Keep theirs», «Keep mine»),
  as the list's undo (`writeBack`).
- **Read-only with why**: no `canChange` or a `readOnly` gives the list's one line above the rows and the reason in the
  cell bar; a locked record, a computed column (`value` → «This column is computed»), a standard field, a column with
  `writable: false` each say why on the cell.
- **Phone**: `phone: false`; `?mode=sheet` opens the first mode with «Sheet is shown on a computer.». The grid's phone
  cards (`kit/grid/phone`) are for the catalogue's grid only.
- **The same pickers and drawing** (decision 0070): a choice, a link and a date open the kit's one pickers on the `grid`
  ground (`PickEditor` → `ChoicePick` / `DatePick`), with the list's values (`columnChoices`) and the one Link search
  (`columnSearch`); a letter starts the search, Enter writes and goes down, Tab right, Escape puts back. A cell is drawn
  by the list's cells (a status its badge, a link its title).

Off by default: a list has List and Feed; declare the Sheet only where the product asks for it (no boilerplate list
declares it). Live `/kit/one-list?mode=sheet` (refusals with why); the grid alone on memory sources: `/kit/grid`,
`/kit/grid-editors`. Gotchas: a page never mounts `<DataGrid>` (`lines-sources.spec.ts`); `useDocTypeSource` is gone
(records are the list's Sheet).

### `BoardMode`

Records that move through stages: lanes by a field, cards dragged between them (and within, with `rankField`). Not a
history (`Timeline`), not many values (more than a screen of lanes).

```ts
{ kind: 'board', laneField: 'stage', lanes, rankField: 'rank', cardFields: ['customer', 'amount'],
  laneSummary: (value, rows) => formatCurrency(sum(rows, 'amount')) }
```

`BoardModeDecl`: `laneField` (required), `lanes?` (`{ value, label, theme?, locked? }[]`; default the Select's options;
values found in rows get a lane anyway), `rankField?` (a Float; without it a drop only changes the lane), `cardFields?`
(≤ 3), `hideEmptyLanes?`, `laneSummary?(value, rows)`. Emits `change` (lane, rank, renumbered neighbours), `create`,
`more(lane)`. Draws lanes with total, lock, «+ New in X»; «Without X» last (refuses drops); «Load more» per lane; cards (`BoardCard`)
with ⋯ «Move to…». Keys: the card's link is the
handle; Space lifts, arrows choose lane and place, Enter drops. Phone: lanes as tabs, no dragging. Live `/kit/board`.
Gotchas: it fills its container's height; without `rankField` no «Move to top».

### `BoardCard`

**Internal**: one card of `BoardMode` from `cardFields` (the guard's `INTERNAL`). Props `title`, `to`, `fields`
(`{ field, label, value, column?, loaded? }[]`), `locked?`, `selecting?`, `selected?`, `lifted?`, `ghost?`, `phone?`,
`menu?`. A page never draws cards: it declares a board.

### `planRank`

`planRank(ranks, index) → { rank, renumber: { index, rank }[] }`: the rank for a card dropped at `index`, renumbering the
cards above when the gap is under `MIN_RANK_GAP` (10⁻⁶). Used by the board and the tree.

### `rankBetween`

`rankBetween(before, after) → number`: the midpoint, ∓`RANK_STEP` (1024) at an end, 0 alone. Prefer `planRank`.

### `CalendarMode`

Records with a date or span by month, week, day or agenda, moved by drag or «Reschedule…». Not work given to people
(`agenda`), not a dashboard's next days (`AgendaList`).

```ts
{ kind: 'calendar', startField: 'starts_on', endField: 'ends_on', allDayField: 'all_day', fieldtype: 'Datetime',
  colourField: 'status', views: ['month', 'week', 'agenda'], snapMinutes: 30 }
```

`CalendarModeDecl`: `startField` (required), `endField?` (else a point), `fieldtype?` (`Date|Datetime`, read from values),
`allDayField?`, `colourField?`, `lanes?`, `views?` (`month|week|day|agenda`, all; the first is default), `snapMinutes?`
(15). Emits `change` (changed fields only), `create` (a click is an hour), `range(from, to)`. Writes: Datetime via `toFrappeDatetime` (site zone); Date `YYYY-MM-DD`; all-day on a Datetime
`00:00:00`–`23:59:59` plus `allDayField: 1`. Keys: Space lifts, arrows move, Shift+↑/↓ the end,
Shift+F10 «Reschedule…». A read-only list (`mayChange: false`) moves nothing, draws no lock per item and creates nothing. Phone: Agenda first, no Week. Live `/kit/calendar`. Gotcha: a Date end is the last day included.

### `TimelineMode`

A plan over time: a Gantt (tree by `parentField`, finish-to-start arrows, progress, milestones, critical path), or rows by
`resourceField`, overlaps stacked. Not one process's steps (`Timeline`), not a dispatch board (`ResourceTimeline`).

```ts
{ kind: 'timeline', startField: 'exp_start_date', endField: 'exp_end_date', parentField: 'parent_task',
  dependsOnField: 'depends_on', progressField: 'progress', milestoneField: 'is_milestone' }
```

`TimelineModeDecl`: `startField`, `endField` (required), `resourceField?`, `resources?`, `parentField?`, `dependsOnField?`
(comma list, array, or child rows with `task`), `progressField?` (0–100), `milestoneField?`, `scales?`
(`day|3days|week|month|quarter`; default day, week, month, quarter), `snapMinutes?` (15).

As a tool (`tool.ts`) it takes `modeBar`, `tray`, `canCreate` (all `true`), `shading(lane, from, to)`, `checkDrop(row,
lane, span)` (`{ refuse?, warn? }`), `conflictPolicy` (`warn|block`), `barTheme`, `barDetails`, `barWarning`, `barActions`,
`labelWidth`, `laneHeight`, `hourWidth` (48), `durationOf`, `link`. Slots `#resource-label`, `#bar`. Exposed
`shiftPeriod`, `goToday`, `setScale`, `pressTray`, `openReschedule`, `focusBar`.

Draws the critical path in red, warns when a dependant starts too early, windows its rows. Drag to move, an edge to
resize, onto a row to change resource.
Keys: Space lifts, ←/→ a step, Shift+←/→ the end, ↑/↓ the resource. Phone: a list. Live `/kit/timeline`.
Gotchas: fills its parent's height; only finish-to-start, no lags, no holidays; a Date end is included.

### `RescheduleDialog`

«Reschedule…» on a timeline bar: the same change as a drag, without a pointer. The timeline opens it (a tool calls
`openReschedule(name)`); the calendar has its own.

```vue
<RescheduleDialog v-model:open="open" :title="row.subject" kind="datetime" :span="{ start, end }" :lanes="lanes"
  :lane="row.resource" :lane-label="__('Technician')" @save="(span, lane) => write(span, lane)" />
```

Props `title`, `kind` (`date|datetime`), `milestone?`, `span` (null: unscheduled), `duration` (ms), `lanes?`, `lane?`,
`laneLabel?`, `snapMinutes`, `zone?`, `phone?`. Event `save(span, lane)`.

### `AgendaMode`

By path: `kit/modes/agenda/AgendaMode.vue` (declared, never imported). Records with a start and someone they belong to:
a column per resource, time running down. Not dates without a «whose» (`calendar`).

```ts
{ kind: 'agenda', startField: 'starts_on', endField: 'ends_on', resourceField: 'technician', whatField: 'subject',
  whereField: 'site', views: ['day', 'week'], defaultMinutes: 60 }
```

`AgendaModeDecl`: `startField`, `resourceField` (required; a User link draws faces), `endField?` (else
`defaultMinutes`, 30), `fieldtype?`, `allDayField?`, `resources?`, `colourField?`, `lanes?`, `whatField?`, `whereField?`,
`views?` (`day|week|month`), `snapMinutes?` (15). Moves to another time or column, resizes, drops from the tray, creates
in a free time; only Datetime items move; a finger opens. Live `/kit/agenda`. Gotchas: no keyboard move and no
«Reschedule…» yet (rule 2 not met); no selection; rows without a resource go to the tray.

### `TreeMode`

A hierarchical DocType walked as a tree and moved by dragging, «Move to…» or keys. Not sub-rows, not a page's own tree
(`TreeView`).

**Declared, never on by default** (decision 0070 §8): an alternative to List and Feed for records with a parent (a Link
to the same DocType); no boilerplate list declares it. It reads with the list, writes through its door, and a row's
`rowFields` are the list's cells' words.

`TreeModeDecl`: `parentField` (required), `isGroupField?`, `rankField?`, `rowFields?` (≤ 3), `allowRoot?` (`true`),
`openLevels?` (1). Ancestors of matches are greyed and open; ≤ 1,000 matches. Drop onto a row puts it inside (`change(row, { [parentField]: new })`). Phone: one level at a time. Live
`/kit/tree`. Gotchas: no virtual rows; moving a File folder by `folder` does not rename its path: lock it.

### `MatrixMode`

By path: `kit/modes/matrix/MatrixMode.vue` (declared). People (or things) × an axis of other records (skills, courses,
methods), each square a kit cell ticked where it stands. Not one record's conditions (`ConditionGrid`); never a matrix
drawn by hand (founding rule 30).

```ts
{ kind: 'matrix', axis: { method: 'boilerplate.api.dispatch.skills' },
  cells: { method: 'boilerplate.api.dispatch.resource_skills', watch: ['Resource Skill'] },
  cell: { kind: 'toggle', options: { look: 'check' } }, write: { method: 'boilerplate.api.dispatch.set_resource_skill' },
  rowsLabel: __('Resource'), day: true, foot: (counts, rows) => ({ text: __('{0} of {1}', [counts.Performs ?? 0, rows]) }) }
```

`MatrixModeDecl`: `axis` (`{ doctype, label?, hint?, filters?, sort? }` or `{ method, args? }`; ≤ 200 columns), `cells`
(`{ method, args?, watch? }` answering `{ row: { axis: { value, note?, why?, locked?, counts? } } }`, or `{ field }`),
`cell` (a kit cell kind), `write?` (`{ method }` getting `name`, `column`, `value`, `as_of?`; none: read-only), `day?`,
`rowsLabel?`, `foot?(counts, rows)`. An ARIA grid; a card per row on a phone. Live Dispatch › Resources (`pages/dispatch/resources.ts`). Gotcha: a
square writes only through a gesture kind (`toggle` today).

### `useMatrixAxis`

`useMatrixAxis(axis) → { columns, error, retry() }` (`@/kit/modes/matrix/axis`): a matrix's axis, re-read when it changes. For a
product's mode with the same kind of axis.

### `readAxis`

`readAxis(axis) → Promise<MatrixColumn[]>`: the axis once, ≤ `MAX_COLUMNS` (200). Prefer `useMatrixAxis`.

---

## A product's own mode

When the kit has no mode for it (a map of sites): never a page with its own switch (decision 0045). Extend `ModeKinds`,
write the component as a mode, register it once at start-up.

### `registerMode`

`registerMode(kind, load, look)`.

```ts
export interface MapModeDecl extends BaseModeDecl { kind: 'map'; latField: string; lngField: string }
declare module '@/kit/collection/types' { interface ModeKinds { map: MapModeDecl } }
registerMode('map', () => import('./modes/map/MapMode.vue'), {
  icon: 'lucide-map', label: () => __('Map', null, 'List mode'), phone: 'own',
  module: 'sites', reads: 'all', fields: (d) => [d.latField, d.lngField], keys: ['zoom'],
})
// MapMode.vue: defineProps<ModeProps<MapModeDecl>>(); defineEmits<ModeEmits>()
```

`ModeLook`: `icon`, `label()`, `phone` (`'own'` or `false`) required; `module?`, `reads?` (`page|all`), `fields?(decl)`,
`loads?(decl, state)` (cells read through the list's loader), `keys?` (`[a-z][a-z0-9]{0,15}`, not a list's), `select?`
(`more|boxes`), `peek?` (`true`). The component gets filtered rows, reads no rows of its own, writes only through
`emit('change')`, keeps unplaceable rows in its own «Without …», and calls `useCollectionDragging()` during a gesture.
A kit kind (`KIT_MODES`) or a bad key is refused. Test `product-mode.spec.ts`. Gotcha: until registered a declared mode is
simply not offered.

### `unregisterMode`

`unregisterMode(kind)`: takes a product's mode back (tests). Table, Feed and Grid stay.

### `isModeRegistered`

`isModeRegistered(kind) → boolean`.

### `modeRegistration`

`modeRegistration(kind) → ModeLook | null`.

### `modeOffered`

`modeOffered(decl, phone = false) → boolean`: registered, module on, `can` passes, `phone: 'own'` on a phone.

### `modeComponent`

`modeComponent(kind) → Component | null`: loaded on first show; `CollectionPage` mounts it.

### `modeLook`

`modeLook(kind) → { icon, label }`.

### `useCollectionDragging`

A mode says a gesture is under way, so the list holds realtime refreshes until it ends (a card must not jump from under
the pointer). Not the drag itself (`usePointerDrag`).

```ts
const dragging = useCollectionDragging()   // { start, end }: start on lift, end on drop or cancel
```

Outside a list both do nothing. `CollectionPage` already holds during any press; call it for keyboard lifts and long
gestures. Live `pages/examples/complex/ProjectTasks.vue`.

### `provideCollectionDragging`

`provideCollectionDragging(onEnd) → { active, start, end }`: the list's side (`useCollection` provides it); only a host of
modes outside the list provides it.

---

## Time helpers for a tool

Pure functions under `TimelineMode`, for a product's mode drawing time the same way (decision 0013). Never a second
timeline beside the kit's.

### `useTimeScale`

The reactive time axis of a product's mode: a scale and an anchor day (refs the caller owns) give the period, the window
around it, its label and the scale.

```ts
const { period, window, timeScale, label, shift, goToday } = useTimeScale({ scale, anchor, zone: () => userZone() })
watch(window, ([from, to]) => emit('range', from, to), { immediate: true })
// timeScale.value.x(instant), .instantAt(x), .snap(t, 15), .top / .bottom ticks, .shade
```

Options `scale`, `anchor` (required refs), `zone?`, `dayWidth?(scale)`, `hourWidth?(scale)`. DST days keep 23 or 25 hours.

### `createTimeScale`

`createTimeScale(scale, from, to, options?)`: options `zone`, `locale`, `hour12`, `firstDay`, `weekend`, `hourWidth`,
`dayWidth`, `today`. Widths `HOUR_WIDTH` 48, `HOUR_WIDTH_3DAYS` 20, `DAY_WIDTH` 120/28/8.

### `periodOf`

`periodOf(scale, day, firstDay?) → [Day, Day]`.

### `windowOf`

`windowOf(scale, day, firstDay?)`: the period plus one each side.

### `shiftPeriod`

`shiftPeriod(scale, day, n) → Day`.

### `periodLabel`

`periodLabel(scale, [from, to], locale?)`: «November 2026», «Q4 2026», «17–23 Nov 2026».

### `isHourly`

`isHourly(scale)`: `day` and `3days`. `SCALES`: the default list.

### `hourWidthOf`

`hourWidthOf(scale)`: 20 at `3days`, else 48.

### `weekendDays`

`weekendDays(locale?) → number[]`: from `Intl`, else Saturday and Sunday.

### `moveSpan`

`moveSpan(scale, span, dx, rules)`: `rules = { kind, scale, snapMinutes, zone? }`; Date spans and month/quarter move by days.

### `resizeSpan`

`resizeSpan(scale, span, edge, dx, rules)`: never shorter than one step.

### `drawSpan`

`drawSpan(scale, x0, x1, rules)`: a span drawn on empty space.

### `placeSpan`

`placeSpan(scale, px, duration, rules)`: where a tray item lands.

### `stepSpan`

`stepSpan(span, n, 'move' | 'resize', rules, zone?)`: one keyboard step.

### `shiftDays`

`shiftDays(instant, n, zone?)`: the same wall-clock time `n` days later.

### `movesByDays`

`movesByDays(rules) → boolean`.

### `readStart`

`readStart(value, zone?)`: the instant a value starts (a Date: the person's midnight).

### `readEnd`

`readEnd(value, zone?)`: a Date ends at the midnight **after** it.

### `writeStart`

`writeStart(instant, kind, zone?)`: `YYYY-MM-DD` or a site-zone Datetime.

### `writeEnd`

`writeEnd(instant, kind, zone?)`: a Date end is the last day included.

### `kindOf`

`kindOf(rows, field, fallback)`: `date` or `datetime` from the first value.

### `formatSpan`

`formatSpan(start, end, kind, milestone?, zone?)`: «17–20 Nov», «Tue 17 Nov, 10:00 – 11:30».

### `workingDays`

`workingDays(weekend) → (day) => boolean`.

### `workingTime`

`workingTime(instant, isWorking, zone?)`: grows on working days only; feeds `computeCriticalPath`.

### `computeCriticalPath`

`computeCriticalPath(tasks, links, tolerance = 0)` → `{ critical, slack, driving, violations, ignored }`.

### `linkKey`

`linkKey(link)` → `from>to`.

### `stackSpans`

`stackSpans(spans) → { placed, rows }`: overlaps in sub-rows; touching spans do not overlap.

### `flattenTree`

`flattenTree(nodes, collapsed)`: a Gantt's rows in tree order; cycles broken.

### `offsetsOf`

`offsetsOf(heights) → number[]`.

### `rowAt`

`rowAt(offsets, y) → number`.

### `visibleRows`

`visibleRows(offsets, top, height, overscan = 4) → [first, last)`.

### `parseNames`

`parseNames(value) → string[]`: «A, B», `['A', 'B']` or rows with `task`.

---

## The address and the filters

The list's state is in the address (`kit/collection/query.ts`):
`?view=open&mode=board&q=boiler&f=status:is:Open&f=date:before:@today&sort=-modified&group=status&page=2`, plus the
modes' keys (`lane`, `cards`, `empty`, `colour`, `rows`, `cal`, `date`, `scale`) and a product mode's. `@me` (the user),
`@person` (their person in the core, for a Link to `Party`: «My work orders» where a mechanic is a person) and `@today` mean
the reader; `f=` empty means «no filters». Other keys stay untouched. Operators (`OPERATORS`): text `has is not set unset`
· choice/link `is not set unset` · date `on before after set unset` · number `is lt gt set unset` · check `is`; `is`/`not`
take comma lists. `view` names the queue (or a saved filter, `mine:<id>`); a queue's conditions are never written in
`f` (an old link that wrote them loses them). `archive=1` shows the archive. The person's saved filters live on the
server (`Boilerplate User Settings`, ≤ 20 per page), each with the queue it was saved on. A page rarely calls
these: tests, a link to a list, a tool.

A quick filter and a Filter condition's value are the fields' own pickers (decision 0070): `ChoicePick` (several values:
`multiple`, the same rows with boxes; «All» on top with its count) and `DatePick`, with the same words and colours as the
cells. A Link filter offers the values the records hold, with their counts (`loadValues`), not a search of the DocType.

### `readState`

`readState(query) → ListState` (`{ view, mode, q, f, sort, group, page, extra }`). `LIST_KEYS`, `MODE_KEYS`.

### `writeState`

`writeState(state)`: back to query keys. A link: `{ name: 'Notes', query: writeState({ ...emptyState, f: ['status:is:Open'] }) }`.

### `modeKeys`

`modeKeys() → string[]`: kit and product mode keys.

### `parseCondition`

`parseCondition('status:is:Open') → { field, op, value } | null`.

### `formatCondition`

`formatCondition(c) → string`.

### `toFrappeFilters`

`toFrappeFilters(conditions, fields, { user, today })`: a condition on an unknown field or operator is **dropped**.

### `conditionWords`

`conditionWords(c, fields)`: «Status is Open».

### `filterSummary`

`filterSummary(state, fields)`: «Search “boiler” · 3 filters active: Status, Priority, Date».

### `opWords`

`opWords()`: the operators in words.

### `autoColumns`

`autoColumns(info)`: what `columns: 'auto'` becomes.

### `stripHtml`

`stripHtml(value) → string`.

### `oneWayCollection`

`oneWayCollection(decl) → string[]`: a selection act writing a `bulkEdit` field, a quick filter also in `filterFields`,
two acts with one name. Asserted by `one-way.spec.ts`.

### `oneWayListActs`

`oneWayListActs(decl) → Act[]`: an act writing a `bulkEdit` field becomes `on: 'row'`.

### `writesBulkField`

`writesBulkField(act, decl) → boolean`.

---

## A document's lines

`kit/grid/lines`, the engine behind `DataTable :lines` (decisions 0024, 0027, 0029; founding rule 22). How the table draws
them: [kit-lists.md](kit-lists.md). Never fields in a `v-for` over `lines`/`items`, `DataTable :rows` of lines,
`EditableTable`, `DataGrid`, `LinePanel` (`lines-sources.spec.ts`): each lost the phone's pop-up, the keyboard, the
conflicts or the errors on the cell. **The whole wiring on a real document** (catalogue for `LinesAdd`, `useDraft` `tables`
+ `useLinesSource` + `useLines`, `EditBar`, the server's `TotalsSummary`, lines read-only by state): [domain.md](domain.md)
§1, «The lines' wiring, whole». Live `/kit/lines` (`?mode=row`),
`pages/examples/WorkOrderForm.vue`, `complex/TimesheetEdit.vue` (row mode), `complex/InspectionReport.vue` (at once).

### `defineLines`

Declares a document's lines once (quote, invoice, expense report; `mode: 'row'` a timesheet). Not page rows
(`defineTable`).

```ts
export const quoteLines = defineLines({
  key: 'quote.lines', label: __('Lines'), main: 'description', sections: true, notes: true,
  fields: [
    { key: 'description', label: __('Description'), type: 'text', priority: 1, required: true },
    { key: 'qty', label: __('Qty'), type: 'float', priority: 1 }, { key: 'price', label: __('Price'), type: 'currency', priority: 1 },
    { key: 'amount', label: __('Amount'), type: 'currency', priority: 1, sum: true,
      compute: (r) => roundMoney(r.qty * r.price), why: __('Calculated: quantity × price.') },
  ],
  roles: { amount: 'amount', qty: 'qty', price: 'price', vat: 'vat', code: 'code' },
  locked: (row) => (row.invoice ? { word: __('Invoiced'), reason: __('Invoiced: it no longer changes.') } : null),
})
```

`LinesDeclaration`: `key`, `label`, `main`, `fields` (required); `mode?` (`dialog|row`), `sections?`, `notes?`,
`kindField?` (`kind`), `idField?` (`line_id`), `parentField?` (`parent_line`), `lineName?(row, index)`, `newLine?(kind)`,
`locked?(row)` (`{ word, reason }`), `sublines?` (`{ fields, sums? }`), `roles?` (`amount`, `qty`, `unit`, `price`,
`discount`, `vat`, `code`), `afterSubmit?` (`{ kinds?, fields? }`), `noCopy?`, `totalsRow?` (`true`; off under
`LinesTotals`), `emptyText?`, `meta?(row, text)`.

`LineField`: `key`, `label`, `type` (`CellType`: `data int float currency percent check select link dynamic-link date
datetime time duration rating color text html attach readonly`), `priority` (1 column, 2 folds first, 3 pop-up only)
required; `width?`, `pin?`, `align?`, `required?`, `options?`, `doctype?`, `currency?`, `precision?`, `compute?(row)`
(stored; recompute on the server), `why?`, `sum?`, `format?`, `parse?`, `validate?` (blocks Save), `warn?` (amber),
`readonly?(row)`, `aggregate?`, `kind?`, `kindOptions?`, `tags?(row)`, `open?`, `gesture?` (written at once in its cell).

Server: the lines' DocType has `line_id` and `kind`; sub-lines `line_id` and `parent_line`; `validate` calls
`boilerplate.lines.check_sublines(doc, lines, sublines)`. Gotcha: it only types: a key the rows lack draws empty cells.

### `useLines`

The lines' handle that `DataTable :lines` binds and `LinesAdd`, `LinesTotals`, `LinesConflicts` read.

```ts
const d = useDraft({ doctype: 'Quote', initial: () => quote, tables: { items: {}, sub_items: {} }, validate })
const source = useLinesSource(() => d.draft, quoteLines, { lines: 'items', sublines: 'sub_items' })
const lines = useLines({ declaration: quoteLines, source, readOnly: () => reason, errors: () => d.errors.value,
  conflicts: () => d.conflicts.value, catalog: () => priceList })
// <DataTable ref="table" :lines="lines" :label="__('Lines')" /> <LinesAdd :lines="lines" /> <LinesTotals :lines="lines" />
```

**Read-only by state.** `readOnly` takes a reason, not a boolean: return a sentence while the lines may not change (the
document was sent, approved, invoiced) and `null` while they may. The table turns to text, `LinesAdd` hides, the
sentence is shown above the lines:

```ts
readOnly: () => (doc.value?.status === 'Draft' ? null
  : __('Sent on {0}: the customer has these lines. Put it back to draft to change them.', [formatDate(doc.value.sent_on)])),
```

One line locked while the rest may change is the declaration's `locked(row)` instead.

Options `declaration`, `source` (required), `readOnly?` (a reason or `null`), `errors?` (`items.<line id>.<field>`), `conflicts?`, `catalog?`
(`{ code, label, hint?, values }[]`). Returns `rows`, `rowOf`, `rowName`, `columns`, `fieldOf`, `readonlyOf`, `problemOf`,
`lockedOf`, `subRows`, `open`, `toggle`, `openRow(key, field?)`, `add(kind?)` (opens a new line's pop-up), `addSubline`,
`addFromCatalog`, `addByCode(text)`, `totals` (`{ subtotal, discount, vatGroups, total }`), `subtotals`, `lineCount`,
`conflicts`, `bind`, `markOf`, `retry`. Gotcha: it does nothing until a `DataTable :lines` binds it.

### `useLinesSource`

`useLinesSource(doc, declaration, { lines = 'items', sublines = 'sub_items' | null, can? })`: lines saved with their
document's draft. Two child tables (sub-lines name their line's id); moves take sub-lines along; one ↶ per act; `EditBar`
counts changed lines. Not lines saved one by one (`useLinesAtOnce`).

### `useLinesAtOnce`

Lines that each save at once (an inspection's checks, a budget by phase). Not lines saved with the document.

`useLinesAtOnce(rows, declaration, { door, table = 'items', can? })`: each cell goes alone through `door.write(changes)`
with the value seen; written, refused (the reason on the cell) or in conflict; offline it waits, then flushes
(`source.save.flush()`). Adds `save` (`mode`, `flush`, `discard`, `dirty`), `lineState(key)`, `waiting`,
`onSettled`. It adds and removes no lines (cells only). A real door is a whitelisted method checking the capability.

### `memoryLinesDoor`

`memoryLinesDoor({ rows, key = 'line_id', why?, fieldWhy?, validate?, written? })`: a door in memory that answers like the
server (refusals, conflicts); `behind(line, field, value, by)` simulates a colleague. For examples and tests.

### `LinesAdd`

How a line comes in, under the lines: «Add line», «Add section», «Add note», «Add from the price list…» (with `catalog`),
«Code or barcode» (with `roles.code`). Not a button of the page's own.

```vue
<LinesAdd :lines="lines" :add-label="__('Add expense')" />
```

Props `lines` (required), `addLabel?`. Hidden when read-only.

### `LinesTotals`

The totals under the lines: subtotal, discount, VAT per rate, total, said to be calculated. Not other money figures
(`TotalsSummary`).

```vue
<LinesTotals :lines="lines" :rows="[{ label: __('To reimburse'), value: toPay, strong: true }]" currency="EUR" />
```

Props `lines` (required), `rows?`, `note?`, `currency?`. Set `totalsRow: false` on the declaration.

### `LinesConflicts`

Lines someone else saved meanwhile: «Anna Villa changed 2 lines while you were writing», a conflict box per field. Not a
toast of the page's own.

```vue
<LinesConflicts :lines="lines" @keep-theirs="(f) => d.keepTheirs(f)" @keep-mine="(f) => d.keepMine(f)" />
```

Props `lines`. Events `keepTheirs(field)`, `keepMine(field)` (`<table>.<line id>.<field>`). Nothing without conflicts.

### `LineMark`

**Internal**: a line's save mark for lines saved at once, drawn by `DataTable :lines` and the phone cards (the guard's
`INTERNAL`). Spinner past 300 ms, a check for 3 s, a red Retry, offline, conflict. Props `mark`, `rowKey`, `name`,
`inGrid?`; emits `retry`.

### `lineMarkOf`

`lineMarkOf(cells, state?) → { status, text }`: conflict, error, offline, saving, saved, idle (the worst first).

---

## The grid's engine (internal)

`DataGrid` is the list's Sheet (`SheetMode`, decision 0068), never mounted by a page; its engine also serves other kit
pieces, and a page imports only its types (`GridRow`, `GridColumn`, `Op`). `kit/grid/core`: cell types, `parseCell`/`formatCell`, ops, history, paste, fill. `GridField.vue`: a
value's field (row popup, «Edit…», `DeclaredForm`). `kit/grid/editors`, `kit/grid/sources/meta.ts`. A copied
value's text is `cellText(column, row, { purpose: 'copy' })`.

## Constants

`BULK_LIMIT` 500 · `WINDOW_CAP` 500 · `TREE_CAP` 1000 · `KIT_MODES` · `RANK_STEP` 1024 · `MIN_RANK_GAP` 1e-6 ·
`MAX_COLUMNS` 200 · `STICKY_TOP_VAR` · `LIST_KEYS`, `MODE_KEYS`, `OPERATORS`.

## Gotchas across the list

- **Modes create regardless of `create.can`**: `CollectionPage` passes no `canCreate`, and `create()` skips `can`; a
  board's «+», an empty calendar or agenda slot, a drawn timeline stretch open the form for who may not create. Check the
  capability in `start`, or leave `create` out.
- **`peek` replaces the defaults**: name every mode that should preview.
- **An unregistered mode is silently absent** (`?mode=` falls back): `kit/modes/register.ts` must be imported by `main.ts`.
- **Never mount a mode in a page** to show records: declare it (a tool on `TimelineMode` is the documented exception).
- **A Date end is the last day included**; write Datetimes with `toFrappeDatetime`, never `toISOString()`.
- **Every write goes through `list.change` / `list.runAct`**, or the undo step is lost and a refusal may put values back.
- **Filters on unknown fields are dropped**, not errors. Board and timeline fill their container's height.

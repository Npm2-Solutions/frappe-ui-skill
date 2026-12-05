# The common list, its modes and the grid's engine: `kit/collection`, `kit/modes`, `kit/grid`

The depth behind the rows of [kit-map.md](kit-map.md) for «Going through many records of one kind», «Moving work from
stage to stage», «Planning in time», «Walking a hierarchy», «Writing a document's lines» and «Moving things by hand».
Written from the code (`frontend/src/kit/collection`, `kit/modes`, `kit/grid`); where docs/KIT.md, docs/LISTA-E-MODI.md or
docs/GRIGLIA.md (Italian) say otherwise, the code is right. Before this file: SKILL.md «Lists in NPM2's boilerplate» (which
list for what, columns, cells, the rules of a row) and founding rules 1, 22, 30 and 31
([founding-rules.md](founding-rules.md)). Columns, cell kinds, acts, `DataTable` and `defineTable` are in
[kit-lists.md](kit-lists.md); records, `RecordPane` and `peek` in [kit-record.md](kit-record.md).

Live routes are under the app's base: `/boilerplate/kit/…` in the boilerplate (System Managers, developer mode).

## Index

| What the person is doing | Pieces | Where |
|---|---|---|
| going through the records of one kind, on a page of their own | `defineCollection`, `useCollection`, `CollectionPage`, `memorySource` | [The page of a kind of records](#the-page-of-a-kind-of-records) |
| reading rows, or recognising records by their picture | `TableMode` (internal), `GridMode` | [Table and Grid](#table-and-grid) |
| moving work from stage to stage | `BoardMode`, `BoardCard` (internal), `planRank`, `rankBetween` | [Board](#board) |
| planning records on dates: month, week, day | `CalendarMode` | [Calendar](#calendar) |
| a plan over time (Gantt), or work by resource across hours and days | `TimelineMode`, `RescheduleDialog` | [Timeline](#timeline) |
| one column per person or room, time running down | `AgendaMode` | [Agenda](#agenda) |
| walking a hierarchy of one DocType and moving its records | `TreeMode` | [Tree](#tree) |
| people × things: who holds which skill, course, method | `MatrixMode`, `useMatrixAxis`, `readAxis` | [Matrix](#matrix) |
| a way of seeing records the kit lacks (a map…) | `registerMode`, `unregisterMode`, `isModeRegistered`, `modeRegistration`, `modeOffered`, `modeComponent`, `modeLook`, `useCollectionDragging`, `provideCollectionDragging` | [A product's own mode](#a-products-own-mode) |
| drawing time in a product's mode or tool | `useTimeScale`, `createTimeScale`, `periodOf`, `windowOf`, `shiftPeriod`, `periodLabel`, `isHourly`, `hourWidthOf`, `weekendDays`, span, value, layout and critical-path helpers | [Time helpers for a tool](#time-helpers-for-a-tool) |
| reading or writing the list's address and filters in code | `readState`, `writeState`, `modeKeys`, `parseCondition`, `formatCondition`, `toFrappeFilters`, `conditionWords`, `filterSummary`, `opWords`, `autoColumns`, `stripHtml`, `oneWayCollection`, `oneWayListActs`, `writesBulkField` | [The address and the filters](#the-address-and-the-filters) |
| writing a document's lines | `defineLines`, `useLines`, `useLinesSource`, `useLinesAtOnce`, `memoryLinesDoor`, `LinesAdd`, `LinesTotals`, `LinesConflicts`, `LineMark` (internal), `lineMarkOf` | [A document's lines](#a-documents-lines) |
| — (only kit pieces use them) | the grid's engine: cell types, parsing, `GridField`, editors | [The grid's engine](#the-grids-engine-internal) |

Not here, though kit-map.md points this way: `ResourceTimeline` and `useTimelineHandle` (`kit/scheduler`), `TreeView`,
`TreeMoveDialog`, `OrgChart` (`kit/tree`, `kit/data`), `usePointerDrag`, `useKeyboardMove`, `useAnnouncer` (`kit/dnd`),
`AgendaGrid` and its parts (`kit/agenda`).

## The contract between the list and its modes

`kit/collection/types.ts`. The list owns everything the modes share: the views, the query (filters, search, sort, group),
the selection, the count, the writes, realtime. A mode lays rows out and turns a gesture into a patch; **it never fetches
and never saves**.

```
list ── rows, unplaced, context, decl, …ModeProps ──▶ mode
list ◀── change(row, patch, how?) ── drop in a lane, drag or resize a bar, tick a square
list ◀── create(defaults) ────────── "+" on a lane, a click on an empty slot
list ◀── range(from, to) ─────────── the calendar, timeline or agenda moved its window
list ◀── more(lane?) ─────────────── load more (the board, per lane)
list ◀── update:selection, update:modeState
```

The six rules every mode keeps (and a product's mode must keep):

1. **No row disappears by changing mode**: a row without the mode's field is in `unplaced` and shown in a «Without …» lane
   or an «Unscheduled (N)» tray, counted.
2. **Every gesture has a non-pointer path**: Space lifts, arrows move, Enter drops, Esc cancels, each step said in the one
   `aria-live` region; «Move to…» / «Reschedule…» in the item's menu (the `ActionSheet` on a phone).
3. **A record that cannot change says why** (`lockedReason`), on the item and when a gesture is refused.
4. **Every item is a real link** (`routeOf`): Ctrl/⌘-click opens a new tab.
5. **Dates go through `kit/time.ts`**: Datetime in the site zone in the data, the person's zone on screen; Date is a day.
6. **Phones re-lay, they do not shrink**: lanes as tabs, a calendar as an agenda, a timeline as a list, a tree drilled down.

`ModeProps` (what every mode receives): `decl`, `rows`, `unplaced?`, `context?` (rows that place others: a tree's
ancestors, greyed, never counted or chosen), `loading?`, `titleOf`, `routeOf`, `labelOf?`, `displayOf?`, `columnOf?` (a
field as the list's resolved column: draw it with the cells), `loadedOf?(column, row)` (what the list's loader read for a
rich cell), `lockedReason?`, `mayChange?` (false: read-only without a lock on every row), `laneCounts?` (the board's
totals; «Without …» under `''`), `range?` (`[from, to)` `YYYY-MM-DD`), `selection?` (defined only while the list is
choosing), `phone?`, `more?` (more rows match than these), `modeState?` (the mode's keys from the address).
`ModeEmits`: `change: [row, patch, how?: ChangeHow]`, `create: [defaults]`, `range: [from, to]`, `more: [lane?]`,
`'update:selection': [names]`, `'update:modeState': [state]`. `ChangeHow`: `{ loaded?: { column, key?, value, save },
label? }` — a value the loader holds (a matrix square), written by `save`, put back on a refusal; `label` names the undo step.

A mode's first row sticks under the list's band: `position: sticky; top: var(--mode-sticky-top, 0px)`
(`STICKY_TOP_VAR`); the list sets it on the mode's box.

---

## The page of a kind of records

### `defineCollection`

**For** declaring, once, a list page of one kind of records: what it lists, its columns, views, quick filters, modes,
acts, «Edit…», preview, export and import. **Not for** rows inside a page (`defineTable` + `DataTable`,
[kit-lists.md](kit-lists.md)), nor a document's lines (`defineLines`).

**Use.** In a `.ts` factory, never inline in a `.vue` (`tests/unit/one-way.spec.ts` calls every `*Collection()`).

```ts
import { defineCollection } from '@/kit'

export function notesCollection(start: (defaults: Record<string, unknown>) => void) {
  return defineCollection({
    key: 'notes', doctype: 'Boilerplate Note', title: __('Notes'),
    columns: [{ field: 'title' }, { field: 'status' }, { field: 'modified' }],
    views: [{ key: 'open', label: __('Open', null, 'Views'), filters: ['status:is:Open'] }, { key: 'all', label: __('All') }],
    modes: [{ kind: 'table' }],
    empty: { firstUse: __('No notes yet'), none: __('No notes match these filters') },
  })
}
```

Fuller (`pages/notes/collection.ts`, `pages/kit/collections.ts`):

```ts
defineCollection({
  key: 'notes', doctype: 'Boilerplate Note', title: __('Notes'), titleField: 'title',
  parent: { label: __('Examples'), route: { name: 'Examples' } },
  columns: [{ field: 'title' }, { field: 'status' }, { field: 'pinned' },
    { field: 'comments', label: __('Comments'), kind: 'counter', options: { source: { method: 'cells.comment_counts', args: { doctype: 'Boilerplate Note' } }, one: __('{0} comment'), other: __('{0} comments'), zero: '' } },
    { field: 'modified', label: __('Updated') }, { field: 'owner', label: __('Written by'), hidden: true }],
  views: [
    { key: 'open', label: __('Open', null, 'Views'), filters: ['status:is:Open'], empty: __('No open notes') },
    { key: 'mine', label: __('Mine'), filters: ['owner:is:@me'], sort: '-modified' },
    { key: 'all', label: __('All') },
  ],
  quickFilters: ['status', 'pinned'], groupBy: ['status', 'pinned'], sort: '-modified',
  modes: [{ kind: 'table' }, { kind: 'board', laneField: 'status' }],
  record: notesRecord(),                       // the row's page, the cards' facts, the preview
  create: { label: __('New note'), can: 'notes.create', start },
  acts: [
    { key: 'done', label: __('Mark done'), icon: 'lucide-check', can: 'notes.write', on: 'row', patch: { status: 'Done' } },
    { key: 'delete', label: __('Delete'), icon: 'lucide-trash-2', theme: 'red', can: 'notes.delete', delete: true },
  ],
  canChange: 'notes.write', bulkEdit: ['status', 'pinned'],
  export: 'notes.export', import: ['notes.import', 'notes.create'],
  lockedReason: (row) => (row.status === 'Archived' ? __('An archived note does not move.') : null),
  empty: { firstUse: __('No notes yet'), firstUseText: __('Write down what the team should not forget.'),
           whoCreates: __('Notes are written by the members who may create them.'), none: __('No notes match these filters') },
})
```

**Every key** (`CollectionDecl`, `kit/collection/declaration.ts`; strings already translated):

| Key | Type | Default | What it does |
|---|---|---|---|
| `key` | `string` | required | The page's key: the person's views, mode, density, columns, rows per page and the company's quick filters are kept under it. Stable. |
| `doctype` | `string` | required | What it lists. With `source`, only names the records. |
| `title` | `string` | required | The `h1` (band 1; the shell's head on a phone). |
| `parent` | `{ label, route }` | — | A trail before the title («Examples / Customers») and the phone's ‹. |
| `columns` | `Column[] \| 'auto'` | required | The kit's one column (`@/kit/cells`, [kit-lists.md](kit-lists.md)); `{ field }` is almost always enough. `'auto'`: the DocType's title field (else `name`), up to six In List View fields, `modified`. |
| `scope` | `() => readonly string[] \| null` | — | **Where the page stands** (a folder of the Documents tree, a view of its tree), in the list's own condition syntax (`folder:is:<id>`, `folder:is:a,b`, `folder:unset`). The rows are read with it (and counted with it) and a new record takes its values (`create`), but it is **not the person's filter**: not in Filter or its words, not «View changed», not cleared by «Clear filters», not in the address. A function, read again when what it reads changes (and so the one-way guard can call the factory). `useCollection` says `scoped` while it holds a condition. Test: `tests/unit/collection-scope.spec.ts`. `null` means not known yet: the list does not read, and shows its skeleton, until the function answers (a tree view before the tree is read). |
| `views` | `CollectionView[]` | required | Tabs of band 1; the first is where the page opens unless the person chose another. `{ key, label, filters?, sort?, group?, empty? }`: `filters` as in the address (`field:op:value`), `sort` `field`/`-field`, `empty` a positive sentence when the view is empty by nature («Nothing overdue»). |
| `modes` | `ModeDecl[]` | required | The modes offered; the first is the default. A mode not registered, whose module is off, or whose `can` fails is not offered. The Feed is added after `table` by itself. |
| `open` | `(row) => RouteLocationRaw` | the record's `route` | Where a row opens. |
| `record` | `RecordDecl` | — | `defineRecord`: the row's page (when no `open`), a card's facts (board, grid without `cardFields`), what the preview draws. |
| `peek` | `boolean \| ModeKind[]` | board, timeline, calendar, agenda, matrix | The preview beside the list (`?peek=<name>`, `RecordPane`). `['table']`: a click in the List opens the row's popup («Open the page» at its foot). `false`: off. A list **replaces** the defaults. |
| `window` | `TableWindow<ListRow>` | the row's columns | The List's popup drawn as the page says (with `peek: ['table']`); a part the kit does not draw is the page's slot `#window-<key>`. |
| `empty` | `{ firstUse, firstUseText?, whoCreates?, none }` | required | First use (with or without the right to create), and no result with these filters. |
| `titleField` | `string` | DocType's title field, else `name` | The title column. |
| `titleOf` | `(row) => string` | the title field, HTML stripped | When the title needs work. |
| `subtitleOf` | `(row) => string` | — | The line under the title (rows, cards, preview). |
| `subRows` | `SubRows<ListRow>` | — | Rows that open into sub-rows in the List (related records, or children of the same kind). A DocType moved by dragging keeps the `tree` mode. |
| `leading` | `Leading` | — | Before the title: initials, a picture, an icon (a written-out map). |
| `tone` | `(row) => Tone \| null` | — | An edge or the text's tone, always with its word. |
| `searchFields` | `string[]` | title field and `name` | What «Search» looks in. |
| `fields` | `string[]` | — | More fields to fetch (for `titleOf`, `lockedReason`…); a join `'link.field as alias'` (`<field>__title` shows a link's title). |
| `quickFilters` | `string[]` | — | The page's quick filters; the company's admins may change them (`settings.manage`). Search is always first. |
| `filterFields` | `string[]` | every readable field | Fields «Filter» offers. Never a quick filter's field too (`oneWayCollection` says so). |
| `groupBy` | `string[]` | — | Fields «Sort › Group by» offers (Table and Grid only). |
| `sort` | `string` | the DocType's | Default order, `field` or `-field`. |
| `create` | `{ label, can?, start(defaults) }` | — | The one solid button «New …»; `start` opens the page's own form with defaults from a lane, a slot, or the filters in force (`status:is:Open` → `{ status: 'Open' }`). |
| `acts` | `Act[]` | — | On the selection's bar and/or a row (`on: 'selection' \| 'row' \| 'both'`, default both); `patch`, `delete`, `run`, `to`, `confirm`, `can`, `primary`, `visible` ([kit-lists.md](kit-lists.md)). An act whose `patch` writes a `bulkEdit` field is kept on the row. |
| `lockedReason` | `(row) => string \| null` | — | Why a record does not move by a gesture (rule 3). |
| `canChange` | `CapabilityCheck` | anyone | Who may change records by gesture. Who may not reads «You cannot change these records.» once, above the rows. |
| `readOnly` | `string \| null` | — | The list's own reason not to change at all (a closed period): said once above the rows; cells and «Edit…» off. |
| `bulkEdit` | `string[]` | — | «Edit…» on a selection: the fields set on every chosen record at once (Select, Check, Link, date, number, short text), one undo step. |
| `export` | `CapabilityCheck \| true` | nobody | Display › Export (Excel or CSV; records in memory: CSV). The server checks `<resource>.export`. |
| `import` | `CapabilityCheck` | nobody | Display › «Import…» → `/import/<DocType>`. Not for records in memory. |
| `pageSize` | `number` | 50 | Rows per page in Table and Grid (the person may choose 25/50/100). |
| `source` | `CollectionSource` | the server | Records not of a DocType: `memorySource(…)`. |

Each mode's own keys are under [the modes](#the-modes).

**Rules and guards.** Founding rule 1 (one way): `oneWayCollection(decl)` warns in development and
`tests/unit/one-way.spec.ts` reads every factory. Founding rule 30: views and modes come from the declaration, never a
switch of the page's own (`tests/unit/kit-rules.spec.ts`).

**Live.** `/kit/list` (`pages/kit/ListDemo.vue`, ToDo with every mode, `pages/kit/collections.ts`), `/kit/list-cases`,
`/kit/one-list`, `/kit/doc/<DocType>` (`columns: 'auto'`, `pages/kit/DocList.vue`); `pages/notes/collection.ts`,
`pages/examples/quotes.ts` (`pipelineCollection`: board with rank and lane totals), `pages/dispatch/resources.ts` (matrix).

**Gotchas.** `defineCollection` only types its argument: a wrong `field` draws nothing and says nothing. Where the page
stands is `scope`, never a filter pushed into the address (`?f=folder:is:…`): a filter would show in Filter, light «View
changed» and go with «Clear filters». A `scope` that is a constant array is wrong: pass a function of the page's state
(`() => scope.value`). A key in
`filters` that the DocType has not, or the person may not read, is dropped (and so not said). `peek: ['table']` removes
the board's and calendar's previews: write `peek: ['table', 'board', …]` to keep them.

### `useCollection`

**For** the common list's state: the address, views, data, selection, writes, realtime, export. Always with
`defineCollection`, drawn by `CollectionPage`; a page also uses what it returns (reload after its own form saved, run an act).
**Not for** a page's own rows (`DataTable`), nor a list's state by hand.

```ts
import { CollectionPage, useCollection } from '@/kit'
const list = useCollection(notesCollection(startNew))
// <CollectionPage :list="list" />
function onCreated() { list.refresh() }
```

**What it returns** (`Collection`; refs are Vue refs):

| Group | Members |
|---|---|
| The declaration and words | `decl`, `user`, `today`, `imageField`, `ready`, `setupError`, `retrySetup()`, `fields` (Map of `FieldInfo`), `filterFields`, `filterInfo`, `panelFields`, `groupFields`, `laneFields`, `choiceFields`, `labelOf(field)`, `titleOf(row)`, `subtitleOf(row)`, `routeOf(row)`, `displayOf(row, field)`, `columnOf(field)`, `typeOf`, `lockedReason(row)`, `mayChange`, `readOnlyWhy` |
| The address | `state` (`ListState`), `conditions` (the person's only, never the `scope`), `scoped` (the declaration's `scope` holds a condition: the page stands somewhere), `narrowed` (the person's own filters beyond the view's, or a search: «no results», not «empty»), `summary` («2 filters active: Status, Priority»), `filterCount`, `sort`, `defaultSort`, `group`, `setConditions(strings)`, `filterConditions`, `setFilterConditions`, `setSearch(q)`, `setSort(s \| null)`, `setGroup(f \| null)`, `clearFilters()` |
| Views | `tabs` (`ViewTab[]`), `activeView`, `activeSaved`, `changed`, `pressView(key)`, `undoView()`, `saveAsView(label)`, `saveViewChanges()`, `renameView(id, label)`, `moveView(id, 'left' \| 'right')`, `deleteView(id)` (with Undo), `setDefaultView(key \| null)`, `isDefaultView(key)` |
| Modes | `offered`, `mode`, `modeDecl` (with the band's settings applied), `reader` (`'page' \| 'lanes' \| 'window' \| 'tree' \| 'all'`), `setMode(kind)`, `setModeState(state)`, `setLaneField(f)`, `setCardFields(list \| null)`, `setShowEmptyLanes(on)`, `setColourField(f \| null)`, `setResourceRows(on)`, `sortable`, `draggingActive` |
| Data | `rows`, `unplaced`, `context`, `groups` (`RowGroup[]`), `more`, `loading`, `loadingMore`, `error`, `total` (`{ n, over }`), `counting`, `countError`, `retryCount()`, `anyRecord`, `loaded`, `laneCounts`, `laneMore`, `range`, `setRange(from, to)`, `windowCapped`, `unplacedCount`, `unplacedMore`, `loadMore(lane?)`, `pagerQuery`, `toggleGroup(v)`, `moreInGroup(v)`, `refresh()`, `cellData`, `serverTotals`, `writesOf(name)` |
| Columns and display | `allColumns`, `shownColumns`, `titleColumn`, `chosenColumns`, `setColumns(keys \| null)`, `columnsCustom`, `page`, `pageSize`, `setPage(n)`, `setPageSize(n)`, `density`, `setDensity('comfortable' \| 'compact')`, `quickFields`, `quickValue`, `setQuick(field, value)`, `mayCustomize`, `saveQuick(list)`, `resetQuick()` |
| Selection, acts, writes | `selection` (names), `openRows`, `selectAll()` (up to `BULK_LIMIT` = 500), `selectingAll`, `acts`, `runAct(act, names?)`, `setOn(names, patchOf, what, opts?)`, `change(row, patch, opts?)`, `pageUndo`, `create(defaults?)`, `mayCreate`, `mayExport`, `exportFormats`, `exporting`, `exportRows(format)`, `mayImport` |

- `change(row, patch, opts?)` → `Promise<{ ok: true } | { ok: false, error }>`: on screen at once, then
  `frappe.client.set_value` (or the source's `writeValues`); a refusal puts the row back and says the server's words. One
  step of the page's undo (Ctrl/⌘+Z). `opts`: `act` (not a gesture: `lockedReason` is skipped), `move` (its toast offers
  Undo), `quiet`, `undoing`, `save`, `personal`, `loaded`, `label`. Offline: refused at once, in words.
- `runAct(act, names?)`: the selection, or the names given. `to` navigates; `confirm` asks; `delete` deletes with Undo;
  `patch` goes through `setOn` (four records at a time, one undo step, «Done for 12 · 2 refused»); `run` then `refresh()`.
- Readers: `page` (Table, Grid, Matrix, a product's mode by default), `lanes` (Board: 20 per lane, totals by `group_by`),
  `window` (Calendar, Timeline, Agenda: the window the mode emits in `range`, at most `WINDOW_CAP` = 500, plus
  «Unscheduled» 50 at a time), `tree` (matching rows up to `TREE_CAP` = 1,000, then their ancestors, 32 levels), `all`
  (a product's mode with `reads: 'all'`, up to 500).
- Realtime: the DocType's `list_update`, debounced, held while a mode drags (`useCollectionDragging`) or writes; one's own
  writes in flight are not read twice.

**Live.** `/kit/list`; `pages/notes/NotesList.vue` (`list.refresh()` after «Create and add another»).

**Gotchas.** Call it once per page, in `setup`: it reads and writes the route. `create(defaults)` calls `decl.create.start`
without checking `create.can` — the button hides for who may not, but a mode's «+» or empty slot still calls it (see
[Gotchas](#gotchas-across-the-list)). `selectAll()` does nothing past 500 or when the count is capped («10,000+»).

### `CollectionPage`

**For** the page of a kind of records: band 1 (title, views, «View changed · Undo · Save as view…», the one «New …»),
band 2 (Search, quick filters, the modes, Filter, Sort, Columns, Display), the mode, the states, the one count, the floating
selection, the preview beside. Every list page stands on it (decision 0025, answer 10). **Not for** a block inside another
page (`DataTable`, with `defineTable({ head, modes })` for a list inside a page).

```vue
<script setup lang="ts">
import { CollectionPage, useCollection } from '@/kit'
const list = useCollection(notesCollection(startNew))
</script>
<template>
  <CollectionPage :list="list">
    <template #intro><p class="text-p-base text-ink-gray-7">{{ __('€ 3,420 to collect') }}</p></template>
    <template #first-use><Button :label="__('My files')" :route="{ name: 'MyFiles' }" /></template>
  </CollectionPage>
</template>
```

**Props.** `list: Collection` (required); `title?: string` (the name of where the page stands — a folder's — instead of
the declaration's `title`, in the `h1` and on the phone's head); `views?: boolean` (default `true`; `false`: no view tabs
in band 1, where the page has tabs of its own — a record's folder). Everything else is the declaration's.

```vue
<!-- the Documents page: one list, standing on the folder chosen in the tree (decision 0057 slice 7) -->
<CollectionPage :list="list" :title="pageTitle" :views="!recordTabs">
  <template v-if="recordOf && tab !== 'documents'" #instead>
    <RecordDocumentList :doctype="recordOf.doctype" :name="recordOf.name" :title="recordOf.title" />
  </template>
  <template v-if="node" #empty><EmptyState :title="__('Nothing in this folder yet')" /></template>
</CollectionPage>
```

**Slots.** `#intro` (a sentence before band 2; scrolls away with band 1; hidden on first use) · `#first-use` (what else the
page offers in the first-use empty state, after the create button) · `#empty` (where the page stands holds nothing and the
person narrowed nothing — no filter of theirs, no search — while `scope` holds a condition: the page's own empty state,
instead of «No results»; first use still wins) · `#instead` (what the page draws in place of the list under the same
title and intro — a record folder's other tabs, its document list, its transmittals: band 2, the mode, the foot and the
selection are not drawn, nor the view tabs, «View changed» and «New …»; on a phone band 1 is hidden) · `#window-<key>` (a
part of the List's popup that the kit does not draw, with `peek: ['table']` and `window`). **Emits** none.

**What it draws, so the page draws none of it:**
- Band 1 (44 px, scrolls away): trail (`parent`), `h1`, the views as underlined tabs (the page's, a divider, the
  person's; the rest in «More ▾»; a view's menu: Open with this view / Stop opening with it, and for one's own Rename…,
  Move left/right, Delete with Undo), «View changed · Undo · Save as view…» (+ «Save changes» on one's own view), the
  solid «New …».
- Band 2 (sticky): `ListControls` — Search, the quick filters as real fields (a select whose first value is «All», with
  counts), the modes as icons (only when more than one), «Filter» with its count (rows «Where/and · field · operator ·
  value», «Remove all filters» inside), «Sort» (where there is no header) with groups, «Columns» (the List's chooser; in
  Grid «Card data», in Board «Card fields», three at most), «Display» (Compact in the List; the mode's settings; Select
  records; Save as view… on a phone; Export; Import…; Customise quick filters). Once band 1 has gone it says the filters
  in words («Open · 2 filters active: Status, Priority»).
- The states (D1–D11): skeletons in the mode's shape; **first use** (the band hides; the empty state's button creates,
  or `whoCreates` for who may not); **view empty by nature** (its `empty` sentence); **no results** (`none`, the filters
  in words, «Clear filters», «Clear the search»); **error** with Retry; **setup error** with Retry; **count missing** with
  Retry; **read-only** (`readOnly` or no `canChange`) once above the rows; **a saved view no longer valid** («Update the
  view» · «Delete»); **window capped** («Only the first 500 records of this period…», 1,000 for a tree).
- The foot: `TablePager` («1–50 of 1,284», pages, rows per page) under Table and Grid; `ListCount` in the other modes (the
  calendar's «N in this period · M unscheduled · T in all»).
- The selection: a bar floating at the bottom («3 selected · Select all 1,284 · «Edit…» · acts · ×»); while it exists the
  rows' ⋯ step aside. Board, calendar, timeline, tree and matrix start choosing from Display › «Select records», then a
  click chooses.
- `BulkEdit` («Edit…» on a selection), the «Save as view» dialog, the customise-quick-filters dialog, `RecordPane` beside
  the board/timeline/calendar/agenda/matrix (`?peek=`), the list context on a record's page (‹ 3 of 48 ›, J/K).

**Phone.** The shell's head (`PageHeaderMobile`) with the title, ‹ to `parent`, «+»; views scroll; Search, Filter (with its
number) and Display as icons; filters in a bottom sheet; modes inside Display; no boxes (Display › Select records); no
preview (a tap opens the page); Feed not offered; a mode without a phone layout (`phone: false`) not offered.

**Accessibility.** `h1`; band 2 controls named (`aria-label` on icon buttons); the modes' names in tooltip and
`aria-label`; states are `role="status"`; the selection bar announces its count.

**Rules and guards.** Founding rules 1, 8, 30, 31; `tests/unit/collection.spec.ts`, `table-board.spec.ts`,
`one-way.spec.ts`, `kit-rules.spec.ts` (no view switch, `<table>` or `frappe-ui/list` by hand).

**Live.** `/kit/list`, `/kit/list-cases`, `/kit/one-list`, `/kit/doc/<DocType>`; `pages/notes/NotesList.vue`,
`pages/examples/CustomersList.vue` (in memory), `pages/examples/Pipeline.vue` (board first).

**Gotchas.** Never wrap it in a page header, tabs or a second toolbar: band 1 is the head (a page with tabs of its own
puts them in `#intro` and passes `:views="false"`; what a tab shows instead of the list goes in `#instead`). `#empty`
shows only with a `scope`: without one, «No results» or the view's `empty` sentence. Never put a filter row, pill tabs
or radio buttons above it: narrowing is quick filters, ways of seeing are views and modes. The page's box must let it grow
(it is `min-h-full`, the shell scrolls).

### `memorySource`

**For** a list page whose records are in memory (examples, demos, records a page holds): the same declaration, band,
views, filters, search, order, groups, lanes, pages, counts, totals, writes and deletes, answered from the records.
**Not for** a DocType's records (the server is the default), nor rows inside a page (`DataTable :rows`).

```ts
import { defineCollection, memorySource } from '@/kit'
defineCollection({
  key: 'examples.customers', doctype: 'Example Customer', title: __('Customers'),
  source: memorySource<Customer>({
    records: () => db.customers,
    row: (c) => ({ ...c, name: c.id, __owner_name: personName(c.owner) }),
    fields: [{ field: 'status', type: 'Select', options: ['Active', 'Lead', 'On Hold'] }],
    write: (c, patch) => { if (patch.status === 'Lead' && c.revenue) throw new Error(__('A customer who paid is not a lead.')); Object.assign(c, patch) },
    remove: (list) => { db.customers = db.customers.filter((c) => !list.includes(c)) },
    restore: (names) => undo(names),
  }),
  columns: [{ field: 'customer' }, { field: 'since', kind: 'date' }, { field: 'revenue', kind: 'currency' }],
  views: [{ key: 'all', label: __('All') }], modes: [{ kind: 'table' }],
  empty: { firstUse: __('No customers yet'), none: __('No customers match these filters') },
})
```

**Options** (`MemorySourceOptions<R>`): `records: () => readonly R[]` (required; read at each ask, reactive) · `row?: (r) =>
ListRow` (default the record; `name` is the key) · `fields?: MemoryField[]` (`{ field, type, label?, options?, filterable?
= true, writable? = true }`: only for a Select's values in order, a type no column says, a label) · `imageField?` (the
grid's picture) · `write?(record, patch)` (default: set on the record; throw to refuse, the error's words are said) ·
`remove?(records)` (without it the list cannot delete) · `restore?(names)` (Undo of `remove`).

**Behaviour.** Fields the declaration names are typed by their column's kind (a `date` column filters as a date); the
order of a column is the table's (by what the cell shows, empty last); search and «contains» match the words shown too;
the person's views, mode, density and columns stay in the browser; the company's quick filters are the page's; when
`records()` changes elsewhere the list reads again. Export is CSV only; no import.

**Live.** `pages/examples/customers.ts` + `CustomersList.vue`, `pages/examples/quotes.ts`.

**Gotchas.** In memory Frappe's names (`owner`, `modified`, `status`, `_assign`) keep their kinds; anything else is text
unless the column says `kind`. `write` must mutate the record the list reads (or `records()` must return the new one).

---

## The modes

Declared in `defineCollection({ modes })` (or `defineTable({ modes })`, [kit-lists.md](kit-lists.md)); never mounted by a
product's page. Table, Feed and Grid come with the list; the others are registered once in `kit/modes/register.ts`
(imported by `main.ts`) and load only when shown. A product drops one by deleting its line there.

| Kind | Offered when the records have | The gesture writes | Display (band 2) | Address keys | Reads | Phone | Choosing |
|---|---|---|---|---|---|---|---|
| `table` («List») | always | cells that write (`edit: true`) | Compact; Columns; Sort › Group by | — | page | the kit's lines | boxes |
| `feed` | added after `table` | — | — | — | page | not offered | boxes |
| `grid` | a picture, or people and things known at a glance | — | Card data (3) | — | page | 1 column, 2 from 600 px | box on the picture |
| `board` | a Select or Link with few values | the lane field, plus `rankField` | Columns by; Show empty columns; Card fields (3) | `lane`, `cards`, `empty` | lanes | one lane at a time, tabs | Display › Select records |
| `calendar` | a Date or Datetime | start and end; a new record from a slot | Colour by | `cal`, `date`, `colour` | window | Agenda first, no Week | Display › Select records |
| `timeline` | start and end (Gantt: parent, dependencies, progress); a resource | start, end, resource | Rows by resource | `scale`, `date`, `rows` | window | list by day or resource | Display › Select records |
| `agenda` | a Date/Datetime and whose (Link or Select) | start, end, resource; a new record from a free time | Colour by | `cal`, `date`, `colour` | window | Day and Month; tray folded above | none |
| `tree` | a Link to the same DocType | the parent, plus `rankField` | Open all / Close all (its own row) | — | tree | drill-down list | Display › Select records |
| `matrix` | people (or things) × an axis of other records | a square, by its cell's gesture | — | `date` (with `day`) | page | a card per row, chips, switches in ⋯ | Display › Select records |

Default preview beside the list (`peek`): board, timeline, calendar, agenda, matrix. Sort is offered only where there is
no header (not in Calendar, Timeline, nor a Board with `rankField`); Group by only in Table and Grid.

### Table and Grid

### `TableMode`

**Internal**: `CollectionPage` mounts it for `table` and `feed` (SKILL.md: «TableMode is internal»; the guard's `INTERNAL`).
It is `DataTable` on the list's rows: elastic title, fixed-width columns from their kind, headers that sort on the server,
columns that fold by priority («2 columns hidden for space: find them in Columns»), groups with their counts, comfortable
or compact, tones, leading, row acts, sub-rows, cells that write through `list.change`, the server's totals, the column's
funnel writing the list's `f`, the pages in its foot. On a phone the kit's lines.

Declare `{ kind: 'table' }`; never import it. Props, for reading the code: `ModeProps<TableModeDecl>` plus `columns`
(required), `look` (`'table' \| 'feed'`), `density`, `sort`, `subtitleOf`, `groups`, `groupLabel`, `selectable`,
`selecting`, `stickyTop`, `acts`, `runAct`, `tone`, `leading`, `change`, `lockedReason`, `doctype`, `cellData`,
`serverTotals`, `subRows`, `openRows`, `conditions`, `filterInfo`, `loadValues`, `preview`, `window`, `canChange`. Emits
`ModeEmits` + `sort`, `toggleGroup`, `moreInGroup`, `folded`, `update:openRows`, `update:conditions`. Slots `#footer`,
`#window-<key>`. The table itself is in [kit-lists.md](kit-lists.md) «DataTable».

### `GridMode`

**For** records recognised by their picture or their face: products, equipment, people, files as cards of one height.
**Not for** files and pictures browsed as such (`MediaGallery`), nor comparing values across rows (`table`).

```ts
modes: [{ kind: 'table' }, { kind: 'grid' }]                    // the DocType's image field, else initials
modes: [{ kind: 'table' },
  { kind: 'grid', imageField: 'thumbnail_url', fullImageField: 'file_url', lightbox: true, cardFields: ['file_size'] },
  { kind: 'grid', initialsField: 'allocated_to', cardFields: ['priority', 'date', 'comments'] }]
```

**Declaration** (`GridModeDecl`): `imageField?` (an Attach Image; default the DocType's image field) · `cardFields?` (up
to three under the title; default the record's `facts`, else the List's columns after the title) · `initialsField?`
(without a picture, whose initials head the card: a person; default the title) · `lightbox?` (default `false`: a click on
the picture opens the kit's Lightbox over the cards' pictures; the title still opens the record) · `fullImageField?` (the
original behind a thumbnail) · `module?`, `can?`.

**Draws.** Picture (lazy) or initials on a colour from the name (the same name, the same colour everywhere); a broken
picture falls back to initials; title on two lines, the subtitle, up to three data drawn by their cells (a rich cell from
the list's loader: a count on a card is read once for the cards on screen); groups with their header (open/closed, «Load
more» per group); 8 skeleton cards while loading; the box to choose on the picture (on hover, always once something is
chosen). The person picks the data in Columns › «Card data».

Component props (the list passes them): `ModeProps<GridModeDecl>` + `columns` (required), `imageField`, `subtitleOf`,
`groups`, `selectable`. Emits `ModeEmits` + `toggleGroup`, `moreInGroup`.

**Phone.** One column, two from 600 px, then as many as fit (15 rem each). **Accessibility.** The card is a real link;
Lightbox gives focus back to the card's picture.

**Live.** `/kit/list?mode=grid` (ToDo, comments counted), `/kit/tree` (File with `lightbox`).

**Gotchas.** More than three `cardFields` are cut to three silently. Without an image field and without `initialsField`
the initials are the title's.

### Board

### `BoardMode`

**For** records that move through stages: a pipeline, a work queue, a status flow — lanes by a field, cards dragged between
them (and within, with `rankField`). **Not for** a process's history (`Timeline`), nor many values (more than a screen of
lanes: use a quick filter and the List).

```ts
modes: [{ kind: 'table' }, { kind: 'board', laneField: 'status' }]
modes: [{ kind: 'board', laneField: 'stage', lanes, rankField: 'rank', cardFields: ['customer', 'amount'],
          laneSummary: (value, rows) => formatCurrency(sum(rows, 'amount')) }, { kind: 'table' }]
```

**Declaration** (`BoardModeDecl`): `laneField` (required; Select or Link) · `lanes?: Lane[]` (`{ value, label, theme?,
locked? }`; default the Select's options in order, themed by `statusTheme`; a value found in the rows but not declared
gets its lane anyway) · `rankField?` (a Float: manual order inside a lane; without it cards follow the list's sort and a
drag changes only the lane) · `cardFields?` (up to three; default the record's facts) · `hideEmptyLanes?` (default shown)
· `laneSummary?(value, rows)` (a figure in each lane's header from its loaded cards; `value` null for «Without …») ·
`module?`, `can?`. The person may switch the lane field (Display › Columns by: the board's field and the DocType's Selects).

Component, for a demo or a tool: `ModeProps<BoardModeDecl>` + `laneSummary?` (wins over the declaration's). Slot `#empty`
(the empty board's message). Emits `change(row, patch)` (the lane value; the rank; extra `change`s for renumbered
neighbours), `create({ [laneField]: value, [rankField]: top })`, `more(laneValue)`, `update:selection`.

**Draws.** Lanes with a colour dot (with `theme`), the name, the total (`laneCounts`), a lock with its reason (`locked`), «+
New in X» (not on a locked lane nor «Without …»); «Without X» last, only when some row lacks the value; «Load more» and
«n of N» at a lane's foot; cards (`BoardCard`) whose title is the record's link stretched over the card, up to three
fields by their cells, a lock with the reason, a «⋯» with «Move to…», and with a rank «Move to top» / «Move to bottom»;
skeleton lanes while loading; «No cards to show» when empty.

**Gestures.** Pointer (`kit/dnd`: 4 px with a mouse, a 250 ms hold with a finger; edges auto-scroll; Esc cancels); a
refused lane says why on hover and on drop; «Without …» refuses («To clear Status, open the record»); a locked card does
not lift and says why. Rank: midpoint of the neighbours, top −1024, bottom +1024; after ~30 drops in one gap the cards
just above are renumbered (`planRank`).

**Keyboard.** The card's link is the handle: Enter opens; Space lifts; arrows choose lane and place; Home/End first and
last; Enter drops; Esc or Tab cancels; each step announced («Now in Done, position 2 of 5»). Without lifting, arrows move
focus between cards. Instructions are the `aria-describedby` of every card.

**Phone.** One lane at a time as tabs with their numbers, sticky at `--mode-sticky-top`; full-width cards; «⋯» opens the
`ActionSheet` («Move to …», top, bottom); no dragging.

**Live.** `/kit/board` (`pages/kit/BoardDemo.vue`: locked lane and card, «Without …», write failing on demand),
`/kit/list?mode=board`, `pages/examples/Pipeline.vue`. Tests `board-lanes.spec.ts`, `board-rank.spec.ts`,
`table-board.spec.ts`.

**Gotchas.** It fills its container's height: outside the list give the box a height. Without `rankField` «Move to top»
is absent and dropping inside the same lane does nothing. «+ New in X» shows whatever `create.can` says (see
[Gotchas](#gotchas-across-the-list)).

### `BoardCard`

**Internal**: one card of `BoardMode`, drawn from `cardFields` (the guard's `INTERNAL`). Props: `title`, `to`, `fields:
CardField[]` (`{ field, label, value, column?, loaded? }`), `locked?`, `selecting?`, `selected?`, `lifted?`, `ghost?` (the
drag ghost), `phone?`, `menu?`, `describedby?`, `row?`, `menuLess?`. Emits `toggle`, `keydown(event)`, `actions` (the
phone's «…»). A page never draws cards: declare a board.

### `planRank`

`planRank(ranks: readonly unknown[], index: number): { rank, renumber: { index, rank }[] }` — the rank for a card dropped at
`index` among a lane's other cards (top to bottom), and the cards above to renumber when the gap is under `MIN_RANK_GAP`
(10⁻⁶; Frappe keeps nine decimals). Used by `BoardMode` and `TreeMode`; for a product's mode that orders by hand. Each
renumbered card is one more `change`.

### `rankBetween`

`rankBetween(before: number | null, after: number | null): number` — the midpoint, or ∓`RANK_STEP` (1024) at an end, 0 in an
empty lane. No renumbering: prefer `planRank`.

### Calendar

### `CalendarMode`

**For** records with a date or a span seen by month, week, day or as an agenda list, moved by dragging or «Reschedule…».
**Not for** giving work to people (`agenda`, `timeline` with `resourceField`, `ResourceTimeline`), nor the next few days on
a dashboard (`AgendaList`).

```ts
modes: [{ kind: 'table' }, { kind: 'calendar', startField: 'date' }]
modes: [{ kind: 'calendar', startField: 'starts_on', endField: 'ends_on', allDayField: 'all_day',
          fieldtype: 'Datetime', colourField: 'status', views: ['month', 'week', 'agenda'], snapMinutes: 30 }]
```

**Declaration** (`CalendarModeDecl`): `startField` (required; Date or Datetime) · `endField?` (without it an item is a point;
a Date one is all-day) · `fieldtype?: 'Date' | 'Datetime'` (to write on an empty window; default read from the values, else
Datetime) · `allDayField?` (a Check; with Date fields every item is all-day) · `colourField?` (a Select: colour through
`lanes` or the status themes) · `lanes?` · `views?: ('month' | 'week' | 'day' | 'agenda')[]` (default all four; the first
is the default view) · `snapMinutes?` (15) · `module?`, `can?`. Display › «Colour by» switches the colour field (`colour`).

Component, for a demo or a tool: `ModeProps<CalendarModeDecl>` + `canCreate?` (default `true`: empty space creates);
`v-model:view`, `v-model:date` (the list keeps them as `cal`, `date`). Emits `change` (only the fields changed, Frappe
strings), `create(defaults)` (a click is an hour; a drag its span; a day without time starts at 09:00, or all-day with
`allDayField`), `range(from, to)` (each new window, `[from, to)` in the person's days), `update:selection`.

**Views.** Month (multi-day items as one bar; «+N more»; the day's number opens the Day); Week and Day («All day» row,
then hours from 07:00; overlaps side by side; the red «now» line in the person's zone; a DST day dashed and said);
Agenda (days as a list). First row (sticky, 44 px, never wraps): ‹ Today ›, the period, the views, the legend only when it
fits, «Unscheduled (N)» (its icon and count under 880 px). Weeks start on System Settings' first day.

**Writes.** Datetime → `toFrappeDatetime` (site zone); Date → `YYYY-MM-DD`; all-day on a Datetime → `day 00:00:00` to
`day 23:59:59` plus `allDayField: 1`, as the Desk.

**Gestures.** Drag to move (snaps; in Month by days, the time stays); pull the lower edge to lengthen (Week, Day); click
or drag on empty space → `create`; drag from the tray onto the grid. Finger: hold, then drag; a quick swipe scrolls.

**Keyboard.** Each item is a link (Enter opens). Space lifts; arrows move (Month: day and week; Week/Day: day and 15
minutes); Shift+↑/↓ the end; Enter drops; Esc cancels; each step announced. Shift+F10, the menu key or right-click open
the menu: «Reschedule…» (day and start time, the length stays); a tray row has «Schedule…». While choosing, a click
chooses and the menu is quiet.

**States.** Skeleton of its shape; `lockedReason`: no drag, a lock, the reason on the item and on a refused gesture
(recurrence occurrences are locked so); the tray hides for a reader who can change nothing and has nothing waiting. A
list that cannot be changed at all (`mayChange` false: `readOnly`, or no `canChange`) draws no lock on each item — the
list says why once — has no tray unless something waits in it, and makes nothing on empty space (an expiry calendar).

**Phone.** Under `sm`, and — when `phone` is not given — in a room under 640 px (beside a panel, on a tablet): Agenda
first, no Week, views in a menu, the item's menu an `ActionSheet`.

**Live.** `/kit/calendar` (`pages/kit/CalendarDemo.vue`: 60 items, a Date-only DocType, a locked item, four unscheduled, a
failing write, a simulated person's zone; the last `change` printed), `/kit/list?mode=calendar`. Tests
`calendarMode.spec.ts`.

**Gotchas.** A Date end is the last day **included**. The list passes `phone` always, so inside a list the room rule does
not apply. The «Reschedule…» dialog's `DateCalendar` takes the week's first day from the language, not System Settings.

### Timeline

### `TimelineMode`

**For** a plan over time: a Gantt (a tree by `parentField`, finish-to-start arrows, progress, milestones, the critical
path), or with `resourceField` rows by person or machine holding many bars (overlaps stacked and flagged) — the base of a
dispatch tool. **Not for** the steps of one process (`Timeline`), a month of appointments (`calendar`), a dispatch board
with capacity and a queue (`ResourceTimeline`).

```ts
modes: [{ kind: 'timeline', startField: 'exp_start_date', endField: 'exp_end_date',
          parentField: 'parent_task', dependsOnField: 'depends_on', progressField: 'progress', milestoneField: 'is_milestone' }]
modes: [{ kind: 'timeline', startField: 'date', endField: 'date', resourceField: 'allocated_to', scales: ['week', 'month', 'quarter'] }]
```

**Declaration** (`TimelineModeDecl`): `startField`, `endField` (required) · `resourceField?` (Link or Select: rows by
resource; without it, one row per record) · `resources?: Lane[]` (default the values found) · `parentField?` (Gantt tree)
· `dependsOnField?` (names comma-separated, a list, or child-table rows with `task`) · `progressField?` (0–100) ·
`milestoneField?` (a Check: a diamond) · `scales?: ('day' | '3days' | 'week' | 'month' | 'quarter')[]` (default day,
week, month, quarter; `3days` only when asked) · `snapMinutes?` (15) · `module?`, `can?`. Display › «Rows by <resource>»
switches to one row per record (`rows=record`).

Component (a demo, a tool): `ModeProps<TimelineModeDecl>` + the tool props (`tool.ts`, all optional):

| Prop | Default | What it does |
|---|---|---|
| `modeBar` | `true` | The first row (‹ Today ›, period, scales, «Unscheduled»). Off: drive it with the exposed methods. |
| `tray` | `true` | The built-in «Unscheduled» tray. Off: pass rows in `unplaced`, start drags with `pressTray`. |
| `canCreate` | `true` | Drawing on an empty stretch creates. |
| `shading(lane, from, to)` | — | `TimelineShade[]` behind a row: `off` (outside hours, light) or `away` (hatched, `label`; nothing drops there). |
| `checkDrop(row, lane, span)` | — | `{ refuse?, warn? }` asked while dragging, lifting and rescheduling. |
| `conflictPolicy` | `'warn'` | `'block'`: a drop over another bar of the row is refused («Overlaps …»). |
| `barTheme(row)` | the row's theme | A bar's colour from its record. |
| `barDetails(row)` | — | More words for the tooltip and the accessible name. |
| `barWarning(row)` | — | A red ⚠ with these words. |
| `barActions(row)` | — | `{ label, icon?, onClick }[]` after «Reschedule…». |
| `labelWidth` | 200 by resource, 240 Gantt, 150 narrow | px of the label column. |
| `laneHeight` | — | Minimum px of a resource row (bars centred). |
| `hourWidth` | 48 | px per hour at the day scale. |
| `durationOf(row)` | an hour | Minutes a row dropped from the tray lasts. |
| `link(from, to)` | — | Dependencies drawn by hand: a handle at a bar's end dragged onto another bar; the page writes it. |

`v-model:scale`, `v-model:date` (anchor day; the list keeps `scale`, `date`). Slots `#resource-label="{ lane, index }"`
(`lane`: `value`, `label`, `theme`, `locked`, `count`, `overlaps`) and `#bar="{ bar, row }"` (the inside of an ordinary
bar; frame, colours and states stay the mode's). **Exposed:** `shiftPeriod(n)`, `goToday()`, `setScale(s)` (keeps the
middle in view), `pressTray(event, name)`, `openReschedule(name, from?)`, `focusBar(name)`, `gesture` (computed: a drag
or a lift under way). Emits `change`, `create` (fields pre-written), `range(from, to)` (first view and each new window, a
period of margin each side), `update:selection`.

**Draws.** Weekends shaded, a «now» line, labels by `Intl`; a 23/25-hour day really has 23/25 columns; the critical path in
red; a warning when a move makes a dependant start before its predecessor ends («Dependants are not moved: check the
plan.»); «Collapse all / Expand all» on a Gantt; «2 overlapping» on a resource row; row skeletons while `loading`; only
rows on screen in the DOM (420 rows at ~16.7 ms a frame); «Nothing planned in this period.».

**Gestures.** Drag a bar to move, an edge to resize, onto another row to change resource; draw on empty space to create;
drag from the tray. Gantt in whole days; Datetime snaps to `snapMinutes` at day and week, whole days at month and quarter.

**Keyboard.** Each bar is a link (Enter opens). Space lifts; ←/→ one step; Shift+←/→ the end; ↑/↓ the resource; Enter or
Space drops; Esc cancels; Tab cancels; each step announced. Not lifted: ↑/↓ to the bar above or below, ←/→ along a
resource row. Shift+F10, the menu key, right-click or «⋯»: «Reschedule…» / «Schedule…».

**Phone.** No chart: a list grouped by day (Gantt, a month) or by resource (a week) with ‹ Today ›; «Reschedule…» from
the `ActionSheet`.

**Live.** `/kit/timeline` (`pages/kit/TimelineDemo.vue`: a 30-task project and eight technicians' week),
`/kit/list?mode=timeline`. Tests `timeline.spec.ts`, `timeline-tool.spec.ts`, `timeline-chips.spec.ts`.

**Gotchas.** Fills its parent's height: put it in a flex column with a height. Only finish-to-start, no lags, no
auto-scheduling, no baseline; working days of the critical path are the language's weekend, no holidays. A Date end is
the last day included.

### `RescheduleDialog`

**For** «Reschedule…» on a timeline bar: the same change as a drag, without a pointer (rule 2). The timeline opens it; a
page does not. A tool on `TimelineMode` uses the exposed `openReschedule(name)` instead. (The calendar has its own,
internal.)

```vue
<RescheduleDialog v-model:open="open" :title="row.subject" kind="datetime" :span="{ start, end }"
  :duration="3_600_000" :snap-minutes="15" :lanes="lanes" :lane="row.resource" :lane-label="__('Technician')"
  @save="(span, lane) => write(span, lane)" />
```

Props: `title` · `kind: 'date' | 'datetime'` · `milestone?` · `span: TimeSpan | null` (none: an unscheduled row) ·
`duration` (ms, for an unscheduled row) · `lanes?: { value, label, locked? }[]` · `lane?` · `laneLabel?` · `snapMinutes`
· `zone?` (the person's) · `phone?` (one month on the calendars). `v-model:open`. Emits `save(span, lane)`. Dates with
the kit's calendars (`DateCalendar`, `DateRangeCalendar`), times with frappe-ui's `TimePicker`, the row with a `Select`;
moving the start day carries the end.

### Agenda

### `AgendaMode`

By path: `kit/modes/agenda/AgendaMode.vue` (not in the barrel; declared, never imported).

**For** records with a start and somebody (or something) they belong to — visits by technician, shifts by person,
bookings by room: one column per resource, time running down; a week of one resource or of everybody; a month. **Not for**
dates without a «whose» (`calendar`), a plan with dependencies (`timeline`), a dispatch tool (`ResourceTimeline`).

```ts
modes: [{ kind: 'agenda', startField: 'date', resourceField: 'allocated_to' }]
modes: [{ kind: 'agenda', startField: 'starts_on', endField: 'ends_on', resourceField: 'technician',
          resources, colourField: 'kind', whatField: 'subject', whereField: 'site', views: ['day', 'week'],
          snapMinutes: 15, defaultMinutes: 60 }]
```

**Declaration** (`AgendaModeDecl`): `startField`, `resourceField` (required; a User Link draws faces) · `endField?`
(without it an item lasts `defaultMinutes`) · `fieldtype?` · `allDayField?` · `resources?: Lane[]` (columns in order;
then any value the loaded records have) · `colourField?`, `lanes?` · `whatField?`, `whereField?` (a block's second and
third line) · `views?: ('day' | 'week' | 'month')[]` (default all; the first is the default) · `snapMinutes?` (15) ·
`defaultMinutes?` (30) · `module?`, `can?`.

**Draws.** The mode's row: ‹ Today ›, the period, the views, «All resources» (`WhosePicker`: some, or one for a week),
«Unscheduled (N)»; Day: a column per resource; Week of one: its days; Week of all: each one's days side by side; Month:
entries with initials. Date records and items of a day or more sit in «All day» above the hours and in the month.
Locked items carry a lock mark with the reason.

**Gestures.** Move to another time or column (`change` with start, end, and `resourceField` when it changes); pull the
lower edge (end); drop a tray row on a column; a free time creates with the time and the resource. Only **Datetime**
items move; a finger opens the record (no dragging).

**Phone.** Day and Month (no Week); the tray folded above.

**Live.** `/kit/agenda` (`pages/kit/AgendaDemo.vue`, in memory with times), `/kit/list?mode=agenda` (ToDo by assignee,
all-day). Tests `agenda.spec.ts`.

**Gotchas.** No keyboard move and no «Reschedule…» (rule 2 is not met yet: a person without a pointer opens the record);
no selection (Display › Select records is not offered). Rows without a resource go to the tray, not to a column.

### Tree

### `TreeMode`

**For** a hierarchical DocType (accounts, locations, item groups, File's folders) walked as a tree and moved by dragging,
«Move to…» or the keyboard. **Not for** rows that open into their parts (`DataTable` / `defineCollection({ subRows })`),
nor a tree the page holds itself (`TreeView`).

```ts
modes: [{ kind: 'tree', parentField: 'parent_location' }, { kind: 'table' }]
modes: [{ kind: 'tree', parentField: 'folder', isGroupField: 'is_folder', rankField: 'idx', allowRoot: false,
          rowFields: ['file_size'], openLevels: 2 }]
```

**Declaration** (`TreeModeDecl`): `parentField` (required; a Link to the same DocType) · `isGroupField?` (a Check: only
these take children; default any row) · `rankField?` (a Float: dropping between rows writes it, `planRank`) · `rowFields?`
(up to three at the row's end) · `allowRoot?` (default `true`; `false` forbids the top level) · `openLevels?` (default 1)
· `module?`, `can?`.

**Draws.** «Open all», «Close all» (sticky); a note «3 greyed rows do not match the filters: they show where the others
are.»; ancestors of matches greyed, without a box, not counted; a row whose parent is missing at the top level with «In
X»; folder or file icons with `isGroupField`; locked rows say why. With filters every ancestor of a match is open. Reads
at most 1,000 matching records, then their ancestors (the list says so past it).

**Gestures and keyboard.** Dragging onto a row puts it inside (`change(row, { [parentField]: new })`), with `rankField`
above or below too; never into itself or a descendant. Enter or a click opens the record; Space lifts the row (said in
its tooltip and `aria-keyshortcuts`), ↑/↓ place, Enter drops, Esc cancels; «Move to…» in the row's menu (Shift+F10). ARIA
tree from Reka (one Tab stop, →/← open/close, type-ahead).

**Phone.** One level at a time with a breadcrumb; «…» opens the `ActionSheet`.

**Live.** `/kit/tree` (`pages/kit/TreeDemo.vue`, the File DocType as a tree: `pages/kit/collections.ts`
`fileTreeCollection`). Tests `tree.spec.ts`.

**Gotchas.** No virtual rows: thousands of open rows weigh. A folder of File moved by writing `folder` does not rename
its path: lock it (`lockedReason`) and move it where Frappe's `move_file` runs.

### Matrix

### `MatrixMode`

By path: `kit/modes/matrix/MatrixMode.vue` (declared, never imported).

**For** people (or things) × an axis of other records — who holds which skill, who may do which method, who has which
course — each square a kit cell, ticked where it stands. **Not for** one record's conditions thing by thing
(`ConditionGrid`), nor a table of the page's own (founding rule 30: never a matrix drawn by hand).

```ts
modes: [{ kind: 'table' }, { kind: 'matrix', axis: { doctype: 'Skill', label: 'skill_name' },
          cells: { field: 'skills' }, cell: { kind: 'toggle', options: { look: 'check' } } }]
modes: [{ kind: 'table' }, {
  kind: 'matrix',
  axis: { method: 'boilerplate.api.dispatch.skills' },
  cells: { method: 'boilerplate.api.dispatch.resource_skills', watch: ['Resource Skill'] },
  cell: { kind: 'toggle', options: { look: 'check' } },
  write: { method: 'boilerplate.api.dispatch.set_resource_skill' },
  rowsLabel: __('Resource'), day: true,
  foot: (counts, rows) => ({ text: __('{0} of {1}', [counts.Performs ?? 0, rows]), tone: counts.Performs ? null : 'warning' }),
  can: 'people.team',
}]
```

**Declaration** (`MatrixModeDecl`): `axis` (required): `{ doctype, label?, hint?, filters?, sort? }` read with the person's
permissions, or `{ method, args? }` answering `[{ value, label, hint? }]` — at most 200 columns · `cells` (required):
`{ method, args?, watch? }` receiving `names` (JSON), `args` (and `as_of` with `day`), answering `{ [row]: { [axisValue]:
{ value, note?, why?, locked?, counts? } } }`; or `{ field }`, the row's own list of axis values (written through the list's
door) · `cell` (required): a kit cell without its field (`status`, `level`, `toggle` with `look: 'check'`, `check`,
`icon`…) · `write?: { method, args? }` (`name`, `column`, `value`, `as_of?` → the square; without it and without `cells:
{ field }`: read-only) · `day?` (squares judged on a day: today unless one is chosen, `date` in the address) · `rowsLabel?`
(first column's heading; default the title column's) · `foot?(counts, rows)` (`{ text, tone? }`, the column's foot) ·
`module?`, `can?`. `lockedReason` (the list's) and a square's `locked` say why a square refuses.

**Draws.** Sticky head, first column and foot; each square a kit cell with its note under it and `why` as its tooltip;
loading and «Could not be read» per row; the foot counts what each column holds in the rows read («How many on this page»
when there are more). A computed state is never written: its click opens the row beside the list.

**Keyboard.** An ARIA grid: one Tab stop; arrows; Home/End (Ctrl: first/last square); Page Up/Down by ten rows; the cell's
own gesture (Space on a toggle).

**Phone.** A card per row with the axis values it holds as chips; the switches in «⋯».

**Live.** Dispatch › Resources (`pages/dispatch/resources.ts`, example:dispatch). Tests `matrix.spec.ts` (its pure rules,
`kit/modes/matrix/matrix.ts`: the loader's column, squares, locks, counts, foot, keyboard, chips — the mode's own, not for
pages), `collection-loaded.spec.ts`. Server: `cells(names, [as_of])` under the capability that reads the rows, one query
for all; `write(name, column, value, [as_of])` under the one that changes them; one function decides a lock for both.

**Gotchas.** A square writes only by a cell whose kind writes by gesture (`toggle` in this version); any other cell is
read-only whatever `write` says. Who may not change the records (`canChange`) reads it with no lock on every square.

### `useMatrixAxis`

`useMatrixAxis(axis: MaybeRefOrGetter<MatrixAxis>) → { columns: Ref<MatrixColumn[] | null>, error: Ref<unknown>, retry() }`
(`@/kit/modes/matrix`). The axis of a matrix, read again when the declaration says another one. For a product's mode that
crosses rows with the same kind of axis; the matrix mode uses it. Not a list of choices for a field (`Combobox`).

### `readAxis`

`readAxis(axis: MatrixAxis): Promise<MatrixColumn[]>` (`@/kit/modes/matrix`) — the axis once, at most `MAX_COLUMNS` (200):
a DocType through `frappe.client.get_list` (the person's permissions, `filters` in the address's language), or the
product's method. Prefer `useMatrixAxis` in a component.

---

## A product's own mode

When the kit has no mode for what the person does (a map of sites): never a page with its own switch (founding rule 30,
decision 0045). Extend `ModeKinds`, write the component as a mode, register it once at start-up.

### `registerMode`

`registerMode(kind, load, look): void` (`@/kit`).

```ts
// src/modes/map/types.ts
import type { BaseModeDecl } from '@/kit/collection/types'
export interface MapModeDecl extends BaseModeDecl { kind: 'map'; latField: string; lngField: string }
declare module '@/kit/collection/types' { interface ModeKinds { map: MapModeDecl } }

// src/main.ts (once, beside kit/modes/register.ts)
registerMode('map', () => import('./modes/map/MapMode.vue'), {
  icon: 'lucide-map', label: () => __('Map', null, 'List mode'), phone: 'own',
  module: 'sites', reads: 'all', fields: (d) => [d.latField, d.lngField], keys: ['zoom'],
})

// MapMode.vue
const props = defineProps<ModeProps<MapModeDecl>>()
const emit = defineEmits<ModeEmits>()
// a page then declares: modes: [{ kind: 'table' }, { kind: 'map', latField: 'lat', lngField: 'lng' }]
```

**`look` (`ModeLook<D>`):** `icon` (required, written out: `'lucide-…'`, so Tailwind builds it) · `label` (required, a
function, translated when drawn) · `phone` (required: `'own'` lays itself out for `phone`; `false` not offered there) ·
`module?` (off: not offered) · `reads?: 'page' | 'all'` (default a page with the pages; `all` up to 500) · `fields?(decl)`
(row fields to fetch) · `loads?(decl, state)` (kit cells read once for the rows on screen through the list's loader; the
mode reads them with `loadedOf`) · `keys?` (its settings in the address and saved views; `[a-z][a-z0-9]{0,15}`, never a
list key nor another product mode's) · `select?: 'more' | 'boxes'` (default choosing from Display › Select records) ·
`peek?` (default `true`: a click previews beside the list).

**The component** receives `ModeProps<D>`, emits `ModeEmits`: rows arrive filtered; it never reads rows of its own (per-row
data through `loads`); every write through `emit('change', row, patch, how?)`; a row it cannot place stays in a «Without
…» of its own; its settings in `modeState` / `update:modeState`; during a gesture `useCollectionDragging()`.

**Guards.** A kit kind (`KIT_MODES`) is refused, as is a bad name or key (an error in development, the console in
production); `tests/unit/product-mode.spec.ts` proves a product's mode end to end. **Gotcha:** until registered, a declared
mode is simply not offered, and `?mode=<it>` falls back to the first.

### `unregisterMode`

`unregisterMode(kind): void` — takes a product's mode back (a test, a demo that lent one). Table, Feed and Grid always stay.

### `isModeRegistered`

`isModeRegistered(kind): boolean` — Table, Feed, Grid, or a registered loader.

### `modeRegistration`

`modeRegistration(kind): ModeLook | null` — the kit's look for a kit kind, else what a product registered.

### `modeOffered`

`modeOffered(decl, phone = false): boolean` — whether a declared mode shows now: registered, its look's and declaration's
`module` on, `can` passes, and on a phone only with `phone: 'own'`. The list's own test; a page rarely needs it.

### `modeComponent`

`modeComponent(kind): Component | null` — a registered mode's component, loaded the first time it is shown (not Table or
Grid). `CollectionPage` mounts it; a page never does.

### `modeLook`

`modeLook(kind): { icon, label }` — the icon and translated name of a mode (a kind nobody registered: its name and
`lucide-layout-list`). For a product's own help text or a test.

### `useCollectionDragging`

**For** a mode (the kit's or a product's) to say a gesture is under way, so the list holds realtime refreshes until it
ends: a card must not jump from under the pointer. **Not** the drag itself (`usePointerDrag`, `useKeyboardMove`).

```ts
import { useCollectionDragging } from '@/kit'
const dragging = useCollectionDragging()   // { start, end }
onPointerDown: dragging.start()            onDrop / onCancel: dragging.end()
```

Outside a list (a demo, a tool) both do nothing. `CollectionPage` already holds on any press inside a mode until the
pointer is released; call it for keyboard lifts and long gestures. Live: `kit/collection/dragging.ts`,
`pages/examples/complex/ProjectTasks.vue`.

### `provideCollectionDragging`

`provideCollectionDragging(onEnd): CollectionDragging` (`{ active, start, end }`) — the list's side, provided once by
`useCollection`; `onEnd` runs the deferred refresh. Only a container that hosts modes outside the common list provides it.

---

## Time helpers for a tool

Pure functions under `TimelineMode`, exported for a product's mode or a tool that draws time the same way (decision 0013).
Never to draw a second timeline beside the kit's: declare `{ kind: 'timeline' }` or use `ResourceTimeline`.

### `useTimeScale`

**For** the reactive time axis of a product's mode: a scale and an anchor day (refs the caller owns, so the list keeps them
in the address) give the period, the window drawn around it, its label and the scale.

```ts
import { useTimeScale } from '@/kit'
const scale = ref<TimelineScale>('week'); const anchor = ref(today())
const { period, window, timeScale, label, shift, goToday } = useTimeScale({
  scale, anchor, zone: () => userZone(),
  dayWidth: (s) => (s === 'week' ? 180 : undefined), hourWidth: (s) => (s === 'day' ? 64 : undefined),
})
watch(window, ([from, to]) => emit('range', from, to), { immediate: true })
// timeScale.value.x(instant), .instantAt(x), .snap(t, 15), .top / .bottom ticks, .shade (weekends)
```

Options: `scale` (required ref), `anchor` (required ref), `zone?`, `dayWidth?(scale)`, `hourWidth?(scale)`. Returns
`period` ([first day, day after]), `window` (a period of margin each side), `timeScale` (`TimeScale`: `scale`, `zone`,
`from`, `to`, `days`, `starts`, `lefts`, `width`, `x()`, `instantAt()`, `dayIndexOf()`, `boundaryNear()`, `snap()`, `top`,
`bottom`, `shade`), `label`, `shift(n)`, `goToday()`. A day of 23 or 25 hours still fills its column; hour ticks skip and
repeat at DST like the clock. Live: `kit/modes/timeline/useTimeScale.ts`, `/kit/timeline`.

### `createTimeScale`

`createTimeScale(scale, from, to, options?): TimeScale` — the scale for the days `[from, to)`. Options: `zone`, `locale`,
`hour12`, `firstDay` (0 = Sunday), `weekend` (weekdays off), `hourWidth`, `dayWidth`, `today`. Widths: `HOUR_WIDTH` 48
(day), `HOUR_WIDTH_3DAYS` 20, `DAY_WIDTH` week 120 / month 28 / quarter 8.

### `periodOf`

`periodOf(scale, day, firstDay?): [Day, Day]` — the period a day falls in (a day, three days, a week from `firstDay`, a
month, a quarter).

### `windowOf`

`windowOf(scale, day, firstDay?): [Day, Day]` — the period plus one period each side: what a timeline draws and reads.

### `shiftPeriod`

`shiftPeriod(scale, day, n): Day` — the same day `n` periods later (‹ and ›).

### `periodLabel`

`periodLabel(scale, [from, to], locale?): string` — the period's name in the app's language («November 2026», «Q4 2026»,
«17–23 Nov 2026»).

### `isHourly`

`isHourly(scale): boolean` — `day` and `3days` have hours on their axis. `SCALES` is the default list (day, week, month,
quarter).

### `hourWidthOf`

`hourWidthOf(scale): number` — px per hour of an hourly scale (20 at `3days`, else 48).

### `weekendDays`

`weekendDays(locale?): number[]` — weekend weekdays from the language (`Intl` week info), else Saturday and Sunday.

### `moveSpan`

`moveSpan(scale, span, dx, rules): TimeSpan` — a span dragged by `dx` px. `rules: SpanRules` = `{ kind: 'date' |
'datetime', scale, snapMinutes, zone? }`: Date spans and the month/quarter scales move by whole days (the time of day
stays); others snap on the person's wall clock.

### `resizeSpan`

`resizeSpan(scale, span, edge: 'start' | 'end', dx, rules): TimeSpan` — one edge dragged; never shorter than one step.

### `drawSpan`

`drawSpan(scale, x0, x1, rules): TimeSpan` — a span drawn on an empty stretch (whole days when moving by days).

### `placeSpan`

`placeSpan(scale, px, duration, rules): TimeSpan` — where a span of `duration` lands when dropped at `px` (from a tray).

### `stepSpan`

`stepSpan(span, n, 'move' | 'resize', rules, zone?): TimeSpan` — one keyboard step (a day, or `snapMinutes`).

### `shiftDays`

`shiftDays(instant, n, zone?): number` — the same wall-clock time `n` days later (a Date's midnight stays a midnight).

### `movesByDays`

`movesByDays(rules): boolean` — whether gestures move by whole days (a Date span, or the month and quarter scales).

### `readStart`

`readStart(value, zone?): number | null` — the instant a field's value starts (a Date: the person's midnight).

### `readEnd`

`readEnd(value, zone?): number | null` — the instant it ends (a Date: the midnight **after** it, since the day is included).

### `writeStart`

`writeStart(instant, kind, zone?): string` — a start as the field's value (`YYYY-MM-DD`, or a site-zone Datetime).

### `writeEnd`

`writeEnd(instant, kind, zone?): string` — an end as the field's value (a Date: the last day included).

### `kindOf`

`kindOf(rows, field, fallback): 'date' | 'datetime'` — Date or Datetime from the first value found in the rows.

### `formatSpan`

`formatSpan(start, end, kind, milestone?, zone?): string` — «17–20 Nov» or «Tue 17 Nov, 10:00 – 11:30» in the person's
language (tooltips, announcements, phone rows).

### `workingDays`

`workingDays(weekend: number[]): (day) => boolean` — a working-day test from the weekend weekdays.

### `workingTime`

`workingTime(instant, isWorking, zone?): number` — a number that grows on working days only (one day = 1), so a weekend
between two tasks is no slack. Feed it to `computeCriticalPath`.

### `computeCriticalPath`

`computeCriticalPath(tasks: PlanTask[], links: PlanLink[], tolerance = 0): CriticalPath` — `{ critical, slack, driving,
violations, ignored }` for a plan with finish-to-start links set by hand; cycles and missing tasks are ignored and listed.

### `linkKey`

`linkKey(link): string` — `from>to`, the key of `CriticalPath.driving`.

### `stackSpans`

`stackSpans(spans: { id, start, end }[]): { placed: Map<id, { sub, overlaps }>, rows }` — overlapping spans of one row in
sub-rows (first free, by start); spans that only touch do not overlap.

### `flattenTree`

`flattenTree(nodes: { id, parent }[], collapsed: ReadonlySet<string>): { id, depth, hasChildren, expanded }[]` — a Gantt's
rows in tree order; an unknown parent makes a root; a cycle is broken.

### `offsetsOf`

`offsetsOf(heights): number[]` — running offsets of rows (`heights.length + 1` numbers).

### `rowAt`

`rowAt(offsets, y): number` — the row holding `y`, clamped.

### `visibleRows`

`visibleRows(offsets, top, height, overscan = 4): [first, last)` — the rows to put in the DOM (windowing).

### `parseNames`

`parseNames(value): string[]` — predecessors from «A, B», `['A', 'B']` or child-table rows with `task`.

---

## The address and the filters

The list's state lives in the address (`kit/collection/query.ts`): `?view=open&mode=board&q=boiler&f=status:is:Open&f=date:before:@today&sort=-modified&group=status&page=2`,
plus the modes' keys `lane`, `cards`, `empty`, `colour`, `rows` (set by the list from Display) and `cal`, `date`, `scale`
(set by the mode with `update:modeState`), plus a product mode's own keys. A link opens the same list for a colleague;
`@me` and `@today` mean the reader. `f=` (empty) says «no filters» on a view that has some. A view named with only part of
what it holds (`?view=open&q=boiler`) brings the rest. Any other key of the page stays untouched. Operators by field kind
(`OPERATORS`): text `has is not set unset` · choice and link `is not set unset` · date and datetime `on before after set
unset` · number `is lt gt set unset` · check `is`. `is`/`not` take comma-separated values (any of). «before» never
counts an empty date. The person's views live on the server (`Boilerplate User Settings`, at most 20 per page, `v: 1`).

A page rarely calls these: `useCollection` does. They are for tests, a page that builds a link to a list, or a tool.

### `readState`

`readState(query: LocationQuery): ListState` — `{ view, mode, q, f[], sort, group, page, extra }` from the route's query
(`page` only 2–999999). Constants: `LIST_KEYS` (`view mode q f sort group page`), `MODE_KEYS`.

### `writeState`

`writeState(state): Record<string, string | string[] | undefined>` — back to query keys, empty ones `undefined` (removed).
To link to a list: `{ name: 'Notes', query: writeState({ ...emptyState, view: 'open', f: ['status:is:Open'] }) }` — or
just write the query by hand in the same shape.

### `modeKeys`

`modeKeys(): string[]` — the kit's mode keys plus the ones products' modes registered.

### `parseCondition`

`parseCondition('status:is:Open'): Condition | null` — `{ field, op, value }` (the value may hold colons).

### `formatCondition`

`formatCondition(c): string` — back to `field:op:value` (`field:set` without a value).

### `toFrappeFilters`

`toFrappeFilters(conditions, fields, { user, today }): [field, op, value][]` — Frappe filters, ANDed; tokens resolved; dates
on a Datetime turned into the person's day bounds in the site zone. A condition on a field not in `fields` or with an
operator its kind has not is **dropped** (the list says the applied ones).

### `conditionWords`

`conditionWords(c, fields): string` — «Status is Open», «Date before today».

### `filterSummary`

`filterSummary(state, fields): string` — «Search “boiler” · 3 filters active: Status, Priority, Date» (five names, then «…»).

### `opWords`

`opWords(): Record<Operator, string>` — the operators in words, translated.

### `autoColumns`

`autoColumns(info: DocTypeInfo | null): { field }[]` — what `columns: 'auto'` resolves to: the title field (else `name`), up
to six In List View fields in the DocType's order, `modified`.

### `stripHtml`

`stripHtml(value): string` — the text of an HTML value (a ToDo's description as a title), spaces folded.

### `oneWayCollection`

`oneWayCollection(decl): string[]` — what a declaration breaks of «one way to do each thing» (founding rule 1): an act on
the selection writing a `bulkEdit` field, a quick filter also in `filterFields`, two acts with one name. Logged in
development; asserted for every `*Collection()` by `tests/unit/one-way.spec.ts`.

### `oneWayListActs`

`oneWayListActs(decl): Act[]` — the acts as the list offers them: one writing a `bulkEdit` field becomes `on: 'row'`.

### `writesBulkField`

`writesBulkField(act, decl): boolean` — whether an act's `patch` writes a field «Edit…» sets (a function patch is read on an
empty row, best effort).

---

## A document's lines

`kit/grid/lines` — the engine behind `DataTable :lines` (decisions 0024, 0027, 0029 §3 bis; founding rule 22). How the
table draws them (pop-up, ⋯, phone cards, row mode) is in [kit-lists.md](kit-lists.md) «The lines of a document» and
docs/KIT.md «Le righe di un documento». **Never** fields in a `v-for` over `lines`/`items`, never `DataTable :rows` of a
document's lines, never `EditableTable`, `DataGrid`, `useRowEdit`, `LinePanel`, `lines.sheet`
(`tests/unit/lines-sources.spec.ts` reads every source).

Live: `/kit/lines` (`pages/kit/LinesDemo.vue`; every state: `pages/kit/lines/LinesDoc.vue`; saved at once
`LinesAtOnce.vue`; `?mode=row` for either way; small: `pages/kit/lines/catalogLines.ts`); `pages/examples/WorkOrderForm.vue`,
`QuoteRecord.vue`, `InvoiceRecord.vue`, `complex/TimesheetEdit.vue` (row mode), `complex/InspectionReport.vue` (at once).

### `defineLines`

**For** declaring a document's lines once: a quote's, an invoice's, an expense report's, a timesheet's (`mode: 'row'`).
**Not for** rows of a page that are no document's lines (`defineTable`), nor a list of records.

```ts
import { defineLines } from '@/kit'
export const expenseLines = defineLines({
  key: 'expense.lines', label: __('Expenses'), main: 'description',
  fields: [
    { key: 'description', label: __('Description'), type: 'text', priority: 1, required: true },
    { key: 'amount', label: __('Amount'), type: 'currency', priority: 1, sum: true },
  ],
})
```

Fuller:

```ts
export const quoteLines = defineLines({
  key: 'quote.lines', label: __('Lines'), main: 'description', sections: true, notes: true,
  // mode: 'row',   — typed in the row (a timesheet, a budget); default 'dialog', the row's pop-up
  fields: [
    { key: 'description', label: __('Description'), type: 'text', priority: 1, pin: 'left', required: true },
    { key: 'item', label: __('Item'), type: 'link', doctype: 'Item', priority: 2 },
    { key: 'qty', label: __('Qty'), type: 'float', priority: 1, required: true, warn: (v) => (Number(v) > 100 ? __('Sure? More than 100.') : null) },
    { key: 'price', label: __('Price'), type: 'currency', priority: 1, currency: 'EUR' },
    { key: 'discount', label: __('Disc. %'), type: 'percent', priority: 2 },
    { key: 'vat', label: __('VAT'), type: 'select', priority: 2, options: [{ value: '22', label: '22%' }, { value: '10', label: '10%' }] },
    { key: 'amount', label: __('Amount'), type: 'currency', priority: 1, pin: 'right', sum: true,
      compute: (r) => roundMoney(r.qty * r.price * (1 - (r.discount || 0) / 100)), why: __('Calculated: quantity × price, less the discount.') },
    { key: 'status', label: __('Status'), type: 'select', priority: 2, gesture: true, options: statusOptions },
    { key: 'note', label: __('Internal note'), type: 'text', priority: 3 },
  ],
  roles: { amount: 'amount', qty: 'qty', unit: 'unit', price: 'price', discount: 'discount', vat: 'vat', code: 'code' },
  sublines: { fields: ['description', 'qty', 'unit', 'price', 'amount'], sums: { price: 'amount' } },
  locked: (row) => (row.invoice ? { word: __('Invoiced'), reason: __('Invoiced on {0}: it no longer changes.', [row.invoice]) } : null),
  afterSubmit: { kinds: ['note'] }, noCopy: ['invoice'], totalsRow: false,
  emptyText: __('No lines yet. Add the work and the parts it needs.'),
})
```

**`LinesDeclaration`:** `key` (required; the person's columns are kept under it) · `label` (required) · `main` (required;
the field that names a line, on two lines) · `fields: LineField[]` (required) · `mode?: 'dialog' | 'row'` (default
`'dialog'`) · `sections?`, `notes?` (rows of their own: a heading with its subtotal; grey text) · `kindField?` (`kind`) ·
`idField?` (`line_id`) · `parentField?` (`parent_line`) · `lineName?(row, index)` («Line 3 · Circulation pump») ·
`newLine?(kind)` (a new row's values) · `locked?(row)` (`{ word, reason }`: a line that no longer changes while the rest
does) · `sublines?` (`{ fields, sums? }`: the sub-line's fields; a line's fields that are its sub-lines' sum) · `roles?`
(`amount`, `qty`, `unit`, `price`, `discount`, `vat`, `code`: totals, VAT by rate, phone cards, the scanner) ·
`afterSubmit?` (`{ kinds?, fields? }` still changing once read-only) · `noCopy?` (fields a duplicate never copies) ·
`totalsRow?` (default `true`; off when `LinesTotals` is under the lines) · `emptyText?` · `meta?(row, text)` (a phone
card's facts when the roles do not say them).

**`LineField`:** `key`, `label`, `type: CellType` (`data`, `int`, `float`, `currency`, `percent`, `check`, `select`,
`link`, `dynamic-link`, `date`, `datetime`, `time`, `duration`, `rating`, `color`, `text`, `html`, `attach`, `readonly`),
`priority: 1 | 2 | 3` (a column; a column that folds first; only in the pop-up) — required · `width?` · `pin?: 'left' |
'right'` · `align?` · `required?` · `options?` (`GridOption[]` or per row) · `doctype?` (a Link's) · `currency?` (or per
row) · `precision?` · `compute?(row)` (calculated, never typed; stored) · `why?` (why it is not typed) · `sum?` (totals row,
section subtotal, sub-lines' sum) · `format?`, `parse?` · `validate?(value, row)` (refuses Save) · `warn?(value, row)`
(amber, never blocks) · `readonly?(row)` (why this cell of this line does not change) · `aggregate?(rows)` · `kind?`,
`kindOptions?` (a cell look the type does not give: `progress`) · `tags?(row)` (words with a colour after the value) ·
`open?` (the page changes it its own way: a file picked) · `gesture?` (a cell gesture written at once: a status in its
badge, a toggle, stars).

**Server.** The lines' DocType has `line_id` (Data, hidden, read-only, no copy) and `kind` (Select line/section/note); the
sub-lines' `line_id` and `parent_line`; the document's `validate` calls `boilerplate.lines.check_sublines(doc, lines,
sublines)`.

**Gotchas.** `defineLines` only types: a field key the document's rows lack draws empty cells. A `compute` field is stored
with the line: the server must compute it again (never trust it). Priority 3 fields exist only in the pop-up.

### `useLines`

**For** the lines' handle that `DataTable :lines` binds, and that `LinesAdd`, `LinesTotals`, `LinesConflicts` read. Always
with `defineLines` and a source.

```ts
import { DataTable, LinesAdd, LinesTotals, LinesConflicts, useLines, useLinesSource, useDraft } from '@/kit'
const d = useDraft({ doctype: 'Quote', initial: () => quote, tables: { items: {}, sub_items: {} }, validate })
const source = useLinesSource(() => d.draft, quoteLines, { lines: 'items', sublines: 'sub_items' })
const lines = useLines({ declaration: quoteLines, source })
```

Fuller:

```ts
const lines = useLines({
  declaration: quoteLines, source,
  readOnly: () => (quote.docstatus === 1 ? __('Sent to the customer on {0}: it no longer changes.', [sentOn]) : null),
  errors: () => d.errors.value,          // `items.<line id>.<field>` on the cell, `items.<line id>` on the line
  conflicts: () => d.conflicts.value,    // a line's field someone else changed
  catalog: () => priceList,              // LinesCatalogItem[]: { code, label, hint?, values }
})
// <LinesConflicts :lines @keep-theirs="d.keepTheirs" @keep-mine="d.keepMine" />
// <DataTable ref="table" :lines="lines" :label="__('Lines')" />      — no :columns, no :rows
// <LinesAdd :lines="lines" />   <LinesTotals :lines="lines" />   <EditBar :draft="d" />
// table.focusCell(line, field) — the row's pop-up, the cursor there (an error's link)
```

**Options** (`LinesOptions`): `declaration` and `source` (required) · `readOnly?` (the whole document's reason; with
`afterSubmit` only part of it) · `errors?` · `conflicts?` · `catalog?`.

**Returns** (`Lines`): `declaration`, `source`, `readOnly`, `partly`, `rows`, `rowOf(key)`, `rowName(row, index?)`,
`columns`, `fieldOf`, `readonlyOf(row, field)`, `problemOf(row, field)`, `lockedOf(row)`, `subRows` (sub-lines as the
table's same-kind sub-rows), `open`, `isOpen(key)`, `toggle(key, show?)`, `openRow(key, field?)`, `add(kind?)` (opens the
pop-up of a new line; it exists only after Save), `addSubline(key)`, `addFromCatalog(code)` (pop-up with the item's
values, cursor in the quantity), `addByCode(text)` (→ `{ ok, message }`; the same code again adds one), `catalog`,
`totals` (`{ subtotal, discount, vatGroups, total }`), `subtotals`, `lineCount`, `conflicts`, `bind(view)` (the table's),
`markOf(row)`, `retry(key)`.

**Gotchas.** The handle does nothing until a `DataTable :lines` binds it (`add` returns null before). Every act goes through
the table's door: one step of the page's ↶.

### `useLinesSource`

**For** lines saved with their document, in its draft (`useDraft` with `tables`): a quote, an invoice, a work order.
**Not for** lines that each save at once (`useLinesAtOnce`).

`useLinesSource(doc, declaration, { lines = 'items', sublines = 'sub_items' | null, can? }): LinesSource`. Two child tables
(Frappe has no child table inside a child table): sub-lines name their line's id. One list in print order; moving,
duplicating or deleting a line takes its sub-lines; each one step of ↶. Nothing is saved here: the document saves with
its draft, and `EditBar` counts the lines changed. A row without an id gets one, once. `can` (`insert`, `delete`,
`reorder`, `moveGroups`; default add, delete, reorder by hand).

### `useLinesAtOnce`

**For** lines that each stand alone and save at once, line by line: an inspection's checks, a purchase order's lines, a
budget by phase. **Not for** lines saved with their document (`useLinesSource`).

```ts
import { memoryLinesDoor, useLines, useLinesAtOnce } from '@/kit'
const door = memoryLinesDoor({ rows: () => report.checks, key: 'name', why: () => signedOff, validate })
const source = useLinesAtOnce(() => report.checks, checkLines, { door, table: 'checks' })
const lines = useLines({ declaration: checkLines, source, readOnly: () => reason, errors: () => signOffErrors })
// <DataTable :lines="lines" :label="__('Checks')" group-by="area" :row-actions="photoActs" />
```

`useLinesAtOnce(rows, declaration, { door, table = 'items', can? }): LinesAtOnceSource` — each changed cell goes alone
through `door.write(changes)` with the value seen (`seen`) and comes back written, refused (the cell back, the reason on
it) or in conflict («Keep theirs · Keep mine»); the value shows at once; offline it waits in order and goes when the
network is back (`online`, Ctrl/⌘+S, `source.save.flush()`); one ↶ step per change. Adds `save` (`SourceSave`: `mode`,
`flush()`, `discard()`, `dirty()`), `lineState(key)`, `waiting` (count), `onSettled(listener)`. It adds, removes and moves
no lines (`can` default: cells only): the page's own acts do. A real door is a whitelisted method checking the capability
(like `boilerplate.api.grid.write`); offline it throws the browser's network error. Tests `grid-lines-at-once.spec.ts`.

### `memoryLinesDoor`

`memoryLinesDoor({ rows, key = 'line_id', why?, fieldWhy?, validate?, written? }): MemoryLinesDoor` — the door in memory,
answering as the server would: refuses with the whole thing's reason (`why`), a cell's (`fieldWhy`), `validate`; answers a
conflict when the stored value moved since the person saw it; writes the rest into the rows and calls `written(row, field,
before, after)`. `behind(line, field, value, by)` simulates a colleague's change. For examples and tests; a product writes
a server door (`LinesDoor.write(changes: LineChange[]) → Answer[]`).

### `LinesAdd`

**For** the ways a line comes in, under the lines: «Add line» (the pop-up, empty), «Add section», «Add note» (where
declared), «Add from the price list…» (a combobox, with `catalog`), «Code or barcode» (with `roles.code`: Enter adds, the
same code again adds one, the answer said under the field). **Not** a button of the page's own beside the lines.

```vue
<LinesAdd :lines="lines" />
<LinesAdd :lines="lines" :add-label="__('Add expense')" />
```

Props: `lines: Lines` (required), `addLabel?`. Hidden when the lines are read-only. Phone: `md` buttons. Loaded on first
show (`defineAsyncComponent`).

### `LinesTotals`

**For** the totals under a document's lines: subtotal, discount, «VAT 10% on € 8,400.00» per rate, total — computed from
the lines (rounded as an Italian invoice is), said to be calculated. **Not for** money figures that are no lines'
(`TotalsSummary` with `computeTotals()`).

```vue
<LinesTotals :lines="lines" />
<LinesTotals :lines="lines" :rows="[{ label: __('To reimburse'), value: toPay, strong: true }]" :note="__('Calculated: the expenses less the advance.')" currency="EUR" />
```

Props: `lines` (required), `rows?: TotalsRow[]` (totals of another kind), `note?` (default «Calculated: the lines less their
discounts, plus VAT at each rate.» with a `vat` role, else «Calculated from the lines.»), `currency?`. Turn
`totalsRow: false` on the declaration so the total is said once.

### `LinesConflicts`

**For** the lines someone else saved while the person wrote, above the lines: «Anna Villa changed 2 lines while you were
writing», then the kit's conflict box per line and field. **Not** a toast or a banner of the page's own.

```vue
<LinesConflicts :lines="lines" @keep-theirs="(f) => d.keepTheirs(f)" @keep-mine="(f) => d.keepMine(f)" />
```

Props: `lines`. Emits `keepTheirs(field)`, `keepMine(field)` (`field` = `<table>.<line id>.<field>`). The cell carries an
amber mark pointing here. Draws nothing without conflicts.

### `LineMark`

**Internal**: a line's own save mark for lines saved at once, drawn by `DataTable :lines` and the phone cards (the guard's
`INTERNAL`); also used by the BOM tree. Spinner past 300 ms, a check for 3 s, a red Retry, an amber cloud offline, amber
in a conflict. Props `mark: LineMark`, `rowKey`, `name` («Retry Line 3 · Flue CO»), `inGrid?`; emits `retry`.

### `lineMarkOf`

`lineMarkOf(cells: readonly CellChange[], state?: LineState): { status, text }` — a line's mark, the worst first: conflict,
error (Retry), offline, saving (only once slow), saved (for `LINE_SAVED_MS`), idle. For a tree or a card of one's own that
shows the same mark (with `LineMark` by path).

---

## The grid's engine (internal)

The Excel-like `DataGrid` is gone (decision 0047): no page could mount it, its sources (`useLocalSource`,
`useDocTypeSource`, `useChildTableSource`) and `/kit/grid` too. Its engine stays, used only by kit pieces. A page imports
none of it except types (`GridRow`, `GridColumn`, `Op`… from `@/kit` or `@/kit/grid`).

| Part | What it is | Drawn or used by |
|---|---|---|
| `kit/grid/core` (`gridCore` from `@/kit/grid`) | headless TypeScript: cell types (`GridColumn`, `CellType`), `parseCell` / `formatCell` («1.234,5», the site's dates), ops and answers (`Op`, `Answer`), history (↶), changes, selection, keymap, paste, fill, find, aggregates | `DataTable :lines`, `kit/lists/lines/*`, `kit/edit/values.ts`, `kit/cells/rows.ts` |
| `kit/grid/phone/GridField.vue` | one field of a value by its type, with required mark, error and the reason it does not change | `LineDialog`, `BulkEditDialog`, `RowWindow`, `useTableEdit`, `DeclaredForm` |
| `kit/grid/editors/*` (`defaultEditors`, `editorFor`) | the in-cell editors by type | tests and the engine |
| `kit/grid/sources/meta.ts` (`columnFromField`, `columnsFromPage`, `cellTypeOf`) | a DocType field as a grid column | the engine |
| `GridCellDisplay`, `GridCellMarks`, `GridCards`, `GridRowSheet`, `cellDisplay.ts`, `cellMarks.ts` | how a cell shows, its marks, the phone's cards and sheet | the engine, `LineCards` |

A value's text that is copied is `cellText(column, row, { purpose: 'copy' })` (`@/kit/cells`). Date and time fields are
`DateField`, `TimeField` (`@/kit`, `kit/inputs`).

---

## Constants

| Name | Value | Meaning |
|---|---|---|
| `BULK_LIMIT` | 500 | «Select all» up to this many. |
| `WINDOW_CAP` | 500 | Records a calendar/timeline/agenda window (or a `reads: 'all'` mode) reads at most; the list says so. |
| `TREE_CAP` | 1000 | Matching records the tree reads before their ancestors. |
| `KIT_MODES` | table, feed, grid, board, calendar, timeline, tree, agenda, matrix | Kinds a product never registers. |
| `LIST_KEYS`, `MODE_KEYS` | see [the address](#the-address-and-the-filters) | Keys the list owns in the address. |
| `OPERATORS` | per field kind | Operators Filter offers. |
| `RANK_STEP`, `MIN_RANK_GAP` | 1024, 1e-6 | Board and tree ranks. |
| `SCALES`, `DAY_WIDTH`, `HOUR_WIDTH`, `HOUR_WIDTH_3DAYS` | day/week/month/quarter; 120/28/8; 48; 20 | The timeline's axis. |
| `STICKY_TOP_VAR` | `--mode-sticky-top` | Where a mode's first row sticks. |
| `MAX_COLUMNS` (`@/kit/modes/matrix`) | 200 | A matrix's axis at most. |

## Gotchas across the list

- **Modes create regardless of `create.can`.** `CollectionPage` does not pass `canCreate` to the modes, and `list.create()`
  calls `decl.create.start` without checking `can`: a board's «+ New in X», a calendar's or agenda's empty slot and a
  timeline's drawn stretch open the page's form even for who may not create (the «New …» button is hidden for them). Make
  `start` check the same capability, or leave `create` out where only some may create.
- **`peek` replaces the defaults**: `peek: ['table']` turns off the board's, calendar's, timeline's, agenda's and matrix's
  preview. Name every mode that should preview.
- **A mode not registered is silently absent** (and `?mode=` falls back): the agenda and the matrix need
  `kit/modes/register.ts` imported by `main.ts`; a product that deleted a line there loses the mode everywhere.
- **Modes fill their container's height** (board, timeline): inside the list it is given; in a demo or tool give the box a
  height or nothing shows.
- **Never mount a mode in a product's page** to show records (`<BoardMode>`, `<CalendarMode>`…): declare it, so views,
  filters, address, selection, count and writes come with it (founding rule 30). The demos under `pages/kit/` mount them to
  show their states; a tool on `TimelineMode` is the documented exception (docs/KIT.md «Cronologia per risorsa»).
- **A Date end is the last day included** (calendar, timeline, agenda); a Datetime is written in the site zone with
  `toFrappeDatetime`. Never write `new Date().toISOString()` into a field.
- **Writes happen on screen first**: a page that also writes the same field itself (outside `list.change`) loses the undo
  step and may see its value put back by a refusal. Every write of a list goes through `list.change` / `list.runAct`.
- **Filters on unknown fields are dropped**, not errors: a view's `filters: ['statsu:is:Open']` shows every record.
- **On a phone** a mode with `phone: false` is not offered and the Feed is never offered; there are no boxes (Display ›
  Select records) and no preview.

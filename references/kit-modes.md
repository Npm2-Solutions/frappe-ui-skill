# Modes, trees and moving by hand: `kit/modes`, `kit/tree`, `kit/dnd`

Paths, pieces, live pages and decisions are NPM2's boilerplate's ([npm2-frappe-boilerplate](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate)).

**Contents**
- [The contract between the list and its modes](#the-contract-between-the-list-and-its-modes)
- [The modes](#the-modes)
- [A product's own mode](#a-products-own-mode)
- [Walking a hierarchy: the tree](#walking-a-hierarchy-the-tree)
- [People and their reports: the org chart](#people-and-their-reports-the-org-chart)
- [Moving things by hand](#moving-things-by-hand)
- [The grid's engine (internal)](#the-grids-engine-internal)
- [Constants](#constants)
- [Gotchas](#gotchas)

The ways of seeing a list's records other than its table, the trees and the kit's one dragging, read from the code
(`kit/collection`, `kit/modes`, `kit/tree`, `kit/display/OrgChart.vue`, `kit/dnd`, `kit/grid`). The list itself, its
declaration and its table: [kit-lists.md](kit-lists.md). Time values, the period bar and the clock every time piece
shares: [kit-domain.md › Time, written once](kit-domain.md#time-written-once); `ResourceTimeline`:
[kit-domain.md › The scheduler](kit-domain.md#the-scheduler). Founding rules 1, 22, 30, 31. Live routes are under the
app's base (`/boilerplate/kit/…`).

## The contract between the list and its modes

`kit/collection/types.ts`. The list owns queues, query, selection, count, writes and realtime. A mode lays rows out and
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

## The modes

Declared in `defineList({ modes })`; never mounted by a product's page. Table, Feed,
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

A board's and a tree's order (`kit/modes/board/rank.ts`):

- `planRank(ranks, index) → { rank, renumber: { index, rank }[] }`: the rank for a card dropped at `index`, renumbering the cards above when the gap is under `MIN_RANK_GAP` (10⁻⁶). Used by the board and the tree.
- `rankBetween(before, after) → number`: the midpoint, ∓`RANK_STEP` (1024) at an end, 0 alone. Prefer `planRank`.

### `CalendarMode`

Records with a date or span by month, week, day or agenda, moved by drag or «Reschedule…». Not work given to people
(`agenda`), not a dashboard's next days (`AgendaList`).

```ts
{ kind: 'calendar', startField: 'starts_on', endField: 'ends_on', allDayField: 'all_day', fieldtype: 'Datetime',
  colourField: 'status', views: ['month', 'week', 'agenda'], snapMinutes: 30 }
```

`CalendarModeDecl`: `startField` (required), `endField?` (else a point), `fieldtype?` (`Date|Datetime`; the list fills it
from the DocType's field, so a page never writes it; a mode used alone reads it from the values),
`allDayField?`, `colourField?`, `lanes?`, `views?` (`month|week|day|agenda`, all; the first is default), `snapMinutes?`
(15). Emits `change` (changed fields only), `create` (a click is an hour), `range(from, to)`. Writes: Datetime via `toFrappeDatetime` (site zone); Date `YYYY-MM-DD`; all-day on a Datetime
`00:00:00`–`23:59:59` plus `allDayField: 1`. Keys: Space lifts, arrows move, Shift+↑/↓ the end,
Shift+F10 «Reschedule…» (the one `RescheduleDialog`). Its bar is `PeriodBar`, its moves `kit/dnd` (a finger after a 250 ms
hold). A read-only list (`mayChange: false`) moves nothing, draws no lock per item and creates nothing. Phone: Agenda first, no Week. Live `/kit/calendar`. Gotcha: a Date end is the last day included.

### `TimelineMode`

A plan over time: a Gantt (tree by `parentField`, finish-to-start arrows, progress, milestones, critical path), or rows by
`resourceField`, overlaps stacked. Not one process's steps (`Timeline`), not a dispatch board (`ResourceTimeline`).

```ts
{ kind: 'timeline', startField: 'exp_start_date', endField: 'exp_end_date', parentField: 'parent_task',
  dependsOnField: 'depends_on', progressField: 'progress', milestoneField: 'is_milestone' }
```

`TimelineModeDecl`: `startField`, `endField` (required), `resourceField?`, `resources?`, `parentField?`, `dependsOnField?`
(comma list, array, or child rows with `task`), `progressField?` (0–100), `milestoneField?`, `scales?`
(`day|3days|week|month|quarter`; default day, week, month, quarter), `snapMinutes?` (15), `fieldtype?` and
`endFieldtype?` (filled by the list from the DocType, as the calendar's).

It takes the mode contract only (decision 0076 took out the «tool» layer nobody used: work given to people over hours
is `ResourceTimeline`). Its bar is `PeriodBar`, its moves `kit/dnd`, its values and period `kit/schedule`; its own axis
and span arithmetic (`useTimeScale.ts`, `spans.ts`, `layout.ts`, `values.ts` in `kit/modes/timeline`) are internal:
never a second timeline beside the kit's (decision 0013).

Draws the critical path in red, warns when a dependant starts too early, windows its rows. Drag to move, an edge to
resize, onto a row to change resource.
Keys: Space lifts, ←/→ a step, Shift+←/→ the end, ↑/↓ the resource. Phone: a list. Live `/kit/timeline`.
Gotchas: fills its parent's height; only finish-to-start, no lags, no holidays; a Date end is included.

Its plan, pure (`kit/modes/timeline`):

- `computeCriticalPath(tasks, links, tolerance = 0)` → `{ critical, slack, driving, violations, ignored }`.
- `linkKey(link)` → `from>to`.

### `RescheduleDialog`

«Reschedule…» and «Schedule…», the one dialog of every time piece (decision 0076): the same change as a drag, without a
pointer (the modes' rule 2, [above](#the-contract-between-the-list-and-its-modes)). The calendar, the agenda and the timeline open it from an item's menu (Shift+F10, a right click) or
the tray; a page opens it only over a time piece of its own.

```vue
<RescheduleDialog v-model:open="open" :title="row.subject" kind="Datetime" :span="{ start, end }" :duration="3600000"
  :snap-minutes="15" :lanes="lanes" :lane="row.resource" :lane-label="__('Technician')" @save="(span, lane) => write(span, lane)" />
```

Props `title`, `kind` (`Date|Datetime`: a Date asks its first and last day), `milestone?` (only a start), `span` (ms;
null: unscheduled, «Schedule…»), `duration` (ms, for an unscheduled row), `lanes?`, `lane?`, `laneLabel?`,
`laneOptional?` (default true: «Without …»; an agenda's column always has one), `snapMinutes`, `zone?`, `phone?`. Event
`save(span, lane)`. Moving the start day carries the end; Save is never disabled, the error says why.

### `AgendaMode`

By path: `kit/modes/agenda/AgendaMode.vue` (declared, never imported). Records with a start and someone they belong to:
a column per resource, time running down. Not dates without a «whose» (`calendar`).

```ts
{ kind: 'agenda', startField: 'starts_on', endField: 'ends_on', resourceField: 'technician', whatField: 'subject',
  whereField: 'site', views: ['day', 'week'], defaultMinutes: 60 }
```

`AgendaModeDecl`: `startField`, `resourceField` (required; a User link draws faces), `endField?` (else
`defaultMinutes`, 30: the one length an item without an end is drawn, made, dropped and scheduled with), `fieldtype?`
(filled by the list from the DocType), `allDayField?`, `resources?`, `colourField?`, `lanes?`, `whatField?`, `whereField?`,
`views?` (`day|week|month`), `snapMinutes?` (15). Moves to another time or column, resizes, drops from the tray, creates
in a free time; only Datetime items move. A mouse carries, a finger carries after a 250 ms hold, a tap opens (`kit/dnd`).
Keys: Space lifts a block, ↑ ↓ a step, Shift+↑ ↓ its end, ← → the next column, Enter drops, Escape cancels; Shift+F10 or a
right click «Reschedule…» (time and column); a tray row: drag it, or Space or Shift+F10 «Schedule…». Its bar is
`PeriodBar`. Live `/kit/agenda`. Gotchas: no selection; rows without a resource go to the tray.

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

A matrix's axis (`@/kit/modes/matrix/axis`, for a product's mode with the same kind of axis):

- `useMatrixAxis(axis) → { columns, error, retry() }` (`@/kit/modes/matrix/axis`): a matrix's axis, re-read when it changes. For a product's mode with the same kind of axis.
- `readAxis(axis) → Promise<MatrixColumn[]>`: the axis once, ≤ `MAX_COLUMNS` (200). Prefer `useMatrixAxis`.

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

The registry:

- `unregisterMode(kind)`: takes a product's mode back (tests). Table, Feed and Grid stay.
- `isModeRegistered(kind) → boolean`.
- `modeRegistration(kind) → ModeLook | null`.
- `modeOffered(decl, phone = false) → boolean`: registered, module on, `can` passes, `phone: 'own'` on a phone.
- `modeComponent(kind) → Component | null`: loaded on first show; `CollectionPage` mounts it.
- `modeLook(kind) → { icon, label }`.

### `useCollectionDragging`

A mode says a gesture is under way, so the list holds realtime refreshes until it ends (a card must not jump from under
the pointer). Not the drag itself ([`usePointerDrag`](#usepointerdrag)).

```ts
const dragging = useCollectionDragging()   // { start, end }: start on lift, end on drop or cancel
```

Outside a list both do nothing. `CollectionPage` already holds during any press; call it for keyboard lifts and long
gestures. Live `pages/examples/complex/ProjectTasks.vue`.

Its other side:

- `provideCollectionDragging(onEnd) → { active, start, end }`: the list's side (`useCollection` provides it); only a host of modes outside the list provides it.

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

The tree's pure parts (`kit/tree/model.ts`):

- `buildTree(rows, { keyOf, parentOf, toNode, isGroup?, compare? }) → { roots, orphans }`: an adjacency list as a tree; cycles broken.
- `missingParents(rows, parentField, known, asked?) → string[]`: parents a filtered list must still read.
- `indexTree(roots, extra?) → { byKey, parentOf, childrenOf }`.
- `ancestorsOf(parentOf, key) → string[]`: top down to the parent.
- `descendantsOf(index, key) → TreeViewNode[]`: loaded nodes under `key`.
- `isGroupNode(node) → boolean`: `group`, else has `children`.
- `isInside(parentOf, key, ancestor) → boolean`: strictly under.
- `wouldNestInItself(parentOf, moving, parent) → boolean`.
- `checkStates(index, selected) → Map<key, 'checked' | 'mixed' | 'unchecked'>`: cascade boxes.
- `toggleChecked(index, selected, key) → string[]`: a cascade click.
- `ownCheckStates(index, selected) → Map`: `checks: 'own'`, never mixed.
- `toggleOwn(index, selected, key) → string[]`.
- `moveNode(roots, key, { parent, index }) → TreeViewNode[]`: a moved copy; apply a `move` in memory.
- `stepInOutline(children, parentOf, isGroup, from, direction) → { parent, index } | null`: a keyboard step when order counts.
- `stepAmong(places, from, direction) → string | null | undefined`: a keyboard step when only the parent counts.
- `dropZone(top, height, y, { before, inside, after })` → `before | inside | after | null`.

## People and their reports: the org chart

### `OrgChart`

People and their reports as cards, top down; a pill under a manager opens and closes the team; fitted to the width,
pans, zooms (− % + Fit, Ctrl/⌘ + wheel). Not a tree of things (`TreeView`); not a list of people (`DataTable`).

Props: `nodes` (`{ key, name, role?, image?, meta?, children?, data? }[]`), `label` (required); `routeOf`, `current`,
`loading`, `emptyText` («Nobody here yet»), `phone` (an indented list), `height` (`32rem`), `fit` (`true`). Models
`collapsed`, `zoom` (0.25–2). Event `open(node)`. Exposed `expandAll`, `collapseAll`, `fitWidth`, `zoomIn`, `zoomOut`,
`focusCard`. Keys: ↓ first report, ↑ manager, ←/→ same level, Space toggles the team. Live `/kit/data`. Gotchas: no virtual rows; a key met twice is drawn once.

Its pure parts (`kit/display/orgChart.ts`):

- `layoutOrgChart(roots, { nodeWidth, nodeHeight, gapX, gapY, collapsed? })` → nodes, segments, size, levels.
- `orgStep(layout, from, direction) → key | null`: the card an arrow goes to.
- `orgRows(roots, collapsed)`: the phone's list.
- `managersOf(roots, fromDepth = 0) → string[]`: keys with reports.
- `clampChartZoom(zoom, min = 0.25, max = 2) → number`.
- `stepChartZoom(zoom, 1 | -1, min?, max?) → number`: ×1.25.
- `fitChartZoom(contentWidth, boxWidth, min?, max?) → number`: never above 1.
- `zoomAround(scroll, point, from, to) → { left, top }`: keeps the pointer's point still.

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

Options: `source`, `targets`, `onDrop` (required); `lockedReason`, `hitTest` (`hitTestRects`, below), `onMove`,
`samePreview`, `onLift`, `onCancel`, `onRefuse`, `onEnd`, `scrollers`, `settleTo`, `ignore`, `disabled`,
`mouseThreshold` (4), `touchHoldMs` (250), `driftTolerance` (8), `edge` (48), `maxSpeed`, `settleMs`. Returns `{ state,
onPointerDown, cancel }`. Pair it with [`useKeyboardMove`](#usekeyboardmove) and [`useAnnouncer`](#useannouncer).

### `usePointerGesture`

The kit's one press that becomes a drag (decision 0076): a mouse after 4 px, a finger after a 250 ms still hold (moving
first is a scroll), Escape, a `pointercancel` or a lost window cancel, auto-scroll near the `scrollers`' edges (inside
their `insets`), the click after a drag swallowed. `usePointerDrag` is built on it; a piece that reads places from
coordinates (the calendar's and the timeline's grids, the agenda's columns) uses it directly. Not a ghost over zones
(`usePointerDrag`).

```ts
const gesture = usePointerGesture<Press>({
  scrollers: () => [scroller.value], insets: () => ({ top: HEADER_H }),
  onStart: (p) => !lockedReason(p) /* false: refused, the click swallowed */,
  onMove: (p, at) => (preview.value = placeAt(p, at)), onDrop: (p, at) => save(p, placeAt(p, at)),
  onCancel: () => (preview.value = null), onTap: (p) => open(p),
})   // @pointerdown="gesture.press($event, { id })"
```

Options: `onStart`, `onDrop` (required); `onMove`, `onFrame`, `onCancel`, `onTap`, `scrollers`, `insets`, `disabled`,
`mouseThreshold`, `touchHoldMs`, `driftTolerance`, `edge`, `maxSpeed` (defaults in `GESTURE`). Returns `{ press, cancel,
active, pressing }`. Pair it with [`useKeyboardMove`](#usekeyboardmove) (a move by keys is the modes' rule 2: always a way without a
pointer) and [`useAnnouncer`](#useannouncer).

### `useKeyboardMove`

The same move by keyboard: Space (or Enter) lifts, arrows move (Home/End), Enter or Space drops, Escape or Tab cancels.
The mode decides positions (`positionOf`, `step(item, from, direction, { shift })`: Shift is the mode's second move, an end) and what each step says.

```ts
const keys = useKeyboardMove<Task, Spot>({ positionOf: place, step: nextSpot, onDrop: (t, at) => moveTo(t.id, at),
  onLift: (t, at) => announce(moveMessages.lifted(t.title, { where: phaseTitle(at.phase) })) })
// @keydown="keys.onKeydown($event, task)"
```

Options: `positionOf`, `step`, `onDrop` (required); `lockedReason`, `refuseAt`, `same`, `onLift`, `onMove`, `onEdge`,
`onCancel`, `onRefuse`, `onNavigate` (arrows while nothing is lifted), `liftKeys` (Space, Enter; a link item lifts with
Space only), `dropKeys`. Returns `{ moving, lift, step, drop, cancel, onKeydown }`. Gotchas: modifier keys are never
ours; re-focus a re-created item in `onMove`.

### `useAnnouncer`

The app's one polite live region for moving gestures («Moved to Done, position 2 of 5»). Call it in setup so the region
exists before the first message. Returns `{ announce }`. Not for toasts or errors.

Also (`kit/dnd`):

- `hitTestRects(targets, x, y) → DropTarget | null`: the default hit test.
- `keyCommand(event, lifted, liftKeys?, dropKeys?)` → `{ type: lift|step|navigate|drop|cancel, direction? } | null`.
- `announce(message)`: a translated message; said again even when repeated.
- `announcerRegion() → HTMLElement | null`: `[data-announcer]`, `aria-live="polite"`.
- `moveMessages`: The shared sentences of a move (`Place = { where, position?, total? }`): `lifted`, `grabbed`, `moved`, `dropped`, `unchanged`, `cancelled`, `locked`, `cannotMove`. Use them; never write new ones.

## The grid's engine (internal)

`DataGrid` is the list's Sheet (`SheetMode`, decision 0068), never mounted by a page; its engine also serves other kit
pieces, and a page imports only its types (`GridRow`, `GridColumn`, `Op`). `kit/grid/core`: cell types, `parseCell`/`formatCell`, ops, history, paste, fill. `GridField.vue`: a
value's field (row popup, «Edit…», `DeclaredForm`). `kit/grid/editors`, `kit/grid/sources/meta.ts`. A copied
value's text is `cellText(column, row, { purpose: 'copy' })`.

## Constants

`KIT_MODES` · `RANK_STEP` 1024 · `MIN_RANK_GAP` 1e-6 · `MAX_COLUMNS` 200 (a matrix's axis) · `GESTURE` (the press's
defaults). The list's: [kit-lists.md](kit-lists.md#constants).

## Gotchas

- **Modes create only for who may**: `create()` checks `create.can`, and the list hands its modes `canCreate` (a
  board's lane «+ New in …» is not drawn, an empty calendar or agenda slot and a drawn timeline stretch are not
  clickable without it); a read-only list (`mayChange: false`) creates nothing on empty space either.
- **`peek` replaces the defaults**: name every mode that should preview.
- **An unregistered mode is silently absent** (`?mode=` falls back): `kit/modes/register.ts` must be imported by `main.ts`.
- **Never mount a mode in a page** to show records: declare it.
- **A Date end is the last day included**; write Datetimes with `toFrappeDatetime`, never `toISOString()`.
- Board and timeline fill their container's height.
- `TreeView`, `OrgChart` are controlled: an event the page does not apply changes nothing.

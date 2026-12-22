# Views, modes, trees and moving by hand: `kit/collection`, `kit/modes`, `kit/tree`, `kit/dnd`

Paths, pieces, live pages and decisions are NPM2's boilerplate's ([npm2-frappe-boilerplate](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate)).

**Contents**
- [Choosing a page's views](#choosing-a-pages-views)
- [The contract between the list and its modes](#the-contract-between-the-list-and-its-modes)
- [Views that move things: one contract](#views-that-move-things-one-contract)
- [The modes](#the-modes)
- [Designing a view that moves things](#designing-a-view-that-moves-things)
- [A product's own mode](#a-products-own-mode)
- [Walking a hierarchy: the tree](#walking-a-hierarchy-the-tree)
- [People and their reports: the org chart](#people-and-their-reports-the-org-chart)
- [Moving things by hand](#moving-things-by-hand)
- [The grid's engine (internal)](#the-grids-engine-internal)
- [Constants](#constants)
- [Gotchas](#gotchas)

The views standard (decision 0077): how a page chooses the ways of seeing its records, the contract of the views that
move things and how to design a board, a tree and a planner; then every view, the trees and the kit's one dragging, read
from the code (`kit/collection`, `kit/modes`, `kit/tree`, `kit/display/OrgChart.vue`, `kit/dnd`, `kit/grid`). The list
itself, its declaration and its table: [kit-lists.md](kit-lists.md). The Planner in depth: [kit-planner.md](kit-planner.md).
Time values, the period bar and the clock every time piece shares: [kit-domain.md › Time, written
once](kit-domain.md#time-written-once); `ResourceTimeline`: [kit-domain.md › The scheduler](kit-domain.md#the-scheduler).
Founding rules 1, 22, 30, 31. Live routes are under the app's base (`/boilerplate/kit/…`).

## Choosing a page's views

Every page chooses its views, a whole-page list and a list inside a page alike, with one declaration
(`defineList({ modes, opens })`, decision 0077 §1). The object's shape says which one opens first
([structure.md › An object's main screen](structure.md#an-objects-main-screen-from-its-shape)).

```ts
// only a planner and a calendar, the planner first on a computer, the calendar on a phone
modes: [{ kind: 'planner', … }, { kind: 'calendar', startField: 'starts_on', endField: 'ends_on' }],
opens: { computer: 'planner', phone: 'calendar' },        // or opens: 'planner'; unsaid, the first offered
```

- **`modes` is exactly the views offered, in their order.** Unsaid: a whole-page list (`doctype`) offers List and Feed
  (`[{ kind: 'table' }, { kind: 'feed' }]`), a list inside a page (`rows: 'page' | 'server'`) the List only. Neither is
  mandatory: a page may offer only a calendar, only a planner, two views. The Feed is never added by itself: a page that
  names its views and wants it names `{ kind: 'feed' }`. `modes: []` and a view named twice are mistakes
  (`modeProblems`, in the console in development).
- **What opens** (`pickMode`): the view the address names (`?mode=`), else the person's last choice in this list (kept
  on the server: `preferences.lists[<key>].mode`; inside a page with the table's columns, `preferences.grids[<key>].mode`),
  else `opens` for this device, else the first offered. A view named there that is not offered falls to the next. The
  address writes no `mode=` for the view that would open anyway, so a shared link opens a colleague's own choice.
- **What is offered** (`offeredModes`): the declared views that are registered, whose module is on (the look's and the
  declaration's `module`), that the person may see (`can`) and, on a phone, that have a phone form (`ModeLook.phone`).
  On a phone List and Feed are one entry, «List» (the same cards); a page whose views are all a computer's (only the
  Sheet) shows the List's cards there and says it once («Sheet is shown on a computer.»). Nothing offered: «No view of
  this list is open to you», and nothing is read — never a table nobody declared. One view: no switch; inside a page a
  single view shows even without the band.
- **Inside a page** (`DataTable`) the views are the same `ModeDecl`s with the same `ModeProps`/`ModeEmits`, the address
  under the table's prefix, the Sheet included where the table has `edit` ([below](#the-sheet-inside-a-page), decision
  0079), except what a table cannot draw (`notInPage`, said in the console in development): the Grid (the whole-page
  list's), the Sheet of a table without `edit`, a view that reads the list's loader (a Matrix with squares from a method,
  a Planner with `items`, a product's with `loads`), one that writes a field from its own value the table does not hold
  (`rewrites`), and over rows from the server a view that reads a window of time or every row (calendar, timeline,
  agenda, planner, `reads: 'all' | 'window'`).
- **Saved filters and queues never keep the view** nor its settings (decision 0074 §5): the view is the person's.
- **Every view has every state**: first use, no results with «Clear filters», error with Retry, loading. A board, a
  tree, a matrix or a product's view filtered to nothing says no results; calendar, timeline and agenda only when
  nothing answers in any period (an empty week stays the calendar, where a click creates).
- **A view that moves things is designed**, never switched on: it declares its rules ([below](#views-that-move-things-one-contract)).

## The contract between the list and its modes

`kit/collection/types.ts`. The list owns queues, query, selection, count, writes and realtime. A mode lays rows out and
turns a gesture into a patch; **it never fetches and never saves** (the Matrix's and the Planner's axis, read by the
mode itself, are no rows). It gets `ModeProps` (`decl`, `rows`, `unplaced?` with `unplacedMore?` and `unplacedCount?`,
`context?` (greyed ancestors), `branches?` (a lazy tree's levels), `loading?`, `titleOf`, `routeOf`, `labelOf?`,
`displayOf?`, `columnOf?`, `loadedOf?(column, row)`, `lockedReason?`, `mayChange?`, `canCreate?`, `laneCounts?`,
`folded?`, `range?`, `selection?` (only while choosing), `phone?`, `more?`, `modeState?`, `doctype?`, `openRow?`) and
emits `ModeEmits` (`change(row, patch, how?)`, `create(defaults)`, `range(from, to)`, `more(lane?)`,
`update:selection`, `update:modeState`, `update:folded`, `refresh` — rows the mode wrote itself, read again). Its
first row sticks at `var(--mode-sticky-top)`.

Rules every mode keeps (a product's too): (1) no row disappears by changing mode (`unplaced` shown in «Without …» or
«Unscheduled (N)», counted); (2) every gesture has a keyboard path (Space lifts, arrows, Enter drops, Esc cancels, each
step announced; «Move to…» / «Reschedule…» in the menu); (3) a record that cannot change says why; (4) every item is a
real link; (5) dates go through `kit/time.ts` (Datetime in the site zone in data, the person's zone on screen); (6)
phones re-lay, they do not shrink.

## Views that move things: one contract

The board, the tree and the planner (and the calendar, the agenda and the timeline for what they move) follow the
Matrix's contract (decision 0077 §2): the kit gives the bases, the product declares its rules. `kit/modes/moves.ts`
judges and asks, the list's door writes (`kit/edit/changeInTurn.ts`), `tests/unit/moves.spec.ts` and the doors' specs
pin it.

1. **Never switched on and done.** The type makes the rules required — a board's and a tree's `moves`, a planner's
   `rules` — and «every move is allowed» is written (`moves: 'free'`), so it is a choice, not something forgotten. A
   view given no rule refuses every move («No rule allows this move.»).
2. **The locks, in layers**, the first refusal wins (`judgeMove`): **the person** (`mayChange`: who may change nothing
   sees no lock on each item, the list says why once above them — founding rule 8); **the row** (the list's
   `lockedReason`, then the view's own `locked`); **the place**, by the view's rules (a lane's `locked`, `can`,
   `limit` and the board's `moves`; a tree's itself, top level, depth, `holds`, `moves`; the planner's kit rules then
   `dim` and `judge`); **the server**, last.
3. **Judged before writing**, while carried, from the keys and in «Move to…» alike: it refuses in the product's words
   (a place refused is dimmed with its why while an item is carried), warns, or lets it be. The board asks before a
   warned move (`confirmMove`, «Move anyway»: a lane over its limit, never refused for it); the planner says its
   warnings while the item is carried (in amber) and after the write, without asking.
4. **Asked before writing** (`ask`): a reason (`{ reason: question, field? }`: written into `field`, else sent as
   `reason` to the method, which keeps it in the record's history) or a declared form (`{ form: defineForm(…) }`, its
   `words` the window's title and button), its values written with the move. One `<MoveQuestion />` draws it: a dialog
   on a computer, a sheet on a phone. The item moves only after the answer; closing is «nothing done», said by nobody.
5. **Written through the list's door with the product's method** (`write: { method, args? }` → `ChangeHow.write`),
   sent with `postAct`: a rule's block asks «Go ahead anyway» as every act does (founding rule 24). The method gets
   `{ doctype, name, values, ...args, reason? }` — `values` the view's fields and what the question asked — and
   answers the row as stored, or `{ warnings: [...] }`, said after. On screen at once; put back with the server's words
   on a refusal (or nothing said when «Go ahead anyway» was closed); one step of the page's undo; said to the screen
   reader. Without a method the list writes the fields itself.
6. **What is only an order follows** (`ChangeHow.after`): the item's rank and the neighbours a drop renumbers, written by
   the list once the method has, in the same undo step, none of them when it refuses. Undo and redo go through the
   method first (the reason with the redo, never with the undo), the order only once it has.
7. **Undo only where the way back is allowed.** A move its view's rules do not allow back (a board's `moves` from Lost)
   has no Undo in its toast; its step writes nothing and says why on Ctrl/⌘+Z (`ChangeHow.noUndo`), so an older step
   is never undone in its place.
8. **The server enforces the same rules.** The page only judges first, so the person sees why; the truth is the
   DocType's `validate` (every door obeys it) or the product's `write`, saying the same words again (founding rules
   3–4). A rule in the page only is a courtesy an import, the assistant or a direct write passes: every design below
   keeps its rules on the server first.
9. **The phone** has the view's own form, with the same acts in a sheet («Move to…», a refused place shown with why).

### `judgeMove`

By path: `kit/modes/moves.ts`, for a product's own view that moves records (a map of sites): the kit's board, tree and
planner already use it. Not the drag itself (`kit/dnd`), not the write (the list's door).

```ts
const verdict = judgeMove({ mayChange, readOnly, locked: lockedReason(row), place: [lane.locked, moveRefusal(decl.moves, row, from, to, words)] })
if (verdict?.refuse) return say(verdict.refuse)            // a toast, or the announcer while moving by keys
if (verdict?.warn && !(await confirmMove({ title, message: verdict.warn }))) return
const answer = await askBeforeMove(decl.ask, row, to, { item, place })
if (!answer) return                                        // closed: nothing done, nothing said
const how = moveWrite(decl.write, answer)                  // the method with the reason; {} without one
// with a method the rank follows it (`after`); without, it goes with the move; the renumbered neighbours always follow
const patch = { [field]: to, ...answer.values, ...(how.write ? {} : { [rankField]: rank }) }
emit('change', row, patch, { ...how, after: [...(how.write ? [{ row, patch: { [rankField]: rank } }] : []), ...renumbered], noUndo })
```

- `judgeMove(layers) → { refuse? , warn? } | null`: the layers in order (`mayChange`, `readOnly` — the list's one
  sentence —, `locked`, `place`: strings refuse, `{ refuse, warn }` refuse or warn; the warnings joined).
- `moveRefusal(rule, row, from, to, words) → string | null`: a `MovesRule` (`'free'`, `{ from: { value: [values] } }`,
  or a function); a map refuses with «{item} does not go from {from} to {to}.»; no rule refuses.
- `confirmMove({ title, message, confirm? }) → Promise<boolean>`: a warning's confirmation through `ask.confirm`.
- `askBeforeMove(ask, row, target, { item, place }) → Promise<{ values, reason? } | null>`: the question a move needs;
  a mode that asks mounts `<MoveQuestion />` (`kit/modes/MoveQuestion.vue`) once, or the form is never drawn (the
  console says so).
- `moveWrite(write, answer) → { write? }`: the door's `ChangeHow.write` with the reason; without a method none (a
  reason asked with neither `field` nor `write` is lost: the console says so).
- `ChangeHow` (the third argument of `change`): `write`, `after`, `noUndo` (why there is no Undo), `label` (the
  undo step's name), `loaded` (a value of the list's loader, the Matrix's square).

## The modes

Declared in the list's `modes` ([above](#choosing-a-pages-views)), never mounted by a product's page. Table, Feed, Grid
and Sheet come with the list; the others are registered once in `kit/modes/register.ts` (imported by `main.ts`).

| Kind | Offered for | The gesture writes | Display | Address | Phone |
|---|---|---|---|---|---|
| `table` | where `modes` names it (unsaid: always) | cells with `edit` | Compact, Columns, Group by | — | the kit's cards |
| `feed` | where `modes` names it (unsaid on a whole-page list: with the List) | — | — | — | one entry with `table`, «List» |
| `grid` | a picture or a face | — | Card data (3) | — | 1 column, 2 from 600 px |
| `sheet` | work that changes many rows and fields at once (0068; inside a page where the table has `edit`, 0079) | typed, pasted, filled cells | Columns, Sort (inside a page: Columns, when it types the shown ones; the order is the table's headers') | — | not offered |
| `board` | a Select/Link with few values | lane, `rankField` | Columns by, empty lanes, Card fields | `lane`, `cards`, `empty` | a lane at a time |
| `calendar` | a Date/Datetime | start, end; create in a slot | Colour by | `cal`, `date`, `colour` | Agenda first |
| `timeline` | start and end; a resource | start, end, resource | Rows by resource | `scale`, `date`, `rows` | a list by day or resource |
| `agenda` | a Date/Datetime and whose | start, end, resource | Colour by | `cal`, `date`, `colour` | Day and Month |
| `tree` | a Link to the same DocType | parent, `rankField` | Open/Close all | — | drill-down |
| `matrix` | rows × an axis of records | a square | — | `date` (with `day`) | a card per row |
| `planner` | resources × time under the product's rules | start, end or length, resource or crew | Row height, Colour by, legend, weekends, whole day, focus | `date`, `zoom`, `axis`, `colour`, `height`, `legend`, `weekends`, `fit`, `pane`, `tab` | the day, the queue a second tab |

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
- **Phone**: `phone: false`; `?mode=sheet` opens the view that opens with «Sheet is shown on a computer.». The grid's phone
  cards (`kit/grid/phone`) are for the catalogue's grid only.
- **The same pickers and drawing** (decision 0070): a choice, a link and a date open the kit's one pickers on the `grid`
  ground (`PickEditor` → `ChoicePick` / `DatePick`), with the list's values (`columnChoices`) and the one Link search
  (`columnSearch`); a letter starts the search, Enter writes and goes down, Tab right, Escape puts back. A cell is drawn
  by the list's cells (a status its badge, a link its title).

- **Its own columns** (decision 0079 §3): `columns` names the fields it types, in order — the list's columns, those
  «Columns» hides too — and groups them under a title (`{ group: __('Planning'), columns: ['planned', 'due'] }`, the
  grid's column groups). Unsaid: the columns the head shows. The first is the row's title, pinned left.
- **Two sheets on the same rows: no** (a view declared twice is a mistake, `modeProblems`): one sheet, its columns in
  groups, types the whole row in one pass; different rows (a job's welds done beside its joints) are another list.

Off by default: a list has List and Feed; declare the Sheet only where the product asks for it (no boilerplate list
declares it; the catalogue's examples do). Live `/kit/one-list?mode=sheet` (refusals with why); the grid alone on memory
sources: `/kit/grid`, `/kit/grid-editors`. Gotchas: a page never mounts `<DataGrid>` (`lines-sources.spec.ts`);
`useDocTypeSource` is gone (records are the list's Sheet).

#### The Sheet inside a page

**Decision 0079** (`kit/lists/table/TableSheet.vue`, `table/sheet.ts`): a `DataTable` offers the same
`{ kind: 'sheet' }` where it says how its rows change (`edit`); without `edit` it does not, and the console says why. For
the tables of a record's page that are typed many rows at a time (a job's joints from a drawing, the results of its
controls from a laboratory's report).

```ts
defineList<Joint>({
  // fill: the work here is typing a drawing's joints, many rows at a time
  key: 'welding.joints', rows: 'page', use: 'fill', columns,
  edit: { fields, door, add: { label: __('Add a joint') }, insert, remove },
  modes: [
    { kind: 'table' },
    { kind: 'sheet', columns: ['number', { group: __('Joint'), columns: ['assembly', 'thickness_a'] },
                               { group: __('Assignment'), columns: ['wps', 'welder'] }] },
  ],
})
```

- **The rows** the table's band keeps (search, quick filters, Filter), in its order, all of them (no pages: the grid
  scrolls in its box, as high as the window unless the page gives `maxHeight`). The band stays the table's.
- **One door, the table's** (`useTableEdit`, the row mode's engine): with `edit.door` each gesture goes at once, a row's
  cells as one write — refused with the door's words, a conflict with who and when («Keep theirs · Keep mine» on the
  sheet's cell), offline in the table's queue (its bar counts it); without a door the values go into the page's draft and
  are saved **together** with the page's Save (`EditBar`, its guard). The rules are the table's: `readOnly` once above,
  `locked`, a column's `locked`, `editable`, `validate`, `required`, the field's type and choices. A column `edit` does
  not change is read with «… cannot be changed here.»; a refusal or a conflict is said on the sheet's cell, not again
  above the table (`unmark`).
- **New rows at its foot** («+ Add row», Mod+Enter) where the table adds and removes rows (`edit.insert` with
  `edit.add`, and `edit.remove`, which the sheet's undo needs; without it `tableProblems` says so): a row missing a
  required value waits in the sheet; once whole the table makes it with `edit.add.values`, the sheet finds it among the
  table's rows (not the band's; a page that adds it a moment later is waited for) and what was typed goes through the
  door. Refused (the door, the page's `validate`), the row is taken back and the sheet keeps it with the words. Place:
  `{ after }`, or `{ before }` above the first row (a page whose `insert` ignores `before` puts it at the end). The
  band's «Add» steps aside while the sheet shows (one «Add» per view). Rows go from the row's menu (`edit.remove`) and
  come back with the sheet's undo.
- **A row typed out of the band** (its status written under a status filter) or that the table's sort would move stays
  under the cursor until the person leaves it or the band changes; writes and undo find rows through the table, never
  only the band. A row the page adds after the sheet stopped waiting is taken back as soon as it comes.
- **One predicate adds rows**: `sheetInserts(edit)` (insert, add, remove, not read-only) for the sheet's «+ Add row»,
  the band's «Add» that steps aside, and an empty table drawn as a sheet; the table's bar drops only «Saving…» and
  «Saved» (`sheetBarIndicator`), and the sheet shows a value waiting for the network (the editor's overlay).
- **Saved, or later**: into the page's draft, or waiting in the table's queue without the network, a cell is answered
  `later` — no «Saved», nothing counted in the sheet: the page's Save, or the table's bar, says it. While the sheet
  shows, the table's bar drops its «Saving…/Saved» (the sheet's own) and keeps the read-only reason and the offline count.
- A `Check` field ticks in the sheet; a 0048 `check` field (there or not, with its words) and one the page opens
  (`open`) are read in the sheet and changed in the List.
- **The sheet's own undo** (↶, Mod+Z, a whole gesture), no step of the page's; **totals** of the columns with
  `aggregate`; a row opens from its menu as its click opens it in the List (its page, its window); **phone**: the List's
  cards, and a link naming the sheet says «Sheet is shown on a computer.» once.

Live: the document register of `/kit/datatable?case=page`, view «Sheet» (the planning under one title, the sheets'
total). Gotcha: a `DataTable` without `edit` but with a page's own `change` gets no Sheet — say the fields in `edit`.

**A sheet like a spreadsheet** (decision 0099): `{ kind: 'sheet', fill: true, grow: ['description'], blankRows: true }`
on a table whose rows are made here (`sheetInserts`). `fill`: the sheet takes the width of its place — the declared widths
are the minimums, the width left goes to the `grow` fields (unsaid: the widest column not pinned), past the usual 640 px —
and its box goes down to the bottom of the window (`maxHeight` ignored; the page scrolls past a short window).
`blankRows`: after the rows, numbered empty rows, enough to fill a window, at least five. A value typed or pasted into
one makes the row at the end of the rows (`edit.insert` with `edit.add.values`, then the cells through the door or into
the draft: the same path as «+ Add row»), one row per line of a block, in order; the grid renames the cells to the new
key. The step's undo empties the new row and it goes (`edit.remove`); redo makes it again. Empty rows have no «+ Add
row», no menu but the clipboard and «Clear cells», no Open, no row acts, no totals, cells drawn empty (no «—», no
computed value); the rules (`locked`, `editable`) read them as a new row with `edit.add.values`. A row made but still
missing values stays: say what is missing with the page's own columns. Not with a tree (`subRows: { kind: 'same' }`).
Under the hood: the grid's `fill` and `GridColumn.grow` (`core/columns.ts` `fillWidths`), and `withBlankRows(source,
{ count })` (`kit/grid/sources/blank.ts`, `GridSource.blank`), which any grid source can use.

**The tree sheet** (decision 0091): rows that hold rows of the same table (a bill of materials: assemblies and parts) are
written as a sheet when the table's `subRows` say the field of the row a row stands in —
`subRows: { kind: 'same', of, parent: 'parent', holds: (r) => r.kind === 'a' || __('A part holds nothing.'), paste, pasteColumns }`.
The kit draws the outline numbers (1, 1.1, 1.2.1) and the arrow; Alt+→ / Alt+← write `parent` through the table's door
(one step of Mod+Z); Mod+Enter, «Insert above/below», «Duplicate» and «+ Add row» ask the page's `edit.insert` for a row
in its place (`RowPlace.parent` with `after` or `before`); a block from Excel with its level in the first column goes to
`paste(rows, { into, after })`, which makes them in one go and answers their keys. A cell `editable` answers `{ blank }`
for is gray, empty and says why (NPM2 keeps the gray). `cellBar: false` on the sheet mode takes away the cell bar over the
cells, where the cells say it all. Never a tree of the page's own over the grid.

### `BoardMode`

Records that move through stages: lanes by a field, cards dragged between them (and within, with `rankField`). Not a
history (`Timeline`), not many values (more than a screen of lanes). Designed first: [how to design a
board](#how-to-design-a-board).

```ts
// the product's own states as lanes: the server's moves table, its method moving the state, a rejection's reason with it
{ kind: 'board', laneField: 'status', lanes, rankField: 'rank', cardFields: ['customer', 'amount'],
  laneSummary: (value, rows) => formatCurrency(sum(rows, 'amount')),
  moves: { from: { Draft: ['Pending'], Pending: ['Approved', 'Rejected'] } },  // required: or (row, from, to) => why | null, or 'free'
  ask: (row, to) => (to === 'Rejected' ? { reason: __('Why is it rejected?') } : null),
  write: { method: 'myapp.api.requests.move' } }  // a state: the server's method; over a Workflow a company made, `boilerplate.api.record.transition`
```

`BoardModeDecl` (decision 0077 §3): `laneField` (required), `moves` (required: `'free'`, a map from a lane's value to the
values it may go to — `''` the «Without …» lane, a lane missing from the map lets nothing out —, or `(row, from, to) =>`
why not in the product's words; moving inside a lane is always allowed), `ask?(row, to)` and `write?` (`{ method, args?
}`) as the [common contract](#views-that-move-things-one-contract) says — a move into another lane sends `values: {
<laneField>: value, ...asked }`, a board without `write` names the question's `field`, a move inside a lane never calls
the method, and after a step that submits the rank field needs `allow_on_submit` —, `laneBy?` («Columns by»: default
the lane field only; on another field the cards show, none moves, and the board says why once), `lanes?` (`{ value,
label, theme?, locked?, can?, limit? }[]`; default the Select's options; values found in rows get a lane anyway; `can`:
who may bring a card in, the others see the lane dimmed with «You cannot move cards here.»; `limit`: the count amber at
it, red over it, a move over it asks first and is never refused), `rankField?` (a Float; without it a drop only changes
the lane), `cardFields?` (≤ 3), `hideEmptyLanes?`, `laneSummary?(value, rows)` (a figure of the loaded cards). Its
place layer: a lane's `locked`, «Without …», `can`, `moves`, `limit`. Emits `change(row, patch, how)`, `create`,
`more(lane)`, `update:folded`.
Draws lanes with total, lock, «+ New in X», a fold into a strip (kept for the person); «Without X» last (refuses
drops); «Load more» per lane; while a card is carried the lanes it may not enter are dimmed with why; cards
(`BoardCard`) with ⋯ «Move to…». Keys: the card's link is the handle; Space lifts, arrows choose lane and place, Enter
drops. Phone: lanes as tabs, no dragging, «Move to…» in the sheet with a refused lane shown with why. Live `/kit/board`,
`/examples/pipeline`. Gotchas: it fills its container's height; without `rankField` no «Move to top».

### `BoardCard`

**Internal**: one card of `BoardMode` from `cardFields` (the guard's `INTERNAL`). Props `title`, `to`, `fields`
(`{ field, label, value, column?, loaded? }[]`), `locked?`, `fixed?` (nothing moves: no grab, no lock), `selecting?`, `selected?`, `lifted?`, `ghost?`, `phone?`,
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
`allDayField?`, `colourField?`, `lanes?`, `whatField?`, `whereField?`, `whoField?` (what, where, who: each its line on a
block of Week and Day as its height holds, one line under the title in the Agenda, in the Month's tooltip and in what a
screen reader hears; an empty one left out), `views?` (`month|week|day|agenda`, all; the first is default), `snapMinutes?`
(15). Emits `change` (changed fields only), `create` (a click is an hour), `range(from, to)`. Writes: Datetime via `toFrappeDatetime` (site zone); Date `YYYY-MM-DD`; all-day on a Datetime
`00:00:00`–`23:59:59` plus `allDayField: 1`. Keys: Space lifts, arrows move, Shift+↑/↓ the end,
Shift+F10 «Reschedule…» (the one `RescheduleDialog`). Its bar is `PeriodBar`, its moves `kit/dnd` (a finger after a 250 ms
hold). A read-only list (`mayChange: false`) moves nothing, draws no lock per item and creates nothing. Phone: Agenda first, no Week. Live `/kit/calendar`. Gotcha: a Date end is the last day included.

### `TimelineMode`

A plan over time: a Gantt (tree by `parentField`, finish-to-start arrows, progress, milestones, critical path), or rows by
`resourceField`, overlaps stacked. Not one process's steps (`Timeline`), not resources under rules (`planner`).

```ts
{ kind: 'timeline', startField: 'exp_start_date', endField: 'exp_end_date', parentField: 'parent_task',
  dependsOnField: 'depends_on', progressField: 'progress', milestoneField: 'is_milestone' }
```

`TimelineModeDecl`: `startField`, `endField` (required), `resourceField?`, `resources?`, `parentField?`, `dependsOnField?`
(comma list, array, or child rows with `task`), `progressField?` (0–100), `milestoneField?`, `scales?`
(`day|3days|week|month|quarter`; default day, week, month, quarter), `snapMinutes?` (15), `fieldtype?` and
`endFieldtype?` (filled by the list from the DocType, as the calendar's).

It takes the mode contract only (decision 0076 took out the «tool» layer nobody used: work given to people over hours
is the `planner` view). Its bar is `PeriodBar`, its moves `kit/dnd`, its values and period `kit/schedule`; its own axis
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
(`TreeView`). Designed first: [how to design a tree](#how-to-design-a-tree).

**Declared, never on by default** (decision 0070 §8): an alternative to List and Feed for records with a parent (a Link
to the same DocType); no boilerplate list declares it. It reads with the list, writes through its door, and a row's
`rowFields` are the list's cells' words.

```ts
{ kind: 'tree', parentField: 'parent_task', isGroupField: 'is_group', rankField: 'rank', maxDepth: 3,
  moves: (row, parent) => (parent?.status === 'Closed' ? __('A closed task takes nothing.') : null),  // required, or 'free'
  holds: (parent, child) => (parent.kind === 'Package' && child.kind !== 'Task' ? __('A work package holds tasks only.') : null),
  locked: (row) => (row.is_folder ? __('A folder moves on the Files page.') : null),
  ask: (row, parent) => (row.status === 'In progress' ? { reason: __('Why does it move?'), field: 'moved_because' } : null),
  lazy: true }                                                                          // a level at a time
```

`TreeModeDecl` (decision 0077 §4): `parentField` (required), `moves` (required: `'free'` or `(row, parent | null) =>`
why not, in the product's words; reordering among the same siblings is always allowed), `holds?(parent, child)` (what
may sit under what), `maxDepth?` (a root is level 1; the branch that moves counts whole), `locked?(row)` (rows that
never move here, drawn with their lock; they still take rows), `ask?(row, parent)` and `write?` as the [common
contract](#views-that-move-things-one-contract) says (the method gets `values: { <parentField>: parent, ...asked }`; a
reorder among the same siblings never calls it; without `write`, a list on the server writes through the kit's
`boilerplate.api.tree.move`, only for a DocType that declares its tree — on any other every move is refused, and the
console says so in development: [the server's side](#how-to-design-a-tree)), `lazy?` (the roots, then a branch when it
opens, each row's children counted on the server — `api.tree.level`; orphans at the top with «In X»; with filters, a
search or a queue: matches and ancestors as without it), `isGroupField?`, `rankField?` (siblings by rank, a row
without one last, as the board), `rowFields?` (≤ 3), `allowRoot?` (`true`), `openLevels?` (1). The kit refuses a row
into itself or a descendant. Its place layer: itself, the top level, the depth, `holds`, `moves` (`judgeTreeMove`,
`kit/modes/tree/rules.ts`). While a row is carried (pointer, keys) the places it may not go are dimmed with why
(`data-tree-refused`), and so in «Move to…» and on the phone. A group row's menu has «New inside…» where the list
creates (the parent filled). Ancestors of matches are greyed and open; ≤ 1,000 matches (a lazy level ≤ 1,000 rows,
`TREE_CAP`). Phone: one level at a time. Live `/kit/tree` («A designed tree», `?demo=tasks`). Gotchas: no virtual
rows; a File folder's move renames its path: `locked` it.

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

### `PlannerMode`

By path: `kit/modes/planner/PlannerMode.vue` (declared, never imported). Records placed on resources over time — people,
vans, rooms — under the product's rules: resources in rows, time across, drawn by `ResourceTimeline`; the list's rows
without a place in a queue on the left; «Find a place» or the product's panes on the right, in place of the preview.
Not a plan of phases with dependencies (`timeline`), not a column per person with no rules (`agenda`), not one
technician's day (a page of the product's). **Designed, never switched on**: [kit-planner.md](kit-planner.md) is its one
home — the questions, the server's side, every key.

```ts
{ kind: 'planner', resourceField: 'technician', startField: 'starts_on', endField: 'ends_on', durationField: 'minutes',
  resources: { method: 'myapp.api.visits.planner_axis' },                    // the axis for the window on screen
  rules: { write: { method: 'myapp.api.visits.place' }, overlap: 'warn', outsideHours: 'warn', judge } }  // required
```

`PlannerModeDecl` (decision 0077 §5): `startField`; `resourceField` or `crew: { table, field, lead? }`; `endField`
and/or `durationField`; `resources: { method, args?, watch? }`; `rules` (required: `write`, `overlap`,
`outsideHours`, and `ask?`, `locked?`, `dim?`, `judge?`, `words?`, `writeMany?`); `items?`, `find?`, `zooms?`, `step?`
(15), `weekends?`, `colourBy?`, `look?`, `travelField?`, `queueGroups?`, `axisFilters?`, `panes?`, `acts?`, `summary?`,
`guides?`. It reads the window
on screen (whole weeks) up to 5,000 rows (`PLANNER_CAP`) and the rows without a start. Phone: the day, each resource's
items in order, the queue as a second tab. Inside a page it draws only rows the table holds (no `items`, no server
rows). Live `/kit/planner` (`pages/kit/plannerDemo.ts`).

Its rules, pure (`kit/modes/planner/planner.ts`), for a product's own tests of its `judge` against its server's cases:

- `judgePlace(input) → Verdict`: a place judged in the contract's order — the kit's rules (`kitVerdict`), then `dim`,
  then `judge`; the first refusal wins, the warnings add up.
- `KIT_WORDS`: the kit's sentences (`busy`, `outsideHours`, `capacity`) that a server repeats, or `rules.words` replaces.
- `outsideWeek(hours, start, end, zone) → boolean`, `busyIndex(decl, rows, axis, o)` (what each resource is busy
  with), `crewOf(decl, row)`, `spanOf(decl, row, zone)`, `placePatch(decl, row, place)` (what a place writes),
  `valuesOf(value)` (a list read from an axis value).

## Designing a view that moves things

Answer the questions in words first, with the person who owns the work (a sales manager, a dispatcher), then write the
rules once on the server and repeat their words in the declaration: the page judges first so the person sees why, the
server judges last because it is the truth. The keys are each view's section above; the contract is
[above](#views-that-move-things-one-contract).

### How to design a board

**The questions.**

1. **Which field are the lanes?** The record's state, moved by the server: the board's real use. A product's own
   states are a Select its controller guards (a product creates no Frappe Workflow); a Workflow's state only where a
   company made one through document control ([kit-record.md › Moving a record through its
   states](kit-record.md#moving-a-record-through-its-states)). An owner or a priority is a sorting surface
   (`moves: 'free'` is honest there). A computed state (overdue, expiring) is never a lane: nobody can drag a record
   into it.
2. **Which moves, in which words?** Write the table from → to with the owner of the process, the same table the
   DocType's `validate` keeps. A map (`moves: { from: { … } }`) refuses in the kit's sentence, «{0} does not go from
   {1} to {2}.» with the card's title and the two lanes' labels: the server raises the same msgid with the same three
   words. A function (`(row, from, to) =>`) when a step depends on the record or deserves its own sentence: one
   function of words both sides say (the pipeline's `stageRefusal`, whose sentences the server repeats).
3. **Which moves come back?** A move with no way back (Lost, Invoiced) has no Undo: decide it, do not discover it.
4. **What does a move need?** A reason (Lost, Waiting), a value the target state requires (the date accepted): `ask`,
   and the server requires it at that state.
5. **Who may bring a card into a lane?** `can` on the lane, and the same check on the server.
6. **How many cards may a lane hold?** A work-in-progress `limit` warns and asks; it never refuses.
7. **Who writes the move?** A state is always moved by the server, never written by the page (founding rule 4): the
   field is read-only and the board's `write` is the product's method, which takes what the board sends (`{ doctype,
   name, values, reason? }`) and makes the move with its side facts (`sent_on`); over a Workflow a company made,
   `boilerplate.api.record.transition`. A field that is no state (an owner, a priority): no `write`, the list writes
   it, and `validate` guards it.
8. **Does the order inside a lane matter?** `rankField` (a Float); otherwise the cards follow the list's sort.
9. **Which records never move?** The list's `lockedReason` (a signed quote), said on the card.
10. **What else may people group by?** `laneBy`: the cards show there, none moves. A figure per lane:
    `laneSummary`, of the loaded cards only.

**The declaration** (the quotes pipeline, `pages/examples/quotes.ts`, live `/examples/pipeline`):

```ts
modes: [{ kind: 'board', laneField: 'stage', lanes, rankField: 'rank', laneSummary: summary,
          moves: stageRefusal,                    // (row, from, to) => why not | null: the server says the same words
          ask: (row, to) => (to === 'Lost' ? { form: lostReasonForm(String(row.name)) } : null) },
        { kind: 'table' }, { kind: 'feed' }],
lockedReason: (row) => (row.name === SIGNED ? __('Signed by the customer: change it from the quote.') : null),
```

A fixed table with a reason kept in a field, a limit and a lane nobody fills by hand (`pages/kit/BoardDemo.vue`, live
`/kit/board`):

```ts
moves: { from: { '': ['Open'], Open: ['In Progress', 'Waiting'], 'In Progress': ['Open', 'Waiting', 'Done'],
                 Waiting: ['In Progress'], Done: ['In Progress'] } },
ask: (_row, to) => (to === 'Waiting' ? { reason: __('What is it waiting for?'), field: 'waiting_for' } : null),
lanes: [ …, { value: 'In Progress', label: __('In progress', null, 'Work order'), theme: 'amber', limit: 6 },
         { value: 'Invoiced', label: __('Invoiced', null, 'Work order'), theme: 'gray',
           locked: __('Set by the monthly invoicing run, not by hand.') } ],
```

**The server.** The moves table and the values a state requires live in the controller's `validate`, so every door
obeys them — the board, the record's acts, an import, the assistant (the recipe:
[kit-record.md › Moving a record through its states](kit-record.md#moving-a-record-through-its-states)); its refusal
is the same English sentence the page's `moves` returns, so both say the same Italian. The product's method moves the
state (the recipe's `move`, in the shape the board sends) and checks a lane's `can` capability again (in the method,
or in `validate`). Over a Workflow a company made, `api.record.transition` takes the board's
`values`: the state picks the step the person may take now (the Workflow's roles are all it checks: a lane's `can` is
the product's, in `validate`), the other values (what `ask` asked) are written just before it in the same transaction
— only fields the person may write —, the reason is kept in the history, a rule's block asks «Go ahead anyway». Those
values are saved before the step: its `validate` sees them as already saved (`has_value_changed` is False, «Value
Change» notifications fire at that pre-save); «on change» logic for an asked field goes in the product's own
`write`.

**The test.** One JSON file of cases — a record (its state, what it holds), from → to, the refusal's words or none —
read by a server test (`<app>/tests/test_<module>_moves.py`: each case saved through the controller or the `write`
method, refused in those words or not) and by a Vitest (`frontend/tests/unit/<module>-moves.spec.ts`: `moveRefusal(decl.moves,
row, from, to, words)` from `kit/modes/moves.ts`, with the list's own declaration imported from its factory). The
moves table and its sentences cannot drift apart unseen.

**The states.** First use (the lanes go, the empty state creates); filtered to nothing, «No results» with «Clear
filters»; loading (the lanes' skeleton); error with Retry; read-only (one sentence above, no lock per card); «Without
X» last, refusing drops; «Load more» per lane; «Columns by» another field, said once.

**The phone.** Lanes as tabs; «Move to…» in a sheet, a refused lane shown with why; the question in the same sheet.

**Not this.** A board with no rules said (it does not compile) or `'free'` on a state the server restricts (every
drop comes back refused); the rules only in the page ([contract](#views-that-move-things-one-contract), 8); a state
written by the list as a plain field; an act beside the board that writes only the state (founding
rule 1, answer 4); a lane for a computed state; `limit` used as a refusal; a lane's total from the server in
`laneSummary` (it adds the loaded cards).

### How to design a tree

**The questions.**

1. **Is it records of one DocType under one another** (a Link to itself that is a parent)? Otherwise: rows under a
   row (`subRows`), a tree the page holds (`TreeView`), a Documents folder (`FolderBrowser`). Never `amended_from`
   («Revision of»): a revision is no child.
2. **Which rows take children?** A Check (`isGroupField`); without it any row does.
3. **What may sit under what?** Kinds holding kinds (a phase holds packages, a package holds tasks): `holds`.
4. **Which places refuse?** A closed parent, the top level for anything but a phase: `moves(row, parent)`;
   `allowRoot: false` when nothing sits at the top.
5. **How deep?** `maxDepth` (a root is 1; the whole branch that moves counts).
6. **Which rows never move here?** `locked(row)` (a folder whose move renames paths), besides the list's
   `lockedReason`.
7. **Does a move need a reason?** `ask`, written in a field or kept in the history.
8. **Who writes?** The kit's `api.tree.move` for a declared tree, or the product's own `write` when a move does more
   (renumbers codes, moves costs).
9. **Does the order among siblings matter?** `rankField`.
10. **How big will it get?** Past a thousand rows, `lazy: true`.

**The declaration** (a project's plan, `pages/kit/treeTasks.ts`, live `/kit/tree?demo=tasks`):

```ts
{ kind: 'tree', parentField: 'parent_task', isGroupField: 'is_group', rankField: 'rank', rowFields: ['kind', 'status'],
  openLevels: 2, lazy: true, maxDepth: 3,
  holds: (parent, child) => kindOf(child) === 'Phase' ? __('A phase stays at the top level.')
    : kindOf(parent) === 'Package' && kindOf(child) !== 'Task' ? __('A work package holds tasks only.') : null,
  moves: (row, parent) => !parent && kindOf(row) !== 'Phase' ? __('Only a phase sits at the top level.')
    : parent?.status === 'Closed' ? __('{0} is closed: it takes nothing new.', [String(parent.title)]) : null,
  locked: (row) => (kindOf(row) === 'Phase' && row.status === 'Closed' ? __('A closed phase stays where it is.') : null),
  ask: (row) => (row.status === 'In progress'
    ? { reason: __('Why does a task under way change place?'), field: 'moved_because' } : null) }
```

**The server.** Declare the tree once, on the DocType's resource (`<app>/permissions/capabilities.py`):
`resource("tasks", "Tasks", doctype="Project Task", tree_parent="parent_task", tree_group="is_group")`; a DocType
`is_tree` still needs its `resource(...)` (its own parent field and `is_group` are read, no `tree_parent`): a DocType
that is no resource of the app is no tree there. Then `boilerplate/api/tree.py` serves it: `move` checks again the
resource's `write` and Frappe's permissions (write on the record, read on the new parent), the declared parent field
through the field door, the asked values as the field door judges them, a parent missing or taking no children, the
cycle (the parents walked up, locked while the move is written), the top level where the parent field is mandatory;
`allow_root` and `max_depth`, sent by the page, are checked as it asks — words for the person, not the guard; the
reason stays as a comment. `level` reads a lazy tree a level at a time, each row with its children counted, orphans
at the top. The page's `moves`, `holds`, top level and depth are the DocType's `validate` (the guard) or the product's
own `write`, which then checks the cycle too. A DocType with no declared tree and no `write`: every move refused.

**The test.** As the board's: one JSON file of cases (a row, its new parent, the refusal's words or none) read by the
server test of `validate` or the `write` method, and by a Vitest of `judgeTreeMove({ rules: decl, row, place: {
parent, nests, level, height }, item })` (`kit/modes/tree/rules.ts`) with the list's own declaration.

**The states.** Loading, first use, no results, error; matches with their ancestors greyed and open (≤ 1,000);
orphans at the top saying «In X»; a lazy branch loading or failed with Retry; read-only said once.

**The phone.** One level at a time with the trail back; «Move to…» in a sheet, the refused places with why.

**Not this.** A tree on a Link that is no parent; the rules only in the page ([contract](#views-that-move-things-one-contract),
8); a big tree without `lazy`; a File
folder that moves (`locked` it: its path changes); a tree for rows that belong to one record (`subRows`).

### How to design a planner

The planner has the most to decide — what a resource is, where its hours and absences come from, what may overlap,
what a move writes and who sees it, what «Find a place» proposes — and its own reference: [kit-planner.md](kit-planner.md).
The pattern is the board's and the tree's: the rules once on the server, the same words in the page's `judge`, the same
cases tested on both sides.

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
`v-model:picked`), `phone` (drill-down), `dropTarget` (`{ key, refused? }`, files dragged over), `refuse(node, parent)`
(the consumer's rule for a place, after the tree's own: refused places are dimmed with why while a node is carried, and
in «Move to…»).
`TreeViewNode`: `key`, `label`, `group`, `children` (`undefined` = lazy), `icon`, `meta`, `muted`, `locked` (why it cannot
move), `lockQuiet` (no lock drawn when that is the node's nature), `dropLocked`, `disabled`, `checkable`, `data`.
Models `expanded`, `selection`, `picked`. Events `open(node)`, `move(node, { parent, index })` (its handler may answer a
promise of `false`: the move did not happen, a question closed; the tree says the node stays). Exposed `expand`,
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

`DataGrid` is the list's Sheet (`SheetMode`, decision 0068; `TableSheet` inside a page, 0079), never mounted by a page; its engine also serves other kit
pieces, and a page imports only its types (`GridRow`, `GridColumn`, `Op`). `kit/grid/core`: cell types, `parseCell`/`formatCell`, ops, history, paste, fill. `GridField.vue`: a
value's field (row popup, «Edit…», `DeclaredForm`). `kit/grid/editors`, `kit/grid/sources/meta.ts`. A copied
value's text is `cellText(column, row, { purpose: 'copy' })`.

## Constants

`KIT_MODES` · `RANK_STEP` 1024 · `MIN_RANK_GAP` 1e-6 · `MAX_COLUMNS` 200 (a matrix's axis) · `GESTURE` (the press's
defaults); by path, `DEFAULT_MODES` (List and Feed) and `IN_PAGE_MODES` (the List) in `kit/collection/registry.ts`,
`PLANNER_CAP` 5000 (a planner's window) and `PLANNER_KEYS` (its own keys) in `kit/modes/planner/planner.ts`. The
list's (`WINDOW_CAP`, `TREE_CAP`): [kit-lists.md](kit-lists.md#constants).

## Gotchas

- **Modes create only for who may**: `create()` checks `create.can`, and the list hands its modes `canCreate` (a
  board's lane «+ New in …» is not drawn, an empty calendar or agenda slot and a drawn timeline stretch are not
  clickable without it); a read-only list (`mayChange: false`) creates nothing on empty space either.
- **`peek` replaces the defaults**: name every mode that should preview.
- **An unregistered mode is silently absent** (`?mode=` falls back): `kit/modes/register.ts` must be imported by `main.ts`.
- **The List alone is the default** (decision 0112 §4): a list that names no views offers the List; the Feed, a
  Calendar, a Board come only where the records' shape asks for them, named in `modes`.
- **A product's view that asks** (`askBeforeMove`) mounts `<MoveQuestion />` once, or its form is never drawn.
- **Never mount a mode in a page** to show records: declare it.
- **A Date end is the last day included**; write Datetimes with `toFrappeDatetime`, never `toISOString()`.
- Board and timeline fill their container's height.
- `TreeView`, `OrgChart` are controlled: an event the page does not apply changes nothing.

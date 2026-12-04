# Lists, cells, data, trees and moving by hand: `@/kit` in depth

The boilerplate's kit (`frontend/src/kit`, imported from `@/kit`) draws every row from one column declaration and one registry of cell kinds. This file is the whole reference of five of its folders — `kit/lists` (the one table), `kit/cells` (the column, the kinds, the text of a value, the editors), `kit/data` (org chart, pick list, condition builder), `kit/tree` and `kit/dnd` (moving by hand) — every piece a page or a product can use, with all its props, slots, events and modes, read from the code. Which piece for what, across the whole kit: [kit-map.md](kit-map.md) (founding rule 31). The common list (`CollectionPage`, `defineCollection`, its modes), the grid's engine and a document's lines declaration (`defineLines`, `useLines`…) are in `kit-collection.md`; a record page in [kit-record.md](kit-record.md). The rules themselves are in SKILL.md («Lists in NPM2's boilerplate») and [founding-rules.md](founding-rules.md): this file links them, it does not repeat them.

Design and decisions (Italian): docs/CELLE.md (decision 0020: cells), decisions 0027, 0029, 0030, 0047, 0048 (the table), docs/KIT.md › Liste, Dati, Albero, Il trascinamento comune. Live (System Managers, developer mode; under the app's base, `/boilerplate/…` in the boilerplate): `/kit/datatable` (`?case=row|dialog|acts|page`, `&state=normal|loading|empty|filtered|error|readonly|many|conflict|saving`), `/kit/cells`, `/kit/data`, `/kit/tree`, `/kit/lines`, `/kit` (the index, `pages/KitCatalog.vue`).

## Index: what the person is doing → the piece

| The person is… | Pieces | Section |
|---|---|---|
| reading, opening, changing rows inside a page | `DataTable`, `defineTable` | [The table](#the-table-rows-inside-a-page) |
| paging through rows | `TablePager`, `ListCount` | [`TablePager`](#tablepager), [`ListCount`](#listcount) |
| opening a row into the rows under it | `DataTable` `subRows`, `flattenSubRows`, `subRowSums`, `toggleOpen` | [Sub-rows](#rows-under-rows-sub-rows) |
| widening and pinning a table's columns | `fitWidth`, `stepWidth`, `setPin`, `orderColumns`, `pinOffsets`, `readSizing`, `writeSizing`, `sizingStorageKey` | [Widths and pins](#widths-and-pins-of-a-tables-columns) |
| seeing one value, drawn by its kind | `Cell`, `CellField`, `registerCellKind`, the kinds' registry | [One value](#one-value-drawing-a-cell) |
| copying, exporting, searching, hearing a value | `cellText`, `valueText`, `cellDescribe`, `phoneText`, `sortRows`… | [The text of a value](#the-text-of-a-value) |
| seeing a count, the next to-do, a series in a column | `useCellData`, `createCellStore`, `fetchSource`… | [Rich cells' data](#rich-cells-data-one-call-per-column) |
| changing a status, a person, a choice, a date where it stands; choosing several people in a field | `StatusPick`, `PersonPick`, `PeoplePick`, `ChoicePick`, `DatePick`, `editorKind`, the `write*` helpers | [Changing a value where it stands](#changing-a-value-where-it-stands) |
| walking a hierarchy, moving things inside it | `TreeView`, `TreeMoveDialog`, `buildTree`, `moveNode`… | [The tree](#walking-a-hierarchy-the-tree) |
| seeing who reports to whom | `OrgChart`, `layoutOrgChart`… | [The org chart](#people-and-their-reports-the-org-chart) |
| choosing some of many and putting them in order | `PickList` and its helpers | [`PickList`](#picklist) |
| writing a rule of nested and/or conditions | `FilterBuilder` | [`FilterBuilder`](#filterbuilder) |
| moving things by hand in a piece of one's own | `usePointerDrag`, `useKeyboardMove`, `useAnnouncer`, `moveMessages` | [Moving by hand](#moving-things-by-hand) |
| writing a document's lines | `DataTable :lines` | [The lines of a document](#the-lines-of-a-document-datatable-lines) |

Every piece below has a section headed with its code name; `tests/unit/skill-kit-map.spec.ts` keeps the map, and each section names the test that refuses its misuse.

## Which one

| Ask | Use |
|---|---|
| Records on a list page of their own (a DocType's, or in memory) | `CollectionPage` + `useCollection(defineCollection({...}))` (`kit-collection.md`); `columns: 'auto'` for the DocType as it is; in memory `source: memorySource(...)`. Many at once: select, then the floating bar («Edit…», acts); no sheet |
| The lines of a document (quote, invoice, expense report, timesheet, budget), saved with it or row by row | `DataTable :lines` ([below](#the-lines-of-a-document-datatable-lines); `useLines` + `useLinesSource` or `useLinesAtOnce`; decision 0027, founding rule 22) |
| Rows inside a page that a person changes (a few columns typed one by one, or many data seen together) | [`defineTable`](#definetable)`({ edit: { mode: 'row' \| 'dialog' } })` + `<DataTable v-bind>` (decision 0029) |
| A list inside a page (a record's tab, a panel): many rows to search, filter, see on a calendar, open one by one | `defineTable({ head, modes, window, edit, acts })` + `<DataTable v-bind :rows :groups>` (decision 0030): the common list's band, one scroll with the page, the row's window — the page draws no head, scroller, switch or dialog. Live: `/kit/datatable?case=page` (`pages/kit/datatable/register.ts`, `InPage.vue`) |
| A few other rows inside another page, or rows that are not records | `DataTable :columns :rows` |
| A short list to scan and open, no headers | `DataTable look="feed"` |
| A row that opens into rows under it (sub-lines, a bill of materials, a customer's work orders) | `DataTable` `subRows` ([below](#rows-under-rows-sub-rows)); `defineCollection({ subRows })` on the common list. A hierarchical DocType moved by dragging: the common list's `tree` mode; a tree a page holds itself: [`TreeView`](#treeview) |
| People and their reports, as a chart | [`OrgChart`](#orgchart) (not a tree of things: `TreeView`) |
| Choosing some items and their order (a report's columns, a team) | [`PickList`](#picklist) (without order: `MultiSelect`, `kit-forms.md`) |
| A rule of nested and/or conditions (a saved filter, a rule's scope) | [`FilterBuilder`](#filterbuilder) (a list's filters are the list's band) |
| What happened to a record: its comments and changes | `ActivityTimeline` |
| The steps of a process: who did what, what is next, what is late — not a list | `Timeline` (`kit/display`, `/kit/display`); a wizard's own steps `Stepper` |
| Anything else on the screen | the whole kit by purpose: [kit-map.md](kit-map.md) |

Retired (gone from the kit, never recreate them): `FeedList` → `DataTable look="feed"`; `SelectionBar` → `SelectBanner` (the table shows it); `ListFooter` → `ListCount`; `BulkAction` → `Act`; `TableColumn` and a column's `key` → `Column` (`field`, `text`); `CellValue` → `Cell`; `DocListView`, `useDocList`, `usePagedDocList` → the common list; `EditableTable`, `LinesAdd`-less sheets → `DataTable :lines`; `RowDialog` → the row's popup (`RowWindow`); the table's own `BulkEditDialog` → `kit/edit/BulkEditDialog.vue`; `ColumnSettings` → `ColumnsChooser`; `Pagination` → `TablePager`; `DataGrid` and its sources → gone (decision 0047); `TreeTable`, `DataTable` `expandable` and `#expanded` → `subRows`; `FilterBar` → `head`. `tests/unit/lines-sources.spec.ts`, `sub-rows-sources.spec.ts` and `table-head-sources.spec.ts` fail on each, with file and line.

---

## The column declaration (`Column`)

```ts
import type { Column, DataTableColumn } from '@/kit'
const columns: Column[] = [
  { field: 'customer' },                       // first column = the row's title (a real link)
  { field: 'status' },                         // Select named status → status badge
  { field: 'owner' },                          // Link to User → avatar + name
  { field: 'amount', aggregate: 'sum' },       // Currency → money with the row's currency, and a total
  { field: 'priority', kind: 'level', options: { themes: { High: 'red', Low: 'gray' } } },
]
```

Write `{ field }` and nothing else unless the field's type gives the wrong look. `options` is typed per `kind` (`vue-tsc` fails a wrong option).

| Key | Type | Default | What it does |
|---|---|---|---|
| `field` | `string` | — (required) | the row's field (in memory: the key); also `name`, `owner`, `_assign`, `_user_tags`, `_liked_by` |
| `kind` | a kind name | from the field ([`kindOfField`](#kindoffield)) | the drawing |
| `options` | per kind | `{}` (plus what the field gives: a Currency's currency, an Int's 0 decimals, a Rating's stars) | the kind's options (tables below) |
| `label` | `string` | the field's label (translated), else `humanize(field)` | heading |
| `width` | rem string (`'8rem'`, `'minmax(16rem, 1fr)'`) | the kind's | the title always flexes |
| `align` | `'start' \| 'end' \| 'center'` | the kind's (figures and dates end, check/star centre) | |
| `priority` | `1 \| 2 \| 3` | the kind's | 1 never folds; the 3s fold first, then the 2s, the rightmost first |
| `sortable` | `boolean` | the kind's | a sort on the header |
| `hidden` | `boolean` | `false` | offered in «Columns», off until the person turns it on |
| `pin` | `'left' \| 'right'` | — | sticks while the table scrolls sideways |
| `aggregate` | `'sum' \| 'avg' \| 'min' \| 'max' \| 'count'` | — | the total in a group's row and at the bottom |
| `phone` | `'title' \| 'meta' \| 'trailing' \| false` | the kind's | its place on the phone's row (`false`: not there) |
| `can` | `CapabilityCheck` | — | who sees the column (the server checks fields anyway) |
| `tone` | `(row) => Tone \| null` | — | colours only this cell's text (`danger`, `warning`, `success`, `muted`, `bold`), its `label` in the tooltip |
| `edit` | `boolean \| (row) => string \| null` | — | only the kinds that write by a gesture: `true`, or per row why not |
| `value` | `(row) => unknown` | — | a computed column |
| `text` | `(value, row) => string` | — | the text when the kind's is not enough (was `format`) |

`DataTable` reads more on a column (`DataTableColumn = Column & DataTableExtras`):

| Key | Type | Default | What it does |
|---|---|---|---|
| `hideBelow` | `'sm' \| 'md' \| 'lg'` | — | hidden below a breakpoint (the table also folds by `priority`) |
| `minWidth`, `maxWidth` | px | 64, 640 | bounds of a resize (`resizable`) |
| `resizable` | `boolean` | true | `false`: no handle on this column |
| `pinnable` | `boolean` | true | `false`: no pin entries in its menu |
| `why` | `string` | — | row mode: why a column that is no field is not typed («Calculated: price less discount.»), said on hover, no lock |
| `open` | `() => void` | — | the column is a thing of its own (a control, a course): its header is a button «Open {0}»; only on a column that does not sort (decision 0048) |
| `hint` | `string` | — | a second, quieter line under the header's name (0048 §5); the name wraps |

Without a DocType (`DataTable` without `:fields`), Frappe's own names keep their kinds (`owner`, `modified_by` person; `creation`, `modified` relative; `status` status; `_assign` people; `_user_tags` tags; `_liked_by` favourite), a column whose values are all numbers is `number`, the rest `text`: write `kind: 'date'`, `kind: 'currency'` (with `options.currency` or `currencyField`) there.

### Kinds from the field type

Defaults are align · width · priority · phone · card · weight (the noise rule counts the weight: at most 1 `mark`, 2 `graphic`, 1 `control` per row).

| Kind | From | Options | Looks | Defaults |
|---|---|---|---|---|
| `title` | the title field (the first column) | — | `text-base text-ink-gray-8`, second line `mt-1 text-sm text-ink-gray-5` | start · flex · 1 · title · hidden · text |
| `text` | Data, Select (not `status`), Autocomplete, Read Only | `context` (a Select's values translated), `lines: 1 \| 2`, `source` (words a product's method gives per row, read once for the rows on screen: [Rich cells' data](#rich-cells-data-one-call-per-column)) | `text-base text-ink-gray-7`, cut with … | start · 10rem · 3 · meta · field · text |
| `longtext` | Small Text, Text, Long Text, Text Editor, HTML/Markdown Editor | `max` (200) | one plain line | start · 14rem · 3 (no sort) |
| `code` | `name`, Barcode | `copy` | `text-sm tabular-nums text-ink-gray-6`, copy button on hover | start · 8rem · 3 |
| `link` | Link, Dynamic Link | `to(name, row)`, `card: RecordDecl \| 'auto' \| false` (the hover card) | the record's title (`<field>__title`); a link of its own with `to` | start · 9rem · 3 |
| `person` | Link to User, `owner`, `modified_by` | `pick`, `people: PersonChoice[]`, `emptyable` | `Avatar` sm (xs compact) + name (`__<field>_name`); with `pick` a [`PersonPick`](#personpick) | start · 10rem · 2 |
| `people` | `_assign`, Table MultiSelect of User | `max` (3) | `AvatarGroup` +N | start · 7rem · 2 · graphic (no sort) |
| `tags` | `_user_tags`, Table MultiSelect | `colours: Record<tag, Theme>`, `max` (2) | outline gray badges with a coloured dot, +N | start · 10rem · 3 (no sort) |
| `number` | Int, Long Int, Float | `precision`, `unit` (Intl unit) | tabular, right | end · 6rem · 2 |
| `currency` | Currency | `currency`, `currencyField`, `currencyOf(row)`, `precision` | the currency's sign, right | end · 8rem · 2 |
| `percent` | Percent | `precision`, `ratio` (0–1) | "75%" | end · 5rem · 2 |
| `date` · `datetime` · `relative` · `time` | Date · Datetime · `creation`/`modified` · Time | — | "24 Nov" (year when not this one) · "24 Nov, 10:42" · "3 hours ago" · "10:30"; right, quiet | end · 7/9/8/5rem · 2 |
| `duration` | Duration (seconds) | `unit: 'seconds' \| 'hours'` | "1 h 30 min" | end · 6rem · 2 |
| `check` | Check | — | ✓ or nothing ("No" to readers; on the phone its column's name when ticked) | center · 5rem · 3 |
| `status` | Select named `status` | `themes`, `icons`, `context` (default `'Status'`), `pick` | subtle `Badge`, theme from `statusThemes.ts`; with `pick` a [`StatusPick`](#statuspick) | start · 8rem · **1** · **trailing** · chip · mark |
| `level` | an ordered Select (chosen) | `look: 'dot' \| 'bars' \| 'stars'`, `themes`, `context`, `pick` | dot + word, signal bars, stars | start · 7rem · 1 · meta · chip · mark |
| `rating` | Rating (0–1) | `stars` (5), `count` (the value is the number of stars) | stars, "4 out of 5" to readers; writes by a click | start · 6rem · 2 · control |
| `colour` | Color | — | swatch + hex | start · 7rem · 3 |
| `image` | Attach Image, Signature | `lightbox` | `size-6 rounded-4` thumbnail, lazy | start · 4rem · 2 · hidden · hidden · graphic |
| `file` | Attach | — | icon by extension + name, a gray pill linking the file | start · 9rem · 3 |
| `email` · `phone` · `url` | Data with Email / Phone / URL; Phone | `label` (url) | `mailto:`, `tel:`, the host with ↗ | start · 12/8/10rem · 3 |
| `json` | JSON, Code, `_comments` | — | "3 keys", the tree in a popover | start · 6rem · 3 · hidden |
| `location` | Geolocation | — | map pin + place or coordinates | start · 9rem · 3 |
| `favourite` | `_liked_by` (the reader's own like) | `field` (a shared Check instead) | filled amber star; writes by a click | center · 5rem · 2 · sheet (in the ⋯) · control |

### Kinds you choose

| Kind | Reads | Options | Looks | Defaults |
|---|---|---|---|---|
| `due` | Date, Datetime | `done(row)`, `warnDays` (0) | "3 days late" red, "Today" amber (and within `warnDays`), "Tomorrow", "In 5 days", the date past a month | end · 8rem · **1** |
| `delta` | a number and a reference | `previousField`, `target`/`targetField`, `goodWhen`, `as: 'percent' \| 'amount'` | ↗/↘ "+12%"; green or red only with `goodWhen` | end · 6rem · 2 |
| `trend` | a series (a list or a JSON list) | `goodWhen`, `label`, `source` | the change from the first reading to the last | end · 6rem · 2 · graphic |
| `sparkline` | a series | `type: 'line' \| 'area' \| 'bar' \| 'winloss'`, `reference`, `goodWhen`, `label`, `source` | 64×20 (56×16 compact), gray, the last reading beside; on a phone its trend; to readers a sentence; `winloss` "7 up, 3 down" | end · 8rem · 2 · graphic |
| `progress` | a number on a total | `max`/`maxField`, `as: 'bar' \| 'ring'`, `limit`, `invert`, `text: 'percent' \| 'amount'` | a bar `h-1.5 w-16` + "75%", or a 20 px ring | end · 8rem · 2 · graphic |
| `icon` | a value and a map | `icons` (required, written out in full), `showLabel` | the icon, its word to readers (or beside it) | start · 3rem · 3 |
| `counter` | records of another DocType that point at the row, or a number/list in the row | `source` (required), `one`/`other` (translated, with `{0}`), `zero` (`''` says nothing), `to(row)` | "3 open jobs", a link to the filtered list; none in gray, never a link | end · 8rem · 2 |
| `activity` | the next open ToDo of the row | `source` (default `{ todo: true }`) | calendar clock + "Tomorrow · Call Rossi"; late red, today amber, with the word; "+2" more | start · 12rem · 2 |
| `toggle` | Check | `look: 'switch' \| 'check'` (a box: a matrix's squares, a dense table) | a `Switch` sm that writes (with `edit`); on a phone an entry of the ⋯ | center · 5rem · 2 · sheet · control |
| `actions` | the row's `acts` | — | the row's acts (one shown + ⋯) where the column stands, instead of at the end | end · 3rem · 1 · hidden |
| `handle` | the rank field (a Float, the board's `rankField` rule) | — | a grip: drag it (pointer, touch), or Space/↑/↓/Home/End/Enter on it; only while the rows are in that order (no sort, or that column ascending) and ungrouped, else turned off with why; may stand before the title; on a phone «Move up/down» in the ⋯ | center · 2rem · 1 · hidden |

Never draw these by hand in a `#cell-` slot: add a kind ([`registerCellKind`](#registercellkind)).

### Rows: title, leading, tone, acts

```ts
import type { Act, Tone, Leading } from '@/kit'
const acts: Act[] = [
  { key: 'dup', label: __('Duplicate'), icon: 'lucide-copy', on: 'row', primary: true, run: duplicate },
  { key: 'done', label: __('Mark done'), patch: { status: 'Done' } },               // row ⋯ and selection
  { key: 'del', label: __('Delete'), theme: 'red', delete: true, run: remove },      // always confirmed
]
const tone = (row): Tone | null => (row.late ? { tone: 'danger', label: __('Late') } : null)
const leading: Leading = { kind: 'avatar', field: 'customer_name', image: 'logo', shape: 'square' }
```

- `titleOf(row)` (default the first column's text), `subtitleOf(row)` (the line under it).
- `Leading`: `kind: 'avatar' | 'image' | 'icon'`; `field` (a name for the initials, a picture's URL, a value for the map); `icons` (value → lucide class written out; `''` for any other value); `iconField` (`image`: the icon when a row has no picture, a file's type); `image` (`avatar`: a field with a picture's URL); `shape: 'circle' | 'square'` (a person round, an organisation square; default square).
- `Tone`: `danger`, `warning`, `success` draw a 2 px edge at the row's start (`TONE_EDGE`); `muted` draws the row gray without coloured marks; `bold` the title medium. The `label` is said to readers and in the tooltip; never a colour alone, never a filled row, never an edge a status column already says (decision 0030 §8: the table warns in development, `toneProblems`).
- `Act`: `key`, `label` (the verb), `icon`, `theme: 'gray' | 'red'`, `on: 'row' | 'selection' | 'both'` (default both), `primary` (the one shown in the row as a ghost button named «{label}: {row}»; the others in its ⋯, named «More actions for {row}»; on a phone an `ActionSheet`), `can` (capability), `visible(row)`, `confirm(rows) → question`, `patch` (object or `(row) => object`, written through the table's `change`), `delete` (always asks, «Delete {row}?» · «This cannot be undone.»), `run(names)`, `to(row)` (a real link). No «Open», «Edit», «View» act: the title is the link (`tableProblems` says it). An act whose `patch` writes a `bulkEdit` field is the row's only (`oneWayListActs`); while a selection exists the rows' acts and ⋯ step aside (decision 0025 D3).
- The ink and edge classes are `TONE_INK` (`danger` `text-ink-red-6`, `warning` `text-ink-amber-8`, `success` `text-ink-green-7`, `muted` `text-ink-gray-6`, `bold` `font-medium text-ink-gray-8`), `TONE_EDGE` and `DOT` (a theme's small round mark): import them for a piece of the kit's own, never re-spell them.

---

## The table: rows inside a page

### `DataTable`

**What it is for.** The kit's one flat table: rows of anything inside a page (a record's tab, a dashboard panel, a dialog), rows that are not records, a short feed (`look="feed"`), rows changed in place (`edit`), a list inside a page with the common list's band (`head`), a document's lines (`:lines`). The common list's Table and List modes are this same table. **Not** a whole list page of a DocType (you lose views, filters, the address, realtime: `CollectionPage`); not a document's lines without `:lines`; not a tree a person reorganises by dragging (`TreeView` or the `tree` mode); never `frappe-ui/list` or a `<table>` in a page (founding rule 30). It does not fetch (except a related sub-rows' `load` when a row opens).

**How to use it.**

```ts
import { DataTable, defineTable, type Column } from '@/kit'
```

```vue
<!-- the least: read and open -->
<DataTable :columns="[{ field: 'subject' }, { field: 'status' }, { field: 'modified' }]"
           :rows="orders" :row-route="(o) => ({ name: 'Order', params: { name: o.name } })" />
```

```ts
// in a page, always declared once (founding rule 22): every key is a DataTable prop
export function registerTable(o: { door: LinesDoor; remove: (keys: string[]) => () => void }) {
  return defineTable<Doc>({
    tableKey: 'project.register',
    label: __('Document register'),
    columns: [
      { field: 'title', label: __('Document'), width: 'minmax(16rem, 1fr)' },
      { field: 'state', kind: 'status' },
      { field: 'planned', kind: 'date' },
      { field: 'author', kind: 'person', priority: 2 },
      { field: 'sheets', kind: 'number', aggregate: 'sum' },
      { field: 'scale', hidden: true, priority: 3 },
    ],
    subtitleOf: (r) => `${r.name} · ${__('Rev. {0}', [r.revision])}`,
    edit: {
      mode: 'row',
      fields: [{ field: 'planned', type: 'date' }, 'author', { field: 'note', type: 'text', wide: true }],
      editable: (r) => (r.issued ? __('Issued: it no longer changes.') : true),
      door: o.door, remove: o.remove, what: __('the document'),
    },
    acts: [{ key: 'review', label: __('Send for review…'), icon: 'lucide-send', on: 'row', primary: true, run }],
    selectable: true,
    bulkEdit: ['planned', 'author'],
    head: { searchLabel: __('Find a document'), quick: ['author'], noun: (n) => __('{0} documents', [n]) },
    modes: [{ kind: 'table' }, { kind: 'calendar', startField: 'planned' }, { kind: 'timeline', startField: 'planned', endField: 'due' }],
    window: {
      sections: [
        { key: 'what', text: (r) => r.description, columns: [{ field: 'name' }, { field: 'scale' }] },
        { key: 'planning', label: __('Planning'), fields: ['planned', 'author', 'note'] },
      ],
    },
  })
}
```

```vue
<!-- the page: the declaration bound, the rows given, nothing drawn around it -->
<DataTable v-bind="table" :rows="docs" :groups="groups" v-model:selection="chosen" />
```

The declaration lives in a `.ts` factory (`one-way.spec.ts` reads every one), never inline in a `.vue`.

**All its props** (`<DataTable … >`, generic over the row type `T`):

| Prop | Type | Default | What it does |
|---|---|---|---|
| `columns` | `(DataTableColumn \| ResolvedColumn)[]` | `[]` | the columns; the first that is not a `handle` is the title (a stretched real link with `rowRoute`) |
| `rows` | `T[] \| null` | — | the rows (not with `lines`) |
| `rowKey` | `string` | `'name'` | the field that names a row |
| `rowRoute` | `(row) => RouteLocationRaw` | — | the row is a real link (Ctrl/Cmd-click opens a tab) |
| `fields` | `ReadonlyMap<string, FieldInfo>` | — | a DocType's fields: `{ field }` takes its kind from the type |
| `titleOf`, `subtitleOf` | `(row) => string` | the first column's text, none | the title and the line under it |
| `leading` | `Leading` | — | before the title: initials, a picture, an icon |
| `tone` | `(row) => Tone \| null` | — | the row's edge or text |
| `acts` | `Act[]` | `[]` | acts on a row and on the selection |
| `runAct` | `(act, names) => unknown` | — | who runs an act (the common list); default the table: `to`, `confirm`, `patch` through `change`, `run`, then `@act` |
| `change` | `(row, patch, write?) => Promise<boolean>` | — | the one door for writes (an act's `patch`, a cell gesture, a dragged handle): shown at once, put back when it answers false; a thrown error becomes a toast with the server's words |
| `canChange` | `boolean` | `true` | the person may change these records by a gesture (cells turn off with why) |
| `lockedReason` | `(row) => string \| null` | — | why this row cannot change by a gesture |
| `doctype` | `string` | — | the rows' DocType: a to-do points at its records, the star saves on it |
| `cellData` | `CellData` | the table's own `useCellData` | the rich cells' loader (the common list passes its own) |
| `serverTotals` | `{ loading?, all?, groups? } \| null` | `null` | totals over every matching record (the common list's) |
| `look` | `'table' \| 'feed'` | `'table'` | `feed`: the phone's line on a computer too (56 px, no headers) |
| `density` | `'comfortable' \| 'compact'` | `'comfortable'` | 44 px (56 with a second line) or 36 |
| `phone` | `boolean` | below `sm`, or under 560 px of its own room | the phone's lines (cards) |
| `fold` | `boolean` | yes, unless the table scrolls sideways | fold columns by priority before scrolling sideways |
| `groups` | `TableGroup<T>[] \| null` | `null` | sections `{ value, label, count, rows, open?, more?, loading?, error? }` (`''` is «Without …») |
| `totals` | `boolean` | when a column has `aggregate` | the totals row |
| `sortRows` | `boolean` | `true` | sort in memory by `sort`; `false` when the rows come sorted (the server) |
| `banner` | `boolean` | `true` | the floating selection bar (`SelectBanner`) |
| `stickyTop` | CSS length | — | the header sticks this far from the top |
| `loading` | `boolean` | — | first load: skeleton rows of the real height |
| `rowHeight` | px | from `density` | |
| `selectable` | `boolean` | — | check boxes (Shift for a range) on a computer; «Select» on a phone |
| `emptyTitle`, `emptyDescription`, `emptyIcon` | `string` | «Nothing here yet», —, `'lucide-inbox'` | the empty state |
| `stickyHeader` | `boolean` | `true` | |
| `resizable` | `boolean` | — | resize handles on the headers |
| `storageKey` | `string` | — | keep the widths in this browser (`kit-data-table:<key>:widths`) |
| `pinnable` | `boolean` | — | each header's menu pins left or right |
| `subRows` | `SubRows<T> \| null` | `null` | rows under rows ([below](#rows-under-rows-sub-rows)) |
| `rowOpen` | `(row) => void` | — | a click or Enter opens the row's pop-up (rows that are no records) |
| `maxHeight` | CSS length | — | only when the page wants a box: the rows scroll inside it |
| `lines` | `Lines` | — | a document's lines ([below](#the-lines-of-a-document-datatable-lines)); then no `columns`/`rows` |
| `label` | `string` | the lines' `label` | the table's name for readers |
| `rowActions` | `(rows: GridRow[]) => DropdownItem[]` | — | lines: the page's acts of a line, in its ⋯ after the kit's |
| `groupBy` | `string` | — | lines: grouped by a field, «3 of 3 done» |
| `edit` | `TableEdit<T> \| null` | — | how rows change ([`defineTable`](#definetable)) |
| `filterable` | `boolean \| string[]` | `false` | a funnel on each header (or these fields), chips above |
| `filterInfo` | `ReadonlyMap<string, FieldInfo>` | from the columns | the fields as a DocType types them (operators) |
| `filterValues` | `(field) => Promise<{ value, label }[]>` | — | a link's values for a funnel |
| `filterChips` | `boolean` | `true` | `false`: the page owns the filters (the common list) |
| `bulkEdit` | `string[]` | — | «Edit…» on a selection: one of these fields to one value |
| `pageSize` | `25 \| 50 \| 100` | — | pages in memory, with `TablePager` |
| `tableKey` | `string` | — | the person's columns kept on the server (`boilerplate.api.grid.save_columns`) |
| `chooser` | `boolean` | `false` | «Columns» without a key (kept while the table lives) |
| `error` | `unknown` | — | the rows could not be read: the error with Retry (`@retry`) |
| `head` | `TableHead<T> \| boolean \| null` | — | the common list's band above the table |
| `modes` | `DataTableMode[] \| null` | — | the table and the same rows on a calendar, timeline or board |
| `window` | `TableWindow<T> \| null \| false` | the kit's own popup inside a page | what a click on the row opens; `false`: nothing |
| `preview` | `boolean` | `false` | a whole-page list's preview: the popup with «Open the page» at its foot |
| `emptyNone` | `string` | «No rows match these filters» | the page's words when filters leave nothing |

**Models** (`v-model:…`): `sort` (`{ key, direction: 'asc' | 'desc' } | null`), `selection` (keys), `selecting` (phone: choosing instead of opening), `columnSizing` (px by field), `columnPinning` (`{ left, right } | null`: null = the columns' own `pin`), `expanded` (open sub-row keys), `filters` (`Condition[]`, `field:op:value`), `page` (from 1), `search` (the head's), `mode` (`table`, `calendar`, `timeline`, `board`).

**Events.** `folded(fields)` (columns folded for room), `toggleGroup(value)`, `moreInGroup(value)`, `act(act, names)` (an act was done, after its confirmation), `retry()`.

**Slots.** `#cell-<field>` `{ row, value, text? }` — an escape hatch only, say why in a comment; on lines the value at rest. `#window-<key>` `{ row }` — a part of the row's window the kit does not draw (`#window-fields` fills the popup's fields with a declared form, decision 0051). `#more` `{ row, field, close, readonly }` — a cell's small box (`TableField.more`). `#empty` — the empty state. `#footer` — the list's own pages in the foot (the common list's). Deprecated: `#row-actions`, `#bulk-actions` (write `acts`).

**Exposed** (`ref`): `resetWidths()`, `fit(column)` (to the widest cell), `focusCell(row, field)` (lines: the row's pop-up at that field, or the cell in row mode), `apply(ops, label)` (lines: the page's own ops, one ↶ step), `writeRow(key, values, seen?)` (write as the person would: a page's own act, one ↶ step; refused on a cell that does not change now), `addRow(place?: { after?, parent? })` (decision 0048 §8: a page whose own «Add ▾» adds more than rows leaves `edit.add` out and calls this).

**Looks and modes.**
- `look="table"`: headers, columns, folding; `look="feed"`: one line per row (leading, title, second line, one trailing thing, a meta line), no headers — `pages/notes/RecentNotes.vue`.
- `density`: comfortable / compact; numbers, money, dates, durations right-aligned and `tabular-nums`.
- **How rows change** (`edit.mode`, in [`defineTable`](#definetable)): none (read, acts only), `'row'` (typed in the row), `'dialog'` (the row's popup).
- **What a click opens**, one way: `rowRoute` (its page; with `preview` the popup first), `window` (its declared window), `rowOpen` (the page's pop-up), else inside a page (with `head`, or rows that change) the kit's own popup (`table/rowPopup.ts`: the columns, hidden ones too, then `edit.fields`), `window: false` nothing. `windowProblems` refuses two at once.
- `modes`: `{ kind: 'table' }` first, then `{ kind: 'calendar', startField, endField?, fieldtype?, views? }`, `{ kind: 'timeline', startField, endField }` or `{ kind: 'board', laneField, lanes?, cardFields? }` (the common list's `CalendarMode`, `TimelineMode`, `BoardMode`; their declarations in `kit-collection.md`): the switch in the head's band (in «Display» on a phone), dateless rows in the tray, an item opens what the row's click opens, a drag writes through `edit.door`; a `locked` lane (a computed state) takes no card and says it once. «Columns» only in the table.
- `head` (`TableHead`): `search` (`false`, or the fields it reads; default title, subtitle, every column), `searchLabel`, `quick` (a column's field, or `{ field, label?, options: [{ value, label, match?, count? }] }` of the page's own; «All» first, each value counted over the other filters), `filter` (default on; never a quick filter's field), `rows: 'memory' | 'server'` (memory: the kit filters, groups and sub-rows too; server: the page reads `v-model:filters` — the quick filters as `view:is:late` — and `v-model:search`, gives `count` per value and `total`), `total`, `address` (the prefix of `q`, `f`, `mode` in the address; default the last word of `tableKey`; `false` in a dialog), `noun(n)` («220 phases»). The band is `ListControls`, with «Columns» and «Add …» in it; on first use (no rows, no filter) it steps aside.
- **The row's window** (`TableWindow`, `RowWindow.vue`): `title(row)`, `subtitle(row)`, `sections: [{ key, label?, text?(row), columns?, wide?, fields?, visible?(row) }]` (`text` a paragraph; `columns` read with the cells as a `DescriptionList`, two columns from `sm` when more than three or `wide`; `fields` among `edit.fields`, written at once through `edit.door`, refusal under the field), `related: { label, load, columns, acts, noun, empty, limit, … }` (a compact table of the row's related records, read on opening and after its act), `pager` (‹ ›, J/K; default yes), `size: 'lg' | 'xl' | '2xl' | '3xl' | '4xl'` (default `2xl`, `4xl` with related). The row's acts at its foot; an act's own window (`FormDialog`) makes it step aside and come back; Escape gives the focus back to the row; a sheet on a phone.
- **Groups** (`groups`, `@toggle-group`, `@more-in-group`): the label spans the row to the first total, a click anywhere toggles it; group rows carry the totals of `aggregate` columns when all their rows are loaded, or `serverTotals.groups`; a «Total» row at the bottom (the table's own rows, not sub-rows).
- **Room** (decision 0030 §3): one scroll with the page; the header (`data-table-header`) sticks under `stickyTop`, also while scrolling sideways; columns fold by priority (`foldToFit`: 3 then 2, rightmost first; never the title, a 1, a total, a column the person pinned, resized or showed; `fold: false` to scroll at once), their values on the title's second line (`data-row-folded`, `@folded`); what still does not fit scrolls under the kit's one bar (`TableScrollbar`); the foot (`StickyFoot`: totals, bar, pages) holds the bottom of the window, above the page's `EditBar` (`barInset`), and rests at the table's end. The acts column only when rows have acts, as wide as the acts drawn; while scrolling the ⋯ floats at the row's end (`data-row-acts-cell="float"`).
- **Columns** (`tableKey` or `chooser`): «Columns» (`ColumnsChooser`: show, hide, order, reset) in the bar, or in the head's band with `head`; the person's choice merged with the declaration's (`mergeColumnState`: a new `hidden: true` or order reaches everyone, their own choices stay). Header menu (`useColumnTools`): pin left/right, unpin, «Fit to content», reset width. Funnel per header with `filterable` (`ColumnFilter`, the common list's operators; a parent stays, gray, when a child matches).

**Row mode** (`edit.mode: 'row'`, decision 0029 §2 bis/ter, §3 bis): a plain reading list at rest; the row under the pointer or the focus shows its text cells that change as gray boxes (`EditCell`) and every other value with its own editor (a status's badge with its chevron, a person's face, a choice's or link's text, a date's calendar, a check box: `data-editor`); click, Enter, F2 or a key typed makes a cell a field; Tab/Shift+Tab to the next/previous editable cell across rows; Enter writes and goes down; Escape puts back; arrows, Home/End, PageUp/PageDown between cells (`role="grid"`); Space selects the row; Mod+Z the page's undo. A locked cell opens nothing and says why in a bubble on hover, focus, click or a key (`CellWhy`, `cursor: not-allowed`, `aria-description`); locks only where rare — one on a column's header (`TableField.locked`, or one reason for every row), one before a locked row's title (`edit.locked`), the single cell's own (`editable`); a computed column (`value`) takes `why` (no lock); `editable → { blank }` draws an empty cell, no lock, the reason on hover (0048 §4); `TableField.check: { on }` puts a box before the words (ticked writes `on`, unticked empties; 0048); `TableField.more` a light ⋯ at the cell's end, Alt+Enter opens `#more`. The ⤢ at the row's end opens the popup only for a field no column in view shows (`beyondFields`), never with `window`/`rowOpen`, never for a `bulkEdit`-only field. With `rowRoute` the title is the link and is not typed.

**Dialog mode** (`edit.mode: 'dialog'`): the row shows a part of itself; a click opens the popup with every field (the columns to read, then the fields that change).

**Saving.** `edit.door` (a `LinesDoor`: `memoryLinesDoor`, or the server's): at once, a cell or the popup's fields together, with the value the person saw — `data-mark` saving / saved / refused (with why, Retry) / offline (waits) / conflict (`FieldConflict` above the table, «Keep theirs · Keep mine»); one indicator in the bar (`TableBar`). Without a door, into the rows themselves (the page's draft, saved by its Save; `edit.errors(row, field)` shows the draft's errors). One ↶ step per change. The kit's quick acts: Duplicate (`edit.duplicate`, with `insert`), «Add a sub-row» (`edit.subRow`), Delete with Undo (`edit.remove` answers how to put back); on a selection «Edit…» (`bulkEdit`, `kit/edit/BulkEditDialog.vue`) and Delete. «Add …» (`edit.add: { label, values? }` + `edit.insert`): row mode an empty row with the cursor in its first cell; dialog mode the row made, then its popup.

**States it draws itself** — the page draws none of them: loading (`ListSkeleton`, 6 rows of the real height, while no rows), error (`ErrorState` with Retry → `@retry`, while no rows), filtered to nothing (`EmptyState` «No rows match these filters» or `emptyNone`, with «Clear filters» / «Clear the search»), empty (`#empty` or `EmptyState`; on first use the solid «Add …»), read-only (`edit.readOnly`: a gray `Alert` once above), a locked row or cell, saving / saved / refused / offline / conflict marks, a group loading or failed, a rich cell reading (skeleton) or failed («—», «Could not be read»), a related sub-table reading / failed / empty. Never a skeleton, an empty state, a filter row, a scroller, a pager, a selection bar, a row dialog or a phone list of the page's own.

**Phone.** Below `sm`, or when the table's own room is under 560 px (beside a panel, on a tablet: `layout/room.ts`), or `phone`: every row is a line — leading, title (`text-lg`), second line, one trailing thing (the first `status`, else `level`, else a `phone: 'trailing'` column, else a priority-1 number or currency), a meta line of up to three texts, ⋯ into an `ActionSheet` (the writing cells are entries there: «Mark as favourite», «Turn on “Pinned”», «Priority…»; the trailing status stays its badge with the chevron). Selection: the page's «Select» (`v-model:selecting`), then a tap chooses. Sub-rows: «3 parts ▾» opens the sub-cards. Row mode: cards, a tap opens the popup. The page's body is `px-4`; the rows bleed into it. Never switch to another component on a phone.

**Accessibility and keyboard.** The title is a real link (Enter, Ctrl/Cmd-click); `rowOpen` a stretched button (Enter). Sub-rows: → opens or goes to the first child, ← closes or goes to the parent (`subRowStep`, the `treegrid` keys). Resize handle: ←/→ by 8 px (Shift 32), Home/End, Enter or double-click to fit. Row mode as above (`role="grid"`). Window: ‹ ›, J/K, Escape. Controls named after the row («Favourite: Rossi Srl», `aria-pressed`); a folded column's value is named on the title's cell («Objects: 3 beams»); a locked reason in `aria-description`.

**Rules and guards.** Founding rules 1 (one way), 22 (rows in a page are one `DataTable` declared with `defineTable`), 30 (never `<table>`, table roles or `frappe-ui/list` in a page: `tests/unit/kit-rules.spec.ts`), 31. In development the table warns in the console: the noise rule (per row at most 1 coloured mark, 2 graphics, 1 control, 1 visible act; at most 7 columns beside the title at 1280 px: `noiseProblems`), a tone that repeats a status (`toneProblems`), [`tableProblems`](#tableproblems). Tests: `one-way.spec.ts`, `one-way-sources.spec.ts` (no row window made by hand in a `Dialog`/`BottomSheet` with `rowOpen`), `lines-sources.spec.ts` (no `:rows` of `lines`/`items`), `sub-rows-sources.spec.ts`, `table-head-sources.spec.ts`; pure parts in `table-pure.spec.ts`, `table-head.spec.ts`, `table-window.spec.ts`, `table-body.spec.ts`, `table-edit.spec.ts`, `table-board.spec.ts`, `table-open-and-check.spec.ts`.

**Where to see it live.** `/kit/datatable`: case 1 `PriceList.vue` (row mode, locks, «Autumn fair» column with `open` and `check`), case 2 `WorkOrders.vue` (dialog), case 3 `Deliveries.vue` (acts and gestures), case 4 `InPage.vue` + `register.ts` (head, modes, window, groups, one scroll); every state from the strip (`pages/kit/datatable/tableDemo.ts`). `/kit/data` (`DataDemo.vue`: resizable, pinnable, sub-rows). Real pages: `pages/examples/CustomerRecord.vue` (a record's tab), `pages/notes/RecentNotes.vue` (feed), `pages/examples/lists/Rates.vue`, `Today.vue`, `CustomerTables.vue`, `pages/dispatch/JobReports.vue`, `pages/documents/DocumentsPage.vue`, `pages/examples/complex/BomTree.vue` (sub-rows, `rowOpen`).

**Gotchas.**
- A column without `field` draws nothing (an old `{ key, format }` column).
- An act with `delete: true` only asks: the deleting is its `run`. An act with `patch` needs `change`; without it the table calls `run` if any, else nothing happens.
- `rowRoute` with `window`, or `window` with `rowOpen`, is refused (one way); a row opening its page has no popup.
- `rows` sorted by the server with `sortRows` left on are re-sorted in memory by `sort`.
- `head.rows: 'server'` with a quick option's `match`: `match` is never called.
- `edit.add` without `edit.insert`: «Add» has nowhere to put the row (warned).
- `edit` is read every time: a table drawn before the server says who may change follows it, no `:key`.
- The phone switch is by the table's own width, not the window: a table beside a panel at 1280 px may already be cards.
- Text, numbers and dates are written only in `edit.mode: 'row'` or a popup, never in a plain list's cell.

### `defineTable`

**What it is for.** Declaring a page's table once — columns, how its rows change, its acts, filters, selection, pages, head, modes, window, sub-rows — and handing it to `<DataTable v-bind>` (decision 0029, founding rule 22). **Not** the common list (`defineCollection`, `kit-collection.md`); not a document's lines (`defineLines`).

**How to use it.** `import { defineTable } from '@/kit'`. It returns the declaration unchanged; in development it logs `[DataTable] <tableKey>: … (0029)` with [`tableProblems`](#tableproblems).

```ts
const prices = defineTable<Price>({
  tableKey: 'shop.prices',
  columns: [{ field: 'item' }, { field: 'price', kind: 'currency' }, { field: 'status' }],
  edit: { mode: 'row', fields: ['price'], editable: (p) => (p.contract ? __('Set by the contract.') : true), door },
})
// <DataTable v-bind="prices" :rows="rows" />
```

The fuller form is under [`DataTable`](#datatable).

**All its options** (`TableDeclaration<T>`; each key a `DataTable` prop): `tableKey`, `columns` (required), `rowKey`, `rowRoute`, `rowOpen`, `titleOf`, `subtitleOf`, `tone`, `acts`, `edit`, `filterable`, `filterInfo`, `selectable`, `bulkEdit`, `pageSize`, `subRows`, `chooser`, `label`, `stickyTop`, `fold`, `maxHeight`, `head`, `modes`, `window` — as in the props table.

`edit` (`TableEdit<T>`):

| Key | Type | What it does |
|---|---|---|
| `mode` | `'row' \| 'dialog'` | typed in the row, or in the row's popup |
| `fields` | `(string \| TableField<T>)[]` | the fields that change: a column's name, or an object for the rest (popup only) |
| `editable` | `(row, field) => true \| string \| { blank: string }` | may this cell change now; the reason; or nothing asked here |
| `locked` | `(row) => string \| null` | a whole row that no longer changes |
| `readOnly` | `string \| null` | the table does not change at all: said once above it |
| `door` | `LinesDoor` | at once through it; without it, into the rows (the page's draft) |
| `errors` | `(row, field) => string \| null` | the draft's errors on a cell |
| `title` | `(row) => string` | the popup's title |
| `what` | `string` | what a row is («the price»), for the guard and the acts' words |
| `add` | `{ label, values?() }` | «Add …» and a new row's values |
| `insert` | `(values, place) => key \| null` (or a Promise) | make a row; answer its key |
| `remove` | `(keys) => restore` (or a Promise) | remove rows, answer how to put them back; throw to refuse |
| `subRow` | `{ label, values?(parent) }` | «Add a sub-row» in the ⋯ (same-kind sub-rows) |
| `duplicate` | `{ skip?: string[] } \| false` | «Duplicate» (with `insert`), the fields a copy leaves out |

`TableField<T>`: `field`, `label`, `type` (`CellType`: from the column's kind — currency → money, date, status → a choice), `options` (`GridOption[]`: value, label, theme), `doctype` (a Link's), `required`, `currency`, `precision`, `validate(value, row) → reason | null`, `wide` (the popup's whole width), `dialogOnly` (only in the popup), `check: { on }`, `more(row) → { label, said? } | null`, `locked` (`string | () => string | null`: the whole column, one lock on its header).

**States, phone, keyboard**: the table's ([`DataTable`](#datatable)).

**Rules and guards.** Founding rule 22; the declaration in a `.ts` factory (`one-way-sources.spec.ts` refuses a list declared inside a `.vue`); `tableProblems` in development; `tests/unit/table-pure.spec.ts`, `table-window.spec.ts`.

**Where to see it live.** `/kit/datatable` (`pages/kit/datatable/*.vue`, `register.ts`); `pages/kit/listCases.ts`; `pages/examples/lists/Rates.vue`, `Revenue.vue`; `pages/documents/DocumentPage.vue`.

**Gotchas.** `defineTable` changes nothing at run time: a problem it reports still renders, wrongly. A `fields` entry naming no column lives only in the popup — with `window`, put it in a section's `fields` or it has no place (`windowProblems`). The row mode needs at least one field that is a column and not `dialogOnly`.

### `tableProblems`

`tableProblems(decl: TableDeclaration) → string[]`: what a declaration breaks, in words, pure (the console in development, the tests). It says: an act labelled «Open», «Edit», «View», «Details» (or «Apri», «Modifica», «Vedi», «Dettagli»); more than one `primary` act on a row; «Edit…» on a field not in `edit.fields`; a row mode that changes no column; a row mode that types the title while the row opens its page; `edit.add` or `edit.subRow` without `edit.insert`; the head's problems (a quick filter that is no column and has no options; a page's own value without `match` on rows in memory; `match` with `rows: 'server'`; modes without `{ kind: 'table' }`, or a mode twice); funnels with `head.filter: false`; and [`windowProblems`](#windowproblems). Use it in a product's own test of its declarations. Tested in `tests/unit/table-pure.spec.ts`, `table-head.spec.ts`.

### `windowProblems`

`windowProblems(decl) → string[]`: what a table's `window` breaks: `window` with `rowOpen`, or on a row with `rowRoute` (one way to open a row); an empty window (no sections, no related); two sections with one `key`; a field written that is not in `edit.fields` (no door); a field that changes shown as a value in `columns`; a field that changes only in the popup the window replaces, not in a section; a related table without columns. Said by `tableProblems`; tested in `tests/unit/table-window.spec.ts`.

### `TablePager`

**What it is for.** The pages under rows: «1–50 of 1,284» on the left, rows per page (25, 50, 100: the person's choice) and ‹ 1 2 … 9 › on the right; on a phone «‹ 1 of 26 ›». Drawn by `DataTable` (`pageSize`) and the common list; also a report's footer (decision 0047: one pager). **Not** a list that appends («Load more»: [`ListCount`](#listcount)); never a pager of the page's own under a `DataTable`.

**How to use it.** A page rarely mounts it: give `DataTable` a `pageSize`. Directly (a report):

```vue
<script setup lang="ts">
import { TablePager } from '@/kit'
</script>
<TablePager v-model:page="page" :total="834" :size="50" :sizes="false" />
<TablePager v-model:page="page" :total="count" :size="size" :capped="over" :counting="reading"
            :phone="isMobile" @size="(n) => (size = n)" />
```

**Props.** `total: number` (required; nothing drawn at 0), `size: number` (required), `capped` (`false`: the count is the server's cap, «of 10,000+», › stays on), `phone` (`false`), `sizes` (`true`: the rows-per-page select), `counting` (`false`: the count is read again). **Model** `v-model:page` (from 1). **Event** `size(n)`.

**Accessibility.** A `nav` named «Pages»; each page button «Page {n}», the current `aria-current="page"`; «Previous page» / «Next page»; the phone's text `role="status"`. Hooks: `data-table-pager`, `data-pager-prev|next|page|size|text`.

**Live.** `/kit` (`pages/KitCatalog.vue`), `/kit/datatable` (state «many»), every common list.

**Gotchas.** The page sizes are fixed (`PAGE_SIZES` 25, 50, 100); `size` outside them shows no selected option.

### `ListCount`

**What it is for.** The one count under rows that do not page: «50 of 10,000+», a count being read in a lighter ink, a count that failed with «Retry», and «Load more» for a list that appends (`GroupByTable`'s groups). Drawn by the common list for its modes without pages (board, calendar: «12 in this period») and when its count failed. **Not** the pages of a table (`TablePager`).

**How to use it.**

```vue
<ListCount :text="__('{0} of {1}', [formatNumber(n), formatNumber(total)])" :more="hasMore"
           :loading-more="loading" @more="loadMore" />
```

**Props.** `text: string` (required; the caller's words, figures already in the app's language), `counting` (`false`), `failed` (`false`: «The count is not available now» + Retry), `more` (`false`: «Load more»), `loadingMore` (`false`). **Events** `more`, `retry`. **Slot** default (after the text). The text is `role="status"`; hooks `data-test="list-count"`, `data-test="list-load-more"`.

**Live.** `/kit/data` (`DataDemo.vue`, «To-dos by group»); `kit/collection/CollectionPage.vue`.

---

## Rows under rows: sub-rows

The one way a row opens into rows under it (decision 0027; NPM2, 26 Nov 2026), in every table: `<DataTable :sub-rows>`, `defineTable({ subRows })`, `defineCollection({ subRows })`, and a document's sub-lines through the lines' handle. Two kinds, one mechanism (`kit/lists/subRows.ts`):

```ts
import type { SameSubRows, RelatedSubRows } from '@/kit'
// the same kind: children drawn with the table's columns, indented, any depth
const parts: SameSubRows<Part> = {
  kind: 'same',
  of: (p) => p.children,                            // null or [] = none
  sums: { cost: 'sum', weight: 'sum', lead: 'max' }, // or ['cost'] = { cost: 'sum' }
  noun: (n) => (n === 1 ? __('1 part') : __('{0} parts', [n])),
}
// related records of another kind: a compact table under the row, read when it opens
const jobs: RelatedSubRows<Customer, WorkOrder> = {
  kind: 'related',
  count: (c) => c.open_jobs,                        // the chevron's count; unknown → none
  load: (c, { limit }) => readJobs(c.name, limit),  // → { rows, total }
  columns: [{ field: 'subject', label: __('Work order') }, { field: 'status' }],
  rowRoute: (w) => ({ name: 'WorkOrder', params: { name: w.name } }), // or rowOpen(w, parent)
  all: (c) => ({ name: 'WorkOrders', query: { customer: c.name } }),  // «Show all 12»
  noun: (n) => __('{0} work orders', [n]),
  label: __('Work orders'),
  empty: __('No work orders yet'),
  limit: 5,
}
// <DataTable :columns :rows v-model:expanded="open" :sub-rows="parts" :row-open="openPart" />
```

`SameSubRows`: `kind: 'same'`, `of(row)`, `sums?` (`string[]` or `Record<field, 'sum' | 'min' | 'max'>`, all the way down; a child without a value is left out), `noun?(n)` (the phone card's toggle; default «3 rows»). `RelatedSubRows`: `kind: 'related'`, `load(row, { limit })` (required), `count?(row)`, `columns` (required), `fields?`, `rowKey?` (default `name`), `rowRoute?(sub, parent)` or `rowOpen?(sub, parent)`, `titleOf?`, `subtitleOf?`, `acts?` (in each sub-row's ⋯), `all?(row)`, `noun(n)` (required), `label?`, `empty` (required), `limit?` (5).

Drawn: a chevron (`SubRowToggle`) before the title with the count on it; a click toggles without opening or choosing the row; → opens or goes to the first child, ← closes or goes to the parent; `v-model:expanded` holds the open keys (the common list keeps them while the page lives). Same kind: indented 1.5 rem per level (the chevron's place, so titles align), a parent showing its children's `sums`; the totals row adds only the table's own rows. Related: `SubTable.vue` (a compact `DataTable`) read when first opened and kept — skeleton, the error with Retry, `empty`, «Show all N» with `all` — staying in view while the table scrolls sideways. A click on a sub-row follows the rows' rule (its page or its pop-up). Phone: «3 parts ▾» opens the sub-cards under the card. Head filters in memory keep a parent (gray) when a child matches.

Guards: `tests/unit/sub-rows-sources.spec.ts` fails on `TreeTable`, `expandable`/`#expanded`, and a page drawing nested rows by hand (a `v-for` over a row's `children`, `subRows`, `sub_items`, `sublines`, `kids`; a row indented by its depth). Pure parts: `tests/unit/sub-rows.spec.ts`. Live: `/kit/data` (an order's lines as related, a boiler kit's BOM three levels deep with sums), `pages/examples/complex/BomTree.vue`, `pages/examples/customers.ts` (`defineCollection({ subRows })`).

Gotcha: `sums` overwrite a parent's own value only when it has children; a row met twice is drawn once (cycles are safe, but the second place is silently dropped).

### `flattenSubRows`

`flattenSubRows(rows, { of, keyOf, open: ReadonlySet<string>, order? }) → FlatSubRow[]`: the rows as a table draws them — each row, and under each open one its children, depth first, any depth; each `{ row, key, depth, parent, count, open }`; `order` sorts each set of siblings as the table does; a row met twice is drawn once. For a piece of the kit's own that draws same-kind sub-rows (the table uses it); a page never walks `children` itself.

### `subRowSums`

`subRowSums(rows, of, keyOf, sums) → Map<key, Record<field, number | null>>`: each parent's values in the summed fields — the sum, least or most of its children's, which are their own children's when they have some. A child with no value is left out; none at all is `null`; rows without children are not in the map (they keep their own value).

### `toggleOpen`

`toggleOpen(open: string[], key, show?) → string[]`: the open keys after opening or closing one row (`show` forces the side). Use it to open a row from the page (`expanded.value = toggleOpen(expanded.value, key, true)`).

---

## Widths and pins of a table's columns

`DataTable` with `resizable`, `pinnable`, `storage-key`, `v-model:column-sizing`, `v-model:column-pinning`, and a column's `pin`, `minWidth`, `maxWidth`, `resizable: false`, `pinnable: false` (after Nuxt UI's Table, MIT, without TanStack). A resize handle in the gap after each header: drag (mouse, pen, finger), or focus it and ←/→ by 8 px (Shift 32), Home/End the narrowest and widest, Enter or a double click to fit the widest cell. Pinned-left columns come first in the order pinned, then the others, then the pinned-right; a left pin sticks after every left pin before it, with a shadow edge once something passes under. The geometry is pure, in `kit/lists/columnSizing.ts` (`tests/unit/kit-data.spec.ts`); a page uses the props, these helpers serve a piece of the kit's own or a test. Live: `/kit/data`. Limits: the pins' offsets follow Tailwind's breakpoints like `hideBelow`; no virtual rows.

### `fitWidth`

`fitWidth(measured: number[], min = 64, max = 640) → number`: the width that shows the widest measured cell (header included) whole, within the bounds.

### `stepWidth`

`stepWidth(width, key, shift, min = 64, max = 640) → number | null`: one key on a focused resize handle — `ArrowLeft`/`ArrowRight` by 8 px (Shift: 32), `Home` the narrowest, `End` the widest; `null` for any other key.

### `setPin`

`setPin(pinning: TablePinning, key, side: 'left' | 'right' | null) → TablePinning`: the pins after pinning a column to a side (appended to that side's order) or unpinning it.

### `orderColumns`

`orderColumns(keys, pinning) → string[]`: the drawing order — the left pins in the order they were pinned, then the rest in their own order, then the right pins. Keys not among `keys` are ignored.

### `pinOffsets`

`pinOffsets(tracks: { key, width, pin? }[], { gap, insetStart, insetEnd }) → { left, right, lastLeft, firstRight }`: the sticky `left`/`right` of each pinned track, and the pins next to the scrolling part (they draw the shadow edge).

### `readSizing`

`readSizing(storage, tableKey, known?) → Record<field, px>`: the widths a table kept, only finite positive numbers, only `known` columns; `{}` when nothing, broken, or storage refused (a private window). Never throws.

### `writeSizing`

`writeSizing(storage, tableKey, sizes) → boolean`: keeps the widths (an empty set removes the entry); `false` when storage refused.

### `sizingStorageKey`

`sizingStorageKey(tableKey) → string`: the localStorage key, `kit-data-table:<tableKey>:widths`.

---

## One value: drawing a cell

### `Cell`

**What it is for.** One value drawn by its column's kind, on any surface: what every table cell, card field, phone meta, popup value and grid cell is. A page writes a `Column` and lets the kit draw; it mounts `Cell` itself only in a piece of its own that shows a value of a declared column (a custom card) — never a formatter of its own (`formatDate`, `formatCurrency`) for a value of a list. **Not** a label-and-value pair (`CellField`, or `DescriptionList` for a block).

**How to use it.**

```ts
import { Cell, resolveColumn } from '@/kit'
const column = resolveColumn({ field: 'amount', kind: 'currency', options: { currencyField: 'currency' } }, fields)
```

```vue
<Cell :column="column" :row="row" />
<Cell :column="column" :row="row" surface="card" density="compact" :loaded="cells.loadedOf(column, row)"
      :row-tone="tone(row)" :row-title="row.customer_name" />
```

**Props.** `column: ResolvedColumn` (required: resolve it first), `row: Row` (required), `surface` (`'table'`; `card`, `phone`, `field`, `grid`), `density` (`'comfortable'` | `'compact'`), `loaded` (what the column's loader holds: `{ state: 'loading' | 'ready' | 'failed', value?, error? }`), `write` (`(next) => Promise<boolean>`: only when the cell may write now), `locked` (`string | null`: why not; drawn the same, turned off), `rowTone` (a `muted` row draws the cell gray, without coloured marks), `rowTitle` (names the cell's control: «Favourite: Rossi Srl»), `purpose` (`'display'` | `'copy'`; default `copy` on the grid: dates the site's way).

**Surfaces.** `table` (`text-base text-ink-gray-7`, quiet kinds — dates, times, codes — `text-sm text-ink-gray-6`), `card` and `phone` (`text-sm`), `field` (`text-ink-gray-8`, up to three lines, links open), `grid` (the grid's size and ink, the copied text).

**States it draws.** Empty: «—» in the faintest ink (to readers «Empty»), never an invented zero; a counter that came back with nothing is 0, not empty. A column read from the server: a skeleton the width of its kind while reading, «—» with «Could not be read» in its tooltip when it failed (no toast per cell). A cell's `tone` colours its text and says its word in the tooltip. An empty status, level or person with `pick` that may be written (or says why not) still opens its choices from «—» (not on cards or the grid).

**Phone.** Use `surface="phone"`; the phone row's meta is [`phoneText`](#phonetext).

**Rules.** Founding rules 1 and 31; never a `#cell-` slot for what a kind draws. Kinds: `tests/unit/cells-kinds.spec.ts`, `cells-text.spec.ts`, `cells-chosen.spec.ts`.

**Live.** `/kit/cells` (`pages/kit/CellsCatalogue.vue`: every kind on every surface; `pages/kit/states/KindStates.vue`); used by `kit/record/RecordPage.vue`, `RecordPanel.vue`, `kit/display/DescriptionList.vue`, `kit/collection/GridMode.vue`; `pages/examples/complex/PurchaseOrderRecord.vue`.

**Gotchas.** A raw `Column` (not resolved) breaks the cell: kind, label and defaults are missing. `Cell` imports the kinds' drawings (`builtin.ts`): the texts work without it, a drawing does not. A rich column without `loaded` stays a skeleton forever.

### `CellField`

**What it is for.** A column's label and its cell: a card's line («Customer · Rossi Srl», one line, `surface="card"`) and a record's read-only field (the label above, up to three lines, links open, `surface="field"`). **Not** a block of such pairs (`DescriptionList`, `kit/display`); not a field that changes (`EditField`, `kit-forms.md`).

```vue
<CellField :column="resolveColumn({ field: 'customer' }, fields)" :row="order" />
<CellField :column="col" :row="order" surface="card" density="compact" />
```

**Props.** `column: ResolvedColumn`, `row: Row` (required), `surface: 'card' | 'field'` (`'field'`), `density` (`'comfortable'`). No slots, no events. Live: `/kit/cells` (`CellsCatalogue.vue`). Gotcha: as `Cell`, a resolved column.

### `registerCellKind`

**What it is for.** A product's own kind of cell, applying to every list, card, popup and grid of the app — or a product's own look for a built-in kind (replacing `status`). Use it when no kind draws the value and a `#cell-` slot would be drawn by hand. **Not** for a status's words and colours (`registerStatusThemes`, `kit/display`); not for a text tweak (`Column.text`).

```ts
import { registerCellKind } from '@/kit'
import StockCell from './StockCell.vue'   // defineProps<CellProps<'stock'>>()

declare module '@/kit/cells' {
  interface CellKindOptions { stock: { warehouse?: string } }
}

registerCellKind({
  name: 'stock',
  component: StockCell,
  text: (value, row, options, ctx) => __('{0} in stock', [formatNumber(Number(value))]),
  defaults: { align: 'end', width: '7rem', priority: 2, sortable: true },
  phone: 'meta',
  card: 'field',
  weight: 'graphic',
  compare: (a, b) => Number(a) - Number(b),
})
// columns: [{ field: 'qty', kind: 'stock', options: { warehouse: 'Main' } }]
```

`CellKind<K>`: `name`, `component` (receives `CellProps`: `value`, `row`, `column`, `text`, `surface`, `density`, `loaded?`, `write?`, `locked?`, `tone?`, `rowTitle?`; no state, cheap), `text(value, row, options, ctx)` (pure: copy, CSV, aria, phone, search; `ctx.purpose`), `describe?` (a sentence for readers, charts), `isEmpty?` (default `null`, `undefined`, `''`), `phoneText?`, `defaults: { align, width, priority, sortable }`, `phone: 'title' | 'meta' | 'trailing' | 'sheet' | 'hidden'`, `card: 'field' | 'chip' | 'hidden'`, `weight: 'text' | 'mark' | 'graphic' | 'control'`, `needs?(column)` (other fields to read), `source?(column)` (data not in the row), `write?(next, row, column, ctx) → CellWrite`, `compare?`.

Register once at start-up (the product's `main.ts` or its module's setup). Strings through `__()`; icons written out in full; themes only `gray blue green amber red violet`. Gotchas: a kind registered after a list drew keeps the old drawing in that list until it re-renders; an unknown `kind` draws as `text` and warns in development (`cellKind`), so a typo fails silently in production.

### `cellKind`

`cellKind(name) → kind`: the registered kind (text, defaults, drawing); an unknown name is the `text` kind, with a console warning in development. For a piece of the kit's own.

### `isCellKind`

`isCellKind(name) → boolean` (a type guard): is this name registered.

### `kindOfField`

`kindOfField(field: FieldInfo) → kind`: the kind a DocType field gets when the column says none — the one place that decides how a field looks. Standard fields: `name` code, `owner`/`modified_by` person, `creation`/`modified` relative, `_assign` people, `_user_tags` tags, `_liked_by` favourite, `_comments` json. Data with options Email/Phone/URL → email/phone/url; Select named `status` → status, other Selects text; Link to User → person, other Links link; Table MultiSelect of User → people, else tags; long texts → longtext; Int/Long Int/Float number, Currency, Percent, Date, Datetime, Time, Duration, Check, Rating, Color → colour, Attach Image/Signature → image, Attach → file, JSON/Code → json, Geolocation → location, Barcode → code, Phone → phone, Dynamic Link → link; anything else text.

### `resolveColumns`

`resolveColumns(columns, fields?, rows?) → ResolvedColumn[]`: the declaration and the DocType's fields → columns ready to draw (label, kind, options merged with what the field gives, width, align, priority, sortable, phone place, `fieldtype`, `choices`, `link`, `writable`). `rows` lets a column in memory find out it holds numbers (the first 20 values). Every `Cell`, `cellText` and `sortRows` takes resolved columns.

### `resolveColumn`

`resolveColumn(column, fields?, rows?) → ResolvedColumn`: the same for one column.

### `fieldsToRead`

`fieldsToRead(columns: ResolvedColumn[]) → string[]`: the fields a list must fetch for its columns — each field (not a computed column's, not a server-read one's), a `{ field }` source's field, and what a kind needs beside it (a currency field, a person's name). A page that reads rows itself for a `DataTable` asks for these.

---

## The text of a value

One text of a value, for whoever does not draw it: the screen, a copy, an export, a reader, the search. Never format a value of a list with your own call. Purposes: `display` («—» when empty; «24 Nov»), `copy` and `export` (dates in the site's format «24-11-2026», nothing when empty; durations «1h 30m», ratings as a number, long text with its lines — texts that read back), `aria` («Empty» when empty; «4 out of 5»), `search`. Tested in `tests/unit/cells-text.spec.ts`, `cells-kinds.spec.ts`.

### `textContext`

`textContext(ctx?: Partial<TextContext>) → TextContext`: a complete context — `purpose` (default `display`), `locale` (the app's), `timeZone` (the person's), `today`, `now`, `loaded`, `field`. Pass it to [`valueText`](#valuetext).

### `cellValue`

`cellValue(column, row, loaded?) → unknown`: a cell's value — the computed one (`value`), what the loader read for a server source (`loaded`: nothing until it lands), a `{ field }` source's field, else the row's field.

### `cellText`

`cellText(column, row, ctx?) → string`: the text of a cell (`ctx.purpose`, `ctx.loaded`). `Column.text` wins over the kind's. The CSV of a list in memory, a copy, a toast naming a value, an aria label all use it.

```ts
cellText(column, row)                              // «24 Nov» / «—»
cellText(column, row, { purpose: 'export' })       // «24-11-2026» / ''
```

### `valueText`

`valueText(column, value, row, ctx: TextContext) → string`: what `cellText` says of a value given apart from its row (a total, a sum, a fill's preview), without reading the row or a loader. `ctx` complete (`textContext({ purpose, field })`).

### `cellDescribe`

`cellDescribe(column, row, ctx?) → string`: a sentence for a reader — the kind's description (a sparkline: «Rising from 3 to 7 over 8 weeks»; a due date), else the `aria` text.

### `phoneText`

`phoneText(column, row, ctx?) → string`: the words of a cell in a phone row's meta line; nothing when empty; a ticked check says its column's name («Pinned»), an unticked one nothing.

### `isEmptyCell`

`isEmptyCell(column, row, loaded?) → boolean`: is there nothing to show (then «—»). A server-read column is empty until its value lands; a counter that came back with nothing is 0, not empty.

### `compareRows`

`compareRows(column, a, b) → number`: two rows by a column, on the client: empty last, the kind's `compare` (numbers as numbers, dates as dates), else the search texts with numeric collation.

### `sortRows`

`sortRows(rows, column, direction = 'asc') → rows`: a new array ordered by a column, the empty ones at the bottom whichever way. For a page that sorts rows in memory outside a `DataTable` (a `DataTable` sorts by `v-model:sort` itself).

### `personNameKey`

`personNameKey(field) → '__<field>_name'`: where a person's full name sits beside their id in a row (the common list fetches `<field>.full_name as __<field>_name`). Rows a page builds for a `person` column carry it, or the cell shows the id.

### `linkTitleKey`

`linkTitleKey(field) → '<field>__title'`: where a linked record's title sits beside its name (Frappe's title links). Without it a `link` cell shows the name.

### `themeOfValue`

`themeOfValue(value, themes?) → Theme`: the theme of a status or level word — the column's map, else the app's status words (`statusTheme`). A piece of the kit's own colours a word with it; a page never computes a `Badge` theme (founding rule 30: `StatusBadge`).

### `starsOf`

`starsOf(value, stars = 5, count = false) → number | null`: the stars a Rating holds, to the half — Frappe keeps a fraction (0.6 = 3 of 5), an older 0–5 value as it is; `count`: the value is the number itself.

### `ratingValue`

`ratingValue(stars, of = 5) → number`: the value a Rating holds for a number of stars (3 of 5 → 0.6). Write a rating with it, never `stars / 5` by hand.

### `isFavourite`

`isFavourite(value, row, field?) → boolean`: is the record liked by the person reading (Frappe's `_liked_by`), or ticked in a shared Check (`field`).

### `likedWith`

`likedWith(value, add, user?) → string`: `_liked_by` (JSON) with the person added or taken out, as Frappe's `toggle_like` writes it — the patch the star shows at once.

### `counterText`

`counterText(n, options) → string`: a counter's words — `zero` when 0 and given (`''` says nothing), else `one`/`other` with `{0}` filled with the number in the app's language («3 open jobs»). The sentences are already translated: no second `__()`.

### `countOf`

`countOf(value) → number | null`: how many — a number, or a list (a JSON list, Frappe's `_comments`) by its length.

---

## Rich cells' data: one call per column

A value not in the row comes from the column's `options.source` (docs/CELLE.md §5):

| Source | What | Server code |
|---|---|---|
| `{ field: 'orders_12w' }` | already in a field of the row (a series kept in JSON) | none |
| `{ count: { doctype: 'Work Order', link: 'customer', filters: ['status:not:Done'] } }` | how many records point at the row (filters as in the address) | none: `frappe.client.get_list` with `group_by`, the person's permissions |
| `{ todo: true }` | the next open ToDo (`reference_type`/`reference_name`) and how many | none: each person sees theirs; a role on ToDo sees everyone's |
| `{ method: 'boilerplate.api.x.series', args: { weeks: 8 }, namesAs?: 'documents' }` | a product's method: GET with the names (JSON) in `names`, or in the argument `namesAs` names when the method calls them otherwise; answers `{ name: value }` | `@frappe.whitelist(methods=["GET"])`, `@require_capability(...)`, `@not_a_tool("…")` (or a tool), `readable(doctype, names_in(names))`, one grouped query (`boilerplate/cells.py`; example `api.dispatch.jobs_done_by_week`) |

The names on screen are gathered for 50 ms, at most 200 per call (`MAX_NAMES`; the server refuses more), one call in flight per column, cached while the list lives; two columns with the same source share it; realtime (`list_update` on the source's DocType, 500 ms) and Refresh read again keeping the old value on screen. Count comments with `source: { method: 'boilerplate.cells.comment_counts', args: { doctype } }` (Frappe v16 refuses `_comments` in `get_list`). A series that costs much is computed beforehand and kept in a JSON field (`source: { field }`). The common list and `DataTable` load these themselves; a page never fetches per row. Tested in `tests/unit/cells-data.spec.ts` and `tests/unit/cell-method-source.spec.ts` (`namesAs`).

A plain text column takes a method too — words the server composes per row, never composed again in the page:

```ts
// the Documents register's «Control» column (pages/documents/collection.ts): «Rev. A in force · v2 in progress»
{ field: '__control', label: __('Control', null, 'Of a document'), kind: 'text', priority: 2,
  options: { source: { method: 'boilerplate.api.document_control.control_lines', namesAs: 'documents' } } }
```

The `field` of such a column is a name of the page's own (`__control`): nothing is read from the row for it, so it is not asked of `get_list`.

### `useCellData`

**What it is for.** The rich-cell loader of a list: the columns with a server source asked once per column for the rows on screen, kept while the list lives, re-read on realtime. The common list owns one; a `DataTable` without `cellData` makes its own. A page needs it only to share one loader between pieces of its own (a table and cards of the same rows), or to draw `Cell`s outside a table.

```ts
import { useCellData } from '@/kit'
const cells = useCellData(() => resolved.value, () => rows.value, { doctype: 'Customer' })
cells.loadedOf(column, row)   // undefined (no source) | { state: 'loading' } | { state: 'ready', value: 3 } | { state: 'failed', error }
cells.invalidate(['CUST-0001']) // asked again, the old value shown meanwhile; no names: everything
// <DataTable :cell-data="cells" … /> · <Cell :loaded="cells.loadedOf(col, row)" … />
```

**Arguments.** `columns: () => ResolvedColumn[]`, `rows: () => Row[]` (each with `name`), options `{ doctype?` (the rows' DocType: a to-do points at its records), `fetch?` (default `fetchSource`), `realtime?` (default on: listens to the sources' DocTypes) `}`. **Returns** `{ loadedOf(column, row), invalidate(names?), store }`.

**Gotchas.** Call it in a component's setup (it injects the socket and stops on unmount). Rows without `name` are never asked. A `todo` source without `doctype` answers nothing.

### `createCellStore`

`createCellStore({ fetch, doctype?, delay? = 50, max? = 200, describeError? })` → `{ want(source, names), get(source, name) → Loaded, held(source, name), put(source, name, value), invalidate(names?, source?), invalidateDoctype(doctype), watchedDoctypes(), dispose(), version }`: the cache and batching behind `useCellData`, pure (no Vue component, no network; it takes its `fetch`). `put` is a gesture's own value (an answer asked before it does not replace it). For a test, or a loader of the kit's own.

### `wantAll`

`wantAll(store, columns, rows)`: asks the store for every server-read column's names among these rows (one call per column). `MAX_NAMES` (200) is the cap per call.

### `fetchSource`

`fetchSource(source, names, doctype?) → Promise<Record<name, value>>`: the kit's fetcher, one call for a batch of names of one source — `count` (`frappe.client.get_list` grouped by the link, zeros filled), `todo` (two calls: counts and the open ToDos, the next per row), `method` (GET with the names as JSON in `names`, or in `namesAs`, and its `args`). A product's own `fetch` for `useCellData` wraps it.

### `countFilters`

`countFilters(conditions: string[]) → [field, op, value][]`: a count's conditions written as in the address (`status:not:Done`) as Frappe filters (the other DocType's fields are not known: values go as written).

### `sourceOf`

`sourceOf(column) → CellSource | null`: the source a column declares in its options, else the one its kind brings (`activity` → `{ todo: true }`).

### `remoteSourceOf`

`remoteSourceOf(column) → RemoteSource | null`: the source a column must load (a count, a to-do, a method), or `null` when the value is in the row (`{ field }`, or none).

---

## Changing a value where it stands

Only these cells write in a list, by one gesture, and only with `edit: true` (or `edit: (row) => reason | null`): `toggle`, `favourite` (the person's like, saved with `frappe.desk.like.toggle_like`; needs only read), `rating`, `level` with `pick` (or `look: 'stars'`), `status` with `pick`, `person` with `pick`. They go through the list's one door (`list.change` on the common list, `DataTable :change`): shown at once, put back when it says no (a thrown error becomes a toast with the server's words). When the person may not (`canChange`, the field's `writable` from the server, `lockedReason(row)`, `edit(row)`) the cell is drawn the same, turned off, the reason in its tooltip. On a phone they are entries of the row's ⋯ (`writeEntries`), except the trailing status (its badge, a tap opens the badges in a sheet). Text, numbers and dates are never written in a list cell: in the record, in the row's popup, or in a `DataTable` with `edit.mode: 'row'`.

The editors below are the cell registry's (decision 0029 §2 ter): the same in a list's `pick`, a `DataTable` changed in its rows (`EditCell`), a document's lines and the phone's cards. Only `typed` values (words, numbers, money, times) get the gray box. A page never mounts them: it declares the column (`kind: 'status', options: { pick: true }, edit: true`) or the field (`edit.fields`), and the kit draws them. Tested in `tests/unit/cell-editors.spec.ts`, `cells-writes.spec.ts`; live at `/kit/datatable` (case 1, rows under the pointer) and `/kit/cells`.

### `StatusPick`

**What it is for.** A status changed where it stands: frappe-ui's `Badge` in its colour with a small chevron inside; a click (Enter, Space, ↓) opens a `Dropdown` of every status as its own badge, the current one ticked, «—» last when it may be emptied; on a phone the same badges in a bottom sheet. Read-only it is the badge alone, the reason in a tooltip. **Not** a `Select` of statuses in a row; not a status that is computed (read-only badge).

```vue
<StatusPick :value="row.status" :choices="pickChoices(options, themeOfValue)"
            :name="__('Status: {0}', [title])" @pick="(v) => write(v)" />
```

**Props.** `value: unknown` (required), `choices: PickChoice[]` (required: `{ value, label, theme, icon? }`), `name: string` (required: the control's name after its row), `editable` (`true`; `false`: the badge alone), `locked` (`null`: the reason, a tooltip reachable by Tab), `emptyable` (`false`), `size: 'sm' | 'md'` (`'md'`), `sheet` (`false`: a phone's bottom sheet), `tabbable` (`true`; `false` inside a grid cell that holds the focus). **Model** `v-model:open`. **Event** `pick(value: string | null)` (only when it changed). Accessibility: `aria-label` the name, `aria-description` the current label, `aria-haspopup="dialog"`, `data-cell-control="status"`, `data-pick-choice`, `data-pick-current`. Gotcha: a value no choice holds is drawn as its own word, gray.

### `PersonPick`

**What it is for.** A person changed where they stand: their `Avatar` (picture or initial) and name, a subtle chevron on the row under the pointer; a click opens frappe-ui's `Combobox` in button mode — a search on top, each person with avatar and name, the current one ticked, «Remove» last where it may be emptied. People from a list (`people`) or the server (`search`, `search_link` on User, 250 ms debounce). Read-only: the avatar and name alone.

```vue
<PersonPick :value="row.owner" :text="row.__owner_name" :image="row.__owner_image" :people="team"
            :name="__('Assigned to: {0}', [title])" emptyable @pick="(v, person) => write(v)" />
```

**Props.** `value: string | null` (required: the User's id), `text` (`''`: the name shown), `image` (`null`), `people: PersonChoice[]` (`[]`: `{ value, label, image?, description? }`), `search` (`(text) => Promise<PersonChoice[]>`), `name` (required), `editable` (`true`), `locked` (`null`), `emptyable` (`false`), `size: 'xs' | 'sm'` (`'sm'`; `xs` compact or on a card), `tabbable` (`true`), `seed` (`''`: the letters typed on the cell start the search). **Model** `v-model:open`. **Event** `pick(value | null, person | null)`. States: «Searching…», «Nobody found», «The people could not be read: …». Accessibility: `aria-haspopup="listbox"`, `data-cell-control="person"`. Gotcha: the current person stays first in the list when a search does not hold them; a person column's picture is read as `<field>.user_image as __<field>_image` ([`personImageKey`](#personimagekey)).

### `PeoplePick`

**What it is for.** Several people chosen in a field — an approval step's signers, a team: the chosen ones in the order chosen, each a pill with their `Avatar` (picture or initial), their name and an × that takes them off; under them one button, «Choose a person» (none chosen yet) or «Add a person», that opens frappe-ui's `Combobox` in button mode — «Search people…» on top, each person with their face, only the people **not** chosen yet. It is `PersonPick`'s plural, for a form or a window, not a cell editor. **Not** one person where they stand (`PersonPick`); never a raw `MultiSelect` of user ids (no faces, the chosen ones not in view: `RouteDialog` used one before 4 Dec 2026); not free words (`TagsInput`, `kit-forms.md`).

```ts
import { PeoplePick, type PersonChoice } from '@/kit'   // also from '@/kit/cells'
const team = computed<PersonChoice[]>(() => users.value.map((u) => ({ value: u.name, label: u.full_name, image: u.user_image, description: u.name })))
```

```vue
<PeoplePick v-model="step.people" :people="team" :label="__('The people who sign')"
            :error="errors.people" class="sm:col-span-2" />
<PeoplePick v-model="chosen" :people="team" :label="__('Team')" disabled />   <!-- read-only: the pills alone -->
```

**Props.** `people: readonly PersonChoice[]` (required: everyone who may be chosen, `{ value, label, image?, description? }`; `description` is the line under the name in the search), `label` (`''`: the small label above, `text-xs`, and the group's accessible name), `error` (`null`: said in red under the field, `text-ink-red-6`), `disabled` (`false`: no × and no button, only the pills). **Model** `v-model` (`string[]`, default `[]`): the chosen ids in their order; a person added goes last, a person taken off leaves the others where they were. **Events** only `update:modelValue`. No slots, nothing exposed.

**What it draws and its states.** Nothing chosen: only the button «Choose a person». Some chosen: the pills (`bg-surface-gray-2`, rounded), then «Add a person». Everyone chosen: the button is gone (nothing left to add). A search with no match: «Nobody found». An id in the model that `people` no longer holds keeps its pill, named by its id ([`peoplePicked`](#peoplepicked)), so it can still be seen and taken off. No loading state: the page reads the people before (`RouteDialog`: `documentsApi.people()` when the window opens); no search on the server — the search filters what `people` holds.

**Phone.** The pills wrap (`flex-wrap`), each name cut with … inside its pill (`truncate`); the × is a 20 px round button (`size-5`); the `Combobox` opens as frappe-ui draws it, nothing of its own.

**Keyboard and accessibility.** The whole field is `role="group"` named by its label (`aria-labelledby`); each × is a real `button` with «Remove {name}» as its name and the focus ring (`focus-visible:focus-ring`); the faces are `aria-hidden` (the name is written beside them); the add button has `aria-haspopup="listbox"`; in the list (frappe-ui's) ↑/↓ and Enter choose, typing searches; after a choice the search is emptied. Hooks `data-people-chosen` (the pills' list), `data-people-add` (the button).

**Rules.** Founding rule 1 (one way to choose people: `PersonPick` for one, `PeoplePick` for several); every word through `__()` (the label is the caller's, already translated); people are shown as people (face and name), never as ids.

**Live.** `kit/files/control/RouteDialog.vue`: Settings › Documents › Kinds › «Change…», a step whose «Who signs» is «Chosen people…».

**Gotchas.** The model is ids only: keep `people` holding everyone the model may name, or a pill shows a bare id. `people` with nobody in it draws only the label (no button: there is nobody to add). Do not wrap it in a `FormControl`: it draws its own label and error. It does not check a count (at least one signer): the form's `validate` says it, through `error`.

### `ChoicePick`

**What it is for.** A choice or a link changed where it stands: its text with a light chevron on the row under the pointer; a click opens frappe-ui's `Combobox` in button mode — with a search for a link or a list longer than 8, without for a short choice; «—» last where it may be emptied. No gray box. **Not** a status (`StatusPick`), a person (`PersonPick`), a typed text.

```vue
<ChoicePick :value="row.unit" :text="row.unit" :options="units" :name="__('Unit: {0}', [title])"
            @pick="(v) => write(v)" />
<ChoicePick :value="row.item" :text="row.item__title" :search="linkSearch('Item')" :name="…" emptyable />
```

**Props.** `value: string | null` (required), `text` (`''`: a link's title, a choice's word), `options: LinkOption[]` (`[]`: `{ label, value, description? }`), `search` (`(text) => Promise<LinkOption[]>`), `name` (required), `editable` (`true`), `emptyable` (`false`), `tabbable` (`true`), `seed` (`''`), `end` (`false`: right-aligned). **Model** `v-model:open`. **Event** `pick(value | null)`. **Slot** default `{ text }` (the value's own drawing). States: «Searching…», «No match», «The list could not be read: …». Gotcha: no `locked` prop — a read-only choice is `:editable="false"` and its reason is said by the cell around it.

### `DatePick`

**What it is for.** A date changed where it stands: at rest its text, as the cell draws it; on the row under the pointer a small calendar after it; a click (Enter, F2, a key typed) opens frappe-ui's `DatePicker` — its input in the site's format (`pickerFormat()`), typed or picked. No gray box at rest.

```vue
<DatePick :value="row.planned" :text="cellText(col, row)" :name="__('Planned: {0}', [title])"
          v-model:open="open" @pick="(v) => write(v)" />
```

**Props.** `value: string | null` (required, `YYYY-MM-DD`), `text` (`''`), `name` (required), `open` (`false`: the picker shown, with `update:open`), `tabbable` (`true`), `seed` (a key typed on the cell starts the input), `end` (`false`). **Events** `pick(value | null)`, `update:open(open)`. **Slot** default (the cell's own drawing of the date). Gotcha: no `editable` or `locked`: the table decides whether to mount it; Tab and a typed text are read by `EditCell`, not by `DatePick`.

### `editorKind`

`editorKind({ type, kind?, options?, doctype? }) → 'status' | 'person' | 'choice' | 'date' | 'check' | 'typed'`: which editor a value gets — `check` a box; `date` a calendar; a column drawn as a person or a Link to User → person; a select or link whose column is a status or whose options have themes → status; any other select or link → choice; the rest `typed` (the only gray box).

### `pickChoices`

`pickChoices(options: { value, label, theme? }[], themeOf, icons?) → PickChoice[]`: a status's choices in their order, each with its colour (the option's own theme, else `themeOf(value)` — the column's map, else the app's status words) and its icon.

### `choiceOf`

`choiceOf(choices, value, fallback) → PickChoice | null`: the choice a value is; `null` when empty; `fallback(value)` for a value no choice holds (drawn as its own word).

### `peopleWithCurrent`

`peopleWithCurrent(people, current) → PersonChoice[]`: the people offered, the current one first when the list does not hold them.

### `peopleOfSearch`

`peopleOfSearch(rows) → PersonChoice[]`: Frappe's `search_link` rows for a Link to User as people — the full name, the id as the line under it.

### `peoplePicked`

`peoplePicked(all: PersonChoice[], chosen: string[]) → { chosen: PersonChoice[]; left: PersonChoice[] }` (`kit/cells/edit/choices.ts`, from `@/kit`): the part behind [`PeoplePick`](#peoplepick), pure — the chosen ones in their order, each named from `all` (an id `all` no longer holds is `{ value: id, label: id }`), and the people still to add, in `all`'s order.

### `personImageKey`

`personImageKey(field) → '__<field>_image'`: where a person's picture sits beside their id.

### `writesByGesture`

`writesByGesture(column) → boolean`: does this column write by one gesture (`toggle`, `favourite`, `rating`; `level` with `pick` or `look: 'stars'`; `status` and `person` with `pick`).

### `writeLock`

`writeLock(column, row, { door, canChange?, lockedReason?, selecting? }) → { locked: string | null } | null`: whether a cell writes — `null` when it does not (no `edit`, no door, a kind that does not write: drawn read-only); `{ locked: reason }` when it may not now («Finish choosing rows first.», «You cannot change these records.», «You cannot change “{label}”.», the row's or the column's reason); `{ locked: null }` when it may. The person's own like (`isPersonal`) ignores `canChange` and `writable`.

### `writeOf`

`writeOf(column, row, next, ctx?) → CellWrite`: the write a gesture makes — the kind's patch and its own save (the star: `toggle_like`, `personal: true`), else `{ patch: { [field]: next } }`.

### `writeEntries`

`writeEntries(columns, row, rules) → WriteEntry[]`: a phone row's ⋯ entries for its writing cells that may write now — «Mark as favourite» / «Remove from favourites», «Turn on “X”» / «Turn off “X”», «Priority…» opening `choices` (stars «3 out of 5», a person's people with «Remove», a status's words); locked ones left out.

### `choicesOf`

`choicesOf(column) → string[]`: the values a `pick` offers, in order — the Select's options, else the keys of the column's `themes`. A `level`/`status` with `pick` in memory needs `themes` (or `:fields` with choices), or it offers nothing.

### `isPersonal`

`isPersonal(column) → boolean`: the star of `_liked_by` (no `field`): the person's own, needing only read.

---

## Walking a hierarchy: the tree

### `TreeView`

**What it is for.** A tree of rows a page holds itself — categories, departments, folders, a chart of accounts, a bill of materials' assemblies: open and close, open a node, tick nodes, move them (drag, keyboard, «Move to…»), load a branch when it opens. It shows; it never fetches or saves (`nodes` in, `move` out). Built on Reka UI's `TreeRoot`/`TreeItem` (the WAI-ARIA tree), not frappe-ui's `Tree` (which toggles on any click, has no selection and eats the keys of controls in rows). **Not** a DocType's records as a tree (the common list's `tree` mode, which draws `TreeView` from `{ kind: 'tree', parentField }`); not rows that open into their parts in a table (`DataTable` `subRows`); not one node chosen in a field (`TreeSelect`, `kit-forms.md`); not people (`OrgChart`).

**How to use it.**

```ts
import { TreeView, buildTree, moveNode, type TreeViewNode, type TreeMoveTo } from '@/kit'
const nodes = computed(() => buildTree(rows.value, {
  keyOf: (r) => r.name, parentOf: (r) => r.parent_group,
  toNode: (r) => ({ label: r.title, icon: 'lucide-folder', meta: __('{0} items', [r.count]) }),
  isGroup: (r) => !!r.is_group,
}).roots)
```

```vue
<TreeView v-model:expanded="open" :nodes="nodes" :label="__('Catalogue')"
          :route-of="(n) => ({ name: 'Item', params: { name: n.key } })" />

<TreeView v-model:expanded="open" v-model:selection="chosen" :nodes="nodes" :label="__('Catalogue')"
          :load-children="(n) => readChildren(n.key)" :loading="loading" :error="error" :retry="reload"
          selectable movable reorder :root-label="__('Catalogue')"
          :actions="(n) => [{ key: 'copy', label: __('Copy the name'), icon: 'lucide-copy', run: copy }]"
          :phone="isMobile" @move="(node, to) => save(node, to.parent, to.index)" />
```

**Props.**

| Prop | Type | Default | What it does |
|---|---|---|---|
| `nodes` | `TreeViewNode[]` | — (required) | the roots |
| `label` | `string` | — (required) | the tree's accessible name |
| `routeOf` | `(node) => RouteLocationRaw \| null` | — | a node that opens a page: a real link |
| `loadChildren` | `(node) => Promise<TreeViewNode[]>` | — | a lazy group's children, read when it opens |
| `loading` | `boolean` | — | skeleton rows while there are no nodes |
| `error`, `retry` | `unknown`, `() => unknown` | — | the tree could not be read: `ErrorState` with Retry |
| `emptyText` | `string` | «Nothing to show» | |
| `selectable` | `boolean` | — | check boxes (`v-model:selection`) |
| `checks` | `'cascade' \| 'own'` | `'cascade'` | cascade: a node ticks what is under it, parents tri-state; own: each box its node's alone |
| `movable` | `boolean` | — | drag, keyboard move, «Move to…» (emits `move`) |
| `reorder` | `boolean` | — | the order among siblings counts (drop before/after) |
| `rootLabel` | `string \| false` | — | the top level's name as a place; `false`: a node cannot become a root |
| `actions` | `(node) => TreeAction[]` | — | the row menu's acts (`{ key, label, icon?, theme?, disabled?, run(node) }`); «Move to…» added when `movable` |
| `current` | `string \| null` | — | the open node (a folder shown beside): highlighted, `aria-current` |
| `pick` | `boolean` | — | a picker: a click or Enter chooses (`v-model:picked`) |
| `phone` | `boolean` | — | the drill-down list |
| `dropTarget` | `{ key, refused? } \| null` | — | another drag (files) over a row: drawn as taking it, or refusing with why |

`TreeViewNode`: `key`, `label` (required); `group` (can hold children; default: has a `children` array; a group with `children: undefined` is not loaded yet), `children`, `icon` (written out), `meta` (a short text at the row's end), `muted` (gray: shown only to place rows that match), `locked` (why it cannot move: a lock drawn on the row, «Locked: …» for a screen reader, «Move to…» disabled in the menu and left out of the phone's sheet), `lockQuiet` (the lock is its nature, not news — a root, a view, a record's folder: no lock drawn on the row and no «Locked: …», the row's line keeps its `meta`; a drag or «Move to…» tried still says `locked`), `dropLocked` (why nothing goes into it), `disabled` (why it cannot be chosen), `checkable` (default true), `data` (the page's own object).

**Models** `v-model:expanded` (open keys), `v-model:selection` (ticked keys), `v-model:picked` (the chosen key, with `pick`). **Events** `open(node, event?)` (Enter or a click on a row without a route — and before a route is followed; an `open` listener makes route-less rows buttons), `move(node, { parent: string | null, index: number | null })` (`index` null without `reorder`). **Exposed** `expand(key)`, `collapse(key)`, `reload(key)` (read a lazy group again), `focusRow(key, scroll?)`, `reveal(key, self?)` (open every ancestor), `moving()` (the key being moved: a list holds realtime meanwhile). No slots.

**States it draws.** Loading (skeleton rows), error with Retry, empty (`EmptyState`), a lazy group loading (a spinner instead of the chevron, `aria-busy`), a lazy group failed («Retry» in the row), a node that cannot move (the ghost and a notice say why), a place that refuses a drop.

**Moving.** With the pointer (`kit/dnd`: 4 px with a mouse, a held touch): into a row, or with `reorder` before/after it (its top and bottom quarters, `dropZone`); hovering a closed group 0.7 s opens it. Keyboard: Shift+Space (Space without boxes) lifts, ↑/↓ choose the place (Home/End), with `reorder` → into the row above and ← out of the parent, Enter drops, Escape cancels, each step announced. «Move to…» from the menu (Shift+F10, the menu key, right-click or «…»): a [`TreeMoveDialog`](#treemovedialog). Never inside itself or a descendant.

**Phone.** One level at a time with a back crumb, tall rows, «…» opening an `ActionSheet` (Open, Show what it holds, Move to…, the acts); «Move to…» instead of dragging.

**Accessibility and keyboard.** One Tab stop; ↑/↓, Home/End, → open or go in, ← close or go up, typeahead; `aria-level`, `aria-expanded`, `aria-checked="mixed"` for a mixed parent; Enter opens (Ctrl/Cmd+Enter a new tab); Space ticks. Hooks: `data-tree`, `data-tree-key`, `data-tree-open`, `data-tree-drop`, `data-tree-phone`, `data-tree-back`.

**Rules.** Rule 3 of the modes (a node that cannot move says why); founding rule 31. Pure parts in `tests/unit/tree.spec.ts`.

**Live.** `/kit/tree` (`pages/kit/TreeDemo.vue`: a catalogue of 336 rows with a locked row, a folder that takes nothing, a lazy branch that can fail, and the `tree` mode on File); `kit/modes/tree/TreeMode.vue`; `kit/files/FolderTree.vue`, `FolderBrowser.vue`, `AddFilesWindow.vue`.

**Gotchas.** `move` changes nothing by itself: apply it (`moveNode` in memory, or save and re-read). `lockQuiet` without `locked` does nothing: it only hides a lock that `locked` sets; a tree where most rows are fixed (the Documents tree's roots, views, system and record folders: `rootNodes` in `kit/files/folderNodes.ts`) sets both, so the lock is not drawn on every row. Without `routeOf` and without an `open` listener a click only opens and closes. `checks: 'cascade'` ticks only loaded descendants. A group must have `children: undefined` (not `[]`) to be lazy.

### `TreeMoveDialog`

**What it is for.** «Move to…»: the new parent picked in a tree of the places that take items (groups only). The items being moved are shown but cannot be picked and their insides are left out, so nothing goes inside itself; where they are now says «Here now». `TreeView` with `movable` opens its own; mount it beside a tree of one's own or a table of parts (a BOM's line).

```vue
<TreeMoveDialog v-model:open="moveOpen" :nodes="nodes" :moving="[node]" :current-parent="parentKey"
                :root-label="bom.title ?? false" :refusal="refusalFor" :phone="phone"
                @pick="(parent) => move(node, { parent })" />
```

**Props.** `nodes` (required), `loadChildren?`, `moving: TreeViewNode[]` (required; `[]` when nothing moves and a place is only chosen), `currentParent: string | null` (required: where it is now, shown open with «Here now», and not a choice), `rootLabel: string | false` (required: the top level's name, or `false` when it takes nothing), `phone?`, `reveal?: string[]` (places to show open in a lazy tree), `refusal?(parent) → reason | null` (checked again on the button), `title?` (default «Move “{0}” to…» / «Move {0} items to…»), `hint?` (the line under the title; default «Choose where it goes.»), `confirmLabel?` (the solid button; default «Move here»). **Model** `v-model:open`. **Event** `pick(parent: string | null)` (null: the top level). It is a frappe-ui `Dialog` (`size="md"`) with a `TreeView` in `pick` mode and «Move here» (disabled until a new, allowed place is picked). A place is disabled, with its reason beside it, when it is being moved («Being moved»), has `dropLocked`, or `refusal` names a reason; only groups are places.

`loading` (`false`): the tree is still being read — the window opens at once on the tree's skeleton and opens the way to `currentParent` once the nodes arrive.

**The same window picks a place for anything else** that goes somewhere in a tree: `title`, `hint` and `confirmLabel` say what is chosen, `moving: []`. The Documents tree's folder is [`FolderPickDialog`](kit-domain.md#folderpickdialog) (built on it: «Link «…» in another folder», «Link here»); never a second picker window of one's own.

```vue
<TreeMoveDialog v-model:open="choosing" :nodes="nodes" :moving="[]" :current-parent="current" :root-label="false"
                :title="__('Where does the copy go?')" :hint="__('Choose the folder.')" :confirm-label="__('Put it here')"
                :refusal="refusalFor" @pick="(place) => put(place)" />
```

Hooks `data-move-picker` (the tree's box), `data-move-confirm` (the button). Live: `pages/examples/complex/BomTree.vue`; as a picker, `pages/documents/DocumentPage.vue` through `FolderPickDialog`.

### `buildTree`

`buildTree(rows, { keyOf, parentOf, toNode, isGroup?, compare? }) → { roots, orphans }`: the tree of an adjacency list (each row names its parent): siblings in the rows' order (or `compare`); a row whose parent is not among the rows is a root (an orphan when it names one); a cycle is broken where found. `toNode(row)` gives the look; `key`, `children`, `group` are set.

### `missingParents`

`missingParents(rows, parentField, known, asked?) → string[]`: the parents a filtered list must still read to place its rows (named, neither known nor already asked: a parent the person may not read is asked once).

### `indexTree`

`indexTree(roots, extra?) → { byKey, parentOf, childrenOf(key | null) }`: a tree's lookups (`childrenOf(null)` are the roots); `extra(node)` gives a lazy group's loaded children.

### `ancestorsOf`

`ancestorsOf(parentOf, key) → string[]`: the keys from the top down to `key`'s parent (`key` left out; cycles stop).

### `descendantsOf`

`descendantsOf(index, key) → TreeViewNode[]`: every loaded node under `key`, depth first.

### `isGroupNode`

`isGroupNode(node) → boolean`: it can hold children (`group`, else it has a `children` array).

### `isInside`

`isInside(parentOf, key, ancestor) → boolean`: `key` is strictly under `ancestor` (a node is not inside itself).

### `wouldNestInItself`

`wouldNestInItself(parentOf, moving, parent) → boolean`: dropping `moving` into `parent` would put it inside itself.

### `checkStates`

`checkStates(index, selected: Set) → Map<key, 'checked' | 'mixed' | 'unchecked'>`: cascade boxes — a node with loaded checkable descendants is checked when they all are, unchecked when none, mixed otherwise.

### `toggleChecked`

`toggleChecked(index, selected: string[], key) → string[]`: a click on a cascade box — a node not fully checked becomes checked with everything under it (parents follow); a checked one is cleared with them. The old order kept.

### `ownCheckStates`

`ownCheckStates(index, selected: Set) → Map`: `checks: 'own'` — each checkable node checked or not by its own key; never mixed.

### `toggleOwn`

`toggleOwn(index, selected, key) → string[]`: a click on an own box — that node alone in or out.

### `moveNode`

`moveNode(roots, key, { parent, index }) → TreeViewNode[]`: a copy of the tree with `key` moved under `parent` at `index` (`null`: at the end). Apply a `TreeView`'s `move` in memory with it.

### `stepInOutline`

`stepInOutline(children, parentOf, isGroup, from: { parent, index }, direction) → { parent, index } | null`: one keyboard step of a lifted node when the order counts — ↑/↓ one place, Home/End first and last, → into the sibling above (as its last child, when a group), ← out of the parent (just after it); `null` at an edge.

### `stepAmong`

`stepAmong(places: (string | null)[], from, direction) → string | null | undefined`: one keyboard step when only the parent counts — the previous or next place that can take the node, Home/End the first and last. `null` is the top level; `undefined` at an edge.

### `dropZone`

`dropZone(top, height, y, { before, inside, after }) → 'before' | 'inside' | 'after' | null`: the zone of a row under the pointer — the top quarter before, the bottom quarter after, the middle inside; a zone not allowed gives way (without inside the row splits in halves).

---

## People and their reports: the org chart

### `OrgChart`

**What it is for.** People (or units) and their reports as a chart of cards, top down: avatar, name, role, one more line; elbow lines between levels; a pill under a manager with the number of reports opens and closes the team. Fitted to the width at first (never above 100%); a wider chart scrolls or pans by dragging the background; zoom with − / % / + / Fit, Ctrl/⌘ + wheel around the pointer, or the − and + keys. **Not** a tree of things (`TreeView`); not a list of people (`DataTable` with a `person` column). After PrimeVue 4.5.5's OrganizationChart (MIT).

```ts
import { OrgChart, type OrgNode } from '@/kit'
```

```vue
<OrgChart :nodes="people" :label="__('People')" />
<OrgChart v-model:collapsed="closed" v-model:zoom="zoom" :nodes="people" :label="__('People')"
          :route-of="(p) => ({ name: 'Employee', params: { name: p.key } })" :current="me"
          :loading="loading" height="40rem" :phone="isMobile" />
```

**Props.** `nodes: OrgNode[]` (required: `{ key, name, role?, image?, meta?, children?, data? }`), `label` (required), `routeOf?` (a card is a real link), `current` (`null`: highlighted), `loading?` (skeleton rows), `emptyText?` («Nobody here yet»), `phone?`, `height` (`'32rem'`: the chart box), `fit` (`true`: start zoomed to the width, down to 75%; below that, centred on the top). **Models** `v-model:collapsed` (keys whose team is closed), `v-model:zoom` (1 = 100%, 0.25–2). **Event** `open(node)` (Enter without a route). **Exposed** `expandAll()`, `collapseAll()`, `fitWidth()`, `zoomIn()`, `zoomOut()`, `focusCard(key)`.

**States.** Loading (4 skeleton rows of 56 px), empty (`EmptyState`, compact). **Phone.** An indented list with each team's button (`orgRows`). **Keyboard.** An ARIA tree, one Tab stop: ↓ the first report (opens a closed team), ↑ the manager, ←/→ the next card on the same level (across teams), Home/End the level's ends, Enter opens the person, Space opens or closes the team. **Live.** `/kit/data` (Rossi Impianti Srl, 17 people). Tests: `tests/unit/kit-data.spec.ts`. **Gotchas.** No virtual rows (thousands of open cards weigh); a key met twice is drawn once.

### `layoutOrgChart`

`layoutOrgChart(roots, { nodeWidth, nodeHeight, gapX, gapY, collapsed? }) → { nodes, byKey, segments, width, height, levels }`: the chart's geometry for the nodes shown — each card's `x`, `y`, `depth`, `parent`, `reports`, `total`, `collapsed`, `children`; the elbow segments; the keys per level.

### `orgStep`

`orgStep(layout, from, direction: 'up' | 'down' | 'left' | 'right' | 'first' | 'last' | 'root') → key | null`: the card an arrow key goes to.

### `orgRows`

`orgRows(roots, collapsed) → { key, node, level, parent, reports, collapsed }[]`: the phone's list, collapsed teams left out.

### `managersOf`

`managersOf(roots, fromDepth = 0) → string[]`: every key with reports (to collapse all), or those at or below a depth (to show only the top).

### `clampChartZoom`

`clampChartZoom(zoom, min = 0.25, max = 2) → number`: the zoom within bounds, to the hundredth.

### `stepChartZoom`

`stepChartZoom(zoom, direction: 1 | -1, min?, max?) → number`: one press of + or − (×1.25).

### `fitChartZoom`

`fitChartZoom(contentWidth, boxWidth, min?, max?) → number`: the zoom that shows the whole width, never above 1.

### `zoomAround`

`zoomAround(scroll: { left, top }, point: { x, y }, from, to) → { left, top }`: the scroll that keeps the point under the pointer still while the zoom changes.

---

## Choosing some of many, writing conditions

### `PickList`

**What it is for.** Two lists, Available and Selected, to choose some items **and put them in order**: a report's or an export's columns, a job's steps, the people on a team. **Not** choosing without order (`MultiSelect`, `kit-forms.md`); not a list's columns (the table's «Columns»). After PrimeVue 4.5.5's PickList and OrderList (MIT).

```ts
import { PickList, type PickItem } from '@/kit'
const fields: PickItem[] = [
  { value: 'customer', label: __('Customer'), icon: 'lucide-building-2' },
  { value: 'name', label: __('Number'), locked: __('The number is always exported.') },
]
```

```vue
<PickList v-model="chosen" :options="fields" />
<PickList v-model="chosen" :options="fields" :available-label="__('Fields')" :selected-label="__('Exported, in order')"
          list-height="24rem" :phone="isMobile" />
```

**Props.** `options: PickItem[]` (required: `{ value, label, description?, icon?, locked? }`; `locked` a reason, or `true`), `availableLabel?`, `selectedLabel?`, `searchable` (`true`), `reorder` (`true`: up/down buttons and dropping at a place in Selected), `listHeight` (`'18rem'`), `phone?` (stacked, arrows down and up), `disabled?`. **Model** `v-model`: the chosen values, in their order (what is not chosen is listed in the options' order, so an item sent back returns to its place). No events, no slots.

**Gestures.** Each list has its search (accents folded: «perche» finds «perché»), its count («3 of 12» while searching) and a listbox (`aria-multiselectable`): ↑/↓ walk, click or Space marks, Shift+click and Shift+↑/↓ a range, Ctrl/⌘+A all, Enter sends the marked across, Alt+↑/↓ move them in Selected; the buttons between move the marked or all shown, both ways; a double click moves one; drag between the lists and to a place in Selected (`kit/dnd`, a held touch); top, up, down, bottom above Selected. A `locked` item stays and says why. Every move is announced (`useAnnouncer`). **Live.** `/kit/data` (an export's columns). Tests: `tests/unit/kit-data.spec.ts`. **Gotchas.** A value in the model with no option is dropped from Selected silently.

### `availableItems`

`availableItems(options, selected) → PickItem[]`: the items not chosen, in the options' order.

### `selectedItems`

`selectedItems(options, selected) → PickItem[]`: the chosen items in the chosen order (values with no option left out, duplicates once).

### `filterPickItems`

`filterPickItems(items, query) → PickItem[]` (`filterItems` in `kit/data/pickList.ts`): the items whose label, description or value hold every word of the query, accents and case folded.

### `addValues`

`addValues(selected, values, at = null) → string[]`: choose `values` (those not chosen yet) at `at` among the chosen (clamped), or at the end.

### `removeValues`

`removeValues(selected, values) → string[]`: send `values` back to the available list.

### `moveValuesTo`

`moveValuesTo(selected, values, index) → string[]`: move chosen `values` so they land before the item now at `index` (counted with them in place, as the pointer sees the list), their order kept.

### `reorderValues`

`reorderValues(selected, marked, direction: 'up' | 'down' | 'top' | 'bottom') → string[]`: move the marked values one place, or all to the top or bottom in their order.

### `canReorder`

`canReorder(selected, marked, direction) → boolean`: whether `reorderValues` would change anything (the buttons' disabled state).

### `markRange`

`markRange(order, anchor, target) → string[]`: the values from `anchor` to `target`, both included (Shift+click, Shift+↑/↓).

### `toggleMark`

`toggleMark(marked, value) → string[]`: one value in or out of the marks, their order kept.

### `FilterBuilder`

**What it is for.** Writing a rule of nested and/or conditions: a saved filter, an assignment rule's or an SLA's scope. It is Frappe's own `ConditionBuilder` (`@framework/ui`, MIT) — groups and/or, the operators and value controls of `Filter`, reordering, the live region — with the kit's words, in sentence case through `__()`. Loaded lazily from `@/kit` (`defineAsyncComponent`). **Not** a list's filters (the common list's band, `DataTable` `head`/`filterable`).

```ts
import { FilterBuilder } from '@/kit'
import { toConditionExpression, type ConditionGroup, type ConditionField } from '@framework/ui/ConditionBuilder'
```

```vue
<FilterBuilder v-model="rule" :fields="fields" />          <!-- fields you declare -->
<FilterBuilder v-model="rule" doctype="ToDo" reorderable /> <!-- fields from Meta -->
<!-- toConditionExpression(rule, { fields }) → the Python expression -->
```

**Props.** `labels?` (overrides any of the kit's words: `where`, `and`, `or`, `matchAll`, `matchAny`, `addCondition`, `addGroup`, `turnIntoGroup`, `ungroup`, `remove`, `removeGroup`, `empty`, `field`, `operator`, `value`, `fieldsError`, `retryFields`, `removed`, `moved`, `movedToGroup`…); every other prop passes to `ConditionBuilder`: `doctype` (Meta drives the fields; ignored with `fields`), `fields: ConditionField[]`, `operatorsForField(fieldtype, fieldname)`, `columns`, `maxDepth` (4; root is 0), `newCondition()`, `readonly` (`false`; rows keep their tab stops), `bordered`, `reorderable` (`false`: also no drag between groups), `expression` (write-only, with `update:expression`), `fieldPrefix` (`doc` for an SLA), `label`, `description`, `error`, `required`. **Model** `v-model: ConditionGroup | null` (`null` is an empty tree). **Events** `update:expression`. **Slots** (all pass through): `#condition` (the whole leaf row), `#condition-value` (only the value control), `#group` (a nested group), `#empty`, `#condition-where`, `#condition-conjunction`, `#condition-actions`, `#add-condition`. **Live.** `/kit/data` (`DataDemo.vue`). **Gotchas.** The operators' words come from Frappe's translations, with its capitals; it is controlled: a host that drops `update:modelValue` renders a tree that does not change.

---

## Moving things by hand

`kit/dnd` is the shared dragging of the kit (pointer, touch, keyboard, the spoken steps): the board, the tree, the pick list, the gallery, the resource timeline, the folders and the table's `handle` use it. A product uses it only in a piece of its own that moves things (a mode registered with `registerMode`, a page part like a project's task phases); a list's own modes already drag. Every drag has its keyboard way and says each step. Live: `pages/examples/complex/ProjectTasks.vue` (tasks moved between phases by a handle and by keyboard). Tests: `tests/unit/keyboard-move.spec.ts`. Import from `@/kit` or `@/kit/dnd`.

### `usePointerDrag`

**What it is for.** Dragging with Pointer Events and no library — mouse, pen and touch (after frappe-ui's Deals recipe, MIT). A mouse lifts after 4 px; a touch after a 250 ms still hold, and drifting more than 8 px first is a scroll; a press on a button, field or checkbox is never a drag (`DEFAULT_DRAG_IGNORE`); containers auto-scroll within 48 px of their edges; a non-passive `touchmove` stops the page scrolling under the finger; Escape, `pointercancel` or leaving the window cancels and the ghost glides back. The item never leaves the data: the consumer draws a slot where it would land (`state.preview`) and a ghost (`state.x/y/width/height`).

```ts
import { usePointerDrag, useKeyboardMove, useAnnouncer, moveMessages } from '@/kit'
const drag = usePointerDrag<string, string, Spot>({
  source: (el) => (el.closest('[data-handle]') ? (el.closest('[data-task]') as HTMLElement)?.dataset.task ?? null : null),
  targets: () => [...root.value!.querySelectorAll<HTMLElement>('[data-row]')].map((el) => ({ key: el.dataset.row!, el })),
  onMove: ({ item, y, target }) => (target ? spotOver(target, y) : null),
  onDrop: ({ item }, at) => moveTo(item, at),
  lockedReason: (id) => (locked(id) ? __('Done tasks do not move.') : null),
  onRefuse: (_id, reason) => toast.warning(reason),
  disabled: () => isMobile.value,
})
// <div ref="root" @pointerdown="drag.onPointerDown"> … ghost from drag.state, slot from drag.state.preview
```

**Options.** `source(el, event) → item | null` (required), `targets() → DropTarget[]` (required: `{ key, el, locked? }`, read every frame), `onDrop(move, preview)` (required), `lockedReason?(item)`, `hitTest?` (default [`hitTestRects`](#hittestrects)), `onMove?(move) → preview | null`, `samePreview?` (default JSON), `onLift?`, `onCancel?(item, reason: 'escape' | 'pointercancel' | 'blur' | 'none' | 'api')`, `onRefuse?(item, reason, target)`, `onEnd?`, `scrollers?()`, `settleTo?()` (the slot the ghost glides onto), `ignore?` (default `DEFAULT_DRAG_IGNORE` = `button, input, select, textarea, label, [role="checkbox"], [role="menuitem"], [data-no-drag]`), `disabled?()`, `mouseThreshold` (4), `touchHoldMs` (250), `driftTolerance` (8), `edge` (48), `maxSpeed` (14), `settleMs`. **Returns** `{ state, onPointerDown, cancel(reason?) }`; `state`: `active`, `settling`, `item`, `pointerType`, `x`, `y`, `width`, `height`, `target`, `preview`, `refused`. Reduced motion skips the glide. **Gotchas.** Bind `onPointerDown` on the container or each item; without `source` returning an item nothing drags. Pair it with [`useKeyboardMove`](#usekeyboardmove) and [`useAnnouncer`](#useannouncer) — a drag with no keyboard way breaks the rule of the modes.

### `hitTestRects`

`hitTestRects(targets, x, y) → DropTarget | null`: the first zone whose rectangle holds the point (the default hit test).

### `useKeyboardMove`

**What it is for.** The same move by keyboard: focus an item → Space (or Enter) lifts → arrows move (Home/End first/last) → Enter or Space drops → Escape (or Tab) cancels and puts it back. The mode decides what a position is (`positionOf`, `step`) and what each step says (callbacks, with `useAnnouncer`). A position that refuses (`refuseAt`) can be passed through: the cursor stops there and says why, a drop there is refused while the item stays lifted.

```ts
const keys = useKeyboardMove<Task, Spot>({
  positionOf: (t) => place(t),
  step: (t, from, direction) => nextSpot(t, from, direction),   // null at an edge
  lockedReason: () => (props.locked ? __('This project cannot change now.') : null),
  onLift: (t, at) => announce(moveMessages.lifted(t.title, { where: phaseTitle(at.phase) })),
  onMove: (_t, at) => announce(moveMessages.moved({ where: phaseTitle(at.phase), position: at.index + 1, total })),
  onDrop: (t, at, from) => (same(at, from) ? null : moveTo(t.id, at)),
  onCancel: (t, from) => announce(moveMessages.cancelled(t.title, { where: phaseTitle(from.phase) })),
})
// on each item: @keydown="keys.onKeydown($event, task)"; lifted: keys.moving.value
```

**Options.** `positionOf(item)`, `step(item, from, direction) → P | null`, `onDrop(item, at, from)` (required); `lockedReason?`, `refuseAt?(item, at)`, `same?` (JSON), `onLift?`, `onMove?(item, at, refused)`, `onEdge?`, `onCancel?`, `onRefuse?(item, reason, at | null)`, `onNavigate?(item, direction)` (arrows while nothing is lifted; without it arrows are left alone), `liftKeys` (`DEFAULT_LIFT_KEYS` = Space, Enter; a mode whose item is a link lifts with Space only), `dropKeys` (`DEFAULT_DROP_KEYS`). **Returns** `{ moving, lift, step, drop, cancel, onKeydown }` (`moving`: `{ item, from, at, refused } | null`). Directions: `up`, `down`, `left`, `right`, `first`, `last`. **Gotchas.** Alt/Ctrl/Meta with a key is never ours; Tab cancels and still moves the focus; the focused element may be re-created as the item moves — re-focus it in `onMove`.

### `keyCommand`

`keyCommand(event, lifted, liftKeys?, dropKeys?) → { type: 'lift' | 'step' | 'navigate' | 'drop' | 'cancel', direction? } | null`: what a key means, pure (the state machine's input).

### `useAnnouncer`

**What it is for.** The one polite live region of the app (WCAG 4.1.3), shared by every piece that moves things: a screen reader hears each step without the focus moving («Moved to Done, position 2 of 5»). Call it in a component's setup so the region is in the page before the first message (a region added with its text is often not read). Returns `{ announce }`. Not for toasts or errors (they have their own regions).

```ts
const { announce } = useAnnouncer()
announce(moveMessages.dropped(card.title, { where: lane.label, position: 2, total: 5 }))
```

### `announce`

`announce(message)`: say a message already translated; the region is emptied and filled 50 ms later, so the same words said twice are read twice.

### `announcerRegion`

`announcerRegion() → HTMLElement | null`: the region (`[data-announcer]`, `aria-live="polite"`, `aria-atomic`), created on first use; `null` outside a browser.

### `moveMessages`

The sentences a moving gesture says, the same in every piece, each through `__()`; `Place = { where, position?, total? }` (1-based). `lifted(item, place)` (with the keys), `grabbed(item, place)` (a pointer), `moved(place)`, `dropped(item, place)`, `unchanged(item, place)`, `cancelled(item, place)`, `locked(where, reason)`, `cannotMove(item, reason)`. Use them instead of writing new sentences.

---

## The lines of a document: `DataTable :lines`

The table side of a document's lines (decision 0027, founding rule 22); the declaration and its sources (`defineLines`, `useLines`, `useLinesSource`, `useLinesAtOnce`, `memoryLinesDoor`, `LinesAdd`, `LinesTotals`, `LinesConflicts`) are in `kit-collection.md` (kit/grid/lines).

`<DataTable ref="table" :lines="lines" :label="__('Lines')" />` (no `:columns`/`:rows`; optional `:row-actions`, `group-by="area"`). The table draws: the rows as text with the registry's cells (status badges, persons, money right-aligned and tabular, dates in the site's format, progress, tags), sections in bold with their subtotal, notes, sub-lines indented under a chevron, groups («3 of 4 done»), the totals row only where the page has no `LinesTotals`, priority-2 columns folding first; **a click (or Enter) opens the row's pop-up** (`kit/lists/lines/LineDialog.vue`: every field, computed and locked ones as text with why, errors under their fields; Save writes into the draft or through the door, one ↶ step; × asks before losing typed values; a `BottomSheet` on a phone); the row's ⋯ (Duplicate, Move up/down, Add a sub-line, the page's `rowActions`, Delete with Undo; never «Open» or «Edit»); a `gesture` field picked at once in its cell; problems as a mark on the cell; on a phone the lines' cards (`LineCards`), a tap opens the pop-up from the bottom; read-only: text, the reason once above (`data-lines-readonly`); lines saved at once: the surface's indicator («Saving…», «Saved at 10:42»: `data-lines-status`). `table.focusCell(row, field)` opens the pop-up at that field; `table.apply(ops, label)` writes the page's own ops. Gone (never recreate): «Edit as a sheet», `LinePanel`, a row edited in place by hand.

**Typed in the row** (`defineLines({ mode: 'row' })`, decision 0029 §3 bis: a timesheet, a budget): the row mode above on the lines' engine (`useLinesRowMode` → `useTableEdit`, `useLineRows.writeCells`): at rest a plain list; the row under the pointer shows its words and figures as gray boxes and the other kinds their own control; Tab/Shift+Tab across what changes (past locked cells, sums, calculated figures), Enter writes and goes down, Escape puts back; a column no line changes has one lock on its header (`lineColumnLocks`); a sum or a calculated figure is text with its why (`lineCellRole`: `field`, `computed`, `blank`). Saved into the draft (the `EditBar` counts), or at once through `useLinesAtOnce`'s door (each cell's mark; `FieldConflict` above; `LineMark` on the phone's card). What is no column (priority 3, long text, a file) is in the pop-up from the ⤢. On a phone nothing changes: cards, a tap opens the pop-up.

Live: `pages/kit/lines/catalogLines.ts` (small), `/kit/lines` (`LinesDoc.vue`, `LinesAtOnce.vue`, `?mode=row`); real pages `pages/examples/WorkOrderForm.vue`, `pages/examples/complex/TimesheetEdit.vue`, the Budget tab of `ProjectPage.vue`. Guard: `tests/unit/lines-sources.spec.ts` fails on any way that is gone, any `DataGrid`, a page's `v-for` of fields over `lines` or `items`, a `DataTable :rows` of `lines` or `items`, and `EditableTable`. Sub-lines are the table's same-kind sub-rows (any depth): there is no tree table.

---

## Beside these folders

The common list uses the same `Column`, `Act`, `Tone`, `Leading`: `defineCollection({ columns, acts, tone, leading, titleOf, subtitleOf, subRows, ... })`; its Table and List modes are `DataTable` (sorting, grouping and paging on the server; `list.change` for writes; `list.runAct(act, names)`); `columns: 'auto'` is the DocType's own list (title, In List View fields, `modified`); records in memory through `memorySource(...)`; cards (Board, Grid) draw their fields with the cells and a rich cell with `ModeProps.loadedOf(column, row)`. Its declaration, its modes and a product's own mode (`registerMode`) are in `kit-collection.md`.

### The matrix: people × things (decision 0045)

Who knows what, who may do what: the list's rows down, an axis across — never a `<table>` in a page (founding rule 30), the common list's mode beside Table:

```ts
modes: [
  { kind: 'table' },
  {
    kind: 'matrix',
    axis: { method: 'boilerplate.api.dispatch.skills' },          // or { doctype, label?, hint?, filters?, sort? }
    cells: { method: 'boilerplate.api.dispatch.resource_skills' }, // or { field }: the row's own list of axis values
    cell: { kind: 'toggle', options: { look: 'check' } },         // a kit cell
    write: { method: 'boilerplate.api.dispatch.set_resource_skill' }, // none: read only
    rowsLabel: __('Resource'),
  },
],
```

A square writes only by its cell's gesture (v1: `toggle`), through the list's door; a state computed on the server is never written in a square. The full declaration (`day`, `foot`, `can`, `module`, the server's `cells`/`write` contract) is in `kit-collection.md`.

### The grid's engine

The Excel-like `DataGrid` is gone (decision 0047). Its engine stays in `kit/grid` (`kit-collection.md`): the cell types (`GridColumn`, `CellType`), `parseCell`/`formatCell`, `GridField` (a value's field in the row's popup, «Edit…» and a line's pop-up), the editors, and the lines' engine. A value's text that is copied is `cellText` with `purpose: 'copy'`.

## Gotchas across these folders

- An unknown `kind` draws as text and warns only in development; options are typed per kind, so a wrong option fails `vue-tsc` — not a wrong kind name in a `string` variable.
- Icons are written out in full (`'lucide-truck'`), in maps; never `` `lucide-${x}` `` (no CSS). Badge themes are only `gray blue green amber red violet`.
- `#cell-<field>` slots still work: use one only for what no kind draws, say why in a comment; it is never a writing control.
- A `muted` row turns every coloured mark gray: that is the point.
- `Cell`, `CellField`, `cellText`, `sortRows` take **resolved** columns (`resolveColumns`).
- A `person` or `link` cell shows the raw id unless the row carries `__<field>_name` / `<field>__title` (the common list reads them; rows a page builds must carry them).
- The copy and export texts read back (they are what a spreadsheet takes): durations «1h 30m», ratings as a number, long text with its lines; the screen's texts are unchanged.
- `TreeView`, `PickList`, `OrgChart` and `DataTable` are controlled: a `move`, a `v-model` or a `change` the page does not apply changes nothing on screen (or is put back).
- docs/KIT.md says sub-rows indent 1.25 rem per level: the code is 1.5 rem (`SUB_INDENT`, the chevron's place).

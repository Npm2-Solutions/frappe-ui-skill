# frappe-ui/list — lists and tables built from parts (frappe-ui 1.3.0)

**Contents**
- [What it is](#what-it-is)
- [Import](#import)
- [Parts and API](#parts-and-api)
- [Table with header, sort, selection](#table-with-header-sort-selection)
- [Composition of a list page](#composition-of-a-list-page)
- [Columns and layout](#columns-and-layout)
- [Rows: link, button or div](#rows-link-button-or-div)
- [Selection](#selection)
- [Active row (master–detail)](#active-row-masterdetail)
- [Sorting](#sorting)
- [Groups](#groups)
- [Virtual rows](#virtual-rows)
- [Spacing hooks](#spacing-hooks)
- [Gotchas](#gotchas)

> **In NPM2's boilerplate** a page never composes `frappe-ui/list` by hand: the kit's `CollectionPage`
> and `DataTable` are built on it and draw every cell from one registry. Read
> [kit-lists.md](kit-lists.md) first; this file is for the kit's own code and for apps without it.

`src/molecules/list/`; `file:line` relative to it.

## What it is

A CSS-grid list: one column template for header and rows, dividers, hover surfaces, a checkbox column, sort buttons. It does **no data work** (no fetching, sorting, filtering, paging) and has **no empty or loading state**: render your own beside it (`Skeleton` rows, a message). Not the config-driven `ListView` (unstable, `frappe-ui/experimental`). Without `ListHeader` the roles are `list`/`listitem`; with it `table`/`row`/`columnheader`/`cell`.

## Import

```ts
import { List, ListHeader, ListHeaderCell, ListHeaderCellSort, ListRows, ListRow, ListCell, ListGroup } from 'frappe-ui/list'
```
The import brings its own `style.css`. Responsive `columns` and `list-gap-*`/`list-row-px-*` need the frappe-ui Tailwind preset.

## Parts and API

| Part | Props | Models / emits | Slots |
|---|---|---|---|
| `List` | `columns?: string[] \| { base, sm?, md?, lg?, xl? }`; `divider?: 'inset'\|'full'\|'none'`; `selectable?`; `rowHeight?` (px) | `v-model:selection` (`string[]`), `v-model:active` (`string`) | default |
| `ListHeader` | — | — | default |
| `ListHeaderCell` | — | — | default, `#prefix`, `#suffix` |
| `ListHeaderCellSort` | `direction?: 'asc'\|'desc'\|null`; `align?: 'start'\|'end'` | `click` | default, `#prefix {direction}`, `#sort-indicator {direction}` |
| `ListRows<T>` | `items` (req); `rowKey?: string \| (item, i) => key`; `virtual?`; `overscan?` (6) | — | default `{ item, index, value, selected, active }` |
| `ListRow` | `route?`, `href?`, `value?: string`, `onClick?` | `click` | default (cells) |
| `ListCell` | — (`flex min-w-0 items-center`) | — | default |
| `ListGroup` | `label?`, `sticky?` | — | default, `#label` |

Defaults: `columns` = the feed template `['auto', 'minmax(0,1fr)', 'auto']` (leading avatar, content, trailing meta); `divider` = `inset` for the feed, `full` when `columns` is set.

## Table with header, sort, selection

```vue
<List class="-mx-3 list-row-px-3" :columns="['minmax(0,1fr)', '6rem']" :selectable="selecting" v-model:selection="selection">
  <ListHeader>
    <ListHeaderCellSort :direction="sort.field === 'title' ? sort.dir : null" @click="toggleSort('title')">Job</ListHeaderCellSort>
    <ListHeaderCellSort align="end" :direction="sort.field === 'due' ? sort.dir : null" @click="toggleSort('due')">Due</ListHeaderCellSort>
  </ListHeader>
  <ListRows :items="rows" row-key="name" v-slot="{ item, value }">
    <ListRow :value="value" :route="{ name: 'Job', params: { name: item.name } }">
      <ListCell><span class="truncate">{{ item.title }}</span></ListCell>
      <ListCell class="justify-end tabular-nums">{{ item.due }}</ListCell>
    </ListRow>
  </ListRows>
</List>
```
While `selectable` is on, a row click toggles its checkbox instead of navigating: switch it on from a "Select" mode.

## Composition of a list page

Inside `DesktopShell` ([navigation.md](navigation.md#app-frame-at-a-glance)): a `PageHeader`, then your own selection bar and empty state, then the `List`; rows from `useList` (data.md §4). A "Load more" button after the rows is fine (dividers ignore non-row siblings). NPM2: quick filters and modes live in the `CollectionPage` band, never a `TabButtons` in the header (founding rule 30).

## Columns and layout

- Every row is **its own grid**: `auto` tracks size per row and do not line up. Tables use fixed sizes, `fr`, or `minmax(0,1fr)`.
- Cells per row (and header) must match the track count; extra cells wrap.
- Breakpoint object: `base` required; each key is an app Tailwind screen and replaces the **whole** template from that width (CSS only). Unknown keys are ignored (dev warning); without the preset only `base` applies.
- Fewer tracks never hide a cell: hide header and row cells with the same classes (`max-md:hidden`).
- A nested `List` does not inherit the template.
- Cells are `flex min-w-0 items-center`: right-align with `justify-end`; text in `<span class="truncate">` (truncating the cell does not ellipsize); stack lines in `<div class="flex min-w-0 flex-col">` (`items-start` on the cell loses to `items-center`).

## Rows: link, button or div

| `ListRow` has | Renders |
|---|---|
| `route` | `<a>` via `RouterLink custom` |
| `href` | `<a href>` same tab (relative, `http(s)`, `mailto`, `tel` only) |
| `@click`/`onClick`, or the List binds `v-model:active` | `<button type=button>` |
| none | `<div>` (static: no hover surface, no padding inset) |

Click order (ListRow.vue:56-69): selection mode with a `value` → toggle only; else set active (if tracked); then `onClick`; then navigate.

**Clickable rows that also hold buttons** (a star, a Dropdown): a link/button row cannot contain buttons. Keep the row static, stretch the open target over it as the first child, and give controls `relative`. When the row opens a record the target is a real `RouterLink` (Ctrl/Cmd-click works), a `<button>` only for an in-place action. Restore the hover surface and the 0.75rem inset:
```vue
<List class="-mx-3 list-row-px-3" :columns="cols">
  <ListRows :items="jobs" v-slot="{ item, value }">
    <ListRow :value="value" class="active:bg-surface-gray-2 sm:rounded-5 sm:hover:bg-surface-gray-1">
      <ListCell>
        <RouterLink v-if="!selecting" :to="{ name: 'Job', params: { name: item.name } }"
          class="absolute inset-0 sm:rounded-5 focus-visible:focus-ring" :aria-label="`Open ${item.title}`" />
        <span class="truncate">{{ item.title }}</span>
      </ListCell>
      <ListCell><span class="relative"><Dropdown :options="actionsFor(item)">
        <Button variant="ghost" icon="lucide-more-horizontal" :label="`Actions for ${item.title}`" />
      </Dropdown></span></ListCell>
    </ListRow>
  </ListRows>
</List>
```
Drop the link while `selectable` is on, or a click both navigates and toggles. A button repeated on every row names its row in `label`. No "Open" in the row menu: menu `route` items render no `<a>` (overlays.md «Menu options shape»).

## Selection

- `selectable` reveals a 32px checkbox column and turns row clicks into toggles. `v-model:selection` is `string[]`.
- Only rows with `:value` take part.
- With a `ListHeader`, a select-all checkbox appears; its universe is the `items` of `ListRows` (virtual rows included). Clearing "all" removes only the current universe.

## Active row (master–detail)

`v-model:active="openName"` highlights one row (`bg-surface-gray-3`, `aria-current`) and makes rows buttons. Opt-in is the **listener** (`onUpdate:active`, List.vue:47): `:active="x"` alone shows nothing. While `selectable` is on, clicks only toggle.

## Sorting

`ListHeaderCellSort` is controlled: pass `direction`, change your state in `@click`. It renders a `<button>`, `aria-sort`, an English "Order by <label>" tooltip, a glyph on hover; `align="end"` right-aligns.

## Groups

```vue
<ListGroup v-for="g in groups" :key="g.status" :label="g.status" sticky>
  <ListRows :items="g.rows" v-slot="{ item, value }"><ListRow :value="value" :route="routeFor(item)">…</ListRow></ListRows>
</ListGroup>
```
`sticky` pins the label row (`sticky top-0 z-10 bg-surface-base`).

## Virtual rows

```vue
<List :row-height="44" :columns="cols"><ListRows :items="thousands" virtual v-slot="{ item, value }">…</ListRows></List>
```
- Needs `rowHeight` on `List` (one number at every width), else `virtual` is ignored (warning only).
- Scrolls in the **nearest scrollable ancestor** (a ScrollArea viewport, `SettingsBody`, an `overflow-y-auto` pane). With none (page scroll, `DesktopShell :scroll="false"` without a pane) only the first `overscan` rows ever render (useVirtualRows.ts:52-62).

## Spacing hooks

`--list-gap` (`list-gap-*`, default `0.5rem`) and `--list-row-padding-x` (`list-row-px-*`; clickable rows `0.75rem`, static rows, header and group `0`). Set on `List` or an ancestor; responsive prefixes work.

## Gotchas

1. **Pass `:value="value"` to `ListRow`**: `ListRows` computes it but does not forward it; without it no checkbox, no active state (ListRowBase.vue:85).
2. **Values are strings**: use the slot's `value`, not a numeric `item.id`.
3. **Default key is `name` → `id` → index**: pass `row-key`, or selection follows positions after a re-sort.
4. **One `ListRows` per List for select-all**: each overwrites the universe, so with one per `ListGroup` the header sees only the last group. Grouped and selectable: no header, or one `ListRows` over a flat array.

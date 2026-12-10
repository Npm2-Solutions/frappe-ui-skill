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

This file holds only the traps of `frappe-ui/list` and NPM2's rules for it. The API (props, slots, emits) is in the package's own docs, `node_modules/frappe-ui/src/molecules/list/list.api.md`; usage, examples and behaviour in `list.md` beside it. `src/molecules/list/`; `file:line` relative to it.

## What it is

Official: `list.md` «Anatomy», «Accessibility».

It does **no data work** (no fetching, sorting, filtering, paging) and has **no empty or loading state**: render your own beside it (`Skeleton` rows, a message).

## Import

```ts
import { List, ListHeader, ListHeaderCell, ListHeaderCellSort, ListRows, ListRow, ListCell, ListGroup } from 'frappe-ui/list'
```
The import brings its own `style.css`.

## Parts and API

API: `node_modules/frappe-ui/src/molecules/list/list.api.md`; usage and examples: `list.md`.

## Table with header, sort, selection

Official: `list.md` «Anatomy», «Member table».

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

Official: `list.md` «Feed and column layouts», «Responsive columns», «Nested lists».

- Cells per row (and header) must match the track count; extra cells wrap.
- Cells are `flex min-w-0 items-center`: right-align with `justify-end`; text in `<span class="truncate">` (truncating the cell does not ellipsize); stack lines in `<div class="flex min-w-0 flex-col">` (`items-start` on the cell loses to `items-center`).

## Rows: link, button or div

Official: `list.md` «What a row renders», «Clickable rows with buttons».

Gotchas:
- A List that binds `v-model:active` makes every row without `route`/`href` a `<button type=button>`, as `@click`/`onClick` does (ListRow.vue:52-54).
- `href` keeps only relative, `http(s)`, `mailto`, `tel` URLs (`safeHref`, ListRow.vue:18); any other scheme leaves the `<a>` without `href`.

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

Official: `list.md` «Selection», «Row values».

Gotchas:
- `selectable` adds a 32px checkbox column (List.vue:71), outside the `columns` tracks (style.css:62-65).
- Clearing "all" removes only the current universe (List.vue:174-179).

## Active row (master–detail)

Official: `list.md` «Active row».

`v-model:active="openName"` highlights one row (`bg-surface-gray-3`, `aria-current`) and makes rows buttons. Opt-in is the **listener** (`onUpdate:active`, List.vue:47): `:active="x"` alone shows nothing. While `selectable` is on, clicks only toggle.

## Sorting

Official: `list.md` «Sorting».

Gotchas:
- It writes an English "Order by <label>" tooltip (ListHeaderCellSort.vue:105-106).

## Groups

Official: `list.md` «Groups»; select-all with groups: Gotcha 4.

Gotchas:
- `sticky` pins the label row with `sticky top-0 z-10 bg-surface-base` (ListGroup.vue:11).

## Virtual rows

Official: `list.md` «Virtual rows», «Row height».

```vue
<List :row-height="44" :columns="cols"><ListRows :items="thousands" virtual v-slot="{ item, value }">…</ListRows></List>
```
- Needs `rowHeight` on `List` (one number at every width), else `virtual` is ignored (warning only).
- Scrolls in the **nearest scrollable ancestor** (a ScrollArea viewport, `SettingsBody`, an `overflow-y-auto` pane). With none (page scroll, `DesktopShell :scroll="false"` without a pane) only the first `overscan` rows ever render (useVirtualRows.ts:52-62).

## Spacing hooks

Official: `list.md` «Row padding and gap».

## Gotchas

1. **Pass `:value="value"` to `ListRow`**: `ListRows` computes it but does not forward it; without it no checkbox, no active state (ListRowBase.vue:85).
2. **Values are strings**: use the slot's `value`, not a numeric `item.id`.
3. **Default key is `name` → `id` → index**: pass `row-key`, or selection follows positions after a re-sort.
4. **One `ListRows` per List for select-all**: each overwrites the universe, so with one per `ListGroup` the header sees only the last group. Grouped and selectable: no header, or one `ListRows` over a flat array.

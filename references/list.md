# frappe-ui/list — a note for the kit's authors (frappe-ui 1.3.0)

**A page never uses `frappe-ui/list`** (founding rule 30, `kit-rules.spec.ts`): rows in a page are the kit's
`DataTable`, a list page `CollectionPage` ([kit-lists.md](kit-lists.md)). This note is for whoever changes the kit's own
table (`kit/lists/DataTable.vue`, `kit/lists/table/HeaderCell.vue`, `SummaryRow.vue`, `FeedRows.vue`), which is built
on it.

The API (props, slots, emits) is the package's `node_modules/frappe-ui/src/molecules/list/list.api.md`, its usage and
behaviour `list.md` beside it. `file:line` below is relative to `src/molecules/list/`.

```ts
import { List, ListHeader, ListHeaderCell, ListHeaderCellSort, ListRows, ListRow, ListCell, ListGroup } from 'frappe-ui/list'
```

It does **no data work** (no fetching, sorting, filtering, paging) and has **no empty or loading state**: the kit draws
those. The import brings its own `style.css`.

## The traps

1. **Pass `:value="value"` to `ListRow`**: `ListRows` computes it but does not forward it; without it no checkbox, no
   active state (ListRowBase.vue:85). Values are strings: use the slot's `value`, not a numeric `item.id`.
2. **The key is `name` → `id` → index**: pass `row-key`, or selection follows positions after a re-sort
   (ListRows.vue:124-136).
3. **One `ListRows` per `List` for select-all**: each overwrites the universe, so with one per `ListGroup` the header sees
   only the last group. Clearing «all» removes only the current universe (List.vue:174-179).
4. **A row with `@click`, or any row while `v-model:active` is bound, renders as a `<button>`** and cannot hold another
   button (ListRow.vue:52-54). A row with its own controls stays static, with a real `RouterLink` stretched over it
   (`absolute inset-0`, the first child) and its controls lifted with `relative`; the link goes while selecting, or a
   click both navigates and toggles. Click order (ListRow.vue:56-69): selection mode with a `value` → toggle only; else
   set active (if tracked); then `onClick`; then navigate.
5. **`href` keeps only relative, `http(s)`, `mailto`, `tel`** (`safeHref`, ListRow.vue:18); another scheme leaves the
   `<a>` without `href`.
6. **`v-model:active` needs its listener** (`onUpdate:active`, List.vue:47): `:active="x"` alone shows nothing.
7. **`selectable` adds a 32 px checkbox column** (List.vue:71), outside the `columns` tracks (style.css:62-65).
8. **Cells per row must match the track count** (extra cells wrap); cells are `flex min-w-0 items-center`: right-align
   with `justify-end` (`ListHeaderCell align="end"` does nothing), text in `<span class="truncate">`.
9. **`virtual` needs `rowHeight` on `List`** (one number at every width; else ignored, a warning only) and scrolls in the
   nearest scrollable ancestor: with none, only the first `overscan` rows ever render (useVirtualRows.ts:52-62).
10. **English words**: `ListHeaderCellSort` writes an «Order by <label>» tooltip (ListHeaderCellSort.vue:105-106).
    `ListGroup sticky` pins the label row with `sticky top-0 z-10 bg-surface-base` (ListGroup.vue:11).

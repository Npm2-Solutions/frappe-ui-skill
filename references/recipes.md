# frappe-ui recipes: eight full app screens

**Contents**
- [0. Where they live, how to view them](#0-where-they-live-how-to-view-them)
- [1. Discussions](#1-discussions)
- [2. Compose](#2-compose)
- [3. Deals](#3-deals)
- [4. Tickets](#4-tickets)
- [5. Mail](#5-mail)
- [6. Files](#6-files)
- [7. Tasks](#7-tasks)
- [8. Accounting](#8-accounting)
- [9. Patterns across the recipes](#9-patterns-across-the-recipes)
- [10. Measures](#10-measures)

The eight "recipes" frappe-ui 1.3.0 ships on https://ui.frappe.io — Discussions, Compose, Deals, Tickets, Mail, Files, Tasks, Accounting. Each is a complete screen built only from frappe-ui parts, desktop and mobile. For each: what it shows, its layout, the file to open, the screenshots, what is worth copying. Then what all eight do the same way, and their measures. Use them as references for composition, not as templates: each screen is designed for its own job ([design.md](design.md) §1.1).

> **In an NPM2 product the founding rules win where a recipe does otherwise** ([founding-rules.md](founding-rules.md)). Known differences: their own shell (NPM2: the product's, structure.md) and rows composed from `frappe-ui/list` (NPM2: the kit's `CollectionPage` and `DataTable`, founding rule 22); `TabButtons` for Board / List or Open / All (NPM2: the list's modes and quick filters, in its band, founding rule 30); «Sort» beside a sortable header (NPM2: the header only); bulk acts in the page header (NPM2: the bar at the bottom); «Cancel» beside a dialog's × (NPM2: the × only); `Select variant="ghost"` in a filter bar (NPM2: no field `variant`); a page's own status colour map (NPM2: `registerStatusThemes`); the side panel as chips on a phone (NPM2: the panel's fields after the header, none dropped); status text in `ink-green-5`/`ink-red-5` (NPM2: the measured steps, design.md §1.7); `focus-visible:ring-outline-gray-3` (1.7:1; use `focus-ring`); their `Select` filters and choices (NPM2: the list's filters and the kit's `ChoiceField`, rule 30, decision 0093). Copy their layout, measures and composition; not those.

## 0. Where they live, how to view them

| What | Where |
|---|---|
| Source | `docs/components/recipes/<Name>Desktop.vue`, `<Name>Mobile.vue` in https://github.com/frappe/frappe-ui (tag v1.3.0; unchanged since v1.2.0); `DealCard.vue` is a child of DealsDesktop |
| Live, without docs chrome | `https://ui.frappe.io/recipes/demo/<slug>`, slug `<name>-desktop` / `<name>-mobile` (e.g. `tickets-desktop`) |
| Screenshots | [`../assets/recipes/`](../assets/recipes/) — light theme, 1440×900 desktop, 390×844 phone (taken from v1.1.0; the layouts have not changed since) |

Every desktop recipe starts `<div class="h-screen w-full bg-surface-base text-ink-gray-9"><DesktopShell>`; every mobile one `<MobileShell>`. Imports: `frappe-ui`, `frappe-ui/list`, `frappe-ui/editor`, `frappe-ui/charts`. The docs install an in-memory router; an app needs a real one (`Breadcrumbs`, `Sidebar` render `<router-link>`).

---

## 1. Discussions

**Shows.** A community feed (Gameplan-like) with unread counts; the user menu opens a full settings dialog.
**Layout.** `SidebarRail` of communities (avatars, unread badges) · `Sidebar` 14rem of spaces · a centred feed `max-w-[940px]` under `PageHeader` (title + `…` menu, one action), an Unread / All filter and a count. Feed rows `h-15`: `Avatar size="2xl"`, title, «Author: excerpt» line, comment `Badge`.
**Files.** `DiscussionsDesktop.vue`, `DiscussionsMobile.vue`.
**Screenshots.** `discussions-desktop.png`, `discussions-mobile.png`, `discussions-settings-desktop.png`.
- Unread is weight, not colour: `text-base` → `text-base-semibold`; the only colour is the amber `solid` count `Badge`.
- `-mx-3` on the `List` bleeds the row hover into the gutter while text stays on the toolbar's edge.
- Settings: `SettingsDialog size="5xl"`, panels of sections `space-y-11 pt-6`, `SettingsRow` (title + description left, one control right) in `divide-y`; a members `List` with `:row-height="56"`; `Select #item-prefix` for colour swatches.
- Mobile: `PageHeaderMobile` with the spaces in a `BottomSheet` (`List v-model:active`, rows `h-11 rounded-5`); rows `h-17`, title `text-lg`, meta `text-md`; `MobileNav` of four, the last «You» with an `Avatar`.

## 2. Compose

**Shows.** A full-page rich-text editor: no sidebar, a pinned toolbar, a big title field.
**Layout.** `PageHeader` with `Breadcrumbs` (Drafts / New discussion), ghost Delete + solid Publish · a second pinned bar (`PageHeaderBase`, `h-10 border-b`) holding `EditorFixedMenu` · a prose column `max-w-[770px]` with the title as an autosized `<textarea>` (`text-4xl-semibold`) and `EditorContent` (`prose-v3`).
**Files.** `ComposeDesktop.vue`, `ComposeMobile.vue`.
**Screenshots.** `compose-desktop.png`, `compose-mobile.png`.
- Two pinned bars = `PageHeader` + `PageHeaderBase`: both teleport to the shell's header, nothing needs `sticky`.
- `Editor` with `RichTextKit.configure({ mention: { items } })` and an `:upload-function` returning `{ file_url, file_name }`.
- `useResolvedColorScheme()` only follows the scheme; `useColorScheme()` is for an app that owns it.
- Mobile: back + title + solid Publish; the toolbar `sticky` and scrolling sideways; title `text-3xl-semibold`.

## 3. Deals

**Shows.** A CRM pipeline board: stage columns of deal cards, drag and drop, a card menu on hover, an owner hover card.
**Layout.** `DesktopShell :scroll="false"`; the board scrolls sideways, each `w-72` column (`rounded-6 bg-surface-gray-1 dark:bg-transparent dark:border`) scrolls on its own; column header = state dot + name + count + ghost `+`; cards `rounded-6 border bg-surface-elevation-1 p-3`.
**Files.** `DealsDesktop.vue`, `DealCard.vue`, `DealsMobile.vue`.
**Screenshots.** `deals-desktop.png`, `deals-mobile.png`.
- `:scroll="false"` for any screen whose panes scroll themselves, instead of `h-[calc(100vh-…)]`.
- Stage colour only in a `size-2` dot (`bg-surface-amber-7`); names stay gray. The card list carries `p-2` so card shadows are not clipped.
- Hover-only card menu that still works on touch: `opacity-0 group-hover:opacity-100 [@media(hover:none)]:opacity-100`.
- Drag starts after 4px (mouse) or a 250ms hold (touch); a click on a button in the card is never a drag; FLIP with `TransitionGroup`.
- Mobile: snap-scrolling columns (`snap-x snap-mandatory`, `w-72 snap-start`); no drag, hover card or card menu.

## 4. Tickets

**Shows.** A helpdesk table: subject, SLA, status, priority, assignee, modified; sortable headers, row checkboxes, bulk actions.
**Layout.** `PageHeader` (title + «n selected»; right: filters and solid New ticket, swapped for bulk verbs when rows are selected) · `List class="w-full list-row-px-3"` with `:columns="['minmax(0,1fr)','11rem','6.5rem','6rem','9rem','5rem']"`, `:row-height="60"`, `selectable`, `v-model:selection`.
**Files.** `TicketsDesktop.vue`, `TicketsMobile.vue`.
**Screenshots.** `tickets-desktop.png`, `tickets-selected-desktop.png`, `tickets-mobile.png`.
- One flexible track (the subject); every other column a fixed rem width, so values line up.
- Subject cell: `text-base text-ink-gray-8` + `mt-1.5 text-sm text-ink-gray-5` «#id · customer». Priority: a dot + word. Assignee: `Avatar size="sm"` + name.
- `ListHeaderCellSort` only draws the direction you hand it (`'asc'`/`'desc'`/`null`); the sort state is yours. `align="end"` for a right column.
- In a `selectable` List a row click toggles the selection; it does not open.
- Mobile: the six columns fold into one card row (avatar, subject `text-lg`, meta `text-md`, SLA line, time + status trailing); no checkboxes, no sort headers.

## 5. Mail

**Shows.** A mail client: mailboxes, a message list with category tabs, a reading pane with a pinned reply bar.
**Layout.** `DesktopShell :scroll="false"` · one header split by `PageHeaderBase` so its divider lines up with the panes · list pane `w-[23rem] border-r` (tabs pinned, `ScrollArea` below) · reading pane: messages as `article`s with `Avatar`, sender, date, `text-p-base` paragraphs · a `footer` reply bar `border-t px-5 py-3`.
**Files.** `MailDesktop.vue`, `MailMobile.vue`.
**Screenshots.** `mail-desktop.png`, `mail-mobile.png`, `mail-detail-mobile.png`.
- Master-detail with `List v-model:active`: the List draws the active row and hides the dividers beside it; no per-row `:class` or `@click`.
- Setting `columns` flips the dividers from `inset` to `full`.
- The one accent in a gray screen: the blue unread dot.
- Collapsible list pane with `v-show` on both the header half and the pane.
- Mobile: list and detail as two screens (a real app: two routes); no lingering active row; the detail's verbs in one `…`; the `#nav` slot holds the reply bar on the detail screen, `MobileNav` elsewhere.

## 6. Files

**Shows.** A drive: breadcrumbs as the title, New folder + Upload, search and a type filter, a table grouped by time, a row menu per item, a storage meter, two empty states.
**Layout.** `PageHeader` with `Breadcrumbs` · toolbar: `TextInput` with a search `#prefix`, `Select` of types · `List class="-mx-3 list-row-px-3"`, `:row-height="40"`, sticky `ListHeader`, one `ListGroup :label` per time bucket · sidebar foot `Progress` «Storage».
**Files.** `FilesDesktop.vue`, `FilesMobile.vue`.
**Screenshots.** `files-desktop.png`, `files-mobile.png`, `files-sheet-mobile.png`.
- A row with `@click` renders as a `<button>` and cannot hold another button. A row with its own controls: a static row, an `absolute inset-0` open target in the first cell, `relative` on the controls (list.md, trap 4; in an app the target is a `RouterLink` and the 10px radius is `rounded-5`).
- Grouping is the primary order; the column sort orders within each group.
- Two empty states: «nothing here yet» (next step) and «nothing matches» (how to widen).
- Mobile: one flat list, rows `h-17` with «Today · 8.4 MB» meta; folders drill in place; the row menu becomes one reused `BottomSheet` action sheet.

## 7. Tasks

**Shows.** A project tracker (Linear-like): a grouped task list, then the task as a record page.
**Layout.** List: a filter bar (scope, attribute filters, Clear, count, Group, Sort) · collapsible groups per status · dense `h-10` rows: status menu, id, title, tags, due, priority, avatars. Detail: `Breadcrumbs` header · main column `p-6` with `h1 text-2xl-semibold`, description `text-p-base`, comments `mt-10 border-t pt-6` · a right meta panel `w-[20rem] border-l` with `grid grid-cols-[5rem_minmax(0,1fr)] items-center gap-y-6 p-6` of label/control pairs (`Select`, `MultiSelect`, `DatePicker`, `Combobox`).
**Files.** `TasksDesktop.vue`, `TasksMobile.vue`.
**Screenshots.** `tasks-desktop.png`, `tasks-detail-desktop.png`, `tasks-mobile.png`, `tasks-detail-mobile.png`.
- Fields in the panel are edited in place; no Edit/Save mode. The panel suits a task, whose properties stay in view while working — not every record (design.md §2.2).
- Colour only where it encodes: status by icon shape (`lucide-circle-dashed/circle/circle-dot/circle-check/circle-x`), priority by signal bars, labels as gray outline Badges with one coloured dot.
- Fixed trailing tracks so ids and tags land at the same x on every row.
- A filter `Select` whose first option `{ label: 'Priority', value: '' }` is both the reset and the trigger's name.
- Mobile: a feed; the detail's meta panel becomes a wrapping row of chips.

## 8. Accounting

**Shows.** A small-business ledger: Cashflow (dashboard), Expenses (plain table), Payroll (selectable table), Profit & Loss (wide report).
**Layout.** Grouped sidebar (`width="15rem"`) · one `PageHeader` whose actions change per page · Cashflow: `mx-auto max-w-4xl space-y-6`, a KPI strip `grid grid-cols-4 divide-x` (label `text-xs`, value `text-2xl font-semibold`, delta gray), «Recent transactions» with «View all», two-up widgets `grid-cols-2 gap-8` · P&L: `absolute inset-0` page, `ScrollArea orientation="both"`, sticky header, a `DateRangePicker`.
**Files.** `AccountingDesktop.vue`, `AccountingMobile.vue`.
**Screenshots.** `accounting-desktop.png`, `accounting-payroll-desktop.png`, `accounting-reports-desktop.png`, `accounting-mobile.png`.
- KPIs as a divided strip, not cards; deltas gray because «up isn't universally good».
- `list-row-px-0` drops the row inset so a list's text shares the KPI edge.
- Wide reports: bound the page height, one two-way `ScrollArea` under a sticky header.
- First-use empty state: `min-h-[60vh]` centred, icon in a `size-11 rounded-full bg-surface-gray-2` disc, one line, a `subtle` «New …».
- **Silent bug in Payroll:** `selection = ref(['2'])` matches no row, because `ListRows` keys rows by `String(item.name ?? item.id ?? index)` and the items have a display `name`. Pass `row-key="id"` (or `:value`) when a display field is called `name`; in Frappe documents `name` is the id, so there the default is right.
- Mobile: `MobileNav` of the four pages; Cashflow gains an `AreaChart` card; KPIs a `grid-cols-2` of cards; tables become feed rows; P&L a horizontal `ScrollArea` with `List class="w-max"`.

---

## 9. Patterns across the recipes

1. **App frame.** `DesktopShell` (`#rail`, `#sidebar`, page) or `MobileShell` (`#nav`); `PageHeader` / `PageHeaderMobile` / `PageHeaderBase` teleport into the shell's pinned header. `:scroll="false"` when panes scroll themselves.
2. **Sidebar.** `Sidebar width="14rem" class="border-r"` > `SidebarHeader` (title, subtitle, logo, workspace menu) > `ScrollArea class="min-h-0 flex-1" viewport-class="px-2 pt-0.5 pb-10"` > `SidebarItem`s `space-y-0.5` (icon `size-4`, count in `#suffix`) > groups with `SidebarLabel` > footer `mt-auto`.
3. **Page header.** Title or `Breadcrumbs` left; right: secondary Buttons, then one `variant="solid"` with `icon-left="lucide-plus"`. Mobile keeps one ghost action in `#suffix`.
4. **Header reflects state.** Selection, page or mode changes the actions (NPM2: selection acts in the bottom bar).
5. **Lists are `frappe-ui/list`, composed per row** (in NPM2 the kit does it: `CollectionPage`, `DataTable`, [kit-lists.md](kit-lists.md)). Without `columns` a feed (`auto minmax(0,1fr) auto`, inset dividers); a table passes `:columns` with one `minmax(0,1fr)` track and fixed rem widths, and `:row-height`.
6. **Row composition.** Title `text-base text-ink-gray-8 truncate`; meta `mt-1.5 text-sm text-ink-gray-5` joined with ` · `; time trailing; status a `Badge`; people `Avatar size="sm"` + name. Bold only for unread.
7. **Clickable rows.** A `route`/`@click` row, or a static row with a stretched target when it holds controls. Master-detail `v-model:active`; multi-select `selectable v-model:selection`.
8. **Inset through list hooks.** `list-row-px-*` and `list-gap-*` (not padding); `-mx-3` + `list-row-px-3` to bleed hover into the gutter.
9. **Filters in a bar above the list** when there are many; search a `TextInput` with a search icon; Clear only when something is set.
10. **Gray first.** `ink-gray-9/8` primary, `-7` secondary, `-6` labels, `-5` meta; colour for status Badges, state dots, money signs, unread.
11. **Only semantic tokens.** The one explicit `dark:` is the board column. `h-15`, `h-17`, `size-4.5` exist only through the preset.
12. **Side panels and bars.** Meta panel `w-[20rem] border-l`; list pane `w-[23rem] border-r`; pane bars `shrink-0 border-b px-4 py-2`; footers `border-t px-5 py-3`.
13. **Empty states** say what and what next, and tell «empty» from «no match».
14. **Mobile is the same screen re-laid.** Text one step up (`base`→`lg`, `sm`→`md`); columns fold into feed rows; `list-gap-3 list-row-px-4`; filters in a `sticky top-0 border-b px-4 py-2` bar; row menus → `BottomSheet`; split panes → two screens; boards → snap columns; wide tables → horizontal scroll.

## 10. Measures

| Thing | Desktop | Mobile |
|---|---|---|
| Page header | `min-h-12`, `px-3 sm:px-5` | `h-[52px]`, `px-3` |
| Sidebar | `14rem` (Accounting `15rem`) | `BottomSheet` |
| Feed row | `h-15`, avatar `2xl` | `h-17` |
| Table row | `60` two-line, `40`/`44` one-line | `h-14`…`h-17` or `py-3` |
| Content padding | `px-3 sm:px-5`, top `pt-3`…`pt-5` | `px-4` |
| Widths | feed `max-w-[940px]`, prose `max-w-[770px]`, dashboard `max-w-4xl` | full |
| Panels | list pane `23rem`, meta panel `20rem`, board column `w-72` | — |
| Headings | page `text-lg font-semibold`, record `text-2xl-semibold`, doc `text-4xl-semibold` | `text-xl-semibold`, doc `text-3xl-semibold` |
| Icons | `size-4` nav and cells, `size-3.5` inline meta, `size-2` dots | `size-5` |

# Navigation and app shell — tabs, tree, sidebar, rail, shells, headers, shortcuts (frappe-ui 1.3.0)

**Contents**
- [App frame at a glance](#app-frame-at-a-glance)
- [FrappeUIProvider](#frappeuiprovider)
- [DesktopShell](#desktopshell)
- [MobileShell](#mobileshell)
- [MobileNav / MobileNavItem](#mobilenav--mobilenavitem)
- [Sidebar family](#sidebar-family)
- [SidebarRail / SidebarRailItem](#sidebarrail--sidebarrailitem)
- [PageHeader family](#pageheader-family)
- [Breadcrumbs](#breadcrumbs)
- [Tabs (Tabs, TabList, TabTrigger, TabPanel)](#tabs-tabs-tablist-tabtrigger-tabpanel)
- [TabButtons](#tabbuttons)
- [Tree](#tree)
- [ScrollArea](#scrollarea)
- [useShellScrolled / shellScrollContainer](#useshellscrolled--shellscrollcontainer)
- [usePageMeta](#usepagemeta)
- [useKeyboardShortcut](#usekeyboardshortcut)

How a screen is framed and moved through: the traps and NPM2's rules per component. Props, slots, events and examples
are in the package's own docs, `node_modules/frappe-ui/src/components/<Name>/<Name>.api.md` and `<Name>.md`; the
composables at the end have none and are described in full. `file:line` is relative to `src/components/`. In NPM2 the
shell below is already built and the same in every product (`layouts/`, [structure.md](structure.md#the-shell-is-fixed) «The shell
is fixed»): a page draws only its header (`AppPage` for a page of its own, decision 0092; or the one `CollectionPage`,
`RecordPage` and `RecordEditPage` draw; `AppPageHeader` on pages written before 0092) and its body.


## App frame at a glance

**A page never mounts the shell.** `FrappeUIProvider`, `DesktopShell`, `MobileShell`, `MobileNav`, the `Sidebar` family
and `SidebarRail` are the boilerplate's shell (`frontend/src/layouts/`, `App.vue`), the same in every product; their
traps below are for the shell's authors. A page draws its header — `AppPage` (it teleports `PageHeader` into the
shell's header and lays the body: header kind, width, tabs; [page-types.md › A page's header, width and tabs](page-types.md#a-pages-header-width-and-tabs)), or the one `CollectionPage`, `RecordPage`, `RecordEditPage` draw — and its body; a full-height pane takes
its height from the kit's `useFillHeight`. Frappe v16's `@framework/ui` (link fields, form layout, filters, timeline)
sits on frappe-ui: setup-and-tokens.md §16.

## FrappeUIProvider

API: `node_modules/frappe-ui/src/components/FrappeUIProvider/FrappeUIProvider.api.md`; usage and examples: `FrappeUIProvider.md`.

Gotchas: an app with its own `ConfigProvider` must pass `:dir` itself (Reka defaults to `ltr`). No `TooltipProvider` or portal target. Don't also mount `ToastProvider` (double toasts) or `Dialogs`.

## DesktopShell

API: `node_modules/frappe-ui/src/components/DesktopShell/DesktopShell.api.md`; usage and examples: `DesktopShell.md`.

Gotchas
- Root is `flex h-full`: its parent needs a height (`h-screen`), or nothing scrolls.
- The page column is a `<main>`: no second `<main>` inside a page.
- `scroll=true`: the slot sits in an auto-height div — `h-full` on a page root does not fill, and horizontal overflow is clipped. Split views, boards, full-height panes: `:scroll="false"` and let panes own `overflow-y-auto`. Then `useShellScrolled()` stays false and `ListRows virtual` needs its own scroller.

## MobileShell

API: `node_modules/frappe-ui/src/components/MobileShell/MobileShell.api.md`; usage and examples: `MobileShell.md`.

Swap shells with `v-if` on a breakpoint. Sets `--toast-offset-bottom` to the nav height.

## MobileNav / MobileNavItem

API: in `node_modules/frappe-ui/src/components/MobileShell/MobileShell.api.md` (no docs of their own); usage: `MobileShell.md`.

Gotchas: tapping the current route's item scrolls to top instead of navigating. Current = same route **name** (child routes are not). `href` keeps only relative, `http(s)`, `mailto`, `tel`.

## Sidebar family

API: `node_modules/frappe-ui/src/components/Sidebar/Sidebar.api.md`; usage and examples: `Sidebar.md`.

`import { Sidebar, SidebarHeader, SidebarItem, SidebarLabel, SidebarSection, SidebarCard, SidebarCollapseToggle } from 'frappe-ui'`.

```vue
<SidebarItem label="Inbox" icon="lucide-inbox" route="/inbox">
  <template #suffix><span class="mr-2 text-sm text-ink-gray-4">{{ unread }}</span></template>
</SidebarItem>
```

Gotchas
- Unbound `collapsed` auto-collapses below `sm`; `collapsible=false` never collapses.
- `Sidebar` does not scroll: wrap items in `flex-1 overflow-y-auto`.
- Active (when `active` is unset) is **exact** route-name equality: `/jobs/123` does not light "Jobs". Pass `:active="route.path.startsWith('/jobs')"`.
- `class`, `style`, `on*` stay on the row; other attrs go to the inner link.
- `href` keeps only relative, `http(s)`, `mailto`, `tel`: other schemes give a dead link — open them from `@click`.
- `icon` strings other than `lucide-*`/emoji render nothing; initials go in `#prefix`.
- `SidebarCard` never hides itself: handle `@dismiss`.
- `SidebarCollapseToggle` (no props) goes inside `Sidebar`: outside one it does nothing. Its label is the English «Expand»/«Collapse» (SidebarCollapseToggle.vue:2).

## SidebarRail / SidebarRailItem

API: `node_modules/frappe-ui/src/components/SidebarRail/SidebarRail.api.md`; usage and examples: `SidebarRail.md`.

Gotchas: icon shortcuts need `variant="ghost"`. The badge pill sits 8px above the item and clips with it: leave 8px padding above the first item of a scrolling rail. aria-label folds the count in ("Inbox, 3 unread").
- `variant` defaults to **`'subtle'`** (filled tile, for avatars and workspaces).

## PageHeader family

API: `node_modules/frappe-ui/src/components/PageHeader/PageHeader.api.md`; usage and examples: `PageHeader.md`.

Gotchas
- `PageHeader` has no `title` prop: the title is a `PageHeaderTitle` in its slot.
- Target: nearest shell → latest mounted target → renders in place.
- A click on empty header area scrolls the page to top; add `data-no-scroll-top` to custom clickable bits.
- `PageHeaderBackButton` without `fallbackRoute` calls `router.back()` — on a cold deep link that leaves the app. Always give a fallback.

## Breadcrumbs

API: `node_modules/frappe-ui/src/components/Breadcrumbs/Breadcrumbs.api.md`; usage and examples: `Breadcrumbs.md`.

Gotchas: on overflow with >2 items, all but the last two go into a "…" menu labelled «Show hidden pages» (English); there a `route` item navigates without its `onClick`. `href` keeps only safe schemes. No `<nav>` landmark: wrap it yourself.
- The last crumb gets `aria-current="page"`.

## Tabs (Tabs, TabList, TabTrigger, TabPanel)

API: `node_modules/frappe-ui/src/components/Tabs/Tabs.api.md`; usage and examples: `Tabs.md`.

Switching panels or routed pages. A value → TabButtons. **NPM2: never to switch views of records** (list or board, table or cards): those are the kit's `CollectionPage` and `DataTable` modes; the tabs over a list are its queues, drawn by the kit, and never change page; a record's tabs are `RecordPage`'s (founding rule 30). Tabs of a page's own switch its panels. There is no `TabContent`.

`TabsVariant` = `'underline'`\|`'subtle'`\|`'ghost'`\|`'browser-tab'`; `TabsSize` = `'sm'`\|`'md'`.
`TabItem` = `{ value, label?, icon?, iconLeft?, disabled?, route?, condition?(), data? }`.

```vue
<!-- routed: no v-model, no panels -->
<Tabs><TabList><TabTrigger value="open" label="Open" :route="{ name: 'JobsOpen' }" /></TabList></Tabs><router-view />
```

Gotchas
- `variant`/`size`/`edge` on `<Tabs>` apply only in shorthand mode; composed: set them on `<TabList>`.
- `vertical` changes orientation and keys only: composed mode needs `class="flex"`.
- Route mode (no `v-model` + route triggers) is fixed before first render: a `TabTrigger` wrapped in your own component, or route triggers that arrive later, are not detected.
- A model pointing at a missing/disabled tab → the first selectable is chosen **and emitted**.
- `TabPanel` unmounts when hidden (no keep-mounted): keep form state outside.
- `icon` = icon-only even with `label`; icon + text = `iconLeft`.

## TabButtons

API: `node_modules/frappe-ui/src/components/TabButtons/TabButtons.api.md`; usage and examples: `TabButtons.md`.

A segmented control (radio group) choosing **one value** from a few: period, theme, unit, density. **NPM2: never** to change how records are seen (`kit-rules.spec.ts` fails on two views offered by a page; founding rule 30), never to switch panels (Tabs), never a pass over the items of a task in the field (`OneByOne`'s `passes` draw their own large chooser: `TabButtons` stops at `md`, too small for a glove).

```vue
<TabButtons v-model="period" :options="[{ value: 'day', label: __('Day') }, { value: 'week', label: __('Week') }]" />
```
Gotchas: any `icon` hides the label; `href` opens a new tab.
- `variant` defaults to **`'subtle'`**, not Tabs' `'underline'`.

## Tree

API: `node_modules/frappe-ui/src/components/Tree/Tree.api.md`; usage and examples: `Tree.md`.

`import { Tree, type TreeNode, type DropInfo } from 'frappe-ui'`.

Slot `#item` gets `{node, level, expanded, hasChildren, focused, disabled, toggle}` (the other `#item-*` slots the same minus `toggle`). CSS: `--tree-row-height` (32px), `--tree-indent` (24px); `li[data-slot=item]` with `data-state`, `data-level`…, `div[data-slot=row]`, `button[data-slot=toggle]` — style from the tree's `class` (`[&_[data-slot=row]]:h-9`).

```vue
<Tree :nodes="assemblies" node-key="name" v-model:expanded="open" draggable
      :move="({ target }) => Array.isArray(target.children)" @drag-end="onMove">
  <template #item-suffix="{ node }"><Badge :label="node.qty" /></template>
</Tree>
```

Gotchas
- `nodeKey` defaults to **`'key'`**: Frappe docs need `node-key="name"`.
- A node's own `expanded` field is ignored: open keys live only in `v-model:expanded`.
- The tree never mutates `nodes`: apply the drop to your data in `@drag-end`.
- A click anywhere on a row toggles it; no select event or selected state. `#item` keeps the click-toggle: call `toggle` only from a `.stop` handler.
- `children: []` is a leaf. For lazy loading give unloaded parents a placeholder child, or `expand(key)` before the children arrive.
- **Keyboard inside a row**: the tree's keydown handler gets every key from descendants — Enter/Space toggle the *focused row* (not the control's), arrows/Home/End are prevented, letters run typeahead. Interactive slot content needs `@click.stop` and `@keydown.stop`; inside a Dialog let Escape through (`@keydown="(e) => e.key !== 'Escape' && e.stopPropagation()"`).
- The tree is `select-none`: add `select-text` on values people copy.
- The drag label uses the removed `text-ink-white`: with `draggable`, add `.frappe-tree-drag-label { color: var(--ink-base) }` to the app CSS (Tree.vue:39).
- Drop zones: top 25% before, bottom 25% after, middle inside.
- **Columns**: `Tree` has none. Put fixed-width cells in `#item-suffix` (`w-20 shrink-0 text-right tabular-nums`) so they line up across levels; a header above is visual only, so add the column name as `sr-only` text in each cell. For editing many values per row, a `frappe-ui/list` table with indented first cells serves better.

## ScrollArea

API: `node_modules/frappe-ui/src/components/ScrollArea/ScrollArea.api.md`; usage and examples: `ScrollArea.md`.

```vue
<ScrollArea class="h-80" viewport-class="p-4">…</ScrollArea>
```
Gotchas: the root is `overflow-hidden`: give it a height (`h-80`, `flex-1 min-h-0`). `class` does not reach the scroller: padding goes in `viewportClass`. `vertical` clips wide content: `orientation="both"` or an inner `overflow-x-auto`.

## useShellScrolled / shellScrollContainer

- `useShellScrolled({ threshold })` → `ComputedRef<boolean>`; `threshold` is **required** (else always false).
- `shellScrollContainer` → `ComputedRef<HTMLElement|null>`, usable outside components (router `scrollBehavior`).
- Both need a mounted `DesktopShell` (`scroll` true) or `MobileShell`.

## usePageMeta

`usePageMeta(() => ({ title?, emoji?, icon? }))`, deep-watched, stops on unmount. No `pageMeta` component option. Favicon changes need a `<link rel="icon">` in `index.html`. Returning no `title` changes nothing: the old title stays after unmount.

## useKeyboardShortcut

`useKeyboardShortcut(config | config[])` — lives with the component and is listed in `KeyboardShortcutsDialog`.

| Field | Default | Notes |
|---|---|---|
| `combo` (req) | — | `'Mod+Ctrl+Alt+Shift+<Key>'`, ref/getter ok |
| `description` (req) | — | dialog label |
| `group` | `'General'` | |
| `handler(e)` or `onHold(e)` / `onRelease(e?)` | — | press or hold mode |
| `enabled` | `true` | false = inert and hidden |
| `preventDefault` | `true` | `Mod+P`, `Mod+F` replace the browser's |
| `allowInInput` | `false` | fire while typing in a field |
| `allowInDialog` | `false` | fire inside `[role=dialog]` |

Keys: `A`–`Z`, `F1`–`F12`, `Escape`, `Enter`, `Tab`, `Space`, `Backspace`, `Delete`, arrows, `Home`, `End`, `PageUp`, `PageDown`; `Digit0`–`9`, `Minus`, `Equal`, `Plus`, `Slash`, `Backslash`, `Backtick`, `Comma`, `Period`, `Semicolon`, `Quote`, `BracketLeft`/`Right`. `Mod` = ⌘ on Apple, Ctrl elsewhere.

```ts
useKeyboardShortcut({ combo: 'Mod+S', description: 'Save', group: 'Job', allowInInput: true, handler: save })
```

Gotchas
- Call it in `setup()`, or it throws.
- Name keys, never characters: `'?'`, `'/'`, `'cmd+s'` never fire (dev warning). `?` is `Shift+Slash`.
- Modifiers match exactly: `Mod+S` does not fire with Shift held.
- Ignored by default in fields and dialogs: a form's Save needs `allowInInput`, one in a Dialog `allowInDialog`.
- The same combo twice: the last live one wins. `SettingsDialog` registers `Mod+Shift+Comma`.

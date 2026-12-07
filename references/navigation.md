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

How a screen is framed and moved through. `file:line` is relative to `src/components/`. In NPM2 the shell below is
already built and the same in every product (`layouts/`, [app-structure.md](app-structure.md) «The shell is fixed»): a
page draws only its header (`AppPageHeader`, or the one `CollectionPage`, `RecordPage` and `RecordEditPage` draw) and its body.


## App frame at a glance

```vue
<!-- App.vue -->
<FrappeUIProvider>
  <div class="h-screen">
    <DesktopShell>
      <template #rail>
        <SidebarRail><SidebarRailItem label="Jobs" icon="lucide-briefcase" :route="{ name: 'Jobs' }" /></SidebarRail>
      </template>
      <template #sidebar>
        <Sidebar>
          <SidebarHeader title="Acme" />
          <div class="flex-1 overflow-y-auto px-2"><SidebarItem label="Open jobs" icon="lucide-inbox" :route="{ name: 'Jobs' }" /></div>
          <SidebarCollapseToggle />
        </Sidebar>
      </template>
      <router-view />
    </DesktopShell>
  </div>
</FrappeUIProvider>

<!-- a routed page: PageHeader teleports into the shell's header; the body scrolls in the shell -->
<PageHeader><PageHeaderTitle title="Jobs" /><Button variant="solid" label="New job" /></PageHeader>
<div class="p-5">…</div>
```

Frappe v16's `@framework/ui` (link fields, form layout, filters, timeline) sits on frappe-ui: setup-and-tokens.md §16.

## FrappeUIProvider

The app root, no props, no wrapper element: mounts `<ToastProvider />` and `<Dialogs />`, and wraps them in an internal Reka `ConfigProvider` whose `dir` follows `<html dir>` (right-to-left layout of Tabs, menus, sliders).
Gotchas: an app with its own `ConfigProvider` must pass `:dir` itself (Reka defaults to `ltr`). No `TooltipProvider` or portal target. Don't also mount `ToastProvider` (double toasts) or `Dialogs`.

## DesktopShell

Rail + sidebar + header target + scrolling content. Props: `scroll` (`true`: content scrolls as one page in a ScrollArea), `navSide` (`'left'`; `'right'` mirrors rail and sidebar, DOM order unchanged). Slots `#rail`, `#sidebar`, `#default`.

Gotchas
- Root is `flex h-full`: its parent needs a height (`h-screen`), or nothing scrolls.
- The page column is a `<main>`: no second `<main>` inside a page.
- `scroll=true`: the slot sits in an auto-height div — `h-full` on a page root does not fill, and horizontal overflow is clipped. Split views, boards, full-height panes: `:scroll="false"` and let panes own `overflow-y-auto`. Then `useShellScrolled()` stays false and `ListRows virtual` needs its own scroller.

## MobileShell

`fixed inset-0` column, header target, native scroll, bottom nav. No props; slots `#default`, `#nav`. Safe-area padding in a standalone PWA. Swap shells with `v-if` on a breakpoint. Sets `--toast-offset-bottom` to the nav height.

## MobileNav / MobileNavItem

`MobileNav`: equal-width grid. `MobileNavItem`: `label` (req), `icon`, `route`, `href`, `active` (default: current-route match); emits `click`; slot `#default {active}` replaces the icon.
Gotchas: tapping the current route's item scrolls to top instead of navigating. Current = same route **name** (child routes are not). `href` keeps only relative, `http(s)`, `mailto`, `tel`.

## Sidebar family

Composed, not config-driven: `Sidebar` gives width and collapse; you lay out header, scroll region, footer. `import { Sidebar, SidebarHeader, SidebarItem, SidebarLabel, SidebarSection, SidebarCard, SidebarCollapseToggle } from 'frappe-ui'`.

| Part | Props | Slots / events |
|---|---|---|
| `Sidebar` | `v-model:collapsed` (`null` = auto), `collapsible=true`, `width='15rem'`, `collapsedWidth='3rem'`, `ariaLabel='Main'` | default |
| `SidebarHeader` | `title` (req), `subtitle?`, `logo?`, `showLogo=true`, `menuItems?` (Dropdown options) | `#prefix` |
| `SidebarItem` | `label?`, `icon?` (lucide / emoji / Component), `suffix?`, `route?`, `href?`, `active?`, `accessKey?`, `onClick?` | `#prefix`, `#default`, `#suffix` (sibling of the link: safe for a Dropdown) |
| `SidebarLabel` | `divider?` | default |
| `SidebarSection` | `label?`, `collapsible?`, `v-model:collapsed` | default |
| `SidebarCard` | `title?`, `description?`, `theme='gray'`, `icon?`, `action?`, `dismissible=false` | `#prefix`, `#title`, `#description`, `#actions {dismiss}`; `dismiss` |
| `SidebarCollapseToggle` | — (inside `Sidebar`) | |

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

## SidebarRail / SidebarRailItem

The narrow 50px icon column. `SidebarRail`: no props, no scroll, wraps items in `TooltipProvider :hover-delay="0"`.

| `SidebarRailItem` prop | Default | Notes |
|---|---|---|
| `label` (req) | — | tooltip + accessible name |
| `description` | — | 2nd tooltip line |
| `icon`, `route`, `href`, `active` | | |
| `badge` / `badgeStyle` | `0` / `'count'` | `'dot'`; count caps at 99+ |
| `variant` | **`'subtle'`** | filled tile (avatars, workspaces); `'ghost'` for icon shortcuts |

Gotchas: icon shortcuts need `variant="ghost"`. The badge pill sits 8px above the item and clips with it: leave 8px padding above the first item of a scrolling rail. aria-label folds the count in ("Inbox, 3 unread").

## PageHeader family

The header strip of a page; teleports into the shell's `PageHeaderTarget`.

| Part | Props | Slots |
|---|---|---|
| `PageHeader` | — (no `title`) | default: one row, `justify-between`, min-h 48px |
| `PageHeaderTitle` | `title?` | default |
| `PageHeaderMobile` | `title?` (centered h1, 52px) | `#prefix`, default, `#suffix` |
| `PageHeaderMobileTitle` | `title?` | `#prefix`, default |
| `PageHeaderBackButton` | `fallbackRoute?`, `label='Back'` | |
| `PageHeaderBase` / `PageHeaderTarget` | unstyled `<header>` / rendered by the shells | |

```vue
<PageHeaderMobile>
  <template #prefix><PageHeaderBackButton :fallback-route="{ name: 'Jobs' }" /></template>
  <PageHeaderMobileTitle :title="job.title" />
</PageHeaderMobile>
```

Gotchas
- Target: nearest shell → latest mounted target → renders in place.
- A click on empty header area scrolls the page to top; add `data-no-scroll-top` to custom clickable bits.
- `PageHeaderBackButton` without `fallbackRoute` calls `router.back()` — on a cold deep link that leaves the app. Always give a fallback.

## Breadcrumbs

Prop `items: { label (req), route?, href?, onClick?(e) }[]`; slots `#prefix`, `#suffix {item}`. `route` → router-link, `href` → `<a>`, neither → `<button>`. The last crumb gets `aria-current="page"`.
```vue
<Breadcrumbs :items="[{ label: 'Jobs', route: { name: 'Jobs' } }, { label: job.title }]" />
```
Gotchas: on overflow with >2 items, all but the last two go into a "…" menu labelled «Show hidden pages» (English); there a `route` item navigates without its `onClick`. `href` keeps only safe schemes. No `<nav>` landmark: wrap it yourself.

## Tabs (Tabs, TabList, TabTrigger, TabPanel)

Switching panels or routed pages. A value → TabButtons. **NPM2: never to switch views of records** (list or board, table or cards): those are the kit's `CollectionPage` and `DataTable` views and modes (founding rule 30). There is no `TabContent`.

| Part | Props | Slots |
|---|---|---|
| `Tabs` | `v-model`, `vertical`, `dir?`; shorthand only: `tabs?: TabItem[]`, `variant`, `size`, `edge` | default, or shorthand `#tab-prefix/-label/-suffix {tab, active, disabled}`, `#tab-panel {tab}` |
| `TabList` | `variant` (`'underline'`\|`'subtle'`\|`'ghost'`\|`'browser-tab'`), `size` (`'sm'`\|`'md'`), `edge` | default |
| `TabTrigger` | `value` (req), `label?`, `icon?` (icon-only), `iconLeft?`, `disabled?`, `route?` | `#prefix`, default, `#suffix` `{active, disabled}` |
| `TabPanel` | `value` (req) | default |

`TabItem` = `{ value, label?, icon?, iconLeft?, disabled?, route?, condition?(), data? }`.

```vue
<Tabs v-model="tab">
  <TabList><TabTrigger value="details" label="Details" /><TabTrigger value="welds" label="Welds" /></TabList>
  <TabPanel value="details">…</TabPanel><TabPanel value="welds">…</TabPanel>
</Tabs>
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

A segmented control (radio group) choosing **one value** from a few: period, theme, unit, density. **NPM2: never** to change how records are seen (`kit-rules.spec.ts` fails on two views offered by a page; founding rule 30), never to switch panels (Tabs).

| Prop | Default | Notes |
|---|---|---|
| `options` | — | `{ value, label (req), icon?, iconLeft?, disabled?, route?, href?, onClick? }[]` |
| `v-model` | internal | |
| `variant` | **`'subtle'`** | as Tabs |
| `size` | `'sm'` | |
| `vertical`, `edge`, `fluid` (equal widths) | `false`, `'start'`, `false` | |

```vue
<TabButtons v-model="period" :options="[{ value: 'day', label: __('Day') }, { value: 'week', label: __('Week') }]" />
```
Gotchas: any `icon` hides the label; `href` opens a new tab.

## Tree

Nested rows that open/close, optional drag-and-drop. `import { Tree, type TreeNode, type DropInfo } from 'frappe-ui'`.

| Prop | Default | Notes |
|---|---|---|
| `nodes` (req) | — | `{ label?, children?, …any }[]` |
| `nodeKey` | **`'key'`** | Frappe docs: `node-key="name"` |
| `v-model:expanded` | `[]` | open keys; a node's own `expanded` is ignored |
| `draggable` / `move(ctx)` | `false` / — | `move({ node, target, position }) → boolean` |
| `guides` | `'connectors'` | `'lines'`, `'none'` |
| `disabled` | `false` | blocks expand and drag |

Emits `update:expanded`, `drag-start(node)`, `drag-end(DropInfo | null)` — `{ node, from, to, position: 'before'|'inside'|'after', oldIndex, newIndex }` (`from`/`to` parent keys, `null` at root). Slots `#item` `{node, level, expanded, hasChildren, focused, disabled, toggle}`, `#item-prefix`, `#item-label`, `#item-suffix`, `#empty`. Exposed `expand`, `collapse`, `toggle`, `expandAll`, `collapseAll`. CSS: `--tree-row-height` (32px), `--tree-indent` (24px); `li[data-slot=item]` with `data-state`, `data-level`…, `div[data-slot=row]`, `button[data-slot=toggle]` — style from the tree's `class` (`[&_[data-slot=row]]:h-9`).

```vue
<Tree :nodes="assemblies" node-key="name" v-model:expanded="open" draggable
      :move="({ target }) => Array.isArray(target.children)" @drag-end="onMove">
  <template #item-suffix="{ node }"><Badge :label="node.qty" /></template>
</Tree>
```

Gotchas
- The tree never mutates `nodes`: apply the drop to your data in `@drag-end`.
- A click anywhere on a row toggles it; no select event or selected state. `#item` keeps the click-toggle: call `toggle` only from a `.stop` handler.
- `children: []` is a leaf. For lazy loading give unloaded parents a placeholder child, or `expand(key)` before the children arrive.
- **Keyboard inside a row**: the tree's keydown handler gets every key from descendants — Enter/Space toggle the *focused row* (not the control's), arrows/Home/End are prevented, letters run typeahead. Interactive slot content needs `@click.stop` and `@keydown.stop`; inside a Dialog let Escape through (`@keydown="(e) => e.key !== 'Escape' && e.stopPropagation()"`).
- The tree is `select-none`: add `select-text` on values people copy.
- The drag label uses the removed `text-ink-white`: with `draggable`, add `.frappe-tree-drag-label { color: var(--ink-base) }` to the app CSS (Tree.vue:39).
- Drop zones: top 25% before, bottom 25% after, middle inside.
- **Columns**: `Tree` has none. Put fixed-width cells in `#item-suffix` (`w-20 shrink-0 text-right tabular-nums`) so they line up across levels; a header above is visual only, so add the column name as `sr-only` text in each cell. For editing many values per row, a `frappe-ui/list` table with indented first cells serves better.

## ScrollArea

Overlay scrollbars. Props `orientation` (`'vertical'`\|`'horizontal'`\|`'both'`), `scrollHideDelay=600`, `viewportClass?`. Exposed `viewportElement`.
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

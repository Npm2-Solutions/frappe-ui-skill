# Display components and icons — frappe-ui 1.3.0

**Contents**
- [0. Theme, size and variant values](#0-theme-size-and-variant-values)
- [1. Icons](#1-icons)
- [2. Alert](#2-alert)
- [3. Avatar](#3-avatar)
- [4. Badge](#4-badge)
- [5. Breadcrumbs](#5-breadcrumbs)
- [6. Divider](#6-divider)
- [7. Progress](#7-progress)
- [8. Skeleton](#8-skeleton)
- [9. Spinner / LoadingIndicator](#9-spinner--loadingindicator)
- [10. LoadingText](#10-loadingtext)
- [11. KeyboardShortcut](#11-keyboardshortcut)
- [12. ItemListRow](#12-itemlistrow)

Components that show rather than take input, and how icons work. Read from `src/components/*`, `src/utils/iconString.ts`, `tailwind/`, `vite/`. All import from `frappe-ui`.


## 0. Theme, size and variant values

| Component | `theme` | Default | Unknown value |
|---|---|---|---|
| Button | `gray` `blue` `green` `red` | `gray` | renders unstyled |
| Badge | `gray` `blue` `green` `amber` `red` `violet` | `gray` | `gray` + dev warning |
| Alert | `gray` `blue` `green` `amber` `red` | `gray` | no icon, no tint |
| Avatar | `gray` `blue` `green` `amber` `red` `violet` (letter only) | `gray` | no color |
| Spinner | `gray` `red`, unset = `currentColor` | unset | |

| Component | `size` | `variant` |
|---|---|---|
| Badge | `sm` h-4 · `md` h-5 (default) · `lg` h-6 | `solid` · `subtle` (default) · `outline` · `ghost` |
| Avatar | `xs` 16 · `sm` 20 · `md` 24 (default) · `lg` 28 · `xl` 32 · `2xl` 40 · `3xl` 46px | `shape`: `circle` · `square` |
| Spinner | `xs` 12 · `sm` 14 · `md` 16 · `lg` 20px, unset = by class | |
| Progress | `sm` 2px (default) · `md` 4 · `lg` 8 · `xl` 12 | |
| ItemListRow | `xs`·`sm`(default)·`md`·`lg` (24/28/32/40px) | |

## 1. Icons

**Class icons (canonical).** `<span class="lucide-circle-check size-4 text-ink-green-5" aria-hidden="true" />`. Every `lucide-static` icon is a class (kebab-case file name: `lucide-plus`, `lucide-ellipsis`, `lucide-circle-help`), drawn as a `currentColor` mask, 1em by default, stroke 1.5; `size-*`/`text-*` always win. Not applied to `<svg>`. Needs the preset with its `content` spread (setup-and-tokens.md §4).
- **Only class names written literally in scanned files get CSS**: `` `lucide-${name}` `` or a name stored in a DocType renders empty unless the full string appears in source or a `safelist`.
- An unknown name (including brand icons removed in lucide v1) emits no CSS: the span is silently empty.

**`icon` props** take a `'lucide-*'` string or a Vue component (`src/utils/iconString.ts`):

| Value | `Icon` | Select/Combobox `option.icon` | Button icons | Alert `icon` |
|---|---|---|---|---|
| `'lucide-x'` | span | span, `size-4 text-ink-gray-6` | span, sized per button | span, theme color |
| emoji `'🚀'` | text | text | **nothing**, no warning | nothing |
| bare `'plus'` / feather names | nothing + dev warning | nothing, **silent** | nothing + warning | nothing + warning |
| Component | rendered | rendered | rendered | rendered |
| `{ name, theme }` (removed) | empty | empty | empty | empty (only `Dialog` warns) |

Switch uses the string as a class without checking. Alert's `icon` also takes `true` (auto glyph) and `false` (none).

**`Icon` component** — one icon that may be a lucide name, an emoji or a component (e.g. user-picked). Props `icon` (`string | Component | null`), `name` (alias). Always `aria-hidden`; class/style go on the rendered element.
```vue
<Icon :icon="space.icon" class="size-4 text-ink-gray-6" />   <!-- 'lucide-folder' or '📁' -->
```
Gotchas: `icon=""` or `null` renders nothing (only `undefined` falls back to `name`). No size/color props. An icon-only link or button needs its own `aria-label`.

**`~icons/lucide/*` and `<LucideX />`** — real inline `<svg>` components; **off by default**: `frappeui({ lucideIcons: true })` (or `{ componentGlobs }`).
```vue
<script setup>import LucidePlus from '~icons/lucide/plus'</script>
<template><LucideArrowRight class="size-4" /><Button :icon-left="LucidePlus" label="Add" /></template>
```
- Renders `<svg width="24" height="24" stroke-width="1.5">`: size it with a class.
- Resolver only (no auto-import): `frappe-ui/vite/lucideIconsPlugin`.
- A missing name renders a "circle-help" placeholder with `data-lucide-missing` and a build warning.

**Other sources**: `frappe-ui/icons` has 8 Frappe SVG components (`CircleCheckIcon`, `HelpIcon`, `LightningIcon`…). `experimental/SpriteIcons` is scheduled for removal.

## 2. Alert

An inline status message with optional actions (transient → `toast`; field error → the input's `error`).

| Prop | Default | Notes |
|---|---|---|
| `title` | — | |
| `description` | — | switches to the banner layout |
| `theme` | `'gray'` | `gray`, `blue`, `green`, `amber`, `red` |
| `icon` | auto | `true`/unset auto glyph, `false` none, `lucide-*`, Component |
| `primaryAction` | — | `ButtonProps & { onClick({ dismiss }) }` |
| `secondaryAction` | — | forces banner; warns without a primary |
| `dismissible` | `false` | × button |

Emits `dismiss`. Slots `prefix`, `title`, `description`, `actions({ dismiss })`. Root: `data-layout="row"|"banner"`.

```vue
<Alert v-if="!hidden" theme="amber" title="Drawing revision pending" description="Rev C is waiting for approval."
  dismissible @dismiss="hidden = true" :primary-action="{ label: 'Review', onClick: () => router.push(rev.route) }" />
```
Gotchas
- **The container never changes color**: always `bg-surface-gray-1`; the theme tints the icon and the action label only.
- `dismiss` only emits: the parent hides it (`v-if`).
- One-line `row` (h-10) unless a description or a secondary action.
- Role `alert` for red/amber, `status` otherwise. An async `onClick` shows loading and ignores re-clicks.

## 3. Avatar

| Prop | Default | Notes |
|---|---|---|
| `image` | — | URL |
| `label` | — | alt text and fallback letter |
| `size` | `'md'` | table §0 |
| `shape` | `'circle'` | `'square'` |
| `theme` | `'gray'` | colors the letter only |

Slots: `default` (replaces the letter), `indicator` (corner dot with a cut ring).
```vue
<Avatar :image="user.user_image" :label="user.full_name" size="lg" />
```
Gotchas
- The fallback is **the first character** of `label`: pass the full name.
- A failed image is never retried: a new `image` URL still shows the letter. Add `:key="image"`.
- An unprefixed `size-*`/`w-*`/`h-*` class replaces the box size.
- The letter has `role="img"` + `aria-label` = `label`; when the name is written beside it, add `aria-hidden="true"`.

## 4. Badge

A short status or count label; not clickable. Props `theme`, `size`, `variant` (§0), `label: string | number`. Slots `prefix`, `default`, `suffix`.
```vue
<Badge :theme="{ Open: 'blue', Closed: 'green', Blocked: 'red' }[job.status]" :label="job.status" />
```
Gotchas: no `icon` prop — `#prefix`/`#suffix` boxes are `size-2.5` (`size-3` at lg): give the icon `size-full`. It is a `<span>`, `whitespace-nowrap`; a `max-w-*` truncates the label silently — keep the whole word in a `title` or Tooltip.

## 5. Breadcrumbs

See navigation.md «Breadcrumbs». It requires vue-router (`useRouter()`); give in-app crumbs a `route` (an `href` folded into the «…» menu does a full page load); wrap it in `<nav aria-label="Breadcrumb">`.

## 6. Divider

Props `orientation` (`'horizontal'`), `align` (`'center'`, with `action` only), `flexItem` (`self-stretch` in a flex row), `action` (`ButtonProps & { label, onClick }`, outline sm). No slots. A plain divider is an `<hr>`. A vertical one is `h-full` of its own box: in a flex row of mixed heights add `flex-item`.

## 7. Progress

Props: `value` (**0–100 percent**, required), `size` (`'sm'`), `label` (accessible name), `hint` (shows `value%`), `intervals` (segments). Slot `hint`.
```vue
<Progress :value="Math.round(done / total * 100)" label="Welds inspected" hint size="md" />
```
Gotchas: max fixed at 100 — convert counts. The hint prints raw `value` (unrounded, unclamped). Always gray-10, no theme. `hint` is text, not a tooltip.

## 8. Skeleton

No props, no slots: shape it with classes, `<Skeleton class="h-4 w-48 rounded-4" />` (bare `rounded` has no CSS) or `size-8 rounded-full`. It is `aria-hidden`: put `aria-busy="true"` on the loading region.

## 9. Spinner / LoadingIndicator

`LoadingIndicator` is the old name. Props `size` (§0), `theme`, `track` (faint ring), `label` (`'Loading'`): an `<svg role="status" aria-label>`; `label=""` makes it decorative.
Gotchas: a valid `size` sets inline width/height that beats `size-*` — leave it out to size by class. Unset `theme` follows `text-*`. The default name is English: pass `label` translated, or `""` when visible text says it.

## 10. LoadingText

Prop `text` (`'Loading...'`): a 12px silent Spinner + text, wrapper `role="status"`. Pass `text` translated.

## 11. KeyboardShortcut

**Shows** a combo as text or chips (to **bind** one: navigation.md «useKeyboardShortcut», same key names).

| Prop | Default | Notes |
|---|---|---|
| `combo` | — | `'Mod+Shift+K'` |
| `bg` | — | `<kbd>` chips |
| `showPlus` | `'auto'` | |
| `altCombos` | `[]` | shown after `/` |
| `useIcons` | `true` | arrows, Enter, Backspace, Delete as icons |

```vue
<KeyboardShortcut combo="Mod+K" bg />
```
Gotchas: `cmd`, `meta`, `esc`, a bare `/`, or a key before a modifier still draw but warn, and would never fire in `useKeyboardShortcut`. Root is `role="img"` with `aria-label="Shortcut …"`. Default slot shows only without `combo`.

## 12. ItemListRow

A custom menu/list row matching Dropdown, Select, Combobox rows. Props `as` (`'div'`), `size`, `active`, `selected`, `disabled`. Slots `default`, `label`, `prefix`, `suffix`. Root `data-slot="item-list-row"`, `data-state`.
```vue
<ItemListRow v-for="s in statuses" :key="s" as="button" type="button" :selected="s === current" @click="current = s">{{ s }}</ItemListRow>
```
Gotchas
- **No hover of its own** (menus supply it): standalone, add `hover:bg-surface-gray-2` and keep the focus ring.
- `disabled` only mutes: it does not stop clicks (sets `aria-disabled`).
- `active` and `selected` look the same; you drive both. No role: add `role="option"` + `aria-selected` in a listbox.

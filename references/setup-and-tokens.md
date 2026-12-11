# Setup, Vite plugins, Tailwind preset and design tokens (frappe-ui 1.3.0)

**Contents**
- [1. Package entries (package.json exports)](#1-package-entries-packagejson-exports)
- [2. Wiring an app](#2-wiring-an-app)
- [3. Vite plugin frappe-ui/vite](#3-vite-plugin-frappe-uivite)
- [4. Tailwind preset frappe-ui/tailwind](#4-tailwind-preset-frappe-uitailwind)
- [5. Color tokens](#5-color-tokens)
- [6. Typography](#6-typography)
- [7. Radius](#7-radius)
- [8. Shadows / elevation](#8-shadows--elevation)
- [9. Focus ring](#9-focus-ring)
- [10. Spacing, sizing, screens, misc](#10-spacing-sizing-screens-misc)
- [11. Icon classes lucide-](#11-icon-classes-lucide-)
- [12. Dark mode](#12-dark-mode)
- [13. Fonts and style.css](#13-fonts-and-stylecss)
- [14. frappe-ui/tailwind/tokens](#14-frappe-uitailwindtokens)
- [15. Gotchas (ranked)](#15-gotchas-ranked)
- [Dates: dayjs, dayjsLocal, dayjsSystem (src/utils/dayjs.ts)](#dates-dayjs-dayjslocal-dayjssystem-srcutilsdayjsts)
- [16. Tests, type-check, formatting, symlinked apps, @framework/ui](#16-tests-type-check-formatting-symlinked-apps-frameworkui)

How a frappe-ui app is wired, and every token the preset defines. Source: `package.json`, `vite/*.js`, `tailwind/{preset,plugin,tokens,colorPalette,content,iconPackPlugin}.js`, `src/style.css`, `src/composables/useColorScheme.ts`.


## 1. Package entries (`package.json` `exports`)

| Import | Contents |
|---|---|
| `frappe-ui` | components, data composables, `dialog`, `toast`, `useColorScheme`, directives, `dayjs`, `upload` |
| `frappe-ui/experimental` | parked/unstable parts, one barrel (editors.md §9) |
| `frappe-ui/experimental/openui` | components described for OpenUI Lang; needs optional peers `@openuidev/vue-lang`, `zod` (editors.md §9) |
| `frappe-ui/editor` · `/code-editor` · `/list` · `/charts` | TipTap editor · CodeMirror · composable List family · ECharts; each imports its own CSS |
| `frappe-ui/icons` | 8 Frappe SVG icon components |
| `frappe-ui/tailwind` | default = preset; named `content` globs |
| `frappe-ui/tailwind/tokens` | tokens as plain data, loadable in Node (§14) |
| `frappe-ui/vite` | the Vite plugin (+ `lucideIcons`, `lucideIconsPlugin`, `barrelImports`, `codeLanguages`) |
| `frappe-ui/vitepress` | docs theme — UNSTABLE, "do not import from product apps" (`vitepress/index.ts:12-14`) |
| `frappe-ui/style.css` | Tailwind directives + Inter font + 2 rules (§13) |
| `frappe-ui/tsconfig.base.json` | `moduleResolution: bundler`, `strict`, `noEmit` |

- The package ships TS/Vue source (no `dist`); your Vite build compiles it.
- Only these paths import. Internal helpers (`utils/document.ts`, `utils/invalidBorder.ts`, `utils/weekdays.ts`, `DatePicker/naturalDate.ts`…) are not reachable: copy a pattern (MIT) when you need it.
- Peers: `vue >=3.5`, `tailwindcss >=3.4.2 <4`, `vite >=5`, `vue-router ^4.1.6`; the `@codemirror/lang-*` are optional. `tippy.js` and `@tiptap/starter-kit` are not dependencies: declare them if the app imports them. `lucide-static ^1.33.0`: check an icon class exists.

## 2. Wiring an app

```js
// vite.config.js
import frappeui from 'frappe-ui/vite'
export default defineConfig({ plugins: [frappeui({ frontendRoute: '/myapp' }), vue()] })
// tailwind.config.js
import preset, { content } from 'frappe-ui/tailwind'
export default { presets: [preset], content: [...content, './index.html', './src/**/*.{vue,js,ts}'] }
```
```ts
// src/index.css:  @import 'frappe-ui/style.css';   (already holds @tailwind base/components/utilities)
// src/main.ts
import { FrappeUI, setConfig } from 'frappe-ui'
import { resourceFetcher } from './utils/api'   // NPM2's: frappeRequest with the session check; elsewhere frappeRequest
setConfig('resourceFetcher', resourceFetcher) // only for v1 createResource & co (data.md §9)
createApp(App).use(FrappeUI).mount('#app')   // FrappeUI options: { resources?: boolean } only
```
```vue
<!-- App.vue: FrappeUIProvider mounts the Toaster and <Dialogs/> -->
<script setup>
import { FrappeUIProvider, useColorScheme } from 'frappe-ui'
useColorScheme() // first call applies the saved/system scheme to <html data-theme>
</script>
<template><FrappeUIProvider><RouterView /></FrappeUIProvider></template>
```
`style.css` sets no page background or text color: put `bg-surface-base text-ink-gray-9` on your root (as the docs theme does, `vitepress/css/style.css:41-44`). Tests, type-check, Prettier, symlinked apps: §16.

## 3. Vite plugin `frappe-ui/vite`

`frappeui(options)` returns an array of plugins (`vite/index.js:11-115`).

| Option | Default | What it does |
|---|---|---|
| `frontendRoute` | — | e.g. `'/myapp'`: infers `buildConfig.indexHtmlPath = ../<app>/www/<route>.html`, defines `__FRONTEND_ROUTE__`, prints site URLs |
| `frappeProxy` | `true` | dev proxy to Frappe; `{ port?, source? }`; `source` default `'^/(desk\|app\|login\|api\|assets\|files\|private)'` |
| `buildConfig` | `true` | `{ outDir?, baseUrl?, indexHtmlPath?, emptyOutDir?, sourcemap? }`; `outDir` = `<app>/public/frontend`, `base` = `/assets/<app>/frontend/`, `sourcemap` **false** (README says true; code wins) |
| `jinjaBootData` | `true` | builds only: injects `window[key] = boot[key]` from Frappe's `boot` before `</body>` |
| `barrelImports` | `true` | dev, linked frappe-ui only: rewrites `from 'frappe-ui'` to deep imports |
| `codeLanguages` | `true` | stubs uninstalled `@codemirror/lang-*` so the build passes |
| `lucideIcons` | **`false`** | auto-import `<LucideArrowRight />` and `~icons/lucide/<name>` |
| `frappeTypes` | `false` | `{ input: { app_name: ['doctype_folder', …] }, output? = 'src/types/doctypes.ts' }` |

- **Proxy** (`frappeProxy.js:16-41`): Frappe port = `FRAPPE_WEB_SERVER_PORT`, else `webserver_port`, else 8000; Vite port = `8080 + (port − 8000)`. It routes by `Host`: open `http://<site-name>:<vite-port>`, not `127.0.0.1`.
- **Build** throws without `indexHtmlPath` (`buildConfig.js:54-58`). Inference walks up to a dir with `apps/` and `sites/`, else `FRAPPE_BENCH_PATH` — a symlinked app finds none (§16).
- **Types** run only under `vite` dev. `input` values are doctype **folder** names (`'sales_order'`). `Check` → `0 | 1`, `Select` → union, `Table` → `Child[]`, non-`reqd` optional. `frappeTypes: true` alone does nothing.
- **Boot data**: in dev nothing is injected, so `window.csrf_token` is unset.

## 4. Tailwind preset `frappe-ui/tailwind`

- **Replaces** (not extends) `colors`, `fontSize`, `screens`, `borderRadius`, `boxShadow`: stock `rounded-lg`, `shadow-inner`, `2xl:`, 16px `text-base` do not exist.
- `darkMode: ['selector', '[data-theme="dark"]']`; `hoverOnlyWhenSupported`: `hover:` applies only with a fine pointer. Safelist `prose`, `prose-v3`.
- Plugins: `@tailwindcss/forms`, `@tailwindcss/typography`, theme plugin, `lucide-*` icon plugin.
- Base: light/dark CSS variables, `html { font-family: InterVar }`, global `:focus-visible` outline, `p` line-height 1.5 outside prose, chevron on `<select>`.
- Components: `.form-input/.form-textarea/.form-select` (h-7, `rounded-4`, `bg-surface-gray-2`, `text-base`), `.form-checkbox`, `text-<size>-<weight>`, `.focus-ring*`.
- `truncate` = `overflow-x: clip; text-overflow: ellipsis; white-space: nowrap; min-width: 0`. It does **not** clip vertically: add `overflow-hidden` to cut extra lines (`plugin.js:208-215`).
- `content`: Tailwind v3 does **not** merge a preset's `content` — spread it into yours or frappe-ui's classes are purged.

## 5. Color tokens

Espresso 2.0 tokens (the design intent in [espresso.md](espresso.md)). Each is a CSS variable `--<category>-<name>` that flips under `[data-theme="dark"]`: no `dark:` needed. Opacity modifiers work (`bg-surface-gray-2/50`).

| Category | Utilities (`plugin.js:277-313`) | Names |
|---|---|---|
| `surface` | `bg-`, `fill-`, gradient stops | `base`, `gray-1…10`, `sidebar`, `elevation-1…3`, `{red,blue,green,amber,violet,yellow,orange,teal,cyan,purple,pink}-1…10` |
| `surface-alpha` | `bg-`, gradients | `base`, `gray-1…10`, `sidebar`, `elevation-1…3` |
| `ink` | `text-`, `fill-`, `stroke-`, `placeholder-` | `base`, `gray-1…9`, `{11 hues}-1…9`, `blue-link` |
| `outline` | `border-`, `ring-`, `divide-` | `base`, `gray-1…9`, `{11 hues}-1…10`, `elevation-1…2` |
| `outline-alpha` | `border-`, `ring-`, `divide-` | `base`, `gray-1…9`, `elevation-1…2` |

There is no `text-surface-*`, `bg-ink-*`, `bg-outline-*`. Plain `border` = `outline-gray-1`.

| Token | Light | Dark | Typical use |
|---|---|---|---|
| `surface-base` | white | gray-950 | page / card |
| `surface-gray-1…3` | gray-50/100/200 | gray-900/700/600 | subtle fills, inputs (`2`), hover (`3`) |
| `surface-gray-7…10` | gray-600…900 | gray-300…50 | solid gray Button (`10`), tooltip |
| `surface-sidebar` | gray-50 | transparent | sidebar |
| `surface-elevation-1/2/3` | white | gray-900/800/600 | 1 dialog · 2 popover, menu, chart card · 3 selected item, tab |
| `ink-gray-9` / `8…5` / `4…1` | gray-950 / 900…600 / 500…200 | gray-50 / 100…400 / 400…800 | strongest / body → secondary / muted, placeholder, disabled |
| `ink-base` | **white** | gray-950 | text on a solid fill |
| `outline-gray-1…4` | gray-200…500 | gray-800…450 | borders, light → strong |
| `outline-elevation-1/2` | gray-200 | gray-700/600 | border of raised panels |
| `ink-blue-link` | blue-500 | blue-500 | links |

Chromatic: `surface-<hue>-1…10` (1 palest), `ink-<hue>-1…9`, `outline-<hue>-1…10`; status hues used by the library: red, green, amber, blue, violet.

Primitive ramps (`gray, blue, … × 50…950`, `dark-<family>-*`, `white-overlay-*`, `black-overlay-*`) exist but **do not flip**: `bg-gray-100` stays light in dark mode.

Removed v2 names emit nothing (`migrate-tokens-v2.js:88-131`): `surface-white`→`surface-base`, `surface-menu-bar`→`surface-sidebar`, `surface-cards`→`surface-elevation-1`, `surface-modal`→`surface-elevation-2`, `surface-selected`→`surface-elevation-3`, `ink-white`→`ink-base`, `outline-gray-modals`→`outline-elevation-2`. Chromatic `ink-*` shifted one step down (old `ink-red-2` ≈ new `ink-red-1`).

## 6. Typography

Each size class sets size, line-height, tracking and `font-weight: 420` (`tokens.js:173-193`).

| Class | px | lh | | Class | px | lh |
|---|---|---|---|---|---|---|
| `text-2xs` | 11 | 1.35 | | `text-4xl` | 24 | 1.35 |
| `text-xs` | 12 | 1.35 | | `text-5xl` | 26 | 1.6 |
| `text-sm` | 13 | 1.35 | | `text-6xl` | 28 | 1.6 |
| `text-base` | **14** | 1.35 | | `text-7xl` | 32 | 1.6 |
| `text-md` | 15 | 1.35 | | `text-8xl`…`12xl` | 40/44/48/52/56 | 1.4 |
| `text-lg` | 16 | 1.35 | | | | |
| `text-xl` / `2xl` / `3xl` | 17 / 18 / 20 | 1.35 | | | | |

- `text-p-2xs … text-p-4xl`: same sizes, looser line-height, for multi-line copy.
- `text-<size>-medium|semibold|bold` (and `text-p-…`) are self-contained (size + weight + tracking); prefer them to `text-base font-medium`. No `-black`.
- Weights: regular **420**, medium 500, semibold 600, bold 700. `leading-tighter` = 1.15.
- Prose: `prose`, `prose-sm`, `prose-v3` (editor style: 15px, no paragraph margins), `prose-p-spacing` (restores margins).

## 7. Radius

`rounded-<n>` only, also per side (`rounded-t-4`). Var `--radius-<n>`.

| `0` | `1` | `2` | `3` | `4` | `5` | `6` | `7` | `8` | `9` | `full` | `none` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 4px | 5px | 6px | **8px** | 10px | 12px | 16px | 20px | 100px | 9999px | 0 |

No bare `rounded`, no `rounded-sm/md/lg/xl/2xl`. Old → new: `rounded`→`4`, `sm`→`1`, `md`→`5`, `lg`→`6`, `xl`→`7`, `2xl`→`8`. Library: bordered card `rounded-4`, `lg` controls/toasts/hovered list rows `rounded-5`, popover `rounded-6`, dialog `rounded-7`. Which step for what: design.md §1.8.

## 8. Shadows / elevation

`shadow-none|sm|(base)|md|lg|xl|2xl` → `var(--elevation-<step>)`. No `shadow-inner`. Shadows are light-only and do not change in dark mode: there, lean on `surface-elevation-*` + `outline-elevation-*`. Library patterns:

| Surface | Classes |
|---|---|
| Dialog | `rounded-7 bg-surface-elevation-1 shadow-xl` |
| Popover / menu | `rounded-6 bg-surface-elevation-2 shadow-2xl ring-1 ring-black ring-opacity-5` (`PopoverPanel.vue:60`) |
| Card | `rounded-4 border border-outline-gray-1 bg-surface-elevation-2` (`ChartCard.vue:22`) |
| Selected item | `bg-surface-elevation-3 shadow-sm` |

## 9. Focus ring

Global `:focus-visible { outline: var(--focus-outline-default) }` (2px light, 3px dark). Classes `focus-ring`, `focus-ring-red|green|amber|blue|violet`; remove with `focus-visible:outline-none`. Measured 1.6:1 on `surface-base`; a hand-picked gray is no better (1.7:1): keep the token.

## 10. Spacing, sizing, screens, misc

- Spacing extends Tailwind: every integer `1…128` and half step `0.5…19.5` (0.25rem per step).
- Screens: `sm 640`, `md 768`, `lg 1024`, `xl 1280` only — no `2xl:`. No JS breakpoint helper: use VueUse `useBreakpoints` with the same widths (design.md §2.7); in NPM2 the phone test is `useIsMobile()` (under 640 px).
- `list-gap-<spacing>`, `list-row-px-<spacing>`: CSS vars for `frappe-ui/list`.
- `menu-max-w-<maxWidth step>` (`menu-max-w-80`, `menu-max-w-xs`): cap of a `Dropdown`/`ContextMenu` and submenus (overlays.md «Dropdown»).

## 11. Icon classes `lucide-*`

Every `lucide-static` icon is a class: `<span class="lucide-plus size-4 text-ink-gray-6" />` draws a CSS mask in `currentColor` (1em square, stroke 1.5). Only on non-`svg` elements. Props like `icon-left="lucide-plus"` take these names.
- JIT emits only full strings it finds: `` `lucide-${name}` `` built at runtime renders nothing. Write the full class somewhere scanned, or safelist it.
- An unknown name emits no CSS (`iconPackPlugin.js:81`).

## 12. Dark mode

- Tokens flip on `[data-theme="dark"]`; `dark:` keys on it too. The `.dark` class is not used.
- `useColorScheme()` (singleton, from `frappe-ui`):

| Member | Notes |
|---|---|
| `colorScheme` | `Readonly<Ref<'light'\|'dark'\|'system'>>`, the preference |
| `resolvedColorScheme` | `Readonly<Ref<'light'\|'dark'>>`, what is painted |
| `setColorScheme(s)` | sets `<html data-theme>`, saves `localStorage.theme`, mutes transitions for 2 frames |
| `toggleColorScheme()` | flips what is on screen |

  The first call restores `localStorage.theme` or defaults to `'system'`. Until something calls it, nothing sets `data-theme` and the page is light (`useColorScheme.ts:128-142`).
- `useResolvedColorScheme()`: read-only observer, writes nothing.
- `ThemeSwitcher` is deprecated (in `experimental`): build `Select` + `useColorScheme`.
- Charts re-resolve their colors on a scheme change (charts.md).

## 13. Fonts and `style.css`

`style.css`: Inter (`inter.css`), `@tailwind base/components/utilities`, `.no-transition`, an iOS standalone `min-height` fix. `InterVar`/`Inter`, weights 100–900, covers Latin/Greek/Cyrillic/Hebrew/CJK, General Punctuation (`–`, `’`, `…`, narrow no-break space) and `€`. `font-variation-settings: 'opsz' 24, 'cv11' 1`. Sub-entries (`/editor`, `/code-editor`, `/list`, `/charts`) bring their own CSS.

## 14. `frappe-ui/tailwind/tokens`

Plain data for Node: `colors`, `semanticColors.light|dark[category][name]` (oklch), `radius`, `shadows`, `focusRing`, `fontSize`, `fontWeight`, `fontFamily`, `tracking`, `spacing`, `screens`, `cssVariables.light|dark`. Additive-only until 2.0.

## 15. Gotchas (ranked)

1. Old names emit nothing: `rounded-lg`, `rounded`, `shadow-inner`, `2xl:`, `bg-surface-white`, `bg-surface-cards`, `text-ink-white`, `border-outline-gray-modals` (§5, §7).
2. `text-base` is 14px, `text-lg` 16px; body copy is `text-base`/`text-p-base`.
3. Category ↔ utility is fixed: `bg-surface-*`, `text-ink-*`, `border-outline-*`.
4. Primitive ramps (`bg-gray-100`, `text-red-600`) do not flip in dark mode.
5. The preset's `content` is ignored by Tailwind v3: spread it (`preset.js:7-11`).
6. Dynamic `lucide-${x}` classes are not generated (§11).
7. Nothing sets `data-theme` until `useColorScheme()` runs.
8. Shadows are light-only.
9. Vite dev: open `http://<site>:<vite-port>`; `window.csrf_token` exists only in Frappe-rendered builds (`jinjaBootData.js:5`).
10. `frappeTypes.input` takes doctype folder names, dev only.
11. `truncate` clips only horizontally: add `overflow-hidden` to cut a second line.

## Dates: `dayjs`, `dayjsLocal`, `dayjsSystem` (`src/utils/dayjs.ts`)

`import { dayjs, dayjsLocal, type Dayjs } from 'frappe-ui'`. `dayjs` comes with the plugins already extended (relativeTime, localizedFormat, utc, timezone, customParseFormat…, `dayjs.ts:20-28`): use it, never a second dayjs import. **NPM2**: a date a person reads goes through the kit (`formatDate`, `formatDateTime`, `formatRelative`; `pickerFormat()` on date fields), never `format('LL')` (founding rule 6).

| Function | Reads | Answers |
|---|---|---|
| `dayjsLocal(s?)` | `s` in the server's zone (`setConfig('systemTimezone')`) | the instant in the viewer's zone (`localTimezone`, else browser) — for showing |
| `dayjsSystem(s?)` | `s` in the viewer's zone | the instant in the server's zone — for sending (not exported; `DateTimePicker` uses it) |

Gotcha: with no `systemTimezone` both are plain `dayjs(s)`, no conversion (`dayjs.ts:38,48`). Call `setConfig('systemTimezone', <site zone>)` at boot.

## 16. Tests, type-check, formatting, symlinked apps, `@framework/ui`

**Vitest.** `import … from 'frappe-ui'` fails in Node: `resources/plugin.js:2` imports `'./resources'` without an extension («Cannot find module …/src/resources/resources»). Mock it (`vi.mock('frappe-ui', () => ({ call: vi.fn(), toast: { success: vi.fn(), error: vi.fn() } }))`), or inline it:
```ts
// vite.config.ts (with the Vue plugin in the same config)
test: { environment: 'jsdom', server: { deps: { inline: ['frappe-ui'] } } }
```

**vue-tsc and `frappe-ui/experimental`.** The barrel type-checks whole; `experimental/ListView/index.ts:2-24` has `@ts-expect-error` lines that become `TS2578 Unused '@ts-expect-error'` when the app declares `declare module '*.vue'`. Drop the shim, or point the subpath at the folder you use (type-checker only):
```jsonc
"paths": { "frappe-ui/experimental": ["node_modules/frappe-ui/experimental/CommandPalette/index.ts"] }
```

**Symlinked app.** `vite build` throws «indexHtmlPath is required» (§3). Pass all three, or set `FRAPPE_BENCH_PATH` (also needed by the proxy port and `frappeTypes`):
```js
frappeui({ frontendRoute: '/myapp', buildConfig: {
  outDir: '../myapp/public/frontend', indexHtmlPath: '../myapp/www/myapp.html', baseUrl: '/assets/myapp/frontend/' } })
```

**Prettier.** A new Frappe app's `.editorconfig` sets tabs, size 4, width 99 for `*.js,*.vue,*.css`; Prettier reads it. Set `"useTabs": false, "tabWidth": 2` in `.prettierrc` (it wins), or add a `[frontend/**]` section.

**`@framework/ui` (Frappe v16).** Frappe's shared Vue package in `apps/frappe/ui` (not on npm): `"@framework/ui": "link:../../frappe/ui"`, then:
- `frappeui({ lucideIcons: true })`: its components import `~icons/lucide/*`.
- `frameworkUI()` from `@framework/ui/vite` beside `frappeui()` (dedupes `vue`, `frappe-ui`, `reka-ui`…).
- Import the root or a named subpath (`/FormLayout`, `/fields`, `/ListView`); `./*` maps to `./src/*` with no index resolution, so a folder path does not resolve.
- Its source fails a `strict` vue-tsc: map `@framework/ui` and `@framework/ui/*` in `paths` to a hand-written `.d.ts`.

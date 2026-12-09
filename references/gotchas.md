# frappe-ui gotchas that fail silently

Paths, pieces, live pages and decisions are NPM2's boilerplate's ([npm2-frappe-boilerplate](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate)).

**Contents**
- [Data](#data)
- [Styling](#styling)
- [Overlays and menus](#overlays-and-menus)
- [Inputs](#inputs)
- [Lists, trees, navigation](#lists-trees-navigation)
- [Slots](#slots)
- [Accessibility](#accessibility)
- [Words frappe-ui writes in English](#words-frappe-ui-writes-in-english)
- [Frappe and tooling](#frappe-and-tooling)
- [Changed in 1.3.0](#changed-in-130)
- [Names that do not exist in 1.3.0](#names-that-do-not-exist-in-130)
- [The slot scanner](#the-slot-scanner)

Each entry: what you see → why → what to do, with the source. Paths are in `node_modules/frappe-ui/src/` (a bare folder such
as `Dialog/` is in `src/components/`) unless they start with `tailwind/`, `vite/`, `experimental/` or a Frappe path. Read
against frappe-ui 1.3.0; where this and the code disagree, the code wins.

## Data

- **`useCall` returns `data: null`, no error** — it only understands `/api/v2/...`; a v1 `/api/method/x` fails silently → use
  `/api/v2/method/x` (`data-fetching/useCall/useCall.ts:207,288`).
- **An act runs on page load** — `useCall` fires as soon as it is created, POST included → `immediate: false` (`useCall.ts:44`).
- **Rows repeat after a filter change or `reload()`** — `useList` appends pages and never resets its start; `start`/`limit`
  are read once → walk back with `previous()` in a `flush: 'sync'` watcher (`useList.ts:403-406`, data.md §4).
- **Old values vanish when a refresh fails** — a failed `useCall` puts `data` back to `initialData`/`null`, and its
  `cacheKey` copy is not shown for a server error → keep the last good value in `onSuccess` (`useCall.ts:360-362`).
- **Error text shows «ValidationError: <b>…»** — `FrappeResponseError.message` is `"<Type>: <message>"` and may hold HTML →
  strip both (`serverMessage`, data.md §2).
- **A change to `useDoc().doc` saves nothing and shows everywhere** — it is one shared cached object → write with
  `setValue.submit` (`useDoc.ts:297-316`); on the kit, only through its doors.
- **A control bound to a store snaps back** — `useList().setValue` and `useDoctype().setValue` write the store only from the
  response (`useDoc().setValue` is optimistic since 1.3.0) → show a local value, revert on failure (design.md §1.10).
- **A GET-only method answers 403** — `call()` always POSTs (`utils/call.ts:29-32`) → `frappeRequest({ url, method: 'GET',
  params })` (scalars only) or `useCall` on `/api/v2/method/…` (data.md §12).

## Styling

- **Square corner, default colour, no error** — a class outside frappe-ui's tokens compiles to nothing: `rounded-lg`,
  `rounded-xl`, bare `rounded`, `rounded-10`, `shadow-inner`, `2xl:`, `bg-surface-white`, `text-ink-white` → radius only
  `rounded-0`…`rounded-9`, `-none`, `-full` (`tailwind/tokens/radius.js`); read `node_modules/frappe-ui/tailwind/`, never guess
  from stock Tailwind. `text-base` is 14 px.
- **Dark mode keeps light grays** — stock palette (`bg-gray-100`, `text-gray-500`) compiles but does not switch → `ink`,
  `surface`, `outline` tokens.
- **`decoration-ink-*`, `ring-ink-*`, `decoration-outline-*` make no CSS** — the families are wired per utility (`ink` text,
  `surface` background, `outline` border) → `decoration-[color:var(--outline-gray-3)]` (`tailwind/plugin.js:277-303`).
- **An icon or class built at runtime has no CSS** — `` `lucide-${x}` `` or a name stored in a record is never generated →
  write classes literally, maps written out (`tailwind/iconPackPlugin.js:16`).
- **`class` on `Popover`, `Dropdown`, `ContextMenu`, `HoverCard`, `Tooltip` is dropped** → style the element in the trigger
  slot (`Popover/Popover.vue:68`).
- **An input's `class`/`style` lands on a wrapper** once a label, description or error shows (`TextInput.vue:1-20`).
- **`h-full` does not fill, wide content clipped** — `DesktopShell` wraps the page in a ScrollArea by default → `:scroll="false"`
  for full-height or split panes (`DesktopShell.vue:23`). In NPM2 the shell is the product's and a page cannot set it → the
  kit's `useFillHeight` on the pane.
- **A chart is 0 px tall** — charts fill their parent and draw no card → `<ChartCard class="h-80">` (`charts/ChartContainer.vue:5-9`).
- **Dark mode never applies** — nothing sets `data-theme` until `useColorScheme()` is first called (`composables/useColorScheme.ts:133`).
- **Native scrollbars light in dark mode** — nothing sets CSS `color-scheme` → set it in the app.
- **`text-sm font-normal` is lighter than intended** — a bare `text-sm`/`text-base` already sets weight 420 → never add `font-normal`.
- **A physical override loses** — frappe-ui's classes are logical since 1.3.0 (`ms-*`, `ps-*`, `text-start`) and Tailwind emits
  `text-left`/`pl-*` first → write the logical class (`text-end`, `ps-*`).
- **`truncate` no longer clips lines vertically** (1.2.0: `overflow-x: clip`) → add `overflow-hidden` where needed
  (`tailwind/plugin.js:201-219`).

## Overlays and menus

- **A `Dialog` action does not close it** — `onClick` alone → call `close()` from its context (`Dialog/Dialog.vue:356`).
- **`:dismissible="false"` still closes by ×** — it stops Escape and outside clicks only → guard unsaved work with `:open` +
  `@update:open` (`Dialog.vue:37-46,90-96`).
- **A `<form>` cannot wrap a dialog's buttons** — `#default` and `#actions` are separate divs → `form="<id>"` on the submit
  `Button`, `novalidate` on the form (design.md §2.5).
- **A plain `<button>` submits your form** → `type="button"`; frappe-ui's `Button` passes its `type` (`Button.vue:300`).
- **A menu item opens no new tab** — `route` beats `onClick` and only `router.push`es → keep navigation as a real link outside
  the menu (`Menu/Menu.vue:35-40`).
- **A reason in a menu option is never heard** — `description` is cut to one line (full text only in a mouse `title`) and the
  keyboard skips disabled items → say why outside the menu (`Menu/MenuItemContent.vue:176-180`).
- **A `Dropdown` group heading is too faint for a sentence** (`text-ink-gray-4`, `Menu/utils.ts:23`) → `hideLabel`, say it elsewhere.
- **A long menu truncates** — `--menu-max-width` (`menu-max-w-80`…) caps it since 1.3.0 (overlays.md «Dropdown»).
- **The first `dialog.prompt` closed early never shows** — it lazy-loads `FormControl` (`utils/dialog.ts:448-457,726-731`).
- **A destructive confirm gets Enter by accident** — `dialog.*` puts confirm first in tab order (`utils/dialog.ts:388`) → name
  the object and consequence in its words.
- **State in a `Tooltip`/`HoverCard` trigger resets** — they mount on first hover/focus and render the trigger anew
  (`shared/deferredTrigger.ts`); on touch a `Tooltip` never mounts.
- **Toasts cover a fixed bar of your own** → set `--toast-offset-bottom` (`MobileShell` sets it for its tabs).
- **A phone's sheet drags itself after a choice made with a mouse** — `useSheetDrag` ends its gesture only on a release
  inside the sheet; a press released on a popup's option (portalled outside) leaves it on, and the next move drags the
  sheet → call the kit's `installSheetDragGuard()` once in `main.ts` (`kit/mobile/sheetDragGuard.ts`), as the boilerplate
  does; a product with its own `main.ts` must call it too. Touch is not affected.

## Inputs

- **One picker per field type, everywhere** (decision 0070): a choice, a status, a level, a Link or a person is the kit's
  `ChoicePick`, a date `DatePick` — in a cell, on a record's page, in the Sheet, in a form, in «Edit…», in a filter. A
  `Select`, `Combobox`, `DatePicker` or `Dropdown` of a field's values written in a page or a kit piece of its own draws
  the same value two ways (other words, no colours, another search): take the values from `columnChoices` /
  `fieldChoices` and a Link's search from `linkSearch` / `columnSearch`.
- **`Checkbox` gives `true`/`false`, never 1/0** (`Checkbox.vue:105`); **`MultiSelect` drops plain-string options**
  (`MultiSelect/utils.ts:48`); **`Combobox` never commits typed text** (`Combobox.vue:358`); **`DatePicker` clears to `''`,
  `DateRangePicker` to `[]`** (`DatePicker.vue:245`).
- **The trailing space disappears while typing** — `TextInput` binds `:value`, so a parent that trims the model eats it →
  keep a local ref (`TextInput.vue:39`). It emits strings (`v-model.number`) and reads `debounce` once (`:284`).
- **iOS zooms on focus** — `Textarea` is 13 px at every size, `TextInput` 14 px below `lg` → `size="lg"` on phones
  (`Textarea.vue:78-81`, `TextInput.vue:104-107`).
- **Login fields are not autofilled** — `TextInput` sets `autocomplete="off"` (`TextInput.vue:47`) → set it.
- **Uploads are private, the same file uploads twice** — `FileUploader` defaults to private; since 1.3.0 picking the same file
  again uploads again (`FileUploader.vue:51,112-113`).
- **Every upload is a broken file on Frappe v16** — `upload()`'s `chunkSize` / `setConfig('uploadChunkSize')` is v17+ → leave
  both unset (`utils/useFileUpload.ts`, inputs.md §20).
- **Attributes miss a date picker's input** — they land on a wrapper, except `aria-label`/`aria-labelledby` since 1.3.0 → use
  its `label` or `id` + `<label for>` (`shared/picker/PickerShell.vue:15,41,88-96`).
- **An Italian calendar starts on Sunday** → `week-start="monday"` (`DatePicker`, `DateRangePicker`; none on `DateTimePicker`).
- **Typed English phrases become dates** (`tomorrow`, `+5d`, since 1.3.0; `domani` reverts) → `:natural-language="false"` to
  opt out; with a `format`, typed numbers follow its order (inputs.md §17).
- **`Alert` stays on screen after ×** — `dismiss` only emits; `theme` colours only the icon and action (`Alert.vue:78,176`).
- **The editor shows nothing / drops pasted images** — `Editor` needs `<EditorContent>` and an upload function
  (`editor/Editor.vue:58-64`).
- **A shortcut does nothing in a field or dialog** → `allowInInput` / `allowInDialog` (`composables/useKeyboardShortcut.ts:133`).
- **`/` shortcuts never fire on an Italian keyboard** — punctuation matches the physical key → give a letter key too.
- **`RadioGroup` cannot be focused by a «first empty field» search** — hidden native inputs → focus the chosen option.
- **vue-tsc flags `v-model` on a writable `computed`** — the setter must accept what is emitted (`TabButtons`: `string | number`;
  `Accordion`: `string | string[]`).

## Lists, trees, navigation

- **No checkbox, no active row** — `ListRows` does not pass `value` → `:value="value"` on `ListRow`; `v-model:active` needs the
  update listener (`molecules/list/ListRowBase.vue:85`, `List.vue:47`).
- **«1 selected», nothing ticked** — rows are keyed by `name`, then `id`, then position → set `row-key` when `name` is a
  display field (`ListRows.vue:124-136`).
- **A clickable `ListRow` cannot hold buttons** — it renders a `<button>` → keep the row static, stretch an invisible
  `RouterLink` over it, lift its controls with `relative` (list.md).
- **`ListHeaderCell align="end"` does nothing** — no such prop → `class="justify-end"`.
- **A nested route's sidebar item is not active** — exact route-name match → pass `:active` (`Sidebar/SidebarItem.vue:223`).
- **`Tree` row click toggles, drop changes nothing, slot controls misbehave** — no select event; apply `drag-end` yourself; its
  keydown eats Enter/Space/arrows → `@click.stop @keydown.stop` on slot controls (`Tree/TreeItem.vue:28`,
  `useTreeKeyboard.ts:65-115`).
- **Underline `Tabs` scroll the page sideways on a phone** → wrap the tab row in a horizontal `ScrollArea`.
- **A `slack:`/`webcal:` link has no `href`** — nav links render only relative, http(s), mailto, tel (`utils/url-safety.ts`) →
  open it from a click handler. `Button` and `TabButtons` pass `href` unchecked.
- **The mobile title is cut to a few letters** — `PageHeaderMobile` caps `#suffix` at 35% → put wide acts in the page.
- **A rail's first badge is clipped** — badges draw inside the item since 1.3.0 → leave 8 px above the first item.
- **`CommandPaletteItem`'s `#prefix` touches the label** → `mr-3 size-4 text-ink-gray-7` on the icon (copy spacing from the
  component's stories, in the repo only).
- **`Accordion`** is in `frappe-ui/experimental` (slots `item-label`, `item-suffix`, `item-content`); its focus ring is weak →
  add `focus-visible:focus-ring`.
- **`SettingsRow`** works outside `SettingsDialog`; a description with a link goes in `#description`. `SettingsHeader` draws its
  line on scroll only inside a `SettingsPanel`.

## Slots

- **Children inside a component are never drawn** — `Alert` (and any component) has no default slot: only `prefix`, `title`,
  `description`, `actions` → put content in a declared slot.
- **A `<template #name>` vanishes** — the component does not declare that slot → read its entry; check the app with the slot
  scanner (below).
- **A layout never sees a slot that appears later** — `useSlots()` read in a `computed` is not tracked → read `$slots` in render.
- **`<Reply in-sheet />` arrives false** — VueUse `createReusableTemplate` passes a bare boolean as `''` → `:in-sheet="true"`.

## Accessibility

- **A desktop page has no heading** — `PageHeaderTitle` renders a `<span>` → write the `h1` (`PageHeader/PageHeaderTitle.vue:2`).
- **`Breadcrumbs` has no landmark** → wrap it in `<nav aria-label>` (it marks the last crumb `aria-current` since 1.3.0).
- **A focus ring doubled or missing** — frappe-ui already outlines every focused element (`tailwind/plugin.js:164-171`) → add a
  ring only where something removed it.
- **A text button's name** — since 1.3.0 an `aria-label` wins, then `label`, then (icon-only) `tooltip`; an icon-only button
  with none of them only warns in the dev console (`Button/Button.vue:93-110`) → give it a translated `label`; name a row's
  text button with `aria-label`.
- **`Badge theme="orange"` is gray** — only gray, blue, green, amber, red, violet (`Badge/types.ts:3`). **`Button :link` does
  nothing** → `:href` or `route`.
- **Meta text unreadable** — read text at `text-ink-gray-6` or darker; `ink-gray-5` meta, `ink-gray-4` placeholders.
- **Never put `<main>` in a page** — `DesktopShell`/`MobileShell` render the page column as `<main>` since 1.3.0.

## Words frappe-ui writes in English

No translation hook in 1.3.0: pass your own words.

- `Dialog`'s × is «Close»; a dialog without `title` is «Dialog» → always a title.
- `Spinner` «Loading» → `label` (`""` beside visible text); `Progress` «Progress» → `label` or `aria-hidden`; `BottomSheet`
  «Bottom sheet» → `title` or `aria-label`.
- `Select` «Select option», «No options» → `placeholder`, `emptyText`; `Combobox` empty texts → your own; `Combobox :loading`
  «Loading...» has no override → say the state in the empty text.
- `MultiSelect` «N selected», «Clear All», «Select All» → `#summary`, `#footer` slots.
- `FileUploader` «Upload file», «Uploading N%», «Error uploading file» → its slot; a proxy's 413 message is English.
- `PageHeaderBackButton` is an icon button named «Back» → `:label="__('Back')"`.
- `Breadcrumbs` «Show hidden pages»; `SidebarRailItem` folds «N unread» into its name; the editor's «Embed»; the date pickers'
  weekday header and « (Today)».
- `@framework/ui`'s `Filter`, `SortBy`, `ColumnSettings`, `QuickFilter` («Filter», «Sort», «Columns»).

## Frappe and tooling

- **Ctrl/⌘+I never fires for System Managers** — Frappe 16's Flow launcher takes it in capture (`frappe/flow/launcher.py`),
  also `Password`'s eye toggle → never a Ctrl/⌘+I shortcut; in e2e click the eye. A Vite dev server has no launcher.
- **Desk links in e-mails and roles with Desk** — founding rule 2.
- **Dates print in the browser's language** — `Intl.DateTimeFormat(undefined, …)`, `toLocaleDateString([], …)` → the app's
  helpers (`kit/format.ts`, `kit/time.ts`).
- **A page and its shell switch layout at different widths** → one «phone» test for the app
  (`useBreakpoints(breakpointsTailwind).smaller('md')`); in NPM2 it is `useIsMobile()`, under 640 px, the shell's own.
- **Vitest: «Cannot find module …/resources/resources»** — Node loads frappe-ui's `.js` without extensions → mock `frappe-ui`
  or inline it (setup-and-tokens.md §16).
- **vue-tsc `TS2578` from `node_modules`** — importing `frappe-ui/experimental` type-checks its barrel; a `declare module
  '*.vue'` shim leaves its `@ts-expect-error` unused → drop the shim or map the path (setup-and-tokens.md §16).
- **`vite build`: «indexHtmlPath is required»** — `frappe-ui/vite` finds no bench from a symlinked app → `buildConfig: { outDir,
  indexHtmlPath, baseUrl }` or `FRAPPE_BENCH_PATH` (`vite/buildConfig.js:14-21`).
- **Prettier indents with tabs** — it reads the bench template's `.editorconfig` → `.prettierrc` with `useTabs: false`, `tabWidth: 2`.
- **A `useListView` table collapses to pixels** — automatic column `width` is an `fr` number → `minmax(0,1fr)` for the identity
  column, rem widths for the rest (`@framework/ui` `ColumnSettings/columns.ts:15-16`).
- **`@framework/ui`** needs `frappeui({ lucideIcons: true })`, its own Vite plugin and a type stub (setup-and-tokens.md §16).
- **frappe-ui's stories and own skill are not in the npm package** → read them in the repo at the tag you run.
- **After a change** → `vue-tsc --noEmit` (`TS2304` is a page that will not open), build, then look as a real user with a real
  role, desktop and phone.

## Changed in 1.3.0

Code written for 1.2.0 may behave differently. The full list: `docs/frappe-ui-1.3.0.md` (in the boilerplate).

- `useDoc().setValue.submit` is optimistic (lands at once, reverts on failure); `useList`/`useDoctype` unchanged.
- The v2 composables send `setConfig('requestHeaders')`; `useList` `filters` takes Frappe's tuples; `useNewDoc` returns `name` as
  a string; the first cached read after a user change deletes the others' IndexedDB cache.
- An `error` turns a field's border red at rest, hover and focus (not on disabled or `ghost`).
- `Button`'s name: `aria-label` wins over `label`. `FormControl type="password"` renders `Password` with its eye.
- Date pickers read English phrases, take `weekStart`, and name days in the dayjs locale.
- Markup: `Badge` is a `<span>`; the shells render `<main>`; `Spinner` takes `label`; `Breadcrumbs` sets `aria-current`.
- Menus cap at `--menu-max-width`; toasts sit `--toast-offset-bottom` higher and show when called before the provider mounted.
- Right to left: classes became logical (see Styling). Charts: a tap keeps the reading. Editor: `v-model` leaves out media still
  uploading; a pasted platform URL becomes a link with «Embed». `CommandPalette` returns focus to its opener. Inter covers `€`,
  `’`, `…`. New subpath `frappe-ui/experimental/openui`.

## Names that do not exist in 1.3.0

`Dialog`'s `options` prop, `TabContent` (it is `TabPanel`), `dialog.alert`, a `pageMeta` option (`usePageMeta`),
`fileUploadHandler` (the class `FileUploadHandler`); `useInputLabeling`, `InputLabel`, `InputError` only from
`frappe-ui/experimental`; `TextEditor` and its `TextEditor*` parts, `createEditorButton`, `ImageExtension`,
`createSuggestionExtension` (removed: use `frappe-ui/editor`).

## The slot scanner

`scripts/slotscan.cjs` lists, for every `.vue` file under `src/`, loose children of a component with no default slot and every
`<template #name>` for a slot the component does not declare. It reads slots from frappe-ui's source (typed slots and family
parts included) and from the app's own components by import path (`@/` = `src/`). Run it from the app's frontend folder:

```bash
NODE_PATH=$PWD/node_modules node -e "require('module').Module._initPaths(); require('/path/to/frappe-ui-screens/scripts/slotscan.cjs')"
```

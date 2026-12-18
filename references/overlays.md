# Overlays — dialogs, popovers, menus, tooltips, sheets, toasts (frappe-ui 1.3.0)

**Contents**
- [Shared rules](#shared-rules)
- [Dialog](#dialog)
- [dialog() functions + Dialogs](#dialog-functions--dialogs)
- [Popover](#popover)
- [Dropdown](#dropdown)
- [Menu options shape (Dropdown + ContextMenu)](#menu-options-shape-dropdown--contextmenu)
- [ContextMenu](#contextmenu)
- [HoverCard](#hovercard)
- [Tooltip + TooltipProvider](#tooltip--tooltipprovider)
- [BottomSheet (+ useSheetDrag)](#bottomsheet--usesheetdrag)
- [Toast](#toast)
- [KeyboardShortcutsDialog](#keyboardshortcutsdialog)
- [SettingsDialog family](#settingsdialog-family)
- [usePortalTarget](#useportaltarget)
- [vOnOutsideClick](#vonoutsideclick)
- [useAutofocusOnOpen / vFocus](#useautofocusonopen--vfocus)

The traps and NPM2's rules for everything that floats over the page, component by component. The API (props, slots, events, defaults) is in the package's own docs: `node_modules/frappe-ui/src/components/<Name>/<Name>.api.md`, usage and examples in `<Name>.md`. `file:line` is relative to `src/components/` unless it names another folder.


## Shared rules

- reka-ui underneath; teleported to `body` unless a host names a portal target (usePortalTarget).
- Every trigger slot renders `as-child`: **one element** that takes attrs/refs (a `<Button>`), not text or a fragment.
- `Popover`, `Dropdown`, `ContextMenu`, `HoverCard`, `Tooltip` set `inheritAttrs: false`: a `class` on the component goes nowhere. Style the element in the slot.
- Delays are milliseconds.

## Dialog

A modal window. From code: `dialog.*`; on a phone: `BottomSheet`. `import { Dialog } from 'frappe-ui'` — also `Dialog.Title`, `Dialog.Description`, `Dialog.Close`.
**NPM2: a page never opens it itself** — it picks `ask`, `FormDialog` or `WindowFrame`, which open it ([windows.md](windows.md)). These traps are for the kit's authors.
API: `node_modules/frappe-ui/src/components/Dialog/Dialog.api.md`; usage and examples: `Dialog.md`.

```vue
<Dialog v-model:open="show" title="Rename job" size="md"
  :actions="[{ label: 'Save', variant: 'solid', onClick: async ({ close }) => { await save(); close() } }]">
  <TextInput v-model="name" autofocus />
</Dialog>
```

Gotchas
- `open` wins when both `open` and `modelValue` are bound.
- `size`: an unknown value falls back to `lg`.
- `position: 'top'` = `pt-[20vh]`.
- `actions` items are `ButtonProps & { onClick?({ close }) }`.
- An action **with** `onClick` does not close: call `close()`. One **without** `onClick` just closes. The button shows `loading` while the promise runs; a throw is not displayed.
- Actions are keyed by `label`: duplicates collide. One action at size xs/sm/md is full width.
- There is **no `options` prop**: old `:options="{…}"` does nothing. The v0 `icon: { name, theme }` renders an empty badge.
- Without `title`/`#title` the accessible name is the English «Dialog»: give every dialog a `title`, or a `bare` one an `aria-labelledby`.
- `[autofocus]` inside is focused on **every** open (text selected); else the first tabbable.
- Clicks on `[data-editor-floating]` (editor menus) do not close it.
- **`dismissible: false` does not stop the header ×.** To guard unsaved work, control it: `:open="open" @update:open="onOpenChange"` and keep `open` true until the person agrees — ×, Escape, outside click and `close()` all arrive there. `close` is emitted on every request, even refused: no clean-up on `@close` (design.md §2.5).
- **No `<form>` around fields and buttons**: `#default` and `#actions` are sibling divs. For Enter-to-submit: `<form id="new-job" novalidate @submit.prevent="create">` in `#default` and `<Button type="submit" form="new-job" …/>` in `#actions` (`form` falls through to the native button; not via `actions`), or buttons inside your form with no `actions`, or `bare`.
- **NPM2: one way out.** The × closes (keep `showCloseButton`); buttons are outcomes only — no action that just closes, no «Cancel» beside the × (founding rule 1.5, decision 0025). A `bare` dialog draws its own ×.

## dialog() functions + Dialogs

Ask from code. `import { dialog } from 'frappe-ui'`; needs `<Dialogs />` once (`FrappeUIProvider` mounts it).

| Function | Args | Returns |
|---|---|---|
| `dialog.confirm` | `{ title?, message?, confirmLabel='Confirm', cancelLabel='Cancel', theme?, icon?, size='md', dismissible=true, onConfirm?(ctl), onCancel?(), actions? }` | `{ close }` |
| `dialog.danger` | same minus `theme`/`icon` (red + alert icon), `confirmLabel='Delete'` | `{ close }` |
| `dialog.prompt` | `{ title?, message?, fields, confirmLabel='Submit', …, onConfirm(ctl), onCancel? }` | `{ close }` |

- `ctl` = `{ close, setError(msg) }`; prompt adds `values`.
- `actions` (confirm/danger): `ButtonProps & { label, onClick?(ctl) }[]`, replaces confirm/cancel and ignores `onConfirm`.
- `PromptField`: `{ name, label?, placeholder?, required?, description?, validate?(v, all) → string|null, type? }`; `type`: `'text'` \| `'textarea'` \| `'select'` (+ `options`) \| `'checkbox'` \| `'combobox'` (+ `options`, `allowCreate?`).
- NPM2: the two buttons are the two answers, named for their outcome and translated (`confirmLabel: 'Delete 140 jobs'`, `cancelLabel: 'Keep them'`); ask only what cannot be undone — a record that can come back uses `deleteWithUndo` (founding rule 13).

```ts
dialog.prompt({ title: 'New folder',
  fields: [{ name: 'name', label: 'Name', required: true, validate: (v) => (v.includes('/') ? 'No slashes' : null) }],
  onConfirm: async ({ values }) => { await createFolder(values.name) } })   // resolve closes; throw shows inline
```

Gotchas
- **`dialog.alert` does not exist** (`{ confirm, prompt, danger }`, utils/dialog.ts:762), whatever the docs say.
- `onConfirm` resolve closes; reject shows the error inline and re-enables buttons. While confirm loads, cancel/Escape are ignored (not for prompt).
- prompt: an empty `required` field blocks submit **silently**. It is a real `<form>`: Enter submits.
- prompt loads `FormControl` lazily: it appears a beat later on first call; tests must wait for its fields.
- `theme: 'amber'` leaves the confirm button untinted.
- Only the first mounted `<Dialogs />` renders; don't add one under `FrappeUIProvider`.

## Popover

A click-opened panel (filters, pickers). Hover → HoverCard; hint → Tooltip; actions → Dropdown.
API: `node_modules/frappe-ui/src/components/Popover/Popover.api.md`; usage and examples: `Popover.md`.

```vue
<Popover>
  <template #trigger="{ open }"><Button :label="open ? 'Close filters' : 'Filters'" /></template>
  <template #default="{ close }"><div class="w-64 p-3">…<Button label="Apply" @click="apply(); close()" /></div></template>
</Popover>
```
Gotchas
- `open` / `close` are emitted on the state actually reached.
- Size the panel inside `#default`. v0 `#target`/`#body`/`togglePopover` are gone.

## Dropdown

A menu of actions from a button. Right-click → ContextMenu; picking a value → Select/Combobox.
API: `node_modules/frappe-ui/src/components/Dropdown/Dropdown.api.md`; usage and examples: `Dropdown.md`. `options`: Menu options shape (below).

```vue
<Dropdown :options="[
  { label: 'Edit', icon: 'lucide-pencil', onClick: edit },
  { group: 'Danger', options: [{ label: 'Delete', icon: 'lucide-trash', theme: 'red', onClick: remove }] }]">
  <Button variant="ghost" icon="lucide-more-horizontal" label="Actions" />
</Dropdown>
```

Gotchas
- A dynamic slot `#item-<slot>` renders the rows whose option has `slot: '<slot>'` (not in the API table).
- `placement` is ignored: use `align` (`right` → `end`).
- Attrs on `<Dropdown>` go to the default Button, or arrive as slot props of a custom trigger: bind them. `disabled` disables the trigger.
- Width: grows to the longest label; `--menu-max-width` caps it and its submenus, labels then truncate with a `title`. Set it on the trigger or an ancestor (`menu-max-w-80`, `[--menu-max-width:20rem]`); it is read from the trigger on each open. NPM2: keep labels short enough not to need it (a `title` is never read on a phone).

## Menu options shape (Dropdown + ContextMenu)

The internal `Menu` (not exported) renders both; its types are re-exported as `Dropdown*`/`ContextMenu*`.

| Kind | Fields |
|---|---|
| action | `label` (req), `onClick?(event)`, `route?`, `icon?`, `description?`, `theme?: 'gray'\|'red'`, `disabled?`, `selected?`, `condition?()`, `slot?`, `slots?: { prefix, label, suffix, item }`, `value?` |
| switch | `label`, `switch: true`, `switchValue?`, `onClick?(value)` — keeps the menu open |
| submenu | `label`, `submenu: MenuOptions` — ignores `onClick` |
| group | `{ group, options, hideLabel?, key? }` |

Loose items between groups form unlabeled groups; dividers separate them.

Gotchas
- **`route` wins over `onClick`** (never called), and the item is no `<a>`: Ctrl/Cmd-click and "Open in new tab" do nothing. «Open» belongs on a real link (a row's title in the kit's table, or `Button :route`).
- Group key is `options`: `{ group, items }` does not render (dev warning only).
- Group `theme` is never applied: set `theme: 'red'` on each item.
- `component:` rows render as plain actions: use `slots.item` or `#item` (whole row, `as-child`).
- `condition()` runs in a computed; an empty group disappears.
- Rows are keyed `value ?? label`: give duplicate labels a `value`.

## ContextMenu

Right-click (long-press) menu; same `options` and slots as Dropdown. NPM2: the same items as the thing's visible ⋯, never a menu of its own (founding rule 1).
API: `node_modules/frappe-ui/src/components/ContextMenu/ContextMenu.api.md`; usage and examples: `ContextMenu.md`.

```vue
<ContextMenu :options="rowOptions">
  <div v-for="r in rows" :key="r.name" @contextmenu="rowOptions = optionsFor(r)">{{ r.title }}</div>
</ContextMenu>
```
Gotchas: one menu can wrap a whole list (`@contextmenu` runs first). Setting `open` from the parent does **not** open it: use the slot's `setOpen(true)`. Page scroll is blocked while open. `--menu-max-width` works as on Dropdown.

## HoverCard

A preview on hover/focus.
API: `node_modules/frappe-ui/src/components/HoverCard/HoverCard.api.md`; usage and examples: `HoverCard.md`.
Gotchas: touch and screen readers may never show it — never the only path to an action. The first hover re-creates the trigger: keep state outside `#trigger`.

## Tooltip + TooltipProvider

Short text on hover/focus.
API (both): `node_modules/frappe-ui/src/components/Tooltip/Tooltip.api.md`; usage and examples: `Tooltip.md`.

```vue
<Tooltip text="Delete job"><Button icon="lucide-trash" label="Delete" /></Tooltip>
```
Gotchas: `#default` is **the trigger**; `#content` wins over `text`. No `text` and no `#content` → no bubble. Inside a provider the Tooltip's own `hoverDelay` is ignored. No `align`. The trigger must be focusable. It mounts on first hover (never on touch) and re-creates the trigger: local state resets, a saved element goes stale. `Button` has its own `tooltip` prop.

## BottomSheet (+ useSheetDrag)

A phone modal from the bottom.
API: `node_modules/frappe-ui/src/components/BottomSheet/BottomSheet.api.md`; usage and examples: `BottomSheet.md`.
Gotchas: **`v-model:open` only**. Accessible name: `title`, else an `aria-label` attr, else English "Bottom sheet". Up to `90dvh`, then scrolls. On open the **sheet** is focused (no phone keyboard), so `[autofocus]` is ignored. Drag closes past 25% or ≥0.5 px/ms; inputs and `[data-no-sheet-drag]` never start one. `useSheetDrag` is not exported. `update:open` fires when the close starts: reset state in `@after-leave`.

## Toast

A transient result message. Persistent → `Alert`. NPM2: never for a save (the `SaveIndicator` says it); a toast tells an act's outcome or a gesture's failure; no Undo where the surface has a ↶ bar (founding rules 1.7, 12).

`import { toast, type ToastOptions } from 'frappe-ui'`; needs `<ToastProvider />` (in `FrappeUIProvider`). Usage: `node_modules/frappe-ui/src/components/Toast/Toast.md` (no `.api.md`; it omits `.custom` and `onDismiss`).

| Call | Shows |
|---|---|
| `toast(msg, opts?)` / `.message` | no icon |
| `.success` / `.error` / `.warning` / `.info` | typed icon |
| `.loading(msg)` | spinner until updated |
| `.promise(p, { loading, success, error })` | one toast through states |
| `.custom(component, opts)` / `.dismiss(id?)` | |

Options: `description`, `duration` (4000; `Infinity`), `action: { label, onClick }`, `cancel`, `id` (update in place), `icon`, `onDismiss`. Every call returns its id.
```ts
const id = toast.loading('Uploading…')
try { await upload(); toast.success('Uploaded', { id }) } catch (e) { toast.error('Upload failed', { id }) }
```
Gotchas
- Strings are sanitised to `a, em, strong, i, b, u`: write a literal `<` as `&lt;`. `toast.promise` strings are not sanitised.
- Fixed look: bottom-right (left in RTL), max 3, no props on `ToastProvider`.
- Offset `calc(24px + var(--toast-offset-bottom, 0px))`: `MobileShell` sets it to its nav height; any other fixed bottom bar sets it itself (`:root { --toast-offset-bottom: 64px }`).
- Toasts sent before the provider mounts show when it mounts. Mount it once, or every toast shows twice.

## KeyboardShortcutsDialog

The "?" help listing every `useKeyboardShortcut` ([navigation.md](navigation.md#usekeyboardshortcut)).
API: `node_modules/frappe-ui/src/components/KeyboardShortcutsDialog/KeyboardShortcutsDialog.api.md`; usage and examples: `KeyboardShortcutsDialog.md`; the key chip: `KeyboardShortcut/KeyboardShortcut.api.md`.
Slot `#default {groups}`: `{ name, shortcuts: { combo, altCombos, description, group }[] }[]` — the only public read of the registry.
Gotchas: disabled shortcuts are hidden; same `group` + `description` merge into one row (`altCombos`). The key chip is `KeyboardShortcut` (`combo`, `altCombos`, `bg`, `showPlus`, `useIcons`).

## SettingsDialog family

An app settings modal: grouped tab sidebar, panel right. All from `frappe-ui`: `SettingsDialog`, `SettingsSidebar`, `SettingsNavGroup`, `SettingsNavItem`, `SettingsContent`, `SettingsPanel`, `SettingsHeader`, `SettingsBody`, `SettingsRow`.
API (all parts): `node_modules/frappe-ui/src/components/SettingsDialog/SettingsDialog.api.md`; anatomy, nesting and usage: `SettingsDialog.md`.

Gotchas
- A **bare** Dialog: no ×. NPM2: add one in the header, never a «Close» button at the foot (founding rule 1.5).
- Every mounted instance registers a global `Mod+Shift+Comma` (fires inside inputs); pass `:keyboard-shortcut="false"` on extras.
- Panels unmount when hidden: form state is lost on tab switch unless `:unmount-on-hide="false"`.
- The header draws its own scroll line once the body scrolls (only inside a `SettingsPanel`): no `border-b` of your own.
- `SettingsRow` makes its title a `<label for>` when the control has an id, `data-slot="control"` or a switch/checkbox role.

## usePortalTarget

Embedding: send overlays under a subtree into one container. `providePortalTarget(el)` in a component, or `app.provide(portalTargetKey, el)`; `usePortalTarget(override?)` → `override ?? host ?? undefined`. Gotcha: a wrapper's own `portalTo` must stay **undefaulted** — a `'body'` default beats the host target.

## vOnOutsideClick

`<div v-on-outside-click="close">`: `click` on `document` outside the element. The handler is read once at mount (bind a stable function). Clicks inside a teleported overlay opened from inside count as **outside**.

## useAutofocusOnOpen / vFocus

- `useAutofocusOnOpen` is **not exported**: use it through `Dialog` — `autofocus` on a field or a wrapper `<div autofocus>`; works on every reopen.
- `vFocus` (exported): `v-focus` focuses the first focusable descendant on mount; `v-focus:autoselect` selects; `v-focus="false"` skips.

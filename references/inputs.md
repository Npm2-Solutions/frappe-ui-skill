# Form controls — frappe-ui 1.3.0

**Contents**
- [0. Shared rules](#0-shared-rules)
- [1. Button](#1-button)
- [2. TextInput](#2-textinput)
- [3. Textarea](#3-textarea)
- [4. Password](#4-password)
- [5. FormControl](#5-formcontrol)
- [6. FormLabel](#6-formlabel)
- [7. InputLabeling + useInputLabeling](#7-inputlabeling--useinputlabeling)
- [8. ErrorMessage](#8-errormessage)
- [9. Select](#9-select)
- [10. Combobox](#10-combobox)
- [11. MultiSelect](#11-multiselect)
- [12. Checkbox](#12-checkbox)
- [13. RadioGroup + Radio](#13-radiogroup--radio)
- [14. Switch](#14-switch)
- [15. Slider](#15-slider)
- [16. Rating](#16-rating)
- [17. DatePicker, DateRangePicker, DateTimePicker](#17-datepicker-daterangepicker-datetimepicker)
- [18. TimePicker](#18-timepicker)
- [19. Duration](#19-duration)
- [20. FileUploader / useFileUpload / upload / FileUploadHandler](#20-fileuploader--usefileupload--upload--fileuploadhandler)

Every form control, read from `node_modules/frappe-ui/src/components/*` (paths below are relative to `src/`). All import from `frappe-ui` unless stated.


## 0. Shared rules

**Sizes** (`composables/inputTypes.ts`)

| Scale | Values (default) | Used by |
|---|---|---|
| `InputSize` | `xs` `sm` `md` `lg` (`sm`): 24/28/32/40px | text inputs, Select, Combobox, MultiSelect, pickers, Duration, FormControl. Textarea: padding only (text 13px). Rating: star size |
| Button `size` | same, h-6/7/8/10 | Button |
| `ToggleSize` | `xs` `sm` `md` (`sm`) | Checkbox, RadioGroup, Switch |
| `RangeSize` | `sm` `md` (`sm`) | Slider |

No `xl`. Inputs fall back to the default size with a dev warning; **Button does not**: an unknown `size`/`theme`/`variant` renders it unstyled (Button.vue:139-263).

**Variants.** `InputVariant` = `subtle` (default) · `outline` · `ghost` (no border, no background). `disabled` replaces the look with `bg-surface-gray-1`. Button: `solid`·`subtle`·`outline`·`ghost` × `theme` `gray`·`blue`·`green`·`red` (no amber/violet). Checkbox, Radio, Switch have none. **NPM2: a page never writes `variant` on a field** — the kit picks it from the ground (`kit/inputs/fieldStyles.ts`, `look-rules.spec.ts`, founding rule 8); a value that cannot change is text with its reason, not a disabled box (founding rule 9).

**Labeling props** (`label`, `description`, `error`, `required`, `id`) on every input except Button and FileUploader; `Radio` takes only `label`/`description`/`id`.
- `error`: `string | string[] | Error & { messages? }` — `messages` if any, else `message`; `''`/`[]` = none. Renders plain text, `text-ink-red-5`, `role="alert"`. NPM2: the kit's `fields.css` recolours it to `ink-red-6` (founding rule 11).
- With `error`: the `description` prop hides (a `#description` slot still renders), the control gets `aria-invalid`, `aria-errormessage="<id>-error"`, `data-state="invalid"`, and a red border (`withInvalidBorder`, internal) — except disabled or borderless (`ghost`) fields, which show the error only in the text below.
- `required`: red `*` + sr-only "(required)", and the native `required` attribute (see TextInput gotcha).
- Ids `<id>-label|-description|-error`; default id `frappe-ui-<useId>`.
- `#label="{ required }"` replaces text **and** asterisk; `#description` replaces the text. The date pickers have neither slot.
- Labels are always 13px, whatever `size`.
- State attributes: `data-state` (`valid|invalid|checked|unchecked|indeterminate`), `data-size`, `data-variant`, `data-disabled`, `data-required`.

**Where attributes go** (`inheritAttrs: false`): `class`/`style` go on the outer wrapper **while a label, description or error renders**, otherwise on the control box — your `class` moves when an error appears. Every other attribute and listener goes to the native control. Checkbox, Switch, RadioGroup always put `class` on the wrapper.

**Template refs**: every input exposes `focus()`; `inputElement` on TextInput/Textarea/Password; `clear()` on Select/Combobox/MultiSelect; `open()`/`close()` on the pickers and TimePicker. `FormControl` forwards `focus()`.

## 1. Button

| Prop | Type | Default |
|---|---|---|
| `theme` | `'gray'\|'blue'\|'green'\|'red'` | `'gray'` |
| `size` | `'xs'\|'sm'\|'md'\|'lg'` | `'sm'` |
| `variant` | `'solid'\|'subtle'\|'outline'\|'ghost'` | `'subtle'` |
| `label` | `string` | — |
| `icon` | `'lucide-*'` \| Component | — **makes it icon-only** |
| `iconLeft` / `iconRight` | same | — |
| `tooltip` | `string` | — |
| `loading` / `loadingText` | `boolean` / `string` | |
| `disabled` | `boolean` | `false` |
| `route` | `string \| RouteLocation` | → `<RouterLink>` |
| `href` | `string` | → `<a target="_blank">` |
| `type` | `'button'\|'submit'\|'reset'` | `'button'` |

Slots: `prefix`, `icon`, `default` (replaces `label`), `suffix`. `@click` is native. Pressed look: attribute `data-state="active"` (no `active` prop).

```vue
<Button variant="solid" icon-left="lucide-plus" label="New job" @click="create" />
<Button variant="ghost" icon="lucide-ellipsis" label="More actions" />
```

Gotchas
- `icon` = icon-only: `label` becomes sr-only + `aria-label`. For icon beside text use `icon-left`/`icon-right`. Name precedence: `aria-label` attr > `label` > `tooltip`; no name warns in dev.
- Icon strings must start with `lucide-`; anything else (emoji too) renders nothing (Button.vue:309-320).
- `href` always opens a new tab: use `route` in-app.
- `disabled` or `loading` render a native `<button disabled>` and ignore `route`/`href`.
- `loading` does not dim: spinner in place of `icon-left`, `aria-busy`. Only `disabled` dims.

## 2. TextInput

Props: `type` (`text`, `number`, `email`, `password`, `search`, `tel`, `url`, native `date`/`time`/…; `'text'`), `size`, `variant`, `placeholder`, `disabled`, `modelValue: string | number`, `debounce` (ms), labeling. Emits `update:modelValue` [string]. Slots: `prefix`, `suffix`, `label({required})`, `description`.

```vue
<TextInput v-model="search" placeholder="Search jobs" :debounce="300" aria-label="Search">
  <template #prefix><span class="lucide-search size-4" /></template>
</TextInput>
```

Gotchas
- Always emits a **string**, also with `type="number"`: `v-model.number`, and `''` when empty.
- Emits on `input` **and** `change`: a handler runs on every keystroke and once more on blur. `debounce` is read once at setup.
- One-way `:value="modelValue"`: a parent that normalises the model (trims, reads back from `route.query`) eats the trailing space while typing. Bind a local ref and derive the trimmed value (design.md §1.14).
- `required` is native: inside your `<form>` the browser blocks submit with its own bubble — use `<form novalidate @submit.prevent>`.
- `autocomplete="off"` by default.
- `#prefix`/`#suffix` are absolute with fixed padding: wider than one icon overlaps the text.

## 3. Textarea

Props: `size`, `variant`, `placeholder`, `disabled`, `modelValue: string`, `debounce`, `rows` (`3`), labeling. Slots: `label`, `description`. Gotchas: text is 13px at every size; no `prefix`/`suffix`, no auto-grow; emits on `input` and `change` like TextInput. Rich text: `frappe-ui/editor`.

## 4. Password

Wraps TextInput with a show/hide eye. Props: `size`, `variant`, `placeholder`, `disabled`, labeling; `v-model: string`. Slots: `prefix`, `label`, `description`. Gotchas: the eye hides while the value is all asterisks (a Frappe masked `*****` cannot be revealed); `Mod+I` toggles; no `debounce`.

## 5. FormControl

Renders a field from one `type` prop (e.g. `v-for` over field definitions). Declared props: `type`, `size`, `variant` (`'subtle'|'outline'`), `label`, `description`, `error`, `required`; everything else (`v-model`, `options`, `placeholder`…) passes through. Slots forwarded by name.

| `type` | Renders |
|---|---|
| `text` (default), `email`, `number`, `search`, `tel`, `url`, `file`, `range`, `month`, `week`, `datetime-local`, any other | `TextInput` with that HTML type |
| `password` | `Password` |
| `textarea` | `Textarea` |
| `select` / `combobox` / `multiselect` | `Select` / `Combobox` / `MultiSelect` (`w-full`) |
| `checkbox` | `Checkbox` (`size="lg"` → `md`) |
| `date` / `daterange` / `datetime` / `time` | `DatePicker` / `DateRangePicker` / `DateTimePicker` / `TimePicker` — **not** native |

Gotchas: `type="autocomplete"` is gone (falls to a text box + dev error; use `combobox`). The declared `#default` slot renders nothing. Nothing checks the `v-model` shape.

## 6. FormLabel

A standalone `<label>` like the input labels. Props: `label` (required), `id` (→ `for`), `required`. 13px, `text-ink-gray-6`; no `size`.

## 7. InputLabeling + `useInputLabeling`

For an input of your own. `import { InputLabel, InputDescription, InputError, useInputLabeling } from 'frappe-ui/experimental'` (unstable; the root exports only the type `InputLabelingProps`).

| Part | Props |
|---|---|
| `InputLabel` | `id` (req), `forId`, `label`, `required`, `color: 'gray-6'\|'gray-7'`, `disabled`; slot `{ required }` |
| `InputDescription` | `id` (req), `description`, `disabled` |
| `InputError` | `id` (req), `lines: string[]` |

`useInputLabeling(props, { size?, variant?, disabled?, state?, hasLabelSlot?, hasDescriptionSlot? })` → `{ inputId, labelId, descriptionId, errorMessageId, labelledBy, describedBy, hasError, errorLines, showDescription, rendersDescription, dataAttrs }`.

```vue
<InputLabel :id="labelId" :for-id="inputId" :label="label" :required="required" />
<input :id="inputId" :aria-describedby="describedBy" :aria-invalid="hasError || undefined"
  :aria-errormessage="hasError ? errorMessageId : undefined" v-bind="dataAttrs" />
<InputError v-if="hasError" :id="errorMessageId" :lines="errorLines" />
```
Gotcha: pass `hasLabelSlot`/`hasDescriptionSlot` when you offer those slots, or `labelledBy`/`describedBy` point at nothing.

## 8. ErrorMessage

A form-level or server error block. Prop `message?: string | string[] | Error & { messages }`; renders nothing when empty; `role="alert"`, `text-sm text-ink-red-7`.
Gotchas: renders **HTML** (DOMPurify); an input's `error` is plain text in another red. A `FrappeResponseError` shows `"ValidationError: …"`: pass `serverMessage(err, fallback)` (data.md §2).

## 9. Select

One value from a short flat list, no search (Combobox for search/groups/async).

**In an NPM2 product, a field's value is never a `Select`, `Combobox` or `DatePicker` of a page's own** (decision 0070):
the kit's `ChoicePick` (choice, status, level, Link, person) and `DatePick` (date) are the one way, everywhere
(kit-lists.md). These sections are for what is not a field's value (a period, a setting of the screen) and for reading
how the kit's pickers work.

| Prop | Default | Notes |
|---|---|---|
| `modelValue` | — | `string \| number \| null`; empty = `null` |
| `options` | `[]` | `string \| { label, value, disabled?, icon?, description?, slot? }` |
| `placeholder` / `emptyText` | `'Select option'` / `'No options'` | |
| `size`, `variant`, `disabled` | | |
| `open` | `false` | `v-model:open` |
| `side`, `align`, `offset` | unset | any one switches placement (gotcha) |
| `portalTo` | `body` | |

Emits `update:modelValue` — typed `string | number | null | undefined`, so a typed handler takes the union: `(v) => save(v ?? null)`. Slots: `trigger`, `prefix`, `suffix`, `footer` (`{ open, disabled, selectedOption, clear, setOpen, close }`); `item`, `item-prefix`, `item-label`, `item-suffix`, `item-<option.slot>` (`{ item, selected }`); `empty`, `label`, `description`. `name`/`autocomplete` go to the root, other attrs to the trigger.

Gotchas
- Default menu is **item-aligned** (opens over the trigger); setting `side`, `align` or `offset` switches to a popper below it.
- `#suffix` replaces the chevron.
- The trigger hugs its value; full width only with a label/description/error, or `class="w-full"`.
- Options with `null`/`undefined` value are dropped; `''` is a real value. No groups.
- `#item-prefix` and `option.icon` also render on the trigger.
- Precedence: `#item-<slot>` fills the label region, `#item` replaces the row.

## 10. Combobox

One value with search, groups, server results or action rows.

| Prop | Default | Notes |
|---|---|---|
| `modelValue` | — | `string \| number \| null` |
| `options` | `[]` | shapes below |
| `trigger` | `'input'` | `'input' \| 'button'` |
| `query` | internal | `v-model:query` |
| `open` | `false` | `v-model:open` |
| `openOnFocus` / `openOnClick` | `false` / `true` | |
| `filterable` | `true` | client substring filter |
| `loading`, `hideSearch` (button mode) | `false` | |
| `placeholder` / `emptyText` | `'Select option'` / `'No results'` | |
| `side`, `align`, `offset`, `portalTo` | `'bottom'`, `'start'`, `4` | |

Options: a `string`; `{ label, value, icon?, description?, disabled?, slot?, slots?: { prefix?, label?, suffix?, item? } }`; an action row `{ type: 'custom', key, label, onClick({ query }), keepOpen?, condition?({ query }), icon? }`; a group `{ group, options: [...], key?, hideLabel? }`.

Emits: `update:modelValue`, `update:open`, `update:query`, `update:selectedOption`, `focus`, `blur`. Slots: `trigger` (forces button mode), `prefix`, `suffix`, `footer` (`{ open, disabled, query, selectedOption, displayValue, clear, setOpen, close }`); `search-prefix`, `search-suffix` (`{ query, setQuery, disabled, focus }`); `item…` (`{ item, query, selected }`); `group-label { group }`; `empty { query }`; `label`, `description`.

```vue
<Combobox v-model="customer" label="Customer" :options="customers" :filterable="false"
  :loading="search.loading" v-model:query="q" />
```

Gotchas
- Typed text never becomes the value: only picking an option or a custom row's `onClick` commits. In input mode, clearing the text clears the model.
- Binding `update:query` makes you the owner: the component stops resetting it on open.
- Server search: `:filterable="false"` and keep the selected option in `options`, or the trigger shows the raw value.
- A group written `{ group, items }` (old Autocomplete shape) throws a `TypeError`.
- A custom row's `condition` runs also when `filterable` is false.
- `#suffix` replaces the chevron; a clear button there needs `@click.stop` and `@pointerdown.stop`.
- Appending options (next server page) keeps highlight and scroll; any other change highlights the first row.

## 11. MultiSelect

Several values, search in the popover. Props: `modelValue: Array<string | number>` (`[]`), `options` (objects or groups as Combobox), `query`, `open`, `hideSearch`, `loading`, `filterable` (`true`), `placeholder`, `emptyText`, `size`, `variant`, `disabled`, `side`, `align`, `offset`, `portalTo`, labeling. Emits `update:modelValue`, `update:selectedOptions`, `update:open`, `update:query`, `highlight`. Slots: `trigger`, `prefix`, `suffix` (`{ open, disabled, query, selectedOptions, clear, setOpen, close }`), `summary` (+ `summary`), `footer` (+ `selectAll`), `search-prefix`, `search-suffix`, `item…`, `group-label`, `empty`, `label`, `description`.

Gotchas
- **Plain string options are silently dropped**: objects with `value` only (MultiSelect/utils.ts:48).
- Trigger: the label for one pick, "N selected" for more; `#summary` to change it.
- Default footer: Clear All, Select All — `selectAll` picks every enabled option, also those hidden by the search. `#footer` replaces both.
- A value missing from `options` stays in the model but is not shown.

## 12. Checkbox

One boolean (Switch for a setting that applies at once). Props: `modelValue: boolean | 1 | 0`, `size`, `padded` (clickable row), `disabled`, `indeterminate`, labeling. Slots `label`, `description`.
Gotchas: always **emits a boolean**, also when bound to `1`/`0` (a Frappe Check comes back `true`/`false`). No group model. `indeterminate` is visual only; the parent clears it.

## 13. RadioGroup + Radio

`RadioGroup` props: `modelValue: string | number | boolean`, `size`, `padded`, `disabled`, `orientation` (`'vertical'`), `loop` (`true`), `name`, labeling. Slots: `default` (the Radios), `label`, `description`. `Radio`: `value` (required), `disabled`, `label`, `description`, `id`.
```vue
<RadioGroup v-model="priority" label="Priority" orientation="horizontal">
  <Radio value="Low" label="Low" /><Radio value="High" label="High" />
</RadioGroup>
```
Gotchas: a `<Radio>` outside a `RadioGroup` **throws**. No `options` prop. `required`/`error` go on the group. The group is named by `aria-labelledby`.

## 14. Switch

Props: `modelValue: boolean`, `size`, `padded`, `controlPosition` (`'end'`), `disabled`, `icon`, labeling. Gotchas: trails its label in a full-width `justify-between` row (`control-position="start"` to lead); `icon` is used as a class without checking the `lucide-` prefix.

## 15. Slider

Props: `modelValue: number[]`, `min` (0), `max` (100), `step` (1), `size`, `disabled`, labeling. Emits `update:modelValue` every step, `value-commit` once at drag end.
Gotchas: the value is **always an array** (`[n]` for one handle; empty shows `[min]` without emitting). `aria-*` go to every thumb. Default `w-full` is dropped when you pass a `w-*`.

## 16. Rating

Props: `modelValue: number` (0), `max` (5), `step` (`1 | 0.5`), `disabled`, `icon`, `size`, labeling. Slot `icon({ index, side, state, value, previewValue, max })`.
Gotchas: clicking the current value or pressing `0` resets to **0**. No `readonly` (NPM2: to show a rating, use the kit's `rating` cell, founding rule 9). `step="0.5"` switches the role to `slider`.

## 17. DatePicker, DateRangePicker, DateTimePicker

`import { DatePicker, DateRangePicker, DateTimePicker } from 'frappe-ui'`; the bare calendars `DateCalendar`, `DateRangeCalendar` and `PickerShell` come from `frappe-ui/experimental`.

| Common prop | Default | Notes |
|---|---|---|
| `format` | — | dayjs format for display **and** the order typed numbers are read in; the model stays ISO |
| `size`, `variant`, `placeholder`, `disabled` | | |
| `open`, `openOnFocus` / `openOnClick` | `false` / `true` | |
| `typeable`, `clearable` | `true` | |
| `keepOpen` | `false` | |
| `min` / `max` | — | `'YYYY-MM-DD'` (DateTimePicker also with time) |
| `isDateUnavailable` | — | `(d: Dayjs) => boolean` |
| `naturalLanguage` | `true` | English phrases (`tomorrow`, `next friday`, `+5d`, `last 7 days`) |
| `weekStart` | `'sunday'` | DatePicker, DateRangePicker only |
| `side` / `align` / `offset` | `'bottom'` / `'start'` / `4` | |

| Picker | `v-model` | Empty | Extra `#actions` props |
|---|---|---|---|
| `DatePicker` | `'YYYY-MM-DD'` | `''` | `selected`, `setDate` |
| `DateTimePicker` | `'YYYY-MM-DD HH:mm:ss'` | `''` | `selected`, `time`, `setDate` |
| `DateRangePicker` (+ `dualPane`) | `[from, to]` | `[]` | `fromDate`, `toDate`, `setDate`, `setRange` |

Emits `update:modelValue`, `update:open`, `change`. Slots: `trigger`, `prefix`, `suffix` (`{ open, disabled, setOpen, close, displayLabel, inputValue }`), `actions` (shortcut column; also gets `open`, `disabled`, `setOpen`, `close`, `clear`).

```vue
<DatePicker v-model="doc.delivery_date" label="Delivery" :format="pickerFormat()" :min="today" week-start="monday" />
<!-- NPM2: pickerFormat() (kit/edit/values.ts) is the site's format; edit-rules.spec.ts fails on a date field without :format -->
<DateRangePicker v-model="period" dual-pane>
  <template #actions="{ setRange }">
    <Button variant="ghost" label="Last 7 days" @click="setRange([dayjs().subtract(6,'day'), dayjs()])" />
  </template>
</DateRangePicker>
```

Gotchas
- Cleared = `''` (`[]` for a range), not `null`. With `:clearable="false"` and an empty model the field **shows today** without emitting.
- `DateRangePicker` emits only when both ends are set.
- `DateTimePicker` emits through `dayjsSystem` (local → `systemTimezone`) but reads back with plain `dayjs`: when the zones differ the field shows the system-zone string. Test that case.
- No `#label`/`#description` slots; a `#trigger` slot drops label, description and error with the TextInput.
- Typed text commits on blur/Enter; unparsable or out of `min`/`max` reverts. With `format`, numbers read in its order (`DD-MM-YYYY`: `3/11/26` = 3 Nov). Without a year: current year. Focus+blur without edit keeps the value.
- **Phrases are English only** (`DatePicker/naturalDate.ts`): `domani`, `4 maggio` revert. In an Italian product say nothing about phrases, and set `:natural-language="false"` where an English word must not become a date.
- `weekStart` does **not** follow the dayjs locale: an Italian calendar needs `week-start="monday"`. `DateTimePicker` has no `weekStart` (follows the locale's `startOf('week')`).
- Weekday header letters and aria names are English (CalendarPanel.vue:72-78).
- `class` lands on a wrapper `<div>`; `aria-label`/`aria-labelledby` go to the input.

## 18. TimePicker

A TextInput with a popover list (not a Combobox, whatever `types.ts:2` says).

| Prop | Default | Notes |
|---|---|---|
| `modelValue` | `''` | `'HH:mm'`, `'HH:mm:ss'` if seconds were typed; always 24-hour |
| `interval` | `15` | minutes |
| `options` | `[]` | `{ value, label? }[]`, replaces the generated list |
| `format` | `'HH:mm'` | `'h:mm A'` for 12-hour display |
| `min` / `max`, `typeable`, `keepOpen`, `open`, `openOnFocus`/`openOnClick`, `placeholder` | | |

Gotchas: `update:modelValue` fires on every commit, even unchanged; `change` only on a real change. No `portalTo`.

## 19. Duration

`import { Duration, formatDuration, parseDuration } from 'frappe-ui'`. Props: `modelValue: number | null` (seconds), `format` (`'short'` `1h 30m 45s` · `'long'` · `'colon'` · a template `"hh:mm:ss"`), `largestUnit` (`'hour'`|`'day'`), `smallestUnit` (`'second'`|`'minute'`), `placeholder`, `size`, `variant`, `disabled`, labeling. Helpers: `formatDuration(seconds, format?, units?)`, `parseDuration(text, units?)`.
Gotchas: commits on blur/Enter, Escape cancels, empty saves `null`. Unreadable text shows a built-in English error unless your `error` is set. `smallestUnit="minute"` rounds to whole minutes.

## 20. FileUploader / useFileUpload / upload / FileUploadHandler

One file to Frappe's `upload_file`: `FileUploader` (UI via slot), `useFileUpload()` (reactive state), `upload()` (promise), `FileUploadHandler` (class, events). Also `UploadError`, types `UploadedFile`, `UploadOptions`, `UploadState`, `UploadErrorKind`.

| `FileUploader` prop | Default |
|---|---|
| `fileTypes` (`accept`) | — |
| `private` | **`true`** |
| `folder` | `'Home'` |
| `doctype`, `docname`, `fieldname` | — |
| `uploadEndpoint` | `'/api/method/upload_file'` |
| `optimize`, `validateFile(file)` → message \| Error \| null | — |

Emits `success` [`{ file_name, file_url, file_size, name?, is_private? }`], `failure`. Default slot `{ file, uploading, progress, uploaded, total, error, success, openFileSelector }`; root `data-state="idle|uploading|success|error"`.

```vue
<FileUploader :file-types="['.pdf']" doctype="Job" :docname="job.name" @success="(f) => attach(f.file_url)">
  <template #default="{ openFileSelector, uploading, progress, error }">
    <Button :loading="uploading" icon-left="lucide-upload" :label="uploading ? `${progress}%` : 'Upload drawing'" @click="openFileSelector" />
    <ErrorMessage :message="error" />
  </template>
</FileUploader>
```

- `useFileUpload()` → `{ upload(file, options), reset, state, isUploading, progress, error, result }`.
- `upload(file, options)` → `Promise<UploadedFile>`. `UploadOptions` are **snake_case**: `private`, `folder`, `file_url`, `doctype`, `docname`, `fieldname`, `method`, `type`, `upload_endpoint`, `optimize`, `max_width`, `max_height`, `params`, `signal`, `onProgress`, `chunkSize`.
- `UploadError`: `kind: 'file-size' | 'network' | 'server' | 'abort'`, `status`, `messages[]`, `response`.
- `new FileUploadHandler().on('start'|'progress'|'finish'|'error', fn).upload(file, options)` (no `fileUploadHandler` export).

Gotchas
- **Uploads are private by default.**
- FileUploader takes one file; its built-in words are English («Upload file», «Uploading N%»): use the default slot to localise. The slot's `message` is always `''`.
- FileUploader props are camelCase; `UploadOptions` snake_case; FileUploader has no `max_width`/`max_height`.
- `setConfig('maxFileSize', bytes)` rejects before any request (`kind: 'file-size'`); a proxy's 413 also becomes `file-size` with an English message.
- **Chunked upload** (`chunkSize` or `setConfig('uploadChunkSize')`) needs **Frappe v17+**: v16 saves each piece as a separate broken file. Leave both unset on v16.

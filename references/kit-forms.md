# Forms, fields, settings, import and export: `@/kit` in depth

Every piece of `frontend/src/kit/forms`, `kit/inputs`, `kit/settings` and `kit/transfer` that a page or a product may use,
with all its options, read from the code. The map ([kit-map.md](kit-map.md)) says which piece fits which purpose; this
file says how each one works. Founding rule 31: pick the piece that fits best, not the first one that works.

What this file does not repeat (read it there):

- The save models, the doors, the one question, the errors' timing: SKILL.md «Editing in NPM2's boilerplate» and «Declared
  forms»; `useDraft`, `EditBar`, `FieldErrorText`, `DraftCopy`, `useRecordEdit`, `EditField`, `SaveIndicator`, `LinkField`
  are `kit/edit`'s (docs/KIT.md › Modificare).
- How a field looks on each ground: SKILL.md «How fields look in NPM2's boilerplate» (here only the API of `fieldStyles`).
- frappe-ui's own controls (`FormControl`, `TextInput`, `Select`, `Combobox`, `DatePicker`, `Checkbox`, `Switch`,
  `FileUploader`…): [inputs.md](inputs.md).
- Declaring a setting on the server: [settings.md](settings.md). A document's lines: [kit-lists.md](kit-lists.md) (`DataTable
  :lines`). An edit page's frame: [kit-record.md](kit-record.md) (`RecordEditPage`).

Conventions. Import from `@/kit` unless a section says «by path». Routes are the catalogue's, under the app's base:
`/boilerplate/kit/forms` in the boilerplate (System Managers, developer mode). «Phone» is below 640 px (`useIsMobile`).
Every string a page passes is already translated (`__()`). The kit's own inputs default to `size="sm"`: on a phone give
them `:size="useFieldSize().value"` (16 px, no iOS zoom) unless a kit container (`DeclaredForm`, `SettingsSections`) does it.

## Index: what the person is doing → the piece

| The person is… | Pieces | Section |
|---|---|---|
| creating a record, or filling fields saved together | `defineForm`, `useForm`, `DeclaredForm`, `FormDialog`, `ErrorSummary`, `useUnsavedChanges`, `askToLeave`, `useFieldSize` (+ by path `DialogFrame`, `leaveQuestion`, `provideUnsavedSurface`, `unsavedSomewhere`) | [Declared forms](#declared-forms-and-the-window-they-sit-in) |
| answering questions in steps | `FormWizard` and its pure parts (`stepStates`, `canVisit`…) | [Steps](#answering-in-steps) |
| reading money under figures in memory | `computeTotals`, `lineAmount`, `roundMoney`, `TotalsSummary` | [Totals](#money-under-figures-in-memory) |
| adding files to a form | `UploadField`, `Dropzone`, `checkFiles`, `describeRules`, `createUploadQueue`, `frappeTransport`, `isImage`, `nameFromUrl` (+ by path `UploadRow`) | [Files](#adding-files-in-a-form) |
| signing in a form | `SignaturePad`, `uploadSignature`, `SCRIPT_FONT` | [Signature](#a-signature-in-a-form) |
| choosing among a few options | `ChoiceCards`, `ToggleGroup` | [Few options](#choosing-among-a-few-options) |
| choosing a date, a time, a period | `DateField`, `TimeField`, `DateCalendar`, `DateRangeCalendar`, `PeriodPicker` and the period maths | [Dates](#a-date-a-time-a-period) |
| typing a number, a code, words, a colour | `NumberInput`, `MaskedInput` and the masks, `PinInput`, `TagsInput`, `ColorPicker` (+ by path `ColorPanel`) | [Typing](#a-number-a-code-free-words-a-colour) |
| picking a node of a hierarchy | `TreeSelect`, `filterTree`, `visibleRows`, `toggleInTree`, `pathOf` | [Tree](#a-node-of-a-hierarchy) |
| renaming a title in place | `InlineEdit` | [Title](#a-title-changed-in-place) |
| using a row of tools | `Toolbar`, `ToolbarButton`, `ToolbarSeparator`, `ToolbarToggleGroup` | [Tools](#a-row-of-tools) |
| (building a kit control) | by path `fieldStyles`, `FieldFrame` | [Looks](#the-look-of-a-field-by-path) |
| choosing how the company works | `useSettings`, `SettingsSections`, `SettingRow`, `SettingSource`, `FromWhenDialog`, `OverridesDialog`, `declaredSettingsDoor`, `parseRange`, `hoursRangeText` | [Settings](#settings-of-a-level) |
| taking records out to a file, or in from one | `exportList`, `importRoute` (+ by path `ImportWizard`) | [Transfer](#export-and-import) |
| (old pages only) | `useAutosave`, `SavedNote`, `autosaveReducer` | [Deprecated](#deprecated-never-in-a-new-screen) |

Which piece, when two look alike:

- A record's fields in a dialog or an edit page → `defineForm` + `DeclaredForm`, never `FormControl`s bound one by one
  (SKILL.md «Declared forms»). A field a page draws itself (a filter, a sign-in) may be frappe-ui's or the kit's.
- A date in a form → `DateField` (the site's order, typed by parts); a date always on screen → `DateCalendar`; a report's
  period → `PeriodPicker`; frappe-ui's `DatePicker` only with `:format="pickerFormat()"` (edit-rules guard).
- A number → `NumberInput`, never `TextInput type="number"`. A code with a shape → `MaskedInput`.
- A few explained options → `ChoiceCards`; a few plain words → frappe-ui `Select`/`TabButtons`; pressed-or-not buttons →
  `ToggleGroup`. A switch between views of records is never any of them (founding rule 30).
- Free values → `TagsInput`; known values → frappe-ui `MultiSelect`; one node of a tree → `TreeSelect`; ordered picks →
  `PickList` (kit/data).
- Files as a form's value → `UploadField`; a record's files → `RecordFiles`; a signature in a form → `SignaturePad`; a
  document's signature → `RecordSignatures` (decision 0035).

---

## Declared forms and the window they sit in

Decision 0051. The fields come from the DocType through `boilerplate.api.edit.form` (the person's permissions), the
declaration adds what the DocType cannot say, the draft (`useDraft`) saves on Save. Pure parts tested in
`tests/unit/declared-form.spec.ts`.

### `defineForm`

**For** declaring a form once, beside its resource (`pages/<resource>/form.ts`, in a function so its words translate when
the page asks): the new record's dialog (`create`) and the edit page (`sections`). **Not for** fields that stand alone and
save at once (`useRecordEdit` + `EditField`), nor a document's lines (a section `lines: true` hands them to `DataTable
:lines`).

```ts
import { defineForm } from '@/kit'            // pages in the repo also take it by path: '@/kit/forms/declaredForm'

export function instrumentForm() {             // pages/instruments/form.ts
  return defineForm({ doctype: 'Boilerplate Instrument', what: __('the new instrument'),
                      create: ['title', 'maker', 'model', 'serial_no'] })
}

export function workOrderForm<T extends Record<string, unknown>>(door: DraftDoor<T>) {   // pages/examples/workOrders.ts
  return defineForm<T>({
    what: __('the work order'), door, tables: LINES_TABLE,
    sections: [
      { key: 'customer', label: __('Customer and site'), description: __('Who the work is for…'), fields: ['customer', 'site'] },
      { key: 'job', label: __('The job'), columns: 4, fields: ['subject', 'day', 'start', 'hours', 'priority', 'technician'] },
      { key: 'lines', label: __('Lines'), lines: true },
      { key: 'notes', label: __('Notes'), columns: 1, fields: ['notes'] },
    ],
    fields: {
      customer: { type: 'link', label: __('Customer'), required: true, own: true, span: 2 },
      hours: { type: 'float', validate: (v) => (typeof v === 'number' && v > 12 ? __('At most 12 hours a day.') : null) },
    },
    hide: ['naming_series'],
    validate: (values, outcome) => (outcome === 'confirm' && !values.technician ? { technician: __('Choose who goes.') } : {}),
  })
}
```

`defineForm(decl)` returns `decl` unchanged (typing only). **Every key of `FormDecl<T>`:**

- `doctype?: string` — the DocType; its fields come from the server. Without it the records are in memory: every field
  must declare its `type`, and `door` is required.
- `what: string` — what is lost, for the leave question: «Leave the work order without saving?».
- `sections?: FormSectionDecl[]` — the edit page's sections in order. Default: the DocType's own Section Breaks (each
  `columns: 2`), hidden fields left out.
- `create?: string[]` — the new record's dialog fields, in order. Default: the DocType's required fields and those «in
  quick entry»; if there are none, every visible field.
- `fields?: Record<string, FormFieldDecl>` — what the declaration says of a field, by name (below).
- `hide?: string[]` — fields never shown here (a code the system writes, a field another page changes).
- `validate?: (values: T, outcome: string) => Record<string, string>` — a check of the whole record: errors by field key;
  `outcome` is the Save asked for (`'save'`, `'draft'`, `'confirm'`…).
- `door?: DraftDoor<T>` — where Save goes when the records are not a DocType's (`{ save }` in memory).
- `tables?: DraftTables` — the draft's child tables: each changed row counts as one change («3 lines changed»).

**`FormSectionDecl`:** `key: string` (also the key the page's `:lines` uses); `label?`; `description?`; `fields?: (string |
{ field: string } & FormFieldDecl)[]` (a name, or a field declared inline); `lines?: boolean` (a document's lines);
`columns?: 1 | 2 | 3 | 4` (on a wide screen, default 2; one on a phone).

**`FormFieldDecl`, every key** (each wins over what the DocType says):

- `label?: string` — default the DocType's label.
- `type?: CellType` — the control; default from the fieldtype; required without a DocType.
- `options?: GridOption[] | ((values) => GridOption[])` — a Select's own options (translated `{ value, label, theme?, hint? }`)
  or a link's records in memory. The server's `choices`, when it sends them, win.
- `doctype?: string` — a Link's DocType, searched on the server (default the DocType's).
- `required?: boolean | ((values) => boolean)` — default the DocType's `reqd`, else its `mandatory_depends_on`.
- `readOnly?: string | ((values) => string | null)` — why it may not change now, in words. The server's reason comes first.
- `show?: (values) => boolean` — shown only when it holds; default the DocType's `depends_on`.
- `default?: unknown | (() => unknown)` — a new record's value when the server's is empty.
- `validate?: (value, values) => string | null` — the field's own check: the error, or null.
- `description?: string` — a line under the field (default the DocType's help); hidden while the field shows an error.
- `precision?: number` — decimals shown (default the DocType's).
- `span?: 1 | 2 | 3 | 4` — columns taken in its section; default 2 for a long text, an HTML text, a link, a dynamic link, an
  e-mail; 1 otherwise. The create dialog caps it at 2.
- `own?: boolean` — the page draws it in `DeclaredForm`'s slot `#field-<name>` (a link that creates on the spot).

**Every `type` (`CellType`) and the control `DeclaredForm` draws for it** (`GridField`, the same as a row's pop-up; a
DocType's fieldtype maps as shown):

| `type` | From fieldtype | Control |
|---|---|---|
| `data` | Data, Phone, Barcode (Data/Email → e-mail input) | `TextInput` (`type` email / tel / url from the fieldtype) |
| `int`, `float`, `currency`, `percent` | Int, Long Int, Float, Currency, Percent | `NumberInput` (`int`: 0 decimals; `currency` with the column's currency) |
| `check` | Check | `Checkbox` (stores 1/0; a null check starts at 0) |
| `select` | Select, Autocomplete | `Select` up to 12 options, `Combobox` (searchable) above |
| `link`, `dynamic-link` | Link, Dynamic Link | `Combobox` searching the server (`doctype`), or the declared `options` |
| `date` | Date | `DateField` |
| `datetime` | Datetime | a fieldset: `DateField` + `TimeField` |
| `time` | Time | `TimeField` |
| `duration` | Duration | frappe-ui `Duration` |
| `rating` | Rating | frappe-ui `Rating` |
| `color` | Color | `ColorPicker` |
| `text` | Small Text, Text, Long Text, Code | `Textarea` (3 rows) |
| `html` | Text Editor, HTML Editor, Markdown Editor, JSON | **a plain `TextInput`**: declare it `own` |
| `attach` | Attach, Attach Image | **a plain `TextInput`** of the URL: declare it `own` (an `UploadField`) |
| `readonly` | Read Only, unknown types | `TextInput` (the server marks such fields not writable: text with why) |

**Rules and guards.** Founding rule 1 (one form, declared), 9 (read-only is text with its reason), 12 (on Save). SKILL.md
«Declared forms»: never `FormControl`s bound one by one for a record's fields, never `FormLayout` of `@framework/ui`, never
`DocForm` (retired). `tests/unit/declared-form.spec.ts` holds the resolution (sections, `depends_on`, read-only reasons,
checks, start values). **Live:** `/kit` › Records (`visitForm` in `pages/KitCatalog.vue`, in memory);
`pages/instruments/form.ts`; `pages/examples/workOrders.ts`.

**Gotchas.** A name in `create`/`sections` the server did not send (the person may not read it, or a typo) is dropped
without a word unless the declaration gives it a `type`. Without `doctype` and without `create`, the create part is empty.
`depends_on` `eval:` expressions run as Frappe's form runs them (`doc` = the values); one that throws counts as true (shown,
required). `startValues` never puts a field the person cannot write in the draft: do not read it from `form.draft.draft`.
A field `own` without its slot draws nothing.

### `useForm`

**For** a declared form at work: the DocType's fields read once with the person's permissions, the sections of the part,
the draft that saves them. **Not for** a draft with no declaration (`useDraft` straight).

```ts
const form = useForm(instrumentForm())                         // a new record (part 'create')
function startNew(defaults = {}) { form.start(defaults); open.value = true }   // pages/instruments/InstrumentsList.vue

const wo = useForm(workOrderForm<Form>({ save: saveOrder }), { // pages/examples/WorkOrderForm.vue
  part: 'edit',
  name: () => existing.value?.id ?? null,
  draft: { initial: () => (existing.value ? fromOrder(existing.value) : blank()), validate: check, label: labelOf,
           focus: (key) => formRef.value?.focusField(key), keepCopy: true, outcome: 'confirm',
           sendUnchanged: (o) => o === 'confirm' && existing.value?.status === 'Draft' },
})
```

`useForm<T>(decl: FormDecl<T>, options?: UseFormOptions<T>)`. **Options:**

- `name?: MaybeRefOrGetter<string | null | undefined>` — the record changed; empty: a new one. Watched: a new name reloads.
- `part?: 'create' | 'edit'` — default `'edit'` with a name, `'create'` without.
- `draft?` — what `useDraft` takes beyond the declaration (all of `DraftOptions` except `doctype`, `what`, `door`,
  `tables`): `initial` **replaces** the server's values (memory, examples); `validate` **adds** to the declared checks;
  `focus`, `keepCopy`, `guard`, `errorKey`, `outcome`, `sendUnchanged`, `ask`, `timing`; and `label?: (key) => string |
  undefined` for keys the declaration does not know (a line's cell), else the field's label.

**Returns** `{ decl, part, sections, fieldOf(key), draft, loading, error, reload, start(values?) }`: `part` and
`sections` (`ResolvedSection[]`) are computed; `draft` is the `useDraft` handle (`draft.draft`, `dirty`, `errors`,
`save`…); `loading`/`error` the read of `api.edit.form`; `reload()` reads again; `start(values)` starts a new record with
what the page knows already (a list's filters, a link) and resets the draft. The type `Form` is what `DeclaredForm` takes.

**States.** `loading` until the fields come (true at once with a `doctype`); `error` when the read fails. A reload while
the draft is dirty keeps the person's values. **Rules:** saving goes through `api.edit.save` (or `door`), errors back by
field (decision 0022). **Live:** `pages/instruments/InstrumentsList.vue`, `pages/examples/WorkOrderForm.vue`.

**Gotchas.** With a `doctype` it calls the server as soon as it is created, dialog open or not. The page must pass
`draft.focus` to `DeclaredForm`'s `focusField` for errors on a line's cell (`lines.<row>.<field>`) or on the lines' «Add»:
the draft's default focus only finds plain fields by id. Call `start()` before opening a new record's dialog, or the last
one's values stay.

### `DeclaredForm`

**For** drawing a declared form's part: `part="create"` inside `FormDialog`, `part="edit"` inside `RecordEditPage` with
`EditBar`. **Not for** a row's own fields in a table (its pop-up is the table's) or a settings surface (`SettingsSections`).

```vue
<FormDialog v-model:open="showNew" :draft="form.draft" :title="__('New instrument')"
            :submit-label="__('Create instrument')" another @saved="onCreated">
  <DeclaredForm :form="form" part="create" />
</FormDialog>

<RecordEditPage :record="record" :name="id === 'new' ? null : id" :view="view">
  <form novalidate @submit.prevent="bar?.run('confirm')" @focusout="d.onFocusout">
    <DraftCopy :draft="d" />  <ErrorSummary :draft="d" />
    <DeclaredForm ref="formRef" :form="wo" part="edit" :lines="{ lines }" currency="EUR" :readonly="readonly">
      <template #field-customer="{ id, error, size }"><LinkField :id="id" :size="size" :error="error" … /></template>
      <template #after-customer><RouterLink …>{{ __('Open {0}', [name]) }}</RouterLink></template>
    </DeclaredForm>
    <EditBar ref="bar" :draft="d" :outcomes="outcomes" />
  </form>
</RecordEditPage>
```

**Props:** `form: Form` (from `useForm`); `part?: 'create' | 'edit'` (default the form's); `lines?: Record<string, Lines>`
(a document's lines by the key of their section, default `{}`; build them with `useLines(useLinesSource(() =>
form.draft.draft, …))`); `currency?: string` (draws `LinesTotals` under the lines in that currency); `readonly?: boolean`
(nothing changes: every field is text, no «Add line»; the record's reason is said once by the page's banner).

**Slots:** `#field-<name>` for an `own` field: `{ field: ResolvedField, id, error: string | null, value, set(v),
readonly: string | boolean, size: 'sm' | 'lg' }` — give the control `id` (the error summary's links focus it).
`#after-<name>`: `{ field, value }`, a line under any field. **Exposed:** `focusField(key)` — a field's control, a line's
cell (`<section>.<row>.<field>`, opened in its pop-up) or the lines' «Add» (`<section>`). No events: values go into the
draft.

**Looks.** `create`: one column on a phone, two on a computer, `span` capped at 2. `edit`: each section's title and
description in a 14 rem column beside its fields on a computer (above them on a phone), sections ruled apart; a lines
section is `DataTable :lines`, `LinesAdd`, `LinesTotals` (with `currency`), its count beside its title. Fields: gray boxes
(ground `form`), the error under each in the one red, the `*` for required.

**States it draws** (never by hand): `ErrorState` with Retry when the fields fail to load; `FormSkeleton` while they
load; required, shown and read-only as the DocType and declaration say, live while the values change; a read-only field
as text with its reason; a text that is not a value stays in its field, marked, and the draft keeps the old value.

**Phone:** `size="lg"` (16 px) for every control; one column. **Keyboard:** what is typed reaches the draft before
Enter or Ctrl/⌘+S sends it (`flush` on keydown, not in a textarea). **Rules:** founding rules 8, 9, 10, 11, 18, 22 (lines).
**Live:** `/kit` › Records; `pages/examples/WorkOrderForm.vue` (edit page with lines), `pages/instruments/InstrumentsList.vue`
(dialog).

**Gotchas.** A `lines: true` section without its entry in `:lines` draws only its heading. `html` and `attach` fields are
plain text inputs unless `own`. No `currency`: no totals under the lines.

### `FormDialog`

**For** a few fields saved together in a window: a new record with few fields, a section's «Edit», one change on a
selection, a linked record created on the spot (`detour`). **Not for** more than one section or a document's lines
(`RecordEditPage`), nor a question (`ask.confirm` / `ask.danger`).

```vue
<FormDialog v-model:open="open" :draft="d" :title="__('New note')" :submit-label="__('Create note')"
            another :keep="['city']" @saved="({ name, another }) => …">
  <DeclaredForm :form="form" part="create" />   <!-- or controls with v-bind="d.bind('title')" -->
</FormDialog>

<!-- a link that creates: the same window becomes the new record's form, with «Back» -->
<FormDialog … :detour="adding ? { draft: c, title: __('New customer'), submitLabel: __('Create customer') } : null"
            @detour-saved="({ name }) => { q.draft.customer = name; adding = false }" @back="adding = false">
  <LinkField v-model="q.draft.customer" :create="(text) => { c.start({ name: text }); adding = true }" … />
  <template #detour><DeclaredForm :form="customerForm" part="create" /></template>
</FormDialog>
```

**Props:** `title: string`; `submitLabel: string` (the outcome, named: «Create note»); `draft?: AnyDraft` (required in
practice); `another?: boolean` («Create and add another»: saves, keeps `keep`, empties the rest, cursor to the first field,
announced); `keep?: string[]` (default `[]`); `size?: 'sm' | 'md' | 'lg' | 'xl' | '2xl' | '4xl'` (default `'md'`; `4xl`
for lines); `danger?: boolean` (red submit); `error?: string | null` (a refusal of the page's, above the buttons, added to
the draft's); `detour?: { draft, title, submitLabel } | null`; `frozen?: boolean | 'dialog' | 'sheet'` (drawn in place,
only for `/kit/states`). Deprecated, without a draft: `what?`, `dirty?`, `loading?` and the `submit` event.
**Model:** `v-model:open` (default false).

**Events:** `saved({ name, title?, another, unchanged? })` — with a draft, after Save; `another`: the dialog stays.
`detour-saved({ name, title? })` — the detour's record exists: put it in the field and clear `detour`. `back()` — back
from the detour. `submit()` — deprecated (no draft). **Slots:** default (the fields), `#detour` (the detour's fields).
No exposed methods.

**States it draws:** `DraftConflicts` above the form, `ErrorSummary` (from two errors), the draft's refusal in words above
the buttons, «N changes not saved» beside them on an existing record, «This takes a moment…» when slow, the submit's
`loading`. Save is never disabled (rule 6 of MODIFICA). A dialog closed with nothing to lose starts clean next time.

**Phone:** a `BottomSheet` with `SheetClose` (×), the main button full width pinned at the foot above the safe area,
«Create and add another» above it; a swipe down asks the question and the sheet comes back if the person stays.
**Keyboard and a11y:** the first field has the focus (computer); Enter and Ctrl/⌘+Enter submit, Ctrl/⌘+S saves, anywhere
in the dialog; ×, Escape, a click outside ask «Save · Discard · Stay» when dirty; announcements are polite live text.

**Rules and guards:** decision 0025 D5 — no «Cancel», «Close» or «Done» among its buttons (it has no `cancelLabel`):
`tests/unit/one-way-sources.spec.ts`. Every `FormDialog` has `:draft`: `tests/unit/edit-rules.spec.ts`. Never a dialog over
a dialog: `detour`. **Live:** `/kit/editing?how=save` (`pages/kit/EditingSaveDemo.vue`), `/kit/states`
(`pages/kit/states/DialogTile.vue`), `pages/instruments/InstrumentsList.vue`.

**Gotchas.** Without `:draft` nothing saves by itself and the guard test fails. `keep` names draft keys, not labels.
After `saved` with `another: false` the dialog closes itself; do not also set `open` from the page.

### `DialogFrame`

By path: `@/kit/forms/DialogFrame.vue`. **For** drawing a dialog's or a sheet's chrome open and still, without overlay or
focus trap, so several states stand side by side: only `/kit/states` (docs/STATI.md). **Not for** any real screen (a real
dialog is `FormDialog`, a question `ask`). **Props:** `title: string`; `message?`; `sheet?: boolean` (a phone's sheet);
`size?: 'xs' | 'sm' | 'md' | 'lg' | 'xl' | '2xl' | '4xl'` (default `'md'`); `closable?` (default true); `danger?` (red badge).
**Event:** `close`. **Slots:** default, `#actions`. **Live:** `pages/kit/states/SaveStates.vue`, `ManyStates.vue`.

### `ErrorSummary`

**For** a long form's errors in one box above it (GOV.UK), each a link to its field. **Not for** a single field's error
(the field shows it) or a dialog/edit bar's form (`FormDialog`, `FormWizard` draw it already; `EditBar` does not, so an
edit page puts `<ErrorSummary :draft="d" />` above its form).

```vue
<ErrorSummary :draft="d" />                                                     <!-- all done for you -->
<ErrorSummary ref="summary" :errors="list" @select="(key) => focusField(key)" /> <!-- by hand: summary.value?.focus() -->
```

**Props:** `draft?: AnyDraft`; `errors?: FieldError[]` (`{ key, label, message }`, used without a draft); `title?:
string` (default «Fix 1 field to continue» / «Fix {0} fields to continue»). **Event:** `select(key)`. **Exposed:**
`focus()`. **States:** with a draft it shows from two errors (or one out of view), takes the focus after a failed Save, a
link focuses its field. **A11y:** `role="alert"`, `tabindex="-1"`, titled. **Live:** `/kit/states`; `pages/quotes/QuoteRecord.vue`.
**Gotcha:** with a draft, `errors` is ignored.

### `useUnsavedChanges`

**For** a page with work not yet saved that is not a draft's (a draft calls it for you): leaving through the app asks the
one question; closing the tab gets the browser's own question. **Not for** a dialog (it asks through `askToLeave`).

```ts
const { leave, confirmDiscard } = useUnsavedChanges(dirty, { what: __('the work order'), count: changes, save })
async function saveAndGo() { await create(); leave(); router.push(…) }
```

`useUnsavedChanges(dirty: MaybeRefOrGetter<boolean>, options?: UnsavedChangesOptions)`. **Options:** `what?` («the work
order» → «Leave the work order without saving?»); `count?: MaybeRefOrGetter<number>` («3 changes are not saved yet.»);
`save?: () => Promise<boolean>` (adds «Save»; true lets the move go on); `title?`, `message?` (when `what`/`count` cannot
say it); `confirmLabel?`, `cancelLabel?` (deprecated, ignored). **Returns** `{ leave(), confirmDiscard(): Promise<boolean> }`.

Guards `onBeforeRouteLeave` and a move to another record of the same page (`/x/1` → `/x/2`); `beforeunload`. Under a
surface that called `provideUnsavedSurface()` it registers there instead. **Rules:** the question's words are the same
everywhere (decision 0022 rule 7: «Save · Discard · Stay»), focus on Stay. Test: `tests/unit/unsavedChanges.spec.ts`.
**Live:** `/kit/states`; `settings/panels/RolesPanel.vue`. **Gotchas:** call it in a routed page's setup; after a save that
navigates, `leave()` first or the guard asks.

### `askToLeave`

**For** the one question asked now: a window closing, a step back that loses work. `askToLeave(options?:
UnsavedChangesOptions): Promise<LeaveAnswer>` → `'save' | 'discard' | 'stay'`. Buttons Discard (red subtle), Stay (focus),
Save (only with `options.save`). Escape, × and a click outside answer `'stay'`. It only asks: the caller saves or discards.
**Live:** `FormDialog`; `settings/panels/RolesPanel.vue`. Never a question of one's own (`one-way-sources.spec.ts` refuses
`dialog.confirm` outside `ask`).

### `leaveQuestion`

By path: `@/kit/forms/useUnsavedChanges`. `leaveQuestion(options): LeaveQuestion` — the question's `{ title, message,
buttons: { label, answer, variant, theme?, autofocus? }[] }` without asking it; for drawing it frozen
(`pages/kit/states/SaveStates.vue`). Pure.

### `provideUnsavedSurface`

By path: `@/kit/forms/useUnsavedChanges`. **For** a surface over the page that is no route (the Settings dialog, a row's
window): every `useUnsavedChanges`/`useDraft` under it registers here. Returns `{ confirm(): Promise<boolean> }` — asks
once for all dirty work (summing counts; Save only if every piece can save) and resolves true when the surface may close.
Call in the surface's setup. Users: `settings/SettingsDialog.vue`, `kit/lists/table/RowWindow.vue`.

### `unsavedSomewhere`

By path: `@/kit/forms/useUnsavedChanges`. `unsavedSomewhere(): boolean` — some page or window has unsaved work now; for
who must not get in the way (a guide waits: `kit/guides/guides.ts`).

### `useFieldSize`

**For** a control a page draws itself: `lg` on a phone (16 px, iOS does not zoom), `sm` elsewhere. `useFieldSize():
ComputedRef<'lg' | 'sm'>`. `const size = useFieldSize()` → `<FormControl :size="size" />`, `<DateField :size="size" />`.
Kit containers (`DeclaredForm`, `SettingsSections`, `FormWizard`'s buttons) size themselves. **Live:** `/kit/editing`;
`pages/notes/NotesList.vue`. **Rule:** founding rule 18.

---

## Answering in steps

### `FormWizard`

**For** a guided order where answers decide the next questions (a new customer, a site survey, an onboarding, the
import): steps beside the form, Back, Skip, Next, Finish. **Not for** a form that fits on one page (`FormDialog`,
`DeclaredForm part="edit"`), nor showing the steps of a process others move (`Timeline`). `Stepper` (kit/display) is what
it draws.

```vue
<FormWizard v-model:step="step" :steps="steps" :submit="create" :dirty="dirty" :title="__('New customer')"
            @focus-field="(key) => fields[key]?.focus()" @finish="done">
  <template #step-customer="{ errors }">
    <FormControl v-model="form.customer" :label="__('Customer')" :error="errors.customer" />
    <MaskedInput v-model="form.vat" preset="partita-iva" :label="__('Partita IVA')" :error="errors.vat" />
  </template>
  <template #review="{ steps, passed, goTo }">… <Button :label="__('Edit')" @click="goTo('customer')" /></template>
</FormWizard>
<!-- steps: [{ key: 'customer', title: __('Customer'), icon: 'lucide-user-round',
              validate: async () => [{ key: 'vat', label: __('Partita IVA'), message: '…' }] }, …] -->
```

With a draft: `<FormWizard :steps :draft="d">` — Finish saves the draft; the server's errors go back to the step whose
`fields` holds them.

**Props:** `steps: WizardStep[]`; `linear?: boolean` (default true: a step ahead opens only once those before are done or
skipped; false: any step opens, Finish checks all and opens the first that fails); `layout?: 'vertical' | 'horizontal'`
(default `'vertical'`: steps in a 13 rem column beside the form from 768 px; `horizontal`: a row above); `title?` (the
accessible name); `submit?: () => unknown` (runs on Finish once every step passes; a rejection shows its message above the
buttons and keeps the form); `finishLabel?` (default «Finish»); `reviewTitle?` (default «Review»), `reviewDescription?`
(default «Check everything, then finish.»); `dirty?: boolean` + `unsaved?: UnsavedChangesOptions` (the leave guard without a
draft); `draft?: AnyDraft` (then `dirty` and `submit` are not needed). **Model:** `v-model:step` — the current step's key
(default the first).

**`WizardStep`:** `key` (also the slot `#step-<key>`); `title`; `description?`; `icon?` (a lucide class written literally);
`optional?` (Skip); `validate?: () => FieldError[] | null | void | Promise<…>` (sync or async, the server too; a throw is one
form-level error); `fields?: string[]` (the draft's fields this step asks).

**Events:** `finish()`, `focusField(key)` (a summary link or the one error: focus that field), `change(key)`.
**Slots:** `#step-<key>` and default: `{ step, errors: Record<field, message>, next, back }`; `#review`: `{ steps, passed(key),
goTo(key) }` — its presence adds a last «Review» step. **Exposed:** `next()`, `back()`, `skip()`, `goTo(key)`, `reset()`.

**States:** each step's mark `done`, `current`, `upcoming`, `error`, `skipped`, `loading` (while its check runs); errors in
an `ErrorSummary` from two (one error: its field gets the focus); while errors show the step re-checks itself 400 ms after
each input; Finish shows `loading` while saving. `DraftCopy` at the top with a draft that keeps a copy.

**Phone:** «Step 2 of 4» and a progress bar instead of the steps; buttons `lg`. **Keyboard and a11y:** each step a `<form
novalidate>`: Enter in a field is Next; the step's heading takes the focus on every change and the new step is announced;
the field being typed commits before the check; Next has `mousedown.prevent` so a field's blur check cannot push it away.

**Rules:** the one question (rule 12 / MODIFICA rule 7) through `useUnsavedChanges` or the draft. **Live:** `/kit/forms`
(`pages/kit/FormsDemo.vue`), `/kit/states` (`WizardTile.vue`); `pages/examples/ContractRenew.vue`; `ImportWizard`. Pure
parts tested in `tests/unit/kit-forms.spec.ts`.

**Gotchas.** A `step` key that is not in `steps` resets to the first step. Without `@focus-field` (and without a draft) a
single error's field is not focused. A `validate` error with `key: ''` always shows the summary.

The pure parts below are exported for a wizard of one's own state (a server-driven flow), from `kit/forms/wizard.ts`. A
`WizardTrack` is `{ done: string[], skipped: string[], failed: string[] }`.

### `emptyTrack`

`emptyTrack(): WizardTrack` — nothing done yet.

### `markChecked`

`markChecked(track, key, passed: boolean): WizardTrack` — after a step's check: done when it passed, failed otherwise.

### `markSkipped`

`markSkipped(track, key): WizardTrack` — after «Skip»: counts as passed without answers.

### `stepStates`

`stepStates(keys: string[], current: string, track, busy = false): StepState[]` — each step's `StepState`
(`'done' | 'current' | 'upcoming' | 'error' | 'skipped' | 'loading'`), for `Stepper`'s `state`.

### `isPassed`

`isPassed(track, key): boolean` — done or skipped.

### `canVisit`

`canVisit(keys, index, from, track, linear): boolean` — back always; ahead in a free wizard always; in a linear one only
when every step before is passed (the current one's check runs on the way, the caller's).

### `firstUnfinished`

`firstUnfinished(keys, track): number` — the first step not passed (−1 when all are).

### `toErrors`

`toErrors(result: WizardErrors): FieldError[]` — what a check returned as a list (empty messages dropped).

### `errorsByField`

`errorsByField(errors: FieldError[]): Record<string, string>` — the first message per field key, for a step's slot.

---

## Money under figures in memory

A real document's money is the server's (decision 0053, [domain.md](domain.md): `npm2_core.trade.totals.apply`; the page
shows the figures with `formatCurrency` and **never sums**). These pieces are for showcases and figures in memory that are
not a lines kit's (a document's lines have `LinesTotals`). Tested in `tests/unit/lineTotals.spec.ts`.

### `computeTotals`

`computeTotals(lines: TotalsLine[]): Totals` — the Italian invoice's way: a line's amount `qty × price` less its discount,
to the cent; VAT per rate on the sum of that rate's lines (the «riepilogo IVA»), rounded once per rate; total = taxable +
VAT. `TotalsLine`: `{ qty, price, discount? (percent 0–100, clamped), vat? (percent) }` (null counts as 0). `Totals`:
`{ lines: LineAmount[], subtotal, discount, taxable, vatGroups: { rate, base, tax }[] (highest rate first, zero bases
dropped), vat, total }`. **Live:** `/kit/lines`; `pages/examples/customers.ts`. **Gotcha:** never on a real document.

### `lineAmount`

`lineAmount(line: TotalsLine): LineAmount` → `{ gross, discount, amount }`, each rounded to the cent.

### `roundMoney`

`roundMoney(value: number, decimals = 2): number` — half away from zero, without binary drift (1.005 → 1.01); −0 → 0.

### `TotalsSummary`

**For** the money lines under figures that are no lines kit's: subtotal, discount, VAT per rate («on € 480,00»), total on
its own rule. **Not for** a document's lines (`LinesTotals`) or a real document (the server's figures, shown as text).

```vue
<TotalsSummary :rows="[
  { label: __('Subtotal'), value: t.subtotal },
  { label: __('Discount'), value: t.discount, negative: true },
  ...t.vatGroups.map((g) => ({ label: __('VAT {0}%', [g.rate]), hint: __('on {0}', [formatCurrency(g.base)]), value: g.tax })),
  { label: __('Total'), value: t.total, strong: true },
]" />
```

**Props:** `rows: TotalsRow[]` — `{ label, value: number | null, hint?, strong?, negative? }`; `currency?` (default the
site's). Right-aligned tabular figures (`formatCurrency`), a `<dl>`. Same on a phone. **Live:** `/kit/lines`;
`pages/examples/complex/expenseLines.ts`. **Gotcha:** `negative` only adds «−» when the value is non-zero; rows are keyed
by `label` (two rows with one label collide).

---

## Adding files in a form

### `UploadField`

**For** a form field whose value is files (a request's photos, a delivery note's scan): dropped or chosen, checked,
uploaded at once. **Not for** a record's files (`RecordFiles`, decision 0050), a document register (kit/files), a signature
(`SignaturePad`), the frappe-ui `FileUploader` in an NPM2 screen.

```vue
<UploadField v-model="visit.photos" multiple layout="grid" accept="image/*" :max-size="10 * 1024 * 1024"
             :label="__('Photos of the boiler')" doctype="Maintenance Visit" :docname="visit.name" />
<UploadField v-model="order.delivery_note" accept=".pdf,image/*" :label="__('Delivery note')" objects
             @remove="(v) => deleteFile(v)" />
```

**Props:** `multiple?`; `accept?` (as the input's: `image/*,.pdf`); `maxSize?` (bytes per file); `maxFiles?` (default 1
unless `multiple`); `layout?: 'list' | 'grid'` (default `'list'`; `grid`: square tiles with thumbnails); `label?`;
`description?` (default: the rules in words, «PDF or images · up to 10 MB · at most 5 files»); `error?`; `required?` (the
`*` only); `disabled?`; `objects?` (the value holds `UploadedFileRef`s); `private?` (default true); `doctype?`,
`docname?`, `fieldname?` (attach the File to that document); `folder?`; `optimize?` (shrink large images on the server);
`transport?: UploadTransport` (another way to the server: tests, a demo). **Model:** `UploadValue | UploadValue[] | null` —
URLs (`multiple`: a list; else one or null); with `objects` `{ url, name, size?, type?, fileDoc? }`.

**Events:** `reject(files: RejectedFile[])` (`{ file, reason: 'type' | 'size' | 'count', message }`), `uploaded(item:
UploadItem)`, `remove(value: UploadValue)`. No slots, nothing exposed.

**States it draws:** each file waiting, uploading with its percent (two at a time), failed with the reason and Retry, done
with its size; Stop while it goes, Remove; refusals in words under the field («foto.jpg is larger than 5 MB.»); the drop
zone compact once files are there («Add more files», «Replace the file»), gone when the field is full; the label, help and
error (`FieldFrame`). **Phone:** the same; the drop zone opens the system picker (camera included for `image/*`).
**A11y:** the zone is a button (Enter/Space); uploads, failures and removals are announced; Retry/Remove buttons named
with the file. **Live:** `/kit/forms`; `pages/examples/PhotoField.vue`, `pages/examples/TechnicianRecord.vue`.

**Gotchas.** Removing a file takes it out of the value only: deleting the File on the server is the page's (`@remove`).
Without `multiple`, a new file replaces the old one. `required` is not checked by the field: the draft's `validate` asks it.
The value changes only when an upload ends: a form saved while a file is still uploading does not carry it.

### `Dropzone`

**For** the place files are dropped or chosen, inside a piece of one's own (the import's file step). It only emits the
files: checking and uploading are yours (`checkFiles`, `createUploadQueue`) or `UploadField`'s. **Not for** a form field of
files (`UploadField`).

```vue
<Dropzone accept=".csv,.xlsx" :description="__('CSV or Excel, up to 10 MB')" @files="take" />
```

**Props:** `accept?`; `multiple?` (otherwise only the first file is emitted); `disabled?`; `title?` (default «Drop files
here, or choose them»); `description?`; `compact?` (one line); `invalid?` (red dashed border); `labelledby?`,
`describedby?` (ids of a label and help outside). **Event:** `files(files: File[])`. **Exposed:** `open()` (the picker).
**States:** dragging («Drop to add», darker ground), disabled, invalid. **A11y:** `role="button"`, Enter/Space open the
picker; the same file can be chosen again. **Live:** `/kit/forms`; `kit/transfer/ImportWizard.vue`.

### `UploadRow`

By path: `@/kit/forms/UploadRow.vue`. **For** one file on its way, the same wherever files are sent (a list of
`UploadField`, the documents page): thumbnail or glyph, name, where it is, Retry / Stop / Remove. **Props:** `item:
UploadItem`; `disabled?`; `status?` (other words for where it is: «Waiting for the connection»). **Events:** `retry`,
`stop`, `remove`. It is an `<li>`: put it in a `<ul>`. **Live:** `pages/documents/DocumentsPage.vue`.

### `checkFiles`

`checkFiles(files: File[], rules: FileRules, holding = 0): { accepted: File[], rejected: RejectedFile[] }` — splits chosen
files by `accept`, `maxSize` and room (`maxFiles − holding`), each refusal with its reason in words. `FileRules`: `{ accept?,
maxSize?, maxFiles? }`.

### `describeRules`

`describeRules(rules: FileRules): string` — the rules in a few words, in the app's language: «PDF or images · up to 10 MB ·
at most 5 files».

### `createUploadQueue`

`createUploadQueue(transport: () => UploadTransport, options?: { concurrency?: number (default 2), changed?: () => void })`
→ `{ items (reactive UploadItem[]), add(files): UploadItem[], retry(id), cancel(id), remove(id), sync(values), dispose() }`.
`changed` runs when a row is done or removed. `cancel` leaves the row failed («Upload cancelled.») with Retry; `remove`
aborts and drops it; `sync(values)` keeps rows for the values held (in their order) plus those still uploading or failed.
Call `dispose()` on unmount (aborts, revokes previews).

### `frappeTransport`

`frappeTransport(options?: FrappeUploadOptions): UploadTransport` — uploads with frappe-ui's `upload`
(`/api/method/upload_file`): `{ private? (default true), doctype?, docname?, fieldname?, folder?, optimize?, endpoint? (a
method that checks first, then hands the file to Frappe) }`. Resolves `{ url, name, size, type, fileDoc }`.

### `isImage`

`isImage(nameOrType): boolean` — a MIME type or file name the browser shows as a picture (png, jpeg, gif, webp, avif, svg,
bmp).

### `nameFromUrl`

`nameFromUrl(url): string` — «/private/files/Fattura%202026.pdf» → «Fattura 2026.pdf».

---

## A signature in a form

### `SignaturePad`

**For** a signature as a picture in a form: a delivery's receipt, a customer's acceptance on a work report, the person's own
signature image (`typed: false`, `scale: 4`). **Not for** signing a document with its record of who and when
(`RecordSignatures`, `SignDialog`, decision 0035) or adopting a signature from a scan (`SignatureAdopt`).

```vue
<SignaturePad ref="pad" v-model="signature" :label="__('Customer signature')" signer="Giulia Rossi" required />
<!-- const { url } = await pad.value.upload({ doctype: 'Maintenance Visit', docname: visit.name }) -->
<SignaturePad readonly :src="visit.signature" :signer="visit.signed_by" :signed-at="visit.signed_on" :label="__('Signature')" />
```

**Props:** `label?`, `description?`, `error?`, `required?`, `disabled?`; `readonly?` with `src?` (a saved signature, on
white even in dark mode, with «Signed by … · when»); `signer?` (the typed name starts with it); `signedAt?` (Frappe
Datetime); `height?` (px, default 160); `typed?` («Type your name instead», default true); `scale?` (PNG pixels per CSS px,
default 2). **Model:** the PNG as a `data:` URL, null while empty.

**Exposed:** `clear()`, `undo()`, `toDataURL(): string | null`, `toBlob(): Promise<Blob | null>`, `upload(options?:
SignatureUploadOptions): Promise<{ url, fileDoc } | null>` (a **private** File), `isEmpty()`. No events.

**Looks and states:** drawn ink (pen pressure; mouse and touch simulated from speed, perfect-freehand), three pen widths
(fine, medium, bold), Undo, Clear, «Sign here» while empty, a dashed line to sign on; typed mode in a system handwriting
face; red border with an error. **Phone:** a finger draws (`touch-none` on the pad). **A11y:** the pad is `role="img"`
named by its state; typing the name is the keyboard's way. **Live:** `/kit/forms`; `pages/examples/ContractRecord.vue`,
`pages/examples/complex/InspectionReport.vue`.

**Gotchas.** The model updates after each stroke and 300 ms after typing stops. The PNG is dark ink on transparent (for
PDFs). The drawing's width is taken from the pad when the first stroke starts: a pad resized later scales the drawing.

### `uploadSignature`

`uploadSignature(image: Blob | string, options?: SignatureUploadOptions): Promise<{ url: string; fileDoc: string | null }>`
— saves a PNG (Blob or `data:` URL) as a private Frappe File; options `{ fileName? (default "signature.png"), doctype?,
docname?, fieldname?, folder? }`. What `SignaturePad.upload()` calls.

### `SCRIPT_FONT`

The CSS `font-family` of the handwriting faces most systems have, then `cursive`: a typed name looks signed without loading
a font. For drawing a typed signature elsewhere in the same face.

---

## Choosing among a few options

### `ItemsPick`

**For** (decision 0060 point 4): several things chosen in a form or a window, **each with its state in view** — the
instruments for a job with their calibration, the documents a transmittal sends with their revision, a record's tags in
their colours. The chosen ones as rows (a tinted icon, the name, a line under it, the `StatusBadge`, an ×), then one
button — «Choose» or «Add» (your words) — that opens frappe-ui's `Combobox` in button mode: a search, each thing with
its icon and its state, only the things not chosen yet. A thing that may not be chosen now (`why`: «Calibration ran
out») is left out of the list and said under the button: «Not offered: Yoke AC 230 V (Calibration ran out)». **Not**
people (`PeoplePick`: faces), **not** one thing (`Select`, `ChoiceCards`), **not** free words (`TagsInput`), **not**
choosing and ordering many columns (`PickList`).

```ts
import { ItemsPick, type ItemChoice } from '@/kit'
const instruments = computed<ItemChoice[]>(() => rows.map((i) => ({
  value: i.id, label: i.name, description: `${i.id} · ${i.holder}`, icon: 'lucide-gauge',
  status: i.status, why: i.status === 'Out of service' ? __('Calibration ran out') : null,
})))
```
```vue
<ItemsPick v-model="job.instruments" :options="instruments" :label="__('Instruments')"
           :choose-label="__('Choose instruments')" :add-label="__('Add an instrument')" />
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `options` | `readonly ItemChoice[]` | required | `{ value, label, description?, icon?, status?, why? }` |
| `label` | `string` | `''` | the small label above, and the group's accessible name |
| `chooseLabel` / `addLabel` | `string` | «Choose» / «Add» | the button with nothing chosen / with some |
| `placeholder` | `string` | «Search…» | the search's hint |
| `error` | `string \| null` | `null` | said in red under the field |
| `disabled` | `boolean` | `false` | the rows alone, no × and no button |
| `context` | `string` | `'Status'` | the status words' translation context |

**Model** `v-model: string[]` — the chosen values in their order. **States:** nothing chosen (the button alone),
some (the rows, then the button), everything chosen (no button), nothing found («Nothing found»), some not offered (the
line with why). **A11y:** `role="group"` named by the label; each × a real button «Remove {name}», the focus moves to
the next ×, else to the button; the icons `aria-hidden`. Hooks `data-items-chosen`, `data-items-add`,
`data-items-remove`, `data-items-blocked`. **Live:** the showcase's field job, «Change crew and instruments…».

### `ChoiceCards`

**For** a few options that need explaining: a plan, a kind of visit, how to be told; one (radios) or several (check boxes).
**Not for** a short list of plain words (frappe-ui `Select`, `TabButtons`, `RadioGroup`), many options (`Combobox`), a view
switch (founding rule 30).

```vue
<ChoiceCards v-model="visit.kind" :label="__('Kind of visit')" required :options="[
  { value: 'repair', title: __('Repair'), description: __('Something is broken'), icon: 'lucide-wrench' },
  { value: 'service', title: __('Yearly service'), icon: 'lucide-calendar-check', badge: __('Due') },
  { value: 'install', title: __('Installation'), badge: { label: __('Paid'), theme: 'amber' }, disabled: true },
]" />
<ChoiceCards v-model="channels" multiple :columns="2" indicator="start" :options="channelOptions" />
```

**Props:** `options: ChoiceOption<V>[]` — `{ value: string | number, title, description?, icon? (lucide class, literal),
badge?: string | { label, theme?: 'gray' | 'blue' | 'green' | 'amber' | 'red' | 'violet' }, disabled? }`; `multiple?`;
`label?`, `description?`, `error?`, `required?`, `disabled?`; `columns?: 1 | 2 | 3 | 4` (the most on a wide screen; default
as many options as there are, up to 3); `indicator?: 'start' | 'end' | 'none'` (default `'end'`); `name?` (posted with a
native form). **Model:** `V | V[] | null` (a list with `multiple`).

**Looks:** cards with a border; the chosen one darker border, gray ground and an inner ring; disabled grayed. One column on
a phone. **Keyboard and a11y:** real `radiogroup` / check-box group roles, one Tab stop, arrows between cards (looping),
Space chooses; labelled by `label`, described by help or error. **Live:** `/kit/forms`; `settings/panels/PrintPanel.vue`,
`settings/panels/NumberingPanel.vue`; `ImportWizard` (what the import does). **Gotcha:** `required` draws the `*`; the form's
check asks it. A single choice cannot be cleared by the person once made.

### `ToggleGroup`

**For** pressed-or-not buttons: one value (like `TabButtons`) or several (weekdays, bold/italic, quick filters). **Not for**
a switch between views of records (founding rule 30: the list's modes), nor explained options (`ChoiceCards`), nor inside a
`Toolbar` (`ToolbarToggleGroup`).

```vue
<ToggleGroup v-model="days" type="multiple" :options="weekdays" aria-label="__('Working days')" />
<ToggleGroup v-model="align" :options="[{ value: 'left', icon: 'lucide-align-left', ariaLabel: __('Left') }, …]" />
```

**Props:** `options: ToggleOption<V>[]` — `{ value: string, label?, icon?, ariaLabel? (when only an icon shows), disabled? }`;
`type?: 'single' | 'multiple'` (default `'single'`); `disabled?`. **Model:** `V | V[] | undefined`. Attributes fall through
to the group (give it an `aria-label`). **Looks:** a gray pill, the pressed item white with a shadow; one size (h-6).
**Keyboard:** arrows move between items; Space/Enter press. **Live:** `/kit` › Inputs; `settings/panels/PrintPanel.vue`.
**Rules:** `tests/unit/kit-rules.spec.ts` flags view names (list, board, calendar…) among a control's options.
**Gotchas:** values are strings only. In `single` a second press on the pressed item empties the model (`undefined`): guard
it (`v && (x = v)`) when a value is required. No label or error of its own.

---

## A date, a time, a period

### `DateField`

**For** a form's date (or two dates with `range`) in an NPM2 product, typed by parts in the site's order and separator
(System Settings `date_format`, `fieldParts()`), with a calendar button. **Not for** a date always on screen
(`DateCalendar`), a report's period (`PeriodPicker`), a date with time (a `datetime` field in `DeclaredForm` draws
`DateField` + `TimeField`).

```vue
<DateField v-model="visit.date" :label="__('Visit date')" :min="today" required :size="fieldSize" />
<DateField v-model="period" range :label="__('Period')" />
```

**Props:** `range?`; `label?`, `description?`, `error?`, `required?`, `disabled?`, `readonly?` (no calendar button); `min?`,
`max?` (`YYYY-MM-DD`); `isUnavailable?: (date: string) => boolean`; `calendar?` (default true); `size?: 'sm' | 'md' |
'lg'` (default `'sm'`); `id?`; `ariaLabel?` (without a visible label). **Model:** `string | string[] | null` —
`YYYY-MM-DD` (range: `[from, to]`, `[from]` while half done), null while incomplete.

**Keyboard:** ↑/↓ change the part, digits fill it and move on, Backspace clears it; parts are named «Day», «Month», «Year»
(range: «From: Day»…). The calendar is a `DateCalendar` (range: `DateRangeCalendar`, two months, one on a phone) in a
popover; picking closes it. **States:** the field's box (`fieldSurface`): error, disabled. **Rules:** founding rule 6;
`tests/unit/look-rules.spec.ts` counts it among fields. **Live:** `/kit/forms`; `pages/examples/complex/Bookings.vue`,
`pages/quotes/QuotesList.vue`. **Gotchas:** `isUnavailable` is not applied to the range's calendar. The value stays null
until every part is typed.

### `TimeField`

**For** a time typed by parts on the site's clock (24 h or AM/PM from System Settings). **Not for** a duration (frappe-ui
`Duration`), a time in a filter of a calendar view.

```vue
<TimeField v-model="visit.from_time" :label="__('Arrives at')" :step="15" />
```

**Props:** `label?`, `description?`, `error?`, `required?`, `disabled?`, `readonly?`; `step?` (minutes per ↑/↓, default 1);
`seconds?`; `min?`, `max?` (`HH:mm`); `size?` (default `'sm'`); `id?`; `ariaLabel?`. **Model:** `HH:mm` (`HH:mm:ss` with
`seconds`), null while incomplete. A clock icon before the parts; parts named «Hour», «Minute», «Second», «AM or PM».
**Live:** `/kit/forms`; `pages/examples/WorkingHours.vue`.

### `DateCalendar`

**For** a month grid always on screen: a day picked in a side panel, a dashboard, a scheduling page. **Not for** a form's
field (`DateField`; its popover is this calendar).

```vue
<DateCalendar v-model="day" :min="today" :is-unavailable="(d) => holidays.has(d)" :months="2" />
```

**Props:** `min?`, `max?` (`YYYY-MM-DD`); `months?` (default 1); `isUnavailable?: (date) => boolean` (struck through).
**Model:** `YYYY-MM-DD | null`. Week starts as System Settings say (else the language), day names in the app's language;
today in the link blue, the chosen day dark. **Keyboard:** Reka's calendar grid (arrows, PageUp/PageDown months,
Home/End). **Live:** `/kit` › Inputs. **Gotcha:** the header comment says «use frappe-ui's DatePicker» for a form: the kit's
form field is `DateField`.

### `DateRangeCalendar`

**For** a stretch of days on a grid always on screen (leave, a booking). **Not for** a report's period (`PeriodPicker`),
a form's two dates (`DateField range`).

```vue
<DateRangeCalendar v-model="span" :months="2" :max-days="30" />
```

**Props:** `min?`, `max?`; `months?` (default 2); `maxDays?` (the longest stretch). **Model:** `string[]` — `[from, to]`,
`[from]` after the first click, `[]` empty. **Live:** `/kit` › Inputs.

### `PeriodPicker`

**For** the period of a report or a list filter: a preset («Last 30 days», «This quarter»), a month, quarter or year picked
on a page, or two days; with a fiscal year. **Not for** a form's dates (`DateField`), a period on a calendar always on screen
(`DateRangeCalendar`), a switch of view (rule 30: a period is a value).

```vue
<PeriodPicker v-model="period" :label="__('Period')" arrows :fiscal-start="4" />
<!-- load({ from_date: period.from, to_date: period.to }); back from the address: periodFromRange(from, to, { today: today() }) -->
<PeriodPicker v-model="p" :presets="['this_month', 'last_month', 'this_year']" :pickers="['month']" :custom="false" />
```

**Props:** `label?`, `description?`, `error?`, `disabled?`; `presets?: PeriodPreset[]` (default all twelve, in this order:
`today`, `yesterday`, `this_week`, `last_week`, `last_7_days`, `last_30_days`, `this_month`, `last_month`, `this_quarter`,
`last_quarter`, `this_year`, `last_year`); `pickers?: ('month' | 'quarter' | 'year')[]` (default all three); `custom?`
(two days, default true); `fiscalStart?` (month 1–12 the fiscal year starts in, default 1); `placeholder?` (default
«Choose a period»); `arrows?` (‹ › for the period before/after); `size?` (default `'sm'`); `today?` (for tests and demos;
default the person's); `min?`, `max?`. **Model:** `Period | null` — `{ from, to (YYYY-MM-DD, both included), preset, label
(in the app's language) }`.

**Looks:** a field box with the period's name and, on a computer, its days («This month · 1–30 Nov 2026»). The popover: the
presets, then «Pick a month…», «Pick a quarter…», «Pick a year…», «Custom range…»; each page a grid (`PeriodGrid`), the
custom range typed (`DateField range`) or picked (`DateRangeCalendar`) with Apply. **Phone:** the list and a page one at a
time, with Back; one month in the range calendar; the dates beside the name hidden. **Keyboard:** grid pages — arrows,
Home/End, PageUp/PageDown turn the year, Enter picks; presets are buttons with `aria-pressed`. **Live:** `/kit/forms`.

**Gotchas.** `min`/`max` bind only the custom range: presets and pages ignore them. `arrows` are disabled while nothing is
chosen. A stepped preset keeps its kind (`this_month` stepped −1 is last month, named by its month).

The period maths (`kit/inputs/period.ts`; every date a `YYYY-MM-DD` day, no time zone ever moves a period; tested in
`tests/unit/kit-forms.spec.ts`). `PeriodOptions`: `{ today: Day, weekStart? (0 = Sunday), fiscalStart? }`.

### `PERIOD_PRESETS`

The twelve relative presets in the order a picker lists them (above).

### `presetRange`

`presetRange(preset, o: PeriodOptions): { from, to } | null` — the days of a relative preset (`last_7_days` includes
today); null for `month`, `quarter`, `year`, `custom`.

### `presetPeriod`

`presetPeriod(preset, o): Period | null` — `presetRange` with its name.

### `presetLabel`

`presetLabel(preset): string` — «This month», translated.

### `periodFromRange`

`periodFromRange(from, to, o): Period` — the simplest name two days have: a preset, else a whole month, quarter or year,
else custom. For a period read back from the address bar.

### `stepPeriod`

`stepPeriod(period, step: number, o): Period` — the period before (−1) or after (+1) of the same kind: month by month,
quarter by quarter, year by year, a week by a week, anything else by its own length in days.

### `rangeText`

`rangeText(from, to): string` — two days as one stretch in the app's language: «3–24 Nov 2026», «28 Dec 2026 – 3 Jan 2027».

### `monthRange`

`monthRange(year, month /* 1–12 */): { from, to }`.

### `quarterRange`

`quarterRange(year, quarter /* 1–4 */, fiscalStart = 1): { from, to }` — counted from the fiscal year's start.

### `yearRange`

`yearRange(year, fiscalStart = 1): { from, to }` — 1 Jan–31 Dec, or e.g. 1 Apr 2026–31 Mar 2027.

### `quarterOf`

`quarterOf(day, fiscalStart = 1): { year, quarter }` — the fiscal year and quarter a day falls in.

### `fiscalYearOf`

`fiscalYearOf(day, fiscalStart = 1): number` — named by the calendar year it starts in.

### `endOfMonth`

`endOfMonth(day): Day` — the last day of that day's month.

### `monthPeriod`

`monthPeriod(year, month): Period` — preset `month`, label «November 2026».

### `quarterPeriod`

`quarterPeriod(year, quarter, fiscalStart = 1): Period` — preset `quarter`, label «Q2 2026» («Q1 2026/27» fiscal).

### `yearPeriod`

`yearPeriod(year, fiscalStart = 1): Period` — preset `year`, label «2026» or «Fiscal year 2026/27».

### `customPeriod`

`customPeriod(a, b): Period` — any two days, put in order, preset `custom`, label `rangeText`.

### `yearName`

`yearName(year, fiscalStart = 1): string` — «2026», or «2026/27» for a fiscal year that starts later.

### `monthName`

`monthName(year, month): string` — «November 2026» in the app's language.

### `monthShortNames`

`monthShortNames(): string[]` — January first, short, in the app's language.

### `gridStep`

`gridStep(index, key, columns, count): number | null` — where a key moves on a grid of cells: ←/→, ↑/↓, Home/End (the row's
ends), PageUp/PageDown (first/last cell); null for other keys. For a grid of one's own that behaves like the period pages.

### `yearPage`

`yearPage(year, size = 12): number[]` — the years on a year grid's page holding `year` (2016–2027 holds 2026).

---

## A number, a code, free words, a colour

### `NumberInput`

**For** a number or money typed and shown in the site's format («€ 1.234,50»), with − / +, arrows and the wheel. **Not
for** `TextInput type="number"` (never), a duration (frappe-ui `Duration`), a rating.

```vue
<NumberInput v-model="qty" :label="__('Quantity')" :min="0" :step="1" :decimals="0" :size="fieldSize" />
<NumberInput v-model="price" :label="__('Price')" currency="EUR" :step="0.5" />
<NumberInput v-model="row.hours" :aria-label="__('Hours')" :invalid="!!err" :describedby="errId" align="end" :steppers="false" />
```

**Props:** `label?`, `description?`, `error?: string`, `required?`, `disabled?`; `min?`, `max?`; `step?` (default 1);
`currency?` (money, the symbol written by the field); `percent?` (0–100 as Frappe keeps it: «12,5%»); `decimals?` (0: a
whole number; default the site's); `size?: 'sm' | 'md' | 'lg'` (default `'sm'`); `id?`; `ariaLabel?`; `invalid?` (marked
when the message is elsewhere); `describedby?`; `align?: 'start' | 'center' | 'end'` (default `'center'`; `end` in a
column); `steppers?` (default true). **Model:** `number | null` — empty is null, never 0.
**Event:** `blur(event)`. **Exposed:** `focus()`.

**States:** a text that is not a number stays in the field with what to write («Write a number, like 1.234,50») and the
model keeps its value; disabled; at `min`/`max` the stepper is disabled. **Phone:** `inputmode` opens the numeric
keyboard; pass `size="lg"`. **Keyboard and a11y:** `role="spinbutton"` with value, min, max and the formatted text; ↑/↓ and
the wheel (focused) step; Enter reads; Escape puts the value back; the steppers are out of the Tab order.
**Rules:** founding rule 6; `edit-rules.spec.ts` refuses `toLocaleString` / `new Intl.NumberFormat` outside `kit/format.ts`.
**Live:** `/kit` › Inputs; `pages/examples/InvoiceRecord.vue`.
**Gotchas:** the model changes on Enter, on leaving the field and on a step — not on every keystroke. Default `align` is
centre: give `align="start"` beside left-aligned fields (`DeclaredForm` does).

### `MaskedInput`

**For** a code written the way it is read and checked as it is typed: IBAN, Partita IVA, Codice Fiscale, CAP, or a pattern
of one's own («aa-9999»). **Not for** free text (`TextInput`), a number (`NumberInput`), a short one-box-per-character code
(`PinInput`).

```vue
<MaskedInput v-model="customer.iban" preset="iban" :label="__('IBAN')" />
<MaskedInput ref="vat" v-model="customer.vat" preset="partita-iva" :label="__('Partita IVA')" :error="errors.vat" />
<MaskedInput v-model="lot" mask="aa-9999" upper :label="__('Lot')" :validate="(raw) => (taken(raw) ? __('Lot in use.') : null)" />
```

**Props:** `preset?: 'iban' | 'partita-iva' | 'codice-fiscale' | 'cap'`; `mask?` (when no preset: `9` digit, `a` letter,
`*` either, any other character written for the person); `upper?`; `label?`, `description?`; `error?` (from the form or the
server: wins over the field's own); `required?`, `disabled?`; `placeholder?` (default the preset's example); `size?`
(default `'sm'`); `unmask?` (default true: the model without the literals); `validate?: (raw) => string | null` (after the
preset's); `id?`; `ariaLabel?`. **Model:** `string | null` — «IT60X0542811101000000123456» (with `:unmask="false"` the
shown text). **Event:** `validity(message | null)`. **Exposed:** `validate(): string | null` (check now, on submit),
`focus()`.

**Presets:** `iban` — groups of four, any country, length by country (`IBAN_LENGTHS`, else 15–34), mod 97; `partita-iva` —
11 digits and the check digit (a leading «IT» is ignored by the check); `codice-fiscale` — 16 characters with month, day,
omocodia and the check letter, or the temporary 11 digits; `cap` — 5 digits. **States:** characters that do not fit are
not typed; a paste is masked whole; Backspace right after a literal deletes the character before; the check runs on
leaving, then while correcting; the message in words; a green tick when complete and valid. **Phone:** `inputmode`
numeric for digit-only masks. **A11y:** `aria-invalid`, described by the message; `autocapitalize="characters"`.
**Live:** `/kit/forms`.

**Gotcha:** the field's own message is not seen by the draft: pass the draft's `error`, and repeat the check in the
form's `validate` (`validatePartitaIva(v) ? …`) so Save refuses it.

### `PinInput`

**For** a short code one character per box (an OTP, a PIN, a confirmation code). **Not for** a code with a shape
(`MaskedInput`), a password (`Password`).

```vue
<PinInput v-model="code" :length="6" @complete="verify" />
```

**Props:** `length?` (default 6); `mask?` (dots instead of characters); `numeric?` (default true); `disabled?`; `label?`.
**Model:** `string[]` (one entry per box). **Event:** `complete(code: string)`. Paste fills every box; one-time-code
autocomplete. Boxes 40 px, gray, white with a ring when focused; each named «Character 2 of 6». **Live:** `/kit` › Inputs.
**Gotchas:** the model is an array, not a string: `code.join('')`. The `label` is not tied to the boxes, and there is no
`error` prop: say an error beside it (`FieldErrorText` or a `<p>` in `ink-red-6`).

### `TagsInput`

**For** free values as chips: tags, labels, e-mail addresses. **Not for** a choice among known values (frappe-ui
`MultiSelect`), one node of a tree (`TreeSelect`).

```vue
<TagsInput v-model="emails" :label="__('Recipients')" :validate="(v) => (isEmail(v) ? null : __('Not an e-mail.'))" :max="10" />
```

**Props:** `label?`, `description?`, `error?: string`, `placeholder?` (default «Type and press Enter» while empty), `max?`,
`disabled?`, `validate?: (value) => string | undefined | null`. **Model:** `string[]`. Enter, comma, paste and leaving the
field add (trimmed); Backspace on an empty field selects the last chip, again removes it; each chip has its × («Remove
x»). Duplicates are not added. **Looks:** the field box (`fieldSurface`), chips white with a shadow. **Live:** `/kit` ›
Inputs; `pages/examples/CustomerRecord.vue`.
**Gotchas:** a value `validate` refuses is dropped silently: its message is not shown — set `error` yourself. No
`required` and no `size`.

### `ColorPicker`

**For** a colour for a calendar, a label, a category: the presets first, then any colour. **Not for** a theme of a status
(`registerStatusThemes`; only frappe-ui's token colours), a brand colour in the app (decision 0043).

```vue
<ColorPicker v-model="calendar.color" :label="__('Calendar colour')" :presets="['#1F7AE0', '#30A66D', '#E03636']" />
```

**Props:** `label?`; `presets?: string[]` (default eight: blue, green, amber, red, violet, teal, pink, gray). **Model:**
`#rrggbb` (default `#1F7AE0`). A gray button with the swatch and the hex opens a popover (`ColorPanel`): swatches, a
saturation/brightness area, a hue slider, a hex field. **Live:** `/kit` › Inputs; `settings/panels/PrintPanel.vue`,
`settings/panels/BrandSection.vue`.
**Gotchas:** pass a hex string, never null (normalise first). No `error`, `required` or `size`; its label is a small span
not tied to the button (the button's name carries it).

### `ColorPanel`

By path: `@/kit/inputs/ColorPanel.vue`. The inside of `ColorPicker`'s popover, on its own so a cell's colour editor opens the
same panel. **Props:** `presets?` (same default); `hexField?` (default true; false when the host has its own hex input).
**Model:** `#rrggbb`. Width 15 rem.

The masks and checks (`kit/inputs/masks.ts`, no DOM; tested in `tests/unit/kit-forms.spec.ts`). A `MaskError` is `{ code:
'incomplete' | 'length' | 'country' | 'format' | 'checksum' | 'month' | 'day', expected?, actual?, country? }`; turn it into
words with `maskErrorText`.

### `MASK_PRESETS`

`Record<'iban' | 'partita-iva' | 'codice-fiscale' | 'cap', { pattern, upper?, inputmode, placeholder, validate }>` — the
four presets `MaskedInput` takes.

### `maskErrorText`

`maskErrorText(kind: preset | 'pattern', error: MaskError): string` — what is wrong, in words for that kind: «An IBAN from
IT has 27 characters; this one has 25.»

### `validateIban`

`validateIban(text): MaskError | null` — spaces and dashes ignored; country length, then mod 97. Empty is null.

### `validatePartitaIva`

`validatePartitaIva(text): MaskError | null` — 11 digits and the check digit; spaces and a leading «IT» ignored.

### `validateCodiceFiscale`

`validateCodiceFiscale(text): MaskError | null` — 16 characters (shape, month letter, day 1–31 or 41–71, omocodia, check
letter) or 11 digits checked as a Partita IVA.

### `validateCap`

`validateCap(text): MaskError | null` — five digits.

### `applyMask`

`applyMask(input, pattern, o?: { upper? }): { value, raw, complete }` — masks any text: each slot takes the next character
that fits; a literal is written only when something follows it.

### `maskEdit`

`maskEdit(before, after, caret, pattern, o?: { upper?, inputType? }): { value, raw, complete, caret }` — one edit in a masked
field (what `MaskedInput` runs on input): deleting only a literal deletes the character before it.

### `caretAfterRaw`

`caretAfterRaw(value, count, pattern): number` — where the caret goes to sit after `count` typed characters.

### `compactIban`

`compactIban(text): string` — without spaces and dashes, in capitals.

### `ibanMod97`

`ibanMod97(iban): number` — ISO 13616 remainder; 1 when right.

### `vatCheckDigit`

`vatCheckDigit(first10): number` — the 11th digit of a Partita IVA (or a temporary Codice Fiscale).

### `cfCheckChar`

`cfCheckChar(first15): string` — the 16th letter of a Codice Fiscale.

### `IBAN_LENGTHS`

`Record<country, length>` — the IBAN registry's lengths; a country not listed gets 15–34.

---

## A node of a hierarchy

### `TreeSelect`

**For** one node of a hierarchy in a field (an account, a warehouse, an item group), or several with `multiple`. **Not
for** browsing or changing the tree (`TreeView`, `TreeMode`), a flat choice (`Combobox`).

```vue
<TreeSelect v-model="entry.account" :nodes="accounts" :load-children="loadAccounts" :label="__('Account')"
            :label-of="(key) => accountNames[key]" />
<TreeSelect v-model="groups" multiple selectable="all" :nodes="itemGroups" :label="__('Item groups')" />
```

**Props:** `nodes: TreeViewNode[]` (the kit's tree model: `{ key, label, group?, children?, icon?, meta?, disabled?: string
| null, … }`; a group whose `children` is undefined loads on opening); `multiple?`; `selectable?: 'leaves' | 'all'` (default
`'leaves'`: a group only opens); `loadChildren?: (node) => Promise<TreeViewNode[]>`; `label?`, `description?`, `error?`,
`required?`, `disabled?`; `placeholder?` (default «Choose one…» / «Choose…»); `searchable?` (default true); `size?` (default
`'sm'`); `labelOf?: (key) => string | undefined` (the name of a saved key not loaded yet; else the key shows); `emptyText?`.
**Model:** `string | string[] | null` (keys).

**Looks and states:** a field like a Select (one: the node's name, its path in the tooltip; several: two chips and «+N
more»); the popover as wide as the field: a search, the tree, a level loading (spinner), a level that failed (said in
red, the group closes), «No match»; with `multiple` tri-state boxes and a footer «N chosen · Clear · Done». **Keyboard:**
↑/↓ move, → opens or goes in, ← closes or goes up, Enter picks (or ticks), Space ticks outside the search, letters jump
(type-ahead) when not searching; the chosen node shows with its groups open. **A11y:** `role="combobox"` →
`role="tree"`/`treeitem` with level, position, `aria-checked`. **Live:** `/kit/forms`.
**Gotchas:** the search finds only loaded levels. In `multiple`, ticking a group ticks only its loaded leaves.

### `filterTree`

`filterTree(nodes, query, extra?): { nodes, open: string[], matches: number }` — the tree a search leaves: matches (all
words, any order, accents ignored) with their ancestors; a matching group keeps its loaded children; `open` lists the
groups to show open.

### `visibleRows`

`visibleRows(nodes, open: ReadonlySet<string>, extra?, loading?): TreeRow[]` — the rows a tree shows with these groups open,
each `{ node, level, pos, size, parent, group, open, loading }`.

### `toggleInTree`

`toggleInTree(index: TreeIndex, selected: string[], key, selectable): string[]` — the chosen keys after a click in a multiple
picker: a group ticks or clears everything choosable under it (and, with `'all'`, unticks its ancestors).

### `pathOf`

`pathOf(index: TreeIndex, key, separator = ' › '): string` — «Assets › Current assets › Bank». `index` from `indexTree`
(`kit/tree/model.ts`).

---

## A title changed in place

### `InlineEdit`

**For** the kit's title changed in place (`RecordPage` uses it on the `h1`), or a page's own heading that renames something.
**Not for** a record's other values (`EditField`: gray means it can change), a cell in a table (the table's editing), a
pencil beside a field (never).

```vue
<InlineEdit :field="edit.field('title')" size="2xl" :label="__('Title')" />                <!-- a record: at once -->
<InlineEdit v-model="board.name" :label="__('Board name')" @submit="(v) => rename(v)" />   <!-- a page's own -->
```

**Props:** `field?: FieldHandle` (from `useRecordEdit`: value, write, reason and error come from it); `placeholder?`
(default «Click to edit»); `disabled?`; `size?: 'base' | 'lg' | '2xl'` (default `'base'`); `label?` (the name: «Edit Title:
Boiler service»); `allowEmpty?`; `maxlength?`. **Model:** `string | null` (without `field`). **Events:** `submit(value)`,
`cancel()`. **Exposed:** `edit()` (start editing).

**States:** at rest a text button (gray on hover); editing a white box with the ring, as wide as the text; red with an
error; with a locked `field` plain text with the reason in its tooltip; with a `field`, an empty value is not saved and
says «Title cannot be empty.». **Keyboard:** click or Enter starts; Enter saves and returns the focus to the text; Escape
puts the old value back (and does not close a dialog around it); leaving saves; an input method's Enter/Escape do neither.
**Live:** `/kit` › Inputs, `/kit/forms`, `/kit/states` (`TitleTile.vue`).
**Gotcha:** without `field` and without `allowEmpty`, an empty value silently keeps the old one.

---

## A row of tools

One Tab stop, arrows between tools (Reka's toolbar). For an editor's formatting bar, a canvas's controls. **Not for** a
page's acts (the header's buttons, `SplitButton`), a view switch (rule 30), a record's acts (the declaration's `acts`).
**Live:** `/kit` › Inputs.

```vue
<Toolbar :label="__('Formatting')">
  <ToolbarToggleGroup v-model="marks" type="multiple" :options="[{ value: 'bold', icon: 'lucide-bold', ariaLabel: __('Bold') }, …]" />
  <ToolbarSeparator />
  <ToolbarButton icon="lucide-link" :label="__('Add link')" @click="addLink" />
  <ToolbarButton :label="__('Clear formatting')" show-label @click="clear" />
</Toolbar>
```

### `Toolbar`

**Props:** `label?` (the toolbar's name; default «Toolbar»). **Slot:** default (the tools). A white bar with a thin border.

### `ToolbarButton`

**Props:** `label: string` (required: the name; shown as the tooltip when only the icon shows); `icon?` (lucide class);
`showLabel?` (the word beside the icon); `disabled?`. Clicks fall through (`@click`).

### `ToolbarSeparator`

A thin vertical rule between groups of a `Toolbar` (role `separator`, `aria-orientation="vertical"`). No props, no slots, no events. Use it only inside `Toolbar`, between `ToolbarButton`s or `ToolbarToggleGroup`s that do different kinds of thing (text style | lists | insert); never a border or a `<span class="w-px">` drawn by hand. Arrow keys skip it. Live: `/kit` › Toolbar (`pages/KitCatalog.vue`).

```vue
<Toolbar :label="__('Formatting')">
  <ToolbarToggleGroup v-model="marks" type="multiple" :items="markItems" />
  <ToolbarSeparator />
  <ToolbarButton icon="lucide-link" :label="__('Link')" @click="link" />
</Toolbar>
```

### `ToolbarToggleGroup`

**Props:** `options: ToggleOption<V>[]` (as `ToggleGroup`); `type?: 'single' | 'multiple'` (default `'single'`). **Model:**
`V | V[] | undefined`. Pressed tools on a darker gray. **Gotcha:** as `ToggleGroup`, `single` can be emptied by a second
press.

---

## The look of a field (by path)

For a page that draws a control the kit does not have yet (better: build it in the kit, AGENTS.md rule 13). The rules are in
SKILL.md «How fields look»; the guard is `tests/unit/look-rules.spec.ts` (no `variant` on a field in a page, no ghost in the
kit outside quiet grounds, an error's sentence in the one red).

### `fieldStyles`

By path: `@/kit/inputs/fieldStyles`. Its exports:

- `FieldGround` (`'panel' | 'form' | 'gray' | 'table' | 'filter'`), `FieldVariant` (`'subtle' | 'outline' | 'ghost'`),
  `FieldSize` (`'sm' | 'md' | 'lg'`).
- `GROUND_LOOK` — each ground's look: panel, form, filter `subtle`; gray `outline`; table `ghost` (quiet).
- `fieldVariant(ground)` — the variant a frappe-ui control takes there (what `EditField`/`LinkField` do with `ground`).
- `isQuiet(ground)` — a ground drawing quiet fields; `groundOn(ground, phone)` — quiet grounds become `form` on a phone.
- `QUIET` — `{ 'data-field-quiet': '' }`, put with `v-bind` on a quiet container; `kit/inputs/fields.css` dresses every
  control inside.
- `EMPTY` — «—»; `emptyText(ground, focused, hint?)` — what an empty field shows (panel and table at rest «—»; the hint
  only while focused; a form's box stays empty unless a hint is given).
- `ERROR_TEXT` — `'text-ink-red-6'`, the one red for an error's sentence (founding rule 11).
- `FIELD_BOX`, `FIELD_PAD` — heights, radius, text and padding per size.
- `fieldSurface(state: { invalid?, disabled? }, look = 'subtle')` — the classes of a kit control's box at rest, hover,
  focus inside, error, disabled; the box also carries `data-field-box`.

### `FieldFrame`

By path: `@/kit/inputs/FieldFrame.vue`. The label, help and error around a kit control, the way frappe-ui's `FormControl`
draws them (13 px label in `ink-gray-6`, `*` with «(required)» for screen readers, help or error under it in the one red).
**Props:** `label?`, `description?`, `error?`, `required?`, `disabled?`, `id?` (the control's; default generated),
`group?` (the label names a group: no `for`). **Slot:** default `{ ids: { control, labelledby, message, describedby },
invalid }` — wire `:id="ids.control"`, `:aria-describedby="ids.describedby"`. With an error it marks
`data-field-invalid`, so every box inside draws invalid. Used by `UploadField`, `SignaturePad`, `ChoiceCards`, `DateField`,
`TimeField`, `MaskedInput`, `PeriodPicker`, `TreeSelect`; `pages/kit/states/KindStates.vue`.

---

## Settings of a level

Founding rule 28, decision 0038. The settings are declared on the server ([settings.md](settings.md)); these pieces draw
them. A level is `'company' | 'profile' | 'party'`. The ready screens: Settings › By module (`settings/panels/DeclaredPanel.vue`),
customer profiles (`settings/panels/ProfilesPanel.vue`), «Customer settings» on a customer (`pages/registry/CustomerSettings.vue`).
Tested in `tests/unit/settings.spec.ts`, `e2e/customer-settings.spec.ts`. **Never** a Single's fields for a setting,
never a cascade of values written by hand.

### `useSettings`

**For** the settings of one level on a surface: a module's tab (company), a profile's window, a customer's page. **Not for**
the app's own settings that stand alone (General, Preferences: `settings/doors.ts` + `useRecordEdit`), a record's fields.

```ts
const s = useSettings({ level: 'party', party: () => props.party,
                        load: () => get('api.customer_settings.customer', { party: props.party }) })
watch(() => props.party, () => void s.reload(), { immediate: true })
```
```vue
<SaveIndicator :state="s.edit.state.value" @undo="s.edit.undo()" @retry="s.edit.flush()" />
<ErrorState v-if="s.failed.value" :error="s.failed.value" :retry="s.reload" />
<SettingsSections v-else :settings="s" @overrides="(row) => { overridesOf = row; showOverrides = true }" />
<FromWhenDialog :settings="s" />
```

**Options:** `level: SettingLevel`; `party?: () => string | null`; `profile?: () => string | null`; `load: () => Promise<{
groups: SettingsGroup[] }>` (the server's answer). **Returns** (`SettingsHandle`): `groups` (`SettingsGroup[] | null`),
`rows` (flat), `failed`, `loading`, `asking` (the open «from when?» question: `{ row, value, consequence?, answer(extras |
null) }`), `edit` (the `useRecordEdit` handle: one `SaveIndicator`, Undo, Ctrl/⌘+Z; each setting a field named by its
key), `reload()`, `replace(row)`, `shown(row)` (false while a `shown_if` setting says otherwise), `level`.

**Rules:** each setting written at once through `declaredSettingsDoor` (decision 0022); a dated setting, or one that asks a
reason or a source, waits for `FromWhenDialog`; closing it writes nothing («Not changed.»). **Live:**
`pages/registry/CustomerSettings.vue`, `settings/panels/DeclaredPanel.vue`.
**Gotchas:** `load` is not called by itself: call `reload()`. Without a `FromWhenDialog :settings="s"` on the page, a dated
setting's change waits for ever.

### `SettingsSections`

**For** a surface's settings in their groups and sections, drawn from the declarations; a hand-made panel draws its own
knobs with it too (`keys`). **Not for** one decided value on a record (`SettingSource`).

**Props:** `settings: SettingsHandle`; `keys?: string[]` (only these, in this order); `showGroups?` (each group's name: a
customer's page, one group per module); `changeLabel?` («Change for this profile»). **Event:** `overrides(row)` (the
company's row «3 customers do otherwise» was pressed: open `OverridesDialog`). Section headings only when there is more than
one section (or `showGroups`); empty sections and hidden (`shown_if`) settings go. Sizes its fields with `useFieldSize`.
**Live:** `pages/registry/CustomerSettings.vue`.

### `SettingRow`

**For** one declared setting at one level, in the look of frappe-ui's `SettingsRow`; drawn by `SettingsSections`. Mount it
alone only for a single knob on a surface of one's own.

**Props:** `row: SettingRowData`; `field: FieldHandle` (`settings.edit.field(row.key)`); `size?` (default `'sm'`);
`changeLabel?` (default «Change for this customer»). **Event:** `overrides(row)`.
**What it draws:** the name and what it is for; «Changes: …» in gray; at a customer's or profile's level what it inherits
and from where («As the company: Italian»); «From …» and what comes later; the last change, who and why; on the company's
row «N customers do otherwise» (a button) and, for a value Frappe keeps, what the company's country proposes; the value
as an `EditField` (gray box, written at once; a Select with more than 30 options is searched), the unit beside a number;
at a lower level «Change for this customer» until it says its own, then «Back to the company's»; who may not change it
reads «Changed by who holds …» as text. **Phone:** the control goes under the words. **Live:**
`pages/registry/CustomerSettings.vue`.

### `SettingSource`

**For** where a decided value on a record came from: one gray line («PDF: German, the language of the customer Müller GmbH
(registry)») and, on a click, the whole chain with the level that answered ticked. **Not for** changing the value (the
record's field or the settings).

```vue
<SettingSource :decision="job.language" :label="__('PDF')" />
```

**Props:** `decision: SettingDecision` (from `api.settings.explain`: `{ key, value, shown, level, from, said, off, at, chain:
ChainStep[] }`); `label?`. The words are the server's (the same the print and the agent say). **A11y:** a button named
«Where it comes from: …»; the chain in a popover as an ordered list. **Live:** `pages/dispatch/JobCustomer.vue`.

### `FromWhenDialog`

**For** «From when?» before a dated setting changes (today, a past day, a day to come, with what that means), the reason and
the source when the setting asks them, and the confirmation of a change that rereads what is recorded (decision 0042: the
time zone, the currency). Mounted once beside `SettingsSections`.

**Props:** `settings: SettingsHandle` (opens itself while `settings.asking` holds a question). **States:** «A day gone by:
the facts from … will be judged with …», «Until … the value of now holds», «From today…»; a required reason under 5
characters or a missing required source refused in words; a consequence's sentence and lines, the button red. Its one
button is «Change»; ×, Escape, a swipe down change nothing. **Phone:** a bottom sheet with the button pinned.
**Live:** `pages/registry/CustomerSettings.vue`. **Gotcha:** «today» is the browser's day, not the site's.

### `OverridesDialog`

**For** who does otherwise than the company for a setting: customers and profiles, their value, since when; a customer
leads to its page.

```vue
<OverridesDialog v-model:open="showOverrides" :row="overridesOf" :customer-route="(name) => ({ name: 'Party', params: { name } })" />
```

**Props:** `row: SettingRowData | null`; `customerRoute?: (name) => RouteLocationRaw` (a profile leads to Settings ›
profiles). **Model:** `v-model:open`. Loads `api.customer_settings.overrides` when opened: loading text, `ErrorState` with
Retry, a `DataTable`. A sheet on a phone. **Live:** `settings/panels/DeclaredPanel.vue`.

### `declaredSettingsDoor`

`declaredSettingsDoor(options: SettingsDoorOptions): RecordDoor` (in the code `settingsDoor`) — the record door `useSettings`
builds: each setting a field named by its key; a change through `api.settings.set_value` (an empty one through
`clear_value`: «as the level above»), a `Time Range` parsed, a Select's text written back as its value, a refusal in the
server's words under the field. **Options:** `level`, `party?`, `profile?`, `rows: () => SettingRowData[]`, `written?: (row)
=> void`, `ask?: (row, value, consequence?) => Promise<ChangeExtras | null>`. Use it only with `useRecordEdit` on a surface
`useSettings` does not fit.

### `parseRange`

`parseRange(text): { from: 'HH:mm', to: 'HH:mm' } | null` — reads hours as people type them: «8-12», «08:00 - 12:30»,
«8.00–12.00».

### `hoursRangeText`

`hoursRangeText(value): string` — a `{ from, to }` range as «08:00–12:00» ('' when not a range).

---

## Export and import

Decision 0051. A list declares `export` and `import` in `defineCollection` and the common list puts More › «Export as
Excel» / «Export as CSV» and «Import…» by itself (`kit/collection`): reach for these functions only outside the common list.
**Never** a CSV built in a page, never a page of one's own reading a file into records.

### `exportList`

**For** a list as a file from the server, from a surface that is not the common list. The server checks `<resource>.export`,
reads the rows as the list shows them with the person's permissions, no cap; up to 2,000 rows the file comes at once and
downloads, more go to the background (decision 0049: the task's toast says when to download).

```ts
await exportList({ doctype: 'Boilerplate Instrument', title: __('Instruments'), fields: ['title', 'maker'],
                   filters: [['status', '=', 'Active']], orFilters: [], orderBy: 'modified desc', format: 'xlsx' })
```

`exportList(args: ExportArgs): Promise<boolean>` — `{ doctype, title (the file's and the task's name), fields (the columns
in order; the ID always comes first), filters, orFilters, orderBy, names? (the chosen rows; none: the whole filtered list),
format: 'xlsx' | 'csv' }`. False when the server refused (said in a toast). Excel has real numbers and dates; CSV the site's
formats. Records in memory stay a browser CSV (the common list's). **Live:** any list with `export` (Instruments).

### `importRoute`

`importRoute(doctype, query?: { back?: string }): RouteLocationRaw` — the import page of a kind of record, `/import/<DocType>`,
coming back to `back`. `router.push(importRoute(doctype, { back: route.fullPath }))`. Guard: `tests/unit/transfer-route.spec.ts`
(the route takes the DocType from the address, is in no menu, asks no capability of its own).

### `ImportWizard`

By path: `@/kit/transfer/ImportWizard.vue`, mounted only by `pages/transfer/ImportPage.vue` (route `Import`). **For** reading a
CSV or Excel file into one kind of record, in a `FormWizard`: 1. the file (Excel or CSV template, the file read at once);
2. the columns (create, update by a key, both — only what the person may; each column matched to a field by its words, in
a `DataTable` row); 3. the check (the first 20 rows tried and taken back, each with what would happen or what is wrong).
Then a background task (progress here and in the toast) and its report: created, updated, unchanged, refused with why, the
refused rows as a file. «Only try» runs every row and keeps nothing. **Props:** `doctype: string`. **Events:** `ready(title)`
(the resource's words, for the page's title), `done()` (a real run ended: refresh what is behind). **Live:** a list's More ›
«Import…» (Instruments); `e2e/transfer.spec.ts`.

---

## Deprecated: never in a new screen

Decision 0022: one indicator per surface, `SaveIndicator` fed by the surface's door (`useRecordEdit` for settings and
fields, `useDraft` on Save). Kept for one version for old pages.

### `useAutosave`

`useAutosave(source: WatchSource<T>, save: (value) => unknown, options?: { delay? (600 ms), savedFor? (2000 ms), deep?
(true), enabled?: MaybeRefOrGetter<boolean> })` → `{ status, error, savedAt, pending, note, retry(), flush() }`. Saves the
latest value a moment after it stops changing; a change during a save is sent after it; a failure keeps the value for
`retry()`; a change still waiting is sent when the scope ends. Instead: `useRecordEdit` through a door + `SaveIndicator`.

### `SavedNote`

**Props:** `status: AutosaveStatus` (`'idle' | 'pending' | 'saving' | 'saved' | 'error'`), `error?`, `align?: 'start' | 'end'`
(default `'end'`). **Event:** `retry`. «Saving…», «Saved» (fades), «Couldn't save · Retry» with the reason; a polite live
region. Warns in the console in development. Instead: `SaveIndicator` («Saving…», «Saved · Undo», «Not saved · Retry»).

### `autosaveReducer`

`autosaveReducer(state: AutosaveState, event): AutosaveState` — the state machine behind `useAutosave` (`change`, `start`,
`success`, `failure`, `settle`). Instead: the door's own state.

---

## Internal parts (not for pages)

Exported from their files for the kit's own pieces and tests, with no section here: `resolveField`, `resolveSections`,
`holds`, `isShown`, `isRequired`, `readOnlyOf`, `checkValues`, `startValues` (`forms/declaredForm.ts`, `DeclaredForm` and
`useForm`); `itemFromValue`, `valueOf`, `uploadId`, `uploadGlyph`, `uploadThumb`, `uploadStatus` (`forms/uploads.ts`,
`UploadField` and `UploadRow`); `strokeOutline`, `outlinePath`, `strokePath`, `strokesBounds`, `pressureOf`, `renderSignature`,
`typedFontSize`, `canvasToBlob`, `dataUrlToBlob`, `PEN_SIZES` (`forms/signature.ts`); `initialAutosave`, `shouldSave`
(`forms/autosave.ts`); `PeriodGrid.vue` (the month/quarter/year pages of `PeriodPicker`); `toCalendarDate`,
`fromCalendarDate`, `weekStart` (`inputs/calendarDates.ts`, the calendars); `pickerMonths`, `pickerDayName`,
`pickerDayLabel`, `pickerWeekStart`, `pickerWeekStartName`, `pickerWord` (`inputs/pickerWords.ts`, frappe-ui's date
pickers in the app's language through a Vite plugin); `fold`, `canChoose`, `typeahead`, `boxState` (`inputs/treeSelect.ts`); `fields.css` (loaded once by the app);
`fieldtypeOf`, `fieldValue`, `mayChange` (`settings/door.ts`) and the words of `settings/words.ts` (`SettingRow`,
`FromWhenDialog`); `download`, `importApi`, `templateUrl`, `reportOf` (`transfer/transfer.ts`, `ImportWizard`).

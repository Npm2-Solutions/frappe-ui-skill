# Forms, fields, settings, import and export: `@/kit` in depth

Paths, pieces, live pages and decisions are NPM2's boilerplate's ([npm2-frappe-boilerplate](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate)).

**Contents**
- [Declared forms and the window they sit in](#declared-forms-and-the-window-they-sit-in)
- [Answering in steps](#answering-in-steps)
- [Money under figures in memory](#money-under-figures-in-memory)
- [Adding files in a form](#adding-files-in-a-form)
- [A signature in a form](#a-signature-in-a-form)
- [Choosing among a few options](#choosing-among-a-few-options)
- [A date, a time, a period](#a-date-a-time-a-period)
- [A number, a code, free words, a colour](#a-number-a-code-free-words-a-colour)
- [A node of a hierarchy](#a-node-of-a-hierarchy)
- [Choosing some of many, writing conditions](#choosing-some-of-many-writing-conditions)
- [A title changed in place](#a-title-changed-in-place)
- [A row of tools](#a-row-of-tools)
- [A field's marks](#a-fields-marks)
- [The look of a field (by path)](#the-look-of-a-field-by-path)
- [Settings of a level](#settings-of-a-level)
- [Set-up data in Settings](#set-up-data-in-settings)
- [Export and import](#export-and-import)
- [Internal parts (not for pages)](#internal-parts-not-for-pages)

`frontend/src/kit/forms`, `kit/inputs`, `kit/settings`, `kit/transfer`: every option, read from the code (the code wins).
Which piece fits which purpose: [kit-map.md](kit-map.md). Elsewhere: save models, `useDraft`, `EditBar`, `useRecordEdit`,
`EditField`, `SaveIndicator`, `LinkField`, `RecordEditPage` in [kit-record.md](kit-record.md); frappe-ui's own controls in
[inputs.md](inputs.md); server-side settings in [settings.md](settings.md); a document's lines (`DataTable :lines`) in
[kit-lists.md](kit-lists.md).

Import from `@/kit` unless a section says «by path». Live: `/boilerplate/kit/forms`, `/kit/states`, `/kit` › Inputs.
Strings a page passes are already `__()`. Kit inputs default to `size="sm"`: a page gives them `useFieldSize()` (16 px
on a phone) unless a kit container (`DeclaredForm`, `SettingsSections`) does it.

## Declared forms and the window they sit in

Decision 0051: fields come from the DocType via `boilerplate.api.edit.form` (the person's permissions), the declaration
adds what the DocType cannot say, `useDraft` saves. Guard `tests/unit/declared-form.spec.ts`.

### `defineForm`

A form declared once beside its resource (`pages/<resource>/form.ts`, in a function): the new record's dialog
(`create`) and the edit page (`sections`). Not for fields saved at once (`useRecordEdit`), not a document's lines (a
section `lines: true` hands them to `DataTable :lines`). Returns `decl` (typing only).

```ts
export const instrumentForm = () => defineForm({ doctype: 'Boilerplate Instrument', what: __('the new instrument'),
  words: { title: __('New instrument'), submit: __('Create instrument') }, another: true,
  create: ['title', 'maker', 'model', 'serial_no'] })
// the list's «New …», the kit's: defineList({ …, create: { can: 'instruments.create', form: instrumentForm() } })
defineForm<T>({ what: __('the work order'), door, tables: LINES_TABLE,          // in memory: pages/examples/workOrders.ts
  sections: [{ key: 'job', label: __('The job'), columns: 4, fields: ['subject', 'day', 'hours'] },
             { key: 'lines', label: __('Lines'), lines: true }],
  fields: { customer: { type: 'link', required: true, own: true, span: 2 } },
  validate: (values, outcome) => (outcome === 'confirm' && !values.technician ? { technician: __('Choose who goes.') } : {}) })
```

| `FormDecl` key | Default | Effect |
|---|---|---|
| `doctype?` | — | Fields from the server; without it every field declares `type` and `door` is required. |
| `what` | required | For «Leave the work order without saving?». |
| `sections?` | the DocType's Section Breaks (`columns: 2`) | The edit page's sections. |
| `create?` | required + quick-entry fields (else all visible) | The dialog's fields, in order. |
| `fields?` | — | `FormFieldDecl` by name. |
| `hide?` | — | Never shown here. |
| `validate?(values, outcome)` | — | Errors by field; `outcome` is `'save'`, `'draft'`, `'confirm'`… |
| `door?` | — | Where Save goes without a DocType. |
| `tables?` | — | Child tables: each changed row is one change. |
| `words?` | «New record», «Create» | The new record's window: `{ title, submit, created?(title) }` — «New course», «Create course», the toast after «… and add another» (default «“{0}” created»). A list's `create: { form }` names its button and ⌘K entry by `title`. |
| `another?` | `false` | «Create and add another»; `{ keep: [...] }`: the values the next one keeps. |
| `then?` | `'open'` | After Create: the record's page (where the list opens its rows), or `'stay'` on the list, which shows it (a record with no page). |
| `defaults?(given)` | the asked fields' values | What a new record starts from out of what the list gives (a lane, a group, the filters): by default only the values of the fields the window asks. |

**`FormSectionDecl`:** `key` (also the `:lines` key), `label?`, `description?`, `fields?` (names or inline
`{ field, …FormFieldDecl }`), `lines?`, `columns?: 1 | 2 | 3 | 4` (default 2; one on a phone).

**`FormFieldDecl`** (each wins over the DocType): `label?` · `type?` (required without a DocType) · `options?` (array or
`(values) => …`; the server's `choices` win) · `doctype?` (a Link's) · `filters?` (a Link's search narrowed: Frappe's
filter dict or list — `{ is_active: 1 }` for «only active job types» — or `(values) => …` from what is typed so far —
`(v) => ({ company: v.company })` for «people of this company»; sent to the one Link search (`columnSearch` → `search_link`), searched again when they change;
they narrow what is offered, not the value already there) · `create?` (a Link's «Create “…”», decision 0093 §5: `true`
with the kind's own «New …» from `registerRecord`, or `(values) => …` giving the new record the values the form knows
— the quote's customer —; offered only to who may, as the window's detour) · `required?` (bool or fn; default `reqd`, else
`mandatory_depends_on`) · `readOnly?` (why, string or fn; the server's reason first) · `show?(values)` (default
`depends_on`) · `default?` · `validate?(value, values)` · `description?` (hidden while an error shows) · `precision?` ·
`span?: 1–4` (2 for long text, HTML, links, e-mail; the dialog caps at 2) · `own?` (drawn by the page in `#field-<name>`) ·
`autocomplete?` (a text field's: `off` for a title or a code). No placeholder: a hint at rest is founding rule 10's
«never»; what would be one is the `description`.

| `type` | Fieldtypes | Control |
|---|---|---|
| `data` | Data, Phone, Barcode, Email | `TextInput` (email/tel/url) |
| `int`, `float`, `currency`, `percent` | numbers | `NumberInput` |
| `check` | Check | `Switch` (1/0) on a record's panel and in a `FieldRow`, saved at once; `Checkbox` in a form, a table, a filter (decision 0100) |
| `select` | Select, Autocomplete | `ChoicePick` (the one picker of a choice, decision 0070) |
| `link`, `dynamic-link` | Link, Dynamic Link | `ChoicePick` over the one Link search (`linkSearch`), or `options` |
| `date` | Date | `DatePick` (the one picker of a date) |
| `datetime` / `time` | Datetime / Time | `DateField` + `TimeField` / `TimeField` (typed by parts) |
| `duration`, `rating`, `color` | same | frappe-ui `Duration`, `Rating`; `ColorPicker` |
| `text` | Small Text, Text, Long Text, Code | `Textarea` |
| `html` | Text Editor, HTML/Markdown Editor, JSON | **plain `TextInput`**: declare it `own` |
| `attach` | Attach, Attach Image | **plain `TextInput`**: declare it `own` (an `UploadField`) |
| `readonly` | Read Only, unknown | text with why |

**Gotchas:** a name the server did not send (no permission, typo) is dropped silently unless it has a `type`. `eval:`
`depends_on` runs as Frappe's; one that throws counts as true. An `own` field without its slot draws nothing.
**Must:** a record's fields are declared, never `FormControl`s bound one by one; no `FormLayout` of `@framework/ui`,
no `DocForm` (retired).

### `useForm`

A declared form at work: fields read once with permissions, the part's sections, the draft that saves them. Not a draft
without a declaration (`useDraft`).

```ts
const form = useForm(instrumentForm())                         // new: form.start(defaults); open = true
const wo = useForm(workOrderForm(door), { part: 'edit', name: () => id, draft: { initial, keepCopy: true, outcome: 'confirm' } })
```

Options: `name?` (watched; empty: new), `part?` (`'edit'` with a name, else `'create'`), `lazy?` (read the fields at the
first `start()`, not at mount: a window most visits never open — `NewRecordDialog`, a part's «Add price»), `draft?` (`useDraft` options
except `doctype`/`what`/`door`/`tables`; `initial` **replaces** the server's values, `validate` **adds**; plus `label?(key)`
for keys the declaration does not know). Returns `{ decl, part, sections, fieldOf(key), draft, loading, error, reload,
start(values?, only?) }` (`only`: of `values`, only the fields the part asks). A reload while dirty keeps the person's values.
**Gotchas:** with a `doctype` it calls the server at once, dialog open or not, unless `lazy`. Call `start()` before opening a new
record's dialog. Pass `draft.focus` → `DeclaredForm`'s `focusField` so errors on a line's cell can be focused.

### `DeclaredForm`

Draws a declared form's part: `part="create"` in `FormDialog`, `part="edit"` in `RecordEditPage` with `EditBar`. Not a
table row's popup, not settings (`SettingsSections`).

```vue
<DeclaredForm ref="formRef" :form="wo" part="edit" :lines="{ lines }">
  <template #field-customer="{ id, error, size }"><LinkField :id :size :error … /></template>
</DeclaredForm>
```

| Prop | Default | Effect |
|---|---|---|
| `form` | required | From `useForm`. |
| `part` | the form's | `'create' \| 'edit'`. |
| `lines` | `{}` | A document's lines by section key (`useLines(decl, { draft })`); the table draws «Add line» and the totals the declaration asks for. |
| `readOnly` | `false` | Every field text, no «Add line». The old `readonly` is an alias. |

Slots `#field-<name>` (`own`): `{ field, id, error, value, set(v), readonly, size }` — give the control `id`;
`#after-<name>` `{ field, value }`. Exposes `focusField(key)` (a field, a line's cell `<section>.<row>.<field>`, or a
section's «Add»). Create: one column on a phone, two on a computer. Edit: section title in a 14rem column beside its
fields. Draws `ErrorState` with Retry, `FormSkeleton`, required/shown/read-only live, a non-value kept and marked.
**Gotchas:** a `lines: true` section without its `:lines` entry draws only its heading; its totals are the declaration's (`totals`, `currency`).

### `NewRecordDialog`

Internal (`kit/forms/NewRecordDialog.vue`): a list's «New …», the kit's own (decision 0076 §13). `CollectionPage` and
`SetupSection` draw it from the list's `create: { form }`; **a page never does**, nor builds «New …» by hand (a
`showNew` ref, a `FormDialog`, `useCommands`, `?new`, a push to the record on save). It draws `FormDialog` +
`DeclaredForm` with the form's `words`, `another` and `keep`; starts each new one from what the list gives (only the
fields it asks, or the form's `defaults`); adds the ⌘K entry «New …» under «Create…» (id `new-<list key>`; a global
entry in `createActions` with the same id is one row) and opens on `?new` in the address (⌘K from another page lands
with it); after Create opens the record's page (`then: 'open'`) or reads the list again (`'stay'`), and after «… and
add another» says what was made with «Open». Props `form`, `v-model:given` (null: closed), `openOf(name)`, `entry {
id, label, can, ask }`; emits `created`. Live: `/notes` (New note), Settings › Sales (New unit). A form that needs a
slot of its own (an `own` field, a detour, a pick list under it) keeps a window of the page's (`create: { start }`).

### `FormDialog`

A few fields saved together in a window: a new record, a section's «Edit», a change on a selection, a linked record
created on the spot (`detour`). Not more than one section or lines (`RecordEditPage`), not a question (`ask`).
A **quick create with first items** is still a `FormDialog`: the declared fields, then an `ItemsPick` of the catalogue
under them, written into the draft as one line each (`draft.items = codes.map((item) => ({ item, qty: 1 }))`); quantities
and prices are set on the record's page, where the lines editor is. A pick list is no lines editor, so rule 1 holds
(`pages/examples/types/NewJobDialog.vue`, live at `/examples/types/quick-create`).

```vue
<FormDialog v-model:open="open" :draft="d" :title="__('New note')" :submit-label="__('Create note')" another :keep="['city']"
            :detour="adding ? { draft: c, title: __('New customer'), submitLabel: __('Create customer') } : null"
            @detour-saved="({ name }) => { d.draft.customer = name; adding = false }" @back="adding = false">
  <DeclaredForm :form part="create" />
  <template #detour><DeclaredForm :form="customerForm" part="create" /></template>
</FormDialog>
```

| Prop | Default | Effect |
|---|---|---|
| `title`, `submitLabel` | required | The outcome named («Create note»). |
| `draft` | required | The form's draft (`useDraft`, or `useForm(…).draft`). |
| `another` | `false` | «Create and add another»: keeps `keep`, empties the rest. |
| `keep` | `[]` | Draft keys kept. |
| `size` | `'md'` | `'sm' \| 'md' \| 'lg' \| 'xl' \| '2xl' \| '4xl'`. |
| `danger` | `false` | Red submit. |
| `error` | — | A refusal of the page's, above the buttons. |
| `detour` | — | `{ draft, title, submitLabel } \| null`: the same window becomes the new linked record's form, with «Back». |
| `frozen` | — | Catalogue only (`/kit/states`): `boolean \| 'dialog' \| 'sheet'`, drawn in place. A page never passes it. |

`v-model:open`. Events `saved({ name, title?, another, unchanged? })`, `detour-saved({ name, title? })`, `back()`. Slots
default, `#detour`. **Attributes:** the page's `data-*` marks (`data-field-not-done`, `data-guide="line.not-done"`) go on
the window itself, the element with `role="dialog"` (the dialog or the sheet), while it is open: an e2e and a guide find it
whole, title and buttons included (`page.locator('[data-field-not-done]')`). frappe-ui's `Dialog` and `BottomSheet` draw in
a portal and drop what they are given; other attributes (`class`, `id`) have no place on a window and go nowhere;
`data-state` and `data-slot` stay the window's. The same rule as a field's ([A field's marks](#a-fields-marks)). Draws
`DraftConflicts`, `ErrorSummary` (from two errors), the refusal, «N changes not saved», «This takes a moment…».
**Phone:** a `BottomSheet`, main button pinned at the foot; a swipe down asks. **Keys:** first field focused; Enter,
Ctrl/⌘+Enter, Ctrl/⌘+S submit; ×, Escape, outside ask the one question when dirty («Don’t save» · «Save»;
[windows.md](windows.md#closing-with-something-written-the-one-question)).
**House style:** no Cancel/Close/Done button (decision 0025, `one-way-sources.spec.ts`); Save never disabled. **Must:**
`:draft` on every `FormDialog` (`edit-rules.spec.ts`); a dialog over a dialog is a `detour`. **Gotcha:** after `saved`
without `another` it closes itself.

Also, in short:

- `DialogFrame`: Catalogue only, by path `@/kit/forms/DialogFrame.vue` (not in `@/kit`): a dialog's or sheet's chrome drawn still, without overlay or focus trap, so states stand side by side — only `/kit/states` and `FormDialog`'s `frozen`. Props `title`, `message?`, `sheet?`, `size?` (`'md'`), `closable?` (true), `danger?`; event `close`; slots default, `#actions`.

### `WindowFrame`

The one frame of a window (decision 0096 §3): frappe-ui's `Dialog` on a computer, its `BottomSheet` on a phone (from the
bottom, the act full width pinned at the foot). For every window that is not a draft's form: a question with a real field
or two answers, a window to read (no `act`: only the ×), a choice among many, **a few steps**. Which window for which
case, and the six shapes of making something new: [windows.md](windows.md). Fields saved together stay `FormDialog`.

```vue
<WindowFrame v-model:open="open" :title="__('New document')" :steps="[__('Kind'), __('Details'), __('Check')]" :step
             :act="step < 3 ? __('Next', null, 'Step') : __('Create document')" :busy :dirty :what="__('the new document')"
             @act="next" @back="step--">…</WindowFrame>
```

| Prop | Default | Effect |
|---|---|---|
| `open`, `title` | required | `v-model:open`; the title names the act and the thing. |
| `note` | — | One line under the title, only when what follows is not obvious. |
| `size` | `'md'` | `'sm' \| 'md' \| '2xl' \| '4xl'`, by what is inside; none on a phone. |
| `act` | — | The main outcome's verb. None: a window to read, no foot. |
| `danger` | `false` | The act destroys: red. |
| `second` | — | A second outcome that does something else («Only this one»). Never a way out. |
| `secondDanger` | `false` | The second outcome destroys: red (the leave question's «Don’t save»). |
| `steps`, `step` | `[]`, `1` | At most three names: the `Stepper` under the title (compact on a phone); «Back» from step 2. |
| `back` | `false` | «Back» on the left without steps (a detour of the page's own). |
| `status` | — | On the left of the foot: «Copied», «2 changes». |
| `error` | — | The server's refusal in words, above the buttons. |
| `busy` | `false` | The act runs. |
| `dirty`, `what` | — | Closing asks the one question; «Save» only where the act saves (no steps, or the last step). |
| `actSaves` | `true` | `false` when the act is no save (Reject, Send): closing with something written offers only «Leave without saving». |
| `focus` | `'field'` | Where the cursor goes on opening: the first field, the act (`'act'`), or the × (`'none'`, a red question). |

Events `act`, `second`, `back`, `update:open`. **Keys:** Enter from a one-line field, Ctrl/⌘+Enter and Ctrl/⌘+S from
anywhere run `act`. **Gotchas:** it never closes itself on its act: the page closes it once the act is done, then a
toast says what was done; the page moves `step` (check the step first). Marks `data-window-frame`, `data-window-foot`,
`data-window-back`, `data-window-steps` for the e2e. Live: `/boilerplate/kit/windows`.

### `ErrorSummary`

A long form's errors in one box above it, each a link to its field. `FormDialog` and `FormWizard` draw it; an edit page
puts `<ErrorSummary :draft="d" />` above its form (`EditBar` does not).
Props `draft?`, `errors?` (`{ key, label, message }[]`, without a draft), `title?` («Fix {0} fields to continue»); event
`select(key)`; exposes `focus()`. With a draft: shown from two errors (or one out of view), focused after a failed Save;
`errors` ignored. `role="alert"`.

### `useUnsavedChanges`

Work not yet saved that is not a draft's (a draft calls it itself): leaving through the app asks the one question;
closing the tab gets the browser's.

```ts
const { leave, confirmDiscard } = useUnsavedChanges(dirty, { what: __('the work order'), count: changes, save })
```

Options `what?`, `count?`, `save?` (adds «Save»; true lets the move go on), `title?`, `message?`, `discardLabel?`; `confirmLabel?`,
`cancelLabel?` deprecated. Returns `{ leave(), confirmDiscard() }`. Guards route leave, a move to another record of the
same page, `beforeunload`; under `provideUnsavedSurface()` it registers there. House style (decision 0096 §10): with
`save`, «Save … before leaving?» with «Don’t save» · «Save» (focused); without, «Leave … without saving?» with one red
«Leave without saving» (`discardLabel?` for the case's words). Staying is the ×, never a button. **Gotcha:** after a
save that navigates, call `leave()` first.

Also, in short:

- `askToLeave(options?) → Promise<'save' | 'discard' | 'stay'>`: the one question, asked now (a window closing). Save only with `options.save`; Escape/×/outside answer `'stay'`. It only asks.
- `leaveQuestion`: By path (`kit/forms/useUnsavedChanges`): `leaveQuestion(options)` — the question's title, message and buttons, not asked (for drawing it frozen).
- `provideUnsavedSurface`: By path: for a surface over the page that is no route (the Settings dialog, a row's window): every `useUnsavedChanges` / `useDraft` under it registers here. Returns `{ confirm() }` — asks once for all dirty work, true when it may close.
- `unsavedSomewhere`: By path: `unsavedSomewhere()` — some page or window has unsaved work now (a guide waits).

### `useFieldSize`

`useFieldSize(): ComputedRef<'lg' | 'sm'>` — `lg` on a phone (16 px, iOS does not zoom), `sm` elsewhere, for a control a
page draws itself: `<DateField :size="size" />`. Kit containers size themselves (founding rule 18).

## Answering in steps

### `FormWizard`

A guided order where answers decide the next questions (a new customer, a survey, the import): steps beside the form,
Back, Skip, Next, Finish. Not a one-page form (`FormDialog`), not a process others move (`Timeline`).

```vue
<FormWizard v-model:step="step" :steps :submit="create" :dirty :title="__('New customer')" @focus-field="(k) => fields[k]?.focus()">
  <template #step-customer="{ errors }"><MaskedInput v-model="f.vat" preset="partita-iva" :error="errors.vat" /></template>
  <template #review="{ passed, goTo }">…</template>
</FormWizard>
<!-- with a draft: <FormWizard :steps :draft="d">: Finish saves; server errors go back to the step whose `fields` hold them -->
```

| Prop | Default | Effect |
|---|---|---|
| `steps` | required | `WizardStep[]`. |
| `linear` | `true` | A step ahead opens once those before pass; false: any, Finish checks all. |
| `layout` | `'vertical'` | Steps in a 13rem column from 768 px; `horizontal`: a row above. |
| `title` | — | Accessible name. |
| `submit` | — | Runs on Finish once all pass; a rejection shows above the buttons. |
| `finishLabel`, `reviewTitle`, `reviewDescription` | «Finish», «Review», «Check everything, then finish.» | |
| `dirty`, `unsaved` | — | Leave guard without a draft. |
| `draft` | — | Then `dirty` and `submit` are not needed. |

`v-model:step` (default the first). **`WizardStep`:** `key` (slot `#step-<key>`), `title`, `description?`, `icon?`,
`optional?` (Skip), `validate?()` (sync/async `FieldError[]`; a throw is one form error), `fields?`.
Events `finish`, `focusField(key)`, `change(key)`. Slots `#step-<key>` / default `{ step, errors, next, back }`, `#review
{ steps, passed, goTo }` (adds a last Review step). Exposes `next`, `back`, `skip`, `goTo`, `reset`.
States per step `done | current | upcoming | error | skipped | loading`; errors in an `ErrorSummary` from two; re-checks
400 ms after input while errors show. Phone: «Step 2 of 4» with a bar. Each step a `<form>`: Enter is Next.
**Gotchas:** a `step` key not in `steps` resets to the first; without `@focus-field` (and no draft) a single error is not
focused; an error with `key: ''` always shows the summary.

The pure parts (`kit/forms/wizard.ts`), for a wizard of your own; `WizardTrack` = `{ done, skipped, failed }`:

Also, in short:

- `emptyTrack()`: nothing done.
- `markChecked(track, key, passed)`: done or failed.
- `markSkipped(track, key)`: passed without answers.
- `stepStates(keys, current, track, busy?)`: each step's state, for `Stepper`.
- `isPassed(track, key)`: done or skipped.
- `canVisit(keys, index, from, track, linear)`: back always; ahead when free, or when all before passed.
- `firstUnfinished(keys, track)`: the first not passed, or −1.
- `toErrors(result)`: a check's result as `FieldError[]`.
- `errorsByField(errors)`: the first message per field.

## Money under figures in memory

**Must:** a real document's money is the server's (decision 0053, [domain.md](domain.md)); the page shows it and never
sums. These are for showcases and figures in memory (a document's lines have their `totals` declared).

Also, in short:

- `computeTotals(lines: { qty, price, discount?, vat? }[])` → `{ lines, subtotal, discount, taxable, vatGroups: { rate, base, tax }[], vat, total }`: line = qty × price less discount (0–100, clamped), to the cent; VAT per rate on that rate's sum, rounded once (highest rate first, zero bases dropped). **Live:** `/kit/lines`.
- `lineAmount(line)` → `{ gross, discount, amount }`, to the cent.
- `roundMoney(value, decimals = 2)`: half away from zero, no binary drift (1.005 → 1.01).

### `TotalsSummary`

Money lines under figures that are no lines kit's: subtotal, discount, VAT per rate, total on its own rule. Not a
document's lines (`defineLines({ totals })`, drawn by `DataTable :lines`). Props `rows: { label, value, hint?, strong?, negative? }[]`, `currency?` (the site's).
A right-aligned `<dl>`. **Gotchas:** `negative` adds «−» only when non-zero; rows are keyed by `label`.

## Adding files in a form

### `UploadField`

A form field whose value is files (a request's photos): dropped or chosen, checked, uploaded at once. Not a record's files
(`RecordFiles`), a signature, frappe-ui's `FileUploader` in an NPM2 screen.

```vue
<UploadField v-model="visit.photos" multiple layout="grid" accept="image/*" :max-size="10 * 1024 * 1024"
             :label="__('Photos')" doctype="Maintenance Visit" :docname="visit.name" />
```

| Prop | Default | Effect |
|---|---|---|
| `multiple` | `false` | A list; otherwise a new file replaces. |
| `accept`, `maxSize`, `maxFiles` | —, —, 1 unless `multiple` | Rules (bytes per file). |
| `layout` | `'list'` | `grid`: square thumbnails. |
| `label`, `description`, `error`, `required`, `disabled` | description = the rules in words | `required` only draws `*`. |
| `objects` | `false` | Value holds `{ url, name, size?, type?, fileDoc? }` instead of URLs. |
| `private` | `true` | |
| `doctype`, `docname`, `fieldname`, `folder`, `optimize` | — | Attach to a document; shrink images. |
| `transport` | `frappeTransport` | Another way to the server. |

Events `reject(files)` (`{ file, reason: 'type' | 'size' | 'count', message }`), `uploaded(item)`, `remove(value)`. States:
waiting, uploading with percent (two at a time), failed with Retry, done; Stop, Remove; the zone compact once files are
there, gone when full. **Gotchas:** Remove only takes the file out of the value (delete it on `@remove`); the value
changes only when an upload ends.

### `Dropzone`

Where files are dropped or chosen, inside a piece of your own (the import's file step); it only emits them. Props
`accept?`, `multiple?`, `disabled?`, `title?` («Drop files here, or choose them»), `description?`, `compact?`, `invalid?`,
`labelledby?`, `describedby?`. Event `files(File[])`; exposes `open()`. `role="button"`.

### `UploadButton`

One file sent from a button: a person's photo (Settings › Profile, the welcome). It opens the picker, checks the file
(`accept`, `maxSize`, the site's size), sends it with `useSendFile` (the button reads «Uploading · 40%»), says a refusal or
a failure in a toast, and emits where the file is. Not a form's value of files (`UploadField`), nor files dropped on a
page (`useFileDrop`); never frappe-ui's `FileUploader`.

```vue
<UploadButton accept="image/*" :private="false" :label="__('Change photo')" @uploaded="(f) => photo.choose(f.url)" />
```

Props `label`, `accept?`, `maxSize?`, `private?` (`true`), `doctype?`, `docname?`, `folder?`, `endpoint?`, `transport?`,
`size?` (`sm`), `variant?` (`subtle`), `iconLeft?`, `disabled?`; other attributes go on the button. Event
`uploaded(file)` (`{ url, name, size?, type?, fileDoc? }`). Leaving the page stops the upload, silently.

### `UploadRows`

Files on their way, the same list wherever files are sent (a record's files and places, the Documents page, the folder
browser's panel, `UploadField`, one file of `useSendFile`): an `UploadRow` each — thumbnail or glyph, name, progress, why
it failed — with Retry, Stop, Remove. Drawn only while there is a row; the page's `data-…` go on the `<ul>`.

```vue
<UploadRows :items="uploads.coming.value" data-documents-coming @retry="(i) => uploads.retry(i.id)"
            @stop="(i) => uploads.cancel(i.id)" @remove="(i) => uploads.remove(i.id)" />
```

Props `items`, `words?` (`(item) => string | undefined`: other words for where a row is, «Waiting for the connection»),
`label?` («Files on their way»), `disabled?` (no Retry nor Remove), `bare?` (no border, inside a panel). Events
`retry(item)`, `stop(item)`, `remove(item)`. One row alone is `UploadRow` (by path `@/kit/forms/UploadRow.vue`, an `<li>`):
only inside a list of your own drawing.

### `useUploads`

The kit's one way to send files from a page (decision 0076 §7): checked first, then the queue. Not a form's field
(`UploadField` holds one inside).

```ts
const uploads = useUploads({
  transport: () => frappeTransport({ endpoint: DOCUMENT_UPLOAD, folder: folder.value }),  // asked when files enter
  rules: { place: 'folder' },          // + accept, maxSize, maxFiles; the site's size always
  holding: () => files.length,         // for maxFiles
  changed: () => list.refresh(),       // a row done or taken away
})
uploads.add(chosen)                     // checked, queued; uploads.refused says why the others did not go
sayRefused(uploads.refused.value)       // where there is no list to show them in: one toast
await uploads.send(file, transport)     // one file as a row, awaited until it is there (after a Retry too)
```

Returns `items`, `coming` (not done), `busy`, `refused`, `check(files)` (the same check, nothing queued), `add(files, to?)`,
`send(file, to?, { failFast? })` (rejects with `FileRefused`, or with `UploadStopped` when the row is taken away),
`whenDone(item, { failFast? })`, `retry(id)`, `cancel(id)`,
`remove(id)`, `sync(values)`, `clear()` (the rows that ended), `dispose()` (called when the page's scope ends). **Must:**
where a file goes is fixed when it is added (`createUploadQueue`). **Gotcha:** a failed row keeps `send`'s promise
waiting until Retry or Remove; whoever must not wait on a Retry (an Undo's Redo, a file the server refuses for good)
passes `failFast: true`: the first failure rejects with its words and the row goes. **Must:** files on their way stop
when the page goes, so a page that sends them calls `useUploadsLeave(() => goingCount)` (by path
`@/kit/forms/useUnsavedChanges`): leaving asks «Leave and stop the uploads?», «3 files are still uploading.».

### `useSendFile`

One file sent from a page as a row: a version, a revision received, the file of an import.
`const one = useSendFile(); await one.send(to, file, rules?)` (`to`: a transport or `frappeTransport`'s options; a second
`send` stops the first); `one.rows` for `<UploadRows :items="one.rows.value" @stop="one.stop()" />`, `one.item`,
`one.sending`, `one.stop()`. The page's end stops it. Errors and refusals reject: say them with `errorMessage(e)`.

Also, in short:

- `sendFile(to, file, { onProgress?, signal?, rules? })`: one file without a row (a chat's attachment; a signature's PNG: `sendFile({ doctype, docname }, new File([await pad.toBlob()], 'signature.png', { type: 'image/png' }))`). Checked first (the site's size always): a refusal rejects with `FileRefused`, its words its message. Never frappe-ui's `upload` nor a transport called by hand.
- `checkFiles(files, { accept?, maxSize?, maxFiles?, place? }, holding = 0) → { accepted, rejected }`, each refusal `{ file, reason: 'type' | 'size' | 'count', message }`. The site's size (`siteMaxFileSize`) holds always, whichever is less. `place` picks the words: `field` (default, «this field takes…»), `record` («this system does not take…», «this record holds at most…»), `folder`, `message` (a chat's: «not a file you can send here», «At most 5 files per message»). `sayRefused(rejected)` toasts them in one message.
- `describeRules(rules)`: «PDF or images · up to 10 MB · at most 5 files».

### `createUploadQueue`

`createUploadQueue(transport, { concurrency? = 2, changed? })` → `{ items, add, retry, cancel, remove, sync, dispose }`.
`add(files, to?)` returns the new rows; **where they go is fixed at `add`**: `to`, else `transport()` called then, kept
through the wait and every Retry, so a page that opens another record or folder never sends waiting files there (keep
`transport` a function of the page's current place, not a constant read later). `cancel` leaves the row failed with
Retry; `remove` aborts and drops it; `sync(values)` keeps rows for the values held plus those uploading or failed. Call
`dispose()` on unmount.

Also, in short:

- `frappeTransport({ private? = true, doctype?, docname?, fieldname?, folder?, optimize?, endpoint? })`: uploads via `/api/method/upload_file`; resolves `{ url, name, size, type, fileDoc }`. A transport is handed to the queue or to `sendFile`, never called by hand. What a file is (`isImage`, `nameFromUrl`, `fileKind`…): kit-domain.md › File helpers.

## A signature in a form

### `SignaturePad`

A signature as a picture in a form (a delivery receipt, a customer's acceptance, a person's own signature image). Not
signing a document with who and when (`RecordSignatures`, decision 0035), nor adopting one from a scan.

```vue
<SignaturePad ref="pad" v-model="signature" :label="__('Customer signature')" signer="Giulia Rossi" required />
<!-- kept as a File: sendFile({ doctype, docname }, new File([await pad.value.toBlob()], 'signature.png', { type: 'image/png' })) -->
```

| Prop | Default | Effect |
|---|---|---|
| `label`, `description`, `error`, `required`, `disabled` | — | |
| `readonly`, `src` | — | A saved signature on white, with «Signed by … · when». |
| `signer`, `signedAt` | — | The typed name starts with `signer`. |
| `height` | 160 | px. |
| `typed` | `true` | «Type your name instead». |
| `scale` | 2 | PNG pixels per CSS px. |

Model: a PNG `data:` URL, null while empty. Exposes `clear`, `undo`, `toDataURL`, `toBlob`, `isEmpty`; a File is the
page's, with `sendFile`. Three pen widths, Undo, Clear. **Gotchas:** the model updates after each stroke (300 ms after
typing); the PNG is dark ink on transparent.

Also, in short:

- `SCRIPT_FONT`: The handwriting faces most systems have, then `cursive`: for a typed signature in the same face.

## Choosing among a few options

### `ChoiceField`

One value, or several, chosen from a list the page holds (a filter, a setting, a window that saves no record: a new
job's type, a report's company): the kit's one picker (`ChoicePick`, decisions 0070 and 0093) with a field's label,
description and error (`FieldFrame`). A record's field is `EditField`/`LinkField`, a declared form's field its own
control; this is for the rest. Never frappe-ui's `Select`, `Combobox`, `MultiSelect` or `Autocomplete` in a page: the
`picker` rule of `kit-rules.spec.ts` fails.

```vue
<ChoiceField v-model="job.type" :options="types" :label="__('Type')" required />
<ChoiceField v-model="job.skills" :options="skills" :label="__('Skills')" multiple />
```

Props `options` (`(string | Choice)[]`), `label?`, `name?` (what a screen reader hears when there is no label),
`description?`, `error?`, `required?` (no «—»), `emptyable?` (default: not `required`), `multiple?`, `disabled?`,
`placeholder?`, `search?` (a server's search: `linkSearch`), `look?`, `size?` (`sm`), `ground?` (`form`), `id?`;
`v-model`: `string | null`, or `string[]` with `multiple`. Values are strings: a number is written as one and read back
with `Number(…)`. A sentinel for «all» or «sample» is a value of its own (`'*all'`), never `null` with two meanings.

### `ItemsPick`

Several things chosen in a form, each with its state in view (instruments with their calibration, documents with their
revision): rows (icon, name, a line, `StatusBadge`, ×), then one button opening a search of the things not yet chosen. A
thing with `why` is not offered and said under the button. Not people (`PeoplePick`), one thing (`ChoiceField`), free words
(`TagsInput`), ordered columns (`PickList`).

```vue
<ItemsPick v-model="job.instruments" :options="instruments" :label="__('Instruments')" :add-label="__('Add an instrument')" />
```

| Prop | Default | Effect |
|---|---|---|
| `options` | required | `ItemChoice`: `{ value, label, description?, icon?, status?, why? }`. |
| `label` | `''` | Label and group name. |
| `chooseLabel` / `addLabel` | «Choose» / «Add» | The button with nothing / some chosen. |
| `placeholder` | «Search…» | |
| `error` | `null` | In red under it. |
| `disabled` | `false` | Rows only. |
| `context` | `'Status'` | The status words' context. |

`v-model: string[]`. States: nothing chosen, some, all (no button), nothing found, some not offered. Inside a
`FormDialog` or `DeclaredForm` its label takes the form's label style by itself (`kit/forms/inForm.ts`: `provideInForm`
/ `useInForm`), so first items under a declared form line up with its fields (`pages/examples/types/NewJobDialog.vue`).

### `ChoiceCards`

A few options that need explaining (a plan, a kind of visit), one or several. Not plain words or many options
(`ChoiceField`), a view switch.

```vue
<ChoiceCards v-model="visit.kind" :label="__('Kind of visit')" :options="[
  { value: 'repair', title: __('Repair'), description: __('Something is broken'), icon: 'lucide-wrench', badge: __('Due') }]" />
```

| Prop | Default | Effect |
|---|---|---|
| `options` | required | `{ value, title, description?, icon?, badge?: string \| { label, theme? }, disabled? }`. |
| `multiple` | `false` | Check boxes. |
| `label`, `description`, `error`, `required`, `disabled`, `name` | — | `required` draws `*` only. |
| `columns` | options count, ≤ 3 | 1–4 on a wide screen; one on a phone. |
| `indicator` | `'end'` | `'start' \| 'end' \| 'none'`. |

Model `V | V[] | null`. A real radiogroup: one Tab stop, arrows, Space. A single choice cannot be cleared once made.

### `ProposedValue`

A decisive field that starts empty (who makes a document, whether it goes to the client, the day a revision is in
force, the day a revision arrived, a transmittal was sent, the client answered: decision 0069 §6). The server proposes, the person confirms with one press or chooses another value in the field;
nothing is written by default, and the server refuses the field empty with why. Not a placeholder (it says nothing
chosen), not a default in `initial` (a default is a choice nobody made).

```vue
<FormControl v-model="d.draft.made_by" type="select" :options="madeBy" :label="__('Who makes it')" />
<ProposedValue v-if="!d.draft.made_by" :proposal="label(proposed.made_by)" @use="d.draft.made_by = proposed.made_by" />
```

| Prop | Default | Effect |
|---|---|---|
| `proposal` | required | The value proposed, in words; nothing drawn when empty. |
| `from` | — | `'ai'`: an AI proposes it (a value read from a document): «Proposed by the AI: …», violet with the sparkles (decision 0109 §3). |

Emits `use` (the page writes the proposal in its field). The proposal and its words come from the server.

### `AiMark`

Under a field whose value an AI wrote (a PDF read by the AI, the field filled as it opens): «Read by the AI · page 2:
check it against the document», violet with the sparkles (decision 0109 §3). Drawn only while the value is still the
one read: once the person changes it, the value is theirs and the mark goes. An AI writes into a decisive field only
with this mark, or proposes with `ProposedValue from="ai"` and waits for «Use it».

```vue
<FormControl v-model="d.draft.heat_input" :label="__('Heat input')" />
<AiMark v-if="read.heat_input === d.draft.heat_input" :page="read.pages.heat_input" />
```

Props: `page` (the page of the document), `text` (other words, when it was not read from a document).

### `ToggleGroup`

Pressed-or-not buttons, one value or several (weekdays, quick filters), and — large — the answer given on site with gloves
(Acceptable · Not acceptable · Not done; decision 0082). Not a view switch (`kit-rules.spec.ts` flags view names), a mode
of the work over a `OneByOne`'s items (its `passes`: [kit-display.md](kit-display.md#onebyone) — an answer is pressed in
its meaning's colour and emptied by a second tap, a mode is neither), explained options (`ChoiceCards`), or inside a
`Toolbar` (`ToolbarToggleGroup`).

```vue
<ToggleGroup v-model="days" type="multiple" :options="weekdays" :aria-label="__('Working days')" />
<ToggleGroup v-model="outcome" size="lg" :aria-label="__('Outcome of {0}', [line.code])" :options="[
  { value: 'ok', label: __('Acceptable'), icon: 'lucide-circle-check', theme: 'green' },
  { value: 'no', label: __('Not acceptable'), icon: 'lucide-circle-x', theme: 'red' },
  { value: 'skip', label: __('Not done…'), icon: 'lucide-ban', theme: 'gray' }]" />
```

Props `options: { value: string, label?, icon?, ariaLabel?, disabled?, theme? }[]`, `type?` (`'single'`), `disabled?`,
`size?` — `sm` (default: 24 px, a toolbar's or a form's quiet group) or `lg` (each option at least 64 px high, the icon above
its word, the options sharing the whole width, for a gloved hand); model `V | V[] | undefined`; attributes fall to the
group. `theme` is the colour of what the option means, from the kit's six themes (`toneClasses`): at rest its icon and word
carry it (large); pressed, a large option is filled solid with it, the ink inverse, and a check in its corner (read in full
sun: a pressed «Not done» is a dark block, never a gray shade of the rest); on `sm` only the pressed word takes it. Never the only sign:
the word is always written. **Gotchas:** string values only; in `single` a second press empties it (say so: «Tap it again to
put it back to judge»); no label or error of its own; its arrow keys are its own (`OneByOne` leaves them to it). **Live:**
index (both sizes), `field` (the large one on a line).

## A date, a time, a period

### `DateField`

A date typed by parts in the site's order (`fieldParts()`), with a calendar button (or two with `range`): the date half of
a declared `datetime` field, and a page's own date that is no DocType field (a dialog's «Valid until» in
`pages/instruments/InstrumentDetail.vue`). A declared form's or a record's `date` field is `DatePick`
([kit-lists.md](kit-lists.md#datepick)), drawn by the kit. Not a date always on screen (`DateCalendar`), a report's
period (`PeriodPicker`).
`<DateField v-model="visit.date" :label="__('Visit date')" :min="today" required :size="fieldSize" />`
Props `range?`, `label?`, `description?`, `error?`, `required?`, `disabled?`, `readonly?` (no button), `min?`, `max?`,
`isUnavailable?(date)`, `calendar?` (`true`), `size?` (`'sm'`), `id?`, `ariaLabel?`. Model `YYYY-MM-DD` (range `[from,
to]`, `[from]` half done), null while incomplete. ↑/↓ change a part, digits fill and move on. The popover is a
`DateCalendar` (range: `DateRangeCalendar`). **Gotcha:** `isUnavailable` is not applied to the range calendar.

### `TimeField`

A time typed by parts on the site's clock (24 h or AM/PM). Not a duration (`Duration`).
Props `label?`, `description?`, `error?`, `required?`, `disabled?`, `readonly?`, `step?` (minutes per ↑/↓, 1), `seconds?`,
`min?`, `max?` (`HH:mm`), `size?`, `id?`, `ariaLabel?`. Model `HH:mm` (`HH:mm:ss`), null while incomplete.

### `TimeSteps`

The hour of something that just happened, told standing and often with gloves — the arrival on site, a wasted trip, the
end of a job, most often a few minutes back (decision 0082). − and + move it to the previous or next round mark of `step`
minutes on the person's clock (10:42 − → 10:40 → 10:35), never past `max` — **now, by default** — nor before `min`; the
hour stands in big type between two 56 px targets, with how long ago under it («15 minutes ago», the day too when it is not
today), the three in one gray box as every value that can change (rule 8; an error edges it red); no keyboard opens. Not a time typed at a desk (`TimeField`), a planned slot (the scheduler), a duration.

```vue
<TimeSteps v-model="d.draft.arrived_at" v-bind="d.bind('arrived_at')" :label="__('Arrival time')"
           :description="__('It can go back, never after now.')" />
<TimeSteps v-model="d.draft.left_at" :label="__('Left at')" :min="d.draft.arrived_at" :step="15" />
```

Model: a **Frappe Datetime** (`YYYY-MM-DD HH:mm:ss`, the site's zone), as a Datetime field takes it and `toFrappeDatetime`
writes it (an ISO string reads too, and comes back a Frappe Datetime); null shows «—», a first + puts now and a first − the mark before it. An
instant, never an `HH:mm`: «never after now» compares instants, a night's work goes back past midnight (00:05 − → 00:00 →
23:55 of the day before, written with its day), a summer-time change is crossed as the clock crosses it, and the page never
joins a day and an hour on the wrong clock. The hour and its marks are the person's (`userZone`), written on the site's
clock (`formatTime`). Props `label?`, `description?`, `error?`, `required?`, `disabled?`, `step?` (5; the marks are its
multiples, so it best divides 60), `max?` (`'now'` default, moving while the page is open; a Frappe Datetime, a `Date`;
`null` for none), `min?` (the same kinds; none), `id?`, `ariaLabel?`. On a bound its button is off and the line under the
hour says why («Now · it cannot be later», «… · it cannot be earlier than 08:00»): never a silent disabled. The hour is a
`spinbutton` (its words in `aria-valuetext`, the day included when not today); − and + are named («5 minutes earlier») and
out of the Tab order, as a spinbutton's buttons are; a tap is said aloud. Keys on the hour: ↑ ↓ a step, Page ↑ ↓ an hour's
mark, Home and End the bounds. `v-bind="d.bind(key)"` gives it the draft's id (the focus on an error) and error. Pure rules
in `kit/inputs/timeSteps.ts` (`stepInstant`, `boundOf`, `atBound`). **Gotcha:** a model in `HH:mm` reads as nothing («—»):
give it the instant. **Live:** `field` («Correct the arrival…» after «I have arrived»).

### `DateCalendar`

A month grid always on screen (a side panel, a scheduling page); a form's date field is `DatePick`, a page's own `DateField`. Props `min?`, `max?`,
`months?` (1), `isUnavailable?` (struck through). Model `YYYY-MM-DD | null`. Week start from System Settings; arrows,
PageUp/PageDown, Home/End.

### `DateRangeCalendar`

A stretch of days on a grid always on screen (leave, a booking). Not a report's period, a form's two dates. Props
`min?`, `max?`, `months?` (2), `maxDays?`. Model `string[]`: `[from, to]`, `[from]`, `[]`.

### `PeriodPicker`

The period of a report or filter: a preset, a month, quarter or year, or two days; with a fiscal year. Not a form's
dates, a calendar always on screen.

```vue
<PeriodPicker v-model="period" :label="__('Period')" arrows :fiscal-start="4" />   <!-- period.from, period.to -->
```

| Prop | Default | Effect |
|---|---|---|
| `presets` | all of `PERIOD_PRESETS` | Which presets. |
| `pickers` | `['month', 'quarter', 'year']` | Page pickers. |
| `custom` | `true` | Two days. |
| `fiscalStart` | 1 | Month the fiscal year starts. |
| `arrows` | `false` | ‹ › for before/after (disabled while empty). |
| `label`, `description`, `error`, `disabled`, `placeholder`, `size`, `today`, `min`, `max` | «Choose a period», `'sm'` | `min`/`max` bind only the custom range. |

Model `Period | null` = `{ from, to, preset, label }` (days included). Phone: one page at a time with Back. A stepped preset
keeps its kind.

The period maths (`kit/inputs/period.ts`; every date a `YYYY-MM-DD` day; `PeriodOptions` = `{ today, weekStart?,
fiscalStart? }`):

Also, in short:

- `PERIOD_PRESETS`: `today`, `yesterday`, `this_week`, `last_week`, `last_7_days`, `last_30_days`, `this_month`, `last_month`, `this_quarter`, `last_quarter`, `this_year`, `last_year`.
- `presetRange(preset, o)`: `{ from, to }` or null (`month`, `quarter`, `year`, `custom`).
- `presetPeriod(preset, o)`: `presetRange` with its name.
- `presetLabel(preset)`: «This month».
- `periodFromRange(from, to, o)`: the simplest name for two days (a preset, a month, quarter, year, else custom); for a period read back from the URL.
- `stepPeriod(period, step, o)`: the period before/after of the same kind.
- `rangeText(from, to)`: «3–24 Nov 2026».
- `monthRange(year, month)`.
- `quarterRange(year, quarter, fiscalStart?)`.
- `yearRange(year, fiscalStart?)`.
- `quarterOf(day, fiscalStart?) → { year, quarter }`.
- `fiscalYearOf(day, fiscalStart?)`: named by its starting calendar year.
- `endOfMonth(day)`.
- `monthPeriod(year, month)`: «November 2026».
- `quarterPeriod(year, quarter, fiscalStart?)`: «Q2 2026».
- `yearPeriod(year, fiscalStart?)`: «2026» or «Fiscal year 2026/27».
- `customPeriod(a, b)`: two days in order, preset `custom`.
- `yearName(year, fiscalStart?)`: «2026» or «2026/27».
- `monthName(year, month)`: «November 2026».
- `monthShortNames()`: short month names, January first.
- `gridStep(index, key, columns, count)`: where a key moves on a grid of cells (arrows, Home/End, PageUp/PageDown).
- `yearPage(year, size = 12)`: the years on the grid page holding `year`.

## A number, a code, free words, a colour

### `NumberInput`

A number or money typed and shown in the site's format, with − / +, arrows and the wheel. **Must:** never `TextInput
type="number"`; not a duration or rating.
`<NumberInput v-model="price" :label="__('Price')" currency="EUR" :step="0.5" />`

| Prop | Default | Effect |
|---|---|---|
| `label`, `description`, `error`, `required`, `disabled`, `id`, `ariaLabel`, `describedby` | — | |
| `min`, `max`, `step` | —, —, 1 | Steppers disabled at the bounds. |
| `currency` | — | Money. |
| `percent` | — | 0–100 as Frappe keeps it. |
| `decimals` | the site's | 0: a whole number. |
| `size` | `'sm'` | `'xl'` in the field (decision 0082): a 56 px box, − and + of 56 × 64 px, the number large; a tap said aloud. |
| `invalid` | — | Marked when the message is elsewhere. |
| `align` | `'center'` | `'start'` beside left-aligned fields; `'end'` in a column. |
| `steppers` | `true` | |

Model `number | null` (empty is null, never 0). Event `blur`; exposes `focus()`. A non-number stays with what to write.
**Gotcha:** the model changes on Enter, blur or a step, not per keystroke.

### `MaskedInput`

A code written as it is read and checked as typed: IBAN, Partita IVA, Codice Fiscale, CAP, or a pattern of your own.
`<MaskedInput v-model="customer.vat" preset="partita-iva" :label="__('Partita IVA')" :error="errors.vat" />`
Props `preset?` (`'iban' | 'partita-iva' | 'codice-fiscale' | 'cap'`), `mask?` (`9` digit, `a` letter, `*` either), `upper?`,
`label?`, `description?`, `error?` (wins), `required?`, `disabled?`, `placeholder?`, `size?`, `unmask?` (`true`),
`validate?(raw)`, `id?`, `ariaLabel?`. Model `string | null`. Event `validity(message)`; exposes `validate()`, `focus()`.
Checks on leaving, then while correcting; a tick when valid. **Gotcha:** the draft does not see the field's own message:
repeat the check in the form's `validate` (`validatePartitaIva`).

### `PinInput`

A short code one character per box (OTP, PIN). Props `length?` (6), `mask?`, `numeric?` (`true`), `disabled?`, `label?`.
Model `string[]` (`code.join('')`); event `complete(code)`. Paste fills every box. **Gotchas:** the label is not tied to the
boxes; no `error` prop (use `FieldErrorText`).

### `TagsInput`

Free values as chips (tags, e-mails); known values are `ChoiceField multiple`. Props `label?`, `description?`, `error?`,
`placeholder?`, `max?`, `disabled?`, `validate?(value)`. Model `string[]`. Enter, comma, paste or blur adds; duplicates
skipped. `validate` returns the reason: said under the field, the text kept to correct. **Gotcha:** no `required` or
`size`.

### `ColorPicker`

A colour for a calendar, a label: presets, then any. Not a status theme (`registerStatusThemes`), a brand colour.
`<ColorPicker v-model="calendar.color" :label="__('Calendar colour')" />`. Props `label?`, `presets?` (eight). Model
`#rrggbb` (default `#1F7AE0`; never null). Opens `ColorPanel`. No `error`, `required` or `size`.

Also, in short:

- `ColorPanel`: By path `@/kit/inputs/ColorPanel.vue`: the inside of `ColorPicker`'s popover (swatches, area, hue, hex), alone for a cell's colour editor. Props `presets?`, `hexField?` (`true`); model `#rrggbb`. The masks (`kit/inputs/masks.ts`). `MaskError` = `{ code: 'incomplete' | 'length' | 'country' | 'format' | 'checksum' | 'month' | 'day', … }`:
- `MASK_PRESETS`: The four presets `{ pattern, upper?, inputmode, placeholder, validate }`.
- `maskErrorText(kind, error)`: «An IBAN from IT has 27 characters; this one has 25.»
- `validateIban(text)`: country length, then mod 97; empty is null.
- `validatePartitaIva(text)`: 11 digits and check digit; a leading «IT» ignored.
- `validateCodiceFiscale(text)`: 16 characters (month, day, omocodia, check) or 11 digits.
- `validateCap(text)`: five digits.
- `applyMask(input, pattern, { upper? }) → { value, raw, complete }`.
- `maskEdit(before, after, caret, pattern, o?)`: one edit in a masked field, with the caret.
- `caretAfterRaw(value, count, pattern)`: the caret after `count` typed characters.
- `compactIban(text)`: no spaces or dashes, capitals.
- `ibanMod97(iban)`: 1 when right.
- `vatCheckDigit(first10)`: a Partita IVA's 11th digit.
- `cfCheckChar(first15)`: a Codice Fiscale's 16th letter.
- `IBAN_LENGTHS`: Lengths by country; unlisted: 15–34.

## A node of a hierarchy

### `TreeSelect`

One node of a hierarchy in a field (an account, an item group), or several. Not browsing a tree (`TreeView`, `TreeMode`),
a flat choice (`ChoiceField`).
`<TreeSelect v-model="entry.account" :nodes="accounts" :load-children="load" :label="__('Account')" :label-of="(k) => names[k]" />`

| Prop | Default | Effect |
|---|---|---|
| `nodes` | required | `TreeViewNode[]`; a group with `children` undefined loads on opening. |
| `multiple` | `false` | Tri-state boxes, «N chosen · Clear · Done». |
| `selectable` | `'leaves'` | `'all'`: groups too. |
| `loadChildren` | — | `(node) → Promise<nodes>`. |
| `label`, `description`, `error`, `required`, `disabled`, `size`, `emptyText` | | |
| `placeholder` | «Choose one…» / «Choose…» | |
| `searchable` | `true` | |
| `labelOf` | — | Name of a saved key not loaded yet. |

Model `string | string[] | null`. Keys: arrows, → in, ← out, Enter picks, type-ahead. **Gotchas:** search finds only loaded
levels; ticking a group ticks only its loaded leaves.

Also, in short:

- `filterTree(nodes, query, extra?) → { nodes, open, matches }`: matches with their ancestors.
- `visibleRows(nodes, open, extra?, loading?)`: the rows shown with these groups open.
- `toggleInTree(index, selected, key, selectable)`: keys after a click in a multiple picker.
- `treePath(index, key, separator = ' › ')`: «Assets › Current assets › Bank» (`index` from `indexTree`).

## Choosing some of many, writing conditions

### `PickList`

Available and Selected lists, to choose some items **and order them** (a report's columns, a team). Not choosing
without order (`ChoiceField multiple`); not a table's columns («Columns»).

```vue
<PickList v-model="chosen" :options="fields" :available-label="__('Fields')" :selected-label="__('Exported, in order')" />
```

Props: `options` (required: `{ value, label, description?, icon?, locked? }[]`), `availableLabel`, `selectedLabel`,
`searchable` (`true`), `reorder` (`true`), `listHeight` (`18rem`), `phone`, `disabled`. Model: chosen values in order. No
events or slots. Keys: Space marks, Shift ranges, Ctrl/⌘+A, Enter sends
across, Alt+↑/↓ reorders; drag too; each move announced. Live `/kit/data`. Gotcha: a model
value with no option is dropped silently.

Its pure parts (`kit/inputs/pickList.ts`):

- `availableItems(options, selected)`: not chosen, in options' order.
- `selectedItems(options, selected)`: chosen, in chosen order.
- `filterPickItems(items, query)`: every word, accents and case folded.
- `addValues(selected, values, at = null) → string[]`.
- `removeValues(selected, values) → string[]`.
- `moveValuesTo(selected, values, index) → string[]`.
- `reorderValues(selected, marked, 'up' | 'down' | 'top' | 'bottom') → string[]`.
- `canReorder(selected, marked, direction) → boolean`.
- `markRange(order, anchor, target) → string[]`.
- `toggleMark(marked, value) → string[]`.

### `FilterBuilder`

A rule of nested and/or conditions (a saved filter, a rule's scope): Frappe's `ConditionBuilder` (`@framework/ui`) with
the kit's words, loaded lazily. Not a list's filters.

```vue
<FilterBuilder v-model="rule" doctype="ToDo" reorderable />  <!-- or :fields; toConditionExpression(rule, { fields }) -->
```

Props: `labels`; passed through `doctype`, `fields`, `operatorsForField`, `columns`, `maxDepth` (4), `newCondition`,
`readonly`, `bordered`, `reorderable`, `expression`, `fieldPrefix`, `label`, `description`, `error`, `required`. Model
`ConditionGroup | null`. Event `update:expression`. Slots `#condition`, `#condition-value`, `#group`, `#empty`,
`#condition-where`, `#condition-conjunction`, `#condition-actions`, `#add-condition`. Gotcha: it is controlled.

## A title changed in place

### `InlineEdit`

The title changed in place (`RecordPage`'s `h1`), or a page's own heading that renames. Not a record's other values
(`EditField`), a table cell, a pencil beside a field.

```vue
<InlineEdit :field="edit.field('title')" size="2xl" :label="__('Title')" />            <!-- a record, at once -->
<InlineEdit v-model="board.name" :label="__('Board name')" @submit="rename" />          <!-- a page's own -->
```

Props `field?` (a `FieldHandle`), `placeholder?` («Click to edit»), `disabled?`, `size?` (`'base' | 'lg' | '2xl'`), `label?`,
`allowEmpty?`, `maxlength?`. Model `string | null` (without `field`). Events `submit`, `cancel`; exposes `edit()`. Enter
saves, Escape restores, blur saves; locked: text with the reason. **Gotcha:** without `field` and `allowEmpty`, an empty
value silently keeps the old one.

## A row of tools

One Tab stop, arrows between tools: an editor's formatting bar, a canvas's controls. Not a page's acts, a view switch.

```vue
<Toolbar :label="__('Formatting')">
  <ToolbarToggleGroup v-model="marks" type="multiple" :options="[{ value: 'bold', icon: 'lucide-bold', ariaLabel: __('Bold') }]" />
  <ToolbarSeparator />
  <ToolbarButton icon="lucide-link" :label="__('Add link')" @click="addLink" />
</Toolbar>
```

### `Toolbar`

The bar itself: a white strip with a thin border, one Tab stop and arrow keys between its tools (Reka's toolbar). Prop
`label?` (the accessible name, default «Toolbar»); default slot holds the tools.

### `ToolbarButton`

One tool in a `Toolbar`. Props `label` (required: the name, shown as tooltip when only the icon shows), `icon?`,
`showLabel?` (the word beside the icon), `disabled?`; clicks fall through (`@click`).

### `ToolbarSeparator`

A thin vertical rule between groups of tools in a `Toolbar` (`role="separator"`, vertical); arrow keys skip it. No props,
slots or events; use it instead of a hand-drawn border.

### `ToolbarToggleGroup`

Pressed tools inside a `Toolbar`. Props `options` (as `ToggleGroup`), `type?` (`'single'`); model `V | V[] | undefined`;
pressed on a darker gray. **Gotcha:** as `ToggleGroup`, `single` empties on a second press.

## A field's marks

**House style** (decision 0082, «Dopo»). A page's `data-*` marks — for its e2e (`data-field`, `d.bind(key)` gives it),
for a guide (`data-guide="line.throat"`) — go on **what the person sees as one thing**: a field whole, its label, its
box, its help and its error; a window whole (`FormDialog`). So one selector finds every field, whatever draws it, and
reads in it: `[data-field="throat_mm"] input`, `[data-field="throat_mm"] [role="alert"]`, a guide framing the label
with the box.

| Piece | Where its `data-*` go |
|---|---|
| `FormControl` (frappe-ui's, changed by the kit at build: `kit/build/frappeUiMarks.ts`, `kit/forms/fieldMarks.ts`) | the field's outer element, where frappe-ui puts the page's `class`: the box around label, control, help and error; a bare control with none of them (a `textarea`, a `select` without a label), its own box. They follow it when a label or an error comes and goes. `aria-*`, `placeholder`, `autocomplete`, listeners stay on the control; `data-state` and `data-slot` are the control's own |
| `EditField`, `NumberInput`, `DateField`, `TimeField`, `TimeSteps`, `MaskedInput`, `TagsInput`, `PinInput`, `ToggleGroup`, `SoftLinkField` | their root, the field whole |
| `FormDialog` | the window, the element with `role="dialog"` (§ `FormDialog`) |
| `LinkField` | its picker's button (with its `aria-*`): not yet the field whole |
| frappe-ui's bare controls (`TextInput`, `Password`, `Textarea`, `Select`, `Combobox`, `Checkbox`) | their control, as frappe-ui draws them: a page that marks one marks the control |

**Never** a `<div data-field="…">` around a `FormControl` to find it: the mark is already on the field. An e2e fills
inside the mark (`[data-x] input`, `getByRole('textbox')`), never on it: `.fill()` and `.check()` on a field's box
throw. A test that still reads `input[data-x]` on a `FormControl`, or `[data-x][aria-invalid="true"]`, reads
`[data-x] input` and `[data-x] [aria-invalid="true"]`. Guard `tests/unit/form-control-marks.spec.ts` (the real
`FormControl` with the change; the change against the frappe-ui installed: an update that moves the text fails there).

## The look of a field (by path)

For a control the kit does not have yet (better: build it in the kit). Rules in [founding-rules.md](founding-rules.md) rule 8; guard
`look-rules.spec.ts`.

### `fieldStyles`

By path `@/kit/inputs/fieldStyles`:

| Export | What |
|---|---|
| `FieldGround`, `FieldVariant`, `FieldSize` | `'panel' \| 'form' \| 'gray' \| 'table' \| 'filter'`; `'subtle' \| 'outline' \| 'ghost'`; `'sm' \| 'md' \| 'lg'` |
| `GROUND_LOOK`, `fieldVariant(ground)` | panel/form/filter `subtle`, gray `outline`, table `ghost` |
| `isQuiet(ground)`, `groundOn(ground, phone)`, `QUIET` | quiet grounds (become `form` on a phone); `{ 'data-field-quiet': '' }` for a container |
| `EMPTY`, `emptyText(ground, focused, hint?)` | «—» at rest on panel and table |
| `ERROR_TEXT` | `'text-ink-red-6'`, the one red |
| `FIELD_BOX`, `FIELD_PAD` | heights, radius, padding per size |
| `fieldSurface(state, look?)` | a kit control's box classes (rest, hover, focus, error, disabled; `data-field-box`) |

Also, in short:

- `FieldFrame`: By path `@/kit/inputs/FieldFrame.vue`: label, help and error around a kit control, as `FormControl` draws them. Props `label?`, `description?`, `error?`, `required?`, `disabled?`, `id?`, `group?` (no `for`). Slot `{ ids: { control, labelledby, message, describedby }, invalid }`; an error marks `data-field-invalid`.

## Settings of a level

Founding rule 28, decision 0038. Declared on the server ([settings.md](settings.md)); a level is `'company' | 'profile' |
'party'`. Ready screens: `settings/panels/DeclaredPanel.vue`, `ProfilesPanel.vue`, `pages/registry/CustomerSettings.vue`.
**Must:** no Single's fields for a setting, no cascade written by hand.

### `useSettings`

The settings of one level on a surface (a module's tab, a profile, a customer). Not the app's own standalone settings
(`settings/doors.ts` + `useRecordEdit`).

```ts
const s = useSettings({ level: 'party', party: () => props.party, load: () => get('api.customer_settings.customer', { party }) })
watch(() => props.party, () => void s.reload(), { immediate: true })
// <SettingsSections :settings="s" @overrides="…" /> <FromWhenDialog :settings="s" /> <SaveIndicator :state="s.edit.state.value" />
```

Options `level`, `party?`, `profile?`, `load` (`{ groups }`). Returns `groups`, `rows`, `failed`, `loading`, `asking` (the
open «from when?» question: `{ row, value, consequence?, answer(extras | null) }`), `edit` (a `useRecordEdit` handle; each setting a field by key), `reload()`, `replace(row)`,
`shown(row)`, `level`. Writes at once through `declaredSettingsDoor`; a dated setting waits for `FromWhenDialog`.
**Gotchas:** call `reload()` (load is not called by itself); without `FromWhenDialog` a dated change waits forever.

### `SettingsSections`

A surface's settings in groups and sections. Props `settings`, `keys?` (only these, in order), `showGroups?`,
`changeLabel?`. Event `overrides(row)` (open `OverridesDialog`). Headings only with more than one section; hidden
settings go; sizes fields with `useFieldSize`.

### `SettingRow`

One declared setting, in frappe-ui `SettingsRow`'s look; drawn by `SettingsSections`. Props `row`, `field`
(`settings.edit.field(row.key)`), `size?`, `changeLabel?` («Change for this customer»); event `overrides`. Draws name,
purpose, what it inherits and from where, «From …», the last change, «N customers do otherwise», the value as an
`EditField`, «Back to the company's». Phone: the control under the words.

### `SettingSource`

Where a decided value on a record came from: one gray line, the whole chain on click. Props `decision` (from
`api.settings.explain`: `{ key, value, shown, level, from, said, off, at, chain }`), `label?`. The words are the server's.

### `FromWhenDialog`

«From when?» before a dated setting changes, plus the reason and source when asked, and the confirmation of a change
that rereads records (decision 0042). Prop `settings` (opens while `settings.asking`). A required reason under 5
characters or a missing source is refused. One button, «Change»; ×/Escape change nothing; a sheet on a phone. **Gotcha:** «today» is the browser's day.

### `OverridesDialog`

Who does otherwise than the company for a setting. Props `row`, `customerRoute?(name)`; `v-model:open`. Loads
`api.customer_settings.overrides` on open: loading, `ErrorState`, a `DataTable`.

Also, in short:

- `declaredSettingsDoor({ level, party?, profile?, rows, written?, ask? })` (`settingsDoor` in the code): the door `useSettings` builds (`api.settings.set_value` / `clear_value`). Only with `useRecordEdit` where `useSettings` does not fit.
- `parseRange(text)`: «8-12», «08:00 - 12:30» → `{ from, to }` or null.
- `hoursRangeText(value)`: «08:00–12:00».

## Set-up data in Settings

Founding rule 32, decision 0061. The records a company makes once and then only picks from a link field (units, tax rates,
payment terms, price books, courses) live in their module's tab of Settings («By module»), never in the menu. The
declarations: `frontend/src/settings/setup.ts`. **House style:** no `meta.nav` on a set-up DocType's routes; one «New …»
per list, in its section.

### `defineSetup`

Declares a module's tab of set-up data once, a line per DocType, in the app's `settings/setup.ts` (`SETUP`). Not a list
page of the menu (`CollectionPage`): the section reuses the list's own declaration (`defineList` with `doctype`).

```ts
import { defineSetup } from '@/kit'
export const SETUP = [
  defineSetup({
    value: 'trade', label: 'Sales', icon: 'lucide-tags', module: 'trade',
    lists: [
      { doctype: 'Tax Rate', label: 'Tax rates', description: 'The VAT rates a document’s lines pick.',
        access: 'tax_rates.read',
        collection: () => import('@/pages/trade/rates').then((m) => m.taxRatesCollection),
        record: 'TaxRate', formerly: '/tax-rates' },
    ],
  }),
]
```

Tab: `value` (the slug, `?settings=<value>`; the module's key when there is one), `label`, `icon`, `module?` (off: the tab
and the redirects are gone), `lists`. A list: `doctype`, `label` and `description` (English, translated where drawn; the
translations guard reads them), `access` (who reads them: the section shows to them, the tab to who reads one of its lists),
`collection` (the lazy factory of the list's `defineList`; its `create: { form, can }` is the section's «New …», the kit's
`NewRecordDialog` with its ⌘K entry), `record?` (the record
page's route name), `formerly?` (the old list path). Helpers from the same module: `setupRedirects(SETUP)` (spread into
`routes.ts`: each old address leads to its tab through `beforeEnter`, after the guards read its capability and module;
a plain `redirect` would skip them), `setupListRoute(SETUP, doctype)` (a record's
`defineRecord({ list: { label, route } })`: back to its tab; throws for a DocType declared nowhere), `setupTabOf`,
`settingsRoute(tab)`, `setupProblems(SETUP, routes)` (the guard's words: a set-up page or old address in the menu, a page
highlighting a menu item, an address that leads nowhere, a DocType or tab declared twice). `settings/registry.ts` turns
each tab into a Settings tab. **Gotchas:** a record route keeps no `activeNav` to a menu item; a module that also declares
settings gets one tab, its settings on top (`DeclaredPanel`'s slot) and its lists under; the old route names
(`TaxRates`…) are gone, only their paths stay.

### `SetupLists`

The panel of a `defineSetup` tab; `settings/registry.ts` mounts it, a page never does. Not `CollectionPage` (a list page
of the menu with queues and filters). Props `tab` (a `SetupTab`), `bare?` (inside `DeclaredPanel`: the sections alone,
no header). For each list the person may read, a section (`kit/settings/SetupSection.vue`): an `h2` with the label, the
one-line description, the one «New …» (the collection's `create`, with its capability; also in ⌘K while the tab is
open), then a `DataTable` from the collection's columns (hidden ones left out), leading, title, acts, `lockedReason` and
`canChange`. Rows are read at once (up to 500, set-up lists are short) and paged by 25 in memory; kinds come from the
DocType (`api.listing.get_list_page`). A list's `scope` (a part of its DocType) holds here too: only its rows are read, «New
…» starts from its values (decision 0089 §3). A row opens `open(row)` — the record page — or nothing (units). Acts run as in
every table (its `DataTable`, the kit's runner `useActs`): `to`, `confirm`, `patch` (Frappe's `set_value`, one step of
the page's undo with «Undo»), `delete` with Undo (`recordDeleteDoor`), `run`; the section reads its rows again after. After
«Create» it opens the new record's page; «Create and add another» reloads and toasts «“…” created · Open». **States:**
the table's loading, error with Retry, empty with the collection's first-use words (`whoCreates` for who cannot create);
no list readable: «Nothing here for you». **Phone:** `/settings/<value>` as a page, each table in cards. Live: Settings ›
Sales, Settings › Training.

## Export and import

Decision 0051: a list declares `export` and `import` in its `defineList` and the common list adds the menu entries; the
functions below are what those entries call, so a page declares the keys and never calls them for a list. **Must:** no
CSV built in a page, no page reading a file into records.

Also, in short:

- `exportList({ doctype, title, fields, filters, orFilters, orderBy, names?, format: 'xlsx' | 'csv' }) → Promise<boolean>`: the server checks `<resource>.export`, reads with the person's permissions; the ID column comes first; up to 2,000 rows downloads at once, more in the background (decision 0049). Excel keeps real numbers and dates, CSV the site's formats. False when refused (said in a toast).
- `importRoute(doctype, { back? })`: the `/import/<DocType>` route. Guard `transfer-route.spec.ts`.
- `ImportWizard`: By path `@/kit/transfer/ImportWizard.vue`, mounted only by `pages/transfer/ImportPage.vue`: a CSV or Excel file into one kind of record, in a `FormWizard` — the file, the columns (create / update by a key / both, matched by their words), the check (first 20 rows tried and taken back) — then a background task and its report. «Only try» keeps nothing. Prop `doctype`; events `ready(title)`, `done()`.

## Internal parts (not for pages)

Exported for the kit and tests only: `declaredForm.ts` (`resolveField`, `resolveSections`, `checkValues`, `startValues`…),
the rest of `uploads.ts`, `signature.ts` and `transfer/transfer.ts` (only their pieces with a section above are for use, as those sections say),
`PeriodGrid.vue`, `calendarDates.ts`, `pickerWords.ts` (frappe-ui's date pickers in the app's language), `treeSelect.ts`,
`fields.css`, `settings/door.ts`, `settings/words.ts`.

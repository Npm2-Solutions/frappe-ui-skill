# Windows — which one, and how (decision 0096)

**Contents**
- [Window or not](#window-or-not)
- [Three kinds, one frame](#three-kinds-one-frame)
- [Every use, its kind and its size](#every-use-its-kind-and-its-size)
- [Making something new: six shapes](#making-something-new-six-shapes)
- [Steps in a window](#steps-in-a-window)
- [The four sizes](#the-four-sizes)
- [One anatomy](#one-anatomy)
- [On a phone](#on-a-phone)
- [The words](#the-words)
- [Closing with something written: the one question](#closing-with-something-written-the-one-question)
- [Never](#never)

Every window over an NPM2 page, chosen and built one way. The rule is
[decision 0096](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0096-le-finestre.md), accepted by NPM2 on 18 Dec 2026 after seeing the
examples; every case opens for real at `/boilerplate/kit/windows` (`pages/kit/WindowsDemo.vue`,
`pages/kit/windows/CreateExamples.vue`). Underneath it is always frappe-ui: its `Dialog` on a computer, its
`BottomSheet` on a phone. A page never opens those itself, nor calls `dialog.*`: it picks one of the kit's three
entries, and the kit adds the rules frappe-ui leaves to its user (overlays.md has frappe-ui's own traps).

## Window or not

**Must the person answer now, before going back exactly where they were?**

| If | Then | Example |
|---|---|---|
| they say yes to an act, choose between two answers, or give a reason | a **question** (`ask`) | «Delete 3 notes?», «Reject Rev. B» |
| they write or choose a few values saved together | a **form** (`FormDialog`) | «New customer», «Issue Rev. B», «Move 3 documents» |
| they read something short to decide here without losing their place | a **window to read** (`WindowFrame` without `act`) | «Who changes this setting» |
| it is a long work: more than six fields, the object's rows, more than three steps | **a page** (`RecordEditPage`, `FormWizard`; decisions 0022, 0095) | a quote, a work order, the welcome |
| it is a one-sentence explanation | a **popover** (the «?» beside the field) | «What Rev. means» |
| it is a file, a photo, a scan | the **`Lightbox`**, full screen | an attachment's preview |
| it is an act's choices, or the ⋯ on a phone | an **`ActionSheet`** (a menu) | «Print · Duplicate · Delete» |
| it is a list with its own acts (profiles, a module's texts, a queue) | **not a window**: a page, or a section of the page | — |

**Nothing at the side.** No side panel for windows: what is read is a window to read, small and passive, or sits in the
page. At the side only what stays open while working: the chat, the mail, the guides (decision 0095).

## Three kinds, one frame

| Kind | For | The piece | The foot |
|---|---|---|---|
| **Question** | yes to an act, two answers, a reason (at most two fields) | `ask.confirm`, `ask.danger`, `ask.prompt` ([kit-display.md › `ask`](kit-display.md#ask)); or `WindowFrame` `size="sm"` when it needs a real field with an error and the leave question | the answer; at most a second answer with its own name |
| **Form** | fields saved together: a new record, a section, an act with its fields, a name, a choice among many, rows | `FormDialog` with a `useDraft` ([kit-forms.md › `FormDialog`](kit-forms.md#formdialog)); a list's «New …» is its `create: { form }` | the act; at most a second outcome («Create and add another»); «Back» only in a detour |
| **To read** | something short to read to decide here | `WindowFrame` without `act` ([kit-forms.md › `WindowFrame`](kit-forms.md#windowframe)) | none: the ×; at most one act that does not close («Copy», «Download») |

A **few steps** (at most three) are `WindowFrame` with `steps` (below). **The page picks only the kind**; buttons,
phone, keys, the guard and errors are the frame's.

```vue
<WindowFrame v-model:open="open" :title="__('Rename the folder')" size="sm" :act="__('Rename')" :busy @act="rename">
  <FormControl v-model="name" :label="__('Name')" :size="size" />
</WindowFrame>
<WindowFrame v-model:open="open" :title="__('Who changes this setting')"><dl>…</dl></WindowFrame>
```

## Every use, its kind and its size

| Use | Kind | Size | The button |
|---|---|---|---|
| Confirm an act with a consequence | question | `sm` | «Send» |
| An act that destroys or cannot be undone | red question | `sm` | «Delete» (red) |
| Two different answers | question | `sm` | «Move them too» · «Only this one» |
| A reason for an act; a day or a number for an act | question with one or two fields | `sm` | «Reject», «Change from that day» |
| Give a name | form | `sm` | «Rename», «Create» |
| A new record | form | `md` | «Create customer» · «Create and add another» |
| Create from the field that looks for it | detour in the same form | the form's | «Create» · «Back» |
| A record's section; an act with its fields | form | `md` | «Save the contacts», «Sign» |
| An act with many short fields | form on two columns | `2xl` | «Issue» |
| Choose among many, with a search | form with the list (`TreeView`, `DataTable` bare) | `2xl` | «Move here» |
| A few steps (at most three) | `WindowFrame` with `steps` | `md` | «Next» · the real verb last · «Back» |
| Rows that belong to an act | form with the rows | `4xl` | «Add 12 rows» |
| A copy of one that exists | form | `md` | «Create the copy» |
| Who does what, a small table, a read-only row | to read | `md` / `2xl` | (the ×) |
| A text to copy | to read with one act | `md` | «Copy» (does not close) |
| The keys | frappe-ui's `KeyboardShortcutsDialog` | its own | (the ×) |

A use not in this table is added to decision 0096 §2 before it is written.

## Making something new: six shapes

The same act has six shapes; **how much there is to write** decides, never how important the thing is.

| The situation | The shape | The piece | Live |
|---|---|---|---|
| The name is enough | **no window**: «Create “Rossi Srl”» in the field that looks for it, then a toast with Undo | the kind's `create` in the registry (decision 0093; [kit-record.md › `LinkField`](kit-record.md#linkfield)) | `/boilerplate/kit/pickers` |
| A few fields (up to six) | a form `md`; «Create and add another» to make several in a row | `FormDialog` with `another` and `keep`, or the list's `create: { form }` | «New customer» |
| It needs another record that is not there yet | a form `2xl` on two columns; in the field, «Create the customer “…”» opens the new record **in the same window**, with «Back»; saved, the field takes it | `FormDialog` with `:detour`, `#detour`, `@detour-saved`, `@back`; `LinkField` with `create` | «New job» |
| The first choice changes what follows | at most three steps in the same window, the stepper on top; the last step a summary with the real verb | `WindowFrame` with `steps`; the first choice `ChoiceCards` | «New document» (Kind · Details · Check) |
| From one that exists | a form with the name to change and what it brings along (check boxes) | `FormDialog` | «Duplicate quote Q-0118» |
| It is a long work: more than six fields, rows, more than three steps | **no window**: a page of its own (`/…/new`), or a full-page wizard | `RecordEditPage` + `EditBar`, `FormWizard` | `/boilerplate/examples/work-orders/new` |

After creating, the window closes, a toast says what was made («JOB-0217 created»), the list shows it or its page opens
(the list's `then`). A record born as a draft says so in the summary («It goes to Documents as a draft: you issue it
when it is ready»).

```vue
<!-- it needs a customer that is not there yet: the detour (CreateExamples.vue) -->
<FormDialog v-model:open="open" :draft="job" :title="__('New job')" :submit-label="__('Create job')" size="2xl"
            :detour="adding ? { draft: customer, title: __('New customer'), submitLabel: __('Create customer') } : null"
            @detour-saved="({ name }) => { job.draft.customer = name; adding = false }" @back="adding = false">
  <div class="grid gap-4 sm:grid-cols-2">
    <LinkField v-model="job.draft.customer" v-bind="job.bind('customer')" :label="__('Customer')" required
               :options="customers" :create="(text) => { customer.reset(); customer.draft.customer_name = text; adding = true }"
               :words="{ create: (text) => __('Create the customer “{0}”', [text]) }" />
    …
  </div>
  <template #detour>…the new customer's fields…</template>
</FormDialog>
```

## Steps in a window

- **At most three**, in the same window and the same size. More than three, or steps with rows, are a page
  (`FormWizard`, [kit-forms.md › `FormWizard`](kit-forms.md#formwizard)).
- **Only when the first answers change what follows** (the kind of document changes the fields). Fields that are simply
  many go on two columns (`2xl`), not in steps.
- `WindowFrame` draws them: `:steps="[__('Kind'), __('Details'), __('Check')]"`, `:step` from 1. The `Stepper` sits under
  the title (on a phone «Step 2 of 3» and the step's name); «Back» on the left from the second step, by itself.
- The act is «Next» (`__('Next', null, 'Step')`, Italian «Avanti») until the last step, which has the real verb («Create
  document», «Adopt»). The page checks a step on `act` and moves `step` only when it is done; the error goes under its
  field, or as the `ChoiceCards`' `error`.
- The last step is a **summary** (`<dl>`), with one line on what happens after.
- `dirty` and `what`: closing asks the one question; «Save» is offered only on the last step, where the act saves.

```vue
<WindowFrame v-model:open="open" :title="__('New document')" :steps :step
             :act="step < 3 ? __('Next', null, 'Step') : __('Create document')"
             :busy :dirty="!!doc.kind" :what="__('the new document')" @act="next" @back="step--">
  <ChoiceCards v-if="step === 1" v-model="doc.kind" :label="__('What kind of document?')" :options="KINDS"
               :columns="2" :error required />
  <template v-else-if="step === 2">…fields that depend on the kind…</template>
  <dl v-else>…the summary…</dl>
</WindowFrame>
```

## The four sizes

| Size | Width | What goes in |
|---|---|---|
| `sm` | 384 px | a question; a name; a reason |
| **`md`** (default) | 448 px | a form on one column, up to six fields; something short to read; a few steps |
| `2xl` | 672 px | a form on two columns (up to twelve short fields); a choice among many with a search; a small table to read |
| `4xl` | 896 px | rows that belong to an act; a file seen beside its facts (a document's quick look) |

By what is inside: «Delete the customer» is `sm` like «Delete the note». No `lg`, `xl`, `3xl` (`lg` → `md`; `xl`,
`3xl` → `2xl`); wider than `4xl` is a page. The height follows the content up to the screen; head and foot stay, the
body scrolls. **On a phone there are no sizes.**

## One anatomy

- **Title**: the act and the thing («Issue Rev. B», «Move 3 documents»); a question is a question («Delete 3 notes?»).
  Never only «Confirm» or «Warning».
- **One line under it** (`note`), only when not obvious: what happens after («It goes back to Chiara with what to
  review; the signatures already given lapse»). `WindowFrame` makes it what a screen reader says when the window
  opens: write there what the window is for, not a second title.
- **Body**: at most six fields (twelve on two columns); errors under their field, the summary from two; the server's
  refusal in words above the buttons (`error`). **Never a toast while the window is open**: the toast says the fact
  after, once it is closed.
- **Foot: only outcomes**, at most two: the main act solid, bottom right, with the act's verb (red if it destroys); a
  second outcome that does something else to its left; on the far left the state («2 changes», «Copied»).
- **No «Cancel», «Back», «Close», «Done», «Keep it»**: the × closes (Escape, a click outside; on a phone the sheet
  dragged down). «Back» only in a detour or between steps.
- **Keys**: Enter submits from a one-line field; Ctrl/⌘+Enter and Ctrl/⌘+S from anywhere; Escape closes.
- **After**: the window closes, the focus goes back to what opened it, a toast says the fact, with Undo where it can be
  undone (founding rule 13).
- **Never a window over a window**: creating from a field is a detour in the same window; the leave question is the
  only thing drawn over one.

## On a phone

Every window rises from the bottom: the question, the form, the window to read. As wide as the screen, the × top right,
the foot pinned above the safe area with the main act full width under the thumb, the second above it; dragging it down
closes (asking first when something is written). The keyboard covers neither the field nor the act. One column always.
`FormDialog`, `WindowFrame` and `ask` (whose questions `WindowFrame` draws) do it themselves.

## The words

- **The button is the act's verb**, the same across the product: «Create», «Save», «Delete», «Issue», «Sign», «Reject»,
  «Move here», «Rename», «Send». The thing only when two acts would be confused («Create customer» beside «Create
  contact», «Create and add another»).
- **The title names the thing**; the button does not repeat it whole.
- **The same act, the same window**, with the same words, wherever it opens.
- Every string through `__()` with its Italian in `it.po` (founding rule 5); words anyone understands (rule 33).

## Closing with something written: the one question

Whoever closes with something written (the ×, Escape, a click outside, a link, Back) gets **one question**, the same
everywhere, from `leaveQuestion` (`kit/forms/useUnsavedChanges.ts`), asked by `askToLeave`, `useUnsavedChanges`,
`useDraft`'s guard, `FormDialog` and `WindowFrame`. Its buttons are only outcomes: **staying is the ×**, never a button.

| Can it be saved from here? | Title | Buttons |
|---|---|---|
| yes (`save` given: a form, a page with Save, a window's last step) | «Save the new customer before leaving?» | «Don’t save» (red, subtle) · **«Save»** (solid, focused: Enter keeps the work) |
| no (a row saved with its quote, a step before the last, uploads running) | «Leave the line without saving?» | **«Leave without saving»** (red), or the case's words via `discardLabel` («Stop them and leave») |

The message counts what waits («2 changes are not saved yet»). It used to be «Discard · Stay · Save»: «Stay» did what
the × does and three buttons were not understood (NPM2, 18 Dec 2026). A page never writes its own leave question.

```ts
const answer = await askToLeave({ what: __('the new customer'), count: 2, save: () => saveDraft() })
// 'save' | 'discard' | 'stay' (the ×, Escape, a click outside)
```

## Never

- `Dialog`, `BottomSheet` or `dialog.*` from frappe-ui opened by a page (exceptions: the `Lightbox`, the Settings window,
  the command palette, the keys window).
- A «Cancel», «Close», «Back», «Keep it» or «Stay» button; a `cancelLabel` that is one of them.
- A size outside `sm`, `md`, `2xl`, `4xl`; sizes on a phone.
- A side panel for something to read; a window for a list with its own acts.
- More than three steps, or rows, in a window.
- A window over a window (use the detour); a toast while the window is open.
- A leave question written by hand.

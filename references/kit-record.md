# Single things and editing in NPM2's boilerplate: `@/kit/record`, `@/kit/edit`

What one record looks like and how its values change. The rules this file serves are in
[SKILL.md](../SKILL.md): «Single things» (decision 0021), «Editing» (0022), «How fields look» (0023),
and founding rules 1, 8–14, 16–19 and 31. Every piece by purpose, across the whole kit:
[kit-map.md](kit-map.md). The projects are docs/RECORD.md and docs/MODIFICA.md (Italian). Where this
file and the docs disagree, the code was read and this file follows it.

Live (base `/boilerplate`): `/kit/record` (every state of a record page, with a switcher),
`/kit/doc/<DocType>/<name>` (any DocType through `'auto'`), `/kit/editing` (at once; `?how=save` on
Save), `/kit/states` (every state frozen side by side), `/kit/look` (the grounds). Source files are
under `frontend/src/`.

Imports: the pieces named in `@/kit`'s barrel come from `@/kit`; the rest from their module
(`@/kit/record`, `@/kit/record/<File>.vue`, `@/kit/edit/<module>`). `@/kit/edit`'s own index holds
only the pure core (state, values, conflict, draft…), not the composables or components.

## Index

| The person is… | Pieces |
|---|---|
| (you) declaring a kind of record | [`defineRecord`](#definerecord), [`skeletonOf`](#skeletonof), [`wordsOf`](#wordsof), [`autoDecl`](#autodecl), [`loadMeta`](#loadmeta), [`registerWorkflowThemes`](#registerworkflowthemes) |
| (you) naming what a link to a DocType shows | [`registerRecord`](#registerrecord), [`recordFor`](#recordfor), [`unregisterRecord`](#unregisterrecord), [`registeredDoctypes`](#registereddoctypes), [`cardFieldsOf`](#cardfieldsof) |
| opening one record's page | [`RecordPage`](#recordpage), [`useRecord`](#userecord), [`RecordStates`](#recordstates), [`RecordPageSkeleton`](#recordpageskeleton), [`RecordPaneSkeleton`](#recordpaneskeleton) |
| reading the page's parts | [`RecordPanel`](#recordpanel), [`RecordPart`](#recordpart), [`RecordBanner`](#recordbanner), [`bannerOf`](#bannerof), [`RecordPath`](#recordpath), [`pathOf`](#pathof), [`RecordCounters`](#recordcounters), [`countersOf`](#countersof), [`RecordLayout`](#recordlayout), [`RecordSection`](#recordsection) |
| acting on the record | [`useRecordActs`](#userecordacts), [`documentActs`](#documentacts), [`useDocumentActs`](#usedocumentacts), [`changeWithUndo`](#changewithundo) |
| seeing the others, moving to the next one | [`useRecordLive`](#userecordlive), [`RecordViewers`](#recordviewers), [`useListContext`](#uselistcontext), [`useRecordPager`](#userecordpager), [`RecordPager`](#recordpager) |
| looking at it beside a list, or in passing | [`RecordPane`](#recordpane), [`usePeek`](#usepeek), [`injectPeek`](#injectpeek), [`RecordHoverCard`](#recordhovercard), [`readCard`](#readcard), [`forgetCards`](#forgetcards) |
| changing a field at once | [`useRecordEdit`](#userecordedit), [`recordDoor`](#recorddoor), [`memoryDoor`](#memorydoor), [`useEditKeys`](#useeditkeys), [`EditField`](#editfield), [`EditFieldText`](#editfieldtext), [`ChoiceSheet`](#choicesheet), [`SaveIndicator`](#saveindicator), [`FieldConflict`](#fieldconflict) |
| picking a linked record | [`LinkField`](#linkfield), [`linkSearch`](#linksearch), [`linkOptions`](#linkoptions), [`SoftLinkField`](#softlinkfield), [`softMode`](#softmode), [`softParts`](#softparts), [`factsLine`](#factsline) |
| reading a field's history, putting a value back | [`FieldHistory`](#fieldhistory), [`FieldHistoryList`](#fieldhistorylist), [`FieldHistorySheet`](#fieldhistorysheet), [`fieldHistory`](#fieldhistory-1), [`historySentence`](#historysentence), [`canPutBack`](#canputback) |
| changing rows inside a record, each at once | [`rowsDoor`](#rowsdoor), [`rowKey`](#rowkey), [`splitRowKey`](#splitrowkey), [`useRowMarks`](#userowmarks), [`rowMarkOf`](#rowmarkof), [`ROW_SAVED_MS`](#row_saved_ms) |
| writing a new record or several fields, saved together | [`useDraft`](#usedraft), [`serverDoor`](#serverdoor), [`frappeDoor`](#frappedoor), [`refusalOf`](#refusalof), [`LONG_SAVE_MS`](#long_save_ms), [`FormDialog`](kit-forms.md#formdialog), [`RecordEditPage`](#recordeditpage), [`EditBar`](#editbar), [`FieldErrorText`](#fielderrortext), [`DraftCopy`](#draftcopy), [`DraftConflicts`](#draftconflicts), [`BulkEditDialog`](#bulkeditdialog) |
| duplicating a record | [`copyValues`](#copyvalues), [`copyNote`](#copynote), [`noCopyFields`](#nocopyfields), [`NEVER_COPIED`](#never_copied) |
| undoing, deleting | [`usePageUndo`](#usepageundo), [`deleteWithUndo`](#deletewithundo), [`recordDeleteDoor`](#recorddeletedoor), [`askDelete`](#askdelete), [`deleteQuestion`](#deletequestion), [`CONFIRM_OVER`](#confirm_over) |
| (you) drawing a control of your own | [`pickerFormat`](#pickerformat), [`formatValue`](#formatvalue), [`parseValue`](#parsevalue), [`showValue`](#showvalue), [`readOnlyText`](#readonlytext), [`sameValue`](#samevalue), [`saveLabel`](#savelabel), [`initialSave`](#initialsave), [`refuseOffline`](#refuseoffline), [`zoneHint`](#zonehint), [the rest of the pure core](#the-rest-of-the-pure-core) |
| reading the body | [The body's parts: which piece](#the-bodys-parts-which-piece) |
| — | [Not built yet](#not-built-yet) |

---

## Declaring a kind of record

### `defineRecord`

**For:** saying once what a kind of record is — where it comes from, its title, status, facts,
path, counters, panel, body, acts — so every place that shows one (the page, the pane, the hover
card, a board's card) draws it the same way. **Not for:** a list (`defineCollection`), a form's
fields (`defineForm`, decision 0051), a table inside a page (`defineTable`).

`defineRecord<R>(decl: RecordDecl<R>): RecordDecl<R>` only checks types. Write it in a **function**
(strings are translated when a page asks), in one file per kind beside its `defineCollection`
(`pages/<resource>/record.ts`).

```ts
import { defineRecord } from '@/kit'

export const notesRecord = () => defineRecord({
  source: { doctype: 'Boilerplate Note' },
  route: (name) => ({ name: 'NoteDetail', params: { name } }),
  list: { label: __('Notes'), route: { name: 'Notes' } },
})   // facts, panel and body read from the DocType ('auto')
```

```ts
export const customersRecord = () => defineRecord<CustomerRow>({
  source: { doctype: 'Customer' },
  route: (name) => ({ name: 'Customer', params: { name } }),
  list: { label: __('Customers'), route: { name: 'Customers' } },
  words: {
    notFound: __('This customer does not exist'),
    noPermission: __('You cannot see this customer'),
    whoCan: __('Customers are seen by the people who manage them: ask an administrator.'),
    back: __('Back to customers'),
  },
  titleOf: (c) => c.customer_name,
  subtitleOf: (c) => `${c.name} · ${c.city}`,
  leading: { kind: 'avatar', field: 'customer_name' },
  status: { field: 'status' },
  facts: [{ field: 'revenue' }, { field: 'plan' }, { field: 'account' }],
  path: { field: 'status', steps: ['Lead', 'Active', 'On Hold', 'Inactive'], off: ['Lost'], pick: true,
          needs: (step, c) => (step === 'Active' && !c.plan ? __('To make it active, choose a contract.') : null) },
  counters: [{ key: 'invoices', one: __('{0} invoice'), other: __('{0} invoices'), none: __('No invoices'),
               source: { count: { doctype: 'Sales Invoice', link: 'customer', filters: ['docstatus:is:1'] } },
               to: (c) => ({ name: 'Invoices', query: { customer: c.name } }), icon: 'lucide-receipt' }],
  panel: [{ label: __('Details'), fields: [{ field: 'status', pinned: true }, { field: 'account', pinned: true }] }],
  body: [{ key: 'notes', label: __('Notes'), show: 'text', field: 'notes' }],
  acts: [{ key: 'visit', label: __('Plan a visit'), primary: 'record', on: 'record', run }],
  standard: { duplicate: (c) => router.push({ name: 'CustomerNew', query: { copy: c.name } }),
              print: true, archive: { field: 'disabled', archived: 1 }, delete: true },
  lockedReason: (c) => (c.invoiced ? __('Invoiced: the values are those on the invoice.') : null),
  canChange: 'customers.write',
  canDelete: 'customers.delete',
})
```

**Every key of `RecordDecl`** (`kit/record/types.ts`):

| Key | Type | Default | Effect |
|---|---|---|---|
| `source` | `{ doctype }` or `{ local(name) → Row \| null \| Promise, change?(name, patch), fields?: Map<string, FieldInfo>, permissions?(name), life?(name) → DocLife \| null, act?(name, DocAct) → Promise<string \| void>, counts?(name) }` | required | A DocType is read with `frappe.desk.form.load.getdoc` (works for members without the Desk); memory through `local`. `change` writes a page gesture in memory; `fields` gives labels and types in memory; `life`/`act`/`counts` are a document's life, its acts and the counters in memory. |
| `route` | `(name) → RouteLocationRaw` | required | The record's page: crumbs, pane «Open the page», hover-card title, a list's row. |
| `list` | `{ label, route }` | required | The first crumb, the page title «title · label», where Delete goes back. |
| `words` | `{ notFound?, noPermission?, whoCan?, whoChanges?, back?, newTitle? }` | `wordsOf` defaults | Whole translated sentences (genders differ). `newTitle`: `RecordEditPage`'s `h1` for a new one. |
| `titleOf` | `(doc) → string` | `titleField`, then `name` | The `h1`. |
| `titleField` | `string` | DocType's `title_field` | The field the title is; with an edit door the title is changed in place and left out of the panel. |
| `subtitleOf` | `(doc) → string \| null` | none | Under the title (code · context). |
| `leading` | `{ kind: 'avatar' \| 'image' \| 'icon', field?, icons?, iconField?, image?, shape?: 'circle' \| 'square' }` | none (auto: the DocType's `image_field`) | The mark before the title. `icons` is a value→icon map written out, `iconField` the field it reads; `shape` default `square`. |
| `status` | `Column \| false` | `workflow_state`, `status`, then docstatus | The one coloured badge; `false`: none. Colours come from `registerStatusThemes`, never a page map. |
| `facts` | `Column[]` | auto: In Preview fields (≤ 4) | 2–4 label/value pairs under the title (0020 columns). Never the status. |
| `evidence` | `EvidenceDecl \| 'auto' \| false` | `'auto'` when `facts` is left out too | The part in evidence the kit draws between the header and the body when the page gives no `#hero` (`RecordEvidence`, decision 0060): `{ amount?: Column, until?: Column }` — an amount in large type, a day that runs out with the cells' `due` words and a tile tinted by where it stands (late red, today/soon amber, later green, far gray). `'auto'` reads it from the DocType (`evidenceOf`); a declaration that writes its `facts` has designed its header and gets none unless it says `'auto'`; `false`: none. An empty value is left out. |
| `path` | `PathDecl` | none | See [`RecordPath`](#recordpath). |
| `counters` | `CounterDecl[]` | none | See [`RecordCounters`](#recordcounters). |
| `panel` | `PanelGroup[] \| 'auto'` | `'auto'` for a DocType | The side panel; see [`RecordPanel`](#recordpanel). |
| `body` | `BodyPart[] \| 'auto'` | `'auto'` for a DocType | The page's own body; see [`RecordPart`](#recordpart). |
| `tabs` | `boolean` | auto: the DocType has a Tab Break | Asks for tabs; granted by `tabsAllowed` (below) from two tabs, the activity counted; at most 7. |
| `activity` | `boolean \| { comments?, changes? }` | on for a DocType | The activity part, last: comments and changes. |
| `acts` | `RecordAct[]` | `[]` | The record's own acts (see below). |
| `standard` | `StandardActs` | see below | The kit's acts in the ⋯. |
| `lockedReason` | `(doc) → string \| null` | none | Locked: the banner says why, the writing acts go, fields are text. |
| `notice` | `(doc) → RecordNotice \| null` | none | The record's own condition as the one banner (overdue, a rejection's reason). |
| `submitWords` | `SubmitWords` | «Submit» | How a document's Submit is named and asked. |
| `canChange`, `canDelete` | `CapabilityCheck` (a capability name or a check) | Frappe's permissions | `mayChange` / `mayDelete`. |
| `submittable` | `boolean` | the DocType's `is_submittable`, or the server's life | Draft / Submitted / Cancelled from `docstatus`. |

Sub-types:

- `RecordAct` = the collection `Act` fields: `key`, `label`, `icon`, `theme: 'gray' | 'red'`,
  `on: 'row' | 'selection' | 'both' | 'record'`, `primary: boolean | 'record'` (the page's solid
  button; `'record'` only on the page), `can`, `visible(row)`, `confirm(rows)`, `patch` (object or
  `(row) → object`), `delete`, `run(names)`, `to(row)`.
- `PathDecl` = `{ field, steps: string[], off?: string[], pick?: boolean, needs?(step, doc) → string | null }`.
- `CounterDecl` = `{ key, one, other, none, source: { count: {...} } (CELLE.md §5), to(doc) → route, icon?, can? }`.
- `PanelGroup` = `{ label?, fields: PanelField[] }`; `PanelField` = `Column & { pinned?: boolean }`.
- `BodyPart` = `{ key, label, can?, count?(doc) → number, guide? }` plus one `show`:
  `'text'` `{ field }` · `'fields'` `{ fields, columns?: 1 | 2 }` · `'lines'` `{ field, columns, fields? }` (`fields`: the child DocType's, so its cells read their kinds) ·
  `'related'` `{ doctype, link, columns, filters?, limit? }` (**not drawn by the kit**: DEV warns; write
  it in `#part-<key>`) · `'files'` `{ view?: 'list' | 'grid', accept?, door?, doctype?, quiet? }` (`quiet`: none yet is one line) (`doctype`: a record in memory, whose source names none — a dispatch job drawn from the board's rows; the page's DocType wins) · `'signatures'`
  `{ doctype?, subject?(doc) }` · `'custom'` `{ component? }` (or the page's `#part-<key>`).
- `StandardActs`: `duplicate: boolean | (doc) → unknown` (only a function shows Duplicate) ·
  `print: boolean | string | (doc) → unknown` (`true`: NPM2's PDF through `openPrint`, a new tab; a
  string: that Frappe print format's PDF; a function: the page's own; in memory only a function) ·
  `check: boolean | (doc) → unknown` («Open the public check», decision 0036) · `copyLink` (default
  `true`) · `archive: { field, archived? = 1 } | false` · `delete: boolean | (doc) → unknown` (a
  function deletes in memory, with its own Undo).
- `RecordNotice` = `{ tone: 'gray' | 'amber' | 'red', title, description?, icon?, act?: { label, run } }`.
- `SubmitWords` = `{ label, icon?, question?(title, doc), consequence?(doc) }` («Send to customer»).
- `DocLife` (server's or `source.life`): `docstatus`, `submittable`, `can { submit, cancel, amend }`,
  `submitted` / `cancelled { by, at, reason }`, `amended_from`, `amended_from_label`, `amended_by`,
  `on_submit` (what still changes), `workflow` (`{ field, state, states[{ state, style, doc_status }],
  transitions[{ action, next_state, reason }], waiting, editable, edit_role, waiting_for }`),
  `cancel_confirm { type, consequence }` (Cancel asks the name typed too).
- `DocAct` = `{ kind: 'submit' } | { kind: 'cancel', reason } | { kind: 'amend' } | { kind: 'transition', action, reason? }`.

**`'auto'`** (`kit/record/auto.ts`, used when a key is left out for a DocType): title from
`title_field`; leading image from `image_field`; **evidence** (decision 0060: what a page writes no
`#hero` for still has a part in evidence) = the amount — a Currency field in bold, else In Preview, else
named as a total (`grand_total`, `rounded_total`, `total`, `total_amount`, `outstanding_amount`,
`balance`, `amount`, `net_total`, in that order), else the only Currency field, else the first required one — and a day that runs out — a Date or Datetime named
as a validity, an expiry, a due date, a deadline or an end (`valid_until`, `valid_to`, `expiry_date`,
`due_date`, `deadline`, `end_date`, `ends_on`…); facts = In Preview fields (≤ 4, not the title, image,
`status`, `workflow_state`, nor what is in evidence), and with no In Preview field the required short
ones; panel = short fieldtypes, required ones pinned — on the automatic page (facts left to the DocType too)
the fields its facts and evidence already show are marked `above` (`PanelField.above`): `RecordPage` leaves them out
(`panelFor`) unless the page has an edit door (`edit` or `editable`), where the panel is the one place they change; body = long texts by section, **each child table
as a `lines` part: the row's number («#»), then the child's In List View columns** (else its first short ones, ≤ 6, each wide enough for its header; the child's
meta comes with the parent's, `loadMeta` keeps it in `children`), **plus a files part «Documents»
always** (`quiet`: none yet is one line, not the large empty table); tabs when there is a Tab Break **or two parts of its own or more** (sections, tables) beside
the documents — a body a declaration writes keeps the Tab Breaks' rule; `submittable` from
`is_submittable`.

**The anatomy's limits and the one-way guard** (`kit/record/anatomy.ts`): `LIMITS` facts 4, counters 4,
tabs 7 (activity counts; decision 0060), own acts in the ⋯ 4. `recordNoise(decl, activity)` warns (DEV console,
from `RecordPage`) on: > 4 facts, > 1 primary, > 4 counters, > 4 own acts, > 7 tabs, tabs without their rule, the
status also a fact, a counter that is also a related part. `tabsAllowed(decl, activity)`: `tabs: true` **and** two
or more tabs — the body's parts plus the activity when it is on (decision 0060: tabs where a record has distinct
areas of work, as Frappe CRM's deal; a record of one part and no activity stays sections). `skeletonOf` draws at
most 7 tabs. **Known behaviour** (decision 0060): with tabs from two, a DocType with a Tab Break and no body of its
own (`body: 'auto'`, one «Documents» part, the activity on) gets two tabs, «Documents · Activity»; that is meant —
declare the body, or `tabs: false`, when sections read better. An automatic body with two sections or tables
of its own is tabs too («Items · Notes · Documents · Activity»); in tabs the activity has no composer. `oneWay(decl)` flags: an act refused by `refusedAct` (its `patch` writes only
the pickable path's field, or only panel fields — such an act is dropped from both ⋯ and solid; acts with
`run`/`to` stay); two acts with the same label; a counter leading to the page itself.
`tests/unit/one-way.spec.ts` calls every `*Record()` with it.

**Gotchas:** a `related` part draws nothing by itself. `standard.duplicate: true` shows nothing.
`print: true` in memory shows nothing. A `patch` act on a field the panel or path already changes
vanishes silently in production (only DEV warns). Keys read as written: a typo in a key is ignored.

**Live:** `/kit/record`; `pages/notes/record.ts`, `pages/examples/customers.ts`, `quotes.ts`,
`invoices.ts`, `contracts.ts`, `technicians.ts`, `workOrders.ts`, `requests.ts`.
**Guards:** `record-decl.spec.ts`, `record-anatomy.spec.ts`, `one-way.spec.ts`.

### `skeletonOf`

`skeletonOf(decl) → SkeletonShape` (`{ leading, status, subtitle, facts, counters, tabs,
sections, fields, path }`): the loading skeleton's shape from the declaration, so loading looks like
the page. `RecordPage`/`RecordPane` use it; call it only when you draw `RecordStates` yourself.

### `wordsOf`

`wordsOf(decl) → { notFound, notFoundWhy, noPermission, whoCan, whoChanges, back }`: the declaration's
`words` filled with the defaults — «This record does not exist», «It may have been deleted, or the link
has a typo.», «You cannot see this record», «Ask an administrator if you need it.», «Ask an
administrator if you need to change it.», «Back to {list label}». For `RecordStates` drawn by hand.

### `autoDecl`

`autoDecl(doctype) → RecordDecl` (`@/kit/record`): a declaration for any DocType as it is (every key
`'auto'`). Used by `RecordHoverCard` (`record="auto"`) and the `/kit/doc/:doctype/:name` page. Not for a
product page: declare the record.

### `loadMeta`

`loadMeta(doctype) → Promise<meta>` (`@/kit/record`): the DocType's meta, read once and cached. Used by
`useRecord` and `'auto'`; a page rarely needs it.

### `registerWorkflowThemes`

`registerWorkflowThemes(states)` (`@/kit/record`): registers a workflow's state colours from their
styles (`WORKFLOW_STYLE_THEME`: Success green, Warning amber, Danger red, Primary/Info blue, Inverse
gray). `useRecord` calls it when a life brings a workflow; never write a workflow's colours in a page.

### `registerRecord`

**For:** saying once, at start, which declaration a link to a DocType shows, so a `link` cell anywhere
becomes a link to the record's page with its hover card. `registerRecord(doctype, () => decl)`, in
`src/records.ts` (imported by `main.ts`):

```ts
import { registerRecord } from '@/kit'
registerRecord('Boilerplate Note', notesRecord)
```

The function is called once, when first needed. **Not for:** a link in memory (pass
`options.card` on the cell: `card: customersRecord() | 'auto' | false`).

### `recordFor`

`recordFor(doctype) → RecordDecl | null`: the registered declaration (made once). The cells and the
hover card use it.

### `unregisterRecord`

`unregisterRecord(doctype)` (`@/kit/record/registry`): removes a registration. For tests and demos.

### `registeredDoctypes`

`registeredDoctypes() → string[]` (`@/kit/record/registry`): the DocTypes with a declaration (the agent's
context and tests use it).

### `cardFieldsOf`

`cardFieldsOf(given, decl) → string[] | undefined`: the mode's `cardFields` when given, else the first
three `facts` — what a board's or a grid's card shows with `defineCollection({ record })`. Drawn as the
facts declare them.

---

## Opening one record

### `RecordPage`

**For:** a person opening one record to read it whole and act on it — header, banner, body, panel,
activity, every state — from its declaration (founding rule 16). **Not for:** a look without leaving a
list (`RecordPane`, the row popup of decision 0047), a new record or a document written on Save
(`RecordEditPage`), a record in a dialog or sheet (never). Never hand-build one from `RecordLayout`,
`RecordPanel` and a header of your own.

```vue
<script setup lang="ts">
import { RecordPage } from '@/kit'
import { notesRecord } from './record'
defineProps<{ name: string }>()
const record = notesRecord()
</script>
<template><RecordPage :record :name /></template>
```

```vue
<script setup lang="ts">
import { RecordPage, useRecord, useRecordEdit } from '@/kit'
const props = defineProps<{ name: string }>()
const record = notesRecord()
const view = useRecord(record, () => props.name)
const edit = useRecordEdit({ doctype: 'Boilerplate Note', name: () => props.name, view })
</script>
<template>
  <RecordPage :record :name :view :edit>
    <template #panel-top><ApprovalTimeline … /></template>
    <template #part-visits="{ doc }"><DataTable … /></template>
    <template #part-terms-actions><Button :label="__('Edit')" @click="open = true" /></template>
  </RecordPage>
</template>
```

**Props**

| Prop | Type | Default | Effect |
|---|---|---|---|
| `record` | `RecordDecl` | required | The declaration. |
| `name` | `string` | required | The record. |
| `view` | `RecordView` | made inside | Pass one you made with `useRecord` when an edit door or the page's own code shares it. |
| `editable` | `(column) → boolean` | none | Which panel fields get a control from `#control` (without `edit`). |
| `edit` | `RecordEdit` | none | The "at once" door (`useRecordEdit`): the kit draws `EditField`s in the panel, the title in place, `texteditor` body texts in the door, one `SaveIndicator`, `FieldHistory`, conflicts, Ctrl/⌘+S (`useEditKeys`), and follows others' saves (`edit.follow`). |
| `live` | `boolean` | `true` | Follow a DocType's record in realtime (`useRecordLive`). |
| `asideOnPhone` | `'before' \| 'after'` | `'after'` | Where the page's own `#aside` goes on a phone (decision 0060): after the body, so the main work comes first, or `before` — right after the header, ahead of `#hero` (an invoice's amount still open, above its paper). |
| `panelOnPhone` | `'before' \| 'after'` | `'before'` | Where the declared panel goes on a phone: right after the header (§5), or `after` the body when the body is the main work and the panel's fields are set once (a quote's terms under its lines, `pages/quotes/QuoteRecord.vue`). No field is dropped either way. |
| `asideLabel` | `string` | «Details» | The side panel's name for a screen reader, on desktop (`RecordLayout`'s `aside`) and on a phone: give the page's own («Money», «Approval», «Place, crew and instruments»). |

**Slots:** `title` `{ doc, title }` (the `h1`'s content) · `control` `{ column, row, id }` (a panel field's
control, with `editable`) · `panel-status` (beside the panel's title; with `edit` the kit puts the
`SaveIndicator` there) · `panel-top` (desktop only: content in the aside **above** the panel's title and
fields, under a bottom border, `data-record-panel-top`; the aside is drawn when there are panel fields
**or** this slot — e.g. an approval timeline, `pages/documents/DocumentPage.vue`) · `banner` `{ doc }`
(replaces the one banner; rarely) · `hero` `{ doc }` (decision 0060: the page's own part in evidence — a
calibration's state beside a photo, a customer's figures, an inspection's verdict — between the header and the
body, full width of the column, desktop and phone, `data-record-hero`) · `aside` `{ doc }` (decision 0060: a side
panel of the page's own **instead of** the declared `RecordPanel` — sections that fold, a map and a contact, an
approval route, a document's money; desktop in the 20rem aside, on a phone in the column (see `asideOnPhone`),
`data-record-aside`, a `section` named by `asideLabel`; on a phone after the body by default, `asideOnPhone: 'before'` puts it
right after the header, ahead of `#hero`; with `#aside` the declared panel and `#panel-top` are not drawn on desktop) · `part-<key>` `{ doc, part }` (a body part of your own, or a
`related`/`custom` one) · `part-<key>-actions` (the one «Edit» on a part's title, or at the head of its
tab). **Emits / expose:** none.

**What it draws (do not draw any of it by hand):**
- page header: crumbs in a `nav` (current crumb `aria-current`), `RecordViewers`, `RecordPager`, the ⋯
  (`Dropdown`; `ActionSheet` on a phone), the one solid act (loading while it runs);
- every state through `RecordStates`; the one banner (`bannerOf` → `RecordBanner`);
- the header: leading, `h1` (`text-2xl-semibold`; on a phone it moves into `PageHeaderMobile` when
  scrolled away), the status badge (heard «Status: Active», follows the panel's shown value while
  edited), the title's `FieldConflict`, subtitle, «Data from {time}» for an offline copy, «Corrects X»
  for an amended copy, «Updated by Anna Villa · just now» (status region), facts (`CellField`),
  «Waiting for …», `RecordPath`, `RecordCounters`;
- (phone, `asideOnPhone: 'before'`) `#aside`, then `#hero` when given — else the declaration's `evidence` (`RecordEvidence`, `data-record-evidence`) — then (phone) the panel; (phone, default) `#aside` after the body;
- the body: sections, or tabs (`?tab=` in the query) when `tabsAllowed`; activity last
  (`ActivityTimeline`, «Show earlier (n)» past 20, `CommentComposer`) — **in tabs mode the activity tab
  has no composer and no «Show earlier»**;
- the aside: `RecordPanel` with `SaveIndicator`, `FieldHistory` per label and `EditField`s;
- the ⋯ in order: document acts, own acts (non-primary, ≤ 4), Duplicate, Print, Open the public check,
  Copy link, Archive/Restore, Delete (red, last). Never «Open» or navigation there.

**Behaviour:** Delete is at once with Undo (`deleteWithUndo` + `recordDeleteDoor`, asks only when
something would not come back), then `router.replace(list)`; a function `standard.delete` runs instead.
Archive, a path pick and an act's `patch` go through `changeWithUndo` («Moved to the step X · Undo», «X
archived»); with `edit`, a patch whose fields are all in the door goes through `edit.field().choose`
(indicator, Undo, conflicts). With a pickable path the panel shows that field as text. Locked,
read-only and archived drop the writing acts; an archived record's Restore is only in the banner; a
document's primary moves the declared primary into the ⋯; a cancelled record has no solid act; a record
deleted by someone else (`gone`) has no solid act, no writing act, no comment, no print/check. Sets
`usePageMeta` («title · list») and the agent's context.

**Phone:** the same page re-laid — facts in two columns, the panel right after the header (no field
dropped) with «Field history» at its foot (`FieldHistorySheet`), tabs scroll sideways, the solid act
pinned at the bottom, 2 viewer faces beside ⋯, no pager, choices in `ChoiceSheet`.

**Accessibility/keys:** one `h1`; status heard with its word; counters named by their numbers; J/K
previous/next (from a list); Ctrl/⌘+S sends, Ctrl/⌘+Z / Shift+Z undo/redo (with `edit`).

**Rules/guards:** founding rules 12, 13, 16, 31; `record-anatomy`, `record-banner`, `record-path`,
`record-state`, `record-live*`, `record-pager`, `one-way`, `look-rules` (panel «—» at rest), e2e
`states`, `editing*`, `others`.

**Live:** `/kit/record`, `/kit/doc/<DocType>/<name>`; `pages/notes/NoteDetail.vue`,
`pages/examples/CustomerRecord.vue`, `QuoteRecord.vue`, `InvoiceRecord.vue`, `ContractRecord.vue`,
`TechnicianRecord.vue`, `EquipmentRecord.vue`, `pages/documents/DocumentPage.vue` (`#panel-top`).

**Test hooks:** `data-record`, `data-record-crumbs`, `data-record-menu`, `data-record-primary`,
`data-record-banner`, `data-record-header`, `data-record-status`, `data-record-facts`,
`data-record-waiting`, `data-record-updated`, `data-record-copy-at`, `data-record-amended-from`,
`data-part`, `data-guide`, `data-changed`, `data-record-panel-top`, `data-record-evidence`.

**Without a panel** (decision 0060): leave `panel` out (or `[]`) and the column takes the whole width; the
showcase's records (`pages/examples/showcase/`) are built this way, with `#hero` and `#aside`.

**Phone:** `#panel-top` is drawn at the top of the panel in the column (`data-record-panel-phone`), even with no panel fields: a ticket's deadline, a document's approval route stay in view at 390 px (founding rule 18; `tests/unit/record-panel-top-phone.spec.ts`).

**Gotchas:** `#control` is ignored when `edit` is passed (the kit
draws the controls). A body part in the door is a `texteditor` `EditField`; a `#part-<key>` you write
replaces the kit's drawing of that part entirely. Two `RecordPage`s on one route share one undo stack.

### `useRecord`

**For:** reading one record and its states, when a page must share it (an edit door, a page's own
controls). `RecordPage` makes one otherwise. **Not for:** a list (`useCollection`), a record shown in
passing (`readCard`).

```ts
import { useRecord } from '@/kit'
const view = useRecord(customersRecord(), () => props.name)
```

**Returns (`RecordView`):** `decl`, `state` (`'loading' | 'ready' | 'notFound' | 'noPermission' |
'error'`; PermissionError/403 is noPermission), `doc` (with `__<field>_name` for people and
`<field>__title` for links), `docinfo`, `fields`, `changing`, `life` (`DocLife`, read from
`boilerplate.api.record.document` only when submittable or with a workflow), `counts` (by key, `null`
while loading, from `boilerplate.api.record.counts`), `acting`, `act(DocAct) → Promise<string | null>`
(the copy's name for amend; then a quiet reload), `changedBy`, `viewers`, `updatedBy`, `gone`, `copyAt`
(an offline copy of the last 30 read in the tab), `workflow`, `title`, `status`, `statusContext`
(`'Document status' | 'Status'`), `docState`, `frozen` (`'submitted' | 'cancelled' | 'workflow' |
null`), `archived`, `locked`, `mayChange`, `mayDelete`, `reload(quiet?)`, `change(patch) →
Promise<boolean>` (a page gesture: shown at once, put back on failure; DocType via
`frappe.client.set_value`, memory via `source.change`), `setDoc(next)`.

**Gotchas:** a quiet reload that finds nothing sets `gone`, not `notFound`. `change` is for gestures,
not fields: fields go through `useRecordEdit`. The life and counts need the DocType to be an app
resource. In memory a page sets `viewers`, `updatedBy`, `gone` itself.
**Guards:** `record-state.spec.ts`, `record-decl.spec.ts`.


**Read again, the same object:** a quiet re-read (the live follow, the edit door's read, `reload(true)`) that
says the same as what is shown keeps the same `doc` object (`sameRow`), so a page's watcher on `doc.modified` fires
once as the page opens and never cancels its own request (frappe-ui logs a cancelled `useCall` as an AbortError;
`tests/unit/record-reread.spec.ts`).
### `RecordStates`

**For:** a record's not-found, no-permission, error and loading states, designed (founding rule 17).
`RecordPage`, `RecordPane` and `RecordEditPage` draw it; use it only around a record view of your own.

| Prop | Type | Effect |
|---|---|---|
| `state` | `RecordState` | Which state. |
| `shape` | `SkeletonShape` | `skeletonOf(decl)`. |
| `words` | `{ notFound, notFoundWhy, noPermission, whoCan, whoChanges?, back }` | `wordsOf(decl)`. |
| `back` | `RouteLocationRaw` | The way back. |
| `retry` | `() → unknown` | Error's Retry. |
| `phone?`, `pane?` | `boolean` | Phone skeleton; compact states beside a list. |

**Slot:** default (the record, when ready). Not found: a gray `EmptyState` with the way back; no
permission: gray, who can, no Retry; error: `ErrorState` with Retry; loading: the skeleton.
**Hooks:** `data-record-state="not-found|no-permission|error|loading"`.

### `RecordPageSkeleton`

Props `shape: SkeletonShape`, `phone?: boolean`. The loading page shaped like the record
(`aria-busy`, «Loading…» to screen readers). Drawn by `RecordStates`; internal to the guard.

### `RecordPaneSkeleton`

Props `shape`. The pane's skeleton, drawn by `RecordStates :pane`. Internal.

## The page's parts

### `RecordPanel`

**For:** the side panel of label/value pairs. Drawn by `RecordPage` (and its phone panel). **Not for:**
a list of values in the body (`{ show: 'fields' }` → `DescriptionList`), a hand-built record page.

| Prop | Type | Default | Effect |
|---|---|---|---|
| `groups` | `PanelGroup[]` | required | The groups. |
| `row` | `Row` | required | The record. |
| `fields` | field meta | — | Labels and types. |
| `title` | `string` | «Details» | Panel heading. |
| `editable` | `(column) → boolean` | `() => false` | Which fields get `#control`. |
| `phone` | `boolean` | `false` | Phone layout (labels 7rem, rows `min-h-10`). |
| `bare` | `boolean` | `false` | No heading and frame. |
| `more` | `boolean` | `true` | Fold empty non-pinned fields under «More fields (n)» / «Fewer fields» (`aria-expanded`). |
| `flash` | `Set<string>` | — | Fields washed amber (5 s, someone else changed them). |

**Slots:** `top` (above the title), `status`, `control` `{ column, row, id }`, `history` `{ column, row }`.
Pinned fields first, then filled, then folded empties; empty at rest is «—»; a `<label for>` when
editable; labels 6rem, rows `min-h-7`. **Hooks:** `data-record-panel`, `data-label`, `data-field`,
`data-changed`.

### `RecordPart`

**For:** one declared body part drawn the kit's way. `RecordPage` draws each; `pages/notes/NoteDetail.vue`
uses it directly. Props `part`, `doc`, `fields`, `docinfo`, `doctype?`, `name?`, `title?`; emits
`count(n)`. `text`: sanitised HTML, `max-w-prose`, «Nothing written yet.»; `fields`: `DescriptionList`
(wide with `columns: 2`); `lines`: read-only `DataTable` («No lines yet»); `files`: `RecordFiles`
(decision 0034) with the page's `doctype`, else the part's own `doctype` (a record in memory), else its `door`; without
any of them, the docinfo's attachments as a plain list; `signatures`: `RecordSignatures` (0035);
`custom`: its component. `related`: nothing.

### `bannerOf`

`bannerOf(facts) → Banner | null` (`@/kit/record`): the one banner, the first that holds in
`BANNER_ORDER`: deleted · changed · locked · readOnly · cancelled · notice · submitted · workflow ·
archived. `facts`: `{ deleted, unsaved, changed, locked, readOnly{ title, who }, docState, life,
archived, notice, mayRestore }`. Each banner carries its acts: `restore | amend | reload | copy |
open{ name } | back | run`. Use it only with a `RecordBanner` of your own (the states page does).

### `RecordBanner`

The banner `bannerOf` chose, as an `Alert` with its icon and acts. Props `banner`, `routeOf(name)`,
`back?`; emits `act(kind)` — the page handles it (`RecordPage` does; `RecordEditPage` does not, see
there). **Hook:** `data-banner="<kind>"`. One banner per page (founding rule 11's spirit: one coloured
mark); never a second `Alert` for the same thing. Live: `/kit/states` (`PageStates.vue`, `FieldTile.vue`).

### `RecordPath`

**For:** where the record is in its process — done ✓, now ◉, to do ○ — and, when pickable, the one way to
change that field (decision 0025 D4). Drawn by `RecordPage` (full) and `RecordPane` (compact).
Props `path: PathView`, `compact?`, `busy?`; emits `pick(value)`. A pickable step is a button titled
«Change to X»; `needs` shows under it (`data-path-needs`); off-road states close the path with a badge
(`data-path-off`); `ol aria-label="Path"`, sr-only «done / now / to do». Compact (pane, phone): «Step 2
of 4 · Active» with a `Progress` bar. A refused step goes back with the server's words as a toast.
With a workflow the path is the workflow's states, read-only (its steps are acts); Danger and
`doc_status 2` states are off-road. **Hooks:** `data-record-path`, `data-step`, `data-state`.

### `pathOf`

`pathOf(decl.path, doc, { workflow?, mayChange }) → PathView | null` (`{ field, steps[{ value, state:
'done' | 'current' | 'upcoming' | 'off', pickable, needs }], current, off, pickable, workflow }`).
Pickable only when `pick`, the person may change it and no workflow governs it.

### `RecordCounters`

**For:** how many related things a record has, each a real link to that list («12 work orders»). Props
`counters: CounterView[]`, `phone?` (scrolls sideways). Zero is gray text, not a link; skeletons while
loading; a `null` count drops the counter. **Not:** a link to one of the page's own tabs (refused by
`oneWay`); a count of files (that goes on the files part's title). **Hooks:** `data-record-counters`,
`data-counter`.

### `countersOf`

`countersOf(decl.counters, counts, doc) → CounterView[]` (`{ key, label, count, loading, to (null at zero), icon }`),
with `visibleCounters` (≤ 4, `can`), `counterQueries`, `counterLabel` (`@/kit/record`).

### `RecordLayout`

A two-column frame: slots `default` and `aside` (20rem, `md:border-l`, named by the prop `asideLabel`, default
«Details»; on a phone the aside follows the content). **For:** a page that is not a record but has a side column (a settings
page with a summary). **Not for:** a record page (`RecordPage` draws its own).

### `RecordSection`

A titled block: props `title`, `count?: number | null`; slots `default`, `actions` (the one «Edit» of a
section changed in a dialog). `mt-10 border-t`, the first without a border. **For:** a body part of
your own, in a page's `#part-<key>` or a page that is not a record. `RecordPage` draws its parts' titles
itself.

## Acting on the record

### `useRecordActs`

`useRecordActs(view, name, afterDelete?) → { primary, menu, dropdown, run, copyLink, archive, remove }`
(`@/kit/record`): the page's own ⋯ and solid act, outside `RecordPage` — `RecordPane` uses it. **No
document acts** (Submit, Cancel, Correct, workflow steps are on the page only).

### `documentActs`

`documentActs(life, blocked, words) → { primary, menu }` (`@/kit/record`): a document's acts. With a
workflow: the first transition that is not Danger and asks no reason is solid, the rest in the ⋯ («…» on
those that ask why). Without: Submit is solid on a draft the person may submit; «Cancel the document…»
(red, asks a reason) on a submitted one; «Correct» (Frappe's Amend) on a cancelled one not yet corrected.

### `useDocumentActs`

`useDocumentActs(view, title).run(entry)` (`@/kit/record`): runs a document act with its question —
Submit through `ask.confirm` with `submitWords`; a reason through `dialog.prompt` (textarea «Why», plus
the typed name when `cancel_confirm` asks); Correct says «{0} is the corrected copy…» and opens the copy.
Used by `RecordPage`; never draw these buttons in a page.

### `changeWithUndo`

`changeWithUndo(view, undo, patch, { label, said }) → Promise<boolean>` (`@/kit/record/changeStep`):
a page gesture on the record (a path step, archive, an act's patch) with one Undo step on the page's
stack and a toast that names it; `saidOf` builds «{title} is now {X}.» or «Done: {label}»; `answersOf`
reads the per-field answers. `RecordPage` uses it; `pages/examples/quotes.ts` too. Never `set_value`
from a page.

## The others, previous and next

### `useRecordLive`

`useRecordLive(view, name, { edit?, enabled? })` (`@/kit/record/useRecordLive`): follows a DocType's
record in realtime through `subscribeDoc` — `doc_update` (with `edit`: `edit.follow()`, the fields one
by one; else a quiet reload), `updatedBy` (20 s), a delete from `list_update` → `gone`, viewers
(`doc_viewers`, names from `get_user_info_for_viewers`), `docinfo_update`, a re-read after a reconnect.
`RecordPage` runs it (`:live="false"` off); `RecordPane` does **not**. Never `socket.on('doc_update')` in
a page.

### `RecordViewers`

Who else is viewing: props `viewers`, `max?` (3; the page passes 2 on a phone), «+N» beyond. Each face
has a tooltip and `role="img"`, `tabindex="0"`, «X is also viewing this». Never the person. **Hooks:**
`data-record-viewers`, `data-viewer`.

### `useListContext`

`useListContext({ root, rows, routeOf, titleOf?, total?, query?, enabled?, offset? }) → { onClick,
contextOf }` (`@/kit/record/usePager`): the list writes its order (≤ 1000 names, titles, total, query)
into `history.state.recordList` when a row opens with a plain click. `CollectionPage` does it; call it
only in a list of your own. Never pass rows through a store or the URL.

### `useRecordPager`

`useRecordPager({ name, routeOf, enabled?, before? }) → { position, previousTitle, nextTitle,
loadingMore, step, from }`: reads that context, steps with J/K (not with modifiers, in fields, dialogs,
menus or the pane), replaces the history entry, loads 50 more past the last row
(`frappe.client.get_list`), flushes `before` (the edit door) first. Nothing for a pasted link, a new
tab, or a phone. `RecordPage` runs it.

### `RecordPager`

‹ 3 of 48 ›: props `position`, `previousTitle`, `nextTitle`, `loading?`; emits `step(±1)`; buttons named
«Previous: X» / «Next: X». **Hook:** `data-record-pager`. Live: `/kit/states` (`PageStates.vue`).

## Beside a list, or in passing

### `RecordPane`

**For:** a look (or one gesture) at a record without leaving a board, timeline, calendar or agenda
(`variant="peek"`), or a record that always sits beside its list in a tool (`variant="docked"`).
**Not for:** the List of a whole-page list (its row popup, `defineCollection({ peek: ['table'] })`,
decision 0047), long writing, a phone (the link opens the page), a record in a modal.

```vue
<RecordPane :record :name="peek.name.value" variant="peek" :pager="peek.position.value"
            :previous-title="…" :next-title="…" @step="peek.step" @close="peek.close" />
```

```vue
<RecordPane :record="requests" :name="id" variant="docked" :edit="edit" :pager="pos" @step="step">
  <template #actions>…buttons in the bar…</template>
  <template #banner="{ doc }"><Alert … /></template>
  <template #default="{ doc }">…the pane's own part (a conversation)…</template>
  <template #footer="{ doc, primary }">…instead of ⋯ and the solid act (a composer)…</template>
</RecordPane>
```

| Prop | Type | Default | Effect |
|---|---|---|---|
| `record`, `name` | | required | |
| `view` | `RecordView` | made inside | |
| `edit` | `RecordEdit` | — | The panel's fields become `EditField`s; a `SaveIndicator`. |
| `editable` | `(column) → boolean` | — | `#control` without `edit`. |
| `variant` | `'peek' \| 'docked'` | `'docked'` | Peek: teleported, `fixed right-0 w-[28rem]`, not modal, animated (reduced motion respected), focus to the pane when ready. Docked: fills its box (`SplitView`'s pane, an aside). |
| `closable` | `boolean` | true for peek | The ×. |
| `pager` | `{ index, total } \| null` | undefined = no stepping | «3 of 48» with ‹ › (null: not in the order shown). |
| `previousTitle`, `nextTitle` | `string \| null` | `null` | Names of ‹ ›. |
| `openLink` | `boolean` | when the page is elsewhere (`pageElsewhere`) | «Open the page», a real link — the one way to the page (the title is text, 0025 M1). |
| `follow` | `string` | — | A change of this value for the same record re-reads quietly. |

**Emits:** `close`, `step(±1)`, `deleted(name)`. **Slots:** `banner` `{ doc }`, `control`, `hero` `{ doc }`
(decision 0060: the pane's own part in evidence, after the facts and before the panel, `data-record-hero` — a job's
time in its window, `pages/dispatch/JobPane.vue`), `default` `{ doc }`, `footer` `{ doc, primary }`, `actions` `{ doc }`. `inheritAttrs: false`.
**Draws:** the bar (‹ ›, position `role="status"`, `#actions`, «Open the page», × «Close the preview» /
«Close»; with nothing to hold the bar goes and × sits top-right); the header (title `h2`, status,
subtitle); the path compact read-only; counters; the first 3 facts label-left; the pinned/filled panel
fields minus facts and status (unless controls); the last comment; ⋯ and the solid act at the foot
(`useRecordActs`). Every state through `RecordStates :pane`.
**Hooks:** `data-record-pane`, `data-record-position`, `data-record-open`, `data-record-close`,
`data-record-previous` / `-next`, `data-record-last-comment`, and the page's header hooks.
**Live:** `/kit/list-cases`, `pages/examples/Pipeline.vue` (peek, through `CollectionPage`),
`pages/examples/RequestsInbox.vue`, `pages/dispatch/JobPane.vue` (docked).
**Gotchas:** no realtime, no document acts, and no full `bannerOf` — only your `#banner` or an `Alert`
for a locked record. Peek on a phone: never.

### `usePeek`

**For:** the preview `?peek=<name>` over a mode of your own outside the common list.
`defineCollection({ record })` already turns it on for board, timeline, calendar and agenda
(`PEEK_MODES`; `peek: false` off, `peek: ['tree']` a list of modes).

```ts
const peek = usePeek({ enabled, root: modeBox, rows: () => rows, routeOf })
// <div ref="modeBox" @click.capture="peek.onClick">…</div>
// <RecordPane v-if="peek.name.value" variant="peek" :record :name="peek.name.value" … />
```

Returns `{ name, position, nextName, previousName, open, close, step, onClick, readOrder, mark }` and
provides the taker for `injectPeek`. A plain click on an item's link previews (Ctrl/⌘, Shift, Alt and
middle click keep the browser's meaning); the first open is a history push, later moves replace, close
goes back; J/K/Esc (not in fields, menus, other dialogs); the order is the links' in the DOM (`a[href]`,
`[data-block]`); the previewed item gets `data-peeked` and `aria-current`. The table, a phone and a
selection open the page. Rules: `kit/record/peek.ts`; guard `record-peek.spec.ts`.
**Gotcha:** the module's header comment names a `<RecordPeek>` that does not exist: it is
`RecordPane variant="peek"`.

### `injectPeek`

`injectPeek()?.take(name)` (`@/kit/record`): a mode whose items are buttons, not links (the agenda's
blocks), asks the list to preview one.

### `RecordHoverCard`

**For:** a record named in passing (a link in a cell, a name in a card): identity, title (a link),
status, the first two facts after a 450 ms pause or on keyboard focus. **Not for:** acts (none), touch
or screen readers (the link is the way), mentions in comments (not yet).

```vue
<RecordHoverCard doctype="Customer" :name="id" :to="route"><RouterLink :to="route">…</RouterLink></RecordHoverCard>
```

Props `name`, `record?: RecordDecl | 'auto' | null`, `doctype?`, `to?`; slot default (the trigger). Leave
delay 200 ms; loads when it opens; says no-permission / not-found / error in words. Without a declaration
and a doctype it renders the slot only. A `link` cell does it by itself for a registered DocType
(`registerRecord`) or `options.card`. **Hook:** `data-record-hover`. Guard `record-hover.spec.ts`.

### `readCard`

`readCard(decl, name) → Promise<CardData>` (`@/kit/record`): the hover card's data, cached per
`doctype::name` (Frappe's `getdoc` with `npm2_glance`; errors are not cached).

### `forgetCards`

`forgetCards()`: drops the cache (after a write that changes titles, in tests).

---

## Changing a field at once (decision 0022)

### `useRecordEdit`

**For:** one field of an existing record that stands alone — a panel field, the title, a body text, a
setting — written when the person commits it, with one indicator, Undo, conflicts, others' saves and the
network handled. **Not for:** fields valid only together or a new record (`useDraft`), a gesture in a
list (`list.change`), rows of a table (`defineTable` `edit`).

```ts
import { useRecordEdit } from '@/kit'
const edit = useRecordEdit({ doctype: 'Boilerplate Note', name: () => props.name, view })
// <RecordPage :record :name :view :edit />
```

```ts
// memory (examples, demos), a door of your own, other timings
const edit = useRecordEdit({ name: () => id, door: memoryDoor({ row, fields }), view,
                             timing: { undo: 8000 } })
// <EditField :field="edit.field('status')" :label="__('Status')" :options="statuses" />
// <SaveIndicator :state="edit.state.value" @undo="edit.undo()" @retry="edit.flush()" />
```

**Options:** `name` (getter), `doctype?` (uses `recordDoor`), `door?` (any `RecordDoor`), `view?` (the
door is asked only once the view has the doc), `timing?` (`slow`/`long`/`noAnswer`/`undo`; defaults
`SLOW_MS` 300, `LONG_MS` 10000, `NO_ANSWER_MS` 30000, `UNDO_MS` 8000).
**Returns:** `form`, `values`, `loading`, `failed`, `state` (`SaveState`), `readOnly`, `reason`,
`field(name) → FieldHandle`, `chooseAll(patch, label)` (several fields as one step), `undo`, `redo`,
`flush` (send what waits), `reload`, `hasHistory`, `history(field)`, `follow({ mark? }) → { taken, kept,
by, at }`, `gone`, `unsaved() → [{ field, label, value }]`, `canUndo`, `canRedo`, `undoLabel`.
**`FieldHandle`:** `name`, `info` (`FormField`), `shown`, `saved`, `choose(v)` (commit a choice),
`input(v)` + `commit()` (typed text), `revert()` (Escape), `invalid(msg)`, `status` (`idle | dirty |
sending | error | conflict | offline`), `error`, `conflict`, `keepMine()`, `keepTheirs()`, `readOnly`,
`readOnlyReason`, `writable`, `hold(on)` (the field being typed in never changes under the cursor),
`incoming` (what someone else wrote meanwhile).

**Network and session:** a value waits offline and goes when back; past 10 s «This takes a moment…»,
past 30 s «Not saved: the server does not answer · Retry»; when the session ends what waits is kept in
the tab (sessionStorage) and offered back.
**Rules:** write only through a door (founding rule 12, `edit-rules.spec.ts`); one `SaveIndicator` per
surface; never a «Saved» toast. Guards `edit-state`, `edit-record`, `edit-network`, `edit-others`,
`edit-conflict`, `edit-readonly`; e2e `editing`, `editing-network`, `others`, `editing-end`.
**Live:** `/kit/editing`; `pages/notes/NoteDetail.vue`, `pages/examples/EquipmentRecord.vue`
(`chooseAll`).
**Gotchas:** a control of your own must call `field.hold(true)` on focus and `hold(false)` after its
commit on blur, or others' saves replace what is being typed. `choose` writes at once: do not use it per
keystroke.

### `recordDoor`

`recordDoor(doctype) → RecordDoor` (`@/kit`): a DocType's door through `boilerplate.api.edit.form` (the
fields with the person's permissions, why a field is read-only, `blank` for Selects), `.set` (per-field
answers: written, refused with why, conflict with by/at/value) and `.history` (Frappe's Versions).
`useRecordEdit({ doctype })` makes it. Every door sends the value the person saw (`seen`).

### `memoryDoor`

`memoryDoor({ row, fields, me?, why?, fieldWhy?, validate?, written?, history? }) → MemoryDoor`: a door
over a row in memory for examples and demos — `fields` are `FormField`s, `why`/`fieldWhy` make the
record or a field read-only, `validate` refuses, `written` hears each write, `history` is what came
before. `door.behind(name, field, value, by)` simulates someone else's save (conflicts, `incoming`).

### `useEditKeys`

`useEditKeys(edit)`: Ctrl/⌘+S blurs the field (committing it) and flushes. `RecordPage :edit` does it;
call it on a surface of your own with `useRecordEdit` (`pages/examples/complex/InvoicingSettings.vue`).

### `EditField`

**For:** the control of one field of a record "at once" — the gray box that is the one way to change
the value (decision 0023/0025). **Not for:** a field in a form saved together (`DeclaredForm` /
`FormControl` with a draft), a table cell (the grid's `EditCell`).

```vue
<EditField :field="edit.field('priority')" :label="__('Priority')" />
<EditField :field="edit.field('due')" :label="__('Due')" show-label size="lg" />
```

| Prop | Type | Default | Effect |
|---|---|---|---|
| `field` | `FieldHandle` | required | From `edit.field(name)`. |
| `label` | `string` | required | Accessible name (a panel's label is its `<label for>`). |
| `id` | `string` | — | For the panel's label. |
| `kind` | `'text' \| 'longtext' \| 'texteditor' \| 'select' \| 'check' \| 'date' \| 'number' \| 'link'` | from the fieldtype | Select or a Link with `choices` → select; Link → `LinkField`; Check; Date → `DatePicker`; Text Editor → `EditFieldText`; Small Text/Text/Long Text → longtext; numbers → number; else text. |
| `options` | `{ label, value }[]` | — | A Select's or Link's choices. |
| `showLabel` | `boolean` | `false` | Label above (a field on its own). |
| `ground` | `'panel' \| 'form' \| 'gray' \| 'table' \| 'filter'` | `panel` (`form` with `showLabel`) | The look (`GROUND_LOOK`: panel/form/filter `subtle`, gray `outline`, table `ghost`). Never a `variant`. |
| `size` | `'sm' \| 'md' \| 'lg'` | `'sm'` | `lg` on a phone (16 px). |
| `placeholder` | `string` | — | Shown only while focused. |
| `create` | `(text) → void` | — | A Link's «Create “X”» row. |
| `title` | `string \| null` | `null` | A Link value's title when the search does not bring it. |
| `zones` | `FieldZones` | the session's | Date-time zones (`zoneHint`). |

**Commit:** a choice on choose; text on Enter or blur; Escape puts the saved value back; long text after
1 s and on blur. A text that is not a value stays, marked, and is not sent. **Draws:** read-only as text
with its reason (`data-read-only`, `data-read-only-reason`); the error or `FieldConflict` under the field
(`aria-describedby`); «X changed this field · See» while held; a zone hint. **Phone:** a panel select
opens `ChoiceSheet` with the field's history at its foot. **Hooks:** `data-edit-field`, `data-status`,
`data-field-quiet`, `data-field-invalid`, `data-choice-trigger`, `data-edit-conflict`, `data-edit-error`,
`data-edit-zone`, `data-edit-incoming`, `data-edit-see`, `data-edit-theirs`. Guards `look-rules`,
`edit-rules`. Live `/kit/editing`, `/kit/look`.

### `EditFieldText`

Internal: the Text Editor `EditField` draws (async, `modelValue`, `label`, `invalid?`, `placeholder?`).
Use `EditField kind="texteditor"`.

### `ChoiceSheet`

Internal: a phone's choice as a bottom sheet — props `label`, `options [{ label, value, theme?, person?,
image? }]`, `value`, `history?`; `v-model:open`; emits `choose(value)`, `history`. The chosen row is
marked; «History of …» at its foot. Drawn by `EditField`. **Hooks:** `data-choice-sheet`,
`data-choice-history`.

### `SaveIndicator`

**For:** the one place a surface says whether its changes are saved: «Saving…», «Saved · Undo», «Saved
at 10:42», «Not saved: why · Retry», «3 changes not saved», a conflict's «Changed by Anna at 10:42», the
offline sentence, the read-only reason. **Not for:** a toast «Saved» (never), a second indicator on the
same surface.

```vue
<SaveIndicator :state="edit.state.value" @undo="edit.undo()" @retry="edit.flush()" />
<SaveIndicator compact :state="mark.state" @retry="marks.retry(row)" />   <!-- a row's mark -->
```

Props `state: SaveState`, `compact?` (an icon button for the act; a row mark); emits `undo`, `retry`.
`role="status"` `aria-live="polite"`, refreshes its time every minute. **Hooks:** `data-save-indicator`,
`data-status`. Words from [`saveLabel`](#savelabel). Guard `edit-save-indicator.spec.ts`. Live
`/kit/editing`, `pages/examples/complex/ProjectTask.vue` (compact).

### `FieldConflict`

The one box for a conflict: who, when, theirs / yours, «Keep theirs · Keep mine» named after the field.
Props `conflict { mine, theirs, by, at }`, `show?(value)`, `label?`, `title?`, `variant: 'inline' |
'popover'`, `id?`, `busy?`; emits `keepTheirs`, `keepMine`. `role="group"`; empty shows «(empty)». Drawn
by `EditField`, `RecordPage` (title), the grid and `DraftConflicts`; never a conflict box of your own.

### `LinkField`

**For:** picking a linked record by its title, searching as you type; a typed text without a choice
says so («Nothing called “Rosi”: pick one…») and never becomes a value. **Not for:** a free text, a
Select with a few fixed options.

```vue
<LinkField v-model="customer" doctype="Customer" :label="__('Customer')" />
<LinkField v-model="tech" :options="technicians" :create="(t) => openNewTech(t)" />
```

Props `label?`, `options?` (local choices), `doctype?` (server: `search_link`, 300 ms, 20 rows),
`title?`, `create?(text)` («Create “X”» last row — over a page, open the new record's dialog; inside a
dialog, `FormDialog`'s `detour`), `words? { notFound?, create? }`, `required?`, `placeholder?`,
`emptyText?`, `error?`, `size?`, `ground?` (default `form`), `id?`; `v-model: string | null`;
`inheritAttrs: false`. A `Combobox`. **Hook:** `data-link-field`. `EditField` draws one for a Link.

### `linkSearch`

`linkSearch(doctype) → (text) → Promise<LinkOption[]>`: the server search `LinkField` uses.

### `linkOptions`

`linkOptions(rows) → LinkOption[]`: rows `{ value, description }` from `search_link` as options.

### `SoftLinkField`

**For:** a soft link (decision 0037): a link while its module is on, the same facts written by hand
while it is off. Props `edit`, `field`, `label`, `size?`. Renders **nothing** unless the field's
`info.soft` is present. Modes `off | linked | typed | empty`. **Hooks:** `data-soft-link`, `data-mode`,
`data-soft-by-hand`, `data-soft-off`. Live `pages/dispatch/JobCustomer.vue`, `JobInstrument.vue`.

### `softMode`

`softMode(info, link, twin) → 'off' | 'linked' | 'typed' | 'empty'`: which mode a soft link is in (its
link value and its hand-written twin).

### `softParts`

`softParts(mode, writing?) → { search, name, facts, offerHand }`: which parts a mode shows («Not in the
register? Write it by hand» is `offerHand`).

### `factsLine`

`factsLine(values, facts) → string`: the facts that have a value as one line («Fluke · 87V · FL-87-1042»).

### `FieldHistory`

**For:** «what was this before, and who changed it», beside a panel label, with «Put back». Props
`label`, `load()` (the versions), `show(value)`, `now?`, `writable?`, `required?`; emits
`put-back(value)` (written through the door with the shown value as `seen`). A `Popover` behind a small
history icon. `RecordPage` puts one beside each label when the door has `history`.

### `FieldHistoryList`

The list inside `FieldHistory` and the phone sheet: same props plus `heading?` (true), `phone?`; emits
`put-back`. Internal.

### `FieldHistorySheet`

The phone's «Field history» sheet: props `fields: HistoryField[]`; `v-model:open`, `v-model:field`;
emits `put-back(field, value)`. Drawn by `RecordPage` on a phone (`data-field-history-all`,
`data-field-history-sheet`).

### `fieldHistory`

`fieldHistory(versions, field, names) → HistoryEntry[]`: one field's past values from Frappe's Versions.

### `historySentence`

`historySentence(entry, show) → string`: one history entry in words (`show` formats a value).

### `canPutBack`

`canPutBack(entry, now, same, required?) → boolean`: «Put back» is offered when the old value differs
from the one now (`same`, e.g. `sameValue`) and is not empty on a required field.

## Rows inside a record, each at once

### `rowsDoor`

**For:** rows that belong to a record (a BOM's items, a checklist) each written at once, with one
indicator per row. `rowsDoor({ record, rows, key?, fields, rowLabel?, me?, why?, fieldWhy?, validate?,
written?, history? })` → a `RecordDoor` whose field names are `rowKey(row, field)`. **Not for:** a
document's lines (`DataTable :lines`), a table (`defineTable` `edit.door`). Live
`pages/examples/complex/BomTree.vue` + `boms.ts`.

### `rowKey`

`rowKey(row, field) → 'row:field'` (`ROW_SEPARATOR` `':'`).

### `splitRowKey`

`splitRowKey(key) → { row, field }`.

### `useRowMarks`

`useRowMarks(edit, rows, fields) → { mark(row) → RowMark, retry(row) }`: each row's own small mark
(saving, saved for `ROW_SAVED_MS`, failed with Retry) instead of one indicator; drawn by `LineMark` or
`SaveIndicator compact`.

### `rowMarkOf`

`rowMarkOf(fields: { status, error? }[], { slow?, fresh? }) → RowMark`: the pure rule behind it.

### `ROW_SAVED_MS`

3000: how long a row says «Saved».

---

## Writing on Save (a draft)

### `useDraft`

**For:** a new record, or a few fields valid only together, saved with one Save — inside a
`FormDialog`, an edit page with `EditBar`, a wizard. **Not for:** a field of an existing record that
stands alone (`useRecordEdit`); both models on one surface (never).

```ts
import { useDraft } from '@/kit'
const d = useDraft({ doctype: 'Work Order', initial: () => ({ customer: null, due: null }), what: __('the new work order') })
// <FormDialog :draft="d" …> or <EditBar :draft="d" />
```

```ts
const d = useDraft({
  name: () => id, door: serverDoor('Work Order'), initial, what: __('the work order'),
  validate: (v) => (v.due ? {} : { due: __('Choose a day') }),
  keepCopy: true, tables: { items: { changed: (n) => __('{0} lines changed', [n]) } },
})
```

**Options (`DraftOptions`):** `doctype?`, `name?`, `initial: () => T` (a function), `what` (what is lost, for the leave
question), `validate?(draft, outcome) → { field: sentence }`, `label?(key)`, `focus?`, `door?` (default `serverDoor(doctype)`),
`keepCopy?` (a copy in the tab, offered back by `DraftCopy`), `guard?` (default `true`: the leave
question «Save · Discard · Stay»), `errorKey?`, `outcome?` (default `'save'`), `sendUnchanged?`, `ask?`,
`timing?` (`slow`/`long`/`undo`/`nothing`), `tables?` (child tables, each `{ key?, changed?(n) }`; the row key defaults to `line_id`, then `name`).
**Returns:** `draft` (reactive values), `name`, `what`, `dirty`, `unsaved`, `unsavedWords`, `valueAt`,
`changed`, `errors`, `summary`, `showSummary`, `formError`, `state`, `saving`, `slow`, `nothing`,
`conflicts`, `labelOf`, `keepTheirs`, `keepMine`, `copy`, `id(field)`, `bind(field) → { id, error,
'data-field' }`, `onFocusout`, `focus`, `focusFirstError`, `registerSummary`, `save(outcome) →
SaveOutcome { ok, name?, title?, unchanged?, cancelled? }`, `validateNow`, `discard()` (returns an
undo), `reset`, `next(keep)` (the next one, keeping fields), `resume`, `dropCopy`, `leave`, `outcome()`.
**States:** errors shown on submit, then while fixing; past `LONG_SAVE_MS` «This takes a moment…»; past
`NOTHING_MS` (4000) the no-answer state; offline keeps what was written. Guard `edit-useDraft.spec.ts`.
**Gotchas:** `save` throws without `doctype` and without `door`. Save is never disabled (`:disabled="!dirty"`
fails `edit-rules`). Live `/kit/editing?how=save`, `pages/examples/WorkOrderForm.vue`.

### `serverDoor`

`serverDoor(doctype) → DraftDoor`: saves through `boilerplate.api.edit.save` (creates or writes, per-field
refusals, conflicts with `seen`). The default.

### `frappeDoor`

`frappeDoor(doctype) → DraftDoor`: **creates only**, through `frappe.client.insert` — for Frappe's own
DocTypes that are no app resource.

### `refusalOf`

`refusalOf(error, fields) → DraftResult`: a server error turned into per-field refusals and a sentence;
for a door of your own (`DraftDoor { save(DraftRequest { name, values, changed, seen, outcome }) →
DraftResult }`).

### `LONG_SAVE_MS`

3000: after it a draft's Save says «This takes a moment…».

**`FormDialog`** is documented once, in [kit-forms.md](kit-forms.md#formdialog).

### `RecordEditPage`

**For:** an edit page "on Save" — a new record or a document with sections, lines, several outcomes —
that keeps the record's frame from the same declaration: crumbs, ⋯, states (a wrong link is «not found»,
never an empty form), the banner, the `h1` with its status. **Not for:** a record that exists and whose
fields stand alone (`RecordPage :edit`), three fields (`FormDialog`).

```vue
<RecordEditPage :record="workOrders" :name="id === 'new' ? null : id" :view="view">
  <template #default="{ doc, locked, isNew }">
    <form novalidate @submit.prevent="bar?.run('confirm')" @focusout="d.onFocusout">
      <DraftCopy :draft="d" /><ErrorSummary … />
      <DeclaredForm :form part="edit" lines />
      <EditBar ref="bar" :draft="d" :outcomes="outcomes" />
    </form>
  </template>
</RecordEditPage>
```

Props `record`, `name: string | null` (null or `"new"`: new, titled `words.newTitle` or «New record»),
`view?`. Slot default `{ doc, locked, isNew }`. Draws the header (no solid act: the bar has the
outcomes), the ⋯ (Duplicate when a function, Copy link, Print/check, **Delete only when
`standard.delete` is a function**), `max-w-[64rem]`, `h1 tabindex="-1"`. **Hooks:**
`data-record-edit-page`, `data-record="new"`. Live `pages/examples/WorkOrderForm.vue` + `workOrders.ts`
(Duplicate opens `?copy=<name>`).
**Gotcha:** its `RecordBanner` has no act handler: Reload, Correct and Restore buttons in its banner do
nothing; Restore is not offered (`mayRestore: false`).

### `EditBar`

**For:** the outcomes of an edit page (Save, Save draft, Confirm), sticky at the bottom with the
draft's status. **Not for:** a dialog (`FormDialog` has its own buttons).

Props `draft`, `outcomes?: EditOutcome[]` (`{ key, label, primary? }`; default one Save), `discard?`
(`true`: Discard while there are changes, a toast with Undo for 8 s); emits `saved({ ...SaveOutcome,
outcome })`; slot `summary`; exposes `run(key)`. Ctrl/⌘+S runs the main outcome (not while a dialog is
open); after a failed save the tab's title starts «Error: »; it rides above the phone's keyboard; a
status region. **It does not draw `ErrorSummary`**: the page puts it at the form's top. **Hook:**
`data-edit-bar`. Live `pages/examples/WorkOrderForm.vue`.

### `FieldErrorText`

A field's error sentence for a control of your own in a draft: props `draft?`, `field?`, `message?`,
`id?` (default `${draft.id(field)}-error`, so `aria-describedby` from `draft.bind(field)` finds it).
A `p data-slot="error"` in `text-p-sm text-ink-red-6` (the one red); not a live region. File
`kit/edit/FieldError.vue` (its header comment says `<FieldError>`; the export is `FieldErrorText`).
Live `pages/examples/QuoteRecord.vue`.

### `DraftCopy`

Prop `draft`. When the tab kept a copy (`keepCopy`), a blue `Alert` «You have a draft not saved, from
today at {0}» with Resume / Discard; nothing otherwise. Put it at the top of an edit page.

### `DraftConflicts`

Props `draft`, `label?(key)`, `show?(key, value)`: the draft's conflicts as `FieldConflict`s; takes the
focus when they appear. `FormDialog` draws it; an edit page puts it itself
(`pages/examples/complex/PurchaseOrderRecord.vue`, `ExpenseEdit.vue`).

### `BulkEditDialog`

Internal: «Edit…» on a selection, drawn by the collection's `bulkEdit` and `DataTable`'s. Declare
`bulkEdit: ['status', …]` in `defineCollection`; never a page dialog that loops writes.

## Duplicating

### `copyValues`

`copyValues(values, skip) → values`: what a duplicate starts from — never `name`, docstatus,
`amended_from` (`NEVER_COPIED`), nor the fields in `skip`; lines as new lines. Use in the function
`standard.duplicate` opens (an edit page `?copy=<name>` or a dialog). Nothing exists until Save.

### `copyNote`

`copyNote(title, notCopied) → string`: the line at the top of the copy («Copy of Q-0142. Not copied:
number, status, signatures.»; «Copy of Q-0142.» with nothing left out).

### `noCopyFields`

`noCopyFields(fields) → string[]`: the fields marked «No Copy» (`no_copy`) in the meta.

### `NEVER_COPIED`

The fields no duplicate copies.

## Undo and delete

### `usePageUndo`

**For:** the one undo stack of a page that every door records into (a field, a gesture, an act on a
selection, a delete). **Not for:** a second ↶ of your own beside it.

```ts
const undo = usePageUndo()
// a write the page made through its own door, already done: record how to undo and redo it
const step = undo.push(label, {
  undo: async () => (save(before).ok ? [{ status: 'written' }] : [{ status: 'refused', why: __('The place is taken now.') }]),
  redo: async () => (save(after).ok ? [{ status: 'written' }] : [{ status: 'refused', why: __('The place is taken now.') }]),
})
toast.success(__('Moved “{0}” to {1}', [b.purpose, when]), { duration: 8000, action: undo.action(step) })
// a write still to come: const ticket = undo.start(label); …; ticket.done(part | null)
```

`PageUndoHandle`: `start(label, weight?) → Ticket { done(part | null), step }` (`UndoPart` = `{ undo, redo }`, each an async act returning the per-field answers), `batch(label, fn)`,
`push(label, part, { quiet })`, `undo(step?)`, `redo()`, `canUndo`, `canRedo`, `undoLabel`, `redoLabel`,
`last`, `clear`, `onStep`, `version`, `action(step) → { label: 'Undo', onClick }`. One stack per route
path, depth 20; Ctrl/⌘+Z, Ctrl/⌘+Shift+Z or Ctrl+Y (not in text fields, grids, dialogs); toasts «Undone:
X», «Nothing to undo»; refused offline in words. Guards `edit-page-undo.spec.ts`, e2e `editing-undo`.
Live `pages/examples/complex/Bookings.vue`.

### `deleteWithUndo`

**For:** deleting records at once with «Deleted X · Undo» (10 s). `deleteWithUndo({ door, names, title?,
ask?, undo, gone?, back? }) → Promise<{ deleted, refused } | null>`. Asks first only when something would
not come back (attachments, comments, assignments; a DocType that is no app resource) or past
`CONFIRM_OVER` records — then the name or the number typed when it is also big. Refused offline. Never
`dialog.danger('This cannot be undone')` for a record that can come back; never `frappe.client.delete` from
a page. `RecordPage` and `useRecordActs` use it. Guard `edit-delete.spec.ts`.

### `recordDeleteDoor`

`recordDeleteDoor(doctype) → DeleteDoor`: `plan`/`delete`/`restore` through `boilerplate.api.edit`
(only who deleted may restore, with their permissions), `deleteForGood` through `frappe.client.delete`.

### `askDelete`

`askDelete(question) → Promise<boolean>`: asks a non-null `DeleteQuestion` (confirm, or typed).

### `deleteQuestion`

`deleteQuestion(plan, count, title?, ask?) → null | confirm | typed`: the pure rule for when to ask.

### `CONFIRM_OVER`

100: more records than this are asked first.

---

## Drawing a control of your own: the pure core

Use these only when a page draws a control the kit has not (`@/kit/edit/<module>`).

### `pickerFormat`

`pickerFormat(formats?) → string`: the site's date format for every `DatePicker` and `FormControl
type="date"` (`:format="pickerFormat()"`, required by `edit-rules`). The one definition lives in
`kit/edit/values.ts`.

### `formatValue`

`formatValue(kind, value, options?) → string`: a number, money, percent, date, date-time, time or
duration as the site writes it (`ValueOptions`: `precision`, `currency`, `min`, `max`, `formats`,
`today`, `userZone`, `siteZone`). Never `toLocaleString` or `Intl.NumberFormat` in a page.

### `parseValue`

`parseValue(kind, text, options?) → { ok: true, value } | { ok: false, error }`: what a person typed, read
as the site writes it; empty is `null`, never 0; the error says what to write.

### `showValue`

`showValue(kind, value, options?)`: like `formatValue` but «—» for empty (`EMPTY`).

### `readOnlyText`

`readOnlyText(reason, now?) → string`: a `ReadOnly` reason (permission, cancelled, workflow, submitted,
locked, archived, level, once, rule, computed, fetched) in words. With `readOnlyFrom(raw)`.

### `sameValue`

`sameValue(a, b) → boolean`: equal as a field sees it (null, undefined and '' alike; objects by JSON). With `conflictMessage`.

### `saveLabel`

`saveLabel(state) → { text, action: 'undo' | 'retry' | null, actionLabel, tone: 'quiet' | 'busy' | 'ok' |
'warning' | 'error' }`: the indicator's words, for a surface that cannot use `SaveIndicator`.

### `initialSave`

`initialSave(mode?, readOnly?) → SaveState` and `saveReducer(state, event)`: a surface's save state
machine (`SaveStatus`: idle, dirty, pending, saving, saved, error, conflict, offline, readonly), for a door
of your own feeding a `SaveIndicator`.

### `refuseOffline`

`refuseOffline(words?) → boolean`: says the sentence and returns true when offline — a gesture, move,
delete or undo is refused at once. With `offlineUndoWords`. Never write your own offline check.

### `zoneHint`

`zoneHint(value, zones?) → string | null`: «11:30 Rome time» when the person's and the site's zones
differ.

### The rest of the pure core

| Module | What |
|---|---|
| `values.ts` | `kindOfField`, `inputModeOf`, `fieldParts`, `formatSiteNumber`, `editText`, `exampleOf`, `isEmpty`, `EMPTY` |
| `state.ts` | `SLOW_MS`, `UNDO_MS`, `LONG_MS`, `NO_ANSWER_MS`, `toSend`, `onLeave` |
| `conflict.ts` | `conflictValues`, `conflictOf`, `settle`, `keepMine`, `keepTheirs`, `whoChanged`, `mergeDraft` |
| `draft.ts` | `unsavedText`, `unsavedWords`, `copyKey`, `readCopy`, `movedCells`, `valueAt`, `withValueAt`, `changedFields`, `summaryOf` and the error-showing rules |
| `readOnly.ts` | `readOnlyFrom`, `firstReadOnly`, `ownReadOnly`, `readOnlyLink`, `READ_ONLY_KINDS`, `RECORD_KINDS` |
| `undo.ts` / `pageUndo.ts` | `createUndoStack`, `fieldStep`, `undoOutcome`, `UNDO_DEPTH` |
| `offline.ts` | `isOffline`, `offlineChangeWords`, `offlineUndoWords` |
| `zone.ts` | `sessionZones`, `zoneCity` |

---

## How the fields look (decision 0023)

The panel's fields are `EditField`s on the `panel` ground: gray boxes (`subtle`) at rest, a white box
with a border and the ring while typed in, a red border with the sentence in `ink-red-6` when the value is
not one, «—» while empty at rest (`kit/inputs/fieldStyles.ts`, `fields.css`; [SKILL.md](../SKILL.md) «How
fields look»). A value the person cannot change is text with its reason, aligned with the boxes' text.
Rows are as tall as a control, so a label stays level with its control when a sentence opens under it.
One way to change a value: the gray box itself. A body part edited in a dialog puts its one «Edit» on its
title (`#part-<key>-actions`) and shows its values as text; the editable title is never also a panel box.
Phone: 16 px boxes, choices in `ChoiceSheet`, «Field history» at the panel's foot, no icon per label.

## The body's parts: which piece

The body is the page's own (founding rule 16), built from the kit's pieces for what people do with that
kind of record — the best fit, never the first that works (founding rule 31; [kit-map.md](kit-map.md)):

| In the body, the person is… | Use | Not |
|---|---|---|
| following the steps of a process: who did what, what is next, what is late | `Timeline` (`/kit/display`) | stacked boxes or a hand-drawn list; `ActivityTimeline` |
| reading what happened to the record: comments and changes | the activity part (`ActivityTimeline`, `CommentComposer`) | `Timeline` |
| checking whether the record is in order, thing by thing, and until when | `ConditionGrid`, `ValidityBars` (decision 0046) | a table of ticks by hand |
| reading the record's files and documents | `{ show: 'files' }` (`RecordFiles`, decision 0034) | a page's own file list |
| reading or giving the record's signatures | `{ show: 'signatures' }` (`RecordSignatures`, 0035) | boxes drawn by the page |
| reading rows that belong to the record | `DataTable` (`defineTable`), `DataTable :lines` | `<table>` |
| reading a figure against its total, or the record's figures | `Meter`, `MeterGroup`, `KpiStrip` | a bar or a number drawn by hand |
| seeing who works on it | `UserChip`, `AvatarGroup`, `UserCard` | an avatar and a name laid out by hand |
| timing the work on it | `Timer` | a clock of one's own |

## Not built yet

The hover card on mentions in comments; a document's acts in the pane (page only); the pane following
the realtime; «who is typing»; `related` parts drawn by the kit (write them in `#part-<key>`). Do not
build them by hand in a page: say so and wait, or leave the part out.

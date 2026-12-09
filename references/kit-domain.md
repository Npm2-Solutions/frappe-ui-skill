# The domain pieces of the kit: files, documents, signatures, rules, paper, chat, planning

Paths, pieces, live pages and decisions are NPM2's boilerplate's ([npm2-frappe-boilerplate](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate)).

**Contents**
- [A record's files and documents](#a-records-files-and-documents)
- [Folders](#folders)
- [Document control](#document-control)
- [Pictures](#pictures)
- [The camera](#the-camera)
- [Signatures and the stamp](#signatures-and-the-stamp)
- [The rules' blocks](#the-rules-blocks)
- [Paper and numbers](#paper-and-numbers)
- [Work in the background](#work-in-the-background)
- [The assistant and its chat](#the-assistant-and-its-chat)
- [The scheduler](#the-scheduler)
- [The agenda](#the-agenda)
- [Dispatch rules on the client](#dispatch-rules-on-the-client)
- [Build plugins](#build-plugins)

How each domain piece works. Pick the piece in [kit-map.md](kit-map.md) first (founding rule 31). Print and numbering rules: [print.md](print.md#print-and-numbering-declare-never-build);
signature rules: [print.md](print.md#signatures-and-the-company-stamp); a record page's parts: [kit-record.md](kit-record.md).
Where this file and `frontend/src/kit/` differ, the code wins.

| Import | Pieces |
|---|---|
| `@/kit` | files, media, sign, rules, `PrintSheet`, `openPrint`, `SchemeBuilder`, tasks, `useCamera`, `ResourceTimeline` (async) with the scheduler's light helpers |
| `@/kit/chat` | every chat piece; never through `@/kit` (it carries marked, DOMPurify, highlight.js) |
| `@/kit/scheduler` | the scheduler whole, with `TimelineBlock`, `TimelineCell` |
| `@/kit/agenda/…` | the agenda's pieces, by path one file at a time (no barrel; only `DayStrip` is in `@/kit`, see [kit-display.md](kit-display.md#daystrip)) |
| by path | `kit/files/control/*`, `kit/files/control.ts`, `kit/files/{FolderTree,FolderPickDialog,DocumentGlance,NoFileForm}.vue`, `kit/files/documents.ts`, `kit/files/versionDrop.ts`, `kit/numbering/NumberHolder.vue`, `kit/print/print.ts`, `kit/tools/dispatch`, `kit/build/*` |

## A record's files and documents

Decisions [0034](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0034-file-e-documenti.md),
[0054](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0054-un-file-e-un-documento.md) (a file is a document),
[0055](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0055-un-solo-modo-di-aggiungere-un-file.md) (one «Add file» window). Server:
`boilerplate.api.attachments` (whoever reads the record sees its files) and `boilerplate.api.documents` (the register).

### `RecordFiles`

A record's files and documents wherever the record is shown: one table (the register's documents first), one «Add
file», drops anywhere on the page; a file dropped on a row is that document's next version. House style: a record's
files are this part, never a `FileUploader` or an `UploadField` (a form value). Not a gallery the page holds.

```ts
{ key: 'files', label: __('Documents'), show: 'files' }   // body part; also view, accept, door, doctype (a record in memory), quiet
```
```vue
<RecordFiles doctype="Boilerplate Note" :name="note.name" :title="note.title" @count="n = $event" />
```

Props: `doctype`, `name` (required), `title` (said where files drop), `door` (`serverFilesDoor()`; memory, a demo),
`view` (`'list'`; `'grid'`: `MediaGallery` tiles), `accept` (narrower than the site's), `phone`, `offline` (a demo's
network), `quiet` (none yet is one line, not the empty table; `body: 'auto'` sets it). Without a DocType and a door the
part is a plain list, no «Add file». **Event** `count(n)` for the part's title.

Rows: icon or thumbnail, name, who and when, size; documents add number, kind, state and open the row's window with
`DocumentGlance`; other files the `Lightbox`; `?file=<name>` opens one. Row ⋯: «What is it?…», «Upload a new version…»,
Rename (files), Unlink (linked), Delete (documents: trash 30 days; files: at once; both with Undo). With document
control on, `RecordSlots` sits above. **States:** loading, error with Retry, empty, read-only said once (submitted with
`protect_attached_files`, the limit reached), a file missing on disk, offline (a chosen file waits). Leaving with files
on their way asks first. **Phone:** «Add file» is a sheet (Camera · From the phone · From the documents · No file?).
**Must:** files are checked before leaving (size, types, `max_attachments`, `accept`) and again on the server; a
generated PDF reaches a record only through `npm2_core.printing.save_generated`. **Gotchas:** mounted beside `body:
'auto'` it is drawn twice; a `door` without `transport` cannot upload. **Live:** `/boilerplate/kit/record-files`.

### `useRecordFiles`

The calls behind `RecordFiles`, only to build a kit part; call it in setup (it joins the page's undo stack).
`useRecordFiles(doctype, name, { door?, offline? })` → `answer` (`files`, `documents`, `can`, `limits`), `state`,
`error`, `rows`, `media`, `count`, `pending`, `coming`, `refused`, `reload`, `add`, `retry`, `stop`, `rename`, `remove`,
`unlink`, `trashDocument`, `newVersion`, `put`… Acts answer `Promise<boolean>` and toast their own Undo.

### `AddFilesWindow`

«Add file»: the one window for every way a paper reaches a record or a folder — the computer, Recent, Documents (the
register), My files; «No file?» → `NoFileForm`. `RecordFiles` opens it; a page opens it only on the Documents page or
for a place or row it fills (`target`).

```vue
<AddFilesWindow v-model:open="adding" :record="{ doctype, name, title }" @files="upload" @changed="reload" />
```

Props: `v-model:open`, `record` (none on the Documents page), `folder`, `canAdd` (true), `canLink`, `canAsk`, `accept`,
`phone` (a sheet), `start` (`computer` · `recent` · `documents` · `mine` · `reference` · `request` · `no-file`), `target`
(`{ title, kind, take(document), one? }`: its kind first; `one`: choosing replaces, «Use it for «…»»). **Events**
`files(files)` (the caller uploads), `changed(words)` (linked or made). Ctrl/⌘+Enter adds. **Gotcha:** without
`@files` the computer's files are dropped in silence.

### `NoFileForm`

By path. «No file?» inside `AddFilesWindow` ([0050](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0050-documenti-e-allegati-una-voce.md)):
`reference` (title, issuer's code and revision, issuer, date, kind, where the original is) or `request` (who, by when, a
note; they are told and reminded). Props `kind` (required), `record`, `folder`, `phone`, `startKind`. **Event**
`made(row)`; exposed `submit()`, `busy`. The document is «Without file» or «Requested» until its file arrives.

### `DocumentGlance`

By path. A document's quick look in the row window, in two parts so the window draws the file beside what is said of
it. `part="file"` (the `side` part): a PDF's first page drawn by pdf.js (`PdfView`), a picture whole, ⤢ (the caller opens the
`Lightbox`) and ↓ Download, its name, kind and size; without a file the place to drop it; a file with no preview, its
icon. `part="about"`: with revision control the control line and the route of a revision in approval, the last version,
the linked records. Without `part`, both. The two parts ask the server once.

```ts
window: { size: '3xl', sections: [{ key: 'file', side: true }, { key: 'about' }, { key: 'facts', filled: true, columns }] }
```

```vue
<template #window-file="{ row }">
  <DocumentGlance part="file" :document="String(row.name)" :file-url="row.file_url" :file-name="row.file_name"
                  :file-size="row.file_size" :may-change="true" @look="lookLarger(row)"
                  @version="(f) => dropVersion(doc, f, undo, refresh)" />
</template>
<template #window-about="{ row }"><DocumentGlance part="about" :document="String(row.name)" /></template>
```

Props `part`, `document`, `fileUrl`, `fileName`, `fileSize`, `isImage`, `mayChange`. **Events** `look()` (the caller
opens the `Lightbox`, never a new tab), `version(file)` (the caller makes it, with Undo).

### File helpers

`serverFilesDoor()` (your own door has `list`, `transport`, `rename`, `remove`, `restore`), `chooseFiles(files, limits)`
(`{ accepted, refused }`, each refusal `type | size | count` with its sentence), `carriesFiles(dataTransfer)` (a drag
carries files: check before showing a drop overlay). By path `kit/files/documents`: `documentsApi` (the register's
calls), `STATUS_THEMES`, `chooseOne`, `kindFirst`, upload endpoints. By path `kit/files/versionDrop`: `dropVersion`
(«Version 3 of X · Undo»), `rowKeyUnder`, `dropIsElsewhere`. From `@/kit`: `HOME`, `ATTACHMENTS`, `fileIcon`,
`FILE_ICONS`, `formatBytes`, `pathCrumbs`, `parentFolder`, `nameProblem`, `stemLength`. **Must:** a file's icon class
comes from `FILE_ICONS`, never built at run time.

## Folders

### `FolderBrowser`

Frappe's `File` DocType as folders: tree, list or grid, crumbs, search, New folder, Upload (private or public), rename,
move (drag or «Move to…»), delete, a bar for the chosen ones. «My files» is it. Not the register (`FolderTree`).

```vue
<FolderBrowser v-model:folder="folder" v-model:view="view" :phone="isMobile" :hide="[ATTACHMENTS]"
               :can-upload="can('files.upload')" :can-manage="can('files.manage')" />
```

Props: `v-model:folder` (`'Home'`), `v-model:view` (`list` · `grid`), `root`, `folderRoute`, `phone` (one folder at a
time, no dragging), `canUpload`, `canManage`, `allowPublic` (all true), `hide`, `rootLabel`. Exposed `api`, `reload()`.
**Must:** `canUpload`/`canManage` only hide buttons; the server decides. **Gotcha:** Frappe v16 makes no thumbnails.
**Live:** `/boilerplate/kit/files`.

### `useFolder`

The calls of a folder browser, made by `FolderBrowser` itself; rarely right elsewhere. `useFolder({ root, hide })` →
`folder`, `query`, `sort` (`name | modified | size`), `items`, `total`, `more`, `loading`, `error`, `counts`, `load()`,
`loadMore()` (pages of 100), `open`, `subfolders`, `createFolder`, `rename`, `move`, `remove`, `jobs`, `upload(files, {
private, folder? })`, `clearJobs()`. Acts toast the result and answer `Promise<boolean>`.

### `FolderTree`

By path (`import FolderTreeNav from '@/kit/files/FolderTree.vue'`; `FolderTree` is also a type of `documents.ts`). The
Documents page's one tree: the register's views, the company's module and free folders, the records' folders (closed
ones behind «Show closed»). Free folders are made, renamed, moved and removed (empty only) by who organises; system and
record folders keep name and place.

```vue
<FolderTreeNav :current="folder" :view="view" :phone="isMobile" @open="openFolder" @view="openView" @changed="loadTree" />
```

Props `current`, `view`, `phone`. **Events** `open(node)` (`kind: system | free | record | area`, `record`, `closed`…),
`view(key)`, `changed()`. Exposed `reload()`, `node`, `under`, `answer` (the views' `conditions`, the list's `scope`).
A failed read is `ErrorState` with Retry. **Live:** `/documents`.

### `FolderPickDialog`

By path. A folder of the Documents tree chosen for something («Link in another folder»): the folders, names and order
of `FolderTree`, opened on the current folder, the refused ones gray with why (built on `TreeMoveDialog`). Not a flat
`Select` of folder names; not `FolderBrowser`'s folders.

```vue
<FolderPickDialog v-model:open="linking" :title="__('Link «{0}» in another folder', [doc.title])"
                  :confirm-label="__('Link here')" :current="doc.folder" :refuse="refuseLink" @pick="linkTo" />
```

Props: `v-model:open`, `title`, `confirmLabel` (required), `hint`, `current` («Here now», not a choice), `refuse`
(`(folder) => string | null`). **Event** `pick(folder, path)`. It reads the tree on open; a failed read toasts the
server's words; roots and closed records' folders are refused already. Pure part `kit/files/folderNodes.ts`, shared with
`FolderTree`: `folderLabel`, `folderMeta`, `folderPath`, `folderNodes`, `rootNodes`. **Gotcha:** `documents.ts` has
older `folderNodes`/`folderPath`; import from `folderNodes.ts`.

## Document control

Decisions [0056](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0056-i-documenti-che-un-record-chiede.md) and
[0057](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0057-il-controllo-dei-documenti.md), with the archive's additions of
[0069](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0069-il-documentale-per-l-archivio.md). All by path from `kit/files/control/` and
`kit/files/control.ts`. Levels (Settings › Documents): archive with versions, revision control, approval, document list
and transmittals. A **version** is a working file; a **revision** an issued version that never changes. **Must:** the
server gives each document's `control` and the `acts` the person may do now; the screen shows only those (in
`ACT_ORDER`) and never computes a state; the kit only colours a state's key (`REVISION_THEMES`, `ROW_THEMES`…).

### `useLevels`

`useLevels()` → readonly `levels` (`{ revision_control, approval, transmittals }`), `loaded`, `reload()`. Read once per
page load, all off until answered or on failure. **Gotcha:** module state; a change made elsewhere shows after `reload()`.

### `useDocumentControl`

A document's control on its page: levels, `control`, `history`, the acts as the record header declares them, the
windows they open. Call in setup; pass the handle to `DocumentControl` (without it mounted, acts open nothing).

```ts
const ctl = useDocumentControl(() => props.name, { changed: () => view.reload(true) })
const solid = solidActIndex(ctl.acts.value)   // the first act that moves the document on; -1 none
```

Returns `levels`, `control`, `history`, `failed`, `loading`, `on`, `pending`, `acts` (`{ key, label, icon, run }`), the
window flags `issuing`, `receiving`, `approving`, `sendingFor`, `load()`, `changed(sentence?)`, `cancel(revision, code,
inApproval)`.

### `DocumentControl`

A document's control on its page: where it is, what was sent back and why, what «always the latest» downloads, its
revisions, and the windows of its acts (`IssueDialog`, `ReceiveDialog`, `ApproveDialog`, `TransmittalDialog`). The acts
are the page's header; the approval is `ApprovalTimeline`.

```vue
<template #part-control><DocumentControl :handle="ctl" :title="doc.title" show="part" /></template>
<DocumentControl :handle="ctl" :title="doc.title" show="dialogs" />   <!-- always mounted beside the page -->
```

Props `handle` (required), `title`, `show`: `'all'` (default: part and windows), `'part'` (the part alone, no windows,
no status line, no phone timeline: for a part inside a tab), `'dialogs'` (the windows alone, so the header's acts open
them from any tab). «Cancel the revision…» sits only on the row the server's `cancel` act stands on
(`cancelTarget(control)`). **States:** `ErrorState` with Retry; a `ListSkeleton` until read (mount it only where
`control.regime === 'revisions'`); «To write» shows `WritingStart`. **Phone** (`'all'`): draws `ApprovalTimeline`
itself. **Live:** `pages/documents/DocumentPage.vue`.

### `ApprovalTimeline`

A document's approval as the kit's `Timeline`: sent by whom, the module's check, each step with signer, hands,
signatures, the step now with «n of m», due day and lateness, steps to come; or a revision sent back; or who approved
the revision in force. Its place is the record's side panel (`#panel-top`).

```vue
<template v-if="!isMobile && approvalTimeline(ctl.control.value)" #panel-top><ApprovalTimeline :control="ctl.control.value" /></template>
```

Prop `control`. **Gotcha:** guard the slot with `approvalTimeline(control)` (pure, `→ { title, code, events } | null`):
an empty `#panel-top` still opens the panel's space.

### `ApprovalRoute`

`@/kit/files/control/ApprovalRoute.vue`. A revision's approval route inside a window: the module's check, then each step
with who signs, hands, «n of m», who signed, the day or lateness; without `progress`, the route to come.

```vue
<ApprovalRoute :steps="approval.steps" :checks="approval.checks" progress />
```

Props `steps` (required; `name`, `signer`, `hands`, `days`; in progress `state: done | now | waiting`, `due`,
`late_days`, `signed`), `checks` (`{ label, module, ok, why }[]`), `progress`.

### `IssueDialog`

«Issue…»: a version becomes a revision (version, the code the kind's scheme proposes, purpose, in force from, what
changes). With approval on and a route, it is «Send for approval» with the check and the route. Opened by
`DocumentControl`. Props `document`, `title`; `v-model:open`; event `done(control, sentence)`. A `FormDialog`.
**Must** (0069): the day in force starts empty, with the server's `proposed_valid_from` under it as a
[`ProposedValue`](kit-forms.md#proposedvalue); a day before today only when the form says `may_backdate` (who brings in
the archive): the revision is recorded issued as it was, without route, checks or extra signers («Record the revision»).
A kind with `validity` gives the revision its own valid from / until.

### `ReceiveDialog`

«New revision arrived…» for a document we receive: file (or only the reference), the sender's code, date, arrival day
and, for a kind with a validity, the revision's (0069 §2); the one before is superseded. Props `document`, `title`,
`inForce?`, `validity?`, `proposed?`, `mayBackdate?`; `v-model:open`; event `done(sentence)`. **Must** (0069 §6): the
arrival day starts empty and required, with the Control's `proposed_arrived_on` (today) under it as a
[`ProposedValue`](kit-forms.md#proposedvalue); a day before today only when the Control says `may_backdate` (who brings
in the archive), a day to come never: the window says so before the server refuses.

### `ApproveDialog`

Signing a revision in approval: beside the one in force, what changes, who prepared it, the route; «Sign», or «Approve
and issue» on the last hand with an in-force day. Props `title`, `approval`, `pending`, `inForce`; `v-model:open`; event `done`.

### `RouteDialog`

A kind's approval route (Settings › Documents › Kinds): steps with name, who signs (anyone else, a role, chosen people
as a [`PeoplePick`](kit-lists.md#peoplepick)), hands, days; the module's check first; steps move with arrow buttons.
Prop `kind`; `v-model:open`; event `saved(kind)`. Pure: `kindSteps(raw)`, `movedStep(steps, i, ±1)`. **Live:**
`settings/panels/DocumentsPanel.vue`.

### `RecordSlots`

The documents a record asks for, above its «Documents» part: «3 of 4 required documents», a row per place (empty with
«Add…», filled with its document line, many). The row ⋯ chooses what a place follows: the latest, the last the client
approved (transmittals on), or «Stay on this one» (`pinTarget(doc)`). `RecordFiles` draws it. Props `doctype`, `name`,
`phone`, `canAdd`; event `add(slot)`; exposed `reload()`. States: `missing` gray, `filled` green, `file_missing` amber,
`requested` blue. A filled row says `slotDocLine(doc)` (the server's control line, never recomposed). Following and
pinning only where the place gives `acts: ['follow']` (`mayChangePlace`).

### `RecordDocumentList`

A record's document list (the job's VDRL): one row per required document — maker, to the client, revision, state (the
server's), last sending, by when, late and whose — as a table, a board by state (cards never move) or a calendar by due
day; «Add a row…», «From the record's places», «Create…» for a row without its document, «Send to the client…» for issued
revisions not sent. Dates are optional, written at once; «Remove from the list» goes at once with Undo. «Export…»
(`ExportListDialog`) and «From the record's places» (`SlotsDialog`) sit in its head; the other numbers of a row's document
are a column (0069 §3).

```vue
<RecordDocumentList :doctype="rec.doctype" :name="rec.name" :title="rec.title" @transmittal="tab = 'transmittals'" />
```

Props `doctype`, `name`, `title?`; event `transmittal()`; exposed `reload()`. Drawn with `DataTable`.

### `AddRowDialog`

«Add a row…»: the document required, kind, who makes it, to the client, who prepares it, the dates (an empty date is
«no deadline», never late). Props `doctype`, `name`, `slots`, `proposals` (the list's, by kind); `v-model:open`; event
`added(row)`. **Must** (0069 §6): who makes it and to the client start empty, the kind's proposal under each as a
`ProposedValue`; the server refuses them empty.

### `SlotsDialog`

«From the record's places»: a row of the list for each place without one, each with what the server proposes from the
place's kind (`slots_left`); «Use these» writes every proposal in one press, any can be chosen otherwise; «Add the
rows» sends them as confirmed (`addFromSlots`). Props `doctype`, `name`, `slots` (`SlotLeft[]`); `v-model:open`; event
`added(list)`.

### `ExportListDialog`

«Export…» of a record's document list (0069 §4): the name (the file's and the paper's title), PDF on the company's paper
(the core's printing) or Excel, the columns (the list's `columns`, the default ones ticked). The server makes the file
as a background task run at once, keeps it for the person and the window downloads it. Props `doctype`, `name`, `title?`,
`columns`; `v-model:open`.

### `OtherNumbersDialog`, `VersionDayDialog`, `RevisionValidityDialog`

By path from `kit/files/` (0069 §1, §2 and §3), on the document's page. `OtherNumbersDialog`: «Other numbers…», the
numbers others gave the document (end user, EPC, supplier…), each with who gave it (the server's `givers`) and, optional,
which company (a `Party`: the page, the list and the paper then say its name), saved together; a row left half empty is
refused with why. Props `document`, `title`, `numbers`, `givers`; event `saved(row)`.
`VersionDayDialog`: «Day it happened…» of a version brought in, offered only when the page says `may_backdate`; empty, it
happened the day it was uploaded; the server keeps the chain of the days. Props `document`, `version`; event `saved(row)`.
`RevisionValidityDialog` (`kit/files/control/`): «Change the validity…» on a revision's row in `DocumentControl`, an
older revision's too (`revision_validity`), mounted with the part's windows through the handle's `validityOf`; event
`saved(control)`. All `v-model:open`, all `FormDialog`s through `useDraft`. How long a document is kept (`glance`'s
`kept`) shows under its kind on the page.

### `TransmittalDialog`

«Send to the client…»: a numbered transmittal of issued revisions not yet sent, to the record's client and contact,
answer expected by, a note. Nothing goes out by itself. Props `doctype`, `name`, `documents?`; `v-model:open`; event
`made(t)`.

### `RecordTransmittals`

A record's transmittals, newest first, the one act each state asks in its row: «Mark as sent…» (`MarkSentDialog`),
«Register the answer…» (`AnswerDialog`); the letter's PDF and «Discard» (never sent) in ⋯. Made from the document list,
never here. Props `doctype`, `name`; exposed `reload()`; `ErrorState` with Retry.

### `MarkSentDialog`

«Mark as sent…»: the system sends no e-mail; the day and channel are written here. A sent transmittal never changes.
Prop `transmittal`; `v-model:open`; event `sent(t)`. **Must** (0069 §6): the day starts empty and required, with the
transmittal's `proposed_sent_on` (today) as a `ProposedValue`; a day before today only with its `may_backdate`, a day to
come never.

### `AnswerDialog`

«Register the answer…»: per line the client's return code and comments, two optional files (their commented copy, proof
of the answer) uploaded at once (`answerFileUrl`), who answered, the channel (`channelOptions()`), the day; a
`FormSkeleton` while it loads. Prop `transmittal`; `v-model:open`; event `answered(t)`. **Must** (0069 §6): the day
starts empty, required once a line has its code, with the transmittal's `proposed_answered_on` (today) as a
`ProposedValue`; a day before today only with its `may_backdate`, a day to come never. The three windows share
`control/factDay.ts` (`proposedDayWords`, `factDayError`).

### `DocumentTodos`

What a person has to do on documents, on Home, latest first: write, sign, what came back; for the controller issue,
send, remind. Nothing at all when there is nothing or control is off.

```vue
<DocumentTodos v-if="moduleOn('documents') && may('documents.read')" :phone="isPhone" :limit="5" />
```

Props `phone`, `limit` (0: all; else «And N more.»). Exposed `reload()`, `count()`. **Live:** `pages/Home.vue`.

### `WritingStart`

A placeholder «To write»: the draft is born in its module from a template, or a module record already written is
linked. Props `document`, `mayWrite`; event `started()`. `DocumentControl` draws it for `state === 'to_write'`.

### `ModuleDocumentBar`

The top of a module's record that **is** a document (an ITP): its state, the acts the state asks, and «Is this the plan
the list requires?» when the job's list has a matching row. Mounts `DocumentControl` with its own
`useDocumentControl`. Props `doctype`, `name`, `title` (required). **Live:** `pages/notes/NoteDetail.vue`.

### `ControlBadge`

A control state: the server's word, coloured by its key from the map you name; heard «State: …». House style: never a
`Badge` whose theme the page computes.

```vue
<ControlBadge :label="rev.state_label" :state="rev.state" :themes="REVISION_THEMES" />
```

### `LateBadge`

Late, and whose: «ours · 2 d» red, «client · 13 d» amber; heard «Late on our side by 2 days». Prop `late: { whose:
'ours' | 'client'; days } | null`; nothing without a deadline. The words are `lateWords(late)` (`kit/files/control/lateWords.ts`:
`{ short, heard, tone }`, or `null`): a list's «Late» column takes `short`, its row tone `{ tone, label: heard }`; never
write them again.

### Control API

`import { controlApi, REVISION_THEMES, routeLine } from '@/kit/files/control'`: the calls of the documents' API. Every
product has `boilerplate.api.documents` (levels, slots, fillSlot, follow, tree, linkToFolder); the module
`document_control`, when the product took it (`--with document_control`), adds `boilerplate.api.document_control`
(control, history, issue, sign, sendBack, documentList, transmittals, markSent, registerAnswer, todos, startDraft…). Pure: `receiveUrl`,
`answerFileUrl`, `themesByWord`, `latestFirst`, `ACT_ORDER`, `orderedActs`, `signerWords`, `routeLine` («Review →
Approval»), `solidActIndex`.

## Pictures

### `MediaGallery`

Pictures (and PDFs, videos) as tiles; a press opens the `Lightbox` across the rest; optional choice and a tile menu. Not
a list's grid mode, not a record's files (`RecordFiles view: 'grid'` draws this).

```vue
<MediaGallery v-model:selection="chosen" :items="photos" selectable :label="__('Photos of the job')" :actions="actionsOf" />
```

Props: `items` (required; `{ key, url, thumbnail?, name, caption?, kind?, width?, height?, size? }`), `ratio`
(`square` · `natural`), `label` («Pictures»), `loading`, `emptyText`, `selectable` (`v-model:selection` holds keys),
`actions` (`(item) => { key, label, icon?, theme?, run }[]`), `names` (true), `lightbox` (true; false: `@open` handles
it), `phone`. **Events** `open(index, item)`, `tile-pointerdown`. Exposed `focusItem`, `openItem`. One Tab stop, arrows
move, Enter opens, Space ticks. **Gotcha:** `key` must be unique and stable. **Live:** `/boilerplate/kit/gallery`.

### `Lightbox`

One picture, PDF or video large over the page, the rest of its set a key away; always dark.

```vue
<Lightbox v-model:open="open" v-model:index="index" :items="items" :return-focus="(i) => tiles[i]" />
```

A PDF's pages are drawn by pdf.js (`PdfView`), scrolled up and down; one that cannot be read says so with «Open the
original». Never show a PDF in an `iframe` yourself: Android's browser shows nothing there.

Props `items` (required), `returnFocus`. Draws name, «3 of 12», caption, Download, «Open the original». Keys ← → (wrap),
Home/End, Esc, `0` fit, `1` 100 %, `+` `−`; pinch and Ctrl+wheel zoom (0.1–8), swipe turns.

### `useAttachments`

A record's files as `MediaItem`s for a gallery, read once. Not the record's files part (`RecordFiles` reads its own).

```ts
const photos = useAttachments(() => 'Boilerplate Job', () => job.name, { images: true })
```

Returns `items`, `loading`, `error`, `reload()`; reloads when the name changes. `fileToMedia(row)` converts one row.
Pure media helpers (`mediaKind`, `wrapIndex`, `clampZoom`, `fitScale`, `clampPan`, `swipeDirection`) serve the
`Lightbox`.

## The camera

### `useCamera`

The camera's one way inside a piece that needs it (`SignatureAdopt`, `QrScanner`). Not a photo for a record:
`RecordFiles` uses the browser's `capture="environment"`.

```ts
const camera = useCamera(video, { facing: 'environment', width: 1920 }); await camera.start(); camera.capture()
```

Returns `state` (`idle | starting | live | denied | no-camera | insecure | error`), `notice` (in words), `available`,
`torch`, `torchable`, `start`, `stop`, `capture` (null before `live`), `setTorch`. Stops on unmount. **Gotchas:** plain
http is `insecure` (offer the upload); the `<video>` needs `playsinline muted`.

## Signatures and the stamp

Decision [0035](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0035-firme-e-timbro.md); rules in [print.md](print.md#signatures-and-the-company-stamp). All in `@/kit`; server `boilerplate.api.signatures`.

### `RecordSignatures`

Signing a record and seeing who signed: the boxes its kind declares with state and the act the person may do, «n of m
signed», the lock once all are signed, earlier signatures, the issue line ([0036](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0036-verifica-pubblica.md)).
Not a drawn-signature field in a form (`SignaturePad`).

```ts
{ key: 'signatures', label: __('Signatures'), show: 'signatures', doctype: 'Boilerplate Job', subject: (row) => … }
```

Props `doctype`, `name` (required), `title`. **Event** `changed(state)` (`boxes`, `locked`, `signed`, `total`…). Per
box a badge (signed green, stale amber), «Sign…» / «Sign again…», ⋯ «Withdraw…» (a reason of 5+ characters); a rules
block opens `WaiverDialog`. **Gotchas:** `RecordPart` does not wire `@changed` (mount it yourself to reload after a
signature); the signature is the image set in Settings, never a pen on the spot. **Live:** `pages/dispatch/JobPane.vue`.

### `useRecordSignatures`

The calls behind `RecordSignatures`, for kit pieces only: `useRecordSignatures(doctype, name)` → `data`, `loading`,
`error`, `load()`, `sign(box, password?)`, `signArgs`, `withdraw(box, reason)`.

### `SignDialog`

The confirmation of a signature: the box as printed (a `PrintSheet`), the person's image, the password when asked,
«Sign». Props `box`, `title`, `askPassword`, `sign(password)` (throws the server's words); `v-model:open`. Without an
image, «Add the image» opens Settings. A `BottomSheet` on a phone.

### `SignatureAdopt`

Setting one's signature or the company stamp: scan through a guide, upload, or draw (signature only); the server checks
it (`CheckRules`) and the caller's `save` keeps it.

```vue
<SignatureAdopt v-model:open="adopting" kind="stamp" start="upload" :save="saveStamp" @saved="load" />
```

Props `kind` (`signature` 55×16 mm · `stamp` 45×25 mm), `start` (`scan | upload | draw`), `save(token, source)`
(required). Event `saved()`. Upload up to 10 MB; camera states lead to the upload. **Live:**
`settings/panels/SignaturePanel.vue`.

### `SignatureFrame`

Internal to `SignatureAdopt` (the guard's INTERNAL list): the camera or a photo under the guide with a hint (`dark`,
`empty`, `edge`, `far`, `ready`). Props `kind`, `src?`, `live?`; event `hint`; exposed `{ video, part }`.

### `CheckRules`

Internal to `SignatureAdopt`: the server's check, one line per rule with its icon (`ok`, `fixed`, `note`, `refused`).
Prop `rules: CheckRule[]`. Helpers from `@/kit`: `boxStateText`, `boxTheme`, `checkImage`, `GUIDE`, `liveHint`…

## The rules' blocks

Decision [0028](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0028-regole-e-norme-condivise.md): a module's rules may stop an act (Off,
Warning, Warning with reason, Block with reason, External block). The server answers 417 with `npm2_blocked`; the
screen asks a reason for each block the person may waive and sends the act again. `LevelBadge`: kit-display.md.

**Which it is.** The company's number a check compares with (a grace in minutes, a minimum thickness) is a `Setting` the
check reads ([settings.md](settings.md)); whether a failed check warns, asks a reason or stops is the **rule's level**,
which the company picks in Settings › Controls — never a setting of its own. Who may do a job that day (active, present,
the function, the courses the work asks, a world's qualification) is the core's `readiness`: **reuse it**, never a rule of
the product that checks a course again.

### On the server: a module's rule

```python
# <app>/<key>/rules.py, or <app>/<key>/bridges/<other>.py when the rule needs two modules (modules.md §4)
from npm2_core.rules import BLOCK, Rule, apply_waivers, check, raise_if_blocked, summarize

CODE = "workshop.mechanic_qualified"
RULES = (Rule(CODE, "Mechanic qualified for the job", "The mechanic holds what the job type asks, on the planned day.",
              module="workshop", topic="people", acts=("workshop.assign",), level=BLOCK, waiver_capability="rules.waive"),)
# hooks.py: npm2_rules = ["<app>.<key>.rules.RULES"]; the label and the description with their Italian

def outcomes_of(order) -> list:
    # every check of the act: the core's readiness (functions, courses) and the rule's own
    from npm2_core.registry.readiness import readiness
    if not order.mechanic: return []
    out = readiness(order.mechanic, "workshop.assign", order.planned_on, context=("Work Order", order.name),
                    courses=job_courses(order.job_type))      # the core checks the courses: no rule of ours for them
    out.append(check(CODE, None if not order.job_type else not ok(order), _("…words…"), key=order.name))
    return out                                                # check() is None when the module or the level is Off

@frappe.whitelist(methods=["POST"])
@require_capability("work_orders.write")
def assign(name: str, mechanic: str, reasons: str | None = None) -> dict:
    order = frappe.get_doc("Work Order", name); order.check_permission("write")
    order.mechanic = mechanic
    raise_if_blocked(apply_waivers(outcomes_of(order), reasons, "Work Order", name))  # 417 with what is left
    order.flags.rules_checked = True; order.save()
    return order.as_dict()

def validate(doc, method=None):        # doc_events: the same check for every other door (an import, the board)
    if doc.flags.rules_checked or not doc.has_value_changed("mechanic"): return
    raise_if_blocked(summarize(outcomes_of(doc)))                                   # no waiver here: refused in words
```

Levels: `OFF`, `WARN` («Warning»), `WARN_REASON` («Warning with reason»), `BLOCK` («Block with reason»), `EXTERNAL`
(«External block», only an outside party lifts it); `failed=None` is «not assessable» and counts as the level. An
`Outcome` has `stops`, `status` (`ok`, `warning`, `block`, `external`) and `key` (`<code>:<key>`, what a reason is sent
under). A waiver writes a `Rule Waiver`; `WaivedMark` shows it on the record. Test: the act blocked, then passed with a
reason, and refused to someone without `rules.waive`.

**On the page.** A field a rule may stop is not changed at once (`useRecordEdit` has no waiver: a plain save the rule
stops is refused with the rule's words): its change is an act, run with `useBlockedAct`. From a `FormDialog` (never a
dialog over a dialog): try the act from the form; on a block close the form, then `blocked.run(...)` opens
`WaiverDialog` alone and resends with the reasons (`kit/sign/RecordSignatures.vue` does exactly this).

### `useBlockedAct`

Runs an act the rules may stop: on a block it opens «Go ahead anyway» (`WaiverDialog`) and resends with the reasons.
Not a plain record save (it has no waiver).

```ts
const blocked = useBlockedAct()
const done = await blocked.run('api.reports.sign', { name }, { what: __('The signature') })
// template: <WaiverDialog :act="blocked" />
```

Returns `open`, `outcomes`, `run(method, args, { what })` → `{ ok, data | cancelled | error }`, `goOn(reasons)`,
`close()`. Option `send` (default `sendAct`). **Gotchas:** without a
`<WaiverDialog :act>` mounted, `run` waits forever; **Must:** a blockable method goes through `sendAct`, never
`call`/`useCall` (they drop `npm2_blocked`).

### `WaiverDialog`

«Go ahead anyway?»: each waivable block with its reason (at least 5 characters), the warnings, «Why?»; when nothing
may be waived, «Blocked by the controls», read-only, saying who can. Prop `act`. **Live:** `/boilerplate/kit` › Rules.

### `OutcomeList`

A check's outcomes, blocks first, each with level, source and «Why?»; with a `draft` each waivable block gets its reason
field. Props `outcomes`, `draft?`, `fieldOf?`, `size?`. Drawn by `WaiverDialog`; a page shows a dry run with it.

### `WaivedMark`

«Waived» on a record that went past a block: an amber badge; a press shows each rule, reason, who and when. Props
`doctype?` + `name?` (it reads them) or `waivers?`. Nothing without waivers. Helpers: `sendAct`, `MIN_REASON`,
`levelLabel`, `levelTheme`, `canGoOn`, `whoWaives`, `reasonsToSend`.

## Paper and numbers

**Must** ([print.md](print.md)): one engine (`npm2_core.printing`), the PDF from the server, never
`window.print()` or a Desk print format.

### `PrintSheet`

A printed page's preview: the server's HTML as paper scaled to its width, never above 100 %. Not a PDF viewer.

```vue
<PrintSheet :html="html" :loading="previewing" :error="previewError" :label="__('Preview of the print')" @retry="preview" />
```

Props `html` (required; null: skeleton), `label` (required), `paper` (`A4 | Letter`), `landscape`, `size` (`{ w, h }`
mm: a piece of its own size), `loading`, `error`. Event `retry()`. The frame is `sandbox=""`. **Live:**
`settings/panels/PrintPanel.vue`.

### Print calls

`openPrint(doctype, name)` opens the PDF (`printUrl(…, download?)`); on a record page declare `standard: { print: true }`
instead. By path `@/kit/print/print`: `openCheck`, `checkUrl`, `codeGroups` (the public check,
[0036](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0036-verifica-pubblica.md); `standard: { check: true }`). By path
`@/kit/numbering/revisions`: `withRevision(number, code, style)` for a preview (`'rev'`, `'dash'`, `'R'`).

### `SchemeBuilder`

How a DocType's records are numbered (Settings › Numbering): pieces in a row (text, code, year, yy, month, parent,
company, counter), the separator, and the server's preview.

```vue
<SchemeBuilder v-model:pieces="draft.pieces" v-model:separator="draft.separator" :doctype="current.doctype" @preview="(p) => (live = p)" />
```

Props `v-model:pieces`, `v-model:separator` (`-` `_` `.` or none), `doctype` (required), `variant`, `code`,
`parentLabel` (without it no «parent» piece), `disabled`. Event `preview(preview | null)`, 250 ms after a change. Pieces
move with ‹ › and go with × (no dragging); the counter stays. Pure rules: `kit/numbering/pieces.ts`.

### `NumberHolder`

By path. Under a number refused because it is taken: «Used by …» with a link to the record that holds it.

```vue
<NumberHolder doctype="Company Document" :name="name" :number="numberText" :refused="!!numberError" />
```

Props `doctype`, `name?` (this record, excluded), `number`, `refused`. Asks the server only when refused; the link keeps
the focus in the field. **Live:** `pages/documents/DocumentPage.vue`.

## Work in the background

Decision [0049](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0049-permessi-e-lavori-in-background.md) §3: a long job runs on the server
and the person follows it.

### `useTask`

`startTask(method, params)` posts the method and follows the task: a toast «Working…» with Stop, then success (Download
or «See the result»), failure or stopped; refusals toast and answer null. `useTask(name)` → a computed task kept live by
the socket: `status` (`Queued | Running | Done | Failed | Cancelled`), `done`, `total`, `message`, `error`, `result`. `cancelTask(name)`, `loadTask(name)` (a page opened after the start), `progressText(task)`.

```ts
const task = await startTask('api.reports.export', { filters }); if (task) started.value = task.name
```

### `TaskProgress`

A task followed on the page where it started: `JobProgress` with Stop, then Download (`result.file_url`) or «See the
result»; while mounted the toast steps aside. Props `task`, `unit?`; event `dismiss()`. **Live:** `/boilerplate/kit/tasks`.

## The assistant and its chat

Decision [0033](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0033-l-agente.md): the assistant asks before changing anything, stops at
the budget, knows only the record the page names. Import from `@/kit/chat`. Styles `kit/chat/chat.css` come with
`ChatPanel`, `ChatThread`, `ChatComposer`, `AiTextAssist`; a page built from smaller pieces imports it once. The pieces
marked «inside» are drawn by `ChatPanel` / `ChatThread` / `ChatAssistantMessage`: a page mounts them only when composing
its own chat (`pages/kit/ChatDemo.vue`).

### `useChat`

Drives a conversation over any transport.

```ts
const chat = useChat({ transport: frappeTransport(), onConversation: (id) => router.replace({ params: { chat: id } }) })
```

Options `transport` (required), `messages?`, `conversation?`, `onConversation?`, `onFinish?`, `onError?`. Returns
`messages`, `status` (`ready | submitted | streaming | error`), `error`, `conversation`, `busy`, `waiting` (a tool awaits
approval), `send(text, files?)`, `stop()`, `regenerate()`, `answer(toolId, approved, note?)`, `reset(next?, id?)`.
Reducers `applyChunk`, `messageText`, `pendingApproval`, `chatId`.

### `ChatPanel`

A whole chat: thread, greeting with starters, composer, the budget's word; an approval holds the composer; a used-up
budget replaces it with why. Not a record's comments (`ActivityTimeline`), not AI on a field (`AiTextAssist`).

```vue
<ChatPanel :chat="chat" :title="__('How can I help?')" :starters="starters" :upload="uploadAttachment" />
```

Props `chat` (required), `title`, `description`, `starters`, `placeholder`, `hint`, `assistant`, `accept` (`false`
hides the clip), `upload` (none: files stay local), `autofocus` (true). **Slots** `empty`, `actions({ message })`,
`tools`, `context`. **Live:** `/boilerplate/kit/chat`, `pages/assistant/AssistantPage.vue`.

### `ChatThread`

The messages in a `role="log"` that keeps to the bottom unless scrolled up. Props `messages`, `status`, `me?` (who «you»
are in a chat between people: an author name), `assistant?`, `workingLabel?`, `bottomInset` (0). Events
`suggestion(text)`, `regenerate()`, `answer(…)`; slots `empty`, `actions`; exposed `scrollToBottom()`,
`scrollToMessage(id)`.

### `ChatComposer`

A box that grows to 12 lines, files by clip, paste or drop; one button sends, stops or retries. `v-model`,
`v-model:files`; props `status`, `disabled`, `placeholder`, `accept`, `maxFiles` (5), `maxFileSize` (10 MB), `upload?`,
`autofocus` (false), `hint`. Events `submit(text, files)`, `stop()`, `retry()`; slot `tools`; exposed `focus()`,
`add(files)`. Enter sends, Shift/Ctrl/Alt+Enter new line, never while an input method composes.

### `ChatUserMessage`

Inside. The person's message, text and files, right-aligned. Props `message`, `mine` (true), `showAuthor` (false; true
in a chat of several people).

### `ChatAssistantMessage`

Inside. A reply: reasoning, tool steps, Markdown text, sources, suggestions, the error with Retry, copy and regenerate
on the last. Props `message`, `streaming`, `last`, `busy`, `assistant?`; events `regenerate()`, `answer(…)`; slot `actions`.

### `ChatMarkdown`

Inside. Markdown made safe (marked + DOMPurify), code highlighted, streamed by segments. Props `text?`, `segments?`,
`streaming?`. **Must:** never `v-html` a model's text yourself; helpers `renderMarkdown`, `markdownToText`, `textToHtml`.

### `ChatCodeBlock`

Inside. A fenced block of a reply: the kit's `CodeBlock` with the language as header and Copy. Props `code` (text, never
HTML), `lang`. Code outside a chat is `CodeBlock`.

### `ChatReasoning`

Inside. The model's reasoning folded under «Thought for 4 s», open while it streams. Props `text`, `state` (`streaming |
done`), `durationMs?`, `autoOpen` (true).

### `ChatToolStep`

Inside. One tool the assistant used: icon (`TOOL_ICONS`, written out for Tailwind), words, running / awaiting / done /
error / denied, input and output folded. Props `tool`, `interrupted?`.

### `ChatApproval`

Inside. «May I?» before the assistant changes something: Allow, Deny with an optional note. Props `tool`, `busy?`; event
`answer(approved, note?)`. While one waits, the composer waits.

### `ChatSources`

Inside. Where a reply's facts come from. Prop `sources` (`{ title, url?, route?, description?, guide? }[]`): an app page
is a router link, outside pages open a tab, a `guide` source is «Show me: …» and starts that guide (the assistant shows
the way, never does the acts).

### `ChatSuggestions`

Inside. Replies offered next, as chips; a click sends one. Props `suggestions` (translated), `disabled` (while a reply
comes); event `pick(text)`.

### `ChatAttachments`

Files of a message or of the composer: thumbnails or icons, name, size. Props `files`, `removable?`, `uploading?` (ids);
event `remove(file)`.

### `ChatStatusLine`

Inside. «Thinking…» before the first chunk, in a `role="status"` region. Prop `label` (default «Thinking…»). Not a long
job's progress (`JobProgress`).

### `ChatFeedback`

«Good reply» / «Bad reply» toggles under a reply; again clears. `v-model`: `'up' | 'down' | null`. It only holds the
choice: saving it is the page's. `aria-pressed`, group «Rate this reply».

### `ChatCopyButton`

Inside. Copies a message's text (not its HTML), a tick for a moment: `CopyButton` at the chat's size. Props `text`,
`label`. Copying elsewhere is `CopyButton` / `CopyableField`.

### `ChatSessionList`

The conversations, the active one marked, rename and remove in a row's menu. Props `sessions` (`{ id, title,
updatedAt? }[]`), `active`, `loading`; events `select(id)`, `rename(id, title)`, `remove(id)`. «New chat» is the
page's button; on a phone the page shows the list in a `BottomSheet`.

### `useAiText`

One instruction over a text, streamed: `useAiText(transport)` → `output`, `status`, `error`, `run(instruction, text)`,
`stop()`, `reset()`. Use an ephemeral transport: `frappeTransport({ ephemeral: true })`.

### `AiTextAssist`

«Ask AI» beside a long text field: improve, shorten, fix the spelling, summarise, translate (English, Italian), or a
free instruction; the result streams with Replace, Insert below, Try again, Discard. Show it only with `assistant.use`.

```vue
<AiTextAssist v-if="writable && can('assistant.use')" :text="contentText" :transport="aiTransport"
              @replace="(t) => save(textToHtml(t))" @insert="(t) => save(html + textToHtml(t))" />
```

Props `text` (plain), `transport`, `actions?`, `label`. Events `replace(text)`,
`insert(text)`.

### `frappeTransport`

The chat's transport (`@/kit/chat`; the uploads' `frappeTransport` is another, kit-forms.md): posts to
`api.assistant.send`, listens on the realtime event `boilerplate:assistant`, answers approvals and stops. Options
`send?`, `answer?`, `stop?`, `ephemeral?`, `idleTimeout?` (120 s), `connectTimeout?` (5 s), `source?`, `context?`.
`mockTransport(script, { delay? })` is for demos and tests, never a product page.
`uploadAttachment(file, opts)` uploads a chat file as a private `File` (pass it as `ChatPanel`'s `upload`);
`localAttachment` keeps one in the browser.

### `useAgentContext`

Tells the assistant which record the person is looking at: `useAgentContext(() => ({ doctype, name, title }))`.
`RecordPage` does it already; a page off the kit says it once. The latest wins; it goes with the component. Never the
screen's text: the server reads the record only if the person may.

## The scheduler

Decision [0019](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0019-dispatcher-v3.md): resources in rows under group headings, time across,
items placed by dragging or keys; the page judges every place.

### `ResourceTimeline`

Work for people or machines over days: a dispatch board. Day and 3 days are hours (nights folded); week and 2 weeks are
capacity cells (booked of open). Rows are virtual. Not one person's calendar, not a Gantt. From `@/kit` (async) or
`@/kit/scheduler`.

```vue
<ResourceTimeline :resources="technicians" :items="jobs" :days="days" :judge="judge" :handle="timeline"
                  :label="__('Technicians and their jobs')" @move="onMove" @open="(item) => openJob(item.id)" />
```

| Prop | Default | What |
|---|---|---|
| `resources`, `items`, `days` | required | rows `{ id, name, group?, hours? }`; items `{ id, resource (null: unassigned), start, end (ms), title, label, appearance? … }`; `zoomDays(zoom, anchor)` |
| `groups`, `bands` | `[]` | headings; spans behind items (absences, closed hours) |
| `zoom` | `'day'` | `3days \| week \| 2weeks` |
| `zone`, `window`, `step`, `density` | person's, from hours, 15, `normal` | |
| `v-model:hourWidth`, `v-model:selected`, `v-model:collapsed` | | |
| `judge` | null | `(place) => { refuse?, warnings?, notes? }`: a refusal puts the item back, in words |
| `dimmed` | null | why a row cannot take what is carried; `{ text, soft: true }` only dims |
| `slotPreview`, `loading`, `editable` (true), `now`, `label`, `corner`, `countText` | | |
| `handle` | null | `useTimelineHandle()` |
| `headerWidth` | 240; 136 under a 640 px box | |

**Events** `move`, `resize`, `place` (from outside), `slot` (a capacity cell), `refuse`, `open`, `open-day`,
`open-resource`, `gesture`. **Slots** `corner`, `empty`, `group-header`, `row-header`, `hover`. **Keyboard:** Space
lifts, ← → 15 min (Shift an hour), ↑ ↓ a row, Enter drops (Alt: a copy), Esc puts back. **Phone:** a 250 ms hold drags.
**Gotchas:** it writes nothing (an unapplied `move` snaps back); without `judge` every place is taken; the async
component's `ref` is empty until loaded (use the handle). **Live:** `/boilerplate/kit/scheduler`.

### `useTimelineHandle`

`useTimelineHandle()` → `{ gesture, dragExternal(event, item), scrollToNow(), scrollToResource(id), focusItem(id),
cancel() }`; pass it as `:handle`. A list beside the board drags its rows in with
`@pointerdown="timeline.dragExternal($event, { id, duration: 90, title, label })"`. Stop refreshing data while `gesture`.

### `TimelineBlock`

Internal (`@/kit/scheduler`): an item in hours, its words by width, travel, icons, accent. A page styles items through
`appearance` (`tone`, `dashed`, `edge`, `muted`, `icons`, `accent`, `lines`).

### `TimelineCell`

Internal: one resource's day at the week zooms, booked of open and a strip of the window (`capacityCell`). Helpers in
`@/kit`: `zoomDays`, `shiftAnchor`, `isHourZoom`, `windowFromHours`, `DEFAULT_WINDOW`, `ZOOM_DAYS`, `dimOf(reason)`.

## The agenda

Resources in columns, time running down. `AgendaMode` (kit-collection.md) is the list mode built on these; a page uses
them by hand only for a board of its own. By path, one file at a time: `@/kit/agenda/AgendaGrid.vue`, `AgendaBlock.vue`,
`AgendaMonth.vue`, `WhosePicker.vue`, `carry.ts`, `rules.ts`, `types.ts` (there is no barrel).

### `AgendaGrid`

The hours as a grid: columns are resources or days, greyed where they do not work, the load under each name, a now
line. A click on empty time makes one; a carried block shows the page's verdict; its lower edge resizes.

```vue
<AgendaGrid :columns="layout.columns" :content="layout.content" :judge="judge" @open="(item) => openRow(item.id)" @move="onMove" />
```

Props: `columns`, `content` (required), `groups`, `pxPerMinute` (1.6), `step` (15), `selected`, `editable` (true),
`week`, `now`, `ready` (false: skeleton), `fallback` (08–18), `judge` (`→ { blocks, warnings }`). **Events** `open`,
`create`, `move`, `resize`, `place`, `refuse`, `day`, `group`, `busy`; it writes nothing. **Phone:** no dragging.
**Live:** `/boilerplate/kit/agenda`.

### `AgendaBlock`

Drawn by `AgendaGrid`: one block, lines by height, look (tentative, confirmed, active, done, missed, cancelled), the
preview while carried. Never mounted by a page.

### `AgendaMonth`

A month: each day's entries as lines, «+3» when they do not fit, today ringed. Props `day`, `entries`, `today`,
`selected?`, `compact?`; events `day`, `open`.

### `WhosePicker`

Whose agenda: one, several or all, from a menu with avatars. `v-model` (`string[] | string`), props `options`, `single?`,
`heading`, `all`, `many(n)`, `empty?`.

### `startCarry`

`startCarry(event, what)` / `endCarry()` / `carried`: a row of a list beside the agenda carried onto the grid, which
emits `place` where it lands.

## Dispatch rules on the client

`@/kit/tools/dispatch`, pure (`tests/unit/dispatch.spec.ts`): the server's answers, so a board judges a drop before
asking (the server decides again). `workingSpans(hours, from, to, zone?)`, `shadesOf(hours, away, from, to)` (for
`bands`), `conflictsOf(span, plan, opts)` (`inactive`, `away`, `busy`, `hours`, `capacity`, `due`: what a `judge`
turns into a refusal or a warning), `freeSlots(plan, minutes, since, opts)` («Find a slot»), span algebra and
`dayLoad`.

## Build plugins

Wired in `frontend/vite.config.ts`; a product keeps them.

### `brandHead`

`brandHead()` replaces the tags between `<!-- brand:head -->` markers in `index.html` with Jinja over the boot's
`brand_head`, so the first paint has the company's name ([0043](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0043-i-due-marchi.md)).
Losing the markers fails the build.

### `datePickerLanguage`

`datePickerLanguage()` points frappe-ui 1.3's date pickers' month and weekday names, spoken days and «Today»/«Now» at
`kit/inputs/pickerWords.ts`, gives `DatePicker` / `DateRangePicker` the site's first day as `weekStart` default, and
teaches typed phrases Italian words («oggi», «domani», «4 maggio»). When a frappe-ui update moves a replaced text, the
build and `tests/unit/date-picker-language.spec.ts` fail, naming it. Never patch `node_modules` by hand.

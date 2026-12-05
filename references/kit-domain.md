# The domain pieces of the kit: files, documents, signatures, rules, paper, chat, planning

The depth behind [kit-map.md](kit-map.md) for the pieces that carry a domain of NPM2: a record's files and the
documents' register, folders, document control (decisions 0056, 0057), pictures and the camera, signatures and the
stamp, the rules' «Go ahead anyway», print and numbering, work in the background, the assistant and its chat, the
scheduler, the agenda, the dispatch rules and the two build plugins. Folders: `frontend/src/kit/{files, files/control,
media, sign, rules, print, numbering, tasks, chat, scheduler, agenda, tools, build}`.

Read the map first (founding rule 31): it says **which** piece fits what the person does. This file says **how** each
piece works: its import, a minimal and a fuller example, every prop, its events, slots and exposed methods, its
modes, the states it draws, the phone, the keyboard, the rules, where to see it live and what fails silently. It
does not repeat SKILL.md: the rules of a printed document and a number are in SKILL.md «Print and numbering in this
boilerplate» and [print.md](print.md); those of signatures in SKILL.md «Signatures and the company stamp»; a record
page's body parts in [kit-record.md](kit-record.md).

**Where a piece comes from.** Three barrels, and paths:

| Import | Pieces |
|---|---|
| `@/kit` | files (`kit/files/index.ts`), media, sign, rules (`export *`), `PrintSheet`, `openPrint`, `printUrl`, `SchemeBuilder`, `TaskProgress` and the task calls, `DayStrip`, `useCamera`, `ResourceTimeline` (async) with the scheduler's light helpers |
| `@/kit/chat` | every chat piece; never through `@/kit` (it carries marked, DOMPurify and highlight.js) |
| `@/kit/scheduler` | the scheduler again, with `TimelineBlock`, `TimelineCell` and the whole of `axis`/`layout`/`keyboard` |
| `@/kit/agenda` | the agenda's grid, block, month, pickers, carry and rules (not re-exported by `@/kit`, except `DayStrip`) |
| by path | everything in `kit/files/control/` and `kit/files/control.ts`, `kit/files/{FolderTree, FolderPath, DocumentGlance, NoFileForm}.vue`, `kit/files/documents.ts`, `kit/files/versionDrop.ts`, `kit/numbering/NumberHolder.vue`, `kit/numbering/{pieces,revisions}.ts`, `kit/print/print.ts` (`openCheck`, `checkUrl`, `codeGroups`), `kit/tools/dispatch`, `kit/build/*` |

Live routes are the catalogue's, under the app's base: `/boilerplate/kit/…` in the boilerplate (System Managers in
developer mode; `/kit` is the index).

## Index: purpose → pieces

| What the person is doing | Pieces | Section |
|---|---|---|
| adding files and documents to a record; the register's quick look | `RecordFiles`, `useRecordFiles`, `AddFilesWindow`, `NoFileForm`, `DocumentGlance`, `serverFilesDoor`, `chooseFiles`, `carriesFiles`, `documentsApi`, `dropVersion` | [A record's files and documents](#a-records-files-and-documents) |
| browsing folders, choosing one | `FolderBrowser`, `useFolder`, `FolderTree`, `FolderPickDialog`, `FolderPath`, the file helpers | [Folders](#folders) |
| controlling a document's revisions, approvals, the documents a record asks for, transmittals | `useLevels`, `useDocumentControl`, `DocumentControl`, `ApprovalTimeline`, `approvalTimeline`, `RouteProgress`, `IssueDialog`, `ReceiveDialog`, `ApproveDialog`, `RouteDialog`, `RecordSlots`, `RecordDocumentList`, `AddRowDialog`, `TransmittalDialog`, `RecordTransmittals`, `MarkSentDialog`, `AnswerDialog`, `DocumentTodos`, `WritingStart`, `ModuleDocumentBar`, `ControlBadge`, `LateBadge`, `controlApi` | [Document control](#document-control-decisions-0056-and-0057) |
| looking at pictures and documents | `MediaGallery`, `Lightbox`, `useAttachments`, `fileToMedia`, the media helpers | [Pictures](#pictures) |
| opening the camera | `useCamera` | [The camera](#the-camera) |
| signing a record; setting a signature or the stamp | `RecordSignatures`, `useRecordSignatures`, `SignDialog`, `SignatureAdopt`, `SignatureFrame`, `CheckRules`, the signature helpers | [Signatures and the stamp](#signatures-and-the-stamp) |
| going past a rule's block | `useBlockedAct`, `WaiverDialog`, `OutcomeList`, `WaivedMark`, `LevelBadge`, `sendAct`, the outcome helpers | [The rules' blocks](#the-rules-blocks) |
| printing, the public check, numbering | `PrintSheet`, `openPrint`, `printUrl`, `openCheck`, `SchemeBuilder`, `NumberHolder`, `withRevision` | [Paper and numbers](#paper-and-numbers) |
| following work in the background | `startTask`, `useTask`, `TaskProgress`, `cancelTask`, `loadTask` | [Work in the background](#work-in-the-background) |
| talking with the assistant; AI on a text field | `useChat`, `ChatPanel`, `ChatThread`, `ChatComposer`, `ChatUserMessage`, `ChatAssistantMessage`, `ChatMarkdown`, `ChatCodeBlock`, `ChatReasoning`, `ChatToolStep`, `ChatApproval`, `ChatSources`, `ChatSuggestions`, `ChatAttachments`, `ChatStatusLine`, `ChatFeedback`, `ChatCopyButton`, `ChatSessionList`, `useAiText`, `AiTextAssist`, `frappeTransport`, `mockTransport`, `useAgentContext`, `uploadAttachment` | [The assistant and its chat](#the-assistant-and-its-chat) |
| giving work to people or machines over time | `ResourceTimeline`, `useTimelineHandle`, `TimelineBlock`, `TimelineCell`, `zoomDays`, `shiftAnchor`, `dimOf` | [The scheduler](#the-scheduler) |
| an agenda: resources in columns, time running down; a week strip | `AgendaGrid`, `AgendaBlock`, `AgendaMonth`, `WhosePicker`, `TickFilters`, `startCarry`, `DayStrip` | [The agenda](#the-agenda) |
| a dispatch tool's rules on the client | `workingSpans`, `shadesOf`, `conflictsOf`, `freeSlots` and the rest | [Dispatch rules](#dispatch-rules-on-the-client) |
| the build | `brandHead`, `datePickerLanguage` | [Build plugins](#build-plugins) |

---

## A record's files and documents

Decisions 0034 (every record has its files), 0050, 0054 (a file is a document), 0055 (one «Add file» window, versions by
dropping, documents without a file). The server is `boilerplate.api.attachments` (a record's `File`s, read as Frappe's
form reads them: whoever reads the record sees every file on it) and `boilerplate.api.documents` (the register,
`npm2_core.documents`). With document control on (0057) the same part also shows the record's places (`RecordSlots`).

### `RecordFiles`

**For** a record's files and documents, wherever the record is shown: the body part `{ show: 'files' }` of a
`RecordPage` (put there by `body: 'auto'` on every DocType). One table: the register's documents of the record first
(born here or linked), then its files that are no document. One «Add file» (the window), drops anywhere on the record's
page, a file dropped on a row is that document's next version. **Not** a page's own list of a record's files, never a
`FileUploader` (frappe-ui) or an `UploadField` for a record's files (`UploadField` is a form field whose value is files);
not a gallery of pictures the page already holds (`AttachmentGrid`, `MediaGallery`).

**Import** `import { RecordFiles } from '@/kit'` — but on a record page declare the part instead:

```ts
// the declaration (defineRecord): the part draws RecordFiles
body: [
  { key: 'content', label: __('Content'), show: 'text', field: 'content' },
  { key: 'files', label: __('Documents'), show: 'files' },              // view: 'grid' for a record of photos, accept: 'image/*,.pdf'
]
// a record held in memory (its source names no DocType: a dispatch job drawn from the board's rows) names it on the part
{ key: 'files', label: __('Documents'), show: 'files', doctype: 'Dispatch Job' }
```

The part's own keys (`BodyPart` `show: 'files'`, `kit/record/types.ts`): `view`, `accept`, `door`, and `doctype` — the
DocType of a record in memory; the page's DocType wins when there is one (`RecordPart`: `doctype || part.doctype`). Without
either and without a `door`, the part is only the docinfo's attachments as a plain list («No files yet.»), no «Add
file».

```vue
<!-- outside a RecordPage (a pane, a dialog): the same part -->
<RecordFiles doctype="Boilerplate Note" :name="note.name" :title="note.title" @count="n = $event" />

<!-- a record of pictures, only images and PDFs, on a phone, with a door in memory (a demo) -->
<RecordFiles doctype="ToDo" :name="todo" :title="todoTitle" view="grid" accept="image/*,.pdf"
             :door="memoryDoor" :offline="simulateOffline" :phone="isMobile" @count="(n) => (count = n)" />
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `doctype` | `string` | required | the record's DocType |
| `name` | `string` | required | the record |
| `title` | `string` | `undefined` | said where files are dropped («Drop to attach to “…”») and in the window's title |
| `door` | `RecordFilesDoor` | the server's (`serverFilesDoor()`) | another way to the files: memory, the catalogue's Simulate strip |
| `view` | `'list' \| 'grid'` | `'list'` | a `DataTable`, or `MediaGallery` tiles for a record of pictures |
| `accept` | `string` | the site's (`limits.accept`) | the types this record takes, narrower than the site's |
| `phone` | `boolean` | `useIsMobile()` | phone layout |
| `offline` | `boolean` | `false` | the network gone, as a demo says it (the browser's state counts too) |

**Events** `count(n)`: documents plus other files, for the part's title («Documents 4»); emitted at once and on
every change. No slots, nothing exposed.

**What it draws.** Rows: the type's icon or thumbnail, name, who added it and when, size; a document row has its
number, kind, state. A click on a document opens the row's window with `DocumentGlance` (`#window-preview`); on a file
that is no document, the `Lightbox` (← → across the record's files). `?file=<name>` in the address opens that file
(from ⌘K). Row ⋯: «What is it?…», «Upload a new version…», «Open the page», Rename… (only a file that is no document),
Unlink (only a linked one), Delete (documents: the trash for 30 days, with Undo; files: at once, «Deleted photo.jpg ·
Undo» for 10 s, a step of the page's ↶), «Put in Documents» for a file of an area switched off (0054). Files on their
way are `UploadRow`s above the table (two at a time, progress, Stop, Retry, Take off). With document control on, the
record's places (`RecordSlots`) sit above the table and «Add…» on a place opens the same window turned to it; a file from
the computer for a place goes through the kit's upload queue too (`createUploadQueue`: its own `UploadRow`s, «Files on
their way», `data-slot-coming`), filed in the record's folder as the place's kind, then put in the place; once done the
rows go and «Added to the record’s places» is said.

**States.** Loading (skeleton rows), error (in the part, Retry), empty («No documents yet» with «Add file» when the
person may), read-only said once above the rows («You can look at the files, not add or remove them»; a submitted
record that protects its files, `protect_attached_files`; the record's limit reached), a file missing on disk said in
its row, a file that is a field's value said in its row (changed in its field), offline: a chosen file waits («Waiting
for the network») and goes when it is back; rename and delete refused at once, in words. Leaving the page with files on
their way asks first (`useUnsavedChanges`).

**Phone.** «Add file» opens a sheet: Camera (`capture="environment"`) · From the phone · From the documents · No file?;
the table is the `DataTable`'s phone rows.

**Keyboard and a11y.** The `DataTable`'s; the drop overlay is a picture, the button is the way. Every refusal is words.

**Rules.** Before a file leaves, it is checked against the site's size (`get_max_file_size`), the types this person may
send, the DocType's `max_attachments`, and `accept` (`chooseFiles`); refusals say why in their rows. The server checks
again: the record's write permission, the resource's capability, `files.upload`. A generated PDF reaches a record only
through `npm2_core.printing.save_generated` and then shows here like any other file.

**Live** `/boilerplate/kit/record-files` (a real ToDo of yours, with the Simulate strip: empty, no permission,
submitted, at its limit, a file gone; slow, failing, a 1 MB limit, PDF only, offline); the note's «Documents» part
(`pages/notes/NoteDetail.vue`); `/kit/doc/ToDo/<name>` for an unconfigured DocType.

**Gotchas.** A page that mounts `RecordFiles` next to `body: 'auto'` gets two parts. The count is emitted, not drawn:
a part's title needs `@count` (the record kit wires it). `view: 'grid'` still opens a document in the row's window only
in list view; in grid view tiles open the `Lightbox`. A `door` without `transport` cannot upload.

### `useRecordFiles`

**For** the calls behind `RecordFiles` (read through the door, the upload queue, what waits for the network, rename,
remove with Undo, the register's acts). A page beside the part does not need it; use it only to build a part of the
kit itself.

**Import** `import { useRecordFiles } from '@/kit'`

```ts
const files = useRecordFiles(() => 'Boilerplate Note', () => props.name)
files.add(chosen)            // checked first: refused files say why (files.refused)
await files.remove(row)      // at once, «Deleted photo.jpg · Undo»

const demo = useRecordFiles(() => doctype, () => name, { door: () => memoryDoor, offline: () => simulateOffline.value })
```

**Arguments** `doctype`, `name` (`MaybeRefOrGetter<string | null | undefined>`), `options.door`
(`MaybeRefOrGetter<RecordFilesDoor | undefined>`), `options.offline` (`MaybeRefOrGetter<boolean | undefined>`).

**Returns** `answer` (the server's `RecordFilesAnswer`: `files`, `documents`, `can { add, change, why, link, request,
put }`, `limits { max_size, accept, max_files, left }`, `private`), `state` (`'loading' | 'ready' | 'error'`), `error`,
`files`, `rows` (`FileTableRow[]`: documents first), `media` (`MediaItem[]` for the `Lightbox`), `count`, `pending`
(something has not reached the record), `offline()`, `coming` (`UploadItem[]` on their way), `comingWords`, `refused`
(`Refusal[]` of the last choice), `busy` (the file being renamed or removed), `documents`, `reload(quiet?)`,
`add(files, accept?)`, `takeAway(item)`, `retry(item)`, `stop(item)`, `rename(row, newName)`, `remove(row)`,
`unlink(doc)`, `trashDocument(doc)`, `renameDocument(doc, title)`, `describe(doc, kind | null)`, `newVersion(doc,
file)`, `put(file)`. Every act answers `Promise<boolean>` and toasts its own Undo. `DELETED_TOAST_MS` is 10 000.

**Gotchas.** It registers on the page's undo stack (`usePageUndo`): call it inside a component's setup.

### `AddFilesWindow`

**For** «Add file»: the one window, like the computer's «Open», for every way a paper reaches a record (or the open
folder of the Documents page): From the computer (drop area, «Browse…», several), Recent, Documents (the register's
folders, path and search), My files; «No file?» → «Only the reference» / «Ask someone» (`NoFileForm`) in the same window,
with «Back». The computer's files go back to the caller (`files`), which uploads them; documents of the register are
linked; my files become the record's. **Not** a second upload button: `RecordFiles` opens it; a page opens it only on
the Documents page («Upload documents») or for a place/row it fills (`target`).

**Import** `import { AddFilesWindow } from '@/kit'`

```vue
<AddFilesWindow v-model:open="adding" :record="{ doctype, name, title }" @files="upload" @changed="reload" />

<!-- the Documents page: only the computer and My files, into the open folder -->
<AddFilesWindow v-model:open="adding" :folder="folder" :can-ask="may('documents.create')" :phone="isMobile"
                @files="uploadToFolder" @changed="(words) => { toast.success(words); list.refresh() }" />

<!-- turned to a record's place (decision 0056 §3): its kind chosen; a register document is taken by it -->
<AddFilesWindow v-model:open="adding" :record="{ doctype, name, title }" can-link can-ask
                :target="{ title: slot.title, kind: slot.kind, take: (doc) => controlApi.fillSlot(doctype, name, slot.key, doc) }"
                @files="(files) => uploadToSlot(slot, files)" @changed="added" />
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `open` (`v-model:open`) | `boolean` | `false` | shown |
| `record` | `{ doctype, name, title? } \| null` | `null` | the record the files are for; none on the Documents page (no «Recent», no «Documents» source then) |
| `folder` | `string \| null` | `null` | the Documents page's open folder |
| `canAdd` | `boolean` | `true` | files may be added (the record's write, its room) |
| `canLink` | `boolean` | `false` | the register's documents may be linked to the record |
| `canAsk` | `boolean` | `false` | a document without its file may be made (reference, request) |
| `accept` | `string` | `undefined` | the types the record takes |
| `phone` | `boolean` | `false` | a sheet, one source at a time |
| `start` | `'computer' \| 'recent' \| 'documents' \| 'mine' \| 'reference' \| 'request' \| 'no-file'` | `'computer'` | where it opens (the phone's own sheet opens it at a source) |
| `target` | `{ title, kind, take(document), one? } \| null` | `null` | what it fills: a record's place, a document list's row; the window is turned to it, the documents of `kind` first (`kindFirst`); `one`: it takes one document (a list's row) — choosing one replaces the other (`chooseOne`), the button «Use it for «…»» / «Choose its document», never «Add 3» |

**Events** `files(files: File[])` (the computer's files: the caller uploads them, asking «new version or new
document?» for a name it has), `changed(words: string)` (something else was added: linked, given, made; the words for
the toast). No slots.

**States.** Each source loads, is empty or fails in its own pane; a document the record already has is ticked and gray;
choices persist across sources; the foot says «Add 3». **Keys** Ctrl/⌘+Enter adds (or makes, in «No file?»); `/` focuses
the search. **Phone** a bottom sheet, one source at a time.

**Live** a record's «Add file» at `/boilerplate/kit/record-files`; «Upload documents» on `/documents`
(`pages/documents/DocumentsPage.vue`). **Gotchas.** It never uploads the computer's files itself: without `@files` they
are dropped in silence.

### `NoFileForm`

**For** «No file?» inside `AddFilesWindow` (decision 0055 §3): a document that waits for its file. `reference` — «Only
the reference»: title, the issuer's code and revision, issuer, issue date, kind, link, where the original is (a standard,
a customer's specification, a paper original); `request` — «Ask someone» (0050 §3): who, by when, a note; they are told
and reminded. **Not** mounted by a page: the window draws it. By path: `kit/files/NoFileForm.vue`.

```vue
<NoFileForm ref="form" kind="reference" :record="{ doctype, name }" @made="done" />
<!-- the window's button: form.value.submit(); form.value.busy while it saves -->
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `kind` | `'reference' \| 'request'` | required | which form |
| `record` | `{ doctype, name } \| null` | `null` | from a record: the record's, linked to it, in its area's folder |
| `folder` | `string \| null` | `null` | from the Documents page: the open folder |
| `phone` | `boolean` | `false` | phone sizes |
| `startKind` | `string \| null` | `null` | the kind it starts with (a record's place says it) |

**Events** `made(row: DocumentRow)`. **Exposed** `submit()`, `busy` (computed). The document is «Without file»
(gray) or «Requested» (blue) until its file arrives, then that file is version 1.

### `DocumentGlance`

**For** the top of a document's quick look, the row window's `#window-preview` part (decision 0055 §4): its file small
(a picture, the first page of a PDF; a press opens the `Lightbox` larger) or, without a file, the place to drop it; its
last version, who and when; the records it is linked to. With revision control on, its control line first («Rev. A in
force · v5 in progress») and the route of a revision in approval (`RouteProgress`). Opening it puts the document among
the person's recent ones (`documents.seen`). **Not** the document's page (`/documents/:name`), not a `Lightbox`. By
path: `kit/files/DocumentGlance.vue`.

```vue
<!-- the Documents page: defineCollection({ window, peek: ['table'] }) gives the window; this fills its top -->
<template #window-preview="{ row }">
  <DocumentGlance :document="String(row.name)" :file-url="row.file_url || null" :file-name="row.file_name || null"
                  :is-image="/\.(png|jpe?g|gif|webp|svg|avif|bmp)$/i.test(String(row.file_name || ''))"
                  :may-change="true" @look="openFile(row.file_url)"
                  @version="(f) => dropVersion({ name: String(row.name), title: String(row.title) }, f, undo, () => list.refresh())" />
</template>
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `document` | `string \| null` | `null` | the document; none for a record's file that is no document |
| `fileUrl` | `string \| null` | `null` | its file |
| `fileName` | `string \| null` | `null` | the file's name (its type from the extension) |
| `isImage` | `boolean` | `false` | draw the picture (else a PDF's first page, or the type's icon) |
| `mayChange` | `boolean` | `false` | may give it a new version (its file, for one without) |

**Events** `look()` (open it larger: the caller opens the `Lightbox`), `version(file: File)` (a file dropped on it: the
caller makes the next version, with Undo — `dropVersion`). **Live** `/documents` (a row's window), a record's
«Documents» part.

### `serverFilesDoor`

`serverFilesDoor(): RecordFilesDoor` — the server's door of `RecordFiles` (`boilerplate.api.attachments`: `files`,
`upload` through `frappeTransport`, `rename`, `remove`, `restore`). Write a door of your own with the same five members
(`list`, `transport`, `rename`, `remove`, `restore`) for memory or a demo; never call these endpoints from a page.

### `chooseFiles`

`chooseFiles(files, limits) → { accepted, refused }` — which chosen files go and which are refused, each `Refusal` with
`reason: 'type' | 'size' | 'count'` and its sentence. `limits` is the answer's `{ max_size, accept, max_files, left }`.
Pure: use it in a piece of your own that takes files for a record; the server checks again.

### `carriesFiles`

`carriesFiles(dataTransfer) → boolean` — a drag carries files from the computer (not a row moved inside the page). Use
it in `dragenter`/`dragover` before showing a drop overlay, or every row drag lights it.

### `documentsApi`

By path: `import { documentsApi, STATUS_THEMES, DOCUMENT_UPLOAD } from '@/kit/files/documents'`. The register's calls
(`boilerplate.api.documents`: tree, folders, picker, recent, seen, glance, request, add_reference, link/unlink, versions,
undo_version, register_file, kinds…) and its shapes (`DocumentRow`, `FolderTree`, `KindRow`, `DocumentGlance`,
`NextRevision`). `STATUS_THEMES` colours a document's status (all gray but «Expiring» amber and «Expired» red);
`referenceWords(row)` says a reference's code and revision; `folderPath`, `folderNodes`, `folderOptions`,
`subfolders`, `folderTotal` read a `FolderTree` (the register's older shape: the Documents tree's own, of 0057, are in
`kit/files/folderNodes.ts`, see [`FolderPickDialog`](#folderpickdialog)); `chooseOne(chosen, row)` (a place that takes
one document: choosing replaces, again clears) and `kindFirst(rows, kind)` (the kind a place asks for first) serve
`AddFilesWindow`'s `target`; upload endpoints `DOCUMENT_UPLOAD`, `VERSION_UPLOAD`,
`NEW_VERSION_UPLOAD`, `REQUEST_UPLOAD` and `versionUploadUrl(...)` go to `frappeTransport({ endpoint })`. Words are the
server's; the browser only picks a colour.

### `dropVersion`

By path: `import { dropVersion, dropIsElsewhere, rowKeyUnder } from '@/kit/files/versionDrop'`. A file dropped on a
document's row (or its `DocumentGlance`) is its next version, without questions, with «Version 3 of X · Undo» (a step
of the page's undo). `rowKeyUnder(event, within)` finds the row under a drop; `dropIsElsewhere(event)` says another
target took it. The Documents page uses all three; `RecordFiles` does it for a record.

---

## Folders

### `FolderBrowser`

**For** browsing Frappe's files as folders (the `File` DocType): the tree on the left, the folder as a list or a grid of
thumbnails, the path as crumbs, search, «New folder», «Upload ▾» (private or public, asked each time), rename, move
(drag onto a tree folder, a crumb or a folder row; or «Move to…»), delete with a confirmation that names the files, a
floating bar for the chosen ones. «My files» (`/documents/mine`) is it. **Not** the documents' register (the common
list on `Company Document` with `FolderTree`), not a record's files (`RecordFiles`).

**Import** `import { FolderBrowser } from '@/kit'`

```vue
<FolderBrowser v-model:folder="folder" v-model:view="view" :phone="isMobile"
               :can-upload="can('files.upload')" :can-manage="can('files.manage')" />

<!-- «My files»: its top named, Home › Attachments hidden (decision 0050 §1) -->
<FolderBrowser ref="browser" v-model:folder="folder" v-model:view="view" :phone="isMobile"
               root-label="My files" :hide="[ATTACHMENTS]" :allow-public="false"
               :folder-route="(f) => ({ name: 'MyFiles', query: { folder: f } })"
               :can-upload="can('files.upload')" :can-manage="can('files.manage')" />
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `folder` (`v-model:folder`) | `string` | `'Home'` | the open folder (put it in the address) |
| `view` (`v-model:view`) | `'list' \| 'grid'` | `'list'` | rows or thumbnails |
| `root` | `string` | `HOME` (`'Home'`) | the top of the tree |
| `folderRoute` | `(folder) => RouteLocationRaw` | this page with `?folder=` | the link of a folder (tree rows, crumbs, folder rows) |
| `phone` | `boolean` | `false` | one folder at a time |
| `canUpload` | `boolean` | `true` | show the upload acts (hides only: the server decides) |
| `canManage` | `boolean` | `true` | show new folder, rename, move, delete |
| `allowPublic` | `boolean` | `true` | offer public uploads (anyone with the link opens them) |
| `hide` | `readonly string[]` | `[]` | folders never shown, with all they hold (also in search and tree) |
| `rootLabel` | `string` | «Home» | what the top is called |

**Exposed** `api` (its `useFolder`), `reload()`. No events, no slots.

**States.** Loading skeleton, error with Retry, an empty folder, «Nothing matches “…”» for a search, an upload panel at
the bottom with each file's progress, the floating bar for the selection. **Phone.** One folder at a time: «‹ parent
folder», «+» for a new folder and uploads, «Select» for the check boxes, «…» opens an `ActionSheet`; no dragging.
**Keyboard.** Moving has «Move to…» (row menu, selection bar) besides the drag; each drag step is announced
(`useAnnouncer`). Images, PDFs and videos open in the `Lightbox`; Ctrl/⌘-click opens the original in a tab.

**Rules.** Frappe decides who sees what (a member: only the files they uploaded); `canUpload`/`canManage` only hide
buttons — wire them to `files.upload` / `files.manage`. Move and rename go through `boilerplate.api.files.move` /
`.rename` (all or nothing; a folder never into itself; Home and Attachments stay). A folder is deleted only empty; the
server says so.

**Live** `/boilerplate/kit/files` (`pages/kit/FilesDemo.vue`, the site's real files, `?folder=Home/Kit demo&view=grid`);
`pages/files/MyFilesPage.vue`. **Gotchas.** Frappe v16 makes no thumbnail on upload, so the grid loads the originals
lazily. A non-private folder is readable by anyone in v16: the move method checks write on the target, not read.

### `useFolder`

**For** the calls of a folder browser, all in one place. Only with `FolderBrowser` (it makes its own); use it for a
browser of your own over `File` — rarely right.

**Import** `import { useFolder } from '@/kit'`

```ts
const api = useFolder({ root: 'Home', hide: [ATTACHMENTS] })
api.folder.value = 'Home/Photos'; await api.load()
await api.upload(files, { private: true })
```

**Options** `root` (default `HOME`), `hide` (folders never shown). **Returns** `root`, `folder`, `query`, `sort`
(`'name' | 'modified' | 'size'`), `items` (`FileRow[]`), `total`, `more`, `loading`, `loadingMore`, `error`, `counts`
(items per folder), `load()`, `loadMore()` (pages of 100), `open(name)`, `countIn(names)`, `subfolders(parent)`,
`createFolder(name, parent?)`, `rename(file, name)`, `move(files, target)`, `remove(files)`, `jobs` (`UploadJob[]`),
`uploading`, `upload(files, { private, folder? })`, `clearJobs()`. Acts toast how many went through and the first
reason; they answer `Promise<boolean>`.

### `FolderTree`

**For** the Documents page's one tree (decision 0057 slice 7, as in Fabrication): on top the register's views (entry
page, made by the modules, the whole register, to sort, «My files»), then two roots — the company with its modules'
system folders (marked, «off» when the module is) and free folders, and the records with a folder of their own (closed
ones hidden until «Show closed»). Free folders are made, renamed, moved and removed (only empty) from their row's ⋯;
system folders and a record's folder keep their name and place (their lock is not drawn on every row: `lockQuiet`; the
reason is said when a move is tried; the views and «My files» are no folders, so they neither move nor take one). A
record's folder is called by its record's title, its number in the row's small words (`folderLabel`, `folderMeta` of
`kit/files/folderNodes.ts`, the same words as [`FolderPickDialog`](#folderpickdialog)). «New folder…» is offered to who
organises (`documents.organise`) anywhere, and to who writes documents (`documents.write`) inside a module's or a record's
folder; Rename, Move and Remove only on free folders, to who organises; «Remove» on a folder that is not empty says
««…» is not empty: move what is inside elsewhere first.» instead of asking. **Not** `FolderBrowser`'s tree (that is My
files); not a picker (`FolderPickDialog`). By path: `import FolderTreeNav from '@/kit/files/FolderTree.vue'` (the page renames it, as `FolderTree` is also a type in
`documents.ts`).

```vue
<FolderTreeNav ref="folderTree" :current="folder" :view="view" :phone="isMobile"
               @open="(node) => openFolder(node)" @view="(key) => openView(key)" @changed="loadTree" />
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `current` | `string \| null` | `null` | the open folder (its way is opened) |
| `view` | `string \| null` | `null` | the open view, when no folder (`home` by default) |
| `phone` | `boolean` | `false` | phone layout; on a phone the page shows it above the folder, folded under a button |

**Events** `open(node: TreeNode)` (a folder: `name`, `title`, `parent`, `root`, `kind: 'system' | 'free' | 'record' |
'area'`, `module`, `off`, `count`, `record`, `closed`, `read_only`, `fixed`), `view(key)`, `changed()` (a free folder
was made, renamed, moved or removed). **Exposed** `reload()`, `node(name)`, `under(name)` (the folder and every folder
below it), `answer` (the tree as read: the views' `conditions` in the list's syntax, which the page gives the list as its
[`scope`](kit-collection.md#definecollection); the folders, for their paths). Drawn by the kit's `TreeView` (its
keyboard: arrows, Enter, typeahead). **States** loading, and a tree that could not be read: `ErrorState` with Retry
(no fallback to the register's old folders any more). **Live** `/documents`.

### `FolderPickDialog`

**For** a folder of the Documents tree chosen for something — «Link «…» in another folder» on a document's page
(decision 0057 slice 7): the same folders, names and order as the page's tree (`FolderTree`), opened on the folder the
thing is in now, the folders it cannot go to gray with why beside them. Never a flat list of names: 37 «Received from
the client», one per job, are told apart only by where they are. It is the kit's tree picker (`TreeMoveDialog`, which it
mounts with `moving: []` and `rootLabel: false`) with the Documents tree in it. **Not** a flat `Select` of folders; not
Frappe's File folders («My files», `FolderBrowser`); not moving a free folder inside the tree (`FolderTree`'s own «Move
to…»).

**Import** by path, none is in a barrel:

```ts
import FolderPickDialog from '@/kit/files/FolderPickDialog.vue'
import type { TreeNode } from '@/kit/files/control'
const refuseLink = (f: TreeNode) => (appearsIn.value.has(f.name) ? __('It appears here already.') : null)
```

```vue
<FolderPickDialog v-model:open="linkingFolder" :title="__('Link «{0}» in another folder', [doc.title])"
                  :hint="__('The same document appears there too, without a copy; its own folder stays.')"
                  :confirm-label="__('Link here')" :current="doc.folder" :refuse="refuseLink"
                  @pick="(folder, path) => linkTo(folder, path)" />
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `open` (`v-model:open`) | `boolean` | `false` | the window; set it true and the tree is read first |
| `title` | `string` | required | the window's title: what is being placed, by its name |
| `hint` | `string` | «Choose the folder.» | the line under the title |
| `confirmLabel` | `string` | required | the solid button («Link here») |
| `current` | `string \| null` | `null` | the folder it is in now: opened, said «Here now», and not a choice |
| `refuse` | `(f: TreeNode) => string \| null` | — | why a folder cannot be chosen (it is there already); read-only folders are refused already |

**Event** `pick(folder: TreeNode, path: string)` — the folder (`name`, `title`, `kind`, `record`…) and its path in words
(`folderPath`: «The company › Quality › Procedures»), for the toast. No slots, nothing exposed.

**What it does and its states.** On open it reads the tree (`controlApi.tree()`: closed records' folders left out),
then shows the window, so it opens already on `current`; a failed read closes it and says the server's words in a
toast (`toast.error`). Refused, gray with the reason: a root («Choose a folder inside it.»), a closed record's folder
(«The record is closed: its folder is read-only.», its `dropLocked`), whatever `refuse` says. The button stays disabled
until another, allowed folder is chosen. Closing the inner window closes `v-model:open`.

**Phone** `TreeMoveDialog`'s phone layout (`useIsMobile()`): one level at a time. **Keyboard** the `TreeView`'s, in
`pick` mode (arrows, Enter chooses, typeahead). Hook `data-folder-pick`.

**The pure part** (`kit/files/folderNodes.ts`, tested in `tests/unit/document-control.spec.ts`), shared with
`FolderTree` so the tree and the picker say the same words:

- `folderLabel(f) → string`: a record's folder by its record's title (never «JOB-… · title» cut short), else its `title`.
- `folderMeta(f) → string`: the row's small words — the record's number (when not already the label), «off», «closed»,
  how many documents, joined by « · ».
- `folderPath(answer, name) → string`: the folder with its root and the folders above it, «The company › Quality ›
  Procedures»; `''` without an answer.
- `folderNodes(answer, parent, root, { disabled?, meta? }) → TreeViewNode[]`: the folders under a parent (`null`: the top
  of `root`) with their sub-folders; icons from `FOLDER_ICONS` (`system` `lucide-folder-cog`, `free` `lucide-folder`,
  `record` `lucide-briefcase`, `area` `lucide-folder-tree`); fixed folders `locked` with their reason and `lockQuiet`;
  a read-only folder `dropLocked`; off or closed `muted`.
- `rootNodes(answer, { rootDisabled?, … }) → TreeViewNode[]`: the two roots (the company, the records), `group`, locked
  quietly («A root stays where it is.»), with their folders.

**Live** `pages/documents/DocumentPage.vue` (`/documents/<name>`: ⋯ › «Link in another folder…»).

**Gotchas.** `documents.ts` has a `folderNodes` and a `folderPath` too, over the register's older `FolderTree` shape
(`documentsApi.folders()`, used by `AddFilesWindow`): import these from `@/kit/files/folderNodes`, not from
`documents.ts`. `refuse` receives only folders (a root is refused before it). The window is read afresh on every open:
no tree to pass in.

### `FolderPath`

**For** where one is in the register's folders, above its list (decision 0034 §7): the path («Documents › Contracts ›
2026», each a step back) and the folders inside as small tiles with their counts; `mine` adds the «My files» tile.
**Not** used by the Documents page any more: since 0057 slice 7 the page stands on `FolderTree`. Kept for a register
without the tree. By path: `kit/files/FolderPath.vue`.

```vue
<FolderPath v-model:folder="folder" :tree="tree" :can-add="can('documents.organise')" :mine="{ name: 'MyFiles' }" @add="newFolder" />
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `folder` (`v-model:folder`) | `string \| null` | — | the chosen folder; `null` is every document |
| `tree` | `FolderTree` (`documents.ts`) | required | the register's folders |
| `canAdd` | `boolean` | `false` | the «New folder» tile |
| `mine` | `RouteLocationRaw \| null` | `null` | the «My files» tile's route |
| `phone` | `boolean` | `false` | tiles in a row that scrolls |

**Events** `add()`.

### File helpers

From `@/kit` (pure, `tests/unit/files.spec.ts`): `HOME` (`'Home'`), `ATTACHMENTS` (`'Home/Attachments'`),
`extensionOf(name)`, `fileIcon({ file_name, is_folder, file_url? })` (a lucide class), `FILE_ICONS` (every icon it
gives, for a row's `leading: { kind: 'image', iconField, icons: FILE_ICONS }`), `formatBytes` (1 KB = 1024 B, as
Frappe; the one in `kit/format.ts`), `pathCrumbs(folder)`, `parentFolder(folder)`, `isWithinFolder(folder, ancestor)`,
`nameProblem(name)` (`'empty' | 'slash' | 'dots' | null`), `stemLength(name)` (select the name without its extension
in a rename field). Type `FileRow`. Never build a `lucide-*` class for a file at runtime: Tailwind generates only the
classes written out (`FILE_ICONS`).

---

## Document control (decisions 0056 and 0057)

These pieces follow decisions [0056](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0056-i-documenti-che-un-record-chiede.md) (the documents
a record asks for: one place each) and [0057](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0057-il-controllo-dei-documenti.md) (versions,
revisions, approval, the document list and transmittals). They are new and still moving: this section is int57's. All
are taken **by path** from `kit/files/control/` and `kit/files/control.ts` — none is in a barrel.

The model, in one paragraph: four levels switched on one above the other in Settings › Documents — 0 archive with
versions (always), 1 revision control, 2 review and approval, 3 the document list and transmittals. A **version** is a
working file; a **revision** is an issued version (a code, a purpose, a date from which it is in force) and never
changes. The server says everything: each document's `control` (regime, state, the line «Rev. A in force · v5 in
progress», the revision in force, the one in approval with its steps, what a linked record downloads) and the `acts`
the person may do now (`issue`, `send_for_approval`, `sign`, `send_back`, `withdraw`, `cancel`, `receive`, `send`,
`upload`, `write`; `cancel` is on the revision's row, not in the header). **The screen shows only those acts**, in `ACT_ORDER` (the first is the solid one), and never computes a
state. With every level off, nothing here draws: the archive of before. Words come from the server in the person's
language; the kit only picks a colour for a state's key (`REVISION_THEMES`, `ROW_THEMES`, `TRANSMITTAL_THEMES`,
`CODE_THEMES`). The API is `boilerplate/api/document_control.py` (its docstring is the contract).

### `useLevels`

**For** the company's levels of document control, read once per page load and shared: `{ revision_control, approval,
transmittals }` (the last two false without the first). Before the answer, and when the call fails, all off.

```ts
import { useLevels } from '@/kit/files/control/useLevels'
const { levels, loaded, reload } = useLevels()      // levels.value.transmittals
// Settings › Documents, after a switch: await reload()
```

Returns readonly `levels`, readonly `loaded`, `reload()` (forced). **Gotcha.** It is module state: a switch made
elsewhere shows only after `reload()`.

### `useDocumentControl`

**For** a document's control on its page and in a module's bar: the levels, the server's `control` and `history`, the
acts as the record page declares them (words, icon, run), and the windows they open. Nothing is computed here.

```ts
import { useDocumentControl } from '@/kit/files/control/useDocumentControl'

const ctl = useDocumentControl(() => props.name, { changed: () => view.reload(true) })
// the acts lead the record's header: the solid one is the first that moves the document on (never «Withdraw…»)
import { solidActIndex } from '@/kit/files/control'
const acts = computed(() => {
  const solid = solidActIndex(ctl.acts.value)              // -1: none
  return ctl.acts.value.map((a, i) => ({
    key: `control-${a.key}`, label: a.label, icon: a.icon, on: 'record' as const,
    ...(i === solid ? { primary: 'record' as const } : {}), run: a.run,
  }))
})
```

**Arguments** `name: () => string`, `options.changed` (called after each act, to reload the page's record).
**Returns** `levels`, `reloadLevels`, `control` (`Control | null`), `history` (`{ versions, revisions }`), `failed`,
`loading`, `on` (revision control is on), `pending` (the revision in approval), `acts` (`ControlActItem[]`: `key`,
`label`, `icon`, `run`), the windows' flags `issuing`, `receiving`, `approving`, `sendingFor` (`{ doctype, name } |
null`, «Send to the client…»), `load()`, `changed(sentence?)` (reload, call `options.changed`, toast the sentence),
`cancel(revision, code, inApproval)` (withdraw from approval or cancel an issued revision, with why), `errorMessage`.
The act words: `write` «Write it…» / «Open in «module»», `sign` «Sign «step»…» / «Approve…» on the last hand,
`send_back` «Send back…» (a prompt with what to revise), `issue` «Issue…», `send_for_approval` «Send for approval…»,
`receive` «New revision arrived…», `send` «Send to the client…», `withdraw` «Withdraw from approval…».

**Gotcha.** It uses `useRouter` and `dialog`: call it in a component's setup. Pass the handle to `DocumentControl`,
which draws the windows; acts without `DocumentControl` mounted open nothing.

### `DocumentControl`

**For** a document's control on its page: where it is («Rev. A in force · v5 in progress»), what was sent back and why,
what a record linked with «always the latest» downloads (never the work), its revisions (in force, superseded,
cancelled struck through, with the client's code) — and the windows of its acts (`IssueDialog`, `ReceiveDialog`,
`ApproveDialog`, `TransmittalDialog`). The acts are the page's header; the approval is `ApprovalTimeline` in the side
panel. **Not** a record's documents (`RecordFiles`), not the steps of a process drawn by hand (`Timeline`).

```vue
<!-- DocumentPage: a custom body part «Revisions», shown when control.regime === 'revisions' -->
<template #part-control>
  <DocumentControl :handle="ctl" :title="doc?.title || name" />
</template>
```

| Prop | Type | What it does |
|---|---|---|
| `handle` | `DocumentControlHandle` (from `useDocumentControl`) | required |
| `title` | `string` | the document as the person knows it, for the windows |
| `show` | `'all' \| 'part' \| 'dialogs'` | default `all`: the part and its windows. A page whose part sits in a tab (unmounted while another tab is open) draws it twice: `part` in the tab (no windows, no phone timeline, no status line: the page's hero says where it stands and shows `ApprovalTimeline` itself), and `dialogs` always mounted beside the page, so the header's acts open their windows from any tab (decision 0060; `pages/documents/DocumentPage.vue`). |

**The revisions' table** (a `DataTable`): «Rev.», «From» (only once issued or received: `revisionFrom(r)` leaves it
empty for a revision in approval, sent back or withdrawn), the purpose, «Issued by», «Client» (its code), «State»; row
acts «Download», «Print it again», and «Cancel the revision…» on **one** row only, the one the server's `cancel` act
stands on: `cancelTarget(control)` — the revision in force, or the one issued for a later day while nothing is in force
yet; without the act, no row has it (never a state computed here). It calls `handle.cancel(name, code, false)`: «Cancel
Rev. A?» asks why (required: it stays with the revision, struck through).

**States** `ErrorState` with Retry when the control fails; a `ListSkeleton` (3 rows) until it is read — mount it only
where the page shows control (`control.regime === 'revisions'`), or the skeleton stays. A placeholder «To write» shows
`WritingStart`. **Phone** no side panel: it draws `ApprovalTimeline` itself under the status line. **Live**
`pages/documents/DocumentPage.vue` (`/documents/:name`), on a site with the levels on. The register's «Control» column
(«Rev. A in force · v2 in progress» per row, `pages/documents/collection.ts`) is the same server line, read for the rows
on screen by a text cell's method source (`namesAs: 'documents'`, [kit-lists.md](kit-lists.md#rich-cells-data-one-call-per-column)).

### `ApprovalTimeline`

**For** a document's approval as the kit's `Timeline`: «Sent for approval» by whom and when, the module's automatic
check, each step with who signs, how many hands, the signatures given, the step now with «n of m», its due day and
lateness, the steps to come hollow, what happens after the last signature; a revision sent back (who, when, the note);
otherwise who approved the revision in force. Nothing without a route. One drawing, one place: the record's side panel
(`#panel-top`, which a phone draws at the top of the panel in the column); on a phone `DocumentControl` draws it only with
`show: 'all'`. **Not** `RouteProgress` (a route in a window), not
`ActivityTimeline` (a record's history).

```vue
<template v-if="!isMobile && approvalTimeline(ctl.control.value)" #panel-top>
  <ApprovalTimeline :control="ctl.control.value" />
</template>
```

Prop `control: Control | null | undefined`. By path `kit/files/control/ApprovalTimeline.vue`. **Gotcha.** Guard the
slot with `approvalTimeline(control)`: the component draws nothing for null, but an empty `#panel-top` still opens the
panel's space.

### `approvalTimeline`

`approvalTimeline(control) → { title, code, events: ApprovalEvent[] } | null` — the pure part behind
`ApprovalTimeline` (`kit/files/control/approvalTimeline.ts`, tested in `tests/unit/document-control.spec.ts`). Each
event is a `TimelineEvent` plus `signatures?`, `late?`, `note?`. Use it to decide whether to show the panel.

### `RouteProgress`

**For** a revision's approval route as it goes, inside a window or a quick look: the module's check first, then the
steps with who signs, how many hands, «n of m», who signed, the step now with its day or lateness. Without `progress` it
is the kind's route to come (the «Send for approval» window). **Not** the side panel's approval (`ApprovalTimeline`).
**Name clash:** `kit/feedback/RouteProgress.vue` is the app's page-loading bar in `App.vue` — always import this one by
its full path `@/kit/files/control/RouteProgress.vue`.

```vue
<RouteProgress :steps="approval.steps" :checks="approval.checks" progress />
<RouteProgress :steps="form.route ?? []" :checks="form.checks" />   <!-- the route to come -->
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `steps` | `RouteStep[]` | required | `name`, `signer: 'anyone' \| 'role' \| 'people'`, `role_label`, `people`, `hands: 'one' \| 'all'`, `days`, `extra`, and in progress `state: 'done' \| 'now' \| 'waiting'`, `due`, `late_days`, `needed`, `signed` |
| `checks` | `AutoCheck[]` | `undefined` | the module's automatic checks (`label`, `module`, `ok`, `why`) |
| `progress` | `boolean` | `false` | a route under way: states and signatures |

### `IssueDialog`

**For** «Issue…» (0057 §1): one of our versions becomes a revision — the version (the last by default), the code the
kind's scheme proposes (changeable; the purpose moves the proposal, «for construction» proposes 0), the purpose
(required), in force from (today by default), what changes. With approval on and a route on the kind, the same window is
«Send for approval»: the module's check, the route (`RouteProgress`), an extra hand for this document only. Who prepares
signs no step. Opened by `DocumentControl` from `handle.issuing`.

Props `document: string`, `title: string`; `v-model:open`. Event `done(control, sentence)`. A `FormDialog` (a sheet on a
phone; Ctrl/⌘+Enter saves). By path `kit/files/control/IssueDialog.vue`.

### `ReceiveDialog`

**For** «New revision arrived…» of a document we receive (a client's specification, a standard): each arrival is a
revision with the sender's code — the file (or none: only the reference), the code, the document's date, the day it
arrived; the one before is superseded. Props `document`, `title`, `inForce?: string | null` (the code in force);
`v-model:open`; event `done(sentence)`. The file goes through `receiveUrl(...)`.

### `ApproveDialog`

**For** signing a revision in approval: the new revision beside the one in force (`ControlBadge`), what changes, who
prepared it, the route (`RouteProgress progress`); «Sign», or on the last hand «Approve and issue», in force from a day
chosen (today by default). Sending back is the page's act. Props `title`, `approval: Approval`, `pending: Revision |
null`, `inForce: Revision | null`; `v-model:open`; event `done(control, sentence)`.

### `RouteDialog`

**For** a kind's approval route (Settings › Documents › Kinds › «Change…»): steps one after the other — name, who signs
(«Choose who signs»: anyone else, a company role, «Chosen people…»), how many hands, days to sign; the module's automatic
check stands first and is not removed; after the last signature nothing or «prepare the transmittal». The chosen people
are a [`PeoplePick`](kit-lists.md#peoplepick) (faces and names, «Add a person»; never a `MultiSelect` of ids); a step
moves up and down with its arrow buttons («Move step 2 up», `data-route-up` / `data-route-down`) and goes with ×; the
presets fill the steps with their names. Saved with Save; revisions already in approval keep their route. Prop `kind:
KindControl | null`; `v-model:open`; event `saved(kind)`. The pure part (`kit/files/control.ts`): `kindSteps(raw)` (a
kind's steps as the window edits them: the name from `name` or the core's `step_name`, people as user ids, «one» hand for
«anyone else», never sharing an array) and `movedStep(steps, i, ±1)`. **Live** `settings/panels/DocumentsPanel.vue`.

### `RecordSlots`

**For** the documents a record asks for (0056 §3), on top of its «Documents» part: «3 of 4 required documents», a row
per place — empty («Customer specification · missing» with «Add…»), full (its document and what it shows: «SPEC-118
Rev. C», «there is Rev. D»), a place of many with each document and «Add…» once more. Where the place lets the revision
be chosen, the row's ⋯ says which: always the latest, the last the client approved (only with transmittals on), or
«Stay on this one» — pinned by the revision's **ID** (`revision_name`), or by the version for a kind without revisions
(an archive kind): `pinTarget(doc)`, nothing when it has neither. **Not** mounted by a page: `RecordFiles` draws it and
opens its `AddFilesWindow` turned to the place.

Props `doctype`, `name`, `phone?`, `canAdd?`; event `add(slot: Slot)`; exposed `reload()`. Nothing drawn when the
record asks for nothing (`slots.total` 0). Place states: `missing` gray, `filled` green, `file_missing` amber,
`requested` blue.

**What a row says.** Its title is the place's name alone (its kind is the window's business). A filled place's line is
`slotDocLine(doc)` (`kit/files/control/slotWords.ts`, pure): the number (or title), «stays on Rev. C» / «stays on v3»
when pinned, the server's control line («Rev. A in force · v2 in progress»; the code alone, «Rev. A», only for a document
without a line), «there is Rev. D», «Asked of …, by …» — never the revision composed again beside the server's line. An
empty place says its state in its badge only, plus «needed to …» when the place says what for; a place of many with
documents «more than one: add another».

**Who may.** «Add…» shows only with `canAdd`; following and pinning only where the server's place gives `acts:
['follow']` (write on the record): `mayChangePlace(doc, canAdd)`. Who only reads sees the places, no acts.

### `RecordDocumentList`

**For** a record's document list (the job's VDRL, 0057 «La lista documenti»): one row per document required — the
document, who makes it, to the client, revision, state (computed by the server), last sending, by when, late and whose —
as a table, a board by state (cards never move: the state is computed) or a calendar by due day; «12 required · 3 late ·
2 wait for the client» on top; «Add a row…», «From the record's places»; a row without a document «Create…» (its
placeholder, numbered, in its kind's folder; the sentence under the table says it only while a row waits for its
document); rows with an issued revision not sent are chosen and «Send to the client…» makes the transmittal. Who
prepares and the dates are written in the row, at once; every date is optional. «Remove from the list» (a row never
sent) goes at once, with Undo in its toast and a step of the page's ↶ (`usePageUndo`): the row comes back as it was
(`requirementBack(row)`), its document linked again — no question first. Linking a row's document opens
`AddFilesWindow` with `target.one`: one document, «Use it for «…»», never «Add 3». Beside the Documents tree the key
columns stay (Rev., State, By, Late: `priority: 1`); «Who» and «To the client» fold first. **Not** the record's files
(`RecordFiles`).

```vue
<RecordDocumentList :doctype="recordOf.doctype" :name="recordOf.name" :title="recordOf.title" @transmittal="tab = 'transmittals'" />
```

Props `doctype`, `name`, `title?`; event `transmittal()` (one was made); exposed `reload()`. Drawn with `DataTable`
(`defineTable` with `head`, `modes: table | board | calendar`, selection) — its phone rows, its keyboard. Opens
`AddRowDialog`, `AddFilesWindow` (link only), `TransmittalDialog`. **Live** `/documents`, a record's folder, tab
«Document list».

### `AddRowDialog`

«Add a row…» to a record's document list: the document required, its kind, who makes it (we, or the client), to the
client (for approval, for information, no), who prepares it, the dates (all optional; an empty date is «no deadline»,
never a lateness). A place of the record still without a row can start it. Props `doctype`, `name`, `slots: { key,
title }[]`; `v-model:open`; event `added(row)`. Opened by `RecordDocumentList`.

### `TransmittalDialog`

«Send to the client…»: a new transmittal of issued revisions not yet sent — per line the document, revision, purpose,
the client's number; to the record's client and contact; answer expected by (the record's or kind's days); a note. Born
numbered with its letter; nothing goes out by itself. Props `doctype`, `name`, `documents?: string[]` (preselected);
`v-model:open`; event `made(t: Transmittal)`.

### `RecordTransmittals`

**For** a record's transmittals, newest first: number, made and sent, answer expected by, state and lateness; lines
open under each (document, revision, purpose, answer). The one act each state asks is the row's: «Mark as sent…»
(`MarkSentDialog`) while it waits to go, «Register the answer…» (`AnswerDialog`) while lines wait; the letter's PDF,
and «Discard» for one never sent, in its ⋯. Made from the document list, never here. Props `doctype`, `name`; exposed
`reload()`; `ErrorState` with Retry. **Live** `/documents`, a record's folder, tab «Transmittals».

### `MarkSentDialog`

«Mark as sent…»: the system sends no e-mail; the letter and files are downloaded and sent as today, then the day and
channel are written here. A sent transmittal never changes (a mistake is a new one). Prop `transmittal: Transmittal |
null`; `v-model:open`; event `sent(t)`.

### `AnswerDialog`

«Register the answer…»: line by line the client's return code (empty: the line keeps waiting) and comments, and two
files — «Their commented copy» (the file the client sent back with their marks) and «Proof of the answer» (their e-mail,
the page of their portal), each an optional `UploadField` that goes up at once to its line
(`answerFileUrl(transmittal, line, 'comments' | 'proof')`): left out of the answer, the line keeps it; then who answered,
the channel (`channelOptions()` of `control/channels.ts`, the same words as «Mark as sent…» and the transmittal's row,
`channelLabel(key)`), the day. A `FormSkeleton` while the window's data is read, never an empty window. The code says what
becomes of each revision; the company names the codes as its client does, never their effect. Prop `transmittal`;
`v-model:open`; event `answered(t)`.

### `DocumentTodos`

**For** what a person has to do on documents, on Home, the latest first (`latestFirst`): to write, sign, what came back;
for the controller also to issue, reissue, send, mark as sent, whom to remind. A row opens where the act is. Nothing at
all when there is nothing to do or control is off. **Not** a notification list.

```vue
<DocumentTodos v-if="moduleOn('documents') && may('documents.read')" :phone="isPhone" :limit="5" />
```

Props `phone?: boolean` (`false`), `limit?: number` (`0`: all; with a limit «And N more.»). Exposed `reload()`,
`count()`. **Live** `pages/Home.vue`; `/documents/todo` from the tree.

### `WritingStart`

A placeholder «To write» (a document written by a module, 0057 «I documenti scritti da un modulo»): the draft is born
in its module when the person picks a template, or links a module record already written that has no document; then the
module's page opens. Props `document`, `mayWrite`; event `started()`. Drawn by `DocumentControl` for `state ===
'to_write'`.

### `ModuleDocumentBar`

**For** the top of a module's record that **is** a document (an ITP in the inspection plans): the module writes the
content, the cycle is the documents'. Its state («Rev. A in force · the plan changed after Rev. A»), the acts the state
asks (the same as from Documents), and, for a record born in the module while its job's list has a row of its kind
without a document, «Is this the plan the list requires?». It mounts `DocumentControl` with its own
`useDocumentControl`.

```vue
<ModuleDocumentBar doctype="Inspection Plan" :name="name" :title="doc.title" />
```

Props `doctype`, `name`, `title` (all required). **Live** the note's page (`pages/notes/NoteDetail.vue`, the example).

### `ControlBadge`

A state of the document control: the server's word, the colour of its key from the map the caller names. Heard as
«State: …». Props `label`, `state` (the key), `themes: Record<string | number, Theme>`, `size?: 'sm' | 'md' | 'lg'`
(`'md'`). Never a `Badge` whose theme the page computes (founding rule 30).

```vue
<ControlBadge :label="rev.state_label" :state="rev.state" :themes="REVISION_THEMES" />
```

### `LateBadge`

Late, and whose: «ours · 2 d» red, «client · 13 d» amber; heard «Late on our side by 2 days». Nothing without a
deadline. Prop `late: { whose: 'ours' | 'client'; days } | null | undefined`.

### `controlApi`

By path: `import { controlApi, REVISION_THEMES, routeLine } from '@/kit/files/control'`. Every call of
`boilerplate.api.document_control`: `levels`, `control`, `history`, `issueForm`, `issue`, `cancelRevision`, `setOrigin`,
`sign`, `sendBack`, `kindControl`, `setKindControl` (answers `KindConfirm` when the change needs a confirmation),
`slots`, `slotGate`, `fillSlot`, `follow`, `documentList`, `addRequirement`, `addFromSlots`, `changeRequirement`,
`removeRequirement`, `createDocument`, `linkRequirement`, `transmittalForm`, `makeTransmittal`, `discardTransmittal`,
`transmittal`, `transmittals`, `transmittalPdf`, `markSent`, `registerAnswer`, `returnCodes`, `todos`, `tree`,
`folderDocuments`, `recordFolder`, `reprint`, `linkToFolder`, `unlinkFromFolder`, `appearsIn`, `writing`,
`startDraft`, `contentControl`. Pure helpers: `receiveUrl`, `answerFileUrl`, `themesByWord(rows, labelOf, keyOf,
themes)` (a status cell showing the server's word, coloured by the key), `latestFirst(items)`, `ACT_ORDER`,
`orderedActs(acts)`, `signerWords(step, anyone)`, `routeLine(route, checks, none, daysWord)` («Review → Approval»).

---

## Pictures

### `MediaGallery`

**For** looking through pictures (and PDFs, videos) as tiles: a record's photos, a folder in grid view. A press opens
the `Lightbox` on that item, with ← → across the rest. Optional choice (check boxes) and a menu per tile. **Not** the
pictures inside a list's rows (a list's grid mode, `GridMode`), not a record's files (`RecordFiles` with `view: 'grid'`
draws this for you), not one picture alone (`Lightbox` with one item).

**Import** `import { MediaGallery, useAttachments, type MediaItem } from '@/kit'`

```vue
<MediaGallery :items="photos" :label="__('Photos of the job')" />

<MediaGallery v-model:selection="chosen" :items="attachments.items.value" :loading="attachments.loading.value"
              ratio="natural" selectable :phone="isMobile" :empty-text="__('No photos of this job yet')"
              :actions="(item) => [{ key: 'remove', label: __('Remove'), icon: 'lucide-trash-2', theme: 'red', run: () => remove(item) }]"
              @open="(index, item) => track(item)" />
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `items` | `MediaItem[]` | required | `key`, `url`, `thumbnail?`, `name`, `caption?`, `kind?` (`'image' \| 'pdf' \| 'video' \| 'other'`, else from the name), `width?`, `height?`, `size?`, `private?` |
| `ratio` | `'square' \| 'natural'` | `'square'` | tiles cut square, or each picture's own shape |
| `label` | `string` | «Pictures» | the grid's accessible name |
| `loading` | `boolean` | `false` | skeleton of 8 tiles |
| `emptyText` | `string` | «No pictures here» | the empty state's words |
| `selectable` | `boolean` | `false` | check boxes; `v-model:selection` holds the keys |
| `actions` | `(item) => MediaAction[]` | none | a tile's menu: `{ key, label, icon?, theme?: 'gray' \| 'red', run }` |
| `names` | `boolean` | `true` | the name under each tile |
| `lightbox` | `boolean` | `true` | a press opens the built-in `Lightbox`; `false` leaves it to `@open` |
| `phone` | `boolean` | `false` | the check box and the menu always shown (no hover) |

**Events** `open(index, item)`, `tile-pointerdown(event)` (for a page that drags tiles, as `FolderBrowser`).
**Exposed** `focusItem(key)`, `openItem(key)`. No slots.

**States** skeleton, `EmptyState`, a picture that fails to load shows its type's icon. **Keyboard** one Tab stop for
the grid; arrows move (↑ ↓ by position in the row), Home/End, Enter opens, Space ticks when `selectable`. The
`Lightbox` is loaded only when first opened. **Live** `/boilerplate/kit/gallery` (`pages/kit/GalleryDemo.vue`, a real
ToDo's attachments through `useAttachments`).

**Gotchas.** `key` must be unique and stable: selection and focus follow it. A file's `url` that is private needs the
session: never hand a gallery URLs of another site.

### `Lightbox`

**For** one picture, PDF or video large, on top of the page, with the rest of its set a key away. Always dark. **Not**
a dialog with a form (`Dialog`), not a document's page.

**Import** `import { Lightbox } from '@/kit'`

```vue
<Lightbox v-model:open="open" v-model:index="index" :items="items" />
<!-- focus goes back to the tile that opened it -->
<Lightbox v-model:open="open" v-model:index="index" :items="items" :return-focus="(i) => tiles[i]" />
```

Props `items: MediaItem[]` (required), `returnFocus?: (index) => HTMLElement | null | undefined` (the element that takes the focus back when it closes); `v-model:open`, `v-model:index`. Built on the Reka
dialog (focus trapped, Esc closes, `data-theme="dark"` inside). **Draws** the name, «3 of 12», the caption, Download,
«Open the original»; a PDF in an iframe, a video with its controls; an image zoomable and pannable. **Keys** ← → (wrap
round), Home/End, Esc, `0` fit / `1` 100 %, `+` `−` zoom; Ctrl+wheel and pinch zoom; a swipe turns; a double click
toggles the zoom. Zoom is clamped to `MIN_ZOOM` 0.1 – `MAX_ZOOM` 8. **Live** `/boilerplate/kit/gallery` («A picture
alone»).

### `useAttachments`

**For** a record's files as `MediaItem`s for a gallery, read once (`boilerplate.api.attachments.files`). **Not** the
record's files part (`RecordFiles` reads them itself, with uploads).

```ts
import { useAttachments } from '@/kit'
const attachments = useAttachments('ToDo', record)                 // record: a ref or getter of the name
const photos = useAttachments(() => 'Boilerplate Job', () => job.name, { images: true })
```

Arguments `doctype`, `name` (`MaybeRefOrGetter`), `options.images` (only pictures). Returns `items`, `loading`, `error`,
`reload()`; reloads when the name changes, nothing while it is empty. `fileToMedia(row: FileRow): MediaItem` turns one
`File` row into an item (also exported).

### Media helpers

From `@/kit`, pure (`tests/unit/media.spec.ts`): `mediaKind(nameOrUrl)` and `mediaKindOf(item)` (exported from
`media.ts` as `kindOf`), `wrapIndex(i, n)`, `clampZoom`, `fitScale`, `clampPan`, `swipeDirection`, `MIN_ZOOM`, `MAX_ZOOM`.
For a viewer of your own — which should not exist: use the `Lightbox`.

---

## The camera

### `useCamera`

**For** the camera's one way, inside a piece that needs it: the signature scan (`SignatureAdopt`) and the QR scanner
(`QrScanner`). It asks for the camera, keeps its state in words, captures a frame, lights the torch where the phone
has one and stops on unmount. **Not** a photo for a record: `RecordFiles` on a phone offers «Camera» through the
browser's `capture="environment"`, which is better on every phone.

```ts
import { useCamera, cameraNotice } from '@/kit'
const video = ref<HTMLVideoElement | null>(null)
const camera = useCamera(video, { facing: 'environment', width: 1920 })
await camera.start()
const canvas = camera.capture()        // null before `live`
```

Options `facing?: 'environment' | 'user'` (default `'environment'`), `width?` (ideal width). Returns `state`
(`'idle' | 'starting' | 'live' | 'denied' | 'no-camera' | 'insecure' | 'error'`), `message`, `notice` (the state in the
person's words, `cameraNotice(state, message)`), `available`, `torch`, `torchable`, `start()`, `stop()`, `capture()`,
`setTorch(on)`, `stream`. Also `cameraAvailable()`, `stateOfError(error)`.

**Gotchas.** A page served over plain http (other than localhost) has no camera: the state is `insecure`, said in
words; offer the upload. Call it in setup (it stops on unmount); the `<video>` needs `playsinline muted`.

---

## Signatures and the stamp

Decision 0035; SKILL.md «Signatures and the company stamp» holds the rules (who may sign is the server's, a box is
signed with the image set in Settings, four eyes through the rules, the issue line of decision 0036). Everything here
is in `@/kit` (`export * from './sign'`). The server is `boilerplate.api.signatures` over `npm2_core.signatures`.

### `RecordSignatures`

**For** signing a record and seeing who signed: the boxes its kind declares (a crew's signature, a manager's
approval), each with its state, the act the person may do now, «n of m signed», the lock once all are signed, the
earlier signatures, and with decision 0036 the issue line (the code in groups, the fingerprint). **Not** a field for a
drawn signature (`SignatureField`, a form's value), not the person's own signature image (`SignatureAdopt`).

On a record page declare the part:

```ts
{ key: 'signatures', label: __('Signatures'), show: 'signatures', doctype: 'Boilerplate Job',
  subject: (row) => __('the job {0}', [String(row.name)]) }
```

```vue
<!-- a pane outside a RecordPage -->
<RecordSignatures doctype="Boilerplate Job" :name="job.name" :title="__('the job {0}', [job.name])"
                  @changed="(state) => (locked = state.locked)" />
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `doctype` | `string` | required | the record's DocType |
| `name` | `string` | required | the record |
| `title` | `string` | the name | the record in a sentence («Sign the job JOB-0012») |

**Events** `changed(state: RecordSignatures)` after a signature or a withdrawal (`boxes`, `fingerprint`, `locked`,
`signed`, `total`, `history`, `ask_password`, `stamp`, `issue?`). No slots, nothing exposed.

**Draws** per box a `Badge` (`boxBadge`/`boxTheme`: signed green, stale amber, the rest gray), the state's words
(`boxStateText`), the why when the person may not, the act («Sign…», «Sign again…» when stale, or the box's own
`act`), a ⋯ with «Withdraw…» (a `dialog.prompt` for a reason of at least 5 characters). States: skeleton, error with
Retry. The sign window is `SignDialog`; a block of the rules (four eyes) opens `WaiverDialog` and a waived box shows
`WaivedMark`. **Live** `pages/dispatch/JobPane.vue`; the Job record's «Signatures» part (`pages/dispatch/record.ts`).

**Gotchas.** `RecordPart` does not wire `@changed`: a page that must reload its record after a signature mounts the
component itself. The signature is the image set in Settings › Signature: without one the dialog says so and opens
Settings, never a pen on the spot.

### `useRecordSignatures`

The calls behind `RecordSignatures`: `useRecordSignatures(doctype, name)` → `data`, `loading`, `error`, `load()`,
`sign(box, password?)` (a `Sent`: through, blocked by the rules, or `{ password_error }`), `signArgs(box, password?)`,
`withdraw(box, reason)`. Endpoints `api.signatures.boxes`, `.sign`, `.withdraw`. Only for a piece of the kit; a page
mounts the component.

### `SignDialog`

**For** the confirmation of a signature: the box as it will be printed (`api.signatures.preview_box` in a `PrintSheet`
of its size), the person's image, the password when the company asks it, «Sign». Opened by `RecordSignatures`.

```vue
<SignDialog v-model:open="signing" :box="box" :title="title" :ask-password="data.ask_password"
            :sign="(password) => signBox(box, password)" />
```

Props `box: SignatureBox`, `title: string`, `askPassword: boolean`, `sign: (password) => Promise<void>` (throws the
server's words, shown under the field); `v-model:open`. Without an image: «Add the image» opens
`openSettings('signature')`. A `BottomSheet` on a phone. `data-sign-dialog`, `data-sign-submit`.

### `SignatureAdopt`

**For** setting one's signature or the company's stamp (Settings › Signature, Settings › Stamp): scan it with the
camera through a guide, upload a photo or a PNG, or draw it (signature only); the server checks it
(`api.signatures.check`: contrast, edges, size, background) and says each rule (`CheckRules`); the result is saved by
the caller's `save`.

```vue
<SignatureAdopt v-model:open="adopting" :save="save" @saved="load" />
<SignatureAdopt v-model:open="adopting" kind="stamp" start="upload" :save="saveStamp" @saved="load" />
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `kind` | `'signature' \| 'stamp'` | `'signature'` | the guide's shape (`GUIDE`: signature 55×16 mm, stamp 45×25 mm); no drawing for a stamp |
| `start` | `'scan' \| 'upload' \| 'draw'` | `'scan'` | the way it opens on |
| `save` | `(token, source: 'Scan' \| 'Upload' \| 'Drawing') => Promise<void>` | required | keeps the checked image |

`v-model:open`; event `saved()`. Upload capped at 10 MB; a PNG with transparency goes straight to the check. The camera
states are said with `cameraNotice` and lead to the upload (`data-adopt-no-camera`). Resets every time it opens. A
`BottomSheet` on a phone. **Live** `settings/panels/SignaturePanel.vue`, `StampPanel.vue`.

### `SignatureFrame`

Inside `SignatureAdopt` only: the live camera or a photo under the guide, with the hint of what to do (`liveHint`:
`'dark' | 'empty' | 'edge' | 'far' | 'ready'`). Props `kind`, `src?`, `live?`; event `hint(LiveHint)`; exposed
`{ video, part }` (the part under the guide). Keys: arrows pan, `+`/`−` zoom; wheel and pinch too. Exported from `@/kit`
but internal (the guard's INTERNAL list).

### `CheckRules`

Inside `SignatureAdopt` only: the server's check, one line per rule with its icon (`ok`, `fixed`, `note`, `refused`).
Prop `rules: CheckRule[]`. Internal like `SignatureFrame`.

### Signature helpers

From `@/kit`: `boxStateText`, `boxTheme`, `boxBadge`, `endedText`, `sourceText`, `pixelsOf`, `pngOf`, `readyForCheck`,
`pixelsOfFile`, `checkImage(kind, image)`; from `scan.ts` `GUIDE`, `findInk`, `guideIn`, `liveHint`, `partUnder`,
`processImage`. The processing of a photo is pure and tested (`tests/unit/kit-sign-scan.spec.ts`); the decision is the server's.

---

## The rules' blocks

Decision 0028 §3 and §8: a module's rules may stop an act (a level per rule: Off, Warning, Warning with reason, Block
with reason, External block). The server answers 417 with `npm2_blocked` and its outcomes; the screen asks a reason
for each block the person may waive and sends the act again. In `@/kit` (`export * from './rules'`).

### `useBlockedAct`

**For** running an act the rules may stop. It sends the act; on a block it opens «Go ahead anyway» (`WaiverDialog`)
with the outcomes; with the reasons it sends it again. **Not** for a plain save (`useRecordEdit` already handles a
blocked save on a record page), not a confirmation the page wants (`dialog.confirm`).

```ts
import { useBlockedAct, WaiverDialog, WaivedMark } from '@/kit'
const blocked = useBlockedAct()
const done = await blocked.run('api.reports.sign', { name }, { what: __('The signature') })
if (done.ok) toast.success(__('Signed'))
// template: <WaiverDialog :act="blocked" />   <WaivedMark doctype="Report" :name="name" />
```

Options `send?: ActSender` (default `sendAct`; a demo passes one in memory). Returns `open`, `outcomes`, `what`,
`run(method, args, { what })` → `{ ok: true, data } | { ok: false, cancelled: true } | { ok: false, error }`,
`goOn(reasons)`, `close()`. Other errors are toasted; an expired session goes to the login. The reasons travel as JSON
`reasons` `{ [outcome.key]: text }`.

**Gotchas.** Without a `<WaiverDialog :act="…">` mounted, `run` waits forever on a block. `sendAct` is a raw `fetch`
with the CSRF token (frappe-ui's `call` drops `npm2_blocked`): never call a blockable method through `call`/`useCall`.

### `WaiverDialog`

**For** «Go ahead anyway?»: each block the person may waive with its reason field (at least `MIN_REASON`, 5 characters),
the warnings, «Not assessable», the source, «Why?». When nothing may be waived by this person, «Blocked by the
controls», read-only, saying who can (`whoWaives`). Prop `act: BlockedAct` (the `useBlockedAct` handle). A
`FormDialog` (Ctrl/⌘+Enter); read-only it is a `BottomSheet` on a phone, a `Dialog` on desktop. Reasons survive new
outcomes. `data-waiver-dialog`. **Live** `/boilerplate/kit` › Rules (`pages/kit/RulesCatalogue.vue`: waivable, and not
mine).

### `OutcomeList`

The outcomes of a check as a list: blocks first, then warnings; each with its level, «Not assessable», its source and
a «Why?» that opens (`aria-expanded`). With a `draft`, each waivable block gets its reason field. Props `outcomes:
RuleOutcome[]`, `draft?: AnyDraft | null`, `fieldOf?: (o) => string`, `size?` (`'sm'`). Drawn by `WaiverDialog`; a page
shows a dry run with it. `data-outcomes`, `data-outcome`, `data-status`, `data-why`, `data-who-waives`.

### `WaivedMark`

«Waived» on a record that went on past a block: an amber badge; a press shows each waived rule, its reason, who and
when. Props `doctype?`, `name?` (it reads `api.registry.waivers`), or `waivers?: Waiver[] | null` given. Nothing drawn
when there are none. `aria-label` «Waived: N rules. Show why». `data-waived-mark`.

**`LevelBadge`** is documented once, in [kit-display.md](kit-display.md#levelbadge).

### Outcome helpers

`sendAct`, and from `outcomes.ts`: `LEVELS`, `STRICTNESS`, `MIN_REASON` (5), `levelLabel`, `levelTheme`, `blockedOf`,
`stops`, `sortOutcomes`, `canGoOn`, `whoWaives`, `reasonErrors`, `reasonsToSend`, `whyLines`; types `RuleLevel`,
`RuleOutcome`, `BlockedAnswer`, `Waiver`, `Sent`, `ActSender`, `ActResult`, `BlockedAct`.

---

## Paper and numbers

SKILL.md «Print and numbering in NPM2's boilerplate» and [print.md](print.md) hold the rules: one engine
(`npm2_core.printing`), the PDF from the server, never `window.print()`, never a Frappe print format of the Desk.

### `PrintSheet`

**For** the preview of a printed page: the server's HTML, drawn as paper scaled to the width it has, never above
100 %. Settings › Print, the sign window. **Not** a PDF viewer (`Lightbox` opens the PDF), not the print itself (`openPrint`).

```vue
<PrintSheet :html="html" :loading="previewing" :error="previewError" :label="__('Preview of the print')" @retry="preview" />
<PrintSheet :html="html" :size="{ w: 210, h: 297 }" landscape paper="Letter" :label="__('Preview')" />
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `html` | `string \| null` | required | the page; null draws the skeleton |
| `label` | `string` | required | the frame's title for a screen reader |
| `paper` | `'A4' \| 'Letter'` | `'A4'` | the sheet's size |
| `landscape` | `boolean` | `false` | turned |
| `size` | `{ w, h } \| null` (mm) | `null` | a piece of paper of its own size (a signature box) instead of a sheet |
| `loading` | `boolean` | `false` | the old page dimmed, `aria-busy` |
| `error` | `unknown` | `undefined` | without html: an alert with Retry; with html: a strip under it |

Event `retry()`. The frame is `sandbox=""` (no script runs), not focusable, not clickable. `data-test="print-sheet"`.
**Live** `settings/panels/PrintPanel.vue`.

### `openPrint`

`openPrint(doctype, name, open?)` opens the record's PDF (`printUrl(doctype, name, download?)` →
`api.printing.pdf`) in a new tab. On a record page declare `standard: { print: true }` and the page's menu has «Print»
(`kit/record/anatomy.ts`); call it by hand only on a page that is no record page. `printUrl(…, true)` downloads.

### `openCheck`

By path `@/kit/print/print`: `openCheck(doctype, name, open?)` opens the record's public check (decision 0036),
`checkUrl(doctype, name)` its address, `codeGroups(code)` writes the code in groups (four of 5, then 6), types
`PublicCheck`, `PublicCheckIssue`. On a record page `standard: { check: true }` gives «Open the public check».
**Live** `pages/dispatch/record.ts`; `settings/panels/PublicCheckPanel.vue`.

### `SchemeBuilder`

**For** how a DocType's records are numbered (Settings › Numbering): the pieces in a row (text, code, year, yy, month,
parent, company, counter), the separator, and the server's preview of the next numbers. **Not** a field that shows a
number (the number is a read-only field of the record).

```vue
<SchemeBuilder v-model:pieces="draft.pieces" v-model:separator="draft.separator" :doctype="current.doctype"
               :variant="current.variant" :code="draft.code" :parent-label="parentLabel" @preview="(p) => (live = p)" />
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `pieces` (`v-model:pieces`) | `Piece[]` | required | `{ k: PieceKind, v?, d? }` |
| `separator` (`v-model:separator`) | `string` | required | `'-'`, `'_'`, `'.'` or `''` («none») |
| `doctype` | `string` | required | whose numbers |
| `variant` | `string` | `undefined` | a variant of the scheme |
| `code` | `string` | `undefined` | the value of the «code» piece |
| `parentLabel` | `string` | `undefined` | without it there is no «parent» piece |
| `disabled` | `boolean` | `false` | read-only |

Event `preview(SchemePreview | null)`: `{ next, then[], resets, new_counter, last_given, next_editable,
without_parent? }`, asked of `api.numbering.preview` 250 ms after the last change. Problems found here first:
`no-counter`, `empty-text`. Pieces move with ‹ › and go with × (no dragging: the keyboard is the way); the counter
cannot go, nor the year under a month. «Company» shows only on a site with several companies (decision 0053).
The preview is `aria-live`. Pure rules in `kit/numbering/pieces.ts` (`addPiece`, `movePiece`, `removePiece`,
`removable`, `cleanText`, `setDigits`, `problem`). **Live** `settings/panels/NumberingPanel.vue`.

### `NumberHolder`

**For** a number refused because it is taken: under the field, «Used by …» with a link to the record that holds it.
By path `kit/numbering/NumberHolder.vue`.

```vue
<NumberHolder doctype="Company Document" :name="name" :number="String(edit.field('number').shown.value ?? '')"
              :refused="!!edit.field('number').error.value" />
```

Props `doctype`, `name?` (this record, excluded), `number`, `refused: boolean`. Asks `api.numbering.number_used` only
when refused and the number is new. The link keeps the focus in the field (`mousedown.prevent`); Ctrl/⌘-click opens a
tab. Nothing drawn otherwise. **Live** `pages/documents/DocumentPage.vue`.

### `withRevision`

By path `@/kit/numbering/revisions`: `withRevision(number, code, style)` writes a number with its revision as the
company wants (`'rev'` «X rev. B», `'dash'` «X-B», `'R'` «X_RB»); `REVISION_STYLES`, `styleSample`. The server writes
the printed one; this is for a preview.

---

## Work in the background

Decision 0049 §3: a long job runs on the server and the person follows it. In `@/kit`.

### `startTask`

`startTask(method, params) → Promise<BackgroundTask | null>` posts the method (which enqueues and answers the task) and
follows it: a toast «Working…» with Stop, then success (with Download or «See the result»), failure or stopped; the
bell keeps it. A refusal is toasted and answers null.

```ts
import { startTask } from '@/kit'
const task = await startTask('api.reports.export', { filters })
if (task) started.value = task.name
```

### `useTask`

`useTask(name)` → a computed `BackgroundTask | null` kept live by the realtime socket (`listenToTasks`, wired once in
`realtime/listeners`): `name`, `title`, `status` (`'Queued' | 'Running' | 'Done' | 'Failed' | 'Cancelled'`), `done`,
`total`, `percent`, `message`, `error`, `link`, `result`, `started_at`, `ended_at`. `progressText(task)` says «12 of 40
· message». `cancelTask(name)` stops it (`api.tasks.cancel`); `loadTask(name)` reads it (`api.tasks.get`), for a page
opened after the start. `tasks` is the reactive store.

### `TaskProgress`

**For** a task followed on the page where it started (an export panel): `JobProgress` with its state, the count, the
message, Stop, and at the end Download (`result.file_url`) or «See the result» (`link`). While it is mounted the toast
steps aside (one Stop on the page). **Not** a progress of the page's own work (`JobProgress` directly).

```vue
<TaskProgress v-for="name in started" :key="name" :task="name" @dismiss="started = started.filter((n) => n !== name)" />
```

Props `task: string`, `unit?` (what is counted: «rows»). Event `dismiss()`. **Live** `/boilerplate/kit/tasks`
(`pages/kit/TasksDemo.vue`).

### `cancelTask`

See `useTask`: `cancelTask(name)` asks the server to stop; the state comes back through the socket.

### `loadTask`

See `useTask`: `loadTask(name)` reads a task once and puts it in the store.

---

## The assistant and its chat

Decision 0033: the assistant is the app's own page (`/assistant`, `assistant.use`) and a side panel; it asks before
changing anything (an approval in the thread), stops at the budget, and knows only the record the page names. Every
piece comes from **`@/kit/chat`**, never `@/kit` (it carries marked, DOMPurify and highlight.js). Its styles are
`kit/chat/chat.css`, imported by `ChatPanel`, `ChatThread`, `ChatComposer` and `AiTextAssist`: a page that builds from
the smaller pieces alone imports it once.

### `useChat`

**For** driving a conversation from any transport: the messages, the state, sending, stopping, regenerating, answering
an approval. Every chat starts here; `ChatPanel` draws it.

```ts
import { useChat, frappeTransport, mockTransport } from '@/kit/chat'
const chat = useChat({ transport: frappeTransport() })

const chat = useChat({
  transport: frappeTransport(),
  onConversation: (id) => router.replace({ name: 'Assistant', params: { chat: id } }),   // a new chat got its id
  onFinish: () => loadList(),
  onError: (e) => console.warn(e),
})
const demo = useChat({ transport: mockTransport(script, { delay: 30 }) })
```

Options `transport: ChatTransport` (required), `messages?` (to start from), `conversation?`, `onConversation?(id)`,
`onFinish?(message | undefined)`, `onError?(message: string)`. Returns (`ChatController`) `messages`, `status` (`'ready' | 'submitted' |
'streaming' | 'error'`), `error`, `conversation`, `busy`, `waiting` (a tool awaits approval), `send(text, files?)`,
`stop()`, `regenerate()`, `answer(toolId, approved, note?)`, `reset(next = [], id?)` (another chat opened).
A message is `{ id, role, parts, createdAt?, author?, suggestions?, error?, stop?: 'budget', usage? }`; parts are text,
reasoning, tool steps, sources, files. Pure reducers `applyChunk`, `messageText`, `pendingApproval`, `chatId`.

### `ChatPanel`

**For** a whole chat ready to use: the thread, the empty greeting with starters, the composer, the budget's word, an
approval that holds the composer, a used-up budget that replaces the composer with why and when it starts again. The
assistant's page and side panel. **Not** a comment thread of a record (`ActivityTimeline`), not AI on a field
(`AiTextAssist`).

```vue
<ChatPanel :chat="chat" :title="__('How can I help?')" />

<ChatPanel :chat="chat" :title="__('How can I help?')"
           :description="__('Ask about your notes, files and team. I ask before changing anything.')"
           :starters="starters" :upload="uploadAttachment" accept="image/*,.pdf,.txt,.csv,.md"
           :hint="__('The assistant can make mistakes: check what matters.')">
  <template #actions="{ message }"><ChatFeedback v-model="feedback[message.id]" /></template>
</ChatPanel>
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `chat` | `ChatController` | required | from `useChat` |
| `title` | `string` | `''` | the empty chat's greeting |
| `description` | `string` | `''` | under it |
| `starters` | `string[]` | `[]` | prompts an empty chat offers |
| `placeholder` | `string` | `''` | the composer's |
| `hint` | `string` | `''` | the line under the composer |
| `assistant` | `ChatAuthor` | none | its name and avatar |
| `accept` | `string \| false` | `''` (any) | the files taken; `false` hides the clip |
| `upload` | `(file) => Promise<ChatAttachment>` | none (files stay local) | `uploadAttachment` for Frappe |
| `autofocus` | `boolean` | `true` | the composer takes the focus |

**Slots** `empty`, `actions({ message })` (under each reply), `tools` (beside the composer's clip), `context` (above
the composer: what goes with the next message). **Phone** full height; the composer stays above the keyboard.
**Live** `/boilerplate/kit/chat` (`pages/kit/ChatDemo.vue`, a scripted transport), `/boilerplate/kit/agent` (the real
assistant, `assistant.use`), `pages/assistant/AssistantPage.vue`, `components/assistant/AssistantPanel.vue`.

### `ChatThread`

The messages in a log (`role="log"`, `aria-busy` while a reply is written) that keeps to the bottom unless the person
scrolled up. Props `messages`, `status`, `me?: ChatAuthor`, `assistant?`, `workingLabel?`, `bottomInset` (`0`: room
under the last message). Events `suggestion(text)`, `regenerate()`, `answer(toolId, approved, note?)`. Slots `empty`,
`actions({ message })`. Exposed `scrollToBottom()`, `scrollToMessage(id)`. `ChatPanel` draws it; use it alone only for a
chat laid out differently.

### `ChatComposer`

Where a message is written: a box that grows to 12 lines, files by the clip, paste or drop, one button that sends (↑),
stops (■) or retries (↻) as the chat goes. `v-model` (text), `v-model:files`; props `status`, `disabled`,
`placeholder`, `accept`, `maxFiles` (`5`), `maxFileSize` (10 MB), `upload?`, `autofocus` (`false`), `hint`. Events
`submit(text, files)`, `stop()`, `retry()`; slot `tools`; exposed `focus()`, `add(files)`. **Keys** Enter sends,
Shift/Ctrl/Alt+Enter a new line, never while an input method composes; Escape leaves the box; Backspace in an empty box
takes the last file off.

### `ChatUserMessage`

The person's message: text and files, right-aligned. Props `message`, `mine` (`true`), `showAuthor` (`false`: true in a
chat of several people).

### `ChatAssistantMessage`

A reply: reasoning, tool steps, text as Markdown, sources, suggestions, the error with Retry, the copy and regenerate
acts on the last one. Props `message`, `streaming`, `last`, `busy`, `assistant?`. Events `regenerate()`,
`answer(toolId, approved, note?)`; slot `actions`.

### `ChatMarkdown`

Markdown made safe (marked + DOMPurify) with code highlighted; while streaming it renders by segments so finished
blocks do not redraw. Props `text?`, `segments?`, `streaming?`. Helpers `renderMarkdown`, `renderMarkdownSegments`,
`highlightCode`, `markdownToText`, `textToHtml`. Never `v-html` a model's text yourself.

### `ChatCodeBlock`

A code block inside an assistant's reply: the kit's `CodeBlock` with the language as its header, Copy, and highlighted code. `ChatMarkdown` turns a fenced block into it.

| Prop | Type | Default | What it does |
|---|---|---|---|
| `code` | string | — | the code, as text (never HTML) |
| `lang` | string \| null | — | the language: names the block and picks the highlighting |

No slots, no events. Drawn by the chat itself — `ChatPanel` / `ChatThread` / `ChatAssistantMessage` mount it — so a page on `ChatPanel` never mounts it; mount it alone only when composing a chat of your own from the pieces (`pages/kit/ChatDemo.vue`, `/kit/chat`). Code outside a chat is `CodeBlock` (kit-display.md).

### `ChatReasoning`

The model's reasoning, folded under «Thought for 4 s», open while it streams. Props `text`, `state` (`'streaming' |
'done'`), `durationMs?`, `autoOpen` (`true`).

### `ChatToolStep`

One tool the assistant used: its icon (`TOOL_ICONS`: a new tool's icon is added there, written out for Tailwind), its
words, running / awaiting approval / done / error / denied, its input and output folded. Props `tool: ChatToolPart`,
`interrupted?` (the reply stopped while it ran).

### `ChatApproval`

«May I?» before the assistant changes something: what it will do, Allow, Deny with an optional note. Props `tool`,
`busy?`; event `answer(approved, note?)`. While one waits, the composer waits too.

### `ChatSources`

Where a reply's facts come from, under the reply. Prop `sources: ChatSource[]` (`{ title, url?, route?, description?, guide? }`, `@/kit/chat` types): an app page is a router link, an outside page opens in a new tab, and a source with `guide` (decision 0039) is «Show me: …», which starts that guide on the page — the assistant answers a «how do I…» in words and shows the way, never doing the acts for the person. No slots, no events. Drawn by the chat itself — `ChatPanel` / `ChatThread` / `ChatAssistantMessage` mount it — so a page on `ChatPanel` never mounts it; mount it alone only when composing a chat of your own from the pieces (`pages/kit/ChatDemo.vue`, `/kit/chat`).

### `ChatSuggestions`

Replies the assistant offers next, as chips under the thread; a click sends one.

| Prop / event | Type | What it does |
|---|---|---|
| `suggestions` | string[] | the replies, already translated |
| `disabled` | boolean | while a reply is coming: the chips are disabled |
| `@pick` | `(text: string)` | the chosen reply; `ChatThread` sends it as the person's message |

Keyboard: the chips are buttons in tab order. Drawn by the chat itself — `ChatPanel` / `ChatThread` / `ChatAssistantMessage` mount it — so a page on `ChatPanel` never mounts it; mount it alone only when composing a chat of your own from the pieces (`pages/kit/ChatDemo.vue`, `/kit/chat`).

### `ChatAttachments`

Files of a message or of the composer: thumbnails or the type's icon, name, size; removable in the composer. Props
`files: ChatAttachment[]`, `removable?`, `uploading?`; event `remove(file)`.

### `ChatStatusLine`

«Thinking…» while a reply has been asked for and nothing has come back yet: a sparkle and a shimmering line in a `role="status"` region, so a screen reader hears it without interrupting. Prop `label` (default empty → «Thinking…»; a tool's step can say «Reading the job…»). No slots, no events. Not a progress bar for a long job (that is `JobProgress`/`TaskProgress`). Drawn by the chat itself — `ChatPanel` / `ChatThread` / `ChatAssistantMessage` mount it — so a page on `ChatPanel` never mounts it; mount it alone only when composing a chat of your own from the pieces (`pages/kit/ChatDemo.vue`, `/kit/chat`).

### `ChatFeedback`

«Good reply» / «Bad reply» under an assistant's reply: two toggles; clicking the chosen one again clears it. `v-model`: `'up' | 'down' | null` (default `null`). It only holds the choice: saving it (with the reply's id) is the page's, through the chat's transport. Both toggles have names («Good reply», «Bad reply») and `aria-pressed`, in a group named «Rate this reply». No slots. Drawn by the chat itself — `ChatPanel` / `ChatThread` / `ChatAssistantMessage` mount it — so a page on `ChatPanel` never mounts it; mount it alone only when composing a chat of your own from the pieces (`pages/kit/ChatDemo.vue`, `/kit/chat`).

### `ChatCopyButton`

Copies a message's text; the icon turns into a tick for a moment («Copied» to screen readers). The kit's `CopyButton` at the chat's size.

| Prop | Type | Default | What it does |
|---|---|---|---|
| `text` | string | — | what is copied (the reply as text, not its HTML) |
| `label` | string | `CopyButton`'s own | its name |

No slots, no events. Drawn by the chat itself — `ChatPanel` / `ChatThread` / `ChatAssistantMessage` mount it — so a page on `ChatPanel` never mounts it; mount it alone only when composing a chat of your own from the pieces (`pages/kit/ChatDemo.vue`, `/kit/chat`). Copying elsewhere is `CopyButton` or `CopyableField` (kit-display.md).

### `ChatSessionList`

The list of conversations: the active one marked, rename and remove from a row's menu. Props `sessions: ChatSession[]`
(`{ id, title, updatedAt? }`), `active` (`null`), `loading` (`false`); events `select(id)`, `rename(id, title)`,
`remove(id)`. «New chat» is the page's button, not the list's. On a phone the page shows it in a `BottomSheet`.

### `useAiText`

**For** one instruction over a text, streamed: improve, shorten, translate. `useAiText(transport)` → `output`, `status`,
`error`, `run(instruction, text)`, `stop()`, `reset()`. The transport is ephemeral (no conversation kept):
`frappeTransport({ ephemeral: true })`. `AiTextAssist` is it with a face.

### `AiTextAssist`

**For** «Ask AI» beside a long text field: a menu of actions (improve, shorten, fix the spelling, summarise, translate
to English, translate to Italian) and a free instruction; the result streams in a box with Replace, Insert below,
Try again, Discard. **Not** the assistant (`ChatPanel`); show it only to whoever has `assistant.use`.

```vue
<AiTextAssist v-if="writable && can('assistant.use')" :text="contentText" :transport="aiTransport"
              @replace="(t) => save(textToHtml(t))" @insert="(t) => save(`${html}${textToHtml(t)}`)" />
<!-- script: const aiTransport = frappeTransport({ ephemeral: true }) -->
```

Props `text` (plain text), `transport`, `actions?: AiTextAction[]` (`{ label, instruction, icon? }`, replacing the
defaults), `label` (the button's). Events `replace(text)`, `insert(text)`. **Live** `pages/notes/NoteDetail.vue`,
`/boilerplate/kit/chat`.

### `frappeTransport`

The app's transport: posts to `api.assistant.send`, listens to the reply on the realtime event `boilerplate:assistant`,
answers approvals (`api.assistant.answer`) and stops (`api.assistant.stop`). Options `send?`, `answer?`, `stop?`
(other methods), `ephemeral?` (no conversation saved), `idleTimeout?` (120 000 ms without a chunk: an error),
`connectTimeout?` (5 000 ms for the socket), `source?`, `context?` (an `AgentPageContext` instead of the page's).

### `mockTransport`

A scripted transport for a demo or a test: `mockTransport(script, { delay? })` (default 25 ms between chunks);
`words(text, type)` splits a text into chunks. Never in a product's page.

### `useAgentContext`

**For** telling the assistant which record the person is looking at: `useAgentContext(() => ({ doctype, name, title }))`.
`RecordPage` does it by itself; a page off the kit says it once. The latest page wins; it goes when the component goes
(returns a `remove`). Never the text on the screen: the server reads the record only if the person may.
`agentContext` is the computed that the transport sends.

### `uploadAttachment`

`uploadAttachment(file, { doctype?, docname?, folder? })` uploads a chat file to Frappe as a private `File` (the site's
size limit and permissions) and returns the `ChatAttachment`; pass it as `ChatPanel`'s `upload`. `localAttachment(file)`
keeps one in the browser. Usage helpers `addUsage`, `formatCost`, `totalTokens`, `usageDetail`, `usageLine`.

---

## The scheduler

Decision 0019. Resources in rows grouped under headings, time across, items placed by dragging or with the keys; the
page judges every place. Generic: it knows resources, items and spans, not jobs or technicians.

### `ResourceTimeline`

**For** giving work to people or machines over days: a dispatch board. Day and 3 days are hours (each day its working
window, nights folded into a 6 px gap); week and 2 weeks are capacity cells (one per resource and day: booked of open).
Rows are virtual. **Not** a calendar of one person's events (`CalendarMode`, the agenda), not a Gantt of a project's
phases.

**Import** `import { ResourceTimeline, useTimelineHandle } from '@/kit'` (loaded async) or from `@/kit/scheduler`.

```vue
<ResourceTimeline :resources="technicians" :items="jobs" :days="days" :label="__('Technicians and their jobs')"
                  @move="onMove" @open="(item) => openJob(item.id)" />

<ResourceTimeline v-model:selected="selected" v-model:collapsed="collapsed" :resources="resources" :groups="teams"
                  :items="items" :bands="bands" :days="days" :zoom="zoom" :density="density" :zone="zone"
                  :judge="judge" :dimmed="dimmed" :slot-preview="slotPreview" :loading="loading" :handle="timeline"
                  :label="__('Technicians and their jobs')" :corner="__('{0} technicians', [resources.length])"
                  :count-text="countText" @move="onMove" @resize="onResize" @place="onPlace" @slot="onSlot"
                  @refuse="onRefuse" @open-day="openDay">
  <template #empty><EmptyState … /></template>
</ResourceTimeline>
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `resources` | `TimelineResource[]` | required | rows: `id`, `name`, `group?`, `image?`, `hours?` (`WeekHours`), `subtitle?` |
| `items` | `TimelineItem[]` | required | `id`, `resource` (null: not given yet), `start`, `end` (ms), `title`, `label` (said aloud), `subtitle?`, `chips?`, `short?`, `icon?`, `details?`, `resizable?`, `link?`, `appearance?` (`ItemAppearance`: `tone`, `dashed`, `edge`, `muted`, `icons`, `accent`, `lines`) |
| `days` | `Day[]` | required | the days shown (`zoomDays(zoom, anchor)`) |
| `groups` | `TimelineGroup[]` | `[]` | headings rows sit under (collapsible) |
| `bands` | `TimelineBand[]` | `[]` | spans drawn behind the items: absences hatched, closed hours |
| `zoom` | `'day' \| '3days' \| 'week' \| '2weeks'` | `'day'` | hours, or capacity cells |
| `zone` | `string` | the person's | the time zone the axis is drawn in |
| `window` | `MinuteWindow \| null` | `null` (from everybody's hours, else 07:00–19:00) | the hours of a day shown |
| `step` | `number` | `15` | the snap in minutes |
| `density` | `'compact' \| 'normal' \| 'comfortable'` | `'normal'` | row height |
| `hourWidth` (`v-model:hourWidth`) | `number \| null` | `null` (fit the width) | px per hour at the Day zoom, Ctrl/⌘+wheel changes it |
| `selected` (`v-model:selected`) | `string[]` | `[]` | chosen items |
| `collapsed` (`v-model:collapsed`) | `string[]` | `[]` | folded groups |
| `judge` | `Judge \| null` | `null` | `(place) => Verdict` (`{ refuse?, warnings?, notes? }`): a refusal in red words puts the item back |
| `dimmed` | `(resource, { item, external }) => DimReason \| null` | `null` | while something is carried, why a row cannot take it: the row dims and says why; a drop there is refused, unless the reason is `{ text, soft: true }` (then `judge` decides) |
| `slotPreview` | `SlotPreview \| null` | `null` | where a drop on a row header or a cell would land, as the server says |
| `loading` | `boolean` | `false` | skeleton rows |
| `editable` | `boolean` | `true` | false: nothing moves (who only reads) |
| `now` | `number \| null` (ms) | `null` (the clock, every minute) | the now line |
| `label` | `string` | — | the grid's accessible name |
| `handle` | `TimelineHandle \| null` | `null` | from `useTimelineHandle()` |
| `headerWidth` | `number \| null` | `null` (240 px; 136 px under a 640 px box) | the row headers' width |
| `countText` | `(count: number) => string` | — | «4 jobs»: a capacity cell's count |
| `corner` | `string` | — | the top-left words |

**Events** `move(MoveChange)` (`item`, `from`, `resource`, `start`, `end`, `delta`, `copy`, `linked`, `via: 'pointer' | 'keyboard'`), `resize({ item, end,
via })`, `place({ external, resource, start, end, via })` (an item from outside, `handle.dragExternal`), `slot({ item,
external, resource, day, copy })` (dropped on a capacity cell), `slot-hover`, `refuse(reason, place)`, `open(item)`,
`open-day(day)`, `open-resource(resource)`, `update:selected`, `update:collapsed`, `update:hourWidth`, `gesture(on)`.

**Slots** `corner`, `empty`, `group-header({ group, count, collapsed, load })`, `row-header({ resource, load, dimmed })`,
`hover({ item })`.

**Keyboard** nothing lifted: arrows move the focus between items, Home/End the row's first and last, Space lifts, Enter
opens, Alt+→/← make it 15 minutes longer or shorter. Lifted: ← → 15 minutes (Shift: an hour; in cells a day), ↑ ↓ a
row, Shift+↑/↓ the day before or after, Enter or Space drop (Alt: a copy), Escape or Tab put it back. Each step is said
aloud. **Phone** a touch drags after a 250 ms hold; edge autoscroll; row headers narrow to 136 px. **Live**
`/boilerplate/kit/scheduler` (`pages/kit/SchedulerDemo.vue`), `pages/dispatch/DispatchBoard.vue`.

**Gotchas.** The component writes nothing: a `move` the page does not apply snaps back. Without `judge`, every place is
taken. `ResourceTimeline` from `@/kit` is an async component: a `ref` to it is empty until it loads — use the handle.
The prop's comment says 168 px on a phone; the code uses 136.

### `useTimelineHandle`

`useTimelineHandle()` → `{ gesture, bind, setGesture, dragExternal(event, item: ExternalItem), scrollToNow(), scrollToResource(id),
focusItem(id), cancel() }`. Pass it as `:handle`; then a list beside the board drags its rows in
(`<div @pointerdown="timeline.dragExternal($event, { id, duration: 90, title, label })">`), a toolbar scrolls to now, a search focuses an item. `gesture` is true while something is held (stop
refreshing the data then).

### `TimelineBlock`

Inside `ResourceTimeline` only: an item in hours, its words by width (`widthTier`), travel before it, icons, accent.
Internal (`@/kit/scheduler`, the guard's INTERNAL list); a page styles items through `appearance`.

### `TimelineCell`

Inside `ResourceTimeline` only: a resource's day in the week zooms, booked of open and a strip of the window
(`capacityCell`). Internal.

### `zoomDays`

`zoomDays(zoom, anchor, { weekends?, firstDay?, weekend? })` → the days a zoom shows from an anchor day;
`shiftAnchor(zoom, anchor, step)` moves by a zoom's width. Also in `@/kit`: `isHourZoom`, `windowFromHours`,
`dayWindows`, `createHourAxis`, `createCellAxis`, `pxPerHourFor`, `cellWidthFor`, `wallInstant`, `DEFAULT_WINDOW`,
`ZOOM_DAYS`, the layout helpers (`capacityCell`, `layoutRow`, `linkCounts`, `openOn`, `widthTier`, `rowHeightOf`,
`sumLoad`) and `ACCENT_BAR`, `itemClasses`, `barClass`.

### `dimOf`

`dimOf(reason: DimReason | null | undefined)` → `{ text, refuse } | null`: how the timeline reads a `dimmed` answer (a string refuses the drop; `{ text, soft: true }` only dims). For a page that shows the same reason elsewhere.

---

## The agenda

Resources in columns, time running down: a day's people side by side, a week of one person, the week of everybody.
`AgendaMode` (`kit/modes/agenda`) is the list mode built on these pieces (`defineCollection({ modes: ['agenda'] })`, see
kit-collection.md); a page builds on them by hand only for a board of its own. From **`@/kit/agenda`** (only `DayStrip`
is in `@/kit`).

### `AgendaGrid`

**For** the hours as a grid: columns are resources (or days), blocks in whole lines, a column greyed where it does not
work, its load under its name, a line for now. A click on empty time makes one there; a block carried shows where it
lands with the page's verdict; its lower edge pulled ends it earlier or later. **Not** a dispatch board over days
(`ResourceTimeline`), not a month (`AgendaMonth`).

```vue
<AgendaGrid :columns="layout.columns" :content="layout.content" @open="(item) => openRow(item.id)" />

<AgendaGrid :columns="layout.columns" :content="layout.content" :groups="layout.groups" :px-per-minute="pxPerMinute"
            :step="step" :editable="timed" :week="view === 'week'" :now="now" :ready="!loading" :judge="judge"
            @open="(item) => openRow(item.id)" @create="onCreate" @move="onMove" @resize="onResize" @place="onPlace"
            @refuse="onRefuse" @day="onDay" @group="onGroup" @busy="onBusy">
  <template #empty>…</template>
</AgendaGrid>
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `columns` | `AgendaColumn[]` | required | `key`, `day`, `who`, `kind: 'person' \| 'day'`, `title`, `subtitle?`, hours and load |
| `content` | `Map<string, ColumnContent>` | required | per column key: `items`, `bands` |
| `groups` | `AgendaGroup[]` | `[]` | headings over columns (the week of everybody) |
| `pxPerMinute` | `number` | `1.6` | the scale (`HEIGHTS`: compact 1.2, normal 1.6, large 2.4) |
| `step` | `number` | `15` | the snap |
| `selected` | `string \| null` | `null` | the item marked |
| `editable` | `boolean` | `true` | blocks move and are made |
| `week` | `boolean` | `false` | columns are days |
| `now` | `{ day, minutes } \| null` | `null` | the now line |
| `ready` | `boolean` | `true` | false: skeleton |
| `fallback` | `MinuteSpan` | 08:00–18:00 (480–1080 minutes) | the hours shown when no column has its own |
| `judge` | `({ column, start, end, id }) => AgendaVerdict \| null` | none | `{ blocks, warnings }`: a block refuses the place in words |

**Events** `open(item, column)`, `create({ column, start })`, `move({ item, from, to, start, end })`, `resize({ item,
column, end })`, `place({ carried, column, start, end })` (carried in from outside, `startCarry`), `refuse(reasons,
id)`, `day(day)`, `group(group)`, `busy(on)`. The grid writes nothing: the page applies each change. **Slot** `empty`. **Exposed** `scroller`,
`toThePoint()` (scroll to now or the first block), `busy`. **Keyboard** Escape cancels a carry. **Phone** a finger
drags nothing: the page's panel changes times. **Live** `/boilerplate/kit/agenda` (`pages/kit/AgendaDemo.vue`).

### `AgendaBlock`

Drawn by `AgendaGrid`: one block, its lines by height (`linesOf`), its look (`AgendaLook`: tentative, confirmed, active,
done, missed, cancelled), the preview while carried, refused in red. Props `item`, `lines`, `box`, `now`, `selected`,
`draggable`, `carried`, `preview`, `refused`; events `open`, `take`, `release`, `pull`. Never mounted by a page.

### `AgendaMonth`

A month: each day's entries as lines, «+3» when they do not fit, today ringed. Props `day`, `entries: Map<Day,
MonthEntry[]>`, `today`, `selected?` (`null`), `compact?` (`false`; a phone); events `day(day)`, `open(id)`.

### `WhosePicker`

Whose agenda: one, several, or all, from a menu with avatars. `v-model` (`string[] | string`), props `options: WhoseOption[]`,
`single?` (one only), `heading`, `all` (the button with nobody ticked), `many(n)` (with more than one), `empty?`.

```vue
<WhosePicker v-model="whose" :options="whoseOptions" :heading="__('Resources')" :all="__('All resources')"
             :many="(n) => __('{0} resources', [n])" />
```

### `TickFilters`

Filters as ticks in groups, behind one button that says how many are on («Filters, 2 on»). `v-model:
Record<string, string[]>`, prop `groups: TickGroup[]`.

### `startCarry`

`startCarry(event, what)` / `endCarry()` / `carried`: a row of a list beside the agenda carried onto the grid; the grid
emits `place` where it lands.

**`DayStrip`** is documented once, in [kit-display.md](kit-display.md#daystrip).

## Dispatch rules on the client

`import { workingSpans, conflictsOf, freeSlots } from '@/kit/tools/dispatch'` — pure, tested
(`tests/unit/dispatch.spec.ts`), the same answers the server gives, so a board judges a drop before asking.
The server decides again.

### `workingSpans`

`workingSpans(hours: WorkingHours[], from, to, zone?)` → the spans a resource works between two instants, or null
when it has no hours (`WEEKDAY_NAMES`). Span algebra: `overlaps`, `merge`, `subtract`, `clip`, `daysOf`, `dayspan`.

### `shadesOf`

`shadesOf(hours, away, from, to, zone?)` → the `Shade`s to draw behind a row (closed hours, absences), for `bands`.

### `conflictsOf`

`conflictsOf(span, plan, { exclude?, dueBy?, zone? })` → `Conflict[]` (`inactive`, `away`, `busy`, `hours`, `capacity`,
`due`): what a `judge` turns into a refusal or a warning. `dayLoad`, `loadByDay` give the load.

### `freeSlots`

`freeSlots(plan, minutes, since, { count = 3, days = 14, snap = 15, zone, exclude })` → the first free slots for a job
(«Find a slot»), for `slotPreview`. `snapUp`, `formatHours`, `formatDuration`. The zone defaults to the site's.

---

## Build plugins

Wired in `frontend/vite.config.ts`; a product keeps them. Not screen pieces, listed so nobody writes a second one.

### `brandHead`

`brandHead()` — in a build, replaces the tags between `<!-- brand:head -->` and `<!-- /brand:head -->` in `index.html`
(title, icon, phone icon) with Jinja over the boot's `brand_head`, so the page says the company's name from its first
paint (decision 0043 §13.3). The dev server keeps the static tags. Losing the markers fails the build.
`writeBrandHead`, `JINJA_HEAD`, `START`, `END` for the test.

### `datePickerLanguage`

`datePickerLanguage()` — points frappe-ui 1.3's date pickers' month names, weekday names (the header's letter and the
name read aloud), a day as read aloud («martedì 3 novembre 2026») and «Today»/«Now» at `kit/inputs/pickerWords.ts` (the
app's language), and gives frappe-ui's `weekStart` prop of `DatePicker` and `DateRangePicker` the site's first day for a
default (frappe-ui's own is `'sunday'`; a page may still pass `week-start`). `DateTimePicker` has no `weekStart`: its
calendar's fallback starts on the site's first day too. frappe-ui 1.3's typed phrases (`naturalLanguage`, left on) also
learn the Italian words in `naturalDate.ts`'s tables: «oggi», «domani», «dopodomani», «ieri» and the months, whole and
short («4 maggio», «12 dic 2025»); the English ones still work. Each change names the text it
replaces (`PICKER_CHANGES`); when a frappe-ui update moves it, the build says so and
`tests/unit/date-picker-language.spec.ts` fails, naming the file. Never patch `node_modules` by hand.

# The kit map: which piece for what the person is doing

Paths, pieces, live pages and decisions are NPM2's boilerplate's ([npm2-frappe-boilerplate](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate)).

**Contents**
- [Ask first](#ask-first)
- [The map, by what the person is doing](#the-map-by-what-the-person-is-doing)
- [frappe-ui's components](#frappe-uis-components)
- [Mounted once, not by a page](#mounted-once-not-by-a-page)

Every piece of `@/kit` (and `@/kit/chat`) by **what the person is doing**. This map comes **after** the design (founding
rule 31): first decide the best experience for the part, with its alternatives and its why; then look here for the piece
that gives it. Where the kit's piece gives less than the design, improve it in the kit; where none exists, create it there
(AGENTS.md rule 13); never by hand in a page, and never settle for a piece only because it works. Live: a word is a catalogue route `/kit/<word>` under the app's base (index: `/kit`); a
path is under `frontend/src/pages/` (`kit/…`, `settings/…`: under `frontend/src/`). Each piece has its ``### `Name` ``
section in [kit-lists.md](kit-lists.md), [kit-modes.md](kit-modes.md), [kit-record.md](kit-record.md),
[kit-forms.md](kit-forms.md), [kit-display.md](kit-display.md) or [kit-domain.md](kit-domain.md) (a planner's design:
[kit-planner.md](kit-planner.md)); this file only routes.
Guard: `frontend/tests/unit/skill-kit-map.spec.ts` (a row per exported piece).

`@/kit` is an explicit barrel (decision 0076 §17): the declarations, the page pieces and the helpers this skill documents.
A name it does not export is imported from its module (`@/kit/feedback/ask`, `@/kit/navigation/commands`…), as its
section says («by path»). The examples (`pages/notes/`, `pages/examples/`, `pages/dispatch/`, the catalogue `/kit/…`)
exist only in the boilerplate (decision 0065): in a product each recipe's code stands on its own; to see an example
whole, read it in the boilerplate at the commit `.boilerplate.json` names
(`gh api repos/Npm2-Solutions/npm2-frappe-boilerplate/contents/<path>?ref=<commit>`).

## Ask first

Ask, and take the first yes:

- **Records on a list page of their own** (a DocType, or in memory)? `CollectionPage` + `useCollection(defineList({ doctype, … }))`
  in a `.ts` factory ([kit-lists.md](kit-lists.md#the-list-page)); its views are declared — `modes`, in order, and
  `opens` ([kit-modes.md › Choosing a page's views](kit-modes.md#choosing-a-pages-views)) —, and a view that moves things
  with its rules.
- **Rows inside a page** (a tab, a panel, a dialog)? `defineList({ rows: 'page', … })` + `<DataTable v-bind :rows>`; a
  short feed `modes: [{ kind: 'feed' }]`; rows under rows `subRows`. **A document's lines?** `defineLines` + `useLines(decl, { draft })`
  when they are saved with the document, `useLines(decl, { rows, door })` when each cell saves alone, then
  `<DataTable :lines>` ([kit-lists.md › A document's lines](kit-lists.md#a-documents-lines); the whole wiring:
  [domain.md](domain.md) §1).
- **Figures over records?** A report declared by the module (`analytics.py`), `useReport`, `KpiStrip`, `DashboardView`; a
  column's `aggregate` for a list's footer (decision 0052); never a sum of the loaded page.
- **One record?** `RecordPage` from `defineRecord`; beside a board or calendar `RecordPane`; from the List the row's popup
  (`peek: ['table']`); in a cell `RecordHoverCard`; on a phone always the page. A new kind of record is registered once
  (`registerRecord` in `src/records.ts`): ⌘K and the recents follow.
- **Changing a value that exists?** On a record's page nothing to wire: `defineRecord` is `edit: 'now'` and `RecordPage`
  builds the door (`useRecordDoor(view)` when the page's own code writes a field); a gesture in a row: a column with
  `edit: true` → `list.change`. **Creating?** The list's `create: { form }` over a declared form with its `words`; fields
  saved together in a window of the page's own: `FormDialog` + `useForm` + `DeclaredForm`; with sections or lines
  `RecordEditPage` + `EditBar`; guided `FormWizard`.
- **The steps of a process?** `Timeline` (not `ActivityTimeline`, a record's comments and changes). A value against its
  total `Meter`; work given to people over hours `ResourceTimeline`; a few options that need words `ChoiceCards`.
- **Files, signatures, print, numbers?** The record's `{ show: 'files' }` part, `{ show: 'signatures' }`,
  `standard.print`; one upload engine (`UploadField`, `UploadButton`, `useUploads`, `useSendFile`, `useFileDrop`); the
  server's declarations in [print.md](print.md).
- **An act** (a button that does something)? Declared, run by the kit's one runner (`useActs`; a method a rule may stop is
  sent with `postAct`); a question through `ask.confirm` / `ask.danger` / `ask.prompt` (`@/kit/feedback/ask`), never
  `dialog.*` directly.
- **A task done only in the field** (a day on site, an inspection's lines, a count; founding rule 18, decision 0082)? Its routes
  in the shell's `focus` frame (`meta.layout: 'focus'`, `useFocusFrame`), the job at hand `NowCard`, things one per screen
  `OneByOne` (gone through twice: its `passes`), the answer the large `ToggleGroup`, the hour of what just happened `TimeSteps`, a wait that rings at its
  target `useKeptTimer`, a form kept on the device until it is sent `useKeptDraft`, rows of quantities (materials, waits,
  a count) `QuantityList`, the act `ActionBar`, the network `NetworkPill` over the product's queue (and, when it
  comes back, `NetworkReturn`, drawn by the frame)
  ([kit-display.md › Working in the field](kit-display.md#working-in-the-field)). An office page on a phone stays re-laid.

Never by hand: what founding rules 22 and 30 list (a `<table>`, a view switch, tabs, a status colour, a list's band), a
breadcrumb or a record header (`RecordPage`), a state (rule 17), a write past the kit's doors (`setValue.submit` from a
page), a CSV (the list's `export:` / `import:`). Retired pieces and old names: [kit-lists.md › Which one](kit-lists.md#which-one).

## The map, by what the person is doing

| Piece | Fits (not) | Live |
|---|---|---|
| **Many records of one kind** | | |
| `CollectionPage` | Every list page: its queues (if any), filters, modes, selection | `list` |
| `useCollection` | The list's state, from `defineList({ doctype })` | `list` |
| `defineList` | Every list, declared once (decision 0073): a whole page's (`doctype`, in a `.ts` factory, for `useCollection`) or a table's inside a page (`rows: 'page'`, or `rows: 'server'` with `:total`, for `<DataTable v-bind>`); `parts` takes pieces away (`'bare'`: headers and rows). Not a document's lines (`defineLines`) | `notes/collection.ts`, `settings/panels/MembersFirstSteps.vue` |
| `ListCount` | Count under rows that append, «Load more» | `data` |
| `TablePager` | Pages under a table, rows per page | `datatable` |
| `GridMode` | Cards of records known by a picture. Not `MediaGallery` | `list?mode=grid` |
| `SheetMode` (by path: `kit/collection/SheetMode.vue`) | Many rows and fields changed at once, as in Excel: declare `{ kind: 'sheet' }`, never import it — on a whole-page list, and inside a page on a `DataTable` with `edit` (decision 0079: its door or the page's draft, its columns in groups). Not «Edit…» (one value to many rows), not `edit: true` (a value at a time) | `one-list?mode=sheet`, `datatable?case=page` |
| **Stages** | | |
| `BoardMode` | Records moving through stages, cards dragged between lanes under the product's `moves` (designed first: [kit-modes.md › How to design a board](kit-modes.md#how-to-design-a-board)) | `board`, `examples/quotes.ts` |
| **Moving records under the product's rules** | | |
| `judgeMove` (by path: `kit/modes/moves.ts`) | The common contract of the views that move things (layers, judged and asked before writing, the product's method, undo only where allowed), for a product's own view; the list's door writes it (`kit/edit/changeInTurn.ts`, internal). The kit's board, tree and planner already keep it | `kit/modes/board/BoardMode.vue` |
| **Planning records on dates** | | |
| `CalendarMode` | Records by month, week, day. Not `AgendaMode` | `calendar` |
| `TimelineMode` | A Gantt, or rows by resource. Not `Timeline` | `timeline` |
| `RescheduleDialog` | «Reschedule…» without a pointer: the modes open it; a page only over a time piece of its own | `calendar` |
| `PeriodBar` | ‹ Today ›, the period and the views over a page's own time piece (a `ResourceTimeline` host): the modes draw it themselves | `scheduler` |
| `usePeriod` | The period a `PeriodBar` moves: title, ‹ › words, Today | `scheduler` |
| `useNowTick` | «Now» and today for a page's own time piece, one clock (30 s) | `scheduler` |
| `AgendaMode` (by path: `kit/modes/agenda/AgendaMode.vue`) | A column per resource, time running down | `agenda` |
| **Giving work to people or machines** | | |
| `PlannerMode` (by path: `kit/modes/planner/PlannerMode.vue`) | Records placed on people, vans, rooms over hours under the product's rules: a queue, «Find a place», the product's panes; declare `{ kind: 'planner', … }` (designed with [kit-planner.md](kit-planner.md)), never import it; its rules pure in `kit/modes/planner/planner.ts`. Not `TimelineMode` (phases), not `AgendaMode` (no rules) | `planner`, `kit/plannerDemo.ts` |
| `ResourceTimeline` | The planner's drawing, generic (resources, hours, capacity, bands in the page's words): by hand only for resources over time that are no list of records. Not `TimelineMode`; records of a list are `PlannerMode` | `scheduler` |
| `useTimelineHandle` | The page's handle into a `ResourceTimeline` | `scheduler` |
| **The next days** | | |
| `AgendaList` | The next days on a dashboard. Not `CalendarMode` | `examples/Dashboard.vue` |
| `DayStrip` | A week of days to tap on a phone (the calendar week, or from today with `start="today"` for a day in the field). Never tabs | `dispatch/MyDay.vue`, `field` |
| **A hierarchy** | | |
| `TreeMode` | A hierarchical DocType as a list mode, under the product's `moves`, `holds`, `maxDepth` (designed first: [kit-modes.md › How to design a tree](kit-modes.md#how-to-design-a-tree)); written by the product's `write` or `boilerplate/api/tree.py` for a declared tree; its rules pure in `kit/modes/tree/rules.ts` | `tree?demo=tasks` |
| `TreeView` | A tree the page holds itself, not a DocType | `tree` |
| `TreeMoveDialog` | «Move to…», or any place picked in a tree | `examples/complex/BomTree.vue` |
| `OrgChart` | People and their reports. Not things (`TreeView`) | `data` |
| **Rows inside a page** | | |
| `DataTable` | Rows in a tab, panel, dialog (`v-bind` a `defineList({ rows: 'page' })`); a feed; lines. Not a list page | `datatable` |
| `Cell` | One value drawn by its kind. Never a formatter of one's own | `cells` |
| `CellField` | A label and its cell. A block: `DescriptionList` | `cells` |
| `useCellData` | Rich cells read once per column; tables own one | `kit/cells/useCellData.ts` |
| `ChoicePick` | The one picker of a choice, status, level, link or person, everywhere (0070; its numbers, states and create in place: 0093). Never a `Select`/`Dropdown` of values | `datatable` |
| `ChoiceField` | A choice with its label and error, for a value the page holds (a filter, a setting, a window without a record); `multiple` for several. Never frappe-ui's `Select`/`Combobox`/`MultiSelect`/`Autocomplete` | `forms` |
| `PeoplePick` | Several people in a field. Never a `MultiSelect` of ids | `kit/files/control/RouteDialog.vue` |
| `DatePick` | The one picker of a date, everywhere (0070) | `datatable` |
| **A document's lines** | | |
| `defineLines` | Declares a document's lines: their table, fields, sub-lines, how a line comes in, the totals. Not page rows (`defineList`) | `lines` |
| `useLines` | The handle `DataTable :lines` binds: `{ draft }` saved with the document, `{ rows, door }` at once; the table draws «Add line», the conflicts and the totals | `lines` |
| `TotalsSummary` | Money totals of figures that are no lines | `lines` |
| **One record** | | |
| `defineRecord` | Declares a kind of record once | `notes/record.ts` |
| `registerRecord` (by path: `kit/record/registry.ts`) | The one step for a new kind of record (`src/records.ts`): links open it with its hover card, ⌘K finds it (`find` for what differs), its pages come back among the recents of ⌘K and of a section's home. Never a line of ⌘K's sources by hand | `records.ts` |
| `useRecord` | Reads a record with its states. Not `useDoc` | `record` |
| `useRecordDoor` | The record's door at once from its declaration, for a page whose own code writes a field. `RecordPage` builds it by itself | `notes/NoteDetail.vue` |
| `RecordPage` | A record with its own route, its fields written at once (`edit: 'now'`). Not `RecordPane` | `record` |
| `RecordStates` | Not found, denied, error, loading, off `RecordPage` | `record` |
| `RecordPanel` | The 20rem field panel, from the declaration; with `:edit` it draws the controls | `record` |
| `RecordSection` | A section of a record's body | `examples/CustomerRecord.vue` |
| `FieldRows` | A group of values a person sets, one aligned row each, in a `Panel` with its one indicator (decision 0103) | `kit/record/FieldRows.vue` |
| `FieldRow` | One value of a `FieldRows`: label and help at the left, the control at the right, the same column for all (decision 0103) | `kit/record/FieldRow.vue` |
| `RecordLayout` | Content and aside under `RecordPage` | `navigation` |
| `RecordPane` | A record beside a mode or in a `SplitView` | `examples/RequestsInbox.vue` |
| `usePeek` | `?peek=` preview outside the common list | `examples/Pipeline.vue` |
| `RecordHoverCard` | A record named in passing, on hover | `examples/customers.ts` |
| `RecordEditPage` | Sections and lines saved together | `examples/WorkOrderForm.vue` |
| `DescriptionList` | Read-only label/value pairs. Not `RecordPanel` | `editing` |
| **Steps of a process** | | |
| `Timeline` | **A process's steps**: who did what, what is next, what is late. Not `ActivityTimeline` | `display` |
| `Stepper` | Where one is in a wizard (`FormWizard`). Not `Timeline` | `forms` |
| **What happened to a record** | | |
| `ActivityTimeline` | **A record's comments and changes**. Not `Timeline` | `examples/TechnicianRecord.vue` |
| `CommentComposer` | A comment with @mentions | `examples/DocActivity.vue` |
| `FieldHistory` | One field's changes, «Put back» | `examples/TechnicianRecord.vue` |
| `DiffView` | Two versions of a text, line and word | `display` |
| **Whether something is in order** | | |
| `ConditionGrid` | One record's conditions, thing by thing | `display` |
| `ValidityBars` | When documents run out, today dashed | `display` |
| **Running an act** | | |
| `useActs` | An act on records anywhere: its question, its undo, delete with Undo. The kit's pieces call it | `datatable?case=acts` |
| **Past a rule's block** | | |
| `useBlockedAct` | The engine under `postAct` (a page sends with `postAct`); its own only in memory | index |
| `WaiverDialog` | «Go ahead anyway»; the shell mounts the one `postAct` opens | index |
| `OutcomeList` | What the rules said about an act: the six words, where a missing datum is written, «Why?»; with a `draft`, the reasons in the window that acts (0086) | index |
| `WhyAnswer` | The «Why?» of an answer, its trace beside the button: in a table cell or a panel. `OutcomeList` draws its own | index |
| `WaivedMark` | «Waived» on a record, each waiver on a click | index |
| **Changing a value that exists** | | |
| `useRecordEdit` | Saved at once, field by field. Not `useDraft` | `editing` |
| `useEditKeys` | Ctrl/⌘+S over a door, off `RecordPage` | `examples/complex/InvoicingSettings.vue` |
| `EditField` | One field of a record, written at once | `editing` |
| `SaveIndicator` | The one «Saving… · Saved · Retry». No toast | `editing` |
| `LinkField` | A link: title, search, «Create “…”» | `look` |
| `SoftLinkField` | A link while its module is on (0037) | `dispatch/JobCustomer.vue` |
| `InlineEdit` | The kit's title changed in place | `forms` |
| `useRowMarks` | Rows that each save at once, with marks | `kit/edit/rowMarks.ts` |
| `usePageUndo` | The page's one undo stack (Ctrl/⌘+Z) | `examples/complex/Bookings.vue` |
| `FieldErrorText` | An error under a control without `error` | `quotes/QuoteRecord.vue` |
| **Creating, or fields saved together** | | |
| `defineForm` | Declares a form once from the DocType, with its window's words; a list's «New …» is `create: { form }` | `instruments/form.ts` |
| `useForm` | A declared form's draft, for a window or edit page of the page's own | `examples/WorkOrderForm.vue` |
| `DeclaredForm` | Draws a declared form's part | `examples/WorkOrderForm.vue` |
| `FormDialog` | A few fields saved together in a window | `editing` |
| `WindowFrame` | Every other window: a question with a field, one to read, a few steps (at most three). Which one when: [windows.md](windows.md) | `windows` |
| `useDraft` | A draft saved at the end. Not `useRecordEdit` | `editing` |
| `EditBar` | An edit page's bar: state, Discard, outcomes | `lines` |
| `ErrorSummary` | The form's errors, each a link | `states` |
| `DraftCopy` | «Unsaved draft from 10:42 · Resume» | `states` |
| `useUnsavedChanges` | The one «Leave without saving?» | `states` |
| `FormWizard` | Answers decide the next questions | `forms` |
| `FormSkeleton` | A form while its data loads | `navigation` |
| `useFieldSize` | `lg` on phones, `sm` elsewhere | `editing` |
| **A few options** | | |
| `ChoiceCards` | Options that need explaining, as cards | `forms` |
| `ProposedValue` | A decisive field left empty: «Proposed: …» and «Use it»; `from="ai"` for an AI's proposal (0109). Never a default written | index |
| `AiMark` | Under a field an AI wrote, while the value is still the AI's: «Read by the AI · page 2: check it» (0109) | index |
| `ItemsPick` | Several things with a state, not people | `/examples/showcase/job/JOB-2026-0418` |
| `ToggleGroup` | Pressed-or-not buttons; `size="lg"` (64 px, the word under the icon) with a `theme` per option for an answer given on site with gloves (Acceptable · Not acceptable · Not done). Never a view switch, nor a mode of the work (`OneByOne`'s `passes`) | `field` |
| **Dates, times, periods** | | |
| `DateField` | A date typed by parts in the site's order: a `datetime` field's date half, a page's own date that is no field. A form's or a record's date field is `DatePick` | `forms` |
| `TimeField` | A time, typed on the site's clock | `forms` |
| `TimeSteps` | The hour of what just happened, with − and + by 5 minutes, never after now, for a gloved thumb (the arrival on site, a wasted trip). Not a time typed at a desk (`TimeField`) | `field` |
| `DateCalendar` | A month grid always on screen. Not a field | index |
| `DateRangeCalendar` | A period on a visible month grid | index |
| `PeriodPicker` | A report's or filter's period, presets | `forms` |
| **Numbers, codes, words, colours** | | |
| `NumberInput` | A number or money. Never `type="number"`; in the field `size="xl"` (− and + of 56 px) | index |
| `MaskedInput` | IBAN, partita IVA, codice fiscale, CAP | `forms` |
| `PinInput` | A short code, a box per character | index |
| `TagsInput` | Free values as chips. Known: `ChoiceField multiple` | index |
| `ColorPicker` | A colour for a label; swatches first | index |
| **Some of many, conditions** | | |
| `PickList` | Some items and their order | `data` |
| `TreeSelect` | Nodes of a hierarchy in a field | `forms` |
| `FilterBuilder` | Nested and/or conditions. Not a list's filters | `data` |
| **Files and folders** | | |
| `RecordFiles` | A record's files, body part `{ show: 'files' }` | `record-files` |
| `useRecordFiles` | The calls behind `RecordFiles` | `kit/files/useRecordFiles.ts` |
| `AddFilesWindow` | «Add file»: the one window for it | `documents/DocumentsPage.vue` |
| `FolderBrowser` | Frappe's file folders (My files) | `files` |
| `FolderTiles` (by path: `kit/files/FolderTiles.vue`) | The folders inside the open one, drawn as folders (Documents). Not buttons | `documents/DocumentsPage.vue` |
| `useFolder` | The calls of a folder browser | `kit/files/useFolder.ts` |
| `UploadField` | A form field whose value is files | `forms` |
| `UploadButton` | One file from a button (a person's photo). Not a field | Settings › Profile |
| `useUploads` | Files a page sends: checked, queued, each a row. Not a form's field (`UploadField`) | `documents/DocumentsPage.vue` |
| `useSendFile` | One file sent as a row with Stop (a version, an import's file) | `documents/DocumentPage.vue` |
| `UploadRows` | Files on their way: progress, Stop, Retry, Remove | `record-files` |
| `useFileDrop` | Files dropped anywhere on a page. Not a drop area (`Dropzone`) | `record-files` |
| `Dropzone` | Files dropped or chosen, in one's own piece | `forms` |
| `AttachmentGrid` | Files a page holds, as tiles | `examples/SamplePhoto.vue` |
| `QrScanner` | A QR or barcode read by the camera | `display` |
| `useCamera` | The one way to open a camera | `kit/media/useCamera.ts` |
| `FolderTree` (by path: `kit/files/FolderTree.vue`) | The Documents page's tree | `documents/DocumentsPage.vue` |
| `FolderPickDialog` (by path: `kit/files/FolderPickDialog.vue`) | A Documents folder picked | `documents/DocumentPage.vue` |
| `DocumentGlance` (by path: `kit/files/DocumentGlance.vue`) | A document's quick look: its file beside its facts | `documents/DocumentsPage.vue` |
| **Pictures** | | |
| `MediaGallery` | Pictures and documents. Not records (`GridMode`) | `gallery` |
| `Lightbox` | A file full screen. Never a `Dialog` preview | `gallery` |
| `useAttachments` | A record's files as gallery items | `gallery` |
| `ImageCompare` | Before and after, a divider to drag | `display` |
| **Signing** | | |
| `RecordSignatures` | A record's signatures, `{ show: 'signatures' }` | `dispatch/record.ts` |
| `useRecordSignatures` | The calls behind `RecordSignatures` | `kit/sign/useRecordSignatures.ts` |
| `SignDialog` | A signature's confirmation | `kit/sign/SignDialog.vue` |
| `SignatureAdopt` | Setting one's signature or the stamp | Settings › Signature |
| `SignaturePad` | A drawn signature in a form (0035) | `forms` |
| **Figures** | | |
| `useReport` | A declared report run on the server | `examples/lists/Revenue.vue` |
| `ReportTable` | A report as a table, figures as links | `analytics/ReportPage.vue` |
| `ReportChart` | A report as a chart. Not `ChartPanel` | `examples/lists/Revenue.vue` |
| `useReportTiles` | A page's figures in one call | `examples/lists/Today.vue` |
| `KpiStrip` | 1–6 figures vs the period before; over a list, from a report the module declares (`<module>/analytics.py`, 0052) | `examples/types/JobsWorklist.vue` |
| `DashboardView` | A dashboard a module declares | `analytics/DashboardPage.vue` |
| `PivotTable` | A pivot of data in memory | `examples/Reports.vue` |
| `ChartPanel` | A card for frappe-ui's charts | index |
| `Meter` | A value against its total | `display` |
| `MeterGroup` | Parts of a whole on one bar | `display` |
| `ProgressRing` | A share as a ring (a card, a checklist) | `display` |
| `Gauge` | A reading with a safe range | `display` |
| `Sparkline` | A small chart without axes | `display` |
| **Who someone is** | | |
| `UserChip` | A person: face and name; `:user` finds both from the id | `display` |
| `UserCard` | A person as a card with acts; `:user` as `UserChip` | `display` |
| `AvatarGroup` | Faces with «+N» (who is assigned) | index |
| `useFace` | One user's name and picture from their id, for a piece of one's own. A plain face and name: `UserChip :user` | `kit/display/useFaces.ts` |
| `useFaces` | Several users' names and pictures, one call for all | `kit/display/useFaces.ts` |
| `Chip` | A dot or count on an avatar | `display` |
| **Status or level** | | |
| `ValueFace` | One status, level, person or choice drawn as everywhere (badge, dot, face). In a list: `Cell`; a status alone: `StatusBadge` | `display` |
| `EmptyValue` | An empty value: «—», heard «Empty». Never a dash of one's own | `display` |
| `StatusBadge` | A status from the kit's map. Never a computed theme | `states` |
| `LevelBadge` | A rule's level (0028). Not a status | `settings/panels/RulePanel.vue` |
| `SimulatedTag` | What a demo only pretends to do: «AI · simulated» beside the result (0066) | `display` |
| `AiTag` | The AI's sign beside a block an AI made or reads: violet with the sparkles (0109). Never the sparkles on anything else | `display` |
| **Technical values** | | |
| `CodeBlock` | Code to read and copy | `display` |
| `JsonViewer` | JSON as a searchable tree | `display` |
| `CopyButton` | Copies a text, says «Copied» | `display` |
| `CopyableField` | A value to copy, not edit | `display` |
| `Highlight` | A text with search matches marked | `display` |
| `QrCode` | A QR code to scan, downloadable | `display` |
| **Waiting, nothing, errors** | | |
| `EmptyState` | An empty block by its cause, one next step (a list's own — first use, a queue, filtered to nothing — is drawn by the list itself: `ListEmpty`) | `states` |
| `ErrorState` | An error in the failed block, Retry | `states` |
| `ListSkeleton` | A list while it loads | index |
| `OfflineBanner` | The connection gone, what happens now | index |
| `NetworkPill` | The network always in view in a bar, with what the device holds (the product's queue: `setNetworkQueue`) and «To send» a tap away: in the `focus` frame. Not `OfflineBanner` (an office page, only when gone) | `field` |
| `NetworkReturn` | The network back: «Sending 3 things…», then «3 things arrived» or «2 arrived · 1 to fix» with «Open the queue», gone by itself once nothing is left to fix. The shell draws it (under the `focus` frame's bar, atop an office page). Not a toast (gone before it is read), not the pill alone (never says what arrived) | `field` |
| `JobProgress` | A long job's progress on the page | index |
| `TaskProgress` | A `startTask` background task (0049); stuck, Resume and Cancel (0084) | `tasks` |
| `useTask` | Following one background task (and the one that resumed it, 0084); `resumeTask` | `tasks` |
| `AnnouncementBanner` | A notice for everyone | `display` |
| **Acting** | | |
| `ActionBar` | The one solid act fixed under the thumb, at most one second act, a line of where things stand: a task in the field, and a page's foot on a phone; a gloved double tap never runs the act that took the tapped one's place, nor the same act again on the next thing (`on`). Not a record's solid act (`RecordPage` pins its own) | `field`, `dispatch/MyDay.vue` |
| `SplitButton` | A main act and its variants. Not the ⋯ | `navigation` |
| `OffButton` | A button that, off, says why (hover, focus, a screen reader; under it with `whyBelow`). Not a record's act (its `disabled` reason), not a menu item (`SplitButton`'s `reason`) | index |
| `ButtonGroup` | Related acts joined in one control | index |
| `ActionSheet` | The phone's menu of a row or page | index |
| `AppMenubar` | Desktop menus for an editor or tool | index |
| `Toolbar` | A row of tools, one Tab stop | index |
| `ToolbarButton` | A button of a `Toolbar` | index |
| `ToolbarSeparator` | A divider in a `Toolbar` | index |
| `ToolbarToggleGroup` | Toggle buttons in a `Toolbar` | index |
| `ShortcutHint` | A shortcut beside a menu row | `navigation` |
| `useOverlay` | A dialog or sheet from code, awaited | `navigation` |
| **Working in the field** (a task done only on site, decision 0082) | | |
| `useFocusFrame` | A page in the shell's `focus` frame (`meta.layout: 'focus'`) says its title and the level above ‹ leads to. Not a page of the office's shell (`AppPage`) | `field` |
| `NowCard` | The job at hand at the top of a day on site: when, where, what, what to bring, ready offline, Navigate and Call; a job over says so in the product's words (`ended`: Done, Wasted trip). Not a record's page (`RecordPage`), not a list of jobs | `field`, `dispatch/MyDay.vue` |
| `useKeptTimer` | A wait that rings at its target while the person goes on with other screens (PT's dwell, a coating curing): kept on the device, rung wherever the page is, shown small under the `focus` frame's bar with «Open»; `v-bind="dwell.bind"` on a `Timer`. Not a time on a job card (`Timer` with its own `v-model`) | `field` |
| `useKeptDraft` | A field form kept on the device until one act sends it (a day's end: hours, kilometres, waits, materials): per person, back after a reload or a phone put away, «Kept on this phone at 10:42», forgotten when sent and at sign-out (`forgetKept`, with the ticks and the timers). Not a record's fields saved on Save (`useDraft`, its copy in the tab), not an act already sent (the product's queue, `NetworkPill`) | `field` |
| `QuantityList` | Rows of a quantity each, filled on site: the materials used, the waits, a count's bins, a day sheet's own lines — a number between − and + of 56 px, a remove apart with Undo in its place, the usual things one tap each, a word typed; the page's own fields under a row. Not a document's lines in the office (`defineLines` + `DataTable :lines`), not things chosen without a quantity (`ItemsPick`) | `field` |
| `OneByOne` | Things done one per screen on the spot (an inspection's lines, a count, a checklist): ‹ 3 of 14 ›, the list to jump (with the page's act and groups: «Report a part found»), Undo after an auto-advance, «Skip for now»; the same items gone through more than once (`passes`: RT's exposures, then the reading), each pass with its own counts, place and end, chosen large at the top. Not a wizard whose answers decide the next (`FormWizard`), not a page's own switch of mode over it | `field` |
| **Layout** | | |
| `AppPage` | A page of its own (not a list, not a record): its header (`bar`, `title`, `hero` with 2–4 `figures`), its `width` (`narrow`, `normal`, `wide`, `full`), its tabs (`PageTab[]`, `?tab=`, on top or `tabsAt="side"`), its acts in the bar; in the `full` frame its ✕ (decision 0092). Not `CollectionPage`, not `RecordPage`, never a `max-w-*` or a `PageHeader` by hand | `kit/page` |
| `ToolPage` | The tool where a composed thing is made (a book, a report, a dashboard, a print layout): the `full` frame with ✕, the title, its status and one line in the bar, Undo and Redo (the page's), the acts; three panes that scroll on their own (the pieces, the work area, the chosen piece's properties); on a phone one pane at a time (decision 0095 §6). Not a record (`RecordPage`), not a page read top to bottom (`AppPage`) | `kit/tool` |
| `Panel` | A bordered block on a dashboard | `examples/Dashboard.vue` |
| `CollapsibleSection` | Content folding under its heading | index |
| `SplitView` | A list beside its detail | `examples/RequestsInbox.vue` |
| `SideSheet` | A side panel. Never a record (`RecordPane`) | index |
| `ResizablePanelGroup` | Panels resized and remembered | index |
| `ResizablePanel` | A panel of a `ResizablePanelGroup` | index |
| `ResizableHandle` | The handle between resizable panels | index |
| `PageAnchors` | «On this page» for a long page | `navigation` |
| `useFillHeight` | A pane fills to the window's bottom | `scheduler` |
| `useKeepInView` | A focused field stays above the keyboard | `examples/TechnicianRecord.vue` |
| `SectionHome` | A section's home: its work, first steps, figures, opened last (the one store of recents, `kit/navigation/recents.ts`, that ⌘K reads too). Never a dashboard | `dispatch/DispatchHome.vue` |
| **Learning the product** | | |
| `useTour` | The one guide runner (`startGuide`) | `navigation` |
| `HelpPanel` | The page's guides, first steps, news | `kit/guides/HelpPanel.vue` |
| `NewsCard` | What's new, once, to whom it concerns | `Home.vue` |
| `ChecklistCard` | A new workspace's first steps | index |
| **Settings** | | |
| `useSettings` | One level's settings. Never a Single | `registry/CustomerSettings.vue` |
| `SettingsSections` | A surface's settings in groups | `registry/CustomerSettings.vue` |
| `SettingRow` | One declared setting at one level | `kit/settings/SettingRow.vue` |
| `SettingSource` | Where a decided value came from | `dispatch/JobCustomer.vue` |
| `FromWhenDialog` | «From when?» for a dated setting | `registry/CustomerSettings.vue` |
| `OverridesDialog` | Who does otherwise than the company | `settings/panels/DeclaredPanel.vue` |
| `defineSetup` | Set-up data a module keeps in Settings, a line per DocType (rule 32). Not a menu list (`CollectionPage`) | `settings/setup.ts` |
| `SetupLists` | A module's tab of set-up lists; `settings/registry.ts` mounts it. Not `CollectionPage` | Settings › Sales |
| **Brand** | | |
| `BrandMark` | A brand's square mark, never cropped | `brand` |
| `BrandLogo` | A brand's wide logo, light or dark | `brand` |
| `BrandPair` | A place's two brands, as the server leads | `brand` |
| `BrandHead` | The brand atop the shell's bar: a link Home, never a menu | `layouts/nav/AppSidebar.vue` |
| `PersonMenu` | The person at the bar's foot, and their menu | `layouts/nav/PersonFoot.vue` |
| `RailFoot` | The rail's foot: the fold, the second brand, the person | `layouts/nav/AppRail.vue` |
| **Print and numbering** | | |
| `PrintSheet` | The server's printed page, sandboxed | Settings › Print |
| `SchemeBuilder` | A number's pieces, the next numbers | Settings › Numbering |
| `NumberHolder` (by path: `kit/numbering/NumberHolder.vue`) | The paper holding a refused number | `documents/DocumentPage.vue` |
| **Timing** | | |
| `Timer` | A stopwatch or countdown on a job; a stopwatch's `target` (a bar toward it, «Reached»). The ring at the target is `useKeptTimer`'s | `display`, `field` |
| **The assistant (`@/kit/chat`)** | | |
| `ChatPanel` | A whole chat, ready to place | `chat` |
| `useChat` | A conversation and its reply's state | `chat` |
| `useAgentContext` | Tells the assistant the page's record | `agent` |
| `ChatThread` | The messages, in one's own layout | `chat` |
| `ChatComposer` | Where a message is written | `chat` |
| `ChatUserMessage` | A message a person wrote | `chat` |
| `ChatAssistantMessage` | A reply with reasoning and tools | `chat` |
| `ChatMarkdown` | A reply's Markdown, stream-safe | `chat` |
| `ChatCodeBlock` | Code in a reply; elsewhere `CodeBlock` | `chat` |
| `ChatReasoning` | The model's reasoning, folded | `chat` |
| `ChatToolStep` | One tool the assistant used | `chat` |
| `ChatApproval` | An act on data awaiting approval | `chat` |
| `ChatSources` | Where a reply's facts come from | `chat` |
| `ChatSuggestions` | Starter prompts in an empty chat | `chat` |
| `ChatAttachments` | Files on a message or composer | `chat` |
| `ChatStatusLine` | The chat's state in one line | `chat` |
| `ChatFeedback` | A reply judged good or bad | `chat` |
| `ChatCopyButton` | Copy at the chat's size | `chat` |
| `ChatSessionList` | A person's conversations by day | `chat` |
| `AiTextAssist` | «Ask AI» beside a text field | `chat` |
| `useAiText` | One instruction on one text, streamed | `chat` |
| **Moving by hand** | | |
| `usePointerDrag` | Drag in one's own piece over drop zones, with a ghost; modes drag already | `examples/complex/ProjectTasks.vue` |
| `usePointerGesture` | A press that becomes a drag, read by coordinates (a time grid of one's own); `usePointerDrag` is built on it | `kit/modes/calendar/usePointerGestures.ts` |
| `useKeyboardMove` | The same move by keyboard; every drag has one | `examples/complex/ProjectTasks.vue` |
| `useAnnouncer` | The one live region saying each step | `examples/complex/ProjectTasks.vue` |
| `useCollectionDragging` | Tells the list a gesture is under way | `kit/collection/dragging.ts` |
| **Document control** | | |
| `DocumentControl` (by path: `kit/files/control/DocumentControl.vue`) | A document's state, route, revisions | `documents/DocumentPage.vue` |
| `ApprovalRoute` (by path: `kit/files/control/ApprovalRoute.vue`) | An approval route as it goes, drawn as `Timeline` | `kit/files/control/ApproveDialog.vue` |
| `RecordDocumentList` (by path: `kit/files/control/RecordDocumentList.vue`) | The documents a record requires | `documents/DocumentsPage.vue` |
| `RecordTransmittals` (by path: `kit/files/control/RecordTransmittals.vue`) | A record's transmittals, newest first | `documents/DocumentsPage.vue` |
| `ModuleDocumentBar` (by path: `kit/files/control/ModuleDocumentBar.vue`) | Top of a module record that is a document | its file |
| `DocumentTodos` (by path: `kit/files/control/DocumentTodos.vue`) | A person's to-dos on documents | `Home.vue` |

## frappe-ui's components

Where the kit has no piece, frappe-ui's own (1.3.0, `node_modules/frappe-ui/`). Every interactive element is a
frappe-ui component (raw HTML only for layout). Colour is `variant` + `theme` (on the kit a field's variant is the
ground's, rule 8). Two-way state is `v-model` (`v-model:open` on overlays, `v-model:query` on `Combobox`/`MultiSelect`).
Icons are literal classes (`lucide-pencil`). Slots are per component. Data goes through `useCall`, `useList`, `useDoc`,
`useDoctype`, `useNewDoc` (the v1 `createResource` is frozen). The API (props, slots, events, examples) is the package's
`src/components/<Name>/<Name>.api.md` and `<Name>.md`; the traps NPM2 met are in the file named here.

| You need | Use | Traps |
|---|---|---|
| Button, text, number, password, long text, label+error | `Button`, `TextInput`, `Password`, `Textarea`, `FormControl` | [inputs.md](inputs.md) |
| One of few / of many / many values | the kit's: `ChoiceField` (a value the page holds), `ChoicePick`/`LinkField`/`EditField` (a field's value), `DatePick`; frappe-ui's `Select`, `Combobox`, `MultiSelect`, `Autocomplete` only inside the kit (0093 §7: a test fails) | inputs.md |
| Yes-no | `Checkbox`, `Switch` | inputs.md |
| A date, a period, a time | the kit's: `DatePick` (a date field), `PeriodPicker` (a report's period), `DateField`/`TimeField` (typed by parts), `TimeSteps` (the hour of what just happened, in the field); frappe-ui's pickers only inside them | inputs.md, [kit-forms.md](kit-forms.md#a-date-a-time-a-period) |
| Files | only through the kit (`UploadField`, `UploadButton`, `useUploads`, `useSendFile`, `useFileDrop`), never `FileUploader` | [kit-forms.md](kit-forms.md#adding-files-in-a-form) |
| Status word, message, person, loading, progress | `Badge` (a status: `StatusBadge`), `Alert`, `Avatar` (a person: `UserChip`), `Skeleton`/`Spinner`, `Progress` | [display.md](display.md) |
| Modal, feedback, menu, anchored panel, phone sheet | `Dialog`, `toast`, `Dropdown`/`ContextMenu`, `Popover`/`Tooltip`, `BottomSheet`; a question: the kit's `ask` | [overlays.md](overlays.md) |
| Page head, tabs, hierarchy, shortcuts | the shell is the product's (a page draws only its header and body); `PageHeader`, `Tabs` (`TabButtons` only for a value), `Tree`, `useKeyboardShortcut` | [navigation.md](navigation.md) |
| Rows | the kit (`CollectionPage`, `DataTable`); `frappe-ui/list` only inside the kit | [kit-lists.md](kit-lists.md), [list.md](list.md) |
| Charts, rich text, code, palette | `frappe-ui/charts` in `ChartCard`, `frappe-ui/editor`, `frappe-ui/code-editor`, `CommandPalette` | [charts.md](charts.md), [editors.md](editors.md) |

## Mounted once, not by a page

In `App.vue`: `kit/feedback/RouteProgress.vue`, `kit/navigation/OverlayHost.vue`, `TourHost.vue`,
`kit/guides/GuidesHost.vue`, `kit/acts/WaiverHost.vue` (the one «Go ahead anyway» of `postAct`). `kit/transfer/ImportWizard.vue` is `/import/<DocType>`. Inside kit pieces:
`kit/mobile/SheetClose.vue`, `kit/record/RecordBanner.vue`, `kit/edit/DraftConflicts.vue`, `kit/forms/NewRecordDialog.vue`
(a list's «New …» from its `create: { form }`: `CollectionPage`, `SetupSection`), `kit/acts/ServerActDialog.vue` (opened by
`serverAct`, a list's act the server owns). Catalogue only (`/kit/states`):
`kit/forms/DialogFrame.vue` and `FormDialog`'s `frozen`.

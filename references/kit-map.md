# The kit map: which piece for what the person is doing

Paths, pieces, live pages and decisions are NPM2's boilerplate's ([npm2-frappe-boilerplate](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate)).

**Contents**
- [The map, by what the person is doing](#the-map-by-what-the-person-is-doing)
- [Mounted once, not by a page](#mounted-once-not-by-a-page)

Every piece of `@/kit` (`@/kit/chat`, `@/kit/scheduler`) by **what the person is doing**. For each part of a
screen take the best fit, not the first that works (founding rule 31); if none fits, build it in the kit (AGENTS.md rule
13), never by hand in a page. Live: a word is a catalogue route `/kit/<word>` under the app's base (index: `/kit`); a
path is under `frontend/src/pages/` (`kit/…`, `settings/…`: under `frontend/src/`). Each piece has its ``### `Name` ``
section in [kit-lists.md](kit-lists.md), [kit-collection.md](kit-collection.md), [kit-record.md](kit-record.md),
[kit-forms.md](kit-forms.md), [kit-display.md](kit-display.md) or [kit-domain.md](kit-domain.md).
Guard: `frontend/tests/unit/skill-kit-map.spec.ts` (a row per exported piece).

## The map, by what the person is doing

| Piece | Fits (not) | Live |
|---|---|---|
| **Many records of one kind** | | |
| `CollectionPage` | Every list page: views, filters, modes, selection | `list` |
| `useCollection` | The list's state, always with `defineCollection` | `list` |
| `defineCollection` | Declares a list page once, in a `.ts` file; `parts` takes pieces away (`'bare'`: headers and rows). Not `defineTable` | `notes/collection.ts` |
| `defineList` | One list, one declaration (decision 0073): a whole page's (`doctype`, for `useCollection`) or a table's inside a page (`rows: 'page'`, for `<DataTable v-bind>`), with one vocabulary. Takes the place of `defineCollection` and `defineTable`, whose names it reads as aliases while pages move | `instruments/collection.ts`, `settings/panels/MembersFirstSteps.vue` |
| `ListCount` | Count under rows that append, «Load more» | `data` |
| `TablePager` | Pages under a table, rows per page | `datatable` |
| `GridMode` | Cards of records known by a picture. Not `MediaGallery` | `list?mode=grid` |
| `SheetMode` (by path: `kit/collection/SheetMode.vue`) | Many rows and fields changed at once, as in Excel: declare `{ kind: 'sheet' }`, never import it. Not «Edit…» (one value to many rows), not `edit: true` (a value at a time) | `one-list?mode=sheet` |
| **Stages** | | |
| `BoardMode` | Records moving through stages, cards dragged between lanes | `board` |
| **Planning records on dates** | | |
| `CalendarMode` | Records by month, week, day. Not `AgendaMode` | `calendar` |
| `TimelineMode` | A Gantt, or rows by resource. Not `Timeline` | `timeline` |
| `RescheduleDialog` | «Reschedule…» on a bar; the mode opens it, not a page | `timeline` |
| `useTimeScale` | The time axis of a product's own mode | `kit/modes/timeline/useTimeScale.ts` |
| `AgendaMode` (by path: `kit/modes/agenda/AgendaMode.vue`) | A column per resource, time running down | `agenda` |
| **Giving work to people or machines** | | |
| `ResourceTimeline` | Dispatch: resources, hours, capacity, a queue. Not `TimelineMode` | `scheduler` |
| `useTimelineHandle` | The page's handle into a `ResourceTimeline` | `scheduler` |
| **The next days** | | |
| `AgendaList` | The next days on a dashboard. Not `CalendarMode` | `examples/Dashboard.vue` |
| `DayStrip` | A week of days to tap on a phone. Never tabs | `dispatch/MyDay.vue` |
| **A hierarchy** | | |
| `TreeMode` | A hierarchical DocType as a list mode | `tree` |
| `TreeView` | A tree the page holds itself, not a DocType | `tree` |
| `TreeMoveDialog` | «Move to…», or any place picked in a tree | `examples/complex/BomTree.vue` |
| `OrgChart` | People and their reports. Not things (`TreeView`) | `data` |
| **Rows inside a page** | | |
| `DataTable` | Rows in a tab, panel, dialog; a feed; lines. Not a list page | `datatable` |
| `defineTable` | Declares a page's table once; `parts`, the same key as the list's. Not `defineCollection` | `datatable?case=page` |
| `Cell` | One value drawn by its kind. Never a formatter of one's own | `cells` |
| `CellField` | A label and its cell. A block: `DescriptionList` | `cells` |
| `useCellData` | Rich cells read once per column; tables own one | `kit/cells/useCellData.ts` |
| `ChoicePick` | The one picker of a choice, status, level, link or person, everywhere (0070). Never a `Select`/`Dropdown` of values | `datatable` |
| `ChoiceFace` | A choice's value as the picker draws it (badge, dot, face). In a list: `Cell` | `datatable` |
| `PeoplePick` | Several people in a field. Never a `MultiSelect` of ids | `kit/files/control/RouteDialog.vue` |
| `DatePick` | The one picker of a date, everywhere (0070) | `datatable` |
| **A document's lines** | | |
| `defineLines` | Declares a document's lines. Not page rows (`defineTable`) | `lines` |
| `useLines` | The handle `DataTable :lines` binds | `lines` |
| `useLinesSource` | Lines saved with the document's draft | `lines` |
| `useLinesAtOnce` | Lines that each save at once | `lines?mode=row` |
| `LinesAdd` | «Add line», a section, the price list, a code | `lines` |
| `LinesTotals` | Totals under the lines, VAT by rate | `lines` |
| `LinesConflicts` | Lines someone else saved: keep theirs or mine | `lines` |
| `TotalsSummary` | Money totals of figures that are no lines | `lines` |
| **One record** | | |
| `defineRecord` | Declares a kind of record once | `notes/record.ts` |
| `useRecord` | Reads a record with its states. Not `useDoc` | `record` |
| `RecordPage` | A record with its own route. Not `RecordPane` | `record` |
| `RecordStates` | Not found, denied, error, loading, off `RecordPage` | `record` |
| `RecordPanel` | The 20rem field panel, from the declaration | `record` |
| `RecordSection` | A section of a record's body | `examples/CustomerRecord.vue` |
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
| **Past a rule's block** | | |
| `useBlockedAct` | Any act `check()` may block: catches the 417 | index |
| `WaiverDialog` | «Go ahead anyway»; only `useBlockedAct` opens it | index |
| `OutcomeList` | What the rules said about an act | index |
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
| `defineForm` | Declares a form once from the DocType | `instruments/form.ts` |
| `useForm` | A declared form's draft | `instruments/InstrumentsList.vue` |
| `DeclaredForm` | Draws a declared form's part | `examples/WorkOrderForm.vue` |
| `FormDialog` | A few fields saved together in a window | `editing` |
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
| `ProposedValue` | A decisive field left empty: «Proposed: …» and «Use it». Never a default written | index |
| `ItemsPick` | Several things with a state, not people | `/examples/showcase/job/JOB-2026-0418` |
| `ToggleGroup` | Pressed-or-not buttons. Never a view switch | index |
| **Dates, times, periods** | | |
| `DateField` | A form's date, typed in the site's order | `forms` |
| `TimeField` | A time, typed on the site's clock | `forms` |
| `DateCalendar` | A month grid always on screen. Not a field | index |
| `DateRangeCalendar` | A period on a visible month grid | index |
| `PeriodPicker` | A report's or filter's period, presets | `forms` |
| **Numbers, codes, words, colours** | | |
| `NumberInput` | A number or money. Never `type="number"` | index |
| `MaskedInput` | IBAN, partita IVA, codice fiscale, CAP | `forms` |
| `PinInput` | A short code, a box per character | index |
| `TagsInput` | Free values as chips. Known: `MultiSelect` | index |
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
| `useFolder` | The calls of a folder browser | `kit/files/useFolder.ts` |
| `UploadField` | A form field whose value is files | `forms` |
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
| `RecordSignatures` | A record's signatures, `{ show: 'signatures' }` | `dispatch/JobPane.vue` |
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
| `useListTotals` | A filtered list's totals, from the server; never a sum of the loaded rows | `kit/reports/useListTotals.ts` |
| `PivotTable` | A pivot of data in memory | `examples/Reports.vue` |
| `ChartPanel` | A card for frappe-ui's charts | index |
| `Meter` | A value against its total | `display` |
| `MeterGroup` | Parts of a whole on one bar | `display` |
| `ProgressRing` | A share as a ring (a card, a checklist) | `display` |
| `Gauge` | A reading with a safe range | `display` |
| `Sparkline` | A small chart without axes | `display` |
| **Who someone is** | | |
| `UserChip` | A person: face and name | `display` |
| `UserCard` | A person as a card with acts | `display` |
| `AvatarGroup` | Faces with «+N» (who is assigned) | index |
| `Chip` | A dot or count on an avatar | `display` |
| **Status or level** | | |
| `StatusBadge` | A status from the kit's map. Never a computed theme | `states` |
| `LevelBadge` | A rule's level (0028). Not a status | `settings/panels/RulePanel.vue` |
| `SimulatedTag` | What a demo only pretends to do: «AI · simulated» beside the result (0066) | `display` |
| **Technical values** | | |
| `CodeBlock` | Code to read and copy | `display` |
| `JsonViewer` | JSON as a searchable tree | `display` |
| `CopyButton` | Copies a text, says «Copied» | `display` |
| `CopyableField` | A value to copy, not edit | `display` |
| `Highlight` | A text with search matches marked | `display` |
| `QrCode` | A QR code to scan, downloadable | `display` |
| **Waiting, nothing, errors** | | |
| `EmptyState` | An empty block by its cause, one next step | `states` |
| `ErrorState` | An error in the failed block, Retry | `states` |
| `ListSkeleton` | A list while it loads | index |
| `OfflineBanner` | The connection gone, what happens now | index |
| `JobProgress` | A long job's progress on the page | index |
| `TaskProgress` | A `startTask` background task (0049) | `tasks` |
| `useTask` | Following one background task | `tasks` |
| `AnnouncementBanner` | A notice for everyone | `display` |
| **Acting** | | |
| `SplitButton` | A main act and its variants. Not the ⋯ | `navigation` |
| `ButtonGroup` | Related acts joined in one control | index |
| `ActionSheet` | The phone's menu of a row or page | index |
| `AppMenubar` | Desktop menus for an editor or tool | index |
| `Toolbar` | A row of tools, one Tab stop | index |
| `ToolbarButton` | A button of a `Toolbar` | index |
| `ToolbarSeparator` | A divider in a `Toolbar` | index |
| `ToolbarToggleGroup` | Toggle buttons in a `Toolbar` | index |
| `ShortcutHint` | A shortcut beside a menu row | `navigation` |
| `useOverlay` | A dialog or sheet from code, awaited | `navigation` |
| **Layout** | | |
| `Panel` | A bordered block on a dashboard | `examples/Dashboard.vue` |
| `CollapsibleSection` | Content folding under its heading | index |
| `SplitView` | A list beside its detail | `examples/RequestsInbox.vue` |
| `SideSheet` | A side panel. Never a record (`RecordPane`) | index |
| `ResizablePanelGroup` | Panels resized and remembered | index |
| `ResizablePanel` | A panel of a `ResizablePanelGroup` | index |
| `ResizableHandle` | The handle between resizable panels | index |
| `PageAnchors` | «On this page» for a long page | `navigation` |
| `MegaMenu` | Header navigation of a portal | index |
| `useFillHeight` | A pane fills to the window's bottom | `scheduler` |
| `useKeepInView` | A focused field stays above the keyboard | `examples/TechnicianRecord.vue` |
| `SectionHome` | A section's home: its work, first steps, figures, opened last. Never a dashboard | `dispatch/DispatchHome.vue` |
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
| `defineSetup` | Set-up data a module keeps in Settings, a line per DocType (rule 32). Not a menu list (`defineCollection`) | `settings/setup.ts` |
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
| `Timer` | A stopwatch or countdown on a job | `display` |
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
| `usePointerDrag` | Drag in one's own piece; modes drag already | `examples/complex/ProjectTasks.vue` |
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

## Mounted once, not by a page

In `App.vue`: `kit/feedback/RouteProgress.vue`, `kit/navigation/OverlayHost.vue`, `TourHost.vue`,
`kit/guides/GuidesHost.vue`. `kit/transfer/ImportWizard.vue` is `/import/<DocType>`. Inside kit pieces:
`kit/mobile/SheetClose.vue`, `kit/forms/DialogFrame.vue`, `kit/record/RecordBanner.vue`, `kit/edit/DraftConflicts.vue`.

# The map of the kit: which piece for what the person is doing

Every piece of `@/kit` (`frontend/src/kit/index.ts`, and the barrels pages import beside it: `@/kit/chat`,
`@/kit/scheduler`), grouped by **what the person is doing** on that part of the screen — never by what the piece looks
like. Founding rule 31 ([founding-rules.md](founding-rules.md) §31): before building a screen, read this map, list the
candidates for each part of the screen and pick the **best fit** for what the person does there — not the simplest piece,
not the first that works. If none fits well, the right piece is built in the kit (AGENTS.md rule 13), never a generic one
bent, never a drawing by hand in the page.

How to read a row: the piece; when it fits and when it does **not** (with the neighbour it is mistaken for); where to see it
live. Live routes are the catalogue's, under the app's base (`/boilerplate/kit/…` in the boilerplate; `/kit` is the index of
them all, System Managers and developer mode); where there is no route, an example file under `frontend/src/pages/`.
This map stays at the level of purpose: the options, modes and slots of each piece are in its area's reference, named
under each heading — [kit-lists.md](kit-lists.md), [kit-collection.md](kit-collection.md), [kit-record.md](kit-record.md),
[kit-forms.md](kit-forms.md), [kit-display.md](kit-display.md) and [kit-domain.md](kit-domain.md); the section of `docs/KIT.md` (Italian)
named beside them.

**The guard.** `frontend/tests/unit/skill-kit-map.spec.ts` fails, naming the piece, when a component or a `use*` /
`define*` composable exported from those barrels is not named here in backticks, and when a row here names a piece the kit
no longer has. A new piece is added here, under its purpose, in the commit that exports it. Pieces only another piece
draws (a board's card, a timeline's block, a line's save mark) are not rows: the test lists them, each with why.

## Before you build: the questions

For each part of the screen, ask «what is the person doing here?» and go to its heading:

| The person is… | Go to |
|---|---|
| going through many records of one kind: finding, filtering, opening, changing many at once | [Many records](#going-through-many-records-of-one-kind) |
| moving work from one stage to the next | [Stages](#moving-work-from-stage-to-stage) |
| planning in time: when things happen, on dates | [Planning](#planning-in-time-records-on-dates) |
| giving work to people or machines over hours and days | [Dispatch](#giving-work-to-people-or-machines-over-time) |
| seeing the next days at a glance, picking a day on a phone | [Next days](#seeing-the-next-days-at-a-glance) |
| walking a hierarchy, moving things inside it | [Hierarchy](#walking-a-hierarchy) |
| reading or changing rows inside a page (a record's tab, a panel, a dialog) | [Rows in a page](#reading-and-changing-rows-inside-a-page) |
| writing a document's lines and seeing its totals | [Lines](#writing-a-documents-lines) |
| working on one record: reading it, changing it, its acts | [One record](#working-on-one-record) |
| **following the steps of a process: who did what, what is next, what is late** | [Steps of a process](#following-the-steps-of-a-process) |
| reading what happened to a record: comments and changes | [History](#reading-what-happened-to-a-record) |
| checking whether something is in order, thing by thing, and until when | [In order](#checking-whether-something-is-in-order) |
| going past a rule's block, with a reason | [Rules](#going-past-a-rules-block) |
| changing a value of a record that exists | [At once](#changing-a-value-that-exists) |
| creating a record, or filling fields saved together | [On Save](#creating-a-record-or-filling-fields-saved-together) |
| choosing among a few options | [Few options](#choosing-among-a-few-options) |
| choosing a date, a time, a period | [Dates](#choosing-a-date-a-time-a-period) |
| typing a number, a code, a list of words, a colour | [Values](#typing-a-number-a-code-words-a-colour) |
| choosing some of many, putting them in order, writing a condition | [Some of many](#choosing-some-of-many-and-writing-conditions) |
| adding files and photos, browsing folders | [Files](#adding-files-and-browsing-folders) |
| looking at pictures, comparing them | [Pictures](#looking-at-pictures) |
| signing a document, setting a signature or the stamp | [Signing](#signing) |
| reading figures: totals, trends, a value against a budget | [Figures](#reading-figures) |
| seeing who someone is | [People](#seeing-who-someone-is) |
| reading a status, a level | [Status](#reading-a-status-or-a-level) |
| reading, comparing or copying technical values | [Technical values](#reading-and-copying-technical-values) |
| waiting, finding nothing, meeting an error, a long job | [States](#waiting-finding-nothing-meeting-an-error) |
| acting: one main act and its variants, menus, tools | [Acts](#acting-main-act-menus-tools) |
| arranging the page: panels, side by side, long pages | [Layout](#arranging-the-page) |
| learning the product | [Learning](#learning-the-product) |
| choosing how the company works (settings) | [Settings](#choosing-how-the-company-works) |
| seeing the product's and the company's brand | [Brand](#seeing-the-brand) |
| printing, numbering | [Print](#printing-and-numbering) |
| timing work | [Timing](#timing-work) |
| talking with the assistant | [Assistant](#talking-with-the-assistant) |
| moving things by hand (drag, keyboard) in a mode of one's own | [Moving](#moving-things-by-hand) |
| controlling a document's revisions, routes and sendings | [Document control](#controlling-a-documents-revisions-and-sendings) |

---

## Going through many records of one kind

Area: [kit-lists.md](kit-lists.md) and [kit-collection.md](kit-collection.md) · docs/KIT.md › Lista comune, Le colonne e le celle.

| Piece | Fits when — and when not | Live |
|---|---|---|
| `CollectionPage` | The page of a kind of records: views, search, quick filters, modes, selection with its bar, the count, the address. Every list page stands on it (decision 0025, answer 10). Not a block inside another page (`DataTable`). | `/kit/list`, `/kit/list-cases`, `/kit/one-list` |
| `useCollection` | The common list's state for `CollectionPage` (address, views, data, selection, writes, realtime). Always with `defineCollection`; never a list's state by hand. | `/kit/list` |
| `defineCollection` | Declares the list once, in a `.ts` factory: what it lists, columns, views, modes, acts, `bulkEdit`, `peek`, `export`/`import`. Not `defineTable` (rows inside a page). | `pages/notes/collection.ts` |
| `ListCount` | The one count under rows that page by appending («50 of 10,000+»). Drawn by the common list; not a footer of pages (`TablePager`). | `/kit/data` |
| `TablePager` | The pages under a table («1–50 of 1,284», rows per page). Drawn by `DataTable` and the common list; not for a list that appends (`ListCount`). | `/kit/datatable` |
| `GridMode` | The common list's Grid mode: cards of one height with a picture, for records recognised by their picture (products, equipment). Declared as a mode, never mounted by a page. Not for files (`MediaGallery`). | `/kit/list` (its Grid mode) |

## Moving work from stage to stage

Area: [kit-collection.md](kit-collection.md) · docs/KIT.md › Bacheca e trascinamento.

| Piece | Fits when — and when not | Live |
|---|---|---|
| `BoardMode` | Records that move through stages (a pipeline, a work queue): lanes by a field, cards dragged between them, «Move to…». Declared as a mode of the common list (`modes: [{ kind: 'board' }]`). Not to show a process's history (`Timeline`). | `/kit/board` |

## Planning in time: records on dates

Area: [kit-collection.md](kit-collection.md) (the modes) and [kit-domain.md](kit-domain.md) (the agenda grid) · docs/KIT.md › Calendario, Cronologia (Gantt e risorse), Agenda.

| Piece | Fits when — and when not | Live |
|---|---|---|
| `CalendarMode` | Records with a date or a span seen by month, week, day; moved by dragging or «Reschedule…». A mode of the common list (or `DataTable`'s `modes`). Not to give work to people (`TimelineMode` with `resourceField`, `ResourceTimeline`). | `/kit/calendar` |
| `TimelineMode` | A plan over time: a Gantt with dependencies, progress, milestones, the critical path; with `resourceField` rows by person or machine. A mode of the common list. Not the steps of one process (`Timeline`). | `/kit/timeline` |
| `RescheduleDialog` | «Reschedule…»: the same move as a drag, without a pointer. Opened by the modes; a page does not open it. | `/kit/timeline` |
| `useTimeScale` | The time axis of a timeline (days on screen, instant ↔ x). For a product's own mode (`registerMode`); never to draw a timeline beside the kit's. | `kit/modes/timeline/useTimeScale.ts` |
| `AgendaMode` (by path: `kit/modes/agenda/AgendaMode.vue`) | One column per resource, time running down; the week of one or of everybody. A mode of the common list (`kind: 'agenda'`). | `/kit/agenda` |

## Giving work to people or machines over time

Area: [kit-domain.md](kit-domain.md) · docs/KIT.md › Scheduler, Cronologia per risorsa.

| Piece | Fits when — and when not | Live |
|---|---|---|
| `ResourceTimeline` | A dispatch board: resources in rows, hours and days across, items dropped and moved, capacity, working windows, a queue dragged in. Not a plan of records without resources (`TimelineMode`), not a calendar. | `/kit/scheduler`; `pages/dispatch/DispatchBoard.vue` |
| `useTimelineHandle` | The page's handle into a `ResourceTimeline`: drag from a queue outside it, scroll, focus. Only with it. | `/kit/scheduler` |

## Seeing the next days at a glance

Area: [kit-display.md](kit-display.md) · docs/KIT.md › Dashboard, Agenda.

| Piece | Fits when — and when not | Live |
|---|---|---|
| `AgendaList` | The next few days on a dashboard, each a heading and its items by time, each a link. Not a full calendar (`CalendarMode`). | `/kit`; `pages/examples/Dashboard.vue` |
| `DayStrip` | A week of days to tap on a phone, to pick one day (a radio group). Never tabs, never a view switch. | `pages/dispatch/MyDay.vue` |

## Walking a hierarchy

Area: [kit-collection.md](kit-collection.md) · docs/KIT.md › Albero, Dati.

| Piece | Fits when — and when not | Live |
|---|---|---|
| `TreeMode` | A hierarchical DocType (accounts, locations, item groups) as the common list's tree mode, moved by dragging or «Move to…». Not rows that open into their parts (`DataTable` `subRows`). | `/kit/tree` |
| `TreeView` | A tree of rows a page holds itself (not a DocType's list): it shows, the page fetches and applies moves. Not for a DocType's records (`TreeMode`). | `/kit/tree` |
| `TreeMoveDialog` | «Move to…» in a tree: the new parent picked among the groups. With `TreeView` or a tree of one's own; the modes open their own. The same window picks a place for anything else (`title`, `hint`, `confirmLabel`); a Documents folder is `FolderPickDialog`. | `pages/examples/complex/BomTree.vue` |
| `OrgChart` | People and their reports as a chart of cards, top down; a compact list on a phone. Not a tree of things (`TreeView`). | `/kit/data` |

## Reading and changing rows inside a page

Area: [kit-lists.md](kit-lists.md) · docs/KIT.md › DataTable, Il DataTable dichiarato, Le colonne e le celle.

| Piece | Fits when — and when not | Live |
|---|---|---|
| `DataTable` | Rows inside a page (a record's tab, a dashboard panel, a dialog) or rows that are not records; a feed (`look="feed"`); rows under rows (`subRows`). Not a whole list page (`CollectionPage`); not a document's lines without `:lines`. | `/kit/datatable`, `/kit/cells` |
| `defineTable` | Declares a page's table once: columns, `edit` (in the row or its popup), acts, head, modes, window. Not the common list (`defineCollection`). | `/kit/datatable?case=page` |
| `Cell` | One value drawn by its kind, wherever the kit shows a value. A page writes a `Column`, rarely the cell; never a formatter of its own. | `/kit/cells` |
| `CellField` | A column's label and its cell (a card's line, a record's read-only field). Drawn by the kit's surfaces; for a block of such pairs use `DescriptionList`. | `/kit/cells` |
| `useCellData` | Rich cells (a count, the next to-do, a series) read once per column for the rows on screen. The common list and `DataTable` own one; a page rarely needs it. | `kit/cells/useCellData.ts` |
| `StatusPick` | A status changed where it stands: its badge with a chevron, every status as its badge. The cell registry's editor; never a `Select` of statuses in a row. | `/kit/datatable` |
| `PersonPick` | A person changed where they stand: their face and name, the people with their faces. The cell registry's editor. | `/kit/datatable` |
| `PeoplePick` | Several people chosen in a field (a step's signers, a team): each with face, name and ×, then «Add a person» with the search. Not one person (`PersonPick`); never a `MultiSelect` of ids (it shows ids, not people); not free words (`TagsInput`). | `kit/files/control/RouteDialog.vue` (Settings › Documents › Kinds › «Change…») |
| `ChoicePick` | A choice or a link changed where it stands: its text with a light chevron. Not for text typed (the gray box). | `/kit/datatable` |
| `DatePick` | A date changed where it stands: its text, a small calendar. | `/kit/datatable` |

## Writing a document's lines

Area: [kit-lists.md](kit-lists.md) · docs/KIT.md › Le righe di un documento.

| Piece | Fits when — and when not | Live |
|---|---|---|
| `defineLines` | Declares a document's lines (a quote's, an expense report's, a timesheet with `mode: 'row'`). Not rows of a page that are no document's lines (`defineTable`). | `/kit/lines` |
| `useLines` | The lines' handle `DataTable :lines` binds. Always with `defineLines`. | `/kit/lines` |
| `useLinesSource` | Lines saved with the document, in its draft (`useDraft`). Not lines that each save at once (`useLinesAtOnce`). | `/kit/lines` |
| `useLinesAtOnce` | Lines that each stand alone and save at once, line by line (an inspection's checks, a budget by phase). | `/kit/lines?mode=row` |
| `LinesAdd` | The ways a line comes in, under the lines: «Add line», a section, from the price list. | `/kit/lines` |
| `LinesTotals` | The totals under a document's lines, computed, VAT by rate. Not totals of figures that are no lines (`TotalsSummary`). | `/kit/lines` |
| `LinesConflicts` | The lines someone else saved while the person wrote, each with «Keep theirs · Keep mine». | `/kit/lines` |
| `TotalsSummary` | Money lines (subtotal, discount, VAT, total) fed by `computeTotals()` for figures that are not a lines kit's. A document's lines: `LinesTotals`. | `/kit/lines` |

## Working on one record

Area: [kit-record.md](kit-record.md) · docs/KIT.md › Le singole cose.

| Piece | Fits when — and when not | Live |
|---|---|---|
| `defineRecord` | Declares a kind of record once: title, status, facts, path, counters, panel, body, acts. Every record page, pane and card starts here. | `/kit/record`; `pages/notes/record.ts` |
| `useRecord` | Reads a record (or memory) with its states for the record kit. Not `useDoc` in a page. | `/kit/record` |
| `RecordPage` | A record people work on, arrive at by a link, with related records or a history: its own route. Its body is the page's own, designed for that kind of record (`#part-<key>`). Not a quick look from a list (`RecordPane`, the row's popup). | `/kit/record`; `pages/notes/NoteDetail.vue` |
| `RecordStates` | Not found, no permission, error, loading before a record shows; inside `RecordPage` already. Only for a record surface the kit does not draw. | `/kit/record` |
| `RecordPanel` | The 20rem panel of a record's fields; drawn by `RecordPage` and `RecordPane` from the declaration. Never assembled by hand into a page. | `/kit/record` |
| `RecordSection` | A section of a record's body (heading, count, rule) inside a `#part-<key>` slot, or a page that is no record. | `/kit/record`; `pages/examples/CustomerRecord.vue` |
| `RecordLayout` | The content column and the 20rem aside, under `RecordPage`. Never a record page built from it by hand (use `RecordPage`). | `/kit/navigation` |
| `RecordPane` | A record beside a board, a timeline, a calendar, an agenda, or docked in a tool (`SplitView`). Not the List's look (the row's popup), not a phone. | `/kit/states`; `pages/examples/RequestsInbox.vue` |
| `usePeek` | The preview `?peek=` outside the common list. The common list does it with `peek`. | `pages/examples/Pipeline.vue` |
| `RecordHoverCard` | A record named in passing (a link cell, a mention): a small card on hover and focus. Not for acts. | `pages/examples/customers.ts` |
| `RecordEditPage` | A new record or a document with sections and lines, saved together with `EditBar`. Not fields that stand alone (`RecordPage :edit`). | `pages/examples/WorkOrderForm.vue` |
| `DescriptionList` | Read-only label/value pairs drawn by the cells (a summary in a dialog, a popup's part). Not a record's panel (`RecordPanel` from the declaration). | `/kit`, `/kit/editing` |

## Following the steps of a process

Who did what, what is next, what is late: an approval route, a shipment's tracking, a request's way through offices.
Area: [kit-display.md](kit-display.md) · docs/KIT.md › Visualizzazione.

| Piece | Fits when — and when not | Live |
|---|---|---|
| `Timeline` | **Following the steps of a process: who did what, what is next, what is late** — events in order, each with its time, title, description and a marker by what it means (done, current, upcoming, error), said in words too; vertical, `horizontal` for a few steps across. A document's approval chain, a shipment's tracking. Not `ActivityTimeline` (a record's comments and changes); not `Stepper` (where a person is in a form they fill); not `TimelineMode` (records planned on dates). | `/kit/display` |
| `Stepper` | Where the person is in steps they walk themselves (a wizard: «Customer · Work · Parts · Review»), with done, skipped, errors. Drawn by `FormWizard`. Not the record of a process others move (`Timeline`). | `/kit/forms` |

## Reading what happened to a record

Comments and changes. Area: [kit-record.md](kit-record.md) · docs/KIT.md › Attività e commenti.

| Piece | Fits when — and when not | Live |
|---|---|---|
| `ActivityTimeline` | **What happened to a record: comments and changes**, oldest first; on a record page it is the activity part. Not the steps of a process (`Timeline`). | `/kit`; `pages/examples/TechnicianRecord.vue` |
| `CommentComposer` | Writing a comment with @mentions under the activity. The page sends what it emits. | `pages/examples/DocActivity.vue` |
| `FieldHistory` | Who changed one field and when, with «Put back»; beside a panel label (`RecordPage` puts it there). Not the whole record's activity. | `pages/examples/TechnicianRecord.vue` |
| `DiffView` | What changed between two versions of a text (a clause, a template), line by line and word by word. Not a record's field history (`FieldHistory`). | `/kit/display` |

## Checking whether something is in order

Thing by thing, and until when. Area: [kit-display.md](kit-display.md) · docs/KIT.md › Visualizzazione (decision 0046).

| Piece | Fits when — and when not | Live |
|---|---|---|
| `ConditionGrid` | One record's conditions thing by thing (a person's methods × certificate, authorisation, eyes), each thing's result, the act in the cell. Not rows of records (`DataTable`). | `/kit/display` («Conditions») |
| `ValidityBars` | When the documents that let a record work run out: a bar each to its end, today dashed. Not a plan of work (`TimelineMode`). | `/kit/display` |

## Going past a rule's block

Area: [kit-domain.md](kit-domain.md) · decision 0028 §8 (`kit/rules`); the recipe: founding rule 24.

| Piece | Fits when — and when not | Live |
|---|---|---|
| `useBlockedAct` | Running an act the rules may stop: catches the 417, opens «Go ahead anyway», sends again with the reasons. Every act that `check()` may block. | `/kit` |
| `WaiverDialog` | «Go ahead anyway»: the outcomes and a reason per block. Opened by `useBlockedAct`, never by a page. | `/kit` |
| `OutcomeList` | What the rules said about an act (blocks, warnings, not assessable), inside `WaiverDialog` or where a page shows outcomes. | `/kit` |
| `WaivedMark` | «Waived» on a record that went past a block, with each waiver on a click. | `/kit` |

## Changing a value that exists

Saved at once. Area: [kit-record.md](kit-record.md) and [kit-forms.md](kit-forms.md) · docs/KIT.md › Modificare: subito, il resto.

| Piece | Fits when — and when not | Live |
|---|---|---|
| `useRecordEdit` | The door of a record «at once»: each field written when committed, answered per field. Pass `:edit` to `RecordPage`. Not fields valid only together (`useDraft`). | `/kit/editing` |
| `useEditKeys` | Ctrl/⌘+S and the page's keys over a record door, on a surface `RecordPage` does not draw. | `pages/examples/complex/InvoicingSettings.vue` |
| `EditField` | One field of a record that exists, standing alone (panel, setting): its gray box, written at once. Never a `FormControl` bound by hand to a record. | `/kit/editing`, `/kit/look` |
| `SaveIndicator` | The one indicator of a surface: «Saving…», «Saved · Undo», «Not saved · Retry». Never a «Saved» toast, never `SavedNote`. | `/kit/editing`, `/kit/states` |
| `LinkField` | A field linking another record: its title, a search, «Create “…”». Not a `Combobox` of names by hand. | `/kit/look` |
| `SoftLinkField` | A link while its module is on, the same fields by hand while it is off (decision 0037). | `pages/dispatch/JobCustomer.vue` |
| `InlineEdit` | The kit's title changed in place (`RecordPage` uses it). A record's other values are `EditField` (gray means it can change): not for a page's own fields. | `/kit/forms` |
| `useRowMarks` | Rows inside a record that each change at once, each with its small mark, beside the surface's one `SaveIndicator`. | `kit/edit/rowMarks.ts` |
| `usePageUndo` | The page's one undo stack (Ctrl/⌘+Z): a page writing through its own call records its step here. Never a second Ctrl+Z listener. | `pages/examples/complex/Bookings.vue` |
| `FieldErrorText` | A field's error under a control that has no `error` of its own (choice cards, a group of checkboxes), in the one red. | `pages/quotes/QuoteRecord.vue` |

## Creating a record, or filling fields saved together

Saved on Save. Area: [kit-forms.md](kit-forms.md) · docs/KIT.md › Form dichiarati, Modificare: con Salva, Form e campi.

| Piece | Fits when — and when not | Live |
|---|---|---|
| `defineForm` | Declares a form once from the DocType's fields: sections, which fields, words, checks. Every new record's dialog and edit page. Never `FormControl`s bound one by one. | `/kit`; `pages/instruments/form.ts` |
| `useForm` | The declared form's draft (`initial`, outcomes). With `defineForm`. | `pages/instruments/InstrumentsList.vue` |
| `DeclaredForm` | Draws a declared form's part (`create` in a dialog, `edit` on an edit page). | `/kit`; `pages/examples/WorkOrderForm.vue` |
| `FormDialog` | A few fields saved together in a window: a new record with few fields, a section's «Edit», one change on a selection. Not more than one section (`RecordEditPage`). | `/kit/editing`, `/kit/list` |
| `useDraft` | The door of a draft: a dialog, an edit page, a wizard that saves at the end. Not fields that stand alone (`useRecordEdit`). | `/kit/editing` |
| `EditBar` | The bar of an edit page: where the draft stands, Discard and the outcomes, pinned at the foot. | `/kit/lines`, `/kit/states` |
| `ErrorSummary` | The form's errors above it, each a link to its field (from two errors). `FormDialog` and `EditBar` show it already. | `/kit/states` |
| `DraftCopy` | «You have an unsaved draft from 10:42 · Resume · Discard» on a page whose draft keeps a copy. | `/kit/states` |
| `useUnsavedChanges` | The one «Leave without saving?» question's words and answers (`askToLeave` asks it). Never a question of one's own. | `/kit/states` |
| `FormWizard` | A guided order where answers decide the next questions (a site survey, an onboarding), steps beside the form. Not a form that fits on one page. | `/kit/forms` |
| `FormSkeleton` | A form while its data loads (a dialog on a record, a panel). | `/kit/navigation` |
| `useFieldSize` | `lg` on phones (16 px, no iOS zoom), `sm` elsewhere, for controls a page draws. | `/kit/editing` |
| `useAutosave` | Deprecated with `SavedNote`: a setting is `useRecordEdit` through a door with `SaveIndicator`. Never in a new screen. | `/kit/forms` |
| `SavedNote` | Deprecated (decision 0022): `SaveIndicator`. Never in a new screen. | `/kit/forms` |

## Choosing among a few options

Area: [kit-forms.md](kit-forms.md) · docs/KIT.md › Form e campi, Input.

| Piece | Fits when — and when not | Live |
|---|---|---|
| `ChoiceCards` | Choosing among a few options that need explaining (a plan, a kind of visit): cards with a title, a line, an icon. Not a short list of plain words (frappe-ui's `Select`, `TabButtons`). | `/kit/forms` |
| `ItemsPick` | Choosing **several things that have a state** in a form or a window — instruments with their calibration, documents with their revision, tags in their colours: the chosen ones as rows with icon, line and `StatusBadge`, «Add…» with a search that shows each state, the ones that may not be chosen left out and said with why. Not people (`PeoplePick`), not one thing (`Select`, `ChoiceCards`), not free words (`TagsInput`). | `/examples/showcase/job/JOB-2026-0418` («Change crew…») |
| `ToggleGroup` | Pressed-or-not buttons: one value (like `TabButtons`) or several (weekdays, bold/italic). Never a switch between views of records (founding rule 30). | `/kit` |

## Choosing a date, a time, a period

Area: [kit-forms.md](kit-forms.md) · docs/KIT.md › Form e campi, Input.

| Piece | Fits when — and when not | Live |
|---|---|---|
| `DateField` | A date typed part by part in the site's order. For a form's date in an NPM2 product. | `/kit/forms` |
| `TimeField` | A time typed part by part, on the site's clock. | `/kit/forms` |
| `DateCalendar` | A month grid always on screen, to pick a day in a side panel or a scheduling page. Not a form's field (`DateField`, `DatePicker`). | `/kit` |
| `DateRangeCalendar` | A period on a month grid always on screen (leave, a booking). Not a report's period (`PeriodPicker`). | `/kit` |
| `PeriodPicker` | A report's or a filter's period: presets, a month, a quarter, a year, two days; fiscal years. | `/kit/forms` |

## Typing a number, a code, words, a colour

Area: [kit-forms.md](kit-forms.md) · docs/KIT.md › Form e campi, Input.

| Piece | Fits when — and when not | Live |
|---|---|---|
| `NumberInput` | A number or money in the site's format. Never a `TextInput type="number"`. | `/kit` |
| `MaskedInput` | A code written as it is read and checked: IBAN, partita IVA, codice fiscale, CAP, a pattern. | `/kit/forms` |
| `PinInput` | A short code one character per box (OTP, PIN). | `/kit` |
| `TagsInput` | Free values as chips: tags, e-mail addresses. Not a choice among known values (`MultiSelect`). | `/kit` |
| `ColorPicker` | A colour for a calendar, a label, a category: swatches first. | `/kit` |

## Choosing some of many and writing conditions

Area: [kit-forms.md](kit-forms.md) · docs/KIT.md › Dati, Form e campi.

| Piece | Fits when — and when not | Live |
|---|---|---|
| `PickList` | Choosing some items and putting them in order (a report's columns, a job's steps, a team). Not choosing without order (`MultiSelect`). | `/kit/data` |
| `TreeSelect` | One node (or several) of a hierarchy in a field: an account, a warehouse. Not browsing the tree (`TreeView`). | `/kit/forms` |
| `FilterBuilder` | Writing a rule of nested and/or conditions (a saved filter, a rule's scope). Not a list's filters (the common list's band). | `/kit/data` |

## Adding files and browsing folders

Area: [kit-domain.md](kit-domain.md) · docs/KIT.md › File di un record, Documenti, Cartelle, Form e campi (decisions 0034, 0050, 0054, 0055).

| Piece | Fits when — and when not | Live |
|---|---|---|
| `RecordFiles` | A record's files and documents, the body part `{ show: 'files' }`: one «Add file», drops, versions. Never a page's own file list for a record. | `/kit/record-files` |
| `useRecordFiles` | The calls behind `RecordFiles`; a page does not need it beside the part. | `kit/files/useRecordFiles.ts` |
| `AddFilesWindow` | «Add file»: one window for every way a paper comes (computer, recent, documents, my files, no file). The one way to add a file. | `pages/documents/DocumentsPage.vue` |
| `FolderBrowser` | Folders over Frappe's files (My files): tree, content, upload, move. Not the documents' register (the common list with `FolderTree`). | `/kit/files` |
| `useFolder` | The calls of a folder browser; with `FolderBrowser`. | `kit/files/useFolder.ts` |
| `UploadField` | A form field whose value is files (a request's photos in a dialog), checked and uploaded. Not a record's files (`RecordFiles`). | `/kit/forms` |
| `Dropzone` | Where files are dropped or chosen, emitting them, inside a piece of one's own. `UploadField` uses it. | `/kit/forms` |
| `AttachmentGrid` | Files the page already holds, as tiles with a preview. Not a record's attachments (`RecordFiles`). | `/kit`; `pages/examples/SamplePhoto.vue` |
| `QrScanner` | Reading a QR code or a barcode with the camera (a label, a delivery note), typing it where there is no detector. | `/kit/display` |
| `useCamera` | The one way the kit opens a camera. Never `getUserMedia` in a page. | `kit/media/useCamera.ts` |
| `FolderTree` (by path: `kit/files/FolderTree.vue`) | The Documents page's one tree: the register's views, the company's and the modules' folders. | `pages/documents/DocumentsPage.vue` |
| `FolderPickDialog` (by path: `kit/files/FolderPickDialog.vue`; with the pure `folderNodes`, `folderLabel`, `folderPath` of `kit/files/folderNodes.ts`) | A folder of the Documents tree chosen for something (link a document in another folder): the same tree, words and order as the page's, opened where the thing is now, the folders it cannot go to gray with why. Built on `TreeMoveDialog`; never a flat `Select` of folder names; not Frappe's File folders (`FolderBrowser`). | `pages/documents/DocumentPage.vue` («Link in another folder…») |
| `DocumentGlance` (by path: `kit/files/DocumentGlance.vue`) | The top of a document's quick look in the row's window. | `pages/documents/DocumentsPage.vue` |

## Looking at pictures

Area: [kit-domain.md](kit-domain.md) (gallery, lightbox, attachments) and [kit-display.md](kit-display.md) (`AttachmentGrid`, `ImageCompare`) · docs/KIT.md › Galleria, Visualizzazione.

| Piece | Fits when — and when not | Live |
|---|---|---|
| `MediaGallery` | A grid of pictures and documents, square tiles or an album. Not records with a picture (`GridMode`). | `/kit/gallery` |
| `Lightbox` | A picture, a PDF, a video full screen over the page. Never a `Dialog` preview of a file. | `/kit/gallery` |
| `useAttachments` | A record's files as gallery items, read as Frappe's form reads them. | `/kit/gallery` |
| `ImageCompare` | Two photos of the same thing, before and after, with a divider to drag. Not a gallery. | `/kit/display` |

## Signing

Area: [kit-domain.md](kit-domain.md) · docs/KIT.md › Firme e timbro (decision 0035).

| Piece | Fits when — and when not | Live |
|---|---|---|
| `RecordSignatures` | A record's signatures, the body part `{ show: 'signatures' }`: boxes, «Sign as…», «Withdraw…». Never boxes drawn by a page. | `pages/dispatch/JobPane.vue` |
| `useRecordSignatures` | The calls behind `RecordSignatures`. | `kit/sign/useRecordSignatures.ts` |
| `SignDialog` | The confirmation of a signature; opened by `RecordSignatures`. | `kit/sign/SignDialog.vue` |
| `SignatureAdopt` | Setting a person's signature image or the company stamp: scan, upload, draw; checked by the server. | Settings › Signature |
| `SignaturePad` | A signature drawn or typed as a picture in a form (a delivery's receipt). Not a signature of a document (`RecordSignatures`, decision 0035). | `/kit/forms` |

## Reading figures

Totals, trends, a value against a budget. Area: [kit-display.md](kit-display.md) · docs/KIT.md › Report, Dashboard, Visualizzazione (decision 0052).

| Piece | Fits when — and when not | Live |
|---|---|---|
| `useReport` | A report the module declares, run on the server. Never summing rows in the browser. | `pages/examples/lists/Revenue.vue` |
| `ReportTable` | A report as its table, each figure a link to the list filtered. | `pages/analytics/ReportPage.vue` |
| `ReportChart` | A report as a chart: bars, line, area, donut, heat map. Not a chart of data a page made up (`ChartPanel` with frappe-ui's charts). | `pages/examples/lists/Revenue.vue` |
| `useReportTiles` | A page's figures from the server in one call, for `KpiStrip`. | `pages/examples/lists/Today.vue` |
| `KpiStrip` | 1–6 figures as type in one strip, against the period before. Not a card per figure. | `/kit`; `pages/examples/Dashboard.vue` |
| `DashboardView` | A dashboard a module declares, figures, charts and saved reports. | `pages/analytics/DashboardPage.vue` |
| `useListTotals` | The totals of a list's whole filtered set, from the server. Never the loaded page summed. | `kit/reports/useListTotals.ts` |
| `PivotTable` | A pivot of data already in memory. Figures over records: `ReportTable`. | `/kit`; `pages/examples/Reports.vue` |
| `ChartPanel` | A chart's card with a height, for frappe-ui's charts. Not a report (`ReportChart`). | `/kit` |
| `Meter` | A value against its total (hours on a budget, stock in a bin), the numbers beside the bar. Not parts of a whole (`MeterGroup`). | `/kit/display` |
| `MeterGroup` | Parts of a whole on one bar with a legend (storage by kind, hours by job). | `/kit/display` |
| `ProgressRing` | A share as a ring, for a card's corner or a checklist's completion. | `/kit/display` |
| `Gauge` | One reading with a safe range (a machine's load, cash against a limit). Not progress to a total (`Meter`). | `/kit/display` |
| `Sparkline` | A small chart with no axes in a cell or a card. In a list, the cell kind `sparkline`. | `/kit/display` |

## Seeing who someone is

Area: [kit-display.md](kit-display.md) · docs/KIT.md › Visualizzazione.

| Piece | Fits when — and when not | Live |
|---|---|---|
| `UserChip` | A person: face and name, optionally a second line and a link. In a list, the cell kind `person`. | `/kit/display` |
| `UserCard` | A person as a small card with how to reach them and acts (a team page, an assignee panel). | `/kit/display` |
| `AvatarGroup` | Who is assigned or watching: overlapping faces with «+N». In a list, the cell kind `people`. | `/kit` |
| `Chip` | A presence dot or a count on the corner of an avatar or an icon. | `/kit/display` |

## Reading a status or a level

Area: [kit-display.md](kit-display.md) · docs/KIT.md › Visualizzazione (founding rule 30).

| Piece | Fits when — and when not | Live |
|---|---|---|
| `StatusBadge` | A status, coloured from the kit's map and translated with its context. Never a `Badge` whose theme the page computes. | `/kit/states` |
| `LevelBadge` | A rule's level (decision 0028). Not a status. | `settings/panels/RulePanel.vue` |

## Reading and copying technical values

Area: [kit-display.md](kit-display.md) · docs/KIT.md › Visualizzazione.

| Piece | Fits when — and when not | Live |
|---|---|---|
| `CodeBlock` | Code to read and copy, highlighted, with line numbers. | `/kit/display` |
| `JsonViewer` | A JSON value as a tree to open, search and copy (a payload, raw fields). | `/kit/display` |
| `CopyButton` | Copies a text, says «Copied». | `/kit/display` |
| `CopyableField` | A value to read and copy, not to edit: an ID, an IBAN, a key (hidden with `secret`). | `/kit/display` |
| `Highlight` | A text with the parts matching a search marked. | `/kit/display` |
| `QrCode` | A QR code to scan (a payment link, a device's page), downloadable. Not the public check's QR (the paper prints it). | `/kit/display` |

## Waiting, finding nothing, meeting an error

And long jobs. Area: [kit-display.md](kit-display.md) · docs/KIT.md › Stati, visualizzazione, mobile (docs/STATI.md).

| Piece | Fits when — and when not | Live |
|---|---|---|
| `EmptyState` | An empty block by its cause, at most one next step. The common list and the record draw theirs. | `/kit/states` |
| `ErrorState` | An error inside the block that failed, with Retry; the rest of the screen keeps working. | `/kit/states` |
| `ListSkeleton` | A list while it loads, in its shape. | `/kit` |
| `RecordSkeleton` | A record laid out by hand while it loads. A `RecordPage` draws its own (`RecordPageSkeleton`). | `/kit/navigation` |
| `OfflineBanner` | The connection gone, what happens to what the person does now. | `/kit` |
| `JobProgress` | A long job's progress and result on the page. A server task: `TaskProgress`. | `/kit` |
| `TaskProgress` | A background task of `startTask` where it was started (decision 0049). | `/kit/tasks` |
| `useTask` | Following one background task's state. | `/kit/tasks` |
| `AnnouncementBanner` | A notice for everyone who opens the page or the app (maintenance, a new feature). Not a record's state (the record's banner). | `/kit/display` |

## Acting: main act, menus, tools

Area: [kit-display.md](kit-display.md) · docs/KIT.md › Navigazione e sovrapposizioni, Layout e navigazione.

| Piece | Fits when — and when not | Live |
|---|---|---|
| `SplitButton` | A main act with a menu of its variants («Save ▾ Save and new»). Not unrelated acts (the ⋯). | `/kit/navigation` |
| `ButtonGroup` | Related acts joined in one control («Previous · Today · Next»). | `/kit` |
| `ActionSheet` | The phone's menu of a row or a page: large, labelled acts. The kit's lists and record page open theirs. | `/kit` |
| `AppMenubar` | Desktop menus (File · Edit · View) for an editor or a dense tool. Not an ordinary page. | `/kit` |
| `Toolbar` | A row of tools that is one Tab stop (an editor's formatting bar). | `/kit` |
| `ToolbarButton` | A button of a `Toolbar`. | `/kit` |
| `ToolbarSeparator` | A divider in a `Toolbar`. | `/kit` |
| `ToolbarToggleGroup` | Pressed-or-not buttons in a `Toolbar`. Never a view switch. | `/kit` |
| `ShortcutHint` | A shortcut beside a menu row or a button, named in the app's language. | `/kit/navigation` |
| `useOverlay` | Opening a component as a dialog or a side sheet from code and waiting for its answer. Never to open a record (`RecordPane`, the page). | `/kit/navigation` |

## Arranging the page

Area: [kit-display.md](kit-display.md) · docs/KIT.md › Layout e navigazione.

| Piece | Fits when — and when not | Live |
|---|---|---|
| `Panel` | A bordered block on a dashboard or a settings-like page. Not to box every section. | `/kit`; `pages/examples/Dashboard.vue` |
| `CollapsibleSection` | Content that folds under its heading (advanced options). | `/kit` |
| `SplitView` | A list beside its detail (an inbox, a queue), two screens on a phone. | `/kit`; `pages/examples/RequestsInbox.vue` |
| `SideSheet` | A panel from the side over the page (a filter panel, a long form keeping the list in view). Never a record (`RecordPane`). | `/kit` |
| `ResizablePanelGroup` | Panels a person resizes, remembered. | `/kit` |
| `ResizablePanel` | A panel of a `ResizablePanelGroup`. | `/kit` |
| `ResizableHandle` | The handle between resizable panels. | `/kit` |
| `PageAnchors` | «On this page» for a long page: the sections, the one being read marked. | `/kit/navigation` |
| `MegaMenu` | A header-led navigation of many areas (a portal). Inside the app the sidebar navigates. | `/kit` |
| `useFillHeight` | A pane that scrolls on its own fills to the window's bottom. | `/kit/scheduler` |
| `useKeepInView` | On a phone the field with the keyboard stays above it and above a pinned bar. | `pages/examples/TechnicianRecord.vue` |

## Learning the product

Area: [kit-display.md](kit-display.md) · docs/KIT.md › Primi passi e guide (decision 0039).

| Piece | Fits when — and when not | Live |
|---|---|---|
| `useTour` | The one runner of every guide; started with `startGuide`, never a tour of one's own. | `/kit/navigation` |
| `HelpPanel` | Help: this page's guides, first steps, what's new; mounted by `GuidesHost`. | `kit/guides/HelpPanel.vue` |
| `NewsCard` | What's new, once, to the people it concerns. | `pages/Home.vue` |
| `ChecklistCard` | Getting started: the few steps a new workspace needs, ticked by the server. | `/kit` |

## Choosing how the company works

Area: [kit-forms.md](kit-forms.md) · docs/KIT.md › Impostazioni dichiarate (decision 0038).

| Piece | Fits when — and when not | Live |
|---|---|---|
| `useSettings` | The settings of one level on a surface (a module's tab, a profile, a customer). Never a Single's fields. | `pages/registry/CustomerSettings.vue` |
| `SettingsSections` | A surface's settings in their groups, drawn from the declarations. | `pages/registry/CustomerSettings.vue` |
| `SettingRow` | One declared setting at one level; drawn by `SettingsSections`. | `kit/settings/SettingRow.vue` |
| `SettingSource` | Where a decided value on a record came from, and its chain. | `pages/dispatch/JobCustomer.vue` |
| `FromWhenDialog` | «From when?» for a dated setting. | `pages/registry/CustomerSettings.vue` |
| `OverridesDialog` | Who does otherwise than the company for a setting. | `settings/panels/DeclaredPanel.vue` |

## Seeing the brand

Area: [kit-display.md](kit-display.md) · [brand.md](brand.md) (decision 0043).

| Piece | Fits when — and when not | Live |
|---|---|---|
| `BrandMark` | A brand's square mark, never cropped. | `/kit/brand` |
| `BrandLogo` | A brand's wide logo, light or dark. | `/kit/brand` |
| `BrandPair` | A place's two brands as the server says who leads (the sign-in page). | `/kit/brand` |

## Printing and numbering

Area: [kit-domain.md](kit-domain.md) · docs/KIT.md › Stampa e numerazione (decision 0032).

| Piece | Fits when — and when not | Live |
|---|---|---|
| `PrintSheet` | A printed page shown in the app: the server's HTML, sandboxed. Never a drawing of the paper. | Settings › Print |
| `SchemeBuilder` | A number's pieces and the next numbers. | Settings › Numbering |
| `NumberHolder` (by path: `kit/numbering/NumberHolder.vue`) | Under a number's field the server refused: the paper that already has it. | `pages/documents/DocumentPage.vue` |

## Timing work

Area: [kit-display.md](kit-display.md) · docs/KIT.md › Visualizzazione.

| Piece | Fits when — and when not | Live |
|---|---|---|
| `Timer` | Time on a job card or a timesheet line: a stopwatch, counting up, counting down. Not a duration field. | `/kit/display` |

## Talking with the assistant

Area: [kit-domain.md](kit-domain.md) · docs/KIT.md › Chat e IA (decision 0033). From `@/kit/chat`.

| Piece | Fits when — and when not | Live |
|---|---|---|
| `ChatPanel` | A whole chat, ready to place: thread and composer over a `useChat`. Never a chat built from frappe-ui by hand. | `/kit/chat` |
| `useChat` | A conversation and its reply's state, over a transport. | `/kit/chat` |
| `useAgentContext` | Telling the assistant which record a page shows (a page not on `RecordPage`). Never the screen's text. | `/kit/agent` |
| `ChatThread` | The messages in a scrolling column, when the page lays out a chat of its own around it. | `/kit/chat` |
| `ChatComposer` | Where a message is written. | `/kit/chat` |
| `ChatUserMessage` | A message a person wrote. | `/kit/chat` |
| `ChatAssistantMessage` | A reply with its reasoning, tools, approvals, sources. | `/kit/chat` |
| `ChatMarkdown` | Markdown as a reply shows it, safe while streaming. | `/kit/chat` |
| `ChatCodeBlock` | Code in a reply; outside a chat, `CodeBlock`. | `/kit/chat` |
| `ChatReasoning` | The model's reasoning, folded. | `/kit/chat` |
| `ChatToolStep` | One tool the assistant used, as one line. | `/kit/chat` |
| `ChatApproval` | An act of the assistant that changes data, waiting for Approve or Deny. | `/kit/chat` |
| `ChatSources` | Where a reply's facts come from; a guide as «Show me». | `/kit/chat` |
| `ChatSuggestions` | Starter prompts in an empty chat. | `/kit/chat` |
| `ChatAttachments` | Files on a message or in the composer. | `/kit/chat` |
| `ChatStatusLine` | The chat's state in one line. | `/kit/chat` |
| `ChatFeedback` | A reply judged good or bad. | `/kit/chat` |
| `ChatCopyButton` | Copy at the chat's size; elsewhere `CopyButton`. | `/kit/chat` |
| `ChatSessionList` | A person's conversations by day, with a search. | `/kit/chat` |
| `AiTextAssist` | «Ask AI» beside a text field: improve, shorten, translate; replaces nothing until chosen. | `/kit/chat` |
| `useAiText` | One instruction on one text, streamed; behind `AiTextAssist`. | `/kit/chat` |

## Moving things by hand

In a product's own mode (`registerMode`). Area: [kit-collection.md](kit-collection.md) · docs/KIT.md › Il trascinamento comune.

| Piece | Fits when — and when not | Live |
|---|---|---|
| `usePointerDrag` | Dragging with mouse, pen and touch. The kit's modes already drag. | `pages/examples/complex/ProjectTasks.vue` |
| `useKeyboardMove` | The same move by keyboard (Space lifts, arrows, Enter drops). Every drag has one. | `pages/examples/complex/ProjectTasks.vue` |
| `useAnnouncer` | The one live region that says each step of a gesture. | `pages/examples/complex/ProjectTasks.vue` |
| `useCollectionDragging` | Tells the common list a gesture is under way, so realtime waits. | `kit/collection/dragging.ts` |

## Controlling a document's revisions and sendings

Area: [kit-domain.md](kit-domain.md) · decision 0057. Taken by path from `kit/files/control/`, not from the barrel.

| Piece | Fits when — and when not | Live |
|---|---|---|
| `DocumentControl` (by path: `kit/files/control/DocumentControl.vue`) | A document's control on its page: where it is, what came back, its route, its revisions. | `pages/documents/DocumentPage.vue` |
| `RouteProgress` (by path: `kit/files/control/RouteProgress.vue`) | A revision's approval route as it goes: steps, who signs, «n of m», lateness — the steps of a process, so drawn as `Timeline` draws them. | `kit/files/control/RouteProgress.vue` |
| `RecordDocumentList` (by path: `kit/files/control/RecordDocumentList.vue`) | The documents a record requires, one row each, their state from the server. | `kit/files/control/RecordDocumentList.vue` |
| `RecordTransmittals` (by path: `kit/files/control/RecordTransmittals.vue`) | A record's transmittals, newest first, the act each state asks. | `kit/files/control/RecordTransmittals.vue` |
| `ModuleDocumentBar` (by path: `kit/files/control/ModuleDocumentBar.vue`) | The top of a module's record that is a document (an ITP). | `kit/files/control/ModuleDocumentBar.vue` |
| `DocumentTodos` (by path: `kit/files/control/DocumentTodos.vue`) | What a person has to do on documents, on Home. | `pages/Home.vue` |

## Taken by path, not pieces of a page

Mounted once by the app or drawn by a kit piece: `kit/feedback/RouteProgress.vue`, `kit/navigation/OverlayHost.vue`,
`kit/navigation/TourHost.vue`, `kit/guides/GuidesHost.vue` (in `App.vue`); `kit/transfer/ImportWizard.vue` (the page
`/import/<DocType>`); `kit/mobile/SheetClose.vue` (the × of a phone's sheet); `kit/forms/DialogFrame.vue`,
`kit/record/RecordBanner.vue`, `kit/edit/DraftConflicts.vue` (inside `FormDialog` and the record kit).

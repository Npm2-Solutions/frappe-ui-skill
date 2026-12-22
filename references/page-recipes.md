# The recipes: each one's use, limits, piece and open points

A recipe is a known set of answers to the four questions of [page-types.md](page-types.md#the-four-questions) (decision
0095): the group, the way in, the mode, the tool. Each is *Guidance* on what fits; what the kit already draws for it
(header, states, selection bar) is fixed. A page that fits none is designed from the four answers and says them in its
design note (founding rule 31). Four recipes are new with 0095 and lean on pieces the kit does not have yet: each says
what is there today and what a product asks the boilerplate for (AGENTS.md rule 13), never a page's own copy.

**Contents**
- [List report](#list-report)
- [Worklist](#worklist)
- [Object page](#object-page)
- [Overview page](#overview-page)
- [Settings page](#settings-page)
- [Guided task (wizard)](#guided-task-wizard)
- [Quick create](#quick-create)
- [Planner](#planner)
- [Conversations](#conversations)
- [Builder](#builder)
- [Summary of one thing](#summary-of-one-thing)
- [Calendar to read](#calendar-to-read)

## List report
- **Answers** a group with the List (or another face); in by the page; no queues.
- **Header** the list's (title in the bar, «New», the band); the list's width.
- **Use when** the person browses or hunts records of one kind in a large set: filters, saved filters, export, a few modes.
- **Don't use when** the list answers «what first?» (Worklist) or the rows belong to one record (`DataTable` in the record).
- **Piece** `CollectionPage` + `defineList` with `doctype` in a `.ts` factory (`memorySource` without a DocType).
- **Example** `/examples/customers`, `/examples/invoices`.
- **No queues** (decision 0074): no tabs. The person narrows it with the quick filters and «Filter», keeps their own in
  «Saved ▾». A list with work to sort is a worklist.
- **Open** which quick filters ship (by the person's words); which columns fold first on a phone (`priority`); whether a
  second mode (board, calendar) earns its place; which pieces of the band and the table this list does without
  (`parts`, decision 0071; `'bare'`: headers and rows).

## Worklist
- **Answers** a group with its work queues as tabs; in by the page or a glance.
- **Header** the list's, its queues as the tabs under it; the list's width.
- **Use when** the person works through items that need action, most urgent first, and returns every day.
- **Don't use when** nothing is sorted by urgency (List report) or the person only reads figures (Overview page).
- **Piece** `CollectionPage` with `queues` in `defineList`. What a queue is and is not: [page-types.md ›
  Worklist](page-types.md#worklist), their one statement.
- **Example** `/examples/types/worklist` (service jobs); `/examples/lists/approvals` (expense reports).
- **Open** which queues the work really has (fewer is better; none is a list report) and their order (after «All»,
  where the list always opens); which count is red (`tone:
  'red'`, a delay to catch up); the row's one inline act, if any. Which figures earn the strip:
  [home-and-figures.md](home-and-figures.md#2-which-figures-earn-a-place).

## Object page
- **Answers** one thing; read and edit together (most kinds), or Edit / Review / Read by its state and the person.
- **Header** the record's (`RecordPage`): the state in the title, this person's next step as the one solid act.
- **Use when** one record is seen, changed and moved through its states.
- **Don't use when** a glance beside a list is enough (`RecordPane`, `peek`) or the record is only started (Quick create).
- **Piece** `RecordPage` from `defineRecord` (`status`, `path`, `evidence`, `acts`, `body`); values at once by default
  (`edit: 'now'`: the page builds the record's door; `useRecordDoor(view)` when the page's own code writes a field); a new
  one from its list's `create: { form }` (a declared form with its `words`); lines on Save with `useDraft` + `useLines`
  (the recipe in [domain.md](domain.md) §1); status moves on the server
  ([kit-record.md](kit-record.md#moving-a-record-through-its-states)).
- **The mode**: where people take turns on it (who writes, who approves), the kind's table of states and people on
  the server (`boilerplate/modes.py`, [kit-record.md › The record's mode](kit-record.md#the-records-mode-edit-review-read-decision-0095)):
  the page follows it, never a `readOnly(doc)` that asks who the person is. In Review the kit draws the comments under
  the header and the two acts on top.
- **Example** `/examples/types/object-page` (a service job: parts on Save, moves with Undo, a reason to cancel);
  `/examples/purchase-orders/<name>`; on a real DocType `pages/quotes/QuoteRecord.vue`.
- **Open** a side panel or the full width; tabs or one page read top to bottom; what goes in evidence (≤ 2).

## Overview page
- **Answers** several small groups on one page, each with its own face; in by the page of each thing.
- **Header** `bar` on Home, `normal` or `wide` by the columns; an area's own home `hero` (one per area).
- **Use when** one role needs cards across modules: a few figures, short lists, the next days, what changed.
- **Don't use when** the cards are one list cut in pieces (Worklist with queues) or a module's figures alone
  (`DashboardView` from its declaration).
- **Piece** `Panel`s laid by the page; `KpiStrip`, a `DataTable` feed (`modes: [{ kind: 'feed' }]`), `AgendaList`,
  `ActivityTimeline`, `NewsCard`, `ChecklistCard`; figures from `useReportTiles`.
- **Example** `/examples/dashboard`, `/examples/lists/today`; the product's own `Home.vue`.
- **Open** which card leads (one finding in a sentence, then the rest); how many cards (≤ 6); the phone's order. In a
  product the overview page is Home; another one only when NPM2 asks ([home-and-figures.md](home-and-figures.md)).

## Settings page
- **Answers** the groups of set-up data, in Settings; values that read and edit together.
- **Header** the Settings dialog's (`SettingsHeader`); never a page header of its own.
- **Use when** configuration or set-up data (units, reasons, price lists, numbering) is touched rarely, by few people.
- **Don't use when** the records are daily work (List report); a setting the code reads is a declared `Setting`
  ([settings.md](settings.md)), drawn for you by `DeclaredPanel`.
- **Piece** a panel in `frontend/src/settings/registry.ts` (`SettingsHeader` / `SettingsBody` / `SettingsRow`); set-up
  rows as a `DataTable` whose `defineList` says its `use` (`fill` with `edit: { fields, door }` where the work is typing
  them, else `browse`: the row's window); values with `useRecordEdit` +
  `SaveIndicator`. Set-up records with their own DocType and page are declared with `defineSetup` in
  `frontend/src/settings/setup.ts`: `SetupLists` draws them in their module's tab, not in the menu (rule 32).
- **Example** `/examples/lists/rates` (set-up rows), `/examples/invoicing-settings` (values with dependencies).
- **Open** one panel or a panel per kind; which rows are locked and why (`locked`, `readOnly`).

## Guided task (wizard)
- **Answers** Edit's empty state, designed in steps.
- **Header** `bar`, `narrow`; the steps under it.
- **Use when** a few steps are done once, in order, and an answer decides the next question.
- **Don't use when** the fields are independent (Quick create, or the record's own page) or the work repeats daily.
- **Piece** `FormWizard` with `useDraft` (inside `RecordEditPage` when it belongs to a record).
- **Example** `/examples/contracts/<name>/renew`.
- **Open** how many steps (3–5); what the summary step shows; where «Done» lands.

## Quick create
- **Answers** the window way in, for a new thing; then its page.
- **Header** the window's title names the task («New job»).
- **Use when** a record is started fast — the two or three facts that make it — and finished on its own page.
- **Don't use when** the record needs sections or many lines at birth (`RecordEditPage` + `EditBar`).
- **Piece** the list's `create: { form }` over `defineForm({ create: [...], words })`: the kit draws the window, its ⌘K
  entry, `?new` and the record's page after (decision 0076 §13). With first items as `ItemsPick` under the form, sent
  with the draft (a pick list is no lines editor), the window is the page's own: `create: { label, start }` opening
  `FormDialog` around `useForm(…)` + `DeclaredForm part="create"`; `@saved` routes to the page.
- **Example** `/examples/types/quick-create` («New job» with first parts, then the job's page).
- **Open** which fields are asked (the required ones and no more); whether «Create and add another» helps.

## Planner
- **Answers** a group with the calendar or planner face, the rules to move on the server; in by a glance.
- **Header** the list's; `frame="expand"` on its `CollectionPage` where people want the week's plan whole at times.
- **Use when** work is placed in time over people or resources: who is free, what overlaps, what moves.
- **Don't use when** dates are only a column (List report with a `due` cell) or the next days on a home (`AgendaList`).
- **Piece** a list's `planner` (people over hours, a queue, the product's rules: [kit-planner.md](kit-planner.md));
  `CalendarMode` / `TimelineMode` (records on dates); `AgendaMode` (a column per resource).
- **Example** `/kit/planner` (the reference declaration); `/kit/calendar`, `/kit/timeline`, `/examples/bookings`.
- **Open** the zoom that opens first; what a drag refuses and how it says so; the phone's list instead of the grid.

## Conversations
- **Answers** a group with the chat face; the conversation worked beside, the list staying open while one passes from
  one to the next. The conversation is itself a group of messages with the chat face: newest at the bottom, its «New» the
  box one writes in.
- **Header** the list's (title in the bar, the filter on top); the conversation's own head is the person or the thread.
- **Use when** people or threads are answered one after the other: a CRM's clients, an inbox, the messages of a job.
- **Don't use when** the rows are work to clear (Worklist: «beside, working» is for chat and mail only, decision 0095) or
  the messages are a record's history (its activity).
- **Piece** not in the kit yet (0095, the chat face): a row with a face, the name, the last message, the time, the unread
  count; a filter on top (all channels, or one) is a filter like any other. `kit/chat` (`ChatComposer`,
  `ChatAssistantMessage`, `ChatMarkdown`) is the assistant's; a product asks the boilerplate for the face.
- **Open** what a row shows second (the last message or the subject); what counts as unread; the phone's two pages.

## Builder
- **Answers** a composed thing (a book, a report, a dashboard, a bill of materials, a print layout): the tool in Edit;
  Review and Read apart, each its own shape.
- **Header** `bar` in the `full` frame (✕ and Esc back), `full` width; Read and Review take the thing's own header.
- **Use when** the person puts a thing together from pieces and needs to see it whole while doing it.
- **Don't use when** the thing is facts and lines (Object page: the page stays the same, only the controls change).
- **Piece** `ToolPage` (0095 §6, [kit-display.md › `ToolPage`](kit-display.md#toolpage)): the pieces on the left,
  the work area, the chosen piece's properties on the right, Undo and Redo of the page, saving by rule 12, in the
  `full` frame. The empty state is designed: pick a template, add the first
  pieces; later, back where one left off.
- **Open** which pieces exist and how they are added (drag, a list, a template); what the preview shows; the phone
  (usually Read only).

## Summary of one thing
- **Answers** one thing in Read: a big header and its figures from the server, then the groups that belong to it.
- **Header** `title` (`icon`, `status`, `subtitle`), `normal` or `wide`; `hero` only for an area seen whole.
- **Use when** one thing is seen whole, across what hangs on it: a customer, a plant, a job's progress.
- **Don't use when** the thing is a kit record worked daily (Object page, its `#hero` for one part in evidence) or the
  figures belong to a module (`DashboardView`).
- **Piece** `AppPage` with `header="title"` (`icon`, `status`, `subtitle`) for one thing that is no kit record, or
  `hero` (2–4 `figures`) where it is an area's home; the figures from `useReportTiles`; tabs for distinct areas.
- **Example** `/kit/page` (the headers side by side).
- **Open** the one finding the header leads with; which figures (2–4, never repeated below); which tabs.

## Calendar to read
- **Answers** a group with the calendar face; in by a glance; nothing is moved there.
- **Header** the list's.
- **Use when** the person reads what happens when (deadlines, visits, holidays) and opens one to see it.
- **Don't use when** work is placed and moved over people or resources (Planner) or the next days on a home
  (`AgendaList`).
- **Piece** `defineList` with `modes: [{ kind: 'calendar' }]` (the preview beside is the calendar's default `peek`); the
  list's `readOnly` (its reason, said once) or a `canChange` that refuses turns off moving and creating.
- **Example** `/kit/calendar`.
- **Open** the zoom that opens first (month or week); what a day too full shows; the phone's agenda.

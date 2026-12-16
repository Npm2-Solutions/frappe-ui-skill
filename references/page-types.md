# Page types and the four places for actions

Paths, pieces, live pages and decisions are NPM2's boilerplate's ([npm2-frappe-boilerplate](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate)).

A closed list of the pages an NPM2 product is made of, each drawn by one kit piece, and the four places an action can
live. The idea is borrowed from SAP Fiori's floorplans: name the page's job first, then its layout follows. A screen
that fits none of these is rare: say why in its design note (SKILL.md, «Building a screen, step by step», step 2) before inventing a ninth.
Each type is *Guidance* on what fits; what the kit already draws for it (header, states, selection bar) is fixed.
Live: every example route is under `/boilerplate`; the index of all of them is `/examples/types`.

**Contents**
- [How to pick](#how-to-pick)
- [The eight types](#the-eight-types)
- [A page's header, width and tabs](#a-pages-header-width-and-tabs)
- [The four places for actions](#the-four-places-for-actions)
- [What never goes where](#what-never-goes-where)

## How to pick

| The person's question | Type | Piece |
|---|---|---|
| «Where is that record? Which ones match?» | List report | `CollectionPage` |
| «What do I do first today?» | Worklist | `CollectionPage` with its work queues (`queues`) |
| «What is this one, and what comes next for it?» | Object page | `RecordPage` |
| «How is my area doing, across modules?» | Overview page | `Panel`, `KpiStrip`, a feed (`modes: [{ kind: 'feed' }]`), `AgendaList`, `DashboardView` |
| «How does the product behave? Which codes, units, reasons exist?» | Settings page | the Settings panels, `defineSetup` |
| «Walk me through this, once» | Guided task | `FormWizard` |
| «Start one now, I will finish it on its page» | Quick create | `FormDialog` + `defineForm` |
| «Who works on what, and when?» | Planner | a list's `planner`, `CalendarMode`, `TimelineMode` |

Two questions on one screen usually mean two pages, or one page and a window: a worklist's counts are on its queue tabs,
not a dashboard beside it.

## The eight types

### List report
- **Use when** the person browses or hunts records of one kind in a large set: filters, saved filters, export, a few modes.
- **Don't use when** the list answers «what first?» (Worklist) or the rows belong to one record (`DataTable` in the record).
- **Piece** `CollectionPage` + `defineList` with `doctype` in a `.ts` factory (`memorySource` without a DocType).
- **Example** `/examples/customers`, `/examples/invoices`.
- **No queues** (decision 0074): no tabs. The person narrows it with the quick filters and «Filter», keeps their own in
  «Saved ▾». A list with work to sort is a worklist (below).
- **Open** which quick filters ship (by the person's words); which columns fold first on a phone (`priority`); whether a
  second mode (board, calendar) earns its place; which pieces of the band and the table this list does without
  (`parts`, decision 0071; `'bare'`: headers and rows).

### Worklist
- **Use when** the person works through items that need action, most urgent first, and returns every day.
- **Don't use when** nothing is sorted by urgency (List report) or the person only reads figures (Overview page).
- **Piece** `CollectionPage` with its work queues as tabs (`queues` in `defineList`).
- **Queues** (decision 0074; this is their one statement, the rest of the skill points here):
  - a queue is a drawer of the daily work the product decides (to do, to approve, late); the tabs over a list are its
    queues and nothing else. **Not required**: only where the list really has work to sort; most lists (registers,
    catalogues, set-up data) have none and no tab row. In doubt, none: add one when the work asks for it.
  - at most 4, each with its count and `empty` (its words when empty); `tone: 'red'` only for a delay to catch up; «All»
    is the kit's, last; the first opens by default (a person may pick another, or a saved filter, as their own).
  - never a queue: a kind of record (a quick filter), the archive (`archive: { filters, label }`, a switch in «Display»,
    off by default), a person's filters («Saved ▾», theirs), a grouping or an order («Display», a mode).
  - a queue's conditions are the queue's: not in «Filter», not counted there. Changing queue keeps the person's search
    and filters.
  - a tab never changes page: another list is an entry of its section's menu.
  - said once: no `KpiStrip` that repeats the queues; a strip only for figures that are not queues (an amount, an
    average time), from `useReportTiles` (a report declared in `<module>/analytics.py`, decision 0052).
- **Example** `/examples/types/worklist` (service jobs); `/examples/lists/approvals` (expense reports).
- **Open** which queues the work really has (fewer is better; none is a list report) and the first one (the list opens
  there; `opensQueue: 'all'` where the main view needs every row, as a planner's week); which count is
  red (`tone: 'red'`, a delay to catch up); the row's one inline act, if any. Which figures earn the strip: [home-and-figures.md](home-and-figures.md#2-which-figures-earn-a-place).

### Object page
- **Use when** one record is seen, changed and moved through its states.
- **Don't use when** a glance beside a list is enough (`RecordPane`, `peek`) or the record is only started (Quick create).
- **Piece** `RecordPage` from `defineRecord` (`status`, `path`, `evidence`, `acts`, `body`); values at once by default
  (`edit: 'now'`: the page builds the record's door; `useRecordDoor(view)` when the page's own code writes a field); a new
  one from its list's `create: { form }` (a declared form with its `words`); lines on Save with `useDraft` + `useLines` (the recipe in [domain.md](domain.md) §1); status moves on the
  server ([kit-record.md](kit-record.md#moving-a-record-through-its-states)).
- **Example** `/examples/types/object-page` (a service job: parts on Save, moves with Undo, a reason to cancel);
  `/examples/purchase-orders/<name>`; on a real DocType `pages/quotes/QuoteRecord.vue`.
- **Open** a side panel or the full width; tabs or one page read top to bottom; what goes in evidence (≤ 2).

### Overview page
- **Use when** one role needs cards across modules: a few figures, short lists, the next days, what changed.
- **Don't use when** the cards are one list cut in pieces (Worklist with queues) or a module's figures alone
  (`DashboardView` from its declaration).
- **Piece** `Panel`s laid by the page; `KpiStrip`, a `DataTable` feed (`modes: [{ kind: 'feed' }]`), `AgendaList`, `ActivityTimeline`, `NewsCard`,
  `ChecklistCard`; figures from `useReportTiles`.
- **Example** `/examples/dashboard`, `/examples/lists/today`; the product's own `Home.vue`.
- **Open** which card leads (one finding in a sentence, then the rest); how many cards (≤ 6); the phone's order. In a
  product the overview page is Home; another one only when NPM2 asks ([home-and-figures.md](home-and-figures.md)).

### Settings page
- **Use when** configuration or set-up data (units, reasons, price lists, numbering) is touched rarely, by few people.
- **Don't use when** the records are daily work (List report); a setting the code reads is a declared `Setting`
  ([settings.md](settings.md)), drawn for you by `DeclaredPanel`.
- **Piece** a panel in `frontend/src/settings/registry.ts` (`SettingsHeader` / `SettingsBody` / `SettingsRow`);
  set-up rows as a `DataTable` whose `defineList` has `edit: { mode: 'row', door }`; values with `useRecordEdit` + `SaveIndicator`.
  Set-up records with their own DocType and page are declared with `defineSetup` in `frontend/src/settings/setup.ts`:
  `SetupLists` draws them in their module's tab, not in the menu (rule 32).
- **Example** `/examples/lists/rates` (set-up rows), `/examples/invoicing-settings` (values with dependencies).
- **Open** one panel or a panel per kind; which rows are locked and why (`locked`, `readOnly`).

### Guided task (wizard)
- **Use when** a few steps are done once, in order, and an answer decides the next question.
- **Don't use when** the fields are independent (Quick create, or the record's own page) or the work repeats daily.
- **Piece** `FormWizard` with `useDraft` (inside `RecordEditPage` when it belongs to a record).
- **Example** `/examples/contracts/<name>/renew`.
- **Open** how many steps (3–5); what the summary step shows; where «Done» lands.

### Quick create
- **Use when** a record is started fast — the two or three facts that make it — and finished on its own page.
- **Don't use when** the record needs sections or many lines at birth (`RecordEditPage` + `EditBar`).
- **Piece** the list's `create: { form }` over `defineForm({ create: [...], words })`: the kit draws the window, its ⌘K
  entry, `?new` and the record's page after (decision 0076 §13). With first items as `ItemsPick` under the form, sent
  with the draft (a pick list is no lines editor), the window is the page's own: `create: { label, start }` opening
  `FormDialog` around `useForm(…)` + `DeclaredForm part="create"`; `@saved` routes to the page.
- **Example** `/examples/types/quick-create` («New job» with first parts, then the job's page).
- **Open** which fields are asked (the required ones and no more); whether «Create and add another» helps.

### Planner
- **Use when** work is placed in time over people or resources: who is free, what overlaps, what moves.
- **Don't use when** dates are only a column (List report with a `due` cell) or the next days on a home (`AgendaList`).
- **Piece** a list's `planner` (people over hours, a queue, the product's rules: [kit-planner.md](kit-planner.md));
  `CalendarMode` / `TimelineMode` (records on dates); `AgendaMode` (a column per resource).
- **Example** `/kit/planner` (the reference declaration); `/kit/calendar`, `/kit/timeline`, `/examples/bookings`.
- **Open** the zoom that opens first; what a drag refuses and how it says so; the phone's list instead of the grid.

## A page's header, width and tabs

A page of its own, no list or record, is an `AppPage` (0092): header `bar`, `title` or `hero`, four widths, tabs on
top or at the side, the `full` frame: [kit-display.md › `AppPage`](kit-display.md#apppage).

## The four places for actions

On each surface an act has one place and one gesture (founding rule 1). The kit draws all four; a page declares acts,
it does not draw buttons.

| Place | Acts on | Drawn by | Declared as |
|---|---|---|---|
| **Page header** | the whole page or record: one solid act, the rest in ⋯ | `RecordPage` header; `CollectionPage`'s «New» | `RecordAct` `primary: 'record'` (one per status), others `on: 'record'` (≤ 4 own acts in ⋯); `create:` on the collection |
| **List toolbar and selection bar** | many records | `CollectionPage` toolbar (search, filters, modes, sort, columns; each piece can go with `parts`); the floating selection bar | the list's declaration; `Act` `on: 'selection'` or `'both'`, `bulkEdit` |
| **Row** | one row | the row's inline act and its ⋯ | `Act` `on: 'row'`; **one** `primary` shows in the row, the rest in its ⋯ (`tableProblems` refuses a second) |
| **Record footer / edit bar** | a draft being written | `EditBar` (Discard, the outcomes), `FormDialog`'s footer | `useDraft`; `outcomes` on `EditBar` |

The solid act in the header changes with the status: the record's `acts` carry `visible(doc)`, so Draft shows «Mark as
sent», Sent shows «Mark accepted». Status moves are server calls with Undo by the reverse move
([kit-record.md](kit-record.md#moving-a-record-through-its-states)).

## What never goes where

- **Never «Open», «Edit», «View» as an act**: the row's title is the link, a field changes in place (`tableProblems`,
  `recordNoise`).
- **Never a selection act in the toolbar or the header**: acting on many is the selection bar's job only.
- **Never Save in the header**: a draft's Save is the edit bar's; values written at once have no Save at all (rule 12).
- **Never a second solid act in a header**: one per status; the rest go in ⋯ so the eye finds the next step.
- **Never a row act that duplicates a cell's gesture** (a status changed in its `ChoicePick` is not also a menu item;
  `oneWay` drops it).
- **Never a page's own button bar under a table**: lines come in through the add band `DataTable :lines` draws, rows through the table's `add`.

# Designing a page: four questions, the recipes, the places for actions

Paths, pieces, live pages and decisions are NPM2's boilerplate's ([npm2-frappe-boilerplate](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate)).

A page is designed by answering four questions, in order (decision 0095): **the group** (how many things are seen
together), **the way in** (what a click on one does), **the mode** (what the thing is for this person, in its state) and
**the tool** (only where the thing is composed). They nest: inside a thing there are groups again (a quote's lines, a
conversation's messages, a book's pages, the files) and the same questions hold. The design note (founding rule 31;
SKILL.md, «Building a screen, step by step», step 2) states the four answers. The known combinations are **recipes**,
each with its piece and a live example; a page that fits none is designed from the answers, not forced into the nearest.
Fixed in every product: the group's capabilities, the ways in, the three modes, the tool's skeleton. Not fixed: which
face, how many queues, what is inside a tool. Live examples are under `/boilerplate`; their index is `/examples/types`.

**Contents**
- [The four questions](#the-four-questions)
- [The recipes](#the-recipes)
- [Worklist](#worklist)
- [A page's header, width and tabs](#a-pages-header-width-and-tabs)
- [The four places for actions](#the-four-places-for-actions)
- [What never goes where](#what-never-goes-where)

## The four questions

**1. The group: one engine, many faces.** The face is the product's choice, the `modes` of one `defineList`: the List
(`table`), `feed`, `grid` (cards, a gallery), `sheet`, `board`, `calendar`, `agenda`, `timeline`, `tree`, `matrix`,
`planner` ([kit-modes.md](kit-modes.md)). The capabilities are the list's and the same in every face: search, filter, a
saved filter, group, sort, select many, export, count, the work queues. A face may turn a piece off (`parts`, decision
0071), never draw one of its own. **Not in the kit yet: the chat face** (rows on the left with a face, the name, the last
message, the time, the unread count; the conversation on the right, itself a group of messages, newest at the bottom, its
«New» the box one writes in). `kit/chat` is the assistant's only; a product that needs one asks the boilerplate (AGENTS.md
rule 13).

**2. The way in: chosen by how much work the thing asks.**

| Way | When | Kit |
|---|---|---|
| There, in the row | one or two values change | the cell's picker |
| Beside, a glance | look or sort without losing the group | `peek`, `RecordPane` (default on board, calendar, timeline, agenda, matrix) |
| Beside, working | the thing is worked next to the group, which stays open: only chat and mail, never a work queue | not yet: the chat face's |
| Window | a short task, or a new small thing | `create: { form }`, `FormDialog`, the List's popup (`window`) |
| Page | much work: parts, lines, history | `RecordPage`, the List's default (0025 §4) |

Declared once per view (`peek: true | ModeKind[]`). Ctrl/⌘-click always opens the page; on a phone «beside» is a page
with «Back».

**3. The mode: the state and the person decide.**
- **Edit, Review, Read.** What changes all the time in small pieces (a customer, a register) reads and edits together:
  values change in place (`edit: 'now'`). **Build** is Edit while the thing is empty, and that empty state is designed
  (pick a template, add the first pieces; later, back where one left off).
- **Who decides**: a table state × person (who made it, who approves, the others) → mode, once per kind, on the server
  (rules 3, 4): `boilerplate/modes.py`; the doors refuse writes outside Edit, the page reads `DocLife.mode`
  ([kit-record.md › The record's mode](kit-record.md#the-records-mode-edit-review-read-decision-0095)).
- **Entering, the first thing is this person's next step**: the header's solid act (below).
- **Review is a surface of its own**, not the edit page with its controls off: the thing as it is, the comments written
  while looking (open until who made it marks them done), and on top two acts in sight whose words follow the comments
  («Approve» / «Reject…», «Approve with comments» / «Reject with comments»; «Reject» without comments asks a line). The
  kit draws it from the table ([kit-record.md › The record's mode](kit-record.md#the-records-mode-edit-review-read-decision-0095));
  what changed against the version in force comes with versions (0095 step 3); documents have their route (decision
  0057, [kit-domain.md › Document control](kit-domain.md#document-control)).
- **The shape** changes with the mode only for composed things; facts and lines stay where they were written and only
  the controls change ([design.md › 2.2](design.md#22-record-page)).
- **Saving** is rule 12: a fact of an existing thing saves at once («Saved · Undo»); what holds only together has Save
  (`useDraft` + `EditBar`). **Versions and revisions**: each kind picks its level once (history only; versions and
  revisions; with approval); documents have them (0057), other kinds not yet.

**4. The tool: only where the thing is composed** (a book, a report, a dashboard, a bill of materials, a print layout):
the work area, the pieces to add, the chosen piece's properties, the preview, Undo and Redo, saving as above, the whole
screen: `ToolPage` ([kit-display.md › `ToolPage`](kit-display.md#toolpage)). What is inside is the domain's.

## The recipes

Each one's use, limits, piece and open points: [page-recipes.md](page-recipes.md).

| Recipe | The answers | Piece | Example |
|---|---|---|---|
| List report | a group, the List; in by the page | `CollectionPage` + `defineList` | `/examples/customers` |
| [Worklist](#worklist) | a group with its work queues | `CollectionPage`, `queues` | `/examples/types/worklist` |
| Object page | one thing: read and edit together, or Edit / Review / Read by state | `RecordPage` + `defineRecord` | `/examples/types/object-page` |
| Overview page | several small groups on one page: Home | `Panel`, `KpiStrip`, a feed, `AgendaList` | `/examples/dashboard` |
| Settings page | the set-up data's groups, in Settings | the Settings panels, `defineSetup` | `/examples/lists/rates` |
| Guided task | Edit's empty state, in steps | `FormWizard` + `useDraft` | `/examples/contracts/<name>/renew` |
| Quick create | the window way in, for a new thing | the list's `create: { form }` | `/examples/types/quick-create` |
| Planner | a calendar or planner face, with the rules to move | a list's `planner`, `CalendarMode`, `TimelineMode` | `/kit/planner` |
| Conversations | a group with the chat face; worked beside | not yet | — |
| Builder | a composed thing: the tool in Edit, Review and Read apart | `ToolPage` in the `full` frame | `/kit/tool` |
| Summary of one thing | one thing in Read, a big header, figures from the server | `AppPage` `header="title"`, `useReportTiles` | `/kit/page` |
| Calendar to read | a group with the calendar face; in by a glance | `modes: [{ kind: 'calendar' }]`, `peek` | `/kit/calendar` |

Home, Settings and the field task stay apart ([structure.md](structure.md), [kit-display.md › Working in the
field](kit-display.md#working-in-the-field)). Two questions on one screen usually mean two pages, or one page and a window.

## Worklist

The work queues (decision 0074; this is their one statement, the rest of the skill points here):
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

## A page's header, width and tabs

**Pick the header first, one of three** (0099); the kit draws it ([`AppPage`](kit-display.md#apppage), the list's,
the record's), never the page (no `PageHeader`, `h1`, own spacing, `max-w-*`).

| Header | For | Draws | Why |
|---|---|---|---|
| **Bar** (`bar`, the list's) | doing: a list, worklist, calendar, planner, settings, a form (`narrow`), a tool, the full page; **any free body** | the title (16 px) in the bar, the acts on its right; nothing above the work | the menu said where you are; the top is for the work |
| **Title** (`title`, `RecordPage`'s) | one thing seen whole, a record or not | bar: the level above, the acts; page: the title (24 px, 20 on a phone), status, one line of facts, a record's 2–4 facts, the tabs | know the thing at a glance: what, which state |
| **Cover** (`hero`) | an area's home, a portal, a profile (`wide`); one per area | a tinted band: the area's icon, the title (24 px), 2–4 figures, no boxes; tabs on its edge | «how is it going?» |

- **A free page** (a route board, a map) or a tool takes the **Bar** (level above / title), `full` frame for the
  screen: the body is free, the header not. Live: `/boilerplate/kit/free`.
- Before the title only a photo, a logo or a person; the title is the largest text; the acts in the bar; nothing
  boxed under it (0099 §2–§5).

Tabs: two distinct areas or more (`side` past 7); over a list only its queues; never a face (rule 30). It opens on the
first tab that has something (not a 0; a draft being written keeps its first).

## The four places for actions

On each surface an act has one place and one gesture (founding rule 1). The kit draws all four; a page declares acts,
it does not draw buttons.

| Place | Acts on | Drawn by | Declared as |
|---|---|---|---|
| **Page header** | the whole page or record: one solid act, the rest in ⋯ (in Review the decision's two acts, both in sight) | `RecordPage` header; `CollectionPage`'s «New» | `RecordAct` `primary: 'record'` (one per status), others `on: 'record'` (≤ 4 own acts in ⋯); `create:` on the collection |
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

---
name: frappe-ui-screens
description: Build, change and review the screens and the structure of NPM2 business apps with frappe-ui 1.3.0 (Vue 3 + Tailwind) — lists, record pages, forms, dialogs, settings, wizards, planners, dashboards, charts — and fetch Frappe data with useCall, useList, useDoc, useDoctype, useNewDoc. Holds the 33 founding rules of every NPM2 product (one clear way to do each thing, no Desk, capabilities and states on the server, every string with its Italian, frappe-ui tokens only, every state designed), what to read for each task, the app structure (the shell, a menu section per module, Settings, the main screen by the object's shape, twelve known parts, the optional modules), the four questions of a page and its recipes, the map of NPM2's kit (`@/kit`). Use it before planning a new product and before writing, changing or reviewing ANY screen, text people read or Vue file importing frappe-ui of an NPM2 app — even a one-line change — as frappe-ui mistakes fail silently and the kit draws most of what you would hand-write.
---

# frappe-ui screens for NPM2 products

The **founding rules** that keep an NPM2 product correct, **references** looked up on demand (which kit piece or frappe-ui
component does what, its options, the gotchas that fail silently) and **design guidance**. Read this file, then only the
references your row below names.

**Tiers.** Every rule carries one. **Must**: correctness, security, data; breaking it is a bug, a guard fails where one
exists. **House style**: NPM2's chosen conventions, binding for consistency, a choice rather than a UX truth.
**Guidance**: design judgment — the best experience for the screen's purpose, designed on purpose: not uniformity, not the first piece that works ([decision 0060](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0060-ogni-schermata-il-suo-disegno.md), [0078](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0078-la-soluzione-migliore-progettata.md)).
So: a *Must* and the silent failures exactly as written — a guess compiles and saves nothing; a *House style* unless the
page's design note says why not (rule 31); the layout inside the kit's frames is yours to design.

**Precedence** in an NPM2 product: the founding rules and `docs/decisions` → the kit's and frappe-ui's code (where docs and
code disagree, the code wins) → Espresso ([espresso.md](references/espresso.md)) → [design.md](references/design.md) and
[recipes.md](references/recipes.md). Where a reference contradicts a rule, the rule wins: follow it and fix the reference
(AGENTS.md rule 13: in the boilerplate).

## What you are doing → what to read

Find the row of what you are doing, read its references, keep its rules first, run its check. In every row: **do what is
asked** — what you think of beyond it goes in a closing list of proposals, never into the code; ask one question only when
the request is ambiguous on the structure ([structure.md](references/structure.md#do-what-is-asked)). **The structure is
decided and level 0 is the rule** ([structure.md](references/structure.md)): the shell, a menu section per module,
Settings, Home, what the core already gives — used as built, never rebuilt or restyled.

| You are… | Read | Rules first | Check |
|---|---|---|---|
| making a product from scratch | `python3 scripts/new_product.py --name <app> --title "<Title>" --dest <folder> [--with trade] [--with document_control] [--with customer_settings] [--with qualifications] [--with safety]` (docs/NUOVO-PRODOTTO.md); then [structure.md](references/structure.md) (the plan, the layers, the shell, the menu), [known-parts.md](references/known-parts.md); write the one-page plan, wait for a yes, build the plan only | 26, 28, 32 | `shell-menu.spec.ts`, `test_modules.py` |
| adding a module of the product | `python3 scripts/new_module.py <key> "<Label>"`, then [modules.md](references/modules.md#2-add-a-page-a-method-a-rule-a-print-a-tool-a-settings-tab-a-job) | 26, 27 | `test_modules.py`, `test_modules_boundaries.py` |
| adding a list of records or a worklist | [page-types.md](references/page-types.md) (which page, queues or none), [kit-lists.md](references/kit-lists.md) | 15, 22, 30 | `list-one-way.spec.ts`, `list-queues.spec.ts`, `define-list.spec.ts`, `kit-rules.spec.ts` |
| choosing a list's views (which, in what order, which opens first); a calendar, timeline, agenda or Sheet over a list | [kit-modes.md › Choosing a page's views](references/kit-modes.md#choosing-a-pages-views), then the view's section | 22, 30 | `kit-rules.spec.ts`, `list-views.spec.ts` |
| designing a kanban: a board whose cards move between states, with a reason, a limit, a workflow | [kit-modes.md › How to design a board](references/kit-modes.md#how-to-design-a-board), [kit-record.md › Moving a record through its states](references/kit-record.md#moving-a-record-through-its-states) | 3, 4, 30 | `moves.spec.ts`, `board-door.spec.ts`, the module's tests of each move |
| designing a tree of records: what holds what, the depth, the locks, a big tree | [kit-modes.md › How to design a tree](references/kit-modes.md#how-to-design-a-tree) | 3, 4, 30 | `tree-rules.spec.ts`, `test_tree.py` |
| making a record's page | [page-types.md › The four questions](references/page-types.md#the-four-questions) (the way in, the mode), [page-recipes.md › Object page](references/page-recipes.md#object-page), [kit-record.md](references/kit-record.md), [design.md](references/design.md) | 12, 13, 16 | `record-anatomy.spec.ts`, `one-way.spec.ts` |
| making a page of its own (no list, no record): its header, width, tabs | [page-types.md › A page's header, width and tabs](references/page-types.md#a-pages-header-width-and-tabs), [kit-display.md › `AppPage`](references/kit-display.md#apppage) | 16, 30, 31 | `kit-rules.spec.ts`, `kit-imports.spec.ts` |
| a field where a value is chosen: a choice, a link, several values, the linked record created in place | [kit-forms.md › `ChoiceField`](references/kit-forms.md#choicefield) (a value the page holds), [kit-lists.md › `ChoicePick`](references/kit-lists.md#choicepick) (its numbers and states), [kit-record.md › `LinkField`](references/kit-record.md#linkfield) and the kind's `create` ([decision 0093](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0093-scegliere-e-creare-sul-posto.md)); live: `/boilerplate/kit/pickers` | 8, 30 | `kit-rules.spec.ts` (rule `picker`), `kit-link-search.spec.ts` |
| moving a record through its states | [kit-record.md › Moving a record through its states](references/kit-record.md#moving-a-record-through-its-states) | 4, 13 | the module's tests of each move |
| making a form, a quick create or a guided task | [kit-forms.md](references/kit-forms.md) | 8, 9, 12 | `look-rules.spec.ts`, `edit-rules.spec.ts` |
| a window over the page — a question, a form, making something new, a few steps, something to read — or what asks before leaving | [windows.md](references/windows.md) (which one for which case, the six shapes of creating, steps, sizes, the leave question; decision 0096); live: `/boilerplate/kit/windows` | 1, 12, 18 | `one-way-sources.spec.ts`, `unsavedChanges.spec.ts`, `edit-rules.spec.ts` |
| adding a setting or set-up data (types, units, rates) | [settings.md](references/settings.md) (§1 says which it is), [kit-forms.md › Set-up data](references/kit-forms.md#set-up-data-in-settings) | 28, 32 | `setup-data.spec.ts`, `test_settings_declared.py` |
| placing a menu entry, a section's sub-sections (from 8 entries: titled, at most 3 of at most 7), a section's home or its reports, or changing Home | [structure.md › The menu](references/structure.md#the-menu-a-section-per-module), [home-and-figures.md](references/home-and-figures.md) | 26, 32 | `shell-menu.spec.ts` |
| designing a task done only in the field: a day on site, an inspection's lines, a count one by one, the end of a day | [kit-display.md › Working in the field](references/kit-display.md#working-in-the-field) (the `focus` frame, `NowCard`, `OneByOne`, `ActionBar`, `NetworkPill` and `NetworkReturn`, `useKeptTimer` for a wait that rings, `useKeptDraft` for a form kept on the device until it is sent, `QuantityList` for rows of quantities), [kit-forms.md](references/kit-forms.md#togglegroup) (the large `ToggleGroup`, `TimeSteps` for the hour of what just happened) | 14, 18, 31 | `field-kit.spec.ts`, `time-steps.spec.ts`, `kept-timers.spec.ts`, `kept-draft.spec.ts`, `quantity-list.spec.ts`, `network-return.spec.ts`, the e2e at 390 px |
| designing a planner: people or machines given work over hours (a dispatch, rooms, vans) | [kit-planner.md](references/kit-planner.md) (the questions, the rules once on the server, every key), [page-recipes.md › Planner](references/page-recipes.md#planner) | 3, 4, 23, 30 | `planner.spec.ts`, the module's rules tried on the same cases on both sides |
| showing figures: a report, a dashboard, a chart | [home-and-figures.md](references/home-and-figures.md), [kit-display.md](references/kit-display.md#reading-figures-the-server-computed), [charts.md](references/charts.md) | 4, 17 | `test_analytics.py` |
| printing, numbering, signing, filing | [print.md](references/print.md), kit-domain.md | 23, 24 | the module's print test |
| files and uploads: a form's files, a button, files dropped on a page, a record's files | [kit-forms.md › Adding files](references/kit-forms.md#adding-files-in-a-form), [kit-map.md](references/kit-map.md) (Files), [kit-domain.md › A record's files](references/kit-domain.md#a-records-files-and-documents) | 3, 17 | `uploads.spec.ts` |
| lines, VAT, prices, companies | [domain.md](references/domain.md), [kit-lists.md › A document's lines](references/kit-lists.md#a-documents-lines) | 4, 6 | the module's tests, `lines-sources.spec.ts` |
| a check that warns or stops an act (a rule), or who may do a job that day | [kit-domain.md › The rules' blocks](references/kit-domain.md#the-rules-blocks) | 24, 23 | the module's tests of the block and its waiver |
| an API method or a capability on the server | [founding-rules.md](references/founding-rules.md) (3, 4, 25, 27) | 3, 4, 25 | `test_access.py`, `test_declarations.py` |
| adding an optional module (trade, document control, customer settings, qualifications, Safety), or a new kind of certificate | [modules.md](references/modules.md) §7, [§8](references/modules.md#8-a-world-of-qualifications-of-the-products-own) | 23, 26 | `test_modules.py`, `test_registry.py` |
| using a frappe-ui component | [kit-map.md › frappe-ui's components](references/kit-map.md#frappe-uis-components) (kit first), then its traps file and `node_modules/frappe-ui/src/components/<Name>/<Name>.api.md` | 7, 8 | `tailwind-classes.spec.ts`, `scripts/slotscan.cjs` |
| fixing one line in a screen | [gotchas.md](references/gotchas.md), the reference of the piece you touch | the rule the line touches | that rule's guard |
| reviewing a product or a screen | the rows of what you review, page-types.md, founding-rules.md, design.md §3 | all | every guard; findings by severity with file and fix, nothing changed until NPM2 picks |

**Where the kit lives.** The kit (`@/kit`), its paths (`frontend/src/kit/…`, `frontend/tests/unit/…`, `<app>/…`, `scripts/…`), the documents it names (`docs/…`, `docs/decisions/…`) and its live pages (`/kit/…`, `/examples/…`) are in [NPM2's boilerplate](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate), the one home of this skill. In an app not built on it, the founding rules and the page types still hold and the kit's references show what to build.

**Words used here.** *Door*: the one way a thing is written or read — a page's write channel (`recordDoor`,
`frappeDoor`, `list.change`), or the functions a module lets the others call (`doors.py`, `door.ts`, modules.md §5).
*Bridge*: code that exists only with two modules on (`<a>/bridges/<b>.py`). *Ground*: the surface under a field; the kit
picks the field's look from it (rule 8). *Solid act*: the one solid button of a record, its next step. *Surface*: a part
with its own heading and its own save (rule 12). *Set-up data*: records made once and picked from a link (units, rates,
courses; rule 32). *Evidence*: a dated record a person confirmed (a course's record, a welder's qualification). *World*: a
kind of qualification with a DocType of its own (modules.md §8).

## Building a screen, step by step

1. **Answer the four questions** ([page-types.md](references/page-types.md)): the group (which face, the list's
   capabilities), the way in (in the row, beside, a window, the page), the mode (Edit, Review, Read, by the state and the
   person; Build is Edit while empty) and the tool (only for a composed thing). The answers name a recipe, each with its
   piece and a live example ([page-recipes.md](references/page-recipes.md)); a page that fits none is designed from them.
   Where an answer needs a piece the kit lacks (the chat face, the Review surface, the tool's skeleton), ask the
   boilerplate (AGENTS.md rule 13).
2. **Design first, then build** (founding rule 31). Before opening the kit: the task (who, how often, what they must see
   and decide, what goes wrong today), the best experience for it (the fewest steps, the answer at a glance, mistakes
   prevented rather than reported, the phone and the keyboard; how the best products in that field do it), and at least two real alternatives, one not limited
   to what the kit has today, with the choice and its why. «It works» and «the kit has it» are not reasons. Then build it:
   the kit's piece where it already gives that experience ([the kit map](references/kit-map.md), `/boilerplate/kit`, its
   section in its `references/kit-*.md`); the piece improved, or a new one created, in the kit where it gives less
   (AGENTS.md rule 13); the product's own part from the kit's atoms where it is this domain's alone. The design note goes
   in the page's opening comment and in the commit; its size follows the change (rule 31, «Scale»).
3. **frappe-ui components** only where the kit has no piece: open the component's `.api.md`; props and slots are not guessable.
4. **Tokens only** (`text-ink-*`, `bg-surface-*`, `border-outline-*`, `rounded-0`…`9`): [setup-and-tokens.md](references/setup-and-tokens.md).
5. **Data through the kit's doors**, else the `use*` composables with `callUrl()` ([data.md](references/data.md)).
6. **Every state**: loading, empty by cause, error with Retry, saving, refused, offline, read-only (rule 17).
7. **Render and look** at 1440, 1280 and 390 px, light and dark; critique it against design.md §3.
8. **Tests**: typecheck, lint, Vitest (the guards), the backend tests and e2e touched (rule 20).

## Founding rules of NPM2 products

One line each; their one text, with why and guard: [founding-rules.md](references/founding-rules.md). Paths from the
repository root; `<app>` is the app's folder.

1. **One clear way to do each thing.** *House style.* NPM2: «ci deve essere un solo modo chiaro di fare le cose, non tanti: trovo spesso tanti modi di fare una sola cosa nell'interfaccia» — "there must be only one clear way to do things, not many: I often find many ways to do a single thing in the interface" ([decision 0025](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0025-un-modo-solo.md)). On each surface an action has one place and one visible gesture: a table sorts by its header, a dialog closes by its ×, no «Open» in a menu, selection acts only in the bottom bar. Guard: `frontend/tests/unit/one-way.spec.ts`, `frontend/tests/unit/one-way-sources.spec.ts`.
2. **People never see the Desk.** *Must.* Every link is an app route, never `/app/…` or `/desk/…`; app roles `desk_access = 0`. Guard: `<app>/tests/test_access.py`.
3. **Capabilities are checked on the server.** *Must.* `@require_capability` first on every method that changes or reveals data; `can()` only hides. Guard: `<app>/tests/test_access.py`.
4. **States are computed on the server.** *Must.* Overdue, done, docstatus, counts; the interface never writes them.
5. **Every string in `__()`, with its Italian in the same commit.** *Must.* Whole sentences with `{0}`. Guard: `frontend/tests/unit/translations.spec.ts`.
6. **Numbers and dates in the site's format.** *Must.* `kit/format.ts`, `pickerFormat()`; never `toLocaleString` or `Intl`. Guard: `frontend/tests/unit/edit-rules.spec.ts`.
7. **Only frappe-ui's tokens.** *Must.* Other classes compile to nothing, silently. Guard: `frontend/tests/unit/tailwind-classes.spec.ts`.
8. **Gray means it can change.** *House style.* A changeable value sits in a gray box; the kit picks the look from the ground; a page never writes `variant` ([decision 0023](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0023-aspetto-dei-campi.md)); a choice the product keeps is not drawn at all (decision 0098). Guard: `frontend/tests/unit/look-rules.spec.ts`.
9. **Values at rest: read-only is text with its reason, empty is «—», one red.** *House style.* Never a silent disabled box. Guard: `frontend/tests/unit/edit-rules.spec.ts`, `frontend/tests/unit/look-rules.spec.ts`.
10. **Empty is «—».** *House style.* In rule 9.
11. **One red.** *House style.* In rule 9.
12. **Saving: at once, or on Save — never both on one surface.** *House style.* One door, one `SaveIndicator`, Save never disabled ([decision 0022](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0022-come-si-modifica.md)). Guard: `frontend/tests/unit/edit-rules.spec.ts`.
13. **Delete with Undo; one undo per page.** *Must.* Ask only when it would not come back.
14. **Offline is said in words.** *Must.* The kit waits, refuses or retries; never a check of your own.
15. **Values in a list: the kind from the field type.** *House style.* A column is `{ field }`; a cell writes only by a gesture.
16. **A record page: a few things fixed, the rest designed for that record.** *House style* for header, ⋯, solid act, banner, `h1`; *Guidance* for the rest.
17. **Every state designed.** *Must.* The kit draws them; a page never by hand. Guard: `frontend/tests/unit/states-atlas.spec.ts`.
18. **The phone is the same screen re-laid; a task done only in the field has its own flow.** *House style.* An office page: same acts, moved; 16 px inputs; no sideways scroll at 390 px. A task done only on site: its own flow in the `focus` frame, from the kit's field pieces ([decision 0082](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0082-il-lavoro-in-campo.md)).
19. **Accessibility minimums.** *Must.* One `h1`, every control named, errors tied to fields, keyboard, contrast.
20. **Tests and screenshots before saying done**; the review by someone else is AGENTS.md rule 20. *Must.*
21. **A shared dev site gets no leftovers.** *Must.* Test hygiene, in AGENTS.md rule 22. Guard: `frontend/e2e/sweep.ts`.
22. **Every list is one `defineList`; rows in a page are one `DataTable`** (`v-bind` the declaration, then only `rows`, `loading`, `error`, `total`). *House style* ([decision 0073](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0073-una-lista-una-dichiarazione.md)). Guard: `frontend/tests/unit/list-one-way.spec.ts`, `frontend/tests/unit/table-head-sources.spec.ts`.
23. **Who someone is lives in `npm2_core`** (`Party`, functions, evidence). *Must.* Guard: `<app>/tests/test_registry.py`.
24. **Warnings and blocks go through the core's rules, passed only with a reason.** *Must.* `postAct` and the kit's act runner (one «Go ahead anyway»). Guard: `<app>/tests/test_registry.py`.
25. **Every API method is an agent's tool, or says why not.** *Must.* Guard: `<app>/tests/test_declarations.py`.
26. **Modules: one declaration, off means off.** *Must.* The product says each module and part always, a choice or out, and a module's levels; the contract narrows; the company chooses the rest (decision 0097). Guard: `<app>/tests/test_modules.py`.
27. **Coexistence: never tread on another app's toes.** *Must.* Guard: `<app>/tests/test_coexistence.py`.
28. **Settings: declared once, decided up a chain, with their source.** *Must.* Guard: `<app>/tests/test_settings_declared.py`.
29. **A new person learns by doing**: first steps the server ticks, guides on named parts. *House style* (progress on the server: *Must*). Guard: `<app>/tests/test_guides.py`.
30. **Views, tables, tabs, statuses and pickers come from the kit.** *House style.* A page declares its views (`modes`, in order, `opens`); a view that moves things declares its rules, never switched on without them ([kit-modes.md](references/kit-modes.md), [decision 0077](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0077-le-viste-della-lista.md)). No view switch, `<table>`, status colour or frappe-ui picker (`Select`, `Combobox`, `MultiSelect`, `Autocomplete`) by hand: a choice is `ChoiceField`, `ChoicePick` or `LinkField` ([decision 0093](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0093-scegliere-e-creare-sul-posto.md)); the tabs over a list are its work queues, only where it has work to sort ([page-types.md › Worklist](references/page-types.md#worklist)). Guard: `frontend/tests/unit/kit-rules.spec.ts`, `frontend/tests/unit/list-queues.spec.ts`, `frontend/tests/unit/list-views.spec.ts`, `frontend/tests/unit/moves.spec.ts`.
31. **The best solution, designed on purpose**: first the best experience for the task, with real alternatives and a why; then the kit gives it, improved or extended where it gives less ([decision 0078](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0078-la-soluzione-migliore-progettata.md)). *House style*. Guard: the review (design.md §3 row 2), `frontend/tests/unit/skill-kit-map.spec.ts`.
32. **The menu is for daily work; set-up data lives in Settings** (`defineSetup`, [decision 0061](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0061-il-menu-e-il-lavoro.md)). *House style.* Guard: `frontend/tests/unit/setup-data.spec.ts`.
33. **Words anyone understands at first reading.** *House style* ([decision 0090](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0090-parole-semplici.md)). Every text people read says what happened and what to do, one idea per short sentence, in their trade's words — never the code's words or how the program works inside; a block says what, why and what to do; an empty state why and how to fill it. Written first in the language people read, then the English. Guard: the review (design.md §3 row 16); a product may guard its own list of code words.

## The most dangerous silent failures

All of them, with the source line: [gotchas.md](references/gotchas.md).

- `useCall` on a v1 `/api/method/…` URL returns `data: null`, no error (`callUrl()`); it fires on creation, POST too (`immediate: false`).
- A class outside the tokens (`rounded-lg`, `rounded-xl`, bare `rounded`, `shadow-inner`) or built at runtime makes no CSS.
- A slot the component does not declare, or children of one with no default slot (`Alert`), are never drawn: run `scripts/slotscan.cjs`.
- `class` on `Popover`, `Dropdown`, `ContextMenu`, `HoverCard`, `Tooltip` is dropped.
- A `Dialog` action's `onClick` does not close it: call `close()`.
- `useList` appends pages: rows repeat after a filter change or `reload()`.
- `useDoc().doc` is a shared cached object: mutating it saves nothing; on the kit, write only through its doors.
- A chart outside a sized `ChartCard` is 0 px tall; a full-height pane needs `useFillHeight`, `h-full` alone is 0 px.
- `Badge theme="orange"` is gray; `Combobox` never commits typed text; `call()` always POSTs.
- A list's declaration only types: a wrong `field` draws nothing; a mode not registered is silently absent.

## References

Each file owns its subject; a second file points to it.

- [founding-rules.md](references/founding-rules.md): the 33 rules' one text, why and guard.
- [structure.md](references/structure.md): doing what is asked, the product plan, a first version, the layers (level 0, the core's modules, the product), the shell and the product's places, the menu, Settings, Home, the main screen by shape, the examples. [known-parts.md](references/known-parts.md): twelve known parts, each one's main screen and day one. [home-and-figures.md](references/home-and-figures.md): which figures, where; a section's home; Home's parts; reports and dashboards.
- [page-types.md](references/page-types.md): the four questions a page is designed by, the recipes, the work queues' policy, the four places for actions. [page-recipes.md](references/page-recipes.md): each recipe's use, limits, piece, example and open points.
- [windows.md](references/windows.md): every window over a page — window or not, the three kinds (`ask`, `FormDialog`, `WindowFrame`), making something new in six shapes, steps, sizes, anatomy, phone, the one question before leaving.
- [kit-map.md](references/kit-map.md): routing — every kit piece by what the person does, frappe-ui's components, what is mounted once. The depth, one section per piece: [kit-lists.md](references/kit-lists.md) (a list's whole story: `defineList`, the page, queues, `parts`, the address, `DataTable`, columns, cells, lines), [kit-modes.md](references/kit-modes.md) (the views a page chooses, the contract of the views that move things, how to design a board and a tree, a product's mode, trees, dragging), [kit-planner.md](references/kit-planner.md) (designing a planner), [kit-record.md](references/kit-record.md) (records, acts, editing), [kit-forms.md](references/kit-forms.md) (forms, inputs, uploads, settings), [kit-display.md](references/kit-display.md) (showing, figures, states, the shell's pieces), [kit-domain.md](references/kit-domain.md) (files, signatures, rules, print, time, scheduler, chat).
- [modules.md](references/modules.md), [settings.md](references/settings.md), [guides.md](references/guides.md), [print.md](references/print.md), [brand.md](references/brand.md), [domain.md](references/domain.md): NPM2's recipes on `npm2_core`.
- [gotchas.md](references/gotchas.md): every silent failure of frappe-ui, its English words, tooling, 1.3.0's changes, the slot scanner. [data.md](references/data.md): the data composables. [setup-and-tokens.md](references/setup-and-tokens.md): packages, tokens, dark mode, tooling.
- frappe-ui's traps per component (the API is the package's `.api.md`): [inputs.md](references/inputs.md), [display.md](references/display.md), [overlays.md](references/overlays.md), [navigation.md](references/navigation.md), [charts.md](references/charts.md), [editors.md](references/editors.md); [list.md](references/list.md) is for kit authors only.
- [design.md](references/design.md) (per screen type; review checklist §3), [espresso.md](references/espresso.md), [recipes.md](references/recipes.md) (`assets/recipes/`): design.
- `evals/`: test cases for this skill (`claude plugin eval`); [SOURCE.md](SOURCE.md): where this copy lives and its mirror.

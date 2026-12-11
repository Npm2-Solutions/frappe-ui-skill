---
name: frappe-ui-screens
description: Build, change and review the screens and the structure of NPM2 business apps with frappe-ui 1.3.0 (Vue 3 + Tailwind) — lists, record pages, forms, dialogs, settings, wizards, planners, dashboards, charts — and fetch Frappe data with useCall, useList, useDoc, useDoctype and useNewDoc. Holds the 32 founding rules of every NPM2 product (one clear way to do each thing, no Desk, capabilities and states on the server, every string with its Italian, frappe-ui tokens only, every state designed), what to read for each task, the app structure (the shell, a menu section per module, Settings, the main screen by the object's shape, twelve known parts, the core's optional modules), the eight page types and the map of NPM2's boilerplate kit (`@/kit`). Use it before planning a new product and before writing, changing or reviewing ANY screen of an NPM2 app or any Vue file importing frappe-ui — even a one-line change — because frappe-ui mistakes fail silently and the kit already draws most of what you would hand-write.
---

# frappe-ui screens for NPM2 products

This skill gives **foundations** (the rules that keep an NPM2 product correct), **ready references** (which kit piece or
frappe-ui component does what, its options and slots, the gotchas that fail silently: looked up on demand) and **design
guidance**. Rules carry a tier. **Must**: correctness, security, data; breaking it is a bug, a guard fails where one exists.
**House style**: NPM2's chosen conventions, binding for consistency, a choice rather than a UX truth. **Guidance**: design
judgment — the best fit for the screen's purpose, not uniformity ([decision 0060](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0060-ogni-schermata-il-suo-disegno.md)).
So: a *Must* and the silent failures (gotchas.md) exactly as written — a guess compiles and saves nothing; a *House style*
unless the page's three lines say why not; the layout inside the kit's frames is yours to design.

## What you are doing → what to read

There is no mode to pick: find the row of what you are doing, read its references, keep its rules first, run its check.
Two things hold in every row. **Do what is asked**: the request names the scope; what you think of beyond it goes in a
closing list of proposals, never into the code — no invented modules, dashboards, settings, roles, automations or AI
features; ask one question only when the request is ambiguous on the structure (a new module, a new menu section).
**The structure is decided** ([app-structure.md](references/app-structure.md), decisions 0062, 0063 and 0065): the shell,
a menu section per module, Settings, Home, what the core already gives, the main screen by the object's shape. **Level 0 is
the rule** ([level-0.md](references/level-0.md)): what every product has, and the one way to use each piece — use it as it
is built, never rebuild or restyle it.

| You are… | Read | Rules first | Check |
|---|---|---|---|
| making a product from scratch | `python3 scripts/new_product.py --name <app> --title "<Title>" --dest <folder> [--with trade] [--with document_control] [--with customer_settings] [--with qualifications] [--with safety]` makes it from level 0, the core modules it chose and no example (docs/NUOVO-PRODOTTO.md); then [level-0.md](references/level-0.md), [app-structure.md](references/app-structure.md) (the plan, the layers, the shell, the menu), [known-parts.md](references/known-parts.md); write the one-page plan, wait for a yes, build the plan only | 26, 28, 32 | `shell-menu.spec.ts`, `test_modules.py` |
| adding a module of the product | `python3 scripts/new_module.py <key> "<Label>"` writes its declaration, package, door, empty settings, a method, its capabilities, a test on and off and its Italian marked TODO; then [modules.md](references/modules.md#2-add-a-page-a-method-a-rule-a-print-a-tool-a-settings-tab-a-job) (its pages in `frontend/src/pages/<key>/`) | 26, 27 | `test_modules.py`, `test_modules_boundaries.py` |
| adding a list of records or a worklist | [page-types.md](references/page-types.md), [kit-collection.md](references/kit-collection.md), [kit-lists.md](references/kit-lists.md) | 15, 22, 30 | `kit-rules.spec.ts`, `table-head-sources.spec.ts` |
| making a record's page | page-types.md (object page), [kit-record.md](references/kit-record.md), [design.md](references/design.md) | 12, 13, 16 | `record-anatomy.spec.ts`, `one-way.spec.ts` |
| moving a record through its states (an order: Accepted → In progress → Done) | [kit-record.md › Moving a record through its states](references/kit-record.md#moving-a-record-through-its-states): which of the three ways, then the recipe | 4, 13 | the module's tests of each move |
| making a form, a quick create or a guided task | [kit-forms.md](references/kit-forms.md), [inputs.md](references/inputs.md) | 8, 9, 12 | `look-rules.spec.ts`, `edit-rules.spec.ts` |
| adding a setting or set-up data (types, units, rates) | [settings.md](references/settings.md) (§1 says which it is), kit-forms.md (`defineSetup`) | 28, 32 | `setup-data.spec.ts`, `test_settings_declared.py` |
| placing a menu entry, a section's home or a section's reports, or changing Home | app-structure.md (the menu, what gets an entry, Home), [level-0.md](references/level-0.md#the-menu-a-sections-home-reports), [home-and-figures.md](references/home-and-figures.md) (when a section gets a home, what goes in it, Home's parts) | 26, 32 | `shell-menu.spec.ts` |
| planning work in time: a planner, a board, a calendar | page-types.md (planner), [kit-domain.md](references/kit-domain.md) (scheduler), kit-collection.md (modes) | 17, 30 | `kit-rules.spec.ts` |
| showing figures: a report, a dashboard, a chart | [home-and-figures.md](references/home-and-figures.md) (which figures, where, what they say), [kit-map.md](references/kit-map.md) (figures), [charts.md](references/charts.md) | 4, 17 | `test_analytics.py` |
| printing, numbering, signing, filing | [print.md](references/print.md), kit-domain.md | 23, 24 | a test of the module's print (the boilerplate's `test_printing.py` is one) |
| lines, VAT, prices, companies | [domain.md](references/domain.md) | 4, 6 | the module's tests |
| a check that warns or stops an act (a rule), or who may do a job that day | [kit-domain.md › The rules' blocks](references/kit-domain.md#the-rules-blocks): the rule, its check, the waiver, `readiness` | 24, 23 | the module's tests of the block and its waiver |
| an API method or a capability on the server | [founding-rules.md](references/founding-rules.md) (3, 4, 25, 27) | 3, 4, 25 | `test_access.py`, `test_declarations.py` |
| adding an optional module (trade, document control, customer settings, qualifications, Safety: chosen with `--with` when the product is made), or a new kind of certificate (welders, NDT operators, authorisations) | [modules.md](references/modules.md) §7 (optional modules), [§8](references/modules.md#8-a-world-of-qualifications-of-the-products-own) (a course or a world of its own) | 23, 26 | `test_modules.py`, `test_registry.py` |
| fixing one line in a screen | [gotchas.md](references/gotchas.md), the reference of the piece you touch | the rule the line touches | that rule's guard |
| reviewing a product or a screen | the rows of what you review, page-types.md, founding-rules.md | all | every guard; hand over findings by severity with file and fix, change nothing until NPM2 picks |

**Where the kit lives.** The kit (`@/kit`), its paths (`frontend/src/kit/…`, `frontend/tests/unit/…`, `<app>/…`, `scripts/…`), the documents it names (`docs/…`, `docs/decisions/…`) and its live pages (`/kit/…`, `/examples/…`) are in [NPM2's boilerplate](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate), the one home of this skill. In an app not built on it, the founding rules and the page types still hold and the kit's references show what to build.

**Words used here.** *Door*: the one way a thing is written or read — a page's write channel (`recordDoor`,
`frappeDoor`, `list.change`), or the functions a module lets the others call (`doors.py`, `door.ts`, modules.md §5).
*Bridge*: code that exists only with two modules on (`<a>/bridges/<b>.py`). *Ground*: the surface under a field; the kit
picks the field's look from it (rule 8). *Solid act*: the one solid button of a record, its next step. *Surface*: a part
with its own heading and its own save (rule 12). *Set-up data*: records made once and picked from a link (units, rates,
courses; rule 32). *Evidence*: a dated record a person confirmed (a course's record, a welder's qualification). *World*: a
kind of qualification with a DocType of its own (modules.md §8).

## Building a screen, step by step

1. **Name the page type.** [page-types.md](references/page-types.md): eight types (list report, worklist, object page,
   overview, settings, guided task, quick create, planner), each with its piece and a live example, and the four places
   an action may live. Then the [kit map](references/kit-map.md) and the live catalogue at `/boilerplate/kit`.
2. **Plan, build, critique.** Write three lines first: what the person does here, the layout, why (and what you set
   aside). Pick the piece that fits what the person does on each part (following a process, comparing, planning in time,
   choosing among few…), not the first that works; read its section in `references/kit-*.md`. None fits: build it in the
   kit (AGENTS.md rule 13). After building, look at it and critique it against design.md §3 before calling it done.
3. **frappe-ui components**: open the component's reference (table below); props and slots are not guessable.
4. **Tokens only** (`text-ink-*`, `bg-surface-*`, `border-outline-*`, `rounded-0`…`9`): [setup-and-tokens.md](references/setup-and-tokens.md).
5. **Data through the `use*` composables**: [data.md](references/data.md); on the kit, through its doors.
6. **Every state**: loading, empty by cause, error with Retry, saving, refused, offline, read-only (rule 17).
7. **Render and look** at 1440, 1280 and 390 px, light and dark; run design.md §3's review.
8. **Tests**: typecheck, lint, Vitest (the guards), the backend tests and e2e touched (rule 20).

## Founding rules of NPM2 products

In full: [founding-rules.md](references/founding-rules.md). Paths from the repository root; `<app>` is the app's folder.

1. **One clear way to do each thing.** *House style.* NPM2: «ci deve essere un solo modo chiaro di fare le cose, non tanti: trovo spesso tanti modi di fare una sola cosa nell'interfaccia» — "there must be only one clear way to do things, not many: I often find many ways to do a single thing in the interface" ([decision 0025](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0025-un-modo-solo.md)). On each surface an action has one place and one visible gesture: a table sorts by its header, a dialog closes by its ×, no «Open» in a menu, selection acts only in the bottom bar. Guard: `frontend/tests/unit/one-way.spec.ts`, `frontend/tests/unit/one-way-sources.spec.ts`.
2. **People never see the Desk.** *Must.* Every link is an app route, never `/app/…` or `/desk/…`; app roles `desk_access = 0`. Guard: `<app>/tests/test_access.py`.
3. **Capabilities are checked on the server.** *Must.* `@require_capability` first on every method that changes or reveals data; `can()` only hides. Guard: `<app>/tests/test_access.py`.
4. **States are computed on the server.** *Must.* Overdue, done, docstatus, counts; the interface never writes them.
5. **Every string in `__()`, with its Italian in the same commit.** *Must.* Whole sentences with `{0}`. Guard: `frontend/tests/unit/translations.spec.ts`.
6. **Numbers and dates in the site's format.** *Must.* `kit/format.ts`, `pickerFormat()`; never `toLocaleString` or `Intl`. Guard: `frontend/tests/unit/edit-rules.spec.ts`.
7. **Only frappe-ui's tokens.** *Must.* Other classes compile to nothing, silently. Guard: `frontend/tests/unit/tailwind-classes.spec.ts`.
8. **Gray means it can change.** *House style.* A changeable value sits in a gray box; the kit picks the look from the ground; a page never writes `variant` ([decision 0023](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0023-aspetto-dei-campi.md)). Guard: `frontend/tests/unit/look-rules.spec.ts`.
9. **Read-only is text with its reason.** *House style.* Never a silent disabled box.
10. **Empty is «—».** *House style.* Never a hint word at rest; empty is `null`.
11. **One red.** *House style.* Errors in `text-ink-red-6`, one red mark per object.
12. **Saving: at once, or on Save — never both on one surface.** *House style.* A surface is a part with its own heading and its own save (a page's fields, a lines section with its `EditBar`, a dialog): one page may hold one of each. One door, one `SaveIndicator`, Save never disabled ([decision 0022](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0022-come-si-modifica.md)).
13. **Delete with Undo; one undo per page.** *Must.* Ask only when it would not come back.
14. **Offline is said in words.** *Must.* The kit waits, refuses or retries; never a check of your own.
15. **Lists: one table, the kind from the field type.** *House style.* A column is `{ field }`; a cell writes only by a gesture.
16. **A record page: a few things fixed, the rest designed for that record.** *House style* for header, ⋯, solid act, banner, `h1`; *Guidance* for the rest (hero, tabs, a side panel only where needed).
17. **Every state designed.** *Must.* The kit draws them; a page never by hand. Guard: `frontend/tests/unit/states-atlas.spec.ts`.
18. **The phone is the same screen re-laid.** *House style.* Same acts, moved; 16 px inputs; no sideways scroll at 390 px.
19. **Accessibility minimums.** *Must.* One `h1`, every control named, errors tied to fields, keyboard, contrast.
20. **Tests and screenshots before saying done**, and a review by someone who did not write it. *Must.*
21. **A shared dev site gets no leftovers.** *Must.* Guard: `frontend/e2e/sweep.ts`.
22. **Rows in a page are one `DataTable`, declared once with `defineList`** (`rows: 'page'`; `defineTable` is its old name, decision 0073). *House style.* Head, modes, scroll and the row's window are the kit's ([decision 0029](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0029-il-datatable.md)). Guard: `frontend/tests/unit/table-head-sources.spec.ts`.
23. **Who someone is lives in `npm2_core`** (`Party`, functions, evidence). *Must.* Guard: `<app>/tests/test_registry.py`.
24. **Warnings and blocks go through the core's rules, passed only with a reason.** *Must.* `useBlockedAct` in the interface.
25. **Every API method is an agent's tool, or says why not.** *Must.* Guard: `<app>/tests/test_declarations.py`.
26. **Modules: one declaration, off means off.** *Must.* Guard: `<app>/tests/test_modules.py`.
27. **Coexistence: never tread on another app's toes.** *Must.* Guard: `<app>/tests/test_coexistence.py`.
28. **Settings: declared once, decided up a chain, with their source.** *Must.* Guard: `<app>/tests/test_settings_declared.py`.
29. **A new person learns by doing**: first steps the server ticks, guides on named parts. *House style* (progress on the server: *Must*).
30. **Views, tables, tabs and statuses come from the kit.** *House style.* No view switch, `<table>` or status colour by hand. The tabs over a list are its work queues and nothing else, **only where the list really has work to sort** (most lists have none: no tabs); a type is a quick filter, the archive a switch, a person's filters «Saved ▾»; a tab never changes page ([decision 0074](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0074-le-tab-sono-le-code.md)). Guard: `frontend/tests/unit/kit-rules.spec.ts`.
31. **The right piece**: pages designed for their purpose, from the piece that fits best. *Guidance*. Guard: `frontend/tests/unit/skill-kit-map.spec.ts`.
32. **The menu is for daily work; set-up data lives in Settings.** *House style.* Records made once and then picked from a link field (units, tax rates, payment terms, price books, courses) are a section of their module's Settings tab, declared with `defineSetup`, never a menu entry; their old list address redirects there ([decision 0061](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0061-il-menu-e-il-lavoro.md)). Guard: `frontend/tests/unit/setup-data.spec.ts`.

## On the kit

`@/kit` (`frontend/src/kit`, docs/KIT.md, live at `/boilerplate/kit`). Every piece by what the person is doing:
[kit-map.md](references/kit-map.md). Depth per area: [kit-lists.md](references/kit-lists.md) (rows, cells),
[kit-collection.md](references/kit-collection.md) (the common list, modes, lines), [kit-record.md](references/kit-record.md)
(record pages, editing at once), [kit-forms.md](references/kit-forms.md) (declared forms, inputs),
[kit-display.md](references/kit-display.md) (showing, states, shell), [kit-domain.md](references/kit-domain.md) (files,
signatures, rules, print, scheduler, chat). The examples (`pages/notes/`, `pages/examples/`, `pages/dispatch/`, the kit's
live catalogue `/kit/…`, `boilerplate/examples/…`, `work_order.html`, `test_printing.py`, the «Boilerplate Job») exist only
in the boilerplate, each folder with a `README.md` saying so (decision 0065). **In a product** they are not there: each
recipe's code stands on its own; to see one whole, read it in the boilerplate at the commit `.boilerplate.json` names
(`gh api repos/Npm2-Solutions/npm2-frappe-boilerplate/contents/<path>?ref=<commit>`).

Ask, and take the first yes:
- **Records on a list page of their own** (a DocType, or in memory)? `CollectionPage` + `defineList` with `doctype` (decision 0073; `defineCollection` is its old name) (`columns: 'auto'`,
  `memorySource`, modes table to matrix, `registerMode`), declared in a `.ts` factory.
- **Rows inside a page** (a tab, a panel, a dialog)? `defineList` with `rows: 'page'` + `<DataTable v-bind>` (rule 22; `defineTable` is its old name); a short feed `look="feed"`; rows
  under rows `subRows`. **A document's lines?** `DataTable :lines` + `useLines({ declaration: defineLines(…), source })`: the source is
  `useLinesSource` when they are saved with the document (`useDraft`, `EditBar`), `useLinesAtOnce` when each cell saves alone
  ([domain.md](references/domain.md) §1, the whole wiring).
- **Figures over records?** A report declared by the module (`analytics.py`), `useReport`, `KpiStrip`, `DashboardView`,
  `useListTotals` (decision 0052); never a sum of the loaded page.
- **One record?** `RecordPage` from `defineRecord`; a look from a board or calendar `RecordPane`; from the List the row's popup
  (`peek: ['table']`); in a cell `RecordHoverCard`; on a phone always the page.
- **Changing a value that exists?** `EditField` + `useRecordEdit` (`RecordPage :edit`); a gesture in a row: a column with
  `edit: true` → `list.change`. **Creating, or fields saved together?** `FormDialog` around a declared form (`defineForm`,
  `useForm`, `DeclaredForm`; decision 0051); with sections or lines `RecordEditPage` + `EditBar`; guided `FormWizard`.
- **The steps of a process?** `Timeline` (not `ActivityTimeline`, which is a record's comments and changes). A value against
  its total `Meter`; work given to people over hours `ResourceTimeline`; a few options that need words `ChoiceCards`.
- **Files, signatures, print, numbers?** The record's `{ show: 'files' }` part (one «Add file»), `{ show: 'signatures' }`,
  `standard.print`; the server's declarations in [print.md](references/print.md).

Decisive one-liners:
- Never by hand: `frappe-ui/list`, a `<table>`, a view switch, a breadcrumb, a record header, a state, a status colour
  (`StatusBadge`, `registerStatusThemes`).
- Write only through the kit's doors, never `setValue.submit` from a page.
- Questions through `ask.confirm` / `ask.danger` / `ask.prompt` (a question with fields): never `dialog.*` directly.
- Export and import are the list's `export:` / `import:` keys, never a CSV built in a page.
- Retired, never recreate: `EditableTable`, `RowDialog`, `TreeTable`, `DocListView`, `FeedList`, `DocForm` (the list in
  kit-lists.md). `TableMode` is internal. The Excel-like `DataGrid` is the list's Sheet mode, declared
  `{ kind: 'sheet' }` (decision 0068); a page never mounts it.

## frappe-ui in brief

**Source.** frappe-ui **1.3.0** (`node_modules/frappe-ui/`; stories and its own skill only in the repo at v1.3.0). Where docs
and code disagree, **the code wins**. **Espresso**, Frappe's design system, is the reference for the look of what frappe-ui
does not ship ([espresso.md](references/espresso.md)); full screens: [recipes.md](references/recipes.md).
**Precedence** in an NPM2 product: the founding rules and `docs/decisions` → frappe-ui's code → Espresso → design.md and
recipes.md. Where a reference contradicts a rule, the rule wins: follow it and fix the reference.

**Contracts.** Every interactive element is a frappe-ui component (raw HTML only for layout). Colour is `variant` + `theme`
(on the kit a field's variant is the ground's). Two-way state is `v-model` (`v-model:open` on overlays, `v-model:query` on
`Combobox`/`MultiSelect`). Icons are literal classes (`lucide-pencil`). Slots are per component. Data goes through `useCall`,
`useList`, `useDoc`, `useDoctype`, `useNewDoc` (v1 `createResource` is frozen).

| You need | Use | Reference |
|---|---|---|
| Button, text, number, password, long text, label+error | `Button`, `TextInput`, `Password`, `Textarea`, `FormControl` | inputs.md |
| One of few / of many / many values / yes-no | `Select`, `Combobox`, `MultiSelect`, `Checkbox`, `Switch` | inputs.md |
| Dates, times, upload | `DatePicker`, `DateRangePicker`, `TimePicker`, `FileUploader` | inputs.md |
| Status word, message, person, loading, progress | `Badge`, `Alert`, `Avatar`, `Skeleton`/`Spinner`, `Progress` | display.md |
| Modal, confirm, feedback, menu, anchored panel, phone sheet | `Dialog`, `dialog.*`, `toast`, `Dropdown`/`ContextMenu`, `Popover`/`Tooltip`, `BottomSheet` | overlays.md |
| App frame, page head, tabs, hierarchy, shortcuts | in NPM2 the shell is the product's (a page draws only its header and body); `PageHeader`, `Tabs` (`TabButtons` only for a value), `Tree`, `useKeyboardShortcut` | navigation.md |
| Rows | the kit (`CollectionPage`, `DataTable`); `frappe-ui/list` only inside the kit | kit-lists.md, list.md |
| Charts, rich text, code, palette | `frappe-ui/charts` in `ChartCard`, `frappe-ui/editor`, `frappe-ui/code-editor`, `CommandPalette` | charts.md, editors.md |

**The most dangerous silent failures** (all of them: [gotchas.md](references/gotchas.md)):
- `useCall` on a v1 `/api/method/…` URL returns `data: null`, no error; it fires on creation, POST too (`immediate: false`).
- A class outside the tokens (`rounded-lg`, `rounded-xl`, bare `rounded`, `shadow-inner`) or built at runtime makes no CSS.
- A slot the component does not declare, or children of one with no default slot (`Alert`), are never drawn: run `scripts/slotscan.cjs`.
- `class` on `Popover`, `Dropdown`, `ContextMenu`, `HoverCard`, `Tooltip` is dropped.
- A `Dialog` action's `onClick` does not close it: call `close()`.
- `useList` appends pages: rows repeat after a filter change or `reload()`.
- `useDoc().doc` is a shared cached object: mutating it saves nothing.
- A chart outside a sized `ChartCard` is 0 px tall; a full-height pane needs its height from the shell (`useFillHeight` in NPM2), `h-full` alone is 0 px.
- `ListRow` without `:value` has no checkbox; rows are keyed by `name` (set `row-key`).
- `Badge theme="orange"` is gray; `Combobox` never commits typed text; `call()` always POSTs.

## References

- [founding-rules.md](references/founding-rules.md): the 32 rules in full. [gotchas.md](references/gotchas.md): every silent failure, English words, tooling, changes in 1.3.0, the slot scanner.
- [level-0.md](references/level-0.md): the four layers every product has, and per piece where it is and the one way to use it; the menu, a section's home, reports; the examples.
- [home-and-figures.md](references/home-and-figures.md): where each figure goes and which ones earn a place; when a section gets a home and what goes in it; Home's parts; declaring a report and a dashboard; the words they say.
- [app-structure.md](references/app-structure.md): doing what is asked, the product plan, the layers (what the core gives, the optional modules), the shell, the menu, Settings, Home, the main screen by shape. [known-parts.md](references/known-parts.md): twelve parts a product mixes (documents, planning, equipment…), each one's main screen and day one.
- [page-types.md](references/page-types.md): the eight page types and the four places for actions. [kit-map.md](references/kit-map.md) and the six `kit-*.md` areas: the kit.
- `evals/`: test cases for this skill (`claude plugin eval`), one folder per case; not run on every change.
- [design.md](references/design.md) (per screen type; review checklist §3), [espresso.md](references/espresso.md), [recipes.md](references/recipes.md) (`assets/recipes/`): design.
- [inputs.md](references/inputs.md), [display.md](references/display.md), [overlays.md](references/overlays.md), [navigation.md](references/navigation.md), [list.md](references/list.md), [charts.md](references/charts.md), [editors.md](references/editors.md): frappe-ui's components — their traps and NPM2's rules; the API is in the package beside each component (`node_modules/frappe-ui/src/components/<Name>/<Name>.api.md`, `<Name>.md`).
- [data.md](references/data.md): the composables. [setup-and-tokens.md](references/setup-and-tokens.md): packages, tokens, dark mode, tooling.
- [print.md](references/print.md) (print, numbers, signatures), [brand.md](references/brand.md), [domain.md](references/domain.md) (lines, VAT, companies), [settings.md](references/settings.md), [modules.md](references/modules.md), [guides.md](references/guides.md): NPM2 recipes.

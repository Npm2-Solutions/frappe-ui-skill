# The founding rules of NPM2 products, in full

Paths, pieces, live pages and decisions are NPM2's boilerplate's ([npm2-frappe-boilerplate](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate)).

**Contents**
- [1. One clear way to do each thing](#1-one-clear-way-to-do-each-thing)
- [2. People never see the Desk](#2-people-never-see-the-desk)
- [3. Capabilities are checked on the server](#3-capabilities-are-checked-on-the-server)
- [4. States are computed on the server](#4-states-are-computed-on-the-server)
- [5. Every string translated, in the same commit](#5-every-string-translated-in-the-same-commit)
- [6. Numbers and dates in the site's format](#6-numbers-and-dates-in-the-sites-format)
- [7. Only frappe-ui's tokens](#7-only-frappe-uis-tokens)
- [8. Gray means it can change](#8-gray-means-it-can-change)
- [9. Values at rest: read-only is text with its reason, empty is «—», one red](#9-values-at-rest-read-only-is-text-with-its-reason-empty-is--one-red)
- [10. Empty is «—»](#10-empty-is-)
- [11. One red](#11-one-red)
- [12. Saving: at once, or on Save](#12-saving-at-once-or-on-save)
- [13. Delete with Undo; one undo per page](#13-delete-with-undo-one-undo-per-page)
- [14. Offline is said in words](#14-offline-is-said-in-words)
- [15. Values in a list: the kind from the field type](#15-values-in-a-list-the-kind-from-the-field-type)
- [16. A record page: a few things fixed, the rest designed for that record](#16-a-record-page-a-few-things-fixed-the-rest-designed-for-that-record)
- [17. Every state designed](#17-every-state-designed)
- [18. The phone is the same screen re-laid; a task done only in the field has its own flow](#18-the-phone-is-the-same-screen-re-laid-a-task-done-only-in-the-field-has-its-own-flow)
- [19. Accessibility minimums](#19-accessibility-minimums)
- [20. Tests and screenshots before saying done](#20-tests-and-screenshots-before-saying-done)
- [21. A shared dev site gets no leftovers](#21-a-shared-dev-site-gets-no-leftovers)
- [22. Every list is one defineList; rows in a page are one DataTable](#22-every-list-is-one-definelist-rows-in-a-page-are-one-datatable)
- [23. Who someone is lives in npm2_core](#23-who-someone-is-lives-in-npm2_core)
- [24. Warnings and blocks go through the core's rules](#24-warnings-and-blocks-go-through-the-cores-rules)
- [25. Every API method is an agent's tool, or says why not](#25-every-api-method-is-an-agents-tool-or-says-why-not)
- [26. Modules: one declaration, off means off, linked when on and written when off](#26-modules-one-declaration-off-means-off-linked-when-on-and-written-when-off)
- [27. Coexistence: never tread on another app's toes](#27-coexistence-never-tread-on-another-apps-toes)
- [28. Settings: declared once, decided up a chain, with their source](#28-settings-declared-once-decided-up-a-chain-with-their-source)
- [29. A new person learns by doing: first steps the server ticks, guides on the page's named parts](#29-a-new-person-learns-by-doing-first-steps-the-server-ticks-guides-on-the-pages-named-parts)
- [30. Views, tables, tabs, statuses and pickers come from the kit](#30-views-tables-tabs-statuses-and-pickers-come-from-the-kit)
- [31. The best solution, designed on purpose: first the experience, then the kit](#31-the-best-solution-designed-on-purpose-first-the-experience-then-the-kit)
- [32. The menu is for daily work; set-up data lives in Settings](#32-the-menu-is-for-daily-work-set-up-data-lives-in-settings)
- [33. Words anyone understands at first reading](#33-words-anyone-understands-at-first-reading)

The rules every NPM2 product keeps, on the kit or not: this file is their one text, each with its tier, its why and the
test that guards it; `SKILL.md` lists them in one line each, with the same numbers. A rule's number never changes: where
two rules overlap, one holds the text and the other points to it. Decisions are NPM2's, in Italian, in
`docs/decisions/`. Paths are from the repository root; `<app>` is the app's folder (`boilerplate` here).

The tiers (Must, House style, Guidance) and the precedence (these rules and `docs/decisions` first) are SKILL.md's. A page
that still shows an old second way is never copied.

## 1. One clear way to do each thing

**House style.** NPM2: «ci deve essere un solo modo chiaro di fare le cose, non tanti: trovo spesso tanti modi di fare una
sola cosa nell'interfaccia» — "there must be only one clear way to do things, not many: I often find many ways to do a
single thing in the interface" ([decision 0025](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0025-un-modo-solo.md); the table action × surface:
`docs/UN-MODO.md` §1).

**Rule.** On each surface (a list with its header, a record page, a peek, a dialog, a board, the shell, the phone) an action
has one place and one visible gesture. Two controls with one result: keep the one used most and drop the other in the kit, so
no page brings it back. **Not a second way:** a shortcut written on its control; right click opening the same ⋯; the phone
moving the same act; «Move to…» beside a drag; ⌘K; a selection's act beside the row's; different outcomes («Save draft» /
«Submit»).

**NPM2's ten answers.** 1 A table sorts by its header; «Sort» only where there is none (board, calendar, timeline, phone).
2 The «+» that creates in place stays. 3 While rows are selected, acts only in the bottom bar; the rows' ⋯ goes. 4 Status
changes by the clickable path, else its panel field; never an act that writes only the status. 5 A dialog closes by its ×;
its buttons are outcomes, never «Cancel». 6 The grid: toolbar sorts, groups, shows columns; one row menu. 7 Where a bar has ↶,
the toast has no Undo; elsewhere Undo is in the field's indicator or the toast. 8 A planner: drag, or «Find a place». 9 Members
and theme live in Settings; no «My profile». 10 Every list page is the common list (`CollectionPage`).

**Why.** Two ways make people wonder which is right, and drift apart page to page.

**Guard.** `oneWay` (`kit/record/anatomy.ts`), `oneWayCollection` (`kit/collection/declaration.ts`) in the console;
`frontend/tests/unit/one-way.spec.ts` (calls every `*Record()`/`*Collection()`: declare a list in a `.ts` factory);
`frontend/tests/unit/one-way-sources.spec.ts` (no «Open» in a menu, no «Cancel»/«Close»/«Done» in a dialog's buttons,
questions through `ask.confirm`/`ask.danger`/`ask.prompt`); `frontend/tests/unit/one-way-grid-dispatch.spec.ts`.

## 2. People never see the Desk

**Must.** Members work only in the app: every link (screen, e-mail, notification, PDF) is an app route, never `/app/…` or
`/desk/…`. App roles have `desk_access = 0`, made in code (`<app>/roles.py`), never fixtures; members are Website Users.
**Watch:** `Role.desk_access` defaults to 1; Frappe's `get_url_to_form`/`get_link_to_form` write `/desk/…`, and a
notification e-mail uses them unless `Notification Log.link` is set. A notification's link comes from the hook
`npm2_notice_links` (decision 0067): each app answers where a record opens in it (`record_link(doctype, name, part)` → an app
path, or `None`); a record no app opens is never linked to the Desk, its notice is not sent — a module with a record page adds
its DocType to `boilerplate/notify.py` `RECORD_ROUTES`. Never copy frappe-ui's `/app/…` doc examples. **Why.** The Desk is another product, and it bypasses the app's capabilities. **Guard.**
`<app>/tests/test_access.py`. [Decision 0001](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0001-utenti-solo-nella-spa.md).

## 3. Capabilities are checked on the server

**Must.** Every whitelisted method that changes or reveals app data checks `@require_capability("x.y")` first, then Frappe's
permissions. The interface checks capabilities, never roles (`can('x.y')`, `<Can do="x.y">`), only to hide what the server
refuses; a menu shows a page by its route's `meta.access`. **Why.** Anyone can call a method from the console. **Guard.**
`<app>/tests/test_access.py`, `<app>/tests/test_declarations.py`. [Decision 0002](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0002-capacita-non-ruoli.md).

## 4. States are computed on the server

**Must.** A state the system can know (overdue, done, «not assessable», docstatus, workflow state, a count, a total) is
computed on the server and shown as it comes; the interface never writes it, never keeps its own status colours
(`registerStatusThemes` once). A status a person picks is a field. **Why.** Two places that compute one state disagree.
**Guard.** None of its own; `frontend/tests/unit/edit-rules.spec.ts`.

## 5. Every string translated, in the same commit

**Must.** English source in `__()` (interface), `_()`/`_lt()` (server): a whole sentence with `{0}`, never `${…}` or `+`
inside, a context where one word has two Italian ones (`__('Open', null, 'Status')`). Its Italian in `<app>/locale/it.po` in
the same commit. frappe-ui's English words are overridden by props or slots ([gotchas.md](gotchas.md) «Words frappe-ui writes
in English»). In a product, a word the boilerplate already translates otherwise (its kit's «Work order» is «Intervento») takes
the module's context — `__('Work order', null, 'Workshop')` and `msgctxt "Workshop"` in `it.po` — never a change to the
boilerplate's entry: the kit's own pages say it too, and an update that touches it conflicts. **Why.** A missing Italian shows English; half a sentence
cannot be translated. **Guard.** `frontend/tests/unit/translations.spec.ts`; server `_()`: none.

## 6. Numbers and dates in the site's format

**Must.** The site's settings, never the browser's locale. Shown: `formatNumber`, `formatMoney` (`formatCurrency`),
`formatDate`, `formatDateTime`, `formatRelative` (`kit/format.ts`, in a named style: `formatDate(d, 'weekday')`, never
the Intl options a style gives), `kit/time.ts`. Typed: `kit/edit/values.ts`, `NumberInput`,
`:format="pickerFormat()"` on every date field. Money «€ 48.200,00» in every language; empty is `null`. Never
`toLocaleString`, `Intl.NumberFormat`, `Intl.DateTimeFormat(undefined, …)`, `toLocaleDateString([], …)`. **Why.** One number
would show two ways. **Guard.** `frontend/tests/unit/edit-rules.spec.ts` (the first two, a date field without `:format`).

## 7. Only frappe-ui's tokens

**Must.** Colours only `text-ink-*`, `bg-surface-*`, `border-outline-*`; radius `rounded-0`…`rounded-9`, `rounded-none`,
`rounded-full` (4 inputs, buttons, panels; 6 menus, cards; 7 dialogs), nested corners concentric (inner = outer − padding);
`Badge` themes gray, blue, green, amber, red, violet; lucide icons as literal classes. **Why.** A class outside the tokens
compiles to nothing, silently; the stock palette does not switch in dark mode. **Guard.**
`frontend/tests/unit/tailwind-classes.spec.ts`; hex and stock palette: the grep of design.md §3.

## 8. Gray means it can change

**House style** ([decision 0023](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0023-aspetto-dei-campi.md), 0029 §2 bis/ter). A value a person can
change sits in a gray box (`subtle`); typed in, a white box with border and ring. The kit picks the look from the ground
(`kit/inputs/fieldStyles.ts`); a page never writes `variant`. A value changes through its box only: no pencil, no «Edit»
beside it; a section edited in a dialog has one «Edit» on its title and shows text. A choice the product keeps
([decision 0098](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0098-le-scelte-che-il-prodotto-blocca.md): a fixed setting, a fixed field of a
declared kind, a level the product or the contract decided) is not drawn at all: not gray, not text with a reason.

| Ground | Look |
|---|---|
| `panel`, `form` (panel, pane, dialog, sheet, edit page) | gray box; 16 px on a phone |
| `gray` (on `surface-gray-1` or darker) | outlined white box |
| `table` (a `DataTable` cell of a list to fill, `use: 'fill'`) | gray boxes on every row for the text cells typed, a pencil on their column's header (decision 0112 §3: it is seen before any click); a locked cell says why; a lock icon only on a column header, a locked row's title or the one locked cell. A list that is not filled shows text |
| other values in a cell | no box: `ChoicePick` (a status's badge + chevron, a person's face + name, a choice's or link's words), `DatePick`, `Checkbox`/`Switch` (`kit/cells/edit/`) — the same pickers as on the record's page, in the Sheet and in a filter (0070) |
| the list's band, a column's funnel | gray boxes |
| a document's lines | text in the table, gray boxes in the row's pop-up; `mode: 'row'` = `table` (a list to fill) |

Quiet is a ground (`v-bind="QUIET"` on the container), not a variant. **Why.** People see at a glance what they can change.
**Guard.** `frontend/tests/unit/look-rules.spec.ts`.

## 9. Values at rest: read-only is text with its reason, empty is «—», one red

**House style** ([decision 0022](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0022-come-si-modifica.md), `docs/MODIFICA.md` §5); the
one text of rules 9, 10 and 11.

- **Read-only.** A value that cannot change is text, reachable by Tab, with why (who can; submitted; locked by whom;
  computed; fetched, with the link); a whole record's reason once, in its banner. A disabled control only when its cause
  sits beside it.
- **Empty.** At rest «—» in cells, panels and read-only values (`EmptyValue`), never a hint word («Search», «Select
  option»); a hint only while focused. Empty is `null`, a real zero prints `0`.
- **Red.** Only for danger and errors, one red mark per object, beside a word. An error: red border on a white box, the
  sentence under the field in `text-ink-red-6` (`ERROR_TEXT`), never `ink-red-5`/`-7`. Warning is amber.

**Why.** A silent disabled box looks broken; one word for empty; three reds read as three severities. **Guard.**
`frontend/tests/unit/edit-rules.spec.ts` (no `:disabled="!dirty"`), `frontend/tests/unit/look-rules.spec.ts`.

## 10. Empty is «—»

**House style.** Its text is [rule 9](#9-values-at-rest-read-only-is-text-with-its-reason-empty-is--one-red) («Empty»).

## 11. One red

**House style.** Its text is [rule 9](#9-values-at-rest-read-only-is-text-with-its-reason-empty-is--one-red) («Red»).

## 12. Saving: at once, or on Save

**House style** (decision 0022). A **surface** is a part of a screen with its own heading and its own way of keeping
what is written: a page's field area, a section of lines with its `EditBar`, a dialog, a wizard. One page may hold two
surfaces: a quote's conditions written at once (`useRecordEdit` + the page's `SaveIndicator`) and its lines under their
own heading, kept with «Save lines» (`useDraft` + `EditBar`) — the domain.md §1 recipe. What is forbidden is both models
inside one surface (a field at once beside fields waiting for the same Save). Per surface, never both: **at once** on commit for what exists and stands alone (commit = a
pick, Enter, leaving the field, long text after 1 s; Escape puts back; never per keystroke); **on Save** for what is new or
valid only together (dialog, edit page, wizard, document with lines), one button per outcome. Write only through a door
(`useRecordEdit`, `useDraft`, `list.change`, `edit.door`), which sends the value seen and answers per field (written, refused,
conflict in `FieldConflict`). One `SaveIndicator` per surface, never a «Saved» toast; Save never disabled; leaving with unsaved
work asks once (`leaveQuestion()`). API: [kit-record.md](kit-record.md). **Why.** People always know what is kept. **Guard.**
`frontend/tests/unit/edit-rules.spec.ts` (a page writing by itself, `:disabled="!dirty"`, a `FormDialog` without `:draft`,
`type="password"`, a «Saved» toast).

## 13. Delete with Undo; one undo per page

**Must.** Delete at once with «Deleted X · Undo» (`deleteWithUndo`, restored on the server with the person's permissions). Ask
first only when something would not come back (attachments, comments, assignments, > 100 records), naming the object and the
consequence; the name typed only for the big irreversible. One undo stack per page (`usePageUndo`), never a second Ctrl+Z
listener. **Why.** Undo is safer than «Are you sure?». **Guard.** `frontend/tests/unit/edit-delete.spec.ts`,
`frontend/tests/unit/edit-page-undo.spec.ts`.

## 14. Offline is said in words

**Must.** A value saved at once waits offline and goes when the network is back; a gesture, move, delete or undo is refused at
once, in words; after 10 s «This takes a moment…», after 30 s «Not saved: the server does not answer · Retry»; at session end
what waits is kept and offered back (`onSessionEnd`). The kit does it: never a timeout or offline check of your own. **Why.**
An app that pretends to save loses work. **Guard.** `frontend/tests/unit/edit-network.spec.ts`,
`frontend/tests/unit/edit-offline.spec.ts`.

## 15. Values in a list: the kind from the field type

**House style** ([decision 0020](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0020-celle-delle-liste.md)). The list itself is rule 22; this
rule is its values. A column is `{ field }`, its look from the field's type everywhere; `kind` only for a look the type
cannot say. A cell writes only by a gesture (toggle, star, rating, level, status, person). Per row at most 1 coloured
mark, 2 graphics, 1 control, 1 visible act + ⋯; ≤ 7 columns beside the title at 1280 px. **Why.** One value drawn one
way. **Guard.** `noiseProblems`, `toneProblems` in the console; [kit-lists.md](kit-lists.md#the-column-declaration-column).

## 16. A record page: a few things fixed, the rest designed for that record

**House style** for the fixed part, **Guidance** for the rest ([decision 0021](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0021-le-singole-cose.md),
[0060](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0060-ogni-schermata-il-suo-disegno.md)). **Fixed**, from one `defineRecord`: breadcrumb,
viewers, ‹ 3 of 48 ›, the ⋯ in order (own acts, Duplicate, Print, Copy link, Archive, Delete red last; never «Open»), at most
one solid act and one banner, the one `h1` with its status. **Designed**, the best experience for that record, from the design note first (rule 31): a hero where one thing matters, facts where they read best, tabs where the record has distinct areas
of work, the side panel only where fields must stay in view, the body in `#part-<key>` slots. **Why.** What orients stays put;
the rest fits its job. **Guard.** `recordNoise` in the console; the review, design.md §3 row 1.

## 17. Every state designed

**Must** (`docs/STATI.md`, `/kit/states`). Loading (skeleton of the final shape), empty by its cause (first use, filtered, no
permission), error with Retry in the block that failed, saving, saved, refused, conflict, offline, read-only, locked, changed
or deleted by someone else. The kit draws them (`RecordStates`, `EmptyState`, `ErrorState`, `SaveIndicator`); a page never by
hand. **Why.** The rare state is the one people remember. **Guard.** `frontend/e2e/states.spec.ts`,
`frontend/tests/unit/states-atlas.spec.ts`.

## 18. The phone is the same screen re-laid; a task done only in the field has its own flow

**House style** ([decision 0082](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0082-il-lavoro-in-campo.md) says it whole). **The office's pages on
a phone** are the same screen re-laid: the same acts in the same order, moved: ⋯ → action sheet, the solid act pinned at the
bottom, dialog → bottom sheet, the panel right after the header with no field dropped. Inputs 16 px (`size="lg"`), targets ~44
px, «Move to…» beside every drag, no peek, nothing only on hover, no sideways scroll at 390 px, never a second component for
phones. **A task done only in the field** — doing, not managing: a technician's or an inspector's day, the lines of an
inspection, a stock count, a checklist on site — is another task, not a page's phone version: it has its own flow in the same
product, in the shell's `focus` frame (`meta.layout: 'focus'` on a group of routes: no menu, ‹ to the level above, the network
always in view, the person's face to the rest of the app, one `ActionBar` under the thumb), built from the kit's field pieces
(`NowCard`, `OneByOne`, the large `ToggleGroup`, `NetworkPill`, `mapsUrl`/`telUrl`: [kit-display.md](kit-display.md#working-in-the-field)).
Decide by the task, never by the device: done also at a desk, it is an office page. **Why.** The phone is where people work in
the field: there, standing, gloved, with little network, the next act must be under the thumb and the network's state in view;
in the office's pages the same acts must stay where people know them. **Guard.** The e2e at 390 px; the review (design.md §3).

## 19. Accessibility minimums

**Must.** One `h1` per page; every control named (icon-only `Button` with `label`, a row's button names its row); errors tied
to their field (`aria-invalid`, `aria-describedby`); one `status` region for saving; the status heard as «Status: Active»;
everything by keyboard, the focus ring never removed; read text at `ink-gray-6` or darker; colour never alone. **Why.** Some
people only hear the screen or use the keyboard. **Guard.** None; design.md §3.

## 20. Tests and screenshots before saying done

**Must.** Typecheck, lint, the whole Vitest, the backend tests touched, ruff and Semgrep, the e2e of the pages touched; then
look at 1440×900, 1280×800 and 390×844, light and dark, no console error. Then someone who did not write it reviews it
before merge: AGENTS.md rule 20 holds that rule (the writer's report is never the review). **Why.** A guard catches what
the eye misses, and the other way round. **Guard.** The checks (AGENTS.md «Commands»).

## 21. A shared dev site gets no leftovers

**Must.** Test hygiene: its text is AGENTS.md rule 22 (every record an e2e creates is deleted by the same spec and named
so `frontend/e2e/sweep.ts` finds it).

## 22. Every list is one `defineList`; rows in a page are one `DataTable`

**House style** ([decision 0029](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0029-il-datatable.md), [0030](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0030-il-datatable-in-una-pagina.md),
[0047](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0047-una-lista-sola.md), [0073](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0073-una-lista-una-dichiarazione.md)).
Every list is one declaration with one vocabulary, `defineList`: a page of one kind of records is `CollectionPage` +
`useCollection(defineList({ doctype, … }))` in a `.ts` factory; rows inside a page are `<DataTable v-bind="list" :rows
:loading :error />` over `defineList({ rows: 'page', … })` (`'server'` adds `:total`); a document's lines are `DataTable
:lines` over `defineLines` + `useLines`; rows under rows `subRows`. The page passes only the declaration, what changes
while it lives, its events, `v-model`s and slots; the kit draws the band, the modes, the scroll, the row's window, the
states, «New …» (`create: { form }`). Every option: [kit-lists.md](kit-lists.md). **Never** props by hand on a
`<DataTable>`, a list under an old name (kit-lists.md «Which one»), a filter row, search, mode switch, scroller,
`ResizeObserver`, `max-height`, row dialog or group header by hand; `window` beside `open`; a bumped `key`; a `v-for` of
fields over `lines`; a `<DataGrid>` in a page (it is the list's Sheet, decision 0068). **Why.** Hand-made copies and two
vocabularies drifted. **Guard.** `frontend/tests/unit/list-one-way.spec.ts`, `frontend/tests/unit/define-list.spec.ts`,
`frontend/tests/unit/table-pure.spec.ts`, `frontend/tests/unit/table-head-sources.spec.ts`,
`frontend/tests/unit/table-window.spec.ts`, `frontend/tests/unit/lines-sources.spec.ts`,
`frontend/tests/unit/sub-rows-sources.spec.ts`, `frontend/e2e/datatable-page.spec.ts`; `tableProblems` in the console.

## 23. Who someone is lives in `npm2_core`

**Must** ([decision 0026](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0026-anagrafica-condivisa.md)). A company or a person is a `Party`
(`kind`, `parent_party`); who did, signed, received is a `Link` to `Party`, never a `Dynamic Link` or a name in `Data`, and
it says the role and the kind it wants in its DocField's `link_filters` (decision 0111, [domain.md §3](domain.md#3-a-link-to-a-party-its-role-and-its-kind)): a customer
field never offers suppliers and people. What
only one product needs goes in a 1:1 profile (`autoname = field:party`). What a person does is a `Work Function` held from a
day to a day (`npm2_registry["functions"]`), never an app role. A qualification, certificate, fitness or calibration is an
evidence with dates confirmed by a person (`npm2_registry["evidence"]`), each world (courses, welders, NDT operators,
fitness) with its own DocType and `group` (decision 0064); may they work that day is `readiness()`. Never a
product DocType for people, companies, contacts, courses or absences, nor a «Person» select of users. **Why.** The same person
in three tables. **Guard.** `<app>/tests/test_registry.py`.

## 24. Warnings and blocks go through the core's rules

**Must** ([decision 0028](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0028-regole-e-norme-condivise.md)). A check that can stop an act is a
`Rule` in the module's code (code `module.name`, topic, acts, level, the waiving capability, `fixed`); levels Off, Warning,
Warning with reason, Block with reason, External block. Server: `check(code, failed, message, context=…, answer=…)`
(`failed=None` = «not assessable», counts as the level), `apply_waivers` with reasons, `raise_if_blocked`. Interface: only
`postAct` and the kit's act runner (decision 0076 §6: the 417 with `npm2_blocked` opens the app's one `WaiverDialog`,
mounted in the shell; `useBlockedAct` is its engine; it reads a method's `{ ok: false, outcomes }` too), or — when the
act is the window, which answers the block and keeps what was typed — the reasons as fields of its draft drawn by
`OutcomeList :draft` (decision 0086: never a window over a window), `WaivedMark` («In deroga»), `OutcomeList`. Looser
levels wait for a second person. The recipe, server and page: [kit-domain.md › The rules' blocks](kit-domain.md#the-rules-blocks). **Why.** A block passed in silence is what an audit finds. **Guard.**
`<app>/tests/test_registry.py`.

## 25. Every API method is an agent's tool, or says why not

**Must** ([decision 0033](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0033-l-agente.md)). Every whitelisted method has, under
`@require_capability`, `@tool(_lt("Label"), icon=…, result=…, writes=…, destructive=…, core=…, module=…)`
(`boilerplate.assistant.declare`) or `@not_a_tool("why")` (screen state, boot payload, credentials, the assistant's settings).
Docstring for the model, one or two lines; every parameter typed (`Annotated[str, "…"]`); a GET-only read runs read-only.
Results small; prefer one tool taking a list; a write says what changes in words (`explain=(args) → lines`). Never a second
function or schema for the agent: the in-app assistant and the MCP server list the same method. `RecordPage` fills
`useAgentContext`; never send screen text. Costs in `npm2_core.ai`. **The assistant asks before the important changes only**
([decision 0113](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0113-l-ia-da-worgify.md)): a tool's name says whether it is important
(`IMPORTANT_WORDS`: delete, cancel, withdraw, merge, rename, sign, approve, confirm, issue, submit, close, revise, send, invite,
settings, roles…; destructive always), or it declares `important=True/False`; more than 5 things in one call always asks; the rest
runs at once and stays in the record's history. The company chooses in Settings › AI and agents (`<app>.assistant_approvals`:
important, every, never). Never the provider or the model in the person's words (the provider's own go to the Error Log). A paper
read by the AI goes through `<app>/assistant/reading.py`: its values are proposals in the empty fields, its bar says what it reads.
**Why.** Added later, each costs twice; a card on every change is approved without reading and protects nothing. **Guard.**
`<app>/tests/test_declarations.py`, `<app>/tests/test_assistant_0113.py`.

## 26. Modules: one declaration, off means off, linked when on and written when off

**Must** ([decision 0037](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0037-moduli.md); recipes: [modules.md](modules.md)). Declared once in
`<app>/modules.py`; its places carry its key (`<app>/<key>/`, `<app>/api/<key>.py`, `frontend/src/pages/<key>/`) and
everything finds its module from where it lives. Off: writes refused from any path, records hidden but for System Managers,
rules, prints and numbers quiet; data and Links stay. A field into another module is a soft link (`SoftLinkField`); another
module is read through its `doors.py`, two modules meet in a bridge. Three hands decide, the strongest first
([decision 0097](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0097-chi-impone-moduli-e-livelli.md)): the product says each module and part
always, a choice or out (`always=True`, nothing, `offered=False`) and a module's levels from which to which (`level=`); the
contract (`npm2_modules_available`) only narrows; the company chooses the rest in Settings › Modules. **Why.** Off must mean
off everywhere at once. **Guard.**
`<app>/tests/test_modules.py`, `<app>/tests/test_modules_boundaries.py`, `frontend/tests/unit/modules.spec.ts`.

## 27. Coexistence: never tread on another app's toes

**Must** (decision 0037 §12). Everything Frappe keeps by name is global: name it after its owner («<Product> <Name>»,
`<app>_field`, cache keys, realtime events, `localStorage` keys). Never a hook where the last app wins
(`override_doctype_class`, `override_whitelisted_methods`, `standard_queries`/`doctype_js` on others' DocTypes, home page
hooks, `app_include_*`, fixtures of shared records); `has_permission` returns `True` explicitly (`None` denies), never `"*"`
outside npm2_core. Every name in `hooks.py` once (a second `scheduler_events` replaces the first silently). A word Frappe
translates otherwise gets a `msgctxt`. Two products keeping one setting at two values (`npm2_fixed_settings`, decision
0098) stop the migrate: one must give way. Checklist: 0037 §12 C9. **Why.** A product installs beside ERPNext or another
product. **Guard.** `<app>/tests/test_coexistence.py`.

## 28. Settings: declared once, decided up a chain, with their source

**Must** ([decision 0038](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0038-impostazioni.md); recipes: [settings.md](settings.md)). A value the
code reads to decide how to work is a `Setting` in its module's place, key prefixed by the module, changed by
`<module>.settings`; never a field of a Single. Read with `npm2_core.settings.value`/`decide` up the chain (each DocType's
`Reach` once), `prefetch` before a list; never a cascade by hand, never a record field named like a Frappe default
(`language`). A website user never reads settings. A value that would break the work is not left to the company: the product
keeps it with `fixed="why"` (another layer's, with the hook `npm2_fixed_settings`), put back at every migrate, refused from any
path, never drawn (decision 0098). **Why.** One way to add a knob, and every value says where it comes from.
**Guard.** `<app>/tests/test_settings_declared.py`, `frontend/tests/unit/settings.spec.ts`.

## 29. A new person learns by doing: first steps the server ticks, guides on the page's named parts

**House style**, progress on the server a **Must** ([decision 0039](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0039-onboarding-e-guide.md),
[0042](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0042-primo-accesso-del-titolare.md); recipes: [guides.md](guides.md)). A first step is an act
the server recognises, never a tick; at most eight per person. Guides start only through `startGuide(key, via)`, never by
themselves or over a window; a step points at `data-guide="<area>.<part>"`, bound only by the kit. Progress in `Guide
Progress`, never `localStorage`. Frappe's setup wizard never shows. **Why.** A guide on a renamed part fails a test, not a
person. **Guard.** `<app>/tests/test_guides.py`, `frontend/tests/unit/guides.spec.ts`.

## 30. Views, tables, tabs, statuses and pickers come from the kit

**House style** ([decision 0044](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0044-viste-dal-kit.md), [0045](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0045-modalita-del-prodotto-e-matrice.md),
[0074](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0074-le-tab-sono-le-code.md), [0077](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0077-le-viste-della-lista.md),
[0093](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0093-scegliere-e-creare-sul-posto.md)).
Ways of seeing records are the list's modes (a product's own via `registerMode`), the same for a whole-page list and a
`DataTable`. **A page declares its views**: `modes` is exactly the views it offers, in its order, `opens` the one that
opens first (unsaid: List and Feed on a whole-page list, the List inside a page; neither mandatory). **A view that moves
things declares its rules** — a board's and a tree's `moves`, a planner's `rules`; «every move» is written too
(`'free'`) — judged in the page in the server's words and enforced again on the server (rules 3–4): never switched on
without them. How to choose the views and design the rules: [kit-modes.md](kit-modes.md#choosing-a-pages-views). The tabs
over a list are its work queues and nothing else, only where the list has work to sort: which list has them and what is
never a queue is [page-types.md › Worklist](page-types.md#worklist), their one statement. A page never offers its own
view switch (`TabButtons`, `Tabs`, `Select`, a `v-if` between two drawings of the same records), never draws rows
(`<table>`, table roles, `frappe-ui/list`), tabs (`role="tab"`) or a status colour (`StatusBadge`, `LevelBadge`,
`DayStrip`, `toneClasses` draw them), never a frappe-ui picker for a value (`Select`, `Combobox`, `MultiSelect`,
`Autocomplete`: the kit's `ChoiceField` for a value the page holds, `ChoicePick`/`LinkField`/`EditField` for a field's,
with their numbers, states and «Create “…”», kit-forms.md › `ChoiceField`). `TabButtons` chooses a value; `Tabs` switch panels. What the kit lacks is asked of
the boilerplate (AGENTS.md rule 13). **Why.** Agents copy the example in front of them; one row of tabs doing four jobs hid
the work; a board that moved anything anywhere wrote states the server later refused (NPM2, 13 Dec 2026: «non una cosa
che attivo e basta»); each page's own `Select` had its own words, its own limits and no state (NPM2, 16 Dec 2026:
«vedo errori dappertutto»). **Guard.** `frontend/tests/unit/kit-rules.spec.ts` (exceptions only shrink),
`frontend/tests/unit/list-queues.spec.ts`, `frontend/tests/unit/list-views.spec.ts`, `frontend/tests/unit/moves.spec.ts`;
the types (`moves` and `rules` required: `yarn typecheck`); `queueProblems` and `modeProblems` in the console.

## 31. The best solution, designed on purpose: first the experience, then the kit

**House style** ([decision 0078](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0078-la-soluzione-migliore-progettata.md), which changes
[0059](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0059-il-pezzo-giusto.md); [0060](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0060-ogni-schermata-il-suo-disegno.md));
its "never by hand" half is rule 30. NPM2: «io voglio che si interroghi a livello UI e UX se c'è una soluzione migliore, la
costruisce; non se funziona. Deve essere una scelta consapevole per la creazione, non un semplice confronto». The question is
never «which piece of the kit fits?» but «what is the best way for this person to do this?». For the screen and each of its
parts, before opening the kit:

1. **The task**: who, how often, what they must see and decide, what goes wrong today.
2. **The best experience**: the fewest steps, the answer at a glance, mistakes prevented rather than reported, the phone and
   the keyboard; how the best products in that field do it (Frappe's own apps, frappe-ui's recipes, the field's leaders), and
   what they get right.
3. **At least two real alternatives**, one not limited to what the kit has today, judged on those terms; the choice is
   conscious and has a why. «It works» and «the kit has it» are not reasons.

Then build it: the kit's piece where it already gives that experience ([kit-map.md](kit-map.md), `/boilerplate/kit`); the
piece **improved in the kit** where it gives less (every product gains, and one way stays one way, rule 1); a **new piece in
the kit** where none exists (AGENTS.md rule 13); the product's own part, from the kit's atoms, where it belongs to this domain
alone. A better way to do what a piece already does is that piece, improved or replaced along with every page that uses
it, never a second piece beside it (rule 1). The fixed parts (the shell, the list's and the record's headers, the statuses,
the tokens) are improved in the kit, never worked around in a page. In a product the kit changes upstream (AGENTS.md rule
13): improve it in the boilerplate and update; where that is beyond the task, build with the piece as it is and put the
better design, with its note, in «Not done, could follow». The screen too: hierarchy with weight, meaningful colour from the tokens, cards, meters, charts; dialogs and pickers
designed for their purpose (`PeoplePick` with faces, `FolderPickDialog`, `ChoiceCards`). Two screens alike with other data are
a smell.

**The design note**, in the page's opening comment and in the commit: the task, the four answers (the group, the way in, the
mode, the tool: [page-types.md](page-types.md#the-four-questions)), the alternatives, the choice and why, what the kit gained («Approval route: a `Timeline` of the steps with who and when — better than an activity feed, where the order of
the steps is lost, and than boxes by hand; the kit's `Timeline` gained the waiting step»). **Scale.** A new screen, or a part that
changes how the person works: the full note, a few lines for the screen and one for each main part. A change inside a part:
ask the question; if the answer is a better experience, one line in the commit, and a proposal unless it was asked. **Not a
pretext**: the best solution is for what is asked, never extra features (structure.md, «Do what is asked»). **Why.** An agent takes what is in
front of it: a catalogue to choose from decides the design, and a better experience the kit does not have yet is never
thought of. **Guard.** The review asks «is there a better experience for this task?» and names it if there is (design.md §3
row 2); `frontend/tests/unit/skill-kit-map.spec.ts` keeps the map whole.

## 32. The menu is for daily work; set-up data lives in Settings

**House style** ([decision 0061](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0061-il-menu-e-il-lavoro.md)). The main menu holds only what
people work on day to day. Set-up data — records created once and then only picked from link fields, touched every so
often (units of measure, tax rates, payment terms, price books, categories, statuses, sources, templates, courses) — is a
section of its module's tab in Settings («By module»), declared once in `<frontend>/src/settings/setup.ts` with
`defineSetup` (one entry per DocType: its list, `defineList` with `doctype`; its «New …» window, its record route, its old
address).
From the declaration: the tab (shown to who reads one of its lists, gone with its module), the section (`SetupLists`: heading,
one line, the one «New …», the rows as a `DataTable`), the old list address as a redirect, the record page's way back
(`setupListRoute`). Record pages keep their routes, reached from their row; no menu item highlights for them.
**The test.** A DocType earns a menu entry only if a typical user creates or changes its records weekly, or it is the
subject of their work (the catalogue, quotes, jobs: yes; units, VAT rates, course kinds: no). In doubt, Settings: a link
field reaches it with «Create “…”» anyway. **Why.** A menu of thirty entries hides the five that matter; set-up lists in
the menu are a second way to reach what Settings already holds (rule 1). Sources agreeing: Microsoft's app-settings
guidelines («options that don't require frequent readjustment»), Odoo's per-app Configuration menu (Payment Terms, Taxes,
Units), Salesforce Setup, HubSpot's pipelines in settings. **Guard.** `frontend/tests/unit/setup-data.spec.ts`
(`setupProblems`: a set-up DocType's page or old address in the menu, a page highlighting a menu item, an address that
leads nowhere, a DocType declared twice).

## 33. Words anyone understands at first reading

**House style** ([decision 0090](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0090-parole-semplici.md)). NPM2: «il linguaggio è importante perché
crea confusione quello che non si capisce». Every text a person reads — a label, a message, the reason of a block, an empty
state, a hint, a toast — is understood at the first reading by someone who uses the product for their work and has never
seen how it is built.

**Before writing a text:**
1. **Say it first in the language people read**, aloud, as a colleague would say it; then write the English source that says
   the same. Never translate word by word: abstract sentences come from there.
2. **What happened, then what to do.** A whole sentence, subject and verb; one idea per sentence, short (about 15 words).
3. **The trade's words, never the code's**: no door, act, fact, outcome, scope, payload, «not assessable», «is born», «the
   row says»; never how the program works inside (when it computes, which module answers). Things do not talk: «the record
   has», not «the record says».
4. **A block — a message that stops an act — says what, why and what to do**: «Invoice F-12 not sent: the customer has no e-mail address. Add it on the
   customer and press «Send» again.» An **empty state** says why it is empty and how to fill it. When a button must be
   pressed, name it with its label.
5. **A label is the name of the thing**, without explanations of the system in brackets.
6. **Before changing an existing text**, look where the same source string is used (the catalogue is one for the whole
   product: a word right on one page can be wrong on another — then give that page its own string) and which browser tests
   look for it; update them in the same commit.
7. **The pull request carries a «before → after» table** of every text changed, for the person who decides to read.

| Before | After |
|---|---|
| A rule stops it: write why it goes on, then save again | Something blocks the save (see below). To save it anyway, write the reason and press «Save» again. |
| Invalid payload: customer_email not set | The customer has no e-mail address. Add it, then press «Send» again. |
| Transition not allowed from state Draft | This order is still a draft. Confirm it first, then ship it. |
| They stay as they are: confirm, or correct the day. | Those records do not change. If the date is right, confirm; if not, correct it. |

**Why.** A sentence nobody understands is a wrong decision, a phone call or a workaround; the code's words feel clear only to
who wrote the code. **Guard.** The review by someone who did not write the screen (design.md §3 row 16). The code's words to
avoid depend on the trade: a product lists its own in its skill, and may guard its catalogue with a test that looks for
them.


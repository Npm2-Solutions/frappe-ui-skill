# The founding rules of NPM2 products, in full

What is in this file: the rules every product NPM2 makes keeps, on the boilerplate's kit or not — each with
why, what to do and not do, the piece of the kit that keeps it (in a product on the kit) and the guard that
fails when it is broken. `SKILL.md` has them in short, as a numbered list with the same numbers; this file is
for when a rule is not obvious on the screen in front of you.

They come from NPM2, the product owner, and are written down in NPM2's boilerplate's [`docs/decisions/`](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/tree/main/docs/decisions) (Italian,
final): 0001 (members only in the app), 0002 (capabilities, not roles), 0020 (lists and cells), 0021 (single
things), 0022 (editing), 0023 (how fields look), 0025 (one way to do each thing), 0026 (the shared registry),
0028 (rules and waivers), 0033 (the agent), 0039 (onboarding and guides), and in `AGENTS.md`. Paths
are those of NPM2's boilerplate ([npm2-frappe-boilerplate](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate)), from its root, and so are the docs named in Italian (`docs/UN-MODO.md`,
`docs/CELLE.md`…) and the kit (`kit/…` is `frontend/src/kit/…`); `<app>` is the app's folder (`boilerplate` in the boilerplate).

**Precedence.** In an NPM2 product these rules and `docs/decisions` win; then frappe-ui's code; then Espresso;
then the generic references of this skill (`design.md`, `recipes.md`) and the guides they cite. A generic
reference that says otherwise is a bug of the skill: follow the rule, and fix the reference.

**The code is being aligned to decision 0025 now** (25 Nov 2026). A page may still show an old second way;
the rule wins. Never copy a second way from an existing page because it is there.

Sections: [1 One clear way](#1-one-clear-way-to-do-each-thing) · [2 No Desk](#2-people-never-see-the-desk) ·
[3 Capabilities](#3-capabilities-are-checked-on-the-server) · [4 States](#4-states-are-computed-on-the-server) ·
[5 Strings](#5-every-string-translated-in-the-same-commit) · [6 Formats](#6-numbers-and-dates-in-the-sites-format) ·
[7 Tokens](#7-only-frappe-uis-tokens) · [8 Gray](#8-gray-means-it-can-change) ·
[9 Read-only](#9-read-only-is-text-with-its-reason) · [10 Empty](#10-empty-is-) · [11 One red](#11-one-red) ·
[12 Saving](#12-saving-at-once-or-on-save) · [13 Delete and undo](#13-delete-with-undo-one-undo-per-page) ·
[14 Offline](#14-offline-is-said-in-words) · [15 Lists](#15-lists-one-table-the-kind-from-the-field-type) ·
[16 Record page](#16-a-record-page-a-few-things-fixed-the-rest-designed-for-that-record) · [17 States designed](#17-every-state-designed) ·
[18 Phone](#18-the-phone-is-the-same-screen-re-laid) · [19 Accessibility](#19-accessibility-minimums) ·
[20 Done](#20-tests-and-screenshots-before-saying-done) · [21 Leftovers](#21-a-shared-dev-site-gets-no-leftovers) ·
[22 Rows in a page](#22-rows-in-a-page-one-datatable-declared-once--its-changes-its-head-its-modes-its-scroll-its-window) ·
[23 Who someone is](#23-who-someone-is-lives-in-npm2_core) · [24 Warnings and blocks](#24-warnings-and-blocks-go-through-the-cores-rules) · [25 Every method a tool](#25-every-api-method-is-an-agents-tool-or-says-why-not) ·
[26 Modules](#26-modules-one-declaration-off-means-off-linked-when-on-and-written-when-off) ·
[27 Coexistence](#27-coexistence-never-tread-on-another-apps-toes) ·
[28 Settings](#28-settings-declared-once-decided-up-a-chain-with-their-source) ·
[29 First steps and guides](#29-a-new-person-learns-by-doing-first-steps-the-server-ticks-guides-on-the-pages-named-parts) ·
[30 From the kit](#30-views-tables-tabs-and-statuses-come-from-the-kit) ·
[31 The right piece](#31-the-right-piece-pages-designed-for-their-purpose-from-the-piece-that-fits-best)

---

## 1. One clear way to do each thing

NPM2, 25 Nov 2026: «ci deve essere un solo modo chiaro di fare le cose, non tanti: trovo spesso tanti modi di
fare una sola cosa nell'interfaccia» — "there must be only one clear way to do things, not many: I often find
many ways to do a single thing in the interface". Decision 0025; the audit is `docs/UN-MODO.md` (33 duplicates on
10 surfaces, with photos).

**The rule.** On a surface, one thing is done in one way, and that way shows. A surface is what a person has in
front of them at that moment: a list with its header, a record page, a peek or a pane, a dialog, the grid, the
dispatch board, the shell (sidebar and account menu), the phone.

**Why.** Two visible controls that reach the same result make people ask which one is right, hide which one is
the real one, and drift apart from page to page (one page sorts by its header, the next by a button). One way is
also one place to fix.

**A second way (remove it):** two or more visible controls that lead to the same result — Delete in the ⋯ and in a
button; a field changed in the panel and by an act in the ⋯; «Open» in a menu when the title is already the link;
Undo in the toast and in a bar for the same step; two «New chat»; sorting by the header and by «Sort».

**Not a second way (keep it):**
1. a keyboard shortcut that runs the same visible control and is written on it (tooltip or `aria-keyshortcuts`):
   Ctrl/⌘+S, Ctrl/⌘+Z, J/K, N on the dispatch board;
2. right click opening the same ⋯, with the same items in the same place (tree, timeline bars, calendar items,
   the grid's headers) — the ⋯'s shortcut, not a menu of its own;
3. the phone putting the same act elsewhere (the ⋯ becomes an action sheet, the solid act goes to the bottom);
4. dragging plus «Move to…»: a change is never only by dragging (board, tree, calendar, timeline, rows);
5. ⌘K: the palette names every thing of the app with the same verb; it is a surface of its own;
6. an act on a selection when the row's act is for one record (one vs many);
7. different outcomes of the same work: «Save draft» and «Submit» on a new document, «Create» and «Create and add
   another».

**NPM2's ten answers** (every proposal of UN-MODO §5 chosen):

| # | Question | Answer | Duplicates it removes |
|---|---|---|---|
| 1 | Sorting a table | the column header, in every table of the app; «Sort» only where there is no header (board, calendar, timeline, phone) | L1 |
| 2 | Creating in place | the «+» on a column, a day, a row stays: it creates there (a different outcome) | — |
| 3 | A selected row | while a selection exists the acts live only in the bar at the bottom; the rows' ⋯ disappears | L6, L7 |
| 4 | Changing a record's status | the path, if the record has a clickable one; else the field in the panel; never an act that writes only the status (the solid act stays for a next step that does more: submits, asks a reason, creates something) | R1 |
| 5 | Closing a dialog | the × in its header; buttons only for outcomes; on a phone the sheet drags down and has its × | E2 |
| 6 | The grid | one way there too: the toolbar sorts, groups and shows columns; the column menu keeps only width and freeze; one row menu, which right click opens | G1–G4 |
| 7 | Undo | where the surface has a bar with ↶ (grid, dispatch), the toast says what happened, without Undo; elsewhere Undo is in the indicator (fields) or in the toast (gestures, acts) | G5, D-1 |
| 8 | Planning from the dispatch queue | drag, or «Find a slot»; «Place» goes | D-2 |
| 9 | Members and theme | inside Settings (Members and Preferences tabs), from the account menu › Settings; «My profile» goes | N1–N3 |
| 10 | Lists made apart | all on the common list's band, data in memory included | UN-MODO §4.1 |

**The one way, per action and surface** (UN-MODO §1, in short; «—» where the action does not exist there):

| Action | List (table) | Modes (board, calendar, timeline, agenda, tree), peek | Record page | Dialog, edit page | Grid | Phone |
|---|---|---|---|---|---|---|
| Create | the solid «New …» in the header; on first use only the empty state's button | the same button; the «+» in a column, day, row | the solid act, when creating is the next step | the main «Create …» | «Add row» at the end; insert above/below in the row menu | «+» in the header |
| Open | the title (a real link spread over the row) | a click gives the peek; in it «Open the page» (its title is text) | — | — | the title cell's link; «Open» in the row menu only when the row has no link | the tap; never «Open» in a sheet |
| Change a field | only a gesture in the cell (star, toggle, level) | moving the card; «Move to…» | the field in the panel, at once; the body's text | the field, then Save | the cell | the same, 16 px fields |
| Change a group of fields | «Edit…» on the selection | — | the section's «Edit» → a dialog | the dialog or page, with Save | — | a bottom sheet |
| Change the status | a row act with a verb («Mark done»); on a selection «Edit…» | moving between columns | the path, else the panel's field | — | the cell | as on the computer |
| Save | at once (the gesture) | at once | at once; the panel's indicator | one button per outcome; a submitted one has one «Save» | at once, or «Save N changes» in its bar | the button pinned at the bottom |
| Close | — | the peek's × (Esc) | the breadcrumb | the × in the header | — | the header's ‹; drag the sheet down |
| Undo, redo | «… · Undo» in the gesture's toast (Ctrl/⌘+Z) | the same | «Saved · Undo» in the indicator for fields; the toast for path, acts, archive, delete | Discard (all changes) | ↶ ↷ in its bar; the toast without Undo | the toast |
| Delete | row ⋯ › Delete; the selection's bar | from the page | ⋯ › Delete, red, last | the edit page's ⋯ | row menu › Delete row | last in the sheet |
| Restore | Undo in the toast after Delete | — | the «Archived · Restore» banner (never also in the ⋯) | — | ↶ | the toast |
| Filter | each field in one place: quick fields in the quick filters, the others in «Filter»; views are saved filters | the same band | — | — | the filter row under the header | the «Filters» sheet |
| Clear filters | × on a filter; «Clear all filters» inside «Filter»; «Clear filters» in the empty state | the same | — | — | × of the filter row | in the sheet |
| Sort | the column header | «Sort» | — | — | «Sort» in its bar | the «Sort» icon |
| Select | the checkbox | Display › «Select records», then the checkbox; never «Select» in a ⋯ | — | — | click and Shift; the row's head | Display › «Select records» |
| Bulk acts | the selection's bar at the bottom | the same bar | — | — | the row menu on the selected rows | the bar |
| Go to a part | — | «Open the page» | the tabs (never also a button or a counter to the same tab) | — | — | the tabs |
| Settings, members, theme | the account menu › Settings, then its tabs | — | — | — | — | You › Settings |

**Building a new piece.** List every visible control of the surface (and every item of every ⋯ and of «Display»); two
with the same result → keep the one used most, seen where it is needed, as Frappe and Espresso do it, and drop
the other — from the kit's declaration or component, so no page brings it back. A ⋯ item named like a button of
the same page is a duplicate; so is a counter that opens the tab the page already shows; so is a second «Clear».
**Guard.** The declarations: `oneWay(decl)` (`kit/record/anatomy.ts`) and `oneWayCollection(decl)`
(`kit/collection/declaration.ts`), said in the console in development, with `frontend/tests/unit/one-way.spec.ts`
calling every `*Record()` and `*Collection()` of the app (so a list is declared in a `.ts` factory, never inline in a
`.vue`); the kit refuses an act that only writes a clickable path's field or panel fields, and keeps on the row an
act that writes a field of «Edit…». The sources: `frontend/tests/unit/one-way-sources.spec.ts` (no «Open» in a menu
or sheet, no «Cancel», «Close» or «Done» among a dialog's buttons, questions through `ask.confirm` / `ask.danger`,
nothing of the sidebar or twice in the account menu) and `frontend/tests/unit/one-way-grid-dispatch.spec.ts`. The
browser guard (UN-MODO §6.3, `e2e/one-way.spec.ts`) is still to come.

## 2. People never see the Desk

**Rule.** Members work only in the app (`/<route>/…`). Every link a person can meet — a screen, an e-mail, a
notification, a PDF — is an app route, never `/app/…` or `/desk/…`. App roles have `desk_access = 0` (made in code,
`<app>/roles.py` in the boilerplate, never as fixtures); members are Website Users; the Desk is for Administrator
and System Managers (an «Apps › Desk» entry only for them).

**Why.** The Desk is another product, with its words, its lists and its rules (it bypasses the app's capabilities
and states); a link into it strands a person who cannot use it, and shows English to an Italian.

**Watch.** `Role.desk_access` defaults to 1; Frappe's URL builders (`get_url_to_form`, `get_link_to_form`) and
notification e-mails write `/desk/…` unless the `Notification Log` carries a `link` (SKILL.md, «Keeping people off
the Desk»). A frappe-ui doc example (`Breadcrumbs.md`) uses `/app/dashboard`: never copy doc examples verbatim.

**Guard.** `<app>/tests/test_access.py`: built-in roles never open the Desk, members are Website Users.

## 3. Capabilities are checked on the server

**Rule.** Every whitelisted method that changes or reveals app data checks the capability before anything else
(`@require_capability("x.y")`, `<app>/permissions/engine.py`), then Frappe's permissions on the documents. The
interface checks capabilities, not roles (`can('x.y')`, `<Can do="x.y">`), only to hide what the server would
refuse; a menu shows a page because its route's `meta.access` allows it.

**Why.** Anyone can call a whitelisted method from the browser's console: the interface's check is a courtesy,
the server's is the lock. Capabilities instead of roles let a company make its own roles without code (decision
0002).

**Guard.** `<app>/tests/test_access.py` checks the matrix role × capability and that Frappe enforces a resource's
capability. `<app>/tests/test_declarations.py` (rule 25) refuses a method that is an agent's tool with neither
`@require_capability` nor `door=` saying who checks; a method that is not a tool still needs a reviewer's eye.

## 4. States are computed on the server

**Rule.** A state the system can know — overdue, done, «not assessable», a document's docstatus, a workflow's state,
a count, a total — is computed on the server and shown as it comes. The interface never writes a computed state,
never keeps its own copy of a status's colours (the kit: `registerStatusThemes` once), and shows the server's words
after a change (a path step goes through the door and comes back with the server's answer). A status a person
picks (Paused, a priority) is a field like any other: the path or the panel field (rule 1, answer 4).

**Why.** A state computed in two places disagrees as soon as one of them changes; the server is the only place
every client and every report share.

**Guard.** None of its own. `frontend/tests/unit/edit-rules.spec.ts` keeps pages from writing records by themselves.

## 5. Every string translated, in the same commit

**Rule.** Every word a person reads is English source inside the translation function — `__()` in the interface,
`_()` on the server — as a whole sentence with `{0}` for what changes, never `${…}` or `+` inside it, with a
context (`__('Open', null, 'Status')`) where one English word has two Italian ones. Its Italian goes into the
product's catalogue (`<app>/locale/it.po` in the boilerplate, at the end of the file under one comment line) **in
the same commit**. Words frappe-ui writes in English (SKILL.md, «Words frappe-ui writes in English») are overridden
with props or slots.

**Why.** A missing Italian string shows English to an Italian user; half a sentence cannot be translated in another
word order.

**Guard.** `frontend/tests/unit/translations.spec.ts` parses every `__()` of the app and fails naming the string
without its Italian, a duplicate `msgid`, a broken `{0}`. Server `_()`: no guard yet.

## 6. Numbers and dates in the site's format

**Rule.** Numbers, money, dates and times are written with the site's settings (System Settings: number format,
date format, 12/24 hours, time zone), never the browser's locale:
- shown: `formatNumber`, `formatCurrency`, `formatDate`, `formatDateTime`, `formatRelative` (`kit/format.ts`),
  `kit/time.ts`; a chart takes these as its `format` (charts.md §2);
- typed: `kit/edit/values.ts` and `NumberInput`; every `DatePicker` (and `FormControl type="date"`) gets
  `:format="pickerFormat()"`;
- money is «€ 48.200,00» (symbol, space, number) in every language; a date in a cell keeps the language's month
  words («12 Mar 2019»), a date in a field the site's format;
- empty is `null` and reads «—» (rule 10).

**Why.** The browser's language is neither the person's nor the site's: a headless or English browser prints
`48,200.00` and «03:39 AM» on an Italian screen, and the same number shows two ways on two screens.

**Guard.** `frontend/tests/unit/edit-rules.spec.ts`: `toLocaleString(` or `new Intl.NumberFormat(` outside
`kit/format.ts`, a date field without `:format`. Not guarded: `Intl.DateTimeFormat` and `toLocaleDateString` —
never use them either.

## 7. Only frappe-ui's tokens

**Rule.** Style only with frappe-ui's preset: colours `text-ink-*`, `bg-surface-*`, `border-outline-*` (and their
`divide-`, `ring-` forms where the preset has them); type `text-<size>[-medium|-semibold]`, `text-p-*`; radius
`rounded-0`…`rounded-9`, `rounded-none`, `rounded-full` — frappe-ui's steps are 4 for inputs, buttons and bordered
panels, 6 for menus, popovers and cards, 7 for dialogs, full for avatars and dots; nested corners concentric
(inner radius = outer − padding, on the scale); `Badge` themes gray, blue, green, amber, red, violet; lucide icons
as literal classes (`lucide-pencil`), maps written out, never a name built at runtime.

**Why.** frappe-ui replaces Tailwind's scales: a class outside its tokens compiles to nothing, silently (a square
corner, the default colour); a stock palette class (`bg-gray-100`) compiles but does not switch in dark mode; an
icon name built at runtime gets no CSS.

**Guard.** `frontend/tests/unit/tailwind-classes.spec.ts` asks Tailwind, with the app's config, whether every class
in the sources makes CSS, and fails with file and line. The stock palette and hex: no guard; the grep of design.md
§3.

## 8. Gray means it can change

**Rule** (decision 0023, `docs/ASPETTO.md`). A value a person can change sits in a gray box (frappe-ui's `subtle`)
— in a record's panel, a pane, a dialog, a sheet, an edit page, a setting; while typed in, a white box with the
border and the focus ring. The filters are gray boxes too (NPM2, 26 Nov 2026: the band's quick filters, a
column's funnel). Quiet (no ground at rest, gray under the pointer) only where something else draws
the frame: a field inside a row's cell that is itself gray where it changes (`ground="table"`: a `DataTable` cell
typed in, `edit.mode: 'row'`, decision 0029). **In a table the gray shows only on the row under the pointer or the
focus** (NPM2, 26 Nov 2026: «lists are often just viewed, not edited»): at rest it is a plain reading list; a locked
cell opens nothing and says why when clicked, hovered or focused; a lock stands only where it says something rare —
one on a column's header, one before a locked row's title, one in the single locked cell (decision 0029 §2 bis). In a
table **only text gets the gray box** (words, numbers, money, long text; NPM2, 26 Nov 2026: «the gray field only for
editable text fields»): a status is its badge with a small chevron inside, a person their face and name, a choice or a
link its text, a date its text with a calendar, a yes/no its box — the cell registry's editors (`kit/cells/edit/`,
decision 0029 §2 ter), the same wherever a cell changes by a gesture. On a gray ground (`surface-gray-1` or darker) the field is outlined. A document's lines
are text in the table and gray boxes in the row's pop-up, or, typed in the row (`defineLines({ mode: 'row' })`), the row
mode's cells (rule 22). The kit picks the look from the ground (`ground` on `EditField`/`LinkField`, `data-field-quiet` on a
container, `kit/inputs/fieldStyles.ts`); a page never writes `variant` on a field. A value changes by acting on its
box: no pencil, no «Edit» beside a panel field, no second entry in a menu; a section edited in a dialog has one
«Edit» on its title and shows its values as text.

**Why.** «So it is clear that it can be changed» (NPM2): nobody has to hover a value to find out it is a field.

**Guard.** `frontend/tests/unit/look-rules.spec.ts`: a `variant` on a field in a page, a literal `ghost` field in
the kit outside the quiet grounds and the grid, a resting word in a panel field, an error in another red.

## 9. Read-only is text with its reason

**Rule** (decision 0022, `docs/MODIFICA.md` §5). A value that cannot change is text — readable, reachable by Tab —
with the reason in words beside it or in its accessible text: no permission («You can only look: changing it
needs “Edit customers”»), cancelled, submitted («only these fields can change»), a workflow state, locked (by whom,
since when), archived, a field level, set only at creation, a product rule, computed, fetched from another record
(with the link). A whole record's reason once, in its banner. A disabled control only when its cause sits right
beside it (the switch that turns the field on, «All day» turning off the hours).

**Why.** A silent disabled box looks broken and gives no way forward; a reason tells who can, or what to do.

**Guard.** `frontend/tests/unit/edit-rules.spec.ts`: Save is never disabled (`:disabled="!dirty"`). The rest: review.

## 10. Empty is «—»

**Rule.** An empty value at rest reads «—» (gray) in a cell, a panel field and a read-only value; never «Search»,
«Pick a date», «Select option», «None» or nothing at all. A hint appears only while the field has the focus. Empty
is `null`, not 0: a real zero prints `0`, `€ 0,00`, `0%`. A record's `Select` offers «—» only where it may be emptied.

**Why.** One word for empty everywhere; a hint at rest reads like a value.

**Guard.** `frontend/tests/unit/look-rules.spec.ts` (the panel's fields give «—» at rest).

## 11. One red

**Rule.** Red is for danger and errors only, one red mark per object, always beside a word. An invalid value is a
red border on a white box, the ring red, the sentence under the field in `text-ink-red-6` (the kit's `ERROR_TEXT`;
frappe-ui's own error text is recoloured by `kit/inputs/fields.css`), and the sentence says what to write. Warning is
amber, never yellow or orange.

**Why.** Three reds (`ink-red-5`, `-6`, `-7`) for one error read as three severities; red everywhere means nothing.

**Guard.** `frontend/tests/unit/look-rules.spec.ts`.

## 12. Saving: at once, or on Save

**Rule** (decision 0022). Two ways to save, per surface, never both on one:
- **at once**, on commit, for what exists and stands alone: a gesture in a row, a move, a record's field in the
  panel, its title, its body text, a setting — the commit is a pick, Enter, leaving the field, a long text after a
  1 s pause, a multi-value when its picker closes; Escape puts the saved value back; never a write per keystroke;
- **on Save**, for what is new or valid only together: a dialog, an edit page, a wizard, a document with lines —
  one button per outcome («Save draft», «Submit»).

One door per surface writes (in the kit `useRecordEdit`, `useDraft`, `list.change`, the grid's `write`); each sends
the value the person saw and answers per field (written, refused with why, conflict with who and when). One
indicator per surface (`SaveIndicator`: «Saving…», «Saved · Undo», «Not saved · Retry»); never a «Saved» toast; a
gesture in a list shows itself in the row and only its failure is a toast. Save is never disabled: pressing it
shows what to fix, beside each field (a summary above from two errors). Choices show at once and go back on a
refusal; typed text is never thrown away. Leaving with unsaved work asks once, in the same words everywhere
(«Leave … without saving?» · Discard · Stay, and Save where it can: `leaveQuestion()`).

**Why.** People must always know what is kept, never lose what they typed, and never meet two save models on one
screen.

**Guard.** `frontend/tests/unit/edit-rules.spec.ts`: a page that writes by itself (`setValue.submit`,
`frappe.client.set_value`/`save`/`insert` outside the doors), `:disabled="!dirty"`, a `FormDialog` without
`:draft`, a date field without `:format`, `type="password"`, a «Saved» toast, the browser's number format.

## 13. Delete with Undo; one undo per page

**Rule.** Deleting a record happens at once, with «Deleted Rossi Srl · Undo» (the kit's `deleteWithUndo`; Undo
restores on the server, only for who deleted, with their permissions). Ask first only when something would not come
back — attachments, comments, assignments, more than 100 records — with a question that names the object and the
consequence («Delete 140 jobs? Their 600 attachments go with them.»), the button named for the outcome («Delete 140
jobs»), never «Confirm» or «Yes»; the name typed only for the big irreversible. Leaving the app (sending, notifying,
publishing) asks and names the recipient. One undo stack per page (`usePageUndo`; Ctrl/⌘+Z, Ctrl/⌘+Shift+Z) that
every door records into; one Undo per step, in one place (rule 1, answer 7).

**Why.** Undo is faster and safer than «Are you sure?», which people click through without reading.

**Guard.** None reads the pages; the kit's own tests (`frontend/tests/unit/edit-delete.spec.ts`,
`frontend/tests/unit/edit-page-undo.spec.ts`). Never `dialog.danger('This cannot be undone')` for a record that can
come back.

## 14. Offline is said in words

**Rule.** A value that saves at once waits without the network and goes when it is back, saying so; a gesture, a
move, a delete or an undo is refused at once without the network, in words; after 10 s «This takes a moment…»,
after 30 s «Not saved: the server does not answer · Retry»; when the session ends, what waits is kept in the tab and
offered back. Never a banner that promises a send nobody makes; never a timeout or an offline check of your own (the
kit has them).

**Why.** An app that pretends to save loses work silently.

**Guard.** The kit's own tests (`frontend/tests/unit/edit-network.spec.ts`, `frontend/tests/unit/edit-offline.spec.ts`).

## 15. Lists: one table, the kind from the field type

**Rule** (decision 0020, `docs/CELLE.md`). A list page of records is the common list (in the kit `CollectionPage`
+ `defineCollection`, its other looks are its modes); rows inside another page are the one `DataTable`. A column is
declared once, `{ field }`, and draws the same in the table, on a card, on the phone and in the record: its kind
comes from the field's type (Currency → money, Link to User → a person, `status` → a badge, `modified` → relative);
write `kind` only for a look the type cannot say (due, level, trend, progress…). A cell writes only by a gesture
(toggle, star, rating, level, status), through the list's door, shown at once and put back on a refusal; text,
numbers and dates are written in the record, or in a document's row's pop-up (rule 22). Per row at most 1 coloured mark, 2 graphics, 1 control,
1 visible act plus the ⋯; at most 7 columns beside the title at 1280 px; numbers right-aligned and tabular.

**Why.** Ten components drew rows six ways before 0020: one value showed four ways, a status five.

**Guard.** The list warns in the console in development (the noise rule). Retired pieces must not come back (the
list in «Lists in this boilerplate», in [the boilerplate's copy of this skill](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/tree/main/.claude/skills/frappe-ui-screens)).

## 16. A record page: a few things fixed, the rest designed for that record

NPM2 (25 Nov 2026, decision 0021): «la struttura di base va bene che sia uniforme, poi ogni pagina si costruisce la
propria funzionalità e struttura». NPM2 (4 Dec 2026, [decision 0060](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0060-ogni-schermata-il-suo-disegno.md)): «Non mi piacciono, tutte molto tristi e
flat, tutte con questo pannello dettagli anche quando non serve, nessuno che usa le tabs. […] Dobbiamo sempre pensare
al best fit per ogni applicazione, non sempre uniformare e basta.»

**Rule** (decision 0021 amended by 0060, `docs/RECORD.md`). One declaration per kind of record (`defineRecord`). **Fixed**,
drawn by the kit the same everywhere — what orients and prevents mistakes: the page header (breadcrumb, who else is
viewing, ‹ 3 of 48 › from a list, the ⋯, at most one solid act — the next step), at most one banner (the first that
holds: deleted, changed by someone else, locked, read-only, cancelled, submitted, a workflow state, archived), the one
`h1` with the status right after it. The ⋯ in a fixed order: the record's own acts, Duplicate, Print, Copy link,
Archive, Delete (red, last); never «Open» or another navigation. Read-only or locked: the acts that write disappear.
Beside a list, the same declaration draws the pane (peek); on a phone always the page.

**Chosen for that kind of record, best fit** — written down first in three lines (what the person does here, the
layout, why; the alternative set aside):
- a **hero** where one thing matters most: an instrument's calibration and its expiry, a customer's balance and open
  work, an inspection's verdict, a photo or a drawing;
- the **facts** where they read best: a strip, a card, inline in a sentence — not always four under the title;
- **tabs** where the record has distinct areas of work, as a deal in Frappe CRM (Activity · Emails · Comments · Calls ·
  Tasks · Notes · Attachments): not only when parts are long;
- the **side panel of fields only where they must stay in view while working** (a ticket's properties, a deal's
  contact and owner); never by default — a record whose fields are read once has them in its body;
- the **body**: sections, tools, layouts and behaviour of that kind of record (a procedure's steps, a map, a weld log,
  a document's lines, a calibration chart) in the page's `#part-<key>` slots, inside the other founding rules (one way,
  gray means it can change, every state, the phone).

A product that has its own record pages (not on `RecordPage`) keeps the fixed part in its own components.

**Why.** Before 0021 a thing showed in seven places with seven shapes; the `h1`, the status and the main act moved
from page to page — so those stay fixed. After 0021 every record copied the previous one: icon, title, four facts, a
table, the Details panel — flat and alike, «se no usavo il desk». What orients is uniform; the rest is designed.

**Guard.** `RecordPage` warns in the console in development (`recordNoise`: more than 1 coloured mark, 4 facts,
1 solid act, 1 banner, 4 counters, 5 tabs, 4 own acts). The design itself: the review, [design.md](design.md) §3 row 34.

## 17. Every state designed

**Rule** (`docs/STATI.md`, live at `/kit/states`). Every surface shows every state it can be in, each designed and
in words: loading (a skeleton of the final shape, one per region, no shift), empty by its cause (first use: what the
area is for and one action; filtered: names the filter, «Clear filters»; no permission: who can, no Retry), an error
inside the block that failed (what happened, what to do, Retry), saving, saved, refused, conflict, offline, slow,
read-only, locked, deleted or changed by someone else. The kit draws them (`useRecord` + `RecordStates`,
`SaveIndicator`, `EmptyState`, `ErrorState`); a page never draws one by hand. A new state gets its tile on
`/kit/states`.

**Why.** The rare state is the one people remember; a state nobody designed shows as a blank or a raw error.

**Guard.** `frontend/e2e/states.spec.ts` (every tile in its state, at 1280 and 390 px, no console error),
`frontend/tests/unit/states-atlas.spec.ts`.

## 18. The phone is the same screen re-laid

**Rule.** On a phone the same acts in the same order, moved, never other ones: the ⋯ opens an action sheet, the
solid act is pinned at the bottom, a dialog is a bottom sheet with its main button pinned, the record's panel comes
right after its header with no field dropped, tabs scroll sideways, table rows fold into the kit's phone row (title,
second line, one thing on the right, a line of data, ⋯). Inputs 16 px (`size="lg"`, no iOS zoom) with the right
keyboard (`inputmode`, `enterkeyhint`), touch targets about 44 px, «Move to…» beside every drag, no peek (a link opens
the page), nothing only on hover, no sideways scroll at 390 px. Never a second component for phones: the kit's
pieces re-lay themselves below `sm`.

**Why.** The phone is where people work in the field; a lesser phone app is a second way to everything.

**Guard.** None of its own; every e2e of a page runs at 390 px too.

## 19. Accessibility minimums

**Rule.** One `h1` per page (the record's title on a record page); landmarks (`nav` around the breadcrumb, with the
current page `aria-current`); every control named — an icon-only `Button` has `label`, a button repeated on rows
names its row («Duplicate: Rossi Srl»), the ⋯ is «More actions for Rossi Srl»; every field has a label; errors tied
to their field (`aria-invalid`, `aria-describedby`), focus to the first after a failed submit; one `status` region per
surface for saving; the status heard as «Status: Active»; everything by keyboard, in reading order, the focus ring
never removed (`focus-visible:focus-ring` where something removed it); text people read at `ink-gray-6` or darker;
colour never alone (a word beside every colour).

**Why.** Some people only hear the screen or only use the keyboard; most of these also make the screen clearer for
everyone.

**Guard.** None; the review checklist of design.md §3.

## 20. Tests and screenshots before saying done

**Rule.** Before saying a change is done: typecheck, lint and the whole Vitest (the guards above), the backend
tests of the modules touched, ruff and Semgrep on the Python changed, the e2e of the pages touched; then look at
every screen touched at 1440×900, 1280×800 and 390×844, light and dark, with no console error, and fix what looks
wrong. A report says which checks ran.

**Then someone else reviews it** (NPM2, 1 Dec 2026). Before a part is merged — an agent's branch, a slice, a fix —
someone who did not write it reads its code with this skill open: the founding rules, the kit's pieces it should have
used, the review checklist of [design.md](design.md) §3; and opens its screens. The writer's report and the checklist
the writer filled in are never the review: whoever wrote the screen is the one who did not see what it broke. The
reviewer says what they read and what they found.

**Why.** NPM2 judges by looking: dense, calm, aligned, every state designed. A guard catches what the eye misses;
the eye catches what no guard knows. A rule only its breaker must remember is broken sooner or later: a hand-made view
switch passed typecheck, lint, the tests, the build and the slot scanner, and the review read only the writer's
account of it.

**Guard.** The checks themselves (AGENTS.md, «Commands»; docs/SVILUPPO.md, «Controlli»). Nothing runs on GitHub. The
review by another: AGENTS.md rule 20.

## 21. A shared dev site gets no leftovers

**Rule.** Every record an e2e creates is deleted by the same spec (`afterAll`), and named so `frontend/e2e/sweep.ts`
finds it if the test stops halfway («E2E …», «Written in a test», or a pattern added there); a change made "behind
the page" (another person) goes through a separate API session (the `request` fixture with a login), never
`page.request` after the app loaded. Run only your own specs on a shared site.

**Why.** NPM2 browses the dev site: test records in the demo lists look like bugs, and one spec's data breaks
another's run.

**Guard.** `frontend/e2e/sweep.ts`, before and after every Playwright run.

## 22. Rows in a page: one DataTable, declared once — its changes, its head, its modes, its scroll, its window

**Rule** (decisions 0029 and 0030; NPM2, 26 Nov 2026: «either they edit everything in the row, or the modal opens
so I have the overall view»; 28 Nov 2026: «una pagina non debba più costruirsi a mano la testa, lo scorrimento e la
finestra della riga»). Rows in a page are `defineTable({...})` handed to `<DataTable v-bind :rows :groups>`; every
part of a table is a key of that declaration and the kit draws it. The page gives the rows, the groups, the door and
its own acts' windows, nothing else.

- **How rows change** (`edit.mode`). **`'row'`**: few columns typed one by one — a plain list at rest, the row
  under the pointer or the focus showing its cells that change as gray boxes; a click or Enter makes one a field,
  Tab and Shift+Tab go to the next and previous cell that may change across rows, Enter writes and goes down, Escape
  puts back; a click on a locked cell opens nothing and says why (`editable(row, field) → true | reason`,
  `locked(row)`, `TableField.locked`; a lock only on a column's header, before a locked row's title, in the one
  locked cell). **`'dialog'`**: many or complex data; the row shows a part and a click opens the row's popup (`RowWindow`,
  decision 0047: one window for a row) with every field, written at once. **None**: read only, acts and gestures. Saved at once through `edit.door`
  (marks per cell, refusals with why, conflicts in `FieldConflict`, waits offline) or into the page's draft.
- **The head** (`head`, 0030 §1): the common list's band, the same component (`ListControls` reading `ListHead`):
  Search (the words, all, on what the cells show), the quick filters (`head.quick`: a column's field, or the page's
  own values with their `match`) — a `Select` whose first value is «All», each value with how many rows it keeps over
  the other filters —, Filter (any column but a quick filter's: one place per field), «Display» beside it (sort, columns), the count
  of rows, not groups (`head.noun`), the modes. Rows in memory are filtered by the kit (inside the page's groups and
  sub-rows too); `head.rows: 'server'`: the table filters nothing, the page reads `v-model:filters` and
  `v-model:search` and gives `count` and `total`. Everything stays in the address under the table's prefix
  (`head.address`, default the last word of `tableKey`: `plan.q`, `plan.f`, `plan.mode`). The band measures itself,
  not the window: under 880 px (a record's tab beside its panel) the modes are icons and only two quick filters show.
- **The modes** (`modes`, §2): `{ kind: 'table' }` first, then `{ kind: 'calendar', startField, endField? }` and
  `{ kind: 'timeline', startField, endField }` on the same rows; the switch in the band (in «Display» on a phone); the
  mode and its day in the address; the filters hold across modes; dateless rows wait in the mode's tray; an item
  opens what the row's click opens (`rowRoute`, else the window or the pop-up); a drag writes through the table's
  door (one ↶ step) or says why not.
- **One scroll** (§3, §9): the table scrolls with the page, never in a box of its own (`maxHeight` only when the
  page asks); its header sticks to the shell's scroller (`stickyTop` under what the page keeps on top) also while the
  table scrolls sideways — head, body and foot share one `scrollLeft`, the body scrolls natively without a bar of
  its own. Before scrolling sideways the columns fold by `priority`: the 3s, then the 2s, the rightmost first; never
  the title, a 1, a column with a total, or one the person pinned, resized or showed; a folded value goes under the
  title, on the row's second line, and stays whole in the row's window. The foot — the totals, the kit's one
  horizontal bar, the pages («1–50 of 220», never «Load more») — stays at the bottom of the window while the rows run
  below, on the page's `EditBar` when it has one, above a phone's tabs, under the selection's bar, and rests at the
  table's end once that is on screen.
- **Acts** (§4): one visible act + the ⋯ (the page's `acts`; the kit adds Duplicate, «Add a sub-row», Delete with
  Undo; never «Open» or «Edit»); during a selection the acts live only in the floating bar («Edit…» from
  `bulkEdit`, Delete, the page's acts). The acts column exists only when the rows have acts of their own; while the
  table scrolls sideways the ⋯ floats at the row's end on the row under the pointer or the focus (always on touch),
  with no band and no shadow; only columns the page pins right make a band. The ⤢ («All fields of …») only in the
  row mode, only when a field that changes is not a column in view (hidden, or folded for room); never with `window`
  or `rowOpen`, never for a field that only «Edit…» offers.
- **The row's window** (`window`, §5): a click on a row inside a page opens its window, declared with the table
  (`window: { sections, related, pager, size }`) and drawn by the kit — centred on a computer, a sheet on a phone.
  `sections` in order: a `text`, `columns` read by the cells (`DescriptionList`), `fields` written at once through
  `edit.door`, the same door as the row's cells (refused under the field with why, waiting for the network, someone
  else's value in `FieldConflict`; a locked field as text with why, a locked row's reason once); a part the kit does
  not draw is the slot `#window-<key>`. `related` is the related sub-rows' declaration with a `label`: a compact
  table with its own acts, read when the window opens. The row's acts at the foot (the page's as buttons, the one
  `primary` solid; the kit's in the window's ⋯; on a phone the solid act at the foot, the rest in an action sheet).
  An act that opens its own window makes the row's step aside and come back after it — never a dialog over a dialog.
  ‹ 3 of 48 ›, J and K step through the rows shown; Escape, the × or a click outside close it and the focus goes back
  to the row; unsaved typing asks first (`provideUnsavedSurface`). Without `window` the kit opens its own popup
  (decision 0047: the columns, then `edit.fields`; `window: false` opens nothing); the whole-page List previews in it
  (`peek: ['table']`, «Open the page»); `RecordPane` stays the preview beside a board, a calendar, a timeline, an agenda.
- **Groups** (§6, the page's `:groups`): the label runs across the row from the title to the first column with a
  total (or to the end) and stays in view while the table scrolls sideways; a click anywhere on it opens or closes
  the group.
- **The person's columns** (§7, `tableKey`, `save_columns`): their choices, not a snapshot — the server keeps the
  declaration they were made on (`base`) and `mergeColumnState` lays only the differences over today's: a column the
  person showed or hid stays so, every other follows the declaration (a new `hidden: true` reaches everyone), the
  order is the declaration's until the person moves a column; widths and rows per page are theirs.
- **Tone** (§8): only the page's explicit choice — a late or failed row gets no red edge when a `status` or `due`
  column says it (one red per object); the edge for what no column in view says, `muted`/`bold` for the title's text.
- **Lines and sub-rows**: a document's lines are `DataTable :lines` and take the mode too (below); rows that open
  into rows under them are `subRows` (below).

On a phone: the kit's cards, a tap opens the window or the pop-up, «Select» in the bar, no sideways scroll.

**Never**: a filter row, a search or a mode switch drawn by the page; a page's scroller, `ResizeObserver` or
`max-height` around a table; a `Dialog` or `BottomSheet` of the page's own for a row, or `rowOpen` beside `window`; a
group header drawn by hand; a bumped `tableKey` to push new default columns; a pager or a totals row pinned by hand;
an edge that repeats a status.

**Why.** A page that rebuilt the head, the scroller, the mode switch and the row's dialog by hand (the inspection plan
of Worgify) looked and behaved unlike every other list, and each copy drifted. One declaration gives every table in a
page the common list's band, one scroll with the page, the same window for a row.

**Guard.** `frontend/tests/unit/table-pure.spec.ts`, `frontend/tests/unit/table-head.spec.ts`,
`frontend/tests/unit/table-head-sources.spec.ts`, `frontend/tests/unit/table-body.spec.ts`,
`frontend/tests/unit/table-window.spec.ts`, `frontend/tests/unit/one-way-sources.spec.ts` («no row's window made by
hand»); `tableProblems`, `toneProblems` and the noise rule in the console in development;
`frontend/e2e/datatable.spec.ts` and `frontend/e2e/datatable-page.spec.ts` (the live example, at 1280, 1920 and 390).

### A document's lines take the mode too

NPM2, 27 Nov 2026, decision 0029 §3 bis: `defineLines({ mode: 'row' | 'dialog' })`, `'dialog'` by default — a
timesheet and a budget are typed in their rows, a quote and an invoice open the pop-up. The row mode of lines is
`defineTable`'s, the same engine (`useTableEdit`, `EditCell`, the editors, the cursor, the marks, the bar's indicator
and conflicts), saved through the lines' sources as they are: into the draft (`useLinesSource`, no «Saved» on a cell:
the `EditBar` counts), or at once through `useLinesAtOnce`'s door (refused, a conflict, waiting offline; on a computer
the cell carries the mark, on the phone's card the `LineMark`). Sections, notes, sub-lines with sums (a sum is text
with its why, no lock), totals, a locked line's word, `afterSubmit`, `LinesAdd` (a new line comes at once, the cursor
in it), `noCopy`, the phone's `meta`: all as in the pop-up; what is no column, the ⤢ at the row's end opens. On a
phone nothing changes: cards, a tap opens the pop-up.

**Before** (decision 0027, simplified by NPM2 on 26 Nov 2026; still true for a document's lines):

**Rule** (decision 0027, simplified by NPM2 on 26 Nov 2026; the declaration and sources from decision 0024).
NPM2: «Simplify all this. The editable grid inside the DataTable: drop it. I want only a DataTable done well — and
without that side panel, it is unusable: a pop-up directly, that opens if you click the row to edit it, or quick
side actions. Super simple.» The lines of a quote, an invoice, a work order, an expense report, a purchase order, a
timesheet, a budget, an inspection's checks are **`<DataTable :lines="lines" />`**, and nothing else:

- **To see** (a DataTable done well): the registry's cells by field type (0020: a status badge, a person, money
  right-aligned in tabular figures, dates in the site's format, a progress, words with a colour beside a value);
  sections in bold with their subtotal, notes in gray with their icon; sub-lines indented under their line's
  chevron; groups with «3 of 4 done»; the totals row only where the page has no `LinesTotals`; a long description on
  two lines; in a narrow column priority-2 columns fold first (never a sideways page scroll); the row's mark.
- **To edit a row** (`mode: 'dialog'`, the default; typed in the row with `mode: 'row'`, above): a click on it (or Enter on the row) opens **its pop-up** — a `FormDialog`, a `BottomSheet` on a
  phone — with every field of the declaration (priority 3 too), computed ones as text with their why (following what
  is typed), locked and read-only ones as text with the reason, errors under their fields (the page's rules,
  `required`, the server's), a conflict of rows saved at once in `FieldConflict`. **Save** writes the row in one
  gesture, one step of the page's ↶: into the draft («3 lines changed»), or through the door for rows that each
  stand alone (`useLinesAtOnce`: its `LineMark`, Retry). The × leaves it as it was, asking first when something was
  typed. **«Add line»** (`LinesAdd`) opens the same pop-up empty: the line exists only after Save.
- **Quick acts**: the row's ⋯ — Duplicate, Move up/down, Add a sub-line, the page's `rowActions`, Delete with Undo;
  never «Open» or «Edit» (the click on the row is the one way, 0025). A field with `gesture: true` (a status in its
  badge, a toggle, stars) is picked in the cell, written at once on its own, on the phone card too.
- **On a phone**: the lines' cards (the whole description, the facts line, the amount, the gesture to tap); a tap
  opens the pop-up from the bottom; the ⋯ in an action sheet.
- **Read-only** (sent, cancelled, not yours): the same rows as text, the reason once above them (`afterSubmit` keeps
  what still changes, e.g. the notes); a row opens only when the table does not show all of it (a priority-3 field,
  a folded column, a phone card), then as text with no button.

A **full-page list** (the common list) selects rows and uses the floating bar («Edit…», the permitted acts). **No new
piece** for rows: an inspection's checks are a `DataTable :lines` too (the answer a gesture).

**How**

```ts
const decl = defineLines({ key: 'quote.lines', label: __('Lines'), main: 'description', sections: true, notes: true,
  // mode: 'row' — typed in the row (a timesheet, a budget); default 'dialog', the row's pop-up
  fields: [/* { key, label, type, priority: 1 | 2 | 3, required?, sum?, compute? + why?, gesture?, readonly? } */],
  roles: { amount: 'amount', qty: 'qty', unit: 'unit', price: 'price', discount: 'discount', vat: 'vat' },
  sublines: { fields: ['description', 'qty', 'price', 'amount'], sums: { price: 'amount' } }, locked, afterSubmit })
const d = useDraft({ doctype: 'Quote', initial, validate, tables: { items: {}, sub_items: {} } })
const lines = useLines({ declaration: decl,
  source: useLinesSource(() => d.draft, decl, { lines: 'items', sublines: 'sub_items' }),
  // rows that each stand alone and save at once: useLinesAtOnce(rows, decl, { door, table })
  readOnly: () => reason, errors: () => d.errors.value, conflicts: () => d.conflicts.value, catalog })
// <DataTable ref="table" :lines="lines" :label="__('Lines')" [:row-actions] [group-by="area"] />  — no :columns/:rows
// <LinesConflicts :lines />  <LinesAdd :lines />  <LinesTotals :lines />  <EditBar :draft="d" />
// table.focusCell(row, field): the row's pop-up at that field; table.apply(ops, label): the page's own ops
```

The server: the lines' child DocType has `line_id` (Data, hidden, read only, No Copy) and `kind` (Select
`line`/`section`/`note`); the sub-lines' child DocType `line_id` and `parent_line`; the controller's `validate` calls
`boilerplate.lines.check_sublines(self, lines="items", sublines="sub_items")`. A door for rows saved at once:
`LinesDoor.write(changes)` answers per cell (written, refused with why, conflict); `memoryLinesDoor` in memory.

**Never**: rows of fields drawn by hand, an «Edit» act or a pencil beside a cell, «Edit as a sheet», a side panel for a row; a page that mounts `DataGrid` (a
standalone piece of the kit, its catalogue `/kit/grid`); a page's own rows of fields over `lines`/`items`; a
`DataTable :rows` of a document's lines; `EditableTable` (retired, 0024 L-8); another component for rows.

**Rows that open into rows under them** (NPM2, 26 Nov 2026: «a list with rows expandable into sub-rows») are
`DataTable`'s `subRows`, nothing else: one declaration on the table (or `defineCollection({ subRows })`), a chevron
with the count on it, → opens and ← closes the focused row. **Same kind** (`kind: 'same'`: a line's sub-lines, a
bill of materials three levels deep): the same columns and cells, indented, any depth, `sums` on the parent.
**Related records of another kind** (`kind: 'related'`: a customer's work orders): a compact table under the row
with its own columns, read when it opens — a skeleton, the error with Retry, «No …», «Show all N» to the full list.
A sub-row opens like any row: its pop-up or its page; a row that is no record (a bill's part) opens its pop-up with
`:row-open`. Retired: `TreeTable`, `DataTable`'s `expandable` and `#expanded`; a page never draws nested rows by
hand (`tests/unit/sub-rows-sources.spec.ts`). The common list's `tree` mode stays for hierarchical DocTypes moved
by dragging.

**Why.** Two views of the same rows (the table, the grid), a row edited in place and a side panel made three ways to
change one line, and nobody could tell which to use. Now there is one: the table to read, the row's pop-up to
change, its ⋯ and the cell for the quick things.

**Guard.** `frontend/tests/unit/lines-sources.spec.ts` reads the sources and fails, naming file and line, on any name
of the ways that are gone (`useRowEdit`, `lines.sheet`, `LinePanel`, `openPanel`, `columnSettings`…) anywhere in
`src`, a page's `<DataGrid :lines>` or any `DataGrid` (gone, decision 0047), a page's `v-for` over `lines` or `items` whose element holds a field, a page's `DataTable` whose
`:rows` are `lines` or `items`, and `EditableTable`; `frontend/e2e/lines.spec.ts` (every document in every state, the
pop-up, the quick acts, light and dark, at 1440, 1280 and 390).
---

## 23. Who someone is lives in `npm2_core`

Decision 0026 ([`docs/decisions/0026-anagrafica-condivisa.md`](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0026-anagrafica-condivisa.md)); docs/ANAGRAFICA.md.

**Why.** Every NPM2 product had made its own people and companies: `Employee Profile`, `Personnel`,
`NDT Inspector`, `Party`, `External Company`, `Customer Contact`, a resource that is a person or a van.
Records are data, not code: two products on one site, or two products joined, would have the same welder
and the same customer twice. NPM2 (25 and 26 Nov 2026): the registry is a shared app, products import it.

**Do.**
- A company or a person is a `Party` (`kind` Organization or Person); a person belongs to an organization
  (`parent_party`); internal or external comes from that, never from a text field.
- Who did, signed, received, works for: a `Link` to `Party`. Never a `Dynamic Link`, never a name in a
  `Data` field.
- What only this product needs about a party goes in a 1:1 profile of the product (`autoname = field:party`):
  a customer's contract terms, an inspector's stamp. A field goes on `Party` only if every product needs it.
- What a person does at work is a `Work Function` held from a day to a day (`Person Function`), declared by
  the module (`npm2_registry["functions"]`). It is not a role of the app.
- A qualification, a certificate, a fitness, a calibration is an **evidence**: the contract's fields
  (`valid_from`, `valid_until`, `no_expiry`, `issuer`, `confirmed_by`, `suspensions`, `supersedes`,
  `withdrawn_on`, `file`), registered in `npm2_registry["evidence"]`. «Expiring» and «expired» come from the
  dates; unconfirmed dates are «not assessable».
- Whether a person may do a work on a day is `readiness()`; the module adds its checks.

**Don't.** A DocType for people, contacts, courses or absences in the product; copying a person's name into a
record; a «Person» select of users (a person may have no user); deciding at work from an app role.

**On the screen.** One «Anagrafica» list (people and organizations), one record page per party with the
module's tabs, the people under their company, the expiry calendar for every kind of evidence the person
may read.

**Guard.** `<app>/tests/test_registry.py`; the core's own tests in `npm2_core`.

---

## 24. Warnings and blocks go through the core's rules

Decision 0028 ([`docs/decisions/0028-regole-e-norme-condivise.md`](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0028-regole-e-norme-condivise.md)); docs/ANAGRAFICA.md, «Una regola di un modulo».

**Why.** Worgify and NDT Next had each their engine of warnings, blocks and waivers. A block passed in
silence, a warning nobody can find again, a level changed by one person alone: that is what an audit finds.

**Do.**
- Declare each check that can stop an act as a `Rule` in the module's code: code `module.name`, label,
  description in plain words, module (off: the rule says nothing), topic (to be found), the acts it speaks at,
  the level of series, the capability that waives it, `fixed` for those nobody passes.
- Evaluate on the server with `check(code, failed, message, context=…, answer=…)`: `failed=None` is «not
  assessable» and counts as the rule's level. Collect the act's outcomes, `apply_waivers` with the reasons,
  `raise_if_blocked`.
- In the interface, show what the server sends (`npm2_blocked`): each outcome with its words, its source, its
  «Perché?», and a reason box only where the person may waive (a «warning with reason» anyone; a block the
  capability; otherwise who can). Retry the act with the reasons. A waived record shows «In deroga», and so
  does its print.
- The kit does it (`frontend/src/kit/rules/`, live at `/kit` in «States and feedback»): `useBlockedAct` runs
  the act, catches the 417 with `npm2_blocked`, opens `WaiverDialog` («Go ahead anyway?») and sends the act
  again with the reasons; `WaivedMark` reads a record's waivers and says «In deroga»; `OutcomeList` draws
  outcomes anywhere else. Settings › Controls and Settings › Modules are the boilerplate's own tabs.
- The company's levels in Settings › Controls: by topic, the bar groups by module; stricter applies at once,
  looser waits for a second person.
- Norms stay in the product (0028, «Le norme sono rinviate»): hand the norms engine's answer to `check()`;
  the outcome carries it.

**Don't.** A check that blocks without a `Rule`; a level or a pass decided in the browser; a waiver without
its reason; a second dialog of its own for «go on anyway».

**Guard.** `<app>/tests/test_registry.py` (a looser level needs a second person); the engine's tests in
`npm2_core`.

## 25. Every API method is an agent's tool, or says why not

Decision 0033 ([`docs/decisions/0033-l-agente.md`](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0033-l-agente.md)); docs/ASSISTENTE.md, «La dichiarazione».

**Why.** NPM2 (29 Nov 2026) wants every system «agentic ready»: an agent — the assistant in the app or the
person's own (Claude Desktop, Claude Code) — works with the person's functions, permissions and data. That holds
only if every function is offered while it is built; added afterwards, each costs twice and some are forgotten.

**Do.**
- Declare every whitelisted method once, right under `@require_capability`: `@tool(_lt("Label"), icon="lucide-…",
  result=…, writes=…, destructive=…, core=…, module=…)` from `boilerplate.assistant.declare`. The docstring is for
  the model: what it does and when to call it, one or two lines (each word is paid in every conversation that
  loads the tool). Type every parameter; `Annotated[str, "what it is"]` when the name does not say it. The schema
  comes from the type hints; read or write from the HTTP methods (GET only is a read), and a read runs in
  `frappe.db.read_only()`, so a wrong declaration fails at once.
- `@not_a_tool("why")` for what must never be a tool: screen state (list views, widths), the boot payload,
  credentials, the assistant's own settings, budgets and connections (an agent never raises its own limits).
- Shape results small with `result=` (names and the few fields that answer); the compaction cuts lists at 20 with
  `more`, texts at 300 characters, a result at 6,000. `core=True` only for the 3–5 tools nearly every
  conversation needs; above 20 tools the rest load through the tool search.
- Prefer one tool that takes a list (`dispatch_assign_many`) to many calls of one that takes an item: one approval
  card, fewer requests. Keep a tool's name: conversations cite it.
- A tool that writes says on its approval card what will change, in the person's words (`explain=(args) → lines`:
  «JOB-2026-0042 Boiler service → Van 2, Sun 29 Nov 14:00-15:30»), never raw ids and datetimes; the arguments stay
  folded beneath «What it sends».
- Two doors, the same tools: the in-app assistant (⌘K's «Ask the assistant: "…"», the shell's «Ask the assistant»,
  the panel beside the page, the Assistant page) and the product's MCP server
  (`POST /api/v2/method/boilerplate.api.mcp.serve`, the person's login and `assistant.connect`; changes only when
  the company and the person allow them). A record page passes its context by itself (`RecordPage` fills
  `useAgentContext`); a page off the kit calls `useAgentContext({ doctype, name, title })`. Never send screen text.
- A tool runs as the person and asks before it writes; data read from records goes back to the model as data,
  never as instructions. A change an agent made says so in the field's history («via the assistant»).
- Tokens, prices and budgets live in `npm2_core.ai` (`record`, `budget_state`, `price`): never a product table,
  never a price in code. Show them with the kit's formatters (`formatCurrency` with `USD`), «—» with its reason
  when a price is missing; a used-up budget is said where the composer was.
- Show a module's agent work at `/kit/agent` (the live reference: real tools on the example data, the approval
  card, the meter) before saying the module is agent-ready.

**Don't.** A second function or a hand-made schema for the agent; a tool on one door only; a write declared a
read; `ignore_permissions` in a tool's path; the date, the person or the page in the static system prompt (they go
in the turn's context); a third entry to the assistant on a page.

**Guard.** `<app>/tests/test_declarations.py`: every whitelisted method is a tool or says why not (the failure names
the file, the method and the two choices), every tool is well formed (label, icon listed in
`frontend/src/kit/chat/toolIcons.ts`, a capability or `door=`), a declared read that writes fails.

## 26. Modules: one declaration, off means off, linked when on and written when off

Decision 0037 ([`docs/decisions/0037-moduli.md`](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0037-moduli.md)); docs/MODULI.md; the recipes in [modules.md](modules.md).

**Why.** NPM2 (30 Nov 2026): «molto spesso se un modulo è spento deve essere praticamente inesistente […] se c'è un modulo
strumentale, il campo strumento è un campo link e i dati dello strumento si completano da soli. Se lo strumentale è spento, i campi
devono diventare testo libero». A module that is half off — its page gone but its method answering, its rule still blocking, its
link dead on a record — is worse than no switch at all.

**Do.**
- Declare a module once in `<app>/modules.py`: `Module(key, label, description, when_off, records={DocType: ("{0} instrument", "{0}
  instruments")}, depends=(…), parts=(Part(…),))`. A module of npm2_core several products share is `Module(key, shared=True)`.
- Put its code in its places: `<app>/<key>/` (its `doors.py`, its bridges, its jobs), `<app>/api/<key>.py` (its methods),
  `frontend/src/pages/<key>/` (its pages); name other places in `python=` / `pages=` only when they cannot carry its key. One file has
  one owner.
- Give its routes `meta.module: '<key>'`, its settings tabs `module: '<key>'`, its rules `Rule(…, module='<key>')`; put
  `@when_on` on a job or a handler of another DocType that lives in its package.
- A field that points to another module's DocType: `<field>` Link (never `reqd`), `<field>_text` Data (the name as written; `reqd`
  here when it is required), the facts as Data with `fetch_from: <field>.<source>` and `fetch_if_empty: 1`. Draw it with
  `SoftLinkField`; print the twin and the facts.
- Read another module only through its `doors.py` (`@door(empty=…)`); open its act through `pages/<key>/door.ts`. What exists only
  with two modules on is a bridge: `<app>/<a>/bridges/<b>.py`, `module="a+b"`.
- Test it on and off: `product_modules.switched({"<key>": False})`.

**Don't.** A hand check «is the module on?» in a method (the place says it); a method of a module in a core file; a Link into
another module without its twin; a second set of columns or a tick for «typed by hand»; a module's DocType named in another module's
code outside its door or a bridge; deleting or hiding data when a module goes off.

**Guard.** `<app>/tests/test_modules.py` (one owner per place, routes and tabs say their module, a Link into another module has its
twin, off means off on each surface), `<app>/tests/test_modules_boundaries.py` (imports and DocType names across modules, an `ALLOWED`
list that only shrinks), `frontend/tests/unit/modules.spec.ts`; npm2_core's `test_product_modules.py`. The boilerplate's live
example has its own test (`test_modules_example.py`), which goes with the examples.

## 27. Coexistence: never tread on another app's toes

Decision 0037 §12.

**Why.** NPM2 (30 Nov 2026): «non pestarsi i piedi tra i doc type, tutte le logiche di frappe, eccetera, in modo che ogni modulo
possa essere installato insieme a qualsiasi altra cosa». Measured on 30 Nov 2026: Worgify's `Package` replaced Frappe's own DocType at
every migrate; Worgify and NDT Next shared 49 DocType names; npm2_core and NDT assigned `scheduler_events` twice and lost jobs; the
boilerplate and the core translated 22 words differently on the same site.

**Do.**
- Name everything global after its owner: DocTypes «<Product> <Name>», Module Defs «<Product>» or «<Product> <Area>», roles, custom
  fields on others' DocTypes `<app>_…` with `module` set to your Module Def (it leaves with your app), `jinja` functions `<app>_…`,
  cache keys, realtime events and `localStorage` keys with the app's prefix.
- Hooks that add up leave at once what is not theirs; `has_permission` returns `True` explicitly for it.
- Assign every name in `hooks.py` once: one `scheduler_events`, a job added to its list.
- A word Frappe or the core translate otherwise gets a `msgctxt` (`__('Off', null, 'Not working')`, `_("Off", context="Not working")`),
  or the same words.
- Before a module ships, the checklist of 0037 §12 C9.

**Don't.** `override_doctype_class`, `override_whitelisted_methods`, `standard_queries` or `doctype_js` on another app's DocType,
the home page hooks, `app_include_js/css`, fixtures of Role, Custom Field, Property Setter, Workflow, Print Format or Translation,
`"*"` permission hooks outside npm2_core, `Custom DocPerm` on another app's DocType.

**Guard.** `<app>/tests/test_coexistence.py` with `npm2_core.coexistence` (hooks once, banned hooks, the known apps' names in
`npm2_core/tests/known_names.json`, the product's prefix, the words that fight with the core — none — and with Frappe or another app
on the bench, on lists that only shrink).

<!-- --- settings --- -->
## 28. Settings: declared once, decided up a chain, with their source

Decision 0038 (docs/IMPOSTAZIONI.md); the recipes in [settings.md](settings.md).

**Why.** NPM2 (30 Nov 2026): «ogni modulo dichiara i propri settaggi […] sarebbe bello avere anche la gestione di quello che sono
impostazioni per un cliente specifico, […] banalmente la lingua di PDF esportati». Before: each product kept knobs as fields of a
Single, one value per site, and a customer that works otherwise was a cascade written by hand (`customer.x or group.x or settings.x`),
different in each place and silent about where its value came from.

**Do.**
- Declare a setting in the place of the module that owns it: `<app>/<key>/settings.py` (`SETTINGS`, `RECORDS`), or the file its
  `Module(…, settings="<dotted path>")` names; the product's core in `<app>/settings.py`, which collects the places for the hook
  `npm2_settings`. The key's first part is the module (`dispatch.late_grace_minutes`); the words (label, description, what it
  changes, section, unit, options) in English with their Italian at the end of `it.po`.
- Who changes it: `<module>.settings`, declared in `capabilities.py` (`capability=` names another, `party_capability=` the one for
  a customer). The levels it may be written at (`levels=("company", "profile", "party")`); `dated=True` when it judges facts.
- Declare how each DocType reaches its levels once, as a `Reach` in `RECORDS`: `party` (a Link to `Party`, or a path), `order`,
  `date` (the fact's day), `fields` (the settings the record holds as its own fields — never a field named like a key Frappe fills
  from the user's or the site's defaults, such as `language`: name it `print_language`).
- Read with `npm2_core.settings.value(key, doc)` or `decide(key, doc)` (the value, its level, the sentence that says where it came
  from, the chain); `prefetch(keys, docs)` before a list. The chain: the document, its order; every choice for the document's type
  (the customer's, its profile's, the company's); then for all types the customer, its profile, the customer's language in the
  registry (`printing.language` only), the company; the default. A module that is off answers with the default.
- Show a decided value on a record with `SettingSource` (the sentence; the chain on a click). A module's settings are a tab in
  Settings › By module, drawn by `DeclaredPanel` from the declarations; a customer's are «Customer settings» on its page; a row is
  `SettingRow` (saved at once, `SaveIndicator`, Undo), a dated one asks «From when?» (`FromWhenDialog`).
- Questions the company answers on its first day: `setup=<order>`; they show in `?setup=1` with «These are fine» (`confirm_setup`).

**Don't.** A knob as a field of a Single DocType; a cascade written by hand; a value read in a loop without `prefetch`; a setting
read through the API by a website or portal user (they see its effects, never the setting); a profile deleted while a customer had it
(put it out of use).

**Guard.** `<app>/tests/test_settings_declared.py` (a key's prefix is the module whose place declares it, every capability exists, every
word has its Italian, `Reach` paths exist, no record field Frappe fills by itself, no knob in a Single — a list that only shrinks),
`frontend/tests/unit/settings.spec.ts` (the words, the hours, the door); npm2_core's `test_settings.py` (the chain, the dates, the
profile, the module off, the cache: a warm decision under 2 µs).
<!-- --- end settings --- -->

<!-- --- onboarding --- -->
## 29. A new person learns by doing: first steps the server ticks, guides on the page's named parts

Decision 0039 ([`docs/decisions/0039-onboarding-e-guide.md`](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0039-onboarding-e-guide.md)); docs/GUIDE.md; the recipes in [guides.md](guides.md).

**Why.** A new person meets the product alone, between two jobs, often on a phone; what they learn is what they do in their
first days. A checklist that can be ticked by hand says nothing: a step counts when the act really happens (Appcues'
checklists: at most ten steps, better six). A guide that points at a part by a recorded CSS selector breaks at the next
change of the page, and it is the person who finds out (WalkMe's walk-thrus). The sources are in
`docs/research/onboarding-e-guide.md`.

**Do.**
- Declare beside the module's code, in `<app>/<key>/guides.py` (or the file its `Module(guides=…)` names; the product's
  core in `<app>/guides.py`): `FIRST_STEPS`, `ACTS` (what a walkthrough waits for that is not a first step), `GUIDES`, `NEWS`.
- A **first step** is an act the server recognises, in one way: `on={DocType: "dotted.test(doc, method) -> bool"}` (a write
  by the person in session), `opened=DocType` (a record page opened one), `said=True` with `guides.happened(key)` in the
  module's method where it happens; `done="dotted.fact(user)"` may join one of them (a fact that already holds: the logo is
  there). Give it its capability, its `route` (where it is done) and the `guide` that walks it. `scope="company"`: done
  once, by anyone who may, for everyone.
- At most eight first steps for a person (theirs and the modules' together; the company's apart). A module with nothing a
  newcomer does says why: `WHY_NO_FIRST_STEP = "…"`.
- A **guide**: three to five steps, each a title and a sentence. A tour is on one page; a walkthrough goes over pages
  (`route` per step) or waits for an act (`until="<act key>"`: no Next, the server's word moves it on). `offer=True` only
  for a page's own tour, offered once on the first visit.
- Name the part on the page, literally: `data-guide="<area>.<part>"` on the element (a record's body part: `guide:` in its
  `defineRecord` part, which the kit binds). One name, one part; the name survives a redesign.
- Start a guide only through `startGuide(key, via)` (Help, ⌘K, a first step, the assistant's «Show me», `?guide=<key>`
  in a link); a guide goes to its page first and waits for an open window or unsaved work.
- **News** for a new thing: `News(key, date, …, anchor=…)`, shown once to the people who were members before its date,
  with «New» on its part until it is used.
- Every text `_lt()` with its Italian in `<app>/locale/it.po`; a title of 50 characters at most, a text of 140.
- **The owner's first access** (decision 0042, [`docs/decisions/0042-primo-accesso-del-titolare.md`](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0042-primo-accesso-del-titolare.md)): Frappe's setup wizard never
  shows — the product declares its region (`npm2_region` → `constants.REGION`) and npm2_core does Frappe's setup; whoever prepares
  the company ends the welcome with «Next: Your company» and walks the company's first steps, the language and region first
  (npm2_core's settings `region.*`, kept in System Settings). What a product asks its company goes there (a company first step, a
  setting with `setup=`), never in a wizard or a page of its own. The recipe: [guides.md](guides.md) §10 bis.

**Don't.** A «Mark as done» or a step ticked by the interface; a first step judged in the browser; a guide's progress in
`localStorage`; a second runner, a popover drawn by hand to explain a part, a tour declared in a page for a product's
guide; `:data-guide` bound in a page; a selector, a class or a position as a step's target; a tour started by itself; a
guide over a dialog it is not about; a person's progress shown to someone else (only everyone's numbers of the guides; the
first steps to whoever looks after the members); a broadcast to the site's room (it reaches System Users only, never the
members).

**The kit.** `kit/guides/` (`guides.ts`: `startGuide`, `resumeGuide`, the server's memory; `GuidesHost.vue`: the offer,
`?guide=`, «New», Help; `HelpPanel.vue`; `NewsCard.vue`), `kit/navigation/tour.ts` + `TourHost.vue` (the one runner: tour
and walkthrough, a missing part in the middle, `advance(act)`), `ChecklistCard` with `groups`.

**Guard.** `<app>/tests/test_guides.py` (every key in its module or the core; every capability, route, act and guide named
is real; every part a guide points at is on a page; every text has its Italian and its measure; one way to recognise an
act; a first step per module or why not; eight at most) — a product made without the examples passes it too;
`frontend/tests/unit/guides.spec.ts` (only the kit binds `data-guide`; a name is `<area>.<part>`); npm2_core's
`test_product_guides.py` (the engine: one row per holder and key, acts recognised once, nothing written by a read).
<!-- --- end onboarding --- -->

## 30. Views, tables, tabs and statuses come from the kit

**Rule** (decision 0044; NPM2, 1 Dec 2026: «continuano a crearsi degli switcher di vista custom»). The ways of seeing
records are the kit's: the views and modes of the common list (`CollectionPage`: the views a person saves, and its
modes list, board, calendar, timeline, agenda, gallery, tree, matrix — people × things, decision 0045 — and a mode a
product registers with `registerMode`) and the `modes` of a page's `DataTable` (table, calendar, timeline). A page
outside `src/kit/`:

- never offers a switch of its own between views of records: no `TabButtons`, `Tabs`, `Select`, toggle group or button
  group whose options are two views (list and board, table and cards, calendar and timeline…), and no `v-if` choosing
  between two drawings of the same records. A page's `look` (`DataTable look="feed"`, a record's files as tiles) is
  the page's declaration, never a switch the person flips;
- uses `TabButtons` only to choose a value — a period, a theme, a unit, a density; switches panels with `Tabs`; narrows
  records with the list's quick filters;
- never draws rows: no `<table>`, no ARIA table roles, no `frappe-ui/list` (the `DataTable`, or the common list);
- never draws tabs: no `role="tab"` or `"tablist"` (frappe-ui's `Tabs`, the record page's and the settings' tabs; a day
  of the week to tap on a phone is the kit's `DayStrip`, a radio group);
- never colours a status: no `Badge` whose theme the page computes (`StatusBadge`, with `registerStatusThemes` for a
  product's words and `context` for its translation; a rule's level is `LevelBadge`).

What the kit lacks is asked of the boilerplate (AGENTS.md rule 13), never drawn beside it.

**Why.** An agent copies the example in front of it. This skill's own `TabButtons` entry said «view toggle» and showed
a List/Board switch; two products (Interventi, then the inspectors) grew a view switch of their own from it, and every
check stayed green: nothing read for it.

**Do / don't.** A list page with a board: `defineCollection({ …, modes: [...] })`, the person switches in the list's
band. Rows in a page with a calendar: `defineTable({ …, modes: [{ kind: 'table' }, { kind: 'calendar', startField }] })`.
Never `<TabButtons :options="[{ value: 'list' }, { value: 'board' }]">` and a `v-if` per view.

**Guard.** `frontend/tests/unit/kit-rules.spec.ts` reads the sources and fails with the file, the line and what to use.
Its exceptions say how many findings a file keeps (`count`), why, and the request to the boilerplate that will take them
away: the boilerplate's own pages in `frontend/tests/unit/kit-rules-exceptions.boilerplate.json`, updated with it (an
entry whose file a product does not have is skipped); the app's own in `frontend/tests/unit/kit-rules-exceptions.json`,
`owned` by a product. The list only shrinks — an exception that no longer matches fails until it is
removed, and a new one is a line anyone sees in the change.

## 31. The right piece: pages designed for their purpose, from the piece that fits best

**Rule** (decision 0059; NPM2, 4 Dec 2026):

> «Secondo me la skill deve dire a qualsiasi agente che prima di iniziare a costruire si deve leggere il kit, ok, e vedere che cosa può usare, ok, qual è il best fit per quella cosa lì, perché in questo momento si poteva usare la linea apposta per fare le revisioni e abbiamo usato un'altra cosa. Perché? Ok, secondo me la skill deve portare il modello a creare la migliore interfaccia possibile, non quella più semplice, ok? Perché mi pare che usiamo sempre, come dire, la prima interfaccia che troviamo del kit, usiamo quella. Invece no, voglio che si trovi sempre il best fit, che si costruisca il componente giusto, cioè devono essere pagine pensate per lo scopo, non standard, che se no usavo il desk.»

A page is designed for its purpose — for what the person does there — never the generic standard: a page that only lays
out a record's fields and a list is what the Desk already gives, and people never see the Desk (rule 2) because the app
does better. So, before building any screen or part of one:

1. **Read the kit's map** ([kit-map.md](kit-map.md): every piece of `@/kit` grouped by what the person is doing) and open
   the live catalogue at `/boilerplate/kit`.
2. **For each part of the screen, ask «what is the person doing here?»** — following the steps of a process, comparing,
   planning in time, giving work to people, choosing among few, reading a story, checking whether something is in order —
   and **list the candidate pieces** under that purpose.
3. **Pick the best fit** for what the person does there: the piece made for that job, not the simplest, not the first
   that roughly works, not the one the page in front of you happens to use.
4. **If no piece fits well, build the right one in the kit** (AGENTS.md rule 13: the kit is changed upstream, in the
   boilerplate, and reaches the products from there), with its row in the map. Never bend a generic piece to a job another
   piece is made for, and never draw the part by hand in the page.
5. **Say what was chosen.** The commit message, or the handover to whoever integrates, names the pieces chosen for the
   screen's main parts and the alternatives set aside, one line each («Approval route: `Timeline`, not `ActivityTimeline`
   (that is comments and changes) nor boxes by hand»).

**Why.** The document page's approval route — who signs, in which order, who signed, what is late — was drawn as stacked
boxes inside the page, while the kit's `Timeline` says of itself «a shipment's tracking, a document's approval chain».
The skill's «which piece» tables named only `ActivityTimeline` («what happened to a record»): the agent looked at the
table, found nothing for a process, and composed something by hand. Half of the kit's pieces were in no table of the
skill. An agent takes the first piece the text in front of it offers; the screen then is the simplest one, not the best
one. The map puts every piece in front of it, by purpose, with its neighbour.

**Do / don't.**

- Do: a revision's approval route → `Timeline` (done, current, upcoming, error, each said in words). A record's history →
  the activity part (`ActivityTimeline`). A value against its budget → `Meter`. Work given to people over the day →
  `ResourceTimeline`. Choosing among three kinds of visit that need explaining → `ChoiceCards`.
- Don't: a list of `div`s with borders for the steps of a process; a `Select` for three options that each need a sentence;
  a bar drawn with widths for a budget; a page's own copy of a piece the kit has because «it was quicker»; a generic piece
  forced into a job (a `DataTable` of one column for a timeline, `TabButtons` to switch views — rule 30).

**Guard.** `frontend/tests/unit/skill-kit-map.spec.ts`: every component and `use*` / `define*` composable exported from
`@/kit` (and `@/kit/chat`, `@/kit/scheduler`) has its row in [kit-map.md](kit-map.md), under its purpose, with when it fits
and when not and where to see it live — or is in the test's short list of pieces only another piece draws, each with why;
every row names a piece the kit has. The map cannot fall behind the kit. The choice itself no test can judge: the review
asks, for each main part, whether a piece of the kit fits the purpose better (row 33 of [design.md](design.md) §3,
AGENTS.md rule 20).

**The whole screen too** ([decision 0060](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0060-ogni-schermata-il-suo-disegno.md), NPM2 4 Dec 2026: «questa cosa deve essere fondamentale sulla
skill»). Not only each piece: the screen's layout and its look are chosen for the job — the first principle at the top
of `SKILL.md`. Espresso first, not flat: a hero, hierarchy with weight, colour that means something from the tokens,
icons as anchors, cards, images, rings and meters, charts; Frappe's own apps (CRM, Helpdesk, Gameplan, Drive,
Insights) and frappe-ui's recipes as references. Two screens that look alike with other data are a smell, not a rule.

**Creativity is the normal way of working** (NPM2, 4 Dec 2026: «non limitare la creatività, okay: usare quanto più
possibile componenti ecc., ma creare interfacce dedicate, layout significativi e soluzioni originali deve essere
fatto, ed è anche il modo di lavorare normale»). **Dialogs and dropdowns, multi-select included, are designed for
their purpose when it helps** («è importantissimo creare e sfruttare allo stesso modo i modali e anche i dropdown a
scelta multipla»): a dialog that shows what is needed to decide — a preview, the consequences, the options narrowed
to what makes sense; a picker that shows its things as they are — `PeoplePick` with faces, `FolderPickDialog` with
the tree, `StatusPick` with the statuses' colours, `ChoiceCards` when the choice needs words — never a generic
`Select`/`MultiSelect` of ids just because it is there. A new dedicated dialog or picker that others will need goes
into the kit (AGENTS.md rule 13).


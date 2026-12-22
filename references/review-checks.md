# The review's checks, area by area

**Contents**
- [How to read a check](#how-to-read-a-check)
- [A. The product's structure](#a-the-products-structure)
- [B. The server](#b-the-server)
- [C. Data, lists and views](#c-data-lists-and-views)
- [D. Record pages and acts](#d-record-pages-and-acts)
- [E. Forms, windows, menus and saving](#e-forms-windows-menus-and-saving)
- [F. Look, states and access](#f-look-states-and-access)
- [G. Words and translations](#g-words-and-translations)
- [H. Tests and the way of working](#h-tests-and-the-way-of-working)

The catalogue of the review mode ([review.md](review.md) is the method): every rule an NPM2 product keeps, turned into what
to read and what breaking it looks like in code. The rules' own text stays where it is — the founding rules in
[founding-rules.md](founding-rules.md), the repository's rules in `AGENTS.md`, NPM2's decisions in `docs/decisions/` —
and wins over this page: when a check here and a rule disagree, follow the rule and say so in the report.

## How to read a check

Each check has an ID (`B2`), the rules it comes from, its tier and a default severity (review.md › Severity), then:

- **Read**: the files where the rule lives in a product (`<app>` is the app's folder).
- **Broken when**: the shapes of the code that break it. A shape is a reason to read, never a verdict: confirm it in the
  file, with the code around it.
- **Not broken**: what looks like it and is allowed.
- **Fix**: the one way, with the piece or the reference that holds it.

`scripts/review_map.py` prints leads under these IDs: lines that often break the check. A check without leads is checked
by reading; a check with leads is still read, since a lead finds only the shapes it knows.

## A. The product's structure

Read first: it decides what the rest must look like.

- **A1 · Level 0 used as built, never rebuilt** (structure.md › The layers; decisions 0063, 0065; Must, Important).
  Read: the DocTypes, the modules, the pages. Broken when: the product has its own DocType, page or method for what a
  layer already gives — people, companies, contacts (`Party`), files and folders, numbering, notifications and to-dos,
  first steps and guides, print, signatures, the public check, rules and waivers, reports and dashboards, import and
  export, comments and activity, a long job, the demo — or it copies a core module's code instead of taking it with
  `--with <key>`. Fix: the layer's piece, connected by its declaration (structure.md's tables).
- **A2 · Modules: one declaration, its places, off means off** (rule 26; decisions 0037, 0097; Must, Blocking when a
  module off still writes, Important when a part off still shows or prints). Read: `<app>/modules.py`, each module's
  folder, `doors.py`, `bridges/`, `pages/<key>/door.ts`, and what the module declares in shared files (`hooks.py`,
  capabilities, notices, prints, `records.ts`). Broken when: what a part's «off» words promise is not kept — its field
  printed, seeded, checked or shown with the part off (`is_enabled("<key>.<part>")` asked nowhere); a tool or a bridge
  of two modules offered with one of them off (`module="a+b"`, `@when_on`); a module's code lives outside its places (`<app>/<key>/`, `<app>/api/<key>.py`, `pages/<key>/`) with no
  declaration naming it; a module imports another module's code other than its `doors.py` (Python) or `door.ts` (pages);
  a Link into another module's DocType instead of a soft link (`SoftLinkField`); a job or a handler of a module without
  `@when_on`; a module split only to fit the menu; the product's say written outside `modules.py` (`always`, `offered`,
  `level`). Fix: modules.md §1–§5.
- **A3 · The menu is the daily work** (rules 26, 32; AGENTS.md rule 3; decisions 0061, 0065, 0085; House style,
  Important). Read: the routes' `meta` (`module`, `nav`, `access`, `sectionHome`), `modules.py`'s sections,
  `settings/setup.ts`. Broken when: a menu list written by hand; an entry with no module or fixed block; set-up data
  (records made once, then picked from a link: types, units, rates, terms, templates, categories) in the menu instead of
  `defineSetup`; more than 7 entries without titled sub-sections, more than 3 sub-sections; labels that are not short
  plural nouns («Manage …», «… list»), two entries with one icon; a dashboard as a section's first page; a child record
  (a line, a revision) with an entry; a tool used now and then (import, a bulk change) as an entry. Fix: structure.md ›
  The menu, › What gets a menu entry; settings.md.
- **A4 · The shell, the kit and the skill are the boilerplate's** (AGENTS.md rule 13; decisions 0062, 0075, 0076;
  Must, Important). Read: what the map lists under «The boilerplate's files the product changed». Broken when: a
  product changed `frontend/src/kit/`, `layouts/`, `realtime/`, the skill, a guard test, `docs/decisions/` or the
  scripts; a line added to a shell file for what has a place (a badge in every header, a band, rows of «You», work at
  sign-in or sign-out, a reader in front of `get`, a party's parts, kinds of evidence) instead of `frontend/src/product.ts`
  and `layouts/places.ts`; the kit importing the app (`@/components`, `@/pages`, `@/settings`, `@/layouts`) instead of
  `kitParts.ts`. Not broken: routes in `router/routes.ts`, tabs in `settings/registry.ts`, a module's part between its
  `module:<key>` markers in `Home.vue`. Fix: the change upstream, in the boilerplate, then `update_from_boilerplate.py`.
- **A5 · The main screen follows the object's shape** (structure.md › An object's main screen; decision 0077; Guidance,
  Minor; Important when it breaks the work). Read: each module's main page and its list's `modes` and `opens`. Broken
  when: a board, a calendar, a planner, a file browser or a tree imitated by a list (a «folder» column, a «stage»
  column to sort by hand); the shape's piece built in the product instead of the kit. Fix: the table in structure.md.
- **A6 · Home, a section's home, figures** (home-and-figures.md; decisions 0052, 0065; House style, Important). Read:
  `Home.vue`'s module markers, `pages/<key>/door.ts`, routes with `sectionHome`, `<app>/<key>/analytics.py`. Broken when:
  a welcome page or a dashboard entry instead of the person's work; a module's figures computed in a page instead of a
  report declared in `analytics.py` (`REPORTS`, `DASHBOARDS`, `in_section`); a `KpiStrip` that repeats a list's queues;
  a section's home that is a dashboard, or one where nothing needs it. Fix: home-and-figures.md §3–§7.

## B. The server

- **B1 · People never see the Desk** (rule 2; AGENTS.md rule 1; decision 0001; Must, Blocking). Read: every link the
  product writes — in pages, e-mails, notices, PDFs — and `<app>/roles.py`. Broken when: `/app/…` or `/desk/…` in a link;
  `get_url_to_form`/`get_link_to_form` in what a member receives; a notice for a record no app opens (its DocType missing
  from the module's record link, `npm2_notice_links`); a role with `desk_access = 1`, or roles as fixtures. Fix: an app
  route; `record_link` and `RECORD_ROUTES` (modules.md › Telling a person).
- **B2 · Capabilities, checked on the server** (rules 3, 25; AGENTS.md rule 2; decision 0002; Must, Blocking). Read: every
  whitelisted method (the map lists them), then what it returns or writes, to the end. Broken when: a method that reads or
  writes app data without `@require_capability` first; a capability that does not match the act (a `.read` capability on
  a method that writes, one module's capability on another module's data); `ignore_permissions=True`, `set_user` or
  `flags.ignore_permissions` that lets a person reach records Frappe would refuse them; `allow_guest=True` on anything but
  what a guest must open (the public check, the brand's images, sign-in); a decision taken on roles (`get_roles`,
  `roles.includes`) instead of capabilities; a product control (layout, brand, the AI) under an app capability instead
  of a system one (`Capability(system=True)`); a route without `meta.access`. Not broken: a method generic over
  DocTypes (a door: editing, files, lists) that resolves the DocType's capability and checks it inside, before it reads
  anything (`check_capability`, the door's own check), or one any member may call that checks `require_app_access` and
  then Frappe's permission on the record — read the body, no test checks this; permissions skipped after the capability
  and the record's own check, to write what the system keeps (a counter, a log). Fix: founding-rules.md 3.
- **B3 · States computed on the server; a record moves by its one door** (rule 4; rule 1 answer 4; kit-record.md › Moving
  a record through its states; Must, Important). Read: the controllers (`validate`, `MOVES`, `BACK`, `move`), the methods
  that change a status, the pages that show one. Broken when: a page works out «late», «expired», «done», a count or a
  total and shows it as the record's state; a status written by an act that writes only the status, or outside the
  record's `move` (`doc.status = …`, `set_value(…, "status", …)` in a method); the page keeping its own status colours.
  A state that follows from a date (late, expiring, expired) is the kit's — the column's `kind: 'due'` with its options
  (`warnDays`, `expires`), `dueState`, the record's `evidence` — never a threshold or a colour map of the page's own;
  a threshold that changes the work is a declared setting (B6) or the server's. Not broken: a status a person picks, as
  a field; the page's own view state (a filter, a tab). Fix: the state computed in the controller, shown as it comes;
  `registerStatusThemes` once.
- **B4 · Every method is an agent's tool, or says why not** (rule 25; decision 0033; Must, Important). Read: the
  methods' decorators and docstrings. Broken when: neither `@tool(...)` nor `@not_a_tool("why")`; a parameter without a
  type; no docstring, or one written for people instead of the model; a write that does not say in words what it changes
  (`explain`); a second function or schema made for the agent; a big result where a small one serves. Fix:
  founding-rules.md 25.
- **B5 · Warnings and blocks go through the core's rules** (rule 24; decisions 0028, 0086; Must, Important). Read: the
  controllers' and methods' checks that stop an act, `<app>/<key>/rules.py`, `npm2_rules`, the pages' acts. Broken when:
  a check a person may pass with a reason (an expired certificate, a missing document, a limit) written as
  `frappe.throw` instead of a `Rule` with `check`, `apply_waivers`, `raise_if_blocked`; a waiver without its reason or
  without the waiving capability; the page passing a block by itself or drawing its own «go ahead anyway» instead of
  `postAct` and the kit's act runner, or `OutcomeList :draft` when the act is the window. Not broken: `frappe.throw` for
  what is never passed (a wrong value, a missing permission, data that would break). Fix: kit-domain.md › The rules'
  blocks.
- **B6 · Settings declared once, read up the chain** (rule 28; AGENTS.md rule 15; decisions 0038, 0098; Must,
  Important). Read: `<app>/<key>/settings.py`, the product's Single DocTypes, every read of a value that decides how the
  code works. Broken when: such a value is a field of a Single, a constant edited per customer, or a `site_config` key;
  it is read by hand (`get_single_value`, a cascade company → customer → default written in the code) instead of
  `npm2_core.settings.value`/`decide`; a list reads it per row without `prefetch`; a value that would break the work left
  to the company instead of `fixed="why"`; a fixed choice still drawn. Fix: settings.md.
- **B7 · Who someone is lives in npm2_core** (rule 23; decisions 0026, 0064, 0080; Must, Important). Read: the DocTypes'
  fields (the map notes them). Broken when: a product DocType for people, companies, contacts, courses or absences; who
  did, signed or received kept as a name in `Data`, a `Dynamic Link`, or a Link to `User` where the person is meant; what
  a person does as an app role instead of a `Work Function`; a qualification, certificate, fitness or calibration —
  of a person, or of a thing (`subject: "equipment"`: an instrument, a vehicle) — kept as a date overwritten on the
  record instead of its evidence DocType (`npm2_registry["evidence"]`) with the dates a person confirmed; «may they work today» computed outside `readiness()`;
  a Link to `Party` whose DocField has no `link_filters` saying the role and the kind it wants (a customer field that
  offers suppliers and people, decision 0111), a role kept as a Select or a check box, a list «of customers» filtered on
  anything but `role_line`. Not broken: a
  Link to `User` for an account (who logs in, who is assigned). Fix: a Link to `Party`, a 1:1 profile
  (`autoname = field:party`); domain.md.
- **B8 · Coexistence** (rule 27; AGENTS.md rule 14; decision 0037 §12; Must, Blocking for a hook that overrides another
  app). Read: `hooks.py`, every global name. Broken when: a hook where the last app wins (`override_doctype_class`,
  `override_whitelisted_methods`, `doctype_js` on others' DocTypes, `standard_queries`, home page hooks,
  `app_include_*`, fixtures of shared records); a name in `hooks.py` assigned twice; a `has_permission` that does not
  return `True` explicitly, or returns `"*"`; a DocType, field, cache key, realtime event or `localStorage` key not named
  after its owner; a word Frappe translates otherwise without its `msgctxt`. Fix: founding-rules.md 27.
- **B9 · What changes arrives by itself, as a signal** (AGENTS.md rule 23; decision 0107; House style, Minor; Important
  where a person acts on a stale screen). Read: every write without `save()` (`frappe.db.set_value`, `db_set`, SQL
  updates, jobs) and every realtime event. Broken when: a field a list or a page shows is written so and not told with
  `changed(doctype, name)`; an event sent with `frappe.publish_realtime` around `npm2_core.realtime`; an event not named
  `<app>:<event>`; an event that carries data the room may not read (send the signal; the screen reads with its
  permissions). Fix: `boilerplate/realtime.py` (renamed in a product), data.md › In an NPM2 product.
- **B10 · Notices, paper and numbers are declared, never built** (decisions 0032, 0067; Must, Important). Read: what
  sends mail or notices, what makes PDFs and numbers. Broken when: `frappe.sendmail` or a `Notification Log` written by
  hand instead of a notice in `<app>/<key>/notices.py` sent with `notify()`; a PDF made with `get_pdf`/`get_print`
  instead of an `npm2_documents` entry and a template extending the core's base; numbers made by hand (`make_autoname`,
  a counter) instead of `numbering`. Fix: modules.md › Telling a person; print.md.
- **B11 · Security the review sees** (Must, Blocking). Read: the methods that take text from a request. Broken when: SQL
  built from strings (`frappe.db.sql(f"…")`, `.format`, `%`, `+`); a DocType or a method name taken from the request and
  used without a check (`frappe.get_doc(doctype, …)`, `run_doc_method`); `eval`/`exec`/`safe_eval` on what a person typed;
  a file path from the request; a secret in the code. Fix: parameters (`%(name)s`), an allow-list, the core's pieces;
  Semgrep's finding fixed (AGENTS.md rule 11).
- **B12 · The region, the brand and the guides** (rule 29; AGENTS.md rules 16–18; decisions 0039, 0042, 0043; Must for the
  first two, House style for guides; Important). Read: `hooks.py`, `brand.py`, `<app>/<key>/guides.py`, the pages that
  bind guides. Broken when: Frappe's setup wizard shown or a wizard of the product's own, System Settings written in an
  install (`setup_wizard_*`); `app_logo_url`, a favicon or `brand_html` hook, a brand colour in the tokens, images not
  through `check_image`; a first step that is a tick instead of an act the server recognises; a guide started by itself
  instead of `startGuide`, progress in `localStorage`; `data-guide` written on a part the kit should bind. Fix: guides.md,
  brand.md.
- **B13 · The server's words translated** (rule 5; Must, Important). Read: `frappe.throw`, `msgprint`, labels, notices,
  PDFs. Broken when: a message without `_()`; a sentence built with f-strings, `%` or `+` inside `_()`; a label kept at
  import time with `_()` instead of `_lt()`. Fix: `_("… {0} …").format(x)`; the Italian in `<app>/locale/it.po`.
- **B14 · The person's preferences** (AGENTS.md rule 12; Must, Important). Broken when: the user's settings record saved
  directly instead of through `locked_preferences` (row lock, then only your keys).
- **B15 · No code from AGPL Frappe products** (AGENTS.md rule 8; decision 0009; Must, Blocking). Read: copyright
  headers and code that looks lifted (Gameplan, CRM, Helpdesk, Drive, Insights, LMS). Broken when: such code or a file
  «Modifications copyright». Not broken: patterns; frappe-ui and Frappe Framework (MIT).

## C. Data, lists and views

- **C1 · Data through the kit's doors** (rule 12; AGENTS.md rule 6; data.md; Must, Important; Blocking where data is
  lost or wrong). Read: every read and write of a page. Not broken: a read that fills a block and shows its own error
  there (`ErrorState`, rule 17) instead of `attempt()`'s toast. Broken when: `useCall` on a `/api/method/…` URL without
  `callUrl()` (it returns `null`, silently); `fetch`, `axios`, `createResource`/`createListResource` (v1, frozen) in a page;
  `frappe.client.*` called from a page where the module has (or should have) its own method; an act's call without
  `attempt()`; `useDoc().doc` mutated to save; `useList` reloaded after a filter change without its reset. Fix: data.md,
  the kit's doors (`useRecordEdit`, `useDraft`, `list.change`).
- **C2 · Every list is one `defineList`; rows in a page are one `DataTable`** (rules 15, 22; decisions 0020, 0029,
  0047, 0073; House style, Important). Read: every list page and every table in a page. Broken when: a list page that is
  not `CollectionPage` + `useCollection(defineList(…))` in a `.ts` factory; a `<DataTable>` with props by hand instead of
  `v-bind` of the declaration and only `rows`, `loading`, `error`, `total`; a `<table>`, `ListView`, `frappe-ui/list`, a
  `<DataGrid>` in a page; a filter row, search, mode switch, scroller, `ResizeObserver`, row dialog or group header by
  hand; a document's lines as a `v-for` instead of `defineLines` + `useLines`; a column with `kind` where its field's type
  says it; a cell that writes without a gesture; more than one coloured mark or one visible act per row. Fix:
  kit-lists.md.
- **C3 · Views and queues come from the kit** (rule 30; decisions 0044, 0074, 0077; House style, Important). Read: each
  list's `modes`, `opens`, `moves`, `rules`, `queues`. Broken when: a view switch of the page's own (`TabButtons`, `Tabs`,
  `Select`, a `v-if` between two drawings of the same records); a board, tree or planner without its `moves` or `rules`,
  or rules only in the page and not on the server; tabs over a list that are not work queues (a kind of record, the
  archive, a grouping); more than 4 queues, «All» not first, a queue without its count and `empty`; a tab that changes
  page. Fix: kit-modes.md › Choosing a page's views; page-types.md › Worklist.
- **C4 · Screens that read by themselves follow changes** (AGENTS.md rule 23; decision 0107; House style, Minor). Read:
  figures, counters, lists drawn outside the kit's list, anything that reads once on mount. Broken when: `socket.on`,
  `subscribeDoctype`, `subscribeDoc` or `setInterval` polling in a page; a figure people act on that never reads again
  after a change made elsewhere. Not broken: the kit's lists and record pages, which follow by themselves. Fix:
  `useLive(read, { doctypes, events })`.
- **C5 · Pickers, tabs and statuses from the kit** (rule 30; AGENTS.md rule 19; decisions 0070, 0093; House style,
  Important). Read: every field where a value is chosen, every badge, every row of tabs. Broken when: frappe-ui's
  `Select`, `Combobox`, `MultiSelect` or `Autocomplete` for a value; `role="tab"` or `Tabs` drawn as a view switch; a
  status colour computed in the page (`:theme="…"`, a class per status) instead of `StatusBadge`, `LevelBadge`,
  `toneClasses`; a «Create …» of the page's own instead of the kind's `create` in the registry. Not broken: `TabButtons`
  choosing a value; the exceptions listed with their request in `kit-rules-exceptions.json`. Fix: kit-forms.md ›
  `ChoiceField`, kit-lists.md › `ChoicePick`, kit-record.md › `LinkField`.
- **C6 · Every list says what people do** (decision 0112 §1, §7; House style, Important). Read: every `defineList`, and
  the comment above it with the seven questions. Broken when: a list without `use`; a list that still says
  `edit.mode`; a `browse` list with a column that writes; a `gesture` list with no column or two that change; the
  comment missing, or answering differently from the declaration. Fix: kit-lists.md › Before any list.
- **C7 · Typing in the row is the exception, and it says so** (decision 0112 §3; House style, Important). Read: every
  `use: 'fill'`. Broken when: no comment saying the work that asks for it (a document's lines, a count, measured
  results); more than 6 shown columns typed (the rest go `dialogOnly`, in the row's window); `fill` on a whole-page
  list; a Sheet as a list's first view; a hand-made «Edit» switch over a table instead of `use`. Fix: kit-lists.md ›
  How rows change.
- **C8 · No click without an outcome, nothing that covers** (decision 0112 §2, §5, §6; House style, Important; Blocking
  where a row's data is out of reach). Read: each list's `open`, `window`, `parts`, and what lies over a table. Broken
  when: a row that opens nothing (`parts: { peek: false }`) without the comment of its exception (every row whole on
  screen, changed only by its gesture or act); boxes on a list that has no act on many rows and no `bulkEdit` (the
  export takes the filtered list); a message, a list of choices or a popover drawn inside a table's cell instead of
  teleported; a `z-index` that is not one of `kit/layers.ts`'s steps in a piece written or touched now. Fix:
  kit-lists.md › A click opens; decision 0112 §6.

## D. Record pages and acts

- **D1 · A record page: the fixed part from `defineRecord`** (rule 16; decisions 0021, 0092, 0095, 0099; House style,
  Important). Read: each record page and its declaration. Broken when: a header, breadcrumb, title or status drawn by the
  page instead of `RecordPage`; more than one solid act per status, more than one banner; the ⋯ out of order, or with
  «Open»; the page's mode (Edit, Review, Read) decided by a `v-if` on roles instead of the server's mode table; a kind of
  record with a page but no `registerRecord` (links, ⌘K and the recents miss it). Fix: kit-record.md, page-recipes.md ›
  Object page.
- **D2 · Acts in their four places** (rule 1; page-types.md › The four places for actions; Important). Broken when: an
  «Open», «Edit» or «View» act; a selection act in the toolbar or the header; Save in the header; a second solid act in a
  header; a row act that repeats a cell's gesture (a status changed in its picker and in a menu); a button bar of the
  page's own under a table. Fix: acts declared (`RecordAct`, `Act` with `on`), drawn by the kit.
- **D3 · One clear way to do each thing** (rule 1; decision 0025; House style, Important). Read the page as a whole.
  Broken when: two controls with one result on one surface (a sort button beside a sortable header, a status act beside
  the clickable path, «Cancel» beside the ×, a «My profile» page beside Settings › Account). Not broken: a shortcut
  written on its control, ⌘K, the phone moving the same act, outcomes that differ. Fix: keep the one used most; the
  kit's.
- **D4 · Delete with Undo; one undo per page** (rule 13; Must, Important). Broken when: a delete that asks «Are you
  sure?» where it would come back, or deletes with no Undo (`frappe.client.delete`, `window.confirm`); a question that
  does not name the object and the consequence where it would not come back; a second Ctrl+Z listener beside
  `usePageUndo`. Fix: `deleteWithUndo`, `ask.danger` only for what does not come back.

## E. Forms, windows, menus and saving

- **E1 · Saving: at once, or on Save, never both on one surface** (rule 12; decision 0022; House style, Important). Read:
  each surface (a page's field area, a section of lines, a dialog, a wizard). Broken when: fields saved at once beside
  fields waiting for the same Save; a write that does not go through a door (`useRecordEdit`, `useDraft`, `list.change`,
  `edit.door`); a «Saved» toast instead of the one `SaveIndicator`; Save disabled until something changes; a save per
  keystroke; a leave question written by hand instead of `leaveQuestion()`; a `FormDialog` without `:draft`. Fix:
  kit-record.md, kit-forms.md.
- **E2 · Windows: the right kind, the kit's frame** (decision 0096; House style, Important). Read: every window a page
  opens. Broken when: frappe-ui's `Dialog`, `BottomSheet` or `dialog.*` opened by a page (exceptions: the `Lightbox`, the
  Settings window, the command palette, the keys window); a «Cancel», «Close», «Back», «Keep it» or «Stay» button, or a
  `cancelLabel` that is one of them; a size outside `sm`, `md`, `2xl`, `4xl`; a window over a window; a window for long
  work (more than six fields, rows, more than three steps) instead of a page; a side panel for something to read; a list
  with its own acts in a window. Fix: windows.md (`ask`, `FormDialog`, `WindowFrame`).
- **E3 · Fields: gray means it can change; values at rest** (rules 8–11; decisions 0023, 0098; House style, Important).
  Broken when: a page writes a field's `variant`; a pencil or «Edit» beside a value that changes in its box; a read-only
  value as a disabled box with no reason; empty shown as a hint word («Search», «Select») or as nothing instead of «—»;
  more than one red per object, red for what is not danger or error; a choice the product keeps still drawn. Fix:
  founding-rules.md 8–9, kit-forms.md.
- **E4 · One way to add a file** (decisions 0034, 0054, 0055; House style, Important). Broken when: an
  `<input type="file">` or frappe-ui's `FileUploader` in a page instead of the kit's (a form's files, a record's files,
  files dropped on a page). Fix: kit-forms.md › Adding files, kit-domain.md › A record's files.
- **E5 · Offline is said in words, by the kit** (rule 14; Must, Important). Broken when: a page checks the network
  (`navigator.onLine`), sets its own timeout, or retries by itself. Fix: the kit's doors wait, refuse or retry.
- **E6 · Set-up data in Settings, declared once** (rule 32; decision 0061; House style, Important). Read:
  `settings/setup.ts`. Broken when: a set-up DocType with its own list page and menu entry; declared twice; its record
  page highlighting a menu item. Fix: `defineSetup`, kit-forms.md › Set-up data.
- **E7 · Every window works for whoever uses it** (rules 12–14, 17; decision 0096; House style, Important; Blocking when
  what was written is lost). E2 asks whether it is the right kind; E7 walks **each** window the scope opens, one by one,
  from what opens it to what happens after — the map lists them («Windows and menus»). Read, for each: what opens it,
  its title, note, fields, acts, error, what runs on the act and after. Broken when:
  - **it opens wrong**: empty or stale — the window mounted and opened in the same tick (`v-if` and `open` set together,
    so the draft never sees the opening), its values not taken from the record when it opens, the last opening's values
    still there; it opens from one place with other words or fields than from another (the same act, the same window);
  - **the words do not guide**: a title that is not the act and the thing («Confirm», «Warning», «Details»); a note that
    repeats the title; the act's button not the act's verb, or not the same verb across the product; red missing on an act
    that destroys, or red on one that does not;
  - **the act does not hold**: no `busy` while it runs (a second click sends it twice); turned off with no reason said
    (rule 21); a failure shown as a toast, or the window closing on a failure and losing what was written; the error not
    under its field or not in the window's `error`; a call whose refusal is swallowed (`catch` that does nothing);
  - **after is missing**: on success the window stays open, or closes with no toast saying the fact; no Undo where the act
    can be undone (rule 13); a list or record behind it that does not show the change;
  - **leaving loses work**: something written and no leave question (`:draft`/`dirty` not given to the frame), or a
    question written by hand;
  - **keys and focus**: no first field focused; Enter does not submit from a one-line field; a custom key that fights
    Escape or ⌘S;
  - **on a phone**: fixed pixel widths or heights in the body, a row of fields that does not fold to one column, a long
    word or value that runs off the screen, a body that does not scroll (more than fits with its foot).
  Not broken: what the frame does by itself (`FormDialog`, `WindowFrame`, `ask` draw the ×, Escape, the phone sheet, the
  focus back, the leave question when given the draft) — do not report the kit's work as the page's. Fix: windows.md
  (One anatomy, On a phone, Closing with something written).
- **E8 · Every menu works for whoever uses it** (rules 1, 16, 21, 33; House style, Important). Walk **each** `Dropdown`,
  `ContextMenu`, ⋯, `SplitButton` and `ActionSheet` the scope draws — the map lists them — and each list of choices a page
  opens. Broken when:
  - **the wrong piece**: a menu of values (a status, a person, a type to pick) instead of `ChoicePick`/`ChoiceField`
    (C5); a menu of one item instead of a button; acts of one main act scattered in a ⋯ instead of a `SplitButton`; a
    record's acts in a menu of the page's own instead of the record's ⋯ (D2); a hand-made list of `div @click` instead
    of frappe-ui's menu (no keys, no focus);
  - **the trigger**: an icon-only trigger with no `label` or `aria-label`; a trigger that looks like a value; a menu that
    can open empty (its items all filtered out — draw no trigger then), on a phone too (an empty sheet);
  - **the items**: not a verb and its thing («Duplicate», «Print the label», never «Open» or «Actions»); labels long
    enough to be cut; icons on some items of a group and not others; the order not the fixed one (own acts, Duplicate,
    Print, Copy link, Archive, Delete red and last, in its own group); a destructive item without a question or an Undo;
    a group heading used as a sentence (frappe-ui draws it faint);
  - **who may**: an item shown to someone who cannot do it, then refused by the server (hide it by capability), or one
    turned off with no reason; an item that is never possible in this state still offered;
  - **placement**: `placement` instead of `align`, a `class` on `Dropdown` (dropped), a menu cut by the window's edge or
    wider than the screen;
  - **on a phone**: a desktop `Dropdown` of acts on one thing where the kit's `ActionSheet` (big rows from the bottom)
    belongs; the red act not last there (`ActionSheet` does not reorder).
  Not broken: the kit's own menus (the record's ⋯, the list's head, `PersonMenu`) — their order and names are the kit's.
  Fix: overlays.md › Dropdown, kit-display.md › `ActionSheet`, `SplitButton`; founding-rules.md 16.

## F. Look, states and access

- **F1 · Only frappe-ui's tokens** (rule 7; AGENTS.md rule 5; Must, Important: the class makes no CSS). Read: every
  class. Broken when: a hex colour, the stock palette (`bg-gray-100`, `text-blue-600`), `rounded-lg` or bare `rounded`,
  `shadow-inner`, `2xl:`, `font-medium`/`font-semibold`/`font-bold` instead of the size-and-weight utility, `outline-none` without a ring, `transition-all`, a class built at runtime, a
  `Badge` theme outside gray, blue, green, amber, red, violet. Fix: setup-and-tokens.md; the grep of design.md §3.
- **F2 · The header picked from three, with its frame** (decisions 0092, 0099; House style, Important). Read: each page's
  top. Broken when: a header, `h1`, title spacing, `PageHeader` or page width written by the page instead of `AppPage`
  (Bar, Title, Cover), `CollectionPage` or `RecordPage`; no `frame` chosen where the page is a board, a plan or a tool;
  anything but a photo, a logo or a person before the title; boxes under the title. Fix: page-types.md › A page's header.
- **F3 · Every state designed, by the kit** (rule 17; Must, Important). Read: each block that loads. Broken when:
  «Loading…», a spinner or «No data» written by the page; an empty state that does not say why (first use, filtered, no
  permission) and how to fill it; an error without Retry, or for the whole page when one block failed; no state for
  saving, refused, conflict, offline, read-only. Fix: `EmptyState`, `ErrorState`, `RecordStates`, `SaveIndicator`.
- **F4 · Numbers and dates in the site's format** (rule 6; Must, Important). Broken when: `toLocaleString`,
  `toLocaleDateString`, `Intl.*`, `toFixed` for a shown value; a date field without `:format="pickerFormat()"`. Fix:
  `kit/format.ts` (`formatNumber`, `formatMoney`, `formatDate` in a named style).
- **F5 · The phone: the same screen re-laid; the field's own flow** (rule 18; decision 0082; House style, Important).
  Broken when: a second component or a `v-if` drawing for phones; inputs under 16 px; something only on hover; an act the
  desk has that the phone drops; a task done only in the field (a technician's day, an inspection's lines, a count) as
  the office page's phone version instead of its own flow in the `focus` frame from the kit's field pieces. Fix:
  kit-display.md › Working in the field.
- **F6 · Accessibility minimums** (rule 19; Must, Important). Broken when: two `h1`, or none; an icon-only button without
  `label`; a clickable `div` or `span`; an error not tied to its field; the focus ring removed; read text lighter than
  `ink-gray-6`; colour alone saying something. Fix: founding-rules.md 19.
- **F7 · Designed on purpose** (rules 16, 31; decisions 0060, 0078; AGENTS.md rule 20; House style, Important for a
  main screen). Read: each page's opening comment, its layout, its parts. Broken when: no design note (the task, the four
  answers, the alternatives, the choice and why) on a page made or reshaped; the page is another page's shape with other
  data; the tells you can read in the code (SKILL.md › How it looks): a grey sentence under every heading, facts joined
  with « · », a record at rest as a column of boxes, a card inside a card, tabs per relation, tiles that can read «0», a
  page that opens on an empty tab, a new feature appended at the bottom (the file's history says it). For each main part
  ask «is there a better experience for this task, in the kit or one the kit should gain?» and name it if there is. What
  only the rendered page shows is «not checked (screen)» unless you look (review.md › Screens).
- **F8 · The look comes from the kit: the product's colour, the AI's, the page's rules** (decision 0109; House style,
  Important). Read: the app's stylesheets (`frontend/src/*.css`, any `.css` a page imports), `npm2_brand` in `hooks.py`,
  each place an AI reads, writes or proposes. Broken when: the app's stylesheet does not import `kit/base.css`; a product
  stylesheet recolours frappe-ui's button (`bg-surface-gray-10`), moves the toasts (`data-sonner-*`), lifts windows
  (`.dialog-overlay`) or copies another rule of `kit/base.css` — one more place to keep, and stale at the next upgrade; a
  brand colour written in CSS instead of `npm2_brand`'s `accent`; a value an AI wrote into a field with no `AiMark` (or
  an AI's proposal written without «Use it»); an AI's block without `AiTag`; the sparkles or the violet chip on something
  no AI did. Not broken: a product's stylesheet with its own pieces' rules (a drawing tool's canvas), each saying why. Fix:
  `@import './kit/base.css'`; the colour in `npm2_brand`; `AiTag`, `AiMark`, `ProposedValue from="ai"`
  (kit-display.md, kit-forms.md); a rule the kit lacks asked of the boilerplate (Upstream).

## G. Words and translations

- **G1 · Every string in `__()`, its Italian in the same commit** (rule 5; AGENTS.md rule 7; Must, Important). Read: the
  templates, the declarations' labels, the server's messages (B13). Broken when: text people read outside `__()`; a
  sentence built in the translation (`${…}` or `+` inside `__()`); a word with two Italian meanings without its context
  (`__('Open', null, 'Status')`); a string with no Italian in `<app>/locale/it.po`, or the boilerplate's entry changed
  instead of a `msgctxt` of the module's; frappe-ui's own English words left on screen. Fix: founding-rules.md 5,
  gotchas.md › Words frappe-ui writes in English.
- **G2 · The Italian is right** (rule 33; House style, Minor; Important on a block). Read: `it.po` beside the English.
  Broken when: the Italian translates word by word, keeps English word order, mixes formal and informal address, or uses
  two words for one thing across pages.
- **G3 · Words anyone understands** (rule 33; decision 0090; House style, Important on blocks and empty states, Minor
  elsewhere). Read every text as the person who will use the screen. Broken when: the code's words (door, act, outcome,
  scope, payload, «not assessable», «is born», DocType, docstatus); how the program works inside; a block that does not
  say what, why and what to do; an empty state that does not say why and how to fill it; a label with an explanation of
  the system in brackets; things that «say». A rule's message counts as a block whenever a company may set the rule to
  block, whatever its level in the code. Fix: rewrite it; list «before → after» in the report.

## H. Tests and the way of working

The review reads the tests as code; it does not run them.

- **H1 · The product's rules are tested** (rule 20; AGENTS.md rule 10; Must, Important). Read: `<app>/tests/`,
  `frontend/tests/unit/`, `frontend/e2e/`. Broken when: a module with server rules, moves or capabilities and no test of
  them; a module without its on/off test; a guard of the boilerplate's copied and loosened instead of an exception with
  its request.
- **H2 · A shared site gets no leftovers** (rule 21; AGENTS.md rule 22; Must, Important). Read: the e2e specs. Broken
  when: a record an e2e creates is not deleted by the same spec (`afterAll`) or not named so `sweep.ts` finds it
  («E2E …»); a change behind the page made through `page.request` instead of a separate API session.
- **H3 · The guards' exceptions only shrink, each with its request** (AGENTS.md rule 19; decisions 0044, 0073;
  House style, Minor). Read: `kit-rules-exceptions.json`, `list-one-way-exceptions.json`. Broken when: an entry without
  why or without the request that takes it away; the list grew. Report each entry as a known finding.
- **H4 · Nothing runs on GitHub** (AGENTS.md rule 11; Must, Minor). Broken when: a workflow that runs by itself (`push`,
  `pull_request`, `schedule`) instead of `workflow_dispatch`; a `nosemgrep` without its rule and why.
- **H5 · In the boilerplate only** (AGENTS.md rules 9, 21). Broken when: an example outside its markers or
  `EXAMPLE_FILES`; a core module's code outside `module:<key>` markers or `MODULE_FILES`; a module with a common word for
  a name (`reports`, `orders`).

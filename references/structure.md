# The structure of a product

**Contents**
- [Do what is asked](#do-what-is-asked)
- [The product plan](#the-product-plan)
- [Scope: what a first version holds](#scope-what-a-first-version-holds)
- [The layers: level 0, the core's modules, the product](#the-layers-level-0-the-cores-modules-the-product)
- [The shell is fixed](#the-shell-is-fixed)
- [The menu: a section per module](#the-menu-a-section-per-module)
- [What gets a menu entry](#what-gets-a-menu-entry)
- [Settings: four groups, two deciders](#settings-four-groups-two-deciders)
- [Home](#home)
- [An object's main screen, from its shape](#an-objects-main-screen-from-its-shape)
- [The examples](#the-examples)

These are decisions already taken ([0062](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0062-il-guscio-del-prodotto.md), 0061, 0063, 0064,
[0065](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0065-il-livello-0.md), 0037, 0038, 0072, 0075): apply them, do not reopen them. Where a
product truly needs otherwise, say it in the plan and ask NPM2. **Level 0 is the rule**: what the boilerplate and the
core already have is used the way it is built, never rebuilt, never restyled. Read this page before planning a product or
a module; the linked reference only when you wire that piece.

## Do what is asked

What you are doing says what to read (SKILL.md's table). A request names a scope; the extras you think of go in a closing
list, «Not done, could follow», as proposals, never into the code. No invented modules, dashboards, settings, roles,
automations or AI features. When the request is ambiguous on something that changes the structure (a new module, a new
menu section), ask one question; otherwise apply the default here. A product or a module from scratch starts with [the
product plan](#the-product-plan) and waits for a yes; a review hands over findings by severity, each with file and fix,
and changes nothing until NPM2 picks.

## The product plan

One page, before any code, in this order:

1. **The people and the path** (decision 0066): a table of the demo's people (key, name, department, roles) and of the
   path's steps (who, which page, why, what to notice), the product's story from start to end. It becomes `<app>/demo.py`;
   while the product is built the demo's guide says which steps are ready and which are still to build (docs/DEMO.md).
2. **Parts**: the things people do, from the request. For each: already in level 0 ([the layers](#the-layers-level-0-the-cores-modules-the-product)),
   a core module to choose (`--with`), a known part ([known-parts.md](known-parts.md)), or its own. A product is usually a mix.
3. **Modules**: key, label, icon; one module per shape or per job; which depend on which.
4. **Menu**: per module its entries in order (main screen first): up to 7 flat, 8–21 in at most 3 titled sub-sections of
   at most 7 (and their titles), more is two modules; whether it needs a section home and which
   reports sit in its section (usually none); the Company block is already there.
5. **Main screens**: per entry its four answers and recipe ([page-types.md](page-types.md)) and the main piece (by shape, below).
6. **Objects**: DocTypes, their states (computed on the server), what links to what; who someone is comes from `npm2_core`.
7. **Settings**: per module, its set-up lists (`defineSetup`) and its declared settings; nothing else.
8. **Roles**: which capabilities a Manager and a User get per module.
9. **Not in this version**: what the parts could have and the request did not ask, and their «not v1».

## Scope: what a first version holds

A first version is small, but each of its parts has the form people already know: someone who has used a product with
that part finds its main screen where they expect it. It holds:

- each part's **main screen** (known-parts.md, or by the object's shape below);
- the main object's **life**: create, its states with the one act that moves it on, close or archive, delete with Undo;
- **search and filters** on its list;
- **the one signal that matters**: overdue, expiring, assigned to me (on Home and in the list);
- its **set-up data** in Settings and its **print** if the object is a document sent out.

It leaves out: integrations, automations and rules engines, analytics beyond the module's report, multi-currency,
multi-company or multi-warehouse, public portals, AI features. Test for each extra: is it better than what they have now
without it? Could they ship without it? If yes, it waits.

## The layers: level 0, the core's modules, the product

Never rebuild what a layer already has; never put in the core what only some products need.

| Layer | What | How it gets into a product |
|---|---|---|
| 1. Always on | the shell, Home, Settings, people and access, the companies of the group, the registry, files and documents, numbering, notifications and to-dos, first steps and guides, the assistant | every product, nothing to do |
| 2. Tools | print, signatures and the public check, QR, rules and readiness, states, reports and dashboards, import and export, planning, comments, lines, tree, photos, background jobs, the evidence that expires (`npm2_registry["evidence"]`), the demo | always there, no menu entry of their own; a module connects one with one declaration |
| 3. Core modules | `trade` (items, prices, taxes, units, payment terms), `document_control` (decision 0057), `customer_settings`, `qualifications` (courses, certificates, the expiry calendar), `safety` (`npm2_safety`, an app of its own: fitness for the job; keeps the qualifications) | chosen when the product is made: `new_product.py --with <key>`; not chosen = not there. Among those it carries, NPM2 makes them available (`npm2_modules_available`) and the company switches them on |
| 4. The product | its modules, pages, rules, paper | `new_module.py <key> "<Label>"`, then its code; nothing of layers 1–3 copied or rewritten |

**1. Always on: the product does nothing.**

| Piece | Where | What a module adds, if anything | Read |
|---|---|---|---|
| The shell | `frontend/src/layouts/`, `app.config.ts` | its section in `<app>/modules.py`, its routes' `meta.module` and `meta.nav` | [below](#the-shell-is-fixed), [brand.md](brand.md) |
| Home, by role | `frontend/src/pages/Home.vue` | its part: `pages/<key>/door.ts` exports it, Home shows it between `module:<key>` markers | [below](#home) |
| Settings | `frontend/src/settings/` | a tab in `settings/registry.ts` with `module: '<key>'`; set-up lists in `settings/setup.ts` (`defineSetup`); a value the code reads is a declared `Setting` | [settings.md](settings.md) |
| Users, roles, capabilities, companies of the group, modules on and off | npm2_core, Settings › Workspace | `@require_capability` on each method, `meta.access` on each route | [founding-rules.md](founding-rules.md) (3, 25) |
| Registry: companies and people (`Party`) | npm2_core | a Link to `Party`; the reader's person is `person_of(user)`, `@person` in a list | [domain.md](domain.md), [kit-lists.md](kit-lists.md#the-address-and-the-filters) |
| Files and documents: a record's files, «My files», folders | npm2_core, `RecordFiles` | `{ show: 'files' }` on the record's page | [kit-domain.md](kit-domain.md#a-records-files-and-documents) |
| Numbering | npm2_core, Settings › Numbering | `numbering` in the DocType's `npm2_documents` entry | [print.md](print.md#print-and-numbering-declare-never-build) |
| Notifications and to-dos | npm2_core (`npm2_core.notify`, decision 0067), «Notifications» in the top block | a notice in `<app>/<key>/notices.py`, listed in `npm2_notices`, sent with `notify()`; a to-do is Frappe's assignment (`assign_to`) | [modules.md](modules.md#telling-a-person-a-notice-decision-0067) |
| First steps, guides, news | npm2_core, Help | `<app>/<key>/guides.py`: the module's first step and its guide | [guides.md](guides.md) |
| Assistant | the side panel | `@tool(…)` on a method a person may call | [modules.md](modules.md#2-add-a-page-a-method-a-rule-a-print-a-tool-a-settings-tab-a-job) |
| Import and export | a list's menu, `/import/<DocType>` | `export` / `import` in its `defineList` | [kit-lists.md](kit-lists.md#definelist) |
| ⌘K and the recents | `frontend/src/records.ts` | `registerRecord(doctype, decl)`: links open it, ⌘K finds it, its pages come back among the recents | [kit-record.md](kit-record.md#registerrecord) |
| Login, errors, «not permitted» | `pages/auth`, `pages/errors` | nothing | — |

**2. Tools: there, connected by a declaration.**

| Tool | Connect it with | Read |
|---|---|---|
| Print a PDF on the company's paper | an entry in `npm2_documents` (`print.templates`, `context`) and a template extending `npm2_core/templates/print/base.html`; `standard.print: true` on the record | [print.md](print.md) |
| Signatures (each user's image, the company stamp) | `{ show: 'signatures' }` on the record; each person adopts theirs in Settings › Account; `signs` in the template | [print.md](print.md#signatures-and-the-company-stamp), [kit-domain.md](kit-domain.md#signatures-and-the-stamp) |
| Public check and QR on paper; QR on screen | `print.qr` in the entry, `npm2_public_check`; on screen `QrCode`, `QrScanner` | [print.md](print.md#the-public-check) |
| A rule that warns or stops, with its waiver | `Rule(...)` in `<app>/<key>/rules.py`, listed in `npm2_rules`; `check`, `apply_waivers`, `raise_if_blocked`; on the page `postAct` | [kit-domain.md](kit-domain.md#the-rules-blocks) |
| A record's states | `MOVES` and `BACK` in the controller's `validate`, one method `move` | [kit-record.md](kit-record.md#moving-a-record-through-its-states) |
| Reports and dashboards | `REPORTS`, `DASHBOARDS` in `<app>/<key>/analytics.py`; `in_section=True` to list one in the section | [home-and-figures.md](home-and-figures.md) |
| Planning: calendar, timeline, agenda, a planner (a dispatch) | a list's views `calendar`, `timeline`, `agenda`, `planner` — a view that moves things with its rules | [kit-modes.md](kit-modes.md), [kit-planner.md](kit-planner.md) |
| Comments and activity of a record | `ActivityTimeline` on the record's page | [kit-display.md](kit-display.md#activitytimeline) |
| A document's lines | `defineLines` + `useLines` + `DataTable :lines` | [domain.md](domain.md) §1 |
| A tree | the `tree` mode (a DocType), `TreeView` (the page's own) | [kit-modes.md](kit-modes.md#walking-a-hierarchy-the-tree) |
| Photos and the camera | `MediaGallery`, `useCamera` | [kit-domain.md](kit-domain.md#pictures) |
| A long job | `startTask` / `useTask`, `TaskProgress` | [kit-domain.md](kit-domain.md#work-in-the-background) |
| The demo of the product (off; only on a site NPM2 marks as a demo site) | `<app>/demo.py`: `PEOPLE`, `NOTE`, `PATH` (steps with `until` and `anchor`) and `world()`; `SimulatedTag` on what the demo fakes. The banner, the path and `/demo` are the shell's | `docs/DEMO.md`, [kit-display.md](kit-display.md#simulatedtag) |

**3. The core's modules.** `python3 scripts/new_product.py --name <app> --title "<Title>" --dest <folder> [--with trade]
[--with document_control] [--with customer_settings] [--with qualifications] [--with safety]`. A module not chosen leaves
nothing: no page, method, settings tab, menu entry or string. Later: add its key to `options.modules` in
`.boilerplate.json` and run `scripts/update_from_boilerplate.py`. Which one: [modules.md](modules.md#7-optional-modules-the-cores-and-apps-of-their-own).

**4. The product.** Its modules (`new_module.py`), each with its section, pages in `frontend/src/pages/<key>/`, methods,
rules, paper and tests: [modules.md](modules.md).

## The shell is fixed

Every product has the same shell; a product never moves its parts nor changes its files:

- **The bar** (decision 0072, [brand.md](brand.md#the-shells-bar-decision-0072)): at the top the brand (`BrandHead`, a
  click goes Home, no menu) with the menu's fold at its right (⌘B); at the foot the person (`PersonMenu`: photo, name,
  e-mail; a click opens their menu: Your profile, Appearance, Language, Settings for who may change more than their
  profile, Apps with the Desk for a System Manager, Help and what's new, Log out). On the rail the brand's mark on top
  and `RailFoot` at the foot (the fold, the second brand, the photo).
- **Top block**, under the brand: Search (⌘K), Assistant (side panel, its button opens and closes it), Notifications (a
  panel beside it, a page on the phone). One place each; Help is in the person's menu.
- **Home** first; then **one section per module**; then the **Company** block (Registry, Documents, Reports); the
  Expiry calendar is in the Qualifications section, with that module; **Development** (kit, examples) only in developer
  mode.
- **Layout** is decided by the number of entries a person sees (`layouts/autoLayout.ts`): more than 15 in 3–7 sections →
  `rail`; any other → `collapsible`. The fixed menu (`simple`) is never chosen by itself. Neither the company nor a person
  chooses it; NPM2 may force any of the three per site in Settings › Product (setting `boilerplate.default_layout`,
  capability `product.manage`).
- **Phone**: Home, the first three module entries with `nav.mobile`, «You» (the person's photo at 24 px; the
  assistant, Appearance, Language and Help open from «You»).
- **Frames** (`meta.layout`): `app` (the menu, the default), `blank` (no shell: the sign-in), and **`focus`** for a task
  done only in the field (decision 0082): no menu, a bar with ‹, the title, the network (`NetworkPill`) and the person's face,
  the page's one `ActionBar` at the bottom (`layouts/FocusLayout.vue`). A product puts a group of routes in it by the
  parent's meta (`meta.layout: 'focus'`, `meta.up` for ‹); the pieces and the recipe:
  [kit-display.md › Working in the field](kit-display.md#working-in-the-field). The office's pages stay in `app`, re-laid
  on a phone (founding rule 18). **The whole screen is not a route's frame**: a page with the Bar (`AppPage`,
  `CollectionPage`) says it with its `frame` (decision 0099 §1) — `expand` for «Full page» in its bar (a board, a plan), `full` for always (a builder,
  with ✕ back to `meta.up`, Esc too); everything else as in `app`.
- **The product's places** (decision 0075): what a product adds to the shell — a part in every page header, a band under
  the connection's, the offline words, rows of «You», work at the start and at sign-out, a reader in front of `get`
  (`setReader`), its parts of a party's page (`registerPartyParts`), its kinds of evidence (`registerEvidence`) — goes
  through `layouts/places.ts` and the registries, filled from `frontend/src/product.ts`, never as a line in the shell's
  files. A place the shell lacks is asked of the boilerplate (AGENTS.md rule 13).
- **The kit never imports the app** (decision 0076 §18, `tests/unit/kit-imports.spec.ts`): the shell's parts a kit piece
  draws or calls (the page header, «Assigned to you», the first steps, opening Settings) are lent once in
  `frontend/src/kitParts.ts` (`lendToKit`, read through `kit/fromApp.ts`), which `main.ts` imports after `records.ts`.

## The menu: a section per module

- A module declares its section once in `<app>/modules.py`: `section=Section("Instruments", "lucide-gauge", 30)`, or
  `section="trade"` to join another module's section. A route with `meta.module` and `meta.nav` (`label`, `icon`,
  `order`, `mobile`, `subsection`) lands in it by itself; an entry of a fixed block says `nav.section` (`main`, `company`,
  `development`). Never a hand-written menu.
- Inside a section: the module's **main screen first**, then the other objects people work on every week.
- **The ceiling** ([decision 0085](../../../docs/decisions/0085-le-sottosezioni-del-menu.md)): **up to 7 entries** a section is one flat list; **from 8** its entries stand in
  **titled sub-sections**, at most 7 entries each and **at most 3**; beyond that the module is two modules. The section
  declares them, in order, and each route names its own:

  ```python
  section=Section("Welding", "lucide-flame", 30, subsections=(
      Subsection("procedures", "Procedures"),
      Subsection("people", "Welders"),
  )),
  ```
  ```ts
  nav: { label: 'WPS', icon: 'lucide-file-cog', order: 10, subsection: 'procedures' },
  ```

  The titles take their Italian in `it.po`, like the section's name. The shell counts what the person sees: from 8, a
  small title over each group (the sidebar, where only the whole section folds, never a sub-section; the rail's sidebar;
  the folded menu's flyout); 7 or fewer, one list in the same order. A title takes no focus: each group is a
  `role="group"` named by it. On the phone the bar is unchanged and «You» puts each title over its tiles. Never a
  collapsible group inside a section, never a «More…» entry, never a module split only to fit the menu.
- `frontend/tests/unit/shell-menu.spec.ts` fails on an entry with no module or block; a flat section of 8+ entries; a
  section with sub-sections and 7 or fewer; more than 3 sub-sections; a sub-section of 8+ entries or none; an entry
  naming no sub-section, or one not declared, or naming one in a flat section; two entries with the same label or icon;
  an «Assistant» outside the top block.
- **A section's home**, optional (decision 0065 §5): only when it really serves, one route of the module with
  `meta.sectionHome: true` beside `meta.module` and no `nav`. The section's name and its rail icon open it; without one
  they open the first entry. It is a home, not a dashboard: `SectionHome`, scoped to the module (overdue, expiring,
  assigned to me; its first steps; the figures it gives Home; what I opened last). Not an entry, not counted. When
  one is worth it and what goes in it: [home-and-figures.md](home-and-figures.md#3-a-sections-home).
- **Reports in a section**, optional: the module's reports and dashboards declared `in_section=True` sit at the section's
  end in a folding group «Reports»; not entries, not counted, never in a sub-section. Across modules, the Company block's «Reports» holds all of them
  and the saved ones. A dashboard is never a section's first page; no figures added above lists.
- Sections in the order of use of the main role; Home is first, Company and Development last.
- Labels: short plural nouns («Quotes», «Instruments»), never «Manage …» or «… list». One icon per entry, never shared.
- A person sees only what they may open: an entry they cannot use is hidden, never disabled; an empty section is hidden.

## What gets a menu entry

| The thing | Where it lives |
|---|---|
| The object of someone's work, or one they create or change every week | A menu entry in its module's section |
| A child record (a line, a visit of a job, a revision) | Opened from its parent; no entry |
| Set-up data: made once, then picked from a link field (types, categories, units, rates, terms, templates, stages) | Settings › its module ([kit-forms.md](kit-forms.md#set-up-data-in-settings), `defineSetup`; founding rule 32) |
| A report or a dashboard of a module | Declared by the module (`analytics.py`): always in Reports (the Company block); also in its section's «Reports» group when `in_section=True` |
| A tool used now and then (import, export, a bulk change) | The list's menu or the record's ⋯, never an entry |
| A person's preferences, a view's sort, filter, columns | On the screen they change, or Settings › Account |

## Settings: four groups, two deciders

| Group | Holds | Who changes it |
|---|---|---|
| **Account** | The person: profile, preferences, notifications, security, signature, assistant | The person |
| **Workspace** | The company: its name and logo, language and region, members, roles, controls, print, numbering, the modules switched on among those made available, documents, customer profiles | The company admin |
| **By module** | Each module's set-up lists and declared settings (Settings › Sales, Settings › Training…) | The company admin |
| **System** | The product: layout, product brand, AI provider, keys and budgets, email accounts | NPM2 (System Manager); the modules made available are in `site_config.json`, not a tab |

The company admin sets up the company; the product is NPM2's, by contract. The product's controls are **system
capabilities** (`Capability(system=True)`: `product.manage`, `assistant.manage`), held only by System Manager and
Administrator and never grantable to an app role; a setting of the product names one as its capability. The modules
made available are `npm2_modules_available` in `site_config.json` (absent: every module the product offers); a module
the product keeps out has `offered=False` in `modules.py`. A setting the code reads is a declared `Setting`
([settings.md](settings.md)), never a field of a Single.

## Home

Home is the person's work, by role, never a welcome page: what is **overdue, expiring or assigned to them** first, then the
first steps while they last ([guides.md](guides.md)), then a few figures of their modules (`KpiStrip`) and what they opened
last. A module adds its to-dos and figures to Home; it does not get a dashboard entry of its own in the menu. When a
module's work needs a page of its own of that kind, it is the section's home (above), never a dashboard. Which parts and
which figures: [home-and-figures.md](home-and-figures.md#4-home).

## An object's main screen, from its shape

The main screen follows the shape of the object, not habit: the shape decides which view opens first (`opens`), among
the views the page declares ([kit-modes.md › Choosing a page's views](kit-modes.md#choosing-a-pages-views)). An object
usually keeps its List beside it for searching; export and «Filter» work in every view, from the list's columns.

| The object… | Opens on | Piece |
|---|---|---|
| moves through stages people drag it along | a board | `BoardMode` |
| is a day or a period | a calendar | `CalendarMode` |
| is people or machines given work over hours | a planner | `planner` mode ([kit-planner.md](kit-planner.md)) |
| is a plan over weeks with dependencies | a timeline | `TimelineMode` |
| is filled in as rows × days or × other records | a matrix | `matrix` mode |
| is files in folders | a file browser | `FolderBrowser` with `FolderTree` |
| is a conversation (a request, a ticket) | an inbox with a reading pane | `SplitView`, `ActivityTimeline`, `CommentComposer` |
| is a hierarchy | a tree | `TreeMode` |
| is known by a picture | cards | `GridMode` |
| is a document with lines sent out (quote, order, invoice) | a list, then the document page | `CollectionPage`, `RecordPage` with `DataTable :lines` |
| none of these | a list | `CollectionPage` |

When the shape's piece is missing from the kit, it is built in the kit (AGENTS.md rule 13), never as a list that imitates
it (a «folder» column is not a file browser).

## The examples

Notes, Jobs (`dispatch`), Instruments, the example quotes and sales, `pages/examples/`, the showcase and the kit's catalogue
(`/kit`) are examples: each folder has a `README.md` saying so, the pieces inside shared files sit between `example:<key>`
markers. `new_product.py` always leaves them out. In a product, read one in the boilerplate at the commit `.boilerplate.json`
names: `gh api repos/Npm2-Solutions/npm2-frappe-boilerplate/contents/<path>?ref=<commit>`.

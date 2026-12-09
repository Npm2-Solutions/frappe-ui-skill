# The structure of a business app

Paths, pieces, live pages and decisions are NPM2's boilerplate's ([npm2-frappe-boilerplate](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate)).

**Contents**
- [Do what is asked](#do-what-is-asked)
- [The product plan](#the-product-plan)
- [The layers: what the core gives, what a module adds](#the-layers-what-the-core-gives-what-a-module-adds)
- [Scope: what a first version holds](#scope-what-a-first-version-holds)
- [The shell is fixed](#the-shell-is-fixed)
- [The menu: a section per module](#the-menu-a-section-per-module)
- [What gets a menu entry](#what-gets-a-menu-entry)
- [Settings: four groups, two deciders](#settings-four-groups-two-deciders)
- [Home](#home)
- [An object's main screen, from its shape](#an-objects-main-screen-from-its-shape)

These are decisions already taken ([decision 0062](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0062-il-guscio-del-prodotto.md), 0061, 0037,
0038): apply them, do not reopen them. Where a product truly needs otherwise, say it in the plan and ask NPM2.

## Do what is asked

There is no mode to pick: what you are doing says what to read (SKILL.md's table). In every case a request names a scope;
the extras you think of go in a closing list, «Not done, could follow», as proposals, never into the code. No invented
modules, dashboards, settings, roles, automations or AI features. When the request is ambiguous on something that changes
the structure (a new module, a new menu section), ask one question; otherwise apply the default here. A product or a
module from scratch starts with [the product plan](#the-product-plan) and waits for a yes; a review hands over findings by
severity, each with file and fix, and changes nothing until NPM2 picks.

## The product plan

One page, before any code, in this order:

1. **The people and the path** (decision 0066): a table of the demo's people (key, name, department, roles) and of the
   path's steps (who, which page, why, what to notice), the product's story from start to end. It becomes `<app>/demo.py`;
   while the product is built the demo's guide says which steps are ready and which are still to build (docs/DEMO.md).
2. **Parts**: the things people do, from the request. For each: already in level 0 ([level-0.md](level-0.md)), a core
   module to choose (`--with`), a known part ([known-parts.md](known-parts.md)), or its own. A product is usually a mix.
3. **Modules**: key, label, icon; one module per shape or per job; which depend on which.
4. **Menu**: per module its entries in order (main screen first), at most 7; whether it needs a section home and which
   reports sit in its section (usually none); the Company block is already there.
5. **Main screens**: per entry its page type ([page-types.md](page-types.md)) and the main piece (by shape, below).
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

## The layers: what the core gives, what a module adds

Decisions 0063, 0064 and 0065 (level 0: [level-0.md](level-0.md) says, per piece, where it is and the one way to use
it). Never rebuild what a layer already has; never put in the core what only some products need.

| Layer | Holds | In a product |
|---|---|---|
| **Core, always** | users, roles and capabilities; the companies of the group; the registry of companies and people (who they are, whom they work for, their functions, their absences); documents with versions, folders, «My files», a record's files; settings, modules, numbering, print and e-mail, notifications and to-dos, first steps and guides; the assistant | every product, no choice |
| **Core tools** | rules and readiness; signatures and the public check; reports, dashboards, import and export; the contract of evidence that expires (`npm2_registry["evidence"]`, its validity, periodic confirmations) | no menu entry of their own: a module uses them |
| **Core modules, chosen when the product is made** | `trade` (items, prices, taxes, units, payment terms), `document_control` (the levels of decision 0057), `customer_settings`, `qualifications` (courses, certificates, required courses, the expiry calendar of every kind of qualification) | `new_product.py --with <key>`: a product carries only the ones it chose, the others are not there; among those it carries, NPM2 makes them available (`npm2_modules_available`) and the company switches them on |
| **Apps of their own** | Safety, `npm2_safety`: fitness for the job (what the law asks; tomorrow the risk assessment), on the qualifications | asked when the product is made (`new_product.py --with safety`, which keeps the qualifications too), see [modules.md](modules.md) |
| **Boilerplate** | the shell, the kit, and the examples (marked: a `README.md` in each example folder, `example:<key>` markers) | every product starts here, from level 0: `new_product.py` always leaves the examples and the kit's catalogue out |

## The shell is fixed

Every product has the same shell; a product never moves its parts:

- **The bar** (decision 0072, [brand.md](brand.md#the-shells-bar-decision-0072)): at the top the brand (`BrandHead`, a
  click goes Home, no menu) with the menu's fold at its right (⌘B); at the foot the person (`PersonMenu`: photo, name,
  e-mail; a click opens their menu: Your profile, Appearance, Language, Settings for who may change more than their
  profile, Apps with the Desk for a System Manager, Help and what's new, Log out). On the rail the brand's mark on top
  and `RailFoot` at the foot (the fold, the second brand, the photo).
- **Top block**, under the brand: Search (⌘K), Assistant (side panel, its button opens and closes it), Notifications.
  One place each; Help is in the person's menu.
- **Home** first; then **one section per module**; then the **Company** block (Registry, Documents, Reports); the
  Expiry calendar is in the Qualifications section, with that module; **Development** (kit, examples)
  only in developer mode.
- **Layout** is decided by the number of entries a person sees (`layouts/autoLayout.ts`): more than 15 in 3–7 sections →
  `rail`; any other → `collapsible`. The fixed menu (`simple`) is never chosen by itself. Neither the company nor a person
  chooses it; NPM2 may force any of the three per site in Settings › Product (setting `boilerplate.default_layout`,
  capability `product.manage`).
- **Phone**: Home, the first three module entries with `nav.mobile`, «You» (the person's photo at 24 px; the
  assistant, Appearance, Language and Help open from «You»).

## The menu: a section per module

- A module declares its section once in `<app>/modules.py`: `section=Section("Instruments", "lucide-gauge", 30)`, or
  `section="trade"` to join another module's section. A route with `meta.module` and `meta.nav` (`label`, `icon`,
  `order`, `mobile`) lands in it by itself; an entry of a fixed block says `nav.section` (`main`, `company`,
  `development`). Never a hand-written menu.
- `frontend/tests/unit/shell-menu.spec.ts` fails on an entry with no module or block, a section over 7 entries, two
  entries with the same label or icon, an «Assistant» outside the top block.
- Inside a section: the module's **main screen first**, then the other objects people work on every week. **At most 7
  entries**; more means the module is two modules.
- **A section's home**, optional (decision 0065 §5): only when it really serves, one route of the module with
  `meta.sectionHome: true` beside `meta.module` and no `nav`. The section's name and its rail icon open it; without one they
  open the first entry. It is a home, not a dashboard: `SectionHome`, scoped to the module (overdue, expiring,
  assigned to me; its first steps; the figures it gives Home; what I opened last). Not an entry, not one of the 7. When
  one is worth it and what goes in it: [home-and-figures.md](home-and-figures.md#3-a-sections-home).
- **Reports in a section**, optional: the module's reports and dashboards declared `in_section=True` sit at the section's
  end in a folding group «Reports»; not counted in the 7.
- Sections in the order of use of the main role; Home is first, Company and Development last.
- Labels: short plural nouns («Quotes», «Instruments»), never «Manage …» or «… list». One icon per entry, never shared.
- A person sees only what they may open: an entry they cannot use is hidden, never disabled; an empty section is hidden.

## What gets a menu entry

| The thing | Where it lives |
|---|---|
| The object of someone's work, or one they create or change every week | A menu entry in its module's section |
| A child record (a line, a visit of a job, a revision) | Opened from its parent; no entry |
| Set-up data: made once, then picked from a link field (types, categories, units, rates, terms, templates, stages) | Settings › its module ([kit-forms.md](kit-forms.md), `defineSetup`; rule 32) |
| A report or a dashboard of a module | Declared by the module (`analytics.py`): always in Reports (the Company block, across modules); also in its section's «Reports» group when `in_section=True`. Never a section's first page |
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

The main screen follows the shape of the object, not habit. Every object keeps its table (`CollectionPage`, mode `table`)
for searching and export; the shape decides which view opens first.

| The object… | Opens on | Piece |
|---|---|---|
| moves through stages people drag it along | a board | `BoardMode` |
| is a day or a period | a calendar | `CalendarMode` |
| is people or machines given work over hours | a planner | `ResourceTimeline` |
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

# Level 0: what every product has, and the one way to use each piece

**Contents**
- [The four layers](#the-four-layers)
- [1. Always on: the product does nothing](#1-always-on-the-product-does-nothing)
- [2. Tools: there, connected by a declaration](#2-tools-there-connected-by-a-declaration)
- [3. The core's modules, chosen when the product is made](#3-the-cores-modules-chosen-when-the-product-is-made)
- [4. The product](#4-the-product)
- [The menu, a section's home, reports](#the-menu-a-sections-home-reports)
- [The examples](#the-examples)

Decision [0065](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0065-il-livello-0.md). The boilerplate and the core already are the rule: a piece
of level 0 is used the way it is built, never rebuilt, never restyled. Read this page before planning a product or a module;
the linked reference only when you wire that piece.

## The four layers

| Layer | What | How it gets into a product |
|---|---|---|
| 1. Always on | shell, Home, Settings, people and access, registry, files, numbering, notifications, guides, assistant | every product, nothing to do |
| 2. Tools | print, signatures, QR, rules, states, reports, planning, comments, lines, tree, photos, background jobs | always there; a module connects one with one declaration |
| 3. Core modules | `trade`, `document_control`, `customer_settings`, `qualifications`, `safety` | chosen when the product is made: `new_product.py --with <key>`; not chosen = not there |
| 4. The product | its modules, pages, rules, paper | `new_module.py <key> "<Label>"`, then its code |

## 1. Always on: the product does nothing

| Piece | Where | What a module adds, if anything | Read |
|---|---|---|---|
| Shell: brand top left (product, both, company), the person and their menu at the foot (decision 0072), menu, Search ⌘K, Assistant, Notifications, phone bar | `frontend/src/layouts/`, `app.config.ts` | its section in `<app>/modules.py`, its routes' `meta.module` and `meta.nav` | [app-structure.md](app-structure.md#the-shell-is-fixed), [brand.md](brand.md) |
| Home, by role | `frontend/src/pages/Home.vue` | its part: `pages/<key>/door.ts` exports it, Home shows it between `module:<key>` markers | [app-structure.md](app-structure.md#home) |
| Settings (the window: Account first, Workspace, a tab per module, System for NPM2) | `frontend/src/settings/` | a tab in `settings/registry.ts` with `module: '<key>'`; set-up lists in `settings/setup.ts` (`defineSetup`); a value the code reads is a declared `Setting` | [settings.md](settings.md) |
| Users, roles, capabilities, companies of the group, modules on and off | npm2_core, Settings › Workspace | `@require_capability` on each method, `meta.access` on each route | [founding-rules.md](founding-rules.md) (3, 25) |
| Registry: companies and people (`Party`) | npm2_core | a Link to `Party`; the reader's person is `person_of(user)`, `@person` in a list | [domain.md](domain.md), [kit-collection.md](kit-collection.md) |
| Files and documents: a record's files, «My files», folders | npm2_core, `RecordFiles` | `RecordFiles` on the record's page | [kit-domain.md](kit-domain.md#a-records-files-and-documents) |
| Numbering | npm2_core, Settings › Numbering | `numbering` in the DocType's `npm2_documents` entry | [print.md](print.md#print-and-numbering-declare-never-build) |
| Notifications and to-dos | npm2_core (`npm2_core.notify`, decision 0067), «Notifications» in the menu: a panel beside it, a page on the phone | a notice in `<app>/<key>/notices.py`, listed in `npm2_notices`, sent with `notify()`; a to-do is Frappe's assignment (`assign_to`), told by the core | [modules.md](modules.md#telling-a-person-a-notice-decision-0067) |
| First steps, guides, news | npm2_core, Help | `<app>/<key>/guides.py`: the module's first step and its guide | [guides.md](guides.md) |
| Assistant | the side panel | `@tool(…)` on a method a person may call | [modules.md](modules.md#2-add-a-page-a-method-a-rule-a-print-a-tool-a-settings-tab-a-job) |
| Import and export | a list's menu, `/import/<DocType>` | nothing: every list has them | [kit-collection.md](kit-collection.md) |
| Login, errors, «not permitted» | `pages/auth`, `pages/errors` | nothing | — |

## 2. Tools: there, connected by a declaration

| Tool | Connect it with | Read |
|---|---|---|
| Print a PDF on the company's paper | an entry in `npm2_documents` (`print.templates`, `context`) and a template extending `npm2_core/templates/print/base.html`; `standard.print: true` on the record | [print.md](print.md) |
| Signatures (each user's image, the company stamp) | `RecordSignatures` on the record; each person adopts theirs in Settings › Account; `signs` in the template | [print.md](print.md#signatures-and-the-company-stamp), [kit-domain.md](kit-domain.md#signatures-and-the-stamp) |
| Public check and QR on paper; QR on screen | `print.qr` in the entry, `npm2_public_check`; on screen `QrCode`, `QrScanner` | [print.md](print.md#the-public-check) |
| A rule that warns or stops, with its waiver | `Rule(...)` in `<app>/<key>/rules.py`, listed in `npm2_rules`; `check`, `apply_waivers`, `raise_if_blocked`; on the page `useBlockedAct` | [kit-domain.md](kit-domain.md#the-rules-blocks) |
| A record's states | `MOVES` and `BACK` in the controller's `validate`, one method `move` | [kit-record.md](kit-record.md#moving-a-record-through-its-states) |
| Reports and dashboards | `REPORTS`, `DASHBOARDS` in `<app>/<key>/analytics.py`; `in_section=True` to list one in the section | [charts.md](charts.md), below |
| Planning: calendar, timeline, agenda, dispatch | a list's modes `calendar`, `timeline`, `agenda`; `ResourceTimeline` | [kit-collection.md](kit-collection.md), [kit-domain.md](kit-domain.md) |
| Comments and activity of a record | `ActivityTimeline` on the record's page | [kit-record.md](kit-record.md) |
| A document's lines | `DataTable :lines` with `useLines` | [domain.md](domain.md) §1 |
| A tree | `TreeMode` (a DocType), `TreeView` (the page's own) | [kit-collection.md](kit-collection.md) |
| Photos and the camera | `MediaGallery`, `useCamera` | [kit-domain.md](kit-domain.md#pictures) |
| A long job | `startTask` / `useTask`, `TaskProgress` | [kit-domain.md](kit-domain.md) |
| The demo of the product (off; only on a site NPM2 marks as a demo site) | `<app>/demo.py`: `PEOPLE`, `NOTE`, `PATH` (steps with `until` and `anchor`) and `world()`; `SimulatedTag` on what the demo fakes. The banner, the path and `/demo` are the shell's | `docs/DEMO.md`, [kit-display.md](kit-display.md#simulatedtag) |

## 3. The core's modules, chosen when the product is made

`python3 scripts/new_product.py --name <app> --title "<Title>" --dest <folder> [--with trade] [--with document_control]
[--with customer_settings] [--with qualifications] [--with safety]`. A module not chosen leaves nothing: no page, method,
settings tab, menu entry or string; the core keeps it out. Later: add its key to `options.modules` in `.boilerplate.json` and
run `scripts/update_from_boilerplate.py`. Which one: [modules.md](modules.md#7-optional-modules-the-cores-and-apps-of-their-own).

## 4. The product

Its modules (`new_module.py`), each with its section, pages in `frontend/src/pages/<key>/`, methods, rules, paper and tests:
[modules.md](modules.md). Nothing of layers 1–3 is copied or rewritten in it.

## The menu, a section's home, reports

- **Layout**: rail when a person sees more than 15 entries in 3–7 sections, else collapsible. The fixed menu (`simple`) is
  never chosen by itself; NPM2 may force any of the three per site (Settings › Product).
- **A section's home**, only when it really serves: one route of the module with `meta.sectionHome: true` beside
  `meta.module`, no `nav`. The section's name and its rail icon open it; without one they open the first entry. It is a
  home, not a dashboard: `SectionHome` shows what is overdue, expiring or assigned to the reader in that module,
  its first steps, the figures the module already gives Home, what they opened last. Not an entry; not one of the 7.
- **Reports**: in the section, at its end, a folding group «Reports» with the module's reports and dashboards declared
  `in_section=True`; across modules, the Company block's «Reports» with all of them and the saved ones. A dashboard is never
  a section's first page. No figures added above lists.
- **Which one, what goes in it, which figures, what it says**: [home-and-figures.md](home-and-figures.md).

## The examples

Notes, Jobs (`dispatch`), Instruments, the example quotes and sales, `pages/examples/`, the showcase and the kit's catalogue
(`/kit`) are examples: each folder has a `README.md` saying so, the pieces inside shared files sit between `example:<key>`
markers. `new_product.py` always leaves them out. In a product, read one in the boilerplate at the commit `.boilerplate.json`
names: `gh api repos/Npm2-Solutions/npm2-frappe-boilerplate/contents/<path>?ref=<commit>`.

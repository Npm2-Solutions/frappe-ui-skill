# Modules: the recipes (decision 0037)

Paths, pieces, live pages and decisions are NPM2's boilerplate's ([npm2-frappe-boilerplate](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate)).

The rule is founding rule 26 ([founding-rules.md](founding-rules.md)); coexistence is rule 27. Here, each path step by step, with the
files and the test. `<app>` is the product's app (`boilerplate` here), `<key>` the module's key.

**Contents**
- [1. Add a module](#1-add-a-module)
- [2. Add a page, a method, a rule, a print, a tool, a settings tab, a job](#2-add-a-page-a-method-a-rule-a-print-a-tool-a-settings-tab-a-job)
- [3. Link two modules with a soft link](#3-link-two-modules-with-a-soft-link)
- [4. A bridge](#4-a-bridge)
- [5. A door](#5-a-door)
- [6. Test a module on and off](#6-test-a-module-on-and-off)
- [7. Optional modules: the core's, and apps of their own](#7-optional-modules-the-cores-and-apps-of-their-own)
- [8. A world of qualifications of the product's own](#8-a-world-of-qualifications-of-the-products-own)

## 1. Add a module

1. `python3 scripts/new_module.py <key> "<Label>"` writes the declaration in `<app>/modules.py`, the package `<app>/<key>/`
   with `doors.py`, `<app>/api/<key>.py` with one method under `@require_capability`, the capability group, a test on and off and the
   Italian at the end of `it.po`. It prints what is left by hand: the DocTypes, the route.
   <!-- --- onboarding --- -->
   It writes `<app>/<key>/guides.py` too, with the module's first step «Open <Label>», said by its first method: make it the
   module's first real act, with its route and its guide (founding rule 29, [guides.md](guides.md)).
   <!-- --- end onboarding --- -->
2. Make its DocTypes (module of Frappe: the app's own, e.g. «Boilerplate») and list them in `records`, each with its two words.
3. Its pages in `frontend/src/pages/<key>/`, their routes with `meta.module: '<key>'`.
4. Its **menu section** (decision 0062): `section=Section("<Label>", "lucide-…", <order>)` on its declaration, or the key
   of the module whose section it joins (`section="trade"`). Its routes' `nav` carries no `section`: they land there by
   themselves, the main screen first. Up to 7 entries flat; from 8, titled sub-sections declared on the section
   (`Section(…, subsections=(Subsection("<key>", "<Title>"), …))`, each route `nav.subsection: '<key>'`), at most 7
   entries each and at most 3; beyond, two modules (decision 0085, [structure.md › The menu](structure.md#the-menu-a-section-per-module)).
   Each entry with a label and an icon no other entry has; no entry for a child record, set-up data or a report. Guard:
   `frontend/tests/unit/shell-menu.spec.ts`.
5. `reload_doc`, then `bench --site <site> run-tests --module <app>.tests.test_modules` (the declaration guard).

**Offered and available** (decision 0062 §4): `Module(offered=False)` keeps a module out of the product, in code; which offered
modules a customer has is NPM2's, the site_config key `npm2_modules_available` (a list; absent, all). Not available = off, not
listed in Settings › Modules, refused by `switch`; a module depending on one not available is not available. Read it with
`modules.available(key)` (npm2_core's `product_modules.available`), never site_config by hand. The company (`modules.manage`)
switches only among the available ones.

**Who decides** (decision 0097): three hands, the strongest first — the product (`<app>/modules.py`), the contract
(`npm2_modules_available`), the company (Settings › Modules); each only narrows what the one above leaves. For every module and
every part, the core's too (`shared=True`), the product says one of three states:

| State | Write | Settings › Modules | The contract |
|---|---|---|---|
| Always: the product's work itself | `Module(..., always=True)`, `Part(..., always=True)` | not listed (only its levels, if there is one to choose) | cannot take it away |
| A choice | nothing: the default | the switch with its preview | may take it away |
| Out | `Module(..., offered=False)`, `Part(..., offered=False)` | not listed | — |

What is always never rests on a choice: the core stops the declaration and names both («… is always on, but needs …, which is
a choice: make … always too»). A part said always is refused by `switch` («… comes with the product: it is not switched.»).

**Levels**: parts in a row, each standing on the one before; level 0 is the module with none on. The module's declarer lists
them in order (`"levels": [{"key", "label", "description", "when_off"}, …]`, `"level_zero": {"label", "description"}`; each
description and `when_off` one short sentence: the cards draw the description, the switch's window says the `when_off`); the
product says from which to which: `level=("revisions", "transmittals")` imposes the first and stops at the last,
`level="approval"` fixes it, no `level` is 0 to the last. The contract lowers the ceiling with a level's key
(`"documents.approval"`: up to approval; the module's key alone: every level; a list naming neither: level 0), never below
the product's first. Settings › Modules draws the levels to choose as `ChoiceCards` in one column under their module, through
the same window as a switch (`ModuleSwitchDialog` with `level`), and only those: none below the first, none above the
ceiling, no line saying who decided. Going down switches the levels above off: nothing is deleted. Read them with
`product_modules.level_of(key)`/`levels_of(key)` (`modules_payload` sends `levels` and `level`); set them with
`modules.set_level(key, level, reason)`, the door `modules.set_module_level` (the agent's `modules_set_level`) and its preview
`modules.preview_level`. The documents' levels are the four of 0057: `documents.revisions`, `documents.approval`,
`documents.transmittals`, read as `control.levels()` (the frontend's `useLevels()`).

## 2. Add a page, a method, a rule, a print, a tool, a settings tab, a job

| What | Where | How it finds its module |
|---|---|---|
| A page | `frontend/src/pages/<key>/` | `meta.module: '<key>'` on its route (the guard checks it) |
| A kind of record (its page, its hover card, ⌘K, the recents) | `defineRecord` in `frontend/src/pages/<key>/record.ts`, then **one line** `registerRecord('<DocType>', …)` in `frontend/src/records.ts`: the one step ([kit-record.md › `registerRecord`](kit-record.md#registerrecord)) | its record route's `meta.module` |
| A method | `<app>/api/<key>.py`, under `@require_capability` | its file |
| An agent's tool | `@tool(…)` on that method | its method |
| A rule | `Rule(code="<key>.<name>", module="<key>")` in `<app>/<key>/rules.py`, listed in `npm2_rules` | `module` |
| A print or a number | an entry in `npm2_documents` for one of its DocTypes | the DocType |
| A settings tab | `settings/registry.ts` with `module: '<key>'` | `module` |
| A job, a handler on another DocType | a function in `<app>/<key>/…` with `@when_on`, named in `hooks.py` | its package |
| A notice (telling a person something happened) | `Notice(…, module="<key>")` in `<app>/<key>/notices.py`, listed in `npm2_notices`; `notify()` where the thing happens | `module` |

### Telling a person: a notice (decision 0067)

The one way is the core's, `npm2_core.notify`: a catalogue every app declares, sent where the thing happens, each person's
choices over the company's over the declaration, the e-mail only if still unread 10 minutes after. Never write a
`Notification Log` by hand, never a toast or an e-mail of your own for it.

```python
# <app>/<key>/notices.py — declared where the module lives
import frappe
from frappe import _, _lt
from npm2_core.notify import Notice, notify

NOTICES = (
    Notice(
        "<key>.approved",                       # «<module>.<name>», lower case
        _lt("Your request was approved"),       # what Settings › Notifications shows, with its Italian
        _lt("Someone approved a request you sent."),
        module="<key>",                          # off: not sent, not shown, not offered
        capability="<key>.read",                 # who lacks it is not told and not offered the choice
        channels=("app", "email"),               # what a person gets when nobody chose (default: the app only)
        urgent=False,                            # True: it asks something of them — a toast with «Open» too
    ),
)


def approved(doc):
    # sent where the thing happens (the act's method, a doc_event, a job); the acting person is never told
    notify(
        "<key>.approved",
        doc.owner,
        subject=lambda: _("{0} approved «{1}».").format(frappe.utils.get_fullname(), doc.title),
        text=lambda: doc.note,                   # at most one more line: a comment, a reason
        record=(doc.doctype, doc.name),          # opens where its page is (hook `npm2_notice_links`)
        part="history",                          # a tab of the record's page, if any
    )
```

```python
# <app>/hooks.py
npm2_notices = ["<app>.<key>.notices.NOTICES"]
```

- **Words in the recipient's language**: `subject`, `text` and `many` may be callables, called once per person in theirs.
- **The link is an app route** (founding rule 2): with `record=`, the core asks every app's `npm2_notice_links` hook where
  that record opens in the app; a product answers from its routes (the boilerplate's `notify.record_link` and
  `RECORD_ROUTES`: add the module's DocType there, between its markers). A record no app opens is not linked to the Desk:
  the notice is not sent. `link="/x"` (a path of the site) when it is not about one record.
- **Grouped**: the same notice on the same record is one row with a count, newest on top (`group=` to choose the key,
  `many=lambda n: _("{0} comments on «{1}».").format(n, title)` to say them in one line); a reminder passes `renew=True`
  and updates its row instead of adding one.
- **Who it comes from**: the person acting, by default; `from_user=""` when the app itself says it (a job, a reminder).
- In the boilerplate `boilerplate.notify.send(key, users, subject=…, message=…, link=…, document=…)` is the same call with
  the product's paths. Frappe's own assignments, mentions and shares pass through the core's catalogue by themselves.
- Tests: patch `npm2_core.notify.mail.can_mail` to see the e-mail; never a new notice without its Italian.

## 3. Link two modules with a soft link

On the DocType of module A that names a thing of module B:

```json
{"fieldname": "instrument", "fieldtype": "Link", "options": "Boilerplate Instrument", "label": "Instrument"},
{"fieldname": "instrument_text", "fieldtype": "Data", "label": "Instrument (as written)"},
{"fieldname": "instrument_maker", "fieldtype": "Data", "label": "Maker", "fetch_from": "instrument.maker", "fetch_if_empty": 1}
```

- Never `reqd` on the Link; `reqd` on the twin when the thing is required.
- On the page: `<SoftLinkField :edit="edit" field="instrument" :label="__('Instrument')" />` (`@/kit`).
- In the print: `{{ doc.instrument_text }}` and the facts, never an `if` on the module.
- Nothing else: npm2_core finds the soft link, writes the twin, refills the facts, drops the link when the text changes while B is
  off, and offers the texts for re-linking.

## 4. A bridge

What exists only with A and B on: `<app>/<a>/bridges/<b>.py`. Its rule says `module="<a>+<b>"` (or `"<a>.<part>+<b>"`), its handler
carries `@when_on` (which reads «a+b» from the path). A bridge may name the DocTypes of both modules.

## 5. A door

B's reads for the others: `<app>/<b>/doors.py`, functions with `@door(empty=…)` that answer small dicts or lists, and «not there»
while B is off. B's acts for the others' pages: `frontend/src/pages/<b>/door.ts`, components loaded when used
(`defineAsyncComponent`). Never B's tables, never B's pages directly. B's part on Home comes the same way: `door.ts`
exports it, Home shows it under `moduleOn('<b>')` and its capability, between `module:<b>` markers (the Qualifications'
«Expiring soon»).

## 6. Test a module on and off

```python
from npm2_core import product_modules

with product_modules.switched({"instruments": False}):
    with self.assertRaisesRegex(product_modules.ModuleOff, "Instruments is switched off"):
        instruments_api.load_demo()
    self.assertFalse(api_tools()["instruments_job_check"].offered(user))
```

And an e2e at 1280, 1920 and 390: Settings › Modules (`[data-module=<key>]`, the preview `[data-module-preview]`), a page of the
module (`[data-module-off]`), a record that links to it (`[data-soft-link][data-mode=off]`). Put the module back on in `afterAll`.

## 7. Optional modules: the core's, and apps of their own

Decisions 0063, 0064 and 0065. Before writing a module, check that it is not one of these: ask for it instead. Each is
**chosen when the product is made**; a product carries only the ones it chose (the others leave no page, method, settings
tab, menu entry or string, and the core keeps them out).

| Module | Whose | Choose it |
|---|---|---|
| `trade` (items, price books, taxes, units, payment terms) | npm2_core | `--with trade`, by a product that sells |
| `document_control` (revisions, review and approval, document lists and transmittals: the levels 1–3 of the documents, 0057, 0097) | npm2_core | `--with document_control`: `DOCUMENT_LEVELS = ("", "transmittals")` in `modules.py`, the company chooses 0–3 in Settings › Modules; change it to impose a level or stop the ceiling. Without it the documents stay at level 0 (archive with versions, folders, «My files», a record's files), in every product |
| `customer_settings` (settings by customer, 0038) | npm2_core | `--with customer_settings` |
| `qualifications` (courses, certificates, required courses, the Expiry calendar of every kind) | npm2_core | `--with qualifications` |
| `safety` (fitness for the job; depends on `qualifications`) | `npm2_safety`, an app of its own | `--with safety` (keeps the qualifications too) |

The command: `python3 scripts/new_product.py --name <app> --title "<Title>" --dest <folder> [--with <key>]…`. Later: add the
key to `options.modules` in `.boilerplate.json` and run `scripts/update_from_boilerplate.py`. Among the modules a product
carries, NPM2 makes them available per site (`npm2_modules_available`) and the company switches them on.

An optional module keeps its pieces between `module:<key>` markers or in files of its own (`<app>/api/<key>.py`,
`frontend/src/pages/<key>/`), with its app, if it has one, in `required_apps`: a product without it has none of them.

## 8. A world of qualifications of the product's own

Decision 0064. Welders (ISO 9606), NDT operators (ISO 9712), internal authorisations (ISO/IEC 17025), calibrations: each
is a **world of its own**, never a generic «Qualification» with a type field.

**A course or a world?** A certificate that says only «attended, valid until» (A/C gas, high voltage, first aid, forklift)
is a **course** of the qualifications module: a `Training Course` row in Settings › Training, its records `Training Record`,
asked by a function or by the work (`readiness(..., courses=[…])`) — no code. It is a **world** when it has fields of its
own that the work is matched against (process and position, method and level, a scope) or a standard's own life
(periodic confirmations, a prerequisite such as the yearly vision test). For a world:

1. **Its DocType** in the product's module, with its own fields (process and position; method, level and sector) and the
   evidence fields the core asks (`npm2_core.registry.evidence.FIELDS`: `valid_from`, `valid_until`, `no_expiry`,
   `issuer`, `number`, `file`, `confirmed_by`, `confirmed_on`, `suspensions`, `supersedes`, `withdrawn_on`; the subject's
   link; `confirmations` with periodic confirmations), its controller calling `validate_evidence`, and a test that
   `missing_fields(doctype)` is empty. Nothing taken from a standard: durations and intervals are the company's values or
   the product's declared settings.
2. **Registered as evidence** in `hooks.py`: `npm2_registry = {"evidence": [{"doctype": "Welder Qualification",
   "subject": "person", "field": "person", "group": "Welding", "title": "process", "module": "welding",
   "confirm_every_months": 6}]}`. `group` is the world the person reads (a string in `it.po`), `title` the field that says
   which, `module` hides it while off, `confirm_every_months` adds the periodic confirmations: without one in time it
   lapses, and the Expiry calendar shows the confirmation due.
3. **Its readiness check** (`npm2_registry["readiness"]`): the world's own rules (a method and level the work asks, a
   prerequisite such as the yearly vision test, itself an evidence of its own), with a rule code of the module.
4. **Its page**, registered by DocType (`defineRecord` in `records.ts`): the Expiry calendar and the person's tab open it,
   and ⌘K finds it from that registration alone ([kit-record.md › `registerRecord`](kit-record.md#registerrecord)).
   Those two are the qualifications module's pages (`frontend/src/pages/qualifications/`): a product with worlds of its
   own offers `qualifications` (`new_product.py --with qualifications`, §7); without it a world has its page and its
   readiness check, and nothing lists what expires.

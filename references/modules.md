# Modules: the recipes (decision 0037)

Paths, pieces, live pages and decisions are NPM2's boilerplate's ([npm2-frappe-boilerplate](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate)).

The rule is founding rule 26 ([founding-rules.md](founding-rules.md)); coexistence is rule 27. Here, each path step by step, with the
files and the test. `<app>` is the product's app (`boilerplate` here), `<key>` the module's key.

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
   themselves, the main screen first. At most 7 entries, each with a label and an icon no other entry has; no entry for a
   child record, set-up data or a report. Guard: `frontend/tests/unit/shell-menu.spec.ts`.
5. `reload_doc`, then `bench --site <site> run-tests --module <app>.tests.test_modules` (the declaration guard).

**Offered and available** (decision 0062 §4): `Module(offered=False)` keeps a module out of the product, in code; which offered
modules a customer has is NPM2's, the site_config key `npm2_modules_available` (a list; absent, all). Not available = off, not
listed in Settings › Modules, refused by `switch`; a module depending on one not available is not available. Read it with
`modules.available(key)` (npm2_core's `product_modules.available`), never site_config by hand. The company (`modules.manage`)
switches only among the available ones.

## 2. Add a page, a method, a rule, a print, a tool, a settings tab, a job

| What | Where | How it finds its module |
|---|---|---|
| A page | `frontend/src/pages/<key>/` | `meta.module: '<key>'` on its route (the guard checks it) |
| A method | `<app>/api/<key>.py`, under `@require_capability` | its file |
| An agent's tool | `@tool(…)` on that method | its method |
| A rule | `Rule(code="<key>.<name>", module="<key>")` in `<app>/<key>/rules.py`, listed in `npm2_rules` | `module` |
| A print or a number | an entry in `npm2_documents` for one of its DocTypes | the DocType |
| A settings tab | `settings/registry.ts` with `module: '<key>'` | `module` |
| A job, a handler on another DocType | a function in `<app>/<key>/…` with `@when_on`, named in `hooks.py` | its package |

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
(`defineAsyncComponent`). Never B's tables, never B's pages directly.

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

Decision 0063. Before writing a module, check that it is not one of these: ask for it instead.

| Module | Whose | How a product gets it |
|---|---|---|
| `documents`, `document_control` (the levels of 0057), `customer_settings` | npm2_core | offered in `<app>/modules.py` (`Module("<key>", shared=True)`); NPM2 makes it available, the company switches it on |
| `trade` (items, prices, taxes, terms) | npm2_core | offered with `SELLS = True` in `<app>/modules.py`, only by a product that sells |
| `safety` (courses, certificates, required courses, fitness, the Expiry calendar) | `npm2_safety`, an app of its own | `new_product.py --with safety`; later: add `"safety"` to `options.modules` in `.boilerplate.json` and run `scripts/update_from_boilerplate.py` |

A module of an app of its own keeps its pieces between `module:<key>` markers or in files of its own
(`<app>/api/<key>.py`, `frontend/src/pages/<key>/`), with the app in `required_apps`: a product without it has none of them.

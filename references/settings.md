# Settings: the recipes (decision 0038)

Paths, pieces, live pages and decisions are NPM2's boilerplate's ([npm2-frappe-boilerplate](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate)).

**Contents**
- [1. Is it a setting?](#1-is-it-a-setting)
- [2. Declare one](#2-declare-one)
- [3. Read it](#3-read-it)
- [4. Write it](#4-write-it)
- [5. The screens](#5-the-screens)
- [6. Test it](#6-test-it)

The rule is founding rule 28 ([founding-rules.md](founding-rules.md)). Here, each path step by step, with the files and the test.
`<app>` is the product's app (`boilerplate` here), `<key>` a module's key. The engine is npm2_core's (`npm2_core.settings`); the API,
the screens and the declarations are the product's.

## 1. Is it a setting?

One question: *is it a value that decides how the code works, chosen once by the company* (a setting), *or a thing the company makes,
names or has several of* (a DocType: a file, a print look, a document type, a role, a row of a price list, a profile)? Facts of the
relationship with a customer (its contract, its code in the ERP) stay in the product's own records; an answer that changes with the
facts of the work (thickness, regime) is a norm (decision 0028). Never a field of a Single DocType: the guard refuses it.
A number a check compares with is a setting; whether breaking it warns, asks a reason or stops is the rule's level, never
a setting ([kit-domain.md › The rules' blocks](kit-domain.md#the-rules-blocks)).

A DocType whose records the company makes once and then only picks from a link field (units, tax rates, payment terms,
price books, courses, kinds of job) is **set-up data**, not a setting: declare it with `defineSetup` in
`frontend/src/settings/setup.ts`, an entry in its module's Settings tab, never a menu entry (founding rule 32; the recipe:
[kit-forms.md › `defineSetup`](kit-forms.md#definesetup)). Records people work on daily are a list of the menu.

## 2. Declare one

In the module's place: `<app>/<key>/settings.py` (`scripts/new_module.py` writes it empty), or the file its `Module` entry names with
`settings="<dotted path>"` when the module does not live in a package of its key (the dispatch example:
`boilerplate/examples/dispatch_settings.py`); the product's core in `<app>/settings.py`.

```python
from npm2_core.settings import Reach, Setting

SETTINGS: tuple[Setting, ...] = (
	Setting(
		"dispatch.late_grace_minutes",          # the module is the key's first part
		"Late after",                            # label; its Italian at the end of it.po
		type="Int", unit="minutes", min=0, max=240, default=10,
		section="Rules",
		description="A job not started this many minutes after its planned start is late.",
		changes="Which jobs the board marks late, and the late count.",
		levels=("company", "profile", "party"),  # a customer and a profile may say otherwise
		dated=True,                              # judges facts: read at the job's day, a change asks «From when?»
		reason="optional",                       # a change may say why
		setup=3,                                 # one of the questions of the company's first day, in this order
	),
)

# How each record reaches its levels: its customer, its order, the day of its fact, the settings it holds as its own fields.
RECORDS: dict[str, Reach] = {
	"Boilerplate Job": Reach(
		party="customer",                       # a Link to Party (or a path through the order)
		date="boilerplate.dispatch.fact_day",   # a field, or a dotted function of the record
		fields={"printing.language": "print_language"},  # never «language»: Frappe fills it from the creator's defaults
	),
}
```

- **Types**: `Check`, `Int`, `Float`, `Percent`, `Currency`, `Select` (`options=((value, "Label"), …)`), `Data`, `Small Text`, `Time`,
  `Date`, `Link` (`options="<DocType>"`), `Time Range` (`{"from": "08:00", "to": "12:00"}`).
- **Who changes it**: `<module>.settings`, read from the key — declare it in `permissions/capabilities.py` (the guard checks it);
  `capability=` for another one, `party_capability=` for a customer's level. The company's capability also changes it in a profile.
- **Its default**: a value, or `default_from="<dotted function>"` of the context. `validate="<dotted function>"` refuses a value in
  words. `shown_if={"dispatch.use_locations": 1}` hides it while another setting says otherwise. `boot=True` sends the company's value
  in the boot (`getBoot().settings`).
- **Words**: label, description, changes, section, unit and the options' labels, each with its Italian (the guard reads `it.po`).
  The description is one short sentence (under ~100 characters, rule 33): the row draws only it under the label; `changes`
  is not drawn, the assistant reads it. An example or an exception goes in the decision, not on the screen.
- **Kept by the product** (decision 0098): before leaving a choice to the company, try every value. One that cannot work (a
  norm, another document that depends on it, an outside party that expects it) is kept: `fixed="<why, in English>"`, the value
  is its `default`. Another layer's setting (the core's, the boilerplate's) is kept from the product's `hooks.py`:
  `npm2_fixed_settings = {"documents.withdraw_approval": {"value": 0, "why": "…"}}`. Every migrate puts the value back (the
  history keeps the one before), any change but the product's code (`frappe.flags.from_code`) is refused with the why, and no
  screen draws it: not the form, not the first day's questions, not the assistant's list. Read it with
  `npm2_core.settings.fixed(key)`. A kind of document keeps its fields the same way: `"fixed": {"regime": "<why>"}` in
  `npm2_company_documents["kinds"]` (`regime`, `usually`, `numbered`, `revisions`, `after`, `route`, `validity`,
  `answer_days`), read with `npm2_core.documents.declared.fixed_of(kind)`. A module or a level is not kept here: decision 0097.

## 3. Read it

```python
from npm2_core import settings

settings.value("dispatch.late_grace_minutes", job)   # 20
d = settings.decide("printing.language", job)          # the value and where it came from
d.value, d.level, d.said                               # "de", "registry", "German, the language of the customer Müller GmbH (registry)"
d.chain                                                # every level, what it said, the one that answered
settings.value("dispatch.snap_minutes")                # no record: the company's
settings.prefetch(["dispatch.late_grace_minutes"], jobs)  # before a list: every customer in one query
```

The chain: the document (its `fields`), its order; then every choice for the document's type (the customer's, its profile's, the
company's); then the choices for all types (the customer, its profile, the customer's language in the registry — `printing.language`
only, read even with «Customer settings» off —, the company); then the default. A module that is off answers with the default and says so. Never a cascade written by hand.

## 4. Write it

From the server: `settings.set_value(key, value, level=, party=, profile=, valid_from=, reason=, source=)`; `None` is «as the level
above». From the SPA, through the product's API (`boilerplate.api.settings.set_value` / `clear_value`, the agent's tools
`settings_set`, `settings_clear`), never a REST write on `Setting Value` (refused). A dated setting keeps every value with its day; a
correction on the same day supersedes.

## 5. The screens

- **Settings › By module › <Module>**: drawn from the declarations by `settings/panels/DeclaredPanel.vue` (a boot group per module
  with a company-level setting): nothing to write. «3 customers and 1 profile do otherwise» opens who.
- **`?setup=1`**: only the setup's questions, in their order, with «These are fine» (`confirm_setup`: a person keeps the defaults)
  and «Next: <the next module>»; `setup_status()` says per module how many there are and how many a person answered.
- **Settings › Customer profiles** and **«Customer settings»** on a customer's page: the same `SettingRow`s at the profile's and the
  customer's level, «Change for this customer», «Back to the company's».
- **On a record**: the decided value with `SettingSource` (`kit/settings`), from `api.settings.explain`; the chain on a click.
- **In a hand-made panel**: `SettingsSections` with `useSettings({ level: 'company', load })`.

**The product's** (0062 §4: layout, theme, help link, the AI) take a system capability: `product.manage`, `assistant.manage`.

## 6. Test it

- `<app>/tests/test_settings_declared.py` (every product): place and key, capability, Italian, `Reach` paths, no field Frappe fills
  by itself, no knob in a Single.
- The module's own behaviour: a test with a customer and a profile (`boilerplate/tests/test_settings_dispatch.py` is the example).
- npm2_core's `test_settings.py`: the chain, the dates, the profile, the module off, the cache (a warm decision under 2 µs).

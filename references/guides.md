# First steps and guides: the recipes (decision 0039)

Paths, pieces, live pages and decisions are NPM2's boilerplate's ([npm2-frappe-boilerplate](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate)).

**Contents**
- [0. Before a guide, the screen](#0-before-a-guide-the-screen)
- [1. Where the declarations live](#1-where-the-declarations-live)
- [2. A first step](#2-a-first-step)
- [3. Recognising an act: one way each](#3-recognising-an-act-one-way-each)
- [4. Naming a part](#4-naming-a-part)
- [5. A tour](#5-a-tour)
- [6. A walkthrough](#6-a-walkthrough)
- [7. News](#7-news)
- [8. The words](#8-the-words)
- [9. Starting a guide](#9-starting-a-guide)
- [10. Proving it](#10-proving-it)
- [10 bis. The owner's first access (decision 0042)](#10-bis-the-owners-first-access-decision-0042)
- [11. Review list of a screen (beside design.md's)](#11-review-list-of-a-screen-beside-designmds)

The rule is founding rule 29 ([founding-rules.md](founding-rules.md)). Here, each path step by step, with the files and the
test. `<app>` is the product's app (`boilerplate` here), `<key>` the module's key. The live example is the dispatch module
(`boilerplate/examples/dispatch_guides.py`, the parts in `frontend/src/pages/dispatch/`); the product's core declares its
own in `<app>/guides.py` (the person, the company, the members).

## 0. Before a guide, the screen

A first-use empty state says what to do and has its act (founding rule 17); a button says its result («Publish the day», not
«OK»). If that is enough, write no guide. A tour of the obvious («This is the Save button») teaches people to close every help.

## 1. Where the declarations live

| What | Where |
|---|---|
| A module's first steps, acts, guides, news | `<app>/<key>/guides.py`; a module without its package names the file in `Module(guides="<dotted>")` |
| The product's core (you, the company, the members, Home) | `<app>/guides.py` |
| A part a guide points at | the page: `data-guide="<area>.<part>"` on the element; a record's body part: `guide: '<area>.<part>'` in its `defineRecord` part |
| Who has done what | npm2_core's `Guide Progress` (one row per holder and key; the holder is the user, or `__company__`) |

`scripts/new_module.py` writes `<app>/<key>/guides.py` with a first step «Open <Label>», said by the module's first method: make it
the module's first real act (§2), with its route and its guide.

## 2. A first step

The act the module is used for first, by the person who sees it. At most three of a module for one person; at most eight for a
person in all (theirs and the modules', `MAX_FIRST_STEPS`); the company's apart.

```python
from frappe import _lt
from boilerplate.guides import FirstStep

FIRST_STEPS = (
	FirstStep(
		"dispatch.plan_job",                         # <module>.<act>, unique
		_lt("Plan a job"),                           # the verb first, 50 characters at most
		_lt("Give a job its technician and its time."),  # why it matters, 140 at most
		capability="dispatch.plan",                  # who sees it (a tuple, with match="all" for every one)
		on={"Boilerplate Job": "boilerplate.examples.dispatch_guides.planned"},  # how the server recognises it
		route="Dispatch",                            # where it is done (a route name, or {"name", "params"})
		guide="dispatch.planning",                   # the guide that walks it («Show me» beside the step)
		phone=False,                                 # a step that means nothing on a phone
	),
)
```

`scope="company"`: done once, by anyone who may, for everyone (the logo, the team invited, the technicians added); the step shows
who did it and when. A module's setup questions (decision 0038, `Setting(setup=<order>)`) need no first step: «For the company»
shows «The questions of <Module>» by itself, done from `setup_status()`, opening `/settings/<module>?setup=1`. `show_if="dotted.fn(user) -> bool"`: a condition that is not a capability (the signature step only for who
signs). A module with nothing a newcomer does: no `FIRST_STEPS`, and `WHY_NO_FIRST_STEP = "…"` with the reason.

## 3. Recognising an act: one way each

| The act | Declare | Where it is judged |
|---|---|---|
| A write by the person in session | `on={DocType: "dotted.test(doc, method) -> bool"}` | npm2_core's `doc_events["*"]["on_change"]`: a set lookup on the DocType, the test only for a DocType named |
| A record opened on its page | `opened=DocType` | npm2_core's `doc_events["*"]["onload"]` (the record page reads the document through `getdoc`; a hover card's read says `npm2_glance` and does not count); a page that draws the record from what it holds (no `getdoc`: a job on the board) calls `recordOpened(doctype, name)` and the server checks that the person may read it, or what the module says in `MAY_OPEN = {DocType: "dotted.fn(name, user)"}` (a technician and their own job) |
| The module's own word | `said=True`, and `guides.happened("<key>")` in the method where it happens | there; kept at once, also in a GET |
| A fact that already holds | `done="dotted.fact(user) -> bool"` (joins one of the three) | read when the person's steps are read, never written |

The test of `on=` gets the document after the write: say only what this write did (`get_doc_before_save()` for what changed), and
`frappe.session.user` for who (a Guest is nobody). A write during an install, a migrate, a patch or an import is nobody's act. An act a
walkthrough waits for that is not a first step is an `Act(key, capability=…, said=True)` in `ACTS`.

The test: do the act as the person does it (the method the page calls, as that person), then read the state.

```python
from npm2_core.product_guides import status

frappe.set_user(planner)
plan_job(job, resource, start)                       # the page's method
frappe.local.npm2_guides_done = None                 # the request's cache
self.assertEqual(status(planner)["dispatch.plan_job"]["state"], "Done")
```

## 4. Naming a part

`data-guide="dispatch.queue"` on the element people see (not an invisible wrapper), written literally, `<area>.<part>` in lower case;
the same name on the phone's and the desktop's version of the part when they are two elements. Only the kit binds it (`RecordPage`
from a part's `guide:`); a page never writes `:data-guide`. A step whose part is not on the screen now (another role, a narrow
screen) is skipped in a tour and shown in the middle, with its words, in a walkthrough.

## 5. A tour

Three or more parts of one page that do not explain themselves; three to five steps; `offer=True` when the page is where a work
starts (offered once, in a corner, on the first visit; never started by itself).

```python
from boilerplate.guides import Guide, Step

GUIDES = (
	Guide(
		"dispatch.board", _lt("The dispatch board"), _lt("Where jobs wait, the technicians' days, and how a day reaches them."),
		capability="dispatch.plan", route="Dispatch", offer=True,
		steps=(
			Step(_lt("Jobs to plan"), _lt("New jobs wait here until someone gives them a day."), anchor="dispatch.queue"),
			Step(_lt("The technicians' days"), _lt("One row per technician. Drag a job onto a row to plan it."), anchor="dispatch.board"),
			Step(_lt("Publish"), _lt("Technicians see their day once you «Publish» it."), anchor="dispatch.publish"),
		),
	),
)
```

## 6. A walkthrough

A task of several acts. One step per act; the step of the act has `until="<act key>"` (no Next: the server's word moves it on, also
when the act was done before; without the live channel, «Check again» asks the server whether the act came since the step was
reached); a step on another page has its `route` (the card says where and offers «Go»); the last step says
what happened and what comes next. It stops before what cannot be undone: it never publishes, signs or sends for the person, and a
step that asks to sign or send names the act and leaves it to them.

## 7. News

`News(key, "2026-12-15", _lt(title), _lt(text), capability=…, guide=…, anchor=…)`: the day it ships, who it is for, the guide that
shows it, the part where «New» goes. Shown once to the people who were members before that day; «New» stays on its part until it
is used or the news is closed; Help keeps the recent ones.

## 8. The words

Short, in the person's words and the product's glossary; the verb first («Drag the job onto a technician's day»); one act per step;
the control with the word it shows, in «»; the result said («The technician sees it once you publish»). Never «click here»,
«simply», «just»; write «choose» and «press», which are true for a touch too. Every text `_lt()`, with its Italian in
`<app>/locale/it.po` in the same commit — cared for, not word for word.

## 9. Starting a guide

One way: `startGuide(key, via)` from `@/kit` (Help, ⌘K, a first step's «Show me», the assistant's «Show me», a link
`/<route>?guide=<key>`). `GuidesHost` takes the person to the guide's page, waits for an open window or unsaved work («Close the
open window first…»), and runs it on `useTour`; the server keeps where it stopped (Help offers «Resume»). A page never declares a
product's guide with `useTour().start(...)`: that stays for the kit's own demos.

The assistant finds guides with its tool `guides_find` and offers «Show me» under its answer; a «how do I…» question is answered
with the guide, never by doing the act.

## 10. Proving it

- `bench --site <site> run-tests --module <app>.tests.test_guides`: the guard (every key in its module or the core; every
  capability, route, act and guide named is real; every part on a page; Italian and measure; one way to recognise an act; a first
  step per module or why not; eight at most). A product made without the examples passes it too.
- The test of the act recognised (§3).
- `frontend/tests/unit/guides.spec.ts` (only the kit binds `data-guide`; names `<area>.<part>`).
- The e2e of the guide at 1280, 1920 and 390 px, light and dark, with no console error.

## 10 bis. The owner's first access (decision 0042)

Frappe's setup wizard never shows: npm2_core does Frappe's setup at install and at every migrate, with the region the product
declares once — `npm2_region = "<app>.constants.REGION"` in `hooks.py`, `REGION = {"country", "time_zone", "currency",
"language"}` in `constants.py` (`scripts/new_product.py --country Germany` writes it). Never write System Settings in an install,
never `setup_wizard_stages` or `setup_wizard_url`.

- **«Your company»** is the company's group of first steps (`scope="company"`), walked in order by whoever prepares the company
  (an app member, never Administrator): Language and region (`setup.region`, npm2_core's settings `region.*`), then name and logo,
  the modules and their setup questions, print, the team. The welcome ends with «Next: Your company»; every step is the usual
  Settings tab opened with `?setup=1`, under the one band of the Settings window (`CompanyWalkBand`): where the company is, «These
  are fine» for a group of questions, «Next: <step>». The window's × is the way out; nothing blocks the work.
- **What a product asks its company of its own** goes there: a company first step for an act (`scope="company"`, a route in
  Settings to be walked), a setting with `setup=<n>` for a question (its tab's setup view). Never a page or a wizard of its own.
- **The region's values live in System Settings** (`kept`): Frappe and the kit read them there. The company's country proposes the
  rest (the panel's «For Germany · … · Use these»); a change that rereads recorded work — the zone when the hours differ, the
  currency when amounts exist — comes back as `confirm` and is written once confirmed with a reason (`FromWhenDialog`).
- **Prove it**: `<app>/tests/test_region.py` (a fresh site made inside the transaction, `npm2_core.tests.utils.fresh_site`; the
  three hooks; the walk; the door), `frontend/e2e/first-access.spec.ts` at 1280, 1920 and 390.

## 11. Review list of a screen (beside `design.md`'s)

- The empty state teaches.
- Every part a guide names has its `data-guide`, and no guide loses its part.
- The module has its first step, or says why not.
- A new function for people already using the product has its news.
- The guide reads on the phone, in the sheet, with its part visible above it.
- Nothing starts by itself, nothing shows over a window, nothing acts for the person.

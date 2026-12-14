# Designing a planner: resources × time under the product's rules

Paths, pieces, live pages and decisions are NPM2's boilerplate's ([npm2-frappe-boilerplate](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate)).

**Contents**
- [When a planner](#when-a-planner)
- [The questions before declaring](#the-questions-before-declaring)
- [The pattern: the rules once, on the server](#the-pattern-the-rules-once-on-the-server)
- [The declaration](#the-declaration)
- [The axis: the product's method](#the-axis-the-products-method)
- [Items, the queue and the two kinds of filter](#items-the-queue-and-the-two-kinds-of-filter)
- [Writing: one place, many, «Find a place»](#writing-one-place-many-find-a-place)
- [The first row: summary, acts, panes, keys](#the-first-row-summary-acts-panes-keys)
- [The phone and the states](#the-phone-and-the-states)
- [Performance, and what goes stale](#performance-and-what-goes-stale)
- [What not to do](#what-not-to-do)
- [The references](#the-references)

The Planner (`kind: 'planner'`, [decision 0077](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0077-le-viste-della-lista.md) §5) designed
from scratch: what to decide with the person who plans, how the rules are written once and said twice, and every key of
its declaration. The kit gives the base — the board (`ResourceTimeline`), the queue, the kit's rules read from the axis,
«Find a place», the phone, the list's door and the page's undo —; the product gives the resources, the rules and the
methods. Its place among a page's views, the contract of every view that moves things and the piece in short:
[kit-modes.md](kit-modes.md#plannermode). Founding rules 3, 4, 23, 24, 25, 30.

## When a planner

A planner answers «who does what, and when?» for work given to people or machines over hours: technicians' jobs,
rooms' bookings, vans' rounds, a workshop's machines. Each record sits on one resource (or a crew) from a start to an
end; resources have hours, absences and a capacity; some places are refused. Not:

- dates with no «who» → `calendar`; a column per person, no rules → `agenda`;
- a plan of phases with dependencies, no resources' rules → `timeline`;
- one person's own day (a technician's) → a page of the product's, with `DayStrip`, not a view of a list;
- resources over time that are no list of records → `ResourceTimeline` mounted by hand
  ([kit-domain.md › The scheduler](kit-domain.md#the-scheduler)).

## The questions before declaring

Write the answers down with the person who plans; each becomes a key, a method or a rule.

1. **What is a resource, and how are they grouped?** A person (a `Party` of npm2_core through the product's profile,
   founding rule 23), a van, a room. Groups are teams, depots, floors: the axis's `groups`, in order. The resources
   shown: the active ones the person may plan; one that takes nothing now still shows, with why (`off`).
2. **One resource or a crew?** One: `resourceField`, a Link. Several together (a job for two): `crew: { table, field,
   lead? }`, a child table, the lead first. Alt while dragging adds one; a crew moves together in time and each of its
   resources is judged.
3. **Hours, and the step?** The planner places Datetimes: `startField`, and an end (`endField`) or a length in minutes
   (`durationField`; with both, the length is what a row of the queue takes when placed). A move snaps to `step`
   minutes (15). `zooms`: day and three days in hours, week and two weeks as one capacity cell per resource and day
   (there items are dropped in from the queue or opened, not dragged). Work with no hours at all is a `calendar` or a
   `timeline`.
4. **Where do hours, absences and holidays come from?** The resource's working week, by weekday, in the zone where the
   work is (the axis's `zone`); its capacity a day; people's absences from npm2_core's `Person Absence` (never a
   product's DocType of absences, founding rule 23) and «may they do this work that day» from its `readiness()`;
   holidays and a machine's downtime where the product keeps them. Each said in the product's words («Holiday»,
   «Republic Day»).
5. **What may overlap, and travel?** Two items on a resource at once: `overlap: 'refuse' | 'warn' | 'allow'`. Outside
   the working week: `outsideHours: 'refuse' | 'warn'`. Travel is the product's: drawn from `travelField` (minutes
   before an item), judged in its own rules when it is one.
6. **How much may a resource take a day?** `capacity`, in minutes: over it warns, never refuses.
7. **What else does a place need?** A skill, the customer's window, the earliest start, a certificate still valid:
   the product's rules. For each, refuse or warn? A rule the company may let pass with a reason is a core `Rule`
   (founding rule 24): the page warns in its words, the server blocks, «Go ahead anyway» asks the reason.
8. **Who moves what, and when does an item stop moving?** Who plans: the list's `canChange` (a capability); the others
   see the board read-only, said once. What never moves — started, done, sent, locked by hand —: `rules.locked` (and
   the list's `lockedReason`), the same on the server.
9. **What does a move write, and who sees it?** The place (start, end or length, resource or crew) through the
   product's `rules.write`. Does the resource see it at once, or once published? Publication is the product's: a field
   a write clears, a work queue «Not published», an act «Publish the day», the person's own day showing only what was
   published. Notifications are the server's, after the write.
10. **What must be asked first?** A reason to move a started job, a field to fill: `rules.ask`.
11. **What does «Find a place» propose?** The earliest free place, the least travel, the least booked
    (`find.objectives`, or a function of the axis when the product's settings decide: no «Least travel» without
    addresses on a map), over a day, three days, a week (`find.periods`), among the resources the board shows, with the
    same rules, each with why, and what was left out and why («9 without Gas»). Without it there is no «Find a
    place»: the queue empties by dragging.
12. **Is a whole plan applied at once?** An automatic plan a pane proposes and applies in one call: `rules.writeMany`.
13. **What filters what?** The items (status, type, priority, the skill a job needs): the list's band, for the board
    and the queue alike. The board's rows (a team, «Free now», «Has the skill»): `axisFilters`, never the queue.
14. **What does it say at a glance, and what else does the planner do?** `summary` beside the period (the load, what
    is not published), the product's `acts` (Publish the day) and `panes` (a resource, a map, an automatic plan).

## The pattern: the rules once, on the server

1. **One function on the server judges a place.** It is the truth: `write` calls it, `writeMany` for each place,
   `find` for each candidate. It judges **in the contract's order** (`PlannerRules`; `judgePlace` in
   `kit/modes/planner/planner.ts`), the first refusal is the answer, the warnings add up in order:
   1. the row that does not move (the list's lock, then `locked`) → the end after the start → one more of a crew
      already on it («Already on it»);
   2. the kit's rules, for every resource the place would be on in turn (a crew moves together in time): one not on
      the axis («{0} is not on the board.») → one that takes nothing (`off`) → a band (an absence, a holiday: its
      `refuse`, else its `heading`) → the others it is busy with then (`overlap`) → outside its hours
      (`outsideHours`) → over the capacity of each day it touches (warns);
   3. then the product's resource rule (`dim`: a missing skill) for every resource in turn;
   4. then the product's place rules (`judge`: a window, the earliest start), once.
   A rule `dim` refuses never reaches `judge`: give each rule one place.
2. **The same words.** The kit's sentences are `KIT_WORDS` (`kit/modes/planner/planner.ts`): «{0} is already busy
   then: {1}», «Outside the working hours of {0}», «Over the day’s capacity of {0}: {1} of {2} h» (the apostrophe is
   ’). The server writes the same msgids with `_()`, so one entry of `it.po` says them both; or the product says its
   own in `rules.words` — functions of the kit's arguments and of what the server's sentence says more (the busy
   stretches, the place and the week judged, the day), each answering a sentence or a list of them (warnings in order;
   a refusal says the first) — and its server says those.
3. **The page repeats them.** `rules.dim(row, resource, axis)`: why a resource cannot take this row at all — its row
   dims and says so while the row is carried, a drop there is refused. A string refuses; `{ text, words?, soft? }`
   says the row's few words (`text`) and the server's whole sentence (`words`), refusing, or with `soft: true` only
   dimming and warning; `axis` holds the product's settings, so a rule made strict refuses and a loose one warns.
   `rules.judge(place, ctx)`: the rest, `{ refuse }` or `{ warnings }`, synchronous, on the data already read (the
   axis's `data` and resources, the items loader's values, `ctx.busy`, `ctx.sameDay`, `ctx.day`). Each returns the
   server's sentence.
4. **The same cases on both sides.** One JSON file of cases — the world (the resources with their hours, capacity and
   skills; the absences; the holidays; the items in place) and the places with the verdict expected (the refusal's
   words, the warnings in order) — read by a server test (`<app>/tests/test_<module>_rules.py`, the server's function)
   and by a Vitest (`frontend/tests/unit/<module>-rules.spec.ts`: the axis built as the server answers it,
   `judgePlace` with the list's own declaration, imported from its factory). A day inside a sentence is each side's own
   format: a placeholder in the file.
5. **`write` judges again** with the function, refuses with the first refusal (a `ValidationError` in its words: the
   item goes back on screen), writes, and answers the row as stored with `{ warnings }`, said after the write.

## The declaration

The kit's reference, visits in memory (`pages/kit/plannerDemo.ts`, live `/kit/planner`):

```ts
modes: [
  { kind: 'planner', resourceField: 'technician', startField: 'starts_on', endField: 'ends_on', durationField: 'minutes',
    resources: { method: METHODS.resources },                 // the axis for the window
    items: { method: METHODS.items },                          // what a row lacks as a field: the skills it needs
    rules: {
      write: { method: METHODS.write }, writeMany: { method: METHODS.writeMany },
      overlap: 'warn', outsideHours: 'warn',
      locked: (v) => (v.status === 'Done' ? __('Done: it no longer moves.') : null),
      dim: (v, person) => skillRefusal(person, valuesOf(v.skills)),   // who lacks the skill dims, says why
      judge: (place) => {                                              // what dim does not say: the «server»'s words
        const late = lateWarning(place.row.due_by, place.end)
        return late ? { warnings: [late] } : null
      },
    },
    find: { method: METHODS.find, periods: [7, 3, 1],
            objectives: [{ value: 'earliest', label: __('Earliest') }, { value: 'balanced', label: __('Least booked') }] },
    summary: (view) => [{ text: __('{0} visits planned', [planned(view)]) }, …],
    acts: [{ key: 'send', label: __('Send the week'), icon: 'lucide-send', shortcut: 'w', run: sendWeek }],
    step: 15, colourBy: ['kind', 'status'], queueGroups: { due: 'due_by' },
    axisFilters: [{ kind: 'group', label: __('Team') }, { kind: 'free' }, { kind: 'field', field: 'skills', label: __('Skill') }],
    panes: [
      { key: 'plan', label: __('Plan the queue'), icon: 'lucide-wand-sparkles', shortcut: 'p',
        component: () => import('./PlannerDemoPlanPane.vue') },
      { key: 'resource', label: __('Technician'), icon: 'lucide-user-round', opens: 'resource',
        component: () => import('./PlannerDemoPane.vue') },
    ] },
  { kind: 'table' },
  { kind: 'calendar', startField: 'starts_on', endField: 'ends_on', colourField: 'kind' },
],
```

(Trimmed: the demo's `judge` also repeats the skill, which its `dim` already refuses.) Its «server» (`writeVisit`) is
the pattern's function in memory, in the contract's order: read it before writing a server's. `memorySource({ methods })` answers the product's methods in memory, the act runner's included, so the
declaration is the one a server's list writes.

## The axis: the product's method

`resources: { method, args?, watch? }`: a read (`GET`, under `@require_capability`, a tool or `@not_a_tool` with why —
founding rules 3, 25) called with `start` and `end` (days: the window, whole weeks around the days on screen) and its
`args`, answering the axis (`PlannerAxis`, `kit/modes/planner/types.ts`):

```py
return {
    "groups": [{"id": "north", "name": _("North team")}],                     # in order
    "resources": [{
        "value": "anna", "label": "Anna Verdi", "group": "north", "image": None, "subtitle": _("Van 3"),
        "hours": {1: [[480, 720], [780, 1020]], 2: [[480, 720], [780, 1020]]},  # weekday (0 Sunday) → open minutes; None: any hour
        "capacity": 420,                                                     # minutes a day; None or 0: no limit
        "off": None,                                                         # words: it takes nothing now
        "skills": ["Gas"],                                                   # whatever dim, judge and the axis filters read
    }],
    "bands": [                                                               # in the product's words
        {"resource": "giulia", "start": "2026-12-16", "end": "2026-12-16", "label": _("Training"),
         "heading": _("Away: {0}").format(_("Training")), "refuse": _("Giulia is away Wed 16 Dec: Training"),
         "kind": "absence"},
        {"resource": None, "start": "2026-12-08", "end": "2026-12-08", "label": _("Immaculate Conception"), "kind": "holiday"},
    ],
    "busy": [{"resource": "anna", "start": "2026-12-14 09:00:00", "end": "2026-12-14 10:30:00",
              "name": "JOB-0042", "label": "Rossi Srl"}],                    # every item of the window
    "themes": {"job_type": {"Boiler": "red"}},                               # Colour by's colours
    "zone": "Europe/Rome",                                                   # where the hours are; default the site's
    "step": 15,                                                              # the product's settings' snap; default `step`
    "data": {},                                                              # what else judge reads: windows, settings
}
```

- A day's hours are open stretches in minutes from midnight; a weekday left out is a day off; no `hours` works at any
  hour. A band's Date covers its whole day (to the midnight after `end`), a Datetime is exact; `resource: None` is
  everybody's (a holiday); `heading` is what the row says while it lasts (default `label`), `refuse` what a refused
  place says (default `heading`); `kind` only how it is drawn.
- `busy` holds every item of the window, whatever the list's band keeps on screen, so an overlap, the capacity and
  «Free now» are judged on the whole day; without it the rows on screen only. The axis is a read under the person's
  permissions: an item they may not read is there as «Busy» — its resource and its time, a name of the server's own
  (`busy-3`), never its name, title or place.
- It is read once per window; again half a second after a write lands (and after its undo and redo), when the list's
  DocType changes (not for a row the change places outside the window), when a DocType in `watch` changes (the
  absences: `watch: ['Person Absence']`), and after a reconnection.

## Items, the queue and the two kinds of filter

- **The items** are the list's rows in the window, up to 5,000 (`PLANNER_CAP`; the list says when there are more),
  already filtered by the list's band. A crew's item is drawn on each of its resources and lit together.
- **`items: { method, args? }`**: what a row lacks as a field — a crew's child table, the skills a job needs, its notes —
  for the rows on screen, through the list's loader ([kit-lists.md › Rich cells' data](kit-lists.md#rich-cells-data-one-call-per-column)):
  called with `names` (JSON), it answers `{ [name]: { field: value } }`, and the planner reads those values as the
  row's own. A crew always comes from here (a child table is no list field); a row whose crew is still read waits.
- **The queue** holds the rows without a start (all of them, counted) and the rows of the window without a resource; a
  row with a start but no resource outside the window is not in it. On the left, folded to a strip with Q; a row is
  dragged onto the board, «Find a place», or Space «Schedule…». Its groups: `queueGroups: { due: 'due_by' }` (Overdue,
  Due today, This week, Later, No date, the soonest first) or `{ by: (row) => group, order? }`; without, one group in
  the list's order.
- **Two kinds of filter, one band.** The list's search, quick filters, «Filter» and queues filter the **items**, on the
  board and in the queue (the skills a job needs, kept as a line of names, filter by a whole name:
  [kit-lists.md › The address and the filters](kit-lists.md#the-address-and-the-filters)). `axisFilters` choose the **board's rows**: `{ kind: 'group', label? }` (a team), `{ kind:
  'free', label? }` (works now and has nothing on now), `{ kind: 'field', field, label }` (a resource's own value from
  the axis: its skills). They sit in the same band only while the planner shows, never touch the queue, and are kept
  in the address (`axis`).
- **Display** (the list's): row height, Colour by (`colourBy`, the first the default; a value takes the axis's
  `themes`, else its status word's colour, else the kit's palette), the legend, weekends, the whole day, focus mode
  (the app's menu closes); `weekends: false` hides the weekends the first time. `travelField` draws the travel before
  an item; `look(row, now)` gives an item the product's state by its shape (a draft dashed, a late one with a red edge,
  one done muted: `appearance`) and the words it says to a screen reader and in its card (`words`).

## Writing: one place, many, «Find a place»

- **One place** — a drag, the keys, «Reschedule…», a proposal taken — is judged (`judgePlace`), asked (`rules.ask`,
  a reason or a declared form), then written through the list's door with `rules.write`: `{ doctype, name, values,
  ...args, reason? }`, `values` only what changed (the start, the end or the length, the resource or the crew's table
  with the lead marked, the asked values). «Back to the queue» writes the start, the end and the resource empty (the
  length stays). The rest is the common contract: [kit-modes.md](kit-modes.md#views-that-move-things-one-contract).
- **Many** (`rules.writeMany`): «Apply all» of a pane's plan sends `{ places: [{ name, values }], ...args }` in one call
  through the act runner, all or none; one step of the page's undo, whose undo sends the places as they were; the list
  reads its rows again after. Places refused are left out and said; rows that ask something are taken one by one.
- **«Find a place»** (`find: { method, args?, objectives?, periods? }`, `objectives` a list or `(axis) => list`): a
  read called with `name`, `start` and `end` (the window, or `days` from the day on screen), `objective`, `axis` (the
  axis filters in force as JSON, `{"group":"North"}`: look among the resources shown), and — for a resource or a day —
  `resource` and `day`.
  It answers `{ proposals: [{ resource, start, end, crew?, label?, why?, name? }], left_out? }`: shown in order with
  their why, taken with a click (asked, judged, written). A drop on a resource's name or a day's cell takes the first
  free place there, only with `find`. The server judges every candidate with the pattern's function.

## The first row: summary, acts, panes, keys

- **`summary(view)`** → `[{ text, tone?, act? }]` beside the period: what matters at a glance (the load, «3 not
  published · Publish the day»); the kit adds when the board was last read. `view` (`PlannerView`): the rows, the
  queue and its count, the axis, the days, the window, now, the zone, `titleOf`, the row at hand (`row`: the one
  previewed, else the first chosen), the rows chosen (`chosen`) and the axis filters in force (`filters`).
- **`acts`**: `{ key, label, icon?, shortcut?, run(view), visible?(view), bar?: false, guide? }`, the product's acts on
  what the planner shows (Plan automatically, Publish the day); `bar: false` is a key only (the act is drawn in the
  preview or the list already); `visible` offers it only when it applies. Acts on rows the person chose are the list's
  selection acts, not these.
- **`panes`**: `{ key, label, icon, component, opens?: 'resource', shortcut?, visible?(view), guide? }`, a product's pane
  beside the board in place of the preview (a resource's week, a map, an automatic plan), kept in the address (`pane`).
  Its component takes `PlannerPaneProps` — the view, `resource`, `hovered` (the row under the pointer on the board),
  `light(names)`, `propose(proposals)` (draw them on the board), `take(row, proposal)`, `applyAll` — and emits
  `close`. `opens: 'resource'` opens it when a resource's name is clicked.
- **Guides** (decision 0039): `guides: { queue, board, period }` name the planner's parts, `guide` an act's, a pane's
  or a summary act's button.
- **The keys.** The planner's own (`PLANNER_KEYS`): T today, [ and ] the period, 1–4 the zooms, Q the queue, J and K
  the preview, the arrows, Esc, Space. A product's `shortcut` is one letter outside them, said in its tooltip; one on
  the planner's keys, or two sharing a letter, is a mistake of the declaration (`plannerProblems`, the console in
  development) and does nothing.

## The phone and the states

- **The phone** has its own form: on top «Day | To plan (n)», the two tabs of the page (`tab=queue` in the address);
  then the period bar (‹ ›, the day — a click opens the calendar —, Today at the end, the summary under it); then the
  day — a strip of the week that only picks a day, then each resource with its items in order and its load — or the
  queue, where «Find a place» opens the proposals in a sheet (without `find`, «Schedule…»). An item opens its record's
  page; nothing is dragged.
- **The states**: the list's (first use, no results with «Clear filters», error, loading — the board's skeleton —,
  read-only said once, offline refused in words); the axis's error with Retry; «Nobody to plan on» (no resource
  answered); «No resource matches these filters» with «Show all» (the axis filters); «Nothing left to plan.» (the
  queue); a window past 5,000 rows, said; «No free place in this period» with what was left out; a place refused, in
  the product's words; an item where the rules would now refuse or warn: a ⚠ with the words (red when refused), never
  stopping anything.

## Performance, and what goes stale

- The window is whole weeks, up to 5,000 rows; the rows are virtual; the axis is read once per window, the items
  loader once for the rows on screen.
- `dim` and `judge` run for every place a gesture passes over: synchronous, on data already read, never a call.
- Every placed item on the days shown is judged where it is (the ⚠) and kept: judged again only where something
  changed — the row, or a resource it is on (its entry in the axis, its absences, what it is busy with); a move judges
  again the two resources it touches; the clock never.
- So these stay as they were until the next reading: a `judge` that reads `ctx.now` (read when it judges), or the
  data of other rows and resources (`ctx.busy[].row`, `ctx.resourceOf`), and absences or resources changed in a
  DocType missing from `resources.watch`. Name there every DocType the axis reads.

## What not to do

- Rules only in the page ([kit-modes.md › the contract](kit-modes.md#views-that-move-things-one-contract), 8).
- Two sentences for one rule (the page's and the server's): one msgid, or `rules.words`.
- A `judge` that calls the server, or reads what the axis and the loader did not give.
- An axis filter on the items, or an item filter on the board's rows only (a team is an axis filter).
- A product's DocType of people's absences (npm2_core's `Person Absence`), or a hand-made «may they work» check
  (`readiness()`).
- A header, filters, counters or an undo of the planner's own: the list's band, queues, preview and the page's undo.
- A shortcut on the planner's own keys; a write that skips `rules.write` (a pane calling `set_value`): a pane writes
  through `take` and `applyAll`, an act through `postAct`.
- `ResourceTimeline` mounted by hand for records of a list.

## The references

- **The kit's**: visits in memory — `pages/kit/plannerDemo.ts` (the declaration, the «server» `writeVisit` in the
  contract's order, «Find a place» with its objectives, a plan written all at once), its panes
  `pages/kit/PlannerDemoPane.vue` and `PlannerDemoPlanPane.vue`; live `/kit/planner`; `tests/unit/planner-demo.spec.ts`
  (the «server» refuses in the judge's words), `planner.spec.ts` (the rules, pure), `planner-mode.spec.ts`.
- **A product's**: the dispatch example, the list Jobs ([decision 0077](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0077-le-viste-della-lista.md)
  §6; [docs/DISPATCH.md](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/DISPATCH.md)): views Planner · List · Calendar, opening on the Planner on a
  computer and a phone; a crew in a child table read by `items`; an axis of teams, technicians with their weeks,
  capacity and skills, their absences and holidays in the server's sentences, and every job of the window as `busy`
  (the example keeps its own `Boilerplate Absence`, which predates npm2_core's `Person Absence`: it reads both — the
  person's in the registry for a technician who is one — and watches its own; a new product reads `Person Absence`
  only, founding rule 23; a job the person may not read is «Busy»);
  `write`, `writeMany` and `find` (Earliest, Least travel only where addresses are on a map, Balanced; over 1, 3, 7,
  14 days) on its server, whose one function judges every place (`judge_place`, `boilerplate/dispatch.py`); its page's
  `rules` saying the same words (`pages/dispatch/rules.ts`), tried on the same cases on both sides
  (`boilerplate/tests/dispatch_rules_cases.json`, read by `test_dispatch_rules.py` and
  `frontend/tests/unit/dispatch-rules.spec.ts`); its queues All, Late, Not published, In progress; its panes the
  automatic plan, the map and the technician; a technician's own day a page of its own. Its declaration:
  `pages/dispatch/list.ts`.

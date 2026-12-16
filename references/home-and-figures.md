# Entry pages and figures: Home, a section's home, reports, dashboards

Paths, pieces, live pages and decisions are NPM2's boilerplate's ([npm2-frappe-boilerplate](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate)).

Decisions [0052](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0052-report-e-cruscotti.md)
(reports and dashboards), [0062](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0062-il-guscio-del-prodotto.md)
(Home) and [0065](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0065-il-livello-0.md)
(a section's home, the reports in a section). Read this page before you give a section a home, add a part to Home, put a
figure anywhere, or declare a report or a dashboard. It says which piece, where it goes, what goes in it and what it
says. The pieces' props are in [kit-display.md](kit-display.md); the server's declarations in `docs/REPORT.md`.

**Contents**
- [1. Where each thing goes](#1-where-each-thing-goes)
- [2. Which figures earn a place](#2-which-figures-earn-a-place)
- [3. A section's home](#3-a-sections-home)
- [4. Home](#4-home)
- [5. A report](#5-a-report)
- [6. A dashboard](#6-a-dashboard)
- [7. Where the numbers come from](#7-where-the-numbers-come-from)
- [8. The words](#8-the-words)
- [9. Before you hand it over](#9-before-you-hand-it-over)

## 1. Where each thing goes

Start from the person's question, never from «the module needs a dashboard».

| The person asks | It goes | Piece |
|---|---|---|
| «What must I do now?» (assigned to me, overdue, expiring, waiting for me) | **Home**, across modules | `AssignedToYou`, the module's part from its `door.ts` |
| the same, inside one module | **the section's home**, `#work` | `SectionHome` + the same door part |
| «What do I do first in this list?» | **the list's queue tabs**, only on a worklist | each queue's count on its tab ([page-types.md › Worklist](page-types.md#worklist)) |
| «How much is in this list?» | **the list's footer** | a column's `aggregate: 'sum'` (the list asks the server for the whole filtered set) |
| «How is this one record doing?» | **the record's page** | `evidence` (≤ 2), `#hero`, `Meter` |
| «How are we doing this month, against the last?» (an owner, a manager, weekly) | **a dashboard** the module declares, in Company › Reports | `Dashboard` in `analytics.py` → `DashboardView` |
| «By what? Which customer, which month, which technician?» | **a report** the module declares, in Company › Reports | `Report` in `analytics.py` → `/analytics/<key>` |
| «Send me these numbers every Monday» | a **saved report** with «Send its figures» | nothing to build: the person saves it from the report |
| «How is everything going, across modules?» | Company › Reports (the one cross-module place) and Home | nothing new |

**Never:**
- A dashboard as a section's first page, or as a menu entry of its own. It lives in Reports, and in the section's
  «Reports» group with `in_section=True`.
- Figures above a list report, or figures that repeat a worklist's queues ([page-types.md › Worklist](page-types.md#worklist)).
- A `KpiStrip` of a section's home's own.
- A second overview page beside Home. In a product the overview page ([page-types.md](page-types.md)) is Home; another
  one only when NPM2 asks for it.
- A figure computed in the browser over loaded rows, written by hand, or seeded.
- A figure that opens nothing.

**Unasked is out.** A product gets no dashboard, report or section home that the request or the agreed plan does not
name ([structure.md](structure.md#do-what-is-asked)). Propose them in the plan's closing list, with the question
each one answers.

## 2. Which figures earn a place

A figure is on screen only when **all four** hold:

1. **Someone acts on it or decides on it.** Name the role and the act («the dispatcher gives the unassigned jobs a
   technician»). A number nobody acts on is noise, however true.
2. **It has a yardstick**: the period before (`compare`), a limit (`tone` red or amber), or zero as the goal (work
   waiting). A bare total with none of these says nothing.
3. **It opens its records.** A figure has its `to` (on Home or a section's home, often a list's queue: `query: { view }`),
   a report its `list_route`, and it counts exactly what it opens: the tile and the queue read the same conditions
   ([kit-display.md](kit-display.md#kpistrip)).
4. **The server computes it** from a declared report, with the reader's row rules (decision 0052).

The kinds that work:

| Kind | Question | Example | Measure | Where |
|---|---|---|---|---|
| Work waiting: a count now, no period | how much is on my plate | Overdue 3 · To approve 5 · Without a technician 2 | `count` with the queue's `conditions`; `tone` past a limit | the worklist's queue tabs, Home, section's home |
| Flow over a period | how much came in or went out | Jobs closed this week | `count`, `compare: 'previous'` | dashboard |
| Money over a period | how much we invoiced | Invoiced this month | `sum`, `kind: 'currency'` | dashboard, report |
| Time over a period | how much work | Hours this month | `sum`, `kind: 'hours'` or `'minutes'` | dashboard, report |
| Average | how big, how long, each | Average invoice | `avg` (the server's mean of the rows, never a mean of means) | dashboard |
| A ratio | how much per unit | Invoiced per hour | two server sums divided on the page | dashboard |
| Worse when it grows | are we slipping | Days late · Complaints | `good_when="down"` | dashboard, report |

The kinds that never earn a place:
- **Totals that only grow** («Customers: 1,284», «Documents ever»). Nobody acts on them.
- **The count of the list they sit on.** The list says it.
- **One figure twice**, in two places with two filters that disagree.
- **A percentage on a tiny base** (2 of 3 = 67 %): show the two counts.
- **A score or index** the person cannot trace back to rows.
- **A target nobody set.** A `tone` threshold comes from the request or a declared `Setting`, never from the agent's taste.

**How many.** A worklist strip: 2–4 figures. A dashboard: 2–4 tiles and 2–4 parts. A part on Home or on a section's
home: one, of 2–4 figures. `KpiStrip` takes up to 6; more than four is a page nobody reads.

**Period and yardstick follow the rhythm of the work:**
- daily work: `this_week` against `last_week`, or today on a worklist with no period at all;
- money and output: `this_month` against `previous`;
- the year's trend: `this_year` against `last_year`.

Calendar periods end today, so the comparison is fair (the first 9 days against the first 9 days). Add a `trend` (the
sparkline) only when the shape of the trend is the point.

## 3. A section's home

The page a module may give its menu section: the section's name and its rail icon open it. It is **Home narrowed to the
module**, never a dashboard (0065 §5). One at most per section, and it is not an entry, so it is not counted among the section's entries (decision 0085).

### When a section gets one

Give one when the module has **work waiting for people that is spread across its entries**: assigned, overdue,
expiring, to approve, without an owner. Without a home the person opens three lists to find it. Typical: a module with
two or more entries that already gives Home a part, or has first steps of its own.

Leave the section without one when:
- **The section has one entry.** The click opens the main screen, which is the module's home.
- **The module's work is one worklist.** The worklist is where the day starts; open it.
- **It would only show «Assigned to you» and «Opened last».** That is Home again. The boilerplate's
  `DispatchHome` is that bare frame, kept as a sample; a product's home has at least one `#work` part.
- **The wish is «a page with the module's numbers».** That is a dashboard, in Reports (§6).

### What goes in, top to bottom (the kit fixes the order)

1. **Assigned to you**, on the module's DocTypes. The kit draws it; with nothing it says one quiet line.
2. **`#work`**: what waits in the module, most urgent first. One short list per kind of waiting (overdue, expiring, to
   approve): five rows, then «And N more.» (the whole list is the module's page, in the menu beside it); each row opens
   its record; with nothing waiting it is not drawn. It is the same component the module gives Home through
   `pages/<key>/door.ts`, so Home and the section never disagree.
3. **The module's first steps**, while they last (`<app>/<key>/guides.py`). The kit draws them.
4. **`#figures`**, only when the module gives Home a figures part: the same part (§4), never new figures.
5. **`#recent`**: «Opened last», the module's records opened in this browser (the one store of recents, which ⌘K's
   «Recent» reads too: `kit/navigation/recents.ts`). Replace it only with a better «where I was» (the drafts the person
   is writing).

### What never goes in

- A strip, a chart, a pivot or a dashboard.
- A grid of links to the section's entries: the menu is beside it.
- A greeting, a description of the module, tips, news.
- A list of all the module's records: that is the main screen.
- Buttons in its header: the kit gives it none, and creating happens on the lists.
- Empty boxes: a part with nothing to say says one quiet line, when its silence is news («Nothing is assigned to you.»),
  or is not drawn.

### Wiring it

```ts
// frontend/src/router/routes.ts — no `nav`: the section's name and icon open it
{ path: '/<key>/home', name: '<Key>Home', component: () => import('@/pages/<key>/<Key>Home.vue'),
  meta: { title: '<Section label>', access: '<key>.read', module: '<key>', sectionHome: true } },
```

```vue
<!-- pages/<key>/<Key>Home.vue -->
<SectionHome module="<key>">
  <template #work="{ phone }"><WaitingForParts :phone="phone" /></template>
</SectionHome>
```

`WaitingForParts` is exported by `pages/<key>/door.ts` and reads the module's API: a short `DataTable` (`defineList` with `rows: 'page'`),
the way `pages/qualifications/ExpiringSoon.vue` does it. Guard: `frontend/tests/unit/shell-menu.spec.ts`. On the phone a section's
home has no entry yet: the parts must be on Home too, or the phone never sees them.

## 4. Home

Home is the person's work by role, never a welcome page (0062). From the top:
- what is assigned to them;
- each module's waiting work;
- their first steps while they last;
- each module's figures part, if any;
- each module's recent things, if any.

**What a module adds.**
- At most one part for its waiting work (`ExpiringSoon` is the model).
- At most one figures part: a `KpiStrip` from `useReportTiles` with 2–4 figures of kind «work waiting» or the one
  headline money or output figure its main role decides on.
- Each part is exported by `pages/<key>/door.ts` and placed in `Home.vue` between `module:<key>` markers, shown with
  `moduleOn('<key>') && can('<capability>')` so a person who may not read it never sees an empty box.

**Never on Home:** a «Go to» grid that repeats the menu, charts, a dashboard, a greeting.

## 5. A report

A report is the **source**: every figure a strip, a dashboard or Reports shows is a measure of a report the module
declares in `<app>/<key>/analytics.py` (`REPORTS`). A module that shows no figures declares none.

**When a module gets one:** when its figures are needed somewhere (a strip, a dashboard, a Home part), or when people ask
«by what?» of its records (by customer, by month, by technician). Do not add one «so the module has analytics».

| Field | What to put |
|---|---|
| `key` | `<module>.<name>`: `sales.revenue`, `dispatch.jobs` |
| `label` | what is measured, a noun: «Revenue», «Jobs», «Hours worked» |
| `description` | one sentence, what and by what: «What was invoiced, by service, technician, customer and month.» Reports shows it under the name |
| `doctype`, `capability` | the module's DocType; the resource's `read`, so a figure never shows more than the rows the person may read |
| `date_field` | the date the question is about: posting date for money, planned start for planned work, closing date for work done. One per report: two dates that matter make two reports |
| `dimensions` | the «by» the people say, 3–6, the date first with its `bucket`; a `label` only when the field's label is not the person's word |
| `measures` | each figure the people read: `count` first, then sums and averages; `kind` (`currency`, `hours`, `minutes`); `good_when="down"` where less is better |
| `filters` | the fields people narrow on besides the dimensions |
| `list_route` | always, when the DocType has a list: without it a figure opens nothing |
| `default` | what opens first: rows the date, at most one split of ≤ 6 values in `columns`, one measure, the period of the work's rhythm, `chart: 'bar'` |
| `in_section` | only for the report the module's people open every week; every report is in Reports anyway |

Example: `boilerplate/sales/analytics.py` (a report and a dashboard); `boilerplate/examples/dispatch_analytics.py`
(a report in its section).

## 6. A dashboard

**When:** a named role reads the module's figures regularly to decide (the owner on Monday, the manager at month's end),
and one report's page does not answer at a glance. Not by default for every module. Not for people who work through
items: they need a worklist. Never as a section's home.

**Its anatomy, top to bottom:**
1. **Tiles** (`Tile`), 2–4: the headline answers, each a measure over a period against a yardstick (§2). The first is
   the figure the role is there for.
2. **The first part**, `wide=True`: how the main figure moves over time (`bar` per month, split by at most one field).
3. **Splits and rankings**, 1–3 parts: how it divides (`donut`), who or what leads (`table` with `limit: 8` and
   `compare`).
4. **`filters`**, 0–3: fields that are in every report the dashboard reads. The page's bar applies them, with the period,
   to every tile and part at once.

People with `analytics.share` put saved reports on it, so the module does not foresee every question.

| The question | `Part` | Its query |
|---|---|---|
| how does it move over time | `chart='bar'` (`'line'` for a long continuous series) | `rows`: the date, `bucket`; `columns`: ≤ 6 values |
| how is it split | `chart='donut'` | `rows`: a field with few values (≤ 6; more → `table`) |
| who or what leads | `chart='table'` | `rows`: a field, `limit: 8`, `compare` |
| when in the week or day | `chart='heatmap'` | `rows` and `columns` |
| two figures for each row | `chart='table'` | `measures: [two]` |

Colours never speak alone: the kit puts the arrow and the sign on every change; a split that a chart tells only by
colour also gets its `table` part.

## 7. Where the numbers come from

- **Always the module's records**, through a declared report. Never figures written in the page, a «statistics»
  DocType updated by hooks, or sums of the rows a page loaded.
- **A figure needs a field.** If «Days late» is wanted and the record has no such value, add the field and compute it in
  the controller on save. Lists, filters and reports then read the same number.
- **What the engine cannot compute** (a stock on a date, a running balance) is never a hand-written report: it becomes a
  declared measure with its function on the server, added to the engine upstream for every product (AGENTS.md rule 13).
  Ask NPM2 first.
- **A new company has no records.** Tiles show 0 or «—», parts their empty state: the kit draws it; never hide it or
  fake it.
- **Demo data** comes from `<app>/demo.py` (`world()`): records over enough months for the comparisons to say
  something. The boilerplate's sample: `bench execute boilerplate.sales.demo.seed`.
- **Check** the module's report with a test like `boilerplate/tests/test_analytics.py`: a member sees only their own rows
  summed; a module switched off shows nothing.

## 8. The words

Every word with its Italian in `locale/it.po` (`_lt()` on the server, `__()` on the page).

| Thing | Write | Never |
|---|---|---|
| A report's label | what is measured, a noun: «Revenue», «Jobs» | «Report», «Analysis of …», «Stats» |
| A report's description | one sentence: what, by what | how to use it, the module's name |
| A measure's label | the figure's noun beside a number: «Invoiced», «Invoices», «Hours planned», «Days late» | «Sum of grand_total», «Count» |
| A tile's label | the figure and its period: «Invoiced this month», «Hours this month» | «KPI 1», «MTD», any abbreviation |
| A part's label | the figure, the step, the split: «Invoiced per month, by service»; a ranking: «Customers this year» | «Chart», «Breakdown», «Trend» alone |
| A dashboard's label | the area: «Sales» (Reports already writes «Dashboard» beside it) | «Sales dashboard», «Overview» |
| A dashboard's description | one sentence of what it shows: «This month against the month before, the year by service and who invoiced most.» | marketing |
| A section's home's title | the section's label (the default) | «Dashboard», «Overview of …», «Welcome» |
| A part's heading on Home or a section's home | what the rows are: «Expiring soon», «To approve», «Waiting for parts» | «Alerts», «Widgets», «Notifications» |
| A figure that opens a worklist's queue (Home, a section's home) | the queue it opens: «Overdue», «Today», «Without a technician» | a different word from the queue's |
| A quiet line | a whole sentence: «Nothing is assigned to you.» | «No data», «Empty», «N/A» |
| A comparison's caption | nothing: the kit writes it («vs the month before») | a hand-written one |

## 9. Before you hand it over

- [ ] Each figure: the role who acts on it, its yardstick, the queue or list it opens, the declared report it reads (§2).
- [ ] A section's home: a reason from §3, at least one `#work` part shared with Home, no strip of its own, no links grid,
  no `nav`.
- [ ] A report: `description`, `list_route`, nouns for labels, `in_section` only if opened every week.
- [ ] A dashboard: named in the request or the plan; 2–4 tiles; each part one question; `filters` present in every
  report it reads.
- [ ] Every label and description has its Italian.
- [ ] Opened at 1440 and 390, on an empty company and on demo data; a person without the capability sees no empty box.

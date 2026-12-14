# The kit in depth: showing things, feedback and the shell

Paths, pieces, live pages and decisions are NPM2's boilerplate's ([npm2-frappe-boilerplate](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate)).

**Contents**
- [Index](#index)
- [Following the steps of a process](#following-the-steps-of-a-process)
- [Checking whether something is in order](#checking-whether-something-is-in-order)
- [Reading one figure](#reading-one-figure)
- [Reading figures the server computed](#reading-figures-the-server-computed)
- [Adding up rows already in memory](#adding-up-rows-already-in-memory)
- [Seeing the next days](#seeing-the-next-days)
- [Values: dates, numbers, money](#values-dates-numbers-money)
- [One colour per theme](#one-colour-per-theme)
- [Seeing who someone is](#seeing-who-someone-is)
- [Reading a status or a level](#reading-a-status-or-a-level)
- [Reading what happened and what changed](#reading-what-happened-and-what-changed)
- [Reading and copying technical values](#reading-and-copying-technical-values)
- [Looking at pictures and files](#looking-at-pictures-and-files)
- [Timing work](#timing-work)
- [Reading a notice for everyone](#reading-a-notice-for-everyone)
- [Waiting, finding nothing, meeting an error](#waiting-finding-nothing-meeting-an-error)
- [Acting: main act, menus, shortcuts, windows from code](#acting-main-act-menus-shortcuts-windows-from-code)
- [Arranging the page](#arranging-the-page)
- [Finding anything: the command palette's model](#finding-anything-the-command-palettes-model)
- [Learning the product](#learning-the-product)
- [Opening a section](#opening-a-section)
- [Seeing the brand](#seeing-the-brand)
- [Internal files](#internal-files)

The pieces of `@/kit` that **show** something (`kit/display`, `kit/reports`, `kit/activity`,
`kit/brand`), that **answer** the person (`kit/feedback`) or that **hold the page together** (`kit/layout`,
`kit/navigation`, `kit/mobile`, `kit/guides`); also `DayStrip` and `LevelBadge`. Design first, then
find the piece in [kit-map.md](kit-map.md) (founding rule 31); this file says how to use it. Where it and `frontend/src/kit/` differ, the code wins.

Elsewhere: frappe-ui's `Badge`, `Avatar`, `Progress`, `Alert` in [display.md](display.md); shells, sidebar, `Tabs`,
`useKeyboardShortcut` in [navigation.md](navigation.md); `Dialog`, `Dropdown`, `BottomSheet`, toasts in
[overlays.md](overlays.md); frappe-ui charts in [charts.md](charts.md); declaring a guide in [guides.md](guides.md); the
brand engine in [brand.md](brand.md); a record page's body parts in [kit-record.md](kit-record.md).

**Shared by every piece here**

- Import from `@/kit`. `CodeBlock`, `QrCode` and `CommentComposer` are async in the barrel; import the file
  (`@/kit/display/CodeBlock.vue`) to have one at once. Pieces «by path» say so.
- Words you pass are already translated (`__('…')`). Numbers and dates go through `kit/format.ts` / `kit/time.ts`, in a
  named style ([Values: dates, numbers, money](#values-dates-numbers-money)).
- A status, a level, a person and an empty value are drawn by `ValueFace` and `EmptyValue`, whoever shows them; their
  colours, wherever they are not a `Badge`, are `toneClasses(theme, variant)` ([one colour per theme](#one-colour-per-theme)).
- **Must:** a `lucide-*` class you pass is written literally in your source; one built at run time gets no CSS (blank icon).
- «Phone» is `useIsMobile()` (under 640 px). `ConditionGrid` and `ValidityBars` lay out by their own width.
- Colour never stands alone: each status, level and tone also has its word or icon, for screen readers too.
- **Live:** unless a section says otherwise, the piece is shown under its own name on `/boilerplate/kit/display`.

## Index

Sections: [steps](#following-the-steps-of-a-process) ·
[in order](#checking-whether-something-is-in-order) · [one figure](#reading-one-figure) ·
[reports](#reading-figures-the-server-computed) · [pivot](#adding-up-rows-already-in-memory) ·
[next days](#seeing-the-next-days) · [people](#seeing-who-someone-is) · [status](#reading-a-status-or-a-level) ·
[history](#reading-what-happened-and-what-changed) · [technical values](#reading-and-copying-technical-values) ·
[pictures](#looking-at-pictures-and-files) · [timing](#timing-work) · [notices](#reading-a-notice-for-everyone) ·
[states](#waiting-finding-nothing-meeting-an-error) · [acts](#acting-main-act-menus-shortcuts-windows-from-code) ·
[layout](#arranging-the-page) · [palette](#finding-anything-the-command-palettes-model) ·
[learning](#learning-the-product) · [brand](#seeing-the-brand).

## Following the steps of a process

### `Timeline`

Events in order, each with time, title, description and a marker by meaning. Founding rule 31: a process's steps are
this piece, never hand-drawn boxes.

```vue
<Timeline :events="steps" current="approve" :label="__('Approval route')" />
```

Props: `events` (required), `current` (index or `id`, for events without `status`: before done, after upcoming),
`orientation` (`vertical` · `horizontal`), `alternate` (desktop vertical: alternate sides), `label`, `timeFormat`
(`Intl.DateTimeFormatOptions`; default day, short month, year or time). `TimelineEvent`: `id`, `title` (required),
`description`, `time` (Frappe date/datetime or `Date`), `timeText` (words instead), `status` (`done` · `current` ·
`upcoming` · `error`; wins over `current`), `icon`, `avatar` (`{ label, image? }`), `route` (title a link), `slot`.

Done green tick, current blue dot, upcoming hollow gray, error red cross, each said in words; no `status` and no
`current`: all done. **Slots** (`{ event, index, status }`): `content`, `marker`, `title`, `description`, `time`,
`extra`; bare names apply to every event, `<slot>-extra` only to the event with that `slot`. **Phone:** vertical.
**Gotchas:** `alternate` with `horizontal` does nothing; `current` must equal `id` exactly (`'3'` ≠ `3`).
`timelineStatuses(events, current)` gives the statuses as drawn («3 of 5 done»).

### `Stepper`

Where the person is in steps **they** walk (a wizard). `FormWizard` draws it.

```vue
<Stepper v-model="step" :steps="steps" clickable :compact="isMobile" @select="tryGo" />
```

Props: `steps` (required; `{ label, description?, icon?, state?, disabled? }`), `v-model` (0), `clickable` (passed steps
become buttons), `orientation` (`horizontal` · `vertical`), `linear` (true: a step ahead opens only when all before are
done or skipped), `compact` (the phone's «Step 2 of 4» with a bar; not automatic), `label` («Steps»). `state`: `done`,
`current`, `upcoming`, `error`, `skipped`, `loading`. **Event** `select(index)`: with a listener the stepper only asks
and the page moves `v-model`. Arrows, Home, End move among step buttons.

## Checking whether something is in order

Decision [0046](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0046-condizioni-di-una-cosa.md). House style: one record's conditions are
`ConditionGrid` (not a hand-made table of ticks, not `DataTable`); dates running out are `ValidityBars`.

### `ConditionGrid`

The conditions of **one** record: things in columns (methods), conditions in rows (certificate, authorisation), a mark
and words where they cross, and what puts it right.

```vue
<ConditionGrid :columns="[{ key: 'UT', label: 'UT' }, { key: 'MT', label: 'MT' }]" :rows="rows" :toggle="write" :label="__('What they may do')" />
```
```ts
const rows: ConditionRow[] = [{ key: 'cert', label: __('Certificate'), cells: { UT: { tone: 'green', words: '20/04/2031' },
  MT: { tone: 'red', words: __('Ran out'), act: { label: __('Renew the MT certificate…'), run: renew } } } }]
```

Props: `columns` (required; `{ key, label, sublabel? }`), `rows` (required; `{ key, label, hint?, cells?, cell? }`,
`cell` spans every thing), `result` (a last row of badges), `label` (required), `toggle` (`(row, column, next) =>
Promise<boolean>`; `false` or a throw puts the tick back, with a toast), `initial` (the thing a phone shows first;
default the worst). Cell: `tone` (`green` ✓, `amber` !, `red` ✕, `gray` – a «no» that stops nothing, `null` not
asked), `words`, `detail`, `act` (`{ label, short?, run }`), `who`, `tick` (`{ on, locked? }`). Red and amber are tinted.

**Phone, or under 176 + 128 px per thing:** one thing at a time, chosen with buttons carrying its mark; desktop is a
`<table>` with sticky header and first column. **Gotchas:** without `toggle` a tick does nothing; a missing key is an
empty cell. Helpers `cellAt`, `firstColumn` (the worst thing), `notInOrder` (red + amber count, for a tab title).

### `ValidityBars`

When the documents that let a record work run out: a bar each from start to end on an axis of years, today dashed. Not
a plan of work (the list's timeline mode).

```vue
<ValidityBars :spans="[{ key: 'mt', label: __('MT certificate'), start: '2021-10-24', end: '2026-10-23', tone: 'red',
  extend: { to: '2027-04-23', words: __('Grace until 23/04/2027') } }]" :label="__('When what runs out')" />
```

Props: `spans` (required; `{ key, label, start, end, tone?, words?, extend? }`, Frappe dates), `label` (required),
`today` (today in the site's zone). `tone`: `green` (default, in order, **drawn gray**), `gray` (ended long ago),
`amber` (runs out soon), `red` (ran out). `extend.to`: a hatched amber stretch where it still holds with a limit.
`words`: the end column (default the date, «Ran out on …», «Runs out on …»). Long names are cut, full name as `title`.
**Under 560 px of room:** words under the name. **Gotchas:** give `amber`/`red` yourself (not computed from dates); an
unreadable date draws nothing for that bar. Helper `validityAxis(spans, today?, dense?)`.

Also, in short:

- `placeSpan(span: ValiditySpan, axis)` → `{ left, width, extendLeft, extendWidth, end, before, after }` (0–100) — where a span sits on `validityAxis`'s axis.

## Reading one figure

**Shared by the meters** (`meter.ts`): the percent of `value` between `min` and `max` gives a level (`normal`,
`warning`, `danger`) with colour, icon and words. Default more is worse: amber from 90 %, red past 100 %
(`DEFAULT_THRESHOLDS`). `thresholds: { invert: true }`: less is worse (toner, stock), amber ≤ 20 %, red < 10 %. `theme`
is the normal colour (`gray`, or `blue`/`green` for progress). `format`: `Intl.NumberFormatOptions` or `(v) => string`.
`tone: 'progress'` (Meter, ProgressRing): more is better, never amber, `thresholds` ignored. Guidance: `limit` for a
budget or quota, `progress` for work done; a rate bad when low keeps `limit` with `{ invert: true, warning: 90,
danger: 80 }`. Helpers: `meterLevel`, `meterPercent` (not clamped), `meterParts`, `roundToTotal(values, target = 100)`
(shares that add up), `METER_COLORS`.

### `Meter`

A value against its total, numbers beside the bar: «45 of 60 h · 75 %», «12 over».

```vue
<Meter :value="job.logged" :max="job.budget" :label="__('Hours on the job')" :format="{ style: 'unit', unit: 'hour' }" />
<Meter :value="toner" :max="100" :label="__('Toner')" :thresholds="{ invert: true }" hide-percent :value-text="__('{0} pages left', [pages])" />
```

| Prop | Default | What |
|---|---|---|
| `value`, `max` | required | null is 0 |
| `min` | 0 | |
| `label` | | above the bar; accessible name |
| `format`, `thresholds`, `tone`, `theme` | one decimal, 90/100, `limit`, `gray` | see above |
| `size` | `md` | `sm`/`md`/`lg`: 4, 6, 10 px |
| `valueText` | «45 of 60» | |
| `hidePercent` | false | |

**Slot** `label` (only when `label` is set). Past the total a notch marks it and «N over» shows. `role="meter"` with
`aria-valuetext` in words.

### `MeterGroup`

Parts of a whole on one bar with a legend (value and share, rounded to add up). With `total`, the free part shows.

```vue
<MeterGroup :parts="parts" :total="50" :label="__('Storage')" :format="{ style: 'unit', unit: 'gigabyte' }" />
```

Props: `parts` (required; `{ label, value, color? }`, colours from `METER_COLORS` by order), `total` (sum of parts),
`label` (heading with «27 of 50»), `format`, `restLabel` («Free»; `''` hides it), `size` (`lg`), `legend` (true).
**Slot** `label`. Past `total`: «N over» in red. **Gotcha:** over ten parts repeat colours; group small ones as «Other».

### `ProgressRing`

A share as a ring, the percent in the middle: a card's corner, a checklist.

```vue
<ProgressRing :value="done" :max="total" :label="__('Set up')" show-amount size="lg" theme="green" tone="progress" />
```

Props: `value` (required), `max` (100), `min` (0), `label`, `showAmount` («3 of 5», false), `hidePercent` (`sm` only),
`format`, `thresholds`, `theme`, `tone` as `Meter`, `size` (`sm | md | lg` = md: 32, 48, 72 px; `sm` writes the percent
beside). **Slot** default `{ percent, level }`. Past 100 % the ring stays full.

### `Gauge`

One reading with a safe range on a half circle; warning and danger zones marked, the arc in the zone's colour.

```vue
<Gauge :value="cash" :max="limit" :label="__('Cash against limit')" :thresholds="{ warning: 75, danger: 95 }" />
```

Props `value`, `max`, `min`, `label`, `format`, `thresholds`, `theme` as `Meter`; `width` (160), `zones` (true).
**Slot** default `{ value, percent, level }`. **Gotchas:** past `max` only the number tells; inverted zones sit low.

### `Sparkline`

A small chart without axes in a cell or a card; null is a gap. In a list declare the cell kind `sparkline`; on a KPI use
`Kpi.sparkline` (guidance: only when the trend is the point).

```vue
<Sparkline :data="weeks" type="bar" :reference="15" show-min-max fluid :label="__('Orders, last 12 weeks')" />
```

Props: `data` (required, oldest first), `type` (`line` · `area` · `bar`), `width`/`height` (96/24 px), `fluid`,
`theme` (`blue` · `gray` · `green` · `red` · `amber` · `violet`), `showLast` (true), `showMinMax`, `showValue`,
`reference` (dashed target), `label` («Trend»), `format`. `role="img"` described in a sentence. **Gotcha:** red and
green say nothing alone: put the meaning in words.

## Reading figures the server computed

Decision [0052](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0052-report-e-cruscotti.md), `docs/REPORT.md`. **Must:** a module declares
its reports on the server, which groups and adds up with the person's row rules; the browser never sums records.
Methods: `api.analytics.run_report` (`useReport`), `.tiles` (`useReportTiles`), `.get_dashboard_data` (`DashboardView`);
a list's footer totals are its columns' `aggregate` (the list asks the server itself). A date key is a bucket (`2026-03`, a week's Monday, `2026-Q1`); `''` is «Not set»;
`OTHERS` (`'__others__'`) is the rest summed (no drill-down).

### `useReport`

One declared report run on the server, kept fresh while its query changes; draw it with `ReportTable` / `ReportChart`.

```ts
const report = useReport('sales.revenue', () => ({ rows: 'posting_date', bucket: 'month', columns: 'service',
  measures: ['revenue'], conditions: ['status:is:Paid'], period: period.value, compare: 'last_year' }))
```

Returns `{ result, loading, error, refresh() }`. `ReportQuery`: `rows`, `columns`, `bucket` (`day`…`year`), `measures`,
`conditions` (`field:op:value`), `period` (a `PERIODS` preset or `{ from, to }`), `compare` (`previous | last_week |
last_year`), `limit`, `sort` (`value | label`). The last answer stays while the next comes; a change asks once after
150 ms; stale answers are dropped; `error` is the server's sentence (`ErrorState` with `retry: report.refresh`).
**Gotchas:** a `null` key never asks and `loading` stays false (draw the skeleton on `!result`). **Live:**
`pages/analytics/ReportPage.vue`.

### `ReportTable`

A server report as its table (`PivotTable` over `toPivot`): site formats, each figure a link to the list filtered on it;
with a comparison and no columns, the figure before and the change.

```vue
<ReportTable v-if="report.result.value" :result="report.result.value" measure="hours" v-model:sort="sort" />
```

Props: `result` (required; no loading state: mount after the first answer), `measure`, `caption`, `maxHeight`
(`'32rem'`), `v-model:sort` (`{ by: 'label', direction: 'asc' }`). «Others» and a report without `list_route` have no
links.

### `ReportChart`

A server report as a chart: `bar` (stacked by columns), `line`, `area`, `donut` (row totals), `heatmap`. A bar, point,
slice or cell opens the filtered list.

```vue
<ReportChart :result="report.result.value" chart="bar" :title="__('Invoiced per month')" :loading="report.loading.value" :error="report.error.value" />
```

Props: `result` (required; null: empty), `chart` (required), `measure`, `title`, `subtitle`, `loading` (only before a
result), `error`, `height` (`'h-56'`…`'h-96'`, `'h-72'`). **Slot** `actions`. **Gotchas:** `heatmap` without columns
draws bars; colours say nothing alone: put a `ReportTable` of the same result near it.

### `useReportTiles`

A page's headline figures, computed by the server in one call, ready for `KpiStrip`.

```ts
const figures = useReportTiles(() => [{ report: 'sales.revenue', measure: 'revenue', label: __('This month'),
  period: 'this_month', compare: 'previous', trend: 'day' }])
// <KpiStrip :items="figures.kpis.value" :loading="figures.loading.value" />
```

Returns `{ results, kpis, loading, error, refresh }`. `TileAsk`: `{ report, measure, label?, period?, compare?, trend?
(a bucket: the sparkline), conditions? }`. Before the first answer one empty figure per tile; a tile the person may not
see comes back with `error`. **Gotcha:** `loading` starts `true`.

### `KpiStrip`

1–6 headline figures as type in one bordered strip split by dividers (frappe-ui `NumberCard` without its card), each
against the period before.

```vue
<!-- on Home or a section's home, each figure opening the list or queue it counts -->
<KpiStrip :items="[{ title: __('Open jobs'), value: 42, to: { name: 'Jobs' } },
                   { title: __('Late'), value: 3, tone: 'red', to: { name: 'Jobs', query: { view: 'late' } } }]" />
```

Props `items: Kpi[]`, `loading`. `Kpi`:

| Field | What |
|---|---|
| `title` | also the key: two equal titles collide |
| `value` | `number \| string \| null` (null prints «—») |
| `prefix`, `suffix`, `format(value)` | |
| `delta`, `deltaSuffix`, `deltaCaption`, `negativeIsBetter` | the change, green or red with arrow and sign |
| `sparkline` | `{ data, type?: 'area' \| 'line' \| 'bar' }` |
| `error` | why it cannot be shown, said in its place |
| `tone` | `'red' \| 'amber'`: a figure that asks for attention (red to act on, amber soon) tints its cell and puts a dot in its corner; leave it out at rest |
| `to` | a route: the cell links to the records it counts (a list, a queue `query: { view }`, a filter) |

**Figures are a report declared on the server.** The module declares it in `<module>/analytics.py`
(`Report(…, measures=(Measure("quotes", …, "count"), Measure("value", …, "sum", "grand_total")), filters=(…))`, decision
0052); the page asks it with `useReportTiles`. Never a count or a sum of the rows a list loaded: they are one page of the
set, and the person's row rules apply only on the server. **Never above the list it repeats** (decision 0074): a
worklist's counts are on its queue tabs; a strip there only for figures that are no queue (an amount, an average time:
[page-types.md › Worklist](page-types.md#worklist)). A figure elsewhere (Home, a section's home) that counts a queue gives
its tile the queue's conditions, so both count the same rows: keep them in one function the list and the tiles read.

```ts
// one function for each queue's conditions (as `jobViews()` in pages/examples/types/jobs.ts, which also gives a `test`
// for its rows in memory)
export const jobQueues = () => ({ overdue: { filters: ['status:is:Planned,In progress', 'due:before:@today'] }, … })
// the list (defineList):  queues: [{ key: 'overdue', label: __('Overdue'), filters: jobQueues().overdue.filters, sort: 'due', empty }, …]
// on Home:  useReportTiles(() => [{ report: 'jobs.board', measure: 'jobs', label: __('Overdue'), conditions: jobQueues().overdue.filters }])
//           kpis.map((k) => ({ ...k, to: { name: 'Jobs', query: { view: 'overdue' } } }))
```

The analytics engine's example report: `boilerplate/sales/analytics.py`.

**Phone:** cells stack. **Gotcha:** tint and dot are `aria-hidden`: the title says what the figure means. **Live:**
`pages/examples/Dashboard.vue`, `pages/examples/lists/Today.vue`.

### `DashboardView`

A declared dashboard: its figures (`KpiStrip`), charts and short lists, then the saved reports put on it.

```vue
<DashboardView :data="data" :loading="loading" @move="move" @remove="remove" />
```

`data`: `DashboardData` (type from `@/kit/reports/DashboardView.vue`; from `api.analytics.get_dashboard_data`: `key,
label, description, may_change, period, conditions, filters, tiles, parts`). Events `move(name, 'up' | 'down')` (only
with `may_change`), `remove(name)`. A part with `error` is a `Panel` with the sentence, `chart: 'table'` a
`ReportTable`, others a `ReportChart`; `wide` spans two columns from `lg`. **Gotcha:** the page fetches and calls the
server; the view draws and emits. Which tiles and parts a dashboard gets:
[home-and-figures.md](home-and-figures.md#6-a-dashboard). **Live:** `pages/analytics/DashboardPage.vue`.

### `ChartPanel`

The card of a frappe-ui chart **with a height** (a chart is 0 px tall without one).

```vue
<ChartPanel height="h-96"><BarChart :data="rows" x="day" y="hours" :title="__('Hours per day')" /></ChartPanel>
```

`height`: `'h-56' | 'h-64' | 'h-72' | 'h-80' | 'h-96'` = `'h-72'` (only these; other classes get no CSS). Default slot:
the chart. Not for a server report (`ReportChart` already sits in one).

### Report helpers

Pure, over a `ReportResult` (`tests/unit/reports-engine.spec.ts`): `formatFigure(value, kind)` (`number`, `currency`,
`hours`, `minutes`; «—» for null), `formatAxis` (short: «12 k»), `bucketLabel`, `bucketWord`, `keyLabel` (an axis key in
words: «Others», «Not set»), `percentChange` (null without a previous or for 0), `compareCaption` («vs last year»),
`periodWord` and `PERIODS` (`today`, `yesterday`, `this_week` … `last_year`, `last_7_days`, `last_30_days`,
`last_90_days`, `last_12_months`), `reportCell`, `toPivot` (for `PivotTable`, totals as the server computed),
`chartRows` (rows for frappe-ui charts), `drillTo` (the filtered list; null without `list_route` or for «Others»),
`tileKpi` (a tile as a `Kpi`).

## Adding up rows already in memory

Only for data already in the page that is not a list (a document's lines). Figures over records are a server report.

### `PivotTable`

Rows by one field, columns by another, the measure in cells, totals at row ends and foot; sortable; first column,
header and totals sticky.

```ts
const result = computed(() => pivot(lines.value, { rows: 'service', columns: 'month', value: 'amount', aggregate: 'sum' }))
```
```vue
<PivotTable :result="result" v-model:sort="sort" :row-header="__('Service')" :format="formatCurrency" />
```

| Prop | Default | What |
|---|---|---|
| `result`, `rowHeader` | required | |
| `rowLabel`, `columnLabel` | the key, `''` «(none)» | `(key) => string` |
| `format` | two decimals | `(v) => string` |
| `caption`, `maxHeight` | | |
| `cellTo` | | `(row, column \| null) => route`: each figure a link (null column: row total) |
| `compare` | | `{ label, rowTotal(row), total }`: the figure before and the change |
| `sortKey` | the label | what «by name» sorts on |
| `v-model:sort` | `{ by: 'total', direction: 'desc' }` | `by: 'label' \| 'total' \| { by: 'column', column }` |

First header sorts by name, the others by figures; again flips; empty cells «—». Guidance: keep `sort` in the
address. Helpers: `pivot(rows, { rows, columns?, value?, aggregate: 'sum' | 'count' | 'avg' })` (averages from sums and
counts), `sortPivot`, `compareKeys` (natural order, `''` last), `pivotToCsv(result, { rowHeader, totalLabel, separator,
decimalSeparator })` (Italian: `';'`, `','`), `csvField`, `downloadText` (a CSV gets a BOM; a list's records go through
its Export). **Live:** `pages/examples/Reports.vue`.

## Seeing the next days

### `AgendaList`

The next days on a dashboard: a heading per day («Today», «Tomorrow») with its count, items by time, each a link. Not a
calendar (Calendar mode), not people over hours (`ResourceTimeline`).

```vue
<AgendaList :days="days" :phone="isMobile" :empty-text="__('No visits planned this week.')" />
```

Props: `days` (`AgendaListDay[]`: `{ day, items }`, required), `emptyText`, `phone` (bigger time text). Item: `{ id, time? ('HH:mm' in the
person's zone; none: «All day»), title, meta?, status? (a `StatusBadge`), route? }` (`AgendaListItem`; the agenda's
own blocks are `AgendaItem`, `@/kit/agenda`). Empty days are left out.
**Gotcha:** the server sorts the items. **Live:** `pages/examples/Dashboard.vue`.

### `DayStrip`

Picking one day on a phone: seven days, busy ones dotted, arrows for the week before and after; the day's long name
brings back today. House style: a day planner's head is this, never tabs for days. Not a date field (`DatePicker`).

```vue
<DayStrip v-model="day" :today="today()" :busy="new Set(jobs.map((j) => j.day))" />
```

Props: `v-model` (`'YYYY-MM-DD'`, required), `today` (required: `today()` of `kit/time.ts`), `busy` (`Set<Day>`),
`header` (default `true`; `false` where a `PeriodBar` above it already moves the day, as in the Planner's phone form: one
period control, the strip only picks a day of the week). A `radiogroup` «Day»; each day is its own Tab stop.
**Live:** `pages/dispatch/MyDay.vue`, the Planner on a phone (`/kit/planner`).

## Values: dates, numbers, money

One reading of each value, the same in a cell, a sentence, a card and a calendar (decision 0076 §8). In `kit/format.ts`:

- `formatDate(value, style = 'day', place?)` with a named `DateStyle`: `day` «24 Nov», `dayLong` «24 November», `weekday`
  «Tue 24 Nov», `weekdayLong` «Tuesday 24 November», `month` «Nov», `monthLong` «November», `moment` «24 Nov, 10:42»,
  `time` «10:42». **One rule for the year** on screen: every style that names a day or a month adds it only when it is
  not the current one («24 Nov 2025»); `showsYear(value)` says whether it would. **For what is read away from today —
  an export, a printed paper, a dated or legal sentence (a validity, a certificate, a controlled document), a header
  that groups by month — the styles that always write the year**: `dayFull` «24 Nov 2026», `dayLongFull` «24 November
  2026», `monthFull` «November 2026» (a report's CSV: `keyLabel(dim, key, false, true)`). `place` is `{ locale?, timeZone?, now?, today? }`
  (a test, a cell's context). A calendar day is never shifted by a zone; a moment reads on the person's clock and the
  site's 12/24-hour convention. Intl options are still taken for a reading no style gives (a weekday alone, a day number,
  a full date for a screen reader) — never for one a style gives.
- `formatDateTime(value)` is `moment`; `formatRelative(value)` «3 hours ago», `day` past a month.
- `formatNumber(value, style)` with a named `NumberStyle`: `number` (up to 3 decimals), `whole`, `decimal` (up to 2),
  `percent` (a ratio as a whole percent), `compact` («48.2K»), `hours` («3 h»); the site's separators in every language
  (`siteFormats()`: without a boot, Frappe's `#,###.##`, as money).
- `formatMoney(value, { currency?, precision?, numberFormat? })`, the one money path: the symbol, a space, the figure in
  the site's format and money decimals («€ 1.234,50»; a code Intl does not know after the figure). The site's
  `currency_precision` applies to every currency, as in the Desk, unless `precision` says otherwise. `formatCurrency(value,
  currency?)`, `formatNumber` with `style: 'currency'`, the cells' money and the fields' `formatValue('currency')` all
  write through it. `formatBytes`, `currencySymbol`, `siteCurrency`, `siteFormats`, `formatSiteNumber`, `EMPTY` («—» as a
  text, for a copy or an attribute; on screen `EmptyValue`).

In `kit/time.ts`: the zones (`userZone()`, `siteZone()`; `userTimeZone`/`systemTimeZone` are their old names),
`parseFrappeDate` (a Datetime in the site's zone, a Date as a calendar day), `zoneOffset`, `uses24Hour()`,
`formatTime(instantOrTime)` (the `time` style), and the site's own texts for a copy, an export and a field
(`formatSiteDate` «24-11-2026», `formatTimeOfDay` «9:30 pm», `formatSiteDatetime`).

```ts
formatDate(doc.valid_until)                       // «24 Nov» this year, «24 Nov 2027» next
__('Due {0}', [formatDate(task.due, 'weekday')])  // «Due Tue 24 Nov»
formatMoney(total, { currency: doc.currency })    // «€ 1.234,50»
```

**Gotcha:** a page never writes `{ day: 'numeric', month: 'short' }`: that is `'day'`, and the style adds the year when it
should.

## One colour per theme

`Theme` (`gray blue green amber red violet`, frappe-ui Badge's six) is the one type of a value's colour: a status's
(`statusTheme`), a level's, a tone's (`ValidityTone`, `ConditionTone` are four of them). Wherever a theme is drawn without a
`Badge`, its classes come from `toneClasses(theme, variant)` (`kit/display/tones.ts`; `toneMap(themes, variant)` for a map):
`dot` (a level's, a lane's), `fill` (a bar, a meter), `stroke` (a ring), `tint` (a ground that needs a look), `tile` (a
square behind an icon, the icon in its ink), `ink` (a word in its colour, the measured steps), `solid` (a count on a chip),
`line`, `mark`, `area`, `bar` (an SVG chart's: a sparkline), `edge` (the border of what is drawn on its `tile`: a
calendar's entry, a timeline's bar), `wash` (the done part on its `tile`: a bar's progress). `toneColour(theme)` is the
`fill` as a CSS colour (by path, `@/kit/display/tones`), for what is drawn with `color-mix` (an agenda's block).

```vue
<span class="grid size-10 place-items-center rounded-5" :class="toneClasses(statusTheme(state), 'tile')">…</span>
```

**Gotcha:** never a `Record<Theme, string>` of classes of one's own (`tones.spec.ts` fails on one).

## Seeing who someone is

### `UserChip`

One person inline: avatar and name, optionally a line, presence and a link. Drawn by `ValueFace`, as a person is in a
cell and in a picker.

```vue
<UserChip :user="doc.owner" size="sm" />
<UserChip :name="u.full_name" :image="u.user_image" size="md" :description="u.role" presence="online" :route="toPerson(u)" />
```

Props: `user` (an id: the name and picture are read for you through `facesOf`, one call for every face of the page; a
user with no face keeps the id), `name` (default the user's full name; neither: `EmptyValue`), `image` (else initials),
`size` (`xs`…`lg`, `sm`: avatar xs · sm · md · xl; below `lg` the name takes the size of the text around it, so a byline
stays a byline), `hideName` (kept for screen readers), `description` (not at `xs`), `presence` (`online` · `away` ·
`busy` · `offline`), `route` / `href` (the name is the link). Use it wherever a page would put an `Avatar` beside a name;
a message's author with more around it (a time, a role badge) keeps its own layout around a `UserChip`.

### `useFace`

A person's name and picture from their user id, for a piece of one's own that draws a person (a feed's sender, a
byline): `useFace(() => id)` gives `{ name, full_name, image } | null` as it arrives (null while it reads and for a user
with no face: the id stands in, the initial for the picture). Neighbour: a plain avatar and name is `UserChip :user`.

```ts
const sender = useFace(() => row.from_user)   // sender.value?.full_name ?? row.from_user
```

### `useFaces`

The same for several: `useFaces(() => ids)` gives a `Map<id, Face>` that fills as the faces arrive. Both read through
`facesOf(ids)` (`kit/cells/faces.ts`, a plain `async` for code outside a component): `api.members.faces`, once per person
for the page's life, every face asked in the same moment in one call (200 at most per call). Never `get_list` on User (a
member may not read it). The person and people cells use them: `_assign`'s ids show names and faces, not e-mails.

```ts
const faces = useFaces(() => peopleOf(row._assign))
const people = computed(() => peopleOf(row._assign).map((id) => ({ name: faces.value.get(id)?.full_name ?? id })))
```

### `UserCard`

A person's card: face, name, a line, e-mail and phone as links, details, actions. The face and the name are
`ValueFace`'s (`stacked` when vertical).

```vue
<UserCard :name="t.full_name" :image="t.image" :email="t.email" :phone="t.mobile_no" :details="[{ icon: 'lucide-map-pin', text: t.city }]" />
<UserCard :user="assignee" bordered />
```

Props: `user` (an id, read as `UserChip`'s), `name` (default the user's full name), `image`, `description`, `presence`,
`email` (`mailto:`), `phone` (`tel:`), `details` (`{ icon, text, href?, label? }[]`), `route`, `orientation`
(`horizontal` · `vertical`), `bordered` (true). **Slots** default, `actions`.

### `AvatarGroup`

Several people in little room: faces overlapping, «+N» after `max`, names in a tooltip.

```vue
<AvatarGroup :people="[{ name: 'Anna Rossi', image: a }, { name: 'Luca Bianchi' }]" :max="3" size="sm" />
```

Props: `people` (`{ name, image? }[]`), `max` (4), `size` (`xs | sm | md` = md). `role="img"` named by the names.
**Gotcha:** on touch the names are only in the tooltip; on a phone write them somewhere too.

### `Chip`

A small mark on the corner of its default slot: a count, a short word, or a presence dot.

```vue
<Chip :count="unread"><Button variant="ghost" icon="lucide-bell" :label="__('Notifications')" /></Chip>
<Chip presence="online"><Avatar :label="name" /></Chip>
```

Props: `count` (past `max` «99+»), `text`, `max` (99), `presence`, `theme` (a `Theme`, `red`; drawn
`toneClasses(theme, 'solid')`), `position` (bottom-right with presence, else top-right), `inset` (true with presence), `size` (`md`), `show`
(true), `showZero` (false), `label` (said to screen readers; `''` when the thing says it). House style (one red): a red
count is something to act on, never a status.

## Reading a status or a level

### `ValueFace`

One value as the whole app draws it (decision 0070; decision 0076 §8): a status its `Badge` in its colour, a level its
dot (`toneClasses(theme, 'dot')`) and word, a person their `Avatar` and name, any other choice its words (and icon).
`StatusBadge`, `LevelBadge`, `UserChip`, `UserCard`, the status, level and person cells, the record's header and hover
card and every picker (`ChoicePick`, its trigger and each row) draw through it, so a value looks the same everywhere.
Not a list's cell (`Cell` picks the kind and its look); not a free tag (`Badge`).

```vue
<ValueFace :choice="{ value: 'Open', label: __('Open', null, 'Status'), theme: 'blue' }" look="status" />
<ValueFace :choice="{ value: id, label: name, image, description: role }" look="person" detail :to="route" />
```

Props: `choice` (`Choice | null`: `{ value, label, description?, theme?, icon?, image? }`; null is `EmptyValue`, a
person's dashed face before it), `look` (`text` · `status` · `level` · `person`), `size` (`xs` · `sm` · `md` · `lg`,
`md`: a badge's size, and a face's: `md` a small avatar, `lg` a large one, else the smallest), `chevron` (a status's,
inside its badge, where it may change), `badgeClass`, `mark` (the mark alone: a list's row writes the words), `textClass`
(the words' size and ink: a cell passes its surface's), `face` (an avatar size of its own), `presence`, `detail` (the
choice's description under the words), `to` / `href` (the words are a link), `emptyLabel`, `stacked` (face above,
centred), `wordsHidden` (the words, and the line under them, only for screen readers: the face alone is seen). **Slot** default: under the words (a card's contacts and buttons). A choice whose value is `''` (a filter's
«All») is its words in every look.

### `EmptyValue`

The one empty (founding rule 10): «—» in `ink-gray-4`, heard «Empty» (or `label`: «Could not be read»). Its size is the
text around it; a class adds one. Every empty cell, status, level, person and fact of the kit is this; a page that shows
a missing value writes `<EmptyValue />`, never a dash of its own. Live: any list's empty cell.

```vue
<dd><template v-if="size">{{ formatBytes(size) }}</template><EmptyValue v-else /></dd>
```

### `StatusBadge`

A status as its word on its colour, the same colour for the same word everywhere (house style: statuses come from the
kit). Not a rule's level (`LevelBadge`), not a free tag (`Badge`).

```vue
<StatusBadge :status="row.workflow_state" size="md" context="Workflow state" />
```

Props: `status` (null: `EmptyValue`), `size` (`sm` · `md` · `lg`, `md`), `context` (gettext, `'Status'`). Drawn by
`ValueFace`. Map (`statusThemes.ts`): **blue**
Open, New, Active, Submitted, Sent; **amber** In Progress, Pending, Hold, On Hold; **gray** Draft, Cancelled, Inactive,
Off, Disabled; **green** Done, Completed, Closed, Paid, Approved, Resolved, On; **red** Overdue, Failed, Rejected,
Expired; else gray. `statusTheme(status)` gives the colour; `registerStatusThemes(map)` adds words to the **global**
map once per module (`useRecord` registers workflow states). **Gotchas:** case-sensitive keys; a theme outside `gray
blue green amber red violet` is silently gray; two modules colouring one word differently fight.

### `LevelBadge`

How hard a rule bites: Off gray, Warning and Warning with reason amber, Block with reason red, External block violet.

```vue
<LevelBadge :level="rule.level" size="md" />
```

Props: `level` (`string | null`; null: `EmptyValue`), `size` (`sm | md | lg`). Words in context «Rule level». Drawn by
`ValueFace`. **Live:** `settings/panels/RulePanel.vue`.

### `SimulatedTag`

What a demo only pretends to do (decision 0066 §8): an AI reading, the answer of a service the demo does not call.
«AI · simulated» beside the result; its tooltip says what the product does instead.

```vue
<SimulatedTag />
<SimulatedTag :text="__('In the demo the route is made up: the product asks the maps service.')" />
```

Props: `text` (the tooltip; by default «In the demo the reading is simulated: the product sends the document to the AI
service.»). **Gotcha:** only on what the demo fakes, never as a badge of a real AI result (that is the assistant's).
The demo's banner, path and guide are the shell's (`components/demo/`), not the kit's.

## Reading what happened and what changed

### `ActivityTimeline`

What happened on a record, oldest first: comments (author, time, «edited») and changes (from → to, a field set, a file
added); own comments can be edited and deleted. A real Frappe document's timeline is `@framework/ui`'s
`ActivityTimeline` + `useActivityTimeline` (the record page has it).

```vue
<ActivityTimeline :items="entries" :mentions="people" @update="saveComment" @delete="removeWithUndo" />
```

Props: `items` (required), `mentions`, `compact` (one line each, no menus), `phone`, `emptyText`. Entries:
`{ kind: 'comment', id, author: { name, image? }, at, html, edited?, mine? }` (html sanitized) and `{ kind: 'event', id,
author?, at, action, icon?, from?, to?, detail?, detailRoute?, target? }`. **Events** `update(id, { html, mentions })`,
`delete(id)`. **Gotcha:** answer `delete` with an Undo toast, not a confirm. **Live:** `pages/examples/TechnicianRecord.vue`.

### `CommentComposer`

A comment with `@` mentions and simple formatting. Async in the barrel.

```vue
<CommentComposer v-model="html" :mentions="people" :submitting="saving" @submit="post" />
```

Props: `v-model` (HTML), `mentions`, `placeholder`, `submitLabel` («Comment»; editing «Save»), `submitting`, `editing`
(Save and Cancel, Esc cancels), `phone` (16 px text), `label`, `primary`, `autofocus`. **Events** `submit({ html,
mentions })`, `cancel`. Ctrl/⌘+Enter sends; no images or files. **Gotcha:** the page saves and clears `v-model`.
**Must:** `sanitizeHtml(html)` before any `v-html` of text a person wrote; `htmlToText(html)` for previews.

### `DiffView`

What changed between two versions of a text: lines added and removed, changed words marked, unchanged runs folded. Not
a record's field changes, not code to read (`CodeBlock`).

```vue
<DiffView :before="v1" :after="v2" :before-label="__('Version 3')" :after-label="__('Version 4')" v-model:mode="mode" />
```

Props: `before`, `after` (required), `beforeLabel`/`afterLabel` («Before», «After»), `context` (3), `words` (true),
`ignoreWhitespace`, `lineNumbers` (true), `mono`, `header` (true), `modeToggle` (true), `v-model:mode` (`unified` |
`split`). Same text: «The two versions are the same.» **Phone:** unified only. **Gotcha:** no syntax colours. Engine
(`diff.ts`, pure): `diffLines`, `diffWords`, `diffStats`, `myersDiff`, `unifiedRows`, `splitRows`.

## Reading and copying technical values

### `CodeBlock`

Code with colours, line numbers, highlighted lines, long ones folded, Copy. Async in the barrel. Not a diff, not data
(`JsonViewer`), not editing (frappe-ui `CodeEditor`).

```vue
<CodeBlock :code="hook" filename="hooks.py" line-numbers :start-line="40" highlight="42,45-47" :max-lines="20" />
```

Props: `code` (required), `lang` (from `filename`: `py`, `js`, `ts`, `vue`/`html`/`xml`, `json`, `css`, `md`, `sql`,
`sh`, `yaml`, `toml`, `php`, `java`, `go`, `rs`, `rb`, `diff`…), `filename`, `lineNumbers`, `startLine` (1),
`highlight` (`'2,5-7'` or `number[]`), `maxLines` (folds when 3+ lines would hide), `header` (true), `copy` (true),
`copyLabel`, `wrapToggle` (true), `v-model:wrap`. **Slot** `actions`. **Gotcha:** no `filename` and no `lang` → the
header says `text`.

### `JsonViewer`

Structured data as a tree: open branches, search keys and values, see a node's path, copy.

```vue
<JsonViewer :value="log.data" :label="__('Answer')" :expand-depth="2" max-height="32rem" />
```

Props: `value` (required, parsed), `label` («JSON»), `expandDepth` (1), `pageSize` (100 children before «Show more»),
`searchable` (true), `maxHeight` (`'24rem'`), `rootName` (`'$'`). Search ignores case and accents (Enter / Shift+Enter
step); Expand all (≤ 2000 nodes), Copy JSON, Copy path / value. Tree keyboard; Ctrl/⌘+C copies the value. Helpers
`formatPath`, `searchJson`.

### `CopyButton`

Copies something shown next to it: icon, a tick for 1.5 s, «Copied» said.

```vue
<CopyButton :text="link" :label="__('Copy link')" show-label variant="outline" @copied="track" />
```

Props: `text` (required), `label` («Copy»), `showLabel`, `size` (`xs | sm | md` = sm), `variant` (`ghost | subtle |
outline` = ghost), `disabled`. **Event** `copied(text)`. A failed copy says «Couldn't copy». The click does not bubble.
`copyText(text)` → `Promise<boolean>`, never throws.

### `CopyableField`

A value to read and copy, not edit: an ID, an IBAN, a link, an API key.

```vue
<CopyableField :value="c.iban" :label="__('IBAN')" group />
```

Props: `value` (empty: «—»), `label`, `description`, `secret` (dots and last four, Show/Hide; copies the real value),
`group` (blocks of four, copied without spaces), `href`, `size` (`sm | md`). **Event** `copied`. Helpers
`maskValue(value, opts)`, `groupValue(value, size?)`.

### `Highlight`

Marks in a text what the person searched (`<mark>` on amber).

```vue
<Highlight :text="row.customer_name" :query="search" />
```

Props: `text`, `query` (`string | string[]`), `ignoreCase`, `ignoreAccents`, `matchAll` (all true), `wholeWord`,
`splitWords` (false). Helpers with the same rules: `highlightParts`, `findMatches`, `matchesText` (to filter).

### `QrCode`

A code to scan: a link for the phone, a label to print. Async in the barrel.

```vue
<QrCode :value="asset.url" :size="200" :margin="4" downloadable :filename="asset.name" />
```

Props: `value` (empty: «—»), `size` (160), `margin` (2; 4 for print), `ecc` (`M`), `themed` (false), `label`,
`downloadable` (PNG, SVG), `filename`, `downloadSize` (1024). **Slot** `caption`. Black on white in both themes on
purpose (an accepted exception to the tokens).

### `QrScanner`

Reads a QR code or barcode with the camera; typing is the fallback that always works.

```vue
<QrScanner :formats="['ean_13', 'code_128']" continuous @detect="addLine" />
```

Props: `formats` (`['qr_code']`), `continuous` (repeats ignored), `manual` (true), `manualLabel`. **Event**
`detect(value, format)` (`'manual'` when typed). The camera starts on «Start camera»; «Read a photo» too. States: idle,
starting, scanning, denied, no camera, error. **Gotchas:** `BarcodeDetector` is missing in Firefox and Chrome on
Windows/Linux (only typing, said); the camera needs https.

## Looking at pictures and files

### `ImageCompare`

Two pictures of the same thing (before and after) with a divider to drag.

```vue
<ImageCompare :before="a" :after="b" :before-alt="__('The pump before')" :after-alt="__('The pump after')" v-model="position" />
```

Props: `before`, `after` (required), `beforeAlt`, `afterAlt`, `beforeLabel`, `afterLabel`, `hideLabels`, `v-model`
(0–100, 50). Keyboard through a hidden range (arrows, Page Up/Down, Home, End). **Gotcha:** «after» sets the height.

### `AttachmentGrid`

Files the page holds as thumbnails, each opening a preview with Download. Not a record's files (`RecordFiles`,
kit-domain.md), not uploading.

```vue
<AttachmentGrid :files="photos" removable @remove="removeWithUndo" />
```

Props: `files` (`{ id, name, kind: 'image' | 'pdf' | 'sheet' | 'doc' | 'other', size?, url, thumbnail?, addedBy?,
addedAt? }[]`), `removable`, `emptyText`. **Event** `remove(file)`. **Slots** `preview { file, large }`, `actions`.

## Timing work

### `Timer`

Time on a job, `hh:mm:ss`: a stopwatch (`v-model`), counting up `since` a start, or a countdown (`deadline`, then
«Overdue by»; `duration` in ms, pausable).

```vue
<Timer v-model="clock" :label="__('Job card {0}', [job.name])" />   <!-- clock: TimerValue, keep it in a field -->
<Timer :deadline="job.due_at" hours="auto" compact />
```

Props: `v-model` (`{ startedAt: ms | null, elapsed: ms }`), `since`, `deadline` (Frappe datetime, `Date`, ms),
`duration`, `controls` (on for stopwatch and countdown), `compact`, `size` (`md`), `hours` (`'always'`; `'auto'`: `mm:ss`
under an hour), `label`. **Events** `start`, `pause`, `reset`, `done`. **Slot** `actions { status, elapsed, value }`.
Computed from the clock (a sleeping laptop loses nothing). Helpers `timerElapsed`, `timerStatus`, `startTimer`,
`pauseTimer`, `resetTimer`.

## Reading a notice for everyone

### `AnnouncementBanner`

A notice for everyone (maintenance, a new feature). Not an answer to an act (a toast), not offline, not news (`NewsCard`).

```vue
<AnnouncementBanner id="maintenance-2026-12" theme="warning" dismissible expires="2026-12-07"
                    :title="__('Maintenance on Sunday')" :action="{ label: __('Read more'), route: { name: 'News' } }" />
```

Props: `id` (remembers the close in this browser), `title`, `text`, `theme` (`info` · `success` · `warning` · `danger`
· `neutral`), `variant` (`inline`; `page` full width), `icon` (per theme; `false` none), `action` (`{ label, route? |
href? | onClick? }`), `dismissible`, `expires` (shown through that day). **Event** `dismiss`. **Slots** `title`,
default, `actions`. **Gotchas:** without `id` a close lasts until the next visit; `expires` is checked when it draws.
Helpers `isBannerDismissed`, `dismissBanner`, `restoreBanner`.

## Waiting, finding nothing, meeting an error

**Must** (founding rule 17): every state is designed. Guards: `e2e/states.spec.ts`, `tests/unit/states-atlas.spec.ts`;
the atlas is `/boilerplate/kit/states`. A `RecordPage` draws its own loading shape; the layouts show offline.

### `EmptyState`

Nothing to show: what is missing in words, and at most one next step.

```vue
<EmptyState icon="lucide-search-x" :title="__('Nothing matches “{0}”', [q])" :description="__('Try fewer words.')">
  <Button :label="__('Clear the search')" @click="q = ''" />
</EmptyState>
```

Props: `title` (required), `icon` (`'lucide-inbox'`), `description`, `compact` (the same parts smaller, the icon only
when given). **Slot** default: the next step. **Gotcha:** a common list draws its own empty states.

### `ErrorState`

An error inside the block that failed: the server's sentence in plain words, and Retry.

```vue
<ErrorState v-if="report.error.value" :error="report.error.value" :retry="report.refresh" />
```

Props: `error` (anything; read through `errorMessage`, default «Something went wrong»), `retry?: () => unknown`.
**Gotcha:** `retry` is a function prop: `@retry` shows no button.

### `ListSkeleton`

Gray bars while a list or a block loads, `aria-busy`. Props `rows` (5), `rowHeight` (48 px): match the real rows'
height so nothing jumps.

### `FormSkeleton`

A form or a dialog's fields while they load (a dialog opens at once with this). Props `fields` (4), `columns` (`1 | 2`),
`size` (`sm | md | lg` = sm), `textarea`, `actions`.

### `OfflineBanner`

The network gone, in words, with the last time online (an amber `Alert`). Only for a page without layout.

Props: `offline` (follows the browser; `true` shows, `false` **never** shows), `title` («You are offline»), `message`,
`icon` (`'lucide-wifi-off'`).

### `JobProgress`

A long job the person started (past ~10 s): what it is, how far («120 of 480 customers · about 2 minutes left»), Stop,
and a result that stays (what failed and why, Retry). Not a server-tracked task (`TaskProgress`).

```vue
<JobProgress :title="__('Importing customers')" :done="n" :total="480" :status="status" :started-at="startedAt"
             :failures="failed" :unit="__('customers')" @stop="stop" @retry="retry" @dismiss="hide" />
```

Props: `title`, `done`, `total` (0: no bar), `status` (`queued` · `running` · `done` · `failed` · `stopped`),
`startedAt` (gives the time left), `failures` (`string[]`), `unit` («items»), `message`, `error`. **Events** `stop`
(while queued or running), `retry` (rows failed, or failed without `error`), `dismiss` (once ended).

Also, in short:

- `RouteProgress`: **By path, mounted once in `App.vue`.** The thin bar while the router navigates: shows after 150 ms, creeps to 90 %, fills and fades; still with reduced motion. `startProgress()` / `finishProgress()` show it for other work (no counting: the first finish ends it). `progressReducer` is its pure state machine. An approval route as it goes is `ApprovalRoute` (kit-domain.md).

### `ask`

**By path** (`@/kit/feedback/ask`). frappe-ui's `dialog.confirm` / `dialog.danger` / `dialog.prompt` with buttons only
for outcomes: the answer (solid, last) and an optional second answer; no Cancel button (×, Esc, a click outside run
`onCancel`). `ask.prompt` is the question with fields (a reason, a date): the kit's build teaches frappe-ui's prompt to
draw no Cancel (`kit/build/frappeUiWords.ts`, which also puts frappe-ui's own words through `__()`).
Decision [0025](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0025-un-modo-solo.md) D5.

```ts
ask.danger({ title: __('Delete the contract?'), message: __('Its 12 visits are deleted too.'),
             confirmLabel: __('Delete the contract'), onConfirm: async ({ hideDialog }) => { await del(); hideDialog() } })
```

`confirmLabel` names the act (default «Confirm», danger «Delete»); `cancelLabel` is a second answer that runs
`onCancel`. **Gotchas:** deleting one record is `deleteWithUndo` / `askDelete`, not a question; `dialog.*` directly
is refused outside the kit (`one-way-sources.spec.ts`).

## Acting: main act, menus, shortcuts, windows from code

### `SplitButton`

A main act with a few variants in its arrow («Send» · «Send and close»). Not unrelated acts (a ⋯ `Dropdown`).

```vue
<SplitButton :label="__('Approve')" variant="solid" :loading="saving" @click="approve" :options="[
  { label: __('Approve and next'), onClick: approveNext },
  { label: __('Reject'), theme: 'red', onClick: reject, disabled: !canReject, reason: __('Only the manager rejects') } ]" />
```

Props: `label`, `options` (required; `{ label, icon?, onClick?, route?, disabled?, reason?, theme?: 'gray' | 'red' }`),
`menuLabel` («More options»), `variant` (`subtle`), `theme` (`gray`), `size` (`sm`), `iconLeft`, `loading` (locks the
arrow too), `loadingText`, `disabled`, `tooltip` (main part), `type`, `reasons` (`'below'`; `'hidden'`: a disabled
option's reason only for screen readers). **Event** `click`. **Keyboard:** Enter, Space, ↓ on the arrow; Alt+↓ from the
main part. **Live:** `/kit/navigation` (`pages/kit/NavigationDemo.vue`).

### `ButtonGroup`

Buttons that belong together as one bar (zoom in/out, previous/next). Not a choice of one (`TabButtons`). Props
`orientation` (horizontal), `label`; `role="group"`.

### `ActionSheet`

On a phone, the acts on one thing as big rows from the bottom (a desktop uses a `Dropdown`).

```vue
<ActionSheet v-model:open="open" :title="job.name" :actions="[{ label: __('Cancel the visit'), danger: true, run: cancelVisit }]" />
```

Props: `title`, `actions` (`{ label, icon?, danger?, run }[]`, keyed by `label`), `v-model:open`. Closes, then runs.
**Gotcha:** it does not reorder; put the red act last.

Also, in short:

- `SheetClose`: **By path** (`@/kit/mobile/SheetClose.vue`). The named close button of a `BottomSheet`, placed **first** in its default slot (the drag guard leaves it alone). Emits `close`.

### `AppMenubar`

A desktop tool's menu bar (File, Edit, View) for an editor or a planner with many acts. Not for a page's few acts, nor
for phones.

```vue
<AppMenubar :menus="[{ label: __('File'), items: [{ label: __('New plan'), shortcut: 'Ctrl+N', onClick: newPlan }, 'separator',
  { label: __('Export'), submenu: [{ label: 'CSV', onClick: csv }] }] }]" />
```

Item: `{ label, icon?, shortcut?, disabled?, danger?, onClick?, submenu? }` (one level) or `'separator'`. **Gotcha:**
`shortcut` is only drawn; register it with `useKeyboardShortcut`.

### `ShortcutHint`

A shortcut's keys: `⌘K` on a Mac, `Ctrl K` elsewhere; a sequence «G then N».

```vue
<ShortcutHint combo="Mod+K" /> <ShortcutHint :combo="['G', 'N']" bg />
```

Props `combo` (`string | string[]`), `bg`. `role="img"` «Shortcut: …». Helpers (`kit/navigation/shortcuts.ts`):
`shortcutText(combo)` (`⇧⌘K` / `Ctrl+Shift+K`), `spokenShortcut`, `sequenceText`, `shortcutPlatform()`.

### `useOverlay`

Opens a window from code and awaits its answer: the component answers with `emit('close', value)`; Esc, × or a click
outside answer `undefined`. Not for opening a record, nor for a dialog that belongs in the template.

```ts
const overlay = useOverlay()
const who = await overlay.open<string>(AssignTechnician, { as: 'dialog', props: { job: job.name }, title: __('Assign') })
```

`open(component, { props?, as?: 'dialog' | 'sheet' | 'none', title?, description?, size?, side? })` → a promise with
`id` and `close(value)`; also `close(id, value)`, `closeAll()`, `patch(id, props)`. Sizes: dialog `lg`, sheet `md`. **Gotchas:** `as` defaults to `'none'`: then the component must be the window (root `Dialog` or
`SideSheet`); a component that never emits `close` leaves the promise hanging. `createOverlayStore` is the store
underneath (tests). **Live:** `/boilerplate/kit/navigation` («Dialogs from code»).

Also, in short:

- `OverlayHost`: **By path, mounted once in `App.vue`.** Draws the windows `useOverlay` opens; never mount it again.

## Arranging the page

### `Panel`

The house card (frappe-ui has none): a bordered block with an optional header (title, description, actions) and footer.
Guidance: headings first, not a box around every section.

```vue
<Panel :title="__('Contracts')" :padded="false"><template #actions>…</template>…</Panel>
```

Props `title`, `description`, `padded` (true; false for a table to the edges). **Slots** default, `actions`, `footer`.
**Gotcha:** `description` shows only with a header (`title` or `actions`).

### `CollapsibleSection`

A group the person opens when needed (advanced options). Closed by default. Not a form's sections (`FormSection`).

```vue
<CollapsibleSection v-model:open="open" :title="__('Past visits')" :count="visits.length">…</CollapsibleSection>
```

Props `title` (required), `description`, `count`, `v-model:open` (false). The header is a button with `aria-expanded`.

### `DescriptionList`

Read-only label / value pairs (`<dl>`). With `fields` and `row`, values are drawn by the kit's cells (`field` surface):
a status its badge, a person their face, money its currency, a check «Yes» or «No» (gray). Missing values «—». Not
fields to edit (`EditField` with `useRecordEdit`, or the record's `RecordPanel`).

```vue
<DescriptionList :items="[{ label: __('Customer'), value: doc.customer }]" />
<DescriptionList :fields="fields" :row="doc" wide :columns="[{ field: 'customer' }, { field: 'status' }]" />
```

Props: `items` (`{ label, value? }[]`, keyed by label; slot `value-<index>`), `fields` (the DocType's `FieldInfo` map: the cells' field, `@/kit/cells`),
`columns` (`1` · `2` · a `Column[]`), `row`, `wide` (two columns from `sm` with a `Column[]`). **Gotcha:** a `Column[]`
without `row` draws `items`.

### `SplitView`

A list beside its detail (an inbox), as frappe-ui's Mail recipe: two panes with a draggable border on desktop, two
screens on a phone. Not a record opened from a list (`RecordPane`).

```vue
<div ref="frame" :style="isMobile ? undefined : fill">  <!-- fill = useFillHeight(frame) -->
  <SplitView :phone="isMobile" :show-detail="Boolean(route.params.id)" auto-save-id="inbox" :list-label="__('Requests')">
    <template #list>…</template><template #detail>…</template>
  </SplitView>
</div>
```

Props: `phone`, `showDetail` (the phone's screen), `autoSaveId`, `listSize`/`minListSize`/`maxListSize` (36/24/55 %),
`listLabel`, `detailLabel`. **Gotchas:** needs a height (`useFillHeight`); `phone` is not automatic; on a phone it
draws no way back: put a back link in the detail's bar. **Live:** `pages/examples/RequestsInbox.vue`.

### `SideSheet`

A panel from the side for a short task that keeps the page behind (filters, a preview, a short form). Full width on a
phone. Also the shell of `useOverlay`'s `as: 'sheet'`.

```vue
<SideSheet v-model:open="open" :title="__('Filters')">… <template #footer>…</template></SideSheet>
```

Props `title` (required), `description`, `side` (`right | left`), `size` (`sm | md | lg | xl` = md), `v-model:open`.
**Slots** default (scrolls), `footer` (pinned). Focus trapped, Esc closes.

### `ResizablePanelGroup`

Panes the person resizes (an editor beside its preview). `SplitView` is this set up for a list and its detail.

```vue
<ResizablePanelGroup direction="horizontal" auto-save-id="designer">
  <ResizablePanel :default-size="25" :min-size="15">…</ResizablePanel><ResizableHandle /><ResizablePanel>…</ResizablePanel>
</ResizablePanelGroup>
```

Props `direction` (`horizontal | vertical`), `autoSaveId`. **Gotcha:** needs a height; on a phone show
one pane at a time. **Live:** `/kit` › Resizable panels (`pages/KitCatalog.vue`).

### `ResizablePanel`

One pane inside a `ResizablePanelGroup` (reka `SplitterPanel`), sizes in percent of the group: `defaultSize` (shared
evenly), `minSize`, `maxSize`, `collapsible` (under `minSize` it folds to `collapsedSize`), `collapsedSize`. Slot: the
pane's content.

### `ResizableHandle`

The border between two `ResizablePanel`s: a 1 px rule with a wide hit area; drag it, or focus it and use the arrows.
Prop `label` (default «Resize»): say what it resizes when a page has more than one. One between each two panels.

### `useFillHeight`

`useFillHeight(target, { min = 420, bottom = 0 })` → `computed({ height: 'Npx' })` from the element's top to the
window's bottom (inside the shell `h-full` does not fill). Bind as `:style`, not on a phone (the page scrolls there).

### `PageAnchors`

«On this page»: a long page's sections as links, the current one marked while scrolling; a `Select` on a phone.

```vue
<PageAnchors :sections="[{ id: 'billing', label: __('Billing') }, { id: 'vat', label: __('VAT'), level: 3 }]" :offset="56" />
<section id="billing" class="scroll-mt-4">…</section>
```

Props: `sections` (required), `title` («On this page»), `compact` (on phones), `offset` (px pinned above), `hash` (true:
`#billing` in the address), `v-model:active`. **Gotcha:** each section needs its `id` and `scroll-mt-*`.
`pickActiveSection` is the pure choice.

### `useKeepInView`

`useKeepInView(enabled)` — on a phone, the focused field stays clear of the keyboard and of a bar pinned at the bottom
(marked `data-keep-clear`; a record's `[data-record-primary]` bar counts). Call once in a page with fields and such a
bar: `useKeepInView(isMobile)`. `scrollToClear(field, view)` is the pure arithmetic. **Live:**
`pages/examples/TechnicianRecord.vue`.

## Finding anything: the command palette's model

The shell draws the palette once (`components/CommandPalette.vue`). House style: a page never draws one; it adds its
commands while mounted:

```ts
import { useCommands } from '@/kit/navigation/commands'
useCommands(computed(() => can('notes.create')
  ? [{ id: 'new-note', label: __('New note'), icon: 'lucide-file-plus', run: newNote, create: true }] : []))
```

`PaletteEntry`: `{ id, label, icon?, description?, keywords?, shortcut?, route? (wins over run), run?, children?
(a sub-page), placeholder?, disabled? }`; `create` also lists it under «Create…». The pure model: `matchesEntry`, `filterGroups(groups, query, { deep? })`, the sub-page stack (`pushPage`, `popPage`, `popTo`,
`currentPage`), `searchRecords(sources, query, fetch)` (a failing source is left out; under 2 characters nothing is
sent), `groupRecordResults`, `createSearchRunner` (debounced, only the latest answer lands).

**The records ⌘K finds come from their declarations** (decision 0076 §15): `declaredRecordSources()` makes a source of
every registered record ([kit-record.md › `registerRecord`](kit-record.md#registerrecord), its `find`); a product never
writes a source for a kind of record. `components/paletteSources.ts` keeps only the exceptions with no registered
declaration (`exceptionSources`), each with its reason; one group per DocType (`oneSourceEach`: a line by hand for a
registered kind replaces the declared one).

**One store of recents** (`kit/navigation/recents.ts`, per person, in this browser, never throws): the records opened
anywhere (`rememberOpened`: `useRecord` calls it; a page drawn from memory calls it itself) and the commands used in ⌘K
(`rememberCommand`). A record keeps its kind's one name (`kindOf(decl)`; opened again without one, the kind kept stays).
⌘K's «Recent» is `paletteRecents(recents(), today's entries, { opens, iconOf, labelOf })` (five; a command only while
it is among today's, a record only while `opensNow(router, route)`, its second text ⌘K's group label); a section's
«Opened last» is `openedRecords(doctypes)`. The two stores it replaced (`palette-recent:<user>`,
`opened-records:<user>`) are carried over once (`migrateRecents`) and removed only once the new one is written (a
quota error leaves them for next time). **Never** a second store of what was opened.

## Learning the product

Founding rule 29, decision [0039](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0039-onboarding-e-guide.md): a module declares its guides
on the server (steps on parts with literal `data-guide`), the server keeps who saw what, the shell runs them. How to
declare: [guides.md](guides.md). Guards: `tests/unit/guides.spec.ts`, `tests/unit/kit-navigation.spec.ts`. A page opens
Help with `guides.helpOpen = true`.

### `startGuide`

`startGuide(key, via, at = 0)` — `GuidesHost` takes the person to the guide's page and runs it, never over an open window
or unsaved work (the reason goes to `guides.refused`). A link does the same: `/<route>?guide=<key>`.

```vue
<Button :label="__('Show me')" @click="startGuide('dispatch.assign', 'Help')" />
```

`via`: `'First steps' | 'Help' | 'Command palette' | 'Assistant' | 'Offer' | 'News' | 'A shared link'`. An unknown or
forbidden key toasts «This guide is not one you can use.». The store: `guides` (reactive `{ data, loading, error,
request, helpOpen, refused }`), `resumeGuide`, `loadGuides()` (call after an act the server should see), `guideOf`,
`guidesOfRoute(name, tab?)`, `recordGuide` (never an act), `recordOpened(doctype, name)` (a record page drawn from memory
counts as opened), `serverMemory`, `tourOf`, `busyNow()`, `firstStepsShown`, `newsToShow`, `closeNews`,
`guideSupport` (the app gives the company's support link, Help shows «Contact support»), `routeMatches`.

### `useTour`

Runs a tour or walkthrough: a cut-out around each part and a card («2 of 4», Back, Skip, Next). Declared guides go
through `startGuide`; this directly is for a demo whose progress stays in the browser.

```ts
useTour().start({ id: 'kit-demo', steps: [
  { title: __('A short tour'), text: __('Escape skips it.') },          // no part: centred
  { anchor: 'split-button', title: __('One act, and its relatives'), side: 'bottom' },
] })
```

`TourStep`: `{ anchor? (data-guide), target?, title, text?, side?, align?, padding?, route?, until? (an act to wait
for) }`. `TourDefinition`: `{ id, steps, walkthrough?, memory? (browserMemory), onEnd? }`. Controller: `start`,
`startOnce`, `next`, `back`, `advance`, `skip`, `leave`, `finish`, `stop`, `seen`, `forget`. A tour dims the page, a
walkthrough leaves it working; a missing part is awaited 3 s, then skipped (tour) or centred (walkthrough). **Gotchas:** «2 of 4»
counts only steps that can show; navigating stops a tour without remembering it. Helpers: `createTourController`,
`nextShownStep`, `stepPosition`, `findAnchor`.

Also, in short:

- `TourHost`: **By path, mounted once in `App.vue`** (`kit/guides/TourHost.vue`). Draws what `useTour()` runs.
- `GuidesHost`: **By path, mounted once in `App.vue`** (`kit/guides/GuidesHost.vue`). Reads the person's guides, starts the one asked, offers a page's tour once on a first visit, marks new things «New», draws Help (side sheet; bottom sheet on a phone). Quiet on routes with `meta.guides === false`, the blank layout, and for guests.

### `HelpPanel`

Help's content: this page's guides («Show me», «Read the steps»), First steps, What's new, «Contact support» (the
company's link, `guideSupport`), every guide by module. No assistant here: its one door is the shell's ✨ (decision 0062). `GuidesHost` mounts it: a page opens Help with `guides.helpOpen = true`. Props `page` (route name,
required), `tab`, `phone`; emits `home`.

### `NewsCard`

What is new, once, to people who were members before it (the server decides). «Show me» starts its guide.

`variant`: `'sidebar'` (the sidebar's foot) or `'inline'` (top of Home on a phone). Draws nothing without news. **Live:** `layouts/nav/AppSidebar.vue`, `pages/Home.vue`.

### `ChecklistCard`

Getting started: the steps that make a new workspace useful, how many are done, the next one the only emphasized act.
**Must:** a step is ticked by the server when its act is done; the card never offers a tick by hand.

```vue
<ChecklistCard :title="__('First steps')" :groups="groups" dismissible @dismiss="hide" />
```

Props: `title` (required), `description`, `steps` (`{ key, label, description?, done, meta?, action?: { label, route?,
onClick? } }[]`), `groups` (`{ key, title, steps }[]`, wins over `steps`), `dismissible`, `dismissLabel`. **Event**
`dismiss`. **Slot** `step { step }`. **Live:** `components/onboarding/FirstStepsPanel.vue`.

## Opening a section

### `SectionHome`

The page a module may give its menu section, opened from the section's name and its rail icon (decision 0065). A home,
not a dashboard: Home narrowed to the module. Optional: declare it only when it serves.

```vue
<SectionHome module="qualifications">
  <template #work><ExpiringSoon /></template>
</SectionHome>
```

The route: `meta.module` and `meta.sectionHome: true`, no `nav`; one per section. Props `module` (required), `title`
(default the section's label), `badge`. Slots, each given `{ phone }`: `work` (overdue, expiring, waiting, after what is
assigned to the reader on the module's records), `figures` (the figures the module already gives Home), `recent`
(replaces «Opened last», the module's records opened in this browser, from the one store of recents ⌘K reads too). Order: assigned, `#work`, the module's first
steps, `#figures`, `#recent`. A part with nothing to say says a quiet line or nothing. **Never** a `KpiStrip` of its
own. When a section gets one and what goes in `#work`: [home-and-figures.md](home-and-figures.md#3-a-sections-home).
**Live:** `pages/dispatch/DispatchHome.vue` (`/boilerplate/dispatch/home`).

## Seeing the brand

Decision [0043](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0043-i-due-marchi.md). **Must:** the server decides which brand leads where;
the page reads a place (`brandPlace('sign_in')` from `@/composables/useBranding`: `{ place, mode, lead, second, line }`)
and draws it. Engine and rules: [brand.md](brand.md). **Live:** `/boilerplate/kit/brand`.

### `BrandMark`

A brand's square mark where room is small (sidebar head, rail): always a rounded square, never cropped; on dark a mark
that does not read sits on the light plate, and every mark has a faint ring there; without a mark, the brand's
initials on its colour (`color`, `on_color` from the server), on gray when it has none (decision 0072).

```vue
<BrandMark :brand="place.value.lead" size="lg" :label="place.value.lead.name" />
```

Props `brand` (required), `size` (`2xs | xs | sm | md | lg | xl` = md: 14, 16, 20, 28, 40, 48 px; `2xs` is the second
brand under the bar's name and the product beside its small lines, `sm` the second on the rail, `md` the bar's lead),
`label` (without it `aria-hidden`: write the name beside). The plate `--brand-plate` is a fixed light colour on purpose
(an accepted exception to the tokens). **Never** a brand in an `Avatar` or a circle: a circle is a person.

### `BrandLogo`

A brand's full logo: the dark version in the dark theme, or the light one on the plate; no logo → the name as a wordmark.
The image sits on the left, never cropped.

```vue
<BrandLogo :brand="place.value.lead" height="lg" />
```

Props `brand` (required), `height` (`bar | sm | md | lg` = md: `h-7` at most 176 px wide — the shell's bar and the
phone's «Works for» card —, `h-6`, `h-8`, `h-12`). **Gotcha:** `size="lg"` is silently ignored; the prop is `height`.

### `BrandHead`

The brand at the top of the shell's bar (decision 0072): it says where the person is, a click goes Home, it opens no
menu. What it wears is the place's: the product leading (its 28 px mark and name; in the mode «both» under it the
company's 14 px mark and name, in gray), or the company leading (its wide logo, else its mark and name, else its
initials on its colour and its name). A long name is cut with «…», whole in a Tooltip.

```vue
<BrandHead :place="brandPlace('sidebar').value" :to="{ name: 'Home' }" collapsible v-model:collapsed="folded" />
<BrandHead :place="brandPlace('rail').value" :to="{ name: 'Home' }" compact />   <!-- the rail, the folded bar -->
```

Props `place` (required), `to` (required: Home), `compact` (the lead's mark alone, its name in a Tooltip), `collapsible`
(draws the menu's fold at the right, `lucide-panel-left-close`/`-open`, Tooltip «Collapse (⌘B)»), `v-model:collapsed`.
**Never** a `Dropdown` around it, never `SidebarHeader` (its prefix clips a wide logo to 28 px, and with menu items it
is a menu). **Live:** `layouts/nav/AppSidebar.vue`, `/boilerplate/kit/brand`.

### `PersonMenu`

The person at the foot of the bar and their menu (decision 0072): `Avatar` (photo, else initial on gray), the name and
the e-mail cut with «…», `lucide-chevron-right`; a click opens a frappe-ui `Dropdown` up and to the right. The menu
starts with a head that is not an entry (photo 40, name, e-mail) and ends with a small line of the product (the place
`account_menu`'s line, else «{product} · version {x}»).

```vue
<PersonMenu :name="session.full_name" :email="session.email" :image="session.user_image"
  :options="useAppMenu()" :place="brandPlace('account_menu').value" :product="screenBrand.ours" :version="v" />
```

Props `name` (required), `email`, `image`, `options` (required: frappe-ui `Dropdown` groups; an option with `current`
shows that value and a chevron beside its label, a `selected` one in a submenu is ticked), `place` (required),
`product` (required, `brand.ours`), `version`, `compact` (the photo alone, 28 px: the rail, the folded bar). The shell
wraps it once with its own entries (`layouts/nav/PersonFoot.vue`); a product never writes a second account menu.
**Live:** `layouts/nav/PersonFoot.vue`.

### `RailFoot`

The foot of the rail and of the folded bar (decision 0072), from the top: the menu's fold, the second brand's 20 px mark
with its name in a Tooltip (the mode «both»), the person (default slot).

```vue
<RailFoot :place="brandPlace('rail').value" :collapsible="sectionHasSidebar" v-model:collapsed="menuCollapsed">
  <PersonFoot compact />
</RailFoot>
```

Props `place` (required), `collapsible`, `v-model:collapsed`; slot `default` (the person). **Live:**
`layouts/nav/AppRail.vue`.

### `BrandPair`

A place's two brands: the lead first and larger, the second smaller (mark and name, never a second wide logo).

```vue
<BrandPair :place="place.value" stack height="lg" />   <!-- sign-in: second under the first -->
```

Props `place` (required), `stack`, `height`. **Gotcha:** it does not draw `place.line` («Made with …»); write it where
needed. **Live:** `pages/auth/SignIn.vue`.

## Internal files

Not pieces of a page (never imported by one): `display/StepIndicator.vue` and the logic files under each piece,
`layout/room.ts` (`PHONE_ROOM` 640, `TABLE_CARDS_ROOM` 560), `mobile/sheetDragGuard.ts` (installed in `main.ts`),
`navigation/{tour,palette,recordSearch,scrollspy,overlay}.ts`, `feedback/routeProgress.ts`, `guides/{guides,routes}.ts`.

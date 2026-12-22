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
- [Working in the field](#working-in-the-field)
- [Finding anything: the command palette's model](#finding-anything-the-command-palettes-model)
- [Learning the product](#learning-the-product)
- [Opening a section](#opening-a-section)
- [Seeing the brand](#seeing-the-brand)
- [Internal files](#internal-files)

The pieces of `@/kit` that **show** something (`kit/display`, `kit/reports`, `kit/activity`,
`kit/brand`), that **answer** the person (`kit/feedback`) or that **hold the page together** (`kit/layout`,
`kit/navigation`, `kit/mobile`, `kit/guides`, `kit/field`); also `DayStrip` and `LevelBadge`. Design first, then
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
[layout](#arranging-the-page) · [field](#working-in-the-field) · [palette](#finding-anything-the-command-palettes-model) ·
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
<DayStrip v-model="day" :today="today()" :busy="busy" start="today" />   <!-- a day in the field: today and the next six -->
```

Props: `v-model` (`'YYYY-MM-DD'`, required), `today` (required: `today()` of `kit/time.ts`), `busy` (`Set<Day>`),
`header` (default `true`; `false` where a `PeriodBar` above it already moves the day, as in the Planner's phone form: one
period control, the strip only picks a day of the week), `start` (default `'week'`: the calendar week, from the locale's
first day; `'today'`: today and the six days after it, the arrows «7 days earlier» and «7 days later» moving in sevens
counted from today — for a day that looks ahead, a person's work in the field, where the days of this week already gone
are not what they open on). `firstDay(day, today, start)` (exported by the file) says the first of the seven days shown.
A `radiogroup` «Day»; each day is its own Tab stop.
**Live:** `pages/dispatch/MyDay.vue`, the Planner on a phone (`/kit/planner`), `start="today"` on `field`.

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

Props: `status` (null: `EmptyValue`), `size` (`sm` · `md` · `lg`, `md`), `context` (gettext, `'Status'`), `label` (the words,
already translated, when the status's column says them: a record's `statusFace.label`), `theme` (its column's colour; the
colour is otherwise keyed on `status`, never on the words). Drawn by `ValueFace`. Map (`statusThemes.ts`): **blue**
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
service.»). **Gotcha:** only on what the demo fakes, never on a real AI result (that is `AiTag`). The demo's banner,
path and guide are the shell's (`components/demo/`), not the kit's.

### `AiTag`

What comes from an AI is violet with the sparkles, everywhere (decision 0109 §3; NPM2: «per l'IA usa un colore che si
nota che è IA»). `AiTag` is the sign beside a block an AI made or reads: a document read by the AI, a summary it wrote,
the proposals of a reading. Under a field an AI wrote: `AiMark`; an AI's proposal for an empty field: `ProposedValue
from="ai"` (kit-forms.md).

```vue
<AiTag />
<AiTag :text="__('Read by the AI on 21 Dec: check each value against the PDF.')" />
```

Props: `text` (a tooltip: what it did, what to check). The colours are `AI_CHIP`, `AI_GROUND` and `AI_ICON` from `@/kit`,
for a block of one's own that holds what the AI did (a reading's panel). **Never** the sparkles or the violet chip on what
an AI did not do; never a value an AI wrote into a decisive field without its mark.

## Reading what happened and what changed

### `ActivityTimeline`

What happened on a record, oldest first: comments (author, time, «edited») and changes (from → to, a field set, a file
added); own comments can be edited and deleted. On a real Frappe document the record page draws it already: its
activity (`activity` in the declaration) turns getdoc's docinfo into these entries with `activityOf` (comments, changes,
files, assignments, workflow steps, in Italian) and writes comments as Frappe's `Comment`. Use this piece by hand only
for a history that is not one document's (another source, several records, a dashboard's «Recent activity»).
`@framework/ui`'s `ActivityTimeline` is not used: some of its words are English and its composer's are not translated.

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
`duration`, `target` (a stopwatch's time to reach, in ms: «Running · target 10:00» beside its state, a thin bar filling
toward it, then «Reached · 10:00» and the clock in green, counting on past it), `controls` (on for stopwatch and
countdown), `compact`, `size` (`md`), `hours` (`'always'`; `'auto'`: `mm:ss` under an hour), `label`. The ring at the
target, wherever the person is, is not the `Timer`'s: a wait that rings is kept (`useKeptTimer`, [Working in the
field](#usekepttimer)). **Events** `start`, `pause`, `reset`, `done`. **Slot** `actions { status, elapsed, value }`.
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

### `NetworkPill`

The network always in view, as a pill in a bar (decision 0082), with what the device holds that has not reached the server:
gray «Online»; blue «Sending… 3»; amber «Offline since 10:42 · 5»; red «1 to fix» (refused, or changed meanwhile: it comes
first, and without the network both are said: «Offline since 10:42 · 1 to fix»). On a phone (below `sm`, the shell's line
between phone and computer) the words the icon already says are cut, so the bar's title keeps its room: the wifi-off icon
and «10:42 · 5»; the red circle and «1», with the wifi-off icon after it without the network; «Online» and «Sending… 3»
stay as they are. The words whole are in the pill's accessible name and at the top of «To send». A tap opens «To send» (a `BottomSheet` on a phone, a `Dialog` on a computer): the state in one sentence, then
**To fix** (the server's words; a refusal offers «Retry» and «Discard…», asked with `ask.danger` — when the product
discards other acts with it, the question names them, «With it go 2 acts that depend on it: «Line W-01» and «Line
W-02»…», and the answer counts them all, «Discard all 3»; a conflict «Keep the server's» and «Put mine back»; «Open» where the item says where to correct it), **On this device** (with the real time of
the fact) and **Arrived today** (with the server's answer). The first time the network goes in a page's life the whole
offline sentence shows for five seconds under the pill that follows the browser (never under one with `online` forced). The
moment of the loss is the page's one (`network.since`, one watcher for every pill: `watchNetwork`), so two pills never
disagree. The queue's acts run through `attempt`: a refusal of the product's is said in a toast and the list stays. Every
target is 44 px or more (the pill, Retry, Discard, Keep the server's, Put mine back, Open). The shell's `focus` frame draws it in its bar; the office's pages keep
`OfflineBanner` (there the network is rarely the subject). When the network comes back, the band under the bar says what
went and what arrived ([`NetworkReturn`](#networkreturn)), and opens the same «To send» (`NetworkSheet`, the kit's own:
each piece holds its own open state). Not a badge with a number (it says nothing when all is fine).

```ts
// src/product.ts, once: the product's queue as the kit reads it (kit/feedback/network.ts)
import { setNetworkQueue } from '@/kit'
setNetworkQueue({
  items: computed(() => outbox.acts.value.map((a) => ({
    id: a.uid, label: a.label, at: a.happened_at, words: a.error,
    state: a.status === 'done' ? 'arrived' : a.status,          // waiting · sending · refused · conflict · arrived
    open: a.route ? () => router.push(a.route) : null,
  }))),
  retry: (id) => outbox.retry(id), discard: (id) => outbox.discard(id),
  keepTheirs: (id) => outbox.discard(id), putMineBack: (id) => outbox.amend(id, { force: true }),
  dependants: (id) => outbox.after(id).map((a) => a.label),   // what discard(id) removes with it
})
```

```vue
<NetworkPill />                                        <!-- the product's queue, the browser's network -->
<NetworkPill :queue="demoQueue" :online="false" />     <!-- a catalogue or a test: its own -->
```

Props: `queue` (`NetworkQueue | null`; by default the product's, `networkQueue`), `online` (force the state; by default the
browser's, `useOnline`). `NetworkQueue`: `items` (a ref of `WaitingItem[]`: `{ id, label, state, at?, words?, open? }`, `state`
one of `waiting`, `sending`, `refused`, `conflict`, `arrived`), and the acts it lets the person do — `retry`, `discard`,
`keepTheirs`, `putMineBack` — each `(id) => unknown`, awaited; an act left out is not offered. `dependants` (optional,
`(id) => readonly string[]`): the labels of the queued acts the product's `discard(id)` removes together with this one
(the lines judged after an arrival); the question names the first five and counts the rest. Left out or empty, the act
goes alone and the question is the plain one. The kit removes nothing itself: the product's `discard` does what it said. Without a queue the pill says
only whether the network is there. Pure helpers: `networkState(online, items)` (`{ kind, theme, toFix, waiting }`),
`waitingGroups(items)`, `discardQuestion(label, dependants)` (`{ title, message, confirmLabel }`), `setNetworkQueue(queue | null)`, `network` (`{ online, since, telling }`). `at` may be a Frappe
datetime (read in the site's zone, `parseFrappeDate`), a `Date` or ms; it is said on the person's clock. **Rules:** the queue is the product's (how an act is stored, sent,
merged); the kit never sends anything. A state is never only a colour: the pill's words and its `aria-label` («Offline since
10:42, 5 waiting on this device: open what is to send») say it. **Gotcha:** the pill's root is a `div` with the sheet beside
it: a `class` goes to the `div`. **Live:** `field` (the bar's pill over the page's pretend queue, and the four states side by
side).

### `NetworkReturn`

The network back, said (decision 0082): when the network returns and things waited on the device, a short band — first
«Network back: sending 3 things…» (blue) while they go, the pill counting down beside it; then «3 things arrived» (green)
or «2 things arrived · 1 to fix» (red) with «Open the queue», which opens «To send» (the pill's sheet). With nothing to
fix it goes by itself after eight seconds; with something to fix it stays, its counts following the queue (a refusal
retried and arrived moves to «arrived»), until nothing is left to fix, then goes the same way; the network gone again
takes it away. Only the acts that waited when the network came back are counted — one done meanwhile goes at once and is
not news; nothing waited, nothing is said. An act that leaves the queue while on its way counts as arrived (a product
that lists no «Arrived today»). frappe-ui's `Alert` says it to a screen reader (politely; at once when something is to
fix); «Open the queue» keeps the Alert's look with a glove's 44 px target around it. **The shell draws it**: in the `focus` frame's head,
under its bar (in view while the page scrolls), and at the top of an office page (`ConnectionBanner`, where the offline
banner was): a page never mounts one. Why a band and not a toast: a toast is small, low where the thumb's `ActionBar` is,
gone while the person looks at the line, and cannot keep «1 to fix» in view; the sheet opened by itself would cover the
work for news that is mostly good; the pill alone going gray says nothing of what arrived.

```vue
<NetworkReturn />                                  <!-- the shell's: the product's queue, the browser's network -->
<NetworkReturn :queue="demoQueue" :online="on" />  <!-- a catalogue or a test: its own -->
```

Props: `queue` (`NetworkQueue | null`; by default the product's), `online` (force the state; by default the browser's).
A `class` goes to the band. Without a queue nothing ever waits and it never shows. Pure helpers in
`kit/feedback/network.ts`: `networkReturned(items)` (the acts waiting now, `ReturnState` `{ phase: 'idle' | 'sending' |
'done', ids, arrived, toFix }`; `RETURN_IDLE` when none), `followReturn(state, items)` (done once none is going; while
done the counts follow the queue; the same object when nothing changed), `returnWords(state)`. **Live:** `field` («Lose
the network, then get it back»: three lines go, the server refuses one; an e2e's `setOffline` does the same).

### `JobProgress`

A long job the person started (past ~10 s): what it is, how far («120 of 480 customers · about 2 minutes left»), Stop,
and a result that stays (what failed and why, Retry). Not a server-tracked task (`TaskProgress`).

```vue
<JobProgress :title="__('Importing customers')" :done="n" :total="480" :status="status" :started-at="startedAt"
             :failures="failed" :unit="__('customers')" @stop="stop" @retry="retry" @dismiss="hide" />
```

Props: `title`, `done`, `total` (0: no bar), `status` (`queued` · `running` · `stuck` · `done` · `failed` · `stopped`),
`startedAt` (gives the time left), `failures` (`string[]`), `unit` («items»), `message`, `error`. **Events** `stop`
(while queued or running; «Cancel the work» while stuck), `resume` (Resume while stuck: nothing runs the job any more, `message`
says it; decision 0084), `retry` (rows failed, or failed without `error`), `dismiss` (once ended).

Also, in short:

- `RouteProgress`: **By path, mounted once in `App.vue`.** The thin bar while the router navigates: shows after 150 ms, creeps to 90 %, fills and fades; still with reduced motion. `startProgress()` / `finishProgress()` show it for other work (no counting: the first finish ends it). `progressReducer` is its pure state machine. An approval route as it goes is `ApprovalRoute` (kit-domain.md).

### `ask`

**By path** (`@/kit/feedback/ask`). A question from code, with frappe-ui's `dialog.confirm` / `dialog.danger` /
`dialog.prompt` arguments, drawn by `WindowFrame` (size `sm`; on a phone from the bottom, like every window) from
`AskHost`, mounted once in `App.vue`. Buttons only for outcomes: the answer (solid, last) and an optional second
answer; no Cancel button (×, Esc, a click outside run `onCancel`). `ask.prompt` is the question with fields (a reason,
a name, a day: text, textarea, checkbox, and `select` / `combobox` drawn as `ChoiceField`; `required`, `validate`); something written asks before closing. Decisions
[0025](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0025-un-modo-solo.md) D5 and [0096](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0096-le-finestre.md).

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

### `OffButton`

A button that, off, says why (decision [0086](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0086-il-blocco-dove-si-agisce.md)): a
disabled frappe-ui `Button`'s own `tooltip` never shows, so this one wraps it. Not a record's act (the declaration's
`disabled` reason, `RecordPage`), not a menu item (`SplitButton`'s `reason`), not an act that calls the server and
waits (its `loading`, never off for «invalid»: Save is never disabled, founding rule 12).

```vue
<OffButton variant="solid" :label="__('Import')" :disabled="!rows.length"
  :why="!rows.length ? __('No row can be imported: every one has an error') : null" @click="run" />
```

Props: `disabled`, `why` (the reason, in words), `whyBelow` (the reason written under the button: where the cause is
not beside it, and on the phone, which has no hover); everything else (label, icons, variant, size, loading, `@click`)
goes to the `Button`. Off with a `why`: the button keeps its words and look and takes no click; a focusable span around
it carries the tooltip (hover and keyboard focus) and `aria-describedby` to the reason. Off without a `why` it is a
plain disabled `Button`: give the reason. **Slots:** the default (the label). **Gotchas:** the attributes and class go
to the wrapper when off, to the `Button` when on. **Live:** the rules' catalogue (`/boilerplate/kit` › Rules).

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

### `ActionBar`

The bar fixed at the bottom of the screen, under the thumb (decision 0082): **one solid act** — the next step, in words that
say what it does («Start MT», «I have arrived», «Next ›») — and **at most one second act**, outlined, before it («Wasted
trip…»); above them one line of where things stand («Saved on this device at 10:42»). Targets 56 px, for gloves. At the
screen's bottom edge — the `focus` frame says so with `provide(actionBarAtEdge, true)` (`kit/mobile/edge.ts`), a bar alone
with `edge` — it keeps clear of the phone's own bars (the safe area under it) and rises above the keyboard
(`kit/mobile/keyboardInset.ts`: iOS shrinks only the visible area); over the office shell's tabs it adds neither (the tabs
keep the safe area). A field the person types in stays above it (`data-keep-clear`, `useKeepInView`). **A gloved double
tap never starts the act that took the first one's place**: acts that come in within 400 ms of a tap on the bar —
another `key`, or other words where there is none — fade in and take no tap until those 400 ms from the tap are over
(`data-act-arriving`; no pointer, so a finger's tap meets a button visibly still coming in, and an e2e's click waits for
it). The same act with new words (its own save: «Sign · 2 missing» → «Sign») and acts the page changes without a tap on
the bar (a line judged, a save, the network) take a tap at once. So give each act its `key`: it is what says «the same
act». **Nor does a double tap run the same act twice when it has moved on to another thing**: `on` says what the act is
on («Next» on W-03), and after a tap the same act on another thing («Next» on W-04, the same words under the same
finger) is held for the same 400 ms from the tap — no pointer, no press, `data-act-arriving` —, but nothing fades: a
quick person sees no flicker at each step and waits for nothing, since no tap that soon can come from having seen the
next thing. A tap that lands on it then (on the bar, since the act takes no pointer) fades it in over what is left: the
tap held is seen. `OneByOne` gives its next act `on` by itself; a page's own bar gives it where its one act walks through
things (the next film, the next bin). Why, for a person in the field: a dropped tap is never silent (the act is seen arriving), the guard is as short as
a double tap and only where one can land; a guard of a fixed half second after every change dropped deliberate taps after
a save without a sign, and none at all let «I have arrived» run on into «Start MT»; a key per thing («next:W-04») would
fade the busiest button at every step and make it look new when it is not. In the `focus` frame every page
ends with one; on a phone it is also the foot of an office page whose one act is the next step of the person's work
(`MyDay`'s Start and Finish). Not a record's solid act (`RecordPage` pins its own), not a menu (`⋯`,
`ActionSheet`), never two bars on a screen.

```vue
<ActionBar
  :act="{ key: 'arrived', label: __('I have arrived'), run: arrive, loading: busy }"
  :second="{ key: 'wasted', label: __('Wasted trip…'), run: openWasted }"
  :note="savedWords"
/>
<ActionBar :act="{ label: __('Sign MT'), blocked: missing ? __('First fix the {0} things above', [missing]) : null, run: sign }" />
```

Props: `act` and `second` (`BarAct | null`: `{ label, icon?, iconRight?, run?, to?, href?, loading?, blocked?, aria?, key?, on? }`
— `to` a route, `href` a link out; `blocked` is why it cannot be done now: the button stays, dimmed, and the words stand
above it in amber — never a silent disabled; `aria` the name when the words do not say on what; `key` → `data-act`,
and what makes two acts the same act; `on` what the act is on, where the same act moves from thing to thing), `note` (the line above), `tone` (the note's colour from its meaning, `gray` by
default), `edge` (at the screen's edge; by default the frame's `actionBarAtEdge`). **Slots** `lead` (small controls before the
acts: `OneByOne`'s ‹ and «3 of 14»), `note` (the line drawn by the page: `OneByOne`'s «W-03 · Acceptable · Undo»). The root
is `sticky bottom-0`: put it last in the page's column, inside the scroller. **The toasts rise above it**: while a bar
is on the page it puts its height on the root (`kit/mobile/toastClearance.ts`: `--npm2-action-bar-height` and
`data-npm2-action-bar`, the tallest bar's, with the safe area it keeps and the keyboard it rises over), and its own
unscoped style adds that to the toaster's bottom offset — over the shell's tabs where there are tabs; a page without a
bar changes nothing. Never lift the toasts by hand. **Live:** `field`, `pages/dispatch/MyDay.vue`.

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

### `AppPage`

A page of its own — an overview, a section's home, a tool, a settings screen that is no record — with its header, width and
tabs (decisions 0092, 0099: one of three headers, picked first, never written by hand). Not a list (`CollectionPage`), not a record (`RecordPage`); never a `max-w-*` or a `PageHeader` by hand.

```vue
<AppPage :title="__('Rossi warehouse')" header="title" frame="menu" width="wide" :tabs="tabs">
  <template #actions><Button :label="__('Share')" /></template>
  <template #tab-overview>…</template>
  <template #tab-costs><DataTable v-bind="costs" /></template>
</AppPage>
```

| Prop | Values | When |
|---|---|---|
| `header` (required) | `bar`: the level above (`back` or `meta.up`) / the title in the shell's bar, the page's only title; the work starts under it. Live with a free body: `/boilerplate/kit/dashboard` (a dashboard), `/boilerplate/kit/board` (a board of rounds) | a page to do something (a list of one's own, settings, a form, a procedure, a tool) and **every body designed freely** |
| | `title`: the title in the page (24 px, 20 on a phone), `status` (+ `statusContext`, `statusLabel`: a record's `statusFace.label`), `subtitle` (one line of facts); no tile before it, an `icon` is not drawn; the bar shows the level above and the acts, the title climbs into it on scroll | one thing that is no kit record, seen whole: a plant, a summary, a section's home — the same header `RecordPage` draws for a record |
| | `hero`: a band tinted by `tone` (a `Theme`, `blue`) with the area's `icon`, the title (24 px) and 2–4 `figures` (`Kpi[]`) written on the band, no boxes (`KpiStrip bare`), the tabs on its edge | an area's home, a portal, a profile: at most one per area, never on a list, a form or a record; its figures not repeated below |
| `frame` (required, chosen with the header; `CollectionPage` takes the same) | `menu`: beside the menu · `expand`: beside the menu, «Full page» in the bar opens it without the menu and «Exit full page» brings it back (`?full=1`; Back and Esc come back; a computer's only) · `full`: always without the menu, ✕ in the bar (and Esc) back where one came from or to `back` / `meta.up` | `menu` almost always, a dashboard too · `expand` a wide body some people want whole at times: a board, the week's plan, a wide sheet, the office's TV · `full` a tool (`ToolPage`). `expand` and `full` take the Bar |
| `width` | `narrow` 672 · `normal` 940 (default) · `wide` 1240 · `full` (content; `PAGE_WIDTH` adds the gutters) | a form, a procedure · most pages · dashboards, three columns · dense tables, the plan, a board. On a phone always whole |
| `tabs` | `PageTab[]`: `{ key, label, icon?, count?, tone?: 'red', countLabel?, can?, guide? }` | two distinct areas or more (0060); the tab lives in `?tab=`, a panel loads on first open and stays |
| `tabsAt` | `top` (default, up to 7) · `side` | `side` past 7 or for areas that are pages of their own; on a phone `side` becomes a list opening each area, ‹ back |
| `back` | a route | the level above, when `meta.up` does not say it |

**Slots** default (no tabs), `actions` (always in the bar, whatever the header), `lead` (under the title or the hero's
figures), `tab-<key>`. **Rules:** icons on every tab or none, lucide with a meaning; the count counts things, red only for
what is late or waits for someone (`countLabel` says it to a screen reader); never tabs to switch a view (founding rule
30), a list's tabs stay its queues (0074). `pageProblems` warns in DEV on a mix of icons, a single tab, more than 7 on top,
red without a count, a hero's figures out of 2–4, figures on another header, an icon on a `title` header, `expand` or
`full` without the Bar. **The tab that
opens** with none in the address is the first that has something: a `count` of 0 is passed over (decision 0099 §4). **The frame is the page's**, never the route's (no
`meta.layout: 'full'`): `kit/page/frame.ts` tells the shell to drop the menu and the phone's nav; never a list that
would fit in the shell, and the field keeps its `focus` frame. **Gotchas:** on a phone the `title` and `hero` headers draw no second
`h1` (the bar has it); the phone's bar holds the title and two icons at most, so acts there are icon Buttons with a
`label`. **Live:** `/boilerplate/kit/page` (the «Try» menu: every header, width and kind of tabs).

### `ToolPage`

The tool where a composed thing is made (decision 0095 §6, the Builder recipe): a book, a report, a dashboard, a print
layout. The frame is the kit's, what is inside is the domain's: always `full` (it passes `frame="full"` to `AppPage`);
the route's `meta.up` (or `back`) is where ✕ goes.

```vue
<ToolPage :title="book.title" :status="book.status" :subtitle="`${book.job} · ${book.template}`" v-model:chosen="open"
          :pieces-label="__('Index')" :properties-label="__('The chosen section')" ground="gray">
  <template #actions><Button variant="solid" :label="__('Issue', null, 'Verb')" @click="issue" /></template>
  <template #pieces><BookIndex … @choose="open = true" /></template>
  <BookPages … />
  <template #properties><SectionPanel … /></template>
</ToolPage>
```

| Prop | Values | When |
|---|---|---|
| `title`, `status` (+ `statusContext`, `statusLabel`), `subtitle` | in the bar (`AppPage`'s `bar`: the status beside the title, the line on a wide screen) | what is being made, its state, what it belongs to |
| `chosen` (`v-model`) | a piece is open | on a phone: the work area and the properties instead of the pieces, «‹ <pieces>» back |
| `piecesLabel`, `workLabel`, `propertiesLabel` | the panes' names | said to a screen reader; the phone's ‹ |
| `ground` | `base` (default) · `gray` | `gray` for a preview of sheets or cards set apart |
| `readOnly` | no Undo and Redo | the tool seen in Read or Review |
| `back` | a route | where ✕ goes when `meta.up` does not say it |

**Slots** `pieces` (left: the outline, what can be added), default (the work area), `properties` (right; without it two
panes), `actions` (the bar, after Undo and Redo: the one solid act is this person's next step, the rest behind a ⋯).
**Undo and Redo** are the page's (`usePageUndo`): each change the tool makes records one step,
`undo.push(label, { undo, redo })`, and the toast says what was undone; Ctrl/⌘+Z works outside text fields. **Saving**
is rule 12: a change of an existing thing saves at once. **Gotchas:** each pane scrolls by itself under the bar
(`useFillHeight`), so a pane never sets its own height; the panes have no padding of their own except the properties':
the pieces and the work area set theirs. **Live:** `/boilerplate/kit/tool`.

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

## Working in the field

A task done only on site — doing, not managing: a technician's or an inspector's day, an inspection's lines, a count, a
checklist — has its own flow in the shell's `focus` frame (founding rule 18, decision 0082). The frame is the shell's
(`layouts/FocusLayout.vue`): no menu; a thin bar with ‹ to the level above, the title, `NetworkPill` and the person's face
(«You», and from there the rest of the app); under it the running timers kept on the device (`useKeptTimer`), small, with
«Open», and, when the network comes back, what went and what arrived (`NetworkReturn`); the page under them, ending with its one `ActionBar`; the safe areas kept; on a computer the same in one column. A group of routes enters it by its meta — the children take the parent's:

```ts
{ path: '/field', meta: { layout: 'focus', access: 'field.work', module: 'field' }, children: [
    { path: '', name: 'FieldDay', component: () => import('@/pages/field/FieldDay.vue'), meta: { title: 'Your day' } },
    { path: 'job/:job', name: 'FieldJob', component: () => import('@/pages/field/FieldJob.vue'), meta: { title: 'Job', up: 'FieldDay' } },
] }
```

`meta.up` names the level above (it gets the params its path takes from this page's, never a child's own: `paramsFor`);
none: no ‹ (the day). The frame is drawn on frappe-ui's `MobileShell`: its `<main>` is the app's one scroll area, so the
router's scroll on a new page, a list's infinite scroll and «to the top», and `PageAnchors` work as in the office's shell.
A cold open of a `focus` page draws no shell until its route is known (`App.vue`): the menu never flashes. The demo's
banner and path, the unread dot on the face, the site's read-only state and the product's notices are drawn as elsewhere. `meta.you` the person's page (default `You`). The
connection's banner is not drawn (the pill says it); the product's notices (`places.banners`) and the read-only site are.
The pages build from these pieces and the kit's atoms (`DayStrip`, `TimeSteps` for the hour of what just happened
([kit-forms.md](kit-forms.md#timesteps)), `Timer` and a wait that rings at its target (`useKeptTimer`, below), a form kept on
the device until it is sent (`useKeptDraft`, below), rows of quantities (`QuantityList`, below), `useCamera`, `SignaturePad`,
`NumberInput` (`size="xl"` in the field), `BottomSheet`); the domain's parts (a method's preparation, an indication) are the product's.

**What the device keeps for the person** is one store (`kit/field/kept.ts`): the forms not sent yet (`useKeptDraft`), the
ticks of «What to bring» (`NowCard`) and the timers that ring (`useKeptTimer`) live under the person, in `localStorage`
(`<app>.kept.<user>:<key>`: the product's own), and go together when they sign out — one line, once, in `src/product.ts`:

```ts
places.leaving.push(() => forgetKept())     // forms, ticks and timers go with the person ('@/kit')
```

`forgetTicks()` and `forgetTimers()` still forget only theirs (a product that wrote them keeps working; one `forgetKept()`
replaces both). A device that kept ticks or a running timer in the stores before this one has them taken over once.

### `useFocusFrame`

`useFocusFrame({ title?, up? })` — a page in the `focus` frame says the bar's title and where ‹ leads, while it is mounted;
each a value, a ref or a getter. Unsaid, the route's `meta.title` (translated) and `meta.up` speak; `up: null` takes ‹ away.
The last page to speak owns what it said: a page leaving after the next one spoke takes nothing away.

```ts
useFocusFrame({
  title: () => `${method} · ${line.value.code}`,
  up: () => ({ name: 'FieldJob', params: { job: props.job } }),
})
```

‹ goes back when the page before is the level above (Back and ‹ agree), else it opens it. **Gotcha:** only the `focus`
frame reads it; in the office's shell a page's title is its `AppPage`. The bar's title is no `h1`: the page keeps its
own (founding rule 19). **Live:** `field`.

### `NowCard`

The card of the job at hand at the top of a day on site: «Now · 08:00–12:00» (or «Next»), its state, for whom, where (the
site, the address, the access notes in two lines with «All»), what (the product's lines in the default slot: «MT · 8 lines»),
**What to bring** (a line «2 tools · 2 lots · 2 papers · 0 of 6» opening a sheet of ticks kept on this device under the job's
key: the person's list for the van, never a fact of the company), **Ready offline** (green, or amber with «Load now»,
outlined: the card draws no solid button, the screen's one solid act is the page's `ActionBar`), and
**Navigate** and **Call** as large real links with the address and the number written under them. Work in the house has no
address and no phone: they are not drawn. The acts of the moment are the page's `ActionBar`, never on the card. Not a
record's page, not a list of the day's jobs (the rest of the day goes under it, compact).

A job that is over says so on the same top line, in the product's words and theme: `ended` takes the place of «Now» or
«Next» — «✓ Done · 08:00–11:40» in green, «! Wasted trip · 13:30» in amber — with an icon by theme (a check green, a cross
red, a mark amber, a dash gray; `icon` for the product's own) and the word always written, never the colour alone. The rest
of the card is drawn as before: what it shows of a job over (no «What to bring», no «Ready offline») is the props the page
passes.

```vue
<NowCard :ended="{ label: __('Done'), theme: 'green' }" :start="job.start" :end="job.end" :title="job.customer" … />
<NowCard :ended="{ label: __('Wasted trip'), theme: 'amber' }" :start="job.start" :title="job.customer" … />
```

```vue
<NowCard :start="job.start" :end="job.end" :status="job.status" status-context="Job status"
         :title="job.customer" :place="job.site" :address="job.address" :notes="job.access_notes"
         :navigate="mapsUrl({ point: pointOf(job.lat, job.lng), address: job.address, label: job.customer })"
         :phone="job.contact_phone" :contact="job.contact" :bring="bring" :bring-key="job.name"
         :ready="{ ok: carried, text: carriedWords, act: carried ? null : { label: __('Load now'), run: carry } }"
         @open="openJob(job)">
  <p class="text-lg-medium">{{ __('MT · {0} lines', [lines]) }}</p>
</NowCard>
```

Props: `title` (required), `kind` (`now` | `next`), `ended` (`EndedLine`: `{ label, theme?, icon? }`, `theme` one of
the kit's six, `gray` by default; set, it wins over `kind`), `start`, `end` (a `Date`, ms, a Frappe datetime or `HH:mm`: drawn with
`formatTime`), `status` + `statusContext` (+ `statusLabel`, its words when its column says them) (a `StatusBadge`), `place`, `address`, `notes`, `navigate` (the maps link:
`mapsUrl`), `phone` (as written; the call is `telUrl(phone)`), `contact`, `bring` (`BringGroup[]`: `{ label, summary?, items:
{ key, label, detail?, warn? }[] }`, `warn` draws the detail in amber), `bringKey` (where the ticks are kept; without it they
last the page; kept per person in the store of the kept things, `bring.<job>`, two people on one phone never see each
other's; `forgetKept()` at sign-out, `forgetTicks(key?)` the signed-in person's of one job or all), `ready` (`{ ok, text, act? }`). Every control is 44 px or more («All», «Load now»). **Event** `open`: the whole card becomes a
button under its parts; a tap on text goes to it, a tap on a link or a button stays theirs. **Slot** default: the product's
lines. Attributes go to the card (`data-…`). **Live:** `field`, `pages/dispatch/MyDay.vue`.

### `OneByOne`

One item per screen, for alike things done on the spot one after the other (an inspection's lines, a count's bins, a
checklist, readings). The page draws the item in the default slot; `OneByOne` draws the rest: above it every item as a
segment coloured by its state and «3 of 8 done»; at the bottom an `ActionBar` with ‹ (previous), «3 of 14» (the list of
all items, grouped, each with its state, «To do · N» or «All», a tap to jump) and the next act — «Next ›», «Skip ›» on an
item not done, `finishLabel` on the last. Swiping sideways (touch) and ← → move too (never while the focus is in a field or
in a group that takes the arrows: a `ToggleGroup`, tabs, a menu). After a gesture that settles the item the page calls
`advance` (once the item says its new state): «W-03 · Acceptable · Undo» in the bar, the next item a moment later; Undo puts
it back and returns to it. It moves only if the item still says the same and `canLeave` lets it go: judged again or emptied
by a second tap meanwhile, or held («Not acceptable» without what was found), it stays; `cancel` stops it from the page.
A new item comes with its top in view, and the swipe area pans up and down (`touch-pan-y`) so a phone never cancels the
sideways swipe. A gloved double tap on «Next» moves one item: the act is on the item on screen (`BarAct.on`), so the
second tap of the double tap is held on the item just reached ([`ActionBar`](#actionbar)) — nothing fades and nothing
waits at each step; only a tap within 400 ms of the one that moved is held, and seen when it lands. Before
the end, what is still to do is said: «Finish» with items not done opens their list, each a tap away, with «Finish anyway».
Not a wizard whose answers decide the next question (`FormWizard`), not a list to scan (`DataTable`).

**Passes: the same items gone through more than once** (`passes`), each time for another part of the work — RT's
exposures in the field, then the reading of the films after their development; a count, then the recount; a checklist
before the work, then after it. Each pass (`OneByOnePass`) says its own rules: `stateOf`, `isDone` (what «3 of 12» counts
in it), `skips`, `skipLabel`, `missing`, `title` (the list's heading), `finishLabel` (its end: «End of the exposures»);
what it leaves unsaid is the component's prop. With more than one, `OneByOne` draws **their chooser at its top**: the
passes sharing the width, 56 px high for a glove, each its word over how far it is («Exposures · 12 of 12 ✓», «Reading ·
3 of 12»), the one on screen raised on a gray track — neutral, never an answer's colour, so it never reads as the large
`ToggleGroup` drawn on the item under it. A radio group: one Tab stop, the arrows move between the passes. The progress,
the list, the skip and the end are the pass's on screen; the slot gets `pass`, and the page draws the item for it. The
pass is `v-model:pass` and, with `address` and more than one pass, in the address beside the position (`passAddress`, `pass` by default:
`?pass=reading&line=W-03`, written in one replace); at the start the address's, else the page's (the server says which
pass the work is in), else the first pass with something to do. **Each pass keeps its place**: back in a pass, the person
lands where they left it, else on its first item still to do. The page's `canLeave(item, 'pass')` may hold the item: the
pass stays and the reason is said above the bar. A page may change the pass (`v-model:pass`): no `canLeave` then, the
page decided. `finish(missing, pass)` says which pass ends. **When**: the same items, done again for another part of the
work, each with its own «done». **Not**: a view of the items (rule 30), the list's «To do» and «All» (a filter, in the
list), an item's answer (the large `ToggleGroup`), two jobs on other items (two `OneByOne`s, two screens). A page never
draws its own chooser of a mode over a `OneByOne` (a `TabButtons`, a `ToggleGroup`): the passes are the component's.

```vue
<OneByOne v-model="line" v-model:pass="pass" :items="lines" :key-of="(l) => l.name" :label-of="(l) => l.code"
          address="line" :passes="[
            { key: 'exposures', label: __('Exposures'), stateOf: exposureState, isDone: exposed,
              title: __('Exposures of RT'), finishLabel: __('End of the exposures') },
            { key: 'reading', label: __('Reading', null, 'RT pass'), stateOf: resultState,
              title: __('Reading of RT'), finishLabel: __('End of RT') }]"
          @finish="(missing, pass) => (pass === 'exposures' ? backToTheJob() : toTheEnd())">
  <template #default="{ item, pass, advance }">
    <LineScreen :line="item" :pass="pass" @done="(said, undo) => advance({ said, undo })" />
  </template>
</OneByOne>
```

```vue
<OneByOne v-model="line" :items="lines" :key-of="(l) => l.name" :label-of="(l) => l.code"
          :detail-of="(l) => l.test" :group-of="(l) => l.object" :state-of="stateOf" address="line"
          :can-leave="(l) => (l.result === 'No' && !l.indications.length ? __('Add the indication first') : true)"
          :title="__('MT lines')" :finish-label="__('End of MT')" :note="savedWords" @finish="toTheEnd">
  <template #default="{ item, advance }">
    <LineScreen :line="item" @judged="(said, undo) => advance({ said, undo })" />
  </template>
</OneByOne>
```

Props: `items`, `keyOf`, `labelOf` (required); `detailOf`, `groupOf` (the list's second line and headings), `stateOf` (an
`ItemState` `{ label, theme }` or null: the segment's colour and the list's word), `isDone` (default: it has a state:
«3 of 8 done», the list's «To do», what is still to do at the end), `skips(item)` (leaving it now is a skip, apart from
`isDone`; default: not done — a preparation's screen counts once gone through, and is a skip only while something it
requires is missing), `skipLabel` (the skip's words, «Skip for now»; default «Skip»),
`canLeave(item, to)` (`true` or why not: said above the bar in amber, the screen stays; `to` is `previous`, `next`, `jump`,
`finish` or `pass`), `missing(items)` (what is still to do before the end; default the items not done), `address` (a query key that
keeps the position: Back and a reload land on it), `title` (the list's heading), `finishLabel`, `note` (the bar's line),
`listAct` (`OneByOneAct` `{ label, icon?, run, key? }`: the page's own act at the head of the list, outlined — «Report a
part found» —, `data-one-list-act="<key>"`), `listGroups` (`OneByOneGroup[]` `{ label, rows: { key, label, detail?,
state?, open? }[] }`: groups that are not items to go through, under the items with «All» — «Reported from the field»;
a row with `open` is a button, `data-one-extra="<key>"`; an empty group is not drawn). A tap on the act or a row closes
the list, then runs it: what it opens is never a window over the list. Before the end the list is only what is still to
do, without them. `passes` (`OneByOnePass[]` `{ key, label, stateOf?, isDone?, skips?, skipLabel?, missing?, title?,
finishLabel? }`: above; the chooser `data-one-passes`, each pass `data-one-pass="<key>"` with `aria-checked`, a check
`data-one-pass-done` once it is all done; none or one: no chooser and no pass in the address), `passAddress` (`pass`).
`v-model`: the current item's key (by default the address's, else the first not done). `v-model:pass`: the pass on screen.
**Event** `finish(missing, pass)` (`pass` null without passes). **Slots** default `{ item, index, total, next, previous,
go, advance, cancel, pass }` (`advance({ said, undo?, delay? })`, 1000 ms), `empty`. The reason `canLeave` gave goes as
soon as it is no longer true.
Pure rules in `kit/field/oneByOne.ts` (`swipeOf`, `isOwnKey`). **Live:** `field` (eight MT lines: a clean «Acceptable» moves
on by itself, a «Not acceptable» is held until it says what was found; RT's joints in two passes, «Open RT's joints»).

### `useKeptTimer`

A wait of a few minutes that rings at its target while the person goes on with other work and other screens: PT's
penetrant and developer dwell, a coating that must cure, a test pressure held. The kit keeps what must not depend on the
page that started it: the value on this device for this person (the store of the kept things, `timers`: the product's
own, as its routes are), worked out from the clock, so it runs on between screens and a reload loses nothing; one watcher, started by the shell, that rings once at the target
whatever page is open — the device vibrates and sounds three short tones where it allows (the sound is readied on the tap
that starts it, as browsers ask) —, and again at a target changed, never while paused; the screen kept on while one runs
toward its target (`navigator.wakeLock` where there is one: a sleeping phone rings nothing). The `focus` frame draws every
running timer small under its bar (`RunningTimers`, `kit/field/RunningTimers.vue`): the label, the time against its
target, «Open» to the screen that holds it — blue on its way, green once reached, said once to a screen reader —, except
those the page on screen draws itself (it called `useKeptTimer`). The page keeps what is its own: where the timer is drawn
and what reaching the target writes.

```ts
const dwell = useKeptTimer(`${job}.penetrant_dwell`, {
  label: __('Penetrant dwell'),
  target: () => (minutes.value ? minutes.value * 60_000 : null),
  open: () => ({ name: 'FieldSetup', params: { job }, query: { screen: 'times' } }),
})
// the page writes what reaching it means; `immediate`: reached while the person was on another screen, written on return
watch(dwell.reached, (yes) => yes && writeMinutes(minutes.value), { immediate: true })
```

```vue
<Timer v-bind="dwell.bind" size="lg" @pause="writeMinutes(minutesOf(dwell.elapsed.value))" />
```

Arguments: `key` (unique in the product: the job and what is timed), `{ label, target?, open? }` (each a value, a ref or a
getter; `target` in ms, none a plain kept stopwatch; `open` a route). Returns `value` (the `Timer`'s `v-model`), `bind`
(`v-bind` on the `Timer`: value, target, label), `elapsed` (ms, ticking), `reached`, `status` (`idle` · `running` ·
`paused`), `forget()`. The person's timers go at sign-out with the forms and the ticks (`forgetKept()`, once in
`src/product.ts`); `forgetTimers(prefix)` forgets a job's, `forgetTimers()` all of them. **Gotcha:** call it in the component
that draws the timer — a page that calls it is the page that shows it, and the strip leaves it out there. Not a time on a
job card or a timesheet (`Timer` with a `v-model` of the page's: a record's field). **Live:** `field` (PT's dwell of ten
seconds: start it, then «Start MT»).

### `useKeptDraft`

A field form kept on the device until one act sends it: the end of a day on site (the hours of the crew, the
kilometres, the waits, the materials, the notes), a count, a checklist's notes. The person writes it standing; a call
comes, the phone locks, the browser is closed to free memory: what they wrote is there when they come back, on this
device and for them only, until the act that sends it — or puts it in the product's queue — forgets it. Every change is
kept at once, with its hour; the page says it in the `ActionBar`'s note, «Kept on this phone at 10:42». A form back to
how it started keeps nothing: there is nothing of the person's to lose, and a proposal that moves with the clock (the end
of the day «now») stays a proposal on the next opening.

```ts
const { value: form, note, forget } = useKeptDraft(
  () => (end.value ? `${job}:${end.value.day}` : null),          // null while the page loads: `value` is null
  { initial: () => blankDayEnd(end.value!), accept: (v) => Array.isArray((v as DayEndForm | null)?.hours) },
)
async function confirm() {
  await sendOrQueue(payloadOf(form.value!))                     // on the server, or in the product's queue
  forget()                                                       // sent: the copy goes; a change after it is kept again
}
```

```vue
<NumberInput v-model="form.km.out" size="xl" :label="__('Out, km')" />
<ActionBar :act="act" :note="offline ? __('Without network: it waits on the phone…') : note" />
```

Arguments: `key` (a value, a ref or a getter; unique in the product: the job and the day; null while the page does not
know it), `{ initial, accept? }` (`initial()` is the form at its start, called once the key is known; `accept(value)`
says whether a value read back is still this form — a product that changed the form's shape refuses the old one, and
the form starts again). Returns `value` (a `Ref<T | null>`: the page writes into it deep, `v-model="form.km.out"` once
destructured), `keptAt` (`Date | null`), `note` («Kept on this phone at 10:42», or null while nothing is kept),
`forget()`. It reads again when the key changes (another job, another day) and when the person changes; two people on one
phone never see each other's forms. `forgetKeptDrafts(prefix?)` forgets the person's forms whose key starts with
`prefix` (a job done), or all; `forgetKept()` at sign-out forgets them with the ticks and the timers.

**Which one.** A record's fields saved on Save, in a dialog or an edit page: `useDraft` ([kit-record.md](kit-record.md#usedraft)),
whose `keepCopy` is a copy in the tab offered back with Resume or Discard — an office's question, and a guard that asks
before leaving. A field form sent by one act, often without a network, written over minutes between other work: this —
no question, no guard (leaving loses nothing), the form simply there. An act already sent (or waiting for the network):
the product's queue (`setNetworkQueue`, `NetworkPill`), never a kept form. What the act still lacks is the page's
(`ActionBar`'s `blocked`, from the server's rules where they are). **Gotcha:** it keeps on every change (a phone can be
put away at any moment): a form of a few hundred values is fine, a photo is not — files go through the product's queue.
Not for the office: a page at a desk saves where it is. **Live:** `field` («Open the end of the day»: write, reload, the
rows are still there).

### `QuantityList`

Rows of a quantity each, filled on site: the materials used today, the waits, a count's bins, the lines a person writes
on a day sheet. Each row says what it is, its quantity between − and + of 56 px (`NumberInput size="xl"`: typing stays,
120 is quicker typed than tapped) and a remove of 56 px on the row's top line, away from the + under the thumb; under the
rows the page's usual things, one tap each («+ Developer, can»), and, if the page asks, a word typed («Another
material»). A row removed leaves «Removed: Developer · Undo» in its place for 8 s (`UNDO_MS`): a glove that missed puts it
back with one tap, nothing asked first (founding rule 13). Additions and removals are said aloud.

```vue
<QuantityList v-model="form.materials" :label="__('The materials')" :min="1" :decimals="0"
              :presets="usual.map((m) => ({ label: m.what }))" :other="__('Another material')" />
<QuantityList v-model="form.waits" :label="__('The waits')" :quantity-label="__('Minutes')" :min="15" :step="15"
              :presets="[{ label: __('A wait'), quantity: 30, repeat: true }]"
              :row-label="(w, i) => __('Wait {0}', [i + 1])"
              :make="(from) => ({ key: newRowKey(), label: '', quantity: from.quantity, reason: null })">
  <template #row="{ row, index }">
    <ToggleGroup v-model="row.reason" size="lg" :options="reasons" :aria-label="__('Why wait {0} happened', [index + 1])" />
  </template>
</QuantityList>
```

Props: `label` (required: the group's name for a screen reader; the heading above is the page's), `v-model` (the rows,
`QuantityRow` `{ key, label, quantity }` and the page's own fields), `rowLabel(row, index)` (a row's words when they are
not its `label`), `quantityLabel` (the number's own label, «Minutes»; none: the row's words name it), `min`, `max`, `step`
(1), `decimals`, `presets` (`QuantityPreset[]` `{ label, quantity?, repeat?, icon? }`: a preset already in the list is not
offered again — its row's − and + say how many — unless `repeat`, each tap a new row; a new row starts from the preset's
`quantity`, else `min` above 0, else one `step`), `make(from)` (a new row from `{ label, quantity, preset }`, with the
page's own fields; default `{ key: newRowKey(), label, quantity }`), `other` (the label of a word typed; a word naming a
row there adds one step to it), `otherPlaceholder`, `emptyText` (said while there is no row), `readOnly` (a reason: the
rows as text, «Developer, can · 2», with why; nothing to add or remove). **Slot** `row` `{ row, index }`: the page's own
fields under the number (a wait's why, «To bill the customer»). Marks for tests: `data-quantity-list`,
`data-quantity-row="<key>"`, `data-quantity-value`, `data-quantity-remove`, `data-quantity-removed`,
`data-quantity-preset="<label>"`, `data-quantity-other`. Pure rules in `kit/field/quantities.ts` (`addQuantity`,
`presetsLeft`, `startQuantity`, `newRowKey`).

What the rows mean and what is still missing are the page's: its act says it (`blocked`: «Still missing: why wait 2
happened»). **When**: a handful of rows, each mostly one number, filled standing. **Not**: a document's lines in the
office (`defineLines` + `DataTable :lines`: a table, a pop-up per line, a door, totals); things chosen without a quantity
(`ItemsPick`); one number (`NumberInput size="xl"` alone). **Live:** `field` («Open the end of the day»: the materials and
the waits).

Also, in short (`@/kit`):

- `mapsUrl({ point?, address?, label? }, userAgent?)`: the link that opens the phone's maps on the way there — Apple Maps on
  an iPhone, an iPad or a Mac, `geo:` on Android (the person's maps app, `label` names the pin), Google Maps elsewhere; with
  a point the route to it, without a search for the address as written; null without either. The dispatch example's
  `navigateUrl` is built on it.
- `telUrl(number)`: `tel:` with the digits (a leading + kept), or null without a number. `pointOf(lat, lng)`: a `GeoPoint` or
  null (0, 0 is «not located»).
- `forgetKept()`: everything the device keeps for the signed-in person — forms, ticks, timers —, at sign-out, once, in
  `src/product.ts`: `places.leaving.push(() => forgetKept())`.
- `forgetTicks(job?)`: the signed-in person's ticks of «What to bring», of one job or all.
- `newRowKey()`: a new row's key, for a `QuantityList`'s `make`.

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

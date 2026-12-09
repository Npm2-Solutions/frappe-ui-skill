# Charts — `frappe-ui/charts` (frappe-ui 1.3.0)

**Contents**
- [1. Overview](#1-overview)
- [2. Props every chart shares (ChartBaseProps, types.ts:808-822)](#2-props-every-chart-shares-chartbaseprops-typests808-822)
- [3. Axis charts — BarChart, LineChart, AreaChart](#3-axis-charts--barchart-linechart-areachart)
- [4. DonutChart, PercentageBarChart](#4-donutchart-percentagebarchart)
- [5. FunnelChart](#5-funnelchart)
- [6. HeatmapChart, CalendarHeatmapChart](#6-heatmapchart-calendarheatmapchart)
- [7. ScatterChart](#7-scatterchart)
- [8. SankeyChart](#8-sankeychart)
- [9. NumberCard](#9-numbercard)
- [10. Chrome parts](#10-chrome-parts)
- [11. Custom plots](#11-custom-plots)
- [12. Colors and theming](#12-colors-and-theming)
- [13. Gotchas (ranked)](#13-gotchas-ranked)
- [NPM2: the figures of records come from the server (decision 0052)](#npm2-the-figures-of-records-come-from-the-server-decision-0052)

The eleven charts, the chrome parts, `useChart` & co. Source: `src/charts/` (`types.ts` is the prop source of truth, `docs/*.md`), `style.css`, `core/useChart.ts`.

## 1. Overview

Charts fed by rows (`Record<string, any>[]`) whose columns you name in props (`x`, `y`, `category`, `value`…). Not the v1 `AxisChart`/`DonutChart`/`NumberChart` with a `config` prop (parked in `frappe-ui/experimental`, same names, other API).

Every name below imports from `frappe-ui/charts`, which loads the `--chart-*` CSS.

| Chart | Use for |
|---|---|
| BarChart / LineChart / AreaChart | categories or time; grouped, stacked, combo |
| DonutChart / PercentageBarChart | share of a total (≤ 9 slices) / as one bar |
| FunnelChart | stage drop-off |
| HeatmapChart / CalendarHeatmapChart | value across two categories / per day |
| ScatterChart / SankeyChart | two measures (+ size) / flows source → target |
| NumberCard | one KPI with delta, sparkline, progress |

**Charts draw no card and have no height** (except `NumberCard`): the root is `h-full w-full`. Put each in a `ChartCard` (or a box) **with a height**, or the plot is 0px tall.

```vue
<ChartCard class="h-80"><BarChart title="Sales" :data="rows" x="month" :y="['sales', 'returns']" palette="categorical" @select="(e) => open(e.row)" /></ChartCard>
```

## 2. Props every chart shares (`ChartBaseProps`, `types.ts:808-822`)

| Prop | Notes |
|---|---|
| `title`, `subtitle` | no title/subtitle/actions → no header row; no `subtitle` on NumberCard |
| `loading` | placeholder the size of the plot |
| `error` | `string \| null`; non-empty → error state; wins over `loading` |
| `dir` | default `<html dir>` |

Empty state is derived (no rows, a missing column, no numbers, every series hidden): there is no `empty` prop.
Slots: `#actions`, `#title-suffix`, `#loading`, `#error="{ error }"`, `#empty`; `#tooltip="{ label, items, rows }"` on plotted charts.
Ref `ChartExposed` → `.chart` (ECharts), `undefined` until sized; not on Funnel/NumberCard/PercentageBar.
Numbers print with `Intl.NumberFormat(<html lang> or 'en-US')`. **NPM2: never rely on it** (the site's number format is not the page's language, founding rule 6): give every `format` the kit's formatter — axes, `seriesConfig[key].format`, `tooltipColumns[].format`, NumberCard/Donut/Funnel/Heatmap `format`, a date axis's `xAxis.format` (`formatDate`); see `pages/examples/Dashboard.vue`.

## 3. Axis charts — BarChart, LineChart, AreaChart

One component, three default marks; `BarChartProps` adds `horizontal`.

| Prop | Default | Notes |
|---|---|---|
| `data`, `x` | — | one row = one x (wide) or one point (long) |
| `y` | — | `string \| string[]`: wide = one series per column; long = one value column + `splitBy` |
| `y2` | — | second value axis (not on horizontal bars) |
| `splitBy` | — | long data: one series per distinct value |
| `maxSeries` | uncapped | with `splitBy` only; rest summed into `OTHERS_KEY` |
| `seriesConfig` | — | per series: `label`, `color`, `type: 'bar'\|'line'\|'area'`, `format`, `stackName`, `echartOptions`, and the five flags below |
| `showDataLabels`, `smooth`, `showDataPoints`, `dashed`, `connectNulls` | — | chart-wide defaults of the same |
| `stacked` | — | `true \| 'normalized'` (100%); bars and areas only |
| `hiddenSeries` | legend-owned | `v-model:hiddenSeries` |
| `tooltipColumns` | — | `{ name, label?, format? }[]`, tooltip only |
| `xAxis` | type inferred | `{ title?, type?: 'category'\|'time'\|'value', timeGrain?, format?, echartOptions? }`; `time` when every x is a Date/ISO date |
| `yAxis`, `y2Axis` | — | `{ title?, min?, max?, format?, integer?, echartOptions? }` |
| `palette` | `'sequential'` | `'categorical'`, `'diverging'`, `string[]`; categorical when ≥2 series all lines |
| `referenceLines` | — | `{ value, axis?, label?, labelPlacement?, color?, dashed? }[]` |
| `echartOptions` | — | deep-merged; arrays replace |

Emits `update:hiddenSeries`, `select({ name, value, row })` (click, or Enter/Space on the keyboard cursor). `timeGrain`: `second … year`.
```vue
<BarChart :data="rows" x="week" y="hours" split-by="department" :max-series="5" stacked
  :reference-lines="[{ value: 40, label: 'Target', dashed: true }]" />
```
Legend only with >1 series. Values go through `Number()` (`"12.5"` plots; `''`/`null` is a gap).

## 4. DonutChart, PercentageBarChart

Props: `data`, `category`, `value` (one row = one slice); `maxSlices` (9: the largest 8, rest → `OTHERS_KEY`); `order` (`'size'`; `'rows'` keeps yours); `hiddenSlices` (`v-model`); `format`; `palette` (categorical); `colors` (pin per slice: `{ Overdue: 'var(--ink-red-5)' }`). Donut also `showDataLabels`, `centerLabel`, `variant: 'full'|'half'`, slot `#center="{ label, value, formattedValue, percent? }"`. Emits `update:hiddenSlices`, `select({ name, label, value, percent, rows })`.

## 5. FunnelChart

`data` (one row per stage, in order), `category`, `value`, `format`, `palette`. Emits `select({ name, label, value, row })`.

## 6. HeatmapChart, CalendarHeatmapChart

- Heatmap: `data`, `x`, `y`, `value`, `min`, `max`, `xAxis`/`yAxis: { format? }`, `showDataLabels`, `format`, `palette` (`'sequential'`; `'diverging'` centers on 0). Emits `select({ x, y, value, row })`.
- CalendarHeatmap: `data`, `date` (later row wins on a day), `value`, `start`/`end` (default the data's whole months), `weekStart`, `min`, `max`, `format`, `palette`. Emits `select({ date, value, row })`.

## 7. ScatterChart

`data`, `x`, `y`, `size?`, `splitBy?`, `label?` (needed by `showDataLabels`), `hiddenSeries`, `xAxis`/`yAxis`, `palette` (categorical), `referenceLines` (`axis: 'x'` for quadrants), `format`. Emits `select({ name, x, y, size, label?, row })`.

## 8. SankeyChart

`data` (one row per flow), `source`, `target`, `value`, `vertical`, `nodeAlign` (`'justify'`), `format`, `palette`. Emits `select({ source, target, value, row })` for bands only.

## 9. NumberCard

Draws its own `ChartCard` (`card` default `true`; `false` inside your own card).

| Prop | Notes |
|---|---|
| `title` | required |
| `value` | `number \| string \| null`; `null` → empty; a string renders as given |
| `format`, `prefix`, `suffix`, `target` | `format` covers value and target |
| `delta` | sign drives the arrow; `deltaPrefix`, `deltaSuffix`, `deltaCaption`, `deltaFormat` (gets the absolute value) |
| `negativeIsBetter`, `color` | flips delta colors; ink of the number |
| `sparkline` | `{ data: (number\|null)[], type?: 'area'\|'line'\|'bar', color? }`, oldest first |
| `progress` | `{ value: percent, color? }` |

Slots `#actions`, `#title-suffix`, `#caption="{ caption }"`, state slots.
```vue
<NumberCard title="Open jobs" :value="42" :delta="-3" delta-caption="vs last week" :sparkline="{ data: [30, 35, 41, 45, 42] }" />
```

## 10. Chrome parts

| Part | Props | Slots / emits |
|---|---|---|
| `ChartCard` | `card` (`true`), `dir` | default; bordered `rounded-4` card, `relative overflow-hidden` |
| `ChartContainer` | `title`, `subtitle`, `yAxisTitle`, `y2AxisTitle`, `loading`, `error`, `empty`, `centered` | default, `#legend`, `#actions`, state slots |
| `ChartLegend` | `items: { name, label, color, hidden, hint?, weight?, formattedValue? }[]` | `change(name)`, `highlight(name \| null)`; "+N more" by `weight` |
| `ChartTooltip` | `open`, `x`, `y`, `label?`, `items`, `rows` | default `{ label, items, rows }` |

## 11. Custom plots

- `registerChartModules([...])` = ECharts `use`; `useChart` registers nothing.
- `useChart({ container, option: () => option, events? })` → `{ chart, dispatch, resize, width, height }`; inits once sized, `notMerge` on every change.
- `useChartTokens(elRef)` → `{ tokens }` (ramps and axis colors, re-read on theme change).
- `paletteColors(palette, tokens, count)` → colors. `OTHERS_KEY` styles "Others" via `seriesConfig[OTHERS_KEY]` / `colors[OTHERS_KEY]`.

## 12. Colors and theming

- `--chart-categorical-1…10`, `--chart-sequential-1…9` (blue), `--chart-diverging-1…9`, `--chart-gridline`, `--chart-axis-line`…; dark values under `[data-theme='dark']`.
- Rebrand: redefine `--chart-*` (globally or on a subtree). Per chart: `palette`, `seriesConfig[key].color`, `colors`. Any color may be `var(--token)`.
- Defaults: axis charts sequential (bars the light end); donut, percentage bar, scatter, sankey categorical; heatmaps sequential.

## 13. Gotchas (ranked)

1. No height → no chart; only `NumberCard` draws a card: `<ChartCard class="h-80">`.
2. Multi-series bars default to shades of one blue: `palette="categorical"` for unrelated categories.
3. Chart-level `echartOptions.series` replaces all generated series: use `seriesConfig[key].echartOptions`.
4. Every change rebuilds with `notMerge`: instance tweaks do not survive; `chart` is `undefined` until sized — watch it.
5. `maxSeries` works only with `splitBy`.
6. `frappe-ui/charts` and `frappe-ui/experimental` share names (`DonutChart`, `FunnelChart`) with different APIs.
7. Numbers follow `<html lang>`: NPM2 passes the kit's formatters (§2).
8. Touch and keyboard are handled by the core (a tap opens the reading; Tab, arrows, Enter/Space emit `select`): nothing to wire.
9. `CalendarHeatmapChart`'s `weekStart` follows the dayjs locale when unset — unlike `DatePicker`, which defaults to `'sunday'` (inputs.md §17).

## NPM2: the figures of records come from the server (decision 0052)

**Must:** a chart, KPI or pivot **over records** reads a declared report computed on the server (`useReport`, `useReportTiles` → `ReportChart`, `ReportTable`, `KpiStrip`), never rows fetched and summed in the browser; a ratio is two server sums divided on the page. The pieces and their formats (`formatFigure`, `formatAxis`, `keyLabel`): kit-display.md. Guide: `docs/REPORT.md`; tests `frontend/tests/unit/reports-engine.spec.ts`. Which figures, where, and what they say: [home-and-figures.md](home-and-figures.md).

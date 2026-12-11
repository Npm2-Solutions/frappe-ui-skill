# Charts — `frappe-ui/charts` (frappe-ui 1.3.0)

**NPM2 first (decision 0052). Must:** a chart, KPI or pivot **over records** reads a declared report computed on the
server (`useReport`, `useReportTiles` → `ReportChart`, `ReportTable`, `KpiStrip`, `DashboardView`), never rows fetched and
summed in the browser; a ratio is two server sums divided on the page. The pieces and their formats (`formatFigure`,
`formatAxis`, `keyLabel`): [kit-display.md › Reading figures the server computed](kit-display.md#reading-figures-the-server-computed);
which figures, where, and what they say: [home-and-figures.md](home-and-figures.md); guide `docs/REPORT.md`, tests
`frontend/tests/unit/reports-engine.spec.ts` (in NPM2's boilerplate). A page draws a frappe-ui chart by hand only for figures that are no
records' (a gauge of its own data), or inside a kit piece.

The API of each chart (props, slots, emits, examples) is the package's `node_modules/frappe-ui/src/charts/docs/<Name>.api.md`
and `<Name>.md` (`BarChart`, `LineChart`, `AreaChart`, `DonutChart`, `PercentageBarChart`, `FunnelChart`, `HeatmapChart`,
`CalendarHeatmapChart`, `ScatterChart`, `SankeyChart`, `NumberCard`, `ChartCard`, `ChartContainer`, `ChartLegend`,
`ChartTooltip`; `Overview.md`, `States.md`, `Dashboard.md`); `src/charts/types.ts` is the props' source of truth. Every
name imports from `frappe-ui/charts`, which loads the `--chart-*` CSS. Charts are fed by rows (`Record<string, any>[]`)
whose columns are named in props (`x`, `y`, `category`, `value`…); not the v1 `AxisChart`/`DonutChart`/`NumberChart` with
a `config` prop (parked in `frappe-ui/experimental`, same names, other API).

```vue
<ChartCard class="h-80"><BarChart :title="__('Sales')" :data="rows" x="month" :y="['sales', 'returns']" palette="categorical"
  :y-axis="{ format: (v) => formatNumber(v, 'compact') }" @select="(e) => open(e.row)" /></ChartCard>
```

## Traps

1. **No height → no chart.** Charts draw no card and have no height (the root is `h-full w-full`); only `NumberCard`
   draws its own `ChartCard`. Put each in a `ChartCard` (or a box) **with a height**: `<ChartCard class="h-80">`.
2. **Numbers print with `Intl.NumberFormat(<html lang>)`**, not the site's format (founding rule 6): give every `format`
   the kit's formatter — axes, `seriesConfig[key].format`, `tooltipColumns[].format`, NumberCard/Donut/Funnel/Heatmap
   `format`, a date axis's `xAxis.format` (`formatDate`).
3. **Multi-series bars default to shades of one blue**: `palette="categorical"` for unrelated categories (categorical is
   the default only when ≥ 2 series are all lines; donut, percentage bar, scatter, sankey are categorical).
4. **Chart-level `echartOptions.series` replaces all generated series**: use `seriesConfig[key].echartOptions`.
   `echartOptions` deep-merges, arrays replace.
5. **Every change rebuilds with `notMerge`**: instance tweaks do not survive; the exposed `chart` (ECharts) is
   `undefined` until sized — watch it; not on Funnel, NumberCard, PercentageBar.
6. **`maxSeries` works only with `splitBy`**; the rest is summed into `OTHERS_KEY` (style it via
   `seriesConfig[OTHERS_KEY]` / `colors[OTHERS_KEY]`). Donut and percentage bar: `maxSlices` 9.
7. **The empty state is derived** (no rows, a missing column, no numbers, every series hidden): there is no `empty`
   prop; `error` wins over `loading`. Values go through `Number()` (`"12.5"` plots; `''`/`null` is a gap). A legend only
   with more than one series.
8. **`frappe-ui/charts` and `frappe-ui/experimental` share names** (`DonutChart`, `FunnelChart`) with different APIs.
9. **`CalendarHeatmapChart`'s `weekStart` follows the dayjs locale** when unset: pass the site's first day. A calendar
   heatmap's later row wins on a day.
10. **Touch and keyboard are the core's** (a tap opens the reading; Tab, arrows, Enter/Space emit `select`): nothing to
    wire. `select` gives `{ name, value, row }` (axis charts), `{ name, label, value, percent, rows }` (donut).
11. **Custom plots**: `registerChartModules([...])` is ECharts' `use` (`useChart` registers nothing); `useChart({ container,
    option: () => option, events? })` inits once sized; `useChartTokens(el)` re-reads the ramps on a theme change;
    `paletteColors(palette, tokens, count)`.
12. **Colours** are `--chart-categorical-1…10`, `--chart-sequential-1…9`, `--chart-diverging-1…9`, `--chart-gridline`,
    `--chart-axis-line`, dark values under `[data-theme='dark']`; any colour may be `var(--token)`. NPM2 keeps the
    tokens: no brand colour in a chart (decision 0043).

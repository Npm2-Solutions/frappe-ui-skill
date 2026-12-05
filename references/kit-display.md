# The kit in depth: showing things, feedback and the shell

Every piece of `@/kit` that **shows** something (`kit/display`, `kit/dashboard`, `kit/reports`, `kit/activity`, `kit/brand`),
that **answers** the person (`kit/feedback`) or that **holds the page together** (`kit/layout`, `kit/navigation`,
`kit/mobile`, `kit/guides`), with all its parts: props, slots, events, variants, states, the phone, the keyboard, the rules,
where to see it live and what fails silently. Also `DayStrip` (`kit/agenda`) and `LevelBadge` (`kit/rules`), which the map
puts here.

Read [kit-map.md](kit-map.md) first: it says which piece fits **what the person is doing** (founding rule 31). This file
says how to use the piece you picked. It is written from the code (`frontend/src/kit/…`); where it and `docs/KIT.md` differ,
the code is right.

Not repeated here (follow the link):

- The founding rules: [SKILL.md](../SKILL.md) — 6 (site formats), 7 (tokens only), 10 (empty is «—»), 11 (one red),
  14 (offline in words), 17 (every state designed), 18 (the phone re-lays the same screen), 19 (accessibility), 29
  (guides), 30 (views, tables, tabs and statuses come from the kit), 31 (the right piece).
- frappe-ui's own display pieces (`Badge`, `Avatar`, `Progress`, `Skeleton`, `Alert`, `KeyboardShortcut`, icons):
  [display.md](display.md). Shells, sidebar, `Tabs`, `TabButtons`, `useKeyboardShortcut`: [navigation.md](navigation.md).
  `Dialog`, `Dropdown`, `BottomSheet`, `Popover`, toasts: [overlays.md](overlays.md). frappe-ui's charts: [charts.md](charts.md).
- Declaring a guide (server side, `data-guide`, acts): [guides.md](guides.md). The two brands' engine: [brand.md](brand.md).
- A record page's body parts and which piece goes where: [kit-record.md](kit-record.md) «The body's parts».

**What every piece here shares** (so the sections below do not repeat it):

- Import from `@/kit` (`import { Timeline } from '@/kit'`). `CodeBlock`, `QrCode` and `CommentComposer` are
  `defineAsyncComponent` in the barrel (they bring highlight.js, `uqr`, the editor): they load the first time they show; to
  have one at once, import its file (`@/kit/display/CodeBlock.vue`). Pieces «by path» are named so in their section.
- Words are yours, already translated (`__('…')`); the kit's own words are in its `.po`. Numbers and dates go through
  `kit/format.ts` and `kit/time.ts` (the site's separators, the person's zone). A `lucide-*` class you pass must be
  **written literally** in your source: a class built at run time gets no CSS and the icon is silently blank.
- «Phone» is `useIsMobile()` (`composables/useIsMobile.ts`): under 640 px. Pieces that lay out by **their own room**
  (`ConditionGrid`, `ValidityBars`) say so.
- Colour is never alone: every status, level and tone has its word or its icon too, also for screen readers.

## Index

| The person is… | Pieces | Section |
|---|---|---|
| following the steps of a process: who did what, what is next, what is late | [`Timeline`](#timeline), [`timelineStatuses`](#timelinestatuses), [`Stepper`](#stepper) | [Steps](#1-following-the-steps-of-a-process) |
| checking whether something is in order, thing by thing, and until when | [`ConditionGrid`](#conditiongrid), [`cellAt`](#cellat), [`firstColumn`](#firstcolumn), [`notInOrder`](#notinorder), [`ValidityBars`](#validitybars), [`validityAxis`](#validityaxis), [`placeSpan`](#placespan) | [In order](#2-checking-whether-something-is-in-order) |
| reading one figure: against its total, a safe range, a trend | [`Meter`](#meter), [`MeterGroup`](#metergroup), [`ProgressRing`](#progressring), [`Gauge`](#gauge), [`Sparkline`](#sparkline), [`meterLevel`](#meterlevel), [`meterPercent`](#meterpercent), [`meterParts`](#meterparts), [`roundToTotal`](#roundtototal), [`DEFAULT_THRESHOLDS`](#default_thresholds), [`METER_COLORS`](#meter_colors) | [One figure](#3-reading-one-figure) |
| reading figures the server computed: reports, KPIs, dashboards, totals | [`useReport`](#usereport), [`ReportTable`](#reporttable), [`ReportChart`](#reportchart), [`useReportTiles`](#usereporttiles), [`KpiStrip`](#kpistrip), [`DashboardView`](#dashboardview), [`useListTotals`](#uselisttotals), [`ChartPanel`](#chartpanel), report helpers ([`formatFigure`](#formatfigure) … [`tileKpi`](#tilekpi)) | [Reports](#4-reading-figures-the-server-computed) |
| adding up rows already in memory | [`PivotTable`](#pivottable), [`pivot`](#pivot), [`sortPivot`](#sortpivot), [`compareKeys`](#comparekeys), [`pivotToCsv`](#pivottocsv), [`csvField`](#csvfield), [`downloadText`](#downloadtext) | [Pivot](#5-adding-up-rows-already-in-memory) |
| seeing the next days, picking a day on a phone | [`AgendaList`](#agendalist), [`DayStrip`](#daystrip) | [Next days](#6-seeing-the-next-days) |
| seeing who someone is | [`UserChip`](#userchip), [`UserCard`](#usercard), [`AvatarGroup`](#avatargroup), [`Chip`](#chip) | [People](#7-seeing-who-someone-is) |
| reading a status or a level | [`StatusBadge`](#statusbadge), [`statusTheme`](#statustheme), [`registerStatusThemes`](#registerstatusthemes), [`LevelBadge`](#levelbadge) | [Status](#8-reading-a-status-or-a-level) |
| reading what happened to a record, what changed in a text | [`ActivityTimeline`](#activitytimeline), [`CommentComposer`](#commentcomposer), [`sanitizeHtml`](#sanitizehtml), [`htmlToText`](#htmltotext), [`DiffView`](#diffview), diff helpers ([`diffLines`](#difflines) …) | [History](#9-reading-what-happened-and-what-changed) |
| reading, searching and copying technical values | [`CodeBlock`](#codeblock), [`JsonViewer`](#jsonviewer), [`CopyButton`](#copybutton), [`CopyableField`](#copyablefield), [`Highlight`](#highlight), [`QrCode`](#qrcode), [`QrScanner`](#qrscanner), helpers | [Technical values](#10-reading-and-copying-technical-values) |
| looking at pictures and files the page holds | [`ImageCompare`](#imagecompare), [`AttachmentGrid`](#attachmentgrid) | [Pictures](#11-looking-at-pictures-and-files) |
| timing work | [`Timer`](#timer), [`timerElapsed`](#timerelapsed), [`timerStatus`](#timerstatus), [`startTimer`](#starttimer), [`pauseTimer`](#pausetimer), [`resetTimer`](#resettimer) | [Timing](#12-timing-work) |
| reading a notice for everyone | [`AnnouncementBanner`](#announcementbanner), [`isBannerDismissed`](#isbannerdismissed), [`dismissBanner`](#dismissbanner), [`restoreBanner`](#restorebanner) | [Notices](#13-reading-a-notice-for-everyone) |
| waiting, finding nothing, meeting an error, the network gone, a long job | [`EmptyState`](#emptystate), [`ErrorState`](#errorstate), [`ListSkeleton`](#listskeleton), [`RecordSkeleton`](#recordskeleton), [`FormSkeleton`](#formskeleton), [`OfflineBanner`](#offlinebanner), [`JobProgress`](#jobprogress), [`RouteProgress`](#routeprogress), [`startProgress`](#startprogress), [`finishProgress`](#finishprogress), [`progressReducer`](#progressreducer), [`ask`](#ask) | [States](#14-waiting-finding-nothing-meeting-an-error) |
| acting: a main act and its variants, menus, shortcuts, a window from code | [`SplitButton`](#splitbutton), [`ButtonGroup`](#buttongroup), [`ActionSheet`](#actionsheet), [`SheetClose`](#sheetclose), [`AppMenubar`](#appmenubar), [`ShortcutHint`](#shortcuthint), shortcut words ([`shortcutText`](#shortcuttext) …), [`useOverlay`](#useoverlay), [`createOverlayStore`](#createoverlaystore), [`OverlayHost`](#overlayhost) | [Acts](#15-acting-main-act-menus-shortcuts-windows-from-code) |
| arranging the page | [`Panel`](#panel), [`CollapsibleSection`](#collapsiblesection), [`DescriptionList`](#descriptionlist), [`SplitView`](#splitview), [`SideSheet`](#sidesheet), [`ResizablePanelGroup`](#resizablepanelgroup), [`ResizablePanel`](#resizablepanel), [`ResizableHandle`](#resizablehandle), [`useFillHeight`](#usefillheight), [`PageAnchors`](#pageanchors), [`pickActiveSection`](#pickactivesection), [`MegaMenu`](#megamenu), [`useKeepInView`](#usekeepinview), [`scrollToClear`](#scrolltoclear) | [Layout](#16-arranging-the-page) |
| finding anything from ⌘K (the palette's model) | [`matchesEntry`](#matchesentry), [`filterGroups`](#filtergroups), [`pushPage`](#pushpage), [`popPage`](#poppage), [`popTo`](#popto), [`currentPage`](#currentpage), [`pushRecent`](#pushrecent), [`resolveRecent`](#resolverecent), [`readRecent`](#readrecent), [`writeRecent`](#writerecent), [`recentKey`](#recentkey), [`searchRecords`](#searchrecords), [`groupRecordResults`](#grouprecordresults), [`createSearchRunner`](#createsearchrunner) | [Palette](#17-finding-anything-the-command-palettes-model) |
| learning the product | [`startGuide`](#startguide), [`useTour`](#usetour), [`HelpPanel`](#helppanel), [`NewsCard`](#newscard), [`ChecklistCard`](#checklistcard), the store and its helpers, the hosts | [Learning](#18-learning-the-product) |
| seeing the product's and the company's brand | [`BrandMark`](#brandmark), [`BrandLogo`](#brandlogo), [`BrandPair`](#brandpair) | [Brand](#19-seeing-the-brand) |

The pieces only another piece draws, and the files that are no piece of a page, are listed in [the last section](#20-internal-files-no-piece-of-a-page).

---

## 1. Following the steps of a process

Who did what, what is next, what is late. The trap: drawing it by hand, or taking the wrong timeline.

| It looks like a timeline, but… | Use |
|---|---|
| the steps of a process others move (an approval route, a shipment, a request through offices) | `Timeline` |
| a record's comments and changes, oldest first | `ActivityTimeline` |
| where the person is in steps **they** walk (a wizard) | `Stepper` |
| records planned on dates, bars to drag | the common list's Timeline mode (`TimelineMode`, `{ kind: 'timeline' }`) |
| people or machines over hours, to dispatch | `ResourceTimeline` (`@/kit/scheduler`) |
| when documents run out | `ValidityBars` |

### `Timeline`

**For:** following the steps of a process: events in order, each with its time, title, description and a marker by what
it means (done, current, upcoming, error). A document's approval chain, a shipment's tracking, a request's way through
offices. **Not** `ActivityTimeline` (comments and changes), **not** `Stepper` (steps the person walks in a form), **not**
the list's timeline mode (records on dates). A revision's approval route in `kit/files/control/RouteProgress.vue` is drawn
the same way.

```ts
import { Timeline, type TimelineEvent } from '@/kit'
```
```vue
<!-- minimal: statuses from the current step -->
<Timeline :events="steps" current="approve" :label="__('Approval route')" />

<!-- fuller: own statuses, people as markers, links, a slot for one event -->
<Timeline :events="route" orientation="vertical" alternate :label="__('Approval route')"
          :time-format="{ day: 'numeric', month: 'long' }">
  <template #sign-extra="{ event, status }">
    <Button v-if="status === 'current'" size="sm" :label="__('Remind {0}', [event.avatar?.label])" @click="remind" />
  </template>
</Timeline>
```
```ts
const route: TimelineEvent[] = [
  { id: 'draft', title: __('Drafted'), time: '2026-11-28 09:12', avatar: { label: 'Anna Villa' }, status: 'done' },
  { id: 'check', title: __('Checked'), description: __('Two notes'), time: '2026-11-29', status: 'done',
    route: { name: 'Review', params: { name: 'R-12' } } },
  { id: 'sign', slot: 'sign', title: __('Signed by the manager'), avatar: { label: 'Luca Ferri', image: url },
    timeText: __('Expected Friday'), status: 'current' },
  { id: 'issue', title: __('Issued'), icon: 'lucide-send', status: 'upcoming' },
]
```

**Props**

| Prop | Type | Default | What it does |
|---|---|---|---|
| `events` | `TimelineEvent[]` | required | the events, in order |
| `current` | `number \| string \| null` | `null` | the current step by index or by `id`, for events with no `status`: before it `done`, it `current`, after it `upcoming` |
| `orientation` | `'vertical' \| 'horizontal'` | `'vertical'` | `horizontal`: a few steps across, each a column |
| `alternate` | `boolean` | `false` | desktop, vertical: events on alternate sides of the line, the time on the opposite side |
| `label` | `string` | — | the list's accessible name («Shipment tracking») |
| `timeFormat` | `Intl.DateTimeFormatOptions` | date only: `{ day, month: 'short', year }`; with a time: `{ day, month: 'short', hour, minute }` | how `time` is written |

**`TimelineEvent`**

| Field | Type | What it does |
|---|---|---|
| `id` | `string \| number` | key, and what `current` names |
| `title` | `string` | required |
| `description` | `string` | a line under the title |
| `time` | `string \| Date \| null` | a Frappe date (`2026-11-28`) or datetime, or a Date; formatted in the app's language; `<time datetime>` |
| `timeText` | `string` | written instead of the formatted `time` («Expected Friday») |
| `status` | `'done' \| 'current' \| 'upcoming' \| 'error'` | its own status (wins over `current`) |
| `icon` | `string` | a literal `lucide-*` class inside the marker |
| `avatar` | `{ label: string; image?: string \| null }` | a person instead of an icon; a dot in the status colour on the avatar (none when upcoming; upcoming avatars are faded) |
| `route` | `RouteLocationRaw` | the title becomes a link |
| `slot` | `string` | names this event's own slots: `#<slot>-content`, `#<slot>-marker`, … |

**Statuses** (`TimelineStatus`): `done` green with a tick, `current` blue with a dot, `upcoming` hollow gray, `error` red
with a cross. The line after an event is **dashed** when the next one is upcoming. Each status is said after the title to
screen readers («, Done» / «In progress» / «Upcoming» / «Failed»). Without `status` and without `current`, every event is
`done` (`timelineStatuses`).

**Slots** (all with `{ event, index, status }`). Without `event.slot` the names are bare and apply to **every** event;
with `event.slot = 'x'` they are prefixed for that event only:

| Slot | Replaces |
|---|---|
| `content` / `x-content` | the whole body (time, title, description, extra) |
| `marker` / `x-marker` | the circle or the avatar |
| `title` / `x-title` | the title (and its link) |
| `description` / `x-description` | the description (the paragraph shows when the slot exists even without `description`) |
| `time` / `x-time` | the `<time>` |
| `extra` / `x-extra` | something under the description (a button, a note) |

No events, no exposed methods.

**Phone:** `horizontal` and `alternate` both fall back to vertical under 640 px. **A11y:** an `<ol>` named by `label`;
the current step (the first `current`, else the first `error`) has `aria-current="step"`; markers are `aria-hidden`.
**Rules:** founding rule 31 (the case that made it: an approval route drawn as stacked boxes); colours are tokens with a
word. **Live:** `/boilerplate/kit/display` («Timeline», «An approval chain», «A job, step by step»); source
`pages/kit/DisplayDemo.vue`.

**Gotchas:** `alternate` with `horizontal` does nothing (horizontal wins). A bare `#extra` slot fills **every** event:
give the event a `slot` name to target one. `current` as an id must match `event.id` exactly (`'3'` is not `3`). `icon` built
at run time draws nothing. The `timeFormat` is applied to every event, date-only ones too.

### `timelineStatuses`

`timelineStatuses(events: readonly TimelineEvent[], current?: number | string | null): TimelineStatus[]` — each event's
status as `Timeline` draws it: its own `status`, else from `current` (before done, at current, after upcoming), else
`done`. Use it to say «3 of 5 done» beside a `Timeline` with the same answer it draws.

### `Stepper`

**For:** where the person is in steps **they** walk (a wizard: «Customer · Work · Parts · Review»), with done, skipped,
error and checking marks. `FormWizard` draws it. **Not** the record of a process others move (`Timeline`).

```ts
import { Stepper, type StepperStep } from '@/kit'
```
```vue
<Stepper v-model="step" :steps="[{ label: __('Customer') }, { label: __('Work') }, { label: __('Review') }]" />

<Stepper v-model="step" :steps="steps" clickable :linear="false" orientation="vertical"
         :compact="isMobile" :label="__('Survey steps')" @select="tryGo" />
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `steps` | `StepperStep[]` | required | `{ label, description?, icon?, state?, disabled? }` |
| `v-model` | `number` | `0` | the current step |
| `clickable` | `boolean` | `false` | passed steps become buttons |
| `orientation` | `'horizontal' \| 'vertical'` | `'horizontal'` | across (wraps) or down with a connector line |
| `linear` | `boolean` | `true` | a step ahead opens only once every step before it is `done` or `skipped`; `false`: any step |
| `compact` | `boolean` | `false` | the phone's form: «Step 2 of 4», the step's name, a bar |
| `label` | `string` | «Steps» | the list's accessible name |

`StepperStep.state` (`StepState`): `done` (circle-check), `current`, `upcoming` (ring with the number or `icon`), `error`
(red alert), `skipped` (circle-minus), `loading` (a turning arc while a check runs). Default: done before `v-model`,
current at it, upcoming after.

**Events:** `select(index)`. With a `@select` listener the stepper only **asks** (the page checks and moves `v-model`
itself); without one a click moves `v-model`. **Keyboard:** ←/→ (↑/↓ when vertical), Home, End move focus among the step
buttons; each step is `aria-current="step"` when current and its state is said in words. **Live:** `/boilerplate/kit/forms`
(through `FormWizard`), `/boilerplate/kit` tab «Layout and navigation». **Gotchas:** `compact` is not automatic: pass it on
a phone. Without `clickable` no step is a button whatever `linear` says. A `disabled` step is never a button.

---

## 2. Checking whether something is in order

Decision 0046: one record's conditions thing by thing, and when what runs out. Never a table of ticks by hand, never
`DataTable` (that is rows of records).

### `ConditionGrid`

**For:** the conditions of **one** record, thing by thing: the things in columns (an inspector's methods, a welder's
processes, an instrument's uses), the conditions in rows (certificate, authorisation, eyes), a cell where they cross with
its mark, its words, a line under them and what puts it right. **Not** rows of records (`DataTable`), **not** dates
running out (`ValidityBars`, often beside it).

```ts
import { ConditionGrid, type ConditionColumn, type ConditionRow, type ConditionResult } from '@/kit'
```
```vue
<ConditionGrid :columns="methods" :rows="conditions" :label="__('What they may do')" />

<ConditionGrid :columns="methods" :rows="conditions" :result="today" :toggle="writeAuthorisation"
               :label="__('What they may do')" />
```
```ts
const methods: ConditionColumn[] = [{ key: 'UT', label: 'UT', sublabel: __('Level 2') }, { key: 'MT', label: 'MT' }]
const conditions: ConditionRow[] = [
  { key: 'cert', label: __('Certificate'), hint: __('valid until'),
    cells: { UT: { tone: 'green', words: '20/04/2031' },
             MT: { tone: 'red', words: __('Ran out'), detail: __('on 23/10/2026'),
                   act: { label: __('Renew the MT certificate…'), short: __('Renew…'), run: renew } } } },
  { key: 'auth', label: __('Authorisation'),
    cells: { UT: { tone: 'green', words: __('Yes'), tick: { on: true } },
             MT: { tone: 'gray', words: __('No'), tick: { on: false, locked: __('Renew the certificate first') } } } },
  { key: 'eyes', label: __('Vision test'), hint: __("the person's, for every method"),
    cell: { tone: 'amber', words: __('In 20 days'), who: __('Who changes it: Anna Villa') } },
]
const today: ConditionResult = { label: __('Today'), cells: { UT: { tone: 'green', words: __('May work') },
                                                             MT: { tone: 'red', words: __('Stopped') } } }
async function writeAuthorisation(row: string, column: string, next: boolean) { /* call; */ return true }
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `columns` | `ConditionColumn[]` | required | `{ key, label, sublabel? }`: the things |
| `rows` | `ConditionRow[]` | required | `{ key, label, hint?, cells?: Record<column, ConditionCell>, cell? }`; `cell` makes the row **one cell across every thing** |
| `result` | `ConditionResult \| null` | `null` | the last row: each thing's result as a badge (`{ label, cells: { [key]: { tone, words } } }`) |
| `label` | `string` | required | the grid's accessible name |
| `toggle` | `(row, column, next) => Promise<boolean>` \| `null` | `null` | the door of the ticks: `true` written, `false` (or a throw) put back |
| `initial` | `string \| null` | `null` | the thing the phone shows first (default: the worst, `firstColumn`) |

**`ConditionCell`:** `tone` (`'green'` in order ✓, `'amber'` to know !, `'red'` not in order ✕, `'gray'` a «no» that stops
nothing –; `null`: the thing does not ask it, drawn as gray words without a mark), `words` (short), `detail` (the line
under), `act` (`{ label, short?, run }`: a button in the cell, `label` its accessible name and tooltip), `who` (who changes
it, for whoever may not), `tick` (`{ on, locked? }`: a checkbox written through `toggle`; `locked` draws the reason as
text instead). Red and amber cells are tinted so the eye finds them first.

**States:** a tick flips at once and goes back with the server's words (a toast) on `false` or a throw; a new `rows`
array clears what was shown (the record's word wins). **Phone, and any room narrower than 176 + 128 px per thing** (a
tablet beside the record's panel): one thing at a time, chosen among buttons that carry the thing's result mark
(`aria-pressed`), its conditions one under the other; never a table scrolling sideways. **A11y:** desktop is a real
`<table>` named by `label`, header and first column sticky; marks have their word («In order», «To know», «Not in
order», «No»). **Rules:** decision 0046; a page never draws `<table>` (founding rule 30, the kit draws this one).
**Live:** `/boilerplate/kit/display` («ConditionGrid»). **Gotchas:** without `toggle` a tick cell is a plain checkbox
that does nothing. Rows are keyed by `key`, cells by column `key`: a missing key is an empty cell, not an error.

### `cellAt`

`cellAt(row: ConditionRow, column: string): ConditionCell | null` — the cell of a row for a thing: the row's one `cell`
when it has one, else its own. Use it to read a grid's data the way the grid draws it.

### `firstColumn`

`firstColumn(columns, rows, result?): string | null` — the thing a phone shows first: the worst by its result, else by
its cells (red, amber, gray, green), else the first.

### `notInOrder`

`notInOrder(columns, rows): number` — how many cells are red or amber, a row across every thing counted once. For a
count in a tab title or a summary line («2 not in order»).

### `ValidityBars`

**For:** when the documents that let a record work run out: one bar each from its start to its end, on an axis of years
(quarters when short) with today dashed. **Not** a plan of work (the list's timeline mode, which drags), **not** the
conditions themselves (`ConditionGrid`).

```ts
import { ValidityBars, type ValiditySpan } from '@/kit'
```
```vue
<ValidityBars :spans="documents" :label="__('When what runs out')" />
<ValidityBars :spans="documents" :label="__('When what runs out')" today="2026-12-04" />
```
```ts
const documents: ValiditySpan[] = [
  { key: 'ut', label: __('UT certificate · Level 2'), start: '2021-04-21', end: '2031-04-20' },
  { key: 'eyes', label: __('Vision test'), start: '2025-12-24', end: '2026-12-23', tone: 'amber' },
  { key: 'mt', label: __('MT certificate'), start: '2021-10-24', end: '2026-10-23', tone: 'red',
    extend: { to: '2027-04-23', words: __('Grace until 23/04/2027') } },
]
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `spans` | `ValiditySpan[]` | required | `{ key, label, start, end, tone?, words?, extend? }` (Frappe dates) |
| `label` | `string` | required | the list's accessible name |
| `today` | `string \| Date` | today in the site's zone (`kit/time`) | the day the dashed line marks |

`tone` (`ValidityTone`): `green` = in order, drawn **gray** (default); `gray` lighter gray (ended long ago); `amber` runs
out soon; `red` ran out. `extend.to`: a stretch after the end where it still holds with a limit, **hatched** amber.
`words`: what the end column says (default: the end date in the site's format, «Ran out on …» when ended, «Runs out on …»
when amber). The axis: from the earliest start (at most two years back) to the latest end (at most five years on),
always a year either side of today; a bar running past an edge is open on that side.

**Phone, or under 560 px of its own room:** the words go under the name, the axis loses its quarters. **A11y:** a `<ul>`
named by `label`; each bar said in words («From … to …. Ran out on …»); the drawing is `aria-hidden`. **Live:**
`/boilerplate/kit/display` («ValidityBars»). **The names' column** grows with the longest name, from 12rem up to 40% of the width; a name past that is cut with …
and its whole text is the row's `title` (desktop; on a phone the name wraps). **Gotchas:** `green` is not drawn green (in order is gray, gray first); give
`amber`/`red` yourself, the piece does not compute them from dates (only the «Ran out» words). Dates must be Frappe date
strings: an unreadable one draws nothing for that bar.

### `validityAxis`

`validityAxis(spans, today = new Date(), dense = true): Axis` — the axis `ValidityBars` draws: `{ from, to, ticks: { at,
date, year }[], today }` (positions 0–100); quarter ticks when `dense` and the axis is two years or less.

### `placeSpan`

`placeSpan(span: ValiditySpan, axis: Axis)` — where a span sits on that axis: `{ left, width, extendLeft, extendWidth,
end, before, after }` (0–100; `before`/`after`: open on that side). **Gotcha:** `@/kit`'s `placeSpan` is **this one**;
the timeline mode's `placeSpan` (`kit/modes/timeline/spans.ts`) has the same name and is shadowed in the barrel by this
explicit export: import that one from `@/kit/modes/timeline`.

---

## 3. Reading one figure

| The figure is… | Use |
|---|---|
| a value against its total (hours on a budget, stock in a bin) | `Meter` |
| parts of a whole (storage by kind, hours by job) | `MeterGroup` |
| a share in a small corner (a card, a checklist) | `ProgressRing` |
| one reading with a safe range (a machine's load, cash against a limit) | `Gauge` |
| a trend in a cell or a card, no axes | `Sparkline` (in a list, the cell kind `sparkline`) |
| a few headline figures against the period before | `KpiStrip` ([§4](#4-reading-figures-the-server-computed)) |
| a chart with axes | `ReportChart`, or `ChartPanel` around frappe-ui's charts |
| a long job's progress | `JobProgress` / `TaskProgress`, not a meter |

The four meters share `meter.ts`: the percent of `value` between `min` and `max`, a **level** (`normal`, `warning`,
`danger`) and its colour, icon and words. By default **more is worse**: amber from 90 %, red past 100 %. With
`thresholds: { invert: true }` **less is worse** (toner, stock, battery): amber at or under 20 %, red under 10 %. The
normal colour is gray (`theme="gray"`), or `blue`/`green` when the bar means progress. Level words: «Near the limit» /
«Over the limit», inverted «Running low» / «Very low». Numbers go through `format`: `Intl.NumberFormatOptions` (through
`format.ts`, the site's separators) or `(value) => string`; default one decimal at most.

### `Meter`

**For:** a value against its total, the numbers always beside the bar: «45 of 60 h · 75 %», «12 over». **Not** parts of
a whole (`MeterGroup`), **not** a reading with a safe range around a middle (`Gauge`), **not** a job running (`JobProgress`).

```ts
import { Meter } from '@/kit'
```
```vue
<Meter :value="45" :max="60" :label="__('Hours on the job')" />

<Meter :value="job.logged" :max="job.budget" :label="__('Hours on the job')"
       :format="{ style: 'unit', unit: 'hour' }" :thresholds="{ warning: 80 }" theme="blue" size="lg" />
<!-- progress: a job 90% done is good news, never amber -->
<Meter :value="done" :max="steps" :label="__('Steps done')" tone="progress" theme="blue" />
<Meter :value="toner" :max="100" :label="__('Toner')" :thresholds="{ invert: true }" hide-percent
       :value-text="__('{0} pages left', [pages])" />
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `value` | `number \| null \| undefined` | required | null counts as 0 |
| `max` | `number` | required | the total |
| `min` | `number` | `0` | where the bar starts |
| `label` | `string` | — | the name above the bar; also the meter's accessible name |
| `format` | `MeterFormat` | one decimal | how numbers are written |
| `thresholds` | `MeterThresholds` | `{ warning: 90, danger: 100 }` | `{ warning?, danger?, invert? }`, in percent of the total |
| `tone` | `'limit' \| 'progress'` | `'limit'` | `progress`: more is better (steps done, hours logged, a rate on time) — the level is always normal, no amber «Near the limit», no «N over»; `thresholds` are ignored (decision 0060) |
| `theme` | `'gray' \| 'blue' \| 'green'` | `'gray'` | the normal state's colour |
| `size` | `'sm' \| 'md' \| 'lg'` | `'md'` | bar height 4, 6, 10 px |
| `valueText` | `string` | «45 of 60» | your own words for the amount |
| `hidePercent` | `boolean` | `false` | hide «75 %» |

**Slot:** `label` (replaces the label's text). **States:** normal, warning (amber, triangle icon, words), danger (red,
circle icon, words); **past the total** the bar runs to the value with a notch where the total was, and «12 over» shows
(not when inverted). **A11y:** `role="meter"`, `aria-valuenow` clamped to the range, `aria-valuetext` in words (amount,
percent, the level's words), named by the label. **Motion:** the width animates, not under reduced motion. **Live:**
`/boilerplate/kit/display` («Meter»); `pages/examples/lists/Today.vue`, `pages/examples/lists/Dispatch.vue`.
**Pick the tone by meaning:** `limit` (the default) for a budget, a quota, a disk — the more, the closer to trouble;
`progress` for work done or a rate to reach — the more, the better (the showcase's field job, technician, My day). A
rate that is bad when low (on time below 90%) keeps `limit` with `thresholds: { invert: true, warning: 90, danger: 80 }`.
**Gotchas:** the `#label` slot shows **only when `label` is set** (it replaces the text, it does not add a header). The
level is computed from the percent, so `thresholds` are percents, not values.

### `MeterGroup`

**For:** parts of a whole on one bar, with a legend of each part's value and share (rounded so the shares add up):
storage by kind, a budget by cost centre, hours by job. With `total`, the free part shows as track and in the legend.
**Not** one value against a total (`Meter`), **not** a chart of many categories (`ReportChart` donut).

```vue
<MeterGroup :parts="[{ label: __('Photos'), value: 18 }, { label: __('Documents'), value: 9 }]" />
<MeterGroup :parts="parts" :total="50" :label="__('Storage')" :format="{ style: 'unit', unit: 'gigabyte' }"
            :rest-label="__('Free')" size="md" />
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `parts` | `MeterPart[]` | required | `{ label, value, color? }`; negative values count as 0 |
| `total` | `number \| null` | sum of the parts | the whole |
| `label` | `string` | — | heading with «27 of 50» on the right |
| `format` | `MeterFormat` | one decimal | |
| `restLabel` | `string` | «Free» | the legend's name for what is left of `total`; `''` hides it |
| `size` | `'sm' \| 'md' \| 'lg'` | `'lg'` | bar height |
| `legend` | `boolean` | `true` | the legend under the bar |

`color` is one of `METER_COLORS` (blue, green, violet, amber, teal, pink, cyan, orange, purple, gray); default by order.
**Slot:** `label`. **States:** past `total` the bar is cut at its end and «N over» shows in red. **A11y:** `role="meter"`,
`aria-valuetext` lists every part «Photos: 18 (36 %)» and the rest. **Live:** `/boilerplate/kit/display` («MeterGroup»).
**Gotcha:** more than ten parts repeat colours; group the small ones into «Other».

### `ProgressRing`

**For:** a share as a ring, the percent in the middle: a card's corner, a checklist's completion. **Not** a value whose
amount matters more than its share (`Meter`).

```vue
<ProgressRing :value="3" :max="5" />
<ProgressRing :value="done" :max="total" :label="__('Set up')" show-amount size="lg" theme="green">
  <template #default="{ percent }">{{ Math.round(percent) }}</template>
</ProgressRing>
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `value` | `number \| null \| undefined` | required | |
| `max` | `number` | `100` | |
| `min` | `number` | `0` | |
| `label` | `string` | — | beside the ring |
| `showAmount` | `boolean` | `false` | «3 of 5» beside the ring |
| `hidePercent` | `boolean` | `false` | `sm` only: no «97 %» beside the ring, where the page already writes the figure next to it |
| `format`, `thresholds`, `theme`, `tone` | as `Meter` | | `tone="progress"`: a share where more is better (reports on time, a checklist done) never turns amber |
| `size` | `'sm' \| 'md' \| 'lg'` | `'md'` | 32, 48, 72 px; `sm` has no room inside: the percent goes beside |

**Slot:** default `{ percent, level }` (the middle). **A11y:** `role="meter"` with words. **Live:** `/boilerplate/kit/display`
(«ProgressRing · Gauge»). **Gotcha:** «3 of 5» needs `showAmount`; past 100 % the ring stays full (the percent and the
level words say the rest).

### `Gauge`

**For:** one reading with a safe range, on a half circle from `min` to `max`: a machine's load, a pressure, cash against
a limit. The warning and danger zones are marked along the outside, the arc takes the colour of the zone the value is
in. **Not** progress to a total (`Meter`).

```vue
<Gauge :value="72" :max="100" :label="__('Load')" />
<Gauge :value="cash" :min="0" :max="limit" :label="__('Cash against limit')" :format="formatCurrency"
       :thresholds="{ warning: 75, danger: 95 }" :width="200" />
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `value`, `max`, `min`, `label`, `format`, `thresholds`, `theme` | as `Meter` | `min` 0, `theme` gray | |
| `width` | `number` | `160` | px; the height is a little over half |
| `zones` | `boolean` | `true` | mark the warning and danger zones on the arc |

**Slot:** default `{ value, percent, level }` (the number under the arch). Min and max are written under the ends.
**A11y:** `role="meter"` with words. **Gotchas:** past `max` the arc stops at the end and only the number tells; with
`invert` the zones are drawn at the low end.

### `Sparkline`

**For:** a small chart with no axes in a table cell or a card: a line, an area or bars; a gap for a missing reading.
**Not** a chart to read values from (`ReportChart`). In a list, declare the cell kind `sparkline` instead of mounting it.
On a KPI, `NumberCard`'s `sparkline` (through `KpiStrip`) — design.md: off by default, only when the trend is the point.

```vue
<Sparkline :data="[12, 14, null, 18]" :label="__('Orders per week')" />
<Sparkline :data="weeks" type="bar" :reference="15" show-min-max show-value fluid :height="32" theme="green"
           :label="__('Orders, last 12 weeks')" :format="{ maximumFractionDigits: 0 }" />
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `data` | `(number \| null \| undefined)[]` | required | oldest first; null leaves a gap |
| `type` | `'line' \| 'area' \| 'bar'` | `'line'` | |
| `width`, `height` | `number` | `96`, `24` | px |
| `fluid` | `boolean` | `false` | fill the box's width (measured; at least 24 px) |
| `theme` | `'blue' \| 'gray' \| 'green' \| 'red' \| 'amber' \| 'violet'` | `'blue'` | |
| `showLast` | `boolean` | `true` | mark the last point (bars: the others faded) |
| `showMinMax` | `boolean` | `false` | mark the lowest and highest |
| `showValue` | `boolean` | `false` | write the last value beside |
| `reference` | `number \| null` | `null` | a dashed line across (a target) |
| `label` | `string` | «Trend» | what the series is, for the summary |
| `format` | `MeterFormat` | | |

**A11y:** `role="img"` described by a sentence: «Orders: 12 values, from 12 to 18, lowest 12, highest 18, 1 missing,
reference 15»; «no data» when empty. **Gotcha:** red/green themes say nothing by themselves; the trend's meaning goes in
words beside it.

### `meterLevel`

`meterLevel(percent: number, thresholds?: MeterThresholds): 'normal' | 'warning' | 'danger'` — the level the meters
colour by. Use it to word a figure the same way a meter beside it is coloured.

### `meterPercent`

`meterPercent(value, max, min = 0): number` — the value as a percent of the span, **not clamped** (112 = 12 % over); null
or NaN is 0.

### `meterParts`

`meterParts(parts, total?)` → `{ parts: (MeterPart & { color, percent, rounded, start })[], sum, total, rest, over }` —
what `MeterGroup` draws: each part's exact and rounded share and where it starts.

### `roundToTotal`

`roundToTotal(values: number[], target = 100): number[]` — whole numbers that add up to `target`, each as close as it can
be (largest remainder): 33.3 × 3 → 34, 33, 33. For any legend of shares.

### `DEFAULT_THRESHOLDS`

`{ warning: 90, danger: 100 }` — the meters' default levels (more is worse). Inverted defaults are 20 / 10.

### `METER_COLORS`

`['blue', 'green', 'violet', 'amber', 'teal', 'pink', 'cyan', 'orange', 'purple', 'gray']` — the colours a
`MeterPart` takes, in their default order (`MeterColor`).

---

## 4. Reading figures the server computed

Decision 0052 (`docs/REPORT.md`): a module **declares** its reports and dashboards on the server, the server groups and adds
up with the person's row rules, the page asks and draws. The browser never sums records. The methods: `api.analytics.run_report`
(`useReport`), `api.analytics.tiles` (`useReportTiles`), `api.analytics.get_dashboard_data` (the page, for `DashboardView`),
`api.analytics.list_totals` (`useListTotals`). A date key is a bucket (`2026-03`, a week as its Monday, `2026-Q1`, `2026`);
`''` is «Not set», `OTHERS` (`__others__`) the rest summed as «Others».

### `useReport`

**For:** one declared report run on the server, kept fresh while its query changes. Draw it with `ReportTable` and/or
`ReportChart`. **Not** rows already in memory (`pivot` + `PivotTable`), **not** a list's footer totals (`useListTotals`).

```ts
import { useReport, ReportTable, ReportChart, type ReportQuery } from '@/kit'
const report = useReport('sales.revenue', () => ({ rows: 'service', period: period.value }))
// fuller
const report = useReport(() => reportKey.value, () => ({
  rows: 'posting_date', bucket: 'month', columns: 'service', measures: ['revenue'],
  conditions: ['status:is:Paid'], period: { from: '2026-01-01', to: '2026-06-30' }, compare: 'last_year',
  limit: 12, sort: 'value',
}))
```

`useReport(report: MaybeRefOrGetter<string | null>, query: MaybeRefOrGetter<ReportQuery>)` →
`{ result: ShallowRef<ReportResult | null>, loading: Ref<boolean>, error: Ref<string | null>, refresh() }`.

`ReportQuery`: `rows`, `columns` (fields), `bucket` (`'day' | 'week' | 'month' | 'quarter' | 'year'`), `measures` (keys),
`conditions` (the common list's `field:op:value`), `period` (a `PERIODS` preset or `{ from, to }`), `compare`
(`'previous' | 'last_week' | 'last_year'`), `limit`, `sort` (`'value' | 'label'`).

**States:** the last answer stays while the next comes (a page never blanks); `loading` true while asking; `error` the
server's sentence (draw `ErrorState` with `retry: report.refresh`). A change of query asks once, 150 ms later; an answer
to an older question is dropped. **Live:** `pages/examples/lists/Revenue.vue`, `pages/examples/lists/Today.vue`,
`pages/analytics/ReportPage.vue`. **Gotchas:** a `null` report key never asks (and `loading` stays false: draw your
skeleton on `!result`). The query is compared as JSON: a key set to `undefined` or a function inside it counts as absent.

### `ReportTable`

**For:** a server report as its table: `PivotTable` over `toPivot`, figures in the site's format (money, hours), each a
link to the report's list filtered on it; with a comparison and no columns, the figure before and the change.

```vue
<ReportTable v-if="report.result.value" :result="report.result.value" />
<ReportTable :result="r" measure="hours" v-model:sort="sort" :caption="__('Hours by technician')" max-height="22rem" />
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `result` | `ReportResult` | required | |
| `measure` | `string` | the first measure | which figure the cells show |
| `caption` | `string` | the report's label | the table's name |
| `maxHeight` | `string` | `'32rem'` | scrolls inside past it |
| `v-model:sort` | `PivotSort` | `{ by: 'label', direction: 'asc' }` | keep it in the address |

A date axis sorts by time (its key). «Others» and a report without `list_route` have no links. **Live:**
`pages/analytics/ReportPage.vue`. **Gotcha:** `result` is required (no loading state of its own): mount it once the first
answer is there, a `ListSkeleton` before.

### `ReportChart`

**For:** a server report as a chart: `bar` (stacked by the columns), `line`, `area` (stacked), `donut` (the rows' totals),
`heatmap` (rows × columns). A bar, a point, a slice or a cell opens the list filtered on it. **Not** a chart of data the page
made up (frappe-ui's charts inside `ChartPanel`).

```vue
<ReportChart :result="report.result.value" chart="bar" :title="__('Invoiced per month')" />
<ReportChart :result="report.result.value" chart="heatmap" measure="hours" :title="__('Hours')"
             :subtitle="periodWord('this_quarter')" :loading="report.loading.value" :error="report.error.value"
             height="h-96">
  <template #actions><Button variant="ghost" icon="lucide-ellipsis" :label="__('More')" /></template>
</ReportChart>
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `result` | `ReportResult \| null` | required | null: empty chart |
| `chart` | `'bar' \| 'line' \| 'area' \| 'donut' \| 'heatmap'` | required | |
| `measure` | `string` | the first | |
| `title`, `subtitle` | `string` | — | the chart card's |
| `loading` | `boolean` | — | the chart's loading state, **only while there is no result yet** |
| `error` | `string \| null` | `null` | the chart's error state with this sentence |
| `height` | `'h-56' \| 'h-64' \| 'h-72' \| 'h-80' \| 'h-96'` | `'h-72'` | through `ChartPanel` |

**Slot:** `actions` (the card's corner). **Gotchas:** `heatmap` without columns draws bars. The chart's colours say
nothing alone: put `ReportTable` with the same result near it (the piece does not draw the table). Axis numbers are short
(`formatAxis`: «12 k»), tooltips full (`formatFigure`). **Live:** `pages/examples/lists/Revenue.vue`,
`pages/analytics/ReportPage.vue`.

### `useReportTiles`

**For:** a page's headline figures, computed by the server in one call, ready for `KpiStrip`.

```ts
import { useReportTiles, KpiStrip } from '@/kit'
const figures = useReportTiles(() => [
  { report: 'sales.revenue', measure: 'revenue', label: __('This month'), period: 'this_month',
    compare: 'previous', trend: 'day' },
  { report: 'service.jobs', measure: 'count', label: __('Jobs open'), conditions: ['status:is:Open'] },
])
```
```vue
<KpiStrip :items="figures.kpis.value" :loading="figures.loading.value" />
```

`useReportTiles(tiles: MaybeRefOrGetter<TileAsk[]>)` → `{ results, kpis, loading, error, refresh }`. `TileAsk`:
`{ report, measure, label?, period?, compare?, trend? (a Bucket: the sparkline), conditions? }`. `kpis` is `tileKpi` of
each result; before the first answer, one empty figure per tile (the strip keeps its shape). A tile the person may not
see comes back with `error` and is drawn as NumberCard's error, in its place. **Live:** `pages/examples/lists/Today.vue`,
`pages/examples/lists/Revenue.vue`. **Gotcha:** `loading` starts `true`.

### `KpiStrip`

**For:** 1–6 headline figures as type in one bordered strip split by dividers (frappe-ui's `NumberCard` without its card),
each against the period before. **Not** a card per figure, **not** a chart.

```ts
import { KpiStrip, type Kpi } from '@/kit'
```
```vue
<KpiStrip :items="[{ title: __('Open jobs'), value: 42 }, { title: __('Late'), value: null }]" />
<KpiStrip :items="figures.kpis.value" :loading="figures.loading.value" />
```

| Prop | Type | What it does |
|---|---|---|
| `items` | `Kpi[]` | the figures |
| `loading` | `boolean` | every figure's loading state |

`Kpi`: `title`, `value` (`number | string | null`: null prints «—»), `prefix`, `suffix`, `delta`, `deltaSuffix`,
`deltaCaption` («vs last week»), `negativeIsBetter`, `format(value)`, `sparkline: { data, type?: 'area' | 'line' | 'bar' }`,
`error` (why it cannot be shown, said in its place), `tone` (`'red' | 'amber'`: a figure that asks for attention — run
out, late, soon — tints its cell and puts a dot beside its title; at rest leave it out, gray), `to` (a route: the cell
leads to the records it counts, a list's view or filter). The delta is green or red **with** its arrow and sign.
**Phone:** cells stack (`minmax(10rem, 1fr)`), dividers turn horizontal. **Live:** `/boilerplate/kit` tab «Dashboards»;
`pages/examples/Dashboard.vue`. **Gotcha:** items are keyed by `title`: two figures with the same title collide.

### `DashboardView`

**For:** a dashboard a module declares: its figures (a `KpiStrip`), its charts and short lists, then the saved reports put
on it, which whoever holds «Share reports» moves or takes off.

```ts
import { DashboardView } from '@/kit'
import type { DashboardData } from '@/kit/reports/DashboardView.vue'
```
```vue
<DashboardView :data="data" :loading="loading" @move="move" @remove="remove" />
```

| Prop / event | Type | What it does |
|---|---|---|
| `data` | `DashboardData` | `{ key, label, description, may_change, period, conditions, filters, tiles, parts }` from `api.analytics.get_dashboard_data` (the page fetches it) |
| `loading` | `boolean` | the figures' loading state |
| `move` | `(name, 'up' \| 'down')` | a saved report moved (menu «Move up/down», only when `may_change`) |
| `remove` | `(name)` | «Take off the dashboard» |

A part (`DashboardPart`: `{ key, label, chart, wide, report, result?, error?, saved? }`) with `error` is a `Panel` with
the sentence; `chart: 'table'` a `ReportTable` in a `Panel`; any other a `ReportChart`. `wide` spans both columns from
`lg`. **Phone:** one column, charts `h-64`. **Live:** `pages/analytics/DashboardPage.vue`. **Gotcha:** the page fetches,
filters the period and calls the server for move/remove; the view only draws and emits.

### `useListTotals`

**For:** a list's totals over the **whole filtered set**, from the server, with the same Frappe filters as its rows.
`DataTable` and `useCollection` call it for their footer: **a page does not**.

`useListTotals(doctype, filters, fields: MaybeRefOrGetter<TotalAsk[]>, orFilters = null)` → `{ value, error, loading,
refresh }`; `TotalAsk = { field, aggregate: 'sum' | 'avg' | 'min' | 'max' }`; `value.value` is `{ count, totals: { [field]:
{ sum?, avg?, … } } }`. **Gotchas:** the ref is named `value`, so it reads `totals.value.value?.totals.grand_total.sum`. No
`fields`, no call (and no `count`). Live: `kit/reports/useListTotals.ts` (the common list's footer).

### `ChartPanel`

**For:** the card of a frappe-ui chart **with a height** (a chart fills its parent, and is 0 px tall without one).
**Not** a server report (`ReportChart` already sits in one).

```vue
<ChartPanel><BarChart :data="rows" x="day" y="hours" :title="__('Hours per day')" /></ChartPanel>
<ChartPanel height="h-96"><LineChart … /></ChartPanel>
```

`height`: `'h-56' | 'h-64' | 'h-72' | 'h-80' | 'h-96'`, default `'h-72'`. Default slot: the chart (give the chart its
`title`). **Live:** `/boilerplate/kit` tab «Dashboards»; `pages/examples/Dashboard.vue`, `pages/examples/Reports.vue`.
**Gotcha:** only those five heights (a class built elsewhere gets no CSS).

### Report helpers

Pure functions over a `ReportResult` (tested in `tests/unit/reports-engine.spec.ts`), for a page that draws a report its
own way or words a figure beside one.

### `formatFigure`

`formatFigure(value, kind: 'number' | 'currency' | 'hours' | 'minutes' = 'number'): string` — a figure in the site's
format: money with its symbol, hours as «12,5 h» (minutes turned into hours), «—» for null.

### `formatAxis`

`formatAxis(value, kind = 'number'): string` — the same, short, for a chart's axis («12 k», «€ 3,4 Mln»).

### `bucketLabel`

`bucketLabel(key, bucket, short = false): string` — a date bucket in words («mar 2026», «T1 2026», «week of 30 Nov»).

### `keyLabel`

`keyLabel(dim: ReportDimension | null, key: ReportKey | string, short = false): string` — the label of an axis key
everywhere it is drawn: «Others», «Not set» (or «Total» without a dimension), a bucket's words, else the server's label.

### `percentChange`

`percentChange(value, previous): number | null` — the change in percent with one decimal; null with no previous or a
previous of 0.

### `compareCaption`

`compareCaption(compare, preset?): string` — «vs last year», «vs last week», «vs the month before» (from the period
preset), «vs the period before».

### `periodWord`

`periodWord(preset: string): string` — a `PERIODS` preset in words («This month», «Last 30 days»).

### `bucketWord`

`bucketWord(bucket): string` — «Day», «Week», «Month», «Quarter», «Year».

### `reportCell`

`reportCell(result, row, column, measure): number | null` — one cell's figure (null when no row fell in it).

### `toPivot`

`toPivot(result, measure): PivotResult` — the server's result as the kit's pivot, for `PivotTable`: the cells and totals
**exactly as the server computed them** (nothing added up again).

### `chartRows`

`chartRows(result, measure, short = true)` → `{ data, series }` — rows for frappe-ui's charts: one per row key
(`label` its words), one column per column key, or `value` without columns.

### `drillTo`

`drillTo(result, row, column = null): RouteLocationRaw | null` — the report's list filtered on a cell (the report's own
conditions and period, then the row's and column's; a date axis replaces the period on its field). Null without a
`list_route`, or for «Others».

### `tileKpi`

`tileKpi(t: TileResult): Kpi` — a server tile as `KpiStrip`'s figure: formatted, the percent change with its caption,
`negativeIsBetter` from `good_when`, a sparkline from a series of two or more, `error` in place.

### `OTHERS`

`'__others__'` — the key of the rest summed as «Others» (no drill-down).

### `PERIODS`

The period presets a report takes: `today`, `yesterday`, `this_week`, `last_week`, `this_month`, `last_month`,
`this_quarter`, `last_quarter`, `this_year`, `last_year`, `last_7_days`, `last_30_days`, `last_90_days`,
`last_12_months` (`ReportPeriod`). A page's period choice offers these (`periodWord` for the words), or `PeriodPicker`.

---

## 5. Adding up rows already in memory

Only for data that is already in the page and does not come from a list: a document's lines, a table the page built.
Figures over records are a server report (§4), never these.

### `PivotTable`

**For:** a pivot as a table: rows by one field, columns by another, the measure in the cells, totals at the end of each
row and at the foot; sortable headers; first column, header and totals row sticky while it scrolls both ways. Draws
`pivot()` and (through `ReportTable`) a server report.

```ts
import { PivotTable, pivot, type PivotSort } from '@/kit'
const result = computed(() => pivot(lines.value, { rows: 'service', columns: 'month', value: 'amount', aggregate: 'sum' }))
const sort = ref<PivotSort>({ by: 'total', direction: 'desc' })
```
```vue
<PivotTable :result="result" :row-header="__('Service')" />
<PivotTable :result="result" v-model:sort="sort" :row-header="__('Service')" :row-label="serviceLabel"
            :column-label="monthLabel" :format="(v) => formatCurrency(v)" :caption="__('Revenue by service')"
            max-height="24rem" :cell-to="(row, column) => ({ name: 'Invoices', query: { service: row } })" />
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `result` | `PivotResult` | required | |
| `rowHeader` | `string` | required | the first column's header (and the region's name without `caption`) |
| `rowLabel`, `columnLabel` | `(key) => string` | the key, `''` as «(none)» | |
| `format` | `(value: number) => string` | `formatNumber`, two decimals | |
| `caption` | `string` | — | the table's name (`<caption>` for screen readers) |
| `maxHeight` | `string` | — (ReportTable: `'32rem'`) | scrolls inside past it |
| `cellTo` | `(row, column \| null) => RouteLocationRaw \| null` | — | each figure a link (`column` null: the row total) |
| `compare` | `{ label, rowTotal(row), total } \| null` | — | two more columns: the figure before and the change (arrow and «+12,5 %») |
| `sortKey` | `(key) => string` | the label | what «by name» sorts on (a date key sorts by time) |
| `v-model:sort` | `PivotSort` | `{ by: 'total', direction: 'desc' }` | `{ by: 'label' \| 'total' \| { by: 'column', column } , direction }` |

**Sorting:** the first header sorts by name (A→Z first), every other by its figures (biggest first); again flips.
`aria-sort` on headers; header buttons are real buttons. Empty cells «—». **A11y:** a focusable `region` (keyboard
scroll), a real `<table>` (the kit's). **Live:** `/boilerplate/kit` tab «Dashboards» («PivotTable · pivot()»);
`pages/examples/Reports.vue`. **Gotcha:** keep `sort` in the address for a shareable view; the table never re-sums.

### `pivot`

`pivot(rows, { rows, columns?, value?, aggregate: 'sum' | 'count' | 'avg' }): PivotResult` — rows into a table: `rowKeys`,
`columnKeys`, `value(r, c)`, `rowTotal(r)`, `columnTotal(c)`, `total`, `count`. Averages of totals come from the sums and
counts underneath, not the average of averages. A missing value is the key `''`. Pure and synchronous: a few thousand
rows on every change.

### `sortPivot`

`sortPivot(result, sort: PivotSort, labelOf = (k) => k): PivotResult` — the same result with its rows reordered (by name,
by total, by one column); empty cells last.

### `compareKeys`

`compareKeys(a, b): number` — the order of keys by name: natural numbers, case-insensitive, `''` last.

### `pivotToCsv`

`pivotToCsv(result, { rowHeader, totalLabel, rowLabel?, columnLabel?, decimals = 2, separator = ',', decimalSeparator =
'.' }): string` — the table as CSV (RFC 4180) with its totals; counts are whole. For a spreadsheet in Italian:
`separator: ';', decimalSeparator: ','`.

### `csvField`

`csvField(value, separator = ','): string` — one field quoted when it holds the separator, a quote or a line break.

### `downloadText`

`downloadText(filename, text, type = 'text/csv;charset=utf-8')` — downloads the text; a CSV gets a BOM so accented letters
read in a spreadsheet. Records out of a list go through the list's Export (`exportList`), not this.

---

## 6. Seeing the next days

### `AgendaList`

**For:** the next few days at a glance on a dashboard: each day a heading («Today», «Tomorrow», «Monday 23 November») with
its count, its items by time, each a link to its record. **Not** a calendar (the common list's Calendar mode), **not**
people over hours (`ResourceTimeline`).

```ts
import { AgendaList, type AgendaDay } from '@/kit'
```
```vue
<AgendaList :days="days" />
<AgendaList :days="days" :phone="isMobile" :empty-text="__('No visits planned this week.')" />
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `days` | `AgendaDay[]` | required | `{ day: Day, items: AgendaItem[] }` |
| `emptyText` | `string` | «Nothing planned for the next days.» | when no day has items |
| `phone` | `boolean` | — | bigger time column text |

`AgendaItem`: `{ id, time? ('HH:mm', already in the person's zone; none: «All day»), title, meta? (one line: customer ·
technician), status? (a `StatusBadge`), route? (the whole row a link) }`. Days with nothing are left out. Each day is a
`<section>` named by its heading. **Live:** `/boilerplate/kit` tab «Dashboards»; `pages/examples/Dashboard.vue`.
**Gotcha:** the server sorts the items; the piece does not.

### `DayStrip`

**For:** picking one day on a phone: the week as seven days, the busy ones dotted, arrows for the week before and after,
the day's long name to come back to today. A day planner's head (rule 30: never tabs for days). **Not** a date field
(`DatePicker`), **not** a calendar.

```ts
import { DayStrip } from '@/kit'   // kit/agenda/DayStrip.vue
```
```vue
<DayStrip v-model="day" :today="today()" />
<DayStrip v-model="day" :today="today()" :busy="new Set(jobs.map((j) => j.day))" />
```

| Prop | Type | What it does |
|---|---|---|
| `v-model` | `Day` (`'YYYY-MM-DD'`), required | the day picked |
| `today` | `Day`, required | which day is today (from `kit/time.ts` `today()`: the person's zone) |
| `busy` | `Set<Day>` | days with something: a dot under them |

**A11y:** the days are a `radiogroup` named «Day», each a `radio` with `aria-checked` and its long date as name; «Previous
week» / «Next week» buttons move by seven days. Names in the app's language (`appLocale`). **Live:**
`pages/dispatch/MyDay.vue`, `pages/dispatch/PhonePlanner.vue`. **Gotcha:** no arrow-key roving: every day is its own Tab
stop.

---

## 7. Seeing who someone is

| The person sees… | Use |
|---|---|
| one person in a line or a cell: face and name | `UserChip` (cell kind `person`) |
| a person's card: how to reach them, a few facts | `UserCard` |
| several people in little room | `AvatarGroup` (cell kind `people`) |
| a count or a presence on an icon or a face | `Chip` |

### `UserChip`

**For:** one person inline: avatar and name, optionally a line under it, presence and a link to them.

```ts
import { UserChip } from '@/kit'
```
```vue
<UserChip :name="job.technician_name" :image="job.technician_image" />
<UserChip :name="u.full_name" :image="u.user_image" size="md" :description="u.role" presence="online"
          :route="{ name: 'Person', params: { name: u.name } }" />
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `name` | `string \| null` | — | null or empty: «—» |
| `image` | `string \| null` | — | else initials |
| `size` | `'xs' \| 'sm' \| 'md' \| 'lg'` | `'sm'` | avatar `xs`, `sm`, `md`, `xl` |
| `hideName` | `boolean` | — | avatar only, the name kept for screen readers |
| `description` | `string` | — | a second line (not at `xs`) |
| `presence` | `'online' \| 'away' \| 'busy' \| 'offline'` | — | a dot on the avatar, its word for screen readers |
| `route` / `href` | `RouteLocationRaw` / `string` | — | the chip a link |

Long names truncate with the full name as `title`. **Live:** `/boilerplate/kit/display` («UserChip»).

### `UserCard`

**For:** a person's card: face, name, a line, e-mail and phone as links, a few details, actions. On a record's side, a
contact list, a popover. **Not** one person in a line (`UserChip`).

```ts
import { UserCard, type UserCardDetail } from '@/kit'
```
```vue
<UserCard :name="c.full_name" :email="c.email" :phone="c.mobile_no" />
<UserCard :name="t.full_name" :image="t.image" :description="__('Technician · North area')" presence="busy"
          :details="[{ icon: 'lucide-map-pin', text: t.city }, { icon: 'lucide-wrench', text: t.skill, label: __('Skill') }]"
          orientation="vertical" :bordered="false" :route="{ name: 'Person', params: { name: t.name } }">
  <template #actions><Button :label="__('Assign')" /></template>
</UserCard>
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `name` | `string` | required | |
| `image`, `description` | `string` | — | |
| `presence` | presence | — | as `UserChip` |
| `email` | `string` | — | a `mailto:` line |
| `phone` | `string` | — | a `tel:` line (digits only in the link) |
| `details` | `UserCardDetail[]` | — | `{ icon, text, href?, label? }`: one line each; `label` names it for screen readers |
| `route` | `RouteLocationRaw` | — | the name a link |
| `orientation` | `'horizontal' \| 'vertical'` | `'horizontal'` | vertical: centred, bigger face |
| `bordered` | `boolean` | `true` | the card's border |

**Slots:** default (below the lines), `actions`. An `<article>` named by the name; avatar `2xl` (vertical `3xl`).
**Live:** `/boilerplate/kit/display` («UserCard»).

### `AvatarGroup`

**For:** several people in little room: faces overlapping, «+N» after `max`, all names in a tooltip.

```vue
<AvatarGroup :people="job.team" />
<AvatarGroup :people="[{ name: 'Anna Rossi', image: a }, { name: 'Luca Bianchi' }]" :max="3" size="sm" />
```

`people: { name, image? }[]`; `max` 4; `size` `'xs' | 'sm' | 'md'` (`'md'`). The whole group is a `role="img"` named by
the names; «+N» is said «and N more». **Live:** `/boilerplate/kit` tab «Layout and navigation». **Gotcha:** on touch the
names are in a tooltip only: on a phone write the names somewhere too.

### `Chip`

**For:** a small mark on something: a count (unread, to do), a word («New»), or a presence dot on a face. The thing is the
default slot; the mark sits on its corner.

```ts
import { Chip } from '@/kit'
```
```vue
<Chip :count="unread"><Button variant="ghost" icon="lucide-bell" :label="__('Notifications')" /></Chip>
<Chip presence="online"><Avatar :label="name" /></Chip>
<Chip text="New" theme="blue" position="top-left" size="sm" :label="__('New feature')"><span>{{ __('Reports') }}</span></Chip>
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `count` | `number` | — | the figure; past `max` «99+» |
| `text` | `string` | — | a short word instead |
| `max` | `number` | `99` | |
| `presence` | `'online' \| 'away' \| 'busy' \| 'offline'` | — | a dot coloured by presence |
| `theme` | `'red' \| 'blue' \| 'green' \| 'amber' \| 'gray'` | `'red'` | count/text colour |
| `position` | `'top-right' \| 'bottom-right' \| 'top-left' \| 'bottom-left'` | bottom-right with presence, else top-right | |
| `inset` | `boolean` | true with presence | moves the mark inside (round things) |
| `size` | `'sm' \| 'md' \| 'lg'` | `'md'` | |
| `show` | `boolean` | `true` | |
| `showZero` | `boolean` | `false` | 0 is hidden unless this |
| `label` | `string` | the presence word, «{0} new», or the text | said to screen readers; `''` when the thing says it already |

The mark itself is `aria-hidden`; the label goes in a hidden span. **Live:** `/boilerplate/kit/display` («Chip»).
**Gotchas:** red means a count to act on, never a status (rule 11: one red on the screen). The count's text is `text-white`
on its colour (not a token class).

---

## 8. Reading a status or a level

### `StatusBadge`

**For:** a document's status as its word on its colour, the same colour for the same word everywhere (rule 30: statuses
come from the kit). **Not** a level of a rule (`LevelBadge`), **not** a free tag (`Badge`).

```ts
import { StatusBadge } from '@/kit'
```
```vue
<StatusBadge :status="doc.status" />
<StatusBadge :status="row.workflow_state" size="md" context="Workflow state" />
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `status` | `string \| null` | — | null or empty: «—» |
| `size` | `'sm' \| 'md' \| 'lg'` | `'sm'` | |
| `context` | `string` | `'Status'` | gettext context for the word's translation |

The default map (`kit/display/statusThemes.ts`): **blue** Open, New, Active, Submitted, Sent; **amber** In Progress, Pending,
Hold, On Hold; **gray** Draft, Cancelled, Inactive, Off, Disabled; **green** Done, Completed, Closed, Paid, Approved,
Resolved, On; **red** Overdue, Failed, Rejected, Expired. Anything else gray. **Live:** every list (cell kind `status`),
`/boilerplate/kit` tab «Lists». **Gotchas:** keys are exact words (case-sensitive: «in progress» is gray). A theme outside
`Badge`'s (`gray | blue | green | amber | red | violet`), say `orange`, is silently gray.

### `statusTheme`

`statusTheme(status: string): BadgeTheme` — the colour the kit gives a status word (for a dot, a bar, a chart's series in
the same colour as its badge).

### `registerStatusThemes`

`registerStatusThemes(map: Record<string, BadgeTheme>)` — adds or overrides words in the **global** map. A module calls it
once for its own statuses (`pages/dispatch/jobs.ts`, `pages/examples/data/store.ts`); `useRecord` calls it for a
workflow's states with their Frappe style (Success green, Warning amber, Danger red, Primary and Info blue, Inverse gray).
**Gotcha:** global, last one wins: two modules giving one word two colours fight.

### `LevelBadge`

**For:** how hard a rule bites, as its word on its colour: Off gray, Warning and Warning with reason amber, Block with
reason red, External block violet. The rules' panels and lists. **Not** a document status (`StatusBadge`).

```ts
import { LevelBadge } from '@/kit'   // kit/rules/LevelBadge.vue
```
```vue
<LevelBadge :level="rule.level" />
<LevelBadge :level="rule.level" size="md" />
```

Props: `level` (`string | null`), `size` (`'sm' | 'md' | 'lg'`). Words translated with context «Rule level». **Live:**
`pages/settings/panels/RulePanel.vue`. **Gotcha:** a null level draws nothing (not «—»): write the «—» yourself in a cell.

---

## 9. Reading what happened and what changed

| The person reads… | Use |
|---|---|
| a record's comments and changes, and writes one | `ActivityTimeline` + `CommentComposer` |
| a real Frappe document's timeline (versions, comments, mails) | `@framework/ui` `ActivityTimeline` + `useActivityTimeline` (the record page has it) |
| the steps of a process | `Timeline` (§1) |
| two versions of a text side by side | `DiffView` |

### `ActivityTimeline`

**For:** what happened on a record, oldest first: comments (with author, time, «edited»), changes (status from → to, a
field set, a file added), each with its icon. Own comments can be edited and deleted.

```ts
import { ActivityTimeline, CommentComposer, type ActivityEntry } from '@/kit'
```
```vue
<ActivityTimeline :items="entries" />
<ActivityTimeline :items="entries" :mentions="people" :phone="isMobile"
                  @update="(id, payload) => saveComment(id, payload)" @delete="(id) => removeWithUndo(id)" />
<ActivityTimeline :items="lastFive" compact :empty-text="__('No activity yet.')" />
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `items` | `ActivityEntry[]` | required | comments and events, in order |
| `mentions` | `MentionOption[]` | — | who `@` offers while editing |
| `compact` | `boolean` | — | one line each, text clamped to two lines, no menus (a side panel, a card) |
| `phone` | `boolean` | — | the composer's 16 px text |
| `emptyText` | `string` | «Nothing has happened here yet.» | |

`ActivityComment`: `{ kind: 'comment', id, author: { name, image? }, at, html, edited?, mine? }` — `html` is passed through
`sanitizeHtml` before it is drawn. `ActivityEvent`: `{ kind: 'event', id, author?, at, action (the sentence, «set the
priority»), icon? (default `lucide-circle-dot`), from?, to? (two `StatusBadge`s with an arrow), detail?, detailRoute?,
target?: { label, route } }`.

**Emits:** `update(id, payload: CommentPayload)` (an edited comment: `{ html, mentions }`), `delete(id)`. Own comments
(`mine`) have a ⋯ menu «Edit» / «Delete comment»; editing opens `CommentComposer` in place. Time is relative («3 hours
ago») with the full date as `title`. An `<ol>` named «Activity». **Live:** `/boilerplate/kit` tab «Records and forms»;
`pages/examples/TechnicianRecord.vue`, `pages/examples/complex/ProjectPage.vue`, `pages/examples/PurchaseOrderRecord.vue`.
**Gotcha:** answer `delete` with an Undo toast (overlays.md), not a confirm.

### `CommentComposer`

**For:** writing a comment with `@` mentions and simple formatting (bold, lists, links, code). Lazy in the barrel (it
brings the editor).

```ts
import { CommentComposer } from '@/kit'
```
```vue
<CommentComposer v-model="html" :mentions="people" :submitting="saving" @submit="post" />
<CommentComposer v-model="draft" editing :submit-label="__('Save')" autofocus @submit="save" @cancel="stop"
                 :phone="isMobile" :placeholder="__('Answer the customer')" :label="__('Answer')" primary />
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `v-model` | `string` (HTML) | — | the text |
| `mentions` | `MentionOption[]` (`{ label, value }`) | — | who `@` offers |
| `placeholder` | `string` | «Write a comment, @ to mention someone» | |
| `submitLabel` | `string` | «Comment» (editing «Save») | |
| `submitting` | `boolean` | — | the button's loading, the editor locked |
| `editing` | `boolean` | — | Save and Cancel; Esc cancels |
| `phone` | `boolean` | — | 16 px text (no zoom on iOS) |
| `label` | `string` | «Comment» | the editor's accessible name |
| `primary` | `boolean` | — | a solid send button |
| `autofocus` | `boolean` | — | |

**Emits:** `submit({ html, mentions })` (mentions deduplicated), `cancel`. Ctrl/⌘+Enter sends. Images, video and
attachments are off. **Live:** `pages/examples/DocActivity.vue`, `pages/examples/RequestsInbox.vue`,
`pages/examples/CustomerRecord.vue`. **Gotchas:** the page saves and then clears the `v-model` itself; an empty text does
not send. The hint under it says «Ctrl+Enter» on a Mac too.

### `sanitizeHtml`

`sanitizeHtml(html: string): string` — the HTML a comment may hold (paragraphs, line breaks, bold, italic, strike,
underline, code, quotes, lists, headings, links with `http`, `https`, `mailto`, `tel` or relative `href`, and mention
spans with their `data-id`/`data-label`); every other tag and attribute is dropped. `ActivityTimeline` calls it; call it
yourself before `v-html` of any text a person wrote.

### `htmlToText`

`htmlToText(html: string): string` — the plain text of a comment (a preview, a notification, a search).

### `DiffView`

**For:** what changed between two versions of a text: lines added and removed, the changed words marked, unchanged runs
folded. A template, a note, a configuration. **Not** a record's field changes (the record's activity), **not** code to
read (`CodeBlock`).

```ts
import { DiffView } from '@/kit'
```
```vue
<DiffView :before="old.body" :after="doc.body" />
<DiffView :before="v1" :after="v2" :before-label="__('Version 3')" :after-label="__('Version 4')" v-model:mode="mode"
          :context="5" ignore-whitespace mono :words="false" />
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `before`, `after` | `string` | required | |
| `beforeLabel`, `afterLabel` | `string` | «Before», «After» | |
| `context` | `number` | `3` | unchanged lines kept around a change |
| `words` | `boolean` | `true` | mark the changed words inside a changed line |
| `ignoreWhitespace` | `boolean` | `false` | |
| `lineNumbers` | `boolean` | `true` | |
| `mono` | `boolean` | `false` | monospace text |
| `header` | `boolean` | `true` | labels, «+N −N» and the toggle |
| `modeToggle` | `boolean` | `true` | the Unified / Side by side toggle |
| `v-model:mode` | `'unified' \| 'split'` | `'unified'` | |

**States:** the same text → «The two versions are the same.»; folded runs are buttons «Show {0} unchanged lines».
Added lines green with «+», removed red with «−», each said «Added:» / «Removed:» to screen readers; the summary is said
«{0} lines added, {1} removed». A `region` named «Changes». **Phone:** always unified, no toggle. **Live:**
`/boilerplate/kit/display` («DiffView», «DiffView, code side by side»). **Gotcha:** no syntax colours.

### Diff helpers

The engine under `DiffView` (`kit/display/diff.ts`), pure.

### `diffLines`

`diffLines(oldText, newText, { ignoreWhitespace? }): DiffLine[]` — `{ op: 'equal' | 'add' | 'remove', text, oldNo?, newNo? }`
per line.

### `diffWords`

`diffWords(oldLine, newLine, minSimilarity = 0.4)` → `{ old: WordPart[], new: WordPart[] } | null` — the words that
changed in a pair of lines; null when the two lines are too different to pair.

### `diffStats`

`diffStats(lines): { added, removed }`.

### `myersDiff`

`myersDiff(a, b, equals, maxDistance = 2000): Edit[]` — the shortest edit between two arrays. Past `maxDistance` edits the
middle is reported removed then added (fast, not minimal).

### `unifiedRows`

`unifiedRows(lines, { context = 3, expanded?: Set, words = true }): UnifiedRow[]` — rows for one column: lines and folds.

### `splitRows`

`splitRows(lines, options): SplitRow[]` — rows for two columns: pairs (left/right) and folds.

---

## 10. Reading and copying technical values

| The person… | Use |
|---|---|
| reads code or a configuration, and copies it | `CodeBlock` |
| explores an answer, a payload, a log entry as data | `JsonViewer` |
| copies one value they can read (an ID, an IBAN, a link, a key) | `CopyableField` |
| copies something next to where it is shown | `CopyButton` |
| sees what matched their search inside a text | `Highlight` |
| scans or shows a code to scan | `QrScanner` / `QrCode` |

### `CodeBlock`

**For:** reading code with its colours, line numbers, highlighted lines, long ones folded, and copying it. Lazy in the
barrel (highlight.js, its common languages). **Not** two versions to compare (`DiffView`), **not** data to explore
(`JsonViewer`), **not** a code to edit (frappe-ui `CodeEditor`, forms).

```ts
import { CodeBlock } from '@/kit'
```
```vue
<CodeBlock :code="snippet" lang="python" />
<CodeBlock :code="hook" filename="hooks.py" line-numbers :start-line="40" highlight="42,45-47" :max-lines="20"
           v-model:wrap="wrap" :copy-label="__('Copy the hook')">
  <template #actions><Button variant="ghost" :label="__('Open')" /></template>
</CodeBlock>
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `code` | `string` | required | |
| `lang` | `string` | from `filename` | `py`, `js`, `mjs`, `cjs`, `ts`, `vue`/`html`/`xml`/`svg` (as XML), `json`, `css`, `scss`, `md`, `sql`, `sh`, `bash`, `yml`, `yaml`, `toml`/`ini`, `php`, `java`, `go`, `rs`, `rb`, `diff`, `patch` |
| `filename` | `string` | — | shown in the header; gives the language |
| `lineNumbers` | `boolean` | `false` | sticky while it scrolls sideways |
| `startLine` | `number` | `1` | |
| `highlight` | `string \| number[]` | — | `'2,5-7'` |
| `maxLines` | `number` | — | folds past it, only if it would hide 3 lines or more («Show {0} more lines» / «Show less») |
| `header` | `boolean` | `true` | without it the copy button floats in the corner |
| `copy` | `boolean` | `true` | |
| `copyLabel` | `string` | «Copy code» | |
| `wrapToggle` | `boolean` | `true` | the Wrap lines button |
| `v-model:wrap` | `boolean` | `false` | |

**Slot:** `actions` (header). The code is a focusable `region` (keyboard scroll). Colours in `kit/display/code.css` (tokens,
both themes). **Live:** `/boilerplate/kit/display` («CodeBlock»). **Gotcha:** with no `filename` and no `lang` the header
says the literal word `text`.

### `JsonViewer`

**For:** exploring structured data as a tree: open and close branches, search keys and values, see a node's path, copy a
value or the whole. A webhook's payload, an integration's answer, a log entry. **Not** code to read (`CodeBlock`).

```ts
import { JsonViewer } from '@/kit'
```
```vue
<JsonViewer :value="payload" />
<JsonViewer :value="log.data" :label="__('Answer')" :expand-depth="2" :page-size="50" max-height="32rem" root-name="answer" />
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `value` | `unknown` | required | already parsed |
| `label` | `string` | «JSON» | the tree's name |
| `expandDepth` | `number` | `1` | levels open at first (`0`: all closed) |
| `pageSize` | `number` | `100` | children shown before «Show more» |
| `searchable` | `boolean` | `true` | the search field |
| `maxHeight` | `string` | `'24rem'` | |
| `rootName` | `string` | `'$'` | the path's start |

Search is case- and accent-insensitive, opens the branches of each match; Enter / Shift+Enter (or the arrows by the
field) go to the next / previous; the count is said. «Expand all» (up to 2000 nodes) / «Collapse all», «Copy JSON». The
selected node's path at the foot with «Copy path» and «Copy value». **A11y:** `tree` / `treeitem` with level, size,
position, expanded, selected; ↑ ↓ Home End move, → ← open and close, Enter and Space toggle, Ctrl/⌘+C copies the value
(when no text is selected). **Live:** `/boilerplate/kit/display` («JsonViewer»). **Gotcha:** no virtual rows: a very wide
level relies on `pageSize`.

### `formatPath`

`formatPath(path: JsonPath, root = '$'): string` — `$.items[2].name`, `$["unit price"]`.

### `searchJson`

`searchJson(root, query, { cap = 500, pageSize = 100 })` → `{ matches, open, limits, capped }` — the paths that match, the
branches to open and the page each needs; `capped` past `cap` matches.

### `CopyButton`

**For:** copying something shown next to it: an icon button, a tick for 1.5 s, «Copied» said. **Not** a value with its
own label (`CopyableField`).

```vue
<CopyButton :text="invoice.name" />
<CopyButton :text="link" :label="__('Copy link')" show-label size="md" variant="outline" @copied="track" />
```

| Prop | Type | Default |
|---|---|---|
| `text` | `string`, required | |
| `label` | `string` | «Copy» (the tooltip and name) |
| `showLabel` | `boolean` | `false` |
| `size` | `'xs' \| 'sm' \| 'md'` | `'sm'` |
| `variant` | `'ghost' \| 'subtle' \| 'outline'` | `'ghost'` |
| `disabled` | `boolean` | |

**Emits:** `copied(text)`. A failed copy shows a cross and «Couldn't copy». The click does not bubble (safe in a clickable
row). `inheritAttrs: false`: classes go on the button.

### `CopyableField`

**For:** a value to read and copy, not to edit: a record's ID, an IBAN, an invitation link, an API key. The copy button
names what it copies («Copy IBAN»).

```vue
<CopyableField :value="c.iban" :label="__('IBAN')" group />
<CopyableField :value="key" :label="__('API key')" secret :description="__('Shown once')" size="md" />
<CopyableField :value="invite" :label="__('Invitation link')" :href="invite" @copied="toastCopied" />
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `value` | `string \| null` | required | empty: «—», nothing to copy |
| `label`, `description` | `string` | — | |
| `secret` | `boolean` | — | dots with the last four, Show / Hide; copies the real value |
| `group` | `boolean` | — | blocks of four, copied without the spaces |
| `href` | `string` | — | the value a link (new tab) |
| `size` | `'sm' \| 'md'` | `'sm'` | |

**Emits:** `copied(text)`. A `group` named by its label. **Live:** `/boilerplate/kit/display` («CopyableField»).

### `copyText`

`copyText(text): Promise<boolean>` — copies; never throws (false when it could not). Clipboard API, then the old
`execCommand` way (a site on plain http).

### `maskValue`

`maskValue(value, { visibleEnd = 4, visibleStart = 0, char = '•' }): string` — hides all but the ends, keeps spaces; a
value too short to show any is hidden whole.

### `groupValue`

`groupValue(value, size = 4): string` — `IT60 X054 2811…`.

### `Highlight`

**For:** marking in a text what the person searched: a result list, a filtered table, the palette. `<mark>` on amber.

```vue
<Highlight :text="row.customer_name" :query="search" />
<Highlight :text="note" :query="['pump', 'valve']" whole-word :match-all="false" split-words />
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `text` | `string` | required | |
| `query` | `string \| string[]` | required | |
| `ignoreCase` | `boolean` | `true` | |
| `ignoreAccents` | `boolean` | `true` | «perche» marks «perché» |
| `matchAll` | `boolean` | `true` | every match, not only the first |
| `wholeWord` | `boolean` | `false` | |
| `splitWords` | `boolean` | `false` | each word of the query on its own |

**Live:** `/boilerplate/kit/display` («Highlight»).

### `highlightParts`

`highlightParts(text, query, options: MatchOptions): TextPart[]` — `{ text, match }` parts to draw yourself.

### `findMatches`

`findMatches(text, query, options): [start, end][]` — the matches, overlaps merged.

### `matchesText`

`matchesText(text, query, options): boolean` — whether it matches (filter with the same rules you mark with).

### `QrCode`

**For:** showing a code to scan: a link to open on the phone, a label to print. Lazy in the barrel (`uqr`).

```vue
<QrCode :value="link" />
<QrCode :value="asset.url" :size="200" :margin="4" ecc="H" downloadable :filename="asset.name" :download-size="2048"
        :label="__('Code of {0}', [asset.name])">
  <template #caption>{{ asset.name }}</template>
</QrCode>
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `value` | `string` | required | empty: «—» |
| `size` | `number` (px) | `160` | |
| `margin` | `number` (modules) | `2` | `4` for print |
| `ecc` | `'L' \| 'M' \| 'Q' \| 'H'` | `'M'` | error correction |
| `themed` | `boolean` | `false` | follows the theme's colours |
| `label` | `string` | «QR code: value» | |
| `downloadable` | `boolean` | — | a Download menu: PNG, SVG |
| `filename` | `string` | — | |
| `downloadSize` | `number` | `1024` | the PNG's side |

**Slot:** `caption`. Too long for a code → «Too long for a QR code». **Gotcha:** by default the code is black on white in
both themes on purpose (scanners read that best): a fixed palette, an accepted exception to the tokens. **Live:**
`/boilerplate/kit/display` («QrCode»); `components/onboarding/FirstStepsPanel.vue`.

### `QrScanner`

**For:** reading a QR code or barcode with the camera (an asset's label, a parcel), with typing it as the fallback that
always works.

```vue
<QrScanner @detect="(value) => openAsset(value)" />
<QrScanner :formats="['ean_13', 'code_128']" continuous :manual-label="__('Or type the serial')" @detect="addLine" />
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `formats` | `string[]` | `['qr_code']` | BarcodeDetector formats |
| `continuous` | `boolean` | `false` | keeps reading (the same value twice in a row is ignored) |
| `manual` | `boolean` | `true` | the typed fallback |
| `manualLabel` | `string` | «Or type the code» | |

**Emits:** `detect(value, format)` (`format` is `'manual'` when typed). The camera starts only on «Start camera» and stops
when the piece goes; «Read a photo» reads a picture. **States:** idle, starting, scanning, denied (says how to allow it),
no camera, error. **Gotcha:** it uses the browser's `BarcodeDetector`, missing on Chrome for Windows and Linux and on
Firefox: there only typing works (and the piece says so). The camera needs https; on plain http only a photo or typing. **Live:** `/boilerplate/kit/display` («QrScanner»).

---

## 11. Looking at pictures and files

### `ImageCompare`

**For:** comparing two pictures of the same thing: before and after a repair, two versions of a drawing. A divider to
drag across.

```vue
<ImageCompare :before="photoBefore" :after="photoAfter" :before-alt="__('The pump before')" :after-alt="__('The pump after')" />
<ImageCompare :before="a" :after="b" v-model="position" :before-label="__('March')" :after-label="__('June')" hide-labels />
```

| Prop | Type | Default |
|---|---|---|
| `before`, `after` | `string` (URL), required | |
| `beforeAlt`, `afterAlt` | `string` | `''` |
| `beforeLabel`, `afterLabel` | `string` | «Before», «After» |
| `hideLabels` | `boolean` | |
| `v-model` | `number` 0–100 | `50` |

Drag anywhere on the picture (a page still scrolls vertically on touch). **A11y:** a hidden range named «Divider between
{before} and {after}»: arrows, Page Up/Down, Home, End. **Gotcha:** the «after» picture sets the height: two pictures of
different shapes are cut. **Live:** `/boilerplate/kit/display` («ImageCompare»).

### `AttachmentGrid`

**For:** files the page holds as a grid of thumbnails (photos of a job, documents gathered in a step), each opening a
preview with its details and Download. **Not** a Frappe record's attachments (`RecordFiles`, kit-record.md), **not**
uploading (`FileUploadZone`).

```ts
import { AttachmentGrid, type Attachment } from '@/kit'
```
```vue
<AttachmentGrid :files="files" />
<AttachmentGrid :files="photos" removable :empty-text="__('No photos yet.')" @remove="removeWithUndo">
  <template #actions><Button :label="__('Add photo')" icon-left="lucide-camera" /></template>
</AttachmentGrid>
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `files` | `F[]` (`F extends Attachment`) | required | `{ id, name, kind: 'image' \| 'pdf' \| 'sheet' \| 'doc' \| 'other', size?, url, thumbnail?, addedBy?, addedAt? }` |
| `removable` | `boolean` | — | a remove button on each tile |
| `emptyText` | `string` | «No files yet.» | |

**Emits:** `remove(file)`. **Slots:** `preview { file, large }` (draw your own preview), `actions`. Each tile is a button
«Preview {name}» opening a `Dialog` (2xl). The remove button shows on hover and focus, always on touch screens.
**Live:** `/boilerplate/kit` tab «Display and mobile»; `pages/examples/CustomerRecord.vue`, `pages/examples/SamplePhoto.vue`.

---

## 12. Timing work

### `Timer`

**For:** time on a job card or a timesheet line, `hh:mm:ss`. Three ways: a **stopwatch** (`v-model` a `TimerValue`:
Start, Pause, Resume, Reset), **since** a start you have (counting up), a **countdown** (`deadline`: to a moment, then
«Overdue by»; `duration`: ms, pausable, `done` at zero).

```ts
import { Timer, type TimerValue } from '@/kit'
const clock = ref<TimerValue | null>(null)   // keep it in a field or localStorage: right after a reload
```
```vue
<Timer v-model="clock" :label="__('Job card {0}', [job.name])" />
<Timer :since="job.started_at" compact size="sm" />
<Timer :deadline="job.due_at" hours="auto" />
<Timer :duration="15 * 60_000" v-model="pause" @done="notify">
  <template #actions="{ status, elapsed }"><Button v-if="status === 'paused'" :label="__('Log {0}', [minutes(elapsed)])" /></template>
</Timer>
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `v-model` | `TimerValue \| null` | `null` | `{ startedAt: ms \| null, elapsed: ms }` |
| `since` | Frappe datetime, `Date`, ms | — | counts up from it |
| `deadline` | same | — | counts down to it, then «Overdue by» |
| `duration` | `number` (ms) | — | a countdown |
| `controls` | `boolean \| null` | `null`: on for stopwatch and countdown, off for since/deadline | |
| `compact` | `boolean` | `false` | icon-only controls, named |
| `size` | `'sm' \| 'md' \| 'lg'` | `'md'` | |
| `hours` | `'always' \| 'auto'` | `'always'` | `auto`: `mm:ss` under an hour |
| `label` | `string` | — | what is timed, for screen readers |

**Emits:** `start`, `pause`, `reset`, `done` (a countdown at zero: the model becomes `{ startedAt: null, elapsed: duration }`;
a deadline passing, once). **Slot:** `actions { status, elapsed, value }`. `role="timer"` (not read every second); one tick a
second. The time is always worked out from the clock: a sleeping laptop loses nothing. **Live:**
`/boilerplate/kit/display` («Timer»).

### `timerElapsed`

`timerElapsed(value, now = Date.now()): number` — ms on the clock (never negative).

### `timerStatus`

`timerStatus(value): 'idle' | 'running' | 'paused'`.

### `startTimer`

`startTimer(value, now = Date.now()): TimerValue` — started (or resumed); already running: unchanged.

### `pauseTimer`

`pauseTimer(value, now = Date.now()): TimerValue` — the run added to `elapsed`, `startedAt` null.

### `resetTimer`

`resetTimer(): TimerValue` — `{ startedAt: null, elapsed: 0 }`.

---

## 13. Reading a notice for everyone

### `AnnouncementBanner`

**For:** a notice for everyone on a page or the app: a maintenance window, a new feature, a deadline. A strip with an
icon, a title, a line, one action, a close that is remembered. **Not** an answer to the person's act (a toast), **not**
the network gone (`OfflineBanner`, already in the layouts), **not** a product's news (`NewsCard`).

```ts
import { AnnouncementBanner } from '@/kit'
```
```vue
<AnnouncementBanner :title="__('Maintenance on Sunday 6:00–8:00')" />
<AnnouncementBanner id="maintenance-2026-12" theme="warning" variant="page" dismissible expires="2026-12-07"
                    :title="__('Maintenance on Sunday')" :text="__('The app is read-only for two hours.')"
                    :action="{ label: __('Read more'), route: { name: 'News' } }" />
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `id` | `string` | — | remembers the close in this browser (`localStorage` `kit:banner-dismissed:<id>`) |
| `title`, `text` | `string` | — | |
| `theme` | `'info' \| 'success' \| 'warning' \| 'danger' \| 'neutral'` | `'info'` | colour and default icon |
| `variant` | `'page' \| 'inline'` | `'inline'` | `page`: full width at the top, no rounded border |
| `icon` | `string \| false` | per theme | `false`: none |
| `action` | `BannerAction` | — | `{ label, route? \| href? \| onClick? }` |
| `dismissible` | `boolean` | — | a close button |
| `expires` | Frappe date/datetime (site zone), `Date`, ms | — | shown through that day |

**Emits:** `dismiss`. **Slots:** `title`, default (the text), `actions`. A `section` named by the title or the theme's
word (Information, Success, Warning, Important, Notice), the word also said before the text. **Live:**
`/boilerplate/kit/display` («AnnouncementBanner»). **Gotchas:** `dismissible` without `id` closes only until the next
visit. `expires` is checked when the banner draws, not as time passes.

### `isBannerDismissed`

`isBannerDismissed(id, store = localStorage): boolean`.

### `dismissBanner`

`dismissBanner(id, store?, now?): boolean` — remembers the close (false when storage refuses).

### `restoreBanner`

`restoreBanner(id, store?)` — forgets it: the banner shows again (a «Show hidden notices» setting).

---

## 14. Waiting, finding nothing, meeting an error

Rule 17: every state is designed (loading, empty, error, no permission, offline, partial, very long). Guarded by
`e2e/states.spec.ts` and `tests/unit/states-atlas.spec.ts`. The atlas of every state: `/boilerplate/kit/states`.

| The page is… | Use |
|---|---|
| loading a list, a block | `ListSkeleton` |
| loading a record | `RecordPage` draws its own (`RecordPageSkeleton`); a record laid out by hand: `RecordSkeleton` |
| loading a form, a dialog's fields | `FormSkeleton` |
| empty, or a search found nothing | `EmptyState` (with the one next step) |
| an error in one block | `ErrorState` (the rest keeps working) |
| offline | the layouts already show it (`components/ConnectionBanner.vue`); `OfflineBanner` for a page of its own |
| a job of more than ~10 s the person started | `JobProgress` (here, in the page) or `TaskProgress` (a background task, kit-map.md) |
| going to another page | `RouteProgress` (already mounted) |
| asking before doing | `ask` |

### `EmptyState`

**For:** nothing to show: what is missing in words, and at most one next step. **Not** an error (`ErrorState`).

```vue
<EmptyState :title="__('No invoices yet')" />
<EmptyState icon="lucide-search-x" :title="__('Nothing matches “{0}”', [q])" :description="__('Try fewer words.')">
  <Button :label="__('Clear the search')" @click="q = ''" />
</EmptyState>
<EmptyState compact :title="__('No notes')" />
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `title` | `string` | required | |
| `icon` | `string` | `'lucide-inbox'` | literal class |
| `description` | `string` | — | |
| `compact` | `boolean` | — | only the title line, for a panel or a cell: icon, description and slot ignored |

**Slot:** default: the next step (one button or link). **Live:** `/boilerplate/kit` tab «States and feedback»;
`pages/examples/States.vue`. **Gotcha:** a common list already draws its own empty and «no match» states: do not add one.

### `ErrorState`

**For:** an error inside the block that failed: the server's sentence in plain words (no type, no HTML) and Retry.

```vue
<ErrorState v-if="report.error.value" :error="report.error.value" :retry="report.refresh" />
```

`error: unknown` (an exception, a resource's error, a string: read through `errorMessage`, default «Something went
wrong»); `retry?: () => unknown`. **Gotcha:** `retry` is a **function prop**, not an event: `@retry` does nothing and no
button shows.

### `ListSkeleton`

`rows` (5), `rowHeight` (48 px): gray bars while a list or a block loads, `aria-busy`. Match the real rows' height so
nothing jumps.

### `RecordSkeleton`

**For:** a record laid out by hand while it loads, in `RecordLayout`'s own shape. `RecordPage` already draws its own.

```vue
<RecordSkeleton />
<RecordSkeleton :sections="3" :fields="6" editable-title />
<RecordSkeleton :fields="0" />   <!-- no side panel -->
```

`sections` (2), `fields` (5; 0: no side panel), `editableTitle`. Said «Loading…» (`role="status"`). **Live:**
`/boilerplate/kit/navigation` («Record and form skeletons»).

### `FormSkeleton`

**For:** a form or a dialog's fields while they load (a dialog opens at once with this, not with a spinner).

```vue
<FormSkeleton />
<FormSkeleton :fields="6" :columns="2" size="md" textarea actions />
```

`fields` (4), `columns` (`1 | 2`, 1), `size` (`'sm' | 'md' | 'lg'`, `'sm'`: the controls' height), `textarea` (a tall last
field), `actions` (the buttons' row). **Live:** `/boilerplate/kit/navigation` («Record and form skeletons»).

### `OfflineBanner`

**For:** the network gone, in words (rule 14), with when it was last online. The layouts already show it: use it only in a
page that has no layout (a full-screen flow).

```vue
<OfflineBanner />
<OfflineBanner :title="__('No connection')" :message="__('The photos will be sent when you are back online.')" />
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `offline` | `boolean` | follows the browser | `true` shows it; `false` hides it always |
| `title` | `string` | «You are offline» | |
| `message` | `string` | a sentence with the last time online | |
| `icon` | `string` | `'lucide-wifi-off'` | |

A frappe-ui `Alert` (amber). **Gotcha:** `:offline="false"` does not mean «follow the browser»: it never shows.

### `JobProgress`

**For:** a long job the person started (an import, a bulk update, a month of invoices): what it is, how far («120 of 480
customers · about 2 minutes left»), Stop while it runs, and a result that stays (what was done, what failed and why,
Retry). Past ~10 s a job needs this, not a spinner. **Not** a background task the server tracks across pages
(`TaskProgress` + `useTask`).

```vue
<JobProgress :title="__('Importing customers')" :done="n" :total="480" :status="status" :started-at="startedAt"
             :failures="failed" :unit="__('customers')" @stop="stop" @retry="retry" @dismiss="hide" />
```

| Prop | Type | What it does |
|---|---|---|
| `title` | `string`, required | |
| `done`, `total` | `number`, required | `total` 0: no bar, «Working…» or `message` |
| `status` | `'queued' \| 'running' \| 'done' \| 'failed' \| 'stopped'`, required | |
| `startedAt` | `Date \| null` | gives the time left |
| `failures` | `string[]` | what failed, in words («Row 18: the VAT number has 10 digits») |
| `unit` | `string` | the noun counted (default «items») |
| `message` | `string` | the server's words: what it is doing, or what it did / why it stopped |
| `error` | `string` | why the whole job failed |

**Emits:** `stop` (while queued or running), `retry` («Retry failed», when rows failed or the job failed without an
`error`), `dismiss` (once ended). **States:** queued «Waiting to start…», running (bar and time left), done «Done: …»,
done with failures «{0} done, {1} not done: see why below.», stopped «Stopped after … What was done stays done.», failed.
`aria-busy` while running. **Live:** `/boilerplate/kit` tab «States and feedback».

### `RouteProgress`

**By path, mounted once in `App.vue`: never mount it in a page.** The thin bar at the top while the router goes to
another page: shows after 150 ms (a quick navigation shows nothing), creeps up to 90 %, fills and fades after 220 ms.
With reduced motion it is a still full-width bar. **Gotcha:** another file has the same name,
`kit/files/control/RouteProgress.vue` (an approval route's steps): a different piece.

### `startProgress`

`startProgress()` — shows the same bar for work that is not a navigation (a page that loads its data after arriving).
**Live:** `/boilerplate/kit/navigation` («Loading bar»).

### `finishProgress`

`finishProgress()` — ends it. **Gotcha:** no counting: the first finish ends the bar even if two works started, and a
navigation ends it too.

### `progressReducer`

`progressReducer(state: { phase: 'idle' | 'waiting' | 'running' | 'finishing', value }, event: { type: 'start' | 'shown'
| 'trickle' | 'done' | 'hidden' })` — the bar's state machine, pure (tests).

### `ask`

**By path** (`import { ask } from '@/kit/feedback/ask'`, not in the barrel). frappe-ui's `dialog.confirm` / `dialog.danger`
with buttons **only for outcomes**: the answer (solid, last) and, if you name it, a second answer; no «Cancel» button (the
× of the header, Escape and a click outside close it, running `onCancel`). Decision 0025 D5.

```ts
import { ask } from '@/kit/feedback/ask'
ask.danger({ title: __('Delete the contract?'), message: __('Its 12 visits are deleted too.'),
             confirmLabel: __('Delete the contract'), onConfirm: async ({ hideDialog }) => { await del(); hideDialog() } })
ask.confirm({ title: __('Move the next visits too?'), message: __('3 visits follow this one.'),
              confirmLabel: __('Move them too'), cancelLabel: __('Only this one'), onConfirm, onCancel })
```

`confirmLabel` default «Confirm» (danger «Delete»): name the act instead. `cancelLabel` is a **second answer** and runs
`onCancel`. Arguments with their own `actions` pass through untouched. **Gotchas:** deleting one record is
`deleteWithUndo` / `askDelete` (kit/edit), not a question; ask only when something would not come back. `dialog.prompt`
keeps its «Cancel» (frappe-ui 1.2 takes no actions there). **Live:** `pages/examples/complex/Bookings.vue`,
`pages/examples/StyleWriting.vue`.

---

## 15. Acting: main act, menus, shortcuts, windows from code

### `SplitButton`

**For:** a main act with a few variants of it: «Send», and in its arrow «Send and close», «Schedule». The arrow is a
separate button with its own name. **Not** a set of unrelated acts (a ⋯ `Dropdown`), **not** a choice (`TabButtons`).

```ts
import { SplitButton, type SplitButtonOption } from '@/kit'
```
```vue
<SplitButton :label="__('Send')" :options="[{ label: __('Send and close'), onClick: sendClose }]" @click="send" />
<SplitButton :label="__('Approve')" variant="solid" theme="gray" icon-left="lucide-check" :loading="saving"
             :loading-text="__('Approving…')" :menu-label="__('Other ways to approve')" reasons="below"
             :options="[
               { label: __('Approve and next'), icon: 'lucide-skip-forward', onClick: approveNext },
               { label: __('Open the report'), route: { name: 'Report' } },
               { label: __('Reject'), theme: 'red', onClick: reject, disabled: !canReject, reason: __('Only the manager rejects') },
             ]" @click="approve" />
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `label` | `string` | required | the main act |
| `options` | `SplitButtonOption[]` | required | `{ label, icon?, onClick?, route? (pushed, same tab), disabled?, reason?, theme?: 'gray' \| 'red' }` |
| `menuLabel` | `string` | «More options» | the arrow's name |
| `variant` | `'solid' \| 'subtle' \| 'outline' \| 'ghost'` | `'subtle'` | |
| `theme` | `'gray' \| 'blue' \| 'green' \| 'red'` | `'gray'` | |
| `size` | `'xs' \| 'sm' \| 'md' \| 'lg'` | `'sm'` | |
| `iconLeft` | `string` | — | |
| `loading`, `loadingText` | | — | the arrow is locked too |
| `disabled`, `tooltip` | | — | the tooltip is on the main part only |
| `type` | `'button' \| 'submit'` | `'button'` | |
| `reasons` | `'below' \| 'hidden'` | `'below'` | a disabled option's `reason`: under the control, or only for screen readers |

**Emits:** `click(event)` (the main part). **Keyboard:** Tab reaches both parts; on the arrow Enter, Space or ↓ open the
menu; Alt+↓ opens it from the main part. **Live:** `/boilerplate/kit/navigation` («Split button»);
`pages/dispatch/JobPane.vue`.

### `ButtonGroup`

**For:** buttons that belong together drawn as one bar (corners merged): zoom in / out, previous / next. **Not** a choice
of one (`TabButtons`).

```vue
<ButtonGroup :label="__('Zoom')">
  <Button icon="lucide-zoom-out" :label="__('Zoom out')" /><Button icon="lucide-zoom-in" :label="__('Zoom in')" />
</ButtonGroup>
```

`orientation` (`'horizontal' | 'vertical'`, horizontal), `label` (the group's name). `role="group"`.

### `ActionSheet`

**For:** on a phone, the acts on one thing as big rows from the bottom (instead of a ⋯ dropdown). **Not** on desktop
(a `Dropdown`), **not** a form in a sheet (`BottomSheet`, overlays.md).

```ts
import { ActionSheet, type SheetAction } from '@/kit'
```
```vue
<ActionSheet v-model:open="open" :title="job.name" :actions="[
  { label: __('Call the customer'), icon: 'lucide-phone', run: call },
  { label: __('Reschedule'), icon: 'lucide-calendar', run: reschedule },
  { label: __('Cancel the visit'), icon: 'lucide-x', danger: true, run: cancelVisit },
]" />
```

`title`, `actions: SheetAction[]` (`{ label, icon?, danger?, run }`), `v-model:open`. The sheet closes, then the act
runs. **Live:** `/boilerplate/kit` tab «Display and mobile». **Gotchas:** it does **not** reorder: put the red act last
yourself. Actions are keyed by `label`.

### `SheetClose`

**By path** (`@/kit/mobile/SheetClose.vue`). The named close button of a bottom sheet, placed **first** in
`BottomSheet`'s default slot (the sheet's drag guard leaves it alone).

```vue
<BottomSheet v-model:open="open"><SheetClose @close="open = false" /> …</BottomSheet>
```

Emits `close`.

### `AppMenubar`

**For:** a desktop tool's menu bar (File, Edit, View) — an editor, a designer, a planner with many acts. **Not** a page's
few acts (header buttons and a ⋯ menu), **never** on a phone.

```ts
import { AppMenubar, type MenubarMenuDef } from '@/kit'
```
```vue
<AppMenubar :menus="[
  { label: __('File'), items: [
    { label: __('New plan'), icon: 'lucide-file-plus', shortcut: 'Ctrl+N', onClick: newPlan },
    'separator',
    { label: __('Export'), submenu: [{ label: 'CSV', onClick: csv }, { label: 'PDF', onClick: pdf }] },
  ] },
  { label: __('Edit'), items: [{ label: __('Delete'), danger: true, disabled: !selected, onClick: remove }] },
]" />
```

`MenubarMenuDef`: `{ label, items: (MenubarAction | 'separator')[] }`; `MenubarAction`: `{ label, icon?, shortcut?
(text only), disabled?, danger?, onClick?, submenu? }` (one level; submenu items use `label` and `onClick`). Arrow keys
move between menus and items (Reka Menubar). **Gotcha:** `shortcut` is only drawn: register the key with
`useKeyboardShortcut` (navigation.md).

### `ShortcutHint`

**For:** showing the keys of a shortcut beside a menu item, a button, a help list: `⌘K` on a Mac, `Ctrl K` elsewhere;
a sequence as «G then N».

```vue
<ShortcutHint combo="Mod+K" />
<ShortcutHint :combo="['G', 'N']" bg />
```

`combo: string | string[]` (an array is a sequence), `bg` (keys on a surface). `role="img"` named «Shortcut: …» in the
app's language. **Live:** `/boilerplate/kit/navigation` («Shortcuts»).

### Shortcut words

For a tooltip or an `aria-keyshortcuts`-like text (`kit/navigation/shortcuts.ts`).

### `shortcutText`

`shortcutText(combo, platform = shortcutPlatform()): string` — `⇧⌘K` on a Mac, `Ctrl+Shift+K` elsewhere.

### `spokenShortcut`

`spokenShortcut(combo, platform?): string` — the same in words for a screen reader.

### `sequenceText`

`sequenceText(combos: string[], platform?): string` — «G then N».

### `shortcutPlatform`

`shortcutPlatform(): 'mac' | 'other'`.

### `useOverlay`

**For:** opening a window from code and waiting for its answer: pick a technician, confirm with a choice, a small form in
a dialog or a side sheet. The component answers with `emit('close', value)`; Esc, × or a click outside answer `undefined`.
**Not** opening a record (that is a page or `RecordPane`), **not** a dialog that is part of the page's template.

```ts
import { useOverlay } from '@/kit'
import AssignTechnician from './AssignTechnician.vue'
const overlay = useOverlay()
const who = await overlay.open<string>(AssignTechnician, { as: 'dialog', props: { job: job.name }, title: __('Assign') })
if (who) await assign(who)
// fuller
const h = overlay.open(CustomerPreview, { as: 'sheet', side: 'right', size: 'lg', title: c.name, description: c.city,
                                         props: { name: c.name } })
overlay.patch(h.id, { highlight: true }); h.close()   // or overlay.close(h.id, value), overlay.closeAll()
```

`open(component, { props?, as?: 'dialog' | 'sheet' | 'none', title?, description?, size?, side? })` →
an `OverlayHandle`: a Promise of the answer (`T | undefined`) with `id` and `close(value)`. Dialog sizes `xs`…`7xl`
(default `lg`), sheet sizes `sm`…`xl` (default `md`); a sheet comes from the right unless `side: 'left'`. `as` defaults to
`'none'`: the component **is** the window (its root a `Dialog` or `SideSheet`) and gets `open` and `onUpdate:open`. Also `close(id, value)`, `closeAll()`, `patch(id, props)`. **Live:** `/boilerplate/kit/navigation`
(«Dialogs from code»); `pages/kit/navigation/AssignTechnician.vue`, `pages/kit/navigation/CustomerPreview.vue`.
**Gotchas:** without `as`, a plain component is drawn with no window around it: pass `as: 'dialog'` or `'sheet'`, or
make its root the window. The component must emit `close` to answer; forgetting it leaves the promise hanging until Esc.

### `createOverlayStore`

`createOverlayStore({ removeAfter = 500 })` → `{ entries, open, close, dismiss, remove, closeAll, patch }` — the store
under `useOverlay` (one app-wide instance is mounted); for tests or a second, separate host.

### `OverlayHost`

**By path, mounted once in `App.vue`.** Draws the windows `useOverlay` opens. Never mount it again.

---

## 16. Arranging the page

Shells, sidebars and tabs are in [navigation.md](navigation.md); a record page's frame in [kit-record.md](kit-record.md).

| The page needs… | Use |
|---|---|
| a bordered block with a header (a dashboard's block, a settings group) | `Panel` |
| a group the person opens when they need it | `CollapsibleSection` |
| read-only label / value pairs | `DescriptionList` |
| a list beside its detail (an inbox, a queue) | `SplitView` |
| a panel from the side for a short task (filters, a preview, a small form) | `SideSheet` |
| panes the person resizes | `ResizablePanelGroup` + `ResizablePanel` + `ResizableHandle` |
| panes that fill the window's height | `useFillHeight` |
| «On this page» for a long page | `PageAnchors` |
| a portal's header with panels of links | `MegaMenu` |
| a focused field clear of the keyboard on a phone | `useKeepInView` |

### `Panel`

**For:** a bordered block with an optional header (title, description, actions) and footer — frappe-ui has no Card, this
is the house one. A dashboard's block, a group on a settings-like page. **Not** around every section (headings first).

```vue
<Panel :title="__('Next visits')"><AgendaList :days="days" /></Panel>
<Panel :title="__('Contracts')" :description="__('Running this year')" :padded="false">
  <template #actions><Button variant="ghost" :label="__('See all')" :route="{ name: 'Contracts' }" /></template>
  <ListView … />
  <template #footer>{{ __('{0} more', [rest]) }}</template>
</Panel>
```

`title`, `description`, `padded` (`true`: the body's padding; `false` for a table to the edges). **Slots:** default,
`actions`, `footer`. A `<section>` with an `<h2>` title. **Gotcha:** `description` shows only inside the header, which
needs a `title` or an `actions` slot.

### `CollapsibleSection`

**For:** a group of content the person opens when they need it (advanced options, the rest of a long record). Closed by
default. **Not** a form's sections (`FormSection`), **not** content everyone needs.

```vue
<CollapsibleSection :title="__('Advanced')">…</CollapsibleSection>
<CollapsibleSection v-model:open="open" :title="__('Past visits')" :description="__('Last 12 months')" :count="visits.length">…</CollapsibleSection>
```

`title` (required), `description`, `count` (beside the title), `v-model:open` (`false`). Reka `Collapsible`: the header is
a button with `aria-expanded`.

### `DescriptionList`

**For:** read-only label / value pairs (`<dl>`): a record's summary, an invoice's details. Missing values «—». Fields of a
record are drawn by the kit's cells (the `field` surface): a status is its badge, a person their face, money its currency,
a link opens. **Not** fields to edit (`EditableField`, `FieldGrid`).

```vue
<DescriptionList :items="[{ label: __('Customer'), value: doc.customer }, { label: __('Total'), value: total }]" />
<DescriptionList :fields="fields" :row="doc" wide
                 :columns="[{ field: 'customer' }, { field: 'grand_total' }, { field: 'status' }, { field: 'owner' }]" />
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `items` | `{ label, value? }[]` | `[]` | plain pairs, already as text; slot `value-<index>` draws one value yourself |
| `fields` | `Map<string, FieldInfo>` | — | the DocType's fields (kinds and labels) |
| `columns` | `1 \| 2 \| Column[]` | `1` | `2`: two columns from `sm`; a `Column[]` (the lists' columns): which fields, with `row` |
| `row` | `Row` | — | the record |
| `wide` | `boolean` | `false` | two columns from `sm` with a `Column[]` |

**Live:** `pages/examples/CustomerRecord.vue`, `pages/examples/ContractRenew.vue`, `pages/examples/lists/CustomerTables.vue`.
**Gotchas:** `items` are keyed by `label` (two equal labels collide). A `Column[]` without `row` draws `items` instead.

### `SplitView`

**For:** a list beside its detail (an inbox, a queue), as frappe-ui's Mail recipe lays it: on a wide screen two panes,
the border draggable (and moved with arrows), each scrolling on its own; on a phone two screens, list then detail.
**Not** a record opened from a list (`RecordPane`), **not** free resizable panes (`ResizablePanelGroup`).

```vue
<div ref="frame" :style="isMobile ? undefined : fill">     <!-- const fill = useFillHeight(frame) -->
  <SplitView :phone="isMobile" :show-detail="Boolean(route.params.id)" auto-save-id="inbox"
             :list-label="__('Requests')" :detail-label="__('Request')">
    <template #list>…</template>
    <template #detail>…</template>
  </SplitView>
</div>
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `phone` | `boolean` | — | two screens instead of two panes (the page passes `isMobile`) |
| `showDetail` | `boolean` | — | on a phone, which screen (usually: is a record in the URL?) |
| `autoSaveId` | `string` | — | remembers the panes' sizes |
| `listSize`, `minListSize`, `maxListSize` | `number` (%) | `36`, `24`, `55` | |
| `listLabel`, `detailLabel` | `string` | — | each pane's region name |

**Slots:** `list`, `detail` (each in a `flex h-full flex-col` pane: a pinned bar first, then `min-h-0 flex-1
overflow-y-auto`). **Live:** `pages/examples/RequestsInbox.vue`. **Gotchas:** it fills its container: without a height
(`useFillHeight`) the panes collapse. `phone` is not automatic. On a phone the piece draws **no way back**: put a back
link in the detail's bar.

### `SideSheet`

**For:** a panel from the side for a short task that keeps the page behind: filters, a preview, a short form. Full width
on a phone. **Not** a record (`RecordPane` / the record page), **not** a question (`ask`), **not** acts on a phone
(`ActionSheet`).

```vue
<SideSheet v-model:open="open" :title="__('Filters')">…</SideSheet>
<SideSheet v-model:open="open" :title="c.name" :description="c.city" side="left" size="lg">
  …
  <template #footer><Button variant="solid" :label="__('Apply')" @click="apply" /></template>
</SideSheet>
```

`title` (required, its accessible name), `description`, `side` (`'right' | 'left'`, right), `size` (`'sm' | 'md' | 'lg'
| 'xl'`, `md`: `max-w-sm`/`md`/`xl`/`3xl`), `v-model:open`. **Slots:** default (scrolls), `footer` (pinned). Reka
`Dialog`: focus trapped, Esc closes; no slide with reduced motion. Also the shell of `useOverlay`'s `as: 'sheet'`.
**Live:** `/boilerplate/kit` tab «Layout and navigation».

### `ResizablePanelGroup`

**For:** panes the person resizes (an editor beside its preview, a tree beside its content). `SplitView` is this
already set up for a list and its detail.

```vue
<ResizablePanelGroup direction="horizontal" auto-save-id="designer">
  <ResizablePanel :default-size="25" :min-size="15" collapsible :collapsed-size="4">…</ResizablePanel>
  <ResizableHandle :label="__('Resize the tree')" />
  <ResizablePanel :default-size="75">…</ResizablePanel>
</ResizablePanelGroup>
```

`direction` (`'horizontal' | 'vertical'`), `autoSaveId` (remember the sizes). Reka Splitter. **Gotcha:** needs a
height (`useFillHeight`); on a phone stack the panes instead.

### `ResizablePanel`

One pane of a `ResizablePanelGroup`; the group and its `ResizableHandle`s let people drag the border. Mount it only inside a group (it is reka-ui's `SplitterPanel` underneath).

| Prop | Type | Default | What it does |
|---|---|---|---|
| `defaultSize` | number (%) | shared evenly | its first size, in percent of the group |
| `minSize` | number (%) | — | it never gets smaller (keep a list readable) |
| `maxSize` | number (%) | — | it never gets larger |
| `collapsible` | boolean | `false` | dragged under `minSize` it folds to `collapsedSize` |
| `collapsedSize` | number (%) | — | its size folded |

Slot: default (the pane's content; it scrolls by itself only if the content does). Sizes are percentages, never pixels. A list beside a record is `SplitView` (which uses these), not a group built by hand; the group is for a page's own panes (an editor and its preview). On a phone there is no room to drag: show one pane at a time. Live: `/kit` › Resizable panels (`pages/KitCatalog.vue`); used by `SplitView`.

### `ResizableHandle`

The border between two `ResizablePanel`s: a 1 px rule with a wide hit area and a grip on hover; drag it, or focus it and use the arrow keys (reka-ui's `SplitterResizeHandle`). One prop, `label` (default «Resize»): its name for screen readers — say what it resizes («Resize the list») when a page has more than one. No slots, no events (the group reports the sizes). Put exactly one between two panels; never a draggable `div` of your own. Live: `/kit` › Resizable panels; used by `SplitView`.

### `useFillHeight`

`useFillHeight(target: Ref<HTMLElement | null>, { min = 420, bottom = 0 })` → `computed({ height: 'Npx' })`: from where the
element starts down to the window's bottom (inside the shell's scrolling page `h-full` does not fill). Bind it as
`:style` (not on a phone: there the page scrolls). `min` keeps it usable in a short window; `bottom` leaves room for a
bar under it.

### `PageAnchors`

**For:** «On this page»: the sections of a long page (a settings page, a long record, a guide) as links, the current one
marked as the person scrolls. On a phone it folds into a `Select`. **Not** tabs (content that does not belong together),
**not** a form's steps (`Stepper`).

```ts
import { PageAnchors, type PageSection } from '@/kit'
const sections: PageSection[] = [{ id: 'billing', label: __('Billing') }, { id: 'vat', label: __('VAT'), level: 3 }]
```
```vue
<PageAnchors :sections="sections" />
<PageAnchors :sections="sections" v-model:active="current" :title="__('Sections')" :offset="56" :hash="false" compact />
<section id="billing" class="scroll-mt-4">…</section>
```

| Prop | Type | Default | What it does |
|---|---|---|---|
| `sections` | `PageSection[]` | required | `{ id, label, level?: 2 \| 3 }` (3 indented) |
| `title` | `string` | «On this page» | |
| `compact` | `boolean` | on phones | a `Select` instead of the list |
| `offset` | `number` (px) | `0` | height of anything pinned above the content |
| `hash` | `boolean` | `true` | writes the section in the address (`#billing`) |
| `v-model:active` | `string \| null` | — | the current section |

The current link has `aria-current="location"`. **Live:** `/boilerplate/kit/navigation` («On this page»). **Gotcha:**
each section needs its `id` on the page and `scroll-mt-*` (else the heading lands under a pinned bar).

### `pickActiveSection`

`pickActiveSection(order, visible: Set, previous, atEnd): string | null` — which section is current: the first in view;
none in view, the one before stays; at the very end, the last. Pure.

### `MegaMenu`

**For:** a horizontal bar whose items open panels of links with descriptions: a portal, a header-led layout with many
areas. Real links (Ctrl/⌘-click works). **Not** inside the app shell (the sidebar is the navigation there).

```ts
import { MegaMenu, type MegaMenuItem } from '@/kit'
```
```vue
<MegaMenu :items="[
  { label: __('Home'), route: '/' },
  { label: __('Services'), links: [
    { label: __('Maintenance'), description: __('Planned visits'), icon: 'lucide-wrench', route: { name: 'Maintenance' } },
  ] },
]" />
```

`MegaMenuItem`: `{ label, route? | links?: MegaMenuLink[] }`; `MegaMenuLink`: `{ label, description?, icon?, route }`. Reka
`NavigationMenu` (arrows, Esc). **Live:** `/boilerplate/kit` tab «Layout and navigation». **Gotcha:** no phone layout of
its own: on a phone draw a menu button and a list.

### `useKeepInView`

`useKeepInView(enabled: MaybeRefOrGetter<boolean>)` — on a phone, the field that takes the keyboard stays clear of the
keyboard and of a bar pinned at the bottom (a record's main act, an edit bar), which the browser does not know covers it.
Call it once in a page with fields and such a bar: `useKeepInView(isMobile)`. The bar carries `data-keep-clear` (a
record's `[data-record-primary]` bar counts already). **Live:** `pages/examples/TechnicianRecord.vue`,
`pages/examples/EquipmentRecord.vue`.

### `scrollToClear`

`scrollToClear(field: { top, bottom }, view: { top, bottom, cover, margin = 12 }): number` — how far to scroll so the field
shows whole above the covered bottom (positive down, negative up, 0 in view; a field taller than the room shows its top).
Pure (`tests/unit/kit-mobile.spec.ts`).

---

## 17. Finding anything: the command palette's model

The palette (⌘K / Ctrl+K) is drawn once by the shell: `components/CommandPalette.vue`, on frappe-ui's experimental
CommandPalette, with its sources in `components/paletteSources.ts`. **A page never draws a palette**: it adds its commands
while mounted with `useCommands` (`components/commandPalette.ts`):

```ts
import { useCommands } from '@/components/commandPalette'
useCommands(computed(() => can('notes.create')
  ? [{ id: 'new-note', label: __('New note'), icon: 'lucide-file-plus', run: newNote, create: true }]
  : []))
```

`PaletteCommand` is a `PaletteEntry` with a required `icon` and `create?` (also listed under «Create…»); `children` makes
it a sub-page («Change status…» → Open, Done). The functions below are the model under it, pure (no Vue), exported for a
second palette-like search and for tests (`tests/unit/kit-navigation.spec.ts`). **Live:** `/boilerplate/kit/navigation`
(«Command palette»).

`PaletteEntry`: `{ id, label, icon? (literal), description?, keywords?, shortcut? (combo shown), route? (wins over run;
Ctrl/⌘ opens a new tab), run?, children? (array or function), placeholder? (the sub-page's search field), disabled?,
origin? }`. `PaletteGroup`: `{ id, label, items }`.

### `matchesEntry`

`matchesEntry(entry, query): boolean` — every word of the query is in the label, description or keywords, accents and
case aside («new no» finds «New note»).

### `filterGroups`

`filterGroups(groups, query, { deep?, separator = ' › ' }): PaletteGroup[]` — the groups that answer, empty ones out. With
`deep`, a sub-page's children are found too, shown as «Settings › Members» (`origin` is the child's id).

### `pushPage`

`pushPage(stack, entry): PageStack` — opens a sub-page (the stack of pages is immutable: each returns a new one).

### `popPage`

`popPage(stack): PageStack` — back one page (Backspace in an empty field).

### `popTo`

`popTo(stack, depth): PageStack` — back to a breadcrumb.

### `currentPage`

`currentPage(stack): PaletteEntry | null` — the open sub-page; null on the root.

### `pushRecent`

`pushRecent(list, entry, limit = 5): RecentEntry[]` — the entry first, its older copy removed, at most `limit`.
`RecentEntry`: `{ id, label, icon?, description?, route? }`.

### `resolveRecent`

`resolveRecent(list, available): PaletteEntry[]` — the recent entries that can still be opened: a record (it carries its
route) or an entry still offered today (a page the person may still open, a command still registered).

### `readRecent`

`readRecent(key, storage = localStorage): RecentEntry[]` — never throws; bad or missing data is an empty list.

### `writeRecent`

`writeRecent(key, list, storage = localStorage)` — never throws (private mode, quota).

### `recentKey`

`recentKey(user): string` — `palette-recent:<user>`: recents are per person on a shared browser.

### `searchRecords`

`searchRecords(sources: RecordSource[], query, fetch): Promise<{ groups, failed }>` — asks every source at once; a source
that fails is left out (named in `failed`) instead of failing the others. Queries under 2 characters are not sent.
`RecordSource` (the palette's, not `@/kit/record`'s): `{ doctype, label, icon, page (the route name whose access it
follows), fields?, limit? (5), title?(row), meta?(row), to(row), search?(query, limit) }`. The shell's sources are in
`components/paletteSources.ts`.

### `groupRecordResults`

`groupRecordResults(results: { source, rows }[]): PaletteGroup[]` — one group per DocType in the sources' order, rows as
Frappe ranked them; a row shows its title, and its id after the meta when the title is not the id.

### `createSearchRunner`

`createSearchRunner({ delay, run, onResult, onStart?, onError? })` → `{ request(query), cancel() }` — a debounced search
where only the latest query's answer lands (a slow answer to «ro» never replaces «rossi»).

---

## 18. Learning the product

Founding rule 29 and decision 0039: a module **declares** its guides on the server (steps on parts named with
`data-guide`, written literally), the server keeps who saw what, and the shell offers, runs and remembers them. How to
declare one: [guides.md](guides.md). Guarded by `tests/unit/guides.spec.ts` and `tests/unit/kit-navigation.spec.ts`.

| The person… | Use |
|---|---|
| is shown how something is done, from a button, a link, Help | `startGuide(key, via)` (a declared guide) |
| is walked through a page in a demo or a kit page, without the server | `useTour()` with a `TourDefinition` |
| looks for help on the page they are on | Help (`HelpPanel`, opened by the shell) |
| reads what is new | `NewsCard` |
| sees the steps that make a new workspace useful | `ChecklistCard` (First steps) |

The hosts (`TourHost`, `GuidesHost`) are mounted once in `App.vue`: a page never mounts them.

### `startGuide`

`startGuide(key, via: GuideVia, at = 0)` — starts a declared guide: `GuidesHost` takes the person to its page first and
runs it, never over an open window or unsaved work (unless its parts are in that window; the reason goes to
`guides.refused`). A link does the same: `/<route>?guide=<key>`.

```ts
import { startGuide } from '@/kit'
<Button :label="__('Show me')" @click="startGuide('dispatch.assign', 'Help')" />
```

`GuideVia`: `'First steps' | 'Help' | 'Command palette' | 'Assistant' | 'Offer' | 'News' | 'A shared link'` (recorded with
the start). An unknown key, or one the person may not use, is a toast «This guide is not one you can use.»; a refusal
(window open, unsaved work) is a toast too.

### `resumeGuide`

`resumeGuide(key, via)` — starts again where it was skipped or left, else from the start.

### `guides`

The person's guides as the server gave them (reactive): `{ data: GuidesData | null, loading, error, request (the guide
asked to start), helpOpen (Help open), refused (why a guide did not start now) }`. `data` holds `first_steps` (groups,
done, total, hidden, offered), `guides` (`GuideData`: key, title, summary, kind `'tour' | 'walkthrough'`, module, route,
offer, steps, state, step, starts), `news`, `welcome`, `offers`, `marks`, `acts`, `opened`, `company_walk`. Open Help with
`guides.helpOpen = true`.

### `loadGuides`

`loadGuides(): Promise<void>` — reads (again) what the server gives the person (`api.guides…`); asked while a read is on
its way, it reads once more after it. `GuidesHost` calls it; call it after an act the server should see at once.

### `guideOf`

`guideOf(key): GuideData | null`.

### `guidesOfRoute`

`guidesOfRoute(name, tab?): GuideData[]` — the guides of a page (a Settings tab by its `tab`). Help's «How it's done
here».

### `recordGuide`

`recordGuide(key, event, { step?, steps?, via? })` — what the person did with a guide, a news item or a mark (never an
act); a lost record is never an error for the person.

### `recordOpened`

`recordOpened(doctype, name)` — a record page drawn from what the page already holds (no `getdoc`, a job on the board)
tells the server a record was opened, so «open a job» counts as an act. Once per DocType. **Live:**
`pages/dispatch/JobPage.vue`, `pages/dispatch/JobPane.vue`.

### `serverMemory`

`serverMemory(via): TourMemory` — a declared guide's progress kept on the server (started, step reached, done, skipped,
left), and «Check again» for a step that waits for an act.

### `tourOf`

`tourOf(guide: GuideData, via): TourDefinition` — a declared guide as the runner takes it (with `serverMemory`).

### `busyNow`

`busyNow(): 'window' | 'unsaved' | null` — why a guide should wait now: an open dialog, or unsaved work on the page.

### `firstStepsShown`

`computed<boolean>` — First steps are offered, not hidden, and not all done: Home shows the `ChecklistCard`.

### `newsToShow`

`computed<NewsData | null>` — the news to show once (the newest first), for `NewsCard`.

### `closeNews`

`closeNews(key)` — the news seen or closed, once, on the server.

### `guideAssistant`

`shallowRef<{ available(): boolean, ask(q): void } | null>` — the assistant's door, set by the app that owns the
assistant's panel; Help shows «Ask the assistant» only when it is set and available.

### `routeMatches`

`routeMatches(here, target): boolean` — the person is on a step's page (a Settings tab counts whether open over the page
as `?settings=<tab>` or as the page `/settings/<tab>`). No target: true.

### `useTour`

**For:** running a tour or a walkthrough of a page: a cut-out around each part and a card beside it («2 of 4», title,
text, Back, Skip, Next). The one app-wide runner; `TourHost` draws it. Declared guides go through `startGuide`; this
directly is for a kit page or a demo whose progress stays in the browser.

```ts
import { useTour, type TourDefinition } from '@/kit'
const tour = useTour()
const demo: TourDefinition = { id: 'kit-navigation-demo', steps: [
  { title: __('A short tour of this page'), text: __('Next and Back move; Escape skips it.') },   // no part: centred
  { anchor: 'split-button', title: __('One act, and its relatives'), side: 'bottom' },
  { target: '#nav-demo-overlay-buttons', title: __('Ask, then carry on'), side: 'top', align: 'start', padding: 8 },
] }
tour.start(demo)          // or tour.startOnce(demo): not if this person finished or skipped it
```

`TourStep`: `{ anchor? ([data-guide=…]), target? (a selector, an element, a template ref or a function), title, text?,
side?, align? ('start' | 'center' | 'end'), padding? (6), route? (a walkthrough step's page), until? (the act it waits
for: no Next) }`. `TourDefinition`: `{ id, steps, walkthrough?, memory? (default `browserMemory`), onEnd?(how: 'done' |
'skipped' | 'left') }`.

The controller: `state`, `start(tour, at = 0): boolean` (false when no step can show), `startOnce`, `next`, `back`,
`advance(act)`, `skip`, `leave` (a walkthrough kept where it was), `finish`, `stop` (close without remembering), `seen(id)`,
`forget(id)` (browser memory only), `active`, `step`, `place(step)`, `find`.

**How it behaves** (`TourHost`): a Popover on a desktop, a sheet at the bottom on a phone with the part moved above it;
← → move, Esc skips a tour / leaves a walkthrough; a tour dims the page and blocks clicks, a walkthrough leaves the page
working; a missing part is waited for 3 s, then a tour skips the step and a walkthrough shows it in the middle; a step on
another page says where, with «Go». The card is a non-modal dialog, the step announced politely, focus to its main
button and back. **Live:** `/boilerplate/kit/navigation` («Guided tour»). **Gotchas:** a tour skips steps whose part is
missing (and counts «2 of 4» on the shown ones only); a navigation stops a **tour** without remembering it (a walkthrough
goes on).

### `createTourController`

`createTourController(find = findInDocument)` — a separate runner with its own finder (tests).

### `nextShownStep`

`nextShownStep(steps, from, direction: 1 | -1, find): number` — the next step that can show now, -1 when none.

### `stepPosition`

`stepPosition(steps, index, find): { position, total }` — «2 of 4» counting only steps that can show.

### `findAnchor`

`findAnchor(anchor, root = document): Element | null` — the first **shown** element with `data-guide="<anchor>"`.

### `browserMemory`

`TourMemory` kept in this browser (`localStorage` per person and tour): the default of a `TourDefinition`. Declared guides
use `serverMemory`.

### `TourHost`

**By path, mounted once in `App.vue`** (`kit/navigation/TourHost.vue`). Draws what `useTour()` runs (above).

### `GuidesHost`

**By path, mounted once in `App.vue`** beside `TourHost` (`kit/guides/GuidesHost.vue`). Reads the person's guides and hears
the acts the server recognises; starts the guide asked (`startGuide`, `?guide=<key>`) on its page; offers a page's tour
once on the first visit, in a corner («First time here?»), never by itself; marks a new thing «New» where its part is
until used or its news closed; draws Help (a side sheet on a desktop, from the bottom on a phone). Quiet on routes with
`meta.guides === false` or the blank layout, and for guests.

### `HelpPanel`

**For:** Help's content: «How it's done here» (this page's guides with «Show me» and «Read the steps»), First steps,
What's new, «Ask the assistant», every guide by module. `GuidesHost` mounts it in its sheet: **a page opens Help with
`guides.helpOpen = true`**, it does not mount this.

Props: `page` (the route name Help is about, required), `tab` (an open Settings tab), `phone`. Emits `home` (go to Home's
first steps).

### `NewsCard`

**For:** what is new, once, to people who were members before it (the server decides). «Show me» starts its guide; either
way it is seen. **Not** a notice for everyone (`AnnouncementBanner`).

```vue
<NewsCard />                    <!-- the sidebar's foot (frappe-ui SidebarCard) -->
<NewsCard variant="inline" />   <!-- the top of Home on a phone -->
```

`variant`: `'sidebar' | 'inline'` (`'sidebar'`). Draws nothing when there is no news (`newsToShow`). **Live:**
`layouts/nav/AppSidebar.vue`, `pages/Home.vue`.

### `ChecklistCard`

**For:** getting started: the few steps that make a new workspace useful, how many are done, the next one as the only
emphasized action. Done steps stay, ticked, with when. A step is ticked **by the server** when its act is done: the card
never offers a tick by hand.

```ts
import { ChecklistCard, type ChecklistStep, type ChecklistGroup } from '@/kit'
```
```vue
<ChecklistCard :title="__('Set up the workshop')" :steps="steps" />
<ChecklistCard :title="__('First steps')" :description="__('A few minutes each')" :groups="groups" dismissible @dismiss="hide">
  <template #step="{ step }"><QrCode v-if="step.key === 'phone'" :value="appLink" :size="120" /></template>
</ChecklistCard>
```

| Prop | Type | What it does |
|---|---|---|
| `title` | `string`, required | |
| `description` | `string` | |
| `steps` | `ChecklistStep[]` | `{ key, label, description?, done, meta? (who, when), action?: { label, route?, onClick? } }` |
| `groups` | `ChecklistGroup[]` | `{ key, title, steps }` («For the company», «For you»): wins over `steps` |
| `dismissible` | `boolean` | a button to hide it |
| `dismissLabel` | `string` | default «Hide the checklist» |

**Emits:** `dismiss`. **Slot:** `step { step }` — more under a step that is not done. Progress «{0} of {1} done»; all done:
it says so. **Live:** `/boilerplate/kit` tab «States and feedback»; `components/onboarding/FirstStepsPanel.vue`,
`pages/examples/States.vue`.

---

## 19. Seeing the brand

Decision 0043: two brands, the product's (declared by NPM2) and the company's (its Print Identity). **The server decides
which leads where**; the page reads a place and draws it, never chooses. The engine and its rules: [brand.md](brand.md).

```ts
import { brandPlace } from '@/composables/useBranding'
import { BrandPair, BrandMark, BrandLogo, type BrandPlace } from '@/kit'
const place = brandPlace('sign_in')   // 'sidebar' | 'rail' | 'phone' | 'tab' | 'favicon' | 'manifest' | 'sign_in' | 'about'
```

`BrandPlace`: `{ place, mode: 'product' | 'both' | 'company', lead: Brand, second: Brand | null, line: string | null }`.
`Brand`: `{ kind, name, short_name?, logo, logo_dark, logo_shape, plate, mark, mark_plate, initials, color, on_color, … }`.
Tests: `tests/unit/brand.spec.ts`, `e2e/brand.spec.ts`. **Live:** `/boilerplate/kit/brand`.

### `BrandMark`

**For:** a brand's square mark where room is small (the sidebar's head, the rail, «You»): its image never cropped or
stretched; on a dark theme a mark that does not read sits on the light plate; without a mark, the initials on gray (the
brand's colour never paints the app).

```vue
<BrandMark :brand="head.value.lead" />
<BrandMark :brand="place.value.lead" size="lg" :label="place.value.lead.name" />
```

`brand` (required), `size` (`'xs' | 'sm' | 'md' | 'lg' | 'xl'`, `'md'`: 16 to 48 px), `label` (names it when it stands
alone; without it the mark is `aria-hidden`: put the name beside it). **Live:** `layouts/nav/AppSidebar.vue`,
`layouts/nav/AppRail.vue`, `pages/You.vue`. **Gotcha:** the plate is `--brand-plate`, a fixed light colour on purpose (an
accepted exception to the tokens, decision 0043 §7.4).

### `BrandLogo`

**For:** a brand's full logo: the dark version in the dark theme, or the light one on the plate; a brand with no logo
writes its name as a wordmark.

```vue
<BrandLogo :brand="place.value.lead" />
<BrandLogo :brand="place.value.lead" height="lg" />
```

`brand` (required), `height` (`'sm' | 'md' | 'lg'`, `'md'`: `h-6`, `h-8`, `h-12`). **Gotcha:** the size prop is `height`,
not `size`: `size="lg"` is silently ignored.

### `BrandPair`

**For:** a place's two brands as the server says: the one that leads first and larger, the second after it, smaller — its
mark and its name, never a second wide logo. The sign-in page, About.

```vue
<BrandPair :place="place.value" />
<BrandPair :place="place.value" stack height="lg" />   <!-- the sign-in page: the second under the first -->
```

`place: BrandPlace` (required), `stack` (the second under the first, centred), `height` (the leading logo's). **Live:**
`pages/auth/SignIn.vue`. **Gotcha:** it does not draw `place.line` (the product's line, «Made with …»): write it yourself
where the place needs it.

---

## 20. Internal files, no piece of a page

Files in these folders that are not exported from `@/kit` (or are exported only for tests): a page never imports them.
Listed so nobody re-writes them.

| File | What it is |
|---|---|
| `display/StepIndicator.vue` | the marker of one step, drawn by `Timeline` and `Stepper` |
| `display/meterStyle.ts` | the meters' colours by level (`Meter`, `MeterGroup`, `ProgressRing`, `Gauge`) |
| `display/presence.ts` | the presence words and colours (`UserChip`, `UserCard`, `Chip`) |
| `display/code.ts`, `display/code.css` | `CodeBlock`'s languages, line ranges and colours |
| `display/qr.ts` | `QrCode`'s matrix and its PNG/SVG |
| `display/sparkline.ts` | `Sparkline`'s path arithmetic |
| `display/attachments.ts` | `AttachmentGrid`'s `Attachment` type (exported from `@/kit`) |
| `display/statusThemes.ts`, `display/banner.ts` (`isBannerExpired`, `bannerKey`), `display/conditionGrid.ts`, `display/validity.ts`, `display/timeline.ts`, `display/meter.ts`, `display/timer.ts` (`formatClock`, `isoDuration`, `IDLE_TIMER`), `display/diff.ts`, `display/json.ts`, `display/copy.ts`, `display/highlight.ts` | the logic under the pieces; what is exported has its section above |
| `layout/room.ts` | `PHONE_ROOM` (640), `TABLE_CARDS_ROOM` (560), `narrowRoom`, `phoneByRoom`: laying out by a piece's own width |
| `mobile/sheetDragGuard.ts` | `installSheetDragGuard`, installed once in `main.ts`: a bottom sheet's drag does not start on its controls |
| `mobile/keepInView.ts` | `useKeepInView`, `scrollToClear` (exported, above) |
| `navigation/tour.ts` (`tourSeen`, `markTourSeen`, `forgetTour`, `tourKey`, `findInDocument`) | the browser memory and the default finder |
| `navigation/palette.ts` (`normalize`, `childrenOf`, `hasChildren`, `trimEllipsis`, `crumbs`, `backspaceGoesBack`, `RECENT_LIMIT`) | used by `components/CommandPalette.vue` |
| `navigation/recordSearch.ts` (`recordTitle`, `recordEntry`, `searchParams`, `MIN_QUERY`, `RECORD_LIMIT`) | the same |
| `navigation/scrollspy.ts` (`scrolledToEnd`, `spyMargin`) | `PageAnchors`' observer |
| `navigation/overlay.ts` (the app-wide store) | under `useOverlay` |
| `feedback/routeProgress.ts` (`createProgress`, `pageProgress`, `trickle`, `PROGRESS_FIRST`, `PROGRESS_CEILING`) | the bar's clocks |
| `feedback/ask.ts` (`outcomesOf`) | `ask`'s buttons, pure for the tests |
| `guides/guides.ts` (`listenToActs`, `REALTIME_EVENT`) | `GuidesHost` hears the server's acts |
| `guides/routes.ts` (`routeName`) | the step card's «This step is on …» |
| `reports/report.ts` (types `ReportQuery`, `ReportResult`, `TileAsk`, `TileResult`, …) | types exported with the helpers |

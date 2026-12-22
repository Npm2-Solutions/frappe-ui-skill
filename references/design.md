# Design guidance for app screens built with frappe-ui (1.3.0)

**Contents**
- [1. Principles](#1-principles)
- [2. Screen types](#2-screen-types)
- [3. Review checklist](#3-review-checklist)
- [4. What not to do](#4-what-not-to-do)
- [5. Sources](#5-sources)

How to make a frappe-ui screen well designed, not only correct: principles, the usual shape of each screen type, a review checklist, the slop to avoid, the guides behind it. It is **guidance**: composition is free and follows the screen's purpose ([decision 0060](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0060-ogni-schermata-il-suo-disegno.md)). Only **Must** (accessibility, correctness) binds; NPM2's **house style** is in [founding-rules.md](founding-rules.md), only pointed to here.

Token tables: [setup-and-tokens.md](setup-and-tokens.md). Espresso, the design system behind the tokens: [espresso.md](espresso.md). frappe-ui's own full screens: [recipes.md](recipes.md). Which kit piece does what: [kit-map.md](kit-map.md).

**Precedence** (SKILL.md's): the founding rules and `docs/decisions` win, this file comes last — in a conflict, never in
importance. The process for every change people see (plan the whole page, review it against the tells, build, shoot and
critique) is SKILL.md's [How it looks](../SKILL.md#how-it-looks-design-every-change-people-see); this file is its depth.


---

## 1. Principles

### 1.1 The best solution: each screen designed for its job
Every screen — a page, a record, a panel — is designed for what the person does there, not copied from the previous one and not assembled from the first pieces that work (decisions 0060, 0078). Before markup, the design note: the task, the best experience for it, at least two real alternatives (one not limited to what the kit has today), the choice and why (founding rule 31). Two record types that look alike are a signal, not a rule.
- Name the screen's **one question** ("Which jobs are late?"), today's **finding** ("3 jobs past due, the oldest by 6 days") and the **most frequent job** ("assign the next job"). The biggest block answers the question; the finding reads first, near the action it drives; the job is one click away.
- Every block answers a next question. Avoid the stock order (KPI row → big chart → two small charts → table) unless it fits.
- Design each part for what it must make easy, then build it from the kit ([kit-map.md](kit-map.md), founding rule 31): the steps of a process read as a `Timeline`, a record's history as an `ActivityTimeline`, a value against its total as a `Meter` — and where the kit's piece gives less than the design, the piece is improved in the kit. Dialogs and pickers too: a dialog shows what is needed to decide (a preview, the consequences); a picker shows its things as they are (people with faces, folders as a tree, states in colour, the chosen ones in view). What others will need goes in the kit.
- Data tells the truth: a fact shown twice is one variable; totals from the values shown; a delta names its baseline ("+5 vs last Monday"); no lorem or Acme. The trade's own nouns.

### 1.1 bis One bold thing, the rest quiet
Paraphrased from Anthropic's `frontend-design` skill (§5), fitted to app screens, where the brand and the tokens are fixed and the boldness goes into structure, not into new colours or fonts.
- **Spend your boldness in one place.** Each screen gets one element that is clearly its own — a quote's total and validity, a technician's day as a strip, an inspection's outcome — and everything around it stays quiet and disciplined. Two bold things cancel each other.
- **Let one element be the memorable thing.** Ask what the person should remember after closing the page; make that the largest, most contrasted block (the `#hero`, the first figure, the lane that is late) and cut decoration that does not serve it.
- **Visual structure is information.** Grouping, order, alignment and weight say what belongs together and what comes first before any word is read; a border, a tint or a size change must mean something (1.7), or go.
- **Plan → review → build → critique.** SKILL.md's [How it looks](../SKILL.md#how-it-looks-design-every-change-people-see): the design note (1.1, founding rule 31) with the one memorable thing and a wireframe of the whole page; the plan read against the tells and revised before code; built from the kit; then shot with `scripts/shoot.cjs` (1440, 1280, 1024, 390, light and dark) and critiqued as a stranger would, against §3, fixing what you find before calling it done.

### 1.2 Hierarchy, not flat
One thing reads first, then the next. Flat — every block the same weight, every record the same panel — is the failure decision 0060 names.
- **A hero where one thing matters most**: an instrument's calibration, a customer's balance, an inspection's outcome, an appliance's photo — a large figure (`text-5xl-semibold`…`text-7xl-semibold tabular-nums`), a status strip, a progress ring, an image. On the kit: `RecordPage`'s `#hero`.
- **Sections with weight**: a heading and space or `divide-y`, not a card around each; a raised card where the content is one *thing* (an asset, a person).
- **Colour that means something** (1.7); **icons as anchors**: a `lucide-*` `size-4` icon beside a heading or a fact helps the eye land — not decoration on every line.
- **Charts and images where the numbers or the thing have a story**.
- **The work leads, the chrome recedes**: sidebar, toolbars, tabs stay gray. Rank by ink and weight before size. The value carries its meaning ("12 open", not "Open count: 12").

Ink steps, with contrast *measured* from `tailwind/tokens.js` (WCAG 2) on `surface-base` light / `surface-gray-2` light / `surface-base` dark:

| Ink | Role | Contrast |
|---|---|---|
| `text-ink-gray-9` | strongest values: page title, KPI figures, unread titles | 19.2 / 17.3 / 16.9 |
| `text-ink-gray-8` | body, row titles, section headings — the page default | 17.9 / 16.1 / 12.7 |
| `text-ink-gray-7` | secondary values, cells, descriptions | 11.7 / 10.6 / 8.2 |
| `text-ink-gray-6` | field labels; anything a person must read | 7.8 / 7.0 / 6.3 |
| `text-ink-gray-5` | secondary meta: timestamps, counts, column headers | 4.2 / 3.8 / 4.2 |
| `text-ink-gray-4` | placeholders, disabled, decorative glyphs, the empty «—» | 2.9 / 2.6 / 4.2 |
| `text-ink-blue-link` | links — add underline or weight, the hue alone is 3.4:1 | 3.4 / 3.0 / 3.5 |

**Must**: needed words at `ink-gray-6` or darker; `-5` only for secondary meta at ≥13px (step up to `-6` on a gray fill).

### 1.3 One primary action per view
Espresso: «guide, don't overwhelm» — one primary at a time, and «if there's no clear winner, don't force one».
- At most one `<Button variant="solid">` per view, at the right of `PageHeader`; a screen may have none. Others the default `subtle`; `ghost` in toolbars.
- **NPM2: the solid act wears the product's colour** (decision 0109 §2): the product declares it once, `npm2_brand =
  ProductBrand(accent=…)` (decision 0043), and the kit paints the solid button with it (`kit/base.css`, `applyAccent`) —
  only that button: focus, selection, links, states and the menu stay gray. A page never colours a button, and a product's
  stylesheet never recolours frappe-ui's.
- Actions in the same place on every page; a record's secondary acts in one `…` `Dropdown`. Destructive: `theme="red"`, `solid` only inside the confirm — or an undo (1.10).
- In a `Dialog`, actions render right-aligned in array order: the solid one last. House style: no «Cancel», the × closes (founding rule 1.5).
- Row actions: the same on every row; hover-revealed ones stay visible on touch (`[@media(hover:none)]:opacity-100`).

### 1.4 Density
frappe-ui is compact: keep it; calm comes from hierarchy. One density per screen: **sparse** (settings, one object: 56–60px rows, `p-6`), **medium** (lists: 44–60px, `p-4`), **dense** (an all-day queue: `:row-height="40"`). Row height, padding and type move together. One control height per row (`sm` 28px, `lg` 40 for touch).

### 1.5 Spacing rhythm and edges
Usual geometry: sidebar `14rem` · gutters `px-3 sm:px-5` on header and body alike (phone `px-4`) · sections `space-y-6`, settings `space-y-11` · fields `space-y-4` · inline actions `gap-2` · scroll areas end `pb-10`+ · widths: **NPM2** a page's `width` on `AppPage` (content `narrow` 672 px for a form or a procedure, `normal` 940 for most, `wide` 1240 for a dashboard or three columns, `full` for dense tables and boards), never a `max-w-*` of its own.
- **One left edge** from header to last row. A `List` bleeds its hover into the gutter with `-mx-3 list-row-px-3` so its text stays on the edge.
- Group tightly, separate generously; spacing on the 4px scale, no `p-[13px]`.
- Card grids: one gap both ways, no orphan cell, no stretched card over a blank band (`items-start`).

### 1.6 Type
One family (Inter, from the preset). Size and weight are one utility: `text-base-medium`, not `text-base font-medium` (tracking is per weight). The scale and Espresso's three roles: [espresso.md](espresso.md) §5.

| Role | Class |
|---|---|
| Page title | `PageHeaderTitle` (16px semibold) or `Breadcrumbs` |
| Record title in the body | the kit's Title header: `text-4xl-semibold text-ink-gray-9` (24 px), `text-3xl-semibold` on a phone (decision 0099 §3) |
| Section heading | `text-base-semibold` / `text-lg-semibold` |
| Body, cells | `text-base` (phone `text-lg`) |
| Meta | `text-sm text-ink-gray-5` (phone `text-md`) |
| KPI figure | `NumberCard` (`text-3xl-semibold`); bare strip `text-2xl-semibold` |
| Hero figure | `text-5xl-semibold`…`text-7xl-semibold tabular-nums` |
| Wrapping text | `text-p-base`, `text-p-sm` |

- `text-p-*` for anything that wraps; 4–6 sizes per screen; nothing above `text-7xl`. Sentence case.
- Numbers to compare: right-aligned with their header, `tabular-nums`, formatted in one place (NPM2: `kit/format.ts`, founding rule 6). `List` has no tabular figures: `ListCell class="justify-end tabular-nums"` + `ListHeaderCellSort align="end"`.
- Very long content: `truncate` in a `min-w-0` parent, with a way to the full value.

### 1.7 Colour that means something
Espresso: «gray first and red only for danger». Colour is how a screen stops being flat, where it carries meaning: states, signs, severity, unread, categories (tags, avatars), chart series, a tinted surface for what matters.
- **Must**: only semantic tokens (`bg-surface-*`, `text-ink-*`, `border-outline-*`); never hex or the stock palette (`bg-gray-100` does not flip in dark mode). **Must**: never colour alone — a `Badge` carries its `label`, a dot (`size-2 rounded-full bg-surface-<color>-7`, `aria-hidden`) sits beside a word, a sign carries direction.
- One status vocabulary: the same hue and word on every screen (NPM2: `registerStatusThemes`). States at rest `gray`. Badge themes `gray blue green amber red violet`; warning `amber`, never `yellow`. `solid` Badge only for an unread count.
- On/off: on is the rest state (no mark); off says «Disabled» in a gray Badge. «Built-in», «System» are categories: `Badge variant="outline" theme="gray"`.
- **Must** (contrast ≥4.5:1, measured light / dark) for chromatic *text* in your own markup: green `text-ink-green-7` (5.0 / 8.9) · red `text-ink-red-6` (5.2 / 4.8) or `-7` (6.7 / 6.9) · amber `text-ink-amber-8` (7.1 / 10.9) · blue `text-ink-blue-7` (4.7 / 9.0). Lower steps (`ink-green-5` 2.8, `ink-amber-6` 3.2, `ink-amber-7` 3.9 — the recipes use them for text) only on icons and dots. Badge subtle amber is 3.5:1 in light mode, so it always says its word. House style: an error's sentence is `ink-red-6`, one red per object (founding rule 11).
- Good or bad, not up or down: `negative-is-better` for cost; a flat delta, or one where up is not clearly good, stays gray.
- Charts: one hue for one series; `palette="categorical"` for 2–5; a subject keeps its colour across charts (`seriesConfig[key].color`).
- **NPM2: what comes from an AI is violet with the sparkles**, everywhere (decision 0109 §3): `AiTag` beside a block an AI
  made, `AiMark` under a field it wrote, `ProposedValue from="ai"` for its proposal; `AI_GROUND` for a block of one's own.
  The sparkles say «the AI» and nothing else.

### 1.8 Surfaces, borders, radius, shadow
- A border, divider or card only where it separates real things; prefer space. No card inside a card.
- A resting surface takes a border or a shadow, never both. No Card component: a panel is `rounded-4 border border-outline-gray-1 bg-surface-base p-4`; beside charts, `ChartCard`'s `bg-surface-elevation-2 px-4 py-3`.
- Radius by size and concentric (an inner radius never larger than its parent's): `rounded-4` controls and panels, `-5` `lg` controls and hovered rows (write `rounded-5`, not `rounded-[10px]`), `-6` menus, popovers, board cards, `-7` dialogs, `-full` avatars and pills. Full scale: [espresso.md](espresso.md) §5.
- Elevation pairs: active nav `bg-surface-elevation-3 shadow-sm` · dialog `elevation-1 shadow-xl` · menu `elevation-2 shadow-2xl`. In dark mode the elevation step carries the lift.
- `bg-surface-gray-1` for quiet fills (board column, key-value well); `gray-2/3/4` is the control ladder (rest / hover / pressed). No gradients, glows or glass.
- Your own interactive piece has every state — rest, hover, focus, active, disabled, loading, error — and its states read on the surface it sits on (espresso.md §8).

### 1.9 Empty, zero, loading, error
Every state is designed (founding rule 17; the kit's `EmptyState`, `ErrorState`).

| State | Guidance |
|---|---|
| Real zero | Printed normally: `0`, `€0.00` |
| Missing | «—» at text size (`NumberCard :value="null"` does it) |
| Empty block | Keeps its frame and header; one sentence in the trade's words; at most one next step |
| First use | Shell and title stay; what the area is for; one action |
| Filtered to nothing | Names the filter + «Clear filters» |
| No permission | Says who can see it — not an error, not empty |
| First load | Placeholders of the real size, one per region, no shift (`Skeleton`, `aria-busy="true"`) |
| Refresh | Old values stay. A failed `useCall` reload drops its `data` (keep the last good value in `onSuccess`, data.md §3) |
| Error | Inside the block: what happened, what to do, Retry; no blame |
| Can't act | Say why in visible text; a disabled `Button`'s `tooltip` never shows |

The kit draws every state of a list and a record (founding rule 17); frappe-ui's own `List` has none of its own.

### 1.10 Feedback
- Every act answers: `:loading` on the button while the call runs, then the change in place (`useList`/`useDoc` share one store).
- A toast for the passing result of an act; an `Alert` for a lasting state; a dialog for a decision. House style: never a toast for a save — the `SaveIndicator` says it (founding rule 12).
- **NPM2: toasts at the top, in the middle, under the page's head** (decision 0109 §1, `kit/base.css`): never over a
  window's buttons, the head's acts or a list's foot.
- Undo before confirm when recovery is safe; else `dialog.danger` names the object and the consequence (NPM2: `deleteWithUndo`, founding rule 13).
- Small, likely changes show at once: on the kit `EditField` + the record's door, a list's gesture through `list.change`;
  a page never calls `setValue.submit` (founding rule 12), and a failed write puts the value back with the server's words.
- **Must**: async results reach assistive tech — errors, red/amber `Alert`, toasts announce themselves; add `<p role="status" class="sr-only">24 jobs</p>` after a filter changes.

### 1.11 Motion
Motion is feedback only, short: press, hover, a menu opening, a row arriving. Nothing performs an entrance; no count-up numbers. frappe-ui's overlays fade 80ms on open: add nothing. Your own: `transition-colors` (never `transition-all`), 150–250ms, with `motion-reduce:`. The only loading motion is `Skeleton`'s pulse.

### 1.12 Words
- The person's words, one name per concept everywhere. Titles are nouns; no greeting, no emoji.
- Buttons say what will happen: verb + object («Close job», not «Submit»/«OK»); override `dialog.*`'s generic `'Confirm'`/`'Delete'`.
- Sentence case, short. Room for translation (+30–40%): no fixed widths on Buttons or Badges.
- Understood at first reading (founding rule 33): what happened, then what to do; the trade's words, never the code's; a message that stops an act says what, why and what to do; each text one job, no sentence that repeats its heading; written first in the language people read.

### 1.13 Accessibility and dark mode
**Must**, all of it.
- Interactive elements are frappe-ui components or native `<button>`/`<a>`, never a clickable `<div>`.
- Everything by keyboard; focus always visible: never `outline-none` without `focus-visible:focus-ring`. The recipes' `ring-outline-gray-3` is 1.7:1 — do not copy it.
- Icon-only `Button`: always `label` (it becomes `aria-label`), plus `tooltip`. A button repeated on rows names its row: `` :label="`Actions for ${row.title}`" ``. Decorative icons `aria-hidden="true"`.
- One `h1`: desktop `PageHeaderTitle` renders a `<span>` — write `role="heading" aria-level="1"`; `PageHeaderMobile` renders an `<h1>`. The shells render `<main>`; wrap `Breadcrumbs` in `<nav aria-label="Breadcrumb">`.
- Every field has a `label`; a placeholder is only an example (`ink-gray-4`, 2.9:1).
- Every gesture has a keyboard way (drag also «Move to…»). Nothing essential only on hover or in a tooltip.
- Dark mode: `useColorScheme()` once at the root; `[data-theme="dark"]{color-scheme:dark}` for scrollbars; `dark:` only where no token exists.

### 1.14 Wayfinding and URL state
- Show where the person is: the active nav item (pass `:active` for child routes — `SidebarItem` matches exactly), the title, `Breadcrumbs` on nested pages, the tab title (`usePageMeta`).
- The URL holds the view state — tab, filters, sort, page, selection — so it survives refresh and Back works.
- Real links: a row's title in the kit's table is an `<a>`, `Button :route` a RouterLink. Menu items with `route` only `router.push`. `Button href` always opens a new tab.
- `PageHeaderBackButton` gets a `:fallback-route`, or a cold deep link leaves the app.
- The kit's lists keep their band in the address themselves. A page's own search is debounced (`TextInput :debounce="300"`); synced with the URL, the field keeps its own untrimmed ref (`TextInput` binds `:value`, so writing the trimmed value back eats the trailing space):
  ```ts
  const text = ref(String(route.query.q ?? ''))
  const q = computed(() => text.value.trim())
  watch(q, (v) => router.replace({ query: { ...route.query, q: v || undefined } }))
  watch(() => route.query.q, (v) => { if (String(v ?? '') !== q.value) text.value = String(v ?? '') })
  ```

---

## 2. Screen types

The usual shape of each screen, as a starting point — then fit it to the job (1.1). The four questions a page is designed by (the group, the way in, the mode, the tool), the recipes with their pieces and examples, and the four places for actions: [page-types.md](page-types.md). NPM2 builds most of them from the kit (`CollectionPage`, `RecordPage`, `FormDialog`, settings doors): [kit-map.md](kit-map.md).

### 2.0 The shell
`DesktopShell` + `Sidebar width="14rem" class="border-r"`; `SidebarHeader` names product and scope. Counts only on queues that need action. `PageHeader` is the only top bar. Split panes: `DesktopShell :scroll="false"`, each pane its own `ScrollArea`.
**NPM2:** the shell is the product's, the same in every product ([structure.md](structure.md#the-shell-is-fixed) «The shell is fixed», decision 0062): a page never mounts `DesktopShell`, a `Sidebar` or `MobileShell` and cannot set `:scroll`; a full-height or split pane takes its height from the kit's `useFillHeight`, each pane its own scroll.

### 2.1 List page
Question: "which one do I open or do next?"
**NPM2:** every list is the kit's, one `defineList` ([kit-lists.md](kit-lists.md#which-one)): rows, header, band, paging,
the click and the states are drawn for you. What is yours to choose:
- The kind: a feed (`modes: [{ kind: 'feed' }]`) to scan and open; a table whose acts work on a selection (the boxes come with them)
  to act on many; a table with figures and totals to compare.
- Above the rows: the title; queues only where the list has work to sort ([page-types.md › Worklist](page-types.md#worklist));
  the quick filters that match the person's words; a second mode only where it earns its place.
- The columns: the identity first (it takes the room), the rest by what the person decides on, each `{ field }` with its
  kind from the field; `priority` says what folds first; ≤ 7 beside the title (founding rule 15).
- Never frappe-ui's own `List` in a page (founding rule 30; [list.md](list.md) is for the kit's authors).

### 2.2 Record page
Question: "what state is this one thing in, and what do I do next?"
- Fixed, drawn by the kit (founding rule 16): the trail, who else is looking, ‹ 3 of 48 ›, the ⋯ in its fixed order, at most one solid act, the one `h1` with the state. Everything else is chosen for that record ([decision 0060](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0060-ogni-schermata-il-suo-disegno.md)):
  - a **hero** where one thing matters most (`#hero`);
  - the **facts** where they read best — a strip, a card, inside the text;
  - **tabs** where the record has distinct areas of work, as on a Frappe CRM deal (Activity, Emails, Comments, Notes…), not only when parts are long;
  - the **side panel** of fields (`w-[20rem] border-l`, label/control grid `grid-cols-[5rem_minmax(0,1fr)] gap-y-6 p-6`) only where they must stay in view while working (a ticket, a deal); never by default. On the kit: `#aside`;
  - the **body**: the sections, tools and layout of that kind of record.
- The body opens with the state and the finding (one `text-p-base` line). Sections `mt-10 border-t pt-6` with a heading and gray count, or routed `Tabs`.
- Editing: in place, each field on commit (founding rule 12, decision 0022). Read-only → values as text plus why.
- **The shape follows the mode only for a composed thing** (decision 0095 §4): a book, a report, a print layout changes shape between its tool (Edit), Review and Read. Facts and lines (a quote, a customer) keep one page in every mode and only the controls change (the grey box becomes text): the reader looks for each thing where it was written. Review is never the edit page with its controls off: the thing as it is, what changed, the comments written while looking, the two acts on top.
- Two-pane (inbox): `List v-model:active` on a route param; `PageHeaderBase` splits the header.

### 2.3 Dashboard
Question, e.g.: "is the shop on plan this week?"
- Width follows content: `AppPage width="normal"` for one or two columns; `wide` when three columns or a wide table need it.
- The finding line first, then the block that answers the question, biggest. Each block fetches on its own and shows its own placeholder.
- KPIs are type, not tiles: one strip split by dividers (`grid grid-cols-4 divide-x`, or `NumberCard :card="false"` cells in one box; NPM2: `KpiStrip`). `delta` with `delta-caption` naming the baseline; `sparkline` off unless the trend is the point.
- Charts in `<ChartCard class="h-64">`…`h-80` (no height, no plot); the chart's `title` is its heading; one question per chart; `referenceLines` with a `label` for a target. Do not restyle chart chrome.
- Lists: 4–6 rows with «View all» and the total, if nothing else leads there. Progress: `Progress`, or the kit's `Meter`/`ProgressRing`.

### 2.4 Settings
- `SettingsDialog`: nav left, one `SettingsPanel` per area (`SettingsHeader` + `SettingsBody`); `v-model:tab` on a route. `SettingsRow`: title + description left, control right; a linked description in `#description`.
- Save model, house style (founding rule 12): what stands alone saves at once (`SaveIndicator` in `SettingsHeader #actions`); what is valid only together is a draft with Save.
- A setting this person cannot change stays readable and says why; destructive last.
- **NPM2:** the dialog is the product's; a value the code reads is a declared setting ([settings.md](settings.md)), set-up data is a `defineSetup` entry in `settings/setup.ts` (founding rule 32), and only a hand-drawn tab is registered in `settings/registry.ts`.

### 2.5 Form and dialog
- A modal for a short task or a decision (rename, assign, move); a record with many fields is a page. The title names the task. One modal at a time.
- **NPM2: which window for which case** (a question, a form, making something new, a few steps, something to read), the four sizes, the anatomy, the phone and the one question before leaving: [windows.md](windows.md) (decision 0096). A page opens `ask`, `FormDialog` or `WindowFrame`, never frappe-ui's `Dialog` itself.
- `FormControl`, label above; one column, most important first; the kit's control for the value (a choice or a link: `ChoiceField`, `LinkField`, several with `multiple`, the linked record created in place with `create`; a date: `DatePick`), never frappe-ui's `Select`, `MultiSelect`, `Combobox` (decision 0093), or a picker designed for the purpose (1.1). `TextInput` sets `autocomplete="off"`: pass a real one on login fields.
- Validate on submit, then re-check as fields are fixed; the server always validates. Errors beside their field; a failed save keeps the input. Submit never `disabled` for "invalid".
- **Must** (correctness): in a `Dialog`, `#default` and `#actions` are sibling divs, so no `<form>` wraps both: `<form id="new-job" novalidate>` in the body and `Button type="submit" form="new-job"` in `#actions`. Always `novalidate`, or the browser's `required` bubble blocks your validation. The kit's `ask.prompt` says «Required» under an empty `required` field; `validate` returns the case's own words.
- **Must** (correctness): `:dismissible="false"` stops Escape and outside clicks, not the header ×. To warn about unsaved work, control it — `:open="open" @update:open="onOpenChange"` — and ask there while dirty.
- On the kit: `FormDialog` with a `:draft`, every other window `WindowFrame`; dates take `:format="pickerFormat()"`.

### 2.6 Board
Question: "where is the work stuck?"
- `DesktopShell :scroll="false"` (NPM2: the track's height from `useFillHeight`); track `flex h-full gap-3 p-4` in `overflow-x-auto`; columns `w-72 shrink-0 rounded-6 bg-surface-gray-1 dark:bg-transparent dark:border`, each its own `ScrollArea`; cards `rounded-6 border bg-surface-elevation-1 p-3`.
- Column header: state dot + name + gray count. Card: name, key figure, one outline `Badge`, owner, date.
- Drag has a keyboard path («Move to…»). On a phone: snap-scrolling columns.
- **NPM2:** the list's `board` view draws all of this; the page designs its moves: [kit-modes.md › How to design a board](kit-modes.md#how-to-design-a-board).

### 2.7 Mobile
The same screen re-laid, not shrunk (founding rule 18). A task done only on site is not a page re-laid: it has its own flow in the `focus` frame, from the kit's field pieces ([kit-display.md › Working in the field](kit-display.md#working-in-the-field), decision 0082).
- `MobileShell` + `PageHeaderMobile` (back or menu in `#prefix`, one action or `…` in `#suffix`) + `MobileNav` (3–5 destinations, the last «You» with an `Avatar`).
- frappe-ui exports no breakpoint helper: read the preset's widths with VueUse — `useBreakpoints({ sm: 640, md: 768, lg: 1024, xl: 1280 })`, `bp.smaller('sm')` for a phone (no `2xl` in the preset). **NPM2:** the shell is already re-laid; a page asks `useIsMobile()` (`composables/useIsMobile.ts`, under 640 px), the one phone test.
- Desktop → phone: sidebar → `BottomSheet`; panes → routes; action clusters → one `…`; titles `text-base` → `text-lg`, meta `text-sm` → `text-md`; Dialog → `BottomSheet` (no `actions` prop: a full-width Button in the slot).
- Tables become two-line rows: fields move, none dropped; no sideways page scroll. KPIs in two columns.
- **Must**: touch targets ~44px (`size="lg"` in `min-h-11`); inputs at 16px or iOS zooms (`lg` inputs; `Textarea` needs `class="text-lg"`); safe areas on pinned footers.

### 2.8 Chat and AI
frappe-ui has no chat component: read Frappe's **Flow** (`apps/frappe/flow/harness/ui/core`) first; in NPM2 the kit's `ChatPanel` + `useChat`. **NPM2:** the assistant is the shell's side panel (its button in the top block, decision 0062): a page never adds an assistant entry, only its context (`useAgentContext`).
- A reading column (~48rem): the person's message a `bg-surface-gray-2 rounded-7` bubble on the right; the reply no bubble. Tools as one line in words («Searched notes · boiler»).
- Anything that writes asks first (Approve / Deny); the tool runs as the person, on the server.
- Stick to the bottom while the reply grows; `role="log"` + `aria-busy`; Markdown sanitized; Enter sends, never while an IME composes.

---

## 3. Review checklist

Run first by the author on the images of `scripts/shoot.cjs` (SKILL.md › How it looks, step 4), then by someone who did not write the screen (founding rule 20): 1440×900, 1280, 1024 (a wide screen with a panel docked beside the page), 390, light and dark; walk it by keyboard. `src` = the code settles it; `screen` = only the rendered page (a source-only review reports those as not checked).

| # | Check | Passes when | Where |
|---|---|---|---|
| 1 | Designed for its job | Not the shape of another screen with other data: a hero where one thing matters, the side panel only if its fields must stay in view, tabs for distinct areas, colour and icons with meaning; dialogs and pickers show what is needed to decide. The commit says the job, the layout, why (decision 0060) | screen |
| 2 | The best solution | The design note (the page's opening comment, the commit) says the task, at least two real alternatives — one not limited to what the kit has — the choice and why; the reviewer asks «is there a better experience for this task?» and names it if there is; the build uses the kit where it gives that experience and improved or new kit pieces where it gave less; nothing the kit draws drawn by hand (founding rule 31) | both |
| 3 | From the kit | No view switch of the page's own; `TabButtons` only for a value; no `<table>`, `frappe-ui/list`, `role="tab"` or computed `Badge` theme outside `src/kit/` (`kit-rules.spec.ts`) | src |
| 4 | Hierarchy | The biggest block answers the question; the finding reads first; at most one solid button per view | screen |
| 5 | Where am I | Active nav, one `h1`, a trail, a tab title; the URL keeps the view state; real `<a>` links | both |
| 6 | Layout | One left edge; no orphan cell or stretched blank card; one density; one control height per row | screen |
| 7 | Type and numbers | ≤6 sizes, size+weight as one utility, `text-p-*` on wrapped text; numbers right, `tabular-nums`, one formatter; long names and +40% labels truncate cleanly | both |
| 8 | Colour | Only tokens (grep below); colour only with meaning and always with a word; the same state, same hue and word everywhere | src |
| 9 | Contrast (Must) | Needed words `ink-gray-6`+; chromatic text on the measured steps (1.7); links underlined or weighted | src |
| 10 | States (Must) | Each block empty (by cause), loading (its shape, no shift), error (in the block, Retry); zero printed, missing «—»; can't-act says why | both |
| 11 | Feedback and forms | `:loading` then the result in place; Undo where safe; errors beside fields; input kept; unsaved work warned, × included; buttons name the outcome | both |
| 12 | Keyboard and names (Must) | Tab order is reading order; focus ring visible; Esc closes; icon buttons and fields labelled; nothing only on hover | screen |
| 13 | Dark | Every surface, border and text reads; dark scrollbars; no `dark:` where a token exists | screen |
| 14 | Phone | MobileShell; tables as two-line rows; 44px targets; inputs ≥16px; no sideways scroll | screen |
| 15 | Own parts | Anything not from frappe-ui is built from Espresso's scales: tokens, radius by size, the elevation pair, all states, measured edges ([espresso.md](espresso.md) §7–§8) | both |
| 16 | Words (founding rule 33) | Read every text as the person who will use the screen: each one understood at the first reading; what happened, then what to do; the trade's words, no code words, no explanation of how the program works; blocks say what, why, what to do; empty states why and how to fill; changed texts listed «before → after» | both |
| 17 | No generated tells | None of the tells in SKILL.md › How it looks: no grey sentence under every heading, no « · » meta, no column of grey boxes for a record at rest, no text crushed at 1024 px, no tile reading «0», no first tab or section that is empty while another has something, one element clearly first, the new thing designed into the page rather than appended; it reads well on a real, half-empty record; `scripts/shoot.cjs` measures no fault | screen |

Source grep for rows 8, 9 and 12 (review each hit; `#` hits include slot names):

```bash
grep -rnP --include=*.vue '#[0-9a-fA-F]{3,8}\b|\b(?:bg|text|border|ring|divide|fill|stroke)-(?:gray|red|green|blue|amber|yellow|orange|teal|cyan|violet|purple|pink|slate|zinc|neutral|stone|indigo|sky|emerald|rose|lime|fuchsia)-\d{2,3}\b|\brounded(?:-(?:sm|md|lg|xl|2xl))?(?![-\w\[])|\brounded(?:-[trblse]{1,2})?-\[|\bshadow-inner\b|\b2xl:|\bfont-(?:medium|semibold|bold|mono)\b|\boutline-none\b|\b(?:ring|outline)-outline-gray-[1-3]\b|\btext-ink-(?:(?:green|blue)-[1-6]|(?:red|violet)-[1-5]|amber-[1-7])\b|transition-all|theme="(?:yellow|orange)"' src/
```

---

## 4. What not to do

NPM2's own tells, each seen on its screens, are in SKILL.md's [How it looks](../SKILL.md#how-it-looks-design-every-change-people-see); the general ones:

| Slop | Instead |
|---|---|
| Every record the same shape: icon, title, four facts, a table, the 20rem panel | Designed for its job (1.1, 2.2) |
| Raw hex, `bg-gray-100`, `rounded-lg`, bare `rounded`, `2xl:` (no CSS) | Tokens, `rounded-<n>`, `xl:` |
| A hand-made Modal/Toggle/Select lookalike, or frappe-ui's `Select` in a page | `Dialog`, `Switch`, `ChoiceField` |
| Four KPI cards with icons in tinted circles and green pills | One divided strip; gray when flat |
| Green on every rise, a rainbow of hues per bar | `negative-is-better`; one hue per chart |
| Every block in a bordered card with a shadow | Headings + `divide-y`; border or shadow, never both |
| «Oops! Something went wrong (500)» | What happened, what to do, Retry — in the block |
| Icon-only buttons with no name; `outline-none` with no ring | `label`; `focus-visible:focus-ring` |
| A product's stylesheet that recolours frappe-ui's button, moves the toasts or patches a frappe-ui piece | The kit's `kit/base.css` (decision 0109); the colour in `npm2_brand`; a missing rule asked of the boilerplate |

---

## 5. Sources

Espresso ([espresso.md](espresso.md)) ranks first for look and feel. The guides below are paraphrased in our own words with attribution; where they disagree, frappe-ui's side is taken (sentence case, WCAG 2, compact controls, `:loading` not `disabled`, modals for short tasks).

- **frappe-ui** — github.com/frappe/frappe-ui (MIT): `CORE.md`, `PHILOSOPHY.md`, `spec/`, the recipes.
- **taste-skill** v2.1.5 — github.com/Leonxlnx/taste-skill (MIT): question/finding/job, KPIs as type, grids, density.
- **Vercel Web Interface Guidelines** — vercel.com/design/guidelines (MIT): focus, forms, loading, URL state.
- **impeccable** v4.8.2 — github.com/pbakaus/impeccable (Apache-2.0): app UI, edge cases, UX writing.
- **ui-ux-pro-max** — github.com/nextlevelbuilder/ui-ux-pro-max-skill (MIT): accessibility, touch.
- **Nielsen's 10 heuristics** — nngroup.com/articles/ten-usability-heuristics (reuse with credit).
- **GitHub Primer** — primer.style/product/ui-patterns (MIT): saving, loading, empty states, forms, tables.
- **Atlassian Design** — atlassian.design/foundations/content/designing-messages (© Atlassian): messages, errors.
- **Shopify Polaris** index table — github.com/Shopify/polaris (modified MIT, paraphrase only): bulk actions, paging.
- **Apple HIG**, Modality — developer.apple.com/design/human-interface-guidelines/modality (© Apple).
- **GOV.UK** validation — design-system.service.gov.uk/patterns/validation (OGL v3.0).
- **Linear** — linear.app/now/how-we-redesigned-the-linear-ui (© Linear): density with calm.
- **Refactoring UI** — refactoringui.com (© The UI Company): chapter titles only.
- **Anthropic skills** — github.com/anthropics/skills: `frontend-design` (Apache-2.0, its LICENSE.txt; §1.1 bis paraphrases «spend your boldness in one place», «let one element be the memorable thing», the quiet around it and its plan → review → build → critique loop; SKILL.md's How it looks adapts its stance, its process with a wireframe and screenshots, its list of generated tells and «remove one accessory» to NPM2's screens), `webapp-testing` (see its LICENSE.txt). The agent-skill shape of this skill (a short SKILL.md, a table of contents on long references, degrees of freedom, evaluations) follows Anthropic's «Skill authoring best practices» (platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices).
- **Frappe's apps** — CRM, Helpdesk, Gameplan, Drive, Insights: real screens to compare (decision 0060).

Left out as unfit for app screens: hero-first marketing pages, a distinctive typeface, per-project hex palettes, Title Case, illustrated empty states, mobile-first everywhere.

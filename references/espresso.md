# Espresso: Frappe's design system, the design reference behind frappe-ui

What is in this file: what Espresso is and where it lives, how it ranks against frappe-ui's code and the other guides, Frappe's design principles and Espresso's own, the foundations (type, colour, radius, elevation, focus) as Espresso defines them and as frappe-ui ships them, where frappe-ui deliberately departs from the Figma file, how to read an Espresso frame into code, and a checklist for building something frappe-ui does not have so that it still looks like Espresso. Read it before designing a new screen or a component of your own, and when a designer hands you an Espresso frame.

Sources opened on 23 Nov 2026 (list in §10). Quotes are short and marked; the rest is in our own words.

Sections
1. What Espresso is
2. Which wins: code, Espresso, design.md, the other guides
3. Frappe's design principles
4. Espresso's own rules
5. Foundations, Espresso 2.0 → class
6. Where frappe-ui departs from the Figma export
7. From an Espresso frame to code
8. Building what frappe-ui does not have
9. Words
10. Sources

---

## 1. What Espresso is

- **Frappe's design system**: typography, colour and a set of components that are «the building blocks of every screen» of every Frappe product (frappe.io/design/espresso). Helpdesk, CRM, Insights and the newer products are built on it.
- **Made with Timeless** (the studio behind Frappe's 2020 redesign), after frappe-ui was started in 2022. Its stated aim, quoted on Frappe's page: «make it really hard to build a bad looking product».
- **Espresso 2.0** came from laying every Frappe product on one canvas and unifying the patterns that had drifted apart. **«Frappe UI 1.0 is Espresso 2.0 in code»** (Introducing Frappe UI 1.0): frappe-ui 1.x, including the 1.2.0 this skill is written for, is Espresso 2.0.
- **Its tokens are frappe-ui's tokens.** `tailwind/tokens/build.js` (`yarn sync-tokens`) reads Espresso's Figma variables, exported as W3C design-token JSON, and writes `tailwind/tokens/{colors,radius,typography,effects}.js`. `tailwind/tokens/provenance.json` records the Figma file key (`kMYnZ9ougpSSQBdjZCgtdX`) and a hash for each exported file:
  - the «Colour primitives» collection (light only);
  - «Styles» Light and Dark (the semantic `surface` / `ink` / `outline` sets and their alpha twins);
  - «Tokens» (radius);
  - the text styles;
  - the effect styles (elevation, focus).
- **Where it lives:**

| What | Where | Notes |
|---|---|---|
| Overview and principles | https://frappe.io/design/espresso | No values; states the rules in §4 |
| Frappe's design principles | https://frappe.io/design | §3 |
| Figma file «Espresso by Frappe» | https://www.figma.com/community/file/1407648399328528443/espresso-by-frappe | Components and foundations. Needs a Figma login (anonymous fetches get 403) |
| Foundations as classes | https://ui.frappe.io/docs/foundations/typography · `/colors` · `/radius` · `/shadows` · `/focus-ring` | The only five foundation pages: no spacing, motion, layout or icon page |
| The code | `node_modules/frappe-ui/tailwind/` (tokens, plugin, preset) | What actually renders |
| Why 1.0 | https://frappe.io/blog/engineering/introducing-frappe-ui-1 | Rules quoted in §4 |

- **Not Espresso**, despite turning up in searches:
  - https://github.com/frappe/design: brand artwork (logos, flyers, events).
  - `timelessco/frappe-ui-react`: an unofficial React port of Espresso that gives no values of its own.
  - «Espresso UI» by Jacob Olenick: an unrelated Figma kit.

## 2. Which wins: code, Espresso, design.md, the other guides

0. **In an NPM2 product, above all four: the founding rules** (SKILL.md, [founding-rules.md](founding-rules.md)) and the decisions in NPM2's boilerplate's [`docs/decisions`](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/tree/main/docs/decisions) — for example a field's look comes from its ground, not from the page (decision 0023), and a dialog has no «Cancel» beside its × (decision 0025).
1. **frappe-ui's code**, for anything it ships. A component frappe-ui has is used as it is, with its variant, size and theme (NPM2: a field's variant is the kit's to choose, founding rule 8). It is never redrawn from the Figma frame. Values come from the tokens. Inside frappe-ui, code beats docs (SKILL.md).
2. **Espresso**, for intent and for what frappe-ui does not have:
   - the look and feel of a new screen;
   - a component of your own (§8);
   - how the foundations combine (which surface goes with which shadow, which radius at which size).
   When a value in Figma disagrees with the code, the code wins (§6). Tell the designer which token you used instead.
3. **[design.md](design.md)**, for composing screens: hierarchy, density, states, words, each screen type. It is written in Espresso's tokens and agrees with §3–§4, which add the reasons.
4. **The outside guides** ([design-sources.md](design-sources.md)), only for what the three above leave open.

## 3. Frappe's design principles

frappe.io/design opens with **«Less is better»**: software that is obvious to use and that you stop noticing after the first five minutes. The aim is that people feel productive, relaxed and delighted, and that the software feels simple, natural and consistent. Six principles, and where each is already a rule in design.md:

| Principle (frappe.io/design) | What it asks | In design.md |
|---|---|---|
| Design is copy | «Every label and button should mean exactly what it does» | §1.12 words |
| Keep it minimal | Remove what does not help: elements, borders, extra clicks | §1.8 (a border needs a reason), §4 |
| Let the user focus | The interface gets out of the way during the work | §1.4 density, §1.7 gray chrome |
| Create hierarchy | One thing reads first, then the next | §1.2 |
| Guide, don't overwhelm | One primary action at a time; «If there's no clear winner, don't force one» | §1.3 |
| Add context, not clutter | Warnings, links and settings next to where they apply | §1.10 feedback, §2.2 record page |

## 4. Espresso's own rules

- **A neutral base; the product brings the accent.** Espresso is «neutral and monochrome at the base, so each product can bring its own accent without the foundation getting noisy». Chrome stays gray. A product picks one accent and uses it sparingly. Colour otherwise carries meaning only (design.md §1.7).
- **«Gray first and red only for danger»** (Frappe UI 1.0). The primary button is gray-solid (near black), not a brand fill.
- **Three type roles: titles, body, subtext.** A screen speaks in those three, not in a size per element (§5 maps them).
- **Every component in every state: default, hover, focus, active, disabled, loading.** Espresso documents each state for buttons, inputs, tabs, checkboxes and selects. Anything you build needs all six, plus error where it takes input (design.md §1.8).
- **Spacing, shadows and radius are «settled once and reused everywhere».** Take them from the scales. A value that is not on a scale (`p-[13px]`, `rounded-[7px]`, a custom shadow) is a value Espresso does not have.
- **Dark mode is automatic.** Every token has a light and a dark value and flips under `[data-theme="dark"]`. There are no `dark:` classes. In the dark, lift comes from a lighter `surface-elevation-*` step, because shadows do not show there.
- **Behaviour Frappe UI 1.0 names as Espresso's:**
  - a tooltip waits on the first hover, then shows at once as the pointer moves along a toolbar;
  - repeated edits reuse one toast instead of stacking them;
  - chart labels are cut in the middle, not at the end.

## 5. Foundations, Espresso 2.0 → class

The full token tables are in [setup-and-tokens.md](setup-and-tokens.md) §5–§9; how screens use them is in design.md §1.4–§1.8. Here, Espresso's foundations in one place.

**Type.** One family, Inter Variable. Weights: regular **420** (not 400), medium 500, semibold 600, bold 700. Size and weight are one class, `text-sm-medium`, `text-lg-semibold`: the class also sets the tracking for that weight, which `font-medium` does not.

| Scale | Classes (px; line height) |
|---|---|
| Text: labels, controls, cells, one-line copy | `text-2xs` 11 · `xs` 12 · `sm` 13 · `base` 14 · `md` 15 · `lg` 16 · `xl` 17 · `2xl` 18 · `3xl` 20 (all 1.35) |
| Display: headings, figures | `text-4xl` 24 (1.35) · `5xl` 26 · `6xl` 28 · `7xl` 32 (1.6) · `8xl` 40 … `12xl` 56 (1.4) |
| Paragraph: anything that wraps | `text-p-xs` 12 (1.6) · `p-sm` 13 · `p-base` 14 · `p-lg` 16 · `p-xl` 17 (1.5) |

- **Controls:** most are `text-base` (14); smaller text is `text-sm` (13). In a fixed-height box, single-line text takes `leading-tighter` (1.15). frappe-ui's own components already do this.
- **Espresso's three roles in an app screen:**
  - titles: `text-lg-semibold` in the page header, `text-2xl-semibold` for a record title;
  - body: `text-base`, or `text-p-base` where it wraps;
  - subtext: `text-sm text-ink-gray-5`, or `-6` when it must be read.
- **Upper limit:** nothing above `text-7xl` in an app (design.md §1.6).

**Colour.** Three semantic families, each a CSS variable of the same name:
- `surface-*` for backgrounds (`bg-`);
- `ink-*` for text and icons (`text-`);
- `outline-*` for borders (`border-`).

Steps run 1–10 and «higher steps are stronger». Families:
- gray and gray alpha;
- red, orange, amber, yellow, green, teal, cyan, blue, violet, purple, pink;
- named surfaces `base`, `sidebar`, `elevation-1…3`.

| Use (foundations/colors) | Class |
|---|---|
| Page, cards, menus | `bg-surface-base` |
| Soft fills, hover and pressed | `bg-surface-gray-2`, `-3` |
| Main text | `text-ink-gray-8` |
| Secondary text (hints, timestamps) | `text-ink-gray-5` |
| Dividers and borders | `border-outline-gray-1`, `-2` |
| A status: one family, tinted fill and strong ink | e.g. paid: `bg-surface-green-2 text-ink-green-7` |
| Transparency | `bg-surface-gray-7/50`, or `bg-surface-alpha-gray-2`, `border-outline-alpha-gray-1` (opacity works on solid steps, not on alpha ones) |

- **The fixed palette** (`gray-50…950`, `dark-gray-*`, white and black overlays) does not change with the theme. Use it only for a colour that must not change, such as a colour picker swatch.
- **Contrast:** the ratios each step reaches, and the steps to use for text, are in design.md §1.7.

**Radius.** Write the step after `rounded-`. There are no `rounded-lg`, no bare `rounded`. «Larger elements get larger corners.»

| Class | px | Espresso / frappe-ui use |
|---|---|---|
| `rounded-1` | 4 | checkbox box, small marks |
| `rounded-2` | 5 | chart focus box |
| `rounded-3` | 6 | `xs` buttons and inputs |
| `rounded-4` | 8 | buttons and inputs, menu and sidebar items, bordered panels |
| `rounded-5` | 10 | `lg` controls, toasts, tabs, hovered list rows |
| `rounded-6` | 12 | menus, popovers, Alert, board cards |
| `rounded-7` | 16 | dialogs |
| `rounded-8` | 20 | unused |
| `rounded-9` | 100 | unused |
| `rounded-full` | 9999 | badges, avatars, dots, switches |

Corners are concentric: an inner radius is never larger than its parent's (design.md §1.8).

**Elevation.** Six shadows: `shadow-sm`, `base`, `md`, `lg`, `xl`, `2xl` (`var(--elevation-*)`). A shadow always goes with its surface, because in the dark the surface carries the lift:

| Element | Surface | Shadow |
|---|---|---|
| Active sidebar item, active tab | `bg-surface-elevation-3` | `shadow-sm` / `shadow-base` |
| Dialog | `bg-surface-elevation-1` | `shadow-xl` |
| Menu, dropdown, popover, hover card | `bg-surface-elevation-2` | `shadow-2xl` |

- **Resting surfaces:** they take a border or a shadow, never both. Only what floats has a shadow.

**Focus.** One outline on every `:focus-visible` element (`--focus-outline-default`): keyboard focus only, never on a click. Your own buttons and links get it with no class. For an input with an error, use `focus-visible:focus-ring-red`; `-green`, `-amber`, `-blue` and `-violet` also exist. `focus-visible:outline-none` removes it; only do that if you draw another ring.

**Not in Espresso's foundations.** Spacing, density, motion, layout and icons have no foundation page. For them use the values frappe-ui's own components and recipes use, collected in design.md:
- spacing and edges: §1.5;
- density: §1.4;
- motion: §1.11;
- icons: `lucide-*` at `size-4` in controls and rows, per SKILL.md and display.md.

## 6. Where frappe-ui departs from the Figma export

`tailwind/tokens/build.js` overrules the export on purpose. These are the values to use even when a Figma frame shows otherwise.

| Figma export | frappe-ui ships | Why (build.js) |
|---|---|---|
| `radius/9` = 999px | `rounded-9` = 100px | otherwise a second pill next to `rounded-full`; ADR-0006 defines 9 as the largest real corner |
| Body text weight 100 / 400 | 420 | Espresso sets Inter's «Thin» instance with its weight axis at 420, and the export loses the axis. Black exports as 700, but is 800 |
| Line height 115% | 135% | `TEXT_LINE_HEIGHT_OVERRIDE` |
| Sizes `tiny`, `13xl`–`16xl` | dropped | not in the shipped scale |
| Custom elevation `status` | dropped | |
| Semantic colours `alert-button-{default,info,success,warning,error}` (surface and ink), `surface-alpha` `gray-2-overlay` | dropped | never used anywhere (Alert's buttons take the shared variant and theme); `gray-2-overlay` breaks the `{family}-{step}` pattern (`DROPPED_SEMANTIC_NAMES`) |
| A dark set of shadows | not shipped | Espresso 2.0's dark page uses the light elevations too; lift in the dark is the `surface-elevation-*` step |
| Colours in hex | oklch | the same colours, converted when the tokens are built |
| Named radii (`sm`, `md`, `lg`, …) | removed in 1.0 (ADR-0006) | numeric steps only (`tailwind/migrate-tokens-v2.js` rewrites old code) |

**A value from a frame that is on no scale:** take the nearest token and say so. Never an arbitrary value.

## 7. From an Espresso frame to code

| In Figma (Dev Mode, the variable or style name) | In code |
|---|---|
| A colour from the «Styles» collection's `surface` / `ink` / `outline` groups | `bg-surface-…` / `text-ink-…` / `border-outline-…`, same name and step |
| Its alpha twin | `bg-surface-alpha-…`, `border-outline-alpha-…` |
| A colour from «Colour primitives» (`gray/500`) | stop: primitives are the fixed palette. Use the semantic token the frame meant (ask the designer), unless the colour must not follow the theme |
| A radius variable `radius/N` | `rounded-N` |
| A text style | `text-<size>` with its weight suffix, or `text-p-<size>` for a paragraph style |
| An effect style (elevation) | `shadow-<step>`, plus the `surface-elevation-*` that goes with it (§5) |
| A component instance (Button, Input, Tabs, Badge…) | the frappe-ui component with the variant, size and theme the instance shows. Never the frame's layers rebuilt in `div`s |
| Spacing between layers | the Tailwind spacing step (4px grid) |

**Check the result in the browser, not the code:** render the screen and measure it against the frame, desktop and phone, light and dark. Measure edges and gaps (`getBoundingClientRect`), not by eye. Common misses:
- an element 4px off its column;
- a popover lying on the border it should clear;
- an active row the same colour as the panel under it.

## 8. Building what frappe-ui does not have

A scheduler grid, a tree with drop zones, a hover menu, a status strip: something Espresso has no component for. To make it look like it belongs:

1. **Compose from frappe-ui parts first.** For example, a floating panel is `Popover` or `HoverCard`: their `PopoverPanel` shell is already `rounded-6`, `elevation-2` and `shadow-2xl`. Its rows are `SidebarItem` or `Button variant="ghost"`. Only the arrangement is yours.
2. **Only semantic tokens**, no `dark:` variants, no raw colours (§5).
3. **Sizes from the scales**: one control height per row (28px `sm` by default), radius by size and concentric, type from the three roles, spacing on the 4px grid (§4, §5).
4. **A floating thing takes its elevation pair**:
   - check the active and hovered states against the surface they now sit on;
   - the sidebar's active row is raised white (`surface-elevation-3 shadow-sm`) on a gray sidebar;
   - on a white panel that is invisible, so there it takes the hover gray (`surface-gray-3`), with no shadow.
5. **All six states**, and error where it takes input. Keep the global focus ring.
6. **Gray chrome**; colour only for a state, always next to a word (design.md §1.7).
7. **Words that mean what they do** (§9).
8. **Measure it rendered** (§7), light and dark, desktop and phone.

## 9. Words

- **Brand voice:** frappe.io/design/voice is a brand and marketing guide. It has no rules for labels, buttons, errors or empty states. What it gives that also fits product text:
  - sentence case («This is a title»);
  - short sentences and direct speech;
  - text aligned left;
  - no piles of exclamation marks or emoji;
  - dates written «22 July 2026» rather than «22nd Jul 2026»;
  - a tone that is «friendly but not casual».
- **UI copy:** the product-text rule is principle 1, «Design is copy» (§3). How to write labels, errors and empty states is in design.md §1.12.

## 10. Sources

All opened on 23 Nov 2026.

| Source | URL | What it gave |
|---|---|---|
| Espresso Design System (Frappe) | https://frappe.io/design/espresso | what Espresso is, origin, neutral base, states, «settled once» |
| Design at Frappe | https://frappe.io/design | «Less is better», the six principles |
| Brand voice (Frappe) | https://frappe.io/design/voice | the writing rules in §9 |
| Introducing Frappe UI 1.0 (Faris Ansari) | https://frappe.io/blog/engineering/introducing-frappe-ui-1 | «Frappe UI 1.0 is Espresso 2.0 in code», tokens, dark elevation, gray first, behaviour rules |
| frappe-ui foundations | https://ui.frappe.io/docs/foundations/typography, `/colors`, `/radius`, `/shadows`, `/focus-ring` | the values in §5 |
| Espresso by Frappe (Figma Community) | https://www.figma.com/community/file/1407648399328528443/espresso-by-frappe | not readable without a login (403); cited by Frappe's page as the component file |
| frappe-ui token build | `node_modules/frappe-ui/tailwind/tokens/build.js`, `provenance.json`, `tokens.js:100-128` | the Figma collections and the overrides in §6 |

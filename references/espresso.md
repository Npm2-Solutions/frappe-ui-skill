# Espresso: Frappe's design system, the design reference behind frappe-ui

**Contents**
- [1. What Espresso is](#1-what-espresso-is)
- [2. Which wins](#2-which-wins)
- [3. Principles](#3-principles)
- [4. Espresso's own rules](#4-espressos-own-rules)
- [5. Foundations as frappe-ui classes](#5-foundations-as-frappe-ui-classes)
- [6. Where frappe-ui departs from the Figma export](#6-where-frappe-ui-departs-from-the-figma-export)
- [7. From an Espresso frame to code](#7-from-an-espresso-frame-to-code)
- [8. Building what frappe-ui does not have](#8-building-what-frappe-ui-does-not-have)
- [9. Sources](#9-sources)

What Espresso is, its foundations as frappe-ui classes, where frappe-ui departs from the Figma file, how to read a frame into code, and how to build what frappe-ui lacks so it still looks like Espresso. Composing whole screens: [design.md](design.md). Token tables: [setup-and-tokens.md](setup-and-tokens.md) §5–§9.

## 1. What Espresso is

Frappe's design system — type, colour and components, «the building blocks of every screen» of Helpdesk, CRM, Insights and the newer products. **«Frappe UI 1.0 is Espresso 2.0 in code»**: frappe-ui's tokens are exported from Espresso's Figma variables by `tailwind/tokens/build.js` (`provenance.json` records the file and a hash per export).

| What | Where |
|---|---|
| Overview and rules | https://frappe.io/design/espresso |
| Frappe's design principles | https://frappe.io/design |
| Figma file «Espresso by Frappe» | https://www.figma.com/community/file/1407648399328528443/espresso-by-frappe (needs a login) |
| Foundations as classes | https://ui.frappe.io/docs/foundations/typography, `/colors`, `/radius`, `/shadows`, `/focus-ring` |
| What renders | `node_modules/frappe-ui/tailwind/` |

Not Espresso: `github.com/frappe/design` (brand artwork), «Espresso UI» by Jacob Olenick.

## 2. Which wins

In an NPM2 product the founding rules and `docs/decisions` come first. Then: (1) **frappe-ui's code** for anything it ships — a component is used as it is, never redrawn from a frame; (2) **Espresso** for the look of a new screen, a component of your own and how the foundations combine; (3) [design.md](design.md) and its guides for what is left open. When a Figma value disagrees with the code, the code wins (§6).

## 3. Principles

frappe.io/design: **«Less is better»** — software you stop noticing after five minutes. Six principles: **design is copy** («every label and button should mean exactly what it does») · **keep it minimal** · **let the user focus** · **create hierarchy** · **guide, don't overwhelm** (one primary action; «if there's no clear winner, don't force one») · **add context, not clutter** (warnings and settings next to where they apply).

## 4. Espresso's own rules

- A neutral, monochrome base; each product brings one accent, used sparingly. **«Gray first and red only for danger»**: the primary button is gray-solid, not a brand fill.
- Three type roles: titles, body, subtext.
- Every component in every state: default, hover, focus, active, disabled, loading (plus error where it takes input).
- Spacing, shadows and radius are «settled once and reused everywhere»: a value off the scale is not Espresso.
- Dark mode is automatic: every token flips; lift in the dark comes from a lighter `surface-elevation-*` step.
- Words (frappe.io/design/voice): sentence case, short direct sentences, «friendly but not casual».
- Behaviour: a tooltip waits on the first hover, then shows at once along a toolbar; repeated edits reuse one toast.

## 5. Foundations as frappe-ui classes

**Type.** Inter Variable. Weights: regular **420**, medium 500, semibold 600, bold 700. Size and weight are one class (`text-sm-medium`, `text-lg-semibold`), which also sets the tracking.
- Text (one line, 1.35): `text-2xs` 11 · `xs` 12 · `sm` 13 · `base` 14 · `md` 15 · `lg` 16 · `xl` 17 · `2xl` 18 · `3xl` 20.
- Display: `text-4xl` 24 · `5xl` 26 · `6xl` 28 · `7xl` 32 (nothing above in an app).
- Paragraph (wraps, ~1.5): `text-p-xs` 12 · `p-sm` 13 · `p-base` 14 · `p-lg` 16 · `p-xl` 17.
- The three roles: titles `text-lg-semibold` (header), `text-2xl-semibold` (record); body `text-base` / `text-p-base`; subtext `text-sm text-ink-gray-5` (`-6` when it must be read). In a fixed-height box, `leading-tighter`.

**Colour.** `surface-*` backgrounds (`bg-`), `ink-*` text and icons (`text-`), `outline-*` borders (`border-`); steps 1–10, higher is stronger; families gray, red, orange, amber, yellow, green, teal, cyan, blue, violet, purple, pink, plus `base`, `sidebar`, `elevation-1…3`. Page `bg-surface-base`; soft fills `bg-surface-gray-2/3`; main text `text-ink-gray-8`; secondary `-5`; borders `border-outline-gray-1/2`; a status one family, tinted fill and strong ink (`bg-surface-green-2 text-ink-green-7`). Alpha: `bg-surface-alpha-gray-2` (opacity modifiers work on solid steps only). The fixed palette (`gray-50…950`) does not follow the theme: only for a colour that must not change. Contrast per step: design.md §1.2, §1.7.

**Radius** («larger elements get larger corners»; concentric):

| Class | px | Use |
|---|---|---|
| `rounded-1` / `-2` / `-3` | 4 / 5 / 6 | checkbox, marks / chart focus / `xs` controls |
| `rounded-4` | 8 | buttons, inputs, menu and sidebar items, bordered panels |
| `rounded-5` | 10 | `lg` controls, toasts, tabs, hovered list rows |
| `rounded-6` | 12 | menus, popovers, Alert, board cards |
| `rounded-7` | 16 | dialogs |
| `rounded-full` | — | badges, avatars, dots, switches (`-8`, `-9` unused) |

**Elevation.** `shadow-sm`, `base`, `md`, `lg`, `xl`, `2xl`, always with its surface: active nav or tab `bg-surface-elevation-3 shadow-sm` · dialog `elevation-1 shadow-xl` · menu, popover, hover card `elevation-2 shadow-2xl`. A resting surface takes a border or a shadow, never both.

**Focus.** One outline on every `:focus-visible` element, keyboard only. Error input: `focus-visible:focus-ring-red`. Remove it only if you draw another ring.

**Not in the foundations** (spacing, density, motion, icons): use what frappe-ui's components and recipes use — design.md §1.4, §1.5, §1.11; icons `lucide-*` at `size-4`.

## 6. Where frappe-ui departs from the Figma export

`build.js` overrules the export on purpose; use these values even when a frame shows otherwise.

| Figma export | frappe-ui ships |
|---|---|
| `radius/9` = 999px | `rounded-9` = 100px (`rounded-full` is the pill) |
| Body weight 100 / 400 | 420 (Black exports as 700, is 800) |
| Line height 115% | 135% |
| Sizes `tiny`, `13xl`–`16xl`; elevation `status`; `alert-button-*` colours | dropped |
| A dark set of shadows | not shipped: the elevation step lifts in the dark |
| Hex colours | oklch |
| Named radii (`sm`, `md`, `lg`) | numeric steps only (ADR-0006) |

A value on no scale: take the nearest token and say so; never an arbitrary value.

## 7. From an Espresso frame to code

| In Figma (Dev Mode) | In code |
|---|---|
| A `surface` / `ink` / `outline` style | `bg-surface-…` / `text-ink-…` / `border-outline-…`, same step |
| A «Colour primitives» value (`gray/500`) | stop: ask which semantic token the frame meant |
| `radius/N` | `rounded-N` |
| A text style | `text-<size>` with its weight suffix, or `text-p-<size>` |
| An effect style | `shadow-<step>` plus its `surface-elevation-*` |
| A component instance | the frappe-ui component with that variant, size and theme — never its layers in `div`s |
| Spacing | the Tailwind step (4px grid) |

Check it rendered, desktop and phone, light and dark; measure edges and gaps with `getBoundingClientRect`, not by eye (an element 4px off its column, an active row the colour of the panel under it).

## 8. Building what frappe-ui does not have

1. Compose from frappe-ui parts first: a floating panel is `Popover` or `HoverCard` (already `rounded-6`, `elevation-2`, `shadow-2xl`); rows are `SidebarItem` or ghost `Button`s.
2. Only semantic tokens; no `dark:`, no raw colours.
3. Sizes from the scales: one control height per row, radius by size, type from the three roles, the 4px grid.
4. A floating thing takes its elevation pair, and its states must read on the new surface: the sidebar's raised active row (`elevation-3 shadow-sm`) vanishes on a white panel, so there it takes the hover gray (`surface-gray-3`).
5. All six states, error where it takes input; keep the focus ring.
6. Gray chrome; colour only for meaning, next to a word.
7. Measure it rendered (§7).

## 9. Sources

The pages in §1, frappe.io/design/voice, and `tailwind/tokens/build.js` with `provenance.json`.

# frappe-ui-screens — an Agent Skill for building app screens with frappe-ui

An Agent Skill ([what skills are](https://github.com/anthropics/skills)) that teaches a coding agent (Claude Code, or any tool that loads `SKILL.md` skills) to build and review Vue screens with [frappe-ui](https://github.com/frappe/frappe-ui) **1.3.0** — lists, record pages, forms, dialogs, shells and sidebars, tabs, trees, menus, toasts, charts, editors — and to fetch Frappe data with `useCall`, `useList`, `useDoc`, `useDoctype` and `useNewDoc`.

frappe-ui mistakes usually fail silently: a class that produces no CSS, a slot that is never drawn, a `useCall` that returns `null` with no error. Everything here was read from frappe-ui's own source, and every gotcha cites the file and line, so the agent can check it instead of guessing.

It also holds the founding rules of every NPM2 product and the screen kit (`@/kit`) of [NPM2's boilerplate](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate), where the skill is kept and from where it is copied here: the kit's paths, documents and live pages named in the references are in that repository.

## What is inside

| Path | Holds |
|---|---|
| `SKILL.md` | What to read for what you are doing (one table, no modes), how to build a screen, the founding rules of NPM2 products in one line each with their tier (Must, House style, Guidance), the questions to ask on the kit, frappe-ui in brief and the most dangerous silent failures |
| `references/gotchas.md` | Every silent failure of frappe-ui (symptom, cause, fix), the words it writes in English, tooling, what changed in 1.3.0 and 1.2.0, the slot scanner |
| `references/founding-rules.md` | The founding rules in full: each with its tier, its why, and the test that guards it |
| `references/app-structure.md` | The decided structure of a business app: do what is asked, the product plan, what a first version holds, the layers (what the core gives, the optional modules), the fixed shell, a menu section per module, what gets a menu entry, Settings and who decides, Home, an object's main screen by its shape |
| `references/known-parts.md` | A product is a mix of parts: first what it already has, then twelve known parts (files, sales pipeline, requests, projects, field work, equipment, stock, quotes and invoices, people, quality, time sheets, bookings), each one's main screen, day one, menu, settings and what waits; the rest designed from the object's shape |
| `references/page-types.md` | The closed list of page types (list report, worklist, object page, overview, settings, guided task, quick create, planner), each with use when / not when and its kit piece, and the four places for actions |
| `references/kit-map.md` | Every piece of the boilerplate's kit (`@/kit`) by what the person is doing: when it fits, when not, where to see it live — read before building (founding rule 31) |
| `references/kit-lists.md`, `kit-collection.md`, `kit-record.md`, `kit-forms.md`, `kit-display.md`, `kit-domain.md` | The kit in depth: every piece with its own section — props, slots, events, modes, states, the phone, the keyboard, the guards, the gotchas — written from the kit's code |
| `references/settings.md`, `guides.md`, `modules.md`, `print.md`, `brand.md`, `domain.md` | NPM2's recipes for its products on `npm2_core`: settings (founding rule 28), first steps and guides (29), modules and coexistence (26, 27), the paper of a product, the two brands, the shared domain and the companies. Their paths are those of [NPM2's boilerplate](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate), whose own copy of this skill adds the screen kit (`@/kit`) |
| `references/inputs.md`, `display.md`, `overlays.md`, `navigation.md`, `list.md` | Per component, what frappe-ui's own docs do not say: the silent failures, surprising defaults, option shapes and NPM2's rules, with `file:line`. The API itself (props, slots, events) is in the package's `<Name>.api.md` and `<Name>.md`, read at the installed version |
| `references/data.md` | The v2 data composables, the frozen v1 resources, caching, errors, dates |
| `references/setup-and-tokens.md` | Package entries, Vite plugins, the Tailwind preset and every semantic token, dark mode; Vitest, vue-tsc, Prettier and symlinked-app traps; Frappe v16's `@framework/ui` |
| `references/charts.md`, `editors.md` | `frappe-ui/charts`, `frappe-ui/editor`, `frappe-ui/code-editor`, `frappe-ui/experimental` |
| `references/recipes.md` + `assets/recipes/` | frappe-ui's eight full recipe screens (mail, tickets, deals, accounting, files, tasks, discussions, compose), desktop and mobile, with screenshots |
| `references/espresso.md` | Espresso, Frappe's design system and the design reference above frappe-ui: what it is, which wins, Frappe's principles, foundations as classes, where frappe-ui departs from the Figma file, from a frame to code, building what frappe-ui does not have |
| `references/design.md` | Design guidance for app screens in frappe-ui's tokens and components: principles, the shape of each screen type, a review checklist, what not to do, the sources |
| `evals/` | Test cases in the layout `claude plugin eval` reads: a request, what a good result looks like, and checks on the produced code |
| `scripts/slotscan.cjs` | Scans a whole Vue app for slot content that is never drawn |

## Install

Personal (every project):

```bash
git clone https://github.com/Npm2-Solutions/frappe-ui-skill ~/.claude/skills/frappe-ui-screens
```

One project only: clone it into `.claude/skills/frappe-ui-screens` inside the project.

The agent loads it when a task touches a frappe-ui screen; you can also ask for it by name.

## How it relates to frappe-ui's own skill

frappe-ui keeps a short skill of its own in its repo (`skills/frappe-ui`: `SKILL.md`, `CORE.md` with the core rules, `DATA.md`, `SETUP.md`, plus evals). It is not in the npm package: take it from the repo at the tag you run (`git clone --depth 1 --branch v1.3.0 https://github.com/frappe/frappe-ui` and copy `skills/frappe-ui`). In 1.2.0 it changed only one line (the v0 `TextEditor` is gone), in 1.3.0 one line again (the date pickers' `week-start`). This one goes further — every component's API read from source, the gotchas, the recipes walked through, design rules for app screens, what changed in 1.2.0 and in 1.3.0, the tooling traps of a real Frappe v16 app — and cites frappe-ui's skill where it agrees. It has a different name (`frappe-ui-screens`), so both can be installed side by side.

## Version

Written against frappe-ui **1.3.0** (updated from 1.2.0: «Changed in 1.3.0» in `references/gotchas.md` lists what moved; «Changed in 1.2.0», kept below it, what moved from 1.1.0). Later versions may change props, slots and line numbers: where this skill and the installed code disagree, the code wins.

## Licence and credits

MIT — see [LICENSE](LICENSE). frappe-ui is © Frappe Technologies Pvt. Ltd. (MIT); the recipe screenshots show its screens. taste-skill is © Leonxlnx (MIT). The other design guides are paraphrased with attribution. Details in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

Not affiliated with or endorsed by Frappe Technologies.

Issues and pull requests are welcome.

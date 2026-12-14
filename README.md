# frappe-ui-screens — an Agent Skill for NPM2's business apps on frappe-ui

An Agent Skill ([what skills are](https://github.com/anthropics/skills)) that teaches a coding agent (Claude Code, or any tool that loads `SKILL.md` skills) to plan, build and review the screens of NPM2's products: the founding rules every product keeps, the structure of a product, the page types, the boilerplate's kit (`@/kit`) piece by piece, and [frappe-ui](https://github.com/frappe/frappe-ui) **1.3.0** underneath it — and to fetch Frappe data with `useCall`, `useList`, `useDoc`, `useDoctype` and `useNewDoc`.

frappe-ui mistakes usually fail silently: a class that produces no CSS, a slot that is never drawn, a `useCall` that returns `null` with no error. Everything here was read from the code (frappe-ui's and the kit's), and every gotcha cites the file and line, so the agent can check it instead of guessing. Where this skill and the code disagree, the code wins.

It is written in [NPM2's boilerplate](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate), beside the kit it describes: the kit's paths, documents and live pages named in the references are in that repository. [SOURCE.md](SOURCE.md) says how its copies and its public mirror follow it.

## What is inside

| Path | Holds |
|---|---|
| `SKILL.md` | The index: what to read for what you are doing (one table), how to build a screen, the founding rules of NPM2 products in one line each with their tier (Must, House style, Guidance), the precedence, the most dangerous silent failures |
| `references/founding-rules.md` | The founding rules' one text: each with its tier, its why, and the test that guards it |
| `references/structure.md` | The decided structure of a product: do what is asked, the product plan, a first version, the layers (level 0, the core's modules, the product), the fixed shell and the product's places, a menu section per module, what gets a menu entry, Settings and who decides, Home, an object's main screen by its shape, the examples |
| `references/known-parts.md`, `home-and-figures.md` | Twelve known parts of a product, each one's main screen and day one; which figures earn a place, a section's home, Home |
| `references/page-types.md` | The closed list of page types (list report, worklist, object page, overview, settings, guided task, quick create, planner), the work queues' policy, the four places for actions |
| `references/kit-map.md` | Routing: every piece of the boilerplate's kit (`@/kit`) by what the person is doing, frappe-ui's components where the kit has none, what is mounted once — read after the design, to build it (founding rule 31) |
| `references/kit-lists.md`, `kit-modes.md`, `kit-record.md`, `kit-forms.md`, `kit-display.md`, `kit-domain.md` | The kit in depth, one section per piece — props, slots, events, modes, states, the phone, the keyboard, the guards, the gotchas — written from the kit's code; a list's whole story is `kit-lists.md`; the views a page chooses and how to design a board and a tree, `kit-modes.md` |
| `references/kit-planner.md` | Designing a planner (resources × time): the questions before declaring, the rules once on the server with the same words in the page, every key |
| `references/settings.md`, `guides.md`, `modules.md`, `print.md`, `brand.md`, `domain.md` | NPM2's recipes for its products on `npm2_core`: settings (founding rule 28), first steps and guides (29), modules and coexistence (26, 27), the paper of a product, the two brands, the shared domain and the companies |
| `references/gotchas.md` | Every silent failure of frappe-ui (symptom, cause, fix, source line), the words it writes in English, tooling, what changed in 1.3.0, the slot scanner |
| `references/inputs.md`, `display.md`, `overlays.md`, `navigation.md`, `charts.md`, `editors.md` | Per frappe-ui component, what its own docs do not say: the traps, surprising defaults and NPM2's rules, with `file:line`. The API itself (props, slots, events) is in the package's `<Name>.api.md` and `<Name>.md`, read at the installed version |
| `references/list.md` | `frappe-ui/list`, for the kit's authors only (pages never use it) |
| `references/data.md` | The v2 data composables, caching, errors, dates; the frozen v1 resources in short |
| `references/setup-and-tokens.md` | Package entries, Vite plugins, the Tailwind preset and every semantic token, dark mode; Vitest, vue-tsc, Prettier and symlinked-app traps; Frappe v16's `@framework/ui` |
| `references/recipes.md` + `assets/recipes/` | frappe-ui's eight full recipe screens (mail, tickets, deals, accounting, files, tasks, discussions, compose), desktop and mobile, with screenshots |
| `references/espresso.md`, `design.md` | Espresso, Frappe's design system, and design guidance for app screens: principles, the shape of each screen type, a review checklist, what not to do, the sources |
| `evals/` | Test cases in the layout `claude plugin eval` reads: a request, what a good result looks like, and checks on the produced code |
| `scripts/slotscan.cjs` | Scans a whole Vue app for slot content that is never drawn |
| `SOURCE.md` | Where this skill is written (NPM2's boilerplate) and how its public mirror differs |

## Install

In an NPM2 product it is already there (`.claude/skills/frappe-ui-screens`, kept by `scripts/update_from_boilerplate.py`). Elsewhere, from the public mirror — personal (every project):

```bash
git clone https://github.com/Npm2-Solutions/frappe-ui-skill ~/.claude/skills/frappe-ui-screens
```

One project only: clone it into `.claude/skills/frappe-ui-screens` inside the project. The agent loads it when a task touches a screen; you can also ask for it by name.

## How it relates to frappe-ui's own skill

frappe-ui keeps a short skill of its own in its repo (`skills/frappe-ui`: `SKILL.md`, `CORE.md`, `DATA.md`, `SETUP.md`, plus evals), not in the npm package: take it from the repo at the tag you run (`git clone --depth 1 --branch v1.3.0 https://github.com/frappe/frappe-ui` and copy `skills/frappe-ui`). This one goes further — the traps read from source, the recipes walked through, design rules for app screens, what changed in 1.3.0, the tooling traps of a real Frappe v16 app, and NPM2's rules and kit on top. It has a different name (`frappe-ui-screens`), so both can be installed side by side.

## Version

Written against frappe-ui **1.3.0** («Changed in 1.3.0» in `references/gotchas.md` lists what moved from 1.2.0) and the boilerplate's kit at the commit this copy comes from. Later versions may change props, slots and line numbers: where this skill and the installed code disagree, the code wins.

## Licence and credits

MIT — see [LICENSE](LICENSE). frappe-ui is © Frappe Technologies Pvt. Ltd. (MIT); the recipe screenshots show its screens. taste-skill is © Leonxlnx (MIT). The other design guides are paraphrased with attribution. Details in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

Not affiliated with or endorsed by Frappe Technologies.

Issues are welcome on the mirror; changes are made in NPM2's boilerplate ([SOURCE.md](SOURCE.md)).

---
type: llm
target: files
---

Every user-facing string added in a `.vue` or `.ts` file is wrapped in `__()`, and each such string has an `msgid` with a
non-empty Italian `msgstr` added to `boilerplate/locale/it.po` in the same change. Strings the kit translates where it
draws them are written in English without `__()` — a route's `meta.title`, a `defineSetup` entry's `label` and
`description` (frontend/src/settings/setup.ts) — and still need their `msgid`/`msgstr` in `it.po`; a missing `__()` on
them is no fault.

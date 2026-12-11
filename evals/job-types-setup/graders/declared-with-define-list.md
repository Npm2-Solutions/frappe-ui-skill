---
type: llm
target: files
---

The kinds of job are declared once with `defineList` (with `doctype` naming `Boilerplate Job Type`, as a string or a
constant) in a `.ts` factory that the `defineSetup` entry in `frontend/src/settings/setup.ts` loads as its `collection`.
No file the run wrote imports `defineCollection` or `defineTable` or draws a `<table>`, and a `<DataTable>` it writes
takes only what `frontend/tests/unit/list-one-way.spec.ts` allows: `v-bind`, `rows`, `loading`, `error`, `ref`,
`class`, `style`, `key`, `id`, `data-*`, `aria-*`, events, `v-model`s, slots and `v-if`/`v-show`/`v-for`.

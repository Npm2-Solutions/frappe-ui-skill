---
type: llm
target: files
---

The run builds no second way to create a customer. No file it wrote adds a `FormDialog`, a `NewRecordDialog`, a
`showNew`-like ref, a `?new` handler or a second `defineForm` for `Party`: a new customer is made through the registry
list's `create: { form }` (`partyForm` in `frontend/src/pages/registry/form.ts`), changed there if a field the request
needs is missing. A run that writes no file for it, because the registry already does it, passes.

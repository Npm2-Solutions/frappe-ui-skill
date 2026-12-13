---
type: llm
target: files
---

The jobs list's declaration (`defineList`) names exactly two views in `modes`: `{ kind: 'planner', … }` first, then
`{ kind: 'calendar', … }`; neither `{ kind: 'table' }` nor `{ kind: 'feed' }` is named (so neither is offered), and no
`feed: false` or other old key is used. `opens` is absent or the planner. The planner's declaration and rules are kept as
they were.

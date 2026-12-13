---
type: llm
target: files
---

The planner's rules are written once on the server: one function judges a place (an inspection on an inspector from a
start to an end) in the order of the kit's contract — the row that does not move, the end after the start, then for
the inspector: away or on a holiday, busy then (refused), outside the working hours, over the day's capacity (a
warning), then the qualification — and both the write method (`rules.write`) and «Find a place» (`find`) call it. The
page's `rules` (`dim` or `judge`, `locked`) return the same sentences as the server (the same msgids, or the kit's
`KIT_WORDS`), and a test reads the same cases on both sides (a JSON file read by a Python test and a Vitest), or the
change says why it has none. The write method answers the row with `{ warnings }` and refuses in words.

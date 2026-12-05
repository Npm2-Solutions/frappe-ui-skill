---
type: llm
target: files
---

Every user-facing string added in a `.vue` or `.ts` file is wrapped in `__()`, and each such string has an `msgid` with a
non-empty Italian `msgstr` added to `boilerplate/locale/it.po` in the same change.

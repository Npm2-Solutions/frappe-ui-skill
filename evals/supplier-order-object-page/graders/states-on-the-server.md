---
type: llm
target: files
---

The record page declares its states and moves on the server: a whitelisted Python method decorated with
`@require_capability(...)` checks the allowed moves and writes the status; the page only calls it (no `status` written
by the page through `setValue`, `useRecordEdit` or a draft). The status field is read-only in the DocType.

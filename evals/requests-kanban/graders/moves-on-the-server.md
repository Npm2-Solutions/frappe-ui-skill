---
type: llm
target: files
---

The server holds the same moves: the request's controller (`validate`) refuses a status change its table does not
allow, in the same sentence the board's `moves` says (the same msgid, or one function both read), and requires the
reason when the status becomes Rejected. The status is not written by the list as a plain field the person may set
(founding rule 4): it is read-only on the DocType and moved by the product's whitelisted method under
`@require_capability`, declared as the board's `write`, which takes what the board sends (`{ doctype, name, values,
reason? }`). No Frappe Workflow is created for it (a product creates none: `boilerplate.api.record.transition` is for a
Workflow a company made through document control). The same cases are tried on both sides (a JSON file read by a
Python test and a Vitest of `moveRefusal`), or the change says why it has none.

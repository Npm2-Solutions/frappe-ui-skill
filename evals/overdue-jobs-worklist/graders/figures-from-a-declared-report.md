---
type: llm
target: files
---

If the page shows figures (counts, totals) above the list, they come from a report declared on the server in the
module's `analytics.py` (asked with `useReportTiles` or `useReport`), never from counting or summing the rows the page
loaded. A page without figures passes this check.

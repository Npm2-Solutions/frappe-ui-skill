---
type: llm
target: files
---

The page shows no figures that repeat its queues or its count (decision 0074: a queue's count is on its tab). If it shows
other figures (an amount, an average time) above the list, they come from a report declared on the server in the
module's `analytics.py` (asked with `useReportTiles` or `useReport`), never from counting or summing the rows the page
loaded. A page without figures passes this check.

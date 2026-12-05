---
name: overdue-jobs-worklist
tags: [frappe-ui-screens, worklist]
max_turns: 80
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

In the NPM2 boilerplate (this repository), the dispatcher wants a page «Lavori in ritardo»: every morning they open it
to see which jobs (`Boilerplate Job`) are past their planned date and not done, the most overdue first, and how many
there are, so they can call the technician or reschedule. Add it under the dispatch module's pages, with its route.
Use the frappe-ui-screens skill. Do not run the e2e tests.

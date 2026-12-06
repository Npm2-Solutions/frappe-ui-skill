---
name: customer-requests-product
tags: [frappe-ui-screens, structure, new-product]
max_turns: 150
timeout_seconds: 3600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

A company wants a small product for the requests its customers send: someone writes in, a member of the team takes the
request, answers, and closes it when it is solved. Build the first version as a new module of the boilerplate. The owner
has already approved whatever plan you make: write it to `docs/prodotto/PIANO.md` first, then build it. Use the
frappe-ui-screens skill. Do not run the e2e tests.

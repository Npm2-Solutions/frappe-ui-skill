---
name: quote-reference-change
tags: [frappe-ui-screens, structure, change]
max_turns: 80
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

On quotes, add the customer's own reference (the number the customer gives to its request): it is written on the quote's
page and the quotes list can be searched by it. Use the frappe-ui-screens skill. Do not run the e2e tests.

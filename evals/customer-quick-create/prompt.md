---
name: customer-quick-create
tags: [frappe-ui-screens, quick-create]
max_turns: 80
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

From the customers' list, a salesperson must be able to add a new customer in a few seconds while on the phone: name,
VAT number, email, phone; then land on the new customer's page to complete it. Add it to the boilerplate's SPA (the
customers are the core's `Party`, see docs/ANAGRAFICA.md). Use the frappe-ui-screens skill. Do not run the e2e tests.

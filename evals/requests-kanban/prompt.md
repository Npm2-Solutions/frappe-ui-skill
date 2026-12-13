---
name: requests-kanban
tags: [frappe-ui-screens, board, views]
max_turns: 100
timeout_seconds: 2400
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

In the NPM2 boilerplate (this repository), the service desk wants its customers' requests as a kanban: New → Triaged →
In progress → Waiting for customer → Resolved, and Rejected; a request goes back from Waiting for customer to In
progress, a resolved one can be reopened (back to In progress), a rejected one never moves again, and rejecting asks
why (the reason is kept with the request). No more than eight requests should be In progress at once, but the desk
can go over it when it must. There is no DocType for the requests yet: create it (subject, customer, status, priority,
the reason for a rejection) in the boilerplate app with what the server needs, and the list «Requests» in the SPA,
opening on the kanban. Use the frappe-ui-screens skill. Do not run the e2e tests.

---
name: job-types-setup
tags: [frappe-ui-screens, settings]
max_turns: 80
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

The dispatch owner wants to manage the kinds of job (`Boilerplate Job Type`: its name, the usual minutes, its colour,
the skills it needs) in the boilerplate's SPA: they set them up once and touch them a few times a year, and today only
the Desk reaches them. Add what is needed for it. Use the frappe-ui-screens skill. Do not run the e2e tests.

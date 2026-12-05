---
name: units-of-measure-settings
tags: [frappe-ui-screens, settings]
max_turns: 80
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

The owner wants to manage the units of measure the products use (code, name, how many decimals, whether it is still
in use): they set them up once and touch them a few times a year. Add the screen for it to the boilerplate's SPA, over
the core's `Unit of Measure` DocType. Use the frappe-ui-screens skill. Do not run the e2e tests.

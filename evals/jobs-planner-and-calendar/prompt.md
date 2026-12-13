---
name: jobs-planner-and-calendar
tags: [frappe-ui-screens, views, change]
max_turns: 60
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

In the NPM2 boilerplate (this repository), the dispatchers want the list of jobs (the dispatch example) to show only
two views: the planner and the calendar, the planner first and opening first. They never use the plain list there.
Use the frappe-ui-screens skill. Do not run the e2e tests.

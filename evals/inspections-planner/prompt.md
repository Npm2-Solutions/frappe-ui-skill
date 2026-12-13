---
name: inspections-planner
tags: [frappe-ui-screens, planner, views]
max_turns: 120
timeout_seconds: 2400
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

In the NPM2 boilerplate (this repository), the calibration lab plans the inspections of its customers' instruments on
its inspectors. An inspection lasts one to four hours; an inspector needs the qualification the instrument asks for;
nobody is planned while away or on a public holiday; two inspections at once on one inspector are refused; more than
seven hours in a day only warns; an inspection done no longer moves. The planner wants to see the inspections still
without an inspector, drag them onto someone's day, and ask the app to «Find a place». There is no DocType for the
inspections yet: create it (instrument, inspector, start, end, minutes, status, due by) in the boilerplate app with its
server methods, and the list «Inspections» in the SPA, opening on the planner. Use the frappe-ui-screens skill. Do not
run the e2e tests.

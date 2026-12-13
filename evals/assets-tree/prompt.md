---
name: assets-tree
tags: [frappe-ui-screens, tree, views]
max_turns: 100
timeout_seconds: 2400
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

In the NPM2 boilerplate (this repository), the maintenance team keeps its customers' plants as a tree: a site holds
areas, an area holds machines, a machine holds components, and nothing goes deeper than that. An area that has been
decommissioned takes nothing new; a machine under maintenance does not move; moving a machine asks why, and the answer
stays with it. A plant can have thousands of assets. There is no DocType for the assets yet: create it (name, kind,
parent, status) in the boilerplate app with what the server needs, and the list «Assets» in the SPA, opening on the
tree. Use the frappe-ui-screens skill. Do not run the e2e tests.

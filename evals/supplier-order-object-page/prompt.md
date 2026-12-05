---
name: supplier-order-object-page
tags: [frappe-ui-screens, object-page]
max_turns: 80
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

We need a page for one supplier order (an order we send to a supplier: supplier, expected delivery date, lines with item,
quantity, price; statuses Draft → Sent → Confirmed → Received, or Cancelled with a reason). Build the record page the
buyer uses to write the lines while it is a draft, send it, and follow it until the goods arrive. There is no DocType
yet: create it (with its child table for the lines) in the boilerplate app, and the page in the SPA. Use the
frappe-ui-screens skill. Do not run the e2e tests.

# Known parts of a business app

Paths, pieces, live pages and decisions are NPM2's boilerplate's ([npm2-frappe-boilerplate](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate)).

**Contents**
- [A product is a mix of parts](#a-product-is-a-mix-of-parts)
- [Files and documents](#files-and-documents)
- [Sales pipeline](#sales-pipeline)
- [Requests and tickets](#requests-and-tickets)
- [Projects and tasks](#projects-and-tasks)
- [Field work and dispatch](#field-work-and-dispatch)
- [Equipment, maintenance and calibration](#equipment-maintenance-and-calibration)
- [Stock](#stock)
- [Quotes, orders, invoices](#quotes-orders-invoices)
- [People, leave, training](#people-leave-training)
- [Quality: non-conformities and actions](#quality-non-conformities-and-actions)
- [Time sheets](#time-sheets)
- [Bookings](#bookings)

## A product is a mix of parts

A product is not one kind of app. It is almost always a mix: the documents of the company, some planning of jobs, a
register of equipment with its due dates, and work of its own that looks like nothing here. Never sort the product
into one of these parts, and never stretch a request until it fits one.

Read the request as the things people do, and for each one ask, in this order:

1. **Does the product already have it?** Documents, Registry and Reports are in every product (the core's, the Company
   block); an optional module may hold it (Qualifications: courses, certificates, required courses, the Expiry
   calendar — `--with qualifications`; Safety: fitness for the job — `--with safety`); a module of the product may
   already hold it. Use it; never build a second one.
2. **Is it one of the parts below?** Then its **main screen** is the starting point, and its **day one** says what that
   part needs to be usable — take only the items the request needs, the others go in the closing list. Its **settings**
   go in Settings › its module. Its **not v1** stays out.
3. **Neither?** Design it from [structure.md](structure.md#an-objects-main-screen-from-its-shape): the main screen from the object's shape, a list
   otherwise.

A part below is a ceiling, not a checklist: nothing is added because the part «usually has it». The menu line says the
entries a part brings, in the section of the module that holds it; two parts may share one module. What a part says is
what to build, not how it looks: the look is the kit's and the founding rules'.

## Files and documents

- **Main screen**: a file browser — the folder tree beside, a breadcrumb, folders and files in a list or grid, a preview
  beside or full screen (`FolderBrowser`, `FolderTree`, `Lightbox`). Not a list with a folder column.
- **Day one**: upload (also by dragging, also a folder), new folder, rename, move, preview, share with people or roles,
  search, trash with restore.
- **Menu**: Documents (with My files inside it). Recent and starred are filters of the browser, not entries.
- **Settings**: document kinds, the folders a company starts with.
- **Not v1**: editing in the browser, approval routes, retention rules, version compare.

## Sales pipeline

- **Main screen**: deals on a board by stage (`BoardMode`), the table beside; the deal's page with its activity
  (`ActivityTimeline`).
- **Day one**: a deal from a contact, stage moves by dragging, won / lost with a reason, the next activity with its date and
  «overdue», notes, owner filter.
- **Menu**: Deals, Contacts (the core's Registry, filtered), Activities.
- **Settings**: stages, lost reasons, sources.
- **Not v1**: forecasting, e-mail sync, lead scoring, web forms.

## Requests and tickets

- **Main screen**: an inbox with a reading pane (`SplitView`): the list on the left (`CollectionPage`; its work queues —
  mine, unassigned — only if the work asks for them, [page-types.md › Worklist](page-types.md#worklist); the resolved ones
  in the archive), the request's conversation and its facts on the right (`ActivityTimeline`, `CommentComposer`).
- **Day one**: a request by e-mail or by hand, status and priority, assign to a person or team, reply vs internal note,
  canned replies, «mine» and «unassigned».
- **Menu**: Requests.
- **Settings**: teams, canned replies, categories.
- **Not v1**: SLA timers (unless contractual), a knowledge base, satisfaction surveys, chat channels.

## Projects and tasks

- **Main screen**: tasks as a list grouped by status or a board (`BoardMode`), «my tasks» first; a project's page with its
  tasks.
- **Day one**: quick add, status, assignee and due date, comments with mentions, filters.
- **Menu**: My tasks, Projects.
- **Settings**: statuses, labels.
- **Not v1**: Gantt with dependencies, sprints, automations, estimates.

## Field work and dispatch

- **Main screen**: the jobs list opening on its Planner (`planner`: people over hours, the unplanned jobs in its queue,
  the rules on the server; [kit-planner.md](kit-planner.md)); on the phone, the technician's own day and the job's page.
- **Day one**: a job for a customer's site, plan and assign by dragging, the phone's job page with notes, photos and the
  customer's signature, done.
- **Menu**: the jobs (one entry: the list that opens on its Planner), Resources.
- **Settings**: job types, skills, working hours.
- **Not v1**: route optimisation, customer self-booking, invoicing from the field.

## Equipment, maintenance and calibration

- **Main screen**: the register of equipment (list or tree by location) and what is due: overdue and expiring first
  (`ValidityBars`; a calibration is an evidence of the product with the equipment as its subject, in the Expiry
  calendar of the Qualifications module).
- **Day one**: an item with its code and QR, its certificates attached, the next due date computed on the server, a work
  order from request to done, the history on the item's page.
- **Menu**: Equipment, Work orders.
- **Settings**: categories, locations, maintenance plans and checklists.
- **Not v1**: meter-based plans, spare parts stock, downtime analysis.

## Stock

- **Main screen**: items with quantity per location; the item's page with its moves.
- **Day one**: an item with its barcode, receive, issue, move with a reason, the ledger of moves, low-stock list, a count
  and its adjustment, scanning with the phone camera (`QrScanner`).
- **Menu**: Items, Moves, Counts.
- **Settings**: locations, units (the core's), categories, minimum quantities.
- **Not v1**: pick-pack-ship routes, lots and serials, valuation, automatic reordering.

## Quotes, orders, invoices

- **Main screen**: a list of documents with their status; the document's page with its lines and totals
  (`DataTable :lines`, its totals declared in `defineLines`), the act that moves it on in the header, its PDF (print, decision 0032).
- **Day one**: from a customer, lines with tax and totals, the paper with the company's letterhead, send by e-mail (status
  Sent), accept and turn into the next document, duplicate.
- **Menu**: Quotes (or Orders, Invoices), Catalogue.
- **Settings**: tax rates, payment terms, price books, units (the core's trade set-up), numbering.
- **Not v1**: online acceptance or payment, optional lines, multi-currency.

## People, leave, training

- **Main screen**: the people of the company (the core's Registry and staff profiles) as cards or a list; a person's page
  with tabs.
- **Day one**: profile, a leave request and its approval, the team's leave calendar (`CalendarMode`). Courses,
  certificates and required courses are the core's Qualifications module (`--with qualifications`), fitness for the
  job is Safety's (`npm2_safety`, `--with safety`): ask for them, never rebuild them. A trade's own qualifications
  (welders, NDT operators, internal authorisations) are a world of the product's own ([modules.md](modules.md) §8).
- **Menu**: People, Leave; with Qualifications, its section holds the Expiry calendar.
- **Settings**: leave types, departments (`defineSetup`); the courses are the Qualifications' (Settings › Training).
- **Not v1**: accruals, appraisals, recruiting, payroll.

## Quality: non-conformities and actions

- **Main screen**: non-conformities on a board by stage (new, analysis, action, closed); the record's page with its actions
  and its sign-off (`RecordSignatures`, `Timeline` for the steps).
- **Day one**: report one from the phone with a photo, severity, stages whose moves the server allows by role, actions with
  owner and due date, a sign-off that cannot be edited afterwards, overdue actions on Home.
- **Menu**: Non-conformities, Actions, Audits.
- **Settings**: categories, severities, checklists.
- **Not v1**: statistical control, automatic control points, regulated e-signature.

## Time sheets

- **Main screen**: the week as a matrix — a row per project or task, a column per day, totals on both edges (`matrix` mode).
- **Day one**: add a row, copy last week's rows, totals, submit the week, approve or send back (the week is then locked),
  hours by project and person in Reports.
- **Menu**: Time sheets, Approvals (for who approves).
- **Settings**: projects and tasks, billable or not.
- **Not v1**: timers, rates and invoicing, budgets.

## Bookings

- **Main screen**: the bookings on a calendar by day or week (`CalendarMode`), the next ones as a list.
- **Day one**: types with their duration, weekly availability, slots that exclude conflicts, confirmation and reminder,
  cancel or move.
- **Menu**: Bookings.
- **Settings**: booking types, buffers, opening hours, holidays.
- **Not v1**: public booking page with payment, round-robin among staff, external calendar sync.

# Evaluations of this skill

One folder per case, in the layout `claude plugin eval` reads: `prompt.md` (the request, with run settings in its
front matter), `case.yaml` (the schema version, the name, the repository to work in, and what a good result looks like
as comments), `graders/*.md` (one check each: `regex` over the files the run wrote, or `llm` with a short rubric).

They are not run on every change: run them before and after a large change to the skill, from the repository root:

    claude plugin eval .claude/skills/frappe-ui-screens --runs 1

Cases: a worklist of overdue jobs, an object page for a supplier order with lines, the kinds of job as set-up data in
Settings, a quick create for a customer (the registry's list already has it: level 0 first, no second window); and two of the app's structure (decision 0062): a new product for customer
requests (plan first, the part's main screen, nothing beyond day one) and a small change to quotes (only what is asked);
and four of the views (decision 0077): a planner designed for a lab's inspections (the rules once on the server, the
same words in the page), a kanban of requests with its moves, a reason and a limit, a tree of assets with what holds
what and its depth, and the jobs list reduced to a planner and a calendar, the planner first.

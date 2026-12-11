**Where this skill is written.** In NPM2's boilerplate (https://github.com/Npm2-Solutions/npm2-frappe-boilerplate) this
folder is the upstream (AGENTS.md rule 13): the skill is changed here, in the same commit as the kit, the guards and the
decisions it describes, and its guards (`frontend/tests/unit/skill-kit-map.spec.ts`, `skill-shape.spec.ts`,
`skill-rules.spec.ts`) keep it true to the code. In a product made from the boilerplate it is a copy that arrives with
`scripts/update_from_boilerplate.py`; in an app made another way, with `scripts/sync_skill.py`, which also writes a
`SOURCE` file there with the commit it copied (docs/PRODOTTI.md). There it is changed only through the boilerplate: a
product's own rules go in a skill of its own.

**The mirror.** https://github.com/Npm2-Solutions/frappe-ui-skill is a public copy published from here, for agents
outside NPM2's repositories; nothing is written there first (a fix found there is made here and published again). It
differs by design, and only in this: the boilerplate's paths (`frontend/src/kit/…`, `frontend/tests/unit/…`, `<app>/…`,
`docs/…`), its live pages (`/kit/…`) and «this boilerplate» read «in NPM2's boilerplate»; the relative links that leave
the skill (`../../../docs/decisions/…`) are links to the boilerplate's repository at `main`; its `SKILL.md` has a
paragraph «Where the kit lives»; the guards stay here. Everything else is the same text.

# The review mode: a product read against every rule

**Contents**
- [What the review is](#what-the-review-is)
- [The sources of the rules](#the-sources-of-the-rules)
- [The scope and the map](#the-scope-and-the-map)
- [Reading, area by area](#reading-area-by-area)
- [Judging a finding](#judging-a-finding)
- [Severity](#severity)
- [Screens](#screens)
- [The report](#the-report)
- [A whole product: many readers](#a-whole-product-many-readers)

NPM2: «voglio proprio che controlli il codice e capisca se segue proprio le regole che noi abbiamo detto che deve seguire
il prodotto, in tutto e per tutto» ([decision 0108](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0108-la-revisione-del-prodotto.md)). This
page is the method; [review-checks.md](review-checks.md) is the catalogue of what to look for.

## What the review is

**A reading of the code, not a run of the tests.** The guards fail on the shapes they know: a missing translation, a
class with no CSS, a method without a capability. The review judges what no test can: whether the capability fits what
the method reveals, whether a state is computed where it belongs, whether the right piece was used for the job, whether
off really means off, whether a text is understood at the first reading, whether the page was designed for its task. A
green guard is not a pass, and a red one is not the review: neither is run here.

**Every rule, every file of the scope.** The review ends when each file of the scope was read and each rule has a
verdict: kept, broken (with its findings), not applicable, or not checked (with why). A rule skipped in silence is a
review not done.

**Nothing is changed.** The review reports; NPM2 picks what to fix. A fix written during the review is a second job,
asked separately.

**When.** Asked in any words: «fai la review del prodotto», «controlla che segua le regole», «audit del modulo
Officina», «rivedi questo branch». It is also the review AGENTS.md rule 20 asks before a merge, on the branch's diff.

## The sources of the rules

In this order (the first wins where two disagree):

1. **The founding rules** — [founding-rules.md](founding-rules.md), the 33 rules' one text.
2. **NPM2's decisions** — `docs/decisions/`, the accepted ones (a decision a later one replaces says so at its top).
3. **The repository's rules** — `AGENTS.md`'s hard rules (a product inherits the boilerplate's and may add its own).
4. **The product's own rules** — its own skill (`.claude/skills/<product>/`), its decisions (`docs/prodotto/`), its list
   of code words (rule 33).
5. **The skill's references** — what they mark *Must*, and the silent failures of [gotchas.md](gotchas.md).

The kit's and frappe-ui's code settle what a piece does where its docs disagree. A rule's tier (SKILL.md › Tiers) sets
what may bend: a *Must* never; a *House style* only where the page's design note says why (rule 31); *Guidance* is
judgment, and a finding there is a proposal.

## The scope and the map

**The scope.** Ask only if the request leaves it open; the defaults:

| Asked | Scope |
|---|---|
| the product, the system, everything | every file the product wrote or changed |
| a module | its places (`<app>/<key>/`, `<app>/api/<key>.py`, `frontend/src/pages/<key>/`), its DocTypes, and what it declares in shared files: its entry in `modules.py`, `hooks.py` (`doc_events`, `npm2_rules`, `npm2_documents`…), its capabilities, notices, prints and their templates, `records.ts`, its routes, its part of Home, its tests (`--module <key>` finds them) |
| a branch, a pull request, «before merging» | its diff (`git diff <base>...HEAD`), read in the files around it |
| a screen | its page, its declarations, the methods it calls, to the DocType |

**The product's own code.** A product made with `scripts/new_product.py` holds the boilerplate's code too: what it wrote
or changed is what differs from its branch `boilerplate-upstream`; the rest is reviewed in the boilerplate. A change to a
file the boilerplate owns is itself a finding (check A4). In the boilerplate, or in an app not made from it, the scope is
the whole app.

**The map.** Run it first, from the repository:

```bash
python3 .claude/skills/frappe-ui-screens/scripts/review_map.py
```

`--module <key>` for a module (its places, its DocTypes, the shared files that name it, the tests that name it),
`--base <ref>` for a branch's diff, `--path <folder>` (repeatable) for a folder, `--all` for the whole app,
`--include-kit` for the kit and the shell. It prints the scope and its files, folder by folder, the boilerplate's files
the product changed, the modules, the routes and their access, every whitelisted method with its capability and its
agent declaration, the DocTypes with the fields worth a look, the guards' exception lists, and leads under the checks'
IDs. The map is the coverage list: every file it lists ends read, or named in the report as not read. The leads are
lines to read first, never findings: many are false (a valid class, a key that is the owner's), and most findings have
no lead — the leads only shorten the way to the first ones.

## Reading, area by area

Go through [review-checks.md](review-checks.md) in its order — A (the structure decides what the rest must be), B (the
server), C to F (the screens), G (the words), H (the tests and the way of working) — and for each area:

1. **Read whole files**, never a grep hit alone: a line is judged with the code around it, the declaration it belongs to
   and what calls it.
2. **Follow each path to its end.** A page → the composable or door it uses → the method → the controller → the
   DocType. Rules 3, 4, 12, 24 and 26 live across files: a capability is right only for what the method finally returns;
   a state is the server's only if no page computes it again.
3. **Read the declarations as code.** `defineList`, `defineRecord`, `modules.py`, `analytics.py`, `settings.py`,
   `rules.py`, `notices.py`, the routes' `meta`: most rules are kept or broken there, not in the templates.
4. **Check the leads** of the area and every check without leads, by reading.
5. **Walk every window and every menu** the scope draws, one by one (E7, E8; the map's «Windows and menus» is the list):
   open it in your head from what opens it, read its words, press its act, fail it, close it with something written,
   then do the same on a phone. A window or a menu not walked is named in the report as not read.
6. **Write each finding when you find it**, in the format below, with the line and the code; do not trust memory.

## Judging a finding

- **Confirmed**: the code you read breaks the rule's text; the line is quoted. **Likely**: it depends on something you
  could not read (data, a runtime path, another app): say what would settle it.
- **Not a finding**: a shape the rule itself allows (each rule's «not a second way», a check's «Not broken»); an entry of
  a guard's exception list with its request (report the list's size under H3, not each entry as new); a *House style*
  the page's design note departs from with a reason; the boilerplate's own code in a product's review (an upstream
  finding at most).
- **Upstream**: the product could not keep the rule because the kit lacks the piece, or a reference is wrong. Report it as
  a request to the boilerplate (AGENTS.md rule 13), not as the product's fault.
- **Verify before reporting.** Read each finding again against the rule's full text (founding-rules.md, the decision)
  and the code around it; drop what does not hold, and say how many you dropped. On a whole product, someone who did
  not find them verifies them (below).

## Severity

| Severity | When | Examples |
|---|---|---|
| **Blocking** | a *Must* that touches security, data or the law: people reach what they should not, data are lost, wrong or written where a module is off, people land in the Desk, code that cannot be ours | a method without its capability; `/app/` in a notice; SQL from strings; a module off that still writes |
| **Important** | a *Must* of shape, or a *House style* broken on a main screen | a string without Italian; a class with no CSS; a state drawn by hand; a frappe-ui `Select`; two ways to do one thing |
| **Minor** | a *House style* in a corner, *Guidance*, a text that could be clearer | a label not plural; a queue's empty words missing |
| **Upstream** | the kit, the shell or the skill lacks a piece or says the wrong thing | the kit has no piece for this shape; a reference contradicts a rule |

Each check in review-checks.md carries a default; raise or lower it with the reason (a *House style* broken on the page
people use all day is Important; on a set-up screen seen once a year, Minor).

## Screens

Some checks only the rendered page settles (review-checks.md F2, F5, F7; design.md §3 rows marked `screen`). A review
of the code reports them as **not checked (screen)**. When asked to look too, or when a finding needs it,
`node .claude/skills/frappe-ui-screens/scripts/shoot.cjs <path>` takes the page at four widths, light and dark: open every
image and judge it as design.md §3 says. Looking does not change the review's nature: still nothing is changed.

## The report

In the language NPM2 reads (Italian), code and rule numbers as they are. For a whole product it is long: give it as a
page or a file when the person wants to keep it; nothing is written in the repository unless asked.

1. **What was reviewed**: the repository and its commit, the scope, the base, how many files read out of how many, what
   was not read and why.
2. **The verdict, rule by rule**: every founding rule (1–33), every `AGENTS.md` hard rule and every decision the scope
   touches. The broken ones one row each (how many findings, the worst severity, their IDs); the kept ones on one line
   («Kept: 2, 3, 5, …»), the not applicable on another, the not checked with why — none left out.
3. **The findings, by severity** (Blocking first), each:

   ```
   B2-1 · Blocking · confirmed
   Rule: founding rule 3; AGENTS.md rule 2
   Where: myapp/api/workshop.py:84 `def job_totals(job)`
   What the code does: returns every line's price and cost of any job; no @require_capability, and
     frappe.get_all(..., ignore_permissions=True) skips Frappe's own check
   Why it breaks the rule: a method that reveals app data checks a capability first
   Fix: @require_capability("jobs.read") first; drop ignore_permissions, or check the job's permission before it
   ```

4. **Upstream requests**: what the boilerplate should gain or correct, each with the finding that shows it.
5. **Proposals**: better experiences and improvements beyond the rules (rule 31's question answered), kept apart from
   the findings.
6. **Counts**: findings by severity and by area, verified and dropped.

## A whole product: many readers

A product is too large for one reading in one context. Split it, keep the method:

1. **One map, one plan.** Run the map once; split the files by area of review-checks.md (structure and server, data and
   lists, records and forms, look and words, tests) or, for a large product, by module, each part with its files.
2. **One reader per part**, each given this page, its section of review-checks.md, founding-rules.md, the rules of the
   product (its AGENTS.md, its own skill), its list of files and the finding format — not a hypothesis to confirm. Each
   reads its files whole and returns its findings and the files it read.
3. **Merge**: one finding per defect (two readers on one line: keep the clearer), each placed under its rule.
4. **Verify**: another reader, who found none of them, reads each finding against the rule and the code and keeps,
   corrects or drops it (AGENTS.md rule 20: nothing is accepted on its writer's word).
5. **Report** as above, with what each reader covered.

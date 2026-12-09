# Single things and editing in NPM2's boilerplate: `@/kit/record`, `@/kit/edit`

Paths, pieces, live pages and decisions are NPM2's boilerplate's ([npm2-frappe-boilerplate](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate)).

**Contents**
- [Declaring a kind of record](#declaring-a-kind-of-record)
- [Opening one record](#opening-one-record)
- [The page's parts](#the-pages-parts)
- [Acting on the record](#acting-on-the-record)
- [Moving a record through its states](#moving-a-record-through-its-states)
- [The others, previous and next](#the-others-previous-and-next)
- [Beside a list, or in passing](#beside-a-list-or-in-passing)
- [Changing a field at once (decision 0022)](#changing-a-field-at-once-decision-0022)
- [Rows inside a record, each at once](#rows-inside-a-record-each-at-once)
- [Writing on Save (a draft)](#writing-on-save-a-draft)
- [Duplicating](#duplicating)
- [Undo and delete](#undo-and-delete)
- [Drawing a control of your own: the pure core](#drawing-a-control-of-your-own-the-pure-core)
- [How the fields look (decision 0023)](#how-the-fields-look-decision-0023)
- [The body's parts: which piece](#the-bodys-parts-which-piece)
- [Not built yet](#not-built-yet)

One record's page and how its values change (decisions 0021–0023; rules in [SKILL.md](../SKILL.md), purposes in
[kit-map.md](kit-map.md)). The code (`frontend/src/kit/record`, `kit/edit`) wins over this file.

**Imports:** `@/kit` for the barrel's pieces; else `@/kit/record`, `@/kit/record/<File>.vue`, `@/kit/edit/<module>`.
**Live** (`/boilerplate`): `/kit/record` (every state), `/kit/doc/<DocType>/<name>` (`'auto'`), `/kit/editing`
(`?how=save`), `/kit/states`, `/kit/look`.

## Declaring a kind of record

### `defineRecord`

What a kind of record is, said once, so page, pane, hover card and board card draw it alike. Not a list
(`defineCollection`), a form (`defineForm`), a table (`defineTable`). `defineRecord<R>(decl)` only checks types; write it
in a function (strings translate when asked), in `pages/<resource>/record.ts`.

```ts
export const customersRecord = () => defineRecord<CustomerRow>({
  source: { doctype: 'Customer' },
  route: (name) => ({ name: 'Customer', params: { name } }),
  list: { label: __('Customers'), route: { name: 'Customers' } },
  // everything below is optional: left out, it is read from the DocType ('auto')
  titleOf: (c) => c.customer_name, status: { field: 'status' }, facts: [{ field: 'revenue' }, { field: 'plan' }],
  path: { field: 'status', steps: ['Lead', 'Active', 'On Hold'], off: ['Lost'], pick: true },
  panel: [{ label: __('Details'), fields: [{ field: 'status', pinned: true }, { field: 'account' }] }],
  body: [{ key: 'notes', label: __('Notes'), show: 'text', field: 'notes' }],
  canChange: 'customers.write',
})
```

| Key | Default | Effect |
|---|---|---|
| `source` | required | `{ doctype }` (read via `getdoc`, works without Desk) or `{ local(name), change?, fields?, permissions?, life?, act?, counts? }` in memory. |
| `route`, `list` | required | `(name) → route`; `{ label, route }` (first crumb, «title · label», where Delete returns). |
| `words` | `wordsOf` | `{ notFound?, noPermission?, whoCan?, whoChanges?, back?, newTitle? }`, whole sentences. |
| `titleOf` / `titleField` | `title_field`, then `name` | The `h1`; with an edit door the title field changes in place. |
| `subtitleOf` | — | Under the title. |
| `leading` | `image_field` | `{ kind: 'avatar' \| 'image' \| 'icon', field?, icons?, iconField?, image?, shape? = 'square' }`. |
| `status` | `workflow_state`, `status`, docstatus | `Column \| false`: the one coloured badge (colours from `registerStatusThemes`). |
| `facts` | In Preview (≤ 4) | `Column[]`, 2–4 pairs; not the status. |
| `evidence` | `'auto'` when `facts` is left out | `EvidenceDecl \| 'auto' \| false` → [`RecordEvidence`](#recordevidence). Writing `facts` means none unless `'auto'`. |
| `path` | — | `{ field, steps, off?, pick?, needs?(step, doc) }` → [`RecordPath`](#recordpath). |
| `counters` | — | `{ key, one, other, none, source: { count }, to(doc), icon?, can? }[]`. |
| `panel` | `'auto'` | `{ label?, fields: (Column & { pinned?, above? })[] }[]`; `[]`: full-width column. |
| `body` | `'auto'` | `BodyPart[]` (below). |
| `tabs` | a Tab Break | Asks for tabs; `tabsAllowed` grants them. |
| `activity` | on (DocType) | `boolean \| { comments?, changes? }`, last. |
| `acts` | `[]` | `RecordAct`: `key`, `label`, `icon`, `theme`, `on: 'row' \| 'selection' \| 'both' \| 'record'`, `primary: boolean \| 'record'`, `can`, `visible`, `confirm`, `patch`, `delete`, `run`, `to`. |
| `standard` | | `duplicate` (only a function shows it) · `print` (`true` NPM2's PDF; a string a print format; in memory only a function) · `check` (decision 0036) · `copyLink` (`true`) · `archive: { field, archived? = 1 }` · `delete` (a function: in memory, own Undo). |
| `lockedReason` | — | `(doc) → string \| null`: banner says why, writing acts go, fields are text. |
| `notice` | — | `(doc) → { tone: 'gray' \| 'amber' \| 'red', title, description?, icon?, act? }`: the one banner. |
| `submitWords` | «Submit» | `{ label, icon?, question?, consequence? }`. |
| `canChange`, `canDelete` | Frappe | Capability name or check. |
| `submittable` | `is_submittable` | Draft / Submitted / Cancelled from docstatus. |

**`BodyPart`** `{ key, label, can?, count?(doc), guide? }` + one `show`:

| `show` | Keys | Drawn as |
|---|---|---|
| `text` | `field` | sanitised HTML, «Nothing written yet.» |
| `fields` | `fields`, `columns?: 1 \| 2` | `DescriptionList` |
| `lines` | `field`, `columns`, `fields?` (the child DocType's) | read-only `DataTable` |
| `related` | `doctype`, `link`, `columns`, `filters?`, `limit?` | **nothing**: write it in `#part-<key>` |
| `files` | `view?`, `accept?`, `door?`, `doctype?`, `quiet?` | `RecordFiles` ([kit-domain.md](kit-domain.md)); `quiet`: «none yet» on one line |
| `signatures` | `doctype?`, `subject?(doc)` | `RecordSignatures` |
| `custom` | `component?` | it, or `#part-<key>` |

`DocLife` (server or `source.life`): `docstatus`, `can { submit, cancel, amend }`, `submitted`/`cancelled { by, at,
reason }`, `amended_from`, `on_submit`, `workflow { state, states, transitions, waiting_for… }`, `cancel_confirm`.
`DocAct`: `submit | amend | { cancel, reason } | { transition, action, reason? }`.

**`'auto'`** (`kit/record/auto.ts`): title, leading from `title_field`, `image_field`. Evidence (`evidenceOf`): the amount
(a bold Currency, else In Preview, else a total by name — `grand_total`, `rounded_total`, `total`, `outstanding_amount`… —
else the only Currency) and a day that runs out (a Date named `valid_until`, `expiry_date`, `due_date`, `deadline`,
`end_date`…; one named `valid_*` or `expir*` gets `options: { expires: true }`, so it reads «Expires in 4 days»). Facts: In Preview (≤ 4, not title, status, evidence), else required short ones. Panel: short fields,
required pinned; on the automatic page the fields shown as facts or evidence are marked `above`. Body: long texts by
section; **each child table a `lines` part** («#», then the child's In List View columns, else its first ≤ 6 short ones;
the child's meta is in `loadMeta(…).children`); **a `files` part «Documents», `quiet`**. Tabs: a Tab Break, or two own
parts beside the documents.

`panelFor(groups, canEdit)`: drops `above` fields unless the page has an edit door (`edit` or `editable`), where the panel
is the one place they change.

**Anatomy** (`anatomy.ts`): `LIMITS` facts 4, counters 4, tabs 7 (activity counts), own acts in ⋯ 4; `recordNoise` warns in
DEV on excess, > 1 primary, status as a fact. `tabsAllowed`: `tabs` and ≥ 2 tabs. In tabs the activity has no composer.
`oneWay` drops an act whose `patch` only writes the pickable path's field or panel fields (`run`/`to` stay) and flags
duplicate labels and a counter to the page itself.
**Gotchas:** `related` draws nothing; `duplicate: true` shows nothing; unknown keys are ignored. Guards `record-decl`,
`record-anatomy`, `one-way`.

### `skeletonOf`

`skeletonOf(decl) → SkeletonShape`: the loading shape from the declaration, for `RecordStates` drawn by hand.

### `wordsOf`

`wordsOf(decl)`: `words` with defaults («This record does not exist», «Back to {list}»…), for `RecordStates` by hand.

### `autoDecl`

`autoDecl(doctype)` (`@/kit/record`): every key `'auto'` (hover cards, `/kit/doc`). A product declares its record.

### `loadMeta`

`loadMeta(doctype)` (`@/kit/record`): the meta (child tables' in `children`), read once and cached.

### `registerWorkflowThemes`

`registerWorkflowThemes(states)`: workflow colours from styles (`WORKFLOW_STYLE_THEME`); `useRecord` calls it.

### `registerRecord`

At start (`src/records.ts`): `registerRecord('Boilerplate Note', notesRecord)` — every `link` cell to that DocType
becomes a link to its page with a hover card. A link in memory passes `options.card` on the cell instead.

### `recordFor`

`recordFor(doctype)`: the registered declaration, or null.

### `unregisterRecord`

`unregisterRecord(doctype)` (`@/kit/record/registry`): for tests and demos.

### `registeredDoctypes`

`registeredDoctypes()` (`@/kit/record/registry`): DocTypes with a declaration.

### `cardFieldsOf`

`cardFieldsOf(given, decl)`: the mode's `cardFields`, else the first three facts (cards with `defineCollection({ record })`).

## Opening one record

### `RecordPage`

One record read whole and acted on: header, banner, body, panel, activity, every state, from the declaration (founding
rule 16). Not a look beside a list (`RecordPane`), a record on Save (`RecordEditPage`). **Must:** this piece, never a
page assembled from `RecordLayout` + `RecordPanel`; never a record in a dialog.

```vue
<RecordPage :record :name :view :edit>     <!-- view = useRecord(…), edit = useRecordEdit({ …, view }); both optional -->
  <template #hero="{ doc }">…</template>
  <template #part-visits="{ doc }"><DataTable … /></template>
</RecordPage>
```

| Prop | Default | Effect |
|---|---|---|
| `record`, `name` | required | |
| `view` | made inside | A shared `useRecord`. |
| `editable` | — | `(column) → boolean`: panel fields drawn by `#control`. |
| `edit` | — | The "at once" door: `EditField`s, title in place, body texts, `SaveIndicator`, `FieldHistory`, conflicts, Ctrl/⌘+S. |
| `live` | `true` | Realtime (`useRecordLive`). |
| `asideOnPhone` | `'after'` | `#aside` on a phone: after the body, or `'before'` (after the header, ahead of `#hero`). |
| `panelOnPhone` | `'before'` | Declared panel on a phone: after the header, or `'after'` the body when the body is the main work (`pages/quotes/QuoteRecord.vue`). No field dropped. |
| `asideLabel` | «Details» | The side panel's accessible name. |

| Slot | Use |
|---|---|
| `title { doc, title }` | The `h1`'s content. |
| `control { column, row, id }` | A panel control with `editable` (ignored with `edit`). |
| `panel-status` | Beside the panel title. |
| `panel-top` | Above the panel's fields (an approval timeline); drawn on the phone panel too. |
| `hero { doc }` | The page's own part in evidence, between header and body; replaces `RecordEvidence`. |
| `aside { doc }` | A side panel of the page's own instead of the declared panel and `#panel-top`. |
| `banner { doc }` | Replaces the one banner. |
| `part-<key> { doc, part }` | Draws that body part (and any `related`/`custom`). |
| `part-<key>-actions` | One «Edit» on that part's title. |

**Draws:** crumbs, `RecordViewers`, `RecordPager`, the ⋯ (document acts, own acts ≤ 4, Duplicate, Print, public check,
Copy link, Archive/Restore, Delete last, red), one solid act; `RecordStates`; one banner (`bannerOf`); leading, `h1`,
status, subtitle, «Updated by …», «Corrects X», facts, «Waiting for …», `RecordPath`, `RecordCounters`; `#hero` or
`RecordEvidence`; body as sections or tabs (`?tab=`); activity («Show earlier» past 20, composer); `RecordPanel` with
`panelFor`'s groups. Delete is at once with Undo (`deleteWithUndo`); archive, path picks and `patch` acts go through
`changeWithUndo` (or `edit.field().choose` when the door has the fields). Locked, read-only, archived, cancelled and gone
records lose the writing acts.
**Phone:** facts in two columns, panel per `panelOnPhone` with «Field history» at its foot, solid act pinned at the
bottom (the route sets `meta.hideMobileNav`), no pager. **Keys:** J/K from a list; with `edit` Ctrl/⌘+S, Ctrl/⌘+Z. **Gotcha:** two `RecordPage`s on one route
share one undo stack. Guards `record-*`, `one-way`, `look-rules`; examples `pages/examples/*Record.vue`.

### `RecordEvidence`

By path `@/kit/record/RecordEvidence.vue`; `RecordPage` draws it from `decl.evidence` when there is no `#hero` (decision
0060). Props `evidence: { amount?, until? }`, `doc`, `fields`. Amount in large type; until with its year and the `due`
words of the **declared options** (`warnDays`, `done`, `expires`: «3 days late», «Expires in 4 days») on a tile: late
red, today and soon amber, later green, far or done gray — and done or past a month the date once, without words that
would repeat it. Empty values are left out; nothing
left, nothing drawn (`data-record-evidence`).

### `useRecord`

One record and its states, when a page must share it (an edit door, its own controls). Not a list (`useCollection`) or a
record in passing (`readCard`). `const view = useRecord(decl, () => props.name)`.
**Returns:** `decl` (auto filled), `state` (`loading | ready | notFound | noPermission | error`), `doc`, `docinfo`, `fields`,
`changing`, `life`, `counts`, `act(DocAct)`, `acting`, `changedBy`, `viewers`, `updatedBy`, `gone`, `copyAt` (offline
copy), `workflow`, `title`, `status`, `statusContext`, `docState`, `frozen`, `archived`, `locked`, `mayChange`, `mayDelete`, `reload(quiet?)`, `change(patch)` (a
gesture, put back on failure), `setDoc`.
A quiet re-read that says the same keeps the same `doc` object (`sameRow`): a watcher on `doc.modified` fires once
(`record-reread.spec.ts`). **Gotchas:** a quiet reload that finds nothing sets `gone`; fields go through `useRecordEdit`,
not `change`.

### `RecordStates`

A record's not-found, no-permission, error and loading states (founding rule 17), around a record view of your own. Props
`state`, `shape` (`skeletonOf`), `words` (`wordsOf`), `back`, `retry`, `phone?`, `pane?`; default slot when ready. Not
found: gray with the way back; no permission: who can, no Retry; error: Retry; loading: the skeleton.

### `RecordPageSkeleton`

Internal: the loading page shaped like the record (`shape`, `phone?`; `aria-busy`). `RecordStates` draws it from
`skeletonOf(decl)`.

### `RecordPaneSkeleton`

Internal: the pane's loading shape (`shape`), drawn by `RecordStates :pane` beside a list from `skeletonOf(decl)`.

## The page's parts

### `RecordPanel`

The side panel of label/value pairs, drawn by `RecordPage`. Props `groups`, `row`, `fields`, `title` («Details»),
`editable`, `phone`, `bare` (no frame), `more` (`true`: empty unpinned fields fold under «More fields (n)»), `flash`
(fields washed amber 5 s). Slots `top`, `status`, `control`, `history`. Pinned first, then filled; empty at rest «—».

### `RecordPart`

One body part the kit's way (the `show` table above). Props `part`, `doc`, `fields`, `docinfo`, `doctype?`, `name?`,
`title?`; emits `count(n)`. Used alone in `pages/notes/NoteDetail.vue`.

### `bannerOf`

`bannerOf(facts)`: the first of `BANNER_ORDER` that holds (deleted, changed, locked, readOnly, cancelled, notice,
submitted, workflow, archived), with its acts. Only for a `RecordBanner` of your own.

### `RecordBanner`

The chosen banner as an `Alert` with its acts; props `banner`, `routeOf`, `back?`; emits `act(kind)`. House style: one
banner per page.

### `RecordPath`

Where the record is in its process (done, now, to do) and, when pickable, the one way to change that field (decision
0025). Props `path`, `compact?`, `busy?`; emits `pick`. Steps are buttons «Change to X», `needs` under them, off-road
states as a badge; compact: «Step 2 of 4» with a bar. A workflow's path is read-only.

### `pathOf`

`pathOf(decl.path, doc, { workflow?, mayChange })`: steps `done | current | upcoming | off`; pickable with `pick`,
`mayChange`, no workflow.

### `RecordCounters`

Related things as real links («12 work orders»). Props `counters`, `phone?`. Zero is gray text; `null` drops it. Not a
link to the page's own tab (`oneWay`), not a count of files.

### `countersOf`

`countersOf(decl.counters, counts, doc)`: `CounterView[]`; with `visibleCounters`, `counterQueries`, `counterLabel`.

### `RecordLayout`

Two columns: slots `default` and `aside` (20rem, named by `asideLabel`; follows on a phone). For a page that is not a
record but has a side column.

### `RecordSection`

A titled block: props `title`, `count?`; slots `default`, `actions` (one «Edit»). For a part of your own in `#part-<key>`
or a page that is not a record.

## Acting on the record

### `useRecordActs`

`useRecordActs(view, name, afterDelete?) → { primary, menu, dropdown, run, copyLink, archive, remove }`: the ⋯ and solid
act outside `RecordPage` (`RecordPane`). No document acts.

### `documentActs`

`documentActs(life, blocked, words) → { primary, menu }`: workflow — the first non-Danger transition without a reason is solid; else Submit
on a draft, «Cancel the document…» (reason), «Correct» on a cancelled one.

### `useDocumentActs`

`useDocumentActs(view, title).run(entry)`: runs a document act with its question (confirm with `submitWords`; a reason;
Correct opens the copy). `RecordPage` uses it; a page does not draw these buttons.

### `changeWithUndo`

`changeWithUndo(view, undo, patch, { label, said })` (`@/kit/record/changeStep`): a gesture with one Undo step and a
toast. **Must:** a page writes through a door, never `set_value`.

## Moving a record through its states

**Which of three ways** (founding rule 4: the server moves a state, never a field written from the page):
- **Submittable** (`is_submittable`, the resource `submittable=True`, decision 0049): a document that once issued is
  fixed and only corrected by a revision — an invoice, a delivery note, a signed report, a certificate. `RecordPage`
  draws Submit, Cancel and Correct from `DocLife` ([`documentActs`](#documentacts)); nothing below.
- **Approval steps a company sets per document type** (who reviews, who approves): the core's document control
  (decision 0057, module `document_control`). Never a Frappe Workflow: a product creates none (decisions 0037, 0057);
  the kit only shows one a company made.
- **Work that goes forward and back** (a quote: Draft → Sent → Accepted or Lost; a work order: Accepted → In progress ⇄
  Waiting for parts → Ready → Delivered): the module's own table of moves, the recipe below. Its first state is where a
  new record starts; a closing state (Delivered, Cancelled) has no move out unless the company may reopen it.

Live, in memory: `/examples/types/object-page` (in the boilerplate: `pages/examples/types/JobPage.vue`, its moves in
`jobs.ts`). The names below are a quote's; the method lives in your module's `api/<module>.py`.

1. **The server owns the moves, in the controller.** The table and the checks each move needs are in the DocType's
   `validate`, so every door obeys them — the page's acts, a board's drag on its `status` lane, an import. One whitelisted
   method under `@require_capability` makes a move with its side facts (`sent_on`, `lost_reason`) and says the way back:

   ```py
   MOVES = {"Draft": ("Sent",), "Sent": ("Accepted", "Lost", "Draft"), "Accepted": ("Sent",), "Lost": ("Sent",)}
   BACK = {("Draft", "Sent"): "Draft", ("Sent", "Accepted"): "Sent", ("Sent", "Lost"): "Sent", ("Sent", "Draft"): "Sent"}

   class Quote(Document):
       def validate(self):
           before = (self.get_doc_before_save() or frappe._dict(status="Draft")).status or "Draft"
           if self.status != before and self.status not in MOVES.get(before, ()):
               frappe.throw(_("A quote {0} cannot become {1}.").format(_(before), _(self.status)))
           if self.status == "Sent" and not self.items: frappe.throw(_("Add at least one line before sending the quote."))
           if self.status == "Lost" and not (self.lost_reason or "").strip(): frappe.throw(_("Say why the quote was lost."))

   @frappe.whitelist(methods=["POST"])
   @require_capability("quotes.write")
   def move(name: str, to: str, reason: str | None = None) -> dict:
       doc = frappe.get_doc("Quote", name); doc.check_permission("write")
       was = doc.status or "Draft"
       doc.lost_reason = (reason or "").strip() or None if to == "Lost" else None
       doc.status = to; doc.save()                                     # validate refuses a move the table has not
       return {**figures(doc), "back": BACK.get((was, to))}            # None: no Undo (reopening would lose the answer)
   ```

   The `status` field is read-only in the DocType. A board on `status` (`laneField: 'status'`) needs nothing more: a drop
   the table refuses comes back with the server's sentence.
2. **The solid act changes with the status.** Each move is a `RecordAct` with `on: 'record'` and `visible(doc)`; the
   next step forward is `primary: 'record'`, the others go in ⋯ (one solid act per status):

   ```ts
   acts: [
     { key: 'send', label: __('Mark as sent'), icon: 'lucide-send', on: 'record', primary: 'record',
       can: 'quotes.write', visible: (q) => (q.status ?? 'Draft') === 'Draft', run: () => move('Sent') },
     { key: 'accept', label: __('Mark accepted'), on: 'record', primary: 'record', can: 'quotes.write',
       visible: (q) => q.status === 'Sent', run: () => move('Accepted') },
     { key: 'lose', label: __('Mark lost…'), on: 'record', can: 'quotes.write',
       visible: (q) => q.status === 'Sent', run: () => openLost() },      // «…»: it asks something first
     { key: 'draft', label: __('Back to draft'), on: 'record', can: 'quotes.write',
       visible: (q) => q.status === 'Sent', run: () => move('Draft') },
   ]
   ```

   `path: { field: 'status', steps: ['Draft', 'Sent', 'Accepted'], off: ['Lost'] }` draws where it is and what comes
   next (no `pick`: the path shows, the acts move).
3. **Undo is the way back the server said.** After the call, reload the record and offer the step back in the toast;
   the client keeps no table of its own:

   ```ts
   async function move(to: Status, reason?: string, quiet = false) {
     const out = await attempt(() => post('api.quotes.move', { name: props.name, to, reason: reason ?? null }))  // your module's method
     if (!out.ok) return                                    // attempt() already toasted the server's sentence
     await view.reload(true)
     const back = (out.data as { back: Status | null }).back
     if (!quiet) toast.success(DONE[to], back ? { action: { label: __('Undo'), onClick: () => void move(back, undefined, true) } } : {})
   }
   ```
4. **A move that needs a reason opens a form.** «Mark lost…» is a `FormDialog` around a declared form whose door posts
   the move with the reason (`defineForm({ door, create: ['reason'], fields: { reason: { type: 'text', required: true } } })`);
   on `@saved` reload and toast with the same Undo.
5. **What the state locks says so.** Fields and lines that no longer change get a reason: `lockedReason(doc)` for the
   whole record, `useLines({ readOnly })` for the lines ([kit-collection.md](kit-collection.md#uselines)).
6. **Test each move** on the server: allowed, refused with its sentence, its side facts, its way back.

## The others, previous and next

### `useRecordLive`

`useRecordLive(view, name, { edit?, enabled? })`: realtime — others' saves (`edit.follow()` or a quiet reload),
`updatedBy`, deletes (`gone`), viewers, reconnects. `RecordPage` runs it; `RecordPane` does not. A page never listens to
`doc_update` itself.

### `RecordViewers`

Who else is viewing: props `viewers`, `max?` (3; 2 on a phone), «+N» beyond. Faces with tooltip, focusable, «X is also
viewing this»; never the person themself.

### `useListContext`

`useListContext({ root, rows, routeOf, titleOf?, total?, query?, enabled?, offset? }) → { onClick, contextOf }`: writes the list's order (≤ 1000)
into `history.state` on a plain click. `CollectionPage` does it; only a list of your own calls it.

### `useRecordPager`

`useRecordPager({ name, routeOf, enabled?, before? }) → { position, previousTitle, nextTitle, loadingMore, step, from }`: reads that order, J/K, loads 50 more past the end, flushes
`before` (the edit door) first. Nothing for a pasted link or a phone. `RecordPage` runs it.

### `RecordPager`

‹ 3 of 48 ›: props `position`, `previousTitle`, `nextTitle`, `loading?`; emits `step(±1)`; buttons «Previous: X» / «Next:
X». Drawn by `RecordPage`.

## Beside a list, or in passing

### `RecordPane`

A look (or one gesture) at a record without leaving a board, timeline, calendar, agenda or matrix (`variant="peek"`), or a
record docked beside its list (`'docked'`). Not the List's row popup (decision 0047), long writing, a phone.

```vue
<RecordPane :record :name="peek.name.value" variant="peek" :pager="peek.position.value" @step="peek.step" @close="peek.close" />
```

| Prop | Default | Effect |
|---|---|---|
| `record`, `name` | required | |
| `view`, `edit`, `editable` | — | As `RecordPage`. |
| `variant` | `'docked'` | `peek`: fixed right, 28rem, not modal, takes focus. `docked`: fills its box (`SplitView`). |
| `closable` | true for peek | The ×. |
| `pager` | none | `{ index, total } \| null`: «3 of 48» with ‹ ›. |
| `previousTitle`, `nextTitle` | `null` | Names of ‹ ›. |
| `openLink` | page elsewhere | «Open the page» (the title is text). |
| `follow` | — | A change for the same record re-reads quietly. |

Emits `close`, `step`, `deleted`. Slots `banner`, `control`, `hero { doc }` (after the facts; `pages/dispatch/JobPane.vue`),
`default { doc }`, `footer { doc, primary }` (instead of ⋯ and solid act), `actions` (the bar). Draws title, status,
compact path, counters, 3 facts, filled panel fields, the last comment, ⋯ and solid act. **Gotchas:** no realtime, no
document acts, only `#banner` (or an `Alert` when locked).

### `usePeek`

`?peek=<name>` over a mode of your own. `defineCollection({ record })` already does it for board, timeline, calendar,
agenda and matrix (`PEEK_MODES`; `parts: { peek: false }` turns it off, `peek` a list of modes).

```ts
const peek = usePeek({ enabled, root: modeBox, rows: () => rows, routeOf })   // <div ref="modeBox" @click.capture="peek.onClick">
```

Returns `{ name, position, nextName, previousName, open, close, step, onClick, readOrder, mark }`. A plain click on an item's link previews; modifier clicks keep
the browser's meaning; J/K/Esc; the order is the links' in the DOM. Table, phone and selection open the page.

### `injectPeek`

`injectPeek()?.take(name)`: a mode whose items are buttons (the agenda's blocks) asks the list to preview one.

### `RecordHoverCard`

A record named in passing: title, status, two facts, after 450 ms or on focus; no acts. Props `name`, `record?: decl |
'auto'`, `doctype?`, `to?`; slot = the trigger. A `link` cell does it by itself for a registered DocType.

### `readCard`

`readCard(decl, name)`: the hover card's data, cached per `doctype::name` (errors not cached).

### `forgetCards`

`forgetCards()`: drops that cache.

## Changing a field at once (decision 0022)

### `useRecordEdit`

One field of an existing record that stands alone (panel field, title, body text, setting), written on commit, with one
indicator, Undo, conflicts, others' saves and the network handled. Not fields valid only together or a new record
(`useDraft`), a list gesture, table rows (`defineTable` `edit`).

```ts
const edit = useRecordEdit({ doctype: 'Boilerplate Note', name: () => props.name, view })
const edit = useRecordEdit({ name: () => id, door: memoryDoor({ row, fields }), view })   // memory
```

Options `name`, `doctype?` (→ `recordDoor`), `door?`, `view?`, `timing?` (`slow` 300, `long` 10000, `noAnswer` 30000,
`undo` 8000 ms). Returns `form`, `values`, `loading`, `failed`, `state`, `readOnly`, `reason`, `field(name)`,
`chooseAll(patch, label)` (one step), `undo`, `redo`, `flush`, `reload`, `hasHistory`, `history(field)`, `follow({ mark? })`,
`gone`, `unsaved()`, `canUndo`, `canRedo`, `undoLabel`.
**`FieldHandle`:** `name`, `info`, `shown`, `saved`, `choose(v)` (a choice), `input(v)` + `commit()` (typed), `revert()`, `invalid(msg)`,
`status` (`idle | dirty | sending | error | conflict | offline`), `error`, `conflict`, `keepMine()`, `keepTheirs()`,
`readOnly`, `readOnlyReason`, `writable`, `hold(on)`, `incoming`.
Offline values wait; past 10 s «This takes a moment…»; past 30 s «Not saved · Retry». **Must:** writes go through a door
(`edit-rules.spec.ts`). **House style:** one `SaveIndicator` per surface, no «Saved» toast. **Gotcha:** a control of your
own calls `hold(true)` on focus and `hold(false)` after commit.

### `recordDoor`

`recordDoor(doctype)`: `boilerplate.api.edit.form` (fields with permissions and read-only reasons), `.set` (per-field
answers), `.history`. Every door sends the value the person saw (`seen`).

### `memoryDoor`

`memoryDoor({ row, fields, me?, why?, fieldWhy?, validate?, written?, history? })`: a door in memory; `door.behind(…)`
simulates someone else's save.

### `useEditKeys`

`useEditKeys(edit)`: Ctrl/⌘+S commits and flushes. `RecordPage :edit` does it; call it on a surface of your own
(`pages/examples/complex/InvoicingSettings.vue`).

### `EditField`

The control of one field "at once": the gray box that is the one way to change it (decisions 0023, 0025). Not a field
saved together (`DeclaredForm`), a table cell.
`<EditField :field="edit.field('due')" :label="__('Due')" show-label />`

| Prop | Default | Effect |
|---|---|---|
| `field`, `label` | required | Handle; accessible name. |
| `id` | — | For a panel `<label for>`. |
| `kind` | fieldtype | `text \| longtext \| texteditor \| select \| check \| date \| number \| link`. |
| `options` | — | `{ label, value }[]`. |
| `showLabel` | `false` | Label above. |
| `ground` | `panel` (`form` with label) | `panel \| form \| gray \| table \| filter`; never `variant`. |
| `size` | `'sm'` | `lg` on a phone. |
| `placeholder`, `create`, `title`, `zones` | — | Hint while focused; Link «Create “X”»; Link title; time zones. |

Commits a choice at once, text on Enter or blur (long text also after 1 s); Escape restores; a non-value stays marked and
unsent. Read-only: text with its reason. Shows the error or `FieldConflict` under it. Phone: a select opens `ChoiceSheet`.

### `EditFieldText`

Internal: the Text Editor `EditField` draws (async; `modelValue`, `label`, `invalid?`, `placeholder?`, `ground?`). Use
`EditField kind="texteditor"`. Empty, it reads «—» at rest on a record's panel (founding rule 10), nothing (or the
page's hint) in a form; the hint («Write something…» or `placeholder`) shows only while it has the focus.

### `ChoiceSheet`

Internal: a phone's choice as a bottom sheet with «History of …» at its foot, drawn by `EditField`. Props `label`,
`options`, `value`, `history?`; `v-model:open`; emits `choose`, `history`.

### `SaveIndicator`

The one place a surface says if its changes are saved: «Saving…», «Saved · Undo», «Not saved: why · Retry», «3 changes not
saved», conflict, offline, read-only reason. Props `state`, `compact?` (a row's mark); emits `undo`, `retry`.
`role="status"`. `<SaveIndicator :state="edit.state.value" @undo="edit.undo()" @retry="edit.flush()" />`

### `FieldConflict`

The one conflict box: who, when, theirs/yours, «Keep theirs · Keep mine». Props `conflict { mine, theirs, by, at }`,
`show?`, `label?`, `title?`, `variant: 'inline' | 'popover'`, `id?`, `busy?`; emits `keepTheirs`, `keepMine`.

### `LinkField`

Picks a linked record by its title: the one picker (`ChoicePick`, decision 0070) on a field's ground, with its label
and error — a click opens the list with its search on top; what is typed is a search, never a value. Props `doctype?`
(the one Link search, `linkSearch`: `search_link`, 20 rows) or `options?`, `filters?` (the server search narrowed: Frappe's filter dict or list, `LinkFilters` —
`{ is_active: 1 }`, `[['company', '=', company]]` — passed to `search_link`, and to a product's registered search;
the same filters in a new object search nothing again, a change searches again; they narrow what is offered, not the
value held), `label?`, `title?`, `create?(text)` (in a dialog use `FormDialog`'s `detour`), `words?
{ create? }`, `required?`, `placeholder?`, `emptyText?`, `error?`, `size?`, `ground?` (`form`), `id?`;
`v-model: string | null`. `EditField` passes its own `filters?` to the `LinkField` it draws for a Link; a declared
form's Link takes `FormFieldDecl.filters` (kit-forms.md).

```vue
<LinkField v-model="job.type" doctype="Job Type" :filters="{ is_active: 1 }" :label="__('Type')" />
```

### `linkSearch`

`linkSearch(doctype, filters?) → (text) → Promise<LinkOption[]>`; `filters` are sent only when they narrow something.

### `linkOptions`

`linkOptions(rows)`: `search_link` rows as options.

### `SoftLinkField`

A soft link (decision 0037): a link while its module is on, the same facts by hand while off. Props `edit`, `field`,
`label`, `size?`; renders nothing without `info.soft`. Modes `off | linked | typed | empty`.

### `softMode`

`softMode(info, link, twin)`: the mode.

### `softParts`

`softParts(mode, writing?)`: which parts it shows.

### `factsLine`

`factsLine(values, facts)`: filled facts on one line.

### `FieldHistory`

«What was this before, and who changed it», beside a panel label, with «Put back». Props `label`, `load()`, `show`,
`now?`, `writable?`, `required?`; emits `put-back(value)`. `RecordPage` puts one per label when the door has `history`.

### `FieldHistoryList`

Internal: the list inside `FieldHistory` and the phone sheet (same props, `heading?`, `phone?`; emits `put-back`).

### `FieldHistorySheet`

The phone's «Field history» sheet: props `fields`; `v-model:open`, `v-model:field`; emits `put-back(field, value)`. Drawn by
`RecordPage`.

### `fieldHistory`

`fieldHistory(versions, field, names)`: a field's past values.

### `historySentence`

`historySentence(entry, show)`: one entry in words.

### `canPutBack`

`canPutBack(entry, now, same, required?)`: old differs from now and is not empty on a required field.

## Rows inside a record, each at once

### `rowsDoor`

Rows of a record (a BOM's items, a checklist), each written at once: `rowsDoor({ record, rows, key?, fields, … })` → a
door whose field names are `rowKey(row, field)`. Not a document's lines (`DataTable :lines`).

### `rowKey`

`rowKey(row, field) → 'row:field'`.

### `splitRowKey`

`splitRowKey(key) → { row, field }`.

### `useRowMarks`

`useRowMarks(edit, rows, fields) → { mark(row), retry(row) }`: a mark per row (saving, saved, failed with Retry) instead of
one indicator; drawn by `LineMark` or `SaveIndicator compact`.

### `rowMarkOf`

`rowMarkOf(fields, { slow?, fresh? })`: the rule behind it.

### `ROW_SAVED_MS`

3000 ms of «Saved» on a row.

## Writing on Save (a draft)

A password is always written on Save, never at once: frappe-ui's `Password` with `autocomplete="current-password"` or
`"new-password"`, and the current password is asked before a new one.

### `useDraft`

A new record, or fields valid only together, saved with one Save (`FormDialog`, `EditBar`, a wizard). Not a field that
stands alone (`useRecordEdit`). **Must:** one save model per surface.

```ts
const d = useDraft({ doctype: 'Work Order', initial: () => ({ customer: null }), what: __('the new work order'),
                     validate: (v) => (v.customer ? {} : { customer: __('Choose a customer') }) })
```

Options: `initial` (a function), `what` (for the leave question), `doctype?`, `name?`, `door?` (`serverDoor`),
`validate?(draft, outcome)`, `label?`, `focus?`, `keepCopy?` (offered back by `DraftCopy`), `guard?` (`true`: «Save ·
Discard · Stay»), `outcome?` (`'save'`), `sendUnchanged?`, `ask?`, `errorKey?`, `timing?`, `tables?` (`{ key?, changed?(n)
}`, rows by `line_id`, then `name`).
Returns `draft`, `name`, `what`, `dirty`, `unsaved`, `unsavedWords`, `valueAt`, `changed`, `errors`, `summary`, `showSummary`,
`formError`, `state`, `saving`, `slow`, `nothing`, `conflicts`, `labelOf`, `keepTheirs`, `keepMine`, `copy`, `id(field)`,
`bind(field)` (`{ id, error, data-field }`), `onFocusout`, `focus`, `focusFirstError`, `registerSummary`, `save(outcome) →
{ ok, name?, title?, unchanged?, cancelled? }`, `validateNow`, `discard()` (returns an undo), `reset`, `next(keep)`,
`resume`, `dropCopy`, `leave`, `outcome()`.
Errors show after submit, then live; past `LONG_SAVE_MS` «This takes a moment…»; offline keeps what was written.
**House style:** Save is never disabled (`edit-rules`). **Gotcha:** `save` throws without `doctype` and `door`.

### `serverDoor`

`serverDoor(doctype)`: `boilerplate.api.edit.save` (create or write, per-field refusals, conflicts). The default.

### `frappeDoor`

`frappeDoor(doctype)`: creates only, via `frappe.client.insert`, for Frappe DocTypes that are no app resource.

### `refusalOf`

`refusalOf(error, fields)`: a server error as per-field refusals, for a `DraftDoor` of your own.

### `LONG_SAVE_MS`

3000 ms before «This takes a moment…».

`FormDialog`: [kit-forms.md](kit-forms.md#formdialog).

### `RecordEditPage`

An edit page on Save (a new record, a document with sections and lines) in the record's frame: crumbs, ⋯, states,
banner, `h1`. Not fields that stand alone (`RecordPage :edit`) or three fields (`FormDialog`).
Props `record`, `name` (null or `"new"`: «New record» or `words.newTitle`), `view?`; slot `{ doc, locked, isNew }`. No solid
act; Delete only when `standard.delete` is a function. **Gotcha:** its banner's acts do nothing. Example
`pages/examples/WorkOrderForm.vue` (with `DraftCopy`, `ErrorSummary`, `DeclaredForm`, `EditBar` in a `<form>`).

### `EditBar`

An edit page's outcomes (Save, Save draft, Confirm), sticky at the bottom. Props `draft`, `outcomes?` (`{ key, label,
primary? }[]`), `discard?` (Discard while changed, Undo toast 8 s); emits `saved({ …outcome })`; slot `summary`; exposes `run(key)`.
Ctrl/⌘+S runs the main one; a failed save prefixes the tab title «Error: ». It does not
draw `ErrorSummary`: the page puts it on top.

### `FieldErrorText`

A field's error sentence for your own control in a draft. Props `draft?`, `field?`, `message?`, `id?` (default the id
`draft.bind(field)` points `aria-describedby` at). In `text-ink-red-6`. File `kit/edit/FieldError.vue`.

### `DraftCopy`

Prop `draft`: when the tab kept a copy, a blue `Alert` «You have a draft not saved…» with Resume / Discard. At the top of
an edit page.

### `DraftConflicts`

Props `draft`, `label?`, `show?`: the draft's conflicts as `FieldConflict`s, focused when they appear. `FormDialog` draws
it; an edit page places it.

### `BulkEditDialog`

Internal: «Edit…» on a selection, drawn by the collection's and `DataTable`'s `bulkEdit`. Declare `bulkEdit: [fields]` in
`defineCollection` rather than a dialog that loops writes.

## Duplicating

### `copyValues`

`copyValues(values, skip)`: a duplicate's start — never `NEVER_COPIED` nor `skip`; lines as new. Nothing exists until Save.

### `copyNote`

`copyNote(title, notCopied)`: «Copy of Q-0142. Not copied: number, status.»

### `noCopyFields`

`noCopyFields(fields)`: fields marked No Copy.

### `NEVER_COPIED`

`name`, docstatus, `amended_from`.

## Undo and delete

### `usePageUndo`

The page's one undo stack every door records into. `push(label, { undo, redo })` (a write done), `start(label)` →
`ticket.done(part)` (to come), `batch(label, fn)`, `undo(step?)`, `redo()`, `canUndo`, `canRedo`, `undoLabel`, `redoLabel`, `last`, `clear`, `onStep`, `version`,
`action(step)` (a toast's Undo); `push(…, { quiet })` adds no toast. One stack
per route, depth 20; Ctrl/⌘+Z, Ctrl/⌘+Shift+Z (not in fields, grids, dialogs); refused offline.

### `deleteWithUndo`

`deleteWithUndo({ door, names, title?, ask?, undo, gone?, back? }) → { deleted, refused } | null`: deletes at once with «Deleted X · Undo» (10 s). Asks
first only when something would not come back, or past `CONFIRM_OVER` (then typed when big); refused offline. **Must:** no `frappe.client.delete` from a page.

### `recordDeleteDoor`

`recordDeleteDoor(doctype)`: `plan`/`delete`/`restore` via `boilerplate.api.edit`; `deleteForGood`.

### `askDelete`

`askDelete(question)`: asks a `DeleteQuestion` (confirm or typed).

### `deleteQuestion`

`deleteQuestion(plan, count, title?, ask?)`: null, confirm or typed.

### `CONFIRM_OVER`

100 records.

## Drawing a control of your own: the pure core

From `@/kit/edit/<module>`, for a control the kit lacks.

### `pickerFormat`

`pickerFormat()`: the site's date format for every `DatePicker` (`:format="pickerFormat()"`, required by `edit-rules`).

### `formatValue`

`formatValue(kind, value, options?)`: number, money, percent, date(-time), time, duration as the site writes it
(`precision`, `currency`, `min`, `max`, `formats`, `today`, `userZone`, `siteZone`). **Must:** no `toLocaleString` / `Intl.NumberFormat`
in a page.

### `parseValue`

`parseValue(kind, text, options?)`: `{ ok, value }` or `{ ok: false, error }`; empty is `null`, never 0.

### `showValue`

`showValue(kind, value)`: `formatValue` with «—» for empty.

### `readOnlyText`

`readOnlyText(reason, now?)`: a reason (permission, cancelled, workflow, submitted, locked, archived, level, once, rule,
computed, fetched) in words; with `readOnlyFrom(raw)`.

### `sameValue`

`sameValue(a, b)`: equal as a field sees it (null, undefined, '' alike).

### `saveLabel`

`saveLabel(state) → { text, action: 'undo' | 'retry' | null, actionLabel, tone }`: the indicator's words.

### `initialSave`

`initialSave(mode?, readOnly?)` + `saveReducer(state, event)`: the save state machine (idle, dirty, pending, saving,
saved, error, conflict, offline, readonly) for your own door.

### `refuseOffline`

`refuseOffline(words?)`: says the sentence and returns true when offline.

### `zoneHint`

`zoneHint(value, zones?)`: «11:30 Rome time» when zones differ.

### The rest of the pure core

`values.ts` (`kindOfField`, `fieldParts`, `isEmpty`, `EMPTY`) · `state.ts` (`SLOW_MS`, `UNDO_MS`, `LONG_MS`,
`NO_ANSWER_MS`) · `conflict.ts` · `draft.ts` · `readOnly.ts` · `undo.ts` (`UNDO_DEPTH`) · `offline.ts` · `zone.ts`.

## How the fields look (decision 0023)

House style, kept by `EditField`: gray boxes at rest, white with a ring while typed in, a red border and sentence when
invalid, «—» while empty at rest; what the person cannot change is text with its reason. The table by ground:
[founding-rules.md](founding-rules.md) rule 8.

## The body's parts: which piece

The body is the page's own (founding rule 16); pick what fits ([kit-map.md](kit-map.md)):

| The person is… | Use |
|---|---|
| following a process's steps | `Timeline` (not `ActivityTimeline`) |
| reading what happened to the record | the activity part |
| checking the record is in order, and until when | `ConditionGrid`, `ValidityBars` |
| reading its files / signatures | `{ show: 'files' }`, `{ show: 'signatures' }` |
| reading rows that belong to it | `DataTable`, `{ show: 'lines' }` |
| reading its figures | `Meter`, `KpiStrip`, `evidence` / `#hero` |
| seeing who works on it | `UserChip`, `AvatarGroup` |
| timing the work | `Timer` |

## Not built yet

Hover cards on mentions; document acts in the pane; a realtime pane; `related` parts drawn by the kit. Do not hand-build
them: say so, or leave the part out.

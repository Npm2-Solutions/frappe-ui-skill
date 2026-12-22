# Single things and editing in NPM2's boilerplate: `@/kit/record`, `@/kit/edit`

Paths, pieces, live pages and decisions are NPM2's boilerplate's ([npm2-frappe-boilerplate](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate)).

**Contents**
- [Declaring a kind of record](#declaring-a-kind-of-record)
- [Opening one record](#opening-one-record)
- [The page's parts](#the-pages-parts)
- [Acting on the record](#acting-on-the-record)
- [Moving a record through its states](#moving-a-record-through-its-states)
- [The record's mode: Edit, Review, Read (decision 0095)](#the-records-mode-edit-review-read-decision-0095)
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

**A new kind of record, the whole recipe** (decisions 0073, 0076 §12–13): three declarations and two thin pages, no
wiring by hand.

```ts
// pages/<resource>/record.ts — what it is; its fields are written at once on its page (edit: 'now', the default)
export const customerRecord = () => defineRecord({ source: { doctype: 'Acme Customer' }, route, list, panel, body })
// pages/<resource>/form.ts — its «New …» window: the fields asked, the words, what follows
export const customerForm = () => defineForm({ doctype: 'Acme Customer', what: __('the new customer'),
  words: { title: __('New customer'), submit: __('Create customer') }, create: ['customer_name', 'email'] })
// pages/<resource>/collection.ts — its list; «New …», its ⌘K entry, ?new and the page after are the kit's
export const customersCollection = () => defineList({ key: 'customers', doctype: 'Acme Customer', title: __('Customers'),
  columns: [{ field: 'customer_name' }], record: customerRecord(), create: { can: 'customers.create', form: customerForm() },
  empty: { firstUse: __('No customers yet'), none: __('No customers match these filters') } })
```

```ts
// CustomersList.vue:  const list = useCollection(customersCollection())   →  <CollectionPage :list="list" frame="menu" />
// CustomerRecord.vue: const record = customerRecord()                     →  <RecordPage :record="record" :name="name" />
```

Then `registerRecord('Acme Customer', customerRecord)` in `src/records.ts` (links and hover cards), the routes. A part of
the page's own goes in `#part-<key>`; a field its own code writes takes the door with `useRecordDoor(view)`.

### `defineRecord`

What a kind of record is, said once, so page, pane, hover card and board card draw it alike. Not a list
or a table (`defineList`), a form (`defineForm`). `defineRecord<R>(decl)` only checks types; write it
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
| `leading` | `image_field` | `{ kind: 'avatar' \| 'image' \| 'icon', field?, icons?, iconField?, image?, shape? = 'square' }`. The page's header draws only what identifies (decision 0099 §2): an `image` that has one, an `avatar` with its `image` or round (a person); an icon or a thing's initials stay on the list's rows. |
| `status` | `workflow_state`, `status`, docstatus | `Column \| false`: the one coloured badge (colours from `registerStatusThemes`). Its `text(value, row)`, `options.context` and `options.themes` say the word and the colour as the list's row does, in the header, the pane, the hover card (`statusFaceOf`): a qualification «Valida», a WPS «Approvata»; the colour stays keyed on the value. |
| `facts` | In Preview (≤ 4) | `Column[]`, 2–4 pairs; not the status. |
| `evidence` | `'auto'` when `facts` is left out | `EvidenceDecl \| 'auto' \| false` → [`RecordEvidence`](#recordevidence). Writing `facts` means none unless `'auto'`. |
| `path` | — | `{ field, steps, off?, pick?, needs?(step, doc) }` → `RecordPath` ([the page's parts](#the-pages-parts)). |
| `counters` | — | `{ key, one, other, none, source: { count }, to(doc), icon?, can? }[]`. |
| `panel` | `'auto'` | `{ label?, fields: (Column & { pinned?, above? })[] }[]`; `[]`: full-width column. |
| `body` | `'auto'` | `BodyPart[]` (below). |
| `tabs` | a Tab Break | Asks for tabs; `tabsAllowed` grants them. |
| `activity` | on (DocType) | `boolean \| { comments?, changes? }`, last. |
| `acts` | `[]` | `RecordAct`: `key`, `label`, `icon`, `theme`, `on: 'row' \| 'selection' \| 'both' \| 'record'`, `primary: boolean \| 'record'`, `can`, `visible`, `confirm`, `patch`, `delete`, `run`, `to`. |
| `standard` | | `duplicate` (only a function shows it) · `print` (`true` NPM2's PDF; a string a print format; in memory only a function) · `check` (decision 0036) · `copyLink` (`true`) · `archive: { field, archived? = 1 }` · `delete` (a function: in memory, own Undo). |
| `edit` | `'now'` for a DocType | `'now'`: `RecordPage` builds the record's door at once from `source.doctype` (`useRecordDoor`): panel fields, a `fields` part, the title and texts are controls. `false`: the page reads. In memory: the page's `:edit`. |
| `readOnly` | — | `(doc) → string \| null`: banner says why, writing acts go, fields are text. Old name `lockedReason` (an alias). |
| `notice` | — | `(doc) → { tone: 'gray' \| 'amber' \| 'red', title, description?, icon?, act? }`: the one banner. |
| `submitWords` | «Submit» | `{ label, icon?, question?, consequence? }`. |
| `canChange`, `canDelete` | Frappe | Capability name or check. |
| `submittable` | `is_submittable` | Draft / Submitted / Cancelled from docstatus. |
| `create` | — | `RecordCreate` `{ form, can?, text? }` (decision 0093 §5): the kind's «New …» form (its list's), the capability, the field the typed text goes in. A link to the kind offers «Create “…”» with `create: true` (`LinkField`, `EditField`, a `GridField` column, a declared form's field). Never a window of a page's own. |
| `find` | found by ⌘K | How ⌘K finds it once registered ([`registerRecord`](#registerrecord)): `{ label?, icon?, fields?, title?(row), meta?(row), showName?, limit?, to?(row) }`, only what differs (`showName` by default: an id people say, never a random one); `false`: never found. |

**`BodyPart`** `{ key, label, icon?, can?, count?(doc), guide? }` + one `show`. `icon` (`lucide-*`, decision 0092): every
part or none (`recordNoise` warns); with icons the activity tab takes `lucide-activity`.

| `show` | Keys | Drawn as |
|---|---|---|
| `text` | `field` | sanitised HTML, «Nothing written yet.» |
| `fields` | `fields`, `columns?: 1 \| 2` | for who may change it now, its rows written at once (`RecordPanel :edit`, bare; the `SaveIndicator` on the part's title when the page has no panel); for a reader `DescriptionList` (`columns: 2` wide) |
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
**Gotchas:** `related` draws nothing; `standard.duplicate` takes the page's function that opens the new record's form
(`copyValues`, `copyNote`): `true` is refused by the type and `recordNoise` says so; unknown keys are ignored. Guards
`record-decl`, `record-anatomy`, `one-way`.

Also, in short:

- `skeletonOf(decl) → SkeletonShape`: the loading shape from the declaration, for `RecordStates` drawn by hand.
- `wordsOf(decl)`: `words` with defaults («This record does not exist», «Back to {list}»…), for `RecordStates` by hand.
- `autoDecl(doctype)` (`@/kit/record`): every key `'auto'` (hover cards, `/kit/doc`). A product declares its record.
- `loadMeta(doctype)` (`@/kit/record`): the meta (child tables' in `children`), read once and cached.
- `registerWorkflowThemes(states)`: workflow colours from styles (`WORKFLOW_STYLE_THEME`); `useRecord` calls it.

### `registerRecord`

**The one step for a new kind of record** (decision 0076 §15). At start (`src/records.ts`):
`registerRecord('Boilerplate Note', notesRecord)`, and from that line alone:

- every `link` cell to that DocType becomes a link to its page with a hover card (a link in memory passes
  `options.card` on the cell instead);
- **⌘K finds it** (`declaredRecordSources`, `kit/navigation/recordSearch.ts`): the group is `list.label`, the icon the
  menu entry of its page (its own `nav.icon`, else the one its `activeNav` lights; else `lucide-file-text`), the row's name
  the `titleField` (else Frappe's title, then the name), a row opens `route(name)`, and only for who may open that route
  (`meta.access`, the module on): never a DocType the person cannot read. What differs goes in the declaration's `find`;
  `find: false` keeps it out. A record in memory (`source.local`) or a page given as a path is not searched;
- **its pages come back among the recents**: `useRecord` writes it to the one store (`kit/navigation/recents.ts`) that ⌘K's
  «Recent» and a section's «Opened last» read.

```ts
// pages/registry/parties.ts (partyRecord): found by name, VAT number and tax code; the row says person or organization
find: {
  fields: ['party_name', 'kind', 'vat_number', 'tax_code'],
  title: (row) => String(row.party_name || '') || row.name,
  meta: (row) =>
    [
      row.kind === 'Person' ? __('Person') : row.kind === 'Organization' ? __('Organization') : '',
      String(row.vat_number || row.tax_code || ''),
    ]
      .filter(Boolean)
      .join(' · '),
},
```

The row's id shows after the meta only when people say it (`JOB-00012`, `Q-2026-0001`): a name Frappe drew at random
(autoname `hash`, naming rule «Random», Frappe's default when a DocType names nothing; or `UUID`) never shows
(`randomName`), so a hash-named kind needs no `showName`. `showName: false` hides any id, `true` shows even a hash.
Only the DocType's search fields, its title field and its name are searched: a number to be found by (a report's
number) goes in the DocType's `search_fields`, not in `find.fields` (which are only read). The group's label is the
kind's one name everywhere (`kindOf(decl)`: `find.label`, else `list.label`): ⌘K's group, the second text of its
«Recent», a section's «Opened last». A file found on a record opens the record's `files` part (`filesPartOf`) with the
file in its viewer, or the record itself when its page shows no files. A declaration that throws is left out of ⌘K
(said in development), never the others.

**Never** a line in `components/paletteSources.ts` for a kind of record that has a declaration: that file keeps only
the exceptions with no registered declaration (`exceptionSources`: files, their own search; the example's jobs, the
board's declaration lives in memory), each saying why, and the «Create…» entries. Should one name a registered kind, it
replaces the declared one (one group per DocType, `oneSourceEach`); move it into the declaration's `find`.

Also, in short:

- `recordFor(doctype)`: the registered declaration, or null.
- `unregisterRecord(doctype)` (`@/kit/record/registry`): for tests and demos.
- `registeredDoctypes()` (`@/kit/record/registry`): DocTypes with a declaration.
- `cardFieldsOf(given, decl)`: the mode's `cardFields`, else the first three facts (cards with `defineList({ record })`).

## Opening one record

### `RecordPage`

One record read whole and acted on: header, banner, body, panel, activity, every state, from the declaration (founding
rule 16). Not a look beside a list (`RecordPane`), a record on Save (`RecordEditPage`). **Must:** this piece, never a
page assembled from `RecordLayout` + `RecordPanel`; never a record in a dialog.

```vue
<RecordPage :record :name>                 <!-- the door at once is the page's own, from the declaration -->
  <template #hero="{ doc }">…</template>
  <template #part-visits="{ doc }"><DataTable … /></template>
</RecordPage>
<RecordPage :record :name :view>           <!-- view = useRecord(…), when the page's code reads the record -->
```

The record's fields change at once by default (decision 0076 §12): for a DocType `RecordPage` builds the door itself
(`useRecordDoor`, `edit: 'now'`); the page never restates the DocType in a `useRecordEdit`. A page whose own code writes
a field (a part with an `EditField`, an act on one field) takes the same door from the view: `const edit =
useRecordDoor(view)` — null where the person has no door: the page draws the value as text then, never `!`. `edit: false` in the declaration reads; a record in memory passes its door (`:edit`).

| Prop | Default | Effect |
|---|---|---|
| `record`, `name` | required | |
| `view` | made inside | A shared `useRecord`. |
| `editable` | — | `(column) → boolean`: panel fields drawn by `#control`. |
| `edit` | built from the declaration | A door of the page's own (a record in memory, `memoryDoor`): `EditField`s, title in place, body texts, `SaveIndicator`, `FieldHistory`, conflicts, Ctrl/⌘+S. A DocType's record needs none. |
| `live` | `true` | Realtime (`useRecordLive`). |
| `asideOnPhone` | `'after'` | `#aside` on a phone: after the body, or `'before'` (after the header, ahead of `#hero`). |
| `panelOnPhone` | `'before'` | Declared panel on a phone: after the header, or `'after'` the body when the body is the main work (`pages/quotes/QuoteRecord.vue`). No field dropped. |
| `asideLabel` | «Details» | The side panel's accessible name. |

| Slot | Use |
|---|---|
| `title { doc, title }` | The `h1`'s content. |
| `control { column, row, id }` | A panel control of the page's own, instead of the door's `EditField`. |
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
`panelFor`'s groups. The acts are `useRecordActs`' (the kit's one runner): Delete is at once with Undo
(`deleteWithUndo`, back to the list, and back to the page from there with Undo); archive, path picks and `patch` acts go
through the `edit` door when it has the fields (`chooseAll`: one undo step, its indicator, the values seen, conflicts),
else `changeWithUndo` over the view (a rule's block there is a refusal in its words). Submit, Cancel, Correct and a
workflow's step go through `postAct`: a rule that stops them closes their question and opens the one «Go ahead anyway». Locked, read-only, archived, cancelled and gone records lose the writing acts.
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
copy), `workflow`, `title`, `status`, `statusContext`, `statusFace` (the badge as it shows: `{ value, label, theme }`, the column's
words and colour; pass `label` to an `AppPage`/`ToolPage`/`NowCard` as `statusLabel`), `docState`, `frozen`, `archived`, `locked` (the declaration's
`readOnly` reason), `mayChange`, `mayDelete`, `reload(quiet?)`, `change(patch)` (a gesture, put back on failure),
`setDoc`, `name()`, `declared` (the declaration as written), `door` (the door `useRecordDoor` built, or null).
A quiet re-read that says the same keeps the same `doc` object (`sameRow`): a watcher on `doc.modified` fires once
(`record-reread.spec.ts`). The DocType's meta comes once per DocType: with the record's door (`useRecordDoor`) in the
same answer as the door's form (`api.edit.form` with `meta`, decision 0076 §12; the door takes that form, `takeForm`),
else Frappe's `getdoctype` (`loadMeta`). **Gotchas:** a quiet reload that finds nothing sets `gone`; fields go through `useRecordEdit`,
not `change`.

### `useRecordDoor`

`useRecordDoor(view) → RecordEdit | null` (`@/kit/record`): the record's door at once from its declaration (decision
0076 §12) — `useRecordEdit` over `source.doctype`, built once per view and kept on it, so the page's code and
`RecordPage` share one door (one indicator, one undo, one leave question). Null for a record in memory or one declared
`edit: false`, and for a DocType the person has no door for: the boot's `record_doors` (`session.record_doors`, from
`api.edit.record_doors`: an app resource, its read capability held, its module on), so a page never makes a refused
first call (`/kit/doc/Role/…` reads). `RecordPage` calls it itself; a page calls it only when its own code writes a field
(a part of its own with `EditField`, an act that changes one field), in its setup. Its first form is the one the view read
right after the record (getdoc first: a missing or forbidden record is refused once), handed only in that load and while
it says the record as shown; later reads are the door's own.

```ts
const view = useRecord(noteRecord(), () => props.name)
const edit = useRecordDoor(view)                   // never useRecordEdit({ doctype: 'Boilerplate Note', … })
const content = edit.field<string | null>('content')
// <RecordPage :record :name :view>…<EditField :field="content" …/></RecordPage>
```

**Gotchas:** without `record_doors` in the boot (a test, a session not read yet) there is no door: set it. Live: `/kit/doc/<DocType>/<name>`, `pages/notes/NoteDetail.vue`.

### `RecordStates`

A record's not-found, no-permission, error and loading states (founding rule 17), around a record view of your own. Props
`state`, `shape` (`skeletonOf`), `words` (`wordsOf`), `back`, `retry`, `phone?`, `pane?`; default slot when ready. Not
found: gray with the way back; no permission: who can, no Retry; error: Retry; loading: the skeleton.

### `RecordPageSkeleton`

Internal: the loading page shaped like the record (`shape`, `phone?`; `aria-busy`). `RecordStates` draws it from
`skeletonOf(decl)`.

Also, in short:

- `RecordPaneSkeleton`: Internal: the pane's loading shape (`shape`), drawn by `RecordStates :pane` beside a list from `skeletonOf(decl)`.

## The page's parts

### `RecordPanel`

The side panel of label/value pairs, drawn by `RecordPage`. Props `groups`, `row`, `fields`, `title` («Details»),
`edit` (the record's door: an editable field is its `EditField`, `lg` on a phone), `editable`, `visible`, `phone`,
`bare` (no frame), `more` (`true`: empty unpinned fields fold under «More fields (n)»), `flash` (fields washed amber
5 s). Slots `top`, `status`, `control` (a control of the page's own instead of the door's), `history`. Pinned first,
then filled; empty at rest «—». A panel of a page's own part (a party's identity) is `<RecordPanel :groups :row
:fields :edit :editable bare />`, never `EditField`s in `#control` by hand.

Also, in short:

- `RecordPart`: One body part the kit's way (the `show` table above). Props `part`, `doc`, `fields`, `docinfo`, `doctype?`, `name?`, `title?`; emits `count(n)`. Used alone in `pages/notes/NoteDetail.vue`.
- `bannerOf(facts)`: the first of `BANNER_ORDER` that holds (deleted, changed, locked, readOnly, cancelled, notice, submitted, workflow, archived), with its acts. Only for a `RecordBanner` of your own.
- `RecordBanner`: The chosen banner as an `Alert` with its acts; props `banner`, `routeOf`, `back?`; emits `act(kind)`. House style: one banner per page.
- `RecordPath`: Where the record is in its process (done, now, to do) and, when pickable, the one way to change that field (decision 0025). Props `path`, `compact?`, `busy?`; emits `pick`. Steps are buttons «Change to X», `needs` under them, off-road states as a badge; compact: «Step 2 of 4» with a bar. A workflow's path is read-only.
- `pathOf(decl.path, doc, { workflow?, mayChange })`: steps `done | current | upcoming | off`; pickable with `pick`, `mayChange`, no workflow.
- `RecordCounters`: Related things as real links («12 work orders»). Props `counters`, `phone?`. Zero is gray text; `null` drops it. Not a link to the page's own tab (`oneWay`), not a count of files.
- `countersOf(decl.counters, counts, doc)`: `CounterView[]`; with `visibleCounters`, `counterQueries`, `counterLabel`.

### `RecordLayout`

Two columns: slots `default` and `aside` (20rem, named by `asideLabel`; follows on a phone). For a page that is not a
record but has a side column.

### `RecordSection`

A titled block: props `title`, `count?`; slots `default`, `actions` (one «Edit»). For a part of your own in `#part-<key>`
or a page that is not a record.

A section is for a block of its own (a table, a list, a text); never one section per value: five values a person sets are
one `FieldRows` in a `Panel` (decision 0103, NPM2 20 Dec 2026: «smorto, vuoto … tutto disallineato»). Never add a gap of
the page's own between sections: the section has its margin.

### `FieldRows`

A group of values a person sets on a record's page, one `FieldRow` each, a thin rule between them (decision 0103). Slot
`default`. Put it in a `Panel` whose `#actions` holds the group's one `SaveIndicator` (founding rule 12: one door, one
indicator for the surface): the page writes every row through one `useRecordEdit` door, even when two server methods save
them (the door's `write` splits the values).

```vue
<Panel :title="__('Requirements')">
  <template #actions><SaveIndicator :state="edit.state.value" @undo="edit.undo()" @retry="edit.flush()" /></template>
  <FieldRows>
    <FieldRow :label="__('Joint efficiency')" :help="__('As the design calculation says it')">
      <div class="w-40"><EditField :field="edit.field('joint_efficiency')" :label="__('Joint efficiency')" /></div>
    </FieldRow>
    <FieldRow :label="__('Historical')" :help="__('Every record asks the day it happened')" inline>
      <EditField :field="edit.field('historical')" :label="__('Historical')" />
    </FieldRow>
  </FieldRows>
</Panel>
```

Why: a page of stacked sections, each a title, a gray sentence and one small control, reads empty and has as many right
edges as controls; one grid gives every control the same column and the whole group one look.

### `FieldRow`

One row of a `FieldRows`: the label and one short sentence of help at the left (about 17rem), the control at the right, on
the column every row shares; on a phone the control goes under its label, or stays at its right with `inline`.

| Prop | Default | What |
|---|---|---|
| `label` | — | what the value is (the group's accessible name) |
| `help` | — | one sentence: what it does, where it comes from; a link in the `#help` slot |
| `inline` | `false` | the control stays at the right of its label on a phone too: a switch, a short value |
| `for` | — | the control's id, when the label should be its `<label for>` |

Slots `default` (the control), `help`. An `EditField` inside (`IN_FIELD_ROW`) takes the look of a field on its own — no
shift to the left, its hint shown when empty — and a Check field is frappe-ui's `Switch`, saved at once (inputs.md §12: a
Switch for a value that applies at once). A choice among a few is `ChoiceCards` in the row; a value the page shows with
its own words (a type with its icon and «Change the type») is the page's.

## Acting on the record

### `useActs`

The one way an act runs, wherever it is (decision 0076 §6): a whole-page list (`list.runAct`), a table inside a page
(`DataTable`), a record (`useRecordActs`), a set-up section. A page rarely calls it: the kit's pieces do.

```ts
import { useActs, postAct } from '@/kit'
const acts = useActs({
  rowOf, titleOf,                        // the rows, for the question, the patch, `to`, «Deleted Rossi Srl»
  write: (name, patch) => save(name, patch),   // one record's write: the runner makes the undo step (or `patch` for a door of your own)
  deleteDoor: () => recordDeleteDoor('Note'), gone, back,   // delete with Undo
  ran: () => reload(),                   // after an act's own `run`
})
await acts.run(act, names)               // → 'done' | 'none' | 'declined' | 'refused' | 'failed' | 'stopped'
// in an act's run: a method a rule may stop
run: async ([name]) => postAct('api.jobs.close', { name }, { what: __('Closing the job') })
```

In order: `can` (refused at once: «You are not allowed to do this.»); `delete` through `deleteWithUndo` with the
place's door (none, and the act has `run`: the page's own delete, which asks first — «This cannot be undone.» — and has
no Undo; neither: the same question, then `'none'` and the page deletes on its event; `confirm` is the question's
title); `confirm` with the kit's `ask` (title the question — a question, «Cancel the job? It stays…» —, answer the
act's name, `ask.danger` for a red act); `to`; `patch` through the place's `patch`, or record by record through `write` as one step of the
page's undo with «Mark done: done for 3 · Undo» (`writeUndoes`: the write makes its own steps, the runner only groups
them; a write answering `false` said why itself); `run(names)`, then `ran`. Errors are the server's words in a toast.
Options: `undo` (the page's, default `usePageUndo()`). Also `patch(names, patchOf, words, quietWhenNone?)` («Edit…» on a
selection) and the pure `runAct(act, names, place, page)`, `askAct`, `patchEach`, `ownDeleteDoor`, `attemptAct`.

**The rules' blocks.** `postAct(method, args, { what, onBlocked })` is `post` for a write that may go on past a block:
npm2_core's 417 with `npm2_blocked` first calls `onBlocked` (what asked for it steps aside: never a dialog over a
dialog), then opens the app's one «Go ahead anyway» (`WaiverDialog`, mounted once in the shell, `WaiverHost`); the call
goes again with `reasons`, the promise settles once it passed. Closed, it throws `ActStopped`: the runner, the drafts
(`serverDoor`) and `deleteWithUndo` take it as nothing done, without a toast (`isActStopped`). The kit sends through it
a record's life (Submit, Cancel, Correct, a step: the question closes first) and a draft's `api.edit.save` (a
`FormDialog` steps aside while it asks, `draft.asking`, and comes back with what was typed if it is closed). **Not**
through it: a field at once (`edit.set`), a delete, Frappe's `set_value` (the view's `change`) and `insert` — a block is
their refusal in words; a field a rule may stop is changed by an act. The server keeps the reasons for the request
(`set_act_reasons`, out of the agent's schema) and the document's hook passes them (`raise_unless_waived`):
[kit-domain.md › The rules' blocks](kit-domain.md#the-rules-blocks). Tests `tests/unit/act-runner.spec.ts`, server
`test_record_documents.py`, `test_editing.py` (`TestSaveBlocked`).

### `useRecordActs`

`useRecordActs(view, name, afterDelete?, { write?, back?, page? }) → { primary, still, menu, dropdown, run, change,
copyLink, archive, remove }`: a record's acts, the same on `RecordPage`, `RecordPane` and `RecordEditPage`, run by
[`useActs`](#useacts)' runner. `write(patch, label)`: the page's door at once (`edit.chooseAll`) when it takes the fields,
else null and the view writes; `change(patch, words)` is that choice for the page's own gestures (a path step);
`back()` after Undo of a delete; `page()` adds the document's acts (`document`, `documentSolid`), `bannerRestores` and
`gone` (someone else deleted it). `still`: locked, frozen (submitted, cancelled, a workflow state not the person's) or
gone — the writing acts go.

Also, in short:

- `documentActs(life, blocked, words) → { primary, menu }`: workflow — the first non-Danger transition without a reason is solid; else Submit on a draft, «Cancel the document…» (reason), «Correct» on a cancelled one.
- `useDocumentActs(view, title).run(entry)`: runs a document act with its question (confirm with `submitWords`; a reason; Correct opens the copy). `RecordPage` uses it; a page does not draw these buttons.
- `changeWithUndo(view, undo, patch, { label, said })` (`@/kit/record/changeStep`): a gesture with one Undo step and a toast. **Must:** a page writes through a door, never `set_value`.

## Moving a record through its states

**Which of three ways** (founding rule 4: the server moves a state, never a field written from the page):
- **Submittable** (`is_submittable`, the resource `submittable=True`, decision 0049): a document that once issued is
  fixed and only corrected by a revision — an invoice, a delivery note, a signed report, a certificate. `RecordPage`
  draws Submit, Cancel and Correct from `DocLife` (`documentActs`, below); nothing below.
- **Approval steps a company sets per document type** (who reviews, who approves): the core's document control
  (decision 0057, module `document_control`). Never a Frappe Workflow: a product creates none (decisions 0037, 0057);
  the kit only shows one a company made, and a board over its states moves them through
  `boilerplate.api.record.transition` ([kit-modes.md › How to design a board](kit-modes.md#how-to-design-a-board)).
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
               # a board's `moves` map says the kit's sentence: the same msgid, the title and the two states' labels,
               # translated in the same context as the lanes' (`__('Draft', null, 'Status')` in the page)
               frappe.throw(_("{0} does not go from {1} to {2}.").format(
                   self.title or self.name, _(before, context="Status"), _(self.status, context="Status")))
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

   The `status` field is read-only in the DocType. A board on `status` (`laneField: 'status'`) declares the same table as
   its `moves`, in the same words, and writes through a method that takes what a board sends — `{ doctype, name,
   values: { status, ...asked }, reason? }` — and calls `move` ([kit-modes.md › How to design a
   board](kit-modes.md#how-to-design-a-board)): the list never writes the read-only `status` itself; a drop the table
   refuses is dimmed first, and comes back with the server's sentence if it slips past.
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
   whole record, `useLines(decl, { readOnly })` for the lines ([kit-lists.md](kit-lists.md#uselines)).
6. **Test each move** on the server: allowed, refused with its sentence, its side facts, its way back.

## The record's mode: Edit, Review, Read (decision 0095)

What the record is for the person looking at it, from its state and who they are to it (decision 0095 §4). A kind whose
people take turns on it (who writes, who approves) declares **one table** on the server, and its pages follow it:

| Where | What |
|---|---|
| `boilerplate/modes.py` | `Modes(states={<state>: InState(author=, approver=, other=, why=)}, state=, author='owner', approvers=, approve='Approve', reject='Reject')`, registered in hooks.py: `npm2_modes = {"<DocType>": "<dotted path>"}` |
| the doors | outside Edit a write is refused with the reason `mode` (`editing.record_reason`, `field_reason`): the fields are text, the reason said once |
| `DocLife.mode` | `{ mode, as, state, why, waiting }` from `api.record.document`; on the view `view.mode`, and `view.frozen` is `'mode'` |
| `RecordPage` | Read and Review: the banner `mode` («Waiting for Paolo Rossi: it does not change meanwhile.»), no controls, no writing acts; the workflow's steps stay |
| Review (`boilerplate/review.py`, `DocLife.review`) | under the header the review's comments (`RecordReview`): who reviews writes them there while reading, one per point; on top **both acts in sight**, their words following the open comments: «Approve» (solid) and «Reject…» (asks what to review), or «Approve with comments» and «Reject with comments» (no question: the comments are the reason) |
| the comments | Frappe Comments of the record, marked open or done (in the activity too: «Review comment, open»); open until who made it marks each «Done», when it is back to them; approving with comments leaves them open for next time |
| a record in memory | its source's `life` answers the same with `modeIn(table, state, as, waiting)` and `reviewIn(mode, as, comments, steps)`, its `review: { add, mark }` keeps the comments (the contract example: `CONTRACT_MODES`) |

- **The person** is the first that holds: `author` (the field `author`, default `owner`), `approver` (`approvers(doc)`
  → users; without it, whoever may take a workflow step from the state), `other`.
- **A state the table does not name** reads and edits together, as before: the permissions, the workflow's «Only Allow
  Edit For», submitted.
- **Never the turns written in a page** (a `readOnly(doc)` that asks who the person is, acts hidden by hand): `readOnly`
  stays for the record's own conditions (a closed period), the table holds the turns.
- **A thing of facts and rows** (a contract, a quote) keeps its page in Review: the fields as text, the comments under
  the header, the decision on top. A composed thing (a book, a report) changes shape (0095 §4): not in the kit yet.
- **Not yet** (0095, step 3): what changed against the version in force, and the comments that pass to the next
  revision (versions and revisions per kind).

Live: `/examples/contracts/<name>` (the strip's «You are»: Paolo Rossi reviews a pending one and comments it, Chiara reads
it; the rejected CT-2026-0010 has her comments to do).

## The others, previous and next

Also, in short:

- `useRecordLive(view, name, { edit?, enabled? })`: realtime — others' saves (`edit.follow()` or a quiet reload), `updatedBy`, deletes (`gone`), viewers, reconnects. `RecordPage` runs it; `RecordPane` does not. A page never listens to `doc_update` itself.
- `RecordViewers`: Who else is viewing: props `viewers`, `max?` (3; 2 on a phone), «+N» beyond. Faces with tooltip, focusable, «X is also viewing this»; never the person themself.
- `useListContext({ root, rows, routeOf, titleOf?, total?, query?, enabled?, offset? }) → { onClick, contextOf }`: writes the list's order (≤ 1000) into `history.state` on a plain click. `CollectionPage` does it; only a list of your own calls it.
- `useRecordPager({ name, routeOf, enabled?, before? }) → { position, previousTitle, nextTitle, loadingMore, step, from }`: reads that order, J/K, loads 50 more past the end, flushes `before` (the edit door) first. Nothing for a pasted link or a phone. `RecordPage` runs it.
- `RecordPager`: ‹ 3 of 48 ›: props `position`, `previousTitle`, `nextTitle`, `loading?`; emits `step(±1)`; buttons «Previous: X» / «Next: X». Drawn by `RecordPage`.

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

Beside a list it draws, from the declaration, one banner (the rule that locks it, else its `notice`) and, after the
panel, the body parts the declaration names in `pane` (`pane: ['crew', 'notes', 'reports']`: what the record is worked
from there); the rest is on its page.

Emits `close`, `step`, `deleted`. Slots `banner`, `control`, `hero { doc }` (after the facts),
`default { doc }`, `footer { doc, primary }` (instead of ⋯ and solid act), `actions` (the bar). Draws title, status,
compact path, counters, 3 facts, filled panel fields, the last comment, ⋯ and solid act. **Gotchas:** no realtime, no
document acts, only `#banner` (or an `Alert` when locked).

### `usePeek`

`?peek=<name>` over a mode of your own. `defineList({ doctype, record })` already does it for board, timeline, calendar,
agenda and matrix (`PEEK_MODES`; `parts: { peek: false }` turns it off, `peek` a list of modes).

```ts
const peek = usePeek({ enabled, root: modeBox, rows: () => rows, routeOf })   // <div ref="modeBox" @click.capture="peek.onClick">
```

Returns `{ name, position, nextName, previousName, open, close, step, onClick, readOrder, mark }`. A plain click on an item's link previews; modifier clicks keep
the browser's meaning; J/K/Esc; the order is the links' in the DOM. Table, phone and selection open the page.

Also, in short:

- `injectPeek()?.take(name)`: a mode whose items are buttons (the agenda's blocks) asks the list to preview one.

### `RecordHoverCard`

A record named in passing: title, status, two facts, after 450 ms or on focus; no acts. Props `name`, `record?: decl |
'auto'`, `doctype?`, `to?`; slot = the trigger. A `link` cell does it by itself for a registered DocType.

Also, in short:

- `readCard(decl, name)`: the hover card's data, cached per `doctype::name` (errors not cached).
- `forgetCards()`: drops that cache.

## Changing a field at once (decision 0022)

### `useRecordEdit`

One field of an existing record that stands alone (panel field, title, body text, setting), written on commit, with one
indicator, Undo, conflicts, others' saves and the network handled. Not fields valid only together or a new record
(`useDraft`), a list gesture, table rows (`defineList` `edit`).

```ts
const edit = useRecordDoor(view)                                                             // a DocType: from its declaration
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

Also, in short:

- `recordDoor(doctype)`: `boilerplate.api.edit.form` (fields with permissions and read-only reasons; with `meta: 1` also the DocType's meta as a record page reads it, its child tables after), `.set` (per-field answers), `.history`. Every door sends the value the person saw (`seen`).
- `memoryDoor({ row, fields, me?, why?, fieldWhy?, validate?, written?, history? })`: a door in memory; `door.behind(…)` simulates someone else's save.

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

Also, in short:

- `EditFieldText`: Internal: the Text Editor `EditField` draws (async; `modelValue`, `label`, `invalid?`, `placeholder?`, `ground?`). Use `EditField kind="texteditor"`. Empty, it reads «—» at rest on a record's panel (founding rule 10), nothing (or the page's hint) in a form; the hint («Write something…» or `placeholder`) shows only while it has the focus.
- `ChoiceSheet`: Internal: a phone's choice as a bottom sheet with «History of …» at its foot, drawn by `EditField`. Props `label`, `options`, `value`, `history?`; `v-model:open`; emits `choose`, `history`.

### `SaveIndicator`

The one place a surface says if its changes are saved: «Saving…», «Saved · Undo», «Not saved: why · Retry», «3 changes not
saved», conflict, offline, read-only reason. Props `state`, `compact?` (a row's mark); emits `undo`, `retry`.
`role="status"`. `<SaveIndicator :state="edit.state.value" @undo="edit.undo()" @retry="edit.flush()" />`

Also, in short:

- `FieldConflict`: The one conflict box: who, when, theirs/yours, «Keep theirs · Keep mine». Props `conflict { mine, theirs, by, at }`, `show?`, `label?`, `title?`, `variant: 'inline' | 'popover'`, `id?`, `busy?`; emits `keepTheirs`, `keepMine`.

### `LinkField`

Picks a linked record by its title: the one picker (`ChoicePick`, decision 0070) on a field's ground, with its label
and error — a click opens the list with its search on top; what is typed is a search, never a value. Props `doctype?`
(the one Link search, `linkSearch`: `search_link`, 20 rows) or `options?`, `filters?` (the server search narrowed: Frappe's filter dict or list, `LinkFilters` —
`{ is_active: 1 }`, `[['company', '=', company]]` — passed to `search_link`, and to a product's registered search;
the same filters in a new object search nothing again, a change searches again; they narrow what is offered, not the
value held), `label?`, `title?`, `create?` (`true`: the kind's own «New …», declared once in `registerRecord`'s `create`, offered only to who
may and only once that text's search found no same name — over the page, or as `FormDialog`'s detour inside a window; a
kind whose form asks only the name is made at once with «“…” created · Undo»; `(text) => …`: the page creates it), `words?
{ create? }`, `required?`, `placeholder?`, `emptyText?`, `error?`, `size?`, `ground?` (`form`), `id?`;
`v-model: string | null`. `EditField` passes its own `filters?` to the `LinkField` it draws for a Link; a declared
form's Link takes `FormFieldDecl.filters` (kit-forms.md).

```vue
<LinkField v-model="job.type" doctype="Job Type" :filters="{ is_active: 1 }" :label="__('Type')" />
```

Also, in short:

- `linkSearch(doctype, filters?) → (text) → Promise<LinkOption[]>`; `filters` are sent only when they narrow something.
- `linkOptions(rows)`: `search_link` rows as options.

### `SoftLinkField`

A soft link (decision 0037): a link while its module is on, the same facts by hand while off. Props `edit`, `field`,
`label`, `size?`; renders nothing without `info.soft`. Modes `off | linked | typed | empty`.

Also, in short:

- `softMode(info, link, twin)`: the mode.
- `softParts(mode, writing?)`: which parts it shows.
- `factsLine(values, facts)`: filled facts on one line.

### `FieldHistory`

«What was this before, and who changed it», beside a panel label, with «Put back». Props `label`, `load()`, `show`,
`now?`, `writable?`, `required?`; emits `put-back(value)`. `RecordPage` puts one per label when the door has `history`.

Also, in short:

- `FieldHistoryList`: Internal: the list inside `FieldHistory` and the phone sheet (same props, `heading?`, `phone?`; emits `put-back`).
- `FieldHistorySheet`: The phone's «Field history» sheet: props `fields`; `v-model:open`, `v-model:field`; emits `put-back(field, value)`. Drawn by `RecordPage`.
- `fieldHistory(versions, field, names)`: a field's past values.
- `historySentence(entry, show)`: one entry in words.
- `canPutBack(entry, now, same, required?)`: old differs from now and is not empty on a required field.

## Rows inside a record, each at once

Also, in short:

- `rowsDoor`: Rows of a record (a BOM's items, a checklist), each written at once: `rowsDoor({ record, rows, key?, fields, … })` → a door whose field names are `rowKey(row, field)`. Not a document's lines (`DataTable :lines`).
- `rowKey(row, field) → 'row:field'`.
- `splitRowKey(key) → { row, field }`.

### `useRowMarks`

`useRowMarks(edit, rows, fields) → { mark(row), retry(row) }`: a mark per row (saving, saved, failed with Retry) instead of
one indicator; drawn by `LineMark` or `SaveIndicator compact`.

Also, in short:

- `rowMarkOf(fields, { slow?, fresh? })`: the rule behind it.
- `SAVED_MS`: 3000 ms of «Saved»: the kit's one time, for a row, a line saved at once and a table's cell.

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
`validate?(draft, outcome)`, `label?`, `focus?`, `keepCopy?` (offered back by `DraftCopy`), `guard?` (`true`: the one
question before leaving, windows.md), `outcome?` (`'save'`), `sendUnchanged?`, `ask?`, `errorKey?`, `timing?`, `tables?` (`{ key?, changed?(n)
}`, rows by `line_id`, then `name`).
Returns `draft`, `name`, `what`, `dirty`, `unsaved`, `unsavedWords`, `valueAt`, `changed`, `errors`, `summary`, `showSummary`,
`formError`, `state`, `saving`, `slow`, `nothing`, `conflicts`, `labelOf`, `keepTheirs`, `keepMine`, `copy`, `id(field)`,
`bind(field)` (`{ id, error, data-field }`), `onFocusout`, `focus`, `focusFirstError`, `registerSummary`, `save(outcome) →
{ ok, name?, title?, unchanged?, cancelled? }`, `validateNow`, `discard()` (returns an undo), `reset`, `next(keep)`,
`resume`, `dropCopy`, `leave`, `outcome()`.
Errors show after submit, then live; past `LONG_SAVE_MS` «This takes a moment…»; offline keeps what was written.
**House style:** Save is never disabled (`edit-rules`). **Gotcha:** `save` throws without `doctype` and `door`. Not a
field form sent by one act on site, kept on the device across a reload without a question: `useKeptDraft`
([kit-display.md](kit-display.md#usekeptdraft)).

Also, in short:

- `serverDoor(doctype)`: `boilerplate.api.edit.save` (create or write, per-field refusals, conflicts). The default.
- `frappeDoor(doctype)`: creates only, via `frappe.client.insert`, for Frappe DocTypes that are no app resource.
- `refusalOf(error, fields)`: a server error as per-field refusals, for a `DraftDoor` of your own.
- `LONG_SAVE_MS`: 3000 ms before «This takes a moment…». `FormDialog`: [kit-forms.md](kit-forms.md#formdialog).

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

Also, in short:

- `DraftConflicts`: Props `draft`, `label?`, `show?`: the draft's conflicts as `FieldConflict`s, focused when they appear. `FormDialog` draws it; an edit page places it.
- `BulkEditDialog`: Internal: «Edit…» on a selection, drawn by the collection's and `DataTable`'s `bulkEdit`. Declare `bulkEdit: [fields]` in `defineList` rather than a dialog that loops writes.

## Duplicating

Also, in short:

- `copyValues(values, skip)`: a duplicate's start — never `NEVER_COPIED` nor `skip`; lines as new. Nothing exists until Save.
- `copyNote(title, notCopied)`: «Copy of Q-0142. Not copied: number, status.»
- `noCopyFields(fields)`: fields marked No Copy.
- `NEVER_COPIED`: `name`, docstatus, `amended_from`.

## Undo and delete

### `usePageUndo`

The page's one undo stack every door records into. `push(label, { undo, redo })` (a write done), `start(label)` →
`ticket.done(part)` (to come), `batch(label, fn)`, `undo(step?)`, `redo()`, `canUndo`, `canRedo`, `undoLabel`, `redoLabel`, `last`, `clear`, `onStep`, `version`,
`action(step)` (a toast's Undo); `push(…, { quiet })` adds no toast. One stack
per route, depth 20; Ctrl/⌘+Z, Ctrl/⌘+Shift+Z (not in fields, grids, dialogs); refused offline.

Also, in short:

- `deleteWithUndo({ door, names, title?, ask?, undo, gone?, back? }) → { deleted, refused } | null`: deletes at once with «Deleted X · Undo» (10 s). Asks first only when something would not come back, or past `CONFIRM_OVER` (then typed when big); refused offline. **Must:** no `frappe.client.delete` from a page.
- `recordDeleteDoor(doctype)`: `plan`/`delete`/`restore` via `boilerplate.api.edit`; `deleteForGood`.
- `askDelete(question)`: asks a `DeleteQuestion` (confirm or typed).
- `deleteQuestion(plan, count, title?, ask?)`: null, confirm or typed.
- `CONFIRM_OVER`: 100 records.

## Drawing a control of your own: the pure core

From `@/kit/edit/<module>`, for a control the kit lacks.

Also, in short:

- `pickerFormat()`: the site's date format for every `DatePicker` (`:format="pickerFormat()"`, required by `edit-rules`).
- `formatValue(kind, value, options?)`: number, money, percent, date(-time), time, duration as the site writes it (`precision`, `currency`, `min`, `max`, `formats`, `today`, `userZone`, `siteZone`). **Must:** no `toLocaleString` / `Intl.NumberFormat` in a page.
- `parseValue(kind, text, options?)`: `{ ok, value }` or `{ ok: false, error }`; empty is `null`, never 0.
- `showValue(kind, value)`: `formatValue` with «—» for empty.
- `readOnlyText(reason, now?)`: a reason (permission, cancelled, workflow, submitted, locked, archived, level, once, rule, computed, fetched) in words; with `readOnlyFrom(raw)`.
- `sameValue(a, b)`: equal as a field sees it (null, undefined, '' alike).
- `saveLabel(state) → { text, action: 'undo' | 'retry' | null, actionLabel, tone }`: the indicator's words.
- `initialSave(mode?, readOnly?)` + `saveReducer(state, event)`: the save state machine (idle, dirty, pending, saving, saved, error, conflict, offline, readonly) for your own door.
- `refuseOffline(words?)`: says the sentence and returns true when offline.
- `zoneHint(value, zones?)`: «11:30 Rome time» when zones differ.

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

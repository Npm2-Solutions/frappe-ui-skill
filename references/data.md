# Data fetching (frappe-ui 1.3.0)

**Contents**
- [1. Which one to use](#1-which-one-to-use)
- [2. Shared rules](#2-shared-rules)
- [3. useCall](#3-usecall)
- [4. useList](#4-uselist)
- [5. useDoc](#5-usedoc)
- [6. useDoctype](#6-usedoctype)
- [7. useNewDoc](#7-usenewdoc)
- [8. Internals (not exported)](#8-internals-not-exported)
- [9. v1 resources (frozen)](#9-v1-resources-frozen)
- [10. Transports and config](#10-transports-and-config)
- [11. Gotchas (ranked)](#11-gotchas-ranked)

> **In an NPM2 product** (AGENTS.md rule 6):
> - pages read records through the kit (`useCollection`, `useRecord`) and write only through its doors
>   (`useRecordEdit`, `useDraft`, `list.change`, the grid's `write`): a page that calls `setValue.submit`,
>   `useDoctype(…).setValue` or `frappe.client.set_value`/`save`/`insert` fails `edit-rules.spec.ts` (founding rule 12);
> - the app's own methods: in a component `useCall({ url: callUrl('api.jobs.board') })` (`callUrl` from `@/utils/api`
>   gives the v2 URL with the app's name: `/api/v2/method/<app>.api.jobs.board`); in a handler `get` / `post` from
>   `@/utils/api`, wrapped in `attempt()`, which toasts the server's words and never throws:
>   `const { ok, data } = await attempt(() => post('api.jobs.assign', { job, tech }), __('Assigned'))`.
>   Never a URL written by hand nor frappe-ui's `call()`: `get`/`post` also send an ended session to the login.
> - **what changes elsewhere arrives by itself** (decision 0107): a whole list and a record's page follow alone, and so
>   do `useReport`, `useReportTiles`, a record's counters and Home's «Assigned to you». Anything else that reads by
>   itself (a `useCall`, a part of a page, a dashboard) follows with
>   `useLive(read, { doctypes: ['Sales Invoice'], events: [EVENTS.x] })` from `@/realtime/useLive`: one read per wave
>   (1 s after the last change), none while the tab is hidden (one when it is shown), one after a reconnection, one a
>   minute while the socket is down. That read is quiet: the numbers shown stay until the new ones land, no skeleton.
>   Never `socket.on('list_update')` nor `subscribeDoctype` by hand in a page. `localStorage['npm2.realtime.debug'] = '1'`
>   logs every event and room in the console.
> - **on the server, a signal, never the data**: a field a list or a page shows, written without `save()`
>   (`frappe.db.set_value`, `db_set`, a night job), is told with `npm2_core.realtime.changed(doctype, name)` (Frappe's own
>   `doc_update` and `list_update`); an event of the app goes with `to_person`, `to_people`, `to_record`, `to_kind` or
>   `to_everyone`, named `<app>:<event>`, after the commit, carrying nothing the room may not read. Frappe's rooms only
>   (record, DocType, person, company): for a role, each of its people.
>
> The rest of this file is the library under the kit, and for apps without it.

Every way frappe-ui talks to a Frappe server. Source: `src/data-fetching/`, `src/resources/`, `src/utils/{call,frappeRequest,request,config,plugin}.ts`.


## 1. Which one to use

| Need | Use | Endpoint |
|---|---|---|
| A list, "load more" paging, reactive filters (numbered pages: §4) | `useList` | `GET /api/v2/document/<dt>` |
| The total for a filter; a record copied as a new draft | `useCall` (§3) | `GET /api/v2/doctype/<dt>/count`, `GET /api/v2/document/<dt>/<name>/copy` |
| One record, shared, edit fields, call its methods | `useDoc` | `GET/PUT/DELETE /api/v2/document/<dt>/<name>`, `POST …/method/<m>` |
| A "new record" form | `useNewDoc` | `POST /api/v2/document/<dt>` |
| Writes on many rows without loading them | `useDoctype` | as above; `POST /api/v2/method/<dt>/<method>` |
| Any whitelisted method, read (auto) or action (`submit`) | `useCall` on `/api/v2/method/<dotted.path>` (NPM2: `callUrl('api.x.y')`) | `url` + `method` |
| One-off call in a handler | NPM2: `get`/`post('api.x.y', args)` in `attempt()` (`@/utils/api`); elsewhere `call('app.module.fn', args)` | `/api/method/<path>` → `message` |
| Old code / Options API | `createResource` & co. (frozen through 1.x, §9) | via `resourceFetcher` |

Exported: `useCall`, `useList`, `useDoc`, `useDoctype`, `useNewDoc`, `FrappeResponseError`, types (`UseListOptions`, `Filters`, `UseCallOptions`, `CacheKey`…), the v1 `create*`/`getCached*` resources, `getLocal`/`saveLocal`/`deleteLocal`, `resourcesPlugin`, `onDocUpdate`, `call`, `frappeRequest`, `FrappeResourceError` (type). **Not exported**: `useAction`, `useIsolatedCall`, `useFrappeFetch`, `request`, `docStore`, `listStore`, `idbStore`, `writeGate`.

## 2. Shared rules

| Rule | v2 (`use*`) | v1 / `call` / `frappeRequest` |
|---|---|---|
| Returned object | `reactive({...})`: read `x.data`, `x.loading` — never `.value`, do not destructure | same |
| Unwrapping | reads `response.data` (`/api/v2` shape, `useCall.ts:207`) | `body.message` (whole body if it has `docs`) |
| Dotted names | `url` used as-is (+ `baseUrl`) | `/api/method/` prefixed to a bare name (`frappeRequest.ts:125`) |
| Headers | JSON, `X-Frappe-Site-Name`, `X-Frappe-CSRF-Token` when `window.csrf_token` is set, then `setConfig('requestHeaders')` (object or function per request) | same + `requestBaseUrl` |
| Error | `FrappeResponseError` (class, `instanceof` works): `message = "<type>: <message>"`, `.title`, `.type`, `.exception`, `.indicator` (`useFrappeFetch.ts:180-233`) | `FrappeResourceError` (type over plain `Error`, no `instanceof`): `.messages[]`, `.exc_type`, `.exc`, `.status` |
| Actions vs reads | `submit()` **rejects**; `execute`/`fetch`/`reload` **resolve** (`null`) — read `error` | all reject |
| `docs` side channel | any response with `docs: [...]` updates `docStore` + every `useList` of the doctype | updates v1 resources |
| IndexedDB cache | opt-in `cacheKey`, namespaced per signed-in user; another user's keys are purged on first access (`utils.ts:100-173`); docs always cached | opt-in `cache`, **not** per user |
| Realtime | none | `realtime: true` + a `$socket` |
| Dates | naive strings in the site's zone; NPM2 shows them through `kit/format.ts` (founding rule 6; the library's `dayjsLocal`: [setup-and-tokens.md «Dates»](setup-and-tokens.md#dates-dayjs-dayjslocal-dayjssystem-srcutilsdayjsts)) | same |

**Showing a server error.** `errors[0].message` is what `frappe.throw` got, as `"<Type>: <message>"`, and may hold HTML;
`ErrorMessage` (also used by `dialog.*` for a rejected `onConfirm`) shows it whole. In NPM2 the words a person reads are
`errorMessage(e, fallback?)` from `@/utils/api` (what `attempt()` toasts): the server's words without the type and the
tags, a lost connection or a server not answering said in words, translated. Never a helper of one's own.

## 3. useCall

A call to any URL (usually `/api/v2/method/<dotted.path>`), as an auto read or a `submit()` action. `import { useCall } from 'frappe-ui'`. Options (`useCall/types.ts`, defaults `useCall.ts:40-55`):

| Option | Default | Notes |
|---|---|---|
| `url` | — | `string \| Ref<string>`, prefixed by `baseUrl` |
| `method` | `'GET'` | GET: params in the query (objects JSON-encoded, empty skipped); others: JSON body |
| `params` | — | object or getter; a getter is reactive only with `refetch: true` |
| `immediate` | **`true`** | fires on creation — POST too |
| `refetch` | `false` | re-send when url/params change |
| `cacheKey` | — | shows the IndexedDB copy while loading / on error |
| `staleOnError` | `false` | keep cache on a *network* error only, never on `FrappeResponseError` |
| `initialData`, `baseUrl` | — | |
| `transform` | — | runs on fresh and cached data; returning `undefined` keeps the input |
| `beforeSubmit(params)` | — | throw to cancel: no request, `submit()` rejects |
| `onSuccess` / `onError` | — | every request; a throw inside is swallowed to `console.error` |

Returned: `data` (`T \| null`), `error`, `loading`, `isFetching`, `isFinished`, `canAbort`, `aborted`, `url`, `params`, `promise`, `abort()`, `execute()`/`fetch()`/`reload()` (resolve), `submit(params?)` (rejects on failure), `reset()`.

```ts
import { callUrl } from '@/utils/api'   // NPM2; elsewhere write '/api/v2/method/<app>.api.project_stats'
const stats = useCall<Stats>({ url: callUrl('api.projects.stats'),
  params: () => ({ project: project.value }), refetch: true })
const close = useCall<void, { name: string }>({ url: callUrl('api.projects.close'),
  method: 'POST', immediate: false })
async function onClose() {
  try { await close.submit({ name: project.value }); stats.reload() } catch (e) { /* FrappeResponseError */ }
}
```

Gotchas
- A v1 URL (`/api/method/x`) answers `{message}` → `data` is `null`, no error. Use `callUrl('api.x')` (NPM2) or `/api/v2/method/x`.
- `submit(params)` stores them: they **override `params` for every later request** until `reset()` (`useCall.ts:248`).
- **A failed refresh blanks `data`** (VueUse resets it to `initialData || null`; `staleOnError` skips server errors). Keep the last good value yourself: `onSuccess: (d) => (last.value = d)`; skeleton `loading && !last`, error inline beside `last`. `useList` and `useDoc` keep theirs.
- One `useCall` = one request at a time: a second `execute`/`submit` aborts the first, whose `submit()` rejects. For concurrent writes use `useDoctype`/`useDoc` members.

**Two more v2 endpoints a list page needs** (`frappe/api/v2.py:277-321`):

| Need | Endpoint | Answers |
|---|---|---|
| Total for the filters ("1–50 of 1,284") | `GET /api/v2/doctype/<dt>/count` + `filters` (`or_filters`, `distinct`) | `data: number`. With a `limit` it may answer `null` (1 s timeout): leave it out |
| A record as a new draft ("Duplicate") | `GET /api/v2/document/<dt>/<name>/copy` | `data: {...}` with name, owner, dates, docstatus cleared (also child rows). `no_copy` fields are **kept** — clear them yourself |

```ts
const filters = computed(() => (status.value ? { status: status.value } : {}))   // the same object useList gets
const total = useCall<number>({ url: '/api/v2/doctype/Job/count', params: () => ({ filters: filters.value }), refetch: true })
const copy = useCall<Job>({ url: computed(() => `/api/v2/document/Job/${encodeURIComponent(source.value)}/copy`), immediate: false })
```
The count endpoint does not add `%…%` to `like` nor drop empty values as `useList` does: build the filter ready-made and give the same object to both.

## 4. useList

A paged, filtered list of one doctype; rows stay in sync with `useDoc`/`useDoctype` writes. `import { useList } from 'frappe-ui'`. Options (`useList/types.ts`):

| Option | Default | Notes |
|---|---|---|
| `doctype` | — | |
| `fields` | server default | `keyof T`, `'link.field'`, `'f as alias'`, `{child_table: [fields]}`, `'*'` |
| `filters` | — | `{ field: value \| [op, value] }` or `[field, op, value][]`; values may be refs/getters |
| `orderBy` | — | `'field asc\|desc'`, ref or getter |
| `start` / `limit` | `0` / **`20`** | read once |
| `groupBy`, `parent`, `debug`, `url` | — | |
| `immediate` | `true` | |
| `refetch` | **`true`** | refetch on URL change and after `insert`/`setValue`/`delete` |
| `cacheKey`, `staleOnError`, `initialData`, `transform`, `onSuccess`, `onError`, `baseUrl` | | as `useCall`; `transform` gets the row array |

Returned: `data` (`T[] \| null`), `hasNextPage`, `hasPreviousPage`, `start`, `limit` (readonly), `error`, `loading`, …, `next()`, `previous()`, `reload()`, `updateRow(doc)`, `removeRow(name)`, and `insert`, `setValue` (`{ name, ...fields }`, `isLoading(name)`), `delete` (`{ name }`), each `{ data, error, loading, isLoading, submit }`.

Filters (`utils.ts:34-85`): `{ status: 'Open' }`, `{ priority: ['in', ['High','Urgent']] }`, `{ subject: ['like', q] }`, or tuples `[['date', '>=', a], ['date', '<=', b]]` (two conditions on one field need tuples). `like`: `%…%` added when absent, an empty value **drops the filter**.

```ts
const tasks = useList<Task>({ doctype: 'Task', fields: ['name', 'subject', 'status'],
  filters: () => ({ subject: ['like', search.value] }), orderBy: 'modified desc', limit: 50 })
// <div v-for="t in tasks.data" :key="t.name">…  <Button v-if="tasks.hasNextPage" @click="tasks.next()">Load more</Button>
```

Gotchas
- **Paging appends and `start` never resets.** Any response with `start > 0` is concatenated (`useList.ts:403-406`); only `next()`/`previous()` move `start`. After `next()`, a filter/sort change, `reload()` or a write refetches the current `start` and appends again → duplicates or rows of the old filter. The working pattern — walk back in the same tick:
  ```ts
  const toFirstPage = () => { while (jobs.hasPreviousPage) jobs.previous() }
  watch([filters, sort], toFirstPage, { flush: 'sync' })            // before the list's own watcher
  const refresh = () => (jobs.hasPreviousPage ? toFirstPage() : jobs.reload())
  ```
  With pages loaded, write through `useDoctype(dt).setValue/delete` (no refetch, §6) and `refresh()` after an insert.
- **Numbered pages** are not possible with `useList`: `useCall` on `/api/v2/document/<dt>` with `params: () => ({ fields, filters, order_by, start: page * size, limit: size })`, `refetch: true`; total from the count endpoint (§3); `reload()` after a write.
- `updateRow` only changes keys the row has: a field not in `fields` never appears.
- Inserts from `useNewDoc`/`useDoctype` reach no `useList`: `reload()` them.
- Every `useList` stays in a global store for good (`listStore.ts:21-24`). Row `name` is a string.

## 5. useDoc

One document: reactive `doc`, field writes, delete, controller methods; shared by every `useDoc`/`useList` that holds it. `import { useDoc } from 'frappe-ui'`. Options (`useDoc.ts:66-75`):

| Option | Default | Notes |
|---|---|---|
| `doctype` | — | |
| `name` | — | `MaybeRefOrGetter<string>`: reloads on change; empty = no request |
| `methods` | `{}` | `{ key: 'method_name' \| { name, ...UseCallOptions } }` → members with `submit()` only, never auto-fire |
| `immediate` | `true` | |
| `staleOnError` | `false` | |
| `transform` | — | a throw makes `doc` `null` |
| `baseUrl`, `url` | | `url` replaces the GET URL only |

Returned: `doc` (`T \| null`), `error`, `loading`, …, `reload()`, `setValue.submit(fields)` (PUT), `delete.submit()`, `onSuccess(cb)` (a member you call; returns unsubscribe), one member per `methods` key (`POST …/method/<m>`).

```ts
const task = useDoc<Task, { complete: (p: { note: string }) => void }>({
  doctype: 'Task', name: () => route.params.name as string, methods: { complete: 'mark_complete' } })
await task.setValue.submit({ status: 'Working' })   // rejects on failure
```

Gotchas
- `doc` is the shared store object (`docStore.ts:97-116`): `task.doc.x = …` changes it for every reader and saves nothing. Edit a local copy and send it.
- Docs are always cached in IndexedDB (per user) and the cached copy shows first; 5-min freshness.
- A `methods` key named like a built-in (`doc`, `reload`, `setValue`, `delete`…) throws at setup.
- **`useDoc().setValue` is optimistic** (`useDoc.ts:199-277`): values land in the store and list rows at once; a failure reverts the chain of pending writes and rejects. **`useList().setValue` and `useDoctype().setValue` are not**: a control bound through them snaps back until the response. On the kit, `EditField` + `useRecordEdit` decide this (founding rule 12).

## 6. useDoctype

Writes on a doctype without loading the documents: row buttons, bulk actions. Concurrent submits are fine. `useDoctype<T>(doctype, { baseUrl? })`.

| Member | `submit(...)` | Request | Store effect | `isLoading` |
|---|---|---|---|---|
| `insert` | `values` | POST `/api/v2/document/<dt>` | none | `isLoading()` |
| `setValue` | `{ name, ...fields }` | PUT `…/<name>` | docStore + all lists | `(name)` |
| `delete` | `{ name }` | DELETE `…/<name>` | removes row everywhere | `(name)` |
| `runDocMethod` | `{ name, method, params?, validate? }` | POST `…/<name>/method/<m>` | via `docs` | `(name, method)` |
| `runMethod` | `{ method, params?, validate? }` | POST `/api/v2/method/<dt>/<m>` | via `docs` | `(method)` |

Each also has `data`, `error`, `loading` (newest submit wins; a failure keeps the last good `data`). `validate: () => 'message'` rejects before sending.

## 7. useNewDoc

A create form bound to a draft. `useNewDoc<T>(doctype, initialValues = {}, options = {})`; options: `baseUrl`, `initialData`, `transform`, `beforeSubmit`, `onSuccess`, `onError`.
Returned: `doc` (bind `v-model="nd.doc.field"`), `submit()` → `{ doctype, ...created }` (rejects on failure or no `name`), plus the `useCall` shape.
```ts
const nd = useNewDoc<Task>('Task', { subject: '', status: 'Open' })
async function create() { const t = await nd.submit(); router.push(`/tasks/${t.name}`) }
```
Gotchas: the draft is not cleared after `submit`; no list refreshes; `name` is always a string (also autoincrement).

## 8. Internals (not exported)

- `useFrappeFetch` — VueUse `createFetch`: JSON, `docs` routing, `errors[0]` → `FrappeResponseError`.
- `useAction` — behind `useDoctype` and `useList` writes: one private `useCall` per submit, `isLoading(key)`.
- `useIsolatedCall` — the full `useCall` surface behind `useDoc` writes and `useNewDoc`; `immediate: false`.
- `docStore` (one ref per `doctype/name`, IndexedDB then server, deletes seal), `listStore`, `idbStore` (in-memory fallback), `writeGate` (an earlier response cannot overwrite a later write).

## 9. v1 resources (frozen)

`createResource`, `createListResource`, `createDocumentResource` (and `getCached*`): Options-API code, frozen through 1.x,
never in new code (the kit and §1 cover every case); their options are in the package (`src/resources/`). Met in old
code: they need `setConfig('resourceFetcher', …)` (NPM2's `main.ts` sets it), their `fetch()`/`submit()` reject, and
`createListResource` filters are not reactive (`update()` then `reload()`).

## 10. Transports and config

- `call(method, args = {}, { headers?, onError? })` — POST through `frappeRequest`, resolves `message`. **POST only** (`call.ts:29-32`): a method whitelisted with `methods=["GET"]` answers 403. Use `frappeRequest({ url, method: 'GET', params })` (params through `String()`) or `useCall` on `/api/v2/method/…`.
- `frappeRequest(options)` — `url`, `method` (**`POST`**), `params`, `headers`, `responseType`, `signal`, `credentials`, `onError`, `onServerMessages`. Non-2xx → `FrappeResourceError` with `messages` from `_server_messages` + `message`.
- `setConfig(key, value)` keys (`config.ts`): `resourceFetcher`, `defaultDoc{Get,Insert,Update,Delete}Url`, `defaultRunDocMethodUrl`, `defaultListUrl`, `fallbackErrorHandler`, `serverMessagesHandler`, `requestBaseUrl`, `requestHeaders`, `systemTimezone`, `localTimezone`, `maxFileSize`, `uploadChunkSize` (bytes, Frappe v17+, inputs.md §20). They affect the v1 layer, except `requestHeaders`, which the v2 composables also send (`useFrappeFetch.ts:259-267`); for the rest use their `baseUrl`.
- `app.use(FrappeUI, { resources?: boolean })` — Options API `resources:` + `this.$resources`; off by default (a component with `resources:` then throws). `config`, `call`, `socketio` are gone; reading `this.$socket`/`this.$call` throws.
- `onDocUpdate(socket, doctype, cb(name))` — subscribes and calls `cb` on `list_update`. Bring your own socket.io client.

## 11. Gotchas (ranked)

1. `useCall` needs `/api/v2/...`: a v1 URL gives `data: null`, no error (`useCall.ts:207`).
2. `useCall` fires on creation, POST included: `immediate: false` for actions (`useCall.ts:44`).
3. `useList` paging appends and `start` never resets (§4 pattern).
4. `submit()` rejects, `reload()` resolves: `try/catch` actions, read `error` after reads.
5. `useDoc().doc` is shared and cached: never mutate it as form state.
6. Inserts do not reach existing lists: reload them.
7. `like` with an empty value drops the filter.
8. v2 error = `FrappeResponseError` (`instanceof`, `"<type>: <message>"`, may hold HTML — NPM2: `errorMessage()` §2); v1 = `FrappeResourceError` (`.messages[]`).
9. A failed `useCall` reload blanks `data`; keep the last good value in `onSuccess`.
10. `call()` is POST only (§10); in NPM2 use `get`/`post` from `@/utils/api`.

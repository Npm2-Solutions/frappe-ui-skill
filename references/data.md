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
- [9. v1: createResource](#9-v1-createresource)
- [10. v1: createListResource](#10-v1-createlistresource)
- [11. v1: createDocumentResource](#11-v1-createdocumentresource)
- [12. Transports and config](#12-transports-and-config)
- [13. Gotchas (ranked)](#13-gotchas-ranked)

> **In an NPM2 product on the kit** pages read through the kit (`useCollection`, `useRecord`) and write only
> through its doors (`useRecordEdit`, `useDraft`, `list.change`, a lines door's `write`): a page that calls
> `setValue.submit`, `useDoctype(…).setValue` or `frappe.client.set_value`/`save`/`insert` fails
> `edit-rules.spec.ts` (founding rule 12). This file is the library under the kit, and for apps without it.

Every way frappe-ui talks to a Frappe server. Source: `src/data-fetching/`, `src/resources/`, `src/utils/{call,frappeRequest,request,config,plugin}.ts`.


## 1. Which one to use

| Need | Use | Endpoint |
|---|---|---|
| A list, "load more" paging, reactive filters (numbered pages: §4) | `useList` | `GET /api/v2/document/<dt>` |
| The total for a filter; a record copied as a new draft | `useCall` (§3) | `GET /api/v2/doctype/<dt>/count`, `GET /api/v2/document/<dt>/<name>/copy` |
| One record, shared, edit fields, call its methods | `useDoc` | `GET/PUT/DELETE /api/v2/document/<dt>/<name>`, `POST …/method/<m>` |
| A "new record" form | `useNewDoc` | `POST /api/v2/document/<dt>` |
| Writes on many rows without loading them | `useDoctype` | as above; `POST /api/v2/method/<dt>/<method>` |
| Any whitelisted method, read (auto) or action (`submit`) | `useCall` on `/api/v2/method/<dotted.path>` | `url` + `method` |
| One-off call in a handler | `call('app.module.fn', args)` | `POST /api/method/<path>` → `message` |
| Old code / Options API | `createResource` & co. (frozen through 1.x) | via `resourceFetcher` |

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
| Dates | naive strings in the site's zone: show through `dayjsLocal` ([setup-and-tokens.md «Dates»](setup-and-tokens.md#dates-dayjs-dayjslocal-dayjssystem-srcutilsdayjsts)) | same |

**Showing a server error.** `errors[0].message` is what `frappe.throw` got and may hold HTML. `ErrorMessage` (also used by `dialog.*` for a rejected `onConfirm`) shows the whole `"ValidationError: …"`. For words a person reads, strip type and tags:
```ts
import { FrappeResponseError } from 'frappe-ui'
export function serverMessage(e: unknown, fallback: string): string {
  if (!(e instanceof FrappeResponseError)) return fallback     // network, abort, your own throw
  const head = `${e.type}: `
  if (!e.message.startsWith(head)) return fallback             // the server sent no message
  const text = new DOMParser().parseFromString(e.message.slice(head.length), 'text/html').body.textContent
  return text?.trim() || fallback
}
```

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
const stats = useCall<Stats>({ url: '/api/v2/method/myapp.api.project_stats',
  params: () => ({ project: project.value }), refetch: true })
const close = useCall<void, { name: string }>({ url: '/api/v2/method/myapp.api.close_project',
  method: 'POST', immediate: false })
async function onClose() {
  try { await close.submit({ name: project.value }); stats.reload() } catch (e) { /* FrappeResponseError */ }
}
```

Gotchas
- A v1 URL (`/api/method/x`) answers `{message}` → `data` is `null`, no error. Use `/api/v2/method/x` or `call()`.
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

## 9. v1: createResource

Legacy and Options-API code; frozen through 1.x. `createResource(options | url, vm?)`.

**Required setup**: the default fetcher is the bare `request` (GET, no `/api/method/`, no CSRF) — call `setConfig('resourceFetcher', frappeRequest)` once (`resources.js:57-58`).

| Option | Notes |
|---|---|
| `url` | dotted method or path |
| `method` | `frappeRequest` defaults to `POST` |
| `params` / `makeParams(params)` | static (not reactive) / per fetch, `this = vm` |
| `auto` | fetch on creation; a string `options` = `{ url, auto: true }` |
| `cache` | string \| array: global instance + IndexedDB copy |
| `debounce` | ms |
| `initialData`, `transform` | `transform` returning `null`/`undefined` keeps data |
| `validate(params)` | return a string (or throw) to fail before sending |
| `beforeSubmit`, `onFetch`, `onSuccess`, `onData`, `onError` | `this = vm` |
| other keys | forwarded to the fetcher (`headers`…) |

Returned: `data`, `previousData`, `loading`, `fetched`, `error`, `params`, `fetch(params?, tempOptions?)` = `reload` = `submit`, `abort()`, `reset()`, `update({...})`, `setData(data | fn)`. A DOM `Event` as params is ignored, so `@click="r.submit"` works.

Gotchas
- With `cache`, a second `createResource` with the same key returns the **first** instance (and its callbacks).
- `fetch()` rejects: a failing `auto` resource leaves an unhandled rejection. On error `data` falls back to `previousData`. No `onError` → `setConfig('fallbackErrorHandler')`.
- `request` GET params use `String(value)`: objects become `"[object Object]"`; JSON-encode filters.

## 10. v1: createListResource

Options: `doctype` (required), `fields`, `filters`, `orFilters`, `orderBy`, `start`, `pageLength` (20), `groupBy`, `parent`, `url` (default `frappe.client.get_list`), `cache`, `auto`, `transform`, `realtime`, `onSuccess`, `onError`, `onData`, and `{ onSuccess, onError }` per action: `fetchOne`, `insert`, `setValue`, `delete`, `runDocMethod`.
Returned: `data`, `originalData`, `dataMap`, `getRow(name)`, `hasNextPage`, `next()`, `previous()`, `reload()` (refetches all loaded pages), `update(partial)` (does **not** refetch), `setData`, and `fetchOne`, `insert`, `setValue`, `delete`, `runDocMethod` (each `.submit`).
Gotchas: filters are not reactive — `update()` then `reload()`; `insert`/`delete` refetch the current `start`, which appends when paged.

## 11. v1: createDocumentResource

Options: `doctype`, `name` (both required, else `undefined`), `auto` (**`true`**), `whitelistedMethods`, `transform`, `realtime`, `debounce` (500, for `setValueDebounced`), `onSuccess`, `onError`, `setValue: {…}`, `delete: {…}`.
Returned: `doc`, `originalDoc`, `isDirty`, `setValue.submit(fields)` (optimistic, reverted on error), `setValueDebounced`, `save.submit()` (changed fields only), `delete.submit()`, `reload()`, `setDoc()`, one resource per whitelisted method.
Gotcha: cached globally by `[doctype, name]`: a second call returns the first instance with the first caller's options.

## 12. Transports and config

- `call(method, args = {}, { headers?, onError? })` — POST through `frappeRequest`, resolves `message`. **POST only** (`call.ts:29-32`): a method whitelisted with `methods=["GET"]` answers 403. Use `frappeRequest({ url, method: 'GET', params })` (params through `String()`) or `useCall` on `/api/v2/method/…`.
- `frappeRequest(options)` — `url`, `method` (**`POST`**), `params`, `headers`, `responseType`, `signal`, `credentials`, `onError`, `onServerMessages`. Non-2xx → `FrappeResourceError` with `messages` from `_server_messages` + `message`.
- `setConfig(key, value)` keys (`config.ts`): `resourceFetcher`, `defaultDoc{Get,Insert,Update,Delete}Url`, `defaultRunDocMethodUrl`, `defaultListUrl`, `fallbackErrorHandler`, `serverMessagesHandler`, `requestBaseUrl`, `requestHeaders`, `systemTimezone`, `localTimezone`, `maxFileSize`, `uploadChunkSize` (bytes, Frappe v17+, inputs.md §20). They affect the v1 layer, except `requestHeaders`, which the v2 composables also send (`useFrappeFetch.ts:259-267`); for the rest use their `baseUrl`.
- `app.use(FrappeUI, { resources?: boolean })` — Options API `resources:` + `this.$resources`; off by default (a component with `resources:` then throws). `config`, `call`, `socketio` are gone; reading `this.$socket`/`this.$call` throws.
- `onDocUpdate(socket, doctype, cb(name))` — subscribes and calls `cb` on `list_update`. Bring your own socket.io client.

## 13. Gotchas (ranked)

1. `useCall` needs `/api/v2/...`: a v1 URL gives `data: null`, no error (`useCall.ts:207`).
2. `useCall` fires on creation, POST included: `immediate: false` for actions (`useCall.ts:44`).
3. `useList` paging appends and `start` never resets (§4 pattern).
4. `createResource` & co. need `setConfig('resourceFetcher', frappeRequest)`.
5. `submit()` rejects, `reload()` resolves: `try/catch` actions, read `error` after reads.
6. `useDoc().doc` is shared and cached: never mutate it as form state.
7. Inserts do not reach existing lists: reload them.
8. `like` with an empty value drops the filter.
9. v2 error = `FrappeResponseError` (`instanceof`, `"<type>: <message>"`, may hold HTML — `serverMessage()` §2); v1 = `FrappeResourceError` (`.messages[]`).
10. A failed `useCall` reload blanks `data`; keep the last good value in `onSuccess`.
11. `call()` is POST only (§12).

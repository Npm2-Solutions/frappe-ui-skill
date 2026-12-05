# Editors, experimental and icons (frappe-ui 1.3.0)

**Contents**
- [1. Rich text: pick the pieces](#1-rich-text-pick-the-pieces)
- [2. Editor and useEditor](#2-editor-and-useeditor)
- [3. EditorContent, menus, drop zone](#3-editorcontent-menus-drop-zone)
- [4. Kits (kits.ts)](#4-kits-kitsts)
- [5. Extensions and triggers](#5-extensions-and-triggers)
- [6. Uploads](#6-uploads)
- [7. Menu items and presets (menu.ts)](#7-menu-items-and-presets-menuts)
- [8. Code editor frappe-ui/code-editor](#8-code-editor-frappe-uicode-editor)
- [9. frappe-ui/experimental (experimental.ts)](#9-frappe-uiexperimental-experimentalts)
- [10. frappe-ui/icons](#10-frappe-uiicons)
- [11. Gotchas (ranked)](#11-gotchas-ranked)

The rich-text editor `frappe-ui/editor` (TipTap 3), the code editor `frappe-ui/code-editor` (CodeMirror 6), `frappe-ui/experimental`, `frappe-ui/icons`. Source: `src/molecules/{editor,code-editor}/`, `experimental.ts`.

## 1. Rich text: pick the pieces

Comments, descriptions, notes, articles. The v0 `TextEditor` is gone (an import fails at build time).

Every editor name imports from `frappe-ui/editor` (which loads its CSS). `<Editor>` is **renderless**: it owns the TipTap instance, `v-model`, placeholder and uploads, and renders only its slot. Place `EditorContent` and menus inside; they inject the editor.

```vue
<script setup lang="ts">
const extensions = [RichTextKit.configure({ mention: { items: people } })]
const uploadFunction: UploadFunction = (file, opts) => upload(file, { doctype: 'Task', docname: 'TASK-0001', ...opts })
</script>
<template>
  <Editor v-model="html" :extensions="extensions" placeholder="Write something…" :upload-function="uploadFunction">
    <div class="rounded-4 border border-outline-gray-2">
      <EditorFixedMenu :items="articleToolbar" class="border-b px-2 py-1" />
      <EditorContent class="min-h-40 px-3 py-2" />
    </div>
    <EditorBubbleMenu :items="minimalToolbar" />
  </Editor>
</template>
```

## 2. `Editor` and `useEditor`

| Prop | Default | Reactive? |
|---|---|---|
| `v-model` (`string \| JSONContent \| null`) | — | yes (external writes stay out of undo) |
| `extensions` | **required** | **no** — read once |
| `format` (`'html'\|'json'\|'markdown'`) | `'html'` | no |
| `placeholder` | — | yes (every kit includes `Placeholder`) |
| `editable` | `true` | yes |
| `autofocus` | `false` | no |
| `uploadFunction` | — | no |

Emits `change(value)` on every update, `focus`, `blur`, `transaction`. Slot `{ editor, isEmpty }`; exposed `{ editor, isEmpty }`.

`v-model` leaves out images/videos still uploading or failed (no `src` yet), so a record saved mid-upload never stores an empty `<img>`; a parent writing back the value it received does not reset the editor. **Save from `v-model`, not `editor.getHTML()`.**

`useEditor(options)` → `ShallowRef<TiptapEditor | null>`; options `content` (Ref), `format`, `editable`, `autofocus`, `uploadFunction`, `extensions`, `onUpdate`, `onFocus`, `onBlur`, `onTransaction`. For an editor created outside `<Editor>`: pass `:editor="editor"` to the parts.
- `format: 'markdown'` needs `Markdown` in `extensions`.
- An extension named `collaboration` disables the v-model sync.

## 3. `EditorContent`, menus, drop zone

| Part | Props | Notes |
|---|---|---|
| `EditorContent` | `editor?` | adds `prose max-w-none prose-v3`; a `prose-sm\|base\|lg…` class drops `prose-v3`. Font size: `class="[--prose-font-size:1rem]"` |
| `EditorFixedMenu` | `editor?`, `items`, `size?: 'xs'\|'sm'` | toolbar |
| `EditorBubbleMenu` | `editor?`, `items`, `options?` | on the selection (side `top`) |
| `EditorFloatingMenu` | `editor?`, `items`, `options?` | on empty lines (side `right`) |
| `EditorTableMenu` | `editor?` | while the selection is in a table |
| `EditorDropZone` | `editor` (**required, not injected**), `disabled?`, `label?` (`'Drop files to upload'`) | wraps its slot |

`options`: `side`, `align`, `offset`, `flip`, `shift`, `hide`, `inline`, `shouldShow(ctx)`…

## 4. Kits (`kits.ts`)

One extension per bundle; configure a member with options, `{}` to keep, `false` to remove.

| Member | CommentKit | RichTextKit |
|---|---|---|
| `starterKit` (marks, lists, blockquote, code, undo…), `heading` (top-level, not in `starterKit`), `placeholder`, `link`, `contentPaste`, `emoji` | on | on |
| `image`, `imageGroup`, `imageViewer`, `video`, `attachment` | on (need an upload function) | on |
| `table` | **off** (`{ table: {} }` to enable) | on |
| `mention`, `tag` | on but **inert** until `{ items }` | same |
| `taskList`, `iframe`, `slashCommands`, `color`, `highlight`, `typography`, `textAlign` | — | on |
| `toc`, `styleClipboard` | — | off (`{}` to opt in) |

`InlineKit` — single line (Enter does nothing): `starterKit: { bold?, italic?, strike?, underline?, code?, … }` (each only `false`), `placeholder`, `link`.

## 5. Extensions and triggers

Every kit member is also exported as an extension (`Mention`, `Image`, `Iframe`, `Markdown`, `Table`…; list in `index.ts:42-101`).

| Trigger | Extension | Items |
|---|---|---|
| `@` | `Mention.configure({ items, nodeView? })` | `MaybeRefOrGetter<{ label, value }[]>`, filtered locally by label, first 10. Stored as `<span class="mention" data-id="<value>" data-label="<label>">`. `editor.commands.getMentions()` → `[{ value, label }]` |
| `#` | `Tag.configure({ items })` | `{ label, value? }[]` |
| `/` | `SlashCommands.configure({ items? })` | `items: { title, icon, group?, isAvailable?, command({ editor, range }) }[]` **replaces** the built-ins |
| `:` | `Emoji` | built-in |

- `Mention.component` is gone: use `nodeView`. Without `items`, existing mentions render but `@` opens nothing.
- `Iframe.configure({ allowlist })` replaces the embed hosts (YouTube, Vimeo, Figma, Google Docs, Notion…); checked on every way content arrives; the app's own origin is refused. A pasted platform URL becomes a **link** with an English «Embed» prompt; a pasted `<iframe>` snippet embeds at once.

## 6. Uploads

- `UploadFunction = (file, { signal?, onProgress? }) => Promise<{ file_url, … }>` (a safe `file_url`).
- An extension's own `uploadFunction` (`Image.configure({ uploadFunction })`) wins over the `Editor`'s.
- **No upload function → drop/paste/insert of an image or file does nothing** but log (`media-upload-engine.ts:185-187`).
- frappe-ui's `upload(file, { doctype, docname, … })` fits; `private` defaults to **true** (inputs.md §20).

## 7. Menu items and presets (`menu.ts`)

`MenuItem = { label, icon?, action(editor), isActive?, isDisabled?, isAvailable?, getLabel?, component? } | { type: 'group', label, icon?, items } | { type: 'separator' }`. Items whose `isAvailable` is false are hidden, so presets adapt to the kit.

Ready items: marks (`Bold`, `Italic`, `Strike`, `InlineCode`), blocks (`Paragraph`, `H1…H6`, `HeadingGroup`, lists, `Blockquote`, `HorizontalRule`), `Align*`, `FontColor`, `FontHighlight`, `Insert{Image,Video,Attachment,Link,Iframe,Table}`, `Undo`, `Redo`, `Separator`, `Table*`, `CellColor`.

Presets: `minimalToolbar` (Bold, Italic, Link) · `commentToolbar` (+ Strike, lists) · `articleToolbar` (Heading, marks, lists, Blockquote, Link, Image, Table) · `tableToolbar`.
Custom: `{ label: 'Clear', icon: 'lucide-eraser', action: (e) => e.chain().focus().clearContent().run() }`.

## 8. Code editor `frappe-ui/code-editor`

`import { CodeEditor, CodeEditorContent, CodeKit, loadLanguage, useCodeEditor } from 'frappe-ui/code-editor'`.
- `CodeEditor` (renderless): `v-model` string, `extensions` (required, **reactive**: reconfigures without losing undo), `editable`, `autofocus`. Emits `change` **on blur after an edit** (v-model updates every keystroke), `focus`, `blur`. Exposed `{ editor }` (`EditorView`).
- `CodeEditorContent`: `editor?`; emits `overflow(boolean)` past its height cap.
- `CodeKit` or `CodeKit.configure({ lineNumbers: {}, foldGutter, autocompletion, search, placeholder: 'text', chrome, highlight, keymap })`; `lineNumbers` and `placeholder` off by default.
- `loadLanguage(key)` → `Promise<Extension | null>` for `json, html, javascript, python, sql, markdown, css, scss, yaml, xml`; the `@codemirror/lang-*` packages are optional peers — install the ones you use (the Vite plugin stubs the rest).

```vue
<CodeEditor v-model="code" :extensions="[CodeKit, ...(lang ? [lang] : [])]" @change="save">
  <CodeEditorContent class="max-h-80" />
</CodeEditor>
<!-- const lang = shallowRef(null); loadLanguage('json').then((e) => (lang.value = e)) -->
```

## 9. `frappe-ui/experimental` (`experimental.ts`)

"UNSTABLE. No backward-compatibility promise." One barrel: importing any name type-checks every folder (vue-tsc `TS2578` workaround: setup-and-tokens.md §16).

| Export | Status |
|---|---|
| `Accordion`, `FloatingWindow`, `MultiEmailInput`, `Stepper`, `DateCalendar`, `DateRangeCalendar`, `PickerShell` | incubating |
| `InputLabel`, `InputDescription`, `InputError`, `useInputLabeling` | input parts (inputs.md §7) |
| `CommandPalette` family | rebuilt, unstable (below) |
| `Calendar` | parked until a redesign |
| v1 charts `AxisChart`, `DonutChart`, `FunnelChart`, `NumberChart`, `ECharts` (`config` prop) | parked |
| `ListView` family | parked until `frappe-ui/list` parity |
| `ThemeSwitcher` | deprecated: `Select` + `useColorScheme` |
| `Icon`, `IconPicker`, `spritePlugin` | "will be removed" |

Name clashes: experimental `Icon`, `List`, `DonutChart`, `FunnelChart` ≠ the stable ones.

`frappe-ui/experimental/openui` (separate subpath): components described for a model to write in OpenUI Lang; needs `@openuidev/vue-lang` and `zod`. Not for an NPM2 product's screens (the assistant answers through `@/kit/chat`).

**CommandPalette**: `CommandPalette v-model:open @select` > `CommandPaletteInput`, `CommandPaletteList` > `CommandPaletteGroup label` > `CommandPaletteItem :value`; `CommandPaletteEmpty`, `CommandPaletteFooter`.
- It registers no shortcut: `useKeyboardShortcut({ combo: 'Mod+K', allowInInput: true, handler })`.
- Items filter on their default-slot text (`keywords` adds aliases; `#prefix`/`#suffix` not searched); `:filterable="false"` for server search.
- `#prefix` has no gap: give the icon `mr-3 size-4`.
- `as="a"` + `href` renders a real link (safe schemes only).
- A pick closes it; `event.preventDefault()` in `@select` keeps it open. Focus returns to the opener on close: to focus a field after a pick, use a `flush: 'post'` watcher on `open`.

## 10. `frappe-ui/icons`

Eight SVG components (`CircleCheckIcon`, `DownSolidIcon`, `GreenCheckIcon`, `HelpIcon`, `LightningIcon`, `MaximizeIcon`, `MinimizeIcon`, `StepsIcon`), `fill="currentColor"`, no props: size and color with classes. The other files in `icons/` are not importable. Everything else: `lucide-*` classes or `Icon` (display.md §1, setup-and-tokens.md §11).

## 11. Gotchas (ranked)

1. `<Editor>` renders nothing by itself: no `<EditorContent>` → no editing area (`Editor.vue:106-113`).
2. `extensions`, `format`, `uploadFunction`, `autofocus` are read once: remount (`:key`) to change them.
3. `Bold`, `Italic`, `Paragraph`, `H1`… from `frappe-ui/editor` are **menu items**, not TipTap extensions — never in `extensions`.
4. No `uploadFunction` → drop and paste silently do nothing (§6).
5. Mentions are inert until `mention: { items }`; no server query hook.
6. `EditorDropZone` needs `:editor`; a `prose-<size>` class drops `prose-v3`.
7. `CodeEditor` emits `change` only on blur after an edit.

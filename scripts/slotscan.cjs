// Slots that are never drawn, in a whole Vue app built on frappe-ui (skill frappe-ui-screens). Two checks:
// 1. loose children inside a component that has NO default slot (they vanish);
// 2. a named `<template #name>` for a slot the component does not declare (it vanishes too).
// Slots are read from the component's own source: frappe-ui's `src/components/<Name>/<Name>.vue` (and molecules), and the
// app's components by their import path. A component with a dynamic slot name (`:name="…"`) is checked for loose children only.
// A component that declares its slots by type (`defineSlots<…>()`, `useReactiveSlots<T>()`: frappe-ui's Dropdown hands
// `#item-label` and the other item slots on to its Menu) is read from that type, its interfaces followed into the files
// they are imported from; a key `` `item-${string}` `` takes every name that starts so. A tag imported by name from a
// package other than frappe-ui (`TreeItem` from reka-ui, a kit's barrel) is never looked up in frappe-ui.
// Run from the frontend folder: NODE_PATH=$PWD/node_modules node -e "require('module').Module._initPaths(); require('<this file>')"
const { parse } = require('@vue/compiler-sfc')
const fs = require('fs'), path = require('path')
const ROOT = process.cwd(), SRC = path.join(ROOT, 'src'), FUI = path.join(ROOT, 'node_modules/frappe-ui/src')
function files(dir) { return fs.readdirSync(dir, { withFileTypes: true }).flatMap((d) => d.isDirectory() ? files(path.join(dir, d.name)) : d.name.endsWith('.vue') ? [path.join(dir, d.name)] : []) }
// --- slots declared by a type ---------------------------------------------------------------------------------------
const read = (f) => { try { return fs.readFileSync(f, 'utf8') } catch { return null } }
const noComments = (t) => t.replace(/\/\*[\s\S]*?\*\//g, '').replace(/(^|[^:])\/\/[^\n]*/g, '$1')
// the text from `open` (an opening bracket) to its closing one, `=>` being no bracket
function balanced(t, open) {
  let depth = 0
  for (let i = open; i < t.length; i++) {
    const c = t[i]
    if ('{([<'.includes(c)) depth++
    else if ('})]'.includes(c) || (c === '>' && t[i - 1] !== '=')) if (--depth === 0) return t.slice(open, i + 1)
  }
  return t.slice(open)
}
// split at a top-level separator (`&`, `|`, or the members of a body)
function topLevel(t, seps) {
  const out = []; let depth = 0, start = 0
  for (let i = 0; i < t.length; i++) {
    const c = t[i]
    if ('{([<'.includes(c)) depth++
    else if ('})]'.includes(c) || (c === '>' && t[i - 1] !== '=')) depth--
    else if (depth === 0 && seps.includes(c)) { out.push(t.slice(start, i)); start = i + 1 }
  }
  return [...out, t.slice(start)].map((x) => x.trim()).filter(Boolean)
}
function addBody(body, out) {
  for (const m of topLevel(body, ';,\n')) {
    const key = m.match(/^(?:'([^']+)'|"([^"]+)"|([A-Za-z_$][\w$]*))\s*\??\s*:/)
    if (key) { const k = key[1] || key[2] || key[3]; k === 'default' ? (out.hasDefault = true) : out.names.add(k) }
    const dyn = m.match(/^\[\s*\w+\s*:\s*`([^`$]*)\$\{string\}`\s*\]\s*\??\s*:/)
    if (dyn) out.prefixes.push(dyn[1])
  }
}
function moduleFile(from, spec) {
  if (!spec.startsWith('.')) return null
  const base = path.resolve(path.dirname(from), spec)
  for (const f of [base, base + '.ts', base + '.d.ts', path.join(base, 'index.ts')]) if (fs.existsSync(f) && fs.statSync(f).isFile()) return f
  return null
}
// the type `name` as `file` knows it (declared there, imported, or re-exported), into `out`
function addNamed(name, file, out, seen) {
  const key = file + '#' + name
  if (seen.has(key) || seen.size > 200) return
  seen.add(key)
  const src = read(file); if (!src) return
  const t = noComments(src)
  const iface = t.match(new RegExp(`interface\\s+${name}\\b([^{]*)\\{`))
  if (iface) {
    const ext = iface[1].match(/extends\s+([\s\S]+)/)
    if (ext) for (const e of topLevel(ext[1], ',')) addExpr(e, file, out, seen)
    addBody(balanced(t, iface.index + iface[0].length - 1).slice(1, -1), out)
    return
  }
  const alias = t.match(new RegExp(`type\\s+${name}\\b\\s*(?:<[^=]*>)?\\s*=`))
  if (alias) {
    let rest = t.slice(alias.index + alias[0].length), depth = 0, end = rest.length
    for (let i = 0; i < rest.length; i++) {
      const c = rest[i]
      if ('{([<'.includes(c)) depth++
      else if ('})]'.includes(c) || (c === '>' && rest[i - 1] !== '=')) depth--
      else if (depth === 0 && (c === ';' || (c === '\n' && /^\n\s*(export|interface|type|import|const|function|declare)\b/.test(rest.slice(i))))) { end = i; break }
    }
    return addExpr(rest.slice(0, end), file, out, seen)
  }
  for (const m of t.matchAll(/(?:import|export)\s+(?:type\s+)?\{([^}]*)\}\s*from\s*['"]([^'"]+)['"]/g))
    for (const part of m[1].split(',')) {
      const [orig, as] = part.replace(/\btype\s+/, '').trim().split(/\s+as\s+/)
      if ((as || orig) === name) { const f = moduleFile(file, m[2]); if (f) return addNamed(orig, f, out, seen) }
    }
  for (const m of t.matchAll(/export\s+\*\s+from\s*['"]([^'"]+)['"]/g)) { const f = moduleFile(file, m[1]); if (f) addNamed(name, f, out, seen) }
}
function addExpr(expr, file, out, seen) {
  for (const part of topLevel(expr.trim(), '&|')) {
    if (part.startsWith('{')) addBody(balanced(part, 0).slice(1, -1), out)
    else if (part.startsWith('(')) addExpr(balanced(part, 0).slice(1, -1), file, out, seen)
    else {
      const of = part.match(/^typeof\s+(\w+)/)
      if (of) {
        const m = noComments(read(file) || '').match(new RegExp(`\\b${of[1]}\\s*=\\s*defineSlots\\s*<`))
        if (m) addExpr(balanced(noComments(read(file)), m.index + m[0].length - 1).slice(1, -1), file, out, seen)
      } else { const n = part.match(/^[A-Za-z_$][\w$]*/); if (n) addNamed(n[0], file, out, seen) }
    }
  }
}
// the slots a component's script declares by type: { names, prefixes, hasDefault }, or null
function typedSlots(file, src) {
  const out = { names: new Set(), prefixes: [], hasDefault: false }
  const sfc = src.match(/<script\b[^>]*>([\s\S]*?)<\/script>/g) || []
  const code = noComments(sfc.join('\n'))
  let found = false
  for (const m of code.matchAll(/\b(?:defineSlots|useReactiveSlots)\s*</g)) {
    found = true
    addExpr(balanced(code, m.index + m[0].length - 1).slice(1, -1), file, out, new Set())
  }
  return found ? out : null
}

const slotCache = new Map()
function slotsOf(file) {
  if (slotCache.has(file)) return slotCache.get(file)
  let out = null
  try {
    const src = fs.readFileSync(file, 'utf8')
    const tpl = (src.match(/<template>[\s\S]*<\/template>/) || [''])[0]
    const names = new Set(); let dynamic = false, hasDefault = false
    // A render-function component (Button) declares its slots as `SlotsType<{ name?: …; … }>`: read them there.
    const typed = src.match(/SlotsType<\{([\s\S]*?)\}>/)
    const byType = file.endsWith('.vue') ? typedSlots(file, src) : null
    if (!/<slot\b/.test(tpl)) {
      if (!typed && !byType) { slotCache.set(file, null); return null }
      if (typed) for (const m of typed[1].matchAll(/(?:^|[\s;,{])['"]?([\w-]+)['"]?\??\s*:/g)) (m[1] === 'default' ? (hasDefault = true) : names.add(m[1]))
      if (byType) { for (const n of byType.names) names.add(n); hasDefault ||= byType.hasDefault }
      out = { names, dynamic: false, hasDefault, prefixes: byType?.prefixes || [] }
      slotCache.set(file, out); return out
    }
    for (const m of tpl.matchAll(/<slot\b([^>]*?)\/?>/g)) {
      const attrs = m[1]
      const named = attrs.match(/(?:^|\s)name="([^"]+)"/)
      if (/:name=|v-bind:name=/.test(attrs)) dynamic = true
      else if (named) names.add(named[1]); else hasDefault = true
    }
    // a component that forwards every slot (v-for over $slots / slots) accepts any name
    if (/v-for="\(\s*_?,?\s*\w*\s*\)?\s*(in|of)\s*(\$slots|slots)/.test(tpl) || /#\[\w+\]/.test(tpl)) dynamic = true
    if (byType) { for (const n of byType.names) names.add(n); hasDefault ||= byType.hasDefault }
    out = { names, dynamic, hasDefault, prefixes: byType?.prefixes || [] }
  } catch { out = null }
  slotCache.set(file, out); return out
}
// Family members live in their family's folder (`SettingsDialog/SettingsRow.vue`, `Sidebar/SidebarItem.vue`).
let fuiDirs = null
function fuiFile(tag) {
  for (const base of [path.join(FUI, 'components', tag, tag + '.vue'), path.join(FUI, 'molecules/list', tag + '.vue')]) if (fs.existsSync(base)) return base
  if (!fuiDirs) { try { fuiDirs = fs.readdirSync(path.join(FUI, 'components'), { withFileTypes: true }).filter((d) => d.isDirectory()).map((d) => d.name) } catch { fuiDirs = [] } }
  for (const dir of fuiDirs) { const f = path.join(FUI, 'components', dir, tag + '.vue'); if (fs.existsSync(f)) return f }
  return null
}
let hits = 0
for (const f of files(SRC)) {
  const src = fs.readFileSync(f, 'utf8')
  const { descriptor } = parse(src)
  if (!descriptor.template || !descriptor.template.ast) continue
  const imports = new Map(), foreign = new Set()
  const script = (descriptor.scriptSetup?.content || '') + '\n' + (descriptor.script?.content || '')
  for (const m of script.matchAll(/import\s+(\w+)\s+from\s+['"]([^'"]+\.vue)['"]/g)) {
    const p = m[2].startsWith('@/') ? path.join(SRC, m[2].slice(2)) : path.resolve(path.dirname(f), m[2])
    imports.set(m[1], p)
  }
  // named from another package (reka-ui's TreeItem, a barrel): not frappe-ui's component of that name
  for (const m of script.matchAll(/import\s+(?:type\s+)?\{([^}]*)\}\s*from\s*['"]([^'"]+)['"]/g))
    if (!/^frappe-ui(\/|$)/.test(m[2])) for (const part of m[1].split(',')) { const n = part.replace(/\btype\s+/, '').trim().split(/\s+as\s+/).pop(); if (n) foreign.add(n) }
  const walk = (node) => {
    for (const child of node.children || []) {
      if (child.type === 1 && /^[A-Z]/.test(child.tag)) {
        const file = imports.get(child.tag) || (foreign.has(child.tag) ? null : fuiFile(child.tag))
        const s = file && slotsOf(file)
        if (s) {
          const named = (child.children || []).filter((c) => c.type === 1 && c.tag === 'template' && c.props.some((p) => p.type === 7 && p.name === 'slot'))
          if (!s.hasDefault && !s.dynamic) {
            const loose = (child.children || []).filter((c) => (c.type === 1 && !named.includes(c)) || (c.type === 2 && c.content.trim()) || c.type === 5)
            if (loose.length) { hits++; console.log(`${path.relative(ROOT, f)}:${child.loc.start.line} <${child.tag}> has no default slot; holds ${loose.map((c) => c.tag || 'text').join(', ')}`) }
          }
          if (!s.dynamic) for (const t of named) {
            const dir = t.props.find((p) => p.type === 7 && p.name === 'slot')
            const name = dir.arg ? (dir.arg.isStatic ? dir.arg.content : null) : 'default'
            if (name && name !== 'default' && !s.names.has(name) && !(s.prefixes || []).some((p) => name.startsWith(p))) { hits++; console.log(`${path.relative(ROOT, f)}:${t.loc.start.line} <${child.tag}> has no slot «${name}» (it has: ${[...s.names].join(', ') || 'none'})`) }
            if (name === 'default' && !s.hasDefault) { hits++; console.log(`${path.relative(ROOT, f)}:${t.loc.start.line} <${child.tag}> has no default slot`) }
          }
        }
      }
      walk(child)
    }
  }
  walk(descriptor.template.ast)
}
console.log('hits', hits)

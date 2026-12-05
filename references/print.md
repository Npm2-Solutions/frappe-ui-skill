# Print, numbering, signatures and a product's paper

Paths, pieces, live pages and decisions are NPM2's boilerplate's ([npm2-frappe-boilerplate](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate)).

**Contents**
- [Print and numbering: declare, never build](#print-and-numbering-declare-never-build)
- [The public check](#the-public-check)
- [Signatures and the company stamp](#signatures-and-the-company-stamp)
- [A product's own paper, in ten lines](#a-products-own-paper-in-ten-lines)
- [The page in millimetres](#the-page-in-millimetres)
- [A long paper](#a-long-paper)
- [The language of an issued document](#the-language-of-an-issued-document)

Read before any printed document, document number, signature, stamp or template. The engines are npm2_core's: a product
declares, the core draws. Decisions [0032](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0032-stampa-e-numerazione.md) (print and numbering),
[0035](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0035-firme-e-timbro.md) (signatures), [0036](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0036-verifica-pubblica.md)
(public check), [0040](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0040-la-carta-del-prodotto.md) (a product's paper),
[0041](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate/blob/main/docs/decisions/0041-numeri-e-revisioni.md) (numbers and revisions). The screen pieces (`PrintSheet`,
`SchemeBuilder`, `NumberHolder`, `RecordSignatures`, `SignatureAdopt`): kit-domain.md.

## Print and numbering: declare, never build

- A DocType that prints or takes a number of ours is one entry in `npm2_documents` (the product's `hooks.py`): `doctype`,
  `module`, `label`, the printed `title` (English, its Italian under msgctxt "Printed title"), `print` (`templates`, a
  `context` function called in the document's language, `state`; optional `qr`, `language`, `party`, `company`, `may_print`,
  `freeze`, `landscape`) and `numbering` (`code`, `when: "insert" | "issue"`, `field` — `None` when the number is the name —,
  `date`, `parent`, `scheme`, `revisions`). One DocType with kinds adds `variant` and `variants`. Never a registry dict in code,
  never a title passed by the caller.
- The engines: `printing.pdf(doc)`, `printing.facts(doc)` (title, number, state, language, file name, without rendering),
  `printing.freeze(doc)`, `printing.save_generated(...)` (the one way to store a generated file), `numbering.preview(doctype,
  variant, doc)` (said, never taken), `numbering.assign(doc)` (only in a product's own issue act).
- A template extends `npm2_core/templates/print/base.html` and fills `{% block body %}` with the parts of `parts.html`
  (`section`, `rows`, `table`, `verdict`, `text`, `lines`, `signs`); its context is prepared in Python in the document's
  language (`fmt_date`, `fmt_number`, `label()`); no font, colour, `@page`, query, script or grid. Rich text goes through
  `printing.rich_text`. The look is the company's `Print Identity` (styles `light`, `classic`, `boxed`, `bold`; a product's own
  with `npm2_print_styles`).
- On screen: «Print» is `standard.print: true` in the record's declaration (a record in memory: `(row) => openPrint(doctype,
  row.name)`); never a second «Download PDF», never the Desk's print view. Settings › Print (`print.manage`) and Settings ›
  Numbering (`numbering.manage`) are the only places a company changes them.
- A number is a scheme of pieces (`text`, `code`, `year`/`yy`, `month`, `parent`, `counter` — required) joined by `-`, `_`, `.`
  or nothing, never `/`; the counter restarts when another piece changes; numbers given never change.
- Per parent: `numbering.parent = {field, label}` and a scheme with `{"k": "parent"}` (`JOB-2026-0041-RPT-001`). Revisions:
  `numbering.revisions = {field, chain, reason, for_use, scheme}` (schemes `letters`, `letters_drawing`, `numbers`,
  `numbers_from_1`, `numbers_00`, `zero_letters`, `p_c`, `letters_numbers`, `free`); the core proposes the code, asks the reason
  at issue, prints «rev. B» as the company chose. Never count revisions yourself: `numbering.next_code`,
  `numbering.history(doc)`.
- A number already used anywhere on the site is refused on its field (`numbering.where_used`; `NumberHolder` opens the paper
  that has it). Declare `ours` and `unique: "parent"` where they apply; every numbered field has an index.

## The public check

A document that declares `print.freeze` is issued once: each frozen PDF is a `Document Issue` with its SHA-256, and only the
paper of an issue prints the QR of the public check, `/q/<code>/<n>` (npm2_core's page: what the document is, who issued it,
whether it is in force; never its content). A product only says where a signed-in reader opens its records (hook
`npm2_public_check`). On screen: `standard.check` in the ⋯ right after «Print». Never a page, route or guest method of your own
for it, never its QR on a paper that is not an issue.

## Signatures and the company stamp

- Declare the boxes in the `signatures` key of the `npm2_documents` entry. Per box: `key`, `meaning` (prepared, reviewed,
  verified, approved, released, performed, witnessed, accepted, confirmed, read; none for a pen box), `label`, `may` (the
  capability), `who` with `who_label`, `states`, `after`, `four_eyes`, `locks`, `pen`, `unsigned: "hidden"`. Per entry:
  `state`, `free`, `fingerprint`, `withdraw`, `stamp`.
- The engine is `npm2_core.signatures`: `sign(doc, box, seen=…)` only for the person in session, on the fingerprint they saw;
  four eyes is the rule `signatures.four_eyes` (waived through `useBlockedAct`); a change makes a signature stale; a `locks` box
  locks the record until `withdraw(doc, box, reason=…)`. Never write a `Record Signature` or `Signature Image` yourself, never
  put an image on paper from a context.
- On screen: the body part `{ show: 'signatures' }` (`RecordSignatures`, `SignDialog`). A person's image is Settings ›
  Signature, the stamp Settings › Print, both through `SignatureAdopt`; the camera only through `useCamera`. Say the image is
  not a digital signature.
- Never an agent: every method that signs, withdraws or sets an image, the stamp or the password rule is
  `@not_a_tool(reason, people_only=True)`. Reading who signed (`record_signatures`) is a tool.

## A product's own paper, in ten lines

```text
1. Declare it: print.templates = {"standard": "<app>/templates/print/itp.html", "inspecta": {"path": "<app>/templates/print/itp_inspecta.html",
   "label": "Inspecta's ITP", "own": True, "page": {"size": "A4", "margins": 15}}}.
2. {% extends "npm2_core/templates/print/base.html" %}; replace only the frame's blocks you draw: head, document, signs, foot.
3. Your markup arrives byte for byte: <div class="itp-foot">Officine Rossi &amp; C. &mdash; {{ p.number_line }}</div>.
4. A record's value stays text: {{ x.note }} prints «<script>» as letters.
5. Inside <style> only {{ v | css }}; line breaks with {{ v | breaks(" · ") }}; never | safe, never Markup(f"…").
6. The frame's facts come from p: p.title, p.number_line, p.state_label, p.watermark, p.logo, p.company.
7. Signatures, stamp and the check's QR: {{ signs(p.boxes, p.qr, p.qr_words, p.stamp, p.qr_link, p.qr_lines) }}.
8. «Page n of N»: {{ page_numbers(at="bottom-center", size="7.5pt") }}.
9. Colours and fonts only var(--p-*); no @page, page size, script or query.
10. Chapters, index, attached PDFs: {{ chapter(t) }}, {{ contents() }}, {{ attached(file, t) }}.
```

The replaceable blocks are `head`, `watermark`, `document`, `signs`, `foot` (`body` and `layout_css` as always); the running
head and foot are the base's `#header-html` and `#footer-html`. HTML built in Python is `Markup("<b>{}</b>").format(v)`
(semgrep `npm2-print-markup-format`). The guard `npm2_core.printing.frame.template_problems` names a block the base does not
have (Jinja would ignore it in silence).

## The page in millimetres

A named paper (`A3`, `A4`, `A5`, `Letter`, `Legal`; sizes in `look.PAPERS`) or any size, with orientation and margins. A
document's own page goes on its template or `print` entry: `"page": {"width": 100, "height": 50, "margins": 2}` for a label
(extend `npm2_core/templates/print/label.html`, one label per `.p-page`), `{"size": "A4"}` for a form A4 by nature; a record
gives `paper.page` or `paper.landscape` in its context. Otherwise it is chosen: the company's for the type (Settings › Print ›
Documents), then the declared page, then the setting `printing.paper`. Never `@page`, `.print-format`, `page-width` or a size
in a template. On screen, `PrintSheet` with `size` from the server.

## A long paper

`{{ chapter(title, level) }}` before a heading (an invisible mark), `{{ contents() }}` where the index goes (or your own from
`p.contents`, closed with `contents_end()`), `{{ attached(file, title) }}` to merge a PDF of the site, `{% call landscape() %}…
{% endcall %}`, and `printing.rich_text(html, chapters="h2")`. The core numbers the index and «page n of N» over the whole
document and adds bookmarks. Never two passes, a page counter, pypdf or a rasterised attachment of your own.

## The language of an issued document

An issued document speaks the language it was issued in (`printing.facts`, its issue line, the public page, the agent read it
from its `Document Issue`). A withdrawn issue and a revision (`numbering.revises(doc)`) start in the language of their last
issue; only the record's own language field changes it. Every PDF carries `/Lang`.

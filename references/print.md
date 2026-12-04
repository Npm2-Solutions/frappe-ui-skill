# The paper of a product (decision 0040)

Read with the «Print and numbering» section of SKILL.md (decision 0032), before a template, a page size, a long paper or anything
that says the language of an issued document. The engines are npm2_core's: a product declares, the core draws. Paths and examples are NPM2's boilerplate's ([npm2-frappe-boilerplate](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate)).

## A product's own paper, in ten lines (Worgify's ITP on Inspecta's sheet)

```text
1. Declare it: print.templates = {"standard": "<app>/templates/print/itp.html", "inspecta": {"path": "<app>/templates/print/itp_inspecta.html",
   "label": "Inspecta's ITP", "own": True, "page": {"size": "A4", "margins": 15}}}.
2. {% extends "npm2_core/templates/print/base.html" %}; replace only the frame's blocks you draw: head, document, signs, foot.
3. Write your markup as it is: <div class="itp-foot">Officine Rossi &amp; C. &lt;ITP&gt; &mdash; {{ p.number_line }}</div> arrives byte for byte.
4. A record's value stays text: {{ x.note }} prints «<script>» as letters.
5. Inside <style> only {{ v | css }}; line breaks with {{ v | breaks(" · ") }}; never | safe, never Markup(f"…").
6. The frame's facts come from p: p.title (the company's alias), p.number_line, p.state_label, p.watermark, p.logo, p.company.
7. Signatures, stamp and the public check's QR: {{ signs(p.boxes, p.qr, p.qr_words, p.stamp, p.qr_link, p.qr_lines) }}.
8. «Page n of N» in the margin: {{ page_numbers(at="bottom-center", size="7.5pt") }} (the ITP's footer, in the document's language).
9. Colours and fonts only var(--p-*): the company's look still applies; no @page, page size, script or query.
10. Chapters, index, attached PDFs: {{ chapter(t) }}, {{ contents() }}, {{ attached(file, t) }}; the guard names any slip.
```

A product's own paper is a template that extends `npm2_core/templates/print/base.html` and replaces the frame's blocks it draws itself
(`head`, `watermark`, `document`, `signs`, `foot`; `body` and `layout_css` as always), declared in `print.templates` as
`{"path", "label", "own": True, "page"}`. Its markup arrives byte for byte; a record's value stays text (autoescape). Put a value in a
non-text context only through the core's filters: `{{ v | css }}` inside `<style>` (a CSS string), `{{ v | breaks(" · ") }}` for line
breaks; HTML built in Python is `Markup("<b>{}</b>").format(v)`, never `Markup(f"…")`, never `| safe` (semgrep
`npm2-print-markup-format`; the core's guard reads every product's print context). A replaced block still says its facts: `p.title`,
`p.number_line`, `p.state_label`, `signs(...)` (boxes, stamp, the public check's QR), `page_numbers(...)` or the `.page`/`.topage`
spans, `p.watermark`. The running head and foot are the base's `#header-html` and `#footer-html`: a template fills `head` and `foot`
with their content only. Colours and fonts only through the tokens (`var(--p-*)`); no `@page`, `.print-format`, page size, script or
query in a template. The guard (`npm2_core.printing.frame.template_problems`) names a block the base does not have — Jinja would ignore
it in silence.

## The page in millimetres

A page is in millimetres: a named paper (`A3`, `A4`, `A5`, `Letter`, `Legal`, exact sizes in `look.PAPERS`) or any size, with
orientation and margins. Declare a document's own page on its template or its `print` entry: `"page": {"width": 100, "height": 50,
"margins": 2}` for a label (extend `npm2_core/templates/print/label.html`, one label per `.p-page`), `{"size": "A4"}` for a form that is
A4 by nature. A record that decides its size gives `paper.page` (or `paper.landscape`) in its context. Otherwise the size is chosen,
never coded: the company's for the type (Settings › Print › Documents: the row's Paper, the window's width, height, orientation,
margins), then the declared page, then the setting `printing.paper` (customer, profile; the company's is its look) for types without a
page of their own. Never write `@page`, `.print-format`, `page-width` or a size in a template; never call Chrome with a page-size name.
The engine writes the exact MediaBox and the document's `/Lang`. On screen, the preview is `PrintSheet` with `size` from the page the
server decided.

## A long paper

A long paper marks itself: `{{ chapter(title, level) }}` before a heading (it gives only an invisible mark; the heading is yours),
`{{ contents() }}` where the index goes (or draw your own from `p.contents` and close it with `contents_end()`), `{{ attached(file,
title) }}` to merge a PDF of the site at that point, `{% call landscape() %}…{% endcall %}` for landscape pages, and
`printing.rich_text(html, chapters="h2")` for a rich text's chapters (the example's long note). The core renders, reads the marks,
merges, writes the pages in the index, numbers «page n of N» over the whole document (attached PDFs count and keep their own numbers)
and adds the bookmarks. Never two passes, a page counter, pypdf or a rasterised attachment of your own.

## The language of an issued document

An issued document speaks the language it was issued in: `printing.facts`, the record's issue line (`RecordSignatures`: «Issued on 3
Dec 2026 in German»), the public page and the agent read it from its `Document Issue`; never decide it again for an issue that stands.
A record whose issue was withdrawn, and a revision (`numbering.revises(doc)`), start in the language of their last issue; only the
record's own language field changes it. Every PDF of the core carries `/Lang`.

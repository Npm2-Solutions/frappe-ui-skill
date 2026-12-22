#!/usr/bin/env python3
"""The map of a product for the skill's review mode (`references/review.md`): what there is to read, and where to look.

    python3 .claude/skills/frappe-ui-screens/scripts/review_map.py                  # the product's own code
    python3 .claude/skills/frappe-ui-screens/scripts/review_map.py --module quotes  # one module, and where it is named
    python3 .claude/skills/frappe-ui-screens/scripts/review_map.py --base main      # only what changed since main
    python3 .claude/skills/frappe-ui-screens/scripts/review_map.py --path frontend/src/pages/quotes --path myapp/quotes
    python3 .claude/skills/frappe-ui-screens/scripts/review_map.py --all            # the boilerplate's files too
    python3 .claude/skills/frappe-ui-screens/scripts/review_map.py --include-kit    # the kit's and the shell's own files

Run it from the product's repository. It runs no test and changes nothing. It prints:

1. the scope: the repository, its commit, the base it compares with and the files under review. In a product made with
   `scripts/new_product.py` the product's own code is what differs from the branch `boilerplate-upstream` (the
   boilerplate's code is reviewed in the boilerplate); elsewhere (the boilerplate itself, an app not made from it) it
   is the whole app;
2. the boilerplate's files the product changed: the kit, the shell, the skill, the guards and the decisions change
   upstream (AGENTS.md rule 13), the shell takes a product's additions through its places (decision 0075);
3. the inventory: modules, routes and menu entries, whitelisted methods and their decorators, DocTypes, the guards'
   exception lists. Every file of the scope ends reviewed, or named in the report as not reviewed;
4. leads, under the IDs of `references/review-checks.md`: lines worth reading. A lead is never a finding: read the
   file, then confirm it against the rule or drop it. A rule without leads is checked by reading.

Only the Python standard library and git are used.
"""

from __future__ import annotations

import argparse
import ast
import json
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

UPSTREAM_BRANCH = "boilerplate-upstream"
# Where the kit draws what a page may not draw by hand: left out of the leads unless the kit itself is reviewed.
KIT_AND_SHELL = ("frontend/src/kit/", "frontend/src/layouts/", "frontend/src/realtime/")
# Files the boilerplate owns and a product never changes alone (AGENTS.md rule 13).
UPSTREAM_OWNED = (
	"frontend/src/kit/",
	"frontend/src/layouts/",
	"frontend/src/realtime/",
	".claude/skills/",
	"docs/decisions/",
	"scripts/",
	"frontend/e2e/sweep.ts",
)
SKIP_PARTS = {"node_modules", "dist", "__pycache__", ".git", "public/frontend"}
SOURCE_SUFFIXES = {".py", ".vue", ".ts", ".html", ".json", ".js", ".css"}
MAX_HITS = 25
# named once, so the line reads the same in every Python 3 (3.14 drops the brackets, older ones need them)
UNREADABLE = (OSError, UnicodeDecodeError)
UNPARSABLE = (SyntaxError, UnicodeDecodeError)
UNREADABLE_JSON = (OSError, ValueError)


@dataclass
class Lead:
	"""Lines worth reading for one check of review-checks.md."""

	check: str
	says: str
	pattern: str
	kinds: tuple[str, ...]
	# file paths (relative to the repository) the pattern skips: where the shape is the rule's own home
	skip: tuple[str, ...] = ()
	hits: list[str] = field(default_factory=list)


# kinds: py (the app's Python, no tests), page (frontend/src .vue/.ts), e2e (frontend/e2e), hooks (hooks.py),
# html (the app's templates)
LEADS: tuple[Lead, ...] = (
	Lead("B1", "a link to the Desk", r"""['"`](?:https?://[^'"`]*)?/(?:app|desk)/""", ("py", "page", "html")),
	Lead(
		"B1", "Frappe's Desk URL helpers", r"\bget_(?:url_to_form|link_to_form|url_to_list)\(", ("py", "html")
	),
	Lead("B1", "a role with the Desk", r"desk_access\s*[=:]\s*1", ("py",)),
	Lead(
		"B2",
		"permissions skipped",
		r"ignore_permissions\s*=\s*True|flags\.ignore_permissions|set_user\(",
		("py",),
	),
	Lead("B2", "a guest method", r"allow_guest\s*=\s*True", ("py",)),
	Lead(
		"B2",
		"a decision on roles, not capabilities",
		r"\bget_roles\(|\broles\.includes\(|hasRole\(|session\.roles",
		("py", "page"),
	),
	Lead(
		"B3",
		"a status written outside the record's move",
		r"""\.status\s*=\s*['"]|set_value\([^)]*['"]status['"]|db_set\(\s*['"]status['"]""",
		("py",),
	),
	Lead(
		"B3",
		"a state worked out in the browser",
		r"""(?:due|expir|valid_until|deadline|end_date|scadenz)\w*\s*[<>]=?\s*(?:new Date|today|now|Date\.now)|\bdiffDays\(|['"](?:Overdue|Late|Expired)['"]\s*:""",
		("page",),
	),
	Lead(
		"B6",
		"a value read from a Single",
		r"get_single_value\(|frappe\.get_single\(|get_cached_doc\(\s*['\"][A-Z][\w ]*Settings['\"]\s*\)",
		("py",),
	),
	Lead("B6", "a default read by hand", r"frappe\.db\.get_default\(|frappe\.defaults\.get_", ("py",)),
	Lead(
		"B8",
		"a hook where the last app wins",
		r"^\s*(?:override_doctype_class|override_whitelisted_methods|doctype_js|doctype_list_js|standard_queries|app_include_(?:js|css)|home_page|website_context|fixtures|setup_wizard_\w+|app_logo_url|brand_html)\s*=",
		("hooks",),
	),
	Lead("B8", "a permission answering '*'", r"""return\s+['"]\*['"]""", ("py",)),
	Lead(
		"B8",
		"a key in the browser not named after its owner",
		r"""(?:local|session)Storage\.(?:get|set|remove)Item\(\s*['"`](?!npm2)""",
		("page",),
	),
	Lead(
		"B9",
		"a write without save(): does a list or a page show this field? then changed()",
		r"(?<!cache\.)(?<!cache\(\)\.)\bset_value\(|\.db_set\(|frappe\.db\.sql\(\s*[f'\"]+\s*update",
		("py",),
	),
	Lead(
		"B9",
		"realtime sent around npm2_core.realtime",
		r"frappe\.publish_realtime\(",
		("py",),
		skip=("realtime.py",),
	),
	Lead(
		"B10",
		"a mail or a notice built by hand: notify()",
		r"frappe\.sendmail\(|['\"]Notification Log['\"]|enqueue\([^)]*sendmail",
		("py",),
	),
	Lead(
		"B10",
		"a PDF or a number made by hand: npm2_documents",
		r"\bget_pdf\(|frappe\.get_print\(|make_autoname\(|getseries\(",
		("py",),
	),
	Lead(
		"B11",
		"SQL built from strings",
		r"""frappe\.db\.sql\(\s*f['"]|frappe\.db\.sql\([^)]*(?:\.format\(|%\s*\(|\+\s*\w)""",
		("py",),
	),
	Lead(
		"B11",
		"code run from text",
		r"\b(?:eval|exec)\(|safe_eval\(|run_doc_method|frappe\.call\(\s*\w+\s*\)",
		("py",),
	),
	Lead(
		"B12",
		"the setup wizard or a brand outside its declaration",
		r"setup_wizard|app_logo_url|favicon|brand_html",
		("py", "hooks"),
	),
	Lead("B12", "a guide's anchor written in a page", r"data-guide=", ("page",)),
	Lead("B13", "a server message without _()", r"""frappe\.(?:throw|msgprint)\(\s*f?['"]""", ("py",)),
	Lead(
		"B15",
		"code from a Frappe product",
		r"Modifications copyright|Copyright \(c\) \d{4},? Frappe Technologies",
		("py", "page", "html"),
	),
	Lead(
		"C1",
		"data fetched around the kit and @/utils/api",
		r"(?<![.\w])fetch\(|\baxios\b|createResource\(|createListResource\(|createDocumentResource\(|frappe\.call\(",
		("page",),
	),
	Lead("C1", "a v1 URL in useCall (needs callUrl())", r"""url:\s*['"`]/api/method/""", ("page",)),
	Lead(
		"C1",
		"Frappe's client API called from a page",
		r"""['"]frappe\.client\.(?:set_value|save|insert|delete|submit|cancel|get_list|get)['"]""",
		("page",),
	),
	Lead(
		"C2",
		"rows drawn by hand",
		r"<table\b|<DataGrid\b|role=\"(?:grid|row|table)\"|frappe-ui/list|\bListView\b|ResizeObserver",
		("page",),
	),
	Lead(
		"C4",
		"realtime wired by hand in a page: useLive",
		r"socket\.on\(|\bsubscribeDoctype\(|\bsubscribeDoc\(|\bio\(|\bsetInterval\(",
		("page",),
	),
	Lead(
		"C5",
		"a frappe-ui picker, view switch or tabs (a Dialog: E2; a FileUploader: E4)",
		r"import\s*\{[^}]*\b(?:Select|Combobox|MultiSelect|Autocomplete|TabButtons|Tabs|Dialog|ListView|FileUploader)\b[^}]*\}\s*from\s*['\"]frappe-ui['\"]",
		("page",),
	),
	Lead(
		"C5",
		"tabs or a status colour drawn by hand",
		r"""role=["']tab|<Badge[^>]*:theme=|theme:\s*\w+\s*\?\s*['"]""",
		("page",),
	),
	Lead(
		"C5",
		"a colour chosen by a condition: a status colour of the page's own?",
		r"""\?\s*['"][^'"]*\b(?:text|bg|border)-(?:ink|surface|outline)-(?:red|amber|green|blue|orange|violet)-\d|\b(?:red|amber|green|danger|warning|ok|late|soon):\s*['"][^'"]*\b(?:text|bg|border)-(?:ink|surface|outline)-""",
		("page",),
	),
	Lead(
		"D2",
		"an Open, Edit or View act",
		r"""label:\s*__\(\s*['"](?:Open|Edit|View|Apri|Modifica)['"]""",
		("page",),
	),
	Lead(
		"D4",
		"a delete without the kit's undo",
		r"""frappe\.client\.delete|\bdeleteDoc\(|window\.confirm\(|\bconfirm\(\s*__\(""",
		("page",),
	),
	Lead("D4", "an undo of the page's own", r"""addEventListener\(\s*['"]key(?:down|up)['"]""", ("page",)),
	Lead(
		"E1",
		"a save the kit would make: «Saved» toast, Save disabled, the doc mutated",
		r""":disabled="!\w*(?:dirty|changed)|toast[\w.]*\([^)]*Saved|\.doc\.\w+\s*=(?!=)""",
		("page",),
	),
	Lead(
		"E2",
		"a window around the kit: Cancel, Close, Back, dialog.*",
		r"""\bdialog\.(?:confirm|alert|prompt)\(|(?:cancelL|l)abel:\s*__\(\s*['"](?:Cancel|Close|Back|Keep it|Stay|Annulla|Chiudi|Indietro)['"]""",
		("page",),
	),
	Lead(
		"E2",
		"a WindowFrame: to read (no act), a few steps, or a question with a real field; a form is a FormDialog with a draft",
		r"<WindowFrame\b",
		("page",),
	),
	Lead(
		"F8",
		"a product stylesheet patching frappe-ui or copying the kit's page rules (kit/base.css)",
		r"^(?!html\.npm2-demo).*(?:bg-surface-gray-10|data-sonner|dialog-overlay|dialog-scroll-container|data-layout='row'|#[0-9a-fA-F]{6})",
		("css",),
	),
	Lead(
		"F8",
		"the AI's sign: is it an AI's, and does every AI value carry it?",
		r"lucide-sparkles|surface-violet|ink-violet",
		("page",),
	),
	Lead(
		"E7",
		"a window mounted and opened in one go: does it see the opening, or start empty?",
		r"<(?:FormDialog|WindowFrame)\b[^>]*\bv-if=",
		("page",),
	),
	Lead(
		"E7",
		"a failure swallowed, or a toast that could be inside an open window",
		r"catch\s*(?:\(\w*\))?\s*\{\s*\}|\.catch\(\s*\(\)\s*=>\s*(?:\{\s*\}|null|undefined)\s*\)",
		("page",),
	),
	Lead(
		"E8",
		"a menu: its items' words, order, red last, who may, empty, phone",
		r"<(?:Dropdown|ContextMenu)\b",
		("page",),
	),
	Lead(
		"E3",
		"a field's look written by the page",
		r"""<(?:FormControl|TextInput|Textarea|DatePicker|EditField|LinkField|ChoiceField|NumberInput)\b[^>]*\bvariant=|placeholder=["'](?:Search|Select|Cerca|Seleziona)""",
		("page",),
	),
	Lead("E4", "a file added around the kit", r"""type=["']file["']|FileUploader|\.files\[0\]""", ("page",)),
	Lead(
		"E5",
		"the network checked by hand",
		r"navigator\.onLine|\bonline['\"]\s*,|AbortController|timeout:\s*\d",
		("page",),
	),
	Lead(
		"F1",
		"a class outside frappe-ui's tokens",
		r"""#[0-9a-fA-F]{6}\b|\b(?:bg|text|border|ring|divide|fill|stroke)-(?:gray|red|green|blue|amber|yellow|orange|teal|cyan|violet|purple|pink|slate|zinc|neutral|stone|indigo|sky|emerald|rose|lime|fuchsia)-\d{2,3}\b|\brounded(?:-(?:sm|md|lg|xl|2xl))?(?![-\w\[])|\bshadow-inner\b|\b2xl:|\bfont-(?:medium|semibold|bold)\b|\boutline-none\b|transition-all|theme="(?:yellow|orange)\"""",
		("page",),
	),
	Lead(
		"F2",
		"a header or a title written by the page",
		r"<h1\b|\bPageHeader\b",
		("page",),
	),
	Lead(
		"F3",
		"a state drawn by hand",
		r"""Loading\.\.\.|Caricamento|No (?:results|records|data)\b|Nessun(?:o|a)? (?:risultat|dat)|Something went wrong|LoadingIndicator""",
		("page",),
	),
	Lead(
		"F4",
		"a number or a date in the browser's format",
		r"toLocale(?:String|DateString|TimeString)\(|Intl\.(?:NumberFormat|DateTimeFormat)|\.toFixed\(",
		("page",),
	),
	Lead(
		"F5",
		"a second drawing for the phone",
		r"""v-if="[^"]*(?:isMobile|mobile|isPhone)|window\.innerWidth|matchMedia\(""",
		("page",),
	),
	Lead(
		"F6",
		"a control without a name, or the focus removed",
		r"""<div[^>]*@click|<span[^>]*@click|<Button\b(?![^>]*\blabel)[^>]*\bicon=""",
		("page",),
	),
	Lead(
		"F6",
		"words lighter than ink-gray-6: are they read?",
		r"\btext-ink-gray-[1-5]\b",
		("page",),
	),
	Lead(
		"G1",
		"a sentence put together in the translation",
		r"""__\(\s*`[^`]*\$\{|__\(\s*['"][^'"]*['"]\s*\+|_\(\s*f['"]|_\(\s*['"][^'"]*['"]\s*%""",
		("page", "py"),
	),
	Lead(
		"G1", "text in a template outside __()", r""">\s*[A-Z][a-z]+(?: [a-z]+){1,}[.!?]?\s*</""", ("page",)
	),
	Lead(
		"G3",
		"the code's words in a text people read",
		r"""__\(\s*['"][^'"]*\b(?:payload|scope|outcome|not assessable|invalid|transition|docstatus|doctype|null|undefined|is born)\b""",
		("page", "py"),
	),
	Lead(
		"H2",
		"an e2e writing through the page's own session (AGENTS.md rule 22)",
		r"page\.request\.(?:post|put|patch|delete)\(",
		("e2e",),
	),
)


def git(*args: str, cwd: Path) -> str:
	result = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)
	return result.stdout.strip() if result.returncode == 0 else ""


def app_folder(root: Path) -> str:
	"""The app's folder: the one at the root with Frappe's hooks.py (renamed in a product)."""
	for child in sorted(root.iterdir()):
		if child.is_dir() and (child / "hooks.py").is_file():
			return child.name
	sys.exit("No folder with hooks.py at the repository root: run this from a Frappe app's repository.")


def base_ref(root: Path, wanted: str | None) -> str | None:
	"""The ref the product's own code is compared with: the one asked, else boilerplate-upstream when it exists."""
	if wanted:
		return wanted
	for ref in (UPSTREAM_BRANCH, f"origin/{UPSTREAM_BRANCH}"):
		if git("rev-parse", "--verify", "--quiet", ref, cwd=root):
			return ref
	return None


def skipped(path: str) -> bool:
	return any(part in path for part in SKIP_PARTS) or path.endswith(
		(".min.js", ".lock", ".po", ".pot", ".mo")
	)


def scope_files(
	root: Path, app: str, base: str | None, paths: list[str], include_kit: bool
) -> tuple[list[str], dict]:
	"""The files under review, and the status of each against the base (A added, M changed; empty without a base)."""
	status: dict[str, str] = {}
	if base:
		for line in git("diff", "--name-status", f"{base}...HEAD", cwd=root).splitlines():
			parts = line.split("\t")
			if len(parts) >= 2 and parts[0][:1] in "AMR":
				status[parts[-1]] = parts[0][:1]
		files = list(status)
	else:
		files = git("ls-files", app, "frontend/src", "frontend/e2e", cwd=root).splitlines()
	out = []
	for f in files:
		if skipped(f) or Path(f).suffix not in SOURCE_SUFFIXES or not (root / f).is_file():
			continue
		if not include_kit and f.startswith(KIT_AND_SHELL):
			continue
		if paths and not any(f.startswith(p.rstrip("/") + "/") or f == p for p in paths):
			continue
		out.append(f)
	return sorted(out), status


def kind_of(path: str, app: str) -> str | None:
	if path == f"{app}/hooks.py":
		return "hooks"
	if path.startswith(f"{app}/") and path.endswith(".py"):
		return None if "/tests/" in path or Path(path).name.startswith("test_") else "py"
	if path.startswith(f"{app}/") and path.endswith(".html"):
		return "html"
	if path.startswith("frontend/e2e/"):
		return "e2e"
	if path.startswith("frontend/src/") and path.endswith((".vue", ".ts")):
		return None if path.endswith(".d.ts") else "page"
	if path.startswith("frontend/src/") and path.endswith(".css"):
		return "css"
	return None


def is_comment(line: str) -> bool:
	s = line.strip()
	return s.startswith(("//", "#", "*", "/*", "<!--")) or s.startswith(('"""', "'''"))


def run_leads(root: Path, app: str, files: list[str]) -> list[Lead]:
	leads = [Lead(lead.check, lead.says, lead.pattern, lead.kinds, lead.skip) for lead in LEADS]
	compiled = [re.compile(lead.pattern) for lead in leads]
	for f in files:
		kind = kind_of(f, app)
		if not kind:
			continue
		try:
			lines = (root / f).read_text(encoding="utf-8").splitlines()
		except UNREADABLE:
			continue
		for lead, rx in zip(leads, compiled, strict=True):
			if kind not in lead.kinds or any(f.endswith(s) for s in lead.skip):
				continue
			for n, line in enumerate(lines, 1):
				if not is_comment(line) and rx.search(line):
					lead.hits.append(f"{f}:{n}  {line.strip()[:140]}")
	return leads


# --- the inventory ------------------------------------------------------------------------------------------------


def _const(node: ast.AST | None):
	return node.value if isinstance(node, ast.Constant) else None


def _name(node: ast.AST) -> str:
	if isinstance(node, ast.Call):
		return _name(node.func)
	if isinstance(node, ast.Attribute):
		return f"{_name(node.value)}.{node.attr}"
	if isinstance(node, ast.Name):
		return node.id
	return ""


def modules_of(root: Path, app: str) -> list[dict]:
	"""The modules `<app>/modules.py` declares: key, section, the product's say, and their places."""
	path = root / app / "modules.py"
	if not path.is_file():
		return []
	out: dict[str, dict] = {}
	for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
		if not (isinstance(node, ast.Call) and _name(node.func) == "Module" and node.args):
			continue
		key = _const(node.args[0])
		if not isinstance(key, str):
			continue
		kw = {k.arg: k.value for k in node.keywords if k.arg}
		if key in out:
			# the same module declared again behind a condition: the product keeps it out when it was not chosen
			if _const(kw.get("offered")) is False:
				out[key]["flags"].append("kept out when not chosen")
			continue
		section = kw.get("section")
		if isinstance(section, ast.Call) and section.args:
			label = _const(section.args[0])
		elif section is not None and isinstance(_const(section), str):
			label = f"joins {_const(section)}'s"
		else:
			label = None
		flags = [k for k in ("shared", "always") if _const(kw.get(k)) is True]
		if _const(kw.get("offered")) is False:
			flags.append("not offered")
		if "level" in kw:
			flags.append("levels")
		out[key] = {
			"key": key,
			"section": label or "—",
			"flags": flags,
			"python": (root / app / key).is_dir() or (root / app / "api" / f"{key}.py").is_file(),
			"pages": (root / "frontend/src/pages" / key).is_dir(),
			"doctypes": [
				str(_const(k)) for k in getattr(kw.get("records"), "keys", []) if isinstance(_const(k), str)
			],
		}
	return list(out.values())


def methods_of(root: Path, files: list[str], app: str) -> list[dict]:
	"""Every whitelisted method in the scope, with what guards and declares it."""
	out = []
	for f in files:
		if kind_of(f, app) != "py":
			continue
		try:
			tree = ast.parse((root / f).read_text(encoding="utf-8"))
		except UNPARSABLE:
			continue
		for node in ast.walk(tree):
			if not isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef):
				continue
			names = {_name(d).split(".")[-1]: d for d in node.decorator_list}
			if "whitelist" not in names:
				continue
			wl = names["whitelist"]
			guest = isinstance(wl, ast.Call) and any(
				k.arg == "allow_guest" and _const(k.value) is True for k in wl.keywords
			)
			cap = names.get("require_capability")
			# a literal, or the constant's name (`SHARE`): either way the method checks one
			caps = (
				", ".join(
					str(_const(a)) if isinstance(a, ast.Constant) else _name(a) or "…" for a in cap.args
				)
				or "…"
				if isinstance(cap, ast.Call)
				else None
			)
			declared = "tool" if "tool" in names else "not_a_tool" if "not_a_tool" in names else None
			out.append(
				{
					"where": f"{f}:{node.lineno}",
					"name": node.name,
					"capability": caps,
					"agent": declared,
					"guest": guest,
					"doc": bool(ast.get_docstring(node)),
				}
			)
	return out


PEOPLE_FIELD = re.compile(
	r"^(?:customer|supplier|person|technician|operator|employee|contact|company|worker|inspector|signed_by|"
	r"received_by|done_by|assigned_to|owner_name|client)(?:_name)?$"
)


def doctypes_of(root: Path, files: list[str], app: str) -> list[dict]:
	out = []
	for f in files:
		p = Path(f)
		if not (
			f.startswith(f"{app}/") and "/doctype/" in f and p.suffix == ".json" and p.stem == p.parent.name
		):
			continue
		try:
			d = json.loads((root / f).read_text(encoding="utf-8"))
		except UNREADABLE_JSON:
			continue
		if d.get("doctype") != "DocType":
			continue
		notes = []
		for fld in d.get("fields", []):
			ft, fn = fld.get("fieldtype"), fld.get("fieldname", "")
			if ft == "Dynamic Link":
				notes.append(f"Dynamic Link {fn}")
			elif ft == "Data" and PEOPLE_FIELD.match(fn):
				notes.append(f"a name in Data: {fn}")
			elif ft == "Link" and fld.get("options") == "User" and fn not in ("owner", "user"):
				notes.append(f"Link to User: {fn}")
		kind = (
			"single"
			if d.get("issingle")
			else "child"
			if d.get("istable")
			else "submittable"
			if d.get("is_submittable")
			else ""
		)
		out.append(
			{
				"name": d.get("name"),
				"where": f,
				"kind": kind,
				"fields": len(d.get("fields", [])),
				"notes": notes,
			}
		)
	return out


ROUTE_START = re.compile(r"^\s*\{\s*$|^\s*path:\s*['\"]")


def routes_of(root: Path, files: list[str]) -> list[dict]:
	"""The routes of `frontend/src/router/routes.ts` whose page is in the scope (rough: read the file to be sure)."""
	path = root / "frontend/src/router/routes.ts"
	if not path.is_file():
		return []
	text = path.read_text(encoding="utf-8")
	in_scope = {f for f in files if f.startswith("frontend/src/")}
	out = []
	for chunk in re.split(r"\n(?=\s*path:\s*['\"])", text)[1:]:

		def grab(rx: str, chunk: str = chunk) -> str | None:
			m = re.search(rx, chunk)
			return m.group(1) if m else None

		component = grab(r"import\(\s*['\"]@/([^'\"]+)['\"]")
		page = f"frontend/src/{component}" if component else None
		if in_scope and page not in in_scope:
			continue
		out.append(
			{
				"path": grab(r"path:\s*['\"]([^'\"]*)['\"]"),
				"name": grab(r"name:\s*['\"]([^'\"]+)['\"]"),
				"page": component or "—",
				"module": grab(r"module:\s*['\"]([^'\"]+)['\"]"),
				"menu": grab(r"nav:\s*\{[^}]*label:\s*['\"]([^'\"]+)['\"]"),
				"access": grab(r"access:\s*['\"]([^'\"]+)['\"]"),
				"layout": grab(r"layout:\s*['\"]([^'\"]+)['\"]"),
			}
		)
	return out


def exceptions_of(root: Path) -> list[str]:
	"""The guards' exception lists: findings the product already carries, each with its request."""
	out = []
	for name in sorted((root / "frontend/tests/unit").glob("*-exceptions*.json")):
		try:
			data = json.loads(name.read_text(encoding="utf-8"))
		except UNREADABLE_JSON:
			continue
		entries = (
			data if isinstance(data, list) else data.get("files", data) if isinstance(data, dict) else []
		)
		count = len(entries) if hasattr(entries, "__len__") else 0
		out.append(f"{name.relative_to(root)}: {count} entr{'y' if count == 1 else 'ies'}")
	return out


def scrub(name: str) -> str:
	"""Frappe's folder name for a DocType."""
	return name.strip().lower().replace(" ", "_").replace("-", "_")


def module_paths(root: Path, app: str, module: dict) -> list[str]:
	"""A module's places and its DocTypes' folders."""
	key = module["key"]
	out = [f"{app}/{key}", f"{app}/api/{key}.py", f"frontend/src/pages/{key}"]
	folders = {scrub(d) for d in module["doctypes"]}
	for f in git("ls-files", app, cwd=root).splitlines():
		parts = f.split("/")
		if "doctype" in parts and parts.index("doctype") + 1 < len(parts):
			folder = parts[parts.index("doctype") + 1]
			if folder in folders:
				out.append("/".join(parts[: parts.index("doctype") + 2]))
	return sorted(set(out))


def named_elsewhere(root: Path, app: str, module: dict, scope: set[str]) -> tuple[list[str], list[str]]:
	"""The shared files that name the module (its key, its capabilities, its markers, its DocTypes), and the tests."""
	key = module["key"]
	words = [rf"""['"]{key}['"]""", rf"\b{key}\.\w", rf"(?:example|module):{key}\b"]
	words += [rf"""['"]{re.escape(d)}['"]""" for d in module["doctypes"]]
	rx = re.compile("|".join(words))
	shared, tests = [], []
	for f in git("ls-files", app, "frontend/src", "frontend/tests", "frontend/e2e", cwd=root).splitlines():
		if f in scope or skipped(f) or Path(f).suffix not in SOURCE_SUFFIXES | {".txt"}:
			continue
		try:
			lines = (root / f).read_text(encoding="utf-8").splitlines()
		except UNREADABLE:
			continue
		at = [str(n) for n, line in enumerate(lines, 1) if rx.search(line)]
		if not at:
			continue
		where = f"{f}:{','.join(at[:8])}{'…' if len(at) > 8 else ''}"
		is_test = (
			"/tests/" in f
			or f.startswith("frontend/e2e/")
			or Path(f).name.startswith("test_")
			or ".spec." in f
		)
		(tests if is_test else shared).append(where)
	return shared, tests


RECORD_DECL = re.compile(r"defineRecord(?:<[^>]*>)?\(\s*\{.{0,400}?\bdoctype:\s*['\"]([^'\"]+)['\"]", re.S)
REGISTERED = re.compile(r"registerRecord\(\s*['\"]([^'\"]+)['\"]")


def unregistered_records(root: Path, files: list[str]) -> list[str]:
	"""Kinds of record with a page in the scope (`defineRecord`) that `registerRecord` never names (links, ⌘K, recents)."""
	registered: set[str] = set()
	for f in git("ls-files", "frontend/src", cwd=root).splitlines():
		if f.endswith((".ts", ".vue")):
			try:
				registered |= set(REGISTERED.findall((root / f).read_text(encoding="utf-8")))
			except UNREADABLE:
				continue
	out = []
	for f in files:
		if not (f.startswith("frontend/src/") and f.endswith((".ts", ".vue"))) or f.startswith(
			"frontend/src/kit/"
		):
			continue
		try:
			text = (root / f).read_text(encoding="utf-8")
		except UNREADABLE:
			continue
		out += [f"{d} ({f})" for d in RECORD_DECL.findall(text) if d not in registered]
	return sorted(set(out))


WINDOW_PIECES = ("FormDialog", "WindowFrame", "ActionSheet", "Dialog", "BottomSheet")
MENU_PIECES = ("Dropdown", "ContextMenu", "SplitButton")
PIECE = re.compile(r"<(" + "|".join(WINDOW_PIECES + MENU_PIECES) + r")\b")
ASK = re.compile(r"\bask\.(?:confirm|danger|prompt)\(|\bdialog\.(?:confirm|alert|prompt)\(")


def windows_and_menus(root: Path, files: list[str]) -> list[str]:
	"""Each page's windows and menus, with their lines: the list E7 and E8 walk one by one."""
	out = []
	for f in files:
		if not (f.startswith("frontend/src/") and f.endswith(".vue")):
			continue
		try:
			lines = (root / f).read_text(encoding="utf-8").splitlines()
		except UNREADABLE:
			continue
		found: dict[str, list[str]] = {}
		for n, line in enumerate(lines, 1):
			for m in PIECE.finditer(line):
				found.setdefault(m.group(1), []).append(str(n))
			if ASK.search(line):
				found.setdefault("ask", []).append(str(n))
		if found:
			out.append(f"{f}: " + "; ".join(f"{k} {','.join(v)}" for k, v in found.items()))
	return out


def by_folder(files: list[str]) -> dict[str, list[str]]:
	out: dict[str, list[str]] = {}
	for f in files:
		folder, _, name = f.rpartition("/")
		out.setdefault(folder, []).append(name)
	return out


# --- the print ----------------------------------------------------------------------------------------------------


def section(title: str) -> None:
	print(f"\n## {title}\n")


def main() -> int:
	parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
	parser.add_argument("--base", help="compare with this ref (default: boilerplate-upstream when it exists)")
	parser.add_argument("--all", action="store_true", help="the whole app, whatever the base")
	parser.add_argument(
		"--module", help="one module: its places, its DocTypes, the shared files and tests that name it"
	)
	parser.add_argument("--path", action="append", default=[], help="only files under this path (repeatable)")
	parser.add_argument("--include-kit", action="store_true", help="the kit's and the shell's own files too")
	parser.add_argument("--no-leads", action="store_true", help="the inventory only")
	parser.add_argument(
		"--max", type=int, default=MAX_HITS, help=f"lines shown per lead (default {MAX_HITS})"
	)
	args = parser.parse_args()

	root = Path(git("rev-parse", "--show-toplevel", cwd=Path.cwd()) or Path.cwd())
	app = app_folder(root)
	base = None if args.all else base_ref(root, args.base)
	mods = modules_of(root, app)
	module = None
	if args.module:
		module = next((m for m in mods if m["key"] == args.module), None)
		if not module:
			sys.exit(
				f"No module «{args.module}» in {app}/modules.py: {', '.join(m['key'] for m in mods) or 'none'}"
			)
		args.path += module_paths(root, app, module)
	files, status = scope_files(root, app, base, args.path, args.include_kit)

	print(f"# Review map of `{app}`\n")
	print(f"- Repository: {root} at {git('rev-parse', '--short', 'HEAD', cwd=root) or '?'}")
	print(
		f"- Scope: {'what differs from ' + base if base else 'the whole app'}"
		+ (
			f", the module `{module['key']}`"
			if module
			else f", under {', '.join(args.path)}"
			if args.path
			else ""
		)
		+ ("" if args.include_kit else ", the kit and the shell left out")
	)
	print(f"- Files under review: {len(files)}")
	by_kind: dict[str, int] = {}
	for f in files:
		k = kind_of(f, app) or ("doctype" if "/doctype/" in f and f.endswith(".json") else "other")
		by_kind[k] = by_kind.get(k, 0) + 1
	print("- By kind: " + ", ".join(f"{k} {n}" for k, n in sorted(by_kind.items())))

	section("Files under review: the coverage list (each ends read, or named in the report as not read)")
	for folder, names in by_folder(files).items():
		print(f"- {folder}/: {', '.join(names)}")
	if module:
		shared, tests = named_elsewhere(root, app, module, set(files))
		section(f"Where else `{module['key']}` is declared or named: read these parts too")
		for line in shared or ["none"]:
			print(f"- {line}")
		print("\nTests that name it (H1):")
		for line in tests or ["none"]:
			print(f"- {line}")

	if base:
		section("The boilerplate's files the product changed (A4)")
		owned = [f for f, s in status.items() if s == "M" and f.startswith(UPSTREAM_OWNED)]
		guards = [
			f
			for f, s in status.items()
			if s == "M" and f.startswith("frontend/tests/unit/") and "exceptions" not in f
		]
		shell = [
			f
			for f, s in status.items()
			if s == "M"
			and f.startswith("frontend/src/")
			and f not in owned
			and not f.startswith(f"frontend/src/pages/{app}/")
		]
		print(
			"Changed upstream only (AGENTS.md rule 13): "
			+ (", ".join(owned + guards) if owned or guards else "none")
		)
		print(
			"Other boilerplate files changed (read each change: a line in the shell, or a place of decision 0075?):"
		)
		for f in shell[:60]:
			print(f"- {f}")
		if not shell:
			print("- none")

	section("Modules (A2, A3)")
	for m in mods:
		print(
			("- **in scope** " if module is m else "- ")
			+ f"`{m['key']}` — section {m['section']}"
			+ (f"; {', '.join(m['flags'])}" if m["flags"] else "")
			+ f"; Python {'yes' if m['python'] else 'no'}, pages {'yes' if m['pages'] else 'no'}"
		)
	if not mods:
		print("- no `modules.py`, or no `Module(...)` in it")

	section("Routes of the pages under review (A3, B2, F2)")
	routes = routes_of(root, files)
	for r in routes:
		bits = [f"`{r['path']}`", r["name"] or "—", r["page"]]
		if r["module"]:
			bits.append(f"module {r['module']}")
		if r["menu"]:
			bits.append(f"menu «{r['menu']}»")
		bits.append(f"access {r['access']}" if r["access"] else "NO access")
		if r["layout"]:
			bits.append(f"layout {r['layout']}")
		print("- " + " · ".join(bits))
	if not routes:
		print("- none in the scope")

	section("Whitelisted methods (B2, B4)")
	methods = methods_of(root, files, app)
	for m in methods:
		flags = []
		if not m["capability"]:
			flags.append("NO require_capability: a check inside? read it")
		if not m["agent"]:
			flags.append("neither tool nor not_a_tool")
		if m["guest"]:
			flags.append("allow_guest")
		if not m["doc"]:
			flags.append("no docstring")
		print(
			f"- {m['where']} `{m['name']}` — {m['capability'] or '—'} · {m['agent'] or '—'}"
			+ (f" · {'; '.join(flags)}" if flags else "")
		)
	if not methods:
		print("- none in the scope")

	section("DocTypes (A1, B6, B7)")
	doctypes = doctypes_of(root, files, app)
	for d in doctypes:
		print(
			f"- {d['name']}"
			+ (f" ({d['kind']})" if d["kind"] else "")
			+ f", {d['fields']} fields"
			+ (f" — {'; '.join(d['notes'])}" if d["notes"] else "")
		)
	if not doctypes:
		print("- none in the scope")

	section("Windows and menus: walk each one (E2, E7, E8)")
	for line in windows_and_menus(root, files) or ["none in the scope"]:
		print(f"- {line}")

	section("Kinds of record with a page but no registerRecord (D1)")
	for line in unregistered_records(root, files) or ["none"]:
		print(f"- {line}")

	section("The guards' exception lists (H3)")
	for line in exceptions_of(root) or ["none"]:
		print(f"- {line}")

	if not args.no_leads:
		section(
			"Leads: lines to read, by check (references/review-checks.md); none is a finding until confirmed"
		)
		for lead in run_leads(root, app, files):
			if not lead.hits:
				continue
			print(f"### {lead.check} · {lead.says} ({len(lead.hits)})")
			for hit in lead.hits[: args.max]:
				print(f"- {hit}")
			if len(lead.hits) > args.max:
				print(f"- … {len(lead.hits) - args.max} more (`--max`)")
			print()
	return 0


if __name__ == "__main__":
	try:
		sys.exit(main())
	except BrokenPipeError:  # piped into head: the reader has what it wanted
		sys.exit(0)

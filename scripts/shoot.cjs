#!/usr/bin/env node
/**
 * Screenshots of a page at the widths and themes people use, plus the layout faults a test never sees.
 * SKILL.md › How it looks, step 4: shoot, open every image, critique, fix, shoot again.
 *
 *   node .claude/skills/frappe-ui-screens/scripts/shoot.cjs /boilerplate/quotes/QUO-2026-0005 [more paths]
 *     --base http://dev.localhost:8000   the site (or BASE_URL)
 *     --widths 1440,1280,1024,390        viewport widths; 480 and less is a phone; 1024 is also a wide screen with a
 *                                        panel docked beside the page
 *     --themes light,dark
 *     --out <dir>                        where the PNGs go (default: the OS temp folder) — never the repository
 *     --scale 1                          2 for screenshots a person will see
 *     --lang it                          the interface language (Italian is longer than English)
 *     --tour                             keep a guided tour and a demo site's path panel if the site shows them
 *
 * Signs in as SHOOT_USER / SHOOT_PASSWORD (default Administrator / ADMIN_PASSWORD or «admin»): a dev site only. It only reads; it presses
 * nothing. Run it from the repository root or `frontend/` (it needs Playwright, a dev dependency of every NPM2 product).
 *
 * After each shot it prints what it measured on the page:
 *   - sideways scroll (the page wider than the window);
 *   - crushed text: a text broken into four or more lines of a word or two (a column too narrow for it);
 *   - overlap: a button, link or field drawn over another text (what is clipped, see-through or scrolls under a held
 *     bar is not drawn there).
 * No line printed is not a pass: the images are the check.
 */
const fs = require("fs");
const os = require("os");
const path = require("path");

function load(name) {
  const where = [
    process.cwd(),
    path.join(process.cwd(), "frontend"),
    __dirname,
  ];
  return require(require.resolve(name, { paths: where }));
}

function playwright() {
  for (const name of ["playwright", "@playwright/test"]) {
    try {
      return load(name);
    } catch {
      /* the next one */
    }
  }
  console.error(
    "Playwright not found: run from the repository root or frontend/ after `yarn install`.",
  );
  process.exit(2);
}

function parse(argv) {
  const opts = {
    base: process.env.BASE_URL || "http://dev.localhost:8000",
    widths: [1440, 1280, 1024, 390],
    themes: ["light", "dark"],
    out: path.join(os.tmpdir(), "npm2-shots"),
    scale: 1,
    lang: "",
    tour: false,
    paths: [],
  };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    const next = () => argv[++i];
    if (a === "--base") opts.base = next();
    else if (a === "--widths")
      opts.widths = next().split(",").map(Number).filter(Boolean);
    else if (a === "--themes") opts.themes = next().split(",").filter(Boolean);
    else if (a === "--out") opts.out = next();
    else if (a === "--scale") opts.scale = Number(next()) || 1;
    else if (a === "--lang") opts.lang = next();
    else if (a === "--tour") opts.tour = true;
    else if (a === "-h" || a === "--help") opts.help = true;
    else opts.paths.push(a);
  }
  opts.base = opts.base.replace(/\/$/, "");
  return opts;
}

function slug(p) {
  return (
    p
      .replace(/^https?:\/\/[^/]+/, "")
      .replace(/[^a-zA-Z0-9]+/g, "-")
      .replace(/^-|-$/g, "")
      .slice(0, 80) || "root"
  );
}

/** Runs in the page: what a person would see as broken. */
function measure() {
  const found = [];
  const doc = document.documentElement;
  if (doc.scrollWidth > window.innerWidth + 1) {
    found.push(
      `sideways scroll: the page is ${doc.scrollWidth}px in a ${window.innerWidth}px window`,
    );
  }
  // the part of an element on screen: none under a see-through ancestor (an act shown on hover), and cut by every
  // ancestor that clips or scrolls (a strip scrolled sideways, a board's hours scrolled away)
  const shownBox = (el) => {
    const s = getComputedStyle(el);
    if (
      s.visibility === "hidden" ||
      s.display === "none" ||
      Number(s.opacity) === 0
    )
      return null;
    const r = el.getBoundingClientRect();
    const box = { left: r.left, top: r.top, right: r.right, bottom: r.bottom };
    for (
      let p = el.parentElement;
      p && p !== document.body;
      p = p.parentElement
    ) {
      const ps = getComputedStyle(p);
      if (Number(ps.opacity) === 0) return null;
      if (ps.position === "fixed") break;
      const c = p.getBoundingClientRect();
      if (ps.overflowX !== "visible") {
        box.left = Math.max(box.left, c.left);
        box.right = Math.min(box.right, c.right);
      }
      if (ps.overflowY !== "visible") {
        box.top = Math.max(box.top, c.top);
        box.bottom = Math.min(box.bottom, c.bottom);
      }
    }
    box.width = box.right - box.left;
    box.height = box.bottom - box.top;
    return box.width > 0 &&
      box.height > 0 &&
      box.bottom > 0 &&
      box.top < window.innerHeight * 3
      ? box
      : null;
  };
  const ownText = (el) =>
    [...el.childNodes]
      .filter((n) => n.nodeType === 3)
      .map((n) => n.textContent)
      .join(" ")
      .replace(/\s+/g, " ")
      .trim();
  const texts = [];
  for (const el of document.body.querySelectorAll("*")) {
    if (
      ["SCRIPT", "STYLE", "SVG", "svg", "PATH", "path", "NOSCRIPT"].includes(
        el.tagName,
      )
    )
      continue;
    const t = ownText(el);
    if (t.length < 2) continue;
    const box = shownBox(el);
    if (box) texts.push({ el, t, box });
  }
  const crushed = new Set();
  for (const { el, t } of texts) {
    if (t.length < 16 || !t.includes(" ")) continue;
    const s = getComputedStyle(el);
    const line = parseFloat(s.lineHeight) || parseFloat(s.fontSize) * 1.4;
    const h = el.getBoundingClientRect().height;
    const lines = Math.round(h / line);
    if (lines >= 4 && t.length / lines < 14) {
      const key = t.slice(0, 50);
      if (crushed.has(key)) continue;
      crushed.add(key);
      found.push(
        `crushed text (${lines} lines, ${Math.round(el.getBoundingClientRect().width)}px wide): «${key}»`,
      );
    }
  }
  // a bar held over the page (sticky: the list's band, its foot with the pages): what scrolls under it is not drawn
  // over by it, so a control and a text count only within the same layer
  const layerOf = (el) => {
    for (let e = el; e && e !== document.body; e = e.parentElement) {
      if (getComputedStyle(e).position === "sticky") return e;
    }
    return null;
  };
  const fixedInside = (el) => {
    for (let e = el; e && e !== document.body; e = e.parentElement) {
      if (getComputedStyle(e).position === "fixed") return true;
    }
    return false;
  };
  const controls = [
    ...document.body.querySelectorAll(
      'button, a[href], input, textarea, select, [role="button"]',
    ),
  ]
    .filter((el) => !fixedInside(el))
    .map((el) => ({ el, box: shownBox(el) }))
    .filter((c) => c.box);
  const seen = new Set();
  for (const { el: c, box: a } of controls) {
    for (const { el, t, box: b } of texts) {
      if (c === el || c.contains(el) || el.contains(c) || fixedInside(el))
        continue;
      if (layerOf(c) !== layerOf(el)) continue;
      const w = Math.min(a.right, b.right) - Math.max(a.left, b.left);
      const h = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
      if (w <= 2 || h <= 2) continue;
      // one inside the other is a row's link laid over its cells, or a label inside its button: drawn so on purpose
      const inside = (x, y) =>
        x.left >= y.left - 1 &&
        x.right <= y.right + 1 &&
        x.top >= y.top - 1 &&
        x.bottom <= y.bottom + 1;
      if (inside(b, a) || inside(a, b)) continue;
      const smaller = Math.min(a.width * a.height, b.width * b.height);
      if ((w * h) / smaller < 0.2) continue;
      const name = (c.getAttribute("aria-label") || c.textContent || c.tagName)
        .replace(/\s+/g, " ")
        .trim()
        .slice(0, 40);
      const key = `${name}|${t.slice(0, 40)}`;
      if (seen.has(key)) continue;
      seen.add(key);
      found.push(`overlap: «${name}» over «${t.slice(0, 40)}»`);
    }
  }
  return found.slice(0, 20);
}

async function main() {
  const opts = parse(process.argv.slice(2));
  if (opts.help || !opts.paths.length) {
    console.log(fs.readFileSync(__filename, "utf8").split("*/")[0]);
    process.exit(opts.help ? 0 : 1);
  }
  fs.mkdirSync(opts.out, { recursive: true });
  const { chromium } = playwright();
  const browser = await chromium
    .launch(
      process.env.CHROMIUM_PATH
        ? { executablePath: process.env.CHROMIUM_PATH }
        : {},
    )
    .catch((e) => {
      console.error(String(e.message || e).split("\n")[0]);
      console.error(
        "No browser for this Playwright: set CHROMIUM_PATH to a Chrome binary, or `npx playwright install chromium`.",
      );
      process.exit(2);
    });
  const usr = process.env.SHOOT_USER || "Administrator";
  const pwd =
    process.env.SHOOT_PASSWORD || process.env.ADMIN_PASSWORD || "admin";
  let faults = 0;
  for (const theme of opts.themes) {
    for (const width of opts.widths) {
      const phone = width <= 480;
      const ctx = await browser.newContext({
        viewport: { width, height: phone ? 844 : 900 },
        deviceScaleFactor: opts.scale,
        isMobile: phone,
        hasTouch: phone,
        colorScheme: theme === "dark" ? "dark" : "light",
      });
      await ctx.addInitScript((t) => {
        try {
          localStorage.setItem("theme", t);
        } catch {
          /* private mode */
        }
      }, theme);
      const login = await ctx.request.post(`${opts.base}/api/method/login`, {
        form: { usr, pwd },
      });
      if (!login.ok()) {
        console.error(
          `Sign-in refused (${login.status()}) at ${opts.base}: set SHOOT_USER and SHOOT_PASSWORD for this site.`,
        );
        process.exit(2);
      }
      const page = await ctx.newPage();
      for (const p of opts.paths) {
        let url = /^https?:/.test(p)
          ? p
          : opts.base + (p.startsWith("/") ? p : `/${p}`);
        if (opts.lang)
          url += (url.includes("?") ? "&" : "?") + `_lang=${opts.lang}`;
        await page
          .goto(url, { waitUntil: "networkidle", timeout: 60000 })
          .catch(() => {});
        await page.evaluate(
          (t) => document.documentElement.setAttribute("data-theme", t),
          theme,
        );
        if (!opts.tour) {
          await page.addStyleTag({
            content:
              "[data-tour-card], .tour-dim, .tour-spot, [data-demo-path] { display: none !important; }",
          });
        }
        await page.waitForTimeout(700);
        const file = path.join(opts.out, `${slug(p)}-${width}-${theme}.png`);
        await page.screenshot({ path: file });
        const found = await page.evaluate(measure);
        faults += found.length;
        console.log(file);
        for (const f of found) console.log(`  ! ${f}`);
      }
      await ctx.close();
    }
  }
  await browser.close();
  console.log(
    faults
      ? `${faults} layout fault(s) measured: open the images, fix, shoot again.`
      : "No fault measured. Open every image and critique it: what reads first, what can go.",
  );
}

main().catch((e) => {
  console.error(e);
  process.exit(1);
});

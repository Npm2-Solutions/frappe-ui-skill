# The two brands (decision 0043)

Paths, pieces, live pages and decisions are NPM2's boilerplate's ([npm2-frappe-boilerplate](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate)).

Read before a screen, an e-mail, a page or a paper that shows a logo, a name of the product or of the company, a favicon, or a colour
of a brand. The engine is npm2_core's (`npm2_core.brand`): a product declares its brand, the core says who leads where.

**Contents**
- [The recipe, in ten lines](#the-recipe-in-ten-lines)
- [The product's brand](#the-products-brand)
- [On screen](#on-screen)
- [The shell's bar (decision 0072)](#the-shells-bar-decision-0072)
- [The company's brand](#the-companys-brand)
- [The checks](#the-checks)

## The recipe, in ten lines

```text
1. Two brands: the product's (NPM2's, `npm2_brand` in hooks.py, a `ProductBrand` in `<app>/brand.py`, files in `<app>/public/brand/`)
   and the company's (its `Print Identity` row: `display_name`, `logo`, `logo_dark`, `mark`, `primary_color`).
2. Two voices: the product speaks to members (shell, tab, phone, sign-in, Frappe's pages, e-mails to members, About); the company
   speaks to others (paper, public check, e-mails to its customers, portal) and always wears its own brand.
3. Three modes per site, NPM2's commercial choice in site_config (`npm2_brand_mode`: `product`, `both` default, `company`); read with
   `npm2_core.brand.mode()`, shown in Settings as text with its reason.
4. Who leads where is data: `npm2_core.brand.places` per place and mode; never decide a brand in a component.
5. Draw brands only with `BrandMark` and `BrandLogo` from `@/kit` (object-contain, plate on dark, initials when missing).
6. One brand leads (first, larger); a second comes after and smaller; never two wide logos in a row.
7. Every image goes through `npm2_core.brand.check_image` (SVG cleaned and rewritten, sizes and formats checked, PNG copies); only the
   engine writes the image fields; never a remote URL.
8. Brand colours never enter the app's tokens: sign-in, e-mails, phone, paper, `/q` and a mark's initials only, through
   `look.readable_on` (the server's `color` and `on_color`). One exception, the kit's (decision 0109 §2): the product's
   `accent` paints its one solid button (`applyAccent`, `kit/base.css`) — nothing else, never the company's colour.
9. Customer e-mails go through `npm2_core.brand.mail.send_as_company`; e-mails to members use Frappe's frames, which the core brands.
10. Never set `app_logo_url`, `website_context` favicons or `brand_html` in a product, never read `app_title` for a brand: ask
    `brand.product()`.
```

## The product's brand

`<app>/hooks.py` lists it once: `npm2_brand = ["<app>.brand.npm2_brand"]`. `<app>/brand.py` holds a `ProductBrand(short_name, description,
files, accent, publisher_lines, links, modes, mode, sign_in, support_email)`. The name, the publisher and the address are the hooks'
`app_title`, `app_publisher` and `app_email` (one source, rewritten by `scripts/new_product.py --brand --accent --email`); a product that
answers its customers elsewhere declares `support_email`. Links (`support`, `privacy`, `terms`) are shown only when declared, never
invented; examples and tests use `example.com`. The files have fixed names in `files`: `logo.svg`, `logo-dark.svg`, `mark.svg`,
`mark-32/180/192/512.png`, `mark-maskable-512.png`, `logo-email.png` (96 px high); `npm2_core.brand.declared.problems` names what is
wrong. A product that sells another mode of series says `mode="product"`, and the modes it sells in `modes=`.

## On screen

The boot carries `brand`: `mode`, `places` (the screen's places, each `{lead, second, line}` drawn as a `Brand`), `product`, `words`,
`table`, `lines`, `ours`. A page reads its place with `brandPlace('<place>')` (`@/composables/useBranding`) and draws it with
`BrandPair` (the lead, then the second), `BrandLogo` or `BrandMark`; the tab says `appName`. The brand changes on every open page
through `boilerplate:brand_changed`; the person who changed it sees it at once from the answer (`screen`). `/kit/brand` shows the three
modes side by side.

## The shell's bar (decision 0072)

NPM2, 9 Dec 2026: the bar's brand, photo and menu are made exactly so, all with frappe-ui. The shell already draws it
(`layouts/nav/AppSidebar.vue`, `AppRail.vue`, `PersonFoot.vue`, `pages/You.vue`); a product never draws a bar of its own.

**Two places, two jobs.** The top is the brand: it says where the person is, a click goes Home, it opens no menu
(`BrandHead`). The foot is the person: photo, full name, e-mail and `lucide-chevron-right` (the menu opens beside the bar); a click opens their menu
(`PersonMenu`). The menu's fold is an icon (`lucide-panel-left-close` / `-open`, Tooltip «Collapse (⌘B)») at the right of
the brand head; on the rail and the folded bar it sits above the foot (`RailFoot`). There is no «Collapse» row.

**Shapes.** A brand is always a rounded square (`BrandMark`, `BrandLogo`); a person is always a circle (frappe-ui `Avatar`).

**Sizes.** The leading mark 28 px (`BrandMark size="md"`); the second brand's mark 14 px under the sidebar's name
(`2xs`), 20 px on the rail (`sm`); a wide logo 28 px high, at most 176 px wide, `object-contain`, on the left
(`BrandLogo height="bar"`). The photo: 28 px in the sidebar and on the rail (`Avatar size="lg"`), 24 on the phone's
«You» tab (`md`), 40 in the menu's head (`2xl`), 56 on the «You» page (`size="3xl" class="size-14"`).

**Places, per mode** (the server's table: `sidebar`, `rail`, `account_menu`, `phone`):

| Place | `product` | `both` (default) | `company` |
|---|---|---|---|
| Bar's head | product's mark and name | product's mark and name; under it the company's 14 px mark and name, gray | the company's wide logo; else its mark and name; else its initials on its colour and its name |
| Rail | product's mark on top; photo at the foot | product's mark on top; at the foot the company's 20 px mark (Tooltip), then the photo | the company's mark on top; photo at the foot |
| Menu's foot (`account_menu`) | product's 14 px mark, «Boilerplate · version x» (About's version) | «Boilerplate for Officine Rossi» (`made_for`) | «Made with Boilerplate by NPM2 Solutions» (`made_by`) |
| Phone «You» | no company card; foot: product's mark and name | «Works for» card: the company's logo, under it the product's 14 px mark «with Boilerplate» | «Works for» card with the logo; foot: the `made_by` line |

On the phone, every mode: the «You» tab is the photo at 24 px with its unread dot; the «You» page starts with the photo
at 56 px, the name and the e-mail (a tap opens the profile).

**When something is missing.** No photo: `Avatar`'s initial on gray. A company with no mark: its logo when nearly
square, else its initials on its colour. A long name: one line cut with «…», the whole name in a Tooltip (only when cut).

**Dark.** The company's dark logo; without one, the light logo on the plate. Every mark has a faint ring.

**The person's menu** (frappe-ui `Dropdown`, `side="right" align="end"`), from the top: the head, not an entry (photo
40, name, e-mail); the company switch, only where offered (`offersSwitch`); «Your profile» (Settings on Profile);
«Appearance» with its value (Light / Dark / System); «Language» with its value (the site's languages); a line;
«Settings», only for who may change more than their own profile (the first tab that is not theirs: `firstSharedTab`);
«Apps» (the Desk for a System Manager); «Help and what's new» (the Help panel); a line; «Log out»; a small foot line
with the product. The entries are `layouts/useAppMenu.ts`, the theme and the language `layouts/personChoices.ts`; on the
phone the same two choices are rows of «You».

**Never**: a brand as a circle or in an `Avatar`; a person as a square; a menu on the brand (no `Dropdown` around
`BrandHead`, no `SidebarHeader` with `menu-items`); a second theme or language control (not in Settings › Preferences,
not in a page); Help back in the fixed block (Search, Assistant, Notifications); a brand decided in a component.

## The company's brand

Settings › General › Brand writes it (`settings.branding`), all through General's one door and its one indicator: the name on screen and
the colour as fields, an image checked first (`api.brand.brand_check`, nothing stored) then chosen as the field's value `{ token,
copies }` (the door calls `brand_set_image`, with the browser's PNG copies of a cleaned SVG, which the server draws again); the
indicator's Undo puts the image before back (`brand_restore_image`). No toast beside the indicator. Settings › Print only reads the logo
and the colour. A guest may ask only the brand of a place (`brand_place`), the guest's boot and the phone's manifest: each brand's
`PUBLIC_KEYS` (name, images, colours), never a person, a legal name or a record. A product passes its app (`for_boot(app=…)`,
`for_place(…, app=…)`): two products on one site each wear their own. Where a person is sent after a page of ours goes through
`npm2_core.redirects.local_path` on the server and `localTarget` in the sign-in page: a path of this app, never another site's.

## The checks

`npm2_core/tests/test_brand.py` (places, modes, images, SVG, the store, Frappe's values, the GET that never writes, e-mails),
`<app>/tests/test_brand_api.py` and `test_sign_in.py`, `frontend/tests/unit/brand.spec.ts` and `sign-in.spec.ts`, the e2e
`frontend/e2e/brand.spec.ts` and `sign-in.spec.ts` (the mode `both`, at 1280, 1920 and 390 px, light and dark).

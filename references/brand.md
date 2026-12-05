# The two brands (decision 0043)

Paths, pieces, live pages and decisions are NPM2's boilerplate's ([npm2-frappe-boilerplate](https://github.com/Npm2-Solutions/npm2-frappe-boilerplate)).

Read before a screen, an e-mail, a page or a paper that shows a logo, a name of the product or of the company, a favicon, or a colour
of a brand. The engine is npm2_core's (`npm2_core.brand`): a product declares its brand, the core says who leads where.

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
8. Brand colours never enter the app's tokens: sign-in, e-mails, phone, paper and `/q` only, through `look.readable_on`.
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

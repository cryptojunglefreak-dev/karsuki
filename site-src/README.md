# KARSUKI — website build system

The public site is now **multi-page** with clean URLs and per-language versions,
generated from shared partials so you edit common elements (header, menu, footer)
in **one place**.

## How to edit

| You want to change… | Edit this file | Then |
|---|---|---|
| Header / menu / logos | `partials/header.html` | run Rebuild |
| Footer | `partials/footer.html` | run Rebuild |
| `<head>` / SEO template | `partials/head.html` | run Rebuild |
| Page text, product data, translations, SEO titles | `build.py` (DATA section) and `kit_i18n_data.py` | run Rebuild |
| Product-page / sub-page styling | `../assets/pages.css` | just refresh |
| Shared design system | `../style.css` | just refresh |

**Rebuild:** double-click `Rebuild.command` (or run `python3 build.py`).
It regenerates every page in every language.

**Preview locally:** double-click `Preview.command`, then open http://localhost:8000
(A local server is required — pages use root-absolute paths like `/style.css`.)

## What gets generated (into the folder above this one)

Clean URLs, one folder + `index.html` each:

```
/                         home            /ja/  /zh/  /vi/  /th/  /ko/  (same tree per language)
/products/                product hub
/wrc-body-kit/            product
/22b-body-kit/            product
/22b-bumpers/             product
/22b-wing/                product
/22b-full-set/            product
/wrc-dashboard-panel/     "Available Soon"
/about/                   about
/contact/                 contact
/sitemap.xml  /robots.txt
```

That's **10 pages × 6 languages = 60 pages**, plus sitemap and robots.

## SEO built in

- Unique `<title>` + meta description per page
- `<link rel="canonical">` per page
- `hreflang` alternates for all 6 languages + `x-default` on every page
- Open Graph / Twitter cards (product pages use the product photo)
- JSON-LD: Organization + WebSite (home), Product + BreadcrumbList (product pages), BreadcrumbList (others)
- Breadcrumbs + internal linking (related products) on product pages
- `sitemap.xml` with per-URL language alternates, referenced from `robots.txt`

## Homepage hero (rusty car -> finished 22B)

- Code: `../assets/hero-restore.js`, styles at the end of `../assets/pages.css`, HTML in `build_home()`, texts in `_HERO_T` (6 languages) in `build.py`.
- Images: `../assets/hero/`. To swap them, both photos must have the same size and framing. Then:
  1. `pip3 install opencv-python numpy pillow` (once)
  2. `python3 hero_images.py before.jpg after.jpg` (aligns them, makes desktop + phone versions and `map.webp`)
  3. if the car sits elsewhere in the frame, adjust `CAR` / `MOBILE` at the top of `hero_images.py`, and `CAR_L`, `CAR_R`, `crop` in `hero-restore.js`
  4. raise `?v=1` in the hero block of `build.py`, then Rebuild.

## Photos and speed

- The site shows light WebP copies from `../assets/img/`; originals in `/KARSUKI/` stay as they are.
- New photo: put the original in `/KARSUKI/`, add its name in `build.py` (or `EXTRA_IMAGES` for the slideshow), run `python3 web_images.py /path/to/KARSUKI`, then Rebuild.
- Fonts are served from `../assets/fonts/` (no Google Fonts requests).

## Gadget Shop button

`cart_i18n.py`: change `GADGET_SHOP_READY = False` to `True` and Rebuild; the header button, phone menu, homepage card and footer then link to the shop.

## Language switcher

The flag menu now links to the **same page in the other language**
(e.g. `/22b-body-kit/` ↔ `/ja/22b-body-kit/`) instead of swapping text with JavaScript —
better for search engines.

## Deploying to GitHub Pages

Upload the whole folder (the one containing `index.html`, `ja/`, `KARSUKI/`, `assets/`,
`style.css`, `script.js`, `sitemap.xml`, `robots.txt`). The `site-src/` folder is the
source/build tooling and does not need to be served, but it is harmless if uploaded.
With the custom domain `www.karsuki.com` at the site root, the root-absolute paths resolve correctly.

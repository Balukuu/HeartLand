# Heartland Advocates website

Static site built from the *Website Redesign* PDF (layout) and the *Firm Profile* PDF (content).
No frameworks and no build tooling beyond Python 3 (standard library only).

```
index.html, about.html, ...   the finished website: generated pages at the repo root (GitHub Pages serves the root of main)
capabilities/                 the 33 service pages (generated; the Services page is capabilities.html, URLs unchanged)
assets/css/site.css           all styles (hand-written)
assets/js/site.js             behaviour: menu, search, bios, forms, booking wizard (hand-written)
assets/js/data.js             generated: data for the booking flow and search
assets/img/                   logo mark, wordmark, favicon, hero placeholder
images/                       team photos and hero (WebP), published as they are
tools/
  config.json      firm facts and switches (see below)
  content.py       categories and services, people, articles, sectors, values
  build.py         generates every HTML page + sitemap + data.js
  check.py         link / anchor / alt-text / duplicate-id checker
.nojekyll                     tells GitHub Pages to serve the files as they are (no Jekyll)
.github/workflows/check.yml   runs check.py on every push (it checks; it does not publish)
```

## Publishing on GitHub Pages

The website is the repository root, so GitHub Pages' plain branch deploy serves it; there is no build step on GitHub.

1. Push to `main`.
2. **One time:** repository **Settings → Pages → Build and deployment → Source: Deploy from a branch**, branch **main**, folder **/ (root)**.
3. The site is live at **https://balukuu.github.io/HeartLand/** a minute or two after each push.

Day to day: edit `tools/config.json` / `tools/content.py` (or the hand-written CSS/JS), run `python3 tools/build.py`, then commit **the regenerated
pages together with your edit**. GitHub publishes exactly what is committed, so forgetting to rebuild means the live site misses the change.

Notes
- Every internal link is relative, so the site works under the `/HeartLand/` path. The one exception is `404.html`, which GitHub serves for any missing
  URL at any depth, so it uses links rooted at the site's base path (taken from `site_url`). Open it through the live site, not by double-clicking the file.
- `site_url` in `tools/config.json` feeds canonical links, social-share tags, `sitemap.xml` and `robots.txt`. It is set to the Pages address.
  **When the firm's own domain is connected** (Settings → Pages → Custom domain), set `site_url` to it (for example `https://www.hladvocates.com`),
  rebuild, and commit. `check.py` and the 404 page follow the base path automatically.
- Everything in the repo is public once Pages is on, including `tools/` (it holds the same firm facts the site already shows).
- The build needs Python 3.12+; only the standard library is used, so there is nothing to install.

## Everyday use

```bash
python3 tools/build.py          # regenerate the pages after editing config.json or content.py
python3 tools/check.py          # verify every link, asset and anchor
python3 -m http.server 8000 --bind 127.0.0.1   # preview at http://localhost:8000
```

Edit `assets/css/site.css` and `assets/js/site.js` directly; the build never overwrites them.
Run the build afterwards too: it stamps each page with the file's version, so browsers don't keep showing the old copy.
Rebuilding does overwrite every `.html` file, so make wording changes in `tools/content.py` or `tools/build.py`.

## What still needs real information

Everything below renders as a dashed `[placeholder]` (or hides the feature) until it is set in `tools/config.json`.

| Key | Where it shows |
| --- | --- |
| `consultation_fee`, `consultation_length` | Home, every practice page, booking |
| `advocates_count`, `year_founded` | Nowhere at the moment (the home stats strip was removed; the keys are kept for when it returns) |
| `office_hours` | Home, contact page |
| `cancellation_terms` | Booking summary |
| `whatsapp` (e.g. `256700000000`) | All WhatsApp buttons appear once set; hidden until then |
| `client_portal_url` | Footer "Client portal" link |
| `legal_links` (privacy / terms / cookies) | Footer links; hidden until set |
| `regulatory_note` | Footer line |

## Things that are deliberately not faked

- **Payments.** The booking flow collects area, advocate, time and details, but no payment gateway is connected.
  Until `payment_gateway` is set and a handler is defined (`window.HLPay.start(booking)`, see `site.js`), step 4 produces a
  *booking request* and tells the visitor it has not been sent until they send it by email or WhatsApp.
- **Forms** (contact, newsletter, booking) open the visitor's email app unless `forms_endpoint` points at a service that accepts a JSON POST.
- **Insights.** No articles exist yet, so the home section is omitted and `/insights.html` shows an empty state.
- **Hero photo.** The home hero uses `images/hero/hero.webp` (the sunset port skyline), shown full-viewport in the site blue
  applied in CSS (`.hero__bg` grayscale + `.hero::after` multiply), so any replacement photo gets the same look.
- **Insights articles.** Each article on `insights.html` is a PDF the firm published, copied unchanged into `articles/`, with a
  cover thumbnail in `images/insights/` (render page 1, about 480px wide, WebP). To add one, put both files there and add an
  entry to `ARTICLES` in `tools/content.py` (title, date, author slug, service slug, summary, page count), then rebuild.
  The list is sorted newest first; with no entries the page shows the "first insights are on the way" message instead.
- **Pictorial backgrounds.** The inner-page heroes, the "Ready to…" CTA bands and the mobile menu use the same photo as a
  pre-converted grayscale file, `images/hero/hero-mono.webp`, with the blue tint multiplied over it in CSS (`--photo`,
  `--photo-tint` in `site.css`). To change the picture, replace that file (grayscale, about 1600px wide, under ~120 KB).
  The footer, the sectors band, the booking header and summary, and the buttons are still the plain blue gradient.
  To swap it, overwrite that file and rebuild. The careers band reuses it. If it is missing the build falls back to
  `assets/img/hero.jpg`, then to a drawn placeholder.
- **Home header.** On the home page the nav sits over the photo (3 links left, 3 right, search). Sectors appears once the page is
  scrolled, or when you tab into the header. Other pages use the normal navy bar. The desktop header has no Book button on any page; booking is
  reached from the page buttons and, on phones and tablets, from the menu (the menu keeps its Book a consultation button).

## Motion

Modelled on the feel of winstontaylor.com: calm fades and rises, one expressive moment. Only opacity and translate are animated.

- **Scroll reveals.** Headings, text blocks and cards fade up (1.25rem, 0.55s) as they enter the screen; items in a group follow 90ms apart.
  Elements are tagged automatically from their class names by `reveal_markup()` in `tools/build.py` (`R_STAGGER`, `R_BLOCK`), so
  new sections only need an entry in those sets. The booking page is not tagged.
- **First-visit intro (home).** A blue square with the logo mark expands to fill the screen while the overlay fades, then the hero content rises in.
  It plays once per browser (`localStorage` key `hl-intro`); open `/?replay-intro` to see it again. To remove it, set `HEAD_JS_HOME = HEAD_JS` in `tools/build.py`.
- **Page transitions.** Internal links fade the page out (0.25s) and the next page fades in. No library; see the page transitions block in `site.js`.
- **Hovers.** Nav and footer underlines fade in, buttons switch to the teal accent, capability cards extend a top rule, portraits fade in as they load.
- **People cards and profile drawer** (modelled on winstontaylor.com's People page). Portrait cards show only the name; on hover or keyboard focus the
  shade deepens and role, focus area, office and an arrow open up (grid-rows 0fr to 1fr, 0.3s). On touch screens and below 768px the details are always shown.
  A card opens the profile in a drawer that slides in from the right (0.3s) and slides back out on close, Esc or a click on the dim area; the long bio is
  behind a "Show more" toggle. The open profile is in the URL (`people.html#frank-uche`), so it can be linked. Cards come from `person_card()` and
  `bio_text()` in `tools/build.py`; the drawer behaviour is the dialogs section of `site.js`. Winston Taylor's search/filter bar is not replicated.
- **Accessibility.** With `prefers-reduced-motion`, reveals show instantly and the intro and page fades are skipped. With JavaScript off, everything is simply visible.
  The CSS is the `motion` block in `site.css`; the behaviour is the `motion` section at the top of `site.js`.

## Colours

The blue is the client's banner blue, sampled from the banner image he supplied: a diagonal gradient from deep navy `#06315a` (top-left) to royal blue
`#0055b1` (bottom-right). In `assets/css/site.css`: `--navy-deep` and `--blue` are the two ends, `--navy` (`#00438a`, the middle) is the solid colour for
headings, links, rules and primary buttons, `--grad` (135deg) fills every blue surface (page heroes, sectors, careers and CTA bands, booking header
and summary, menu, intro square), and `--grad-flat` (horizontal) is used by the header and the page hero beneath it so they join without a seam.
The footer is solid `--navy-deep`. The home hero photo is grayscale with a multiply layer in the same blues. Text on the blue is white or the pale blues set in
the same file, kept at 4.5:1 contrast or better; the favicon and `theme-color` repeat the colours.

## Share card

Links shared on WhatsApp, Facebook, LinkedIn, X and similar show a 1200x630 card: `images/social/share-card.jpg` (JPEG, about 100 KB, because WebP previews are
not reliable on every platform). Every page carries `og:*` and `twitter:*` tags for it (built in `page()` in `tools/build.py`), with the page's own title and
description under the image. The image URL is absolute and built from `site_url` in `tools/config.json`, so change that when the custom domain goes live.
The card is designed in `tools/share-card.html`; to redo it after changing the tagline or colours, render it with Chrome and save as JPEG:

```
google-chrome --headless=new --window-size=1200,630 --screenshot=/tmp/share-card.png file://$PWD/tools/share-card.html
python3 -c "from PIL import Image; Image.open('/tmp/share-card.png').convert('RGB').save('images/social/share-card.jpg', quality=86, optimize=True, progressive=True)"
```

Platforms cache previews: after publishing, use Facebook's Sharing Debugger or LinkedIn's Post Inspector to refresh a link they have already seen.

## Content notes

- Services follow the Managing Partner's lists of 2026-12-15 and 2026-12-16: nine categories (Corporate & Financial Advisory, Dispute Resolution, Energy, Natural Resources & Environment, Investment & Real Estate, Tax, Elderly, Family & Estates, Technology, Media & Telecommunications, Intellectual Property, Entertainment & Sports, and Employment) and 33 services. The counts are taken from the list. Services that are not in the lists are kept, unbuilt, in `PARKED_AREAS` in `tools/content.py`. A service with no `lead` (the Technology, Media & Telecommunications ones) is built without a "Who leads it" section and booked without a pre-selected advocate. `ADJ` in `tools/build.py` must have an entry for every service slug.
- Copy for services other than Banking & Finance is a draft written for this build. Have the firm review it before launch.
- A lead advocate is only shown where a partner's profile names that area. Areas with no named lead omit the "Who leads this practice" block.
- Names of the associates and administration staff are as printed on their staff ID cards; edit names and titles in `tools/content.py` (`TEAM`, `SUPPORT`).

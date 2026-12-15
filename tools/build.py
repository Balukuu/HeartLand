#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Builds the Heartland Advocates website into the repository root (GitHub Pages serves the root of main)

    python3 tools/build.py

Stdlib only. Reads tools/config.json + tools/content.py, writes the static HTML pages, sitemap.xml, robots.txt
and assets/js/data.js (the data the booking flow and search use). images/ is published as it is.
Hand-written files (assets/css/site.css, assets/js/site.js, assets/img/*) are never overwritten.
"""
import datetime
import hashlib
import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote, urlparse

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import content as C  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT        # the website lives at the repo root, so GitHub Pages (Deploy from a branch: main / root) can serve it
CFG = json.loads((Path(__file__).resolve().parent / "config.json").read_text(encoding="utf-8"))
YEAR = datetime.date.today().year


def versioned(path):
    """Adds a content hash to an asset link, so browsers fetch the new file as soon as it changes."""
    return f"{path}?v={hashlib.sha256((ROOT / path).read_bytes()).hexdigest()[:8]}"
NAME = "Heartland Advocates"
# Path the site is served from: "/" on a custom domain, "/HeartLand/" on a GitHub Pages project site.
# Only the 404 page needs it (the host serves it for any missing URL, at any depth, so relative links would break there).
SITE_BASE = urlparse(CFG["site_url"]).path.rstrip("/") + "/"
UNSET = []  # config keys that rendered as placeholders (reported at the end)


def esc(s):
    return html.escape(str(s), quote=True)


# ------------------------------------------------------------------ config helpers
def ph(key, label, hint=None):
    """Value from config, or a visible [placeholder] the firm still needs to supply."""
    v = CFG.get(key)
    if v:
        return esc(v)
    if key not in UNSET:
        UNSET.append(key)
    return f'<span class="ph" title="Not set yet: add {key} to tools/config.json">{esc(label)}</span>'


def fee():
    return ph("consultation_fee", "UGX [amount]")


def tel_href():
    return "tel:" + re.sub(r"[^\d+]", "", CFG["phone"])


def wa_url(text=""):
    n = CFG.get("whatsapp")
    return f"https://wa.me/{n}" + (f"?text={quote(text)}" if text else "") if n else None


MAPS_URL = "https://www.google.com/maps/search/?api=1&query=" + quote("Afri Courts, 69 Buganda Road, Nakasero, Kampala")

# ------------------------------------------------------------------ icons
AR = '<svg class="ar" viewBox="0 0 16 16" aria-hidden="true"><path d="M2 8h11M9 3.5 13.5 8 9 12.5" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'
SEARCH_I = '<svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="8.5" cy="8.5" r="5.75" fill="none" stroke="currentColor" stroke-width="1.7"/><path d="m13 13 4.5 4.5" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>'
MENU_I = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 7h18M3 12h18M3 17h18" stroke="currentColor" stroke-width="1.8" stroke-linecap="square"/></svg>'
ARROW_UP = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4.5 11.5 11.5 4.5M5.5 4.5h6v6" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'
CLOSE_I = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 5 14 14M19 5 5 19" stroke="currentColor" stroke-width="1.8" stroke-linecap="square"/></svg>'
CHECK_I = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="m3 8.5 3.2 3.2L13 4.8" fill="none" stroke="currentColor" stroke-width="1.7"/></svg>'


def logo(root, extra="", link=True, tabindex=None, word="white"):
    inner = (
        '<svg class="logo__mark" viewBox="0 0 155 127.2" aria-hidden="true">'
        '<path fill="#7a99a3" d="M71.54 1.87 0 127.13h33.6L88.53 30.97z"/>'
        '<path class="m2" d="M66.52 95.95l16.43 30.08L154.92 0h-33.6z"/>'
        '<path class="m3" d="M99 126.03h32.1L116.3 98.4z"/></svg>'
        f'<img class="logo__word" src="{root}assets/img/wordmark-{word}.png" alt="" width="454" height="136">'
    )
    if link:
        return f'<a class="logo {extra}" href="{root}index.html" aria-label="{NAME}, home">{inner}</a>'
    return f'<div class="logo {extra}" role="img" aria-label="{NAME}">{inner}</div>'


# ------------------------------------------------------------------ data lookups
PEOPLE = {}
for p in C.PARTNERS:
    PEOPLE[p["slug"]] = p
ALL_ADVOCATE_SLUGS = [p["slug"] for p in C.PARTNERS]
N_AREAS = len(C.AREAS)
N_WORDS = {3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten", 11: "eleven", 12: "twelve"}
N_CATS = N_WORDS.get(len(C.CLUSTERS), str(len(C.CLUSTERS)))
ADJ = {
    "banking-finance": "banking", "corporate-transactions-funding": "corporate", "regulatory-compliance": "compliance",
    "litigation": "litigation", "arbitration": "arbitration", "mediation": "mediation",
    "climate-change": "climate", "energy-projects": "energy", "environmental-impact-regulatory-advisory": "environmental",
    "mining-minerals": "mining", "acquisitions-disposals-conveyancing": "acquisitions", "property-finance-security": "property finance",
    "construction-site-development": "construction", "construction-disputes-resolution": "construction disputes", "leasing-agreements": "leasing",
    "tax-compliance": "tax compliance", "tax-disputes-resolution": "tax disputes", "tax-due-diligence": "tax due diligence",
    "debt-recovery": "debt recovery",
    "estate-planning": "estate planning", "family-disputes-resolution": "family disputes", "trusts": "trusts",
    "fintechs": "fintech", "e-commerce": "e-commerce", "media-telecoms-licensing-regulation": "media and telecoms",
    "brand-protection": "brand protection", "franchise-protection-advisory": "franchise", "technology-music-distribution": "music distribution",
    "collective-bargaining-representation": "collective bargaining",
    "employment-disputes": "employment disputes", "employment-policies": "employment policy",
    "agreements-review-representation": "employment agreement", "workforce-planning-compliance": "workforce",
}
assert {x["slug"] for x in C.AREAS} == set(ADJ), "ADJ must cover every service"
SEARCH = []


def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def img_card(slug, alt, lazy=True):
    return f'<img src="@@ROOT@@images/team/card/{slug}.webp" alt="{esc(alt)}" width="480" height="600"{" loading=\"lazy\"" if lazy else ""} decoding="async">'


def person_card(p, mode, with_id=False):
    """Portrait card. The portrait fills the card with the name on it; on hover the role and office expand beneath the name.
    mode: 'open' (button opens the bio drawer), 'link' (links to people.html#slug), 'static' (no profile yet)."""
    if p.get("photo", True):
        photo = f'<div class="person__photo">{img_card(p["slug"], "Portrait of " + p["name"])}</div>'
    else:
        initials = "".join(w[0] for w in p["name"].split()[:2])
        photo = f'<div class="person__photo"><div class="person__mono" aria-hidden="true">{initials}</div></div>'
    name = esc(p["name"])
    title = {"open": f'<button type="button" data-open-bio="{p["slug"]}">{name}</button>',
             "link": f'<a href="people.html#{p["slug"]}">{name}</a>'}.get(mode, name)
    focus = f'<p>{esc(p["focus"])}</p>' if p.get("focus") else ""
    go = f'<span class="person__go" aria-hidden="true">{ARROW_UP}</span>' if mode != "static" else ""
    ident = f' id="{p["slug"]}"' if with_id else ""
    cls = "person" + (" person--static" if mode == "static" else "")
    return (f'<article class="{cls}"{ident}>{photo}'
            '<span class="person__shade person__shade--base" aria-hidden="true"></span>'
            '<span class="person__shade person__shade--hover" aria-hidden="true"></span>'
            f'<div class="person__body"><h3>{title}</h3><div class="person__more"><div class="person__more-in">'
            f'<p>{esc(p["role"])}</p>{focus}<p>Kampala</p>{go}</div></div></div></article>')


def person_circle(p, mode, with_id=False):
    """People-page card (the firm's chosen layout, 2026-12-14): round portrait, name, then ROLE | focus underneath.
    mode: 'open' (name button opens the bio drawer), 'static' (no profile yet). Same hooks as person_card."""
    if p.get("photo", True):
        photo = f'<div class="pcard__photo">{img_card(p["slug"], "Portrait of " + p["name"])}</div>'
    else:
        initials = "".join(w[0] for w in p["name"].split()[:2])
        photo = f'<div class="pcard__photo"><div class="person__mono" aria-hidden="true">{initials}</div></div>'
    name = esc(p["name"])
    title = f'<button type="button" data-open-bio="{p["slug"]}">{name}</button>' if mode == "open" else name
    role = f'<b>{esc(p["role"])}</b>' + (f' <span aria-hidden="true">|</span> {esc(p["focus"])}' if p.get("focus") else "")
    ident = f' id="{p["slug"]}"' if with_id else ""
    cls = "pcard" + (" pcard--static" if mode == "static" else "")
    return f'<article class="{cls}"{ident}>{photo}<h3 class="pcard__name">{title}</h3><p class="pcard__role">{role}</p></article>'


# ------------------------------------------------------------------ shell
NAV_LEFT =[("capabilities", "Services", "capabilities.html"), ("people", "People", "people.html"),
            ("insights", "Insights", "insights.html"), ("sectors", "Sectors", "sectors.html")]
NAV_RIGHT = [("about", "About", "about.html"), ("contact", "Contact", "contact.html"), ("careers", "Careers", "careers.html")]


def header(root, active="", home=False):
    def links(items):
        return "".join(
            f'<a href="{root}{href}"{" aria-current=\"page\"" if key == active else ""}>{label}</a>' for key, label, href in items)

    return f"""<header class="site-header" data-header>
  <div class="wrap site-header__bar{' hero__reveal' if home else ''}">
    <button class="menu-btn" type="button" data-open-menu aria-label="Open menu">{MENU_I}</button>
    <nav class="nav nav--left" aria-label="Primary">{links(NAV_LEFT)}</nav>
    {logo(root)}
    <nav class="nav nav--right" aria-label="Secondary">{links(NAV_RIGHT)}
      <button class="nav__icon" type="button" data-open-search aria-label="Search the site">{SEARCH_I}</button>
    </nav>
    <button class="search-btn-m" type="button" data-open-search aria-label="Search the site">{SEARCH_I}</button>
  </div>
</header>"""


def overlays(root):
    all_links = "".join(f'<a href="{root}{h}">{l}</a>' for _, l, h in NAV_LEFT + NAV_RIGHT)
    return f"""<dialog class="menu" data-menu aria-label="Menu">
  <div class="menu__top">{logo(root)}<button type="button" data-close aria-label="Close menu">{CLOSE_I}</button></div>
  <nav class="menu__nav" aria-label="Menu">{all_links}<a class="btn btn--light" href="{root}book.html">Book a consultation</a></nav>
</dialog>
<dialog class="search" data-search aria-label="Search">
  <form method="dialog" class="search__field" role="search">{SEARCH_I}
    <input type="search" placeholder="Search services, people, sectors…" aria-label="Search" data-search-input autocomplete="off">
    <button class="search__close" value="close">Esc</button></form>
  <div class="search__list" data-search-list role="listbox" aria-label="Results"></div>
</dialog>"""


CREDIT = 'Developed by <a href="https://blactec.ug">Blactec</a>'


def footer(root):
    legal = [(lbl, CFG["legal_links"].get(k)) for k, lbl in (("privacy", "Privacy"), ("terms", "Terms"), ("cookies", "Cookies"))]
    legal_html = "".join(f'<a href="{esc(u)}">{l}</a>' for l, u in legal if u)
    wa = wa_url()
    portal = CFG.get("client_portal_url")
    return f"""<footer class="footer">
  <div class="wrap">
    <div class="footer__top">
      <div>{logo(root)}<p class="footer__tag">{esc(CFG['tagline'])}</p></div>
      <div><h4>Firm</h4><ul>
        <li><a href="{root}capabilities.html">Services</a></li><li><a href="{root}sectors.html">Sectors</a></li>
        <li><a href="{root}people.html">People</a></li><li><a href="{root}about.html">About</a></li><li><a href="{root}careers.html">Careers</a></li></ul></div>
      <div><h4>Contact</h4><ul>
        <li><a href="{tel_href()}">{esc(CFG['phone'])}</a></li>
        {f'<li><a href="{wa}">WhatsApp</a></li>' if wa else ''}
        <li><a href="mailto:{esc(CFG['email'])}">{esc(CFG['email'])}</a></li>
        <li><a href="{root}contact.html">Nakasero, Kampala</a></li></ul></div>
      <div><h4>Clients</h4><ul>
        <li><a href="{root}book.html">Book a consultation</a></li>
        {f'<li><a href="{esc(portal)}">Client portal</a></li>' if portal else ''}
        <li><a href="{root}insights.html">Insights</a></li></ul></div>
    </div>
    <div class="footer__bottom"><span>© {YEAR} {NAME}. All rights reserved.</span>
      <span>{esc(CFG['regulatory_note']) if CFG.get('regulatory_note') else ''}</span>
      <span class="footer__legal">{legal_html}</span>
      <span>{CREDIT}</span></div>
  </div>
</footer>"""


def mini_foot():
    wa = wa_url()
    bits = [f'<a href="{tel_href()}">{esc(CFG["phone"])}</a>']
    if wa:
        bits.append(f'<a href="{wa}">WhatsApp</a>')
    bits.append(f'<a href="mailto:{esc(CFG["email"])}">{esc(CFG["email"])}</a>')
    return f"""<div class="mini-foot"><div class="wrap mini-foot__in"><span>© {YEAR} {NAME} · Nakasero, Kampala</span><span>{' · '.join(bits)}</span><span>{CREDIT}</span></div></div>"""


# ------------------------------------------------------------------ motion markup
# Scroll reveals (see the motion section of assets/js/site.js and the "motion" block of site.css):
#   data-reveal          one block fades up when scrolled into view
#   data-reveal-stagger  the element's children fade up one after another
# Tagging is done here, from class names, so the page builders stay free of animation markup.
_VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
_TAG = re.compile(r"<(/?)([a-zA-Z][a-zA-Z0-9]*)((?:\s[^<>]*?)?)(/?)>")
R_STAGGER = {"cap-grid", "steps", "people-grid", "sector-list", "sector-rows", "area-list", "where",
             "insights", "post-list", "values", "cta-band__in", "careers__inner", "news__inner", "contact-list"}
R_BLOCK = {"eyebrow", "lede", "page-hero__cta", "how__cta", "lead-card", "faq", "talk", "other", "facts", "statement",
           "prose", "people-intro", "form-grid", "help", "cluster__head", "people-group__head"}
R_SKIP = {"hero", "subnav"}       # subtrees that are never tagged
R_TEXT_PARENT = {"prose-sec", "sectors"}    # plain <p> inside these fade up too


def reveal_markup(page_html):
    start, end = page_html.find("<main"), page_html.find("</main>")
    if start < 0 or end < 0:
        return page_html
    seg, out, pos, stack = page_html[start:end], [], 0, []   # stack entries: (tag, classes, tagged, skip)
    for m in _TAG.finditer(seg):
        closing, tag, attrs, selfclose = m.groups()
        tag = tag.lower()
        out.append(seg[pos:m.start()])
        pos = m.end()
        if closing:
            for i in range(len(stack) - 1, -1, -1):
                if stack[i][0] == tag:
                    del stack[i:]
                    break
            out.append(m.group(0))
            continue
        cm = re.search(r'class="([^"]*)"', attrs)
        cls = set(cm.group(1).split()) if cm else set()
        blocked = any(s[2] or s[3] for s in stack) or bool(cls & R_SKIP)
        add = ""
        if not blocked and "data-reveal" not in attrs:
            parent = stack[-1] if stack else None
            if cls & R_STAGGER:
                add = " data-reveal-stagger"
            elif (tag in ("h1", "h2") or cls & R_BLOCK
                  or (tag == "p" and any(s[1] & R_TEXT_PARENT for s in stack))
                  or (tag == "a" and "link" in cls and parent and "sec-head" in parent[1])):
                add = " data-reveal"
        s = m.group(0)
        if add:
            s = (s[:-2] + add + "/>") if selfclose else (s[:-1] + add + ">")
        out.append(s)
        if not (selfclose or tag in _VOID):
            stack.append((tag, cls, bool(add), bool(cls & R_SKIP)))
    out.append(seg[pos:])
    return page_html[:start] + "".join(out) + page_html[end:]


# runs in <head> so there is no flash: marks JS as available, and on the home page decides whether the intro plays
HEAD_JS = "<script>document.documentElement.classList.add('js')</script>"
HEAD_JS_HOME = ("<script>(function(d){d.classList.add('js');try{var r=matchMedia('(prefers-reduced-motion: reduce)').matches;"
                "if(/[?&]replay-intro\\b/.test(location.search)||(!r&&!localStorage.getItem('hl-intro'))){"
                "d.classList.add('intro-active');setTimeout(function(){d.classList.remove('intro-active')},7000)}}catch(e){}})(document.documentElement)</script>")
INTRO = ('<div class="intro" data-intro aria-hidden="true"><div class="intro__overlay"></div><div class="intro__square">'
         '<svg class="intro__mark" viewBox="0 0 155 127.2"><path fill="#7a99a3" d="M71.54 1.87 0 127.13h33.6L88.53 30.97z"/>'
         '<path fill="#fff" d="M66.52 95.95l16.43 30.08L154.92 0h-33.6z"/><path fill="#fff" d="M99 126.03h32.1L116.3 98.4z"/></svg></div></div>')


def page(path, title, desc, body, *, active="", home=False, body_class="", head_extra="", chrome=True, noindex=False, reveal=True, root=None):
    """Wrap a page body. `path` is the output path relative to the repo root, e.g. 'capabilities/tax.html'."""
    depth = path.count("/")
    root = "../" * depth if root is None else root
    body = body.replace("@@ROOT@@", root)
    if reveal:
        body = reveal_markup(body)
    full_title = title if title.startswith(NAME) else f"{title} | {NAME}"
    url = CFG["site_url"].rstrip("/") + "/" + ("" if path == "index.html" else path)
    og_img = CFG["site_url"].rstrip("/") + "/images/social/share-card.jpg"   # 1200x630 link-preview card, made from tools/share-card.html
    og_alt = f"{NAME}: {CFG['tagline']}"
    out = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full_title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#00438a">
{'<meta name="robots" content="noindex">' if noindex else ''}
<link rel="canonical" href="{esc(url)}">
<link rel="icon" href="{root}assets/img/favicon.svg" type="image/svg+xml">
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}"><meta property="og:locale" content="en_GB">
<meta property="og:title" content="{esc(full_title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{esc(url)}">
<meta property="og:image" content="{esc(og_img)}"><meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{esc(og_alt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(full_title)}"><meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{esc(og_img)}"><meta name="twitter:image:alt" content="{esc(og_alt)}">
<link rel="preload" href="{root}assets/fonts/outfit-latin.woff2" as="font" type="font/woff2" crossorigin>
{HEAD_JS_HOME if home else HEAD_JS}
<link rel="stylesheet" href="{root}{versioned('assets/css/site.css')}">
{head_extra}
</head>
<body class="{'is-home ' if home else ''}{body_class}">
{INTRO if home else ''}
<a class="skip" href="#main">Skip to content</a>
{header(root, active, home) if chrome else ''}
{body}
{overlays(root) if chrome else ''}
<script src="{root}assets/js/data.js"></script>
<script src="{root}{versioned('assets/js/site.js')}" defer></script>
</body>
</html>
"""
    target = SITE / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(out, encoding="utf-8")
    return out


def sec_head(eyebrow, h2, link=None, cls=""):
    a = f'<a class="link" href="{link[1]}">{esc(link[0])} {AR}</a>' if link else ""
    return f'<div class="sec-head {cls}"><div><span class="eyebrow">{eyebrow}</span><h2 class="h2">{h2}</h2></div>{a}</div>'


def newsletter(root, heading="Stay ahead of legal change."):
    return f"""<section class="news" aria-labelledby="news-h"><div class="wrap news__inner">
  <div><h2 id="news-h">{heading}</h2><p>New laws, regulations and insights from our advocates, by email.</p></div>
  <div><form class="inline-form" data-form="newsletter" novalidate>
    <label class="visually-hidden" for="nl-email">Your email address</label>
    <input id="nl-email" name="email" type="email" placeholder="Your email address" autocomplete="email" required>
    <button type="submit">Subscribe {AR}</button></form>
    <p class="form-note" data-note role="status"></p></div></div></section>"""


def cta_band(h2, root, label="Book a consultation", href=None):
    return f"""<section class="cta-band"><div class="wrap cta-band__in"><h2>{h2}</h2>
  <a class="btn btn--light" href="{href or root + 'book.html'}">{label} {AR}</a></div></section>"""


def inner_hero(eyebrow, h1, lede="", cta=""):
    return f"""<section class="page-hero"><div class="wrap">
  <span class="eyebrow">{eyebrow}</span><h1>{h1}</h1>{f'<p class="lede">{lede}</p>' if lede else ''}{cta}</div></section>"""


# ------------------------------------------------------------------ pages
def build_home():
    root = ""
    # hero photo: images/hero/hero.webp (published as it is), else assets/img/hero.jpg, else the drawn placeholder
    hero = next((p for p, f in (("images/hero/hero.webp", ROOT / "images/hero/hero.webp"),
                                ("assets/img/hero.jpg", SITE / "assets/img/hero.jpg")) if f.exists()),
                "assets/img/hero-placeholder.svg")
    n = N_AREAS

    caps = "".join(
        f"""<article class="cap"><span class="cap__n">{i:02d}</span><h3><a href="capabilities.html#{c['slug']}">{esc(c['name'])}</a></h3>
        <p>{esc(' · '.join(x['name'] for x in C.AREAS if x['cluster'] == c['slug']))}</p><span class="link" aria-hidden="true">Explore {AR}</span></article>"""
        for i, c in enumerate(C.CLUSTERS, 1))

    steps = [("Choose your service", "Pick the service that fits, or ask us to route you.", "Or ask us to route you."),
             ("Pick a time", "Choose an advocate and meet at our Nakasero office or by video.", "Office in Nakasero or video."),
             ("Pay securely", "MTN MoMo, Airtel Money or card, with an instant receipt.", "MoMo, Airtel Money or card."),
             ("Meet and follow up", "Share documents and track next steps in your client portal.", "Documents and progress in your client portal.")]
    steps_html = "".join(f'<li class="step"><span class="step__n">{i:02d}</span><h3>{t}</h3><p><span class="only-desktop">{d}</span><span class="only-mobile">{m}</span></p></li>'
                         for i, (t, d, m) in enumerate(steps, 1))
    wa = wa_url("Hello Heartland Advocates, I would like to talk about a consultation.")
    talk = (f'Prefer to talk first? <a class="u" href="{wa}">WhatsApp us</a> or <a class="u" href="{tel_href()}">call {esc(CFG["phone"])}</a>.'
            if wa else f'Prefer to talk first? <a class="u" href="{tel_href()}">Call {esc(CFG["phone"])}</a>.')

    sectors = "".join(f'<li><a href="sectors.html#{slugify(s)}">{esc(s)} {AR}</a></li>' for s in C.SECTORS_HOME)
    sectors += f'<li><a href="sectors.html">More sectors {AR}</a></li>'

    people = ""
    for slug in C.PEOPLE_HOME:
        p = PEOPLE[slug]
        people += person_card(p, "link")

    addr = "".join(f"{esc(l)}<br>" for l in CFG["address_lines"])
    body = f"""<main id="main">
<section class="hero" aria-label="Introduction">
  <div class="hero__bg" style="background-image:url({hero})"></div>
  {logo(root, 'hero__logo hero__reveal', link=False)}
  <div class="hero__inner"><h1 class="hero__reveal">Empowering Ambition, Leading Change.</h1>
    <a class="btn btn--light hero__reveal" href="people.html">Meet our people</a></div>
</section>
<section class="section" id="services"><div class="wrap">
  {sec_head('Services', 'With you in the moments that matter.', (f'All {n} services', 'capabilities.html'))}
  <div class="cap-grid">{caps}</div>
</div></section>

<section class="section section--band" id="how-it-works"><div class="wrap">
  <div class="sec-head"><div><span class="eyebrow">How it works</span><h2 class="h2">Getting advice is simple.</h2></div>
    <p class="how__aside">One clear fee for a first consultation: <strong>{fee()}</strong>, paid online when you book.</p></div>
  <ol class="steps">{steps_html}</ol>
  <div class="how__cta"><a class="btn btn--primary" href="book.html">Book a consultation {AR}</a><p>{talk}</p></div>
</div></section>

<section class="section section--navy" id="sectors"><div class="wrap sectors">
  <div><span class="eyebrow">Sectors</span><h2 class="h2">Fluent in your world.</h2><p>Sector knowledge behind every matter, from farm to port to boardroom.</p></div>
  <ul class="sector-list">{sectors}</ul>
</div></section>

<section class="section" id="people"><div class="wrap">
  {sec_head('People', 'Working with you, shoulder to shoulder.', ('All advocates', 'people.html'))}
  <div class="people-grid">{people}</div>
</div></section>

<section class="section section--band" id="contact"><div class="wrap where">
  <div><span class="eyebrow">Where you need us</span><h2 class="h2">In Nakasero, or wherever you are.</h2></div>
  <div class="where__col"><h3>Kampala office</h3><address><p>{addr}</p></address><p>Mon–Fri {ph('office_hours', '[office hours]')}</p>
    <a class="link" href="{MAPS_URL}" rel="noopener">Get directions {AR}</a></div>
  <div class="where__col"><h3>By video, anywhere</h3><p>Consultations online for clients across Uganda and abroad. Pay by MTN MoMo, Airtel Money or card.</p>
    <a class="link" href="book.html">Book a consultation {AR}</a></div>
</div></section>

<section class="careers" id="careers"><div class="careers__bg" style="background-image:url({hero})"></div>
  <div class="wrap careers__inner"><div><span class="eyebrow" style="color:#dbe6f2">Careers</span><h2>Build your career with us.</h2>
    <p>Career and internship opportunities at {NAME}.</p></div>
    <a class="btn btn--light" href="careers.html">Join us {AR}</a></div></section>
{newsletter(root)}
</main>
{footer(root)}"""

    ld = {"@context": "https://schema.org", "@type": "LegalService", "name": NAME, "url": CFG["site_url"], "telephone": CFG["phone"],
          "email": CFG["email"], "slogan": CFG["tagline"],
          "address": {"@type": "PostalAddress", "streetAddress": "5th Floor, Afri Courts, 69 Buganda Road, Nakasero",
                      "addressLocality": "Kampala", "addressCountry": "UG", "postOfficeBoxNumber": CFG["po_box"]}}
    page("index.html", f"{NAME} | {CFG['tagline']}",
         "Heartland Advocates is a forward-thinking Ugandan law firm in Nakasero, Kampala. Empowering Ambition, Leading Change. Book a consultation with an advocate at our office or by video.",
         body, active="", home=True,
         head_extra=f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>')
    SEARCH.append(dict(t="Home", u="index.html", k="home heartland advocates uganda law firm", ty="Page"))


def build_capabilities_index():
    out = ""
    for c in C.CLUSTERS:
        areas = [a for a in C.AREAS if a["cluster"] == c["slug"]]
        rows = "".join(f"""<a href="capabilities/{a['slug']}.html"><span class="cap__n">{i:02d}</span><strong>{esc(a['name'])}</strong>{AR}<span>{esc(a['short'])}</span></a>"""
                       for i, a in enumerate(areas, 1))
        out += f'<section class="cluster" id="{c["slug"]}"><div class="cluster__head"><h2>{esc(c["name"])}</h2></div><div class="area-list">{rows}</div></section>'
    body = f"""<main id="main">
{inner_hero('Services', 'With you in the moments that matter.', f'{N_AREAS} services in {N_CATS} categories, from corporate and financial advisory to the personal matters that need a steady hand.')}
<section class="section section--page"><div class="wrap">{out}</div></section>
{cta_band('Not sure which service fits? Tell us and we will route you.', '')}
</main>
{newsletter('')}{footer('')}"""
    page("capabilities.html", "Services", f"{N_AREAS} legal services in {N_CATS} categories at Heartland Advocates, from corporate and financial advisory and dispute resolution to tax, technology, intellectual property and employment.", body, active="capabilities")
    SEARCH.append(dict(t="Services", u="capabilities.html", k="services practice areas capabilities legal", ty="Page"))


def build_practice(a):
    root = "../"
    adj = ADJ[a["slug"]]
    lead = PEOPLE.get(a["lead"]) if a["lead"] else None
    book = f"{root}book.html?area={a['slug']}" + (f"&advocate={lead['slug']}" if lead else "")
    wa = wa_url(f"Hello Heartland Advocates, I have a question about {a['name'].lower()}.")
    sub = [("Overview", "overview"), ("What we help with", "services")] + ([("Who leads it", "lead")] if lead else []) + [("How it works", "how"), ("FAQs", "faqs")]

    help_html = "".join(f'<div class="help__item"><span class="cap__n">{i:02d}</span><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for i, (t, d) in enumerate(a["help"], 1))
    lead_html = ""
    if lead:
        first = lead["name"].split()[0]
        lead_html = f"""<section class="prose-sec" id="lead"><div class="lead-card"><div class="lead-card__photo"><img src="{root}images/team/card/{lead['slug']}.webp" alt="Portrait of {esc(lead['name'])}" width="480" height="600" loading="lazy" decoding="async"></div>
        <div class="lead-card__body"><span class="eyebrow">Who leads this practice</span><h3>{esc(lead['name'])}</h3><p class="role">{esc(lead['role'])} · {esc(lead['focus'])}</p>
        <p>{esc(lead['bio'][0])}</p><a class="btn btn--primary" href="{book}">Book with {esc(first)}</a></div></div></section>"""

    siblings = [x for x in C.AREAS if x["slug"] != a["slug"]]
    siblings.sort(key=lambda x: (x["cluster"] != a["cluster"], 0))
    other = "".join(f'<a href="{x["slug"]}.html">{esc(x["name"])}{AR}</a>' for x in siblings[:7])
    steps = [("Book a time", "Pick an advocate, a time, and office or video. Takes about two minutes."),
             ("Pay online", f"{fee()} by MoMo, Airtel Money or card. You get a receipt straight away."),
             ("Meet and follow up", "Share documents securely before you meet and track next steps in your client portal.")]
    steps_html = "".join(f'<li class="step"><span class="step__n">{i:02d}</span><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(steps, 1))
    faqs = [("How do I book a consultation?", "Choose a time online, pay the consultation fee by MTN MoMo, Airtel Money or card, and we confirm by email and WhatsApp."),
            ("Can I meet by video?", "Yes. Choose “Video call” when you book and we send you a link before the meeting."),
            ("How much does it cost?", f"A first consultation is {fee()}. {esc(CFG['fees_note'])}"),
            ("Is what I share confidential?", "Yes. Everything you share with our advocates is kept confidential.")]
    faq_html = "".join(f"<details><summary>{q}</summary><p>{ans}</p></details>" for q, ans in faqs)
    wa_btns = f'<div class="talk__row"><a class="btn btn--outline" href="{tel_href()}">Call</a><a class="btn btn--outline" href="{wa}">WhatsApp</a></div>' if wa else \
        f'<div class="talk__row" style="grid-template-columns:1fr"><a class="btn btn--outline" href="{tel_href()}">Call {esc(CFG["phone"])}</a></div>'
    hero_cta = f'<div class="page-hero__cta"><a class="btn btn--light" href="{book}">Book a {adj} consultation {AR}</a>' + \
               (f'<a class="link link--light" href="{wa}">Ask a question on WhatsApp</a>' if wa else f'<a class="link link--light" href="{root}contact.html">Ask a question</a>') + "</div>"

    body = f"""<main id="main">
<section class="page-hero"><div class="wrap">
  <div class="page-hero__grid"><div><span class="eyebrow">Service</span><h1>{esc(a['name'])}</h1><p class="lede">{esc(a['intro'])}</p>{hero_cta}</div>
    <dl class="facts"><div><dt>Consultation fee</dt><dd>{fee()}</dd></div><div><dt>Length</dt><dd>{ph('consultation_length', '[Duration]')}</dd></div>
      <div><dt>Meet</dt><dd>Nakasero office or video</dd></div><div><dt>Pay by</dt><dd>MoMo, Airtel Money or card</dd></div></dl></div>
</div></section>
<nav class="subnav" aria-label="On this page"><div class="wrap subnav__in"><span>On this page:</span>{''.join(f'<a href="#{i}">{l}</a>' for l, i in sub)}</div></nav>
<div class="wrap with-aside"><div>
  <section class="prose-sec" id="overview"><h2>Overview</h2><p>{esc(a['overview'])}</p></section>
  <section class="prose-sec" id="services"><h2>What we help with</h2><div class="help help--top">{help_html}</div></section>
  {lead_html}
  <section class="prose-sec" id="how"><h2>How a consultation works</h2><ol class="steps steps--3">{steps_html}</ol></section>
  <section class="prose-sec" id="faqs"><h2>Frequently asked questions</h2><div class="faq">{faq_html}</div></section>
</div>
<aside class="aside" aria-label="Book and related areas">
  <div class="talk"><h2>Talk to a {esc(adj)} advocate</h2><p>Book online any time. We confirm by email{' and WhatsApp' if wa else ''}.</p>
    <a class="btn btn--primary" href="{book}">Book a consultation</a>{wa_btns}<span class="small">What you share with us is confidential.</span></div>
  <div class="other"><h3>Other services</h3>{other}<a class="link link--plain more" href="{root}capabilities.html">All {N_AREAS} services {AR}</a></div>
</aside></div>
{cta_band(f'Ready to discuss your {esc(adj)} matter?', root)}
</main>
{mini_foot()}"""
    page(f"capabilities/{a['slug']}.html", a["name"], a["intro"], body, active="capabilities")
    SEARCH.append(dict(t=a["name"], u=f"capabilities/{a['slug']}.html", k=a["kw"] + " " + a["short"], ty="Service"))


def bio_text(p):
    """First paragraph always shown; the rest expands with a "Show more" button (opens with a smooth height animation)."""
    paras = p["bio"]
    first = f"<p>{esc(paras[0])}</p>"
    if len(paras) == 1:
        return first
    rest = "".join(f"<p>{esc(x)}</p>" for x in paras[1:])
    mid = f'bio-{p["slug"]}-more'
    return (f'{first}<div class="bio__more" id="{mid}"><div class="bio__more-in" inert>{rest}</div></div>'
            f'<button class="bio__toggle" type="button" data-more-toggle aria-controls="{mid}" aria-expanded="false">Show more</button>')


def build_people():
    root = ""

    def card(p, opener):
        return person_circle(p, "open" if opener else "static", with_id=True)

    def group(title, note, items):
        return f'<section class="people-group"><div class="people-group__head"><h2>{title}</h2><span>{note}</span></div><div class="people-grid people-grid--page">{"".join(items)}</div></section>'

    partners = group("Partners", f"{len(C.PARTNERS)} partners", [card(p, True) for p in C.PARTNERS])
    assoc = group("Associates", "", [card(p, False) for p in C.TEAM])
    support_items = [card(p, bool(p.get("bio"))) for p in C.SUPPORT]
    support = group("Support staff", "", support_items)

    dialogs = ""
    for p in C.PARTNERS + [x for x in C.SUPPORT if x.get("bio")]:
        has_photo = p.get("photo", True)
        photo = f'<div class="bio__photo"><img src="@@ROOT@@images/team/full/{p["slug"]}.webp" alt="Portrait of {esc(p["name"])}" loading="lazy" decoding="async"></div>' if has_photo else \
            '<div class="bio__photo"><div class="person__mono" style="aspect-ratio:3/4;font-size:5rem">' + "".join(w[0] for w in p["name"].split()[:2]) + "</div></div>"
        contact = []
        if p.get("phone"):
            contact.append(f'<a href="tel:{re.sub(r"[^\d+]", "", p["phone"])}">{esc(p["phone"])}</a>')
        if p.get("email"):
            contact.append(f'<a href="mailto:{esc(p["email"])}">{esc(p["email"])}</a>')
        cta = f'<a class="btn btn--primary" href="book.html?advocate={p["slug"]}">Book with {esc(p["name"].split()[0])} {AR}</a>' if p in C.PARTNERS else ""
        focus = f" · {esc(p['focus'])}" if p.get("focus") else ""
        dialogs += f"""<dialog class="bio" id="bio-{p['slug']}" aria-labelledby="bio-{p['slug']}-h"><div class="bio__in">{photo}<div class="bio__body">
        <button class="bio__close" type="button" data-close aria-label="Close">{CLOSE_I}</button>
        <span class="eyebrow">{esc(p['role'])}</span><h2 id="bio-{p['slug']}-h">{esc(p.get('full_name', p['name']))}</h2><p class="role">{esc(p['role'])}{focus}</p>
        {bio_text(p)}
        <div class="bio__contact">{' '.join(contact)}</div>{cta}</div></div></dialog>"""

    body = f"""<main id="main">
{inner_hero('People', 'Working with you, shoulder to shoulder.', 'The partners, associates and team behind the firm.')}
<section class="section section--page" style="padding-top:0"><div class="wrap">
  <div class="people-intro"><div><h2 class="h2" style="font-size:clamp(1.9rem,3.2vw,2.8rem)">We don’t just advise. We collaborate.</h2>
    <p style="margin-top:20px;color:var(--muted)">We partner with our clients to unlock opportunities, manage risk, and navigate change with clarity and confidence.</p>
    <a class="link" href="about.html" style="margin-top:12px">About the firm {AR}</a></div>
    <img src="images/group/team-group.webp" alt="The Heartland Advocates team seated and standing in the Nakasero office" width="2400" height="1600"></div>
  {partners}{assoc}{support}
</div></section>
{cta_band('Ready to speak to an advocate?', root)}
</main>
{dialogs}
{footer(root)}"""
    page("people.html", "People", "Meet the partners, associates and team at Heartland Advocates in Nakasero, Kampala.", body, active="people")
    SEARCH.append(dict(t="People", u="people.html", k="team partners advocates associates", ty="Page"))
    for p in C.PARTNERS:
        SEARCH.append(dict(t=p["name"], u=f"people.html#{p['slug']}", k=p["role"] + " " + p["focus"], ty="Partner"))


def build_sectors():
    rows = "".join(f'<a id="{slugify(s)}" href="contact.html?topic={quote("Sector: " + s)}"><span>{esc(s)}</span><small>Ask about this sector {AR}</small></a>' for s in C.SECTORS)
    body = f"""<main id="main">
{inner_hero('Sectors', 'Fluent in your world.', 'Sector knowledge behind every matter, from farm to port to boardroom.')}
<section class="section"><div class="wrap"><div class="sector-rows">{rows}</div></div></section>
{cta_band('Working in one of these sectors?', '')}
</main>
{footer('')}"""
    page("sectors.html", "Sectors", "Sector knowledge behind every matter: agriculture, energy, hospitality, technology, financial services and more.", body, active="sectors")
    SEARCH.append(dict(t="Sectors", u="sectors.html", k=" ".join(C.SECTORS), ty="Page"))


def build_insights():
    posts = ""
    for a in sorted(C.ARTICLES, key=lambda x: x["iso"], reverse=True):
        who, area = PEOPLE.get(a["author"]), C.AREA_BY_SLUG.get(a.get("area"))
        cat = next((c for c in C.CLUSTERS if c["slug"] == a.get("category")), None)
        mb = (ROOT / a["pdf"]).stat().st_size / 1_000_000
        w, h = a["cover_size"]
        by = ""
        if who:
            by = f'By <a href="people.html#{who["slug"]}">{esc(who["name"])}</a>'
        if area:
            by += (" · " if by else "") + f'<a href="capabilities/{area["slug"]}.html">{esc(area["name"])}</a>'
        elif cat:
            by += (" · " if by else "") + f'<a href="capabilities.html#{cat["slug"]}">{esc(cat["name"])}</a>'
        pdf = esc(a["pdf"])
        posts += f"""<article class="post" id="{a['slug']}">
  <a class="post__cover" href="{pdf}" target="_blank" rel="noopener" tabindex="-1" aria-hidden="true"><img src="{esc(a['cover'])}" alt="" width="{w}" height="{h}" loading="lazy" decoding="async"></a>
  <div class="post__body"><div class="insight__meta"><span>{esc(a['kind'])}</span><time datetime="{a['iso']}">{esc(a['date'])}</time></div>
    <h2 class="post__title"><a href="{pdf}" target="_blank" rel="noopener">{esc(a['title'])}</a></h2>
    <p class="post__summary">{esc(a['summary'])}</p>
    <p class="post__by">{by}</p>
    <a class="link" href="{pdf}" target="_blank" rel="noopener">Read the article {AR}</a><span class="post__file">PDF · {a['pages']} pages · {mb:.1f} MB</span></div>
</article>"""
        SEARCH.append(dict(t=a["title"], u=f"insights.html#{a['slug']}", k=f"{a['summary']} {area['name'] if area else cat['name'] if cat else ''}", ty="Article"))
    if posts:
        main = f'<section class="section"><div class="wrap"><div class="post-list">{posts}</div></div></section>'
    else:
        main = ('<section class="section"><div class="wrap"><div class="empty"><h2>Our first insights are on the way.</h2>'
                '<p>Subscribe below and we will email you when new legal updates are published.</p></div></div></section>')
    body = f"""<main id="main">
{inner_hero('Insights', 'Latest thinking.', 'New laws, regulations and commentary from our advocates.')}
{main}
{newsletter('')}
</main>
{footer('')}"""
    page("insights.html", "Insights", "Legal updates and commentary from the advocates at Heartland Advocates.", body, active="insights")
    SEARCH.append(dict(t="Insights", u="insights.html", k="news articles legal updates", ty="Page"))


def build_about():
    vals = "".join(f'<div class="value"><h3>{t}</h3><p>{esc(d)}</p></div>' for t, d in C.VALUES)
    body = f"""<main id="main">
{inner_hero('About', CFG['tagline'], 'A forward-thinking Ugandan law firm, bold, agile and deeply informed by legal expertise.')}
<section class="section"><div class="wrap cols-2">
  <div><span class="eyebrow">Who we are</span><h2 class="h2">Think beyond transactions.</h2></div>
  <div class="prose"><p>Heartland Advocates is a forward-thinking Ugandan law firm dedicated to delivering exceptional legal services across a wide range of practice areas. Our team offers practical experience representing government institutions, state-owned enterprises, national and multinational corporations, NGOs, private individuals, and small to medium-sized enterprises.</p>
  <p>We work with visionary entrepreneurs, companies, and organisations tackling complex legal, commercial, and societal challenges. We don’t just advise, we collaborate. We partner with our clients to unlock opportunities, manage risk, and navigate change with clarity and confidence.</p>
  <p>At the heart of our practice is a commitment to fostering enduring relationships built on trust, integrity, and a shared purpose.</p></div>
</div></section>
<section class="section section--band" style="padding-block:0"><div class="wrap" style="padding-block:clamp(40px,5vw,72px)"><img src="images/group/team-group.webp" alt="The Heartland Advocates team" width="2400" height="1600" style="width:100%;height:auto;max-height:560px;object-fit:cover;object-position:50% 30%" loading="lazy"></div></section>
<section class="section"><div class="wrap"><div class="statement">
  <div><h3>A vision of excellence</h3><p>To be Africa’s leading firm in providing excellent, innovative, and impactful legal services.</p></div>
  <div><h3>A mission to serve</h3><p>To empower our clients to thrive in an evolving legal and business landscape.</p></div></div></div></section>
<section class="section section--page"><div class="wrap"><div class="sec-head"><div><span class="eyebrow">Our core values</span><h2 class="h2">Values that shape our culture.</h2></div></div><div class="values">{vals}</div></div></section>
{cta_band('Meet the people behind the firm.', '', 'Our people', 'people.html')}
</main>
{footer('')}"""
    page("about.html", "About", "Heartland Advocates is a forward-thinking Ugandan law firm. Our vision, mission and the values that shape how we work.", body, active="about")
    SEARCH.append(dict(t="About", u="about.html", k="who we are vision mission values", ty="Page"))


def build_contact():
    wa = wa_url()
    rows = f"""<div><dt>Office</dt><dd>{'<br>'.join(esc(l) for l in CFG['address_lines'])}<br><span style="font-weight:300;color:var(--muted);font-size:.9375rem">{esc(CFG['po_box'])}</span><br>
      <a href="{MAPS_URL}" rel="noopener" class="u" style="font-size:.9375rem">Get directions</a></dd></div>
    <div><dt>Phone</dt><dd><a href="{tel_href()}">{esc(CFG['phone'])}</a></dd></div>
    {f'<div><dt>WhatsApp</dt><dd><a href="{wa}">Message us</a></dd></div>' if wa else ''}
    <div><dt>Email</dt><dd><a href="mailto:{esc(CFG['email'])}">{esc(CFG['email'])}</a></dd></div>
    <div><dt>Hours</dt><dd>Mon–Fri {ph('office_hours', '[office hours]')}</dd></div>"""
    body = f"""<main id="main">
{inner_hero('Contact', 'In Nakasero, or wherever you are.', 'Visit us, call, or send a message. For advice on a specific matter, book a consultation.', f'<div class="page-hero__cta"><a class="btn btn--light" href="book.html">Book a consultation {AR}</a></div>')}
<div class="wrap contact-grid">
  <dl class="contact-list">{rows}</dl>
  <div><h2 class="h3" style="margin-bottom:24px">Send us a message</h2>
  <form data-form="contact" novalidate class="form-grid">
    <div class="field"><label for="c-name">Full name</label><input id="c-name" name="name" autocomplete="name" required></div>
    <div class="field"><label for="c-email">Email</label><input id="c-email" name="email" type="email" autocomplete="email" required></div>
    <div class="field"><label for="c-phone">Phone <span class="opt">(optional)</span></label><input id="c-phone" name="phone" type="tel" autocomplete="tel"></div>
    <div class="field"><label for="c-topic">Subject</label><input id="c-topic" name="topic" placeholder="e.g. Banking &amp; finance"></div>
    <div class="field full"><label for="c-msg">How can we help?</label><textarea id="c-msg" name="message" required></textarea>
      <span class="hint">Please do not include confidential details here. We will cover them when we speak.</span></div>
    <div class="full"><button class="btn btn--primary" type="submit">Send message {AR}</button><p class="form-note" data-note role="status"></p></div>
  </form></div>
</div>
</main>
{footer('')}"""
    page("contact.html", "Contact", "Heartland Advocates, 5th Floor, Afri Courts, 69 Buganda Road, Nakasero, Kampala. Call, email or book a consultation.", body, active="contact")
    SEARCH.append(dict(t="Contact", u="contact.html", k="address phone email map directions", ty="Page"))


def build_careers():
    body = f"""<main id="main">
{inner_hero('Careers', 'Build your career with us.', f'Career and internship opportunities at {NAME}.')}
<section class="section"><div class="wrap"><div class="empty"><h2>Join the team.</h2>
  <p>We are always glad to hear from capable, curious people. Send your CV and a short cover note and tell us what you would like to work on.</p>
  <a class="btn btn--primary" href="mailto:{esc(CFG['email'])}?subject={quote('Career or internship enquiry')}">Email your CV {AR}</a></div></div></section>
</main>
{footer('')}"""
    page("careers.html", "Careers", "Career and internship opportunities at Heartland Advocates.", body, active="careers")
    SEARCH.append(dict(t="Careers", u="careers.html", k="jobs internship work join", ty="Page"))


def build_book():
    root = ""
    groups = ""
    for c in C.CLUSTERS:
        tiles = "".join(f'<label class="tile"><input type="radio" name="area" value="{a["slug"]}"><span>{esc(a["name"])}</span><i></i></label>'
                        for a in C.AREAS if a["cluster"] == c["slug"])
        groups += f'<p class="group-label">{esc(c["name"])}</p><div class="tiles">{tiles}</div>'
    groups += '<p class="group-label">Not sure?</p><div class="tiles"><label class="tile"><input type="radio" name="area" value="help"><span>Help me choose</span><i></i></label></div>'

    adv = '<label class="tile tile--adv"><input type="radio" name="advocate" value="any" checked><div class="mono" aria-hidden="true">·</div><span>First available<small>We will match you</small></span><i></i></label>'
    for p in C.PARTNERS:
        adv += f'<label class="tile tile--adv"><input type="radio" name="advocate" value="{p["slug"]}"><img src="images/team/card/{p["slug"]}.webp" alt="" width="44" height="44"><span>{esc(p["name"])}<small>{esc(p["role"])}</small></span><i></i></label>'

    gateway = bool(CFG.get("payment_gateway"))
    pay = ""
    if gateway:
        pay = '<p class="group-label">Pay with</p><div class="pay">' + "".join(
            f'<label class="tile"><input type="radio" name="pay" value="{v}"{" checked" if i == 0 else ""}><span>{l}</span><i></i></label>'
            for i, (v, l) in enumerate([("mtn", "MTN MoMo"), ("airtel", "Airtel Money"), ("card", "Card")])) + "</div>"
    else:
        pay = f'<div class="notice"><strong>This sends a booking request.</strong>Online payment is not switched on yet. We will confirm your time by email and send payment details with the confirmation.</div>'
    cancel = ph("cancellation_terms", "[Cancellation and rescheduling terms]")
    wa = wa_url()
    help_line = (f'Need help booking? <a href="{wa}">WhatsApp</a> or <a href="{tel_href()}">call {esc(CFG["phone"])}</a>' if wa
                 else f'Need help booking? <a href="{tel_href()}">Call {esc(CFG["phone"])}</a>')

    body = f"""<header class="book-head"><div class="wrap book-head__in">{logo(root)}<p>{help_line}</p></div></header>
<main id="main" class="book"><div class="wrap">
  <h1>Book a consultation</h1>
  <p class="book__sub">About 2 minutes · {fee()} · At our Nakasero office or by video</p>
  <noscript><div class="notice"><strong>JavaScript is needed for online booking.</strong>Please call {esc(CFG['phone'])} or email {esc(CFG['email'])} and we will arrange a time.</div></noscript>
  <div class="wizard">
    <form class="wcard" id="bookForm" novalidate data-book>
      <div class="stepper"><p class="stepper__now" aria-live="polite">Step <b data-step-n>1</b> of 4 · <b data-step-name>Choose a service</b></p>
        <ol><li class="is-now" data-s="1"><button type="button" tabindex="-1"><span>Choose a service</span></button></li><li data-s="2"><button type="button" tabindex="-1"><span>Advocate &amp; time</span></button></li>
        <li data-s="3"><button type="button" tabindex="-1"><span>Your details</span></button></li><li data-s="4"><button type="button" tabindex="-1"><span>Review &amp; pay</span></button></li></ol></div>
      <div class="wcard__in">
        <section data-step="1"><h2 tabindex="-1">What do you need help with?</h2><p class="sub">Choose the closest service. Not sure? Pick “Help me choose” and we will route you.</p>{groups}<p class="form-note is-err" data-err="area" role="alert"></p></section>
        <section data-step="2" hidden><h2 tabindex="-1">Choose an advocate and a time</h2><p class="sub">Pick who you would like to meet, how, and when.</p>
          <p class="group-label">Advocate</p><div class="tiles" data-advocates>{adv}</div>
          <p class="group-label">How would you like to meet?</p><div class="seg">
            <label class="tile"><input type="radio" name="meeting" value="Video call" checked><span>Video call</span><i></i></label>
            <label class="tile"><input type="radio" name="meeting" value="Nakasero office"><span>Nakasero office</span><i></i></label></div>
          <p class="group-label">Preferred date</p><div class="dates" data-dates role="group" aria-label="Preferred date"></div>
          <p class="group-label">Preferred time</p><div class="times" data-times role="group" aria-label="Preferred time"></div>
          <p class="tz">Times are East Africa Time (EAT). We confirm your slot by email{' and WhatsApp' if wa else ''}.</p><p class="form-note is-err" data-err="when" role="alert"></p></section>
        <section data-step="3" hidden><h2 tabindex="-1">Your details</h2><p class="sub">So we know who to expect and how to reach you.</p>
          <div class="form-grid"><div class="field"><label for="b-name">Full name</label><input id="b-name" name="name" autocomplete="name" required></div>
            <div class="field"><label for="b-email">Email</label><input id="b-email" name="email" type="email" autocomplete="email" required></div>
            <div class="field"><label for="b-phone">Phone / WhatsApp</label><input id="b-phone" name="phone" type="tel" autocomplete="tel" required></div>
            <div class="field"><label for="b-co">Company or organisation <span class="opt">(optional)</span></label><input id="b-co" name="company" autocomplete="organization"></div>
            <div class="field full"><label for="b-note">What is this about? <span class="opt">(optional)</span></label><textarea id="b-note" name="note" maxlength="600"></textarea>
              <span class="hint">A line or two is enough. Please keep sensitive details for the consultation itself.</span></div></div>
          <label class="check"><input type="checkbox" name="consent" required><span>I agree that {NAME} may use these details to arrange my consultation.</span></label><p class="form-note is-err" data-err="consent" role="alert"></p></section>
        <section data-step="4" hidden><h2 tabindex="-1">Review and confirm</h2><p class="sub">Check everything looks right.</p>
          <dl class="review" data-review></dl>{pay}</section>
        <section data-step="done" hidden class="done" aria-live="polite"></section>
      </div>
      <div class="wcard__foot"><button type="button" class="btn btn--outline" data-back hidden>Back</button><button type="button" class="btn btn--primary" data-next style="margin-left:auto">Continue</button></div>
    </form>
    <aside class="summary" aria-label="Your booking"><h2>Your booking</h2><dl>
      <div><dt>Service</dt><dd data-sum="area" class="is-empty">Not chosen yet</dd></div>
      <div><dt>Advocate</dt><dd data-sum="advocate" class="is-empty">First available</dd></div>
      <div><dt>When</dt><dd data-sum="when" class="is-empty">Not chosen yet</dd></div>
      <div><dt>Meeting</dt><dd data-sum="meeting">Video call</dd></div></dl>
      <div class="total"><span>Consultation fee</span><strong>{fee()}</strong></div>
      <ul><li>{CHECK_I}<span>Confidential from the first message</span></li>
      <li>{CHECK_I}<span>{'Receipt by email and WhatsApp' if gateway else 'Confirmation by email' + (' and WhatsApp' if wa else '')}</span></li>
      <li>{CHECK_I}<span>{cancel}</span></li></ul></aside>
  </div>
</div></main>
{mini_foot()}"""
    page("book.html", "Book a consultation", "Book a consultation with an advocate at Heartland Advocates. Choose a service, pick a time and meet at our Nakasero office or by video.", body, chrome=False, reveal=False)
    # chrome=False skips overlays; booking has its own slim header, no search/menu needed


def build_404():
    body = f"""<main id="main">{inner_hero('Error 404', 'We can’t find that page.', 'The link may be out of date. Try one of these instead.', f'<div class="page-hero__cta"><a class="btn btn--light" href="@@ROOT@@index.html">Back to home</a><a class="link link--light" href="@@ROOT@@capabilities.html">Services</a></div>')}</main>
{footer(SITE_BASE)}"""
    page("404.html", "Page not found", "Page not found.", body, noindex=True, root=SITE_BASE)


# ------------------------------------------------------------------ data.js, sitemap, robots
def write_data():
    advocates = [dict(slug=p["slug"], name=p["name"], role=p["role"], focus=p["focus"]) for p in C.PARTNERS]
    data = {
        "cfg": {
            "email": CFG["email"], "phone": CFG["phone"], "whatsapp": CFG.get("whatsapp"), "fee": CFG.get("consultation_fee"),
            "endpoint": CFG.get("forms_endpoint"), "gateway": CFG.get("payment_gateway"), "booking": CFG["booking"], "firm": NAME,
        },
        "areas": [dict(slug=a["slug"], name=a["name"], lead=a["lead"]) for a in C.AREAS],
        "advocates": advocates,
        "search": SEARCH,
    }
    (SITE / "assets/js/data.js").write_text("window.HL = " + json.dumps(data, ensure_ascii=False) + ";\n", encoding="utf-8")


def write_seo(paths):
    base = CFG["site_url"].rstrip("/")
    urls = "".join(f"<url><loc>{base}/{'' if p == 'index.html' else p}</loc></url>" for p in sorted(paths) if p not in ("404.html", "book.html"))
    (SITE / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n', encoding="utf-8")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n", encoding="utf-8")


def main():
    SITE.mkdir(exist_ok=True)
    (SITE / "assets/js").mkdir(parents=True, exist_ok=True)
    # clear previously generated html so renamed/removed pages don't linger
    for f in list(SITE.glob("*.html")) + list((SITE / "capabilities").glob("*.html")):
        f.unlink()
    build_home(); build_capabilities_index()
    for a in C.AREAS:
        build_practice(a)
    build_people(); build_sectors(); build_insights(); build_about(); build_contact(); build_careers(); build_book(); build_404()
    write_data()
    pages = [str(p.relative_to(SITE)) for p in sorted(list(SITE.glob("*.html")) + list((SITE / "capabilities").glob("*.html")))]
    write_seo(pages)
    print(f"Built {len(pages)} pages into the repository root")
    if UNSET:
        print("Still showing [placeholders] for:", ", ".join(UNSET), "(edit tools/config.json)")


if __name__ == "__main__":
    main()

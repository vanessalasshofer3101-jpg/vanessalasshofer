#!/usr/bin/env python3
"""
Vanessa Lasshofer: her link page.

One page at /opportunities/ plus a root redirect: her picture, one WhatsApp button, the free guides, a few lines
about her. A guide opens after a name and a WhatsApp number (contact first, 14 Dec 2026); the answer goes to her
sheet, then the guide opens on the page. No email anywhere.

    python3 build.py                 # writes docs/ (GitHub Pages serves it)

The four-question form this replaced is kept in old-form/.
"""
import html
import json
import os
import shutil
from urllib.parse import quote

DOMAIN   = "vanessalasshofer.com"
SITE_URL = f"https://{DOMAIN}"
NAME     = "Vanessa"
FULLNAME = "Vanessa Lasshofer"
ROLE     = "Bali property adviser"

# Her Google Apps Script receiver (apps-script/Code.gs). It only ever appends a row to her sheet.
LEAD_ENDPOINT = "https://script.google.com/macros/s/AKfycbzHsLJLhIZOhxUiXL-SsnbNPx1VerAFnI8cN3kl3nLilM4dm7dskYAFIW4YQeTfLI-g/exec"

# Her business WhatsApp, digits only, no plus.
LEAD_WHATSAPP = "447441340809"

# The guides live at an address that is on no page and in no sitemap.
TOKEN = "k9v3x7"

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "docs")
V = "3"     # raise when links.css or links.js change, so phones fetch the new one

# key: (title, name on the small cover, cover photo, file, line on the big card)
GUIDES = {
    "areas":   ("Where to Buy in Bali", "Where to Buy in Bali", "areas", "where-to-buy-in-bali.pdf",
                "Land prices, who rents there and the catch in every area worth buying in."),
    "kit":     ("The Bali Buyer's Kit", "The Bali Buyer's Kit", "kit", "bali-buyers-kit.pdf",
                "The checklist, 20 questions, 12 lease clauses and 15 red flags to go through before you sign."),
    "own":     ("Owning Property as a Foreigner", "Owning as a Foreigner", "own", "owning-property-in-bali.pdf", ""),
    "rent":    ("The Rental Income Guide", "Rental Income", "rental", "bali-rental-income-guide.pdf", ""),
    "build":   ("The Villa Build Guide", "Building a Villa", "build", "bali-villa-build-guide.pdf", ""),
    "compare": ("Bali vs Dubai vs Thailand vs Vietnam", "Bali vs Dubai vs Thailand", "compare", "bali-vs-dubai-thailand-vietnam.pdf", ""),
    "move":    ("Moving to Bali", "Moving to Bali", "moving", "moving-to-bali.pdf", ""),
    "visa":    ("The Bali Visa Guide", "The Bali Visa Guide", "visa", "bali-visa-guide.pdf", ""),
}
BIG = ["areas", "kit"]

WA_ICON = ('<i><svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
           '<path d="M21 11.5a8.4 8.4 0 0 1-12.6 7.3L3 20.5l1.8-5.2A8.4 8.4 0 1 1 21 11.5z"/></svg></i>')


def e(s):
    return html.escape(s, quote=True).replace("&#x27;", "&rsquo;")


def wa(text):
    return f"https://wa.me/{LEAD_WHATSAPP}?text=" + quote(text)


def ask(key):
    """Where a guide link goes when the page's script did not run: WhatsApp, with the request written out."""
    return wa(f"Hi {NAME}, could you send me your free guide “{GUIDES[key][0]}”?")


def head(title, desc, path):
    schema = json.dumps({
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "ProfessionalService", "@id": f"{SITE_URL}/#org",
             "name": FULLNAME, "url": SITE_URL, "description": desc,
             "areaServed": {"@type": "Place", "name": "Bali, Indonesia"},
             "serviceType": "Property advisory for foreign buyers in Bali"},
            {"@type": "Person", "name": FULLNAME, "jobTitle": ROLE, "image": f"{SITE_URL}/vanessa.jpg",
             "url": SITE_URL, "worksFor": {"@id": f"{SITE_URL}/#org"}},
        ]})
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE_URL}{path}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE_URL}{path}">
<meta property="og:type" content="website">
<meta property="og:image" content="{SITE_URL}/vanessa.jpg">
<meta name="twitter:card" content="summary">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Jost:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/links.css?v={V}">
<meta name="theme-color" content="#F4EDE1">
<script type="application/ld+json">{schema}</script>
</head>
<body>"""


def link_page():
    hello = wa(f"Hi {NAME}, I found you on Instagram. I have a question about property in Bali.")
    big = "\n".join(
        f'<a class="feat rise" style="animation-delay:{.2 + i * .05:.2f}s" rel="noopener" data-g="{k}" href="{ask(k)}">'
        f'<span class="cov"><span class="ph" style="background-image:url(/covers/{GUIDES[k][2]}.jpg)"></span><em>Free guide</em><strong>{e(GUIDES[k][1])}</strong></span>'
        f'<div><h3>{e(GUIDES[k][0])}</h3><p>{e(GUIDES[k][4])}</p><span class="get">Get the guide &rarr;</span></div></a>'
        for i, k in enumerate(BIG))
    small = "\n".join(
        f'  <a class="cov rise" style="animation-delay:{.3 + i * .03:.2f}s" rel="noopener" data-g="{k}" href="{ask(k)}" aria-label="{e(GUIDES[k][0])}, free guide">'
        f'<span class="ph" style="background-image:url(/covers/{GUIDES[k][2]}.jpg)"></span><em>Free guide</em><strong>{e(GUIDES[k][1])}</strong></a>'
        for i, k in enumerate(k for k in GUIDES if k not in BIG))
    cfg = json.dumps({"endpoint": LEAD_ENDPOINT, "wa": LEAD_WHATSAPP, "base": f"/g/{TOKEN}/",
                      "guides": {k: {"t": g[0], "f": g[3]} for k, g in GUIDES.items()}}, ensure_ascii=False)
    return f"""{head(
        FULLNAME + " | Property adviser in Bali",
        "Message me about buying, building or renting out property in Bali, or take one of my free guides.",
        "/opportunities/")}
<main class="wrap">

<header class="me rise">
  <div class="pic"><img src="/vanessa.jpg" alt="{FULLNAME}" width="96" height="96"></div>
  <h1>{FULLNAME}</h1>
  <p class="role">Property adviser &middot; Bali</p>
  <p class="line">I help you find and buy the right property in Bali.</p>
</header>

<a class="go rise" id="wa" style="animation-delay:.08s" target="_blank" rel="noopener" href="{hello}">
  <span class="tx"><b>Message me on WhatsApp</b><small>Buying, building or just looking around? I answer myself.</small></span>
  {WA_ICON}
</a>

<h2 class="rise" style="animation-delay:.14s">Free guides</h2>

{big}

<div class="shelf">
{small}
</div>

<h2 class="rise" style="animation-delay:.5s">About me</h2>
<section class="abt rise" style="animation-delay:.55s">
  <p>I&rsquo;m {NAME}. I live in Bali and help foreigners buy property here: apartments, villas and land.</p>
  <p>I go and see the projects myself and I know the people who build them. So I can tell you plainly what I&rsquo;d pick, and what I&rsquo;d leave.</p>
  <p>Whatever you&rsquo;re planning, ask me before you decide.</p>
  <p class="sig">{NAME}</p>
</section>
<p class="ft">{DOMAIN}</p>
</main>

<a class="fix" id="fix" target="_blank" rel="noopener" href="{hello}">Message me on WhatsApp
  {WA_ICON}</a>

<div class="sheet" id="sheet" hidden>
  <div class="sh-back" data-close></div>
  <div class="sh-card" role="dialog" aria-modal="true" aria-labelledby="sh-t">
    <button class="sh-x" type="button" data-close aria-label="Close">&times;</button>
    <form id="sh-form" novalidate>
      <p class="sh-k">Free guide</p>
      <h3 id="sh-t"></h3>
      <p class="sh-p">Tell me who you are and the guide opens right away.</p>
      <input type="text" name="company" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
      <label>Your name
        <input type="text" name="name" autocomplete="name" autocapitalize="words" spellcheck="false" maxlength="80" enterkeyhint="next"></label>
      <label>Your WhatsApp number
        <span class="tel"><select id="sh-dial" aria-label="Country code" autocomplete="tel-country-code"></select>
        <input type="tel" name="phone" autocomplete="tel-national" inputmode="tel" maxlength="20" enterkeyhint="go"></span></label>
      <p class="sh-err" role="alert"></p>
      <button class="sh-go" type="submit">Open the guide</button>
      <p class="sh-s">I use your number to message you myself. It is never shared, sold or added to a list.</p>
    </form>
    <div id="sh-done" hidden>
      <p class="sh-k" id="sh-n"></p>
      <h3 id="sh-d"></h3>
      <a class="sh-go" id="sh-open" target="_blank" rel="noopener">Open the guide</a>
      <a class="sh-alt" id="sh-wa" target="_blank" rel="noopener">Or ask me to send it on WhatsApp</a>
    </div>
  </div>
</div>

<script>window.VL = {cfg};</script>
<script src="/links.js?v={V}" defer></script>
</body>
</html>"""


def root_redirect():
    """She has no other page yet, so the apex sends people to the only page there is."""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{FULLNAME}</title>
<link rel="canonical" href="{SITE_URL}/opportunities/">
<meta http-equiv="refresh" content="0; url=/opportunities/">
<meta name="robots" content="noindex">
<script>location.replace("/opportunities/");</script>
</head>
<body><p>Redirecting to <a href="/opportunities/">/opportunities/</a></p></body>
</html>"""


def main():
    missing = [g[3] for g in GUIDES.values() if not os.path.exists(os.path.join(ROOT, "guides", g[3]))]
    if missing:
        raise SystemExit("Guide files missing in guides/: " + ", ".join(missing))
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(os.path.join(OUT, "opportunities"))

    open(os.path.join(OUT, "opportunities", "index.html"), "w", encoding="utf-8").write(link_page())
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(root_redirect())
    open(os.path.join(OUT, "CNAME"), "w").write(DOMAIN + "\n")
    open(os.path.join(OUT, ".nojekyll"), "w").write("")
    open(os.path.join(OUT, "robots.txt"), "w").write(
        f"User-agent: *\nAllow: /\nDisallow: /g/\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    open(os.path.join(OUT, "sitemap.xml"), "w").write(
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        f"<url><loc>{SITE_URL}/opportunities/</loc></url></urlset>")

    shutil.copytree(os.path.join(ROOT, "assets"), OUT, dirs_exist_ok=True, ignore=shutil.ignore_patterns(".DS_Store"))
    dst = os.path.join(OUT, "g", TOKEN)
    os.makedirs(dst)
    for g in GUIDES.values():
        shutil.copy(os.path.join(ROOT, "guides", g[3]), dst)

    print(f"Built -> docs/   ({DOMAIN}/opportunities/)")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Vanessa Lasshofer — lead capture only.

One page at /opportunities/ plus a root redirect. No blog, no nav, nothing to
click except the question in front of you. Mirrors the Bali Off Script lead
form: same four questions, same Indonesian-number rule, same sheet handoff.

    python3 build.py
"""
import json, os, shutil
from urllib.parse import quote

DOMAIN   = "vanessalasshofer.com"
SITE_URL = f"https://{DOMAIN}"
NAME     = "Vanessa"
FULLNAME = "Vanessa Lasshofer"
ROLE     = "Bali property adviser"

# Paste the Google Apps Script /exec URL here once it is deployed.
LEAD_ENDPOINT = "https://script.google.com/macros/s/AKfycbzHsLJLhIZOhxUiXL-SsnbNPx1VerAFnI8cN3kl3nLilM4dm7dskYAFIW4YQeTfLI-g/exec"

# Her business WhatsApp, digits only, no plus.
LEAD_WHATSAPP = "447441340809"

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs")

BUDGET = [("A", "Under $100k"), ("B", "$100k to $250k"), ("C", "$250k to $500k"),
          ("D", "$500k and above"), ("E", "Still working it out")]
TIMELINE = [("A", "Ready now"), ("B", "Within 3 months"), ("C", "3 to 6 months"),
            ("D", "6 months or more"), ("E", "Just researching")]


def opts(items):
    return "\n".join(
        f'<button type="button" class="ld-opt" data-value="{v}" aria-pressed="false">'
        f'<b>{k}</b><span>{v}</span></button>' for k, v in items)


def head(title, desc, path):
    schema = json.dumps({
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "ProfessionalService", "@id": f"{SITE_URL}/#org",
             "name": FULLNAME, "url": SITE_URL, "description": desc,
             "areaServed": {"@type": "Place", "name": "Bali, Indonesia"},
             "serviceType": "Property advisory for foreign buyers in Bali"},
            {"@type": "Person", "name": FULLNAME, "jobTitle": ROLE,
             "url": SITE_URL, "worksFor": {"@id": f"{SITE_URL}/#org"}},
        ]})
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE_URL}{path}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE_URL}{path}">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;600&family=Jost:wght@300;400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css">
<meta name="theme-color" content="#2B241C">
<script type="application/ld+json">{schema}</script>
</head>
<body class="lead-body">"""


def lead_page():
    return f"""{head(
        "Find the Right Bali Opportunity | " + FULLNAME,
        "Tell me your budget and timeline and I will come back to you personally "
        "with Bali property opportunities that actually fit. Takes about ten seconds.",
        "/opportunities/")}
<main class="lead">
<div class="lead-card">

<div class="ld-top"><p class="ld-count" id="ld-count"></p></div>
<div class="ld-track"><span id="ld-bar"></span></div>

<div class="ld-body">
<h1 class="sr-only">Find the right property opportunity in Bali</h1>
<p class="sr-only" id="ld-live" aria-live="polite"></p>
<form id="lead" data-endpoint="{LEAD_ENDPOINT}" data-wa="{LEAD_WHATSAPP}" novalidate>

<input type="text" name="company" class="ld-hp" tabindex="-1" autocomplete="off" aria-hidden="true">
<input type="hidden" name="budget"><input type="hidden" name="timeline">

<div class="ld-step on">
<h2>Let me help you find the right opportunity in Bali.</h2>
<p class="ld-sub">Four questions, about ten seconds. Then I look at what actually fits your budget and your timing, and I come back to you myself.</p>
<div class="ld-acts">
<button type="button" class="ld-btn" data-next>Let's go</button>
<span class="ld-hint">10 SECONDS</span>
</div>
</div>

<div class="ld-step" data-field="name">
<h2>First, what's your name?</h2>
<p class="ld-sub">So I know who I'm talking to.</p>
<input type="text" name="name" autocomplete="name" autocapitalize="words" spellcheck="false" placeholder="Your full name" maxlength="80" enterkeyhint="next">
<p class="ld-err"></p>
<div class="ld-acts">
<button type="button" class="ld-btn ghost" data-back>Back</button>
<button type="button" class="ld-btn" data-next>Continue</button>
</div>
</div>

<div class="ld-step" data-field="phone">
<h2>What's the best number to reach you on?</h2>
<p class="ld-sub">I use this to message you directly. It is never shared, sold or added to a list.</p>
<div class="ld-tel">
<select id="ld-dial" aria-label="Country code" autocomplete="tel-country-code"></select>
<input type="tel" name="phone" autocomplete="tel-national" inputmode="tel" placeholder="Phone number" maxlength="20" enterkeyhint="next">
</div>
<input type="email" name="email" class="ld-email" autocomplete="email" inputmode="email" spellcheck="false" placeholder="Email (optional)" maxlength="120" enterkeyhint="next">
<p class="ld-err"></p>
<div class="ld-acts">
<button type="button" class="ld-btn ghost" data-back>Back</button>
<button type="button" class="ld-btn" data-next>Continue</button>
</div>
</div>

<div class="ld-step" data-field="budget">
<h2>What budget are you working with?</h2>
<p class="ld-sub">A rough bracket is fine. It decides which areas and which title types are actually realistic for you.</p>
<div class="ld-opts">{opts(BUDGET)}</div>
</div>

<div class="ld-step" data-field="timeline">
<h2>When are you able to invest?</h2>
<p class="ld-sub">Some deals take months to come together. Others are gone in weeks. Your timing decides which ones are worth showing you.</p>
<div class="ld-opts">{opts(TIMELINE)}</div>
</div>

<div class="ld-step ld-done">
<div class="ld-tick"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12.5l5.5 5.5L20 7"/></svg></div>
<h2>Thank you.</h2>
<p>I will personally contact you, get to know what you're actually looking for, and see whether there's a Bali opportunity worth putting in front of you.</p>
<p class="ld-sign">Kindly, {NAME}<span>BALI PROPERTY ADVISER</span></p>
<div id="ld-fallback" hidden><a href="#" target="_blank" rel="noopener">Message me on WhatsApp</a></div>
</div>

</form>
</div>
</div>
</main>
<script src="/lead.js" defer></script>
</body>
</html>"""


def root_redirect():
    """She has no site yet, so the apex sends people to the only page there is."""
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
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(os.path.join(OUT, "opportunities"))

    open(os.path.join(OUT, "opportunities", "index.html"), "w", encoding="utf-8").write(lead_page())
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(root_redirect())
    open(os.path.join(OUT, "CNAME"), "w").write(DOMAIN + "\n")
    open(os.path.join(OUT, "robots.txt"), "w").write(
        f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    open(os.path.join(OUT, "sitemap.xml"), "w").write(
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        f"<url><loc>{SITE_URL}/opportunities/</loc></url></urlset>")

    for f in os.listdir(os.path.join(os.path.dirname(OUT), "assets")):
        shutil.copy(os.path.join(os.path.dirname(OUT), "assets", f), os.path.join(OUT, f))

    print(f"Built -> docs/   ({DOMAIN}/opportunities/)")


if __name__ == "__main__":
    main()

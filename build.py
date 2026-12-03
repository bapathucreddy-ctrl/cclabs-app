"""Build the CC Creative Labs multi-page site with clean URLs.

Run:   python build.py
Serve: python -m http.server 8765   (from this folder), then open http://localhost:8765/

Each page is written as <slug>/index.html, so URLs read /previs/, /aivs/ and so on,
with no ".html". The home page is index.html at the root. Paths are root-relative
("/assets/...", "/previs/"), so the site must be served from the root of a domain.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).parent

ARR = '<svg class="ar" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
CIRC = '<span class="circle-btn" aria-hidden="true">' + ARR.replace('class="ar" ', '') + '</span>'
PLAY = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg>'

INSTAGRAM = "https://www.instagram.com/cclabs.space/"

NAV = [
    ("film-os", "Film OS"),
    ("previs", "PREVIS"),
    ("aivs", "AIVS"),
    ("afx", "AFX"),
    ("saas", "SaaS"),
    ("projects", "Projects"),
    ("consultancy", "Consultancy"),
]


def u(slug, frag=""):
    """Clean URL for a page slug."""
    return ("/" if slug == "home" else f"/{slug}/") + frag


def btn(href, label, primary=False, ext=False, cls=""):
    attrs = ' target="_blank" rel="noopener"' if ext else ""
    k = "btn magnetic" + (" primary" if primary else "") + (" " + cls if cls else "")
    return f'<a class="{k}" href="{href}"{attrs}><span class="lbl">{label}</span>{ARR}</a>'


def phero(idx, kicker, title_a, title_b, lede, facts, media=""):
    fx = "".join(f"<div><span>{k}</span><b>{v}</b></div>" for k, v in facts)
    return f"""
<section class="phero">
  <div class="wrap">
    <div class="phero-top">
      <div>
        <span class="kicker fade-in">{idx} &nbsp;·&nbsp; {kicker}</span>
        <h1><span class="mask"><span style="--i:0">{title_a}</span></span><span class="mask"><span class="serif" style="--i:1">{title_b}</span></span></h1>
      </div>
      <div class="phero-side">
        <p class="lede fade-in" style="--i:2">{lede}</p>
        <div class="facts fade-in" style="--i:3">{fx}</div>
      </div>
    </div>
    {media}
  </div>
</section>"""


def sec_head(idx, kicker, h2, lede="", extra=""):
    lede_html = f'<p class="lede">{lede}</p>' if lede else ""
    return f"""<div class="sec-head">
      <div class="meta rv"><span class="idx">{idx}</span><span class="kicker">{kicker}</span></div>
      <div class="body rv" style="--d:1"><h2>{h2}</h2>{lede_html}{extra}</div>
    </div>"""


def faq(items):
    rows = "".join(f'<details><summary>{q}<i aria-hidden="true"></i></summary><div class="a">{a}</div></details>' for q, a in items)
    return f'<div class="faq rv">{rows}</div>'


def cta(kicker, a, b, buttons):
    return f"""
<section class="cta">
  <div class="wrap">
    <span class="kicker rv">{kicker}</span>
    <h2 class="rv" style="--d:1">{a} <span class="serif">{b}</span></h2>
    <div class="btns rv" style="--d:2">{buttons}</div>
  </div>
</section>"""


def nav_html(active):
    cur = ' aria-current="page"'
    links = "".join(f'<li><a href="{u(k)}"{cur if k == active else ""}>{t}</a></li>' for k, t in NAV)
    menu = "".join(
        f'<li><a href="{u(k)}" style="--i:{i}"><span>{t}</span><span class="idx">0{i + 1}</span></a></li>'
        for i, (k, t) in enumerate(NAV + [("contact", "Contact")])
    )
    return f"""
<header class="nav">
  <div class="nav-in">
    <a class="brand" href="/" aria-label="CC Creative Labs home">
      <img class="wm" src="/assets/brand/wordmark.svg" alt="CC Creative Labs" width="174" height="38">
      <img class="sym" src="/assets/brand/symbol.svg" alt="" width="40" height="40">
    </a>
    <ul class="links">{links}</ul>
    <div class="nav-right">
      {btn(u("contact"), "Start a project", primary=True, cls="sm")}
      <button class="menu-btn" type="button" aria-label="Menu" aria-expanded="false" aria-controls="menu"><i></i><i></i></button>
    </div>
  </div>
</header>
<div class="menu" id="menu">
  <ol>{menu}</ol>
  <div class="menu-foot"><span>Ideas visualized, stories realized. &nbsp;·&nbsp; <a class="u-link" href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram</a></span><a class="u-link" href="mailto:support@cclabs.space">support@cclabs.space</a></div>
</div>"""


FOOTER = f"""
<footer class="footer">
  <div class="wrap">
    <div class="foot-grid">
      <div class="about">
        <img src="/assets/brand/wordmark.svg" alt="CC Creative Labs" width="260" height="57" style="width:260px">
        <p>An AI operating system for filmmakers, and a software studio that builds and maintains apps and websites for businesses.</p>
        <a class="u-link" href="mailto:support@cclabs.space" style="color:var(--fg)">support@cclabs.space</a>
        <p class="foot-loc">Hyderabad &nbsp;·&nbsp; Bengaluru &nbsp;·&nbsp; Working worldwide</p>
        <a class="foot-social" href="{INSTAGRAM}" target="_blank" rel="noopener me" aria-label="CC Creative Labs on Instagram"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".6" fill="currentColor"/></svg><span>@cclabs.space</span></a>
      </div>
      <div><h4>Film OS</h4><ul><li><a href="{u("film-os")}">Overview</a></li><li><a href="{u("previs")}">PREVIS</a></li><li><a href="{u("aivs")}">AIVS</a></li><li><a href="{u("afx")}">AFX</a></li></ul></div>
      <div><h4>Business</h4><ul><li><a href="{u("saas")}">App development</a></li><li><a href="{u("saas")}">Web development</a></li><li><a href="{u("saas")}">Maintenance</a></li><li><a href="{u("projects")}">Projects</a></li></ul></div>
      <div><h4>People</h4><ul><li><a href="{u("consultancy")}">CC Consultancy</a></li><li><a href="{u("consultancy")}">Resume making</a></li><li><a href="{u("consultancy")}">Interview preparation</a></li><li><a href="{u("contact")}">Contact</a></li></ul></div>
      <div><h4>Resources</h4><ul><li><a href="{u("ai-filmmaking")}">AI filmmaking guide</a></li><li><a href="{u("templates")}">Free templates</a></li><li><a href="{u("templates/call-sheet-template")}">Call sheet template</a></li><li><a href="{u("templates/shot-list-template")}">Shot list template</a></li><li><a href="{u("templates/ats-resume-template")}">Resume template</a></li></ul></div>
    </div>
    <div class="foot-mark" aria-hidden="true">CC Creative Labs</div>
    <div class="foot-bottom"><span>© 2026 CC Creative Labs</span><span class="foot-legal"><a href="{u("privacy")}">Privacy policy</a><a href="{u("cookies")}">Cookie policy</a><button type="button" data-cookie-settings>Cookie settings</button></span><span>From vision to action.</span></div>
  </div>
</footer>"""

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@75..125,300..800&family=Instrument+Serif:ital@0;1&family=Inter:wght@300..600&family=JetBrains+Mono:wght@400;500&display=swap">')


COOKIE_UI = """
<div class="cookie" id="cookie" role="dialog" aria-modal="false" aria-labelledby="cookie-t" hidden>
  <div class="cookie-main">
    <span class="cookie-ico" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"><path d="M21 12.5A9 9 0 1 1 11.5 3a3 3 0 0 0 4 3.6 3 3 0 0 0 3.9 4A3 3 0 0 0 21 12.5z"/><path d="M8.5 10h.01M8 15h.01M12.5 13.5h.01M15.5 16.5h.01"/></svg></span>
    <div>
      <h2 id="cookie-t">Cookies, briefly.</h2>
      <p>We use only what the site needs to work. Analytics and marketing stay off unless you allow them. <a class="u-link" href="/cookies/">Cookie policy</a></p>
    </div>
  </div>
  <div class="cookie-prefs" id="cookiePrefs" hidden>
    <label class="tog"><input type="checkbox" checked disabled><span class="sw"></span><span><b>Necessary</b>Remembers this choice and runs page transitions. Always on.</span></label>
    <label class="tog"><input type="checkbox" name="analytics"><span class="sw"></span><span><b>Analytics</b>Helps us see which pages are useful. Not in use yet.</span></label>
    <label class="tog"><input type="checkbox" name="marketing"><span class="sw"></span><span><b>Marketing</b>Measures campaigns. Not in use yet.</span></label>
  </div>
  <div class="cookie-btns">
    <button class="cbtn ghost" type="button" data-c="customize">Customize</button>
    <button class="cbtn ghost" type="button" data-c="necessary">Necessary only</button>
    <button class="cbtn" type="button" data-c="all">Accept all</button>
    <button class="cbtn" type="button" data-c="save" hidden>Save choices</button>
  </div>
</div>"""


def head_script(intro):
    flag = "1" if intro else "0"
    return ('<script>(function(d,i){d.classList.add("js");var r=matchMedia("(prefers-reduced-motion: reduce)").matches;'
            'try{if(sessionStorage.getItem("cc-nav")){sessionStorage.removeItem("cc-nav");if(!r)d.classList.add("arriving")}'
            'else if(i&&!r&&!sessionStorage.getItem("cc-intro")){d.classList.add("intro-on");sessionStorage.setItem("cc-intro","1")}}'
            'catch(e){if(i&&!r)d.classList.add("intro-on")}})(document.documentElement,' + flag + ')</script>')


# ----------------------------------------------------------------------------- SEO

SITE = "https://cclabs.space"          # canonical domain; change here if the site moves
ORG = "CC Creative Labs"
BUILD_DATE = "2026-12-03"
ORG_ID = SITE + "/#organization"

# Social share image (1200x630, made by make_og.py) and breadcrumb label per page.
OG = {"home": "home", "film-os": "film-os", "previs": "previs", "aivs": "aivs", "afx": "afx", "saas": "saas",
      "projects": "projects", "consultancy": "consultancy", "contact": "home", "privacy": "home", "cookies": "home", "404": "home",
      "templates": "templates", "ai-filmmaking": "ai-filmmaking"}
CRUMB = dict(NAV + [("contact", "Contact"), ("privacy", "Privacy policy"), ("cookies", "Cookie policy"),
                    ("templates", "Templates"), ("ai-filmmaking", "AI filmmaking guide")])
SAME_AS = [INSTAGRAM]
AREA = [{"@type": "City", "name": "Hyderabad", "containedInPlace": {"@type": "State", "name": "Telangana"}},
        {"@type": "City", "name": "Bengaluru", "alternateName": "Bangalore", "containedInPlace": {"@type": "State", "name": "Karnataka"}},
        {"@type": "Country", "name": "India"}]


def _txt(html):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html)).replace("&amp;", "&").replace("&nbsp;", " ").strip()


def _faq_items(main):
    return [(_txt(q), _txt(a)) for q, a in re.findall(
        r'<details><summary>(.*?)<i aria-hidden="true"></i></summary><div class="a">(.*?)</div></details>', main, re.S)]


def _software(name, url, desc, features):
    return {"@type": "SoftwareApplication", "@id": url + "#software", "name": name, "url": url, "description": desc,
            "applicationCategory": "MultimediaApplication", "applicationSubCategory": "Film pre-production and production",
            "operatingSystem": "Web", "featureList": features, "publisher": {"@id": ORG_ID},
            "audience": {"@type": "Audience", "audienceType": "Filmmakers, directors, producers, production crews"}}


def _service(name, url, desc, stype):
    return {"@type": "Service", "name": name, "url": url, "description": desc, "serviceType": stype,
            "provider": {"@id": ORG_ID}, "areaServed": AREA}


def schema_for(key, title, desc, main):
    url = SITE + u(key)
    g = []
    if key == "home":
        g.append({"@type": "Organization", "@id": ORG_ID, "name": ORG, "alternateName": ["CC Labs", "CCLABS"], "url": SITE + "/",
                  "logo": SITE + "/assets/brand/avatar.png", "email": "support@cclabs.space",
                  "slogan": "Ideas visualized, stories realized.",
                  "description": "CC Creative Labs builds an AI operating system for filmmakers (PREVIS, AIVS and AFX), develops and maintains apps and websites for businesses, and runs CC Consultancy for job seekers.",
                  "knowsAbout": ["AI pre-production", "previsualization", "storyboarding", "script breakdown", "AI video generation",
                                 "AI visual effects", "AI filmmaking", "AI video for films", "virtual production", "app development", "web development", "resume writing"],
                  "areaServed": AREA, "sameAs": SAME_AS,
                  "contactPoint": {"@type": "ContactPoint", "contactType": "customer support", "email": "support@cclabs.space",
                                   "areaServed": ["IN"], "availableLanguage": ["English", "Telugu", "Hindi", "Kannada"]}})
        g.append({"@type": "WebSite", "@id": SITE + "/#website", "name": ORG, "url": SITE + "/", "publisher": {"@id": ORG_ID}})
    elif key == "film-os":
        g.append(_software("CC Film OS", url, desc, "PREVIS AI pre-production; AIVS AI virtual studio; AFX AI visual effects"))
    elif key == "previs":
        g.append(_software("CC PREVIS", url, desc, "; ".join(_txt(t) for _, t, _ in SERVICES)))
    elif key == "aivs":
        g.append(_software("CC AIVS — AI Virtual Studio", url, desc, "Realistic AI video from shot plans; consistent cast, costume and locations; take review"))
        g.append({"@type": "VideoObject", "name": "CCLABS001 — AI-generated film made with CC AIVS",
                  "description": "A 2 minute 49 second supernatural ritual scene generated with the CC AIVS AI virtual studio from a PREVIS shot plan.",
                  "thumbnailUrl": [SITE + "/assets/aivs/film-poster.jpg"], "uploadDate": "2026-11-25", "duration": "PT2M49S",
                  "contentUrl": SITE + "/assets/aivs/film-web.mp4", "embedUrl": url + "#film", "publisher": {"@id": ORG_ID}})
    elif key == "afx":
        g.append(_software("CC AFX — AI VFX", url, desc, "AI visual effects; object physics; atmosphere; set extension; clean-up"))
    elif key == "saas":
        g += [_service("App development", url, "iOS, Android and web app design and development.", "Mobile and web application development"),
              _service("Web development", url, "Business websites, portals and platforms.", "Website design and development"),
              _service("End-to-end maintenance", url, "Hosting, security updates, monitoring, bug fixes and new features.", "Website and app maintenance")]
    elif key == "consultancy":
        g += [_service("Resume making", url, "ATS-friendly resumes and LinkedIn summaries written for your target roles.", "Resume writing"),
              _service("100 job applications a day", url, "Up to 100 matching job board applications daily, tracked in a report.", "Job application service"),
              _service("Interview training and preparation", url, "Mock interviews, feedback and company-specific preparation.", "Interview coaching")]
    elif key == "ai-filmmaking":
        g.append({"@type": "Article", "headline": _txt(title).split(" | ")[0], "description": desc, "url": url,
                  "image": SITE + "/assets/og/ai-filmmaking.jpg", "datePublished": "2026-12-03", "dateModified": BUILD_DATE,
                  "author": {"@id": ORG_ID}, "publisher": {"@id": ORG_ID}, "mainEntityOfPage": url,
                  "about": ["AI filmmaking", "AI pre-production", "AI video generation", "AI VFX"]})
    elif key == "templates":
        g.append({"@type": "CollectionPage", "name": "Free filmmaking and resume templates", "url": url, "hasPart": [
            {"@type": "DigitalDocument", "name": t["name"], "url": SITE + u("templates/" + t["slug"])} for t in TEMPLATES]})
    elif key.startswith("templates/"):
        t = TPL[key.split("/", 1)[1]]
        g.append({"@type": "DigitalDocument", "name": t["name"], "description": desc, "url": url, "isAccessibleForFree": True,
                  "encodingFormat": [f["mime"] for f in t["files"]], "author": {"@id": ORG_ID}, "publisher": {"@id": ORG_ID},
                  "associatedMedia": [{"@type": "MediaObject", "contentUrl": SITE + f["href"], "encodingFormat": f["mime"]} for f in t["files"]]})
    faqs = _faq_items(main)
    if faqs:
        g.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]})
    if key != "home":
        trail = [("Home", SITE + "/")]
        if key.startswith("templates/"):
            trail.append(("Templates", SITE + u("templates")))
        trail.append((CRUMB.get(key, _txt(title).split(" | ")[0]), url))
        g.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": it} for i, (n, it) in enumerate(trail)]})
    g.append({"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": _txt(title), "description": desc,
              "isPartOf": {"@id": SITE + "/#website"}, "publisher": {"@id": ORG_ID}, "inLanguage": "en",
              "primaryImageOfPage": SITE + f"/assets/og/{OG.get(key, 'home')}.jpg"})
    return json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False).replace("</", "<\\/")


def seo_head(key, title, desc, main):
    if key == "404":
        return '<meta name="robots" content="noindex">'
    url = SITE + u(key)
    img = SITE + f"/assets/og/{OG.get(key, 'home')}.jpg"
    esc = lambda s: s.replace('"', "&quot;")
    return f"""<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{ORG}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="en_IN">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{img}">
<script type="application/ld+json">{schema_for(key, title, desc, main)}</script>"""


def page_html(key, title, desc, main):
    intro = key == "home"
    intro_html = ('<div class="intro" aria-hidden="true"><div class="mk"><img src="/assets/brand/wordmark.svg" alt=""></div>'
                  '<span class="skip">Click to skip</span></div>') if intro else ""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
{seo_head(key, title, desc, main)}
<link rel="icon" href="/assets/brand/symbol.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/brand/avatar.png">
<meta name="theme-color" content="#090909">
{FONTS}
<link rel="stylesheet" href="/assets/site.css">
{head_script(intro)}
</head>
<body>
{intro_html}<div class="curtain" aria-hidden="true"><img src="/assets/brand/symbol.svg" alt=""></div><div class="progress" aria-hidden="true"></div><div class="grain" aria-hidden="true"></div>
{nav_html(key)}
<main>{main}</main>
{FOOTER}
{COOKIE_UI}
<script src="https://cdn.jsdelivr.net/npm/lenis@1.1.13/dist/lenis.min.js"></script>
<script src="/assets/site.js"></script>
</body>
</html>
"""


# --------------------------------------------------------------------------- pages

HOME = f"""
<section class="hero">
  <div class="hero-media"><video data-bg autoplay muted loop playsinline preload="auto" poster="/assets/aivs/hero-poster.jpg" aria-hidden="true"><source src="/assets/aivs/hero-loop.mp4" type="video/mp4"></video></div>
  <div class="wrap">
    <span class="kicker fade-in">AI filmmaking OS &nbsp;·&nbsp; SaaS &nbsp;·&nbsp; Consultancy</span>
    <h1><span class="mask"><span style="--i:0">Ideas visualized.</span></span><span class="mask"><span class="serif" style="--i:1">Stories realized.</span></span></h1>
    <div class="hero-foot">
      <p class="lede fade-in" style="--i:2">CC Creative Labs builds an AI-powered operating system for filmmakers, from the first screenplay draft to finished frames. We also build and run software for businesses, end to end.</p>
      <div class="btns fade-in" style="--i:3">{btn(u("film-os"), "Explore the Film OS", primary=True)}{btn(u("aivs"), "Watch the AIVS film")}</div>
    </div>
    <div class="hero-meta fade-in" style="--i:4">
      <div><b>PREVIS</b><span>AI pre-production</span></div>
      <div><b>AIVS</b><span>AI virtual studio</span></div>
      <div><b>AFX</b><span>AI visual effects</span></div>
      <div><b>CC Labs</b><span>Apps, web and maintenance</span></div>
    </div>
  </div>
</section>

<div class="marquee" aria-hidden="true"><div class="marquee-track">
  {"".join(f"<span>{w}</span>" for w in ["Screenplay intelligence", "Storyboards", "Shot plans", "Call sheets", "Budget sheets", "Virtual studio", "AI visual effects", "App development", "Web development", "Maintenance", "Career consultancy", "Frames shape better stories"] * 2)}
</div></div>

<section class="sec">
  <div class="wrap">
    <div class="sec-head" style="margin-bottom:0">
      <div class="meta rv"><span class="idx">(01)</span><span class="kicker">Who we are</span></div>
      <p class="big-text">CC Creative Labs is a software company with two sides. For filmmakers, an operating system that plans, generates and finishes films with AI. For businesses, a team in Hyderabad and Bengaluru that builds apps and websites and keeps them running.</p>
    </div>
  </div>
</section>

<section class="sec tight">
  <div class="wrap">
    {sec_head("(02)", "The filmmaker OS", 'Three tools. <span class="serif">One film.</span>', "Plan the film in PREVIS, generate realistic footage in AIVS and finish the impossible shots in AFX. All three share the same project.")}
    <div class="panels rv">
      <a class="panel" href="{u("previs")}" data-cursor="Open">
        <div class="bg"><img src="/assets/previs/still-p09-00.jpg" alt="" loading="lazy"></div>
        <div class="top"><span class="idx">01 / Pre-production</span>{CIRC}</div>
        <span class="role">Plan every frame</span><span class="name">PREVIS</span>
        <span class="desc"><span>Thirteen pre-production services, from screenplay intelligence to character continuity, generated as one production book.</span></span>
      </a>
      <a class="panel" href="{u("aivs")}" data-cursor="Open">
        <div class="bg"><img src="/assets/aivs/film-poster.jpg" alt="" loading="lazy"></div>
        <div class="top"><span class="idx">02 / Virtual studio</span>{CIRC}</div>
        <span class="role">Generate the scene</span><span class="name">AIVS</span>
        <span class="desc"><span>Realistic video generated from the shot plan, with the same cast, costumes and locations in every shot.</span></span>
      </a>
      <a class="panel" href="{u("afx")}" data-cursor="Open">
        <div class="bg"><img src="/assets/previs/still-p10-03.jpg" alt="" loading="lazy"></div>
        <div class="top"><span class="idx">03 / Visual effects</span>{CIRC}</div>
        <span class="role">Finish the impossible</span><span class="name">AFX</span>
        <span class="desc"><span>AI visual effects planned in previs and matched to the footage around them, without a separate VFX pipeline.</span></span>
      </a>
    </div>
  </div>
</section>

<section class="sec tight">
  <div class="wrap">
    {sec_head("(03)", "From the sample project", 'Real output from <span class="serif">project CCLABS001.</span>', "Every number below comes from the PREVIS sample book and the AIVS film shown on this site.")}
    <div class="stats rv">
      <div class="stat"><strong data-count="13">13</strong><span>PREVIS services</span></div>
      <div class="stat"><strong data-count="14">14</strong><span>Storyboard frames rendered</span></div>
      <div class="stat"><strong data-count="21">21</strong><span>Pages in the sample book</span></div>
      <div class="stat"><strong>2:50</strong><span>Minutes of AIVS film</span></div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    {sec_head("(04)", "Everything we do", 'Film, software <span class="serif">and careers.</span>')}
    <ul class="rows">
      <li><a class="row rv" href="{u("film-os")}" data-preview="/assets/previs/page-06.jpg"><span class="idx">01</span><span class="t">Film OS</span><p>How PREVIS, AIVS and AFX work together on one project.</p>{CIRC}</a></li>
      <li><a class="row rv" href="{u("previs")}" data-preview="/assets/previs/page-01.jpg"><span class="idx">02</span><span class="t">PREVIS sample book</span><p>Thirteen services, a real Director's Edition and the full storyboard.</p>{CIRC}</a></li>
      <li><a class="row rv" href="{u("saas")}" data-preview="/assets/aivs/frame-035.jpg"><span class="idx">03</span><span class="t">SaaS for business</span><p>App development, web development and end-to-end maintenance.</p>{CIRC}</a></li>
      <li><a class="row rv" href="{u("projects")}" data-preview="/assets/aivs/frame-120.jpg"><span class="idx">04</span><span class="t">Current projects</span><p>The Vivaha Stories and Artist Now, live and maintained by CC Labs.</p>{CIRC}</a></li>
      <li><a class="row rv" href="{u("consultancy")}" data-preview="/assets/aivs/frame-070.jpg"><span class="idx">05</span><span class="t">CC Consultancy</span><p>Resume making, 100 job board applications a day, interview preparation.</p>{CIRC}</a></li>
      <li><a class="row rv" href="{u("ai-filmmaking")}" data-preview="/assets/previs/still-p10-03.jpg"><span class="idx">06</span><span class="t">AI filmmaking guide</span><p>How AI is used in pre-production, video generation and VFX, step by step.</p>{CIRC}</a></li>
      <li><a class="row rv" href="{u("templates")}" data-preview="/assets/previs/page-17.jpg"><span class="idx">07</span><span class="t">Free templates</span><p>Call sheet, shot list, storyboard, breakdown, budget and resume templates.</p>{CIRC}</a></li>
    </ul>
  </div>
</section>
""" + cta("Work with CC Creative Labs", "Bring the script.", "We'll bring it to life.",
          btn(u("contact"), "Start a project", primary=True) + btn(u("previs"), "See the previs book"))


FILM_OS = phero("(01)", "Film OS", "One operating system,", "page to picture.",
                "The CC Film OS takes a screenplay and carries it through pre-production, generated footage and visual effects, in one shared project.",
                [("Modules", "PREVIS · AIVS · AFX"), ("Input", "Your screenplay"), ("Output", "Production book, footage, VFX"), ("Built for", "Directors, producers, crews")],
                '<div class="phero-media"><img src="/assets/aivs/film-poster.jpg" alt="Frame from the AIVS film: the priest on a moonlit riverbed"><span class="cap">AIVS render · CCLABS001</span></div>') + f"""
<section class="sec">
  <div class="wrap">
    <div class="sec-head" style="margin-bottom:0">
      <div class="meta rv"><span class="idx">(01)</span><span class="kicker">Why an OS</span></div>
      <p class="big-text">Film teams lose weeks moving the same information between scripts, spreadsheets, storyboards and vendors. In the CC Film OS every character, location, prop and shot is entered once and used everywhere after.</p>
    </div>
  </div>
</section>

<section class="sec tight">
  <div class="wrap">
    {sec_head("(02)", "Before and after", 'The same work, <span class="serif">without the re-typing.</span>')}
    <div class="vs rv">
      <div class="h">Task</div><div class="h">The usual way</div><div class="h new">With the Film OS</div>
      <div class="k">Script breakdown</div><div>Marked up by hand and copied into spreadsheets</div><div>Read automatically into scenes, cast, props and locations</div>
      <div class="k">Storyboards</div><div>Sketched separately, often after the shot list</div><div>Rendered for every planned shot, in the planned lens</div>
      <div class="k">Look development</div><div>Reference folders spread across drives</div><div>Character and location lookbooks inside the project</div>
      <div class="k">Scheduling</div><div>Strip boards rebuilt after every script change</div><div>Scene intelligence groups scenes by cast, location and time of day</div>
      <div class="k">Call sheets and budgets</div><div>Typed again for each shoot day and each draft</div><div>Generated from the schedule and the breakdown</div>
      <div class="k">Previz footage</div><div>A separate vendor, or skipped</div><div>AIVS generates footage straight from the shot plan</div>
      <div class="k">Visual effects</div><div>Briefed to another studio from notes</div><div>AFX shots flagged in PREVIS and built in the same project</div>
    </div>
  </div>
</section>

<section class="pipeline" id="pipeline" aria-labelledby="pipe-title">
  <div class="pipe-stage">
    <div class="wrap">
      <div class="pipe-grid">
        <div>
          <span class="kicker">(03) &nbsp;·&nbsp; How a project moves</span>
          <h2 id="pipe-title" style="margin-top:18px">Screenplay in. <span class="serif">Production-ready out.</span></h2>
          <ol class="pipe-steps" id="pipeSteps">
            <li class="on"><span class="n">01</span><div><b>Screenplay</b><small><span>Upload the script. PREVIS reads every scene, character, prop and location.</span></small></div></li>
            <li><span class="n">02</span><div><b>Scene intelligence</b><small><span>A knowledge graph links who appears where and with what, for scheduling and continuity.</span></small></div></li>
            <li><span class="n">03</span><div><b>Look development</b><small><span>Character and location lookbooks fix costume, hair, make-up and set dressing.</span></small></div></li>
            <li><span class="n">04</span><div><b>Storyboard and shot plan</b><small><span>Every shot gets a frame, lens, angle, camera move and lighting note.</span></small></div></li>
            <li><span class="n">05</span><div><b>AIVS and AFX</b><small><span>The planned shots become generated footage and effects in the virtual studio.</span></small></div></li>
          </ol>
          <div class="pipe-bar" aria-hidden="true"><i></i></div>
        </div>
        <div class="pipe-visual">
          <figure class="pipe-card on"><img class="doc" src="/assets/previs/page-04.jpg" alt="Screenplay page from the PREVIS sample book" loading="lazy"><figcaption><span>Screenplay</span><span>Page 04</span></figcaption></figure>
          <figure class="pipe-card"><img class="doc" src="/assets/previs/page-06.jpg" alt="Scene knowledge graph page" loading="lazy"><figcaption><span>Knowledge graph</span><span>Page 06</span></figcaption></figure>
          <figure class="pipe-card"><img src="/assets/previs/still-p08-01.jpg" alt="Character lookbook image of the Priest" loading="lazy" style="object-position:50% 25%"><figcaption><span>Character lookbook</span><span>Priest</span></figcaption></figure>
          <figure class="pipe-card"><img src="/assets/previs/still-p10-03.jpg" alt="Storyboard frame of shot 2J" loading="lazy"><figcaption><span>Shot 2J · 28mm</span><span>VFX master</span></figcaption></figure>
          <figure class="pipe-card"><img src="/assets/aivs/film-poster.jpg" alt="Frame from the AIVS film" loading="lazy"><figcaption><span>AIVS render</span><span>2:50 film</span></figcaption></figure>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap split wide-l">
    <div class="graph rv" id="graph"><div class="graph-legend"><span><i></i>Character / location</span><span><i class="p"></i>Prop</span></div><p class="graph-info" aria-live="polite"></p></div>
    <div class="rv" style="--d:1;display:grid;gap:20px">
      <span class="idx">(04)</span><span class="kicker">Scene intelligence</span>
      <h2>Every scene, <span class="serif">connected.</span></h2>
      <p class="lede">PREVIS builds a knowledge graph for each scene. It is what lets the OS group scenes for the schedule, check continuity and fill call sheets. Hover a node to see how the sample scene connects.</p>
    </div>
  </div>
</section>

<section class="sec tight">
  <div class="wrap">
    {sec_head("(05)", "The modules", 'Use one, <span class="serif">or all three.</span>')}
    <ul class="rows">
      <li><a class="row rv" href="{u("previs")}" data-preview="/assets/previs/still-p09-03.jpg"><span class="idx">01</span><span class="t">PREVIS</span><p>Thirteen pre-production services: screenplay intelligence, knowledge graph, shot planning, storyboards, budgets, schedules and more.</p>{CIRC}</a></li>
      <li><a class="row rv" href="{u("aivs")}" data-preview="/assets/aivs/frame-088.jpg"><span class="idx">02</span><span class="t">AIVS</span><p>The AI virtual studio. Realistic footage generated from the shot plan with a consistent cast.</p>{CIRC}</a></li>
      <li><a class="row rv" href="{u("afx")}" data-preview="/assets/previs/still-p10-03.jpg"><span class="idx">03</span><span class="t">AFX</span><p>AI visual effects, planned in previs and matched to the scene around them.</p>{CIRC}</a></li>
    </ul>
  </div>
</section>

<section class="sec tight">
  <div class="wrap" data-tabs>
    {sec_head("(06)", "For the whole crew", 'Each department gets <span class="serif">what it needs.</span>')}
    <div class="tabs-nav rv" role="tablist" aria-label="Roles"><span class="tabs-ink" aria-hidden="true"></span>
      <button role="tab" type="button">Director</button><button role="tab" type="button">Producer</button><button role="tab" type="button">AD and production</button><button role="tab" type="button">Cinematographer</button><button role="tab" type="button">VFX</button>
    </div>
    <div class="tab-panel" role="tabpanel"><div class="fgrid two">
      <div class="fi"><span class="n">See it first</span><h3>The film before the shoot</h3><p>Storyboards for every shot and AIVS footage of key scenes, so the vision is clear to everyone on day one.</p></div>
      <div class="fi"><span class="n">Stay in control</span><h3>Decisions in one place</h3><ul><li>Approve character and location looks</li><li>Change a shot and see it re-planned</li><li>Share a Director's Edition with the crew</li></ul></div>
    </div></div>
    <div class="tab-panel" role="tabpanel" hidden><div class="fgrid two">
      <div class="fi"><span class="n">Plan the money</span><h3>Budgets from the breakdown</h3><p>Budget intelligence estimates cost pressure by scene and department from the same breakdown the crew uses.</p></div>
      <div class="fi"><span class="n">Pitch better</span><h3>Show, don't describe</h3><ul><li>A visual book for investors and studios</li><li>Generated footage for key scenes</li><li>Clear VFX scope before you commit</li></ul></div>
    </div></div>
    <div class="tab-panel" role="tabpanel" hidden><div class="fgrid two">
      <div class="fi"><span class="n">Schedule</span><h3>Scenes grouped for the shoot</h3><p>Schedule intelligence builds optimized day breakdowns and risk-aware shooting schedules.</p></div>
      <div class="fi"><span class="n">Every day</span><h3>Call sheets ready to send</h3><ul><li>Cast and crew call times</li><li>Locations, props and costume per scene</li><li>Continuity notes per shot</li></ul></div>
    </div></div>
    <div class="tab-panel" role="tabpanel" hidden><div class="fgrid two">
      <div class="fi"><span class="n">Shot plan</span><h3>Lens, angle and move</h3><p>Every shot comes with its lens, camera angle, camera move and lighting note, as in shots 2A to 2O of the sample.</p></div>
      <div class="fi"><span class="n">Look</span><h3>Lighting references</h3><ul><li>Location lookbooks by time of day</li><li>Storyboard frames in the planned lens</li><li>Generated footage to test coverage</li></ul></div>
    </div></div>
    <div class="tab-panel" role="tabpanel" hidden><div class="fgrid two">
      <div class="fi"><span class="n">Scope</span><h3>VFX flagged in previs</h3><p>Effects shots such as 2J, the critical VFX master, are marked in the shot plan with what moves and what stays grounded.</p></div>
      <div class="fi"><span class="n">Build</span><h3>Made in AFX</h3><ul><li>Same characters, set and light as the footage</li><li>Versions to review in the same project</li><li>No hand-off to a separate studio</li></ul></div>
    </div></div>
  </div>
</section>

<section class="sec tight">
  <div class="wrap">
    {sec_head("(07)", "Questions", 'Good to <span class="serif">know.</span>')}
    {faq([
        ("What do I need to start?", "A screenplay. Everything else, from the breakdown to the storyboards, is generated from it and can be edited by your team."),
        ("Does the Film OS replace my crew?", "No. It removes the paperwork and gives everyone a clear picture of the film. Creative decisions stay with the director and the heads of department."),
        ("Can I use only one module?", "Yes. Many teams start with PREVIS for pre-production and add AIVS or AFX for selected scenes."),
        ("Can I see real output?", f'Yes. The <a class="u-link" href="{u("previs")}" style="color:var(--fg)">PREVIS page</a> has a sample book you can page through, and the <a class="u-link" href="{u("aivs")}" style="color:var(--fg)">AIVS page</a> plays the full film.'),
    ])}
  </div>
</section>
""" + cta("Film OS", "See your script", "as a film.", btn(u("contact"), "Book a Film OS demo", primary=True) + btn(u("previs"), "Open the sample book"))


SERVICES = [
    ("SCR", "Screenplay intelligence", "Deep script parsing for scenes, characters, emotions, objectives and hidden production requirements."),
    ("KGR", "Knowledge graph", "Connect characters, locations, objects, events and continuity rules into one living production map."),
    ("SHT", "Shot planning", "AI-assisted shot lists with camera angles, movement, coverage strategy and visual style notes."),
    ("BRD", "Storyboard generation", "Convert planned shots into storyboard frames and visual references for fast creative alignment."),
    ("LOC", "Location intelligence", "Suggest real locations or virtual sets that match tone, logistics and story requirements."),
    ("BGT", "Budget intelligence", "Estimate cost pressure by scene, department and production complexity before the shoot."),
    ("SCH", "Schedule intelligence", "Optimized day breakdowns, resource planning and risk-aware shooting schedules."),
    ("VFX", "VFX &amp; visual planning", "Plan previs, virtual production, VFX requirements and complex sequences with precision."),
    ("CST", "Casting", "Map roles to actors, track notes, availability and shoot-day needs from one place."),
    ("ART", "Production design", "Create set references, art department bibles and mood boards connected to each scene."),
    ("WRD", "Costume design", "Wardrobe breakdowns, continuity states and character-specific costume references."),
    ("DEP", "Script breakdown", "Department-level sheets for cast, props, costumes, stunts, VFX, vehicles and special equipment."),
    ("CON", "Character continuity", "Track exact appearance, emotional state, injuries and wardrobe continuity across scenes."),
]
SVC_ICONS = {
    "SCR": '<path d="M6 3h9l3 3v15H6z"/><path d="M15 3v3h3M9 10h6M9 14h6M9 18h4"/>',
    "KGR": '<circle cx="12" cy="5" r="2"/><circle cx="5" cy="18" r="2"/><circle cx="19" cy="18" r="2"/><circle cx="12" cy="13" r="1.6"/><path d="M12 7v4.4M10.7 14.1 6.6 16.9M13.3 14.1l4.1 2.8M7 18h10"/>',
    "SHT": '<path d="M3 8h12v9H3z"/><path d="M15 11l6-3v9l-6-3"/><path d="M6 8V6h6v2"/>',
    "BRD": '<rect x="3" y="4" width="8" height="7"/><rect x="13" y="4" width="8" height="7"/><rect x="3" y="13" width="8" height="7"/><rect x="13" y="13" width="8" height="7"/>',
    "LOC": '<path d="M12 21s-6-5.6-6-11a6 6 0 0 1 12 0c0 5.4-6 11-6 11z"/><circle cx="12" cy="10" r="2.2"/>',
    "BGT": '<path d="M3 20h18M6 20v-6M11 20V8M16 20v-9M20 20V5"/>',
    "SCH": '<rect x="3" y="5" width="18" height="16"/><path d="M3 10h18M8 3v4M16 3v4M7 14h3M14 14h3M7 18h3"/>',
    "VFX": '<path d="M12 3l2 6 6 2-6 2-2 6-2-6-6-2 6-2z"/><path d="M19 3v4M17 5h4"/>',
    "CST": '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.4 3.6-7 8-7s8 2.6 8 7"/>',
    "ART": '<path d="M3 21V9l9-6 9 6v12z"/><path d="M9 21v-6h6v6"/>',
    "WRD": '<path d="M8 3 3 6l2 5 3-1v11h8V10l3 1 2-5-5-3c-.5 1.7-2 3-4 3s-3.5-1.3-4-3z"/>',
    "DEP": '<path d="M9 6h11M9 12h11M9 18h11"/><path d="M4 6l1 1 2-2M4 12l1 1 2-2M4 18l1 1 2-2"/>',
    "CON": '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
}
# code -> (filter group, image, wide)
SVC_META = {
    "SCR": ("story", "page-04", True), "KGR": ("story", "page-06", False), "SHT": ("visual", "page-17", False),
    "BRD": ("visual", "still-p09-03", True), "LOC": ("production", "still-p13-00", False), "BGT": ("production", "page-14", False),
    "SCH": ("production", "page-05", False), "VFX": ("visual", "still-p10-03", True), "CST": ("production", "still-p08-00", False),
    "ART": ("visual", "still-p13-01", False), "WRD": ("visual", "still-p08-01", False), "DEP": ("story", "page-07", False),
    "CON": ("story", "page-18", False),
}
SVC_GROUPS = [("all", "All services"), ("story", "Script &amp; story"), ("visual", "Look &amp; camera"), ("production", "Production")]


def svc_card(i, code, title, desc):
    group, img, wide = SVC_META[code]
    icon = re.sub(r"<(path|circle|rect)", r'<\1 pathLength="1"', SVC_ICONS[code])
    return (f'<article class="svc rv{" wide" if wide else ""}" data-group="{group}" style="--d:{i % 4}"><div class="card spot">'
            f'<div class="svc-bg" aria-hidden="true"><img src="/assets/previs/{img}.jpg" alt="" loading="lazy"></div>'
            f'<span class="ghost" aria-hidden="true">{i + 1:02d}</span>'
            f'<div class="top"><span class="ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{icon}</svg></span>'
            f'<span class="code">{code}</span></div>'
            f'<div class="txt"><span class="num">{i + 1:02d} <i>/ 13</i></span><h3>{title}</h3><p>{desc}</p></div>'
            f'<span class="bar" aria-hidden="true"></span></div></article>')


counts = {g: sum(1 for m in SVC_META.values() if m[0] == g) for g, _ in SVC_GROUPS}
counts["all"] = len(SERVICES)
SVC_FILTER = ('<div class="svc-filter rv" role="group" aria-label="Filter services"><span class="ink" aria-hidden="true"></span>'
              + "".join(f'<button type="button" data-f="{g}"{" aria-pressed=\"true\"" if g == "all" else " aria-pressed=\"false\""}>{t}<sup>{counts[g]:02d}</sup></button>' for g, t in SVC_GROUPS)
              + '</div>')
SVC_HTML = "".join(svc_card(i, c, t, d) for i, (c, t, d) in enumerate(SERVICES)) + (
    f'<a class="svc more rv" href="{u("contact")}" data-cursor="Ask"><div class="card spot">'
    '<div><span class="num">13 in 1 <i>/ PREVIS</i></span><h3>All thirteen services, <span class="serif">one production book.</span></h3></div>'
    '<p>Every service feeds the same project, so a change in the script flows through breakdowns, boards, schedules and budgets.</p>'
    f'{CIRC}</div></a>')

CHAPTERS = [("Cover", 1, 1), ("Contents", 2, 2), ("Executive summary", 3, 3), ("Screenplay", 4, 4), ("Scene index", 5, 5),
            ("Scene knowledge graph", 6, 6), ("Character breakdown", 7, 7), ("Character lookbook", 8, 8), ("Storyboard", 9, 11),
            ("Location breakdown", 12, 12), ("Location lookbook", 13, 13), ("Props and set dressing", 14, 14), ("Costume and HMU", 15, 15),
            ("Scene beat breakdown", 16, 16), ("Shot plan", 17, 17), ("Shot continuity", 18, 21)]
CH_HTML = "".join(
    f'<li><button type="button" data-page="{a}" data-to="{b}"><span class="idx">{i + 1:02d}</span><span>{t}</span><span class="pg">p.{a}{"–" + str(b) if b != a else ""}</span></button></li>'
    for i, (t, a, b) in enumerate(CHAPTERS))

PREVIS = phero("(02)", "PREVIS · Director's Edition", "Plan. Visualize.", "Create better.",
               "PREVIS turns a screenplay into a production book the whole crew can work from, through thirteen connected services. The samples on this page come from project CCLABS001, a supernatural mystery.",
               [("Project", "#CCLABS001"), ("Setting", "Sileru, Andhra–Odisha border"), ("Period", "Around 2010"), ("Festival", "Muthyalamma jathara")],
               '<div class="phero-media"><img src="/assets/previs/still-p09-00.jpg" alt="Storyboard frame 2A: wide shot of Leela on the cot surrounded by villagers"><span class="cap">Storyboard · Shot 2A · 24mm</span></div>') + f"""
<section class="sec">
  <div class="wrap">
    <div class="stats rv">
      <div class="stat"><strong data-count="13">13</strong><span>Connected services</span></div>
      <div class="stat"><strong data-count="14">14</strong><span>Planned shots in the sample</span></div>
      <div class="stat"><strong data-count="14">14</strong><span>Rendered storyboard frames</span></div>
      <div class="stat"><strong data-count="21">21</strong><span>Sample pages</span></div>
    </div>
  </div>
</section>

<section class="sec tight" id="services">
  <div class="wrap">
    {sec_head("(01)", "13 PREVIS services", 'Everything pre-production needs, <span class="serif">in one OS.</span>', "From the first read of the script to continuity on the last shoot day, PREVIS covers every department.")}
    {SVC_FILTER}
    <div class="svc-grid" id="svcGrid">{SVC_HTML}</div>
  </div>
</section>

<section class="sec" id="book">
  <div class="wrap">
    {sec_head("(02)", "The sample book", 'Turn the pages of <span class="serif">a real book.</span>', "Pick a chapter, click the page, or use the arrow keys. This sample is about half of a full book; the full edition adds budget sheets, call sheets and scheduling.", '<span class="note">Sample · about 50% of a full book</span>')}
    <div class="book-wrap">
      <ol class="chapters rv">{CH_HTML}</ol>
      <div class="book rv" style="--d:1">
        <div class="book-view" id="bookView" data-cursor="Turn"><img src="/assets/previs/page-01.jpg" alt="PREVIS sample book, page 1: cover"></div>
        <div class="book-progress" aria-hidden="true"><i></i></div>
        <div class="book-ctrl">
          <span id="pageTitle">Cover</span>
          <div class="grp">
            <button class="icon-btn" id="prevPage" type="button" aria-label="Previous page"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg></button>
            <button class="icon-btn" id="nextPage" type="button" aria-label="Next page"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg></button>
          </div>
          <span id="pageCount">01 / 21</span>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="reel" aria-labelledby="reel-title">
  <div class="reel-stage">
    <div class="wrap reel-head">
      <div style="display:grid;gap:14px"><span class="kicker">(03) &nbsp;·&nbsp; Storyboard</span><h2 id="reel-title">Fourteen shots, <span class="serif">one ritual.</span></h2></div>
      <div class="reel-count" aria-hidden="true"><b id="reelNow">01</b>/ 14 frames</div>
    </div>
    <div class="reel-track" id="reelTrack"></div>
    <div class="wrap"><div class="reel-bar" aria-hidden="true"><i></i></div></div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    {sec_head("(04)", "Shot plan", 'Every shot, <span class="serif">specified.</span>', "Lens, camera and action for each of the 14 shots, from page 17 of the sample. Hover a row to see its storyboard frame.")}
    <div class="table rv" id="shotTable"></div>
  </div>
</section>

<section class="sec tight">
  <div class="wrap">
    {sec_head("(05)", "Lookbooks", 'Faces and places, <span class="serif">locked early.</span>', "Character and location lookbooks fix the look before anyone shoots or generates a frame. AIVS uses the same references.")}
    <div class="looks">
      <figure class="look rv" style="--d:0"><img src="/assets/previs/still-p08-00.jpg" alt="Lookbook portrait of Leela" loading="lazy"><figcaption><b>Leela</b><span><span>At the centre of the ritual. Still, blank and upright through every interior shot.</span></span></figcaption></figure>
      <figure class="look rv" style="--d:1"><img src="/assets/previs/still-p08-01.jpg" alt="Lookbook portrait of the Priest" loading="lazy"><figcaption><b>Priest</b><span><span>Leads the ritual. Confidence on the outside, growing fear underneath.</span></span></figcaption></figure>
      <figure class="look rv" style="--d:2"><img src="/assets/previs/still-p08-02.jpg" alt="Lookbook portrait of the Priest's Assistant" loading="lazy"><figcaption><b>Priest's Assistant</b><span><span>Plays the udukkai and drives the chant to its peak.</span></span></figcaption></figure>
    </div>
    <div class="split" style="margin-top:12px;gap:12px">
      <div class="media rv" style="aspect-ratio:16/9"><img src="/assets/previs/still-p13-00.jpg" alt="Location lookbook image" loading="lazy"><span class="cap">Location lookbook · 01</span></div>
      <div class="media rv" style="--d:1;aspect-ratio:16/9"><img src="/assets/previs/still-p13-01.jpg" alt="Location lookbook image" loading="lazy"><span class="cap">Location lookbook · 02</span></div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap" data-tabs>
    {sec_head("(06)", "In the full book", 'The rest of <span class="serif">pre-production.</span>', "The full Director's Edition goes past the creative pages into the paperwork that runs a shoot.")}
    <div class="tabs-nav rv" role="tablist" aria-label="Full book modules"><span class="tabs-ink" aria-hidden="true"></span>
      <button role="tab" type="button">Budget sheets</button><button role="tab" type="button">Call sheets</button><button role="tab" type="button">Scheduling intelligence</button><button role="tab" type="button">Continuity</button>
    </div>
    <div class="tab-panel" role="tabpanel"><div class="fgrid">
      <div class="fi"><span class="n">01</span><h3>Built from the breakdown</h3><p>Every cast member, location, prop and VFX shot in the breakdown becomes a budget line.</p></div>
      <div class="fi"><span class="n">02</span><h3>Costed by scene</h3><ul><li>Above- and below-the-line</li><li>Department totals</li><li>Cost per scene and per shoot day</li></ul></div>
      <div class="fi"><span class="n">03</span><h3>Follows the script</h3><p>Cut a scene or add a location and the sheets update with it.</p></div>
    </div></div>
    <div class="tab-panel" role="tabpanel" hidden><div class="fgrid">
      <div class="fi"><span class="n">01</span><h3>One per shoot day</h3><p>Generated from the schedule, so every call sheet matches the plan.</p></div>
      <div class="fi"><span class="n">02</span><h3>What's on it</h3><ul><li>Date, unit call and location</li><li>Scenes and shots for the day</li><li>Cast and crew call times</li><li>Props, costume and HMU per scene</li></ul></div>
      <div class="fi"><span class="n">03</span><h3>Ready to send</h3><p>Shared with the crew the evening before, with changes marked.</p></div>
    </div></div>
    <div class="tab-panel" role="tabpanel" hidden><div class="fgrid">
      <div class="fi"><span class="n">01</span><h3>Scene intelligence</h3><p>The knowledge graph knows who and what each scene needs, and where.</p></div>
      <div class="fi"><span class="n">02</span><h3>Grouped for the shoot</h3><ul><li>By location</li><li>By cast availability</li><li>By day, night and time of day</li></ul></div>
      <div class="fi"><span class="n">03</span><h3>A shooting order</h3><p>Scenes are arranged into shoot days to cut company moves and idle cast.</p></div>
    </div></div>
    <div class="tab-panel" role="tabpanel" hidden><div class="fgrid">
      <div class="fi"><span class="n">01</span><h3>Per-shot notes</h3><p>Pages 18 to 21 of the sample: costume, props and position for each shot.</p></div>
      <div class="fi"><span class="n">02</span><h3>What it tracks</h3><ul><li>Appearance and emotional state</li><li>Injuries, costume and HMU</li><li>Prop positions and time of day</li></ul></div>
      <div class="fi"><span class="n">03</span><h3>Shared with AIVS</h3><p>Generated footage uses the same notes, so shots cut together.</p></div>
    </div></div>
  </div>
</section>

<section class="sec tight">
  <div class="wrap">
    {sec_head("(07)", "Questions", 'About <span class="serif">PREVIS.</span>')}
    {faq([
        ("What file do I upload?", "Your screenplay. PREVIS reads it into scenes, characters, props and locations, and your team can correct anything before the book is built."),
        ("Is the sample the complete book?", "No. It shows about half of one scene's book. A full Director's Edition also includes budget sheets, call sheets, scheduling and full continuity."),
        ("Can we change shots after the book is made?", "Yes. Edit a shot's lens, move or action and the storyboard frame and later pages follow."),
        ("Does PREVIS connect to AIVS and AFX?", "Yes. The lookbooks, shot plan and VFX flags are what AIVS and AFX build from."),
    ])}
  </div>
</section>
""" + cta("PREVIS", "Your film,", "planned frame by frame.", btn(u("contact"), "Request a previs book", primary=True) + btn(u("templates"), "Free film templates"))


FRAMES = [8, 22, 35, 55, 70, 88, 105, 120, 132, 155]
STRIP = "".join(f'<button type="button" data-t="{t}" aria-label="Play from {t // 60}:{t % 60:02d}"><img src="/assets/aivs/frame-{t:03d}.jpg" alt="" loading="lazy"><span>{t // 60}:{t % 60:02d}</span></button>' for t in FRAMES)

AIVS = phero("(03)", "AIVS · AI Virtual Studio", "Realistic footage,", "generated.",
             "AIVS generates video from the planned shots and keeps the same characters, costumes and locations across the scene. The film below was made with it.",
             [("Sample film", "2 min 50 s"), ("Project", "#CCLABS001"), ("Source", "PREVIS shot plan"), ("Cast", "Lookbook-consistent")],
             '<div class="phero-media"><video data-bg autoplay muted loop playsinline poster="/assets/aivs/hero-poster.jpg" aria-hidden="true"><source src="/assets/aivs/hero-loop.mp4" type="video/mp4"></video><span class="cap">AIVS · live footage loop</span></div>') + f"""
<section class="sec" id="film">
  <div class="wrap">
    {sec_head("(01)", "The film", 'Watch the <span class="serif">whole scene.</span>', "Press play for the full film with sound, or jump to any moment from the strip below.")}
    <div class="film rv">
      <video id="filmVideo" src="/assets/aivs/film-web.mp4" poster="/assets/aivs/film-poster.jpg" controls playsinline preload="metadata"></video>
    </div>
    <div class="strip rv" style="--d:1">{STRIP}</div>
  </div>
</section>

<section class="sec tight">
  <div class="wrap">
    <div class="sec-head" style="margin-bottom:0">
      <div class="meta rv"><span class="idx">(02)</span><span class="kicker">Directed, not prompted</span></div>
      <p class="big-text">AIVS does not start from a blank prompt. It starts from the shot plan: the lens, the angle, the move, the cast and the location are already decided in PREVIS, so every take is a directed shot.</p>
    </div>
  </div>
</section>

<section class="sec tight">
  <div class="wrap">
    {sec_head("(03)", "How it works", 'From plan to <span class="serif">picture.</span>')}
    <div class="fgrid four rv">
      <div class="fi"><span class="n">01</span><h3>Import the plan</h3><p>Shots, lenses and camera moves come in from PREVIS.</p></div>
      <div class="fi"><span class="n">02</span><h3>Lock cast and look</h3><p>Characters and locations are fixed from the lookbooks.</p></div>
      <div class="fi"><span class="n">03</span><h3>Generate takes</h3><p>Each shot is generated as video, with several takes to choose from.</p></div>
      <div class="fi"><span class="n">04</span><h3>Review and cut</h3><p>Pick takes, re-generate what needs work, and cut the scene.</p></div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    {sec_head("(04)", "Board to screen", 'The storyboard, <span class="serif">brought to life.</span>', "Shot 2N in the previs book, and the same moment in the finished AIVS film.")}
    <div class="split" style="gap:12px">
      <div class="media rv" style="aspect-ratio:16/10"><img src="/assets/previs/still-p11-00.jpg" alt="Storyboard frame 2N: the Priest walks to the riverbed at night" loading="lazy"><span class="cap">PREVIS · Storyboard 2N</span></div>
      <div class="media rv" style="--d:1;aspect-ratio:16/10"><img src="/assets/aivs/film-poster.jpg" alt="AIVS film frame of the riverbed at night" loading="lazy"><span class="cap r">AIVS · Final film</span></div>
    </div>
  </div>
</section>

<section class="sec tight">
  <div class="wrap">
    {sec_head("(05)", "What AIVS keeps consistent", 'The details that <span class="serif">sell a scene.</span>')}
    <ul class="rows">
      <li><div class="row static rv"><span class="idx">01</span><span class="t">Characters</span><p>Faces, costume, hair and make-up from the lookbook in every shot.</p></div></li>
      <li><div class="row static rv"><span class="idx">02</span><span class="t">Camera</span><p>Lens, framing and camera move from the shot plan, not a random angle.</p></div></li>
      <li><div class="row static rv"><span class="idx">03</span><span class="t">Light</span><p>Time of day and lighting notes carried from shot to shot, from lamp-lit rooms to moonlight.</p></div></li>
      <li><div class="row static rv"><span class="idx">04</span><span class="t">Locations</span><p>Sets and set dressing that match the location lookbook and the props list.</p></div></li>
    </ul>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    {sec_head("(06)", "Questions", 'About <span class="serif">AIVS.</span>')}
    {faq([
        ("Do I need PREVIS to use AIVS?", "AIVS works best with a PREVIS shot plan, because that is where the cast, look and camera come from. We can also set up a plan for selected scenes."),
        ("What can I use the footage for?", "Previz, pitches, animatics and selected final shots, depending on the project. We agree the use case at the start."),
        ("Can I change a shot?", "Yes. Change the shot in the plan, or ask for new takes, and AIVS generates again."),
    ])}
  </div>
</section>
""" + cta("AIVS", "Your scene,", "on screen before the shoot.", btn(u("contact"), "Book an AIVS demo", primary=True) + btn(u("afx"), "Next: AFX"))


AFX = phero("(04)", "AFX · AI visual effects", "The impossible shot,", "on schedule.",
            "AFX lets filmmakers build visual effects with AI. Effects shots are flagged in PREVIS, so the effect is planned before anyone shoots or generates a frame.",
            [("Example", "Shot 2J · VFX master"), ("Camera", "Wide · 28mm · locked"), ("Planned in", "PREVIS shot plan"), ("Built in", "Same project as AIVS")],
            '<div class="phero-media"><img src="/assets/previs/still-p10-03.jpg" alt="Storyboard frame 2J: the ritual vessels lifted into the air"><span class="cap">Shot 2J · Critical VFX master</span></div>') + f"""
<section class="sec">
  <div class="wrap split wide-l">
    <div class="compare rv" style="--cut:50%" data-cursor="Drag">
      <img src="/assets/previs/still-p10-02.jpg" alt="Before the effect: the ritual in progress" loading="lazy">
      <img class="after" src="/assets/previs/still-p10-03.jpg" alt="After the effect: the brass vessels lifted into the air" loading="lazy">
      <span class="handle" aria-hidden="true"></span><span class="tl">Before · 2I</span><span class="tr2">Effect · 2J</span>
      <input type="range" min="0" max="100" value="50" aria-label="Drag to compare the shot before and after the effect">
    </div>
    <div class="rv" style="--d:1;display:grid;gap:20px">
      <span class="idx">(01)</span><span class="kicker">Anatomy of shot 2J</span>
      <h2>What moves, <span class="serif">what stays.</span></h2>
      <p class="lede">The shot plan tells AFX exactly what the effect is, so the result matches the scene on the first pass.</p>
      <div class="facts">
        <div><span>Goes up</span><b>Brass plate, ritual vessels</b></div><div><span>Also lifts</span><b>Chair, pot, tray, tumblers</b></div>
        <div><span>Stays grounded</span><b>Leela, the cot, villagers</b></div><div><span>Beat</span><b>Lift · hang · crash</b></div>
      </div>
    </div>
  </div>
</section>

<section class="sec tight">
  <div class="wrap">
    {sec_head("(02)", "What AFX makes", 'Effects for <span class="serif">every kind of story.</span>')}
    <div class="fgrid rv">
      <div class="fi"><span class="n">01</span><h3>Objects and physics</h3><p>Things that fly, fall, break or float, like the vessels in 2J.</p></div>
      <div class="fi"><span class="n">02</span><h3>Atmosphere</h3><p>Smoke, fire, dust, rain and mist that sit in the scene's light.</p></div>
      <div class="fi"><span class="n">03</span><h3>Supernatural moments</h3><p>Possession, visions and the unexplained, as the story needs.</p></div>
      <div class="fi"><span class="n">04</span><h3>Set extension</h3><p>Bigger skies, crowds and locations around a practical set.</p></div>
      <div class="fi"><span class="n">05</span><h3>Clean-up</h3><p>Remove rigs, signs and modern details from period scenes.</p></div>
      <div class="fi"><span class="n">06</span><h3>Matched to AIVS</h3><p>Effects on generated footage use the same cast and light.</p></div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap split">
    <div class="rv" style="display:grid;gap:20px;align-self:start">
      <span class="idx">(03)</span><span class="kicker">Process</span>
      <h2>From flag <span class="serif">to final.</span></h2>
      <p class="lede">An AFX shot follows the same path every time, and the director sees versions at each step.</p>
    </div>
    <ol class="timeline"><span class="fill" aria-hidden="true"></span>
      <li><span class="when">Step 1</span><h3>Flag in PREVIS</h3><p>The shot plan marks the effect, the lens and what moves.</p></li>
      <li><span class="when">Step 2</span><h3>Prepare the plate</h3><p>Use footage from the shoot or generate it in AIVS.</p></li>
      <li><span class="when">Step 3</span><h3>Generate the effect</h3><p>AFX builds the effect into the plate, matching light and camera.</p></li>
      <li><span class="when">Step 4</span><h3>Review versions</h3><p>The director compares versions and asks for changes.</p></li>
      <li><span class="when">Step 5</span><h3>Deliver</h3><p>Final shots go back to the edit in the same project.</p></li>
    </ol>
  </div>
</section>

<section class="sec tight">
  <div class="wrap">
    {sec_head("(04)", "Questions", 'About <span class="serif">AFX.</span>')}
    {faq([
        ("Can AFX work on footage we shot ourselves?", "Yes. AFX works on plates from a real shoot as well as on AIVS footage."),
        ("How do we review shots?", "Each version sits in the project next to the shot plan, so the director can compare and comment."),
        ("Do we still need a VFX supervisor?", "For bigger films, yes. AFX gives them faster iterations and a clear plan from previs."),
    ])}
  </div>
</section>
""" + cta("AFX", "Plan the impossible.", "Then make it.", btn(u("contact"), "Talk to us about AFX", primary=True) + btn(u("film-os"), "See the Film OS"))


SAAS = phero("(05)", "CC Labs · SaaS for business", "We build it.", "We keep it running.",
             "For businesses in Hyderabad, Bengaluru and beyond that need an app or a website, CC Labs handles the whole job: design, development, launch, and maintenance after launch.",
             [("Apps", "iOS, Android and web"), ("Web", "Sites, portals, platforms"), ("After launch", "Hosting, updates, support"), ("Based in", "Hyderabad · Bengaluru")]) + f"""
<section class="sec" style="padding-top:clamp(60px,8vw,100px)">
  <div class="wrap" data-tabs>
    {sec_head("(01)", "Services", 'Everything from <span class="serif">idea to uptime.</span>')}
    <div class="tabs-nav rv" role="tablist" aria-label="Services"><span class="tabs-ink" aria-hidden="true"></span>
      <button role="tab" type="button">App development</button><button role="tab" type="button">Web development</button><button role="tab" type="button">End-to-end maintenance</button>
    </div>
    <div class="tab-panel" role="tabpanel"><div class="fgrid">
      <div class="fi"><span class="n">What we build</span><h3>Apps people use daily</h3><p>Mobile and web apps built around how your customers and team actually work.</p></div>
      <div class="fi"><span class="n">Included</span><h3>The full product</h3><ul><li>Product design and prototypes</li><li>iOS, Android and web apps</li><li>Accounts, payments, bookings</li><li>Admin panels and dashboards</li></ul></div>
      <div class="fi"><span class="n">Delivered</span><h3>Ready for the stores</h3><ul><li>Source code and documentation</li><li>App store and Play store release</li><li>Analytics and crash reporting</li></ul></div>
    </div></div>
    <div class="tab-panel" role="tabpanel" hidden><div class="fgrid">
      <div class="fi"><span class="n">What we build</span><h3>Sites that sell</h3><p>Fast, good-looking websites and portals that your team can update without a developer.</p></div>
      <div class="fi"><span class="n">Included</span><h3>Design to launch</h3><ul><li>Brand and marketing sites</li><li>Booking, portfolio and listing platforms</li><li>Content management</li><li>Forms, enquiries and payments</li></ul></div>
      <div class="fi"><span class="n">Delivered</span><h3>Found and fast</h3><ul><li>Search engine basics set up</li><li>Speed and mobile tuning</li><li>Domain, hosting and SSL</li></ul></div>
    </div></div>
    <div class="tab-panel" role="tabpanel" hidden><div class="fgrid">
      <div class="fi"><span class="n">Why it matters</span><h3>One team after launch</h3><p>The people who built it keep it running, so nothing falls between vendors.</p></div>
      <div class="fi"><span class="n">Included</span><h3>Kept healthy</h3><ul><li>Hosting, backups and SSL</li><li>Security and dependency updates</li><li>Uptime monitoring</li><li>Bug fixes</li></ul></div>
      <div class="fi"><span class="n">And growth</span><h3>New features as you grow</h3><ul><li>Small changes every month</li><li>Bigger features planned with you</li><li>Monthly report of what changed</li></ul></div>
    </div></div>
  </div>
</section>

<section class="sec tight">
  <div class="wrap split">
    <div class="rv" style="display:grid;gap:20px;align-self:start">
      <span class="idx">(02)</span><span class="kicker">How we work</span>
      <h2>Four steps, <span class="serif">no surprises.</span></h2>
      <p class="lede">You see progress every week, and you always know what is being built next and what it costs.</p>
      <div class="btns">{btn(u("contact"), "Plan your project", primary=True)}</div>
    </div>
    <ol class="timeline"><span class="fill" aria-hidden="true"></span>
      <li><span class="when">Step 1 · Plan</span><h3>Goals, users and scope</h3><p>We learn the business, agree what to build first, and fix the budget and timeline.</p></li>
      <li><span class="when">Step 2 · Build</span><h3>Design and development in short cycles</h3><p>Clickable designs first, then working software you can try every week or two.</p></li>
      <li><span class="when">Step 3 · Launch</span><h3>Testing and go-live</h3><p>Testing on real devices, store submission, domain and hosting, and a calm launch day.</p></li>
      <li><span class="when">Step 4 · Maintain</span><h3>Updates, support and growth</h3><p>Monitoring, fixes and new features, with one team responsible for all of it.</p></li>
    </ol>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    {sec_head("(03)", "Ways to work together", 'Pick what <span class="serif">fits.</span>')}
    <div class="fgrid rv">
      <div class="fi spot"><span class="n">01</span><h3>Build</h3><p>A fixed scope for a new app or website, from plan to launch.</p><ul><li>Clear scope and price</li><li>Weekly demos</li><li>Handover or move to maintenance</li></ul></div>
      <div class="fi spot"><span class="n">02</span><h3>Build and maintain</h3><p>We build it, then keep running it on a monthly plan.</p><ul><li>Everything in Build</li><li>Hosting and updates</li><li>Monthly improvements</li></ul></div>
      <div class="fi spot"><span class="n">03</span><h3>Take over</h3><p>Already have a product? We take over maintenance and fix what's broken.</p><ul><li>Code and hosting review</li><li>Stabilise and secure</li><li>Ongoing support</li></ul></div>
    </div>
  </div>
</section>

<section class="sec tight">
  <div class="wrap">
    {sec_head("(04)", "Live work", 'Built and run <span class="serif">by CC Labs.</span>')}
    <ul class="rows">
      <li><a class="row rv" href="{u("projects", "#vivaha")}"><span class="idx">01</span><span class="t">The Vivaha Stories</span><p>Wedding and fashion photography studio, Hyderabad.</p>{CIRC}</a></li>
      <li><a class="row rv" href="{u("projects", "#artist-now")}"><span class="idx">02</span><span class="t">Artist Now</span><p>A marketplace for booking local creative professionals.</p>{CIRC}</a></li>
    </ul>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    {sec_head("(05)", "Questions", 'About <span class="serif">SaaS projects.</span>')}
    {faq([
        ("Do I own the code?", "Yes. You own the code, the designs and the accounts, whether or not you stay on a maintenance plan."),
        ("Can you take over an app someone else built?", "Yes. We review the code and hosting first, then stabilise it and take over support."),
        ("How do we stay updated?", "A weekly demo during the build, and a monthly report during maintenance."),
    ])}
  </div>
</section>
""" + cta("CC Labs", "Have an idea?", "Let's ship it.", btn(u("contact"), "Start a project", primary=True) + btn(u("projects"), "See our projects"))


PROJECTS = phero("(06)", "Current SaaS projects", "Live with", "real customers.",
                 "Two products built and run by CC Creative Labs today, from the first release to ongoing maintenance.",
                 [("Projects", "2 live"), ("Built by", "CC Creative Labs"), ("Scope", "Design, build, run"), ("Status", "Live and maintained")]) + f"""
<section class="sec" style="padding-top:clamp(50px,7vw,90px)">
  <div class="wrap">
    <article class="project" id="vivaha">
      <a class="project-visual rv" href="https://www.thevivahastories.com/" target="_blank" rel="noopener" data-cursor="Visit" style="background:#150c0a">
        <span class="orb" style="background:radial-gradient(#b4553a,#5b1f17)" aria-hidden="true"></span>
        <span class="word">The Vivaha<br>Stories<small>thevivahastories.com</small></span>
        <span class="chips" aria-hidden="true"><span class="chip">Weddings</span><span class="chip">Fashion</span><span class="chip">Galleries</span><span class="chip">Enquiries</span></span>
      </a>
      <div class="project-body rv" style="--d:1">
        <span class="kicker">01 &nbsp;·&nbsp; Wedding photography · Hyderabad</span>
        <h2>The Vivaha Stories</h2>
        <p class="lede">The online home of a wedding and fashion photography studio. It shows their wedding stories and lets couples send enquiries.</p>
        <div class="fgrid two">
          <div class="fi"><span class="n">The product</span><p>A visual site where the work leads: stories, galleries and an easy way to get in touch.</p></div>
          <div class="fi"><span class="n">CC Labs role</span><p>Built and maintained by CC Creative Labs, from design and development to hosting and updates.</p></div>
        </div>
        <div class="btns">{btn("https://www.thevivahastories.com/", "Visit thevivahastories.com", primary=True, ext=True)}</div>
      </div>
    </article>

    <article class="project" id="artist-now">
      <div class="project-body rv">
        <span class="kicker">02 &nbsp;·&nbsp; Creative marketplace</span>
        <h2>Artist Now</h2>
        <p class="quote">"Great talent. Close to you."</p>
        <p class="lede">A marketplace for finding local creative professionals for life events and content work. Customers browse nearby artists, see their work and book a session in the app.</p>
        <div class="fgrid two">
          <div class="fi"><span class="n">For customers</span><ul><li>Explore services nearby</li><li>See portfolios before booking</li><li>Book a session in the app</li></ul></div>
          <div class="fi"><span class="n">For professionals</span><ul><li>Build a portfolio</li><li>Set prices per session</li><li>Manage bookings and payouts</li></ul></div>
        </div>
        <div class="btns">{btn("https://artistnow.in/", "Visit artistnow.in", primary=True, ext=True)}</div>
      </div>
      <a class="project-visual rv" style="--d:1;background:#14100a" href="https://artistnow.in/" target="_blank" rel="noopener" data-cursor="Visit">
        <span class="orb" style="background:radial-gradient(#f3a23e,#6d4012)" aria-hidden="true"></span>
        <span class="word">Artist<br>Now<small>artistnow.in</small></span>
        <span class="chips" aria-hidden="true"><span class="chip">Makeup artists</span><span class="chip">Photographers</span><span class="chip">Hair stylists</span><span class="chip">Editors</span><span class="chip">Content creators</span></span>
      </a>
    </article>
  </div>
</section>
""" + cta("Your product next", "Want something", "like this?", btn(u("contact"), "Start a project", primary=True) + btn(u("saas"), "How we work"))


CONSULT = phero("(07)", "CC Consultancy", "Your job search,", "handled with you.",
                "CC Consultancy supports job seekers in Hyderabad, Bengaluru and across India from the first resume draft to the final interview, so you can spend your time preparing instead of filling in forms.",
                [("Resume", "Written for your target roles"), ("Applications", "Up to 100 a day"), ("Interviews", "Training and mock rounds"), ("Support", "One-to-one")]) + f"""
<section class="sec" style="padding-top:clamp(60px,8vw,100px)">
  <div class="wrap">
    {sec_head("(01)", "Services", 'Three ways <span class="serif">we help.</span>')}
    <ul class="rows">
      <li><div class="row static rv"><span class="idx">01</span><span class="t">Resume making</span><p>A clear, targeted resume written around the roles you want, formatted to pass screening software and read well to a recruiter. Includes a matching LinkedIn summary.</p></div></li>
      <li><div class="row static rv"><span class="idx">02</span><span class="t">100 applications a day</span><p>We apply to up to 100 matching roles every day across job boards, using your resume and preferences, and track every application for you.</p></div></li>
      <li><div class="row static rv"><span class="idx">03</span><span class="t">Interview training</span><p>Mock interviews, feedback on your answers, and preparation for each company once you reach the interview stage.</p></div></li>
    </ul>
  </div>
</section>

<section class="sec tight">
  <div class="wrap split">
    <div class="rv" style="display:grid;gap:20px">
      <span class="idx">(02)</span><span class="kicker">A day of applications</span>
      <h2>A hundred chances, <span class="serif">every day.</span></h2>
      <p class="lede">This demo shows what one working day looks like. Each application goes to a role that matches your profile, and you get the full list at the end of the day.</p>
      <p class="muted" style="font-size:13.5px">Demo only. Roles shown are examples, not live listings.</p>
    </div>
    <div class="counter rv" id="appCounter" style="--d:1">
      <div class="counter-top"><span class="counter-num"><b>0</b><small>/ 100 applied</small></span><span class="kicker" id="clock">09:00</span></div>
      <div class="daybar" aria-hidden="true"></div>
      <div class="daybar-label"><span>09:00</span><span>13:30</span><span>18:00</span></div>
      <ul class="feed" aria-hidden="true"></ul>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap split">
    <div class="rv" style="display:grid;gap:20px;align-self:start">
      <span class="idx">(03)</span><span class="kicker">How it works</span>
      <h2>From first call <span class="serif">to offer.</span></h2>
    </div>
    <ol class="timeline"><span class="fill" aria-hidden="true"></span>
      <li><span class="when">Week 1</span><h3>Intake call</h3><p>We learn your experience, target roles, locations and salary range.</p></li>
      <li><span class="when">Week 1</span><h3>Resume rebuild</h3><p>A new resume and LinkedIn summary, reviewed with you before use.</p></li>
      <li><span class="when">Week 1</span><h3>Target list</h3><p>Job boards, role titles and filters agreed together.</p></li>
      <li><span class="when">Every day</span><h3>Applications</h3><p>Up to 100 matching applications a day, tracked in one report.</p></li>
      <li><span class="when">When you're called</span><h3>Interview preparation</h3><p>Company research, likely questions and mock interviews with feedback.</p></li>
      <li><span class="when">At the end</span><h3>Offer support</h3><p>Help comparing offers and preparing for the conversation.</p></li>
    </ol>
  </div>
</section>

<section class="sec tight">
  <div class="wrap">
    {sec_head("(04)", "Who it's for", 'Wherever you are <span class="serif">in your career.</span>')}
    <div class="fgrid four rv">
      <div class="fi"><span class="n">01</span><h3>Graduates</h3><p>A first resume that turns projects and internships into experience.</p></div>
      <div class="fi"><span class="n">02</span><h3>Career switchers</h3><p>A story that connects your past work to the new field.</p></div>
      <div class="fi"><span class="n">03</span><h3>Experienced professionals</h3><p>More reach without spending evenings on job boards.</p></div>
      <div class="fi"><span class="n">04</span><h3>Relocating</h3><p>Applications focused on a new city or country.</p></div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    {sec_head("(05)", "Questions", 'About <span class="serif">CC Consultancy.</span>')}
    {faq([
        ("Do you guarantee a job?", "No one honestly can. We increase how many good roles you reach and how well you prepare, which improves your chances."),
        ("Do I see where you applied?", "Yes. You get a report of every application with the role, company and job board."),
        ("Is it 100 applications every day?", "Up to 100 a day, depending on how many matching roles are open for your profile. We never send applications to roles that don't fit."),
        ("How are interviews prepared?", "We research the company and role, run mock interviews with you, and give feedback on each answer."),
        ("Do you work with candidates outside Hyderabad and Bengaluru?", "Yes. Everything runs online, so we support job seekers anywhere in India and abroad, with a focus on roles in Hyderabad and Bengaluru."),
        ("Is there a free resume template?", f'Yes. Download our <a class="u-link" href="{u("templates/ats-resume-template")}" style="color:var(--fg)">free ATS-friendly resume template</a> in Word format.'),
    ])}
  </div>
</section>
""" + cta("CC Consultancy", "Your next role", "starts here.", btn(u("contact"), "Get job search help", primary=True))


CONTACT = phero("(08)", "Contact", "Bring the script.", "We'll bring it to life.",
                "Tell us what you are working on. We work from Hyderabad and Bengaluru with filmmakers and businesses everywhere. Pick a topic and your email app opens with the message ready to send.",
                [("Email", '<a class="u-link" href="mailto:support@cclabs.space">support@cclabs.space</a>'), ("Film OS", "Demos and sample books"), ("CC Labs", "Apps, web, maintenance"), ("Consultancy", "Job search support")]) + f"""
<section class="sec" style="padding-top:clamp(60px,8vw,100px)">
  <div class="wrap contact-grid">
    <div class="rv" style="display:grid;gap:20px;align-content:start">
      <span class="idx">(01)</span><span class="kicker">Write to us</span>
      <h2>What can we <span class="serif">help with?</span></h2>
      <ul class="rows" style="margin-top:10px">
        <li><a class="row static" href="{u("film-os")}" style="grid-template-columns:40px minmax(0,1fr)"><span class="idx">01</span><span class="t" style="font-size:22px">Film OS demo</span></a></li>
        <li><a class="row static" href="{u("saas")}" style="grid-template-columns:40px minmax(0,1fr)"><span class="idx">02</span><span class="t" style="font-size:22px">App or website</span></a></li>
        <li><a class="row static" href="{u("consultancy")}" style="grid-template-columns:40px minmax(0,1fr)"><span class="idx">03</span><span class="t" style="font-size:22px">Job search help</span></a></li>
      </ul>
    </div>
    <form class="rv" id="contactForm" style="--d:1">
      <div class="seg" role="radiogroup" aria-label="Topic">
        <label><input type="radio" name="type" value="Film OS demo" checked><span><b>Film OS</b>PREVIS, AIVS, AFX</span></label>
        <label><input type="radio" name="type" value="App or website"><span><b>App or website</b>Build or maintain</span></label>
        <label><input type="radio" name="type" value="Consultancy"><span><b>Consultancy</b>Job search help</span></label>
      </div>
      <div class="field"><input id="f-name" name="name" placeholder=" " required autocomplete="name"><label for="f-name">Your name</label><span class="ln"></span></div>
      <div class="field"><input id="f-email" name="email" type="email" placeholder=" " required autocomplete="email"><label for="f-email">Email</label><span class="ln"></span></div>
      <div class="field"><input id="f-company" name="company" placeholder=" " autocomplete="organization"><label for="f-company">Company or film (optional)</label><span class="ln"></span></div>
      <div class="field"><textarea id="f-msg" name="message" placeholder=" " required></textarea><label for="f-msg">Tell us about the project</label><span class="ln"></span></div>
      <div class="btns" style="margin-top:30px"><button class="btn primary magnetic" type="submit"><span class="lbl">Send message</span>{ARR}</button></div>
      <p class="form-note">Opens your email app, addressed to support@cclabs.space.</p>
    </form>
  </div>
</section>
"""

EFFECTIVE = "25 November 2026"


def legal(sections):
    toc = "".join(f'<li><a href="#{sid}"><span class="idx">{i + 1:02d}</span>{t}</a></li>' for i, (sid, t, _) in enumerate(sections))
    body = "".join(f'<section class="legal-sec" id="{sid}"><span class="idx">{i + 1:02d}</span><h2>{t}</h2>{html}</section>'
                   for i, (sid, t, html) in enumerate(sections))
    return f"""
<section class="sec" style="padding-top:clamp(50px,7vw,90px)">
  <div class="wrap legal">
    <aside class="legal-toc rv"><span class="kicker">On this page</span><ol>{toc}</ol></aside>
    <article class="legal-body rv" style="--d:1">{body}</article>
  </div>
</section>"""


PRIVACY = phero("(09)", "Privacy policy", "Your data,", "handled with care.",
                "This policy explains what personal information CC Creative Labs collects, why, and the choices you have. We keep it short and in plain language.",
                [("Effective", EFFECTIVE), ("Controller", "CC Creative Labs"), ("Contact", '<a class="u-link" href="mailto:support@cclabs.space">support@cclabs.space</a>'), ("We never", "Sell your data")]) + legal([
    ("who", "Who we are", "<p>CC Creative Labs (“CC Labs”, “we”, “us”) builds the CC Film OS (PREVIS, AIVS and AFX), develops and maintains apps and websites for businesses, and runs CC Consultancy. This policy covers this website and the information you share with us when you contact us or use our services.</p>"),
    ("collect", "What we collect", """<p>We only collect what we need to answer you and deliver the work you ask for.</p>
<ul>
<li><b>Information you send us.</b> Your name, email address, company or film, and your message. The contact form on this site does not send anything to our servers; it opens your own email app with the message filled in, and we receive it as a normal email.</li>
<li><b>Project material.</b> For Film OS work: screenplays, references and footage you share. For SaaS work: content, accounts and access needed to build or maintain your product.</li>
<li><b>Consultancy information.</b> For CC Consultancy: your resume, work history, education, target roles, locations, salary expectations and, with your permission, job board account access needed to apply on your behalf.</li>
<li><b>Technical information.</b> Our hosting provider records basic server logs (IP address, browser type, pages requested, time) to deliver and secure the site.</li>
</ul>"""),
    ("use", "How we use it", """<ul>
<li>To reply to enquiries and prepare proposals.</li>
<li>To deliver the services you engage us for, including submitting job applications you have authorised.</li>
<li>To keep the website and our systems secure and working.</li>
<li>To meet legal, tax and accounting obligations.</li>
</ul>
<p>We do not sell personal information, and we do not use your screenplays, footage or resume to train AI models for anyone else without your written permission.</p>"""),
    ("basis", "Legal basis", "<p>Where data-protection law requires a legal basis, we rely on: taking steps you asked for before a contract and performing that contract; your consent (for example, optional cookies, or applying to jobs on your behalf), which you can withdraw at any time; our legitimate interest in running and securing our business; and compliance with legal obligations.</p>"),
    ("share", "Who we share it with", """<p>We share information only as needed to run our services:</p>
<ul>
<li><b>Service providers</b> who host this site and our tools, such as Google Firebase Hosting, and email and storage providers, under contracts that protect your data.</li>
<li><b>Employers and job boards</b>, for CC Consultancy clients, when we submit applications you have authorised.</li>
<li><b>Authorities</b>, where the law requires it.</li>
</ul>
<p>This site loads fonts from Google Fonts and a scrolling library from the jsDelivr CDN. Those providers receive your IP address when your browser fetches the files.</p>"""),
    ("cookies", "Cookies and local storage", f'<p>We use a small amount of browser storage to make the site work and to remember your cookie choice. We do not currently use advertising or analytics cookies. Details are in our <a class="u-link" href="{u("cookies")}">cookie policy</a>.</p>'),
    ("retention", "How long we keep it", "<p>Enquiries are kept for up to 24 months unless they turn into a project. Project and client records are kept for the length of the engagement and as long as needed for legal, tax and accounting purposes. Consultancy data is deleted within 90 days of the end of your engagement unless you ask us to keep it.</p>"),
    ("security", "Security", "<p>We use access controls, encrypted connections and reputable providers to protect your information. No system is perfectly secure, so please tell us straight away if you think your data has been put at risk.</p>"),
    ("rights", "Your rights", """<p>Depending on where you live, including under India's Digital Personal Data Protection Act, 2023 and the EU and UK GDPR, you may have the right to:</p>
<ul><li>access the personal data we hold about you,</li><li>correct or complete it,</li><li>delete it,</li><li>withdraw consent,</li><li>object to or restrict some uses, and</li><li>complain to your local data-protection authority.</li></ul>
<p>To use any of these rights, email <a class="u-link" href="mailto:support@cclabs.space">support@cclabs.space</a>. We will reply within 30 days.</p>"""),
    ("transfers", "International transfers", "<p>Our providers may process data in countries other than yours. Where that happens, we rely on the provider's contractual safeguards for international transfers.</p>"),
    ("children", "Children", "<p>Our services are for businesses and adults. We do not knowingly collect information from children under 18.</p>"),
    ("changes", "Changes to this policy", f"<p>If we change this policy, we will update it here and change the effective date. Significant changes will be highlighted on the site. This version is effective from {EFFECTIVE}.</p>"),
    ("contact", "Contact", '<p>Questions about privacy: <a class="u-link" href="mailto:support@cclabs.space">support@cclabs.space</a>.</p>'),
])

COOKIES = phero("(10)", "Cookie policy", "Only the cookies", "we actually need.",
                "This page explains the small amount of browser storage this site uses, and how to change your choice at any time.",
                [("Effective", EFFECTIVE), ("Analytics", "Not used"), ("Advertising", "Not used"), ("Your choice", '<button class="u-link" type="button" data-cookie-settings>Cookie settings</button>')]) + legal([
    ("what", "What cookies are", "<p>Cookies are small files a website stores in your browser. Similar technologies such as local storage and session storage work the same way. In this policy, “cookies” covers all of them.</p>"),
    ("use", "What this site uses", """<div class="ctable">
<div class="h">Name</div><div class="h">Type</div><div class="h">Purpose</div><div class="h">Lasts</div>
<div><code>cc-consent</code></div><div>Necessary · local storage</div><div>Remembers your cookie choice so the banner doesn't show again.</div><div>12 months</div>
<div><code>cc-intro</code></div><div>Necessary · session storage</div><div>Plays the opening animation only once per visit.</div><div>Until you close the tab</div>
<div><code>cc-nav</code></div><div>Necessary · session storage</div><div>Runs the page transition when you move between pages.</div><div>A few seconds</div>
</div>
<p>None of these identify you or are shared with anyone.</p>"""),
    ("categories", "Categories", """<ul>
<li><b>Necessary.</b> Needed for the site to work and to remember your choice. Always on.</li>
<li><b>Analytics.</b> Would help us understand how the site is used. <i>We do not currently use any.</i> If we add them, they will only run after you opt in.</li>
<li><b>Marketing.</b> Would measure advertising. <i>We do not currently use any.</i> If we add them, they will only run after you opt in.</li>
</ul>"""),
    ("third", "Third-party services", "<p>Fonts come from Google Fonts and the scrolling library from jsDelivr. These services receive your IP address when the files load but do not set cookies through this site. Links to other sites, such as The Vivaha Stories or Artist Now, are covered by those sites' own policies.</p>"),
    ("control", "Changing your choice", '<p>Open <button class="u-link" type="button" data-cookie-settings>cookie settings</button> at any time, or use the link in the footer. You can also clear or block cookies in your browser settings; the site will still work, but the banner will show again.</p>'),
    ("contact", "Contact", f'<p>Questions: <a class="u-link" href="mailto:support@cclabs.space">support@cclabs.space</a>. See also our <a class="u-link" href="{u("privacy")}">privacy policy</a>.</p>'),
])

# ----------------------------------------------------------------------- templates

XLSX = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
DOCX = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
DL = '<svg class="ar" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M12 4v12M6 11l6 6 6-6M5 20h14"/></svg>'


def sheet_preview(cols, rows, blank=4):
    head = "".join(f"<th>{c}</th>" for c in cols)
    body = "".join("<tr>" + "".join(f"<td>{v}</td>" for v in r) + "</tr>" for r in rows)
    body += ("<tr>" + "<td></td>" * len(cols) + "</tr>") * blank
    return f'<div class="tpl-sheet rv" role="img" aria-label="Preview of the template layout"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'


SHOTS = [("2A", "39", "Wide", "24mm", "Static", "Leela sits upright on the cot, eyes closed, as villagers crowd the room."),
         ("2B", "39", "Medium", "35mm", "Slow track", "The Priest enters; the villagers part to let him through."),
         ("2C", "39", "OTS", "50mm", "Static", "Over the Priest's shoulder, Leela sits blank and still."),
         ("2J", "39", "Wide", "28mm", "Locked", "VFX master: every vessel rises, hangs in the air, then crashes.")]

TEMPLATES = [
    dict(slug="call-sheet-template", name="Call sheet template", short="Call sheet", fmt="Excel (.xlsx)", og="templates",
         img="/assets/previs/still-p08-01.jpg",
         title="Free Call Sheet Template (Excel) for Film Shoots | CC Labs",
         desc="Download a free film call sheet template in Excel: schedule, cast and crew call times, locations, hospital and special requirements.",
         lede="A one-page call sheet for every shoot day: general call, schedule, cast pick-ups, crew calls, locations and safety. Print it or share it as a PDF.",
         files=[{"href": "/assets/templates/cc-call-sheet-template.xlsx", "mime": XLSX, "label": "Download Excel (.xlsx)"}],
         preview=sheet_preview(["Time", "Scene", "Set / description", "D/N", "Pages", "Cast", "Location", "Notes"],
                               [["07:30", "39", "INT. Leela's house — ritual", "N", "2 3/8", "1, 2, 3", "Sileru village set", "VFX shot 2J"]]),
         fields=["Production title, day and date", "General crew call and shooting call", "Weather, sunrise and sunset", "Base location, parking and nearest hospital",
                 "Scene schedule with D/N and page count", "Cast pick-up, hair and make-up and on-set times", "Crew calls by department", "Special requirements: props, VFX, stunts, animals"],
         steps=["Fill in the header: title, shoot day, date, general call and key contacts.", "Copy the scenes for the day from your schedule, in shooting order.",
                "Add each actor's pick-up, hair and make-up and on-set time.", "List crew calls by department and add special requirements per scene.",
                "Send it the evening before the shoot, as a PDF, to everyone on the list."],
         faqs=[("What is a call sheet?", "A call sheet is the daily schedule for a film shoot. It tells every cast and crew member where to be, when, and what is being shot that day."),
               ("When should a call sheet be sent?", "Usually the evening before the shoot day, after the schedule is locked. Send an updated version if anything changes."),
               ("Can I use this call sheet template for free?", "Yes. It is free for personal and commercial productions. You can edit it in Excel, Google Sheets or LibreOffice.")]),
    dict(slug="shot-list-template", name="Shot list template", short="Shot list", fmt="Excel (.xlsx)", og="templates",
         img="/assets/previs/still-p09-00.jpg",
         title="Free Shot List Template (Excel) for Filmmakers | CC Labs",
         desc="Free shot list template in Excel with shot size, lens, camera movement, action, cast and VFX columns, plus a filled-in example scene.",
         lede="Plan every setup before you reach set: shot size, lens, movement, action and VFX, with a real example scene filled in so you can see how it works.",
         files=[{"href": "/assets/templates/cc-shot-list-template.xlsx", "mime": XLSX, "label": "Download Excel (.xlsx)"}],
         preview=sheet_preview(["Shot", "Scene", "Size", "Lens", "Movement", "Action / description"], SHOTS, 3),
         fields=["Shot number and scene", "Shot size and angle", "Lens", "Camera movement", "Action and description", "Cast in the shot",
                 "VFX flag (Yes or No drop-down)", "Estimated setup time and a done tick"],
         steps=["Break the scene into beats and give each beat a shot number (2A, 2B, 2C).", "Choose a size, lens and movement for each shot.",
                "Describe the action in one line and list who is in frame.", "Flag shots that need VFX so the effects team can plan them early.",
                "Re-order the list by setup so lighting changes as little as possible."],
         faqs=[("What is the difference between a shot list and a storyboard?", "A shot list describes each shot in words: size, lens, movement and action. A storyboard shows the same shots as pictures. Most productions use both."),
               ("How many shots should a scene have?", "It depends on the scene's length and pace. A two-page dialogue scene often has 6 to 12 setups."),
               ("Can AI make a shot list?", f'Yes. <a class="u-link" href="{u("previs")}" style="color:var(--fg)">CC PREVIS</a> reads your screenplay and drafts a shot list with sizes, lenses and movements that you then edit.')]),
    dict(slug="storyboard-template", name="Storyboard template", short="Storyboard", fmt="PDF, A4 landscape", og="templates",
         img="/assets/previs/still-p10-03.jpg",
         title="Free Storyboard Template PDF (A4, 6 Frames) | CC Labs",
         desc="Printable storyboard template PDF: 4 A4 landscape pages with six 16:9 frames each, plus lines for shot, action, dialogue and camera notes.",
         lede="A printable storyboard sheet with six 16:9 frames per page and space for shot number, action, dialogue and camera notes under each frame.",
         files=[{"href": "/assets/templates/cc-storyboard-template.pdf", "mime": "application/pdf", "label": "Download PDF"}],
         preview='<div class="tpl-board rv">' + "".join(
             f'<figure><img src="/assets/previs/{s}.jpg" alt="Storyboard frame example" loading="lazy"><figcaption><b>Shot {n}</b>{c}</figcaption></figure>'
             for s, n, c in [("still-p09-00", "2A", "Wide · 24mm"), ("still-p09-01", "2B", "Track · 35mm"), ("still-p09-02", "2C", "OTS · 50mm"),
                             ("still-p10-00", "2D", "MCU · 75mm"), ("still-p10-01", "2E", "Close · 85mm"), ("still-p10-03", "2J", "VFX · 28mm")]) + "</div>",
         fields=["Six 16:9 frames per page", "Shot number for each frame", "Action line", "Dialogue or sound", "Camera size, lens and movement", "Four pages, A4 landscape, print ready"],
         steps=["Print as many pages as the scene needs, at 100% scale.", "Sketch each shot in a frame; stick figures and arrows are enough.",
                "Write the shot number to match your shot list.", "Add the action, the dialogue and the camera notes under each frame.",
                "Share scans with the director of photography and the first AD."],
         faqs=[("Do I need to draw well to make a storyboard?", "No. Simple shapes, arrows for movement and clear notes communicate the shot. Clarity matters more than drawing skill."),
               ("What aspect ratio are the frames?", "16:9, the standard widescreen ratio for film, web and TV."),
               ("Can AI generate storyboards?", f'Yes. <a class="u-link" href="{u("previs")}" style="color:var(--fg)">CC PREVIS</a> turns each line of a shot list into a storyboard frame with the same cast and locations, like the examples above.')]),
    dict(slug="script-breakdown-template", name="Script breakdown sheet", short="Script breakdown", fmt="Excel (.xlsx)", og="templates",
         img="/assets/previs/still-p11-00.jpg",
         title="Free Script Breakdown Sheet Template (Excel) | CC Labs",
         desc="Free script breakdown sheet in Excel: one row per scene with cast, extras, props, costume, make-up, stunts, VFX, vehicles and sound.",
         lede="Turn a screenplay into a production list: one row per scene, with every element your departments need to prepare.",
         files=[{"href": "/assets/templates/cc-script-breakdown-template.xlsx", "mime": XLSX, "label": "Download Excel (.xlsx)"}],
         preview=sheet_preview(["Scene", "Int/Ext", "Set", "D/N", "Pages", "Cast", "Props", "VFX"],
                               [["39", "INT", "Leela's house", "N", "2 3/8", "Leela, Priest, Assistant", "Brass plate, vessels, lamp", "Vessel lift (2J)"]]),
         fields=["Scene number, Int/Ext, set and Day/Night", "Page count in eighths", "One-line synopsis", "Cast and extras", "Props, costume, hair and make-up",
                 "Stunts and VFX", "Vehicles, sound and music", "Special equipment"],
         steps=["Read the script once without stopping, then go scene by scene.", "Fill in the scene heading details and the page count in eighths.",
                "Underline every element in the script and copy it into its department column.", "Check that each department has the list it needs.",
                "Use the finished sheet to build the schedule and the budget."],
         faqs=[("What is a script breakdown?", "A script breakdown lists everything each scene needs to shoot: cast, props, costumes, locations, effects and equipment. It is the first step in scheduling and budgeting."),
               ("How are pages counted in a breakdown?", "Script pages are divided into eighths. A scene that runs two full pages and three lines might be 2 3/8 pages."),
               ("Can software break down a script automatically?", f'Yes. <a class="u-link" href="{u("previs")}" style="color:var(--fg)">CC PREVIS</a> reads the screenplay and fills in the breakdown for every scene, which you then review.')]),
    dict(slug="film-budget-template", name="Film budget template", short="Film budget", fmt="Excel (.xlsx)", og="templates",
         img="/assets/previs/still-p13-00.jpg",
         title="Free Film Budget Template (Excel) for Indie Films | CC Labs",
         desc="Free film budget template in Excel with above-the-line, production, post and contingency lines. Totals calculate automatically.",
         lede="A simple indie film budget with the standard lines already in place. Enter quantity, rate and days, and the totals work themselves out.",
         files=[{"href": "/assets/templates/cc-film-budget-template.xlsx", "mime": XLSX, "label": "Download Excel (.xlsx)"}],
         preview=sheet_preview(["Code", "Department", "Line item", "Qty", "Rate", "Days", "Total"],
                               [["1000", "Above the line", "Director", "1", "", "", ""], ["2000", "Production", "Camera package", "1", "", "", ""],
                                ["3200", "Post", "VFX / AFX shots", "", "", "", ""], ["4100", "Other", "Contingency (10%)", "", "", "", ""]], 1),
         fields=["Account codes", "Above the line: director and lead cast", "Production: camera, lighting, art, costume, locations, crew, catering",
                 "Post: editing, sound, VFX and colour", "Insurance and 10% contingency", "Automatic line totals and grand total"],
         steps=["Start from the breakdown so every element has a line.", "Enter quantity, rate and days for each line; the total fills in.",
                "Add lines for anything the script needs that isn't listed.", "Keep the 10% contingency; every shoot needs it.",
                "Compare the total with your funding and cut by scene, not by department."],
         faqs=[("How much does a short film cost?", "It varies widely. A self-funded short with a small crew can cost very little, while a short with VFX, many locations and paid cast costs much more. A budget sheet shows where the money goes."),
               ("What is above the line and below the line?", "Above-the-line costs are the key creative people, such as the director, writer, producers and lead cast. Below the line is everything else: crew, equipment, locations and post."),
               ("Does the template work in Google Sheets?", "Yes. Upload it to Google Drive and open it with Google Sheets. The formulas keep working.")]),
    dict(slug="ats-resume-template", name="ATS-friendly resume template", short="ATS resume", fmt="Word (.docx)", og="consultancy",
         img="/assets/templates/ats-resume-preview.jpg",
         title="Free ATS-Friendly Resume Template (Word) | CC Consultancy",
         desc="Download a free ATS-friendly resume template in Word. A clean one-column layout that applicant tracking systems read correctly.",
         lede="A clean, one-column resume that applicant tracking systems read correctly, with guidance in each section on what to write.",
         files=[{"href": "/assets/templates/cc-ats-resume-template.docx", "mime": DOCX, "label": "Download Word (.docx)"}],
         preview='<div class="tpl-doc rv" role="img" aria-label="Preview of the resume layout"><b class="n">Your Name</b><span class="m">Target role · City · Phone · Email · LinkedIn</span>'
                 '<i>SUMMARY</i><p>Two or three lines: years of experience, core skills and your best-known result.</p>'
                 '<i>SKILLS</i><p>Skill · Skill · Skill · Skill · Tool · Tool</p>'
                 '<i>EXPERIENCE</i><p><b>Job title — Company, City</b><br>• Result with a number<br>• Result with a number</p>'
                 '<i>EDUCATION</i><p>Degree — Institution, Year</p></div>',
         fields=["Name and contact line", "Professional summary", "Skills with keywords from the job post", "Experience with measurable results",
                 "Education", "Certifications", "Standard headings and fonts that ATS software reads", "No tables, text boxes or images"],
         steps=["Copy the exact job title from the roles you want into the top line.", "Write a two or three line summary of your experience and strongest result.",
                "Match your skills to keywords from the job posts.", "Start each bullet with a verb and include a number where you can.",
                "Save as .docx or PDF, as the job post asks."],
         faqs=[("What is an ATS-friendly resume?", "An applicant tracking system (ATS) is software that companies use to screen resumes. An ATS-friendly resume uses a simple layout, standard headings and the right keywords so the software reads it correctly."),
               ("Should I send my resume as Word or PDF?", "Use the format the job post asks for. If it doesn't say, a .docx is the safest choice for ATS software."),
               ("Can someone write my resume for me?", f'Yes. <a class="u-link" href="{u("consultancy")}" style="color:var(--fg)">CC Consultancy</a> writes ATS-friendly resumes and can apply to up to 100 matching jobs a day for you.')]),
]
TPL = {t["slug"]: t for t in TEMPLATES}
OG.update({"templates/" + t["slug"]: t["og"] for t in TEMPLATES})
CRUMB.update({"templates/" + t["slug"]: t["name"] for t in TEMPLATES})


def tpl_card(t, i=0):
    return (f'<a class="tpl-card rv" href="{u("templates/" + t["slug"])}" style="--d:{i % 3}"><span class="ph"><img src="{t["img"]}" alt="" loading="lazy"></span>'
            f'<span class="tx"><span class="kicker">{t["fmt"]} · Free</span><b>{t["name"]}</b><span>{t["lede"].split(". ")[0].rstrip(".")}.</span></span>{CIRC}</a>')


def tpl_page(t):
    dls = "".join(f'<a class="btn magnetic primary" href="{f["href"]}" download><span class="lbl">{f["label"]}</span>{DL}</a>' for f in t["files"])
    film = t["og"] == "templates"
    facts = [("Format", t["fmt"]), ("Price", "Free"), ("Works in", "Excel, Google Sheets" if "xlsx" in t["fmt"] else ("Word, Google Docs" if "docx" in t["fmt"] else "Any PDF viewer, print")), ("Made by", "CC Creative Labs")]
    fields = "".join(f'<li class="rv" style="--d:{i % 4}"><span class="idx">{i + 1:02d}</span>{f}</li>' for i, f in enumerate(t["fields"]))
    steps = "".join(f"<li>{s}</li>" for s in t["steps"])
    related = "".join(tpl_card(o, i) for i, o in enumerate(x for x in TEMPLATES if x["slug"] != t["slug"]) if i < 3)
    band = (f'<div class="tpl-band rv"><div><span class="kicker">Skip the spreadsheet</span><h3>CC PREVIS makes this <span class="serif">automatically.</span></h3>'
            f'<p>Upload a screenplay and PREVIS drafts the breakdown, shot list, storyboards, schedule, budget and call sheets for every scene.</p></div>'
            f'<div class="btns">{btn(u("previs"), "See PREVIS", primary=True)}{btn(u("contact"), "Book a demo")}</div></div>') if film else (
            f'<div class="tpl-band rv"><div><span class="kicker">Want it done for you?</span><h3>We write it, then <span class="serif">apply for you.</span></h3>'
            f'<p>CC Consultancy writes your ATS resume, applies to up to 100 matching jobs a day and prepares you for interviews.</p></div>'
            f'<div class="btns">{btn(u("consultancy"), "See CC Consultancy", primary=True)}{btn(u("contact"), "Get in touch")}</div></div>')
    return phero("(T)", "Free template", t["name"].split(" ")[0] + " " + " ".join(t["name"].split(" ")[1:-1]), t["name"].split(" ")[-1] + ", free.",
                 t["lede"], facts, f'<div class="btns fade-in tpl-dl" style="--i:4">{dls}{btn(u("templates"), "All templates")}</div>') + f"""
<section class="sec">
  <div class="wrap">
    {sec_head("(01)", "Preview", "What it looks like.", "An example row from a real scene is filled in. Delete it and add your own.")}
    {t["preview"]}
  </div>
</section>
<section class="sec">
  <div class="wrap tpl-two">
    <div>{sec_head("(02)", "What's on it", "Everything on <span class='serif'>one sheet.</span>")}<ul class="tpl-fields">{fields}</ul></div>
    <div>{sec_head("(03)", "How to use it", "Five <span class='serif'>steps.</span>")}<ol class="tpl-steps rv">{steps}</ol></div>
  </div>
</section>
<section class="sec"><div class="wrap">{band}</div></section>
<section class="sec">
  <div class="wrap">
    {sec_head("(04)", "FAQ", "Questions, <span class='serif'>answered.</span>")}
    {faq(t["faqs"])}
  </div>
</section>
<section class="sec">
  <div class="wrap">
    {sec_head("(05)", "More free templates", "Keep <span class='serif'>going.</span>", extra=btn(u("templates"), "All templates"))}
    <div class="tpl-grid">{related}</div>
  </div>
</section>""" + cta("Free to use", "Plan it on paper.", "Then let AI build it.", btn(u("contact"), "Book a Film OS demo", primary=True) + btn(u("ai-filmmaking"), "Read the AI filmmaking guide"))


TEMPLATES_HUB = phero("(T)", "Free templates", "Free film", "templates.",
                      "Call sheet, shot list, storyboard, script breakdown and budget templates for filmmakers, plus an ATS-friendly resume template. Download, edit and use them on any project.",
                      [("Templates", str(len(TEMPLATES))), ("Formats", "Excel, PDF, Word"), ("Price", "Free"), ("Sign-up", "Not needed")]) + f"""
<section class="sec">
  <div class="wrap">
    {sec_head("(01)", "Pre-production", "Paperwork for <span class='serif'>every shoot.</span>", "Each template comes from the same workflow CC PREVIS automates, with an example from a real scene filled in.")}
    <div class="tpl-grid">{"".join(tpl_card(t, i) for i, t in enumerate(TEMPLATES))}</div>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    {sec_head("(02)", "FAQ", "Questions, <span class='serif'>answered.</span>")}
    {faq([("Are these templates really free?", "Yes. They are free for personal and commercial use, and you don't need to sign up or give an email address."),
          ("Which order should I use them in?", "Start with the script breakdown, then the shot list and storyboard, then the budget and schedule. The call sheet comes last, the day before each shoot."),
          ("Can AI do this paperwork for me?", f'Yes. <a class="u-link" href="{u("previs")}" style="color:var(--fg)">CC PREVIS</a> reads your screenplay and produces all of these documents automatically. Read our <a class="u-link" href="{u("ai-filmmaking")}" style="color:var(--fg)">AI filmmaking guide</a> to see how.')])}
  </div>
</section>""" + cta("Faster than templates", "From screenplay", "to call sheet, automatically.", btn(u("previs"), "See CC PREVIS", primary=True) + btn(u("contact"), "Book a demo"))


GUIDE = phero("(G)", "Guide · AI filmmaking", "AI filmmaking,", "explained.",
              "How filmmakers use AI today in pre-production, video generation and visual effects, what it is good at, where people still lead, and a practical workflow you can follow.",
              [("Read time", "8 minutes"), ("Updated", "December 2026"), ("For", "Directors, producers, crews"), ("By", "CC Creative Labs")]) + legal([
    ("what", "What AI filmmaking is", f"""<p>AI filmmaking means using artificial intelligence at one or more stages of making a film: planning it, generating images and video, and finishing it with effects. The director and the crew still make the creative decisions. AI does the repetitive work faster and lets you see ideas before you pay to shoot them.</p>
<p>Most productions use AI in three places:</p>
<ul><li><b>Pre-production:</b> breaking down the script, drafting shot lists, generating storyboards and planning schedules and budgets.</li>
<li><b>Production:</b> generating realistic footage for shots that are hard, dangerous or expensive to film.</li>
<li><b>Post-production:</b> visual effects, clean-up, set extension and atmosphere.</li></ul>
<p>The <a class="u-link" href="{u("film-os")}">CC Film OS</a> covers all three in one project, so the plan, the footage and the effects stay consistent.</p>"""),
    ("preprod", "AI pre-production", f"""<p>Pre-production is where AI saves the most time. A screenplay holds most of the information a production needs, but people usually copy it into spreadsheets by hand. AI can read it and produce first drafts of:</p>
<ul><li>a script breakdown of cast, props, costume, VFX and locations for every scene,</li>
<li>a shot list with sizes, lenses and camera movement,</li>
<li>storyboard frames that keep the same characters and sets from shot to shot,</li>
<li>a schedule, a budget and daily call sheets.</li></ul>
<p>The team then reviews and edits each draft. <a class="u-link" href="{u("previs")}">CC PREVIS</a> runs 13 of these services from one screenplay. If you'd rather start by hand, our <a class="u-link" href="{u("templates")}">free templates</a> use the same layouts.</p>"""),
    ("video", "AI video generation", f"""<p>AI video models can now create realistic shots from text and reference images. The hard part for films is consistency: the same actor, costume and location must look the same in every shot, and each shot has to match the plan.</p>
<p>A practical approach is to generate from the shot plan instead of from loose prompts. Each shot gets its storyboard frame, lens, movement and character references, and the director reviews takes the way they would on set.</p>
<p><a class="u-link" href="{u("aivs")}">CC AIVS</a> works this way. You can watch a 3-minute scene made with it on the AIVS page.</p>"""),
    ("vfx", "AI VFX", f"""<p>AI visual effects tools help with work that used to need large teams: objects that move with believable physics, smoke, fire and weather, extended sets, and removing rigs or modern objects from frame.</p>
<p>VFX works best when it is planned before the shoot. When the storyboard already marks a shot as VFX, the crew can film clean plates, keep the camera locked and capture the references the effect needs. <a class="u-link" href="{u("afx")}">CC AFX</a> takes the VFX shots flagged in PREVIS and builds the effects on your footage.</p>"""),
    ("workflow", "A practical workflow", f"""<ol>
<li><b>Lock the screenplay draft</b> you want to plan from.</li>
<li><b>Break it down</b> into scenes and elements, using AI or our <a class="u-link" href="{u("templates/script-breakdown-template")}">script breakdown sheet</a>.</li>
<li><b>Plan the shots</b> with a <a class="u-link" href="{u("templates/shot-list-template")}">shot list</a> and <a class="u-link" href="{u("templates/storyboard-template")}">storyboard</a>, and flag the VFX shots.</li>
<li><b>Schedule and budget</b> by scene, with the <a class="u-link" href="{u("templates/film-budget-template")}">film budget template</a>.</li>
<li><b>Generate or shoot.</b> Film what you can, and generate the shots that would cost too much to film.</li>
<li><b>Finish</b> with AI VFX, the edit, sound and colour.</li>
<li><b>Send daily call sheets</b> during the shoot with the <a class="u-link" href="{u("templates/call-sheet-template")}">call sheet template</a>.</li></ol>"""),
    ("limits", "What AI can't do (yet)", "<p>AI drafts quickly, but people still need to make the calls that define a film: performance, tone, pacing and what the story is about. Generated footage still needs a careful review for continuity, hands, text and fast motion. Use AI for the work it does well, and keep the director's review in every step.</p>"),
    ("faq", "Frequently asked questions", faq([
        ("Is AI filmmaking replacing film crews?", "No. AI speeds up planning and makes some shots possible on smaller budgets, but productions still need directors, actors, cinematographers, editors and crews to make the creative decisions."),
        ("What is AI pre-production?", "AI pre-production uses AI to turn a screenplay into planning documents: script breakdowns, shot lists, storyboards, schedules, budgets and call sheets."),
        ("Can AI make a realistic film scene?", "Yes, when it is generated from a clear shot plan with consistent character and location references, and reviewed take by take. Watch the CCLABS001 scene on the AIVS page for an example."),
        ("How do I start using AI in my film?", "Start in pre-production. A breakdown, shot list and storyboard from your script gives you a plan you can use whether you shoot, generate or combine both."),
        ("Do you work with filmmakers in Hyderabad and Bengaluru?", "Yes. CC Creative Labs works from Hyderabad and Bengaluru with Telugu, Hindi, Kannada and English productions, and with filmmakers anywhere online."),
    ])),
]) + cta("Try it on your script", "See your film", "before you shoot it.", btn(u("contact"), "Book a Film OS demo", primary=True) + btn(u("templates"), "Free templates"))

PAGES = [
    ("home","CC Creative Labs | AI Filmmaking OS, App &amp; Web Development",
     "AI pre-production, AI video and AI VFX software for filmmakers, plus app and web development, maintenance and career consultancy. Book a free demo.", HOME),
    ("film-os", "AI Filmmaking Software: Previs, AI Video &amp; VFX | CC Film OS",
     "CC Film OS turns a screenplay into storyboards, shot lists, schedules, AI-generated footage and VFX in one project. Built for directors and producers.", FILM_OS),
    ("previs", "AI Pre-Production Software | Storyboards &amp; Shot Lists",
     "13 AI pre-production services: script breakdown, storyboard generation, shot planning, budgets, call sheets, scheduling and continuity. See a sample book.", PREVIS),
    ("aivs", "AI Virtual Studio: Realistic AI Video for Films | CC AIVS",
     "Generate realistic film footage with AI from your shot plan, with the same cast, costumes and locations in every shot. Watch a 3-minute AI film.", AIVS),
    ("afx", "AI VFX for Filmmakers | Visual Effects with AI | CC AFX",
     "Create visual effects with AI: object physics, atmosphere, set extension and clean-up, planned in previs and matched to your footage.", AFX),
    ("saas", "App &amp; Web Development in Hyderabad &amp; Bengaluru | CC Labs",
     "App and website development company in Hyderabad and Bengaluru with end-to-end maintenance: design, build, launch, hosting, updates and support.", SAAS),
    ("projects", "Our Work: The Vivaha Stories &amp; Artist Now | CC Creative Labs",
     "Live products built and maintained by CC Creative Labs: The Vivaha Stories wedding photography site and the Artist Now creative marketplace.", PROJECTS),
    ("consultancy", "Resume Writing &amp; Job Applications in Hyderabad, Bengaluru",
     "Resume writing service in Hyderabad and Bengaluru: ATS-friendly resumes, up to 100 matching job applications a day, and interview preparation.", CONSULT),
    ("contact", "Contact CC Creative Labs | Film OS Demo, Apps, Job Help",
     "Book a Film OS demo, start an app or website project, or get job search help. Email support@cclabs.space.", CONTACT),
    ("privacy", "Privacy Policy | CC Creative Labs", "How CC Creative Labs collects, uses and protects personal information, and your rights.", PRIVACY),
    ("cookies", "Cookie Policy | CC Creative Labs", "The cookies and browser storage used on the CC Creative Labs website, and how to change your choice.", COOKIES),
    ("ai-filmmaking", "AI Filmmaking Guide: Pre-Production, AI Video &amp; VFX",
     "How filmmakers use AI for pre-production, realistic AI video and VFX, with a step-by-step workflow, free templates and examples from a real scene.", GUIDE),
    ("templates", "Free Film Templates: Call Sheet, Shot List &amp; More",
     "Free filmmaking templates: call sheet, shot list, storyboard, script breakdown and film budget, plus an ATS-friendly resume. Excel, PDF and Word.", TEMPLATES_HUB),
] + [("templates/" + t["slug"], t["title"], t["desc"], tpl_page(t)) for t in TEMPLATES]
SITEMAP_PRIORITY = {"home": "1.0", "film-os": "0.9", "previs": "0.9", "aivs": "0.9", "afx": "0.8", "saas": "0.8",
                    "consultancy": "0.8", "projects": "0.6", "contact": "0.6", "privacy": "0.2", "cookies": "0.2",
                    "ai-filmmaking": "0.8", "templates": "0.8", **{"templates/" + t["slug"]: "0.7" for t in TEMPLATES}}

NOT_FOUND = f"""
<section class="phero" style="min-height:70vh;display:grid;align-content:center">
  <div class="wrap">
    <span class="kicker fade-in">404 &nbsp;·&nbsp; Scene missing</span>
    <h1><span class="mask"><span style="--i:0">This page</span></span><span class="mask"><span class="serif" style="--i:1">didn't make the cut.</span></span></h1>
    <div class="btns fade-in" style="--i:2;margin-top:32px">{btn("/", "Back to home", primary=True)}{btn(u("contact"), "Contact us")}</div>
  </div>
</section>"""

if __name__ == "__main__":
    for key, title, desc, main in PAGES:
        html = page_html(key, title, desc, main)
        leftover = re.findall(r'(?:href|src)="(?!/|https?:|mailto:|#)[^"]+"', html)
        if leftover:
            raise SystemExit(f"{key}: relative paths left: {leftover[:5]}")
        out = ROOT / "index.html" if key == "home" else ROOT / key / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html, encoding="utf-8")
    (ROOT / "404.html").write_text(page_html("404", "Page not found · CC Creative Labs", "Page not found.", NOT_FOUND), encoding="utf-8")

    urls = "".join(
        f"<url><loc>{SITE}{u(k)}</loc><lastmod>{BUILD_DATE}</lastmod><priority>{SITEMAP_PRIORITY.get(k, '0.5')}</priority>"
        + (f"<image:image><image:loc>{SITE}/assets/og/{OG[k]}.jpg</image:loc></image:image>" if k in OG else "")
        + ("<video:video><video:thumbnail_loc>" + SITE + "/assets/aivs/film-poster.jpg</video:thumbnail_loc>"
           "<video:title>CCLABS001 — AI-generated film made with CC AIVS</video:title>"
           "<video:description>A supernatural ritual scene generated with the CC AIVS AI virtual studio from a PREVIS shot plan.</video:description>"
           f"<video:content_loc>{SITE}/assets/aivs/film-web.mp4</video:content_loc><video:duration>169</video:duration></video:video>" if k == "aivs" else "")
        + "</url>\n" for k, *_ in PAGES)
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1" xmlns:video="http://www.google.com/schemas/sitemap-video/1.1">\n'
        + urls + "</urlset>\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")

    llms = [f"# {ORG}", "", "> AI operating system for filmmakers (PREVIS AI pre-production, AIVS AI virtual studio, AFX AI visual effects), "
            "app and web development with end-to-end maintenance, and CC Consultancy career services.", "", "## Pages", ""]
    llms += [f"- [{_txt(t).split(' | ')[0]}]({SITE}{u(k)}): {_txt(d)}" for k, t, d, _ in PAGES if k not in ("privacy", "cookies")]
    llms += ["", "## PREVIS services", ""] + [f"- {_txt(t)}: {d}" for _, t, d in SERVICES]
    llms += ["", "## Contact", "", "- Email: support@cclabs.space", f"- Demo requests: {SITE}/contact/", ""]
    (ROOT / "llms.txt").write_text("\n".join(llms), encoding="utf-8")
    print("built", len(PAGES), "pages + 404, sitemap.xml, robots.txt, llms.txt")

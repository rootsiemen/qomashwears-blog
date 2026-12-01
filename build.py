#!/usr/bin/env python3
"""Build The Velvet Edit static site: index, article pages, about, privacy,
sitemap.xml, robots.txt — from template.html + articles.json + content/."""
import json, os

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://rootsiemen.github.io/qomashwears-blog"
tpl = open(os.path.join(ROOT, "template.html")).read()
articles = json.load(open(os.path.join(ROOT, "articles.json")))

def page(title, desc, canonical, body, ogtype="website"):
    html = (tpl.replace("{{TITLE}}", title).replace("{{DESCRIPTION}}", desc)
               .replace("{{CANONICAL}}", canonical).replace("{{OGTYPE}}", ogtype)
               .replace("{{BODY}}", body))
    return html

# article pages
for a in articles:
    frag = open(os.path.join(ROOT, "content", a["slug"] + ".html")).read()
    others = [o for o in articles if o["slug"] != a["slug"]]
    rel = "".join(f'<a href="{o["slug"]}.html">{o["title"]}</a>' for o in others)
    body = (f'<article class="post"><div class="cat">{a["category"]}</div>'
            f'<h1>{a["title"]}</h1>'
            f'<div class="meta">Qomash Wears · {a["date"]}</div>'
            f'{frag}</article>'
            f'<div class="related"><h2>Keep Reading</h2>{rel}</div>')
    out = page(a["title"], a["description"], f'{BASE}/{a["slug"]}.html', body, "article")
    open(os.path.join(ROOT, a["slug"] + ".html"), "w").write(out)
    print("page:", a["slug"])

# index
cards = ""
for a in articles:
    cards += (f'<div class="card" id="{a["anchor"]}"><div class="thumb" style="background:{a["gradient"]}">'
              f'<span>{a["title"]}</span></div><div class="body">'
              f'<div class="cat">{a["category"]}</div><h2><a href="{a["slug"]}.html">{a["title"]}</a></h2>'
              f'<p>{a["description"]}</p><a class="more" href="{a["slug"]}.html">Read the guide →</a></div></div>')
index_body = ('<section class="hero"><h1>Fashion &amp; beauty,<br><em>made simple.</em></h1>'
              '<p>Outfit ideas, beginner-friendly makeup and beauty hacks that actually work — '
              'written for real women, updated for the season.</p></section>'
              f'<div class="wrap"><div class="grid">{cards}</div></div>')
open(os.path.join(ROOT, "index.html"), "w").write(
    page("Fashion & Beauty Ideas for Real Women",
         "Qomash Wears — fall outfit ideas, date night looks, beginner makeup tutorials, beauty hacks and hairstyles for women over 40.",
         BASE + "/", index_body))
print("page: index")

about = ('<div class="page"><h1>About Qomash Wears</h1>'
         '<p>Qomash Wears is a clothing brand — and this is its fashion and beauty magazine for real women, with a special love for style after 40 and 50. '
         'We publish outfit ideas that are actually wearable, makeup tutorials a beginner can follow in one read, and beauty hacks we have tested instead of just reposted.</p>'
         '<p>No 40-step routines, no impossible standards. Just ideas that make getting dressed and getting ready the easiest part of your day.</p>'
         '<p>Some links on this site are affiliate links, which means we may earn a small commission if you buy through them — at no extra cost to you. It helps keep the magazine free.</p></div>')
open(os.path.join(ROOT, "about.html"), "w").write(
    page("About", "About Qomash Wears — a clothing brand's fashion and beauty magazine for real women.", BASE + "/about.html", about))
print("page: about")

privacy = ('<div class="page"><h1>Privacy Policy</h1>'
           '<p>Last updated: December 1, 2026.</p>'
           '<p>The Qomash Wears magazine is a static website. We do not operate user accounts and we do not collect names, emails or payment details through this site.</p>'
           '<h2 style="font-family:\'Playfair Display\',serif;margin:20px 0 8px">Analytics &amp; cookies</h2>'
           '<p>We may use privacy-respecting analytics to understand which articles readers enjoy. Advertising and affiliate partners (such as Amazon) may use cookies to measure referrals and show relevant ads, governed by their own privacy policies.</p>'
           '<h2 style="font-family:\'Playfair Display\',serif;margin:20px 0 8px">Affiliate links</h2>'
           '<p>Some outbound links are affiliate links. If you purchase through them we may earn a commission at no additional cost to you.</p>'
           '<h2 style="font-family:\'Playfair Display\',serif;margin:20px 0 8px">Contact</h2>'
           '<p>Questions about this policy can be sent via the About page.</p></div>')
open(os.path.join(ROOT, "privacy.html"), "w").write(
    page("Privacy Policy", "Privacy policy for Qomash Wears.", BASE + "/privacy.html", privacy))
print("page: privacy")

urls = ["/", "/about.html", "/privacy.html"] + [f'/{a["slug"]}.html' for a in articles]
sm = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
      + "".join(f"<url><loc>{BASE}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
open(os.path.join(ROOT, "sitemap.xml"), "w").write(sm)
open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
print("sitemap + robots done")

#!/usr/bin/env python3
"""Builds the blog for djbrooksrealestate.com from content/posts/*.html.

Run from the repo root:  python3 tools/build_blog.py
It regenerates: public/blog/*.html, public/blog/index.html, public/blog/feed.xml,
the blog URLs in public/sitemap.xml, and the "From the blog" block on public/index.html.
Standard library only. Exits with an error if any post file is malformed.
"""
import datetime, html, json, os, re, sys
from email.utils import format_datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POSTS_DIR = os.path.join(ROOT, "content", "posts")
PUB = os.path.join(ROOT, "public")
BASE = "https://djbrooksrealestate.com"
SITE_NAME = "DJ Brooks | Tampa Bay Realtor"

def esc(s): return html.escape(s, quote=True)

def nice_date(d): return f"{d.strftime('%B')} {d.day}, {d.year}"

# ------------------------------------------------------------------ load posts
def load_posts():
    posts, seen = [], set()
    for fn in sorted(os.listdir(POSTS_DIR)):
        if not fn.endswith(".html"): continue
        slug = fn[:-5]
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug):
            sys.exit(f"{fn}: file name must be lowercase-with-dashes")
        raw = open(os.path.join(POSTS_DIR, fn), encoding="utf-8").read()
        m = re.match(r"---\n(.*?)\n---\n(.*)\Z", raw, re.S)
        if not m: sys.exit(f"{fn}: missing front matter block (--- ... ---)")
        meta, body = {"sources": []}, m.group(2).strip()
        in_sources = False
        for line in m.group(1).split("\n"):
            if line.strip() == "sources:": in_sources = True; continue
            if in_sources and line.startswith("- "):
                t, sep, u = line[2:].partition(" :: ")
                if not sep or not re.match(r"https?://", u.strip()):
                    sys.exit(f"{fn}: bad source line (use '- Title :: https://url'): {line}")
                meta["sources"].append((t.strip(), u.strip())); continue
            in_sources = False
            k, sep, v = line.partition(":")
            if sep: meta[k.strip()] = v.strip()
        for k in ("title", "short", "description", "summary", "date", "minutes"):
            if not meta.get(k): sys.exit(f"{fn}: missing '{k}'")
        try: meta["date_obj"] = datetime.date.fromisoformat(meta["date"])
        except ValueError: sys.exit(f"{fn}: date must be YYYY-MM-DD")
        if int(meta["minutes"]) < 1: sys.exit(f"{fn}: bad minutes")
        if len(meta["sources"]) < 2: sys.exit(f"{fn}: need at least 2 sources")
        if len(body) < 1500: sys.exit(f"{fn}: body is too short to publish")
        for bad in ("<script", "TODO", "lorem ipsum", "[citation", "{{"):
            if bad.lower() in body.lower(): sys.exit(f"{fn}: body contains '{bad}'")
        if slug in seen: sys.exit(f"duplicate slug {slug}")
        seen.add(slug)
        meta.update(slug=slug, body=body)
        posts.append(meta)
    posts.sort(key=lambda p: (p["date_obj"], p["slug"]), reverse=True)
    return posts

# ------------------------------------------------------------------ templates
HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#14233b">
<meta property="og:type" content="{ogtype}">
<meta property="og:site_name" content="DJ Brooks | Tampa Bay Realtor">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://djbrooksrealestate.com/assets/og-image.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="alternate" type="application/rss+xml" title="DJ Brooks | Tampa Bay Realtor blog" href="/blog/feed.xml">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500..800&family=Instrument+Sans:wght@400..700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css">
{jsonld}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
<div class="wrap head">
<a class="brand" href="/index.html"><span class="brand-name">DJ Brooks</span><span class="brand-sub">Tampa Bay Realtor</span></a>
<button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
<nav class="nav" id="site-nav" aria-label="Main">
<a href="/buy.html">Buy</a><a href="/sell.html">Sell</a><a href="/invest.html">Invest</a>
<a href="/areas.html">Areas</a><a href="/blog/" aria-current="page">Blog</a><a href="/about.html">About</a><a href="/contact.html">Contact</a>
<a class="btn btn-sun btn-small" href="tel:+18058242641">Call or text</a>
</nav>
</div>
</header>
<main id="main">
"""

FOOT = """</main>
<footer class="site-footer">
<div class="wrap foot">
<div><strong>DJ Brooks | Tampa Bay Realtor</strong><br>Outfast Realty &amp; Investments<br><span data-license hidden></span></div>
<div>Call or text <a href="tel:+18058242641">805-824-2641</a><br><a href="mailto:dj@outfastrealty.com">dj@outfastrealty.com</a><br>Serving Tampa Bay, Florida</div>
<div><a href="/areas.html">Areas I serve</a><br><a href="/blog/">Blog</a><br><a href="/privacy.html">Privacy policy</a><br>Equal Housing Opportunity</div>
</div>
<div class="wrap fine">&copy; <span data-year></span> DJ Brooks. Real estate services are provided through Outfast Realty &amp; Investments.</div>
</footer>
<script src="/site-config.js"></script>
<script src="/site.js"></script>
</body>
</html>
"""

def card(p, prefix):
    cat = f'{esc(p["category"])} &middot; ' if p.get("category") else ""
    return (f'<a class="path" href="{prefix}{p["slug"]}.html"><span class="path-title">{esc(p["short"])}</span>'
            f'<p>{esc(p["summary"])}<br><span class="fine-note">{cat}{nice_date(p["date_obj"])} &middot; {p["minutes"]} min read</span></p>'
            f'<span class="path-go">Read</span></a>')

def render_post(p, posts):
    url = f"{BASE}/blog/{p['slug']}"
    ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"],
          "description": p["description"], "datePublished": p["date"], "dateModified": p.get("updated", p["date"]),
          "mainEntityOfPage": url, "image": f"{BASE}/assets/og-image.jpg",
          "author": {"@type": "Person", "name": "DJ Brooks", "url": f"{BASE}/about"},
          "publisher": {"@type": "Organization", "name": SITE_NAME, "url": BASE + "/"}}
    jl = '<script type="application/ld+json">\n' + json.dumps(ld, indent=1, ensure_ascii=False) + "\n</script>"
    head = HEAD.format(title=esc(p["title"] + " | DJ Brooks"), desc=esc(p["description"]), ogtype="article", url=url, jsonld=jl)
    srcs = "\n".join(f'<li><a href="{esc(u)}" rel="noopener" target="_blank">{esc(t)}</a></li>' for t, u in p["sources"])
    more = "\n".join(card(q, "/blog/") for q in [q for q in posts if q is not p][:2])
    cat = f' &middot; {esc(p["category"])}' if p.get("category") else ""
    upd = f' &middot; Updated {nice_date(datetime.date.fromisoformat(p["updated"]))}' if p.get("updated") else ""
    return head + f"""<section class="page-head">
<div class="wrap">
<p class="crumb"><a href="/blog/">Blog</a></p>
<h1 class="post-title">{esc(p["title"])}</h1>
<p class="post-meta">By DJ Brooks &middot; {nice_date(p["date_obj"])}{upd} &middot; {p["minutes"]} min read{cat}</p>
</div>
</section>
<article class="section">
<div class="wrap prose">
{p["body"]}
</div>
</article>
<section class="section section-mist">
<div class="wrap prose">
<h2>Sources</h2>
<p class="fine-note">Figures are as reported by these sources at the time of writing.</p>
<ul class="sources">
{srcs}
</ul>
</div>
</section>
<section class="section band">
<div class="wrap">
<h2>Questions about your own situation?</h2>
<p>Call or text me, or send a note. I'll give you a straight answer.</p>
<div class="cta-row"><a class="btn btn-sun" href="tel:+18058242641">Call or text 805-824-2641</a><a class="btn btn-line btn-on-dark" href="/contact.html">Send a message</a></div>
</div>
</section>
<section class="section">
<div class="wrap">
<h2>Keep reading</h2>
<div class="paths paths-blog">
{more}
</div>
</div>
</section>
""" + FOOT

def render_index(posts):
    url = f"{BASE}/blog/"
    ld = {"@context": "https://schema.org", "@type": "Blog", "name": SITE_NAME + " Blog", "url": url,
          "author": {"@type": "Person", "name": "DJ Brooks"},
          "blogPost": [{"@type": "BlogPosting", "headline": p["title"], "url": f"{BASE}/blog/{p['slug']}",
                        "datePublished": p["date"]} for p in posts]}
    jl = '<script type="application/ld+json">\n' + json.dumps(ld, indent=1, ensure_ascii=False) + "\n</script>"
    head = HEAD.format(title="Tampa Bay Real Estate Blog | DJ Brooks | Tampa Bay Realtor",
        desc="Plain-English articles on the Tampa Bay housing market, hurricanes and insurance, buying, selling, and investing, from DJ Brooks.",
        ogtype="website", url=url, jsonld=jl)
    items = "\n".join(card(p, "/blog/") for p in posts)
    return head + f"""<section class="page-head">
<div class="wrap">
<h1>The blog</h1>
<p class="lead">Plain-English takes on the Tampa Bay market, what's driving it, and what it means for buying, selling, and investing.</p>
</div>
</section>
<section class="section">
<div class="wrap">
<div class="paths paths-blog">
{items}
</div>
</div>
</section>
<section class="section section-mist">
<div class="wrap">
<h2>Have a topic you want covered?</h2>
<p>Tell me what you're wondering about and I'll write it up. <a href="/contact.html">Send me a note</a>.</p>
</div>
</section>
""" + FOOT

def render_feed(posts):
    items = ""
    for p in posts[:20]:
        dt = datetime.datetime.combine(p["date_obj"], datetime.time(12, 0), tzinfo=datetime.timezone.utc)
        items += (f"<item><title>{esc(p['title'])}</title><link>{BASE}/blog/{p['slug']}</link>"
                  f"<guid>{BASE}/blog/{p['slug']}</guid><pubDate>{format_datetime(dt)}</pubDate>"
                  f"<description>{esc(p['summary'])}</description></item>\n")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel>'
            f"<title>{esc(SITE_NAME)} Blog</title><link>{BASE}/blog/</link>"
            "<description>Plain-English Tampa Bay real estate articles from DJ Brooks.</description>\n"
            + items + "</channel></rss>\n")

def update_sitemap(posts):
    path = os.path.join(PUB, "sitemap.xml")
    s = open(path, encoding="utf-8").read()
    lines = [l for l in s.split("\n") if "/blog" not in l and l.strip()]
    lines = [l for l in lines if "</urlset>" not in l]
    lines.append(f"<url><loc>{BASE}/blog/</loc><lastmod>{posts[0]['date']}</lastmod></url>")
    for p in posts:
        lines.append(f"<url><loc>{BASE}/blog/{p['slug']}</loc><lastmod>{p.get('updated', p['date'])}</lastmod></url>")
    lines.append("</urlset>")
    open(path, "w", encoding="utf-8").write("\n".join(lines) + "\n")

def update_home(posts):
    path = os.path.join(PUB, "index.html")
    s = open(path, encoding="utf-8").read()
    block = ("<!-- LATEST-POSTS-START -->\n<section class=\"section section-mist\">\n<div class=\"wrap\">\n"
             "<div class=\"section-head\"><h2>From the blog</h2></div>\n<div class=\"paths paths-blog\">\n"
             + "\n".join(card(p, "blog/") for p in posts[:3])
             + "\n</div>\n<p style=\"margin-top:2rem\"><a href=\"blog/\">See all articles</a></p>\n</div>\n</section>\n<!-- LATEST-POSTS-END -->")
    if "<!-- LATEST-POSTS-START -->" in s:
        s = re.sub(r"<!-- LATEST-POSTS-START -->.*?<!-- LATEST-POSTS-END -->", lambda m: block, s, flags=re.S)
    else:
        marker = '<section class="section section-mist" id="reviews-section" hidden>'
        if marker not in s: sys.exit("index.html: cannot find where to put the blog block")
        s = s.replace(marker, block + "\n\n" + marker, 1)
    open(path, "w", encoding="utf-8").write(s)

def main():
    posts = load_posts()
    if not posts: sys.exit("no posts found")
    bdir = os.path.join(PUB, "blog")
    os.makedirs(bdir, exist_ok=True)
    keep = {"index.html", "feed.xml"} | {p["slug"] + ".html" for p in posts}
    for fn in os.listdir(bdir):
        if fn not in keep: os.remove(os.path.join(bdir, fn))
    for p in posts:
        open(os.path.join(bdir, p["slug"] + ".html"), "w", encoding="utf-8").write(render_post(p, posts))
    open(os.path.join(bdir, "index.html"), "w", encoding="utf-8").write(render_index(posts))
    open(os.path.join(bdir, "feed.xml"), "w", encoding="utf-8").write(render_feed(posts))
    update_sitemap(posts)
    update_home(posts)
    print(f"built {len(posts)} posts; newest: {posts[0]['slug']} ({posts[0]['date']})")

if __name__ == "__main__":
    main()

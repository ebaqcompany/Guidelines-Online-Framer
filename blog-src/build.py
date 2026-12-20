"""Build the blog: posts/*.html sources -> guidelines.online/blog/<slug>.html, index.html, sitemap.xml.
Source format: front matter between --- lines (key: value), body HTML, optional ===FAQ=== with Q:/A: lines, ===RELATED=== slugs.
Shortcodes in body: [fig name | caption], [cta], [cta title | text]. h2s get ids and a table of contents automatically."""
import html, json, os, re, sys
from datetime import date
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SITE = os.path.join(ROOT, "guidelines.online")
BLOG = os.path.join(SITE, "blog")
IMG = os.path.join(BLOG, "images")
BASE = "https://www.guidelines.online"
APP = "https://app.guidelines.online/"
MODIFIED = "2026-12-13"
AUTHOR = {"@type": "Person", "name": "Arek Dvornechuck", "url": "https://www.ebaqdesign.com/"}

sys.path.insert(0, HERE)
from illustrations import ALL

SHOT_ALT = {
    "shot-savory-overview": "The Savory brand guide on guidelines.online, showing the overview and primary logo",
    "shot-savory-colors": "Savory color palette with HEX, RGB, CMYK and HSL values and copy buttons",
    "shot-savory-type": "Savory typography section with headline, quote, eyebrow and body fonts",
    "shot-savory-donts": "Savory logo don'ts: stretched, recolored and rotated logo examples crossed out",
    "shot-savory-merch": "Savory brand applied to a coffee cup and a tote bag",
    "shot-savory-social": "Savory brand applied to social media posts",
    "shot-nextdim-overview": "Next Dimension brand guide overview on guidelines.online",
    "shot-nextdim-colors": "Next Dimension color palette with values in four color modes",
    "shot-nextdim-apps": "Next Dimension brand applications on a laptop, stationery, a billboard and binders",
    "shot-nextdim-donts": "Next Dimension logo don'ts",
    "shot-ventur-logos": "Ventur wordmark in four color versions: purple on cream, cream on purple, white on black and black on white",
    "shot-ventur-apps": "Ventur brand applied to Instagram stories and a travel booking website",
    "shot-landing": "The guidelines.online homepage: drop a logo package and get brand guidelines",
    "shot-savory-md": "Savory DESIGN.md file: brand guidelines as Markdown for AI tools",
    "shot-wingnut-logos": "Wingnut logo versions in full color and inverted",
    "shot-wingnut-colors": "Wingnut color palette: navy, cream, orange, teal and stone",
    "shot-wingnut-brochure": "Wingnut brand applied to a brochure",
    "shot-mcp-docs": "The guidelines.online MCP docs page with setup steps for Claude, ChatGPT and Cursor",
}

def img_meta(name):
    p = os.path.join(IMG, name + ".webp")
    w, h = Image.open(p).size
    if name in SHOT_ALT:
        alt = SHOT_ALT[name]
    else:
        alt = ALL[name]()[1]
    return w, h, alt

def esc(s):
    return html.escape(s, quote=True)

def slugify(t):
    t = re.sub(r"<[^>]+>", "", t).lower()
    t = re.sub(r"[^a-z0-9\s-]", "", t)
    return re.sub(r"[\s-]+", "-", t).strip("-")[:60]

def parse(path):
    raw = open(path, encoding="utf-8").read()
    _, fm, rest = raw.split("---", 2)
    meta = {}
    for line in fm.strip().splitlines():
        k, v = line.split(":", 1)
        meta[k.strip()] = v.strip()
    related = []
    if "===RELATED===" in rest:
        rest, rel = rest.split("===RELATED===", 1)
        related = rel.split()
    faq = []
    if "===FAQ===" in rest:
        rest, f = rest.split("===FAQ===", 1)
        q = None
        for line in f.strip().splitlines():
            line = line.strip()
            if line.startswith("Q:"):
                q = line[2:].strip()
            elif line.startswith("A:") and q:
                faq.append((q, line[2:].strip())); q = None
    meta["body"] = rest.strip()
    meta["faq"] = faq
    meta["related"] = related
    meta["slug"] = os.path.basename(path)[:-5]
    return meta

def fig(m):
    name, _, cap = m.group(1).partition("|")
    name = name.strip(); cap = cap.strip()
    w, h, alt = img_meta(name)
    cap_html = f"<figcaption>{cap}</figcaption>" if cap else ""
    return (f'<figure class="post-figure"><img src="/blog/images/{name}.webp" alt="{esc(alt)}" '
            f'width="{w}" height="{h}" loading="lazy" decoding="async">{cap_html}</figure>')

def cta(m):
    inner = (m.group(1) or "").strip()
    if inner:
        t, _, p = inner.partition("|")
    else:
        t, p = "Turn your logo into brand guidelines", "Drop your logo package and get a one-page brand guide with colors, fonts, logo rules and a live link to share. Free."
    return (f'<div class="cta-box"><h3>{t.strip()}</h3><p>{p.strip()}</p>'
            f'<a href="{APP}" class="cta-button" target="_blank" rel="noopener">Create your brand guide</a></div>')

def render_body(body):
    toc = []
    def h2(m):
        attrs, text = m.group(1), m.group(2)
        hid = slugify(text)
        toc.append((hid, re.sub(r"<[^>]+>", "", text)))
        return f'<h2 id="{hid}">{text}</h2>'
    body = re.sub(r"<h2([^>]*)>(.*?)</h2>", h2, body)
    body = re.sub(r"\[fig ([^\]]+)\]", fig, body)
    body = re.sub(r"\[cta(?: ([^\]]+))?\]", cta, body)
    return body, toc

def words(s):
    return len(re.sub(r"<[^>]+>", " ", s).split())

def fmt_date(d):
    y, m, dd = map(int, d.split("-"))
    return date(y, m, dd).strftime("%B %-d, %Y")

POST_CSS = open(os.path.join(HERE, "post_styles.html"), encoding="utf-8").read()
EXTRA_CSS = """
    <style>
        .navbar-logo { flex-shrink: 0; }
        .navbar-logo img { width: 200px; height: 51px; flex-shrink: 0; }
        .post-cover { margin: 0 0 40px; border-radius: 16px; overflow: hidden; border: 1px solid #e6e6e6; }
        .post-cover img { display: block; width: 100%; height: auto; }
        .post-byline { color: rgba(30, 30, 30, 0.6); font-size: 0.95rem; margin-top: 16px; }
        .post-byline a { color: rgba(30, 30, 30, 0.8); }
        .post-figure { margin: 32px 0 36px; }
        .post-figure img { display: block; width: 100%; height: auto; border-radius: 14px; border: 1px solid #e6e6e6; background: #f6f6f4; }
        .post-figure figcaption { font-size: 0.9rem; color: rgba(30, 30, 30, 0.6); margin-top: 10px; line-height: 1.5; }
        .article-content table { width: 100%; border-collapse: collapse; margin: 24px 0 32px; font-size: 1rem; }
        .article-content th, .article-content td { text-align: left; padding: 12px 14px; border-bottom: 1px solid #e6e6e6; vertical-align: top; line-height: 1.5; }
        .article-content th { font-weight: 600; background: #f9f9f9; }
        .table-wrap { overflow-x: auto; }
        .callout { background: #f3fbfe; border: 1px solid #cdeffb; border-radius: 12px; padding: 20px 24px; margin: 28px 0; }
        .callout p:last-child { margin-bottom: 0; }
        .key-takeaways { background: #f9f9f9; border: 1px solid #e6e6e6; border-radius: 12px; padding: 24px 28px; margin: 0 0 32px; }
        .key-takeaways h4 { font-size: 0.875rem; font-weight: 600; text-transform: uppercase; letter-spacing: 0.05em; color: rgba(30, 30, 30, 0.6); margin-bottom: 12px; }
        .key-takeaways ul { margin: 0 !important; }
        .key-takeaways li { margin-bottom: 8px !important; }
        .faq { margin-top: 8px; }
        .faq details { border-bottom: 1px solid #e6e6e6; padding: 18px 0; }
        .faq summary { cursor: pointer; font-size: 1.15rem; font-weight: 500; list-style: none; display: flex; justify-content: space-between; gap: 16px; }
        .faq summary::-webkit-details-marker { display: none; }
        .faq summary::after { content: "+"; color: rgb(0, 175, 236); font-size: 1.4rem; line-height: 1; }
        .faq details[open] summary::after { content: "\\2212"; }
        .faq details p { margin: 12px 0 0; }
        .related { max-width: 900px; margin: 0 auto 20px; padding: 0 0; }
        .related h2 { font-size: 1.75rem; font-weight: 500; letter-spacing: -0.02em; margin: 0 0 20px; }
        .related-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; }
        .related-card { background: white; border: 1px solid #e6e6e6; border-radius: 16px; overflow: hidden; color: #1e1e1e; transition: transform 0.2s, box-shadow 0.2s; display: block; }
        .related-card:hover { transform: translateY(-3px); box-shadow: 0 10px 30px rgba(0,0,0,0.08); text-decoration: none; }
        .related-card img { display: block; width: 100%; aspect-ratio: 1200/630; object-fit: cover; border-bottom: 1px solid #e6e6e6; }
        .related-card span { display: block; padding: 16px 18px 20px; font-weight: 500; line-height: 1.35; }
        @media (max-width: 900px) { .related { margin: 0 20px 20px; } .related-grid { grid-template-columns: 1fr; } .article-content p, .article-content li { font-size: 1.05rem; } .article-content h2 { font-size: 1.6rem; } }
    </style>"""

NAV = """    <div class="navbar-wrapper">
        <nav class="navbar">
            <a href="/" class="navbar-logo"><img src="/framerusercontent.com/images/CLSoe4YF8B6FgXmFjLcXJPxNSf0.svg" alt="Guidelines.online" width="200" height="51"></a>
            <div class="navbar-links">
                <a href="/#about">About</a>
                <a href="/blog/">Blog</a>
                <a href="/#pricing">Pricing</a>
                <a href="/#showcase">Showcase</a>
            </div>
            <a href="https://app.guidelines.online/" class="navbar-cta" target="_blank" rel="noopener">Launch App</a>
        </nav>
    </div>"""

FOOTER = """        <footer class="footer">
            <a href="/" class="footer-logo"><img src="/framerusercontent.com/images/WBq3XHiwxHBndfcmO3vpZRHf1k.svg" alt="Guidelines Online"></a>
            <div class="footer-links">
                <a href="/terms">Terms of Use</a>
                <a href="/privacy">Privacy Policy</a>
                <a href="https://www.guidelines.online/mcp/docs">MCP Docs</a>
            </div>
            <p class="footer-copyright">&copy;2025 Copyright Guidelines.Online</p>
        </footer>"""

HEAD_COMMON = """    <link href="/framerusercontent.com/images/INI000emkqVqonNDvwgcop2Bpo8.png" rel="icon" media="(prefers-color-scheme: light)">
    <link href="/framerusercontent.com/images/oGOv7nq5cWV1H2aseI86HV5bTrc.png" rel="icon" media="(prefers-color-scheme: dark)">
    <link rel="apple-touch-icon" href="/framerusercontent.com/images/VXRHtzKgZ0aJz9utqmH6xSRG17I.png">"""

def build_post(p, posts):
    slug = p["slug"]
    url = f"{BASE}/blog/{slug}"
    cover = f"{BASE}/blog/images/{slug}-cover.jpg"
    body, toc = render_body(p["body"])
    faq_html = ""
    if p["faq"]:
        toc.append(("faq", "FAQ"))
        items = "".join(f"<details><summary>{esc(q)}</summary><p>{a}</p></details>" for q, a in p["faq"])
        faq_html = f'<h2 id="faq">Frequently asked questions</h2><div class="faq">{items}</div>'
    n = words(body) + words(faq_html)
    minutes = max(3, round(n / 230))
    toc_html = "".join(f'<li><a href="#{i}">{esc(t)}</a></li>' for i, t in toc)
    takeaways = ""
    if p.get("takeaways"):
        lis = "".join(f"<li>{t.strip()}</li>" for t in p["takeaways"].split(" || "))
        takeaways = f'<div class="key-takeaways"><h4>Key takeaways</h4><ul>{lis}</ul></div>'
    article_ld = {
        "@context": "https://schema.org", "@type": "BlogPosting",
        "headline": p["title"], "description": p["description"],
        "image": [cover], "url": url, "mainEntityOfPage": url,
        "datePublished": p["published"] + "T00:00:00Z", "dateModified": MODIFIED + "T00:00:00Z",
        "author": AUTHOR, "wordCount": n,
        "publisher": {"@type": "Organization", "name": "Guidelines.online", "url": BASE,
                       "logo": {"@type": "ImageObject", "url": BASE + "/framerusercontent.com/images/CLSoe4YF8B6FgXmFjLcXJPxNSf0.svg"}},
    }
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": BASE + "/blog/"},
        {"@type": "ListItem", "position": 3, "name": p["crumb"], "item": url}]}
    ld = [article_ld, crumbs]
    if p["faq"]:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in p["faq"]]})
    ld_html = "\n".join(f'    <script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    rel = ""
    if p["related"]:
        cards = "".join(f'<a class="related-card" href="/blog/{r}"><img src="/blog/images/{r}-cover.webp" alt="" width="1200" height="630" loading="lazy"><span>{esc(posts[r]["title"])}</span></a>' for r in p["related"][:3])
        rel = f'    <section class="related" aria-label="Related articles"><h2>Keep reading</h2><div class="related-grid">{cards}</div></section>'
    t = esc(p["seo_title"]); d = esc(p["description"])
    return f"""<!doctype html>
<html lang="en" dir="ltr">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{t}</title>
    <meta name="description" content="{d}">
    <meta name="author" content="Arek Dvornechuck">
    <meta name="robots" content="index, follow, max-image-preview:large">
{HEAD_COMMON}
    <meta property="og:type" content="article">
    <meta property="og:title" content="{esc(p['title'])}">
    <meta property="og:description" content="{d}">
    <meta property="og:url" content="{url}">
    <meta property="og:site_name" content="Guidelines.online">
    <meta property="og:image" content="{cover}">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta property="article:published_time" content="{p['published']}T00:00:00Z">
    <meta property="article:modified_time" content="{MODIFIED}T00:00:00Z">
    <meta property="article:section" content="{esc(p['category'])}">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{esc(p['title'])}">
    <meta name="twitter:description" content="{d}">
    <meta name="twitter:image" content="{cover}">
    <link rel="canonical" href="{url}">
    <link rel="preload" as="image" href="/blog/images/{slug}-cover.webp" fetchpriority="high">
{ld_html}
{POST_CSS}{EXTRA_CSS}
    <link rel="stylesheet" href="/js/analytics-consent.css">
    <script defer src="/js/analytics-consent.js" data-public-page="/blog/{slug}"></script>
</head>
<body>
{NAV}

    <div class="page-content">
    <article class="article-container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
            <a href="/">Home</a>
            <span class="breadcrumb-separator">/</span>
            <a href="/blog/">Blog</a>
            <span class="breadcrumb-separator">/</span>
            <span>{esc(p['crumb'])}</span>
        </nav>

        <header class="article-header">
            <div class="article-meta">
                <span class="article-category">{esc(p['category'])}</span>
                <time class="article-date" datetime="{MODIFIED}">Updated {fmt_date(MODIFIED)}</time>
                <span class="article-reading-time">{minutes} min read</span>
            </div>
            <h1 class="article-title">{esc(p['title'])}</h1>
            <p class="article-excerpt">{p['excerpt']}</p>
            <p class="post-byline">By <a href="https://www.ebaqdesign.com/" target="_blank" rel="noopener">Arek Dvornechuck</a>, brand designer and founder of Guidelines.online</p>
        </header>

        <figure class="post-cover"><img src="/blog/images/{slug}-cover.webp" alt="{esc(p['title'])}" width="1200" height="630" fetchpriority="high"></figure>

        <div class="article-content">
            {takeaways}
            <nav class="toc" aria-label="Table of contents">
                <h4>In this article</h4>
                <ul>{toc_html}</ul>
            </nav>

{body}

{faq_html}
        </div>
    </article>

{rel}

{FOOTER}
    </div>
</body>
</html>
"""

ARROW = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M12 5l7 7-7 7"/></svg>'

def build_index(order, posts):
    css = open(os.path.join(HERE, "index_styles.html"), encoding="utf-8").read()
    cards = []
    for s in order:
        p = posts[s]
        cards.append(f"""                <article class="blog-card">
                    <a href="/blog/{s}">
                        <div class="blog-card-image"><img src="/blog/images/{s}-cover.webp" alt="{esc(p['title'])}" width="1200" height="630" loading="lazy"></div>
                        <div class="blog-card-content">
                            <div class="blog-card-meta">
                                <span class="blog-card-category">{esc(p['category'])}</span>
                                <span>Updated {fmt_date(MODIFIED)}</span>
                            </div>
                            <h2>{esc(p['title'])}</h2>
                            <p>{esc(p['description'])}</p>
                            <span class="blog-card-link">Read article {ARROW}</span>
                        </div>
                    </a>
                </article>""")
    ld = {"@context": "https://schema.org", "@type": "Blog", "name": "Guidelines.online Blog",
          "description": "Practical guides on brand guidelines, brand kits, style guides and visual identity.",
          "url": BASE + "/blog/",
          "publisher": {"@type": "Organization", "name": "Guidelines.online", "url": BASE},
          "blogPost": [{"@type": "BlogPosting", "headline": posts[s]["title"], "description": posts[s]["description"],
                        "url": f"{BASE}/blog/{s}", "image": f"{BASE}/blog/images/{s}-cover.jpg",
                        "datePublished": posts[s]["published"], "dateModified": MODIFIED,
                        "author": AUTHOR} for s in order]}
    desc = "Practical guides on brand guidelines, brand kits, style guides and visual identity, with templates, examples and step-by-step instructions."
    return f"""<!doctype html>
<html lang="en" dir="ltr">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Brand Guidelines Blog | Guidelines.online</title>
    <meta name="description" content="{desc}">
{HEAD_COMMON}
    <meta property="og:type" content="website">
    <meta property="og:title" content="Brand Guidelines Blog | Guidelines.online">
    <meta property="og:description" content="{desc}">
    <meta property="og:url" content="{BASE}/blog/">
    <meta property="og:site_name" content="Guidelines.online">
    <meta property="og:image" content="{BASE}/blog/images/brand-guidelines-cover.jpg">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="Brand Guidelines Blog | Guidelines.online">
    <meta name="twitter:description" content="{desc}">
    <meta name="twitter:image" content="{BASE}/blog/images/brand-guidelines-cover.jpg">
    <link rel="canonical" href="{BASE}/blog/">
    <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
{css}
    <link rel="stylesheet" href="/js/analytics-consent.css">
    <script defer src="/js/analytics-consent.js" data-public-page="/blog/"></script>
    <style>.blog-card a {{ color: inherit; display: block; }} .blog-card a:hover {{ text-decoration: none; }} .blog-card-image {{ background: #fff; border-bottom: 1px solid #e6e6e6; }} @media (max-width: 900px) {{ .blog-grid {{ grid-template-columns: 1fr; }} }}</style>
</head>
<body>
{NAV}

    <div class="page-content">
        <section class="hero">
            <h1>Blog</h1>
            <p>Practical guides on brand guidelines, brand kits and visual identity, with templates, examples and step-by-step instructions.</p>
        </section>

        <main class="main">
            <div class="blog-grid">
{chr(10).join(cards)}
            </div>
        </main>

{FOOTER}
    </div>
</body>
</html>
"""

def build_sitemap(order, posts):
    path = os.path.join(SITE, "sitemap.xml")
    sm = open(path, encoding="utf-8").read()
    head = sm.split("<!-- Blog -->")[0]
    urls = [f"""    <url>
        <loc>{BASE}/blog/</loc>
        <lastmod>{MODIFIED}</lastmod>
        <changefreq>weekly</changefreq>
        <priority>0.9</priority>
    </url>"""]
    for s in order:
        urls.append(f"""    <url>
        <loc>{BASE}/blog/{s}</loc>
        <lastmod>{MODIFIED}</lastmod>
        <changefreq>monthly</changefreq>
        <priority>{'0.9' if s == 'brand-guidelines' else '0.8'}</priority>
    </url>""")
    open(path, "w", encoding="utf-8").write(head + "<!-- Blog -->\n" + "\n".join(urls) + "\n</urlset>\n")

ORDER = ["brand-guidelines", "what-are-brand-guidelines", "how-to-create-brand-guidelines", "brand-guidelines-template",
         "brand-guidelines-examples", "brand-identity-guidelines", "brand-style-guide", "brand-kit", "brand-book",
         "brand-assets", "brand-consistency", "style-guide-generator", "brand-guide-creator", "branding-glossary"]

if __name__ == "__main__":
    posts = {}
    for s in ORDER:
        f = os.path.join(HERE, "posts", s + ".html")
        if os.path.exists(f):
            posts[s] = parse(f)
    for s, p in posts.items():
        out = build_post(p, posts)
        open(os.path.join(BLOG, s + ".html"), "w", encoding="utf-8").write(out)
        print(s, words(p["body"]), "words")
    if len(posts) == len(ORDER):
        open(os.path.join(BLOG, "index.html"), "w", encoding="utf-8").write(build_index(ORDER, posts))
        build_sitemap(ORDER, posts)
        print("index + sitemap")

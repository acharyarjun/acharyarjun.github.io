#!/usr/bin/env python3
"""Build the static jaundice blog. Run from the repository root or this folder."""

from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = Path(__file__).resolve().parent
OUT = ROOT / "blog"
SITE = "https://acharyarjun.github.io/kaligandaki-jadibuti/"

CATEGORIES = {
    "basics": ("कमलपित्त बुझ्ने", "Understanding jaundice"),
    "causes": ("कारण", "Causes"),
    "newborn": ("नवजात शिशु", "Newborns"),
    "pregnancy": ("गर्भावस्था", "Pregnancy"),
    "water": ("पानी र सरसफाइ", "Water and hygiene"),
    "vaccine": ("खोप र रोकथाम", "Vaccines and prevention"),
    "tests": ("जाँच", "Tests"),
    "recovery": ("आराम र खानपान", "Rest and recovery"),
    "myths": ("भ्रम", "Myths"),
    "traditional": ("परम्परागत हेरचाह", "Traditional care"),
    "places": ("ठाउँ र परिवार", "Places and families"),
}


def words(text: str) -> int:
    return len(re.findall(r"\S+", text))


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def load_articles() -> list[dict]:
    articles = []
    for path in sorted(SRC.glob("articles_*.json")):
        articles.extend(json.loads(path.read_text(encoding="utf-8")))
    slugs = [a["slug"] for a in articles]
    if len(slugs) != len(set(slugs)):
        raise SystemExit("Duplicate slugs")
    return articles


def reading_minutes(article: dict) -> int:
    count = max(words(article["body_ne"]), words(article["body_en"]))
    return max(3, round(count / 180))


def render_body(text: str) -> str:
    blocks = []
    for raw in text.strip().split("\n\n"):
        chunk = raw.strip()
        if not chunk:
            continue
        if chunk.startswith("## "):
            blocks.append(f"<h2>{esc(chunk[3:])}</h2>")
        elif chunk.startswith("- "):
            items = "".join(f"<li>{esc(line[2:].strip())}</li>" for line in chunk.splitlines() if line.startswith("- "))
            blocks.append(f"<ul>{items}</ul>")
        else:
            blocks.append(f"<p>{esc(chunk)}</p>")
    return "\n".join(blocks)


def page_shell(title_ne, title_en, desc_ne, desc_en, canonical, body, extra_head="", scripts="", depth=1, og_type="website") -> str:
    root = "../" * depth
    blog = "./" if depth == 1 else "../"
    home = root
    blog_current = ' aria-current="page"' if depth == 1 else ""
    return f"""<!DOCTYPE html>
<html lang="ne" data-title-ne="{esc(title_ne)}" data-title-en="{esc(title_en)}" data-desc-ne="{esc(desc_ne)}" data-desc-en="{esc(desc_en)}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title_ne)}</title>
  <meta name="description" content="{esc(desc_ne)}">
  <meta name="theme-color" content="#1e4330">
  <meta name="robots" content="index, follow">
  <link rel="canonical" href="{esc(canonical)}">
  <link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
  <link rel="icon" href="{root}favicon-32.png" type="image/png" sizes="32x32">
  <link rel="apple-touch-icon" href="{root}apple-touch-icon.png">
  <link rel="preload" href="{root}fonts/NotoSansDevanagari-Regular.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="{root}fonts/SourceSans3-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="{root}styles.css">
  <link rel="stylesheet" href="{blog}blog.css">
  <meta property="og:type" content="{og_type}">
  <meta property="og:locale" content="ne_NP">
  <meta property="og:url" content="{esc(canonical)}">
  <meta property="og:title" content="{esc(title_ne)}">
  <meta property="og:description" content="{esc(desc_ne)}">
  <meta property="og:image" content="{SITE}og.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(title_ne)}">
  <meta name="twitter:description" content="{esc(desc_ne)}">
  <meta name="twitter:image" content="{SITE}og.jpg">
  {extra_head}
</head>
<body>
  <a class="skip" href="#main"><span class="ne" lang="ne">मुख्य सामग्रीमा जानुहोस्</span><span class="en" lang="en">Skip to content</span></a>
  <header class="site-header">
    <div class="wrap header-inner">
      <a class="brand" href="{home}">
        <img class="brand-logo" src="{root}logo.svg" width="248" height="46" alt="KALIGANDAKI JADIBUTI">
      </a>
      <div class="header-actions">
        <a class="blog-tab is-active" href="{blog}"{blog_current}>
          <span class="ne" lang="ne">ब्लग</span>
          <span class="en" lang="en">Blog</span>
        </a>
        <button class="lang-toggle" type="button" id="lang-toggle">
          <span class="ne" lang="en">English</span>
          <span class="en" lang="ne">नेपाली</span>
        </button>
      </div>
    </div>
  </header>
  {body}
  <footer class="site-footer">
    <div class="wrap">
      <p class="footer-name"><span class="ne" lang="ne">कालिगण्डकी जडिबुटी संकलन उद्योग</span><span class="en" lang="en">Kaligandaki Jadibuti Sankalan Udyog</span></p>
      <p><a href="{root}guide.html"><span class="ne" lang="ne">औषधि सेवन विधि</span><span class="en" lang="en">Medicine guide</span></a> · <a href="{blog}"><span class="ne" lang="ne">ब्लग</span><span class="en" lang="en">Blog</span></a></p>
      <p><span class="ne" lang="ne">यो ब्लग सामान्य जानकारी हो। यसले चिकित्सकको ठाउँ लिँदैन।</span><span class="en" lang="en">This blog is general information. It does not replace a doctor.</span></p>
    </div>
  </footer>
  <script src="{root}config.js"></script>
  <script src="{root}app.js"></script>
  {scripts}
</body>
</html>
"""


def article_shell(article, related, sources) -> str:
    slug = article["slug"]
    canonical = f"{SITE}blog/{slug}/"
    minutes = reading_minutes(article)
    cat_ne, cat_en = CATEGORIES[article["category"]]
    faq_ne = article["faq"]
    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": item["q_ne"],
                "acceptedAnswer": {"@type": "Answer", "text": item["a_ne"]},
            }
            for item in faq_ne
        ],
    }
    article_ld = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": article["title_ne"],
        "inLanguage": ["ne", "en"],
        "datePublished": "2026-12-31",
        "dateModified": "2026-12-31",
        "author": {"@type": "Organization", "name": "Kaligandaki Jadibuti Sankalan Udyog"},
        "publisher": {"@type": "Organization", "name": "Kaligandaki Jadibuti Sankalan Udyog"},
        "mainEntityOfPage": canonical,
        "image": f"{SITE}og.jpg",
        "description": article["summary_ne"],
    }
    related_html = "".join(
        f'<li><a href="../{item["slug"]}/"><span class="ne" lang="ne">{esc(item["title_ne"])}</span><span class="en" lang="en">{esc(item["title_en"])}</span></a></li>'
        for item in related
    )
    source_html = "".join(
        f'<li><a href="{esc(sources[key]["url"])}" rel="noopener noreferrer" target="_blank">{esc(sources[key]["label"])}</a></li>'
        for key in article["sources"]
    )
    faq_html_ne = "".join(f"<h3>{esc(item['q_ne'])}</h3><p>{esc(item['a_ne'])}</p>" for item in article["faq"])
    faq_html_en = "".join(f"<h3>{esc(item['q_en'])}</h3><p>{esc(item['a_en'])}</p>" for item in article["faq"])
    body = f"""
  <main class="wrap article-body" id="main">
    <nav class="breadcrumb" aria-label="Breadcrumb">
      <ol>
        <li><a href="../../"><span class="ne" lang="ne">गृह</span><span class="en" lang="en">Home</span></a></li>
        <li><a href="../"><span class="ne" lang="ne">ब्लग</span><span class="en" lang="en">Blog</span></a></li>
        <li><span class="ne" lang="ne">{esc(article["title_ne"])}</span><span class="en" lang="en">{esc(article["title_en"])}</span></li>
      </ol>
    </nav>
    <p class="meta"><span class="ne" lang="ne">{esc(cat_ne)} · {minutes} मिनेट पढाइ</span><span class="en" lang="en">{esc(cat_en)} · {minutes} min read</span></p>
    <h1><span class="ne" lang="ne">{esc(article["title_ne"])}</span><span class="en" lang="en">{esc(article["title_en"])}</span></h1>
    <p class="lead"><span class="ne" lang="ne">{esc(article["summary_ne"])}</span><span class="en" lang="en">{esc(article["summary_en"])}</span></p>
    <div class="ne" lang="ne">{render_body(article["body_ne"])}</div>
    <div class="en" lang="en">{render_body(article["body_en"])}</div>
    <section class="faq-block">
      <h2><span class="ne" lang="ne">छोटा प्रश्न</span><span class="en" lang="en">Short questions</span></h2>
      <div class="ne" lang="ne">{faq_html_ne}</div>
      <div class="en" lang="en">{faq_html_en}</div>
    </section>
    <aside class="doctor-box">
      <h2><span class="ne" lang="ne">चिकित्सकलाई देखाउनुहोस्</span><span class="en" lang="en">See a doctor</span></h2>
      <p><span class="ne" lang="ne">आँखा वा छाला पहेँलो देखिए चिकित्सककहाँ जानुहोस्। धेरै ज्वरो, अन्योल, निद्रा लाग्ने, रगत बान्ता, कालो दिसा, पेटको कडा दुखाइ, गर्भावस्था, वा नवजात शिशुमा पहेँलोपन भए तुरुन्त अस्पताल जानुहोस्। यो लेख निदान होइन।</span><span class="en" lang="en">If the eyes or skin look yellow, see a doctor. Go to hospital immediately for very high fever, confusion, unusual sleepiness, vomiting blood, black stool, severe belly pain, pregnancy, or jaundice in a newborn. This article is not a diagnosis.</span></p>
    </aside>
    <aside class="family-note">
      <p><span class="ne" lang="ne">केही परिवार कमलपित्तबारे कुरा गर्न कालिगण्डकी जडिबुटीलाई पनि सम्पर्क गर्छन्। <a href="../../guide.html">औषधि सेवन विधि</a> पढ्न सकिन्छ। यसले चिकित्सकको सल्लाहको ठाउँ लिँदैन।</span><span class="en" lang="en">Some families also contact Kaligandaki Jadibuti to talk about jaundice. You can read the <a href="../../guide.html">medicine guide</a>. It does not replace a doctor's advice.</span></p>
    </aside>
    <section class="source-block">
      <h2><span class="ne" lang="ne">स्रोत</span><span class="en" lang="en">Sources</span></h2>
      <ul>{source_html}</ul>
    </section>
    <section class="related">
      <h2><span class="ne" lang="ne">सम्बन्धित लेख</span><span class="en" lang="en">Related articles</span></h2>
      <ul>{related_html}</ul>
    </section>
  </main>
"""
    extra = (
        f'<script type="application/ld+json">{json.dumps(article_ld, ensure_ascii=False)}</script>'
        f'<script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>'
    )
    return page_shell(
        article["title_ne"] + " | कालिगण्डकी जडिबुटी",
        article["title_en"] + " | Kaligandaki Jadibuti",
        article["summary_ne"],
        article["summary_en"],
        canonical,
        body,
        extra_head=extra,
        depth=2,
        og_type="article",
    )


def index_page(articles: list[dict]) -> str:
    options = ['<option value="all">सबै / All</option>']
    buttons = ['<button type="button" data-category="all" aria-pressed="true"><span class="ne" lang="ne">सबै</span><span class="en" lang="en">All</span></button>']
    for key, (ne, en) in CATEGORIES.items():
        options.append(f'<option value="{key}">{esc(ne)} / {esc(en)}</option>')
        buttons.append(
            f'<button type="button" data-category="{key}" aria-pressed="false"><span class="ne" lang="ne">{esc(ne)}</span><span class="en" lang="en">{esc(en)}</span></button>'
        )
    cards = []
    for article in articles:
        minutes = reading_minutes(article)
        cat_ne, cat_en = CATEGORIES[article["category"]]
        search_ne = " ".join([article["title_ne"], article["summary_ne"], cat_ne])
        search_en = " ".join([article["title_en"], article["summary_en"], cat_en])
        cards.append(
            f'''<li>
        <a class="article-card" data-article data-cat="{article["category"]}" data-search-ne="{esc(search_ne)}" data-search-en="{esc(search_en)}" href="{article["slug"]}/">
          <p class="meta"><span class="ne" lang="ne">{esc(cat_ne)} · {minutes} मिनेट</span><span class="en" lang="en">{esc(cat_en)} · {minutes} min</span></p>
          <h2><span class="ne" lang="ne">{esc(article["title_ne"])}</span><span class="en" lang="en">{esc(article["title_en"])}</span></h2>
          <p><span class="ne" lang="ne">{esc(article["summary_ne"])}</span><span class="en" lang="en">{esc(article["summary_en"])}</span></p>
        </a>
      </li>'''
        )
    body = f"""
  <main class="wrap" id="main">
    <nav class="breadcrumb" aria-label="Breadcrumb">
      <ol>
        <li><a href="../"><span class="ne" lang="ne">गृह</span><span class="en" lang="en">Home</span></a></li>
        <li><span class="ne" lang="ne">ब्लग</span><span class="en" lang="en">Blog</span></li>
      </ol>
    </nav>
    <section class="blog-hero">
      <h1><span class="ne" lang="ne">कमलपित्त जानकारी</span><span class="en" lang="en">Jaundice knowledge</span></h1>
      <p><span class="ne" lang="ne">नेपाली परिवारका लागि सरल लेख। यो जानकारी हो, निदान होइन। पहेँलो आँखा देखिए चिकित्सककहाँ जानुहोस्।</span><span class="en" lang="en">Plain articles for Nepali families. This is information, not a diagnosis. If the eyes look yellow, see a doctor.</span></p>
      <div class="blog-tools">
        <label><span class="ne" lang="ne">खोज्नुहोस्</span><span class="en" lang="en">Search</span>
          <input class="blog-search" id="blog-search" type="search" autocomplete="off">
        </label>
        <label><span class="ne" lang="ne">विषय</span><span class="en" lang="en">Topic</span>
          <select id="blog-category">{''.join(options)}</select>
        </label>
      </div>
      <div class="category-row" aria-label="Categories">{''.join(buttons)}</div>
      <p class="meta" id="blog-count"></p>
      <p id="blog-empty" hidden><span class="ne" lang="ne">कुनै लेख भेटिएन।</span><span class="en" lang="en">No articles matched.</span></p>
    </section>
    <ul class="article-list">
      {''.join(cards)}
    </ul>
  </main>
"""
    return page_shell(
        "कमलपित्त जानकारी | कालिगण्डकी जडिबुटी",
        "Jaundice knowledge | Kaligandaki Jadibuti",
        "नेपालका परिवारका लागि कमलपित्तबारे सरल लेख। यो जानकारी हो, निदान होइन।",
        "Plain jaundice articles for families in Nepal.",
        SITE + "blog/",
        body,
        scripts='<script src="blog.js"></script>',
        depth=1,
    )


def write_sitemap(articles: list[dict]) -> None:
    urls = [
        (SITE, "1.0"),
        (SITE + "guide.html", "0.8"),
        (SITE + "blog/", "0.9"),
    ]
    urls.extend((f"{SITE}blog/{a['slug']}/", "0.7") for a in articles)
    parts = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc, priority in urls:
        parts.append("  <url>")
        parts.append(f"    <loc>{loc}</loc>")
        parts.append("    <changefreq>monthly</changefreq>")
        parts.append(f"    <priority>{priority}</priority>")
        parts.append("  </url>")
    parts.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(parts) + "\n", encoding="utf-8")


def main() -> None:
    sources = json.loads((SRC / "sources.json").read_text(encoding="utf-8"))
    articles = load_articles()
    if len(articles) < 100:
        raise SystemExit(f"Need at least 100 articles, found {len(articles)}")
    for article in articles:
        for key in article["sources"]:
            if key not in sources:
                raise SystemExit(f"Unknown source {key} in {article['slug']}")
        if not 2 <= len(article["sources"]) <= 5:
            raise SystemExit(f"{article['slug']} needs 2-5 sources")
        for lang in ("ne", "en"):
            count = words(article[f"body_{lang}"])
            if count < 500 or count > 1000:
                raise SystemExit(f"{article['slug']} {lang} has {count} words")
    OUT.mkdir(exist_ok=True)
    (OUT / "index.html").write_text(index_page(articles), encoding="utf-8")
    by_cat = {}
    for article in articles:
        by_cat.setdefault(article["category"], []).append(article)
    for article in articles:
        related = [item for item in by_cat[article["category"]] if item["slug"] != article["slug"]][:3]
        if len(related) < 3:
            related += [item for item in articles if item["slug"] != article["slug"] and item not in related][: 3 - len(related)]
        folder = OUT / article["slug"]
        folder.mkdir(exist_ok=True)
        (folder / "index.html").write_text(article_shell(article, related, sources), encoding="utf-8")
    write_sitemap(articles)
    print(f"Built {len(articles)} articles")


if __name__ == "__main__":
    main()

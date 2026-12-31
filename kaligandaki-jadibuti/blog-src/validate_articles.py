#!/usr/bin/env python3
"""Check article JSON before the static blog is built."""

from __future__ import annotations

import json
import re
from pathlib import Path

SRC = Path(__file__).resolve().parent
SOURCES = json.loads((SRC / "sources.json").read_text(encoding="utf-8"))

BANNED = [
    "guarantee",
    "ग्यारेन्टी",
    "पक्का निको",
    "हाम्रो औषधिले निको",
    "family remedy cures",
    "jadibuti cures",
]


def words(text: str) -> int:
    return len(re.findall(r"\S+", text))


def main() -> None:
    articles = []
    for path in sorted(SRC.glob("articles_*.json")):
        articles.extend(json.loads(path.read_text(encoding="utf-8")))
    print(f"articles: {len(articles)}")
    slugs = [a["slug"] for a in articles]
    if len(slugs) != len(set(slugs)):
        raise SystemExit("duplicate slugs")
    problems = []
    for article in articles:
        for lang in ("ne", "en"):
            count = words(article.get(f"body_{lang}", ""))
            if count < 500 or count > 1000:
                problems.append(f"{article['slug']} {lang} words={count}")
        sources = article.get("sources") or []
        if not 2 <= len(sources) <= 5:
            problems.append(f"{article['slug']} sources={len(sources)}")
        for key in sources:
            if key not in SOURCES:
                problems.append(f"{article['slug']} unknown source {key}")
        if len(article.get("faq") or []) != 3:
            problems.append(f"{article['slug']} faq count")
        blob = " ".join(
            [
                article.get("body_ne", ""),
                article.get("body_en", ""),
                article.get("summary_ne", ""),
                article.get("summary_en", ""),
            ]
        ).lower()
        for phrase in BANNED:
            if phrase.lower() in blob:
                problems.append(f"{article['slug']} banned phrase: {phrase}")
    if problems:
        print("\n".join(problems[:80]))
        raise SystemExit(f"{len(problems)} problems")
    print("ok")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Flag numbers in articles that do not appear in the fact pack."""

from __future__ import annotations

import json
import re
from pathlib import Path

SRC = Path(__file__).resolve().parent
FACT = (SRC / "FACT_PACK.md").read_text(encoding="utf-8")
DEVANAGARI = str.maketrans("०१२३४५६७८९", "0123456789")
ALLOWED = set(re.findall(r"\d+(?:[.,]\d+)?", FACT))
# Ordinary non-statistical numbers used in plain guidance.
ALLOWED.update({
    "1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "12", "24", "38",
})


def normalize(text: str) -> str:
    return text.translate(DEVANAGARI).replace(",", "")


def main() -> None:
    articles = []
    for path in sorted(SRC.glob("articles_*.json")):
        articles.extend(json.loads(path.read_text(encoding="utf-8")))
    flagged = []
    allowed = {normalize(item) for item in ALLOWED}
    for article in articles:
        blob = " ".join([article["body_ne"], article["body_en"], article["summary_ne"], article["summary_en"]])
        for item in article["faq"]:
            blob += " " + " ".join(item.values())
        blob = normalize(blob)
        for num in re.findall(r"\d+(?:\.\d+)?", blob):
            if num not in allowed:
                flagged.append(f"{article['slug']}: {num}")
    print(f"articles {len(articles)}")
    if flagged:
        print("\n".join(sorted(set(flagged))[:120]))
        raise SystemExit(f"{len(set(flagged))} unfamiliar numbers")
    print("numbers ok")


if __name__ == "__main__":
    main()

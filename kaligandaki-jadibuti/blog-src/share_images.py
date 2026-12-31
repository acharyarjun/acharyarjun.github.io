#!/usr/bin/env python3
"""Draw 1200x630 share cards for the jaundice blog."""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

WIDTH = 1200
HEIGHT = 630
GREEN = (30, 67, 48)
GREEN_MID = (45, 90, 56)
CREAM = (247, 241, 227)
GOLD = (196, 161, 90)
INK = (28, 42, 32)
LEAF = (143, 196, 106)
HILL = (111, 154, 78)
HILL_DARK = (61, 109, 70)
RIVER = (126, 176, 196)
SUN = (212, 168, 74)

FONT_NE = "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf"
FONT_NE_REG = "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf"
FONT_EN = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
FONT_EN_REG = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"


def _font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size)


def _wrap(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont, max_width: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        trial = word if not current else f"{current} {word}"
        if draw.textlength(trial, font=font) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines or [text]


def _fit_title(draw: ImageDraw.ImageDraw, text: str, max_width: int, max_lines: int = 4) -> tuple[ImageFont.FreeTypeFont, list[str]]:
    for size in (52, 46, 40, 36, 32):
        font = _font(FONT_NE, size)
        lines = _wrap(draw, text, font, max_width)
        if len(lines) <= max_lines:
            return font, lines
    font = _font(FONT_NE, 32)
    return font, _wrap(draw, text, font, max_width)[:max_lines]


def _logo(draw: ImageDraw.ImageDraw, x: int, y: int) -> None:
    draw.ellipse((x, y, x + 72, y + 72), fill=GREEN_MID)
    draw.polygon([(x + 36, y + 56), (x + 58, y + 22), (x + 40, y + 34)], fill=LEAF)
    draw.polygon([(x + 36, y + 56), (x + 16, y + 26), (x + 34, y + 36)], fill=CREAM)
    draw.line((x + 36, y + 56, x + 36, y + 28), fill=CREAM, width=3)


def _landscape(draw: ImageDraw.ImageDraw) -> None:
    draw.rounded_rectangle((760, 150, 1120, 470), radius=28, fill=CREAM)
    draw.ellipse((1048, 178, 1096, 226), fill=SUN)
    draw.polygon([(780, 340), (860, 250), (940, 330), (1020, 240), (1100, 330), (1100, 390), (780, 390)], fill=HILL)
    draw.polygon([(780, 390), (880, 320), (980, 385), (1100, 310), (1100, 430), (780, 430)], fill=HILL_DARK)
    draw.polygon([(780, 430), (860, 400), (960, 445), (1100, 395), (1100, 470), (780, 470)], fill=RIVER)


def draw_card(path: Path, title_ne: str, kicker_ne: str) -> None:
    image = Image.new("RGB", (WIDTH, HEIGHT), GREEN)
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 0, 18, HEIGHT), fill=GOLD)
    _logo(draw, 64, 48)
    draw.text((156, 52), "KALIGANDAKI", font=_font(FONT_EN, 28), fill=CREAM)
    draw.text((156, 86), "JADIBUTI", font=_font(FONT_EN, 28), fill=CREAM)
    draw.text((64, 150), "कालिगण्डकी जडिबुटी संकलन उद्योग", font=_font(FONT_NE_REG, 26), fill=GOLD)
    draw.text((64, 196), kicker_ne, font=_font(FONT_NE, 28), fill=LEAF)

    title_font, lines = _fit_title(draw, title_ne, 640)
    y = 270
    line_gap = title_font.size + 14
    for line in lines:
        draw.text((64, y), line, font=title_font, fill=CREAM)
        y += line_gap

    draw.text((64, 560), "Dhodeni, Baglung", font=_font(FONT_EN_REG, 24), fill=CREAM)
    _landscape(draw)
    path.parent.mkdir(parents=True, exist_ok=True)
    image.save(path, "JPEG", quality=86, optimize=True)


def write_share_images(out_dir: Path, articles: list[dict], categories: dict) -> None:
    share_dir = out_dir / "share"
    share_dir.mkdir(parents=True, exist_ok=True)
    draw_card(share_dir / "index.jpg", "कमलपित्त जानकारी", "नेपाली परिवारका लागि सरल लेख")
    for article in articles:
        kicker = categories[article["category"]][0]
        draw_card(share_dir / f"{article['slug']}.jpg", article["title_ne"], kicker)

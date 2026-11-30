#!/usr/bin/env python3
"""Render the front page of THE WORLD TODAY for Sunday, 29 November 2026.

Draws a one-page newspaper (1024x1024 PNG) summarising the day's five
biggest world stories, then saves it as assets/entry.png next to this repo.
Layout: stories start at y=204, each row 140 px tall with an 8 px gap.
Headlines are always one line; summaries are wrapped to at most two lines.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 48
CONTENT_W = W - 2 * MARGIN  # 928

PAPER = (248, 244, 236)      # warm newsprint
INK = (26, 26, 26)           # near-black
RED = (166, 30, 30)          # kicker / rule red
NAVY = (31, 58, 95)          # number-circle navy
GREY = (110, 104, 92)        # footer grey
RULE = (180, 172, 156)       # hairline grey

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
SERIF = FONT_DIR / "DejaVuSerif-Bold.ttf"
SERIF_BOOK = FONT_DIR / "DejaVuSerif.ttf"
SANS = FONT_DIR / "DejaVuSans.ttf"
SANS_BOLD = FONT_DIR / "DejaVuSans-Bold.ttf"

ROW_TOP = 204
ROW_H = 140
GAP = 8

STORIES = [
    {
        "kicker": "TAIWAN  ·  ELECTIONS",
        "headline": "Taiwan votes: DPP doubles wins, nuclear returns",
        "summary": (
            "Voters back scrapping the \u2018nuclear-free homeland\u2019 policy, "
            "62% to 38%, as the ruling DPP takes 10 of 22 mayoral races."
        ),
    },
    {
        "kicker": "UKRAINE  ·  WAR",
        "headline": "Ukraine hits Russian oil and chemical plants",
        "summary": (
            "Overnight drones strike petrochemical plants in Tolyatti and "
            "Nizhnekamsk; Russia answers with 162 drones of its own."
        ),
    },
    {
        "kicker": "MYANMAR  ·  CONFLICT",
        "headline": "Myanmar airstrikes kill 30 at wedding, market",
        "summary": (
            "A wedding venue in Moe Bye is bombed, killing 21 including five "
            "children; nine more die in a strike on a market in Mrauk-U."
        ),
    },
    {
        "kicker": "LABOUR  ·  WORLD",
        "headline": "Amazon workers strike in 20+ countries",
        "summary": (
            "\u2018Make Amazon Pay\u2019 walkouts hit warehouses from Germany to "
            "India over pay and conditions on the Black Friday weekend."
        ),
    },
    {
        "kicker": "GAZA  ·  CEASEFIRE",
        "headline": "Two killed in Gaza as ceasefire strains",
        "summary": (
            "Israeli fire kills two in Gaza on Sunday; deaths since the "
            "October 2025 truce began reach 1,723, health officials say."
        ),
    },
]


def font(path: Path, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(path), size)


def fit_headline(draw: ImageDraw.ImageDraw, text: str, max_w: int) -> ImageFont.FreeTypeFont:
    """Largest bold size (30 down to 22) that keeps the headline on one line."""
    for size in range(30, 21, -1):
        f = font(SANS_BOLD, size)
        if draw.textlength(text, font=f) <= max_w:
            return f
    return font(SANS_BOLD, 22)


def wrap_summary(draw: ImageDraw.ImageDraw, text: str, f: ImageFont.FreeTypeFont,
                 max_w: int) -> list[str]:
    """Word-wrap to at most two lines; truncate the second with an ellipsis."""
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        trial = f"{current} {word}".strip()
        if draw.textlength(trial, font=f) <= max_w:
            current = trial
        else:
            lines.append(current)
            current = word
            if len(lines) == 2:
                break
    if len(lines) < 2 and current:
        lines.append(current)
    if len(lines) == 2 and (len(lines) < 2 or current not in lines):
        # If words remain beyond the second line, ellipsize it.
        rest = text[len(" ".join(lines)):]
        if rest.strip():
            while lines[1] and draw.textlength(lines[1] + "\u2026", font=f) > max_w:
                lines[1] = lines[1].rsplit(" ", 1)[0]
            lines[1] += "\u2026"
    return lines[:2]


def draw_masthead(draw: ImageDraw.ImageDraw) -> None:
    title = font(SERIF, 64)
    draw.text((W // 2, 44), "THE WORLD TODAY", font=title, fill=INK, anchor="ma")
    date_font = font(SANS_BOLD, 26)
    draw.text((W // 2, 128), "SUNDAY  \u00b7  29 NOVEMBER 2026",
              font=date_font, fill=RED, anchor="ma")
    draw.line([(MARGIN, 172), (W - MARGIN, 172)], fill=INK, width=3)
    draw.line([(MARGIN, 178), (W - MARGIN, 178)], fill=INK, width=1)


def draw_story(draw: ImageDraw.ImageDraw, story: dict, index: int) -> None:
    top = ROW_TOP + index * (ROW_H + GAP)
    # Number badge: navy circle with a white numeral.
    cx, cy, r = MARGIN + 28, top + 34, 28
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=NAVY)
    num_font = font(SERIF, 30)
    draw.text((cx, cy - 1), str(index + 1), font=num_font, fill=(255, 255, 255),
              anchor="mm")
    x = MARGIN + 76
    text_w = W - MARGIN - x  # 848
    # Kicker in red small caps.
    kicker_font = font(SANS_BOLD, 19)
    draw.text((x, top + 2), story["kicker"], font=kicker_font, fill=RED)
    # Headline: one line, bold, auto-shrunk to fit.
    head_font = fit_headline(draw, story["headline"], text_w)
    draw.text((x, top + 30), story["headline"], font=head_font, fill=INK)
    # Summary: at most two lines.
    sum_font = font(SANS, 21)
    lines = wrap_summary(draw, story["summary"], sum_font, text_w)
    y = top + 72
    for line in lines:
        draw.text((x, y), line, font=sum_font, fill=INK)
        y += 28
    # Hairline divider under the row (except after the last story).
    if index < len(STORIES) - 1:
        draw.line([(MARGIN, top + ROW_H + GAP // 2),
                   (W - MARGIN, top + ROW_H + GAP // 2)], fill=RULE, width=1)


def draw_footer(draw: ImageDraw.ImageDraw) -> None:
    draw.line([(MARGIN, 952), (W - MARGIN, 952)], fill=INK, width=2)
    footer_font = font(SANS, 19)
    draw.text(
        (W // 2, 964),
        "THE WORLD TODAY  \u00b7  SUNDAY, 29 NOVEMBER 2026  \u00b7  "
        "FIVE STORIES FROM AROUND THE GLOBE",
        font=footer_font, fill=GREY, anchor="ma",
    )


def main() -> None:
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    draw_masthead(draw)
    for i, story in enumerate(STORIES):
        draw_story(draw, story, i)
    draw_footer(draw)
    out = Path(__file__).resolve().parent.parent / "assets" / "entry.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, format="PNG", optimize=True)
    print(f"Wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()

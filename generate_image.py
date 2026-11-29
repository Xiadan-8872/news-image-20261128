#!/usr/bin/env python3
"""Draw the 28 November 2026 world-news summary image (1024x1024 PNG).

Newspaper front-page style: a masthead naming the day, one lead story,
four more stories across regions and fields, and a short "also" strip.
Every fact was checked against news reported on 28 November 2026
(AP / Reuters / The Hindu / Anadolu / 360LiveNews recaps of the day).
The output is deterministic: same text and fonts, same bytes.
Run: python3 generate_image.py  -> writes entry.png beside this file.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 247, 240)
INK = (26, 26, 26)
NAVY = (20, 33, 61)
RED = (185, 28, 28)
GRAY = (90, 90, 90)
RULE = (201, 194, 180)
STRIP = (238, 234, 226)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)
REG = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, f, max_w):
    """Greedy word wrap of text to fit max_w pixels with font f."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, f, x, y, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=f, fill=fill)
        y += leading
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead: the day, unmistakable ----
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.rectangle([0, 148, W, 152], fill=(198, 160, 60))
    date = "SATURDAY 28 NOVEMBER 2026"
    f_date = BOLD(50)
    d.text(((W - d.textlength(date, font=f_date)) / 2, 26), date,
           font=f_date, fill=(255, 255, 255))
    sub = "T H E   W O R L D   I N   O N E   D A Y"
    f_sub = REG(24)
    d.text(((W - d.textlength(sub, font=f_sub)) / 2, 96), sub,
           font=f_sub, fill=(210, 214, 224))

    # ---- lead story: Ukraine ----
    x, y = 48, 176
    tag = "UKRAINE  —  TOP STORY"
    d.text((x, y), tag, font=BOLD(22), fill=RED)
    y += 34
    head = "Record drone duel over Moscow and Kyiv"
    y = draw_lines(d, wrap(d, head, BOLD(42), W - 2 * x),
                   BOLD(42), x, y, INK, 50)
    y += 6
    body = ("Russia claims a record 1,246 Ukrainian drones downed overnight; "
            "Ukraine says it stopped 141 of 162 Russian drones — and offered "
            "a Black Sea ceasefire to let grain ships sail.")
    y = draw_lines(d, wrap(d, body, REG(26), W - 2 * x),
                   REG(26), x, y, (51, 51, 51), 34)
    y += 14
    d.line([48, y, W - 48, y], fill=RULE, width=2)

    # ---- 2x2 grid of four more stories ----
    stories = [
        ("GAZA",
         "Two MSF medics killed in Gaza strike",
         "Israeli strikes killed two Médecins Sans Frontières staff outside "
         "a Gaza City clinic and six at Nasser Hospital."),
        ("TAIWAN",
         "Taiwan votes as China sends warplanes",
         "Local elections and a nuclear-power referendum went ahead as China "
         "sent 33 warplanes and 8 warships around Taiwan."),
        ("AFGHANISTAN",
         "Blast by Afghan school kills 7 pupils",
         "A blast at a mining-explosives depot beside a middle school in "
         "Kunar killed seven students and injured about 90."),
        ("UNITED STATES",
         "Storm cuts power to 400,000 in US",
         "A severe Thanksgiving storm left more than 400,000 customers without "
         "power; Pennsylvania was worst hit."),
    ]
    gx, gy = 48, y + 22
    cw, ch = 452, 210
    for i, (tag, head, body) in enumerate(stories):
        cx = gx + (i % 2) * (cw + 32)
        cy = gy + (i // 2) * (ch + 18)
        d.text((cx, cy), tag, font=BOLD(20), fill=RED)
        hy = draw_lines(d, wrap(d, head, BOLD(29), cw),
                        BOLD(29), cx, cy + 30, INK, 36)
        draw_lines(d, wrap(d, body, REG(21), cw),
                   REG(21), cx, hy + 4, (51, 51, 51), 28)
        if i % 2 == 0:
            d.line([cx + cw + 16, cy + 4, cx + cw + 16, cy + ch - 8],
                   fill=RULE, width=1)

    # ---- also strip ----
    sy = gy + 2 * ch + 18 + 8
    d.rectangle([0, sy, W, sy + 88], fill=STRIP)
    d.line([0, sy, W, sy], fill=RULE, width=2)
    d.text((48, sy + 10), "ALSO", font=BOLD(22), fill=RED)
    also1 = "Germany passes a record €556bn budget  ·  Victoria elects conservatives in a landslide"
    also2 = "Spain votes in a snap election on Sunday  ·  Wall Street rallies as markets shrug off tariffs"
    d.text((48, sy + 38), also1, font=REG(21), fill=(51, 51, 51))
    d.text((48, sy + 62), also2, font=REG(21), fill=(51, 51, 51))

    # ---- footer: name the day again ----
    foot = "28 November 2026  ·  World news in one image"
    f_foot = REG(18)
    d.text(((W - d.textlength(foot, font=f_foot)) / 2, sy + 96), foot,
           font=f_foot, fill=GRAY)

    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()

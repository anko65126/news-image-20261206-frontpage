#!/usr/bin/env python3
"""Front page of The Daily Globe for Sunday 6 December 2026.

Renders one 1024x1024 newspaper front page with PIL: a masthead, a
lead story with a globe mark, four short stories in a two-by-two grid,
and a dark band along the bottom. The picture is fully deterministic;
running this script twice writes identical bytes.
"""
import os

from PIL import Image, ImageDraw, ImageFont

PAGE_W, PAGE_H = 1024, 1024
BG = (248, 244, 233)
FG = (22, 22, 22)
ACCENT = (150, 30, 30)
NAVY = (24, 38, 64)
NAVY_TEXT = (244, 242, 230)
GREY = (90, 86, 76)
MARGIN = 46

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def load(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def fit_lines(draw, text, face, max_w):
    """Split text into lines that fit max_w pixels, word by word."""
    out, current = [], ""
    for word in text.split():
        trial = f"{current} {word}".strip()
        if draw.textlength(trial, font=face) <= max_w:
            current = trial
        else:
            out.append(current)
            current = word
    if current:
        out.append(current)
    return out


def globe_mark(draw, cx, cy, radius):
    draw.ellipse((cx - radius, cy - radius, cx + radius, cy + radius),
                 outline=FG, width=3)
    for frac in (1 / 3, 2 / 3):
        draw.ellipse((cx - radius * frac, cy - radius,
                      cx + radius * frac, cy + radius),
                     outline=FG, width=2)
    draw.ellipse((cx - radius, cy - radius / 3, cx + radius,
                  cy + radius / 3), outline=FG, width=2)
    draw.line((cx, cy - radius, cx, cy + radius), fill=FG, width=2)
    draw.line((cx - radius - 12, cy + radius + 8,
               cx + radius + 12, cy - radius - 8), fill=FG, width=3)


def masthead(draw):
    title = load("DejaVuSerif-Bold.ttf", 80)
    draw.text((PAGE_W // 2, 70), "THE DAILY GLOBE", font=title,
              fill=FG, anchor="mm")
    draw.line((MARGIN, 126, PAGE_W - MARGIN, 126), fill=FG, width=3)
    dateline = load("DejaVuSans-Bold.ttf", 24)
    draw.text((PAGE_W // 2, 150), "SUNDAY, 6 DECEMBER 2026",
              font=dateline, fill=FG, anchor="mm")
    tagline = load("DejaVuSans.ttf", 19)
    draw.text((PAGE_W // 2, 180), "ONE DAY'S WORLD NEWS IN ONE IMAGE",
              font=tagline, fill=GREY, anchor="mm")
    draw.line((MARGIN, 200, PAGE_W - MARGIN, 200), fill=FG, width=5)
    draw.line((MARGIN, 208, PAGE_W - MARGIN, 208), fill=FG, width=2)


def lead_story(draw):
    y = 230
    kick = load("DejaVuSans-Bold.ttf", 21)
    draw.text((MARGIN, y), "STRAIT OF HORMUZ  \u00b7  JET DOWN",
              font=kick, fill=ACCENT)
    y += 32
    headline = load("DejaVuSerif-Bold.ttf", 42)
    head = ("F-16 goes down over Hormuz; "
            "drone boat helps save pilot")
    for line in fit_lines(draw, head, headline, 640):
        draw.text((MARGIN, y), line, font=headline, fill=FG)
        y += 50
    body = load("DejaVuSerif.ttf", 21)
    text = ("A fighter jet went down over the Strait of Hormuz and "
            "its pilot was rescued with help from a drone boat, "
            "officials said, in the day's most widely reported story.")
    y += 6
    for line in fit_lines(draw, text, body, 620):
        draw.text((MARGIN, y), line, font=body, fill=FG)
        y += 28
    globe_mark(draw, 852, 360, 80)
    caption = load("DejaVuSans.ttf", 16)
    draw.text((852, 466), "The strait, the world's", font=caption,
              fill=GREY, anchor="mm")
    draw.text((852, 488), "busiest oil shipping lane", font=caption,
              fill=GREY, anchor="mm")
    draw.line((MARGIN, 528, PAGE_W - MARGIN, 528), fill=FG, width=2)


GRID = [
    ("MISSILE OVER RIYADH", "Coalition downs Houthi missile",
     "A Saudi-led coalition said it shot down a missile bound "
     "for Riyadh, as the Houthis threatened further strikes."),
    ("TUNNEL FIRE IN CHINA", "26 killed in expressway blaze",
     "A blaze in an expressway tunnel in eastern China killed "
     "26 people, the world's deadliest road tunnel fire."),
    ("FORT HOOD EXECUTION", "Hasan executed by firing squad",
     "Former Army Major Nidal Hasan was executed by firing "
     "squad at Fort Hood, where he fatally shot 13 people."),
    ("GAZA FLOODING", "Floods raise health risks in tents",
     "Flooding in Gaza raised health risks for families living "
     "in tents, aid agencies warned, as winter rains set in."),
]


def story_grid(draw):
    kick = load("DejaVuSans-Bold.ttf", 17)
    head = load("DejaVuSerif-Bold.ttf", 25)
    body = load("DejaVuSerif.ttf", 18)
    span = (PAGE_W - 2 * MARGIN - 28) // 2
    rows = (556, 706)
    cols = (MARGIN, MARGIN + span + 28)
    for index, (tag, title, text) in enumerate(GRID):
        x = cols[index % 2]
        y = rows[index // 2]
        draw.text((x, y), tag, font=kick, fill=ACCENT)
        y += 25
        for line in fit_lines(draw, title, head, span):
            draw.text((x, y), line, font=head, fill=FG)
            y += 30
        y += 4
        for line in fit_lines(draw, text, body, span):
            draw.text((x, y), line, font=body, fill=FG)
            y += 24
    draw.line((MARGIN, 872, PAGE_W - MARGIN, 872), fill=FG, width=2)


def bottom_band(draw):
    draw.rectangle((MARGIN, 890, PAGE_W - MARGIN, 960), fill=NAVY)
    band = load("DejaVuSans-Bold.ttf", 24)
    draw.text((PAGE_W // 2, 914),
              "600,000 RUSSIAN TROOPS KILLED, SAYS UK SPY CHIEF",
              font=band, fill=NAVY_TEXT, anchor="mm")
    sub = load("DejaVuSans.ttf", 18)
    draw.text((PAGE_W // 2, 942),
              "Ukraine war toll disclosed as fighting grinds on "
              "into another winter",
              font=sub, fill=NAVY_TEXT, anchor="mm")
    foot = load("DejaVuSans.ttf", 16)
    draw.text((PAGE_W // 2, 988),
              "The Daily Globe  \u00b7  Sunday 6 December 2026  \u00b7  "
              "Printed for one day only",
              font=foot, fill=GREY, anchor="mm")


def main():
    page = Image.new("RGB", (PAGE_W, PAGE_H), BG)
    draw = ImageDraw.Draw(page)
    masthead(draw)
    lead_story(draw)
    story_grid(draw)
    bottom_band(draw)
    target = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                          "entry.png")
    page.save(target, "PNG")
    print("wrote", target, os.path.getsize(target), "bytes")


if __name__ == "__main__":
    main()

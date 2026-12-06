#!/usr/bin/env python3
"""Draw the front page of The Daily Globe for Sunday 6 December 2026.

One 1024x1024 newspaper front page: masthead, one lead story, four
smaller stories in a 2x2 grid, and a dark bottom band. Pure PIL, no
network, fully deterministic.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 233)
INK = (22, 22, 22)
RULE = (22, 22, 22)
BAND = (24, 38, 64)
BAND_TEXT = (244, 242, 230)
MUTED = (90, 86, 76)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_globe(d, cx, cy, r):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=INK, width=3)
    d.ellipse([cx - r // 3, cy - r, cx + r // 3, cy + r], outline=INK,
              width=2)
    d.ellipse([cx - r * 2 // 3, cy - r, cx + r * 2 // 3, cy + r],
              outline=INK, width=2)
    d.ellipse([cx - r, cy - r // 3, cx + r, cy + r // 3], outline=INK,
              width=2)
    d.line([cx, cy - r, cx, cy + r], fill=INK, width=2)
    d.line([cx - r - 12, cy + r + 8, cx + r + 12, cy - r - 8],
           fill=INK, width=3)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 46  # side margin

    # ---- masthead ----
    f_mast = font(SERIF_B, 80)
    d.text((W // 2, 70), "THE DAILY GLOBE", font=f_mast, fill=INK,
           anchor="mm")
    d.line([m, 126, W - m, 126], fill=RULE, width=3)
    f_dateline = font(SANS_B, 24)
    d.text((W // 2, 150), "SUNDAY, 6 DECEMBER 2026", font=f_dateline,
           fill=INK, anchor="mm")
    f_tag = font(SANS, 19)
    d.text((W // 2, 180), "ONE DAY'S WORLD NEWS IN ONE IMAGE",
           font=f_tag, fill=MUTED, anchor="mm")
    d.line([m, 200, W - m, 200], fill=RULE, width=5)
    d.line([m, 208, W - m, 208], fill=RULE, width=2)

    # ---- lead story ----
    y = 230
    f_kick = font(SANS_B, 21)
    d.text((m, y), "STRAIT OF HORMUZ  \u00b7  JET DOWN", font=f_kick,
           fill=(150, 30, 30))
    y += 32
    f_lead = font(SERIF_B, 42)
    lead_head = ("F-16 goes down over Hormuz; "
                 "drone boat helps save pilot")
    lead_lines = wrap(d, lead_head, f_lead, 640)
    for ln in lead_lines:
        d.text((m, y), ln, font=f_lead, fill=INK)
        y += 50
    f_body = font(SERIF, 21)
    lead_body = ("A fighter jet went down over the Strait of Hormuz and "
                 "its pilot was rescued with help from a drone boat, "
                 "officials said, in the most widely reported story of "
                 "the day.")
    body_lines = wrap(d, lead_body, f_body, 620)
    y += 6
    for ln in body_lines:
        d.text((m, y), ln, font=f_body, fill=INK)
        y += 28
    draw_globe(d, 852, 360, 80)
    f_cap = font(SANS, 16)
    d.text((852, 466), "The strait, the world's", font=f_cap, fill=MUTED,
           anchor="mm")
    d.text((852, 488), "busiest oil waterway", font=f_cap, fill=MUTED,
           anchor="mm")

    d.line([m, 528, W - m, 528], fill=RULE, width=2)

    # ---- four small stories, 2x2 grid ----
    stories = [
        ("MISSILE OVER RIYADH",
         "Coalition downs Houthi missile",
         "A Saudi-led coalition said it shot down a missile bound "
         "for Riyadh, as the Houthis threatened further strikes."),
        ("TUNNEL FIRE IN CHINA",
         "26 killed in expressway blaze",
         "A blaze in an expressway tunnel in eastern China killed "
         "26 people, the world's deadliest road tunnel fire."),
        ("FORT HOOD EXECUTION",
         "Hasan executed by firing squad",
         "Former Army Major Nidal Hasan was executed by firing "
         "squad at Fort Hood, where he fatally shot 13 people."),
        ("GAZA FLOODING",
         "Floods raise health risks in tents",
         "Flooding in Gaza raised health risks for families living "
         "in tents, aid agencies warned, as winter rains set in."),
    ]
    f_shead = font(SERIF_B, 25)
    f_sbody = font(SERIF, 18)
    f_skick = font(SANS_B, 17)
    col_w = (W - 2 * m - 28) // 2
    row_y = [556, 706]
    col_x = [m, m + col_w + 28]
    for i, (kick, head, body) in enumerate(stories):
        x = col_x[i % 2]
        yy = row_y[i // 2]
        d.text((x, yy), kick, font=f_skick, fill=(150, 30, 30))
        yy += 25
        for ln in wrap(d, head, f_shead, col_w):
            d.text((x, yy), ln, font=f_shead, fill=INK)
            yy += 30
        yy += 4
        for ln in wrap(d, body, f_sbody, col_w):
            d.text((x, yy), ln, font=f_sbody, fill=INK)
            yy += 24
    d.line([m, 872, W - m, 872], fill=RULE, width=2)

    # ---- bottom band ----
    d.rectangle([m, 890, W - m, 960], fill=BAND)
    f_band = font(SANS_B, 24)
    d.text((W // 2, 914),
           "600,000 RUSSIAN TROOPS KILLED, SAYS UK SPY CHIEF",
           font=f_band, fill=BAND_TEXT, anchor="mm")
    f_band2 = font(SANS, 18)
    d.text((W // 2, 942),
           "Ukraine war toll disclosed as fighting grinds on "
           "into another winter",
           font=f_band2, fill=BAND_TEXT, anchor="mm")

    # ---- footer ----
    f_foot = font(SANS, 16)
    d.text((W // 2, 988),
           "The Daily Globe  \u00b7  Sunday 6 December 2026  \u00b7  "
           "Printed for one day only",
           font=f_foot, fill=MUTED, anchor="mm")

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry.png")
    img.save(out, "PNG")
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()

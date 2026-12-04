#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news newspaper image (1024x1024).

Written from scratch for the make.fun news-image-20261204 bounty.
All artwork is simple geometry drawn with PIL; all text is set with DejaVu.
Output: entry.png next to this script (copied to the repo as the entry image).
"""
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 24

PAPER = (248, 244, 233)
INK = (20, 20, 20)
RED = (166, 30, 30)
MUTED = (90, 86, 72)
RULE = (20, 20, 20)
GLOBE_FILL = (207, 227, 242)
GREEN = (46, 107, 52)
BROWN = (122, 82, 46)
SUN = (232, 160, 32)
SEA = (43, 95, 138)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap_text(text, fnt, max_width):
    """Greedy word wrap using real font metrics."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if fnt.getlength(trial) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(d, x, y, lines, fnt, fill, line_h, align="left", box_w=None):
    for line in lines:
        if align == "center":
            lx = x + (box_w - fnt.getlength(line)) / 2
        else:
            lx = x
        d.text((lx, y), line, font=fnt, fill=fill)
        y += line_h
    return y


def draw_globe(d, cx, cy, r):
    """Simple line-art globe on its own layer so nothing spills outside."""
    size = r * 2 + 12
    layer = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    g = ImageDraw.Draw(layer)
    g.ellipse([6, 6, size - 7, size - 7], fill=GLOBE_FILL + (255,),
              outline=INK + (255,), width=3)
    g.ellipse([size * 0.32, 6, size * 0.68, size - 7], outline=INK + (255,), width=2)
    g.ellipse([6, size * 0.30, size - 7, size * 0.70], outline=INK + (255,), width=2)
    g.line([6, size / 2, size - 7, size / 2], fill=INK + (255,), width=2)
    g.line([size / 2, 6, size / 2, size - 7], fill=INK + (255,), width=2)
    # Tehran marker (upper right quadrant: northern hemisphere, east).
    mx, my = int(size * 0.68), int(size * 0.34)
    g.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=RED + (255,),
              outline=(255, 255, 255, 255), width=2)
    d._image.paste(layer, (cx - size // 2, cy - size // 2), layer)


def draw_tree(d, x, y, s):
    """Pine tree: stacked triangles + trunk, s = icon box size."""
    cx = x + s // 2
    d.polygon([(cx - s * 0.30, y + s * 0.55), (cx + s * 0.30, y + s * 0.55),
               (cx, y + s * 0.18)], fill=GREEN)
    d.polygon([(cx - s * 0.36, y + s * 0.72), (cx + s * 0.36, y + s * 0.72),
               (cx, y + s * 0.38)], fill=GREEN)
    d.rectangle([cx - s * 0.06, y + s * 0.72, cx + s * 0.06, y + s * 0.88],
                fill=BROWN)
    d.line([x + s * 0.10, y + s * 0.90, x + s * 0.90, y + s * 0.90],
           fill=INK, width=2)


def draw_sun_thermo(d, x, y, s):
    """Sun with rays + a thermometer."""
    cx, cy, r = x + s * 0.32, y + s * 0.42, s * 0.20
    for k in range(8):
        import math
        a = math.pi * k / 4
        d.line([cx + math.cos(a) * (r + 4), cy + math.sin(a) * (r + 4),
                cx + math.cos(a) * (r + 13), cy + math.sin(a) * (r + 13)],
               fill=SUN, width=3)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SUN, outline=INK, width=2)
    tx = x + s * 0.68
    d.rounded_rectangle([tx - 7, y + s * 0.12, tx + 7, y + s * 0.72],
                        radius=7, fill=(255, 255, 255), outline=INK, width=2)
    d.rectangle([tx - 4, y + s * 0.34, tx + 4, y + s * 0.70], fill=RED)
    d.ellipse([tx - 12, y + s * 0.66, tx + 12, y + s * 0.90], fill=RED,
              outline=INK, width=2)


def draw_ship(d, x, y, s):
    """Container ship on waves."""
    d.polygon([(x + s * 0.08, y + s * 0.62), (x + s * 0.92, y + s * 0.62),
               (x + s * 0.82, y + s * 0.80), (x + s * 0.18, y + s * 0.80)],
              fill=SEA)
    for i, col in enumerate([(166, 30, 30), (43, 95, 138), (46, 107, 52)]):
        bx = x + s * (0.16 + i * 0.24)
        d.rectangle([bx, y + s * 0.36, bx + s * 0.20, y + s * 0.60],
                    fill=col, outline=INK, width=2)
    d.rectangle([x + s * 0.74, y + s * 0.44, x + s * 0.88, y + s * 0.60],
                fill=(255, 255, 255), outline=INK, width=2)
    for wy in (0.86, 0.93):
        d.line([x + s * 0.06, y + s * wy, x + s * 0.94, y + s * wy],
               fill=SEA, width=2)


def draw_flags(d, x, y, s):
    """Two flagpoles: Japan, and a blue Pacific flag with a ring of stars."""
    # Japan flag on the left pole, Pacific flag on the right pole.
    d.line([x + s * 0.10, y + s * 0.10, x + s * 0.10, y + s * 0.90],
           fill=INK, width=3)
    d.line([x + s * 0.90, y + s * 0.10, x + s * 0.90, y + s * 0.90],
           fill=INK, width=3)
    d.rectangle([x + s * 0.12, y + s * 0.12, x + s * 0.46, y + s * 0.48],
                fill=(255, 255, 255), outline=INK, width=2)
    d.ellipse([x + s * 0.235, y + s * 0.245, x + s * 0.345, y + s * 0.355],
              fill=RED)
    d.rectangle([x + s * 0.54, y + s * 0.12, x + s * 0.88, y + s * 0.48],
                fill=(36, 84, 160), outline=INK, width=2)
    import math
    ccx, ccy, rr = x + s * 0.71, y + s * 0.30, s * 0.115
    for k in range(8):
        a = math.pi * k / 4
        sx, sy = ccx + math.cos(a) * rr, ccy + math.sin(a) * rr
        d.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=2)

    # ---- Masthead ----
    f_mast = font(SERIF_B, 62)
    draw_lines(d, MARGIN, 30, ["THE WORLD TODAY"], f_mast, INK, 70,
               align="center", box_w=W - 2 * MARGIN)
    d.line([MARGIN, 112, W - MARGIN, 112], fill=RULE, width=3)
    d.line([MARGIN, 118, W - MARGIN, 118], fill=RULE, width=1)
    f_date = font(SANS_B, 40)
    draw_lines(d, MARGIN, 128, ["FRIDAY, 4 DECEMBER 2026"], f_date, INK, 48,
               align="center", box_w=W - 2 * MARGIN)
    f_sub = font(SANS, 19)
    draw_lines(d, MARGIN, 176, ["Five stories from around the world — reported today"],
               f_sub, MUTED, 24, align="center", box_w=W - 2 * MARGIN)

    # ---- Lead story ----
    d.line([MARGIN, 208, W - MARGIN, 208], fill=RULE, width=2)
    f_kick = font(SANS_B, 17)
    d.text((MARGIN, 222), "LEAD STORY  •  TEHRAN, IRAN", font=f_kick, fill=RED)
    f_head = font(SERIF_B, 46)
    draw_lines(d, MARGIN, 248, ["ECO SUMMIT", "CLOSES IN TEHRAN"], f_head, INK, 54)
    f_body = font(SANS, 20)
    lead = ("Pakistan's PM Shehbaz Sharif joins leaders of 10 nations on the "
            "final day. Iran hosts the bloc for the first time in 17 years. "
            "Trade, energy and transport top the agenda.")
    y = draw_lines(d, MARGIN, 366, wrap_text(lead, f_body, 620), f_body, INK, 27)
    f_src = font(SANS, 13)
    d.text((MARGIN, 470), "Sources: Pakistan Foreign Office • Arab News",
           font=f_src, fill=MUTED)
    draw_globe(d, 845, 330, 88)
    f_pill = font(SANS_B, 16)
    pill = "10 NATIONS  •  TEHRAN"
    pw = f_pill.getlength(pill) + 28
    px = 845 - pw / 2
    d.rounded_rectangle([px, 436, px + pw, 466], radius=15, fill=INK)
    d.text((px + 14, 441), pill, font=f_pill, fill=(255, 255, 255))
    d.line([MARGIN, 488, W - MARGIN, 488], fill=RULE, width=2)

    # ---- 2x2 grid ----
    cells = [
        ("AUSTRALIA  •  ENVIRONMENT", "NSW PLEDGES END TO NATIVE LOGGING",
         "NSW pledges to end native logging by July 2030 if re-elected, "
         "protecting 1.5m hectares. A $310m package backs workers.",
         "Sources: NSW Government • Sydney Morning Herald", draw_tree),
        ("AUSTRALIA  •  WEATHER", "SYDNEY SWEATS AT 39°C",
         "Friday is the peak of the NSW heatwave: 39°C in the city, over 40°C "
         "in the west. Fire danger is rated Extreme.",
         "Sources: Bureau of Meteorology • ABC", draw_sun_thermo),
        ("EUROPE  •  SECURITY", "PARIS SHADOW FLEET TALKS",
         "Western allies meet in Paris to weigh more boardings of Russia's "
         "shadow-fleet tankers, which dodge sanctions to move oil.",
         "Sources: Reuters • French Foreign Ministry", draw_ship),
        ("PACIFIC  •  DIPLOMACY", "JAPAN MEETS PACIFIC MINISTERS",
         "Japan's foreign minister meets Pacific Islands Forum ministers in "
         "Suva, Fiji, to deepen ties across the region.",
         "Sources: Pacific Islands News Association", draw_flags),
    ]
    f_ck = font(SANS_B, 15)
    f_ch = font(SERIF_B, 26)
    f_cb = font(SANS, 18)
    f_cs = font(SANS, 12)
    cw, ch, gap = 480, 220, 16
    for i, (kick, head, body, src, icon) in enumerate(cells):
        cx = MARGIN + (i % 2) * (cw + gap)
        cy = 504 + (i // 2) * (ch + gap)
        d.rectangle([cx, cy, cx + cw, cy + ch], outline=INK, width=2)
        d.text((cx + 14, cy + 14), kick, font=f_ck, fill=RED)
        icon(d, cx + cw - 110, cy + 12, 96)
        draw_lines(d, cx + 14, cy + 40, wrap_text(head, f_ch, 348)[:2], f_ch,
                   INK, 31)
        draw_lines(d, cx + 14, cy + 116,
                   wrap_text(body, f_cb, cw - 28)[:3], f_cb, INK, 24)
        d.text((cx + 14, cy + ch - 24), src, font=f_cs, fill=MUTED)

    # ---- Footer ----
    f_foot = font(SANS, 13)
    f_foot_b = font(SANS_B, 13)
    draw_lines(d, MARGIN, 972,
               ["Sources: Pakistan Foreign Office • NSW Government • Bureau of "
                "Meteorology • Reuters • PINA"],
               f_foot, MUTED, 18, align="center", box_w=W - 2 * MARGIN)
    draw_lines(d, MARGIN, 992,
               ["Every story above happened on Friday, 4 December 2026."],
               f_foot_b, INK, 18, align="center", box_w=W - 2 * MARGIN)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()

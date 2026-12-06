#!/usr/bin/env python3
"""Draw the front page of The Halcyon Gazette for Sunday 6 December 2026.

Everything is drawn from scratch with Pillow primitives: no photographs,
no stock art, no network. The output is deterministic: fixed coordinates,
fixed text, no randomness, no time.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36
CONTENT = W - 2 * MARGIN

PAPER = (247, 242, 231)
INK = (24, 24, 22)
RED = (158, 32, 28)
GRAY = (96, 92, 84)
RULE = (24, 24, 22)
SKY = (207, 227, 238)
SAND = (217, 179, 128)
NIGHT = (22, 35, 63)
WATER = (112, 141, 163)

DEJAVU = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(DEJAVU, name), size)


F_MAST = font("DejaVuSerif-Bold.ttf", 56)
F_DATE = font("DejaVuSans-Bold.ttf", 17)
F_HEAD = font("DejaVuSerif-Bold.ttf", 29)
F_HEAD2 = font("DejaVuSerif-Bold.ttf", 23)
F_HEAD3 = font("DejaVuSerif-Bold.ttf", 27)
F_BODY = font("DejaVuSans.ttf", 16)
F_BODY2 = font("DejaVuSans.ttf", 15)
F_BRIEF = font("DejaVuSans.ttf", 14)
F_BRIEF_B = font("DejaVuSans-Bold.ttf", 14)
F_FOOT = font("DejaVuSans.ttf", 12)


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap; returns a list of lines that fit max_width."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, fnt, x, y, fill=INK, leading=21):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def headline_block(draw, text, fnt, x, y, max_width, leading=34):
    lines = wrap(draw, text, fnt, max_width)
    return draw_lines(draw, lines, fnt, x, y, leading=leading)


def person(draw, x, y, scale, color=INK):
    """A tiny standing figure: head circle, body line, legs."""
    draw.ellipse([x - 3 * scale, y - 9 * scale, x + 3 * scale, y - 3 * scale],
                 fill=color)
    draw.line([(x, y - 3 * scale), (x, y + 5 * scale)], fill=color, width=2)
    draw.line([(x, y + 5 * scale), (x - 3 * scale, y + 11 * scale)],
              fill=color, width=2)
    draw.line([(x, y + 5 * scale), (x + 3 * scale, y + 11 * scale)],
              fill=color, width=2)


def draw_mine_scene(draw, x0, y0, x1, y1):
    """Desert copper mine: sky, headframe tower, low buildings, gate."""
    draw.rectangle([x0, y0, x1, y1], fill=SKY)
    draw.rectangle([x0, y0 + 95, x1, y1], fill=SAND)
    # sun
    draw.ellipse([x1 - 52, y0 + 10, x1 - 18, y0 + 44], fill=(240, 214, 130))
    # headframe tower
    tx = x0 + 70
    brown = (94, 66, 43)
    draw.line([(tx, y1 - 30), (tx, y0 + 22)], fill=brown, width=4)
    draw.line([(tx + 56, y1 - 30), (tx + 56, y0 + 22)], fill=brown, width=4)
    draw.line([(tx, y0 + 22), (tx + 56, y0 + 22)], fill=brown, width=4)
    draw.line([(tx, y0 + 22), (tx + 28, y0 + 2)], fill=brown, width=3)
    draw.line([(tx + 56, y0 + 22), (tx + 28, y0 + 2)], fill=brown, width=3)
    for k in range(3):
        yy = y0 + 45 + k * 22
        draw.line([(tx, yy), (tx + 56, yy + 18)], fill=brown, width=2)
        draw.line([(tx + 56, yy), (tx, yy + 18)], fill=brown, width=2)
    draw.rectangle([tx - 4, y0 + 2, tx + 60, y0 + 14], fill=brown)
    # low buildings
    draw.rectangle([x0 + 170, y1 - 62, x0 + 330, y1 - 30], fill=(176, 148, 110))
    draw.rectangle([x0 + 190, y1 - 52, x0 + 210, y1 - 30], fill=(60, 52, 44))
    draw.rectangle([x0 + 350, y1 - 48, x0 + 470, y1 - 30], fill=(150, 122, 88))
    # gate with bars
    gx = x0 + 500
    draw.line([(gx, y1 - 30), (gx, y1 - 78)], fill=INK, width=3)
    draw.line([(gx + 64, y1 - 30), (gx + 64, y1 - 78)], fill=INK, width=3)
    for k in range(5):
        bx = gx + 8 + k * 12
        draw.line([(bx, y1 - 30), (bx, y1 - 74)], fill=INK, width=2)
    draw.line([(gx, y1 - 78), (gx + 64, y1 - 78)], fill=INK, width=3)
    # figures
    person(draw, x0 + 150, y1 - 12, 1)
    person(draw, x0 + 165, y1 - 12, 1)
    person(draw, x0 + 520, y1 - 12, 1)
    draw.rectangle([x0, y0, x1, y1], outline=INK, width=2)


def draw_night_scene(draw, x0, y0, x1, y1):
    """Riyadh at night: skyline, missile arc, intercept burst."""
    draw.rectangle([x0, y0, x1, y1], fill=NIGHT)
    # stars
    for sx, sy in [(x0 + 18, y0 + 12), (x0 + 70, y0 + 26), (x0 + 130, y0 + 10),
                   (x0 + 200, y0 + 20), (x0 + 260, y0 + 12), (x0 + 300, y0 + 30)]:
        draw.ellipse([sx - 1, sy - 1, sx + 1, sy + 1], fill=(255, 255, 220))
    # crescent moon
    draw.ellipse([x0 + 250, y0 + 8, x0 + 278, y0 + 36], fill=(240, 236, 210))
    draw.ellipse([x0 + 258, y0 + 6, x0 + 282, y0 + 32], fill=NIGHT)
    # skyline
    base = y1
    towers = [(0, 46, 30), (34, 62, 52), (90, 40, 26), (120, 74, 44),
              (168, 52, 30), (202, 66, 58), (264, 44, 28)]
    for dx, tw, th in towers:
        draw.rectangle([x0 + dx, base - th, x0 + dx + tw, base], fill=(8, 14, 30))
        for wy in range(base - th + 6, base - 4, 10):
            for wx in range(x0 + dx + 5, x0 + dx + tw - 4, 10):
                if (wx + wy) % 20 == 0:
                    draw.rectangle([wx, wy, wx + 3, wy + 4], fill=(255, 214, 110))
    # missile arc with flame: a clear trail rising from the skyline to the
    # intercept burst. The old arc sat mostly above the scene, so only a
    # faint scratch showed inside the box and the flame floated off the trail.
    draw.arc([x0 + 20, y0 + 20, x0 + 280, y0 + 150], start=185, end=300,
             fill=(255, 255, 255), width=3)
    # flame on the trail, at 220 degrees of the same ellipse
    draw.ellipse([x0 + 45, y0 + 38, x0 + 55, y0 + 48], fill=(255, 200, 90))
    draw.ellipse([x0 + 47, y0 + 40, x0 + 53, y0 + 46], fill=(255, 230, 150))
    # intercept burst
    cx, cy = x0 + 205, y0 + 34
    for ang in range(0, 360, 45):
        import math
        r = 16
        ex = cx + r * math.cos(math.radians(ang))
        ey = cy + r * math.sin(math.radians(ang))
        draw.line([(cx, cy), (ex, ey)], fill=(255, 190, 60), width=2)
    draw.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(255, 220, 120))
    draw.rectangle([x0, y0, x1, y1], outline=INK, width=2)


def draw_flood_scene(draw, x0, y0, x1, y1):
    """Flooded tent camp: grey sky, tents in water, rain."""
    draw.rectangle([x0, y0, x1, y1], fill=(159, 179, 200))
    # distant hills
    draw.polygon([(x0, y0 + 70), (x0 + 120, y0 + 34), (x0 + 240, y0 + 70)],
                 fill=(120, 138, 150))
    draw.polygon([(x0 + 180, y0 + 70), (x0 + 300, y0 + 40), (x1, y0 + 70)],
                 fill=(120, 138, 150))
    # water
    draw.rectangle([x0, y0 + 70, x1, y1], fill=WATER)
    for wy in range(y0 + 84, y1 - 6, 14):
        for wx in range(x0 + 8, x1 - 20, 46):
            draw.arc([wx, wy, wx + 26, wy + 8], start=200, end=340,
                     fill=(210, 226, 238), width=2)
    # tents
    tents = [(x0 + 24, 74, (196, 178, 140)), (x0 + 118, 60, (150, 158, 140)),
             (x0 + 200, 80, (178, 164, 120)), (x0 + 292, 64, (140, 150, 158))]
    for tx, tw, col in tents:
        ty = y0 + 70
        draw.polygon([(tx, ty), (tx + tw // 2, ty - 42), (tx + tw, ty)],
                     fill=col, outline=INK, width=2)
        draw.line([(tx + tw // 2, ty - 42), (tx + tw // 2, ty)],
                  fill=INK, width=1)
    # a figure bailing water
    person(draw, x0 + 250, y1 - 14, 1, color=(40, 40, 36))
    # rain
    for rx in range(x0 + 10, x1 - 6, 26):
        draw.line([(rx, y0 + 6), (rx - 5, y0 + 20)], fill=(230, 238, 244),
                  width=1)
    draw.rectangle([x0, y0, x1, y1], outline=INK, width=2)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.line([(MARGIN, 96), (W - MARGIN, 96)], fill=RULE, width=3)
    d.line([(MARGIN, 101), (W - MARGIN, 101)], fill=RULE, width=1)
    title = "THE HALCYON GAZETTE"
    tw = d.textlength(title, font=F_MAST)
    d.text(((W - tw) / 2, 26), title, font=F_MAST, fill=INK)
    d.text((MARGIN, 112), "SUNDAY, 6 DECEMBER 2026", font=F_DATE, fill=RED)
    right = "WORLD NEWS IN ONE PAGE  ·  No. 341"
    rw = d.textlength(right, font=F_DATE)
    d.text((W - MARGIN - rw, 112), right, font=F_DATE, fill=INK)
    d.line([(MARGIN, 140), (W - MARGIN, 140)], fill=RULE, width=2)

    # ---- lead story: Reko Diq ----
    lx, lw = MARGIN, 604
    y = headline_block(d, "SIEGE AT THE COPPER MINE ENDS — 8 HOSTAGES KILLED",
                       F_HEAD, lx, 154, lw, leading=34)
    draw_mine_scene(d, lx, 232, lx + lw, 382)
    lead = ("Gunmen stormed Barrick's Reko Diq copper-gold mine in "
            "Balochistan late on Friday, seizing dozens of workers. The "
            "government said eight hostages — one Australian, two South "
            "Africans and five Pakistanis — were killed, along with all "
            "seven attackers and a soldier. More than 1,000 workers were "
            "evacuated, and Barrick has suspended all operations at the site.")
    draw_lines(d, wrap(d, lead, F_BODY, lw), F_BODY, lx, 396, leading=21)

    # vertical divider
    d.line([(652, 152), (652, 522)], fill=GRAY, width=1)

    # ---- second story: Riyadh ----
    rx, rw2 = 668, 320
    y2 = headline_block(d, "RIYADH UNDER FIRE FOR A THIRD NIGHT",
                        F_HEAD2, rx, 154, rw2, leading=28)
    draw_night_scene(d, rx, 244, rx + rw2, 364)
    body2 = ("Houthi missiles and drones again targeted the Saudi capital "
             "overnight. Coalition air defences said they intercepted a "
             "ballistic missile and a drone headed for Riyadh, and "
             "reported a missile strike on a pier at Farasan Island in "
             "the Red Sea. No injuries were reported there.")
    draw_lines(d, wrap(d, body2, F_BODY2, rw2), F_BODY2, rx, 378, leading=20)

    d.line([(MARGIN, 536), (W - MARGIN, 536)], fill=RULE, width=2)

    # ---- third story: Gaza floods ----
    y = headline_block(d, "GAZA FLOODS AS WINTER BITES",
                       F_HEAD3, MARGIN, 550, CONTENT, leading=32)
    draw_flood_scene(d, MARGIN, 596, 430, 780)
    gx = 454
    body3 = ("Twelve displacement camps flooded overnight as storms "
             "battered Gaza. More than 103,000 tents have been damaged, "
             "and 1.4 million displaced people face winter in shelters "
             "that barely keep out the rain. Aid groups warn of cold and "
             "disease; the WHO says meningitis cases have quadrupled "
             "since mid-October.")
    draw_lines(d, wrap(d, body3, F_BODY, CONTENT - (gx - MARGIN)),
               F_BODY, gx, 600, leading=22)

    d.line([(MARGIN, 796), (W - MARGIN, 796)], fill=RULE, width=2)

    # ---- in brief ----
    d.text((MARGIN, 810), "IN BRIEF", font=F_BRIEF_B, fill=RED)
    briefs = [
        ("FUJIAN TUNNEL FIRE — ", "A truck fire in the Jikeng tunnel "
         "kills 26 people, the world's deadliest road tunnel fire in years."),
        ("UKRAINE TOLL — ", "MI6 chief says more than 600,000 Russian "
         "troops have been killed, with 1.6 million casualties in all."),
        ("LONDON — ", "Corgis in Christmas jumpers parade to honour "
         "the late Queen Elizabeth II."),
    ]
    col_w = 300
    for i, (head, rest) in enumerate(briefs):
        bx = MARGIN + i * (col_w + 26)
        d.rectangle([bx, 842, bx + 8, 850], fill=RED)
        lines = wrap(d, head + rest, F_BRIEF, col_w - 16)
        # bold the head by drawing it as part of the first line only
        yy = draw_lines(d, lines, F_BRIEF, bx + 16, 836, leading=18)
    d.line([(MARGIN, 948), (W - MARGIN, 948)], fill=GRAY, width=1)
    foot = ("Sources: CNN · Arab News · Korea Times · Al Jazeera · SPA · "
            "Reuters · AP  —  Drawn by hand with Python Pillow; no photographs.")
    fw = d.textlength(foot, font=F_FOOT)
    d.text(((W - fw) / 2, 960), foot, font=F_FOOT, fill=GRAY)

    img.save("entry.png", format="PNG")
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()

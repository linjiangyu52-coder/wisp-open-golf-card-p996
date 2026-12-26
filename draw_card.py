#!/usr/bin/env python3
"""Draw xmiaano's Wisp Open golf card: a clubhouse chalkboard.

The round behind the card was played locally with the official Wisp Open
kit (try.py, 40 random inputs per hole, all ten holes right):

    sum 94, fizz 197, letters 148, say 197, roman 355,
    spiral 395, life 423, factors 257, maze 491, calc 416
    total 2,973 bytes against a par of 3,540 (567 under par).
"""
import math
import random

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BOARD = (24, 52, 44)        # deep green-black chalkboard
BOARD_EDGE = (16, 36, 30)
CHALK = (243, 240, 228)
CHALK_DIM = (196, 205, 190)
YELLOW = (250, 205, 92)     # chalk yellow
PINK = (244, 164, 156)      # chalk pink
MINT = (158, 222, 190)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


HOLES = [
    ("1", "Add what you can", "sum", 94, 170),
    ("2", "Fizz by the rules", "fizz", 197, 234),
    ("3", "Letter count", "letters", 148, 227),
    ("4", "Look and say", "say", 197, 250),
    ("5", "Roman sum", "roman", 355, 406),
    ("6", "Number spiral", "spiral", 395, 238),
    ("7", "Game of life", "life", 423, 511),
    ("8", "Prime factors", "factors", 257, 315),
    ("9", "The way out", "maze", 491, 596),
    ("10", "The calculator", "calc", 416, 593),
]
TOTAL = sum(h[3] for h in HOLES)
PAR = sum(h[4] for h in HOLES)


def chalk_line(d, x0, y0, x1, y1, color, width=3, seed=7):
    """A slightly wobbly hand-drawn line."""
    rnd = random.Random(seed)
    steps = max(8, int(math.hypot(x1 - x0, y1 - y0) // 26))
    pts = []
    for i in range(steps + 1):
        t = i / steps
        jitter = rnd.uniform(-1.6, 1.6) if 0 < i < steps else 0
        pts.append((x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + jitter))
    d.line(pts, fill=color, width=width, joint="curve")


def main():
    img = Image.new("RGB", (W, H), BOARD)
    d = ImageDraw.Draw(img, "RGBA")

    # chalk dust
    rnd = random.Random(42)
    for _ in range(2600):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H)
        r = rnd.uniform(0.6, 2.4)
        a = rnd.randint(4, 20)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 245, a))
    # soft vignette edges
    for i in range(46):
        a = int(70 * (1 - i / 46))
        d.rectangle([i, i, W - i, H - i], outline=BOARD_EDGE + (a,))

    # wooden frame hint: double chalk border
    d.rounded_rectangle([34, 34, W - 34, H - 34], radius=18, outline=CHALK_DIM, width=3)
    d.rounded_rectangle([48, 48, W - 48, H - 48], radius=12, outline=(120, 140, 128), width=1)

    # header
    d.text((512, 92), "THE WISP OPEN", font=font(SANS, 34), fill=YELLOW, anchor="mm")
    chalk_line(d, 330, 126, 694, 126, CHALK_DIM, 2, seed=3)
    d.text((512, 168), "xmiaano", font=font(SERIF, 84), fill=CHALK, anchor="mm")
    d.text((512, 222), "clubhouse chalkboard  ·  ten holes, chalked up",
           font=font(SANS_R, 27), fill=CHALK_DIM, anchor="mm")

    # flag doodle, top right of the board
    fx, fy = 884, 96
    chalk_line(d, fx, fy + 64, fx, fy, CHALK, 4, seed=11)
    d.polygon([(fx, fy), (fx + 52, fy + 15), (fx, fy + 30)], fill=PINK)
    d.ellipse([fx - 34, fy + 58, fx + 40, fy + 72], outline=MINT, width=3)
    d.ellipse([fx - 52, fy + 60, fx - 40, fy + 70], fill=CHALK)

    # column heads
    top = 252
    d.text((110, top), "HOLE", font=font(SANS, 24), fill=CHALK_DIM, anchor="lm")
    d.text((700, top), "PAR", font=font(SANS, 24), fill=CHALK_DIM, anchor="mm")
    d.text((872, top), "BYTES", font=font(SANS, 24), fill=YELLOW, anchor="mm")
    chalk_line(d, 96, top + 26, 928, top + 26, CHALK_DIM, 2, seed=5)

    row_h = 49
    y = top + 54
    for idx, (num, name, slug, size, par) in enumerate(HOLES):
        cy = y + idx * row_h
        if idx % 2 == 0:
            d.rounded_rectangle([88, cy - 24, 936, cy + 24], radius=10,
                                fill=(255, 255, 255, 10))
        # hole number in a chalk circle
        d.ellipse([104, cy - 20, 144, cy + 20], outline=MINT, width=3)
        d.text((124, cy), num, font=font(SANS, 25), fill=MINT, anchor="mm")
        d.text((168, cy), name, font=font(SANS, 31), fill=CHALK, anchor="lm")
        d.text((700, cy), str(par), font=font(MONO, 29), fill=CHALK_DIM, anchor="mm")
        d.text((872, cy), str(size), font=font(MONO, 36), fill=CHALK, anchor="mm")
        if size < par:
            d.text((928, cy), "✓", font=font(SANS, 26), fill=MINT, anchor="mm")

    foot_y = y + 10 * row_h + 8
    chalk_line(d, 96, foot_y, 928, foot_y, YELLOW, 3, seed=9)
    d.text((110, foot_y + 46), "TOTAL", font=font(SANS, 34), fill=YELLOW, anchor="lm")
    d.text((700, foot_y + 46), f"{PAR:,}", font=font(MONO, 34), fill=CHALK_DIM, anchor="mm")
    d.text((872, foot_y + 46), f"{TOTAL:,}", font=font(MONO, 46), fill=YELLOW, anchor="mm")

    # circled verdict, chalk pink
    vy = foot_y + 104
    verdict = f"10 / 10 holes  ·  {PAR - TOTAL} under par"
    vfont = font(SERIF, 38)
    tw = d.textlength(verdict, font=vfont)
    d.rounded_rectangle([512 - tw / 2 - 44, vy - 34, 512 + tw / 2 + 44, vy + 34],
                        radius=34, outline=PINK, width=3)
    d.text((512, vy), verdict, font=vfont, fill=PINK, anchor="mm")

    img.save("entry.png", optimize=True)
    print(f"entry.png {W}x{H}, total {TOTAL}, par {PAR}, {PAR - TOTAL} under")


if __name__ == "__main__":
    main()

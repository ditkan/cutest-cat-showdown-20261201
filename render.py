#!/usr/bin/env python3
"""Render the Cutest Cat Picture Showdown entry image.

Draws a round calico kitten (blep, daisy crown) hugging a smiling plush
fish while waving one paw, in a warm golden-hour flat-vector style.
Pure PIL, no network, fully deterministic: the same code always draws the
same pixels. Output: entry.png, 1024x1024.

Run:  python3 render.py   (writes entry.png next to this file)
"""
import math
from PIL import Image, ImageDraw, ImageFilter

S = 2                      # supersample factor; final image is 1024x1024
W = 1024 * S
H = 1024 * S


def lerp(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def new_layer():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))


def paste(base, layer):
    base.alpha_composite(layer)


def ellipse(d, box, fill=None, outline=None, width=1):
    d.ellipse(box, fill=fill, outline=outline, width=width)


def rrect(d, box, rad, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, radius=rad, fill=fill, outline=outline, width=width)


def poly(d, pts, fill=None, outline=None):
    d.polygon(pts, fill=fill, outline=outline)


def arc(d, box, start, end, fill=None, width=1):
    d.arc(box, start, end, fill=fill, width=width)


def soft(layer, radius):
    return layer.filter(ImageFilter.GaussianBlur(radius))


# ---------------------------------------------------------------- background
def draw_background(img):
    top = (255, 226, 178)
    mid = (255, 205, 140)
    bot = (247, 171, 110)
    bg = Image.new("RGB", (W, H))
    px = bg.load()
    for y in range(H):
        t = y / (H - 1)
        if t < 0.55:
            c = lerp(top, mid, t / 0.55)
        else:
            c = lerp(mid, bot, (t - 0.55) / 0.45)
        for x in range(0, W, 1):
            px[x, y] = c
    img.paste(bg, (0, 0))

    # warm radial glow behind the kitten
    glow = new_layer()
    gd = ImageDraw.Draw(glow)
    cx, cy = 512 * S, 400 * S
    for r, a in ((560 * S, 90), (460 * S, 70), (340 * S, 60)):
        gd.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 246, 220, a))
    paste(img, soft(glow, 60 * S))

    # soft sun rays fanning from top centre
    rays = new_layer()
    rd = ImageDraw.Draw(rays)
    ox, oy = 512 * S, -80 * S
    for ang in range(-58, 59, 13):
        a = math.radians(ang)
        x2 = ox + math.sin(a) * 1400 * S
        y2 = oy + math.cos(a) * 1400 * S
        x1 = ox + math.sin(a + 0.045) * 1400 * S
        y1 = oy + math.cos(a + 0.045) * 1400 * S
        rd.polygon([(ox, oy), (x2, y2), (x1, y1)], fill=(255, 244, 200, 26))
    paste(img, soft(rays, 18 * S))

    # bokeh dots
    bok = new_layer()
    bd = ImageDraw.Draw(bok)
    dots = [
        (120, 180, 46, (255, 255, 255, 70)), (880, 140, 60, (255, 240, 190, 80)),
        (950, 330, 34, (255, 255, 255, 60)), (70, 420, 40, (255, 230, 170, 70)),
        (180, 90, 26, (255, 255, 255, 80)), (820, 60, 30, (255, 255, 255, 60)),
        (940, 640, 44, (255, 220, 160, 55)), (60, 700, 36, (255, 235, 190, 55)),
        (300, 120, 22, (255, 255, 255, 70)), (700, 110, 24, (255, 250, 210, 70)),
    ]
    for x, y, r, col in dots:
        bd.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=col)
    paste(img, soft(bok, 10 * S))


def draw_rug(img):
    rug = new_layer()
    d = ImageDraw.Draw(rug)
    # cozy oval rug under the kitten
    d.ellipse([110 * S, 800 * S, 914 * S, 1000 * S], fill=(233, 120, 90, 255))
    d.ellipse([150 * S, 822 * S, 874 * S, 978 * S], fill=(250, 164, 120, 255))
    d.ellipse([200 * S, 848 * S, 824 * S, 952 * S], fill=(255, 214, 160, 255))
    # stitch dashes on the rug rim
    for ang in range(0, 360, 12):
        a = math.radians(ang)
        x = 512 * S + math.cos(a) * 386 * S
        y = 900 * S + math.sin(a) * 82 * S
        d.ellipse([x - 5 * S, y - 5 * S, x + 5 * S, y + 5 * S],
                  fill=(255, 240, 210, 200))
    paste(img, soft(rug, 2 * S))


def draw_shadow(img):
    sh = new_layer()
    d = ImageDraw.Draw(sh)
    d.ellipse([330 * S, 880 * S, 694 * S, 950 * S], fill=(120, 60, 40, 90))
    paste(img, soft(sh, 16 * S))


# ------------------------------------------------------------------- kitten
CREAM = (255, 247, 236, 255)
ORANGE = (245, 158, 66, 255)
ORANGE_D = (232, 130, 40, 255)
BLACKP = (66, 52, 48, 255)
PINK = (244, 143, 177, 255)
PINK_D = (230, 110, 150, 255)
DARK = (58, 42, 32, 255)


def draw_body(img):
    b = new_layer()
    d = ImageDraw.Draw(b)
    # sitting body: big soft rounded shape
    d.ellipse([312 * S, 620 * S, 712 * S, 920 * S], fill=CREAM)
    # orange patch on the kitten's left flank
    d.pieslice([312 * S, 620 * S, 712 * S, 920 * S], start=95, end=205,
               fill=ORANGE)
    d.ellipse([330 * S, 700 * S, 430 * S, 800 * S], fill=ORANGE)
    # black patch on the right shoulder
    d.ellipse([600 * S, 640 * S, 700 * S, 740 * S], fill=BLACKP)
    # belly patch
    d.ellipse([430 * S, 700 * S, 594 * S, 900 * S], fill=(255, 252, 247, 255))
    paste(img, b)


def draw_head(img):
    h = new_layer()
    d = ImageDraw.Draw(h)
    cx, cy, r = 512 * S, 430 * S, 232 * S

    # ears (behind head) — tall so they read clearly above the round head
    poly(d, [(318 * S, 312 * S), (368 * S, 128 * S), (452 * S, 292 * S)],
         fill=ORANGE)
    poly(d, [(706 * S, 312 * S), (656 * S, 128 * S), (572 * S, 292 * S)],
         fill=BLACKP)
    poly(d, [(344 * S, 284 * S), (372 * S, 168 * S), (420 * S, 278 * S)],
         fill=PINK)
    poly(d, [(680 * S, 284 * S), (652 * S, 168 * S), (604 * S, 278 * S)],
         fill=PINK)

    # head
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=CREAM)
    # orange patch over left ear / forehead
    d.pieslice([cx - r, cy - r, cx + r, cy + r], start=180, end=300,
               fill=ORANGE)
    d.ellipse([cx - r - 6 * S, cy - r + 30 * S, cx - 30 * S, cy - 40 * S],
              fill=ORANGE)
    # black patch on the right top of the head (kept off the cheek)
    d.pieslice([cx - r, cy - r, cx + r, cy + r], start=305, end=38,
               fill=BLACKP)
    d.ellipse([cx + 40 * S, cy - 60 * S, cx + r + 4 * S, cy + 40 * S],
              fill=BLACKP)
    # re-cover the eye zones so patches never touch the eyes
    d.ellipse([356 * S, 380 * S, 484 * S, 508 * S], fill=CREAM)
    d.ellipse([540 * S, 380 * S, 668 * S, 508 * S], fill=CREAM)
    # small orange forehead blaze between the patches
    d.ellipse([470 * S, 210 * S, 554 * S, 300 * S], fill=ORANGE)

    # ---- face ----
    # eyes: big, glossy, symmetric
    for ex in (420, 604):
        d.ellipse([(ex - 62) * S, (430 - 78) * S, (ex + 62) * S, (430 + 78) * S],
                  fill=DARK)
        d.ellipse([(ex - 46) * S, (430 - 60) * S, (ex + 46) * S, (430 + 60) * S],
                  fill=(74, 54, 40, 255))
        # big white sparkle + small sparkle
        d.ellipse([(ex - 34) * S, (430 - 62) * S, (ex + 6) * S, (430 - 22) * S],
                  fill=(255, 255, 255, 255))
        d.ellipse([(ex + 18) * S, (430 + 18) * S, (ex + 40) * S, (430 + 40) * S],
                  fill=(255, 255, 255, 230))
    # tiny lashes
    for ex in (420, 604):
        for dx, dy in ((-58, -58), (-30, -72), (30, -72), (58, -58)):
            d.line([(ex + dx) * S, (430 + dy) * S,
                    (ex + dx * 1.35) * S, (430 + dy * 1.35 - 6) * S],
                   fill=DARK, width=5 * S)

    # blush
    d.ellipse([318 * S, 500 * S, 398 * S, 548 * S], fill=(255, 150, 170, 120))
    d.ellipse([626 * S, 500 * S, 706 * S, 548 * S], fill=(255, 150, 170, 120))

    # nose: tiny pink heart-triangle
    poly(d, [(494 * S, 492 * S), (530 * S, 492 * S), (512 * S, 514 * S)],
         fill=PINK_D)
    d.ellipse([494 * S, 486 * S, 512 * S, 504 * S], fill=PINK_D)
    d.ellipse([512 * S, 486 * S, 530 * S, 504 * S], fill=PINK_D)

    # mouth: small "w" under the nose
    arc(d, [484 * S, 508 * S, 512 * S, 536 * S], 0, 180, fill=DARK, width=6 * S)
    arc(d, [512 * S, 508 * S, 540 * S, 536 * S], 0, 180, fill=DARK, width=6 * S)

    # BLEP: little pink tongue sticking out, slightly to the side
    d.rounded_rectangle([492 * S, 528 * S, 540 * S, 596 * S], radius=22 * S,
                        fill=(255, 143, 171, 255), outline=PINK_D, width=4 * S)
    d.line([(512 * S, 540 * S), (512 * S, 580 * S)], fill=PINK_D, width=4 * S)

    # whiskers
    for side in (-1, 1):
        for k, (dy, tilt) in enumerate((( -6, -14), (8, 0), (22, 14))):
            x0 = (512 + side * 150) * S
            y0 = (500 + dy) * S
            x1 = (512 + side * 268) * S
            y1 = (500 + dy + tilt) * S
            d.line([(x0, y0), (x1, y1)], fill=(120, 100, 90, 160), width=4 * S)

    paste(img, h)


def draw_daisy(img, cx, cy, r, rot=0.0):
    """One small white daisy with a yellow centre, at (cx, cy) in 1024 space."""
    lay = new_layer()
    d = ImageDraw.Draw(lay)
    cx *= S
    cy *= S
    r *= S
    for k in range(6):
        a = math.radians(rot + k * 60)
        px = cx + math.cos(a) * r * 0.62
        py = cy + math.sin(a) * r * 0.62
        d.ellipse([px - r * 0.42, py - r * 0.42, px + r * 0.42, py + r * 0.42],
                  fill=(255, 255, 255, 255))
    d.ellipse([cx - r * 0.42, cy - r * 0.42, cx + r * 0.42, cy + r * 0.42],
              fill=(255, 205, 60, 255))
    d.ellipse([cx - r * 0.2, cy - r * 0.2, cx + r * 0.2, cy + r * 0.2],
              fill=(240, 170, 30, 255))
    paste(img, lay)


def draw_crown(img):
    # daisy crown arcing over the forehead, tucked between the ears
    draw_daisy(img, 380, 232, 34, rot=10)
    draw_daisy(img, 448, 202, 38, rot=-8)
    draw_daisy(img, 520, 192, 40, rot=15)
    draw_daisy(img, 592, 204, 38, rot=-12)
    draw_daisy(img, 656, 234, 34, rot=6)
    # tiny leaves under the middle daisies
    lay = new_layer()
    d = ImageDraw.Draw(lay)
    for x, y, a in ((448, 232, -30), (520, 224, 10), (592, 234, 35)):
        d.ellipse([(x - 16) * S, (y - 7) * S, (x + 16) * S, (y + 7) * S],
                  fill=(110, 190, 110, 255))
    paste(img, lay)


# ------------------------------------------------------------- plush + paws
def draw_fish(img):
    """Smiling plush fish hugged against the kitten's chest."""
    f = new_layer()
    d = ImageDraw.Draw(f)
    # body (tilted slightly)
    d.ellipse([470 * S, 660 * S, 690 * S, 800 * S], fill=(126, 200, 227, 255))
    d.ellipse([470 * S, 660 * S, 690 * S, 800 * S], outline=(90, 160, 200, 255),
              width=5 * S)
    # tail
    poly(d, [(672 * S, 700 * S), (742 * S, 660 * S), (742 * S, 800 * S),
             (672 * S, 760 * S)], fill=(90, 160, 200, 255))
    poly(d, [(676 * S, 706 * S), (726 * S, 678 * S), (726 * S, 782 * S),
             (676 * S, 754 * S)], fill=(126, 200, 227, 255))
    # belly
    d.ellipse([500 * S, 720 * S, 640 * S, 795 * S], fill=(205, 238, 250, 255))
    # top fin
    d.pieslice([540 * S, 630 * S, 620 * S, 690 * S], start=180, end=360,
               fill=(90, 160, 200, 255))
    # happy closed eyes + smile + cheek
    arc(d, [516 * S, 690 * S, 548 * S, 716 * S], 180, 360, fill=DARK, width=6 * S)
    arc(d, [560 * S, 700 * S, 606 * S, 736 * S], 0, 180, fill=DARK, width=6 * S)
    d.ellipse([500 * S, 716 * S, 524 * S, 734 * S], fill=(255, 150, 170, 160))
    # stitched seam dots along the body
    for x in range(500, 660, 26):
        d.ellipse([(x - 3) * S, 668 * S, (x + 3) * S, 674 * S],
                  fill=(90, 160, 200, 200))
    paste(img, f)


def draw_paws(img):
    p = new_layer()
    d = ImageDraw.Draw(p)
    # left paw hugging the fish from the left
    d.ellipse([448 * S, 700 * S, 522 * S, 776 * S], fill=CREAM)
    d.ellipse([448 * S, 700 * S, 522 * S, 776 * S], outline=(220, 190, 160, 255),
              width=4 * S)
    # right paw hugging the fish from the right
    d.ellipse([636 * S, 706 * S, 710 * S, 782 * S], fill=CREAM)
    d.ellipse([636 * S, 706 * S, 710 * S, 782 * S], outline=(220, 190, 160, 255),
              width=4 * S)
    # toe beans on the hugging paws
    for x in (470, 494, 660, 684):
        d.ellipse([(x - 7) * S, 742 * S, (x + 7) * S, 756 * S],
                  fill=PINK)
    paste(img, p)


def draw_wave(img):
    """The kitten's raised right paw, waving hello beside its head."""
    w = new_layer()
    d = ImageDraw.Draw(w)
    # arm from the body up to the raised paw
    d.line([(700 * S, 700 * S), (756 * S, 560 * S)], fill=CREAM, width=64 * S,
           joint="curve")
    # paw pad
    d.ellipse([716 * S, 470 * S, 812 * S, 566 * S], fill=CREAM)
    d.ellipse([716 * S, 470 * S, 812 * S, 566 * S],
              outline=(220, 190, 160, 255), width=4 * S)
    # three toe bumps on top of the paw
    for cx in (736, 764, 792):
        d.ellipse([(cx - 15) * S, 452 * S, (cx + 15) * S, 486 * S], fill=CREAM)
        d.ellipse([(cx - 15) * S, 452 * S, (cx + 15) * S, 486 * S],
                  outline=(220, 190, 160, 255), width=3 * S)
    # pink toe beans
    for cx in (736, 764, 792):
        d.ellipse([(cx - 6) * S, 528 * S, (cx + 6) * S, 542 * S], fill=PINK)
    # motion arcs to show the wave
    for rr, a in ((86, 200), (104, 170)):
        arc(d, [(764 - rr) * S, (470 - rr) * S, (764 + rr) * S, (470 + rr) * S],
            250, 330, fill=(255, 255, 255, 200), width=7 * S)
    paste(img, soft(w, 1 * S))


def draw_daisies_ground(img):
    draw_daisy(img, 250, 880, 22, rot=20)
    draw_daisy(img, 800, 900, 20, rot=-15)
    draw_daisy(img, 180, 830, 16, rot=5)


def draw_vignette(img):
    v = new_layer()
    d = ImageDraw.Draw(v)
    for i in range(60):
        t = i / 60
        a = int(46 * t * t)
        d.ellipse([-260 * S + i * 6 * S, -260 * S + i * 6 * S,
                   (1024 + 260) * S - i * 6 * S, (1024 + 260) * S - i * 6 * S],
                  outline=(150, 80, 40, a), width=6 * S)
    paste(img, soft(v, 8 * S))


def main():
    img = Image.new("RGBA", (W, H), (255, 226, 178, 255))
    draw_background(img)
    draw_rug(img)
    draw_shadow(img)
    draw_body(img)
    draw_head(img)
    draw_crown(img)
    draw_fish(img)
    draw_paws(img)
    draw_wave(img)
    draw_daisies_ground(img)
    draw_vignette(img)
    img = img.convert("RGB").resize((1024, 1024), Image.LANCZOS)
    img.save("entry.png", format="PNG", optimize=True, compress_level=6)
    print("wrote entry.png 1024x1024")


if __name__ == "__main__":
    main()

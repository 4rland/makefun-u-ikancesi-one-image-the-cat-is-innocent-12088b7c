#!/usr/bin/env python3
"""One Image: The Cat Is Innocent.

A prim orange cat sits upright, eyes closed serenely, front paws neatly
together -- except one front paw is dipped in bright red paint, and a
trail of big red pawprints leads from a tipped-over paint can straight
to that paw. Drawn with PIL shapes, supersampled 2x for smooth edges.
"""
import os
from PIL import Image, ImageDraw

S = 2  # supersample factor; final image is 1024x1024


def sc(v):
    return int(v * S)


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def pawprint(d, cx, cy, r, angle_deg, color):
    """One big unmistakable pawprint: main pad + four toe beans."""
    import math
    a = math.radians(angle_deg)
    # main pad (ellipse approximated by rotated polygon)
    pts = []
    for t in range(0, 360, 10):
        th = math.radians(t)
        x, y = r * 1.15 * math.cos(th), r * 0.95 * math.sin(th)
        pts.append((sc(cx + x * math.cos(a) - y * math.sin(a)),
                    sc(cy + x * math.sin(a) + y * math.cos(a))))
    d.polygon(pts, fill=color)
    # toe beans in an arc ahead of the pad
    for off, dist, tr in [(-58, 1.7, 0.40), (-20, 2.0, 0.46),
                          (20, 2.0, 0.46), (58, 1.7, 0.40)]:
        th = a + math.radians(off - 90)
        tx, ty = cx + r * dist * math.cos(th), cy + r * dist * math.sin(th)
        d.ellipse(box(tx - r * tr, ty - r * tr * 1.25,
                      tx + r * tr, ty + r * tr * 1.25), fill=color)


def main():
    W = H = 1024
    img = Image.new("RGB", (W * S, H * S), (252, 240, 214))  # warm cream wall
    d = ImageDraw.Draw(img)

    RED = (224, 32, 40)
    DARKRED = (178, 18, 28)
    ORANGE = (244, 141, 42)
    ORANGE_D = (214, 108, 24)
    CREAM = (255, 243, 222)
    PINK = (244, 150, 160)
    INK = (52, 36, 28)
    FLOOR = (232, 204, 164)
    FLOOR_LINE = (196, 160, 110)

    # --- floor ---
    d.rectangle(box(0, 760, 1024, 1024), fill=FLOOR)
    d.rectangle(box(0, 752, 1024, 764), fill=FLOOR_LINE)

    # --- tipped paint can (left) ---
    # red spill pool under/around can mouth
    d.ellipse(box(60, 830, 430, 950), fill=RED)
    d.ellipse(box(300, 880, 520, 960), fill=RED)
    # can body lying on its side, mouth facing right-down
    d.polygon([(sc(110), sc(700)), (sc(300), sc(760)), (sc(280), sc(905)),
               (sc(90), sc(845))], fill=(170, 178, 190))
    d.polygon([(sc(110), sc(700)), (sc(300), sc(760)), (sc(292), sc(820)),
               (sc(102), sc(760))], fill=(205, 212, 222))
    # label stripe
    d.polygon([(sc(150), sc(724)), (sc(190), sc(736)), (sc(178), sc(878)),
               (sc(138), sc(866))], fill=RED)
    # open mouth ellipse with red paint inside
    d.ellipse(box(238, 742, 342, 918), fill=(120, 128, 142))
    d.ellipse(box(256, 762, 326, 898), fill=RED)
    d.ellipse(box(272, 788, 310, 872), fill=DARKRED)
    # drips from mouth into spill
    d.polygon([(sc(300), sc(880)), (sc(330), sc(880)), (sc(322), sc(940)),
               (sc(304), sc(940))], fill=RED)

    # (pawprint trail drawn later, in the floor foreground)

    # --- cat shadow ---
    d.ellipse(box(560, 905, 960, 975), fill=(214, 182, 132))

    # --- tail curling around right side ---
    d.arc(box(800, 640, 1010, 950), start=300, end=140, fill=ORANGE_D,
          width=sc(46))
    d.ellipse(box(806, 628, 862, 684), fill=ORANGE_D)  # tail tip

    # --- body: upright sitting pear shape ---
    d.ellipse(box(600, 470, 930, 950), fill=ORANGE)
    # haunches
    d.ellipse(box(575, 740, 745, 955), fill=ORANGE)
    d.ellipse(box(800, 740, 965, 955), fill=ORANGE)
    # cream belly
    d.ellipse(box(675, 590, 860, 930), fill=CREAM)
    # side stripes (short dashes on the flanks)
    for (x, y) in [(622, 600), (618, 665), (905, 600), (909, 665)]:
        d.line([sc(x), sc(y), sc(x + (34 if x < 765 else -34)), sc(y + 10)],
               fill=ORANGE_D, width=sc(15))

    # --- front legs: neat pair; LEFT (viewer right... ) ---
    # clean paw (viewer left of the pair)
    d.rounded_rectangle(box(700, 700, 762, 945), radius=sc(30), fill=ORANGE)
    d.ellipse(box(692, 905, 772, 958), fill=ORANGE)
    for tx in (716, 738):
        d.line([sc(tx), sc(922), sc(tx), sc(948)], fill=ORANGE_D, width=sc(6))
    # red-dipped paw (viewer right) -- the evidence
    d.rounded_rectangle(box(778, 700, 840, 945), radius=sc(30), fill=ORANGE)
    d.rectangle(box(778, 845, 840, 925), fill=RED)  # paint coating lower leg
    d.ellipse(box(768, 900, 852, 960), fill=RED)    # red paw
    for tx in (796, 820):
        d.line([sc(tx), sc(920), sc(tx), sc(950)], fill=DARKRED, width=sc(6))
    # paint drip from red paw
    d.ellipse(box(800, 952, 824, 982), fill=RED)
    d.ellipse(box(760, 958, 800, 982), fill=RED)

    # --- head ---
    # ears
    d.polygon([(sc(628), sc(330)), (sc(648), sc(168)), (sc(748), sc(268))],
              fill=ORANGE)
    d.polygon([(sc(902), sc(330)), (sc(882), sc(168)), (sc(782), sc(268))],
              fill=ORANGE)
    d.polygon([(sc(652), sc(300)), (sc(664), sc(208)), (sc(722), sc(272))],
              fill=PINK)
    d.polygon([(sc(878), sc(300)), (sc(866), sc(208)), (sc(808), sc(272))],
              fill=PINK)
    d.ellipse(box(605, 235, 925, 560), fill=ORANGE)
    # forehead stripes
    for x in (725, 765, 805):
        d.line([sc(x), sc(252), sc(x), sc(302)], fill=ORANGE_D, width=sc(14))
    # cream muzzle
    d.ellipse(box(690, 420, 845, 545), fill=CREAM)

    # serene closed eyes (curved lines), head turned slightly away (left)
    d.arc(box(648, 360, 728, 425), start=15, end=165, fill=INK, width=sc(11))
    d.arc(box(798, 360, 878, 425), start=15, end=165, fill=INK, width=sc(11))
    # nose + tiny smug mouth
    d.polygon([(sc(748), sc(448)), (sc(788), sc(448)), (sc(768), sc(472))],
              fill=(214, 84, 96))
    d.arc(box(730, 462, 768, 500), start=0, end=130, fill=INK, width=sc(7))
    d.arc(box(768, 462, 806, 500), start=50, end=180, fill=INK, width=sc(7))
    # whiskers
    for (x0, y0, x1, y1) in [(660, 450, 540, 428), (662, 478, 545, 482),
                             (664, 504, 560, 532), (876, 450, 996, 428),
                             (874, 478, 991, 482), (872, 504, 976, 532)]:
        d.line([sc(x0), sc(y0), sc(x1), sc(y1)], fill=(150, 120, 96),
               width=sc(6))
    # blush of innocence
    d.ellipse(box(640, 440, 700, 478), fill=(250, 190, 160))
    d.ellipse(box(836, 440, 896, 478), fill=(250, 190, 160))

    # --- pawprint trail in foreground: spill -> red paw, big & separated ---
    pawprint(d, 478, 900, 29, 58, RED)
    pawprint(d, 572, 968, 30, 78, RED)
    pawprint(d, 682, 930, 30, 62, RED)

    img = img.resize((W, H), Image.LANCZOS)
    out = "/output/entry.png" if os.path.isdir("/output") else "entry.png"
    img.save(out, "PNG", optimize=True)
    print(out)


if __name__ == "__main__":
    main()

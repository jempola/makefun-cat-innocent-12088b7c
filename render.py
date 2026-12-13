#!/usr/bin/env python3
"""Render entry.png: a perfectly innocent cat wearing the houseplant.

One visual gag, readable at thumbnail size: the plant that should be in
the toppled terracotta pot is now planted on the cat's head like a wig.
Bold flat shapes, warm cream background, no text.
"""
import math
from PIL import Image, ImageDraw

W = H = 1024
CREAM = (255, 243, 214)
CREAM_DARK = (248, 226, 183)
ORANGE = (245, 146, 52)
ORANGE_DARK = (217, 111, 30)
ORANGE_LIGHT = (255, 183, 102)
BELLY = (255, 236, 204)
PINK = (244, 143, 154)
INK = (62, 39, 26)
GREEN_DARK = (34, 112, 62)
GREEN = (52, 152, 84)
GREEN_LIGHT = (102, 192, 112)
TERRA = (196, 92, 56)
TERRA_DARK = (160, 66, 38)
TERRA_LIGHT = (220, 122, 76)
SOIL = (84, 55, 36)
SOIL_DARK = (60, 38, 24)
GOLD = (250, 193, 55)


def leaf(base, cx, cy, length, width, angle_deg, color):
    """Draw one pointed leaf centred at (cx, cy), rotated by angle_deg."""
    layer = Image.new("RGBA", (length * 2, width * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    # pointed-oval leaf: two arcs approximated by a polygon
    # broad, plump leaf: full in the middle, pointed at both ends
    pts = []
    for t in range(0, 181, 6):
        r = math.radians(t)
        x = length * math.cos(r)
        y = -width * (math.sin(r) ** 0.62)
        pts.append((length + x, width + y))
    for t in range(180, 361, 6):
        r = math.radians(t)
        x = length * math.cos(r)
        y = -width * (abs(math.sin(r)) ** 0.62) * -1
        pts.append((length + x, width + y))
    d.polygon(pts, fill=color + (255,))
    # short, subtle centre vein (never a pale stripe)
    vein = tuple(max(0, c - 42) for c in color) + (255,)
    d.line([(length - length * 0.55, width), (length + length * 0.62, width)],
           fill=vein, width=max(4, width // 11))
    rot = layer.rotate(angle_deg, resample=Image.BICUBIC, expand=True)
    base.alpha_composite(rot, (int(cx - rot.width / 2), int(cy - rot.height / 2)))


def main():
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    d = ImageDraw.Draw(img)

    # soft backdrop disc behind the cat (keeps silhouette bold)
    d.ellipse([112, 92, 912, 892], fill=CREAM_DARK)
    # floor shadow
    d.ellipse([172, 824, 892, 936], fill=(232, 204, 158))

    # ---- toppled pot (right side, mouth facing the cat) ----
    # body tapers from the wide mouth (left) to the base (right)
    d.polygon([(712, 648), (946, 700), (946, 862), (712, 900)], fill=TERRA)
    d.polygon([(712, 648), (946, 700), (946, 762), (712, 730)], fill=TERRA_LIGHT)
    d.polygon([(712, 648), (768, 656), (768, 892), (712, 900)], fill=TERRA_DARK)
    # rounded base so the pot reads as a whole object, not cropped
    d.ellipse([898, 692, 972, 870], fill=TERRA_DARK)
    d.ellipse([912, 710, 962, 852], fill=TERRA)
    # open mouth: dark soil ellipse the plant clearly escaped from
    d.ellipse([648, 632, 772, 916], fill=TERRA_DARK)
    d.ellipse([670, 652, 750, 896], fill=SOIL_DARK)
    d.ellipse([688, 690, 734, 858], fill=SOIL)

    # soil spill pouring out of the mouth, toward the cat's paw
    d.ellipse([548, 818, 762, 902], fill=SOIL)
    d.ellipse([606, 796, 742, 872], fill=SOIL_DARK)
    for (x, y, r) in [(540, 862, 15), (776, 884, 13), (700, 900, 11),
                      (584, 900, 10), (508, 892, 9), (636, 908, 8)]:
        d.ellipse([x - r, y - r, x + r, y + r], fill=SOIL)
    # a couple of escaped leaves on the soil
    leaf(img, 648, 856, 46, 20, 16, GREEN)
    leaf(img, 728, 882, 40, 17, -24, GREEN_DARK)
    d = ImageDraw.Draw(img)

    # ---- tail curled neatly around the left side ----
    d.arc([178, 636, 560, 940], start=52, end=196, fill=ORANGE_DARK, width=62)
    d.arc([178, 636, 560, 940], start=52, end=196, fill=ORANGE, width=46)
    d.arc([196, 654, 542, 922], start=150, end=196, fill=ORANGE_DARK, width=46)

    # ---- body: sitting upright, composed ----
    d.polygon([(300, 872), (330, 560), (388, 470), (560, 470),
               (618, 560), (648, 872)], fill=ORANGE)
    d.ellipse([296, 742, 652, 896], fill=ORANGE)               # haunches
    d.ellipse([378, 560, 570, 876], fill=BELLY)                # chest / belly
    # haunch stripes, kept inside the body silhouette
    for (x, y) in [(348, 700), (344, 756), (600, 700), (604, 756)]:
        d.rounded_rectangle([x - 26, y - 10, x + 26, y + 10], 10, fill=ORANGE_DARK)
    # front legs straight down, paws folded together primly
    d.rounded_rectangle([404, 668, 468, 876], 30, fill=ORANGE)
    d.rounded_rectangle([480, 668, 544, 876], 30, fill=ORANGE)
    d.ellipse([398, 830, 476, 884], fill=ORANGE_LIGHT)         # left paw
    d.ellipse([472, 830, 550, 884], fill=ORANGE_LIGHT)         # right paw
    d.line([(437, 842), (437, 872)], fill=ORANGE_DARK, width=6)
    d.line([(511, 842), (511, 872)], fill=ORANGE_DARK, width=6)
    # side feet peeking out
    d.ellipse([262, 828, 372, 886], fill=ORANGE)
    d.ellipse([576, 828, 686, 886], fill=ORANGE)
    # soil spill in FRONT of the right foot, so the evidence stays visible
    d.ellipse([584, 856, 776, 916], fill=SOIL)
    d.ellipse([640, 842, 756, 900], fill=SOIL_DARK)
    for (x, y, r) in [(572, 892, 11), (788, 900, 10), (700, 914, 9)]:
        d.ellipse([x - r, y - r, x + r, y + r], fill=SOIL)

    # ---- head ----
    # ears poking out sideways, clear of the plant wig
    d.polygon([(312, 468), (262, 296), (428, 372)], fill=ORANGE)
    d.polygon([(636, 468), (686, 296), (520, 372)], fill=ORANGE)
    d.polygon([(322, 424), (296, 330), (396, 380)], fill=PINK)
    d.polygon([(626, 424), (652, 330), (552, 380)], fill=PINK)
    d.ellipse([298, 312, 650, 592], fill=ORANGE)               # head
    d.ellipse([372, 452, 576, 592], fill=BELLY)                # muzzle patch
    # (forehead stripes are hidden under the plant — none drawn)
    # cheek stripes
    for (x, y, s) in [(330, 478, 1), (618, 478, -1)]:
        for dy in (0, 34):
            d.line([(x, y + dy), (x + 44 * s, y + dy + 8)],
                   fill=ORANGE_DARK, width=11)

    # serene closed eyes: calm downward arcs
    d.arc([368, 428, 452, 492], start=15, end=165, fill=INK, width=13)
    d.arc([496, 428, 580, 492], start=15, end=165, fill=INK, width=13)
    # tiny nose + smug little smile
    d.polygon([(458, 498), (490, 498), (474, 518)], fill=PINK)
    d.arc([438, 500, 474, 540], start=20, end=150, fill=INK, width=8)
    d.arc([474, 500, 510, 540], start=30, end=160, fill=INK, width=8)
    # blush: the picture of innocence
    d.ellipse([344, 500, 402, 532], fill=(252, 176, 152))
    d.ellipse([546, 500, 604, 532], fill=(252, 176, 152))
    # whiskers
    for (x0, y0, x1, y1) in [(392, 512, 292, 492), (392, 532, 296, 538),
                             (556, 512, 656, 492), (556, 532, 652, 538)]:
        d.line([(x0, y0), (x1, y1)], fill=(150, 110, 80), width=6)

    # ---- THE PLANT, planted on the cat's head like a wig ----
    # a mound of soil right on the crown, crumbs dusting the fur
    d.ellipse([386, 282, 562, 356], fill=SOIL)
    d.ellipse([416, 294, 532, 344], fill=SOIL_DARK)
    for (x, y, r) in [(428, 314, 9), (474, 304, 11), (520, 316, 9),
                      (398, 352, 7), (552, 352, 7), (474, 356, 6)]:
        d.ellipse([x - r, y - r, x + r, y + r], fill=SOIL)
    # stems rising from the soil mound
    for (x1, y1) in [(356, 222), (414, 168), (474, 148), (534, 168), (592, 222)]:
        d.line([(474, 308), (x1, y1)], fill=GREEN_DARK, width=13)
    # big plump leaves radiating like a bushy wig — the unmistakable clue
    leaf(img, 322, 252, 104, 52, 24, GREEN_DARK)
    leaf(img, 626, 252, 104, 52, 156, GREEN_DARK)
    leaf(img, 376, 168, 108, 54, 52, GREEN)
    leaf(img, 572, 168, 108, 54, 128, GREEN)
    leaf(img, 474, 132, 112, 56, 90, GREEN_LIGHT)
    leaf(img, 430, 214, 88, 44, 74, GREEN_LIGHT)
    leaf(img, 522, 214, 88, 44, 106, GREEN)
    leaf(img, 352, 302, 72, 36, -14, GREEN)
    leaf(img, 596, 302, 72, 36, 194, GREEN)
    d = ImageDraw.Draw(img)
    # one leaf drooping over the forehead, undeniably worn
    leaf(img, 540, 348, 62, 30, -58, GREEN_LIGHT)
    d = ImageDraw.Draw(img)

    # tiny tilted halo tucked above the leaves — a little too innocent
    halo = Image.new("RGBA", (210, 96), (0, 0, 0, 0))
    hd = ImageDraw.Draw(halo)
    hd.ellipse([12, 16, 198, 80], outline=GOLD + (255,), width=18)
    halo = halo.rotate(10, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(halo, (612, 78))

    img.convert("RGB").save("entry.png", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()

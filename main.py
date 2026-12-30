"""One image: the cat who definitely didn't touch the sofa.

Draws a 1024x1024 PNG with Pillow: an orange cat sitting
upright beside a teal sofa, halo-innocent, while the sofa
tells on it -- claw marks down the armrest, a cat-shaped
dent and fur tufts on the cushion, one cushion toppled on
the floor, and a trail of paw prints leading to the cat.
Writes /output/entry.png.
"""
import os

from PIL import Image, ImageDraw

W = H = 1024
WALL = (246, 231, 205)
FLOOR = (196, 154, 110)
SOFA = (38, 122, 128)
SOFA_DARK = (28, 94, 100)
CUSHION = (52, 146, 152)
CAT = (238, 145, 52)
CAT_LIGHT = (252, 205, 150)
DARK = (52, 40, 34)


def draw_sofa(d: ImageDraw.ImageDraw) -> None:
    # backrest, seat, armrests, legs
    d.rounded_rectangle([120, 300, 760, 560], 60, fill=SOFA)
    d.rounded_rectangle([150, 520, 730, 680], 40, fill=CUSHION)
    d.rounded_rectangle([90, 430, 230, 720], 55, fill=SOFA_DARK)
    d.rounded_rectangle([650, 430, 790, 720], 55, fill=SOFA_DARK)
    d.line([440, 330, 440, 540], fill=SOFA_DARK, width=8)
    for x in (170, 680):
        d.rectangle([x, 720, x + 34, 790], fill=DARK)
    # cat-shaped dent pressed into the right seat cushion
    d.ellipse([470, 545, 660, 650], fill=SOFA_DARK)
    d.ellipse([520, 505, 610, 580], fill=SOFA_DARK)
    d.polygon([(535, 520), (545, 480), (570, 512)], fill=SOFA_DARK)
    d.polygon([(575, 512), (600, 480), (605, 522)], fill=SOFA_DARK)
    # claw marks shredded down the right armrest
    for i in range(5):
        x = 672 + i * 22
        d.line([x, 470, x - 14, 640], fill=(240, 235, 210), width=7)
        d.line([x + 6, 470, x - 8, 640], fill=DARK, width=2)
    # fur tufts all over the seat
    for cx, cy in [(260, 575), (340, 620), (420, 565), (560, 600),
                   (640, 640), (300, 645), (480, 635)]:
        for dx, dy in [(-16, 6), (0, -10), (16, 6), (-8, 12), (10, 12)]:
            d.line([cx, cy, cx + dx, cy + dy], fill=CAT_LIGHT, width=5)
    # toppled cushion on the floor
    d.rounded_rectangle([250, 800, 520, 900], 35, fill=CUSHION)
    d.line([285, 825, 485, 875], fill=SOFA_DARK, width=6)
    for i in range(4):
        x = 320 + i * 45
        d.line([x, 815, x - 20, 880], fill=(240, 235, 210), width=6)


def draw_cat(d: ImageDraw.ImageDraw) -> None:
    # tail curled around, body sitting upright at right of sofa
    d.arc([800, 720, 985, 880], 300, 140, fill=CAT, width=34)
    d.ellipse([800, 560, 965, 845], fill=CAT)
    d.ellipse([845, 640, 925, 825], fill=CAT_LIGHT)
    # front legs straight down, paws together: the innocent sit
    d.rounded_rectangle([838, 720, 878, 855], 18, fill=CAT)
    d.rounded_rectangle([892, 720, 932, 855], 18, fill=CAT)
    d.ellipse([830, 838, 885, 868], fill=CAT_LIGHT)
    d.ellipse([888, 838, 943, 868], fill=CAT_LIGHT)
    # head with ears
    d.polygon([(822, 470), (838, 385), (892, 448)], fill=CAT)
    d.polygon([(920, 448), (958, 385), (962, 478)], fill=CAT)
    d.polygon([(838, 452), (848, 408), (878, 442)], fill=(250, 180, 175))
    d.polygon([(932, 442), (952, 408), (954, 458)], fill=(250, 180, 175))
    d.ellipse([805, 430, 975, 610], fill=CAT)
    # stripes
    for x in (860, 890, 920):
        d.line([x, 438, x, 468], fill=(205, 105, 30), width=9)
    # wide innocent eyes looking up and away from the sofa
    for cx in (855, 925):
        d.ellipse([cx - 26, 488, cx + 26, 545], fill=(255, 255, 255))
        d.ellipse([cx + 2, 492, cx + 24, 522], fill=DARK)
        d.ellipse([cx + 12, 496, cx + 20, 506], fill=(255, 255, 255))
    # raised brows, tiny mouth, whiskers
    d.arc([828, 462, 882, 500], 200, 330, fill=DARK, width=6)
    d.arc([898, 462, 952, 500], 210, 340, fill=DARK, width=6)
    d.polygon([(882, 545), (898, 545), (890, 558)], fill=(240, 120, 130))
    d.arc([868, 548, 890, 570], 20, 160, fill=DARK, width=5)
    d.arc([890, 548, 912, 570], 20, 160, fill=DARK, width=5)
    for dy in (-12, 0, 12):
        d.line([812, 545 + dy, 748, 535 + dy * 2], fill=DARK, width=4)
        d.line([968, 545 + dy, 1005, 535 + dy * 2], fill=DARK, width=4)
    # a single tuft of sofa stuffing stuck to one paw
    for dx, dy in [(-14, -8), (0, -16), (14, -8), (0, 4)]:
        d.line([858, 850, 858 + dx, 850 + dy], fill=(255, 250, 235), width=6)
    # halo of innocence
    d.ellipse([845, 330, 935, 362], outline=(245, 195, 60), width=10)


def draw_paw_trail(d: ImageDraw.ImageDraw) -> None:
    # paw prints from the sofa straight to the cat
    for cx, cy in [(600, 905), (680, 875), (745, 905), (805, 878)]:
        d.ellipse([cx - 17, cy - 12, cx + 17, cy + 14], fill=(160, 120, 82))
        for dx in (-20, -7, 7, 20):
            d.ellipse([cx + dx - 6, cy - 30, cx + dx + 6, cy - 16],
                      fill=(160, 120, 82))


def main() -> None:
    img = Image.new("RGB", (W, H), WALL)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 760, W, H], fill=FLOOR)
    d.line([0, 760, W, 760], fill=(170, 130, 90), width=6)
    # framed picture hanging crooked behind the sofa
    d.rectangle([300, 110, 560, 280], fill=(255, 252, 240),
                outline=DARK, width=10)
    d.ellipse([385, 140, 475, 230], fill=(245, 195, 60))
    d.polygon([(320, 280), (430, 190), (540, 280)], fill=(120, 165, 110))
    draw_sofa(d)
    draw_paw_trail(d)
    draw_cat(d)
    os.makedirs("/output", exist_ok=True)
    img.save("/output/entry.png", optimize=True)
    print("wrote /output/entry.png (1024x1024)")


if __name__ == "__main__":
    main()

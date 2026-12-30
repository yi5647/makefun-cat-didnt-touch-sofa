"""One image: the cat who definitely didn't touch the sofa.

Pure-stdlib drawing (no Pillow in the grader): a small
raster canvas with rect/ellipse/polygon/line primitives,
encoded as a 1024x1024 PNG via zlib. An orange cat sits
halo-innocent beside a teal sofa while claw marks, a
cat-shaped dent, fur tufts, a toppled cushion and a paw
trail tell on it. Writes /output/entry.png.
"""
import os
import struct
import zlib

W = H = 1024
WALL = (246, 231, 205)
FLOOR = (196, 154, 110)
SOFA = (38, 122, 128)
SOFA_DARK = (28, 94, 100)
CUSHION = (52, 146, 152)
CAT = (238, 145, 52)
CAT_LIGHT = (252, 205, 150)
DARK = (52, 40, 34)
WHITE = (255, 255, 255)
CREAM = (240, 235, 210)
GOLD = (245, 195, 60)
PINK = (250, 180, 175)

canvas = bytearray(W * H * 3)


def put(x, y, color):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        canvas[i:i + 3] = bytes(color)


def rect(x0, y0, x1, y1, color):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            put(x, y, color)


def ellipse(cx, cy, rx, ry, color):
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                put(x, y, color)


def ring(cx, cy, rx, ry, color, width=8):
    for y in range(cy - ry - width, cy + ry + width + 1):
        for x in range(cx - rx - width, cx + rx + width + 1):
            v = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2
            if 0.72 <= v <= 1.28:
                put(x, y, color)


def line(x0, y0, x1, y1, color, width=5):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    r = width // 2
    for s in range(steps + 1):
        x = x0 + (x1 - x0) * s // steps
        y = y0 + (y1 - y0) * s // steps
        ellipse(x, y, r, r, color)


def polygon(points, color):
    ys = [p[1] for p in points]
    for y in range(min(ys), max(ys) + 1):
        nodes = []
        for i in range(len(points)):
            x0, y0 = points[i]
            x1, y1 = points[(i + 1) % len(points)]
            if (y0 <= y < y1) or (y1 <= y < y0):
                nodes.append(x0 + (y - y0) * (x1 - x0) // (y1 - y0))
        nodes.sort()
        for i in range(0, len(nodes) - 1, 2):
            rect(nodes[i], y, nodes[i + 1] + 1, y + 1, color)


def draw_sofa():
    rect(120, 300, 760, 560, SOFA)
    rect(150, 520, 730, 680, CUSHION)
    rect(90, 430, 230, 720, SOFA_DARK)
    rect(650, 430, 790, 720, SOFA_DARK)
    line(440, 330, 440, 540, SOFA_DARK, 8)
    rect(170, 720, 204, 790, DARK)
    rect(680, 720, 714, 790, DARK)
    # cat-shaped dent in the right seat cushion
    ellipse(565, 598, 95, 52, SOFA_DARK)
    ellipse(565, 542, 45, 38, SOFA_DARK)
    polygon([(535, 520), (545, 480), (570, 512)], SOFA_DARK)
    polygon([(575, 512), (600, 480), (605, 522)], SOFA_DARK)
    # claw marks down the right armrest
    for i in range(5):
        x = 672 + i * 22
        line(x, 470, x - 14, 640, CREAM, 7)
    # fur tufts on the seat
    for cx, cy in [(260, 575), (340, 620), (420, 565), (560, 600),
                   (640, 640), (300, 645), (480, 635)]:
        for dx, dy in [(-16, 6), (0, -10), (16, 6), (-8, 12), (10, 12)]:
            line(cx, cy, cx + dx, cy + dy, CAT_LIGHT, 5)
    # toppled cushion on the floor
    rect(250, 800, 520, 900, CUSHION)
    line(285, 825, 485, 875, SOFA_DARK, 6)
    for i in range(4):
        x = 320 + i * 45
        line(x, 815, x - 20, 880, CREAM, 6)


def draw_cat():
    ellipse(882, 702, 82, 142, CAT)          # body
    ellipse(885, 732, 40, 92, CAT_LIGHT)     # belly
    rect(838, 720, 878, 855, CAT)            # front legs
    rect(892, 720, 932, 855, CAT)
    ellipse(858, 853, 28, 15, CAT_LIGHT)     # paws
    ellipse(916, 853, 28, 15, CAT_LIGHT)
    polygon([(822, 470), (838, 385), (892, 448)], CAT)   # ears
    polygon([(920, 448), (958, 385), (962, 478)], CAT)
    polygon([(838, 452), (848, 408), (878, 442)], PINK)
    polygon([(932, 442), (952, 408), (954, 458)], PINK)
    ellipse(890, 520, 85, 90, CAT)           # head
    for x in (860, 890, 920):                # stripes
        line(x, 438, x, 468, (205, 105, 30), 9)
    for cx in (855, 925):                    # wide innocent eyes
        ellipse(cx, 516, 26, 29, WHITE)
        ellipse(cx + 13, 507, 11, 15, DARK)
        ellipse(cx + 16, 501, 4, 5, WHITE)
    line(832, 472, 878, 464, DARK, 6)        # raised brows
    line(902, 464, 948, 472, DARK, 6)
    polygon([(882, 545), (898, 545), (890, 558)], (240, 120, 130))
    line(872, 562, 888, 570, DARK, 5)        # tiny mouth
    line(892, 570, 908, 562, DARK, 5)
    for dy in (-12, 0, 12):                  # whiskers
        line(812, 545 + dy, 748, 535 + dy * 2, DARK, 4)
        line(968, 545 + dy, 1005, 535 + dy * 2, DARK, 4)
    for dx, dy in [(-14, -8), (0, -16), (14, -8)]:  # stuffing on paw
        line(858, 850, 858 + dx, 850 + dy, (255, 250, 235), 6)
    ring(890, 346, 45, 16, GOLD, 8)          # halo


def draw_paw_trail():
    for cx, cy in [(600, 905), (680, 875), (745, 905), (805, 878)]:
        ellipse(cx, cy, 17, 13, (160, 120, 82))
        for dx in (-20, -7, 7, 20):
            ellipse(cx + dx, cy - 23, 6, 7, (160, 120, 82))


def encode_png(path):
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        raw.extend(canvas[y * W * 3:(y + 1) * W * 3])

    def chunk(kind, data):
        return (struct.pack(">I", len(data)) + kind + data
                + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF))

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(bytes(raw), 6))
           + chunk(b"IEND", b""))
    with open(path, "wb") as fh:
        fh.write(png)


def main():
    rect(0, 0, W, H, WALL)
    rect(0, 760, W, H, FLOOR)
    line(0, 760, W, 760, (170, 130, 90), 6)
    rect(300, 110, 560, 280, (255, 252, 240))  # picture frame
    ellipse(430, 185, 45, 45, GOLD)
    polygon([(320, 280), (430, 190), (540, 280)], (120, 165, 110))
    draw_sofa()
    draw_paw_trail()
    draw_cat()
    os.makedirs("/output", exist_ok=True)
    encode_png("/output/entry.png")
    os.chmod("/output/entry.png", 0o644)
    print("wrote /output/entry.png (1024x1024)")


if __name__ == "__main__":
    main()

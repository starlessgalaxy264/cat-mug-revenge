"""Innocent cat beside a knocked-over mug. Pure standard library PNG.

No third-party imports: the previous entry's run did not complete in the
final sandbox, so this version depends only on zlib/struct/os.
"""

import math
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def set_px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(c)


def rect(x0, y0, x1, y1, c):
    for y in range(max(0, y0), min(H, y1)):
        row = y * W * 3
        for x in range(max(0, x0), min(W, x1)):
            i = row + x * 3
            px[i:i + 3] = bytes(c)


def ellipse(cx, cy, rx, ry, c):
    for y in range(cy - ry, cy + ry + 1):
        if not 0 <= y < H:
            continue
        t = (y - cy) / ry
        dx = int(rx * (1 - t * t) ** 0.5)
        rect(cx - dx, y, cx + dx + 1, y + 1, c)


def circle(cx, cy, r, c):
    ellipse(cx, cy, r, r, c)


def tri(p1, p2, p3, c):
    (x1, y1), (x2, y2), (x3, y3) = p1, p2, p3
    for y in range(min(y1, y2, y3), max(y1, y2, y3) + 1):
        xs = []
        for (ax, ay), (bx, by) in ((p1, p2), (p2, p3), (p3, p1)):
            if ay != by and min(ay, by) <= y <= max(ay, by):
                xs.append(ax + (bx - ax) * (y - ay) / (by - ay))
        if len(xs) >= 2:
            rect(int(min(xs)), y, int(max(xs)) + 1, y + 1, c)


def line(x0, y0, x1, y1, c, w=6):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        circle(int(x0 + (x1 - x0) * s / steps),
               int(y0 + (y1 - y0) * s / steps), w // 2, c)


def draw():
    # wall, window, counter
    rect(0, 0, W, 700, (250, 238, 214))
    rect(90, 80, 430, 470, (176, 216, 240))
    rect(90, 80, 430, 105, (255, 255, 255))
    rect(90, 445, 430, 470, (255, 255, 255))
    rect(245, 80, 272, 470, (255, 255, 255))
    circle(150, 160, 42, (255, 214, 90))          # sun
    ellipse(340, 170, 70, 28, (255, 255, 255))    # cloud
    rect(0, 700, W, H, (196, 138, 92))            # counter
    rect(0, 700, W, 728, (222, 168, 116))

    # coffee spill with paw print trail
    ellipse(720, 880, 240, 62, (92, 52, 28))
    ellipse(560, 905, 120, 40, (110, 64, 34))
    for cx, cy in ((470, 930), (410, 905), (355, 935)):
        ellipse(cx, cy, 20, 14, (92, 52, 28))
        for dx in (-18, 0, 18):
            circle(cx + dx, cy - 22, 7, (92, 52, 28))

    # knocked-over blue mug on its side, coffee pouring out
    rect(660, 770, 880, 880, (52, 110, 200))
    ellipse(880, 825, 34, 55, (36, 84, 160))      # mug base
    ellipse(662, 825, 30, 55, (30, 70, 140))      # opening
    ellipse(662, 825, 20, 42, (70, 38, 20))       # coffee inside
    for r in (58, 46, 34):                        # handle arcs
        for a in range(0, 181, 4):
            x = int(770 + r * math.cos(math.radians(a)))
            y = int(770 - r * math.sin(math.radians(a)) * 0.8)
            circle(x, y, 9, (52, 110, 200))
    rect(690, 790, 850, 812, (120, 175, 235))     # mug stripe

    # cream cat sitting upright, total innocence
    cream = (252, 240, 218)
    shade = (238, 218, 188)
    ellipse(330, 760, 185, 210, cream)            # body
    ellipse(330, 820, 120, 140, (255, 250, 238))  # chest
    circle(330, 470, 165, cream)                  # head
    tri((205, 400), (235, 235), (320, 340), cream)   # ears
    tri((455, 400), (425, 235), (340, 340), cream)
    tri((228, 380), (248, 282), (300, 345), (140, 190, 240))
    tri((432, 380), (412, 282), (360, 345), (140, 190, 240))
    # halo of innocence
    for a in range(0, 360, 3):
        x = int(330 + 120 * math.cos(math.radians(a)))
        y = int(215 + 30 * math.sin(math.radians(a)))
        circle(x, y, 10, (255, 205, 60))
    # face: wide innocent eyes looking away from mug
    for cx in (268, 392):
        circle(cx, 465, 34, (255, 255, 255))
        circle(cx - 12, 458, 17, (40, 90, 60))
        circle(cx - 12, 458, 8, (20, 20, 20))
        circle(cx - 18, 450, 5, (255, 255, 255))
    tri((318, 522), (342, 522), (330, 538), (240, 130, 150))  # nose
    line(330, 538, 330, 552, (120, 80, 70), 5)
    line(330, 552, 306, 566, (120, 80, 70), 5)
    line(330, 552, 354, 566, (120, 80, 70), 5)
    for dy in (-14, 0, 14):                       # whiskers
        line(240, 530 + dy, 130, 515 + dy * 2, (200, 185, 165), 4)
        line(420, 530 + dy, 530, 515 + dy * 2, (200, 185, 165), 4)
    ellipse(215, 545, 34, 20, (250, 200, 195))    # blush
    ellipse(445, 545, 34, 20, (250, 200, 195))
    # blue bell collar
    rect(240, 612, 420, 648, (52, 110, 200))
    circle(330, 662, 26, (255, 205, 60))
    circle(330, 670, 7, (180, 140, 30))
    # front paws neatly together, tail curled with blue tip
    ellipse(272, 945, 52, 30, shade)
    ellipse(388, 945, 52, 30, shade)
    for a in range(215, 325, 4):
        x = int(330 + 215 * math.cos(math.radians(a)))
        y = int(880 + 95 * math.sin(math.radians(a)))
        circle(x, y, 26, cream)
    circle(140, 935, 30, (140, 190, 240))
    # raised paw of denial
    ellipse(520, 640, 42, 78, cream)
    circle(520, 565, 40, cream)
    for dx in (-24, 0, 24):
        circle(520 + dx, 532, 13, (250, 200, 195))


def write_png(path):
    raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3])
                   for y in range(H))

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 9))
           + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(png)


def main():
    draw()
    os.makedirs("/output", exist_ok=True)
    write_png("/output/entry.png")


if __name__ == "__main__":
    main()

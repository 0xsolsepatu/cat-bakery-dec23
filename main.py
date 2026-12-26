"""A cat secretly running a Christmas bakery: one original 1024x1024 picture."""
import math
import os
import struct
import zlib

SS = 2
W = 1024 * SS
H = 1024 * SS
buf = bytearray(W * H * 3)


def set_px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        buf[i:i + 3] = bytes(c)


def box(x0, y0, x1, y1, c):
    for y in range(int(y0 * SS), int(y1 * SS)):
        for x in range(int(x0 * SS), int(x1 * SS)):
            set_px(x, y, c)


def oval(cx, cy, rx, ry, c):
    for y in range(int((cy - ry) * SS), int((cy + ry) * SS) + 1):
        for x in range(int((cx - rx) * SS), int((cx + rx) * SS) + 1):
            dx = (x / SS - cx) / rx
            dy = (y / SS - cy) / ry
            if dx * dx + dy * dy <= 1:
                set_px(x, y, c)


def hoop(cx, cy, rx, ry, thick, c):
    for y in range(int((cy - ry) * SS), int((cy + ry) * SS) + 1):
        for x in range(int((cx - rx) * SS), int((cx + rx) * SS) + 1):
            dx = (x / SS - cx) / rx
            dy = (y / SS - cy) / ry
            d = dx * dx + dy * dy
            if d <= 1 and d >= (1 - thick / max(rx, ry)) ** 2:
                set_px(x, y, c)


def shape(points, c):
    ys = [p[1] for p in points]
    for y in range(int(min(ys) * SS), int(max(ys) * SS) + 1):
        yy = y / SS
        nodes = []
        for i in range(len(points)):
            x1, y1 = points[i]
            x2, y2 = points[(i + 1) % len(points)]
            if (y1 <= yy < y2) or (y2 <= yy < y1):
                nodes.append(x1 + (yy - y1) * (x2 - x1) / (y2 - y1))
        nodes.sort()
        for i in range(0, len(nodes) - 1, 2):
            for x in range(int(nodes[i] * SS), int(nodes[i + 1] * SS) + 1):
                set_px(x, y, c)


def stroke(x1, y1, x2, y2, thick, c):
    steps = int(max(abs(x2 - x1), abs(y2 - y1)) * SS) + 1
    for i in range(steps + 1):
        t = i / steps
        oval(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t, thick, thick, c)


def path(points, thick, c):
    for i in range(len(points) - 1):
        stroke(points[i][0], points[i][1], points[i + 1][0], points[i + 1][1], thick, c)


# night bakery wall and wooden floor
for i in range(56):
    t = i / 55
    box(0, i * 13, 1024, i * 13 + 14,
        (int(88 - 22 * t), int(62 - 14 * t), int(74 - 10 * t)))
box(0, 728, 1024, 1024, (104, 66, 44))
for x in range(-160, 1200, 116):
    stroke(x, 1024, x + 220, 728, 3, (82, 50, 34))
# snowy window, right, moon and rooftops
box(742, 76, 978, 398, (66, 44, 34))
box(760, 94, 960, 380, (36, 48, 84))
oval(896, 150, 34, 34, (250, 240, 206))
oval(880, 140, 30, 30, (36, 48, 84))
shape([(760, 380), (830, 300), (900, 380)], (226, 234, 244))
shape([(852, 380), (922, 316), (960, 380)], (204, 218, 234))
for cx, cy in ((792, 140), (838, 196), (786, 246), (924, 238), (862, 120), (936, 300)):
    oval(cx, cy, 5, 5, (255, 255, 255))
box(852, 94, 866, 380, (66, 44, 34))
box(760, 228, 960, 242, (66, 44, 34))
# garland with lights across the top
path([(0, 66), (170, 118), (350, 70), (530, 122), (710, 72), (880, 118), (1024, 66)], 9, (44, 104, 62))
bulb_colors = [(244, 84, 70), (250, 196, 84), (110, 200, 150), (240, 140, 190)]
for i, cx in enumerate(range(60, 1000, 84)):
    cy = 92 + (26 if i % 2 else -4)
    oval(cx, cy, 13, 17, bulb_colors[i % 4])
    oval(cx - 4, cy - 6, 4, 5, (255, 255, 255))
# shelves of bread, left
for shelf_y in (252, 372):
    box(52, shelf_y, 352, shelf_y + 16, (128, 84, 50))
for cx in (104, 188, 272):
    oval(cx, 226, 44, 30, (222, 164, 92))
    for dx in (-22, 0, 22):
        stroke(cx + dx - 8, 210, cx + dx + 8, 222, 4, (178, 118, 62))
for cx in (96, 176, 256, 326):
    oval(cx, 348, 34, 26, (236, 186, 110))
    oval(cx, 338, 20, 12, (250, 214, 150))
for cx in (140, 300):
    box(cx - 20, 292, cx + 20, 356, (196, 120, 74))
    box(cx - 22, 282, cx + 22, 296, (140, 82, 48))
# glowing oven, left of cat
box(66, 470, 330, 748, (84, 78, 84))
box(66, 470, 330, 506, (104, 98, 104))
box(96, 536, 300, 690, (52, 34, 30))
box(110, 550, 286, 676, (244, 128, 52))
box(110, 606, 286, 676, (250, 168, 72))
for cx in (150, 198, 246):
    oval(cx, 638, 30, 18, (255, 222, 150))
    oval(cx, 632, 18, 10, (255, 244, 196))
for cx in (112, 162, 212, 262):
    oval(cx, 488, 13, 13, (52, 48, 52))
stroke(96, 522, 300, 522, 7, (150, 146, 150))
# little Christmas tree, far right
for i, (half, top) in enumerate(((96, 470), (78, 548), (58, 622))):
    shape([(906 - half, top + 130), (906 + half, top + 130), (906, top)], (40, 112, 66))
box(888, 726, 924, 776, (110, 70, 44))
oval(906, 458, 16, 16, (250, 206, 92))
for i, (cx, cy) in enumerate(((872, 560), (940, 584), (892, 648), (946, 676), (862, 700), (912, 612))):
    oval(cx, cy, 12, 12, bulb_colors[i % 4])
# counter across the bottom
box(0, 764, 1024, 1024, (140, 90, 56))
box(0, 738, 1024, 780, (196, 140, 88))
for x in range(36, 1024, 118):
    box(x, 816, x + 8, 1024, (118, 74, 46))
# flour dusting and paw prints on the counter
for cx, cy, rx in ((240, 806, 120), (560, 822, 150), (820, 800, 100)):
    oval(cx, cy, rx, 18, (246, 240, 226))
for cx, cy in ((300, 850), (392, 884), (660, 862), (752, 896)):
    oval(cx, cy, 17, 13, (252, 248, 238))
    for dx, dy in ((-22, -16), (-8, -24), (8, -24), (22, -16)):
        oval(cx + dx, cy + dy, 7, 9, (252, 248, 238))
# ---- the cat, standing on a stool behind the counter ----
FUR = (238, 158, 84)
STRIPE = (206, 116, 54)
CREAM = (252, 240, 218)
box(448, 690, 596, 716, (120, 76, 46))       # stool top
box(470, 716, 492, 800, (96, 60, 38))
box(552, 716, 574, 800, (96, 60, 38))
path([(372, 640), (300, 700), (286, 612), (330, 566)], 26, FUR)   # tail
for cx, cy in ((306, 668), (292, 612), (316, 576)):
    oval(cx, cy, 17, 13, STRIPE)
oval(522, 620, 150, 158, FUR)                # body
shape([(432, 520), (612, 520), (646, 768), (398, 768)], (250, 246, 236))  # apron
box(432, 520, 612, 552, (232, 222, 202))
stroke(452, 526, 486, 452, 11, (232, 222, 202))
stroke(592, 526, 558, 452, 11, (232, 222, 202))
box(472, 676, 572, 690, (206, 84, 70))       # apron pocket trim
oval(522, 716, 24, 18, (206, 84, 70))        # paw emblem
for dx, dy in ((-30, -20), (-10, -28), (10, -28), (30, -20)):
    oval(522 + dx, 716 + dy, 9, 11, (206, 84, 70))
# head with ears
shape([(408, 356), (420, 216), (506, 300)], FUR)
shape([(636, 356), (624, 216), (538, 300)], FUR)
shape([(434, 332), (442, 258), (488, 306)], (246, 182, 170))
shape([(610, 332), (602, 258), (556, 306)], (246, 182, 170))
oval(522, 388, 146, 132, FUR)
oval(522, 452, 92, 66, CREAM)
for dx in (-44, 0, 44):                      # forehead stripes
    stroke(522 + dx, 272, 522 + dx, 306, 9, STRIPE)
# chef hat, slightly crooked
oval(470, 238, 62, 52, (252, 250, 244))
oval(548, 226, 66, 56, (252, 250, 244))
oval(522, 196, 58, 48, (255, 253, 248))
box(438, 252, 606, 292, (244, 240, 230))
box(438, 280, 606, 292, (220, 212, 196))
# wide caught-in-the-act eyes glancing sideways
oval(468, 384, 30, 36, (255, 255, 255))
oval(576, 384, 30, 36, (255, 255, 255))
oval(482, 390, 14, 20, (46, 64, 44))
oval(590, 390, 14, 20, (46, 64, 44))
oval(486, 382, 5, 7, (255, 255, 255))
oval(594, 382, 5, 7, (255, 255, 255))
stroke(432, 332, 492, 322, 7, STRIPE)        # raised brows
stroke(612, 332, 552, 322, 7, STRIPE)
shape([(506, 438), (538, 438), (522, 456)], (232, 110, 120))  # nose
path([(522, 456), (522, 470), (500, 480)], 5, (150, 90, 66))
path([(522, 470), (544, 480)], 5, (150, 90, 66))
oval(522, 492, 13, 17, (240, 140, 150))      # tongue tip, mid-lick
for side in (-1, 1):                         # whiskers
    for dy in (-12, 4, 20):
        stroke(522 + side * 62, 448 + dy, 522 + side * 150, 438 + dy * 2, 4, (252, 248, 238))
oval(424, 448, 26, 15, (246, 178, 152))      # blush
oval(620, 448, 26, 15, (246, 178, 152))
# one paw holding a tray of croissants, other paw raised in a hush
stroke(622, 600, 742, 556, 40, FUR)
oval(752, 548, 46, 32, CREAM)
box(688, 512, 872, 528, (170, 176, 182))     # tray
for cx in (726, 786, 842):
    oval(cx, 492, 36, 24, (232, 172, 96))
    oval(cx - 30, 500, 16, 14, (214, 148, 78))
    oval(cx + 30, 500, 16, 14, (214, 148, 78))
    stroke(cx - 14, 478, cx + 14, 492, 5, (190, 124, 62))
path([(640, 470), (664, 420), (700, 392)], 8, (255, 252, 244))  # pastry steam
stroke(424, 600, 366, 512, 40, FUR)          # raised paw
oval(360, 496, 42, 36, CREAM)
for dx in (-24, 0, 24):
    stroke(360 + dx, 472, 360 + dx, 496, 4, (196, 158, 124))
# gingerbread house and mug on the counter
box(120, 650, 252, 762, (172, 108, 62))
shape([(104, 656), (268, 656), (186, 584)], (146, 86, 48))
box(168, 700, 204, 762, (110, 66, 38))
oval(186, 676, 17, 17, (250, 226, 170))
for cx in (128, 160, 214, 244):
    oval(cx, 646, 10, 10, (252, 248, 238))
box(806, 686, 884, 762, (196, 70, 62))
hoop(896, 724, 24, 30, 10, (196, 70, 62))
oval(845, 690, 38, 10, (250, 240, 222))
path([(830, 664), (816, 632), (834, 604)], 6, (255, 252, 244))
# rolling pin and flour sack
stroke(120, 884, 330, 884, 22, (222, 182, 128))
stroke(84, 884, 122, 884, 11, (160, 104, 62))
stroke(328, 884, 366, 884, 11, (160, 104, 62))
shape([(880, 842), (972, 842), (986, 968), (866, 968)], (232, 220, 196))
box(880, 842, 972, 868, (206, 192, 164))
oval(926, 916, 26, 20, (196, 120, 74))
for dx, dy in ((-34, -24), (-12, -34), (12, -34), (34, -24)):
    oval(926 + dx, 916 + dy, 10, 13, (196, 120, 74))


def shrink():
    out = bytearray(1024 * 1024 * 3)
    for y in range(1024):
        for x in range(1024):
            r = g = b = 0
            for dy in range(SS):
                base = ((y * SS + dy) * W + x * SS) * 3
                for dx in range(SS):
                    i = base + dx * 3
                    r += buf[i]
                    g += buf[i + 1]
                    b += buf[i + 2]
            o = (y * 1024 + x) * 3
            out[o] = r // (SS * SS)
            out[o + 1] = g // (SS * SS)
            out[o + 2] = b // (SS * SS)
    return bytes(out)


def save_png(path, raw):
    def chunk(kind, data):
        body = kind + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body) & 0xffffffff)
    scan = b"".join(b"\x00" + raw[y * 3072:(y + 1) * 3072] for y in range(1024))
    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", 1024, 1024, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(scan, 9))
           + chunk(b"IEND", b""))
    with open(path, "wb") as fh:
        fh.write(png)
    return len(png)


def main():
    os.makedirs("/output", exist_ok=True)
    size = save_png("/output/entry.png", shrink())
    print(f"entry.png 1024x1024 {size} bytes")


if __name__ == "__main__":
    main()

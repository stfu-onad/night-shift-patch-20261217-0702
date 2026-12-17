#!/usr/bin/env python3
"""Night Shift Operator: retro-futuristic mission patch, pure stdlib PNG."""
import math, os, struct, zlib

W = H = 1024
NAVY = (10, 18, 48); INK = (8, 10, 26); CREAM = (246, 231, 193)
ORANGE = (238, 108, 42); RED = (196, 48, 49); TEAL = (24, 145, 155)
GOLD = (245, 183, 49); SKY = (28, 52, 110); PALE = (255, 248, 220)
px = bytearray(W * H * 3)

def put(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3; px[i:i+3] = bytes(c)

def rect(x0, y0, x1, y1, c):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)): put(x, y, c)

def circle(cx, cy, r, c):
    for y in range(cy-r, cy+r+1):
        dx = int(math.sqrt(max(0, r*r-(y-cy)**2)))
        for x in range(cx-dx, cx+dx+1): put(x, y, c)

def ring(cx, cy, r0, r1, c):
    for y in range(cy-r1, cy+r1+1):
        for x in range(cx-r1, cx+r1+1):
            d = math.hypot(x-cx, y-cy)
            if r0 <= d <= r1: put(x, y, c)

def poly(points, c):
    xs = [p[0] for p in points]; ys = [p[1] for p in points]
    for y in range(min(ys), max(ys)+1):
        nodes = []
        for (x1, y1), (x2, y2) in zip(points, points[1:]+points[:1]):
            if (y1 <= y < y2) or (y2 <= y < y1):
                nodes.append(int(x1 + (y-y1)*(x2-x1)/(y2-y1)))
        nodes.sort()
        for a, b in zip(nodes[::2], nodes[1::2]):
            for x in range(a, b+1): put(x, y, c)

def line(x1, y1, x2, y2, w, c):
    steps = max(abs(x2-x1), abs(y2-y1), 1)
    for i in range(steps+1):
        circle(int(x1+(x2-x1)*i/steps), int(y1+(y2-y1)*i/steps), w//2, c)

# 5x7 bitmap font for the patch lettering
FONT = {
 'N':["10001","11001","10101","10011","10001","10001","10001"],
 'I':["01110","00100","00100","00100","00100","00100","01110"],
 'G':["01110","10001","10000","10111","10001","10001","01111"],
 'H':["10001","10001","10001","11111","10001","10001","10001"],
 'T':["11111","00100","00100","00100","00100","00100","00100"],
 'S':["01111","10000","10000","01110","00001","00001","11110"],
 'F':["11111","10000","10000","11110","10000","10000","10000"],
 'O':["01110","10001","10001","10001","10001","10001","01110"],
 'P':["11110","10001","10001","11110","10000","10000","10000"],
 'E':["11111","10000","10000","11110","10000","10000","11111"],
 'R':["11110","10001","10001","11110","10100","10010","10001"],
 'A':["01110","10001","10001","11111","10001","10001","10001"],
 '0':["01110","10001","10011","10101","11001","10001","01110"],
 '3':["11110","00001","00001","01110","00001","00001","11110"],
 ':':["00000","01100","01100","00000","01100","01100","00000"],
 ' ':["00000"]*7, '*':["00100","10101","01110","11111","01110","10101","00100"],
}
def text(s, cx, y, scale, c):
    w = len(s)*6*scale - scale; x = cx - w//2
    for ch in s:
        g = FONT[ch]
        for ry, row in enumerate(g):
            for rx, b in enumerate(row):
                if b == '1': rect(x+rx*scale, y+ry*scale, x+(rx+1)*scale, y+(ry+1)*scale, c)
        x += 6*scale

def star(cx, cy, r, c):
    poly([(cx,cy-r),(cx+r//4,cy-r//4),(cx+r,cy),(cx+r//4,cy+r//4),
          (cx,cy+r),(cx-r//4,cy+r//4),(cx-r,cy),(cx-r//4,cy-r//4)], c)

def draw():
    rect(0, 0, W, H, NAVY)
    # stitched outer patch
    circle(512, 512, 492, CREAM); circle(512, 512, 470, RED)
    circle(512, 512, 448, SKY)
    # retro sunset bands clipped by inner circle (drawn, then re-ring)
    for i, c in enumerate([GOLD, ORANGE, RED, (120, 40, 90)]):
        rect(64, 560+i*62, 960, 560+(i+1)*62, c)
    circle(512, 512, 448, SKY) if False else None
    # restore sky above horizon with band stripes only below centre
    # crescent moon, upper right
    circle(742, 268, 118, GOLD); circle(792, 232, 104, SKY)
    for sx, sy, r in [(210,210,26),(300,150,18),(620,150,20),(180,360,16),(850,430,18)]:
        star(sx, sy, r, PALE)
    # distant control towers / antenna skyline
    rect(120, 470, 190, 640, INK); rect(834, 450, 904, 640, INK)
    line(155, 470, 155, 390, 10, INK); line(869, 450, 869, 368, 10, INK)
    circle(155, 382, 16, RED); circle(869, 360, 16, RED)
    # operator robot: bold silhouette head + shoulders
    poly([(512,300),(700,430),(760,800),(264,800),(324,430)], INK)  # shoulders/hood
    circle(512, 470, 185, CREAM)                                    # helmet dome
    circle(512, 470, 158, TEAL)
    rect(392, 420, 632, 540, INK)                                   # visor
    circle(462, 478, 34, GOLD); circle(562, 478, 34, GOLD)          # eyes
    rect(462, 560, 562, 574, CREAM)                                 # mouth grille
    for gx in range(478, 560, 20): rect(gx, 548, gx+8, 586, INK)
    line(512, 312, 512, 205, 16, INK); circle(512, 190, 30, RED)    # antenna
    circle(512, 190, 13, PALE)
    rect(330, 455, 378, 560, ORANGE); rect(646, 455, 694, 560, ORANGE)  # ear pods
    # chest badge: tiny moon + stripe
    circle(512, 700, 58, CREAM); circle(512, 700, 46, NAVY)
    circle(500, 700, 30, GOLD); circle(516, 690, 26, NAVY)
    rect(360, 792, 664, 812, GOLD)
    # small orbiting satellite + chest control lights
    for a in range(200, 262, 3):
        t = math.radians(a)
        circle(int(512+268*math.cos(t)), int(470+150*math.sin(t)), 6, GOLD)
    circle(268, 402, 20, RED); circle(268, 402, 9, PALE)
    for i, c in enumerate([TEAL, GOLD, RED, TEAL]):
        circle(408+i*70, 752, 13, c)
    # lettering bands, sized to stay inside the patch circle
    rect(262, 104, 762, 176, INK); text("NIGHT SHIFT", 512, 118, 6, CREAM)
    rect(292, 842, 732, 914, INK); text("OPERATOR", 512, 856, 6, GOLD)
    text("* 03:00 *", 512, 922, 3, CREAM)
    # mask everything outside the inner circle, then clean rings
    for y in range(H):
        for x in range(W):
            if math.hypot(x-512, y-512) > 448: put(x, y, NAVY)
    ring(512, 512, 448, 470, RED); ring(512, 512, 470, 492, CREAM)
    ring(512, 512, 492, 500, INK)
    # stitch dashes on cream ring
    for a in range(0, 360, 9):
        t = math.radians(a)
        circle(int(512+481*math.cos(t)), int(512+481*math.sin(t)), 5, RED)

def png(path):
    raw = b''.join(b'\x00' + bytes(px[y*W*3:(y+1)*W*3]) for y in range(H))
    def chunk(tag, data):
        return struct.pack('>I', len(data)) + tag + data + struct.pack('>I', zlib.crc32(tag+data) & 0xffffffff)
    data = (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0))
            + chunk(b'IDAT', zlib.compress(raw, 9)) + chunk(b'IEND', b''))
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    open(path, 'wb').write(data)

if __name__ == '__main__':
    draw(); png('/output/entry.png')

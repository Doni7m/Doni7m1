"""Extras de cena para a semana 30/11-06/12/2026 (sobre lib4)."""
import numpy as np
from lib4 import *


def stroke(P, pts, w, col, op=0.97, soft=0.6, wob=1.0):
    P.layer(shape(lambda d: d.line(pts, fill=255, width=int(w), joint="curve")), col, op=op, wob=wob, rim=0.15, soft=soft)


def night_study(P, wall=(22, 44, 56), win=(700, 70, 990, 320), top=NAVY, bot=(30, 82, 96), stars=26, seed=4):
    room_bg(P, wall)
    floor(P, 560, (62, 44, 34))
    if win:
        window_frame(P, *win, sky_top=top, sky_bot=bot, stars=stars, seed=seed)


def globe(P, x, ybase, r=70):
    P.layer(ell(x, ybase - 6, r * 0.6, 8), (70, 46, 30), op=0.98, wob=1)
    P.layer(rect(x - 5, ybase - r * 0.7, x + 5, ybase - 6), (70, 46, 30), op=0.98, wob=1)
    cy = ybase - r * 1.55
    stroke(P, [(x + np.cos(a) * r * 1.14, cy + np.sin(a) * r * 1.14) for a in np.linspace(-1.2, 1.9, 30)], 7, GOLD)
    P.layer(ell(x, cy, r, r), (58, 118, 136), op=0.98, wob=1.2, rim=0.35)
    for dx, dy, rx, ry in [(-0.3, -0.3, 0.38, 0.24), (0.25, 0.15, 0.3, 0.38), (-0.35, 0.45, 0.22, 0.14), (0.45, -0.45, 0.18, 0.14)]:
        P.layer(ell(x + dx * r, cy + dy * r, rx * r, ry * r), (176, 150, 90), op=0.95, wob=4, rim=0.2)
    P.glow(x - r * 0.35, cy - r * 0.4, r * 0.4, CREAM, 0.35)


def telescope(P, x, ybase, s=1.0):
    for dx in (-50, 0, 54):
        stroke(P, [(x, ybase - 140 * s), (x + dx * s, ybase)], 8 * s, (80, 54, 34))
    stroke(P, [(x - 70 * s, ybase - 108 * s), (x + 90 * s, ybase - 200 * s)], 30 * s, (176, 128, 60))
    stroke(P, [(x + 70 * s, ybase - 188 * s), (x + 118 * s, ybase - 217 * s)], 42 * s, (200, 150, 70))


def prism(P, x, ybase, s=1.0):
    P.layer(poly([(x - 55 * s, ybase), (x + 55 * s, ybase), (x, ybase - 95 * s)]), (190, 224, 230), op=0.7, wob=0.8, rim=0.4)
    stroke(P, [(x - 220 * s, ybase - 90 * s), (x - 24 * s, ybase - 48 * s)], 5, (255, 246, 214), soft=1.5)
    for i, c in enumerate([(214, 86, 70), (232, 150, 60), (240, 208, 90), (96, 160, 100), (70, 120, 190), (110, 80, 160)]):
        stroke(P, [(x + 24 * s, ybase - 48 * s), (x + 230 * s, ybase - 80 * s + i * 14 * s)], 8, c, op=0.85, soft=1.8)


def flower(P, x, y, r, col, center=GOLD, petals=6):
    for k in range(petals):
        a = 2 * np.pi * k / petals
        P.layer(ell(x + np.cos(a) * r * 0.7, y + np.sin(a) * r * 0.7, r * 0.55, r * 0.5), col, op=0.95, wob=1, rim=0.3, soft=0.7)
    P.layer(ell(x, y, r * 0.36, r * 0.36), center, op=0.98, wob=0.5)


def strelitzia(P, x, ybase, s=1.0):
    stroke(P, [(x, ybase), (x + 8 * s, ybase - 130 * s)], 8 * s, (40, 108, 78))
    for dx, a in [(-40, -0.5), (36, 0.55)]:
        banana_leaf(P, x + dx * 0.3 * s, ybase, a, 120 * s, 22 * s)
    hx, hy = x + 8 * s, ybase - 132 * s
    P.layer(poly([(hx - 10 * s, hy), (hx + 70 * s, hy - 6 * s), (hx, hy + 14 * s)]), (70, 110, 110), op=0.98, wob=0.8, rim=0.3)
    for dx, dy in [(8, -52), (30, -46), (50, -34)]:
        P.layer(poly([(hx + 6 * s, hy), (hx + dx * s, hy + dy * s), (hx + 26 * s, hy - 4 * s)]), (240, 140, 40), op=0.98, wob=0.8, rim=0.25)
    P.layer(poly([(hx + 16 * s, hy - 2 * s), (hx + 4 * s, hy - 40 * s), (hx + 30 * s, hy - 6 * s)]), (70, 90, 180), op=0.95, wob=0.8)


def seedbed(P, x0, x1, y, n=6, seed=3):
    P.layer(rect(x0, y, x1, y + 44), (120, 78, 46), op=0.98, wob=1.5, rim=0.3)
    P.layer(ell((x0 + x1) / 2, y + 2, (x1 - x0) / 2 - 8, 12), (62, 40, 28), op=0.98, wob=2)
    r = np.random.default_rng(seed)
    for i in range(n):
        sapling(P, x0 + (x1 - x0) * (i + 0.5) / n, y, r.uniform(30, 70))


def watering_can(P, x, ybase, s=1.0, pour=True, col=(96, 140, 150)):
    P.layer(rrect(x - 50 * s, ybase - 80 * s, x + 40 * s, ybase, 14), col, op=0.98, wob=1, rim=0.3)
    stroke(P, [(x + 30 * s, ybase - 20 * s), (x + 112 * s, ybase - 86 * s)], 16 * s, col)
    stroke(P, [(x - 50 * s, ybase - 66 * s), (x - 90 * s, ybase - 52 * s), (x - 54 * s, ybase - 16 * s)], 10 * s, col)
    stroke(P, [(x - 34 * s, ybase - 80 * s), (x - 6 * s, ybase - 112 * s), (x + 26 * s, ybase - 80 * s)], 8 * s, col)
    if pour:
        for k in range(9):
            P.line([(x + 118 * s + k * 5, ybase - 88 * s + k * 3), (x + 134 * s + k * 9, ybase + 10 * s)], w=2, alpha=0.55, color=(190, 224, 236))


def nest(P, x, y, s=1.0, eggs=3, seed=5):
    P.layer(ell(x, y, 100 * s, 38 * s), (104, 72, 42), op=0.98, wob=4, rim=0.3)
    for i in range(eggs):
        P.layer(ell(x + (i - (eggs - 1) / 2) * 40 * s, y - 24 * s, 19 * s, 25 * s), (196, 224, 220), op=0.98, wob=0.6, rim=0.3)
    r = np.random.default_rng(seed)
    for _ in range(60):
        a, d = r.uniform(0, 6.28), r.uniform(0.5, 1.0)
        cx, cy = x + np.cos(a) * 90 * s * d, y + 8 * s + abs(np.sin(a)) * 26 * s * d
        P.line([(cx - 26, cy + r.uniform(-9, 9)), (cx + 26, cy + r.uniform(-9, 9))], w=2, alpha=0.7, color=(150, 108, 62))


def bird(P, x, y, s=1.0, col=(176, 98, 62), flip=1):
    P.layer(ell(x, y, 34 * s, 24 * s), col, op=0.98, wob=0.8, rim=0.3)
    P.layer(ell(x + flip * 28 * s, y - 20 * s, 16 * s, 15 * s), col, op=0.98, wob=0.6, rim=0.2)
    P.layer(poly([(x + flip * 42 * s, y - 24 * s), (x + flip * 60 * s, y - 19 * s), (x + flip * 42 * s, y - 15 * s)]), GOLD, op=0.98, wob=0.4)
    P.layer(poly([(x - flip * 26 * s, y - 6 * s), (x - flip * 70 * s, y - 14 * s), (x - flip * 28 * s, y + 12 * s)]), (110, 62, 44), op=0.97, wob=0.6)
    P.layer(ell(x - flip * 4 * s, y + 2 * s, 20 * s, 11 * s), (120, 70, 48), op=0.95, wob=0.8)
    P.layer(ell(x + flip * 32 * s, y - 23 * s, 3, 3), HAIR, op=1, wob=0)


def crib(P, x, ybase, w=240):
    P.layer(rect(x - w / 2, ybase - 90, x + w / 2, ybase - 40), (236, 226, 202), op=0.98, wob=1.5, rim=0.3)
    P.layer(ell(x - w * 0.22, ybase - 96, 32, 26), (214, 168, 138), op=0.98, wob=0.8)
    P.layer(ell(x + w * 0.14, ybase - 88, w * 0.3, 22), (176, 98, 62), op=0.97, wob=2, rim=0.3)
    for xx in np.linspace(x - w / 2, x + w / 2, 8):
        P.layer(rect(xx - 4, ybase - 110, xx + 4, ybase - 20), (122, 82, 48), op=0.97, wob=0.8)
    P.layer(rect(x - w / 2 - 8, ybase - 118, x + w / 2 + 8, ybase - 106), (122, 82, 48), op=0.98, wob=1)
    stroke(P, [(x - w / 2, ybase), (x, ybase - 18), (x + w / 2, ybase)], 10, (96, 64, 38))


def violin(P, x, y, s=1.0, col=(168, 86, 44)):
    P.layer(ell(x, y + 34 * s, 50 * s, 46 * s), col, op=0.98, wob=1, rim=0.35)
    P.layer(ell(x, y - 30 * s, 38 * s, 34 * s), col, op=0.98, wob=1, rim=0.25)
    P.layer(rect(x - 22 * s, y - 20 * s, x + 22 * s, y + 20 * s), col, op=0.98, wob=1)
    stroke(P, [(x, y - 150 * s), (x, y + 40 * s)], 12 * s, (50, 32, 24))
    P.layer(ell(x, y - 156 * s, 12 * s, 14 * s), (60, 40, 26), op=0.98, wob=0.6)
    for dx in (-20, 20):
        P.line([(x + dx * s, y - 4 * s), (x + dx * 1.2 * s, y + 38 * s)], w=3, alpha=0.7)
    stroke(P, [(x - 96 * s, y + 50 * s), (x + 100 * s, y - 40 * s)], 5, CREAM)


def notes(P, pts, col=(250, 214, 130)):
    for x, y, s in pts:
        P.glow(x, y, 26 * s, WARM, 0.4)
        P.layer(ell(x, y, 11 * s, 8 * s), col, op=0.98, wob=0.4, soft=0.5)
        stroke(P, [(x + 9 * s, y), (x + 9 * s, y - 42 * s), (x + 24 * s, y - 28 * s)], 4, col)


def waves_ring(P, x, y, n=4, r0=50, col=(250, 226, 160)):
    for k in range(1, n + 1):
        r = r0 * k
        for a0, a1 in [(-0.7, 0.7), (2.44, 3.84)]:
            stroke(P, [(x + np.cos(a) * r, y + np.sin(a) * r * 0.8) for a in np.linspace(a0, a1, 24)], 5, col, op=0.65 / (0.6 + 0.35 * k), soft=1.4)


def levada(P, y=520, seed=3):
    P.layer(rect(-5, y - 30, SW + 5, y), (120, 108, 92), op=0.98, wob=2, rim=0.3)
    P.vgrad(y, y + 60, (72, 150, 158), (26, 90, 104), mask=rect(-5, y, SW + 5, y + 60), wob=2, rim=0.2)
    P.strokes(0, SW, y + 6, y + 54, 26, (210, 236, 232), op=0.45, seed=seed)
    P.layer(rect(-5, y + 60, SW + 5, SH + 5), (96, 86, 74), op=0.98, wob=2, rim=0.3)


def stall(P, x0, x1, ycounter=450, stripes=((176, 70, 54), (240, 228, 200)), seed=3):
    for x in (x0 + 12, x1 - 12):
        P.layer(rect(x - 6, 180, x + 6, ycounter + 100), (96, 66, 40), op=0.98, wob=1)
    n = 8
    w = (x1 - x0) / n
    for i in range(n):
        c = stripes[i % 2]
        P.layer(rect(x0 + i * w, 150, x0 + (i + 1) * w, 200), c, op=0.98, wob=1.2, rim=0.2)
        P.layer(ell(x0 + (i + 0.5) * w, 200, w / 2, 16), c, op=0.98, wob=1, rim=0.2)
    P.layer(rect(x0, ycounter, x1, ycounter + 90), (140, 96, 58), op=0.98, wob=1.5, rim=0.3)
    r = np.random.default_rng(seed)
    cols = [(240, 150, 40), (206, 66, 52), (232, 200, 70), (110, 150, 70), (130, 70, 110)]
    for i in range(46):
        x = r.uniform(x0 + 30, x1 - 30)
        P.layer(ell(x, ycounter - r.uniform(2, 24), 15, 14), cols[int((x - x0) / (x1 - x0) * 4.99)], op=0.97, wob=0.8, rim=0.35)


def basket(P, x, ybase, s=1.0, col=(188, 144, 86), fill=None):
    w, h = 90 * s, 80 * s
    if fill:
        for k in range(10):
            r = np.random.default_rng(k + int(x))
            P.layer(ell(x + r.uniform(-w * .7, w * .7), ybase - h - r.uniform(0, 18 * s), 18 * s, 17 * s), fill, op=0.97, wob=1, rim=0.3)
    P.layer(poly([(x - w, ybase - h), (x + w, ybase - h), (x + w * 0.72, ybase), (x - w * 0.72, ybase)]), col, op=0.98, wob=1.2, rim=0.3)
    for k in range(1, 5):
        yy = ybase - h + k * h / 5
        P.line([(x - w * (1 - .28 * k / 5), yy), (x + w * (1 - .28 * k / 5), yy)], w=3, alpha=0.5, color=(100, 66, 34))
    for t in np.linspace(-0.8, 0.8, 9):
        P.line([(x + t * w, ybase - h), (x + t * w * 0.75, ybase)], w=2, alpha=0.4, color=(100, 66, 34))
    P.layer(rect(x - w - 4, ybase - h - 8, x + w + 4, ybase - h + 6), (150, 108, 62), op=0.98, wob=1, rim=0.3)


def unfinished_basket(P, x, ybase, s=1.0):
    basket(P, x, ybase, s)
    for t in np.linspace(-1, 1, 9):
        stroke(P, [(x + t * 88 * s, ybase - 80 * s), (x + t * 120 * s, ybase - (170 - 30 * abs(t)) * s)], 5, (210, 170, 106))


def net(P, x0, y0, x1, y1, step=34, col=(220, 206, 170)):
    for k in range(-12, 30):
        for sgn in (1, -1):
            pts = []
            for t in np.linspace(0, 1, 30):
                y = y0 + (y1 - y0) * t
                x = x0 + k * step + sgn * (y - y0) * 0.9 + (0 if sgn > 0 else (y1 - y0) * 0.9)
                if x0 <= x <= x1:
                    pts.append((x, y + 14 * np.sin((x - x0) / (x1 - x0) * 3.14)))
            if len(pts) > 1:
                P.line(pts, w=2, alpha=0.65, color=col)


def lighthouse(P, x, ybase, h=240, beam=True):
    if beam:
        top = ybase - h - 26
        for dx in (-520, 520):
            P.layer(poly([(x, top), (x + dx, top - 60), (x + dx, top + 70)]), (255, 230, 150), op=0.22, wob=0, rim=0, soft=6)
    P.layer(poly([(x - 46, ybase), (x + 46, ybase), (x + 26, ybase - h), (x - 26, ybase - h)]), (236, 226, 204), op=0.98, wob=1.2, rim=0.3)
    for k in (0.28, 0.66):
        y = ybase - h * k
        P.layer(rect(x - 42 + 18 * k, y - 18, x + 42 - 18 * k, y + 18), (176, 70, 54), op=0.97, wob=0.8)
    P.layer(rect(x - 34, ybase - h - 10, x + 34, ybase - h), (50, 36, 28), op=0.98, wob=0.6)
    P.layer(rect(x - 20, ybase - h - 44, x + 20, ybase - h - 10), WARM, op=0.98, wob=0.5)
    P.layer(poly([(x - 28, ybase - h - 42), (x + 28, ybase - h - 42), (x, ybase - h - 72)]), (150, 60, 48), op=0.98, wob=0.6)
    P.glow(x, ybase - h - 26, 70, WARM, 0.95)


def santana(P, x, ybase, s=1.0, lit=True):
    """Casa de Santana (telhado de palha em A)."""
    P.layer(poly([(x - 120 * s, ybase), (x, ybase - 200 * s), (x + 120 * s, ybase)]), (176, 138, 78), op=0.98, wob=2.5, rim=0.35, vary=0.2)
    P.layer(poly([(x - 72 * s, ybase), (x, ybase - 140 * s), (x + 72 * s, ybase)]), (236, 230, 214), op=0.98, wob=1.2, rim=0.2)
    P.layer(rect(x - 22 * s, ybase - 66 * s, x + 22 * s, ybase), (60, 100, 150), op=0.98, wob=0.8, rim=0.3)
    for dx in (-44, 44):
        P.layer(rect(x + dx * s - 12 * s, ybase - 50 * s, x + dx * s + 12 * s, ybase - 28 * s), WARM if lit else (60, 80, 92), op=0.98, wob=0.5)
        if lit:
            P.glow(x + dx * s, ybase - 39 * s, 24 * s, WARM, 0.5)


def kite(P, x, y, s=1.0, tail_to=(0, 0)):
    pts = [(x, y - 70 * s), (x + 46 * s, y), (x, y + 80 * s), (x - 46 * s, y)]
    P.layer(poly(pts), (206, 86, 60), op=0.98, wob=1, rim=0.3)
    P.layer(poly([(x, y - 70 * s), (x + 46 * s, y), (x, y)]), GOLD, op=0.95, wob=0.8)
    P.layer(poly([(x, y + 80 * s), (x - 46 * s, y), (x, y)]), (232, 200, 90), op=0.95, wob=0.8)
    P.line([(x, y + 80 * s), (x - 30, y + 150 * s), (x + 16, y + 190 * s), tail_to], w=2, alpha=0.75)
    for k, (dx, dy) in enumerate([(-18, 112), (-22, 160)]):
        P.layer(poly([(x + dx - 14, y + dy - 8), (x + dx + 14, y + dy + 8), (x + dx + 14, y + dy - 8), (x + dx - 14, y + dy + 8)]), (60, 120, 130), op=0.95, wob=0.5)


def card(P, x, y, ang=0.0, w=54, face=True):
    h = w * 1.45
    c, s = np.cos(ang), np.sin(ang)
    pts = [(x + c * dx - s * dy, y + s * dx + c * dy) for dx, dy in [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]]
    P.layer(poly(pts), (244, 238, 218) if face else (60, 100, 130), op=0.98, wob=0.5, rim=0.35)
    P.layer(ell(x, y, w * 0.18, w * 0.18), (196, 70, 56) if face else GOLD, op=0.95, wob=0.5)


def autumn_leaves(P, x0, x1, y0, y1, n=60, seed=5):
    r = np.random.default_rng(seed)
    cols = [(206, 110, 50), (232, 168, 60), (168, 76, 44), (190, 140, 56)]
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        P.layer(ell(x, y, r.uniform(5, 11), r.uniform(3, 6)), cols[int(r.integers(0, 4))], op=0.95, wob=1.5, rim=0.3, soft=0.6)


def ladybug(P, x, y, r=22):
    P.layer(ell(x, y, r, r * 0.85), (206, 60, 46), op=0.98, wob=0.5, rim=0.35)
    P.layer(ell(x + r * 0.9, y, r * 0.38, r * 0.45), HAIR, op=0.98, wob=0.5)
    P.line([(x - r, y), (x + r * 0.7, y)], w=2, alpha=0.8)
    for dx, dy in [(-0.4, -0.4), (0.2, -0.45), (-0.3, 0.4), (0.3, 0.38)]:
        P.layer(ell(x + dx * r, y + dy * r, r * 0.15, r * 0.15), HAIR, op=0.98, wob=0.3)


def big_leaf(P, cx, cy, rx, ry, col=(52, 118, 82), ang=0.0):
    c, s = np.cos(ang), np.sin(ang)
    pts = []
    for t in np.linspace(0, 2 * np.pi, 60):
        dx = np.cos(t) * rx
        dy = np.sin(t) * ry * (1 - 0.35 * max(0, np.cos(t)) ** 2)
        pts.append((cx + c * dx - s * dy, cy + s * dx + c * dy))
    P.layer(poly(pts), col, op=0.98, wob=3, rim=0.35, vary=0.16)
    P.line([(cx - c * rx, cy - s * rx), (cx + c * rx, cy + s * rx)], w=4, alpha=0.5, color=(190, 220, 170))
    for k in np.linspace(-0.6, 0.6, 6):
        bx, by = cx + c * k * rx, cy + s * k * rx
        for sg in (-1, 1):
            P.line([(bx, by), (bx + c * rx * 0.22 - s * sg * ry * 0.6, by + s * rx * 0.22 + c * sg * ry * 0.6)], w=2, alpha=0.4, color=(190, 220, 170))


def christmas(P, y=70, n=17, sag=45):
    pts = [(40 + 1000 * t, y + sag * np.sin(np.pi * 3 * t) ** 2) for t in np.linspace(0, 1, 90)]
    P.line(pts, w=2, alpha=0.5)
    cols = [(255, 120, 90), (255, 220, 130), (130, 200, 255), (160, 230, 150)]
    for i in range(n):
        x, yy = pts[int((i + 0.5) / n * 89)]
        P.glow(x, yy + 9, 18, cols[i % 4], 0.9)
        P.layer(ell(x, yy + 9, 5, 6), cols[i % 4], op=0.98, wob=0.3)

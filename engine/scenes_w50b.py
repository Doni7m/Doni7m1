"""Cenas 02-03/12/2026: Jonas (t02), Schweitzer (t02b), Rosa (t03), Wollstonecraft (t03b)."""
import re
from lib5 import *


# ============================================== 02/12 Hans Jonas: cuidar do fragil
def t02a1():
    P = Paint(2201)
    backdrop(P, "dawn", 310, sunp=(760, 300, 38), seed=2201, clouds=2)
    stone_wall(P, 480, SH + 5, seed=21, base=(92, 82, 72))
    pot_plant(P, 540, 474, 1.9, kind="sprout")
    P.glow(540, 380, 130, WARM, 0.4)
    person(P, 270, 630, 330, coat=OCHRE, profile=0.8)
    return fin(P, 2202)


def t02a2():
    P = Paint(2211)
    room_bg(P, (120, 132, 118))
    floor(P, 540, (96, 68, 44))
    window_frame(P, 360, 70, 720, 330, sky_top=(92, 148, 172), sky_bot=(232, 226, 200), seed=2)
    P.layer(rect(330, 336, 750, 356), (134, 124, 108), op=0.98, wob=1.2, rim=0.3)
    pot_plant(P, 440, 336, 1.0, seed=2)
    pot_plant(P, 640, 336, 0.8, kind="sprout")
    chair(P, 210, 620, 300)
    person(P, 210, 610, 270, sit=True, coat=(120, 96, 120), hair=(222, 220, 214), profile=0.6)
    P.layer(ell(860, 585, 90, 40), (176, 128, 70), op=0.98, wob=3, rim=0.3)
    P.layer(ell(930, 550, 38, 34), (186, 138, 78), op=0.98, wob=1.5, rim=0.3)
    P.layer(poly([(905, 530), (915, 492), (935, 522)]), (150, 100, 56), op=0.98, wob=0.8)
    P.layer(poly([(940, 522), (962, 494), (965, 536)]), (150, 100, 56), op=0.98, wob=0.8)
    return fin(P, 2212)


def t02a3():
    P = Paint(2221)
    night_study(P, win=(110, 80, 360, 320), stars=30)
    clock_round(P, 900, 150, r=58, hands=(0.25, 0.0))
    crib(P, 660, 560, 290)
    chair(P, 330, 620, 300)
    person(P, 340, 610, 285, sit=True, coat=(96, 110, 130), profile=0.7)
    lamp(P, 940, 560, h=120, g=0.55)
    return fin(P, 2222)


def t02a4():
    P = Paint(2231)
    backdrop(P, "night", 290, moonp=(240, 100, 26), seed=2231)
    stroke(P, [(-10, 520), (330, 480), (620, 470), (1090, 400)], 42, (80, 54, 36))
    stroke(P, [(700, 460), (860, 350), (1000, 320)], 18, (80, 54, 36))
    nest(P, 540, 440, 1.5, eggs=3)
    leafy(P, 930, 300, 100, (40, 98, 70), n=22, seed=5)
    leafy(P, 120, 540, 90, (30, 80, 66), n=18, seed=6)
    P.glow(540, 400, 170, WARM, 0.35)
    bird(P, 800, 340, 1.3, flip=-1)
    return fin(P, 2232)


def t02a5():
    P = Paint(2241)
    backdrop(P, "day", 220, seed=2241, clouds=2)
    terrace(P, 300, 110, (58, 108, 68), seed=22)
    terrace(P, 400, 110, (74, 122, 70), seed=23)
    floor(P, 505, (108, 80, 54))
    for x in range(160, 1000, 120):
        banana_leaf(P, x, 360, -0.5, 90, 20)
        banana_leaf(P, x, 360, 0.5, 80, 18)
    seedbed(P, 540, 900, 540, n=6, seed=9)
    watering_can(P, 370, 590, 1.0)
    person(P, 230, 620, 300, coat=OCHRE, profile=0.7)
    return fin(P, 2242)


def t02a6():
    P = Paint(2251)
    backdrop(P, "dusk", 280, sunp=(540, 260, 34), seed=2251, clouds=2)
    floor(P, 450, (110, 88, 66))
    stone_wall(P, 400, 460, seed=25, cap=True)
    bench(P, 540, 600, 420)
    person(P, 450, 600, 260, coat=OCHRE, sit=True, profile=0.5)
    person(P, 640, 600, 250, coat=SAGE_COAT, sit=True, profile=-0.6)
    cup(P, 545, 570, w=48, steam=True)
    pot_plant(P, 180, 560, 1.3, seed=3)
    pot_plant(P, 920, 560, 1.2, kind="sprout")
    return fin(P, 2252)


def t02a7():
    P = Paint(2261)
    backdrop(P, "dawn", 320, sunp=(540, 300, 56), seed=2261, clouds=1)
    P.glow(540, 300, 380, WARM, 0.4)
    # duas mãos em concha protegendo um broto
    for sg in (-1, 1):
        P.layer(poly([(540 + sg * 20, 520), (540 + sg * 230, 430), (540 + sg * 270, 452), (540 + sg * 200, 530), (540 + sg * 330, 660), (540 + sg * 120, 660), (540 + sg * 40, 566)]),
                SKIN, op=0.98, wob=2, rim=0.35)
        for k in range(4):
            P.line([(540 + sg * (110 + k * 30), 486 - k * 13), (540 + sg * (150 + k * 30), 515 - k * 15)], w=2, alpha=0.5, color=(110, 70, 50))
    P.layer(ell(540, 525, 110, 38), (82, 52, 34), op=0.98, wob=3, rim=0.3)
    sapling(P, 540, 512, 190, leaf=(80, 150, 90))
    return fin(P, 2262)


def t02b():
    P = Paint(2271)
    backdrop(P, "day", 260, seed=2271, clouds=2)
    P.layer(rect(-5, 420, SW + 5, SH + 5), (40, 90, 70), op=0.97, wob=4, rim=0.2, vary=0.2)
    big_leaf(P, 560, 430, 330, 140, ang=-0.18)
    ladybug(P, 640, 390, 34)
    fern(P, 130, 620, n=11, size=150)
    hydrangea(P, 950, 520, 74, seed=3)
    for x, y in [(250, 200), (830, 170)]:
        P.layer(ell(x - 16, y, 18, 13), GOLD, op=0.95, wob=0.8)
        P.layer(ell(x + 16, y, 18, 13), (232, 150, 60), op=0.95, wob=0.8)
        stroke(P, [(x, y - 12), (x, y + 14)], 5, HAIR)
    P.glow(600, 380, 150, CREAM, 0.25)
    return fin(P, 2272)


# ============================================== 03/12 Hartmut Rosa: ressonancia
def t03a1():
    P = Paint(3301)
    backdrop(P, "dusk", 300, sunp=(700, 285, 42), seed=3301, clouds=2)
    cliff(P, "left", top=400, seed=33, reach=600)
    person(P, 330, 480, 250, coat=OCHRE, profile=0.7)
    waves_ring(P, 340, 260, n=4, r0=70)
    gulls(P, [(850, 120, 1.0), (920, 170, 0.7)])
    return fin(P, 3302)


def t03a2():
    P = Paint(3311)
    room_bg(P, (40, 66, 74))
    for x in (110, 420, 730):
        window_frame(P, x, 90, x + 240, 320, sky_top=(30, 54, 72), sky_bot=(130, 146, 140), seed=3, frame=(60, 80, 90), cross=False)
    rain(P, 110, 970, 90, 290, n=90, seed=7)
    floor(P, 560, (50, 56, 60))
    for x in (240, 560, 860):
        chair(P, x, 610, 270, c=(60, 80, 96))
    person(P, 560, 600, 270, sit=True, coat=OCHRE, profile=0.6)
    notes(P, [(210, 260, 1.4), (290, 200, 1.1)])
    person(P, 190, 620, 290, coat=(120, 96, 120), profile=0.2)
    return fin(P, 3312)


def t03a3():
    P = Paint(3321)
    backdrop(P, "storm", 300, seed=3321, clouds=2)
    hill_houses(P, 600, SW + 10, 270, n=5, seed=35, lit=True)
    cobbles(P, 480)
    person(P, 420, 610, 320, coat=OCHRE, profile=0.2)
    # o "vidro" entre a pessoa e a paisagem
    P.layer(rect(560, 60, 760, 610), (196, 224, 232), op=0.30, wob=0.8, rim=0.6)
    for k in range(3):
        P.line([(580 + k * 40, 480 - k * 60), (700 + k * 20, 300 - k * 70)], w=4, alpha=0.5, color=(236, 246, 248))
    return fin(P, 3322)


def t03a4():
    P = Paint(3331)
    night_study(P, wall=(24, 40, 58), win=(80, 80, 300, 320), stars=24)
    violin(P, 520, 330, 1.35)
    waves_ring(P, 520, 340, n=4, r0=105)
    notes(P, [(780, 200, 1.3), (860, 300, 1.0), (730, 120, 0.9)])
    table(P, 240, 840, 480)
    candle(P, 800, 478, h=50)
    return fin(P, 3332)


def t03a5():
    P = Paint(3341)
    backdrop(P, "dawn", 210, sunp=(800, 190, 30), seed=3341)
    laurel_trunks(P, [(80, 60, 80, (60, 46, 36)), (270, 30, 150, (80, 62, 46)), (1010, 54, 90, (60, 46, 36))])
    P.layer(rect(-5, 380, SW + 5, 500), (36, 88, 66), op=0.97, wob=4, rim=0.2, vary=0.2)
    for x in (140, 330, 760, 920):
        fern(P, x, 485, n=9, size=100)
    levada(P, 520, seed=5)
    person(P, 560, 500, 280, coat=OCHRE, profile=0.5)
    bird(P, 760, 220, 0.7, col=(196, 138, 52), flip=-1)
    return fin(P, 3342)


def t03a6():
    P = Paint(3351)
    night_study(P, win=(660, 80, 940, 330), stars=18)
    table(P, 130, 700, 460)
    chair(P, 230, 620, 300)
    person(P, 250, 610, 280, sit=True, coat=OCHRE, profile=0.7)
    chair(P, 590, 620, 300)
    person(P, 580, 610, 275, sit=True, coat=BLUE_COAT, profile=-0.7)
    cup(P, 370, 456, steam=True)
    cup(P, 470, 456, steam=True)
    lantern(P, 840, 500, 1.2)
    return fin(P, 3352)


def t03a7():
    P = Paint(3361)
    backdrop(P, "dusk", 290, sunp=(540, 275, 54), seed=3361, clouds=1)
    P.glow(540, 275, 360, WARM, 0.4)
    foam(P, -10, SW + 10, 450, n=50, seed=36)
    P.layer(poly(ridge(490, 14, 37)), (60, 56, 56), op=0.98, wob=3, rim=0.3)
    for x, y, rx in [(180, 540, 70), (900, 560, 90), (760, 600, 60)]:
        boulder(P, x, y, rx, rx * 0.45, col=(66, 62, 62))
    person(P, 420, 580, 270, coat=OCHRE, profile=0.5)
    waves_ring(P, 560, 300, n=3, r0=110)
    return fin(P, 3362)


def t03b():
    P = Paint(3371)
    room_bg(P, (48, 74, 82))
    floor(P, 560, (80, 56, 36))
    window_frame(P, 360, 60, 740, 360, sky_top=(58, 108, 128), sky_bot=(246, 212, 156), seed=2)
    P.glow(550, 260, 320, WARM, 0.35)
    bookshelf(P, 70, 120, 250, 520, rows=5, seed=37)
    table(P, 320, 940, 460)
    chair(P, 850, 620, 300)
    person(P, 820, 610, 285, sit=True, coat=RUST_COAT, hair=(70, 44, 30), profile=-0.7)
    book(P, 620, 452, w=190)
    stroke(P, [(700, 450), (745, 370)], 6, CREAM)
    candle(P, 420, 458, h=48)
    return fin(P, 3372)


SCENES = {n: f for n, f in globals().items() if re.match(r"^t\d\d", n) and callable(f)}

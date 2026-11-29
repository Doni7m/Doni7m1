"""Cenas 30/11-01/12/2026: du Chatelet (t30), Gracian (t30b), Frankfurt (t01), Kenko (t01b)."""
import re
from lib5 import *


# ============================================== 30/11 du Chatelet: gostos e curiosidade
def t30a1():
    P = Paint(3001)
    backdrop(P, "night", 330, moonp=(860, 120, 30), seed=3001)
    stone_wall(P, 500, SH + 5, seed=31)
    telescope(P, 600, 505, 1.15)
    person(P, 380, 610, 320, coat=OCHRE, profile=0.7)
    lantern(P, 850, 465, 1.0)
    return fin(P, 3002)


def t30a2():
    P = Paint(3011)
    night_study(P, win=(100, 70, 340, 300), top=(30, 54, 72), bot=(110, 130, 130), stars=0)
    clock_round(P, 880, 150, r=62, hands=(0.7, 0.03))
    table(P, 180, 960, 440)
    stack_papers(P, 330, 432, n=8, w=140)
    stack_papers(P, 520, 434, n=5, w=130)
    guitar(P, 840, 330, 0.9)
    phone(P, 690, 432, w=110, lit=True)
    return fin(P, 3012)


def t30a3():
    P = Paint(3021)
    room_bg(P, (36, 52, 58))
    floor(P, 520, (70, 52, 40))
    for i, x in enumerate((170, 360, 550, 740)):
        framed(P, x, 110, x + 140, 250, top=(112, 124, 126), bot=(150, 148, 138))
    chair(P, 800, 600, 300)
    book(P, 800, 465, w=110, open_=False)
    person(P, 400, 610, 320, coat=OCHRE, profile=-0.3)
    clock_round(P, 960, 360, r=40, hands=(0.4, 0.8))
    return fin(P, 3022)


def t30a4():
    P = Paint(3031)
    night_study(P, wall=(26, 42, 52), win=None)
    bookshelf(P, 60, 70, 300, 520, rows=5, seed=31)
    window_frame(P, 760, 70, 1010, 300, sky_top=NAVY, sky_bot=(30, 82, 96), stars=24, seed=8)
    table(P, 320, 1010, 450)
    globe(P, 450, 450, 78)
    prism(P, 730, 446, 0.9)
    book(P, 600, 452, w=130)
    candle(P, 960, 448, h=80)
    return fin(P, 3032)


def t30a5():
    P = Paint(3041)
    backdrop(P, "day", 240, seed=3041, clouds=2)
    hill_houses(P, 560, SW + 10, 230, n=6, seed=33, lit=False)
    cobbles(P, 440)
    for x, y, s in [(130, 530, 1.4), (940, 540, 1.3)]:
        strelitzia(P, x, y, s)
    hydrangea(P, 780, 500, 60, seed=4)
    person(P, 450, 610, 300, coat=OCHRE, profile=0.8)
    book(P, 540, 420, w=80)
    flower(P, 650, 470, 26, (214, 110, 140))
    stroke(P, [(650, 480), (645, 560)], 6, (40, 108, 78))
    return fin(P, 3042)


def t30a6():
    P = Paint(3051)
    night_study(P, win=(660, 80, 940, 330), stars=28)
    bed(P, 130, 620, 460, col=(60, 100, 120))
    guitar(P, 770, 480, 1.0, col=(150, 90, 54))
    lamp(P, 980, 540, h=130, g=0.5)
    person(P, 420, 475, 235, coat=(96, 110, 130), sit=True, profile=0.6)
    book(P, 250, 424, w=110, open_=False)
    return fin(P, 3052)


def t30a7():
    P = Paint(3061)
    backdrop(P, "night", 200, moonp=(180, 90, 22), seed=3061)
    P.layer(rect(250, 120, SW + 5, SH + 5), (40, 62, 72), op=0.99, wob=3, rim=0.3, vary=0.18)
    lit_window(P, 520, 210, 790, 430, silhouette=False)
    person(P, 655, 430, 190, coat=(176, 98, 62), profile=0.2)
    book(P, 655, 372, w=110)
    pot_plant(P, 480, 456, 0.9, seed=6)
    pot_plant(P, 840, 456, 1.0, kind="sprout")
    P.layer(rect(440, 450, 880, 470), (134, 124, 108), op=0.98, wob=1.5, rim=0.3)
    for x in (320, 960):
        lit_window(P, x - 26, 300, x + 26, 360)
    cobbles(P, 570, glow_x=655)
    return fin(P, 3062)


def t30b():
    P = Paint(3071)
    backdrop(P, "dusk", 300, sunp=(760, 290, 40), seed=3071, clouds=2)
    pier(P, 120, 700, 460)
    boat(P, 870, 470, 0.9)
    person(P, 420, 470, 230, coat=OCHRE, sit=True, profile=0.7)
    clock_round(P, 200, 160, r=44, hands=(0.55, 0.0))
    gulls(P, [(560, 140, 1.0), (640, 180, 0.8)])
    return fin(P, 3072)


# ============================================== 01/12 Frankfurt: o que voce cuida
def t01a1():
    P = Paint(1201)
    backdrop(P, "dawn", 290, sunp=(250, 270, 40), seed=1201, clouds=2)
    terrace(P, 410, 90, (62, 104, 66), seed=11)
    floor(P, 495, (108, 82, 56))
    seedbed(P, 560, 880, 520, n=5, seed=4)
    watering_can(P, 400, 560, 1.0)
    person(P, 270, 620, 310, coat=OCHRE, profile=0.7)
    return fin(P, 1202)


def t01a2():
    P = Paint(1211)
    night_study(P, win=(420, 60, 660, 270), stars=18)
    christmas(P, y=50, n=19, sag=30)
    table(P, 120, 960, 440)
    for x, c, w, h in [(220, (176, 70, 54), 110, 90), (350, (60, 110, 96), 90, 66), (860, (196, 138, 52), 120, 100)]:
        P.layer(rect(x - w / 2, 440 - h, x + w / 2, 440), c, op=0.98, wob=1, rim=0.3)
        P.layer(rect(x - 7, 440 - h, x + 7, 440), CREAM, op=0.97, wob=0.6)
        P.layer(ell(x - 14, 436 - h, 16, 9), CREAM, op=0.97, wob=0.8)
        P.layer(ell(x + 14, 436 - h, 16, 9), CREAM, op=0.97, wob=0.8)
    stack_papers(P, 540, 432, n=6, w=150)
    letter(P, 720, 420, w=120, tilt=0.08)
    return fin(P, 1212)


def t01a3():
    P = Paint(1221)
    backdrop(P, "storm", 230, seed=1221)
    cobbles(P, 400, glow_x=540)
    person(P, 540, 600, 290, coat=OCHRE, profile=0.0)
    r = np.random.default_rng(12)
    for i, (x, y) in enumerate([(180, 190), (300, 110), (420, 220), (690, 150), (810, 250), (900, 120), (220, 330), (860, 380), (700, 320)]):
        paper_tag(P, x, y, w=90, tilt=r.uniform(-0.3, 0.3))
        P.line([(x, y), (540 + (x - 540) * 0.2, 390)], w=1, alpha=0.3, color=(230, 220, 190))
    return fin(P, 1222)


def t01a4():
    P = Paint(1231)
    backdrop(P, "dusk", 230, sunp=(820, 220, 30), seed=1231, clouds=1)
    floor(P, 420, (96, 74, 52))
    big_tree(P, 470, 560, 280, lean=0.05, seed=12, crown=0.52)
    for k, x in enumerate((420, 520)):
        stroke(P, [(470, 540), (x + (k * 2 - 1) * 140, 610)], 12, (84, 58, 40))
    person(P, 720, 610, 270, coat=OCHRE, profile=-0.8)
    watering_can(P, 880, 610, 0.65, pour=False)
    return fin(P, 1232)


def t01a5():
    P = Paint(1241)
    night_study(P, win=(90, 70, 340, 320), top=(24, 48, 92), bot=(226, 152, 98), stars=0)
    table(P, 220, 900, 450)
    book(P, 560, 442, w=300)
    stroke(P, [(740, 450), (810, 360)], 8, (60, 100, 120))
    lamp(P, 850, 452, h=130)
    cup(P, 320, 446, steam=True)
    for k in range(3):
        P.layer(ell(430 + k * 18, 340 - k * 52, 14, 14), GOLD, op=0.95, wob=0.6)
        P.glow(430 + k * 18, 340 - k * 52, 34, WARM, 0.6)
    return fin(P, 1242)


def t01a6():
    P = Paint(1251)
    backdrop(P, "day", 220, seed=1251, clouds=3)
    hill_houses(P, -10, 460, 220, n=6, seed=41, lit=False)
    cobbles(P, 400)
    bench(P, 700, 580, 340)
    person(P, 640, 580, 240, coat=OCHRE, sit=True, profile=0.4)
    suitcase(P, 800, 546, 0.55)
    basket(P, 330, 590, 0.8, fill=(206, 110, 50))
    return fin(P, 1252)


def t01a7():
    P = Paint(1261)
    night_study(P, win=(330, 60, 750, 360), top=NAVY, bot=(38, 92, 108), stars=34)
    moon(P, 660, 130, 24)
    table(P, 220, 860, 470)
    pot_plant(P, 540, 470, 1.8, kind="geranium", seed=9)
    watering_can(P, 340, 470, 0.75, pour=True)
    candle(P, 780, 468, h=54)
    return fin(P, 1262)


def t01b():
    P = Paint(1271)
    backdrop(P, "night", 340, seed=1271)
    moon(P, 600, 150, 62)
    moon_reflection(P, 600, 345, 520, n=24, seed=3)
    for cx, cy, rx in [(520, 170, 150), (690, 130, 130), (400, 120, 110)]:
        P.layer(ell(cx, cy + 14, rx, 22), (50, 78, 96), op=0.82, wob=4, rim=0, soft=6)
    cliff(P, "left", top=390, seed=17, reach=480)
    person(P, 220, 440, 190, coat=OCHRE, profile=0.7)
    stroke(P, [(1085, 70), (930, 110), (830, 180)], 14, (50, 34, 30))
    for x, y in [(840, 182), (890, 135), (950, 95), (900, 180), (1000, 110)]:
        flower(P, x, y, 17, (236, 190, 196))
    return fin(P, 1272)


SCENES = {n: f for n, f in globals().items() if re.match(r"^t\d\d", n) and callable(f)}

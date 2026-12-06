"""Cenas 11-12/12/2026: Krenak (t11), Midgley (t11b), Christine de Pizan (t12), Lichtenberg (t12b)."""
import re
from lib5 import *

BLU = (96, 110, 130)
ROSE = (176, 98, 62)


def t11a1():
    P = Paint(11001)
    backdrop(P, "night", 300, moonp=(820, 110, 34), seed=11001)
    cobbles(P, 480, glow_x=540)
    lantern(P, 540, 560, 1.3)
    person(P, 340, 650, 250, coat=OCHRE, sit=True, profile=0.6)
    person(P, 740, 650, 250, coat=BLU, sit=True, profile=-0.6)
    person(P, 540, 700, 190, coat=ROSE, sit=True, profile=0.0)
    return fin(P, 11002)


def t11a2():
    P = Paint(11011)
    room_bg(P, (24, 36, 44))
    floor(P, 560, (50, 38, 30))
    tv(P, 330, 130, 760, 400)
    rain(P, 800, 1040, 100, 500, n=40, seed=2)
    person(P, 540, 660, 280, coat=OCHRE, sit=True, profile=0.0)
    return fin(P, 11012)


def t11a3():
    P = Paint(11021)
    backdrop(P, "storm", 240, seed=11021)
    cobbles(P, 440, glow_x=700)
    rain(P, 0, SW, 0, 600, n=110, seed=6)
    door(P, 640, 240, 840, 520, lit=True, ajar=0.0)
    person(P, 420, 640, 290, coat=OCHRE, profile=0.7)
    return fin(P, 11022)


def t11a4():
    P = Paint(11031)
    backdrop(P, "dusk", 260, sunp=(820, 250, 40), seed=11031, clouds=2)
    floor(P, 440, (96, 74, 52))
    big_tree(P, 380, 600, 340, lean=0.04, seed=11, crown=0.55)
    person(P, 560, 640, 250, coat=OCHRE, sit=True, profile=-0.6)
    person(P, 680, 650, 150, coat=ROSE, sit=True, profile=-0.9)
    person(P, 770, 650, 140, coat=BLU, sit=True, profile=-0.9)
    book(P, 620, 560, w=80)
    return fin(P, 11032)


def t11a5():
    P = Paint(11041)
    night_study(P, wall=(30, 46, 54), win=(700, 70, 980, 300), stars=20)
    bookshelf(P, 60, 70, 280, 440, rows=4, seed=115)
    for x in (360, 500, 640):
        framed(P, x, 100, x + 100, 240, top=(112, 124, 126), bot=(150, 148, 138))
    table(P, 300, 1000, 470)
    lamp(P, 880, 472, h=140)
    cup(P, 420, 466)
    person(P, 640, 650, 270, coat=OCHRE, sit=True, profile=0.3)
    return fin(P, 11042)


def t11a6():
    P = Paint(11051)
    backdrop(P, "day", 200, seed=11051, clouds=1)
    for x, y, s in [(120, 640, 1.5), (900, 640, 1.4)]:
        big_leaf(P, x, y - 200, 150, 90, ang=0.4)
    fern(P, 300, 640, n=10, size=130)
    fern(P, 740, 640, n=10, size=120)
    waterfall(P, 540, 120, 560, w0=50, w1=150)
    rock_pool(P, 540, 600, 220, 40)
    person(P, 360, 660, 220, coat=OCHRE, profile=0.6)
    return fin(P, 11052)


def t11a7():
    P = Paint(11061)
    backdrop(P, "dawn", 300, sunp=(540, 290, 44), seed=11061, clouds=2)
    terrace(P, 420, 90, (62, 104, 66), seed=13)
    floor(P, 520, (108, 82, 56))
    sapling(P, 700, 600, 190)
    bird(P, 820, 330, 1.0)
    person(P, 380, 640, 290, coat=OCHRE, profile=0.7)
    return fin(P, 11062)


def t11b():
    P = Paint(11071)
    night_study(P, win=(100, 70, 360, 300), stars=0, top=(24, 48, 92), bot=(226, 152, 98))
    table(P, 120, 980, 470)
    globe(P, 320, 470, 80)
    for x in (560, 700, 840):
        framed(P, x, 130, x + 110, 280, top=(120, 170, 190), bot=(236, 214, 160))
    cup(P, 480, 466)
    return fin(P, 11072)


# =========================================================== 12/12 Christine de Pizan
def t12a1():
    P = Paint(12001)
    backdrop(P, "day", 250, seed=12001, clouds=2)
    stone_wall(P, 430, SH + 5, seed=22, x0=40, x1=700)
    ladder(P, 780, 640, 300, lean=0.05)
    boulder(P, 150, 640, 90, 55)
    boulder(P, 880, 650, 70, 45)
    person(P, 560, 660, 240, coat=OCHRE, profile=0.7)
    return fin(P, 12002)


def t12a2():
    P = Paint(12011)
    night_study(P, win=(700, 70, 980, 300), stars=16)
    bed(P, 120, 560, 520, col=(60, 100, 120))
    person(P, 340, 560, 220, coat=BLU, sit=True, profile=0.5)
    phone(P, 760, 500, w=100, lit=True)
    lamp(P, 640, 540, h=120, g=0.4)
    return fin(P, 12012)


def t12a3():
    P = Paint(12021)
    room_bg(P, (30, 44, 52))
    floor(P, 540, (60, 44, 34))
    for i, (x, y) in enumerate([(160, 170), (300, 90), (440, 210), (700, 130), (840, 240), (920, 110), (220, 340), (820, 400)]):
        paper_tag(P, x, y, w=90, tilt=(-0.25, 0.2, -0.1, 0.3, -0.2, 0.15, 0.25, -0.3)[i])
    person(P, 540, 640, 300, coat=OCHRE, profile=0.0)
    return fin(P, 12022)


def t12a4():
    P = Paint(12031)
    backdrop(P, "dusk", 220, sunp=(800, 210, 34), seed=12031, clouds=1)
    hill_houses(P, 40, SW, 210, n=9, seed=122, lit=True)
    stone_stairs(P, 300, 780, 440, 700, steps=7)
    person(P, 540, 700, 230, coat=OCHRE, profile=0.2)
    return fin(P, 12032)


def t12a5():
    P = Paint(12041)
    night_study(P, win=(90, 70, 340, 320), top=(24, 48, 92), bot=(226, 152, 98), stars=0)
    table(P, 220, 900, 470)
    letter(P, 460, 460, w=200, tilt=-0.04)
    stroke(P, [(700, 470), (770, 380)], 8, (60, 100, 120))
    lamp(P, 850, 472, h=130)
    cup(P, 340, 466)
    return fin(P, 12042)


def t12a6():
    P = Paint(12051)
    backdrop(P, "dusk", 280, sunp=(230, 280, 36), seed=12051, clouds=2)
    string_lights(P, 0, SW, 230, sag=40, n=12)
    terrace(P, 430, 90, (66, 104, 70), seed=15)
    bench(P, 620, 610, 440)
    person(P, 540, 610, 240, coat=OCHRE, sit=True, profile=0.4)
    person(P, 700, 610, 240, coat=ROSE, sit=True, profile=-0.4)
    cup(P, 620, 530)
    return fin(P, 12052)


def t12a7():
    P = Paint(12061)
    backdrop(P, "night", 230, moonp=(860, 110, 26), seed=12061)
    P.layer(rect(160, 150, SW - 160, SH + 5), (40, 62, 72), op=0.99, wob=3, rim=0.3, vary=0.18)
    door(P, 420, 220, 660, 520, lit=True, ajar=0.5)
    lantern(P, 340, 440, 1.0)
    pot_plant(P, 740, 520, 1.1, seed=7)
    cobbles(P, 560, glow_x=540)
    person(P, 540, 650, 270, coat=OCHRE, profile=0.1)
    return fin(P, 12062)


def t12b():
    P = Paint(12071)
    night_study(P, win=(660, 70, 960, 320), stars=24)
    table(P, 120, 980, 470)
    book(P, 360, 462, w=220)
    stroke(P, [(640, 470), (700, 400)], 8, (60, 100, 120))
    candle(P, 800, 466, h=90)
    lamp(P, 200, 472, h=130)
    return fin(P, 12072)


SCENES = {n: f for n, f in globals().items() if re.match(r"^t\d\d", n) and callable(f)}

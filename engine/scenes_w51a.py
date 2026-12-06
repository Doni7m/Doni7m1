"""Cenas 07-08/12/2026: Murdoch (t07), Erasmo (t07b), Beauvoir (t08), Norinaga (t08b)."""
import re
from lib5 import *

BLU = (96, 110, 130)


def t07a1():
    P = Paint(7001)
    night_study(P, win=(90, 70, 340, 300), stars=20)
    table(P, 160, 920, 450)
    lamp(P, 540, 452, h=140)
    cup(P, 420, 446)
    cup(P, 660, 446)
    person(P, 300, 600, 300, coat=OCHRE, sit=True, profile=0.7)
    person(P, 790, 600, 300, coat=BLU, sit=True, profile=-0.7)
    return fin(P, 7002)


def t07a2():
    P = Paint(7011)
    backdrop(P, "day", 240, seed=7011, clouds=2)
    hill_houses(P, 560, SW + 10, 240, n=6, seed=71, lit=False)
    cobbles(P, 440)
    person(P, 400, 610, 310, coat=OCHRE, profile=0.5)
    phone(P, 600, 520, w=90, lit=True)
    gulls(P, [(780, 120, 1.0), (880, 170, 0.8)])
    return fin(P, 7012)


def t07a3():
    P = Paint(7021)
    room_bg(P, (40, 56, 62))
    floor(P, 540, (70, 52, 40))
    for k, x in enumerate((120, 440, 760)):
        framed(P, x, 100, x + 150, 270, top=(112, 124, 126), bot=(150, 148, 138))
    for i, (x, y) in enumerate([(210, 330), (520, 360), (860, 330), (680, 250)]):
        paper_tag(P, x, y, w=80, tilt=(-0.2, 0.15, -0.1, 0.25)[i])
    person(P, 540, 620, 330, coat=OCHRE, profile=0.0)
    return fin(P, 7022)


def t07a4():
    P = Paint(7031)
    night_study(P, wall=(26, 42, 52), win=None)
    bookshelf(P, 60, 70, 280, 520, rows=5, seed=71)
    window_frame(P, 780, 80, 1010, 300, sky_top=NAVY, sky_bot=(30, 82, 96), stars=22, seed=5)
    table(P, 300, 1010, 450)
    prism(P, 560, 446, 1.0)
    book(P, 420, 452, w=120)
    candle(P, 700, 448, h=70)
    person(P, 860, 610, 260, coat=OCHRE, sit=True, profile=-0.5)
    return fin(P, 7032)


def t07a5():
    P = Paint(7041)
    night_study(P, win=(700, 70, 980, 300), stars=18)
    table(P, 120, 960, 450)
    phone(P, 360, 440, w=100, face_down=True)
    cup(P, 560, 446)
    lamp(P, 820, 452, h=140)
    person(P, 240, 620, 280, coat=OCHRE, sit=True, profile=0.6)
    person(P, 880, 620, 280, coat=BLU, sit=True, profile=-0.6)
    return fin(P, 7042)


def t07a6():
    P = Paint(7051)
    backdrop(P, "dusk", 280, sunp=(240, 260, 40), seed=7051, clouds=2)
    terrace(P, 420, 90, (70, 108, 70), seed=9)
    bench(P, 540, 600, 440)
    person(P, 450, 600, 250, coat=OCHRE, sit=True, profile=0.5)
    person(P, 640, 600, 250, coat=BLU, sit=True, profile=-0.5)
    cup(P, 540, 520)
    return fin(P, 7052)


def t07a7():
    P = Paint(7061)
    backdrop(P, "night", 220, moonp=(840, 100, 26), seed=7061)
    P.layer(rect(200, 140, SW - 120, SH + 5), (38, 60, 70), op=0.99, wob=3, rim=0.3, vary=0.18)
    door(P, 440, 220, 640, 500, lit=True, ajar=0.4)
    pot_plant(P, 360, 500, 1.0, seed=3)
    pot_plant(P, 720, 500, 0.9, kind="sprout")
    person(P, 540, 620, 250, coat=OCHRE, profile=0.1)
    cobbles(P, 540, glow_x=540)
    return fin(P, 7062)


def t07b():
    P = Paint(7071)
    night_study(P, win=(100, 70, 360, 300), stars=0, top=(24, 48, 92), bot=(226, 152, 98))
    table(P, 160, 920, 450)
    framed(P, 560, 130, 760, 330, top=(120, 170, 190), bot=(236, 214, 160))
    book(P, 440, 442, w=160)
    cup(P, 860, 446)
    person(P, 300, 620, 300, coat=OCHRE, sit=True, profile=0.4)
    return fin(P, 7072)


# =========================================================== 08/12 Beauvoir
def t08a1():
    P = Paint(8001)
    backdrop(P, "dusk", 260, sunp=(540, 250, 40), seed=8001, clouds=2)
    terrace(P, 380, 90, (62, 100, 66), seed=7)
    stone_stairs(P, 60, 420, 420, 700, steps=6)
    stone_stairs(P, 660, 1020, 420, 700, steps=6)
    person(P, 540, 700, 250, coat=OCHRE, profile=0.0)
    return fin(P, 8002)


def t08a2():
    P = Paint(8011)
    night_study(P, win=(700, 70, 980, 300), stars=20)
    table(P, 120, 960, 460)
    suitcase(P, 250, 560, 1.2)
    pot_plant(P, 820, 460, 1.2, seed=4)
    person(P, 540, 620, 290, coat=OCHRE, sit=True, profile=0.3)
    lamp(P, 640, 462, h=130)
    return fin(P, 8012)


def t08a3():
    P = Paint(8021)
    backdrop(P, "day", 300, seed=8021, clouds=2, island=True)
    cliff(P, side="left", top=420, seed=3, col=(70, 70, 66), reach=600)
    person(P, 300, 470, 240, coat=OCHRE, profile=0.9)
    boat(P, 800, 380, 0.8)
    gulls(P, [(640, 160, 1.0), (760, 120, 0.8), (880, 190, 0.9)])
    return fin(P, 8022)


def t08a4():
    P = Paint(8031)
    night_study(P, wall=(26, 42, 52), win=(700, 70, 980, 300), stars=26)
    table(P, 120, 960, 460)
    globe(P, 300, 460, 80)
    clock_round(P, 560, 380, r=60, hands=(0.25, 0.75))
    candle(P, 780, 458, h=80)
    book(P, 430, 452, w=100)
    bookshelf(P, 60, 70, 250, 380, rows=4, seed=3)
    return fin(P, 8032)


def t08a5():
    P = Paint(8041)
    room_bg(P, (40, 58, 64))
    floor(P, 540, (74, 54, 40))
    window_frame(P, 700, 80, 960, 320, sky_top=(24, 48, 92), sky_bot=(226, 152, 98), stars=0)
    table(P, 120, 700, 450)
    letter(P, 280, 440, w=170, tilt=-0.06)
    letter(P, 500, 440, w=170, tilt=0.07)
    lamp(P, 640, 452, h=130)
    person(P, 400, 620, 280, coat=OCHRE, sit=True, profile=0.0)
    return fin(P, 8042)


def t08a6():
    P = Paint(8051)
    backdrop(P, "dusk", 300, sunp=(760, 300, 36), seed=8051, clouds=1)
    hill_houses(P, 20, 460, 270, n=6, seed=81, lit=True)
    pier(P, 420, 900, 640)
    boat(P, 960, 520, 0.9, lit=True)
    person(P, 640, 640, 240, coat=OCHRE, profile=-0.6)
    return fin(P, 8052)


def t08a7():
    P = Paint(8061)
    backdrop(P, "night", 240, moonp=(820, 110, 28), seed=8061)
    stone_wall(P, 500, SH + 5, seed=12)
    lantern(P, 420, 520, 1.1)
    pot_plant(P, 700, 500, 1.0, seed=2)
    suitcase(P, 840, 560, 0.9)
    person(P, 560, 620, 290, coat=OCHRE, profile=0.4)
    bird(P, 300, 330, 1.0)
    return fin(P, 8062)


def t08b():
    P = Paint(8071)
    backdrop(P, "dusk", 300, sunp=(760, 280, 40), seed=8071, clouds=2)
    big_tree(P, 280, 600, 300, lean=0.05, seed=9, crown=0.5)
    autumn_leaves(P, 100, 980, 100, 620, n=70, seed=8)
    person(P, 640, 620, 270, coat=OCHRE, profile=0.5)
    lantern(P, 820, 560, 0.9)
    return fin(P, 8072)


SCENES = {n: f for n, f in globals().items() if re.match(r"^t\d\d", n) and callable(f)}

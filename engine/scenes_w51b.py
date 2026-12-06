"""Cenas 09-10/12/2026: Ibn Khaldun (t09), Zera Yacob (t09b), Lourenco (t10), Vauvenargues (t10b)."""
import re
from lib5 import *

BLU = (96, 110, 130)
ROSE = (176, 98, 62)


def t09a1():
    P = Paint(9001)
    night_study(P, win=(90, 70, 340, 300), stars=18)
    string_lights(P, 380, 1000, 90, sag=28, n=9)
    table(P, 120, 960, 470)
    for x in (320, 480, 640, 800):
        cup(P, x, 466)
    person(P, 230, 640, 280, coat=OCHRE, sit=True, profile=0.6)
    person(P, 540, 560, 230, coat=BLU, sit=True, profile=0.0)
    person(P, 860, 640, 280, coat=ROSE, sit=True, profile=-0.6)
    return fin(P, 9002)


def t09a2():
    P = Paint(9011)
    room_bg(P, (38, 54, 60))
    floor(P, 540, (70, 52, 40))
    for x in (250, 480, 710):
        chair(P, x, 600, 280)
    door(P, 820, 160, 1000, 540, lit=True, ajar=0.5)
    suitcase(P, 130, 590, 1.1)
    person(P, 900, 620, 250, coat=OCHRE, profile=-0.6)
    return fin(P, 9012)


def t09a3():
    P = Paint(9021)
    backdrop(P, "dawn", 280, sunp=(800, 260, 40), seed=9021, clouds=2)
    terrace(P, 400, 90, (62, 104, 66), seed=11)
    floor(P, 500, (108, 82, 56))
    seedbed(P, 560, 900, 540, n=5, seed=4)
    sapling(P, 760, 540, 150)
    watering_can(P, 360, 560, 1.0)
    person(P, 220, 640, 290, coat=OCHRE, profile=0.7)
    return fin(P, 9022)


def t09a4():
    P = Paint(9031)
    night_study(P, wall=(26, 42, 52), win=(740, 70, 990, 300), stars=24)
    bookshelf(P, 60, 70, 300, 520, rows=5, seed=93)
    table(P, 330, 1010, 460)
    book(P, 520, 452, w=170)
    candle(P, 760, 458, h=80)
    clock_round(P, 400, 380, r=48, hands=(0.9, 0.3))
    person(P, 640, 640, 270, coat=OCHRE, sit=True, profile=0.3)
    return fin(P, 9032)


def t09a5():
    P = Paint(9041)
    backdrop(P, "day", 240, seed=9041, clouds=2)
    hill_houses(P, 20, SW, 230, n=7, seed=94, lit=False)
    bench(P, 540, 600, 560)
    person(P, 380, 600, 240, coat=OCHRE, sit=True, profile=0.5)
    person(P, 540, 600, 240, coat=BLU, sit=True, profile=0.0)
    person(P, 700, 600, 240, coat=ROSE, sit=True, profile=-0.5)
    cup(P, 540, 520)
    return fin(P, 9042)


def t09a6():
    P = Paint(9051)
    backdrop(P, "dusk", 260, sunp=(260, 250, 36), seed=9051, clouds=1)
    stone_wall(P, 470, SH + 5, seed=14)
    door(P, 640, 250, 840, 560, lit=True, ajar=0.3)
    cobbles(P, 560, glow_x=700)
    person(P, 400, 640, 290, coat=OCHRE, profile=0.7)
    basket(P, 520, 640, 0.9, fill=None)
    pot_plant(P, 900, 560, 1.0, seed=5)
    return fin(P, 9052)


def t09a7():
    P = Paint(9061)
    backdrop(P, "night", 200, moonp=(180, 100, 24), seed=9061)
    hill_houses(P, 20, SW, 200, n=9, seed=96, lit=True)
    string_lights(P, 0, SW, 470, sag=40, n=14)
    cobbles(P, 520, glow_x=540)
    for x, c in [(300, OCHRE), (470, BLU), (640, ROSE), (800, (110, 140, 120))]:
        person(P, x, 660, 230, coat=c, profile=0.0)
    lantern(P, 540, 560, 0.9)
    return fin(P, 9062)


def t09b():
    P = Paint(9071)
    backdrop(P, "dawn", 320, sunp=(540, 300, 46), seed=9071, clouds=2)
    boat(P, 340, 480, 0.9)
    boat(P, 740, 500, 0.8, sail=True)
    gulls(P, [(500, 140, 1.0), (580, 110, 0.8), (660, 160, 0.9)])
    foam(P, 100, 980, 600, n=30, seed=3)
    return fin(P, 9072)


# =========================================================== 10/12 Lourenco
def t10a1():
    P = Paint(10001)
    backdrop(P, "dusk", 320, sunp=(700, 320, 44), seed=10001, clouds=2, island=True)
    pier(P, 80, 560, 640)
    suitcase(P, 380, 640, 1.0)
    person(P, 240, 640, 270, coat=OCHRE, sit=True, profile=0.8)
    lighthouse(P, 930, 460, h=230)
    return fin(P, 10002)


def t10a2():
    P = Paint(10011)
    night_study(P, win=(90, 70, 340, 300), stars=24)
    table(P, 160, 960, 460)
    cup(P, 360, 456)
    cup(P, 520, 456)
    letter(P, 700, 450, w=150, tilt=0.06)
    phone(P, 860, 450, w=100, lit=True)
    person(P, 600, 640, 270, coat=OCHRE, sit=True, profile=-0.4)
    return fin(P, 10012)


def t10a3():
    P = Paint(10021)
    room_bg(P, (38, 54, 62))
    floor(P, 540, (68, 50, 38))
    lit_window(P, 120, 130, 380, 380, silhouette=False)
    window_frame(P, 700, 130, 960, 380, sky_top=(24, 48, 92), sky_bot=(226, 152, 98), stars=0)
    suitcase(P, 380, 590, 1.0)
    person(P, 540, 620, 300, coat=OCHRE, profile=0.0)
    return fin(P, 10022)


def t10a4():
    P = Paint(10031)
    night_study(P, wall=(26, 42, 52), win=None)
    bookshelf(P, 60, 70, 330, 520, rows=5, seed=101)
    window_frame(P, 700, 80, 980, 320, sky_top=NAVY, sky_bot=(30, 82, 96), stars=22, seed=6)
    table(P, 340, 1010, 460)
    book(P, 520, 452, w=170)
    lamp(P, 830, 462, h=140)
    globe(P, 400, 460, 70)
    return fin(P, 10032)


def t10a5():
    P = Paint(10041)
    room_bg(P, (46, 62, 62))
    floor(P, 540, (74, 54, 40))
    window_frame(P, 640, 100, 940, 340, sky_top=(24, 48, 92), sky_bot=(30, 82, 96), stars=14)
    table(P, 120, 600, 470)
    cup(P, 240, 466)
    basket(P, 440, 470, 0.9, fill=None)
    person(P, 780, 640, 300, coat=OCHRE, profile=-0.4)
    pot_plant(P, 940, 520, 1.1, seed=6)
    return fin(P, 10042)


def t10a6():
    P = Paint(10051)
    backdrop(P, "day", 250, seed=10051, clouds=2)
    hill_houses(P, 20, SW, 230, n=8, seed=105, lit=False)
    cobbles(P, 450)
    person(P, 470, 640, 310, coat=OCHRE, profile=0.5)
    pot_plant(P, 760, 560, 1.2, kind="sprout")
    suitcase(P, 260, 610, 0.9)
    return fin(P, 10052)


def t10a7():
    P = Paint(10061)
    backdrop(P, "night", 300, moonp=(220, 110, 28), seed=10061, island=True)
    lighthouse(P, 800, 520, h=260)
    gulls(P, [(500, 140, 0.9)])
    cobbles(P, 560, glow_x=330)
    person(P, 330, 640, 280, coat=OCHRE, profile=0.6)
    lantern(P, 480, 590, 0.9)
    return fin(P, 10062)


def t10b():
    P = Paint(10071)
    night_study(P, win=(660, 70, 960, 320), stars=24)
    table(P, 120, 980, 470)
    candle(P, 300, 468, h=90)
    flower(P, 520, 380, 34, (214, 110, 140))
    stroke(P, [(520, 410), (520, 470)], 7, (40, 108, 78))
    book(P, 700, 462, w=190)
    return fin(P, 10072)


SCENES = {n: f for n, f in globals().items() if re.match(r"^t\d\d", n) and callable(f)}

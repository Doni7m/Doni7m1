"""Cenas 13/12/2026: Agostinho da Silva (t13) e Tagore (t13b)."""
import re
from lib5 import *

BLU = (96, 110, 130)
ROSE = (176, 98, 62)


def t13a1():
    P = Paint(13001)
    backdrop(P, "dawn", 300, sunp=(700, 290, 46), seed=13001, clouds=2, island=True)
    terrace(P, 440, 90, (66, 106, 70), seed=17)
    chair(P, 420, 640, 300, facing=1)
    person(P, 420, 640, 260, coat=OCHRE, sit=True, profile=0.8)
    cup(P, 640, 600)
    return fin(P, 13002)


def t13a2():
    P = Paint(13011)
    night_study(P, win=(700, 70, 980, 300), stars=14)
    table(P, 140, 960, 470)
    stack_papers(P, 320, 464, n=9, w=170)
    cup(P, 560, 466, steam=False)
    clock_round(P, 800, 380, r=52, hands=(0.1, 0.55))
    person(P, 460, 650, 270, coat=OCHRE, sit=True, profile=0.4)
    return fin(P, 13012)


def t13a3():
    P = Paint(13021)
    room_bg(P, (40, 56, 62))
    floor(P, 540, (70, 52, 40))
    clock_round(P, 540, 250, r=130, hands=(0.6, 0.1))
    stack_papers(P, 240, 560, n=10, w=200)
    stack_papers(P, 840, 560, n=7, w=170)
    lamp(P, 540, 560, h=120)
    return fin(P, 13022)


def t13a4():
    P = Paint(13031)
    backdrop(P, "day", 260, seed=13031, clouds=3)
    terrace(P, 400, 120, (74, 126, 78), seed=19)
    floor(P, 480, (110, 130, 84))
    kite(P, 760, 180, 1.2, tail_to=(640, 470))
    person(P, 540, 650, 270, coat=OCHRE, profile=0.6)
    person(P, 660, 660, 150, coat=ROSE, profile=0.7)
    return fin(P, 13032)


def t13a5():
    P = Paint(13041)
    backdrop(P, "day", 230, seed=13041, clouds=2)
    terrace(P, 380, 100, (62, 108, 70), seed=21)
    levada(P, y=540, seed=5)
    fern(P, 120, 560, n=9, size=110)
    fern(P, 940, 580, n=9, size=120)
    person(P, 520, 640, 260, coat=OCHRE, profile=0.8)
    return fin(P, 13042)


def t13a6():
    P = Paint(13051)
    backdrop(P, "dusk", 260, sunp=(260, 260, 38), seed=13051, clouds=2)
    stone_wall(P, 460, SH + 5, seed=24)
    bench(P, 560, 610, 400)
    person(P, 560, 610, 250, coat=OCHRE, sit=True, profile=0.5)
    book(P, 660, 540, w=80, open_=False)
    pot_plant(P, 860, 560, 1.2, seed=8)
    pot_plant(P, 240, 560, 1.0, kind="sprout")
    return fin(P, 13052)


def t13a7():
    P = Paint(13061)
    backdrop(P, "dusk", 320, sunp=(540, 330, 50), seed=13061, clouds=2)
    pier(P, 200, 880, 640)
    boat(P, 800, 480, 0.9)
    person(P, 420, 640, 230, coat=OCHRE, sit=True, profile=0.7)
    gulls(P, [(300, 140, 1.0), (380, 100, 0.8), (760, 150, 0.9)])
    return fin(P, 13062)


def t13b():
    P = Paint(13071)
    backdrop(P, "day", 280, seed=13071, clouds=2, island=True)
    terrace(P, 420, 90, (62, 108, 70), seed=23)
    hydrangea(P, 200, 520, 70, seed=3)
    hydrangea(P, 860, 520, 66, seed=5)
    banana_leaf(P, 90, 640, -0.5, 300, 70)
    banana_leaf(P, 1000, 640, 0.5, 300, 70)
    person(P, 540, 650, 270, coat=OCHRE, profile=0.0)
    return fin(P, 13072)


SCENES = {n: f for n, f in globals().items() if re.match(r"^t\d\d", n) and callable(f)}

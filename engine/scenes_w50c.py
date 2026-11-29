"""Cenas 04-06/12/2026: Appiah (t04), Schiller (t04b), Wolf (t05), Ibn Tufayl (t05b), Royce (t06), Santayana (t06b)."""
import re
from lib5 import *


# ============================================== 04/12 Appiah: conversar com o diferente
def t04a1():
    P = Paint(4401)
    backdrop(P, "day", 220, seed=4401, clouds=2)
    hill_houses(P, -10, SW + 10, 220, n=9, seed=44, lit=False)
    cobbles(P, 430)
    person(P, 400, 610, 300, coat=OCHRE, profile=0.8)
    person(P, 690, 610, 290, coat=(120, 76, 120), hair=(70, 44, 30), profile=-0.8)
    basket(P, 810, 610, 0.65, fill=(240, 150, 40))
    return fin(P, 4402)


def t04a2():
    P = Paint(4411)
    backdrop(P, "dusk", 200, sunp=(180, 190, 28), seed=4411, clouds=1)
    facade(P, 120, 400, 220, 480, col=(214, 190, 140))
    facade(P, 700, 980, 200, 480, col=(150, 176, 180), roof=(110, 60, 52))
    door(P, 210, 340, 300, 478, lit=True)
    door(P, 790, 330, 880, 478, lit=False, ajar=0.4)
    cobbles(P, 475, glow_x=260)
    person(P, 560, 610, 290, coat=OCHRE, profile=-0.5)
    suitcase(P, 680, 610, 0.9)
    return fin(P, 4412)


def t04a3():
    P = Paint(4421)
    backdrop(P, "night", 170, moonp=(880, 80, 22), seed=4421)
    P.layer(rect(120, 150, 960, 520), (70, 90, 96), op=0.99, wob=3, rim=0.3, vary=0.18)
    for i, x in enumerate((180, 380, 580, 780)):
        for j, y in enumerate((200, 330)):
            lit_window(P, x, y, x + 90, y + 80, silhouette=(i + j) % 2 == 0)
    cobbles(P, 520, glow_x=540)
    person(P, 540, 620, 190, coat=OCHRE, profile=0.1)
    return fin(P, 4422)


def t04a4():
    P = Paint(4431)
    backdrop(P, "day", 240, seed=4431, clouds=2)
    cobbles(P, 520)
    stall(P, 250, 830, 440, seed=44)
    person(P, 170, 620, 320, coat=OCHRE, profile=0.8)
    person(P, 910, 620, 310, coat=SAGE_COAT, hair=(150, 140, 130), profile=-0.8)
    strelitzia(P, 70, 600, 1.0)
    return fin(P, 4432)


def t04a5():
    P = Paint(4441)
    room_bg(P, (150, 120, 88))
    floor(P, 560, (90, 62, 40))
    window_frame(P, 410, 60, 670, 260, sky_top=(92, 148, 172), sky_bot=(232, 226, 200), seed=2)
    table(P, 150, 930, 450)
    P.layer(rrect(470, 360, 610, 450, 18), (150, 60, 48), op=0.98, wob=1, rim=0.3)
    P.layer(rect(455, 356, 625, 372), (110, 44, 38), op=0.98, wob=0.8)
    for k in range(3):
        stroke(P, [(500 + k * 40 + 8 * np.sin(t * 9 + k), 345 - t * 100) for t in np.linspace(0, 1, 20)], 5, CREAM, op=0.45, soft=2.4)
    basket(P, 790, 448, 0.7, fill=(206, 66, 52))
    for x in (260, 330):
        P.layer(ell(x, 436, 40, 20), (206, 150, 86), op=0.98, wob=1, rim=0.35)
    person(P, 130, 640, 330, coat=OCHRE, profile=0.8)
    person(P, 960, 640, 320, coat=BLUE_COAT, hair=(40, 30, 28), profile=-0.8)
    return fin(P, 4442)


def t04a6():
    P = Paint(4451)
    backdrop(P, "night", 190, moonp=(190, 90, 24), seed=4451)
    hill_houses(P, -10, SW + 10, 230, n=10, seed=45, lit=True)
    cobbles(P, 440, glow_x=700)
    string_lights(P, 420, 1040, 200, sag=45, n=11)
    for x, yb, h, c, pf in [(620, 580, 250, SAGE_COAT, 0.6), (730, 600, 270, RUST_COAT, 0.0), (850, 580, 250, BLUE_COAT, -0.6)]:
        person(P, x, yb, h, coat=c, profile=pf)
    person(P, 270, 620, 300, coat=OCHRE, profile=0.9)
    return fin(P, 4452)


def t04a7():
    P = Paint(4461)
    backdrop(P, "dawn", 280, sunp=(820, 260, 36), seed=4461, clouds=2)
    stone_wall(P, 450, SH + 5, seed=46)
    P.layer(rect(520, 240, 570, 620), (134, 124, 108), op=0.98, wob=2, rim=0.3, vary=0.2)
    person(P, 340, 640, 330, coat=OCHRE, profile=0.8)
    person(P, 760, 640, 320, coat=(60, 110, 96), hair=(190, 186, 180), profile=-0.8)
    flower(P, 546, 222, 26, (214, 86, 70))
    flower(P, 500, 250, 18, (232, 200, 70))
    hydrangea(P, 960, 460, 52, seed=7)
    return fin(P, 4462)


def t04b():
    P = Paint(4471)
    backdrop(P, "day", 340, seed=4471, clouds=3, island=True)
    P.layer(poly(ridge(450, 26, 47)), (70, 122, 70), op=0.98, wob=3, rim=0.25, vary=0.18)
    kite(P, 730, 180, 1.15, tail_to=(400, 420))
    person(P, 360, 600, 260, coat=OCHRE, profile=0.8)
    P.line([(390, 430), (730, 260)], w=2, alpha=0.7)
    for x in (120, 880, 960):
        hydrangea(P, x, 540, 46, seed=int(x))
    return fin(P, 4472)


# ============================================== 05/12 Susan Wolf: sentido
def t05a1():
    P = Paint(5501)
    backdrop(P, "dawn", 260, sunp=(850, 240, 38), seed=5501, clouds=2)
    floor(P, 450, (120, 94, 68))
    stone_wall(P, 400, 460, seed=55, cap=True)
    bench(P, 380, 610, 330)
    person(P, 340, 610, 280, coat=OCHRE, sit=True, profile=0.6)
    unfinished_basket(P, 700, 610, 1.1)
    strelitzia(P, 950, 590, 1.1)
    return fin(P, 5502)


def t05a2():
    P = Paint(5511)
    night_study(P, win=(80, 80, 320, 320), top=(120, 170, 190), bot=(246, 226, 180), stars=0)
    tv(P, 640, 140, 960, 330)
    bed(P, 220, 660, 470, col=(110, 130, 90))
    phone(P, 520, 424, w=100, lit=True)
    P.glow(500, 380, 130, (130, 180, 235), 0.45)
    person(P, 420, 485, 230, sit=True, coat=OCHRE, profile=0.7)
    stack_papers(P, 850, 540, n=5, w=120)
    return fin(P, 5512)


def t05a3():
    P = Paint(5521)
    room_bg(P, (40, 58, 66))
    floor(P, 560, (74, 52, 36))
    clock_round(P, 540, 130, r=60, hands=(0.45, 0.75))
    table(P, 130, 950, 440)
    # balança
    stroke(P, [(540, 440), (540, 270)], 14, (176, 128, 60))
    stroke(P, [(330, 300), (750, 250)], 10, (176, 128, 60))
    for x, y in [(330, 300), (750, 250)]:
        P.line([(x, y), (x - 60, y + 90)], w=2, alpha=0.7)
        P.line([(x, y), (x + 60, y + 90)], w=2, alpha=0.7)
        P.layer(ell(x, y + 92, 70, 14), (196, 150, 70), op=0.98, wob=0.8, rim=0.3)
    cup(P, 330, 386, w=56, steam=True)
    letter(P, 750, 328, w=84)
    return fin(P, 5522)


def t05a4():
    P = Paint(5531)
    backdrop(P, "day", 210, seed=5531, clouds=2)
    terrace(P, 300, 110, (58, 108, 68), seed=53)
    floor(P, 405, (140, 112, 80))
    santana(P, 800, 440, 1.25, lit=False)
    # artesão de vime
    chair(P, 300, 620, 290)
    person(P, 300, 610, 280, sit=True, coat=OCHRE, hair=(190, 186, 180), profile=0.7)
    unfinished_basket(P, 480, 610, 1.0)
    basket(P, 690, 600, 0.7)
    basket(P, 110, 610, 0.6, col=(160, 116, 70))
    return fin(P, 5532)


def t05a5():
    P = Paint(5541)
    room_bg(P, (160, 128, 92))
    floor(P, 560, (90, 62, 40))
    window_frame(P, 700, 60, 990, 300, sky_top=(92, 148, 172), sky_bot=(232, 226, 200), seed=2)
    table(P, 220, 880, 450)
    P.layer(ell(520, 430, 130, 34), (206, 150, 86), op=0.98, wob=1.5, rim=0.35)
    P.layer(ell(520, 414, 92, 20), (232, 184, 110), op=0.95, wob=1.5)
    for k in range(3):
        stroke(P, [(480 + k * 40 + 8 * np.sin(t * 9 + k), 395 - t * 90) for t in np.linspace(0, 1, 20)], 5, CREAM, op=0.45, soft=2.4)
    seedbed(P, 90, 200, 540, n=3, seed=3)
    pot_plant(P, 800, 448, 1.1, seed=8)
    person(P, 330, 640, 340, coat=OCHRE, profile=0.7)
    person(P, 900, 640, 250, coat=SAGE_COAT, profile=-0.8)
    return fin(P, 5542)


def t05a6():
    P = Paint(5551)
    backdrop(P, "day", 260, seed=5551, clouds=3)
    big_tree(P, 270, 540, 280, lean=-0.05, seed=55, crown=0.55)
    floor(P, 500, (74, 118, 68))
    # rede
    stroke(P, [(280, 390), (420, 480), (600, 505), (770, 470), (900, 380)], 34, (176, 98, 62))
    stroke(P, [(900, 640), (900, 360)], 18, (96, 66, 40))
    P.layer(ell(590, 468, 150, 28), OCHRE, op=0.97, wob=2, rim=0.3)
    P.layer(ell(745, 438, 30, 30), HAIR, op=0.98, wob=0.8)
    for x, y in [(170, 580), (420, 590), (700, 600), (980, 570)]:
        flower(P, x, y, 15, (232, 200, 70))
    return fin(P, 5552)


def t05a7():
    P = Paint(5561)
    backdrop(P, "dusk", 270, sunp=(300, 255, 40), seed=5561, clouds=1)
    floor(P, 470, (110, 86, 62))
    table(P, 400, 940, 490)
    unfinished_basket(P, 600, 490, 1.15)
    lantern(P, 850, 455, 1.0)
    person(P, 270, 630, 320, coat=OCHRE, profile=0.8)
    string_lights(P, 60, 1020, 70, sag=38, n=13)
    return fin(P, 5562)


def t05b():
    P = Paint(5571)
    backdrop(P, "dawn", 230, sunp=(220, 210, 34), seed=5571, clouds=2)
    foam(P, -10, SW + 10, 330, n=34, seed=57)
    P.layer(poly(ridge(380, 16, 58)), (74, 68, 66), op=0.99, wob=3, rim=0.3, vary=0.2)
    rock_pool(P, 600, 515, 230, 66)
    for x, y, c in [(540, 520, (206, 96, 60)), (680, 500, (232, 184, 92))]:
        flower(P, x, y, 18, c, petals=5)
    P.layer(ell(630, 545, 20, 12), (150, 100, 70), op=0.98, wob=0.8, rim=0.4)
    person(P, 270, 580, 270, coat=OCHRE, sit=True, profile=0.9)
    for x, y, rx in [(920, 470, 90), (110, 600, 80)]:
        boulder(P, x, y, rx, rx * 0.5, col=(86, 80, 76))
    return fin(P, 5572)


# ============================================== 06/12 Royce: lealdade
def t06a1():
    P = Paint(6601)
    backdrop(P, "night", 360, seed=6601, clouds=1)
    cliff(P, "right", top=380, seed=66, reach=480)
    lighthouse(P, 850, 400, 220)
    boat(P, 300, 440, 0.8, lit=True)
    return fin(P, 6602)


def t06a2():
    P = Paint(6611)
    night_study(P, win=(640, 70, 940, 330), top=(24, 48, 92), bot=(226, 152, 98), stars=0)
    christmas(P, y=40, n=17, sag=26)
    table(P, 220, 880, 460)
    chair(P, 290, 620, 300)
    person(P, 300, 610, 285, sit=True, coat=OCHRE, profile=0.7)
    phone(P, 470, 450, w=130, lit=True)
    letter(P, 650, 448, w=130)
    cup(P, 790, 456, steam=True)
    return fin(P, 6612)


def t06a3():
    P = Paint(6621)
    backdrop(P, "storm", 220, seed=6621)
    cobbles(P, 400)
    person(P, 540, 600, 270, coat=OCHRE, profile=0.1)
    for x, y, s in [(150, 280, -1), (930, 300, 1), (300, 150, -1), (790, 140, 1)]:
        stroke(P, [(540, 440), ((540 + x) / 2, (440 + y) / 2 + 40), (x, y)], 5, (220, 196, 140))
        P.layer(poly([(x, y - 30), (x + s * 56, y - 8), (x, y + 16)]), (196, 138, 52), op=0.97, wob=1, rim=0.3)
    return fin(P, 6622)


def t06a4():
    P = Paint(6631)
    backdrop(P, "dawn", 250, sunp=(780, 235, 36), seed=6631, clouds=2)
    floor(P, 430, (120, 100, 76))
    boat(P, 860, 400, 0.9, sail=True)
    net(P, 280, 400, 800, 540, step=36)
    person(P, 250, 620, 280, coat=OCHRE, sit=True, profile=0.8)
    person(P, 830, 620, 275, coat=BLUE_COAT, hair=(150, 140, 130), sit=True, profile=-0.8)
    basket(P, 970, 590, 0.6)
    return fin(P, 6632)


def t06a5():
    P = Paint(6641)
    backdrop(P, "day", 230, seed=6641, clouds=2)
    hill_houses(P, -10, 380, 240, n=5, seed=64, lit=False)
    cobbles(P, 420)
    facade(P, 640, 960, 220, 520, col=(216, 196, 150))
    door(P, 750, 340, 860, 518, lit=True, ajar=0.35)
    person(P, 805, 518, 160, coat=(120, 96, 120), hair=(222, 220, 214), profile=-0.2)
    person(P, 520, 610, 300, coat=OCHRE, profile=0.8)
    basket(P, 640, 530, 0.55, fill=(240, 150, 40))
    return fin(P, 6642)


def t06a6():
    P = Paint(6651)
    backdrop(P, "dusk", 270, sunp=(540, 255, 30), seed=6651, clouds=2)
    cobbles(P, 440, glow_x=760)
    # bifurcação: dois caminhos
    P.layer(poly([(430, SH + 5), (650, SH + 5), (590, 470), (860, 360), (780, 350), (540, 450), (300, 350), (220, 362), (490, 470)]),
            (170, 148, 112), op=0.92, wob=3, rim=0.3)
    stroke(P, [(850, 520), (850, 370)], 14, (96, 66, 40))
    P.layer(poly([(780, 372), (900, 372), (930, 392), (900, 412), (780, 412)]), (176, 128, 76), op=0.98, wob=1, rim=0.3)
    person(P, 520, 610, 270, coat=OCHRE, profile=-0.2)
    lantern(P, 200, 520, 1.0)
    return fin(P, 6652)


def t06a7():
    P = Paint(6661)
    backdrop(P, "night", 330, moonp=(200, 100, 26), seed=6661)
    cliff(P, "right", top=400, seed=67, reach=520)
    lighthouse(P, 880, 420, 190)
    stone_wall(P, 500, SH + 5, seed=68, x0=-5, x1=640)
    person(P, 300, 630, 300, coat=OCHRE, profile=0.7)
    person(P, 450, 630, 285, coat=SAGE_COAT, profile=0.7)
    return fin(P, 6662)


def t06b():
    P = Paint(6671)
    backdrop(P, "dusk", 300, sunp=(820, 280, 34), seed=6671, clouds=2)
    P.layer(poly(ridge(440, 18, 69)), (96, 100, 62), op=0.98, wob=3, rim=0.25, vary=0.2)
    top = big_tree(P, 330, 580, 300, lean=0.06, leaf=(206, 116, 48), seed=61, crown=0.55)
    leafy(P, top + 80, 250, 90, (232, 168, 60), n=18, seed=62)
    autumn_leaves(P, 150, 900, 180, 590, n=80, seed=63)
    bench(P, 680, 580, 290)
    person(P, 660, 580, 250, coat=OCHRE, sit=True, profile=0.6)
    for x in (140, 960):
        flower(P, x, 560, 20, (214, 110, 140))
    return fin(P, 6672)


SCENES = {n: f for n, f in globals().items() if re.match(r"^t\d\d", n) and callable(f)}

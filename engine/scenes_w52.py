"""Cenas 14-20/12/2026 (w52): u14..u20 (carrosséis a1-a7 e imagens únicas b)."""
import re
from scenes_w51a import *

RED, GRN, WHT = (170, 62, 52), (52, 108, 80), (236, 228, 208)


def mug(P, x, y, s=1.0, broken=False, col=(96, 140, 170)):
    if not broken:
        cup(P, x, y, w=int(80 * s), col=col)
        return
    for pts in ([(x - 70, y), (x - 55, y - 55), (x - 20, y - 40), (x - 25, y)], [(x + 5, y), (x + 35, y - 45), (x + 70, y - 20), (x + 55, y)],
                [(x - 8, y - 2), (x + 8, y - 24), (x + 18, y - 4)]):
        P.layer(poly(pts), col, op=0.98, wob=1.5, rim=0.35)
    P.layer(ell(x + 90, y - 2, 50, 8), (90, 60, 40), op=0.7, wob=4)


def bread(P, x, y, s=1.0):
    P.layer(ell(x, y - 24 * s, 60 * s, 30 * s), (196, 138, 70), op=0.98, wob=2, rim=0.35)
    for dx in (-24, 0, 24):
        P.line([(x + dx * s - 8, y - 44 * s), (x + dx * s + 8, y - 24 * s)], w=3, alpha=0.5, color=(120, 70, 30))


def gift(P, x, ybase, w=90, col=RED, rib=GOLD):
    P.layer(rect(x - w / 2, ybase - w * 0.7, x + w / 2, ybase), col, op=0.98, wob=1, rim=0.3)
    P.layer(rect(x - 6, ybase - w * 0.7, x + 6, ybase), rib, op=0.97, wob=0.6)
    P.layer(ell(x - 12, ybase - w * 0.74, 14, 8), rib, op=0.97, wob=0.6)
    P.layer(ell(x + 12, ybase - w * 0.74, 14, 8), rib, op=0.97, wob=0.6)


def star(P, x, y, r, col=(250, 224, 150)):
    pts = [(x + np.cos(a) * (r if i % 2 == 0 else r * 0.42), y + np.sin(a) * (r if i % 2 == 0 else r * 0.42))
           for i, a in enumerate(np.linspace(-np.pi / 2, 1.5 * np.pi, 11))]
    P.layer(poly(pts), col, op=0.98, wob=0.8, rim=0.2)


def plant(P, x, y, wilt=False, s=1.0):
    P.layer(poly([(x - 36 * s, y - 56 * s), (x + 36 * s, y - 56 * s), (x + 26 * s, y), (x - 26 * s, y)]), (176, 96, 60), op=0.98, wob=1, rim=0.3)
    col = (150, 130, 60) if wilt else (54, 120, 80)
    for dx, dy in ((-50, -30), (-24, -90), (0, -100), (28, -84), (52, -28)):
        top = (x + dx * s, y - 56 * s + (dy * 0.3 + 30 if wilt else dy) * s)
        stroke(P, [(x, y - 56 * s), ((x + top[0]) / 2, min(top[1], y - 56 * s) - 30 * s), top], 5 * s, col)
        P.layer(ell(top[0], top[1], 18 * s, 10 * s), col, op=0.97, wob=2, rim=0.25)


def home(seed, wall=(34, 56, 66), win=True, **kw):
    P = Paint(seed)
    night_study(P, wall=wall, win=(690, 70, 980, 320) if win else None, **kw)
    return P


def pair(P, x1, x2, y=600, h=290, sit=True, c2=BLU):
    person(P, x1, y, h, coat=OCHRE, sit=sit, profile=0.6)
    person(P, x2, y, h, coat=c2, sit=sit, profile=-0.6)


def sky_scene(seed, mode="dusk", horizon=300, **kw):
    P = Paint(seed)
    backdrop(P, mode, horizon, seed=seed, **kw)
    return P


# ---------------- 14: al-Kindi
def u14a1():
    P = home(1401); table(P, 140, 940, 450); mug(P, 500, 446, broken=True); person(P, 260, 610, 290, sit=True, profile=0.8); lamp(P, 820, 452, h=140); return fin(P, 1)
def u14a2():
    P = Paint(1402); room_bg(P, (58, 72, 76)); floor(P, 520); window_frame(P, 90, 80, 380, 300, sky_top=(110, 140, 160), sky_bot=(200, 196, 180)); rain(P, 100, 370, 90, 290, n=60); table(P, 220, 920, 440); mug(P, 420, 436, broken=True); phone(P, 680, 424, w=110, lit=False); person(P, 860, 610, 300, profile=-0.5); return fin(P, 2)
def u14a3():
    P = home(1403, win=False); bookshelf(P, 70, 70, 330, 480, rows=4, seed=14); table(P, 380, 1010, 450); mug(P, 560, 446, s=1.4, col=(176, 98, 62)); framed(P, 720, 300, 860, 430); candle(P, 920, 448, h=60); P.glow(560, 400, 90, WARM, 0.5); return fin(P, 3)
def u14a4():
    P = sky_scene(1404, "night", 330, moonp=(760, 110, 30)); P.stars(50, 260); terrace(P, 450, 200, (60, 84, 76), seed=4); globe(P, 250, 480, 60); person(P, 560, 600, 300, coat=(40, 88, 96), profile=0.3); lantern(P, 700, 540, 1.0); return fin(P, 4)
def u14a5():
    P = home(1405); table(P, 120, 960, 450); letter(P, 500, 438, w=240, tilt=-0.04, stamp=False); book(P, 260, 446, w=110, open_=False, col=(150, 70, 52)); lamp(P, 760, 452, h=150); person(P, 880, 620, 280, sit=True, profile=-0.7); return fin(P, 5)
def u14a6():
    P = sky_scene(1406, "dusk", 300, sunp=(200, 270, 34), clouds=3); terrace(P, 420, 220, (70, 96, 74), seed=6); bench(P, 540, 600, 460); pair(P, 470, 610, h=260); return fin(P, 6)
def u14a7():
    P = sky_scene(1407, "day", 320, clouds=2); cliff(P, side="right", top=430, seed=7, col=(66, 72, 66), reach=560); person(P, 780, 480, 250, profile=-0.8); autumn_leaves(P, 150, 650, 80, 400, n=36, seed=14); gulls(P, [(300, 170, 1.1), (400, 120, 0.8)]); return fin(P, 7)
def u14b():
    P = home(1408, top=(26, 40, 80)); table(P, 150, 930, 460); book(P, 540, 450, w=300); candle(P, 800, 458, h=90); cup(P, 270, 456); person(P, 540, 640, 230, sit=True); return fin(P, 8)

# ---------------- 15: Baier
def u15a1():
    P = sky_scene(1501, "day", 250, clouds=2); hill_houses(P, -10, 500, 250, n=7, seed=15, lit=False); cobbles(P, 430); person(P, 420, 620, 300, profile=0.5); person(P, 700, 600, 260, coat=BLU, profile=-0.4); person(P, 860, 580, 210, coat=GRN, profile=-0.2); return fin(P, 9)
def u15a2():
    P = sky_scene(1502, "day", 260, clouds=1); facade(P, 60, 620, 150, 500); stall(P, 620, 1020, 420); bread(P, 720, 420); bread(P, 860, 420, 0.8); basket(P, 950, 418, 0.7); cobbles(P, 510); person(P, 380, 620, 290, profile=0.7); return fin(P, 10)
def u15a3():
    P = home(1503, wall=(40, 46, 60), win=False); door(P, 420, 110, 660, 540, lit=False); person(P, 760, 620, 320, profile=-0.6); lamp(P, 200, 560, h=200, g=0.4); return fin(P, 11)
def u15a4():
    P = sky_scene(1504, "day", 340, clouds=4); terrace(P, 470, 180, (86, 124, 82), seed=15); kite(P, 700, 190, 0.9, tail_to=(520, 420)); P.line([(700, 250), (380, 450)], w=2, alpha=0.6); person(P, 360, 600, 260, profile=0.8); person(P, 450, 600, 150, coat=RED, profile=0.6); return fin(P, 12)
def u15a5():
    P = home(1505); table(P, 160, 920, 460); clock_round(P, 260, 200, r=70, hands=(0.0, 0.75)); letter(P, 420, 450, w=170); cup(P, 660, 456); pair(P, 270, 810, y=630); return fin(P, 13)
def u15a6():
    P = sky_scene(1506, "night", 290, moonp=(220, 100, 24)); stone_wall(P, 420, SH + 5, seed=15); door(P, 600, 240, 760, 500, lit=True, ajar=0.15); person(P, 360, 620, 290, profile=0.6); pot_plant(P, 840, 520, 1.1, seed=15); return fin(P, 14)
def u15a7():
    P = sky_scene(1507, "dusk", 300, sunp=(540, 290, 48), clouds=2, island=True); pier(P, 140, 940, 520); pair(P, 460, 620, y=520, h=220, sit=False); gulls(P, [(200, 140, 1.0), (880, 180, 0.9)]); return fin(P, 15)
def u15b():
    P = home(1508, wall=(52, 46, 48)); table(P, 100, 980, 450); bread(P, 420, 446, 1.2); cup(P, 300, 446); cup(P, 700, 446); candle(P, 570, 448, h=80); gift(P, 850, 448, w=70, col=GRN); pair(P, 190, 900, y=640, h=270); christmas(P, 50); return fin(P, 16)

# ---------------- 16: Noddings
def u16a1():
    P = sky_scene(1601, "dusk", 300, sunp=(860, 280, 30), clouds=2); terrace(P, 400, 250, (70, 100, 72), seed=16); bench(P, 540, 590, 520); pair(P, 440, 650, y=590, h=270); return fin(P, 17)
def u16a2():
    P = home(1602, wall=(60, 62, 70)); table(P, 200, 880, 450); cup(P, 470, 446); cup(P, 610, 446); pair(P, 250, 830); paper_tag(P, 690, 130, 90, 0.1); paper_tag(P, 560, 200, 80, -0.15); paper_tag(P, 800, 230, 70, 0.05); return fin(P, 18)
def u16a3():
    P = home(1603, win=False); ladder(P, 200, 580, 380, lean=50); clock_round(P, 560, 190, r=80, hands=(0.9, 0.3)); table(P, 620, 1000, 450); stack_papers(P, 760, 448, n=6); wheel(P, 900, 420, 30); person(P, 440, 620, 300, profile=0.2); return fin(P, 19)
def u16a4():
    P = home(1604, top=(30, 50, 90), bot=(220, 150, 100)); floor(P, 540); chair(P, 300, 610, h=260, facing=1); chair(P, 780, 610, h=260, facing=-1); pair(P, 340, 740, y=610, h=300); lamp(P, 540, 560, h=130); return fin(P, 20)
def u16a5():
    P = sky_scene(1605, "day", 270, clouds=2); levada(P, 520); laurel_trunks(P, [(90, 40, 0, (60, 56, 48)), (980, 48, 0, (50, 48, 42))]); person(P, 450, 500, 270, profile=0.7); person(P, 610, 500, 260, coat=BLU, profile=-0.7); fern(P, 180, 500); fern(P, 900, 505); return fin(P, 21)
def u16a6():
    P = home(1606); bed(P, 140, 700, 440); ochre_coat_folded(P, 560, 420); lamp(P, 820, 560, h=200, g=0.5); table(P, 760, 930, 470); cup(P, 880, 466); return fin(P, 22)
def u16a7():
    P = sky_scene(1607, "night", 260, moonp=(540, 90, 26)); P.stars(40, 220); hill_houses(P, 560, SW + 10, 250, n=6, seed=16); stone_wall(P, 480, SH + 5, seed=16); pair(P, 300, 430, y=600, h=250, sit=False); lantern(P, 520, 470, 0.9); return fin(P, 23)
def u16b():
    P = sky_scene(1608, "dusk", 310, sunp=(760, 290, 40), clouds=2); terrace(P, 430, 220, (80, 110, 74), seed=8); seedbed(P, 220, 640, 500, n=7, seed=16); watering_can(P, 760, 560, 1.0); person(P, 900, 620, 260, profile=-0.6); return fin(P, 24)

# ---------------- 17: Illich / Miskawayh
def u17a1():
    P = home(1701); table(P, 120, 960, 450); phone(P, 300, 428, w=110); phone(P, 540, 428, w=110); phone(P, 780, 428, w=110)
    for x in (300, 540, 780):
        P.glow(x, 400, 50, (150, 200, 240), 0.6)
    pair(P, 190, 900, y=630, h=280); return fin(P, 25)
def u17a2():
    P = home(1702, wall=(24, 36, 52)); tv(P, 110, 160, 420, 360); bench(P, 700, 590, 500, col=(90, 60, 70)); person(P, 610, 590, 260, sit=True, profile=-0.8); person(P, 830, 590, 260, coat=BLU, sit=True, profile=-0.8); phone(P, 720, 540, w=60); return fin(P, 26)
def u17a3():
    P = home(1703, wall=(62, 52, 44)); table(P, 120, 960, 450); wheel(P, 260, 390, 56); unfinished_basket(P, 540, 448, 1.3); basket(P, 800, 448, 1.0); ladder(P, 1000, 560, 300, w=50); return fin(P, 27)
def u17a4():
    P = sky_scene(1704, "day", 260, clouds=2); hill_houses(P, -10, 420, 250, n=5, seed=17, lit=False); cobbles(P, 440); table(P, 420, 860, 470); bread(P, 640, 466); pair(P, 440, 860, y=630, h=260, sit=False); person(P, 650, 560, 170, coat=GRN); return fin(P, 28)
def u17a5():
    P = home(1705, wall=(56, 60, 62)); christmas(P, 60); table(P, 100, 980, 450); P.layer(ell(520, 440, 150, 20), (240, 228, 196), op=0.95, wob=5); bread(P, 520, 440)
    for x in (320, 400, 690):
        star(P, x, 436, 22, (214, 160, 80))
    pair(P, 220, 860, y=630, h=290); person(P, 540, 640, 190, coat=RED, sit=True); return fin(P, 29)
def u17a6():
    P = sky_scene(1706, "dusk", 300, sunp=(300, 280, 36), clouds=2); terrace(P, 420, 230, (64, 96, 70), seed=17); guitar(P, 600, 520, 1.1); notes(P, [(660, 380, 1.0), (720, 330, 1.1), (780, 370, 0.9)]); pair(P, 500, 760, y=610, h=250); phone(P, 260, 580, w=80, face_down=True); return fin(P, 30)
def u17a7():
    P = home(1707, wall=(48, 40, 40), win=False); christmas(P, 70); table(P, 160, 920, 440)
    r = np.random.default_rng(17)
    for _ in range(60):
        P.layer(ell(r.uniform(240, 840), r.uniform(428, 462), r.uniform(4, 18), r.uniform(2, 6)), WHT, op=0.8, wob=2)
    bread(P, 420, 436); star(P, 640, 430, 34, (214, 160, 80)); candle(P, 800, 438, h=80); return fin(P, 31)
def u17b():
    P = sky_scene(1708, "day", 290, clouds=2); levada(P, 540); stone_stairs(P, 120, 560, 300, 510, steps=8); person(P, 300, 430, 210, profile=0.5); flower(P, 700, 470, 26, (200, 90, 110)); flower(P, 780, 440, 22, (230, 190, 90)); sapling(P, 900, 510, 160); return fin(P, 32)

# ---------------- 18: Elisabeth / Certeau
def u18a1():
    P = home(1801, wall=(18, 28, 46), stars=30); clock_round(P, 200, 180, r=80, hands=(0.9167, 0.0)); bed(P, 200, 800, 470); person(P, 620, 520, 230, coat=(140, 150, 170), sit=True); moon(P, 880, 140, 24); return fin(P, 33)
def u18a2():
    P = home(1802, wall=(54, 56, 66)); table(P, 120, 960, 450); stack_papers(P, 320, 448, n=8); stack_papers(P, 500, 448, n=4); cup(P, 760, 446, steam=False); lamp(P, 880, 452, h=130, g=0.4); person(P, 640, 630, 300, sit=True, profile=-0.2); return fin(P, 34)
def u18a3():
    P = sky_scene(1803, "night", 230, moonp=(150, 90, 22)); rain(P, 0, SW, 0, 420, n=110); facade(P, 260, 820, 210, 620); lit_window(P, 480, 340, 600, 440, silhouette=True); cobbles(P, 560); return fin(P, 35)
def u18a4():
    P = home(1804, wall=(30, 44, 52), win=False); bookshelf(P, 800, 70, 1010, 450, rows=5, seed=18); table(P, 160, 740, 450); letter(P, 340, 438, w=200); letter(P, 560, 442, w=150, tilt=0.08); candle(P, 700, 448, h=100); person(P, 240, 630, 300, coat=(128, 60, 70), sit=True, profile=0.7); window_frame(P, 440, 80, 660, 290, sky_top=NAVY, sky_bot=(30, 82, 96), stars=14); return fin(P, 36)
def u18a5():
    P = sky_scene(1805, "day", 280, sunp=(220, 120, 36), clouds=1); terrace(P, 410, 240, (100, 130, 84), seed=18); table(P, 330, 760, 470); bread(P, 470, 466); cup(P, 620, 466); person(P, 820, 620, 280, sit=True, profile=-0.7); hydrangea(P, 140, 540, 60); return fin(P, 37)
def u18a6():
    P = sky_scene(1806, "dusk", 320, clouds=5); cliff(P, side="left", top=440, seed=18, col=(50, 56, 62), reach=540); bench(P, 300, 470, 260); person(P, 300, 470, 220, sit=True, profile=0.6); boat(P, 820, 420, 0.7); return fin(P, 38)
def u18a7():
    P = home(1807, wall=(20, 34, 54), stars=36); bed(P, 220, 860, 450, col=(58, 100, 120)); P.layer(ell(320, 412, 34, 30), HAIR, op=0.98, wob=1); P.layer(ell(590, 440, 240, 36), (58, 100, 120), op=0.98, wob=3, rim=0.3); moon(P, 760, 130, 26); pot_plant(P, 120, 560, 1.0, seed=18); return fin(P, 39)
def u18b():
    P = sky_scene(1808, "day", 230, clouds=2); facade(P, -10, 300, 160, 450); facade(P, 760, SW + 10, 130, 450, col=(214, 196, 150)); cobbles(P, 430); stall(P, 340, 560, 420); flower(P, 400, 415, 22, RED); flower(P, 470, 405, 24, (230, 190, 90)); person(P, 660, 620, 290, profile=-0.7); gulls(P, [(620, 120, 0.9)]); return fin(P, 40)

# ---------------- 19: Bacon / Wiredu
def u19a1():
    P = sky_scene(1901, "dusk", 280, sunp=(820, 260, 30), clouds=2); hill_houses(P, -10, 420, 260, n=6, seed=19); cobbles(P, 440); person(P, 480, 620, 310, profile=0.3); phone(P, 590, 470, w=70); P.glow(590, 470, 60, WARM, 0.6); return fin(P, 41)
def u19a2():
    P = home(1902, wall=(40, 40, 58)); christmas(P, 50); chair(P, 300, 610, h=270, facing=1); person(P, 330, 610, 300, sit=True, profile=0.1); table(P, 420, 700, 460); cup(P, 500, 456, steam=False); phone(P, 620, 440, w=80, face_down=True); return fin(P, 42)
def u19a3():
    P = sky_scene(1903, "night", 300, moonp=(800, 110, 20)); rain(P, 0, SW, 0, 500, n=90); stone_wall(P, 500, SH + 5, seed=19); person(P, 420, 540, 280, profile=0.5); suitcase(P, 520, 560, 0.8, col=(60, 60, 80)); lantern(P, 860, 470, 0.7, g=0.5); return fin(P, 43)
def u19a4():
    P = sky_scene(1904, "dusk", 300, sunp=(540, 270, 56), clouds=2); terrace(P, 420, 230, (66, 90, 70), seed=19); pair(P, 440, 640, y=600, h=280); string_lights(P, 100, 980, 60, sag=40); table(P, 500, 580, 540, legs=True); cup(P, 540, 536); return fin(P, 44)
def u19a5():
    P = home(1905); table(P, 160, 920, 450); phone(P, 540, 420, w=150); waves_ring(P, 540, 390, n=4, r0=90); cup(P, 780, 446); person(P, 320, 630, 300, sit=True, profile=0.6); return fin(P, 45)
def u19a6():
    P = sky_scene(1906, "day", 250, clouds=2); santana(P, 250, 500, 1.1, lit=True); santana(P, 860, 480, 0.8, lit=True); cobbles(P, 500, glow_x=250); door(P, 225, 420, 275, 495, lit=True); person(P, 520, 620, 270, profile=-0.6); person(P, 640, 600, 230, coat=BLU, profile=-0.4); return fin(P, 46)
def u19a7():
    P = sky_scene(1907, "night", 330, moonp=(200, 110, 26)); P.stars(60, 260); cliff(P, side="right", top=450, seed=20, col=(34, 48, 54), reach=600); pair(P, 690, 830, y=490, h=220); bird(P, 320, 230, 1.2, col=(236, 228, 208)); bird(P, 420, 180, 0.9, col=(236, 228, 208)); return fin(P, 47)
def u19b():
    P = home(1908, wall=(50, 46, 52)); christmas(P, 48); table(P, 90, 990, 450); candle(P, 540, 448, h=110); bread(P, 360, 446); bread(P, 720, 446, 0.8)
    for x in (250, 470, 620, 830):
        cup(P, x, 446, w=54, steam=False)
    for x, c, pr in ((170, OCHRE, 0.7), (400, GRN, 0.3), (680, RED, -0.3), (910, BLU, -0.7)):
        person(P, x, 650, 260, coat=c, sit=True, profile=pr)
    return fin(P, 48)

# ---------------- 20: Boff / Rubem Alves
def u20a1():
    P = home(2001, wall=(66, 70, 66), top=(120, 160, 180), bot=(230, 214, 170), stars=0); table(P, 160, 920, 450); plant(P, 420, 448, wilt=True, s=1.4); letter(P, 660, 440, w=150); pot_plant(P, 860, 448, 0.7, kind="sprout"); return fin(P, 49)
def u20a2():
    P = home(2002, wall=(58, 60, 72)); table(P, 120, 960, 450); plant(P, 260, 448, wilt=True); phone(P, 520, 430, w=100); stack_papers(P, 720, 448, n=5); clock_round(P, 450, 180, r=60, hands=(0.6, 0.1)); person(P, 900, 630, 280, profile=-0.6); return fin(P, 50)
def u20a3():
    P = sky_scene(2003, "day", 270, clouds=3); hill_houses(P, -10, SW + 10, 260, n=11, seed=20, lit=False); cobbles(P, 440)
    for k, x in enumerate((180, 260, 340)):
        P.line([(x, 500 + k * 20), (x + 130, 500 + k * 20)], w=3, alpha=0.35)
    person(P, 620, 620, 300, profile=0.8); suitcase(P, 730, 500, 0.6); autumn_leaves(P, 100, 500, 420, 620, n=30, seed=20); return fin(P, 51)
def u20a4():
    P = sky_scene(2004, "dusk", 300, sunp=(780, 270, 38), clouds=2); terrace(P, 420, 230, (78, 112, 76), seed=20); big_tree(P, 240, 520, 300, seed=20, crown=0.55); sapling(P, 600, 540, 130); watering_can(P, 500, 560, 0.7); person(P, 780, 620, 280, profile=-0.6); return fin(P, 52)
def u20a5():
    P = home(2005, wall=(64, 72, 70), top=(110, 160, 186), bot=(236, 216, 170), stars=0); table(P, 160, 920, 450); plant(P, 480, 448, s=1.5); watering_can(P, 300, 380, 0.9); person(P, 170, 640, 310, profile=0.7); return fin(P, 53)
def u20a6():
    P = home(2006, wall=(50, 52, 56)); floor(P, 540); table(P, 220, 860, 450); P.layer(ell(540, 442, 90, 14), WHT, op=0.98, wob=1.5); bread(P, 540, 440, 0.8); pair(P, 260, 820, y=630, h=300); ladybug(P, 950, 500, 14); pot_plant(P, 120, 560, 1.1, seed=20); return fin(P, 54)
def u20a7():
    P = sky_scene(2007, "night", 260, moonp=(860, 100, 24)); P.stars(30, 200); facade(P, 240, 840, 240, 560, col=(214, 196, 150)); lit_window(P, 320, 340, 430, 450); lit_window(P, 640, 340, 750, 450); door(P, 500, 420, 580, 555, lit=True); plant(P, 420, 560); plant(P, 670, 560); cobbles(P, 560, glow_x=540); return fin(P, 55)
def u20b():
    P = sky_scene(2008, "dusk", 300, sunp=(540, 280, 42), clouds=2, island=True); terrace(P, 430, 220, (60, 92, 70), seed=28); big_tree(P, 900, 600, 320, seed=28, crown=0.55); bench(P, 480, 590, 460); pair(P, 390, 570, y=590, h=260); return fin(P, 56)


SCENES = {n: f for n, f in globals().items() if re.match(r"^u\d\d", n) and callable(f)}

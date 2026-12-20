"""Cenas 21-27/12/2026 (w53): v21..v27 (carrosséis a1-a7 e imagens únicas b)."""
import re
from scenes_w52 import *


def kettle(P, x, y, s=1.0):
    P.layer(ell(x, y - 26 * s, 38 * s, 28 * s), (96, 140, 150), op=0.98, wob=1.5, rim=0.35)
    P.layer(rect(x - 8 * s, y - 62 * s, x + 8 * s, y - 48 * s), (70, 60, 50), op=0.98, wob=1)
    P.line([(x + 36 * s, y - 36 * s), (x + 64 * s, y - 52 * s)], w=6, alpha=0.9, color=(96, 140, 150))


def sailboat(P, x, y, s=1.0):
    boat(P, x, y, s, lit=False, sail=True)


# ---------------- 21: Ibn Rushd / Foot
def v21a1():
    P = home(2101); table(P, 140, 940, 450); book(P, 480, 446, w=240); lamp(P, 800, 452, h=150); cup(P, 270, 446); person(P, 250, 630, 290, sit=True, profile=0.7); return fin(P, 61)
def v21a2():
    P = home(2102, wall=(54, 58, 66)); table(P, 120, 960, 450); cup(P, 300, 446); cup(P, 520, 446); cup(P, 740, 446); pair(P, 200, 820, y=630, h=290); person(P, 520, 640, 230, coat=GRN, sit=True, profile=0.0); clock_round(P, 540, 190, r=64, hands=(0.55, 0.2)); return fin(P, 62)
def v21a3():
    P = sky_scene(2103, "dusk", 280, sunp=(240, 270, 34), clouds=2); stone_stairs(P, 300, 800, 330, 640, steps=9); person(P, 420, 640, 300, profile=0.5); lantern(P, 760, 330, 1.0); return fin(P, 63)
def v21a4():
    P = sky_scene(2104, "night", 330, moonp=(820, 110, 26)); P.stars(60, 260); terrace(P, 450, 200, (56, 80, 74), seed=21); telescope(P, 540, 560, 1.3); person(P, 740, 610, 300, profile=-0.6); return fin(P, 64)
def v21a5():
    P = home(2105, wall=(46, 52, 62)); table(P, 120, 960, 450); letter(P, 380, 438, w=210, tilt=-0.03, stamp=False); book(P, 640, 446, w=190); candle(P, 840, 448, h=80); person(P, 260, 630, 290, sit=True, profile=0.7); return fin(P, 65)
def v21a6():
    P = sky_scene(2106, "day", 320, clouds=3); cliff(P, side="left", top=440, seed=21, col=(70, 74, 68), reach=560); person(P, 330, 470, 240, profile=0.8); gulls(P, [(620, 160, 1.1), (760, 210, 0.8), (860, 140, 0.9)]); return fin(P, 66)
def v21a7():
    P = sky_scene(2107, "night", 260, moonp=(300, 100, 24)); P.stars(70, 220); lighthouse(P, 760, 520, h=260, beam=True); stone_wall(P, 520, SH + 5, seed=21); person(P, 340, 640, 290, profile=0.6); return fin(P, 67)
def v21b():
    P = sky_scene(2108, "day", 290, clouds=2); terrace(P, 430, 220, (74, 108, 76), seed=21); sapling(P, 520, 560, 220); P.line([(560, 520), (560, 340)], w=5, alpha=0.8, color=(120, 80, 50)); person(P, 340, 620, 280, profile=0.8); watering_can(P, 760, 570, 0.8, pour=False); return fin(P, 68)

# ---------------- 22: Berlin / Sextus
def v22a1():
    P = sky_scene(2201, "dusk", 300, sunp=(540, 280, 44), clouds=2); terrace(P, 420, 240, (66, 92, 72), seed=22); stone_stairs(P, 80, 460, 360, 600, steps=6); stone_stairs(P, 620, 1000, 360, 600, steps=6); person(P, 540, 640, 300, profile=0.0); return fin(P, 69)
def v22a2():
    P = home(2202); table(P, 140, 940, 450); suitcase(P, 300, 446, 0.8); book(P, 700, 446, w=200, open_=False, col=(150, 70, 52)); clock_round(P, 540, 190, r=64, hands=(0.1, 0.6)); person(P, 540, 640, 280, sit=True, profile=0.3); return fin(P, 70)
def v22a3():
    P = home(2203, wall=(40, 46, 60), win=False); door(P, 130, 110, 400, 540, lit=True); door(P, 660, 110, 930, 540, lit=False); person(P, 530, 630, 310, profile=0.0); return fin(P, 71)
def v22a4():
    P = sky_scene(2204, "dusk", 300, sunp=(820, 280, 38), clouds=2, island=True); pier(P, 100, 1000, 520); boat(P, 260, 470, 0.9); boat(P, 780, 470, 0.9, lit=True); person(P, 530, 520, 260, profile=0.0); return fin(P, 72)
def v22a5():
    P = home(2205, wall=(52, 56, 62)); table(P, 120, 960, 450); stack_papers(P, 300, 448, n=6); stack_papers(P, 760, 448, n=3); clock_round(P, 540, 200, r=70, hands=(0.95, 0.4)); person(P, 540, 650, 280, sit=True, profile=0.0); return fin(P, 73)
def v22a6():
    P = sky_scene(2206, "day", 290, clouds=3); stone_wall(P, 470, SH + 5, seed=22); bench(P, 520, 560, 420); person(P, 480, 560, 230, sit=True, profile=0.6); ochre_coat_folded(P, 640, 530, 110); autumn_leaves(P, 100, 980, 200, 520, n=26, seed=22); return fin(P, 74)
def v22a7():
    P = sky_scene(2207, "dusk", 300, sunp=(300, 280, 40), clouds=2); terrace(P, 430, 220, (72, 100, 72), seed=23); string_lights(P, 120, 960, 70, sag=36); pair(P, 440, 640, y=600, h=270); return fin(P, 75)
def v22b():
    P = home(2208, top=(26, 40, 80)); table(P, 150, 930, 460); letter(P, 420, 450, w=170, tilt=-0.03); cup(P, 640, 456); candle(P, 800, 458, h=80); clock_round(P, 300, 200, r=60, hands=(0.7, 0.0)); person(P, 540, 650, 240, sit=True, profile=0.4); return fin(P, 76)

# ---------------- 23: Astell / Avicena
def v23a1():
    P = home(2301, win=False); bookshelf(P, 600, 70, 1010, 500, rows=5, seed=23); window_frame(P, 90, 80, 400, 330, sky_top=NAVY, sky_bot=(30, 82, 96), stars=14); table(P, 100, 560, 470); book(P, 300, 466, w=190); person(P, 240, 640, 290, sit=True, profile=0.8); return fin(P, 77)
def v23a2():
    P = home(2302, wall=(54, 56, 60)); table(P, 120, 960, 450); stack_papers(P, 280, 448, n=3); book(P, 540, 446, w=170, open_=False); clock_round(P, 760, 200, r=60, hands=(0.4, 0.95)); person(P, 800, 630, 280, sit=True, profile=-0.4); return fin(P, 78)
def v23a3():
    P = home(2303, win=False); bookshelf(P, 120, 70, 520, 470, rows=5, seed=33); ladder(P, 640, 580, 420, lean=-40); person(P, 700, 610, 280, profile=-0.7); lamp(P, 900, 560, h=190, g=0.5); return fin(P, 79)
def v23a4():
    P = sky_scene(2304, "day", 270, clouds=2); terrace(P, 420, 240, (84, 120, 80), seed=24); big_tree(P, 240, 560, 320, seed=24, crown=0.6); sapling(P, 640, 560, 120); sapling(P, 820, 560, 190); return fin(P, 80)
def v23a5():
    P = home(2305, wall=(44, 52, 60)); table(P, 120, 960, 450); book(P, 380, 446, w=250); letter(P, 700, 440, w=150); cup(P, 260, 446); lamp(P, 880, 452, h=150); person(P, 520, 650, 250, sit=True, profile=0.0); return fin(P, 81)
def v23a6():
    P = home(2306, wall=(60, 58, 66)); table(P, 160, 920, 450); book(P, 360, 446, w=160); book(P, 700, 446, w=160); cup(P, 540, 446); pair(P, 240, 840, y=630, h=290); return fin(P, 82)
def v23a7():
    P = sky_scene(2307, "dusk", 280, sunp=(780, 260, 36), clouds=2); hill_houses(P, -10, SW + 10, 270, n=12, seed=23, lit=True); cobbles(P, 480); bird(P, 300, 170, 1.2); person(P, 540, 630, 280, profile=0.3); return fin(P, 83)
def v23b():
    P = home(2308, wall=(14, 24, 44), stars=40); candle(P, 760, 520, h=90); P.glow(540, 420, 200, WARM, 0.25); person(P, 520, 640, 300, sit=True, profile=0.5); waves_ring(P, 520, 440, n=4, r0=60); moon(P, 860, 130, 26); return fin(P, 84)

# ---------------- 24: Oakeshott / Aristipo
def v24a1():
    P = home(2401, wall=(52, 46, 48)); christmas(P, 50); table(P, 90, 990, 450); cup(P, 260, 446); cup(P, 440, 446); cup(P, 640, 446); cup(P, 820, 446); bread(P, 540, 440, 0.9)
    for x, c, pr in ((170, OCHRE, 0.7), (400, GRN, 0.3), (680, RED, -0.3), (910, BLU, -0.7)):
        person(P, x, 650, 250, coat=c, sit=True, profile=pr)
    return fin(P, 85)
def v24a2():
    P = home(2402, wall=(46, 44, 54)); table(P, 200, 880, 450); clock_round(P, 540, 190, r=60, hands=(0.3, 0.2)); pair(P, 240, 820, y=630, h=300); stack_papers(P, 540, 448, n=4); return fin(P, 86)
def v24a3():
    P = sky_scene(2403, "day", 270, clouds=2); levada(P, 520); laurel_trunks(P, [(90, 40, 0, (60, 56, 48)), (980, 48, 0, (50, 48, 42))]); pair(P, 470, 620, y=500, h=260); fern(P, 200, 500); fern(P, 880, 505); return fin(P, 87)
def v24a4():
    P = sky_scene(2404, "dusk", 300, sunp=(540, 280, 46), clouds=2); terrace(P, 430, 220, (70, 96, 74), seed=24); bench(P, 520, 590, 460); pair(P, 440, 600, y=590, h=260); notes(P, [(540, 380, 1.0), (600, 330, 1.1)]); return fin(P, 88)
def v24a5():
    P = home(2405, wall=(60, 50, 46)); christmas(P, 60); table(P, 120, 960, 450); kettle(P, 380, 446, 1.1); cup(P, 560, 446); cup(P, 700, 446); bread(P, 840, 446, 0.9); pair(P, 240, 860, y=630, h=280); return fin(P, 89)
def v24a6():
    P = home(2406, wall=(30, 40, 52)); rain(P, 700, 980, 80, 310, n=40); bench(P, 400, 590, 420, col=(90, 60, 70)); person(P, 400, 590, 250, sit=True, profile=0.3); phone(P, 480, 540, w=70); lamp(P, 820, 560, h=190, g=0.5); return fin(P, 90)
def v24a7():
    P = home(2407, wall=(48, 40, 40), win=False); christmas(P, 70); table(P, 160, 920, 450); candle(P, 540, 448, h=100); bread(P, 360, 446); gift(P, 740, 448, w=80, col=GRN); cup(P, 640, 446); return fin(P, 91)
def v24b():
    P = home(2408, wall=(52, 46, 48)); christmas(P, 48); table(P, 160, 920, 450); bread(P, 400, 446, 1.2); cup(P, 560, 446); candle(P, 720, 448, h=90); person(P, 300, 650, 270, sit=True, profile=0.6); return fin(P, 92)

# ---------------- 25: Lefebvre / Bakhtin
def v25a1():
    P = sky_scene(2501, "day", 250, clouds=2); facade(P, 40, 500, 170, 500); cobbles(P, 500); clock_round(P, 300, 120, r=50, hands=(0.9, 0.0)); person(P, 560, 620, 290, profile=0.9); person(P, 760, 610, 270, coat=BLU, profile=0.9); person(P, 930, 600, 240, coat=GRN, profile=0.9); return fin(P, 93)
def v25a2():
    P = home(2502, wall=(24, 36, 52)); tv(P, 110, 160, 420, 360); bench(P, 700, 590, 400, col=(90, 60, 70)); person(P, 700, 590, 260, sit=True, profile=-0.8); cup(P, 860, 570); return fin(P, 94)
def v25a3():
    P = home(2503, wall=(54, 58, 64), win=False); table(P, 120, 960, 450); stack_papers(P, 280, 448, n=8); phone(P, 520, 428, w=100); clock_round(P, 760, 190, r=60, hands=(0.7, 0.0)); stack_papers(P, 800, 448, n=5); person(P, 540, 650, 280, sit=True, profile=0.0); return fin(P, 95)
def v25a4():
    P = sky_scene(2504, "dusk", 300, sunp=(560, 290, 60), clouds=1, island=True); terrace(P, 440, 210, (66, 92, 70), seed=25); foam(P, 100, 980, 330, n=30, seed=25); person(P, 640, 600, 300, profile=-0.4); return fin(P, 96)
def v25a5():
    P = home(2505, wall=(56, 50, 48)); table(P, 120, 960, 450); cup(P, 540, 446); P.glow(540, 420, 110, WARM, 0.5); window_frame(P, 90, 80, 380, 300, sky_top=(110, 150, 170), sky_bot=(236, 214, 160)); person(P, 300, 640, 290, sit=True, profile=0.8); return fin(P, 97)
def v25a6():
    P = sky_scene(2506, "day", 260, clouds=2); stone_stairs(P, 200, 900, 300, 640, steps=10); person(P, 560, 640, 280, profile=0.4); guitar(P, 820, 540, 0.9); notes(P, [(760, 400, 1.0), (820, 350, 1.1)]); return fin(P, 98)
def v25a7():
    P = sky_scene(2507, "night", 250, moonp=(860, 100, 24)); P.stars(40, 200); hill_houses(P, -10, SW + 10, 250, n=11, seed=25, lit=True); cobbles(P, 500, glow_x=540); person(P, 400, 640, 290, profile=0.4); return fin(P, 99)
def v25b():
    P = home(2508, wall=(52, 50, 56)); table(P, 160, 920, 450); cup(P, 420, 446); cup(P, 680, 446); letter(P, 540, 440, w=120); pair(P, 270, 810, y=640, h=290); return fin(P, 100)

# ---------------- 26: Cavendish / Kuki
def v26a1():
    P = home(2601, top=(26, 40, 80)); table(P, 140, 940, 450); globe(P, 300, 450, 66); telescope(P, 760, 450, 0.9); lamp(P, 540, 452, h=140); person(P, 540, 650, 250, sit=True, profile=0.0); return fin(P, 101)
def v26a2():
    P = sky_scene(2602, "day", 330, clouds=4); terrace(P, 470, 180, (86, 124, 82), seed=26); kite(P, 700, 190, 1.0, tail_to=(520, 440)); kite(P, 300, 230, 0.7, tail_to=(380, 450)); person(P, 450, 600, 270, profile=0.7); return fin(P, 102)
def v26a3():
    P = sky_scene(2603, "dusk", 300, sunp=(760, 280, 36), clouds=2); rock_pool(P, 420, 560, 260, 60); sailboat(P, 420, 540, 0.6); person(P, 740, 620, 280, profile=-0.7); return fin(P, 103)
def v26a4():
    P = home(2604, wall=(50, 54, 62)); table(P, 120, 960, 450); stack_papers(P, 280, 448, n=3); letter(P, 560, 440, w=260, tilt=0.02, stamp=False); candle(P, 840, 448, h=80); person(P, 300, 640, 290, sit=True, profile=0.7); return fin(P, 104)
def v26a5():
    P = sky_scene(2605, "dusk", 340, sunp=(540, 320, 54), clouds=3, island=True); sailboat(P, 540, 480, 1.2); gulls(P, [(220, 150, 1.0), (880, 200, 0.9)]); return fin(P, 105)
def v26a6():
    P = sky_scene(2606, "night", 300, moonp=(220, 100, 24)); P.stars(50, 240); lighthouse(P, 800, 520, h=260, beam=True); cliff(P, side="right", top=500, seed=26, col=(34, 48, 54), reach=500); bird(P, 460, 220, 1.1, col=(236, 228, 208)); return fin(P, 106)
def v26a7():
    P = sky_scene(2607, "night", 270, moonp=(540, 90, 26)); P.stars(80, 230); hill_houses(P, -10, SW + 10, 280, n=12, seed=27, lit=True); string_lights(P, 100, 980, 70, sag=40); person(P, 330, 650, 290, profile=0.5); lantern(P, 720, 560, 1.0); return fin(P, 107)
def v26b():
    P = sky_scene(2608, "day", 250, clouds=2); hill_houses(P, 600, SW + 10, 250, n=6, seed=28, lit=False); cobbles(P, 470); hydrangea(P, 160, 520, 70, seed=2); hydrangea(P, 280, 540, 56, seed=3); person(P, 520, 620, 320, coat=OCHRE, profile=0.6); return fin(P, 108)

# ---------------- 27: Scheler / Pico
def v27a1():
    P = home(2701, wall=(50, 52, 60)); table(P, 120, 960, 450); cup(P, 260, 446); phone(P, 420, 428, w=90); book(P, 620, 446, w=130); pot_plant(P, 820, 448, 0.8); clock_round(P, 540, 190, r=56, hands=(0.4, 0.5)); person(P, 540, 650, 250, sit=True, profile=0.0); return fin(P, 109)
def v27a2():
    P = home(2702, wall=(46, 50, 58)); table(P, 100, 980, 450); stack_papers(P, 250, 448, n=9); stack_papers(P, 440, 448, n=7); phone(P, 640, 428, w=100); stack_papers(P, 860, 448, n=6); person(P, 540, 650, 270, sit=True, profile=0.0); return fin(P, 110)
def v27a3():
    P = home(2703, win=False); bookshelf(P, 70, 70, 520, 480, rows=5, seed=27); lamp(P, 760, 470, h=180); cup(P, 900, 480); person(P, 640, 640, 290, profile=-0.4); return fin(P, 111)
def v27a4():
    P = sky_scene(2704, "dusk", 300, sunp=(540, 270, 40), clouds=2); stone_stairs(P, 340, 740, 330, 640, steps=5); lantern(P, 540, 330, 1.2); person(P, 400, 650, 290, profile=0.5); return fin(P, 112)
def v27a5():
    P = home(2705, wall=(52, 56, 60)); table(P, 120, 960, 450); letter(P, 380, 440, w=180); book(P, 640, 446, w=160); clock_round(P, 540, 190, r=60, hands=(0.1, 0.75)); person(P, 540, 650, 260, sit=True, profile=0.4); return fin(P, 113)
def v27a6():
    P = home(2706, wall=(56, 48, 44)); table(P, 120, 960, 450); bread(P, 360, 446); cup(P, 540, 446); cup(P, 660, 446); candle(P, 800, 448, h=80); pair(P, 230, 850, y=630, h=290); return fin(P, 114)
def v27a7():
    P = sky_scene(2707, "night", 260, moonp=(780, 100, 26)); P.stars(60, 210); facade(P, 240, 840, 240, 560, col=(214, 196, 150)); lit_window(P, 320, 340, 430, 450); lit_window(P, 640, 340, 750, 450); door(P, 500, 420, 580, 555, lit=True); cobbles(P, 560, glow_x=540); pot_plant(P, 440, 560, 0.9, seed=27); return fin(P, 115)
def v27b():
    P = sky_scene(2708, "day", 310, sunp=(540, 300, 56), clouds=1); terrace(P, 440, 200, (76, 110, 78), seed=29); stone_stairs(P, 380, 700, 380, 630, steps=5); person(P, 540, 400, 220, profile=0.0); sapling(P, 800, 570, 140); return fin(P, 116)


SCENES = {n: f for n, f in globals().items() if re.match(r"^v\d\d", n) and callable(f)}

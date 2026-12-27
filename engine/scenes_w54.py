"""Cenas 28/12/2026-03/01/2027 (w54): y28..y03 (carrosséis a1-a7 e imagens únicas b)."""
import re
from scenes_w53 import *


# ---------------- 28: Stein (empatia) / Anscombe (por quê)
def y28a1():
    P = home(2801, wall=(40, 54, 66)); table(P, 120, 960, 450); cup(P, 400, 446); cup(P, 680, 446); pair(P, 240, 840, y=630, h=290); lamp(P, 880, 452, h=150); return fin(P, 111)
def y28a2():
    P = sky_scene(2802, "dusk", 300, sunp=(300, 280, 40), clouds=2); stone_wall(P, 470, SH + 5, seed=28); bench(P, 540, 580, 440); pair(P, 440, 640, y=580, h=250); pot_plant(P, 870, 560, 0.9, "geranium", 28); return fin(P, 112)
def y28a3():
    P = sky_scene(2803, "night", 260, moonp=(180, 100, 24)); P.stars(50, 220); facade(P, 120, 700, 150, 520); lit_window(P, 260, 230, 340, 330, silhouette=True); lit_window(P, 440, 230, 520, 330); cobbles(P, 520, glow_x=300); person(P, 800, 640, 290, profile=-0.6); return fin(P, 113)
def y28a4():
    P = home(2804, wall=(24, 38, 54), win=False); window_frame(P, 90, 80, 400, 330, sky_top=NAVY, sky_bot=(30, 82, 96), stars=16); table(P, 140, 940, 450); book(P, 300, 446, w=190); candle(P, 600, 448, h=84); person(P, 740, 640, 280, sit=True, profile=-0.6); waves_ring(P, 380, 420, n=3, r0=46); return fin(P, 114)
def y28a5():
    P = home(2805, wall=(54, 50, 56)); table(P, 120, 960, 450); kettle(P, 380, 446, 1.1); cup(P, 560, 446); cup(P, 700, 446); pair(P, 220, 860, y=630, h=280); return fin(P, 115)
def y28a6():
    P = sky_scene(2806, "day", 300, clouds=3); terrace(P, 440, 200, (80, 112, 78), seed=28); bench(P, 480, 590, 360); person(P, 480, 590, 240, sit=True, profile=0.7); ochre_coat_folded(P, 640, 560, 100); gulls(P, [(700, 160, 1.0), (840, 210, 0.8)]); return fin(P, 116)
def y28a7():
    P = home(2807, wall=(46, 44, 56), win=False); table(P, 160, 920, 450); candle(P, 540, 448, h=100); cup(P, 400, 446); cup(P, 700, 446); pair(P, 270, 810, y=630, h=280); P.glow(540, 420, 150, WARM, 0.3); return fin(P, 117)
def y28b():
    P = home(2808, wall=(30, 42, 58)); table(P, 150, 930, 450); cup(P, 420, 446); phone(P, 640, 430, w=90, face_down=True); clock_round(P, 780, 190, r=60, hands=(0.4, 0.8)); person(P, 300, 650, 270, sit=True, profile=0.5); lamp(P, 860, 452, h=140); return fin(P, 118)

# ---------------- 29: Taylor (reconhecimento) / Reid (confiar)
def y29a1():
    P = sky_scene(2901, "dusk", 300, sunp=(540, 280, 44), clouds=2); hill_houses(P, -10, SW + 10, 280, n=10, seed=29, lit=True); cobbles(P, 480); person(P, 540, 630, 290, profile=0.3); return fin(P, 121)
def y29a2():
    P = home(2902, wall=(52, 54, 60)); table(P, 120, 960, 450); stack_papers(P, 280, 448, n=7); stack_papers(P, 760, 448, n=5); clock_round(P, 540, 190, r=60, hands=(0.9, 0.3)); person(P, 540, 650, 270, sit=True, profile=0.4); lamp(P, 880, 452, h=140); return fin(P, 122)
def y29a3():
    P = home(2903, wall=(26, 36, 52)); rain(P, 700, 980, 80, 310, n=50); bench(P, 420, 590, 420, col=(90, 60, 70)); person(P, 420, 590, 250, sit=True, profile=0.4); cup(P, 560, 570); lamp(P, 840, 560, h=190, g=0.5); return fin(P, 123)
def y29a4():
    P = sky_scene(2904, "night", 300, moonp=(220, 100, 24)); P.stars(60, 250); cliff(P, side="right", top=420, seed=29, col=(20, 38, 48), reach=520); lighthouse(P, 800, 440, h=230, beam=True); person(P, 340, 640, 280, profile=-0.5); return fin(P, 124)
def y29a5():
    P = home(2905, wall=(54, 52, 58)); table(P, 120, 960, 450); letter(P, 520, 440, w=200, tilt=-0.03, stamp=False); paper_tag(P, 720, 440, w=70, tilt=0.08); candle(P, 840, 448, h=80); pair(P, 240, 800, y=630, h=280); return fin(P, 125)
def y29a6():
    P = home(2906, wall=(46, 50, 62)); table(P, 120, 960, 450); book(P, 420, 446, w=220); cup(P, 700, 446); lamp(P, 860, 452, h=150); person(P, 300, 650, 280, sit=True, profile=0.7); return fin(P, 126)
def y29a7():
    P = sky_scene(2907, "day", 280, clouds=3); terrace(P, 430, 220, (82, 116, 80), seed=29); string_lights(P, 120, 960, 80, sag=34); pair(P, 440, 640, y=590, h=270); gulls(P, [(220, 160, 1.0), (860, 190, 0.9)]); return fin(P, 127)
def y29b():
    P = sky_scene(2908, "day", 290, clouds=2); terrace(P, 430, 220, (74, 108, 76), seed=30); big_tree(P, 720, 580, 330, seed=29, crown=0.6); person(P, 430, 630, 290, profile=0.6); return fin(P, 128)

# ---------------- 30: al-Ghazali (dúvida) / Hutcheson (alegria alheia)
def y30a1():
    P = sky_scene(3001, "night", 300, moonp=(780, 110, 28)); P.stars(70, 250); stone_stairs(P, 200, 880, 330, 640, steps=9); person(P, 540, 640, 280, profile=0.0); return fin(P, 131)
def y30a2():
    P = home(3002, wall=(22, 34, 50)); table(P, 120, 960, 450); candle(P, 540, 448, h=100); letter(P, 760, 440, w=170, tilt=0.04, stamp=False); clock_round(P, 300, 190, r=64, hands=(0.9, 0.05)); person(P, 540, 650, 270, sit=True, profile=0.0); return fin(P, 132)
def y30a3():
    P = sky_scene(3003, "dusk", 300, sunp=(320, 290, 38), clouds=2, island=True); cliff(P, side="right", top=430, seed=30, col=(30, 50, 56), reach=500); person(P, 600, 470, 240, profile=-0.4); gulls(P, [(280, 160, 1.0), (440, 200, 0.8)]); return fin(P, 133)
def y30a4():
    P = home(3004, wall=(40, 46, 54), win=False); bookshelf(P, 110, 70, 560, 480, rows=5, seed=30); table(P, 520, 990, 460); book(P, 700, 456, w=200); lamp(P, 900, 462, h=150); person(P, 640, 650, 260, sit=True, profile=0.7); return fin(P, 134)
def y30a5():
    P = sky_scene(3005, "day", 300, clouds=2); levada(P, 520); laurel_trunks(P, [(90, 40, 0, (60, 56, 48)), (980, 48, 0, (50, 48, 42))]); person(P, 540, 560, 250, profile=0.9); fern(P, 220, 510); fern(P, 860, 515); return fin(P, 135)
def y30a6():
    P = sky_scene(3006, "dusk", 300, sunp=(540, 290, 40), clouds=2); terrace(P, 440, 210, (70, 98, 72), seed=30); stone_stairs(P, 60, 440, 440, 640, steps=6); stone_stairs(P, 640, 1020, 440, 640, steps=6); lantern(P, 540, 380, 1.0); person(P, 540, 620, 280, profile=0.0); return fin(P, 136)
def y30a7():
    P = sky_scene(3007, "night", 280, moonp=(540, 110, 30)); P.stars(60, 230); sea(P, 380, 645); moon_reflection(P, 540, 380, 645); sailboat(P, 420, 520, 1.0); return fin(P, 137)
def y30b():
    P = home(3008, wall=(56, 52, 54)); string_lights(P, 120, 960, 70, sag=30); table(P, 140, 940, 450); bread(P, 400, 446, 1.1); cup(P, 560, 446); gift(P, 740, 448, w=80, col=GRN); pair(P, 260, 800, y=640, h=280); return fin(P, 138)

# ---------------- 31: Husserl (tempo) / Sor Juana (cozinha)
def y31a1():
    P = sky_scene(3101, "night", 330, moonp=(820, 110, 26)); P.stars(80, 280); hill_houses(P, -10, SW + 10, 300, n=11, seed=31, lit=True); star(P, 300, 160, 10); star(P, 540, 120, 14); star(P, 760, 200, 9); person(P, 540, 640, 280, profile=0.0); return fin(P, 141)
def y31a2():
    P = home(3102, wall=(52, 46, 46)); table(P, 120, 960, 450); stack_papers(P, 300, 448, n=5); book(P, 560, 446, w=170); candle(P, 800, 448, h=84); clock_round(P, 540, 190, r=62, hands=(0.95, 0.95)); person(P, 340, 650, 260, sit=True, profile=0.5); return fin(P, 142)
def y31a3():
    P = home(3103, wall=(48, 44, 52)); table(P, 120, 960, 450); violin(P, 420, 446, 1.0); cup(P, 700, 446); notes(P, [(520, 330, 1.0), (580, 290, 1.1), (640, 250, 1.0)]); person(P, 780, 650, 260, sit=True, profile=-0.5); return fin(P, 143)
def y31a4():
    P = home(3104, wall=(20, 34, 50), win=False); window_frame(P, 700, 80, 990, 320, sky_top=NAVY, sky_bot=(30, 82, 96), stars=22); person(P, 400, 650, 300, sit=True, profile=0.3); waves_ring(P, 400, 400, n=5, r0=60); candle(P, 220, 560, h=80); return fin(P, 144)
def y31a5():
    P = home(3105, wall=(54, 48, 50)); table(P, 120, 960, 450); basket(P, 320, 446, 0.9); lantern(P, 560, 380, 1.0); book(P, 720, 446, w=150, open_=False); paper_tag(P, 860, 440, w=70, tilt=-0.05); person(P, 500, 650, 260, sit=True, profile=0.4); return fin(P, 145)
def y31a6():
    P = home(3106, wall=(32, 40, 54)); rain(P, 700, 980, 80, 310, n=40); table(P, 120, 960, 450); mug(P, 340, 446, 1.0, broken=True); candle(P, 600, 448, h=90); violin(P, 780, 446, 0.8); person(P, 480, 650, 260, sit=True, profile=0.6); return fin(P, 146)
def y31a7():
    P = sky_scene(3107, "night", 280, moonp=(260, 100, 26)); P.stars(70, 240); lighthouse(P, 760, 520, h=240, beam=True); stone_stairs(P, 200, 640, 440, 645, steps=8); person(P, 420, 600, 270, profile=0.5); return fin(P, 147)
def y31b():
    P = home(3108, wall=(66, 46, 40)); christmas(P, 52); table(P, 120, 960, 450); kettle(P, 340, 446, 1.2); bread(P, 560, 446, 1.0); book(P, 720, 446, w=160); candle(P, 870, 448, h=84); person(P, 450, 650, 270, sit=True, profile=0.6); return fin(P, 148)

# ---------------- 01: Locke (ser o mesmo) / Zenão (naufrágio)
def y01a1():
    P = sky_scene(3201, "dusk", 330, sunp=(820, 320, 50), clouds=2, island=True); pier(P, 100, 1000, 540); person(P, 480, 540, 270, profile=0.5); return fin(P, 151)
def y01a2():
    P = home(3202, wall=(44, 48, 56)); bookshelf(P, 600, 70, 1010, 500, rows=5, seed=32); table(P, 100, 580, 460); letter(P, 300, 450, w=170, tilt=-0.04, stamp=False); paper_tag(P, 460, 446, w=64, tilt=0.06); person(P, 260, 650, 260, sit=True, profile=0.6); return fin(P, 152)
def y01a3():
    P = sky_scene(3203, "day", 300, clouds=3); terrace(P, 440, 200, (84, 118, 80), seed=32); string_lights(P, 100, 980, 60, sag=70, n=13); person(P, 300, 620, 280, profile=0.7); person(P, 780, 620, 270, coat=BLU, profile=-0.7); return fin(P, 153)
def y01a4():
    P = home(3204, wall=(24, 38, 54)); table(P, 120, 960, 450); book(P, 420, 446, w=230); globe(P, 760, 450, 60); lamp(P, 880, 452, h=150); person(P, 300, 650, 270, sit=True, profile=0.7); return fin(P, 154)
def y01a5():
    P = home(3205, wall=(52, 48, 54)); table(P, 120, 960, 450); framed(P, 260, 120, 420, 300); framed(P, 620, 140, 800, 320); letter(P, 540, 440, w=150); cup(P, 780, 446); person(P, 400, 650, 260, sit=True, profile=0.4); return fin(P, 155)
def y01a6():
    P = sky_scene(3206, "day", 290, clouds=2); terrace(P, 440, 210, (80, 114, 78), seed=33); big_tree(P, 220, 580, 300, seed=33, crown=0.6); sapling(P, 700, 580, 120); watering_can(P, 820, 580, 0.8, pour=False); person(P, 540, 630, 270, profile=0.8); return fin(P, 156)
def y01a7():
    P = sky_scene(3207, "dusk", 300, sunp=(300, 290, 40), clouds=2); hill_houses(P, -10, SW + 10, 270, n=12, seed=34, lit=True); cobbles(P, 490); lantern(P, 760, 380, 1.0); person(P, 480, 640, 290, profile=0.3); return fin(P, 157)
def y01b():
    P = sky_scene(3208, "dusk", 300, sunp=(200, 280, 40), clouds=3, island=True); sea(P, 330, 645); cliff(P, side="right", top=380, seed=35, col=(30, 44, 48), reach=520); boat(P, 360, 520, 0.9, sail=True); foam(P, 100, 700, 560, n=34, seed=35); person(P, 820, 420, 220, profile=-0.8); gulls(P, [(500, 150, 1.0), (620, 200, 0.8)]); return fin(P, 158)

# ---------------- 02: Addams (vizinhança) / Masham (explicar)
def y02a1():
    P = sky_scene(3301, "day", 250, clouds=2); facade(P, 80, 520, 160, 500); door(P, 260, 290, 340, 500, lit=True); cobbles(P, 500); person(P, 700, 630, 290, profile=-0.6); return fin(P, 161)
def y02a2():
    P = home(3302, wall=(54, 56, 62), win=False); door(P, 130, 150, 360, 540, lit=True); door(P, 660, 150, 890, 540, lit=False); plant(P, 520, 560, s=1.0); person(P, 520, 650, 290, profile=0.0); return fin(P, 162)
def y02a3():
    P = sky_scene(3303, "dusk", 300, sunp=(540, 290, 42), clouds=2); stone_wall(P, 430, SH + 5, seed=36); person(P, 240, 640, 280, profile=0.8); person(P, 840, 640, 270, coat=GRN, profile=-0.8); return fin(P, 163)
def y02a4():
    P = sky_scene(3304, "day", 260, clouds=2); house(P, 150, 330, 340, 300, lit=True, seed=4); house(P, 600, 300, 340, 280, lit=True, seed=5); cobbles(P, 520); string_lights(P, 120, 960, 140, sag=40); pair(P, 420, 640, y=620, h=270); return fin(P, 164)
def y02a5():
    P = home(3305, wall=(60, 54, 52), win=False); door(P, 600, 130, 880, 540, lit=True, ajar=0.4); person(P, 380, 650, 290, profile=0.8); cup(P, 500, 560, w=70); bread(P, 470, 580, 0.7); return fin(P, 165)
def y02a6():
    P = sky_scene(3306, "day", 290, clouds=3); stone_wall(P, 470, SH + 5, seed=37); bench(P, 520, 570, 440); pot_plant(P, 250, 560, 1.0, "geranium", 37); pot_plant(P, 840, 560, 1.0, "geranium", 38); person(P, 520, 570, 240, sit=True, profile=0.5); return fin(P, 166)
def y02a7():
    P = sky_scene(3307, "night", 270, moonp=(860, 100, 26)); P.stars(50, 220); hill_houses(P, -10, SW + 10, 270, n=12, seed=38, lit=True); cobbles(P, 500, glow_x=540); lantern(P, 300, 380, 1.0); pair(P, 480, 640, y=640, h=280); return fin(P, 167)
def y02b():
    P = home(3308, wall=(58, 52, 54)); table(P, 140, 940, 450); book(P, 520, 446, w=240); lamp(P, 860, 452, h=150); person(P, 330, 650, 280, sit=True, profile=0.5); person(P, 720, 650, 190, coat=BLU, sit=True, profile=-0.5); return fin(P, 168)

# ---------------- 03: Vico (saber fazendo) / Kittay (quem cuida)
def y03a1():
    P = home(3401, wall=(60, 52, 48)); table(P, 120, 960, 450); bread(P, 520, 446, 1.3); basket(P, 300, 446, 0.9); kettle(P, 780, 446, 1.0); person(P, 540, 650, 270, sit=True, profile=0.0); return fin(P, 171)
def y03a2():
    P = home(3402, wall=(46, 52, 58)); table(P, 120, 960, 450); book(P, 300, 446, w=200); pot_plant(P, 700, 446, 0.9, "geranium", 39); watering_can(P, 840, 446, 0.7, pour=False); person(P, 520, 650, 270, sit=True, profile=0.4); return fin(P, 172)
def y03a3():
    P = sky_scene(3403, "day", 300, clouds=2); terrace(P, 430, 230, (82, 114, 78), seed=40); seedbed(P, 120, 960, 520, n=7, seed=40); watering_can(P, 760, 560, 0.9, pour=True); person(P, 420, 620, 280, profile=0.7); return fin(P, 173)
def y03a4():
    P = home(3404, wall=(34, 44, 54), win=False); window_frame(P, 90, 80, 380, 300, sky_top=(110, 150, 170), sky_bot=(236, 214, 160)); wheel(P, 640, 520, 70); table(P, 480, 980, 540); person(P, 360, 650, 270, sit=True, profile=0.6); lamp(P, 900, 452, h=150); return fin(P, 174)
def y03a5():
    P = home(3405, wall=(54, 48, 52)); table(P, 120, 960, 450); letter(P, 480, 440, w=230, tilt=-0.03, stamp=False); candle(P, 780, 448, h=80); stack_papers(P, 280, 448, n=3); person(P, 320, 650, 270, sit=True, profile=0.7); return fin(P, 175)
def y03a6():
    P = sky_scene(3406, "day", 290, clouds=2); terrace(P, 440, 220, (84, 118, 80), seed=41); unfinished_basket(P, 380, 590, 1.0); basket(P, 760, 590, 1.0); person(P, 540, 590, 240, sit=True, profile=0.0); return fin(P, 176)
def y03a7():
    P = home(3407, wall=(62, 50, 46)); table(P, 120, 960, 450); bread(P, 380, 446, 1.1); cup(P, 540, 446); kettle(P, 720, 446, 1.0); candle(P, 870, 448, h=84); pair(P, 240, 840, y=640, h=270); return fin(P, 177)
def y03b():
    P = home(3408, wall=(28, 38, 54)); table(P, 150, 930, 450); cup(P, 420, 446); kettle(P, 700, 446, 1.0); lamp(P, 860, 452, h=150); person(P, 360, 650, 260, sit=True, profile=0.5); person(P, 620, 640, 300, coat=GRN, profile=0.6); ochre_coat_folded(P, 760, 560, 100); return fin(P, 178)


SCENES = {n: f for n, f in globals().items() if re.match(r"^y\d\d", n) and callable(f)}

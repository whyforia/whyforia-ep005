"""Ep. 005 thumbnail sketches (13 Dec 2026). One big face, 2-4 words, nothing suggestive.
A = still at home (S3: 64% of those living with parents), B = too broke (S3: 43%/39%), C = AI girlfriend (S4: 33%)."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "graphics", "motion"))
sys.path.insert(0, os.path.dirname(__file__))
os.environ.setdefault("WHY_SCALE", "1")
import cairo
from engine import text, rrect
from kit02 import (INK, WHITE, CORAL, ROSE, GOLD, CREAM, MINT, SKYB, hexc, line, fillstroke, rgba, grad, glowc, heart, bubble, phone, bill_note)
import scenes_ep002 as S
from thumbkit import canvas, stroke_text, big_char, save, OUT, W, H
RED = hexc("E5383B")
paths = []

# A: STILL AT HOME. Dan, big, in his childhood room; mum's bubble through the door
s, c = canvas()
grad(c, hexc("9FB8E8"), hexc("5C6FB0"))
# wallpaper stripes + kid posters
for x in range(0, W, 90):
    c.rectangle(x, 0, 45, H); rgba(c, WHITE, 0.07); c.fill()
for (px, py, col, r) in ((210, 170, GOLD, -0.08), (450, 120, MINT, 0.06)):
    c.save(); c.translate(px, py); c.rotate(r); rrect(c, -90, -110, 180, 220, 8); fillstroke(c, col, 7)
    c.new_path(); c.arc(0, -10, 45, 0, 2 * math.pi); fillstroke(c, WHITE, 6)
    heart(c, 0, 70, s=0.6, col=CORAL, lw=5); c.restore()
# bunk bed edge
rrect(c, 60, 720, 620, 60, 12); fillstroke(c, hexc("C98B52"), 8)
rrect(c, 80, 640, 580, 90, 30); fillstroke(c, hexc("FF9FB2"), 8)
# door, right, ajar, with mum's bubble
rrect(c, 1560, 260, 300, 820, 10); fillstroke(c, hexc("E8C9A0"), 10)
c.new_path(); c.arc(1600, 680, 14, 0, 2 * math.pi); fillstroke(c, GOLD, 5)
bubble(c, 1440, 230, 520, 170, col=WHITE, tail=1, lw=9)
text(c, "Dinner's ready,", 1440, 215, INK, align="center", face="Fredoka", size=60, bold=True)
text(c, "sweetie!", 1440, 285, INK, align="center", face="Fredoka", size=60, bold=True)
big_char(c, S.DAN, 820, 2350, 3.1, facing=1, action="phone", look=(1, -0.1), mouth="grit", fear=0.7, prop="phone", brow="sad", blush=0.9)
stroke_text(c, "STILL AT", 1350, 760, 190, WHITE, ink=16)
stroke_text(c, "HOME.", 1350, 950, 230, GOLD, ink=16)
paths.append(save(s, "ep005_sketch_A_home.png"))

# B: TOO BROKE. Dan, big, wallet empty, a date bill flying away
s, c = canvas()
grad(c, hexc("2E6B5A"), hexc("12302A"))
glowc(c, 1350, 520, 650, GOLD, 0.25)
for k in range(7):
    bill_note(c, 1180 + (k * 157) % 640, 140 + (k * 113) % 380, s=1.2, rot=-0.5 + k * 0.2)
for k in range(4):
    line(c, [(1150 + k * 40, 260 + k * 70), (1240 + k * 40, 220 + k * 70)], 7, WHITE)
big_char(c, S.DAN, 560, 2350, 3.1, facing=1, action="hold", look=(1, 0.3), mouth="oh", fear=1.0, brow="up", blush=0.6)
# empty wallet in hand (open, with a moth)
c.save(); c.translate(880, 820); c.rotate(-0.12)
rrect(c, -150, -90, 300, 180, 18); fillstroke(c, hexc("6B4428"), 9)
rrect(c, -130, -70, 260, 60, 10); fillstroke(c, hexc("8A5A36"), 6)
c.restore()
stroke_text(c, "TOO BROKE", 1440, 790, 200, WHITE, ink=16)
stroke_text(c, "TO DATE.", 1440, 980, 200, RED, ink=16)
paths.append(save(s, "ep005_sketch_B_broke.png"))

# C: SHE'S AN APP. Dan, big, smiling at a phone heart; Maya, small, ignored behind
s, c = canvas()
grad(c, hexc("3B2F73"), hexc("17142E"))
glowc(c, 700, 560, 600, hexc("FF8FD1"), 0.35)
big_char(c, S.MAYA, 1800, 1150, 0.95, facing=-1, action="wave", look=(-1, 0), mouth="flat", brow="down")
big_char(c, S.DAN, 620, 2350, 3.1, facing=1, action="phone", look=(1, 0.3), mouth="grin", blush=1.0, prop="phone", glow=hexc("FF8FD1"))
phone(c, 1080, 520, s=0.95, rot=0.1, screen=hexc("2A1F4D"))
c.save(); c.translate(1080, 520); c.rotate(0.1)
heart(c, 0, -60, s=2.2, col=hexc("FF5FA8"), lw=8)
text(c, "AI", 0, 0, WHITE, align="center", face="Bebas Neue", size=110, bold=False)
text(c, "I'm always here", 0, 170, WHITE, align="center", face="Fredoka", size=40, bold=True)
c.restore()
stroke_text(c, "SHE'S AN APP.", 1180, 1010, 150, hexc("FF8FD1"), ink=16)
paths.append(save(s, "ep005_sketch_C_ai.png"))

prev = cairo.ImageSurface(cairo.FORMAT_RGB24, 3 * 650 + 10, 400)
pc = cairo.Context(prev); pc.set_source_rgb(0.1, 0.1, 0.12); pc.paint()
for i, p in enumerate(paths):
    im = cairo.ImageSurface.create_from_png(p)
    pc.save(); pc.translate(10 + i * 650, 10); pc.scale(0.5, 0.5); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
    pc.set_source_rgb(1, 0.85, 0.2); pc.select_font_face("Sans", 0, 1); pc.set_font_size(26); pc.move_to(14 + i * 650, 385); pc.show_text("ABC"[i])
prev.write_to_png(os.path.join(OUT, "ep005_sketches_preview.png"))

"""Ep. 005 thumbnails, AI angle (owner, 13 Dec 2026, 00:05). Fact S4: 1 in 3 Gen Z singles had a romantic interaction with AI.
D = 1 IN 3, E = REPLACED BY AI. (Maya, echoes ep. 003 'REJECTED BY AI'), F = ZERO REJECTION. (ties S6, fear of rejection)."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "graphics", "motion"))
sys.path.insert(0, os.path.dirname(__file__))
os.environ.setdefault("WHY_SCALE", "1")
import cairo
from engine import text, rrect
from kit02 import (INK, WHITE, CORAL, GOLD, MINT, hexc, line, fillstroke, rgba, grad, glowc, heart, bubble, phone)
import scenes_ep002 as S
from thumbkit import canvas, stroke_text, big_char, save, OUT, W, H
PINK = hexc("FF5FA8"); PINKL = hexc("FF8FD1")
paths = []

def ai_phone(c, x, y, s, rot, lines):
    phone(c, x, y, s=s, rot=rot, screen=hexc("221A42"))
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.new_path(); c.arc(0, -210, 52, 0, 2 * math.pi); fillstroke(c, PINK, 7)
    text(c, "AI", 0, -188, WHITE, align="center", face="Bebas Neue", size=70, bold=False)
    yy = -100
    for i, t in enumerate(lines):
        w = 250
        rrect(c, -125 if i % 2 == 0 else -105, yy - 40, w, 74, 24); fillstroke(c, PINKL if i % 2 == 0 else WHITE, 5)
        text(c, t, 0 if i % 2 == 0 else 20, yy + 10, INK, align="center", face="Fredoka", size=32, bold=True)
        yy += 100
    c.restore()

# D: 1 IN 3. Dan, huge, blushing at the AI chat
s, c = canvas()
grad(c, hexc("3B2F73"), hexc("17142E"))
glowc(c, 640, 520, 650, PINKL, 0.35)
big_char(c, S.DAN, 600, 2350, 3.1, facing=1, action="phone", look=(1, 0.3), mouth="grin", blush=1.0, prop="phone", glow=PINKL)
ai_phone(c, 1120, 560, 1.0, 0.08, ["miss you", "same :)", "always here"])
for k, (hx, hy, sc) in enumerate(((1450, 200, 1.3), (1600, 420, 0.9), (1380, 640, 0.7))):
    heart(c, hx, hy, s=sc, col=PINK if k % 2 == 0 else WHITE, lw=6)
stroke_text(c, "1 IN 3.", 1560, 960, 260, PINKL, ink=18)
paths.append(save(s, "ep005_thumb_D_1in3.png"))

# E: REPLACED BY AI. Maya, huge, side-eye; Dan small behind, glued to the phone
s, c = canvas()
grad(c, hexc("FF9E7A"), hexc("C23F6A"))
glowc(c, 1300, 520, 650, hexc("FFE0C2"), 0.4)
big_char(c, S.DAN, 1640, 1180, 0.95, facing=-1, action="phone", look=(-1, 0.4), mouth="grin", blush=0.8, prop="phone", glow=PINKL)
heart(c, 1560, 640, s=0.8, col=PINK, lw=5)
big_char(c, S.MAYA, 640, 2350, 3.1, facing=1, action="hold", look=(1, 0), mouth="flat", brow="down", blush=0.3)
stroke_text(c, "REPLACED", 1240, 300, 210, WHITE, ink=16)
stroke_text(c, "BY AI.", 1240, 500, 230, GOLD, ink=16)
paths.append(save(s, "ep005_thumb_E_replaced.png"))

# F: ZERO REJECTION. Dan, huge, relieved; the AI chat that never turns him down
s, c = canvas()
grad(c, hexc("1E3A5F"), hexc("0E1A2E"))
glowc(c, 1150, 540, 600, PINKL, 0.3)
big_char(c, S.DAN, 560, 2350, 3.1, facing=1, action="phone", look=(1, 0.3), mouth="smile", blush=0.8, prop="phone", glow=PINKL)
ai_phone(c, 1080, 540, 1.0, 0.06, ["coffee?", "yes!", "i love that"])
stroke_text(c, "ZERO", 1560, 700, 230, WHITE, ink=18)
stroke_text(c, "REJECTION.", 1560, 920, 190, PINKL, ink=18)
paths.append(save(s, "ep005_thumb_F_zero.png"))

allp = [os.path.join(OUT, "ep005_sketch_C_ai.png")] + paths
prev = cairo.ImageSurface(cairo.FORMAT_RGB24, 2 * 650 + 10, 2 * 400 + 10)
pc = cairo.Context(prev); pc.set_source_rgb(0.1, 0.1, 0.12); pc.paint()
for i, p in enumerate(allp):
    im = cairo.ImageSurface.create_from_png(p)
    x = 10 + (i % 2) * 650; y = 10 + (i // 2) * 400
    pc.save(); pc.translate(x, y); pc.scale(0.5, 0.5); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
    pc.set_source_rgb(1, 0.85, 0.2); pc.select_font_face("Sans", 0, 1); pc.set_font_size(26); pc.move_to(x + 4, y + 385); pc.show_text("CDEF"[i])
prev.write_to_png(os.path.join(OUT, "ep005_ai_preview.png"))

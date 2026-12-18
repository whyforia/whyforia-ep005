"""ep005 thumbnails v4 (18 Dec 2026): the detailed-face style approved on ep008 (people08), because the stick figure
read as a kids' cartoon next to the niche's winners (real/detailed faces with emotion, Channel 5 2.6M, Casey Simpson
1.2M, Cole Hastings 97k: sad person on a bed + falling chart). Text does not repeat the title."""
import os, sys, math
sys.path.insert(0, "/home/claude/whyforia-ep008/graphics/motion")
sys.path.insert(0, "/home/claude/whyforia-ep008/thumbnails")
os.environ.setdefault("WHY_SCALE", "1")
import cairo
import people08 as P
from face08 import INK, hx, fs, stroke
from make_v2_research import ink_text, quote, YEL

W, H = 1920, 1080
WHITE = (1, 1, 1)
SCREEN = hx("9FE8FF")
DAN = P.CAST["dan24"]
MAYA = P.CAST["maya24"]


def canvas():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); return s, cairo.Context(s)


def grad(c, a, b):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *hx(a)); g.add_color_stop_rgb(1, *hx(b))
    c.set_source(g); c.paint()


def glow(c, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0)
    c.set_source(g); c.arc(x, y, r, 0, 2 * math.pi); c.fill()


def phone_in_hand(c, x, y, s, skin, rot=0.0, screen="9FE8FF", content="feed"):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.new_path(); c.rectangle(-70, -120, 140, 240); fs(c, INK, 6)
    c.new_path(); c.rectangle(-58, -106, 116, 212); c.set_source_rgb(*hx(screen)); c.fill()
    if content == "feed":
        for k in range(4):
            c.new_path(); c.rectangle(-48, -96 + k * 52, 96, 40); c.set_source_rgba(1, 1, 1, 0.8); c.fill()
    elif content == "ai":
        c.new_path(); c.arc(0, -40, 34, 0, 2 * math.pi); fs(c, hx("FF7AB8"), 4)
        for side in (-1, 1):
            c.new_path(); c.arc(side * 12, -46, 5, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()
        c.new_path(); c.arc(0, -32, 10, 0.2, math.pi - 0.2); stroke(c, 4)
        c.new_path(); c.rectangle(-48, 20, 96, 34); c.set_source_rgba(1, 1, 1, 0.9); c.fill()
        heart(c, 0, 80, 20, hx("FF2E4D"))
    # fingers round the phone
    for side in (-1, 1):
        c.new_path(); c.arc(side * 74, 40, 22, 0, 2 * math.pi); fs(c, skin, 5)
    c.new_path(); c.arc(-60, -20, 18, 0, 2 * math.pi); fs(c, skin, 5)
    c.restore()


def heart(c, x, y, r, col):
    c.save(); c.translate(x, y)
    c.new_path(); c.move_to(0, r * 0.9)
    c.curve_to(-r * 1.6, -r * 0.2, -r * 0.8, -r * 1.5, 0, -r * 0.5)
    c.curve_to(r * 0.8, -r * 1.5, r * 1.6, -r * 0.2, 0, r * 0.9); c.close_path(); fs(c, col, 5)
    c.restore()


def bed_from_above(c):
    """Bed seen from above: headboard, two pillows, a duvet pulled up to the chests."""
    c.new_path(); c.rectangle(160, 120, 1600, 1200); fs(c, hx("7A5A3A"), 10)      # frame
    c.new_path(); c.rectangle(200, 160, 1520, 1100); fs(c, hx("F4F1FF"), 6)      # sheet


def pillow(c, x, y):
    c.new_path(); c.save(); c.translate(x, y); c.scale(1, 0.55); c.arc(0, 0, 300, 0, 2 * math.pi); c.restore()
    fs(c, WHITE, 8)


def duvet(c, top=650):
    c.new_path(); c.move_to(160, top + 30)
    for k in range(9):
        c.curve_to(160 + k * 200 + 60, top - 10, 160 + k * 200 + 140, top + 50, 160 + (k + 1) * 200, top + 20)
    c.line_to(1760, 1100); c.line_to(160, 1100); c.close_path(); fs(c, hx("5B6CFF"), 10)
    for k in range(5):
        c.new_path(); c.move_to(300 + k * 300, top + 140); c.curve_to(340 + k * 300, top + 260, 280 + k * 300, top + 340, 320 + k * 300, 1080)
        stroke(c, 4, INK, 0.25)


def head_at(c, Pd, x, y, s, **kw):
    c.save(); c.translate(x, y); c.scale(s, s); P.head(c, Pd, **kw); c.restore()


def v1_not_tonight(c):
    """Both in bed from above, each glued to a phone; a cold gap between them."""
    grad(c, "2E2A5C", "1B1530")
    bed_from_above(c)
    pillow(c, 620, 330); pillow(c, 1300, 330)
    glow(c, 620, 520, 380, SCREEN, 0.35); glow(c, 1300, 520, 380, SCREEN, 0.35)
    head_at(c, DAN, 600, 360, 1.75, mood="flat", look=(0.3, 1.0), glow=SCREEN)
    head_at(c, MAYA, 1320, 360, 1.75, mood="sad", look=(-0.3, 1.0), glow=SCREEN)
    duvet(c, 640)
    phone_in_hand(c, 640, 760, 1.15, hx(DAN["skin"]), rot=0.12)
    phone_in_hand(c, 1280, 760, 1.15, hx(MAYA["skin"]), rot=-0.12)
    # a crack of distance between them
    c.new_path(); c.move_to(960, 140); c.line_to(940, 330); c.line_to(985, 470); c.line_to(950, 640)
    stroke(c, 22, INK); c.new_path(); c.move_to(960, 140); c.line_to(940, 330); c.line_to(985, 470); c.line_to(950, 640)
    stroke(c, 10, hx("FF2E4D"))
    quote(c, [("“NOT", WHITE), ("TONIGHT.”", YEL)], 960, 1035, 190, maxw=1500)


def v2_replaced(c):
    """Maya big and hurt in front; behind her, Dan (whole upper body) smiling at an AI girl on his phone."""
    grad(c, "FF5AA8", "8A2BE2")
    glow(c, 1400, 520, 560, SCREEN, 0.45)
    P.person(c, "dan24", 1420, 1900, 1.55, pose="phone", mood="smile", look=(0.3, 1.0), glow=SCREEN)
    phone_in_hand(c, 1480, 760, 1.15, hx(DAN["skin"]), rot=-0.06, screen="FFE3F1", content="ai")
    P.person(c, "maya24", 560, 2900, 2.5, pose="stand", mood="sad", look=(1.0, 0.0))
    quote(c, [("REPLACED", WHITE), ("BY AI.", YEL)], 960, 1035, 180, maxw=1700)


def v3_dry_spell(c):
    """Dan alone in bed, the other pillow empty, the phone glow on his face."""
    grad(c, "4FC3FF", "3A2E6E")
    bed_from_above(c)
    pillow(c, 620, 330); pillow(c, 1300, 330)
    glow(c, 620, 520, 420, SCREEN, 0.45)
    head_at(c, DAN, 620, 380, 1.9, mood="worried", look=(0.2, 1.0), glow=SCREEN)
    duvet(c, 660)
    phone_in_hand(c, 660, 800, 1.2, hx(DAN["skin"]), rot=0.1)
    c.new_path(); c.save(); c.translate(1300, 340); c.scale(1, 0.4); c.arc(0, 0, 120, 0.3, math.pi - 0.3); c.restore()
    stroke(c, 5, INK, 0.25)                                    # the dent where her head used to be
    quote(c, [("“ALONE", WHITE), ("AGAIN.”", YEL)], 1330, 1000, 170, maxw=900)


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "v4")
    for name, fn in (("A_not_tonight", v1_not_tonight), ("B_replaced_by_ai", v2_replaced), ("C_alone_again", v3_dry_spell)):
        s, c = canvas(); fn(c)
        p = os.path.join(out, f"ep005_thumb_v4_{name}.png"); s.write_to_png(p); print(p)

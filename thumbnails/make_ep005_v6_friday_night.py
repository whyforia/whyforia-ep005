"""ep005 thumbnail v6 for the new title "FRIDAY NIGHT | An Animated Short Film" (owner, 25 Dec 2026, 17:20).
Same recipe as ep007 v3 (night, one light source on the face, the character big, no text): Dan alone in his
childhood bedroom on a Friday night, glow-in-the-dark stars on the ceiling, his face lit by the phone."""
import os, sys, math, random
sys.path.insert(0, "/home/claude/whyforia-ep007/thumbnails")
import make_ep007_v3_night as N
import cairo
import people08 as P
from face08 import INK, hx, fs, stroke

W, H = N.W, N.H


def stars(c):
    r = random.Random(7)
    for _ in range(26):
        x, y, s = r.uniform(80, 1840), r.uniform(30, 300), r.uniform(10, 20)
        c.save(); c.translate(x, y); c.rotate(r.uniform(0, 1))
        c.new_path()
        for k in range(10):
            a = k * math.pi / 5 - math.pi / 2
            rr = s if k % 2 == 0 else s * 0.45
            c.line_to(rr * math.cos(a), rr * math.sin(a))
        c.close_path(); c.set_source_rgba(*hx("B8FF9E"), 0.75); c.fill(); c.restore()


def room(c):
    N.night(c, "131735", "06070F")
    stars(c)
    # kid's wallpaper band, a football poster and a small trophy shelf, all half lost in the dark
    c.new_path(); c.rectangle(0, 330, W, 40); c.set_source_rgba(*hx("2C3A7A"), 0.55); c.fill()
    N.rrect(c, 120, 420, 300, 380, 12); fs(c, hx("20294F"), 8)
    c.new_path(); c.arc(270, 580, 90, 0, 2 * math.pi); fs(c, hx("D9DEF2"), 7)
    def pent(cx, cy, r, rot):
        c.new_path()
        for k in range(5):
            a = rot + k * 2 * math.pi / 5
            c.line_to(cx + r * math.cos(a), cy + r * math.sin(a))
        c.close_path(); c.set_source_rgb(*INK); c.fill()
    pent(270, 580, 28, -math.pi / 2)
    for k in range(5):
        a = -math.pi / 2 + k * 2 * math.pi / 5
        c.new_path(); c.move_to(270 + 28 * math.cos(a), 580 + 28 * math.sin(a)); c.line_to(270 + 70 * math.cos(a), 580 + 70 * math.sin(a))
        stroke(c, 5)
        pent(270 + 82 * math.cos(a), 580 + 82 * math.sin(a), 14, a + math.pi / 2)
    N.rrect(c, 1450, 520, 380, 26, 6); fs(c, hx("3B2C22"), 7)                      # shelf
    for i, k in enumerate((1.0, 0.8, 1.15)):                                        # little trophy cups
        x = 1530 + i * 115
        N.rrect(c, x - 30 * k, 520 - 24 * k, 60 * k, 24 * k, 4); fs(c, hx("6B4A2E"), 5)          # base
        N.rrect(c, x - 8 * k, 520 - 60 * k, 16 * k, 38 * k, 3); fs(c, hx("C9A23A"), 5)          # stem
        c.new_path(); c.move_to(x - 40 * k, 520 - 130 * k); c.line_to(x + 40 * k, 520 - 130 * k)
        c.curve_to(x + 40 * k, 520 - 70 * k, x + 10 * k, 520 - 58 * k, x, 520 - 58 * k)
        c.curve_to(x - 10 * k, 520 - 58 * k, x - 40 * k, 520 - 70 * k, x - 40 * k, 520 - 130 * k)
        c.close_path(); fs(c, hx("E0B94A"), 5)                                                     # cup
        for sx in (-1, 1):
            c.new_path(); c.arc(x + sx * 44 * k, 520 - 110 * k, 14 * k, -math.pi / 2, math.pi / 2) if sx > 0 else c.arc_negative(x - 44 * k, 520 - 110 * k, 14 * k, -math.pi / 2, math.pi / 2)
            stroke(c, 5, hx("E0B94A"))
    # the small bed: low headboard with a rocket, pillow behind him
    N.rrect(c, 520, 470, 880, 330, 50); fs(c, hx("3C5BA8"), 8)
    c.save(); c.translate(1260, 560); c.rotate(-0.6)
    N.rrect(c, -22, -60, 44, 120, 22); fs(c, hx("FF6B6B"), 5)
    c.new_path(); c.move_to(-22, 40); c.line_to(-40, 70); c.line_to(-22, 60); c.close_path(); fs(c, hx("FFD23F"), 4)
    c.restore()
    N.rrect(c, 600, 560, 720, 220, 100); fs(c, hx("D9DEF2"), 8)


def main():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    room(c)
    N.bust(c, "dan24", 960, 560, 2.15, mood="sad", look=(0.0, 0.45), tired=True)
    c.new_path(); c.move_to(160, 940); c.curve_to(600, 890, 1300, 890, 1760, 940); c.line_to(1840, 1080); c.line_to(80, 1080)
    c.close_path(); fs(c, hx("2F4E8C"), 9)                                       # duvet with a kid's pattern
    for i in range(9):
        c.new_path(); c.arc(260 + i * 180, 1000 + (i % 2) * 30, 16, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.25); c.fill()
    N.phone_back(c, 960, 1065, 1.2, hx(P.CAST["dan24"]["skin"]))
    return s


if __name__ == "__main__":
    out = "/home/claude/whyforia-ep005/thumbnails/v6"
    os.makedirs(out, exist_ok=True)
    s = main()
    p = f"{out}/ep005_thumb_v6_friday_night.png"
    s.write_to_png(p)
    print(p)

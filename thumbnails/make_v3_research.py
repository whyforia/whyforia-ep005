"""ep005 thumbnails v3 (16 Dec 2026, owner: 'REPLACED BY AI.' is not clickable; research first).
Research (YouTube search 'why gen z isn't having sex' / 'sex recession', 16 Dec 2026): the winners NAME THE TOPIC in
huge words ('SEX RECESSION?' Shokan 175k; 'GEN Z SEXLESS' Anna Akana 75k; 'GEN Z SEX CRISIS' Front Page 388k;
'Frequency of sex' + crashing red line + a lone young man on a bed, Cole Hastings 96k in 3 weeks; The Atlantic's
illustrated 'SEX ON THE DECLINE' 1M). Ours said 'REPLACED BY AI.' with no topic word, a dark hooded-looking figure,
and no story. v3: topic word huge, a crashing red line, one lonely face lit by a phone, bright frame.
Writes thumbnails/v3/*.png (1280x720) + preview."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "graphics", "motion"))
sys.path.insert(0, os.path.dirname(__file__))
os.environ.setdefault("WHY_SCALE", "1")
import cairo
from engine import text, rrect
from kit02 import Char, INK, WHITE, CORAL, GOLD, ROSE, hexc, mix, line, fillstroke, rgba, grad, heart, phone, sofa
from make_v2_research import canvas, ink_text, quote, big, rays, DAN, MAYA, YEL, T

OUT = os.path.join(os.path.dirname(__file__), "v3")
os.makedirs(OUT, exist_ok=True)
RED = hexc("FF2E4D")


def crash_line(c, pts, w=34):
    line(c, pts, w + 22, INK)
    line(c, pts, w, RED)
    (x0, y0), (x1, y1) = pts[-2], pts[-1]
    a = math.atan2(y1 - y0, x1 - x0)
    c.save(); c.translate(x1, y1); c.rotate(a)
    c.new_path(); c.move_to(70, 0); c.line_to(-40, -70); c.line_to(-40, 70); c.close_path()
    fillstroke(c, RED, 11)
    c.restore()


def bedroom(c, top, bot):
    grad(c, top, bot)
    rays(c, 1350, 420, WHITE, 0.10)


def scene_alone(c):
    bedroom(c, hexc("8A5CFF"), hexc("FF4FA3"))
    crash_line(c, [(860, 380), (1080, 470), (1180, 430), (1420, 700), (1540, 650), (1820, 980)])
    from kit02 import glowc
    glowc(c, 1060, 900, 330, hexc("9FE8FF"), 0.55)
    big(c, DAN, 560, 2560, 3.5, facing=1, action="phone", prop="phone", look=(0.9, 0.7), mouth="sad", brow="sad",
        fear=0.4, glow=hexc("9FE8FF"))
    heart(c, 1650, 760, s=1.6, col=WHITE, lw=8, broken=True)


def scene_gap(c):
    bedroom(c, hexc("FFB23F"), hexc("FF4F6E"))
    crash_line(c, [(560, 430), (760, 520), (880, 490), (1180, 700), (1300, 670), (1480, 860)], w=24)
    k = 1.15
    fy = 1080
    sd = k * 1.0 * 1.45
    seat = fy - 84 * sd + 4
    rrect(c, 60, seat - 230, 1800, 250, 40); fillstroke(c, hexc("2F6FD6"), 9)       # back
    rrect(c, 80, seat, 1760, 120, 30); fillstroke(c, hexc("3FA7FF"), 9)             # cushion
    for x in (40, 1820):
        rrect(c, x, seat - 120, 70, 260, 30); fillstroke(c, hexc("2F6FD6"), 9)    # arms
    big(c, DAN, 330, fy, k, facing=1, action="phone", prop="phone", seat=True, look=(0.5, 0.7), mouth="flat",
        glow=hexc("9FE8FF"))
    big(c, MAYA, 1600, fy, k, facing=-1, action="phone", prop="phone", seat=True, look=(-0.5, 0.7), mouth="flat",
        glow=hexc("9FE8FF"))
    heart(c, 960, 860, s=2.0, col=WHITE, lw=9, broken=True)


SETS = [
    ("V1_sex_recession", scene_alone, [("SEX", WHITE), ("RECESSION", YEL)], (1270, 230), 250),
    ("V2_gen_z_sexless", scene_alone, [("GEN", WHITE), ("Z:", WHITE), ("SEXLESS?", YEL)], (1270, 230), 250),
    ("V3_gap", scene_gap, [("SEX", WHITE), ("RECESSION", YEL)], (960, 230), 230),
]

if __name__ == "__main__":
    paths = []
    for name, scene, parts, (x, y), size in SETS:
        s, c = canvas()
        scene(c)
        quote(c, parts, x, y, size, maxw=1150 if x > 1000 else 1600)
        p = os.path.join(OUT, f"ep005_thumb_{name}.png"); s.write_to_png(p); paths.append(p)
    prev = cairo.ImageSurface(cairo.FORMAT_RGB24, 3 * 650 + 10, 380 + 200)
    pc = cairo.Context(prev); pc.set_source_rgb(0.06, 0.06, 0.07); pc.paint()
    for i, p in enumerate(paths):
        im = cairo.ImageSurface.create_from_png(p)
        pc.save(); pc.translate(10 + i * 650, 10); pc.scale(0.5, 0.5); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
        pc.save(); pc.translate(10 + i * 650, 390); pc.scale(0.25, 0.25); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
    prev.write_to_png(os.path.join(OUT, "preview.png")); print(paths)

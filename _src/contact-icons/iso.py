"""Isometric line scenes for the guided contact form cards, in the style of the
#lyseis growth drawings: three faces per box (top panel, left paper-2, right line),
ink-soft 1px edges, and green accent lines (class "ac") that draw on pick."""
import math, sys

S = 6.0          # px per unit
C, H = math.cos(math.pi / 6), 0.5

def P(x, y, z):
    return ((x - y) * C * S, (x + y) * H * S - z * S)

class Scene:
    def __init__(self):
        self.el, self.pts = [], []
    def _pt(self, p):
        self.pts.append(p); return f"{p[0]:.1f} {p[1]:.1f}"
    def poly(self, pts3, fill=None, cls=None, close=True):
        d = "M" + "L".join(self._pt(P(*p)) for p in pts3) + ("Z" if close else "")
        a = f' fill="{fill}"' if fill else ' fill="none"'
        c = f' class="{cls}" pathLength="100"' if cls else ''
        self.el.append(f'<path{c} d="{d}"{a}/>')
    def box(self, x, y, z, w, d, h):
        X, Y, Z = x + w, y + d, z + h
        self.poly([(x, Y, z), (X, Y, z), (X, Y, Z), (x, Y, Z)], "var(--paper-2)")   # left face (+y)
        self.poly([(X, y, z), (X, Y, z), (X, Y, Z), (X, y, Z)], "var(--line)")      # right face (+x)
        self.poly([(x, y, Z), (X, y, Z), (X, Y, Z), (x, Y, Z)], "var(--panel)")     # top
    def cyl(self, cx, cy, r, z0, z1):
        rx, ry = r * math.sqrt(1.5) * S, r * math.sqrt(0.5) * S
        b, t = P(cx, cy, z0), P(cx, cy, z1)
        for p in [(b[0]-rx, b[1]), (b[0]+rx, b[1]+ry), (t[0]-rx, t[1]-ry), (t[0]+rx, t[1])]: self.pts.append(p)
        self.el.append(f'<path d="M{b[0]-rx:.1f} {b[1]:.1f}V{t[1]:.1f}H{t[0]+rx:.1f}V{b[1]:.1f}'
                       f'A{rx:.1f} {ry:.1f} 0 0 1 {b[0]-rx:.1f} {b[1]:.1f}Z" fill="var(--line)"/>')
        self.el.append(f'<ellipse cx="{t[0]:.1f}" cy="{t[1]:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="var(--panel)"/>')
    def ring(self, cx, cy, z, r, cls="ac"):
        rx, ry = r * math.sqrt(1.5) * S, r * math.sqrt(0.5) * S
        c = P(cx, cy, z); self.pts += [(c[0]-rx, c[1]-ry), (c[0]+rx, c[1]+ry)]
        self.el.append(f'<ellipse class="{cls}" pathLength="100" cx="{c[0]:.1f}" cy="{c[1]:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="none"/>')
    def line(self, pts3, cls="ac"):
        self.poly(pts3, None, cls, close=False)
    def ink(self, pts3, close=False):
        self.poly(pts3, None, "ln", close=close)
    def svg(self):
        xs = [p[0] for p in self.pts]; ys = [p[1] for p in self.pts]
        pad = 2
        x0, y0, w, h = min(xs) - pad, min(ys) - pad, max(xs) - min(xs) + 2 * pad, max(ys) - min(ys) + 2 * pad
        return (f'<svg class="cf-ico" viewBox="{x0:.1f} {y0:.1f} {w:.1f} {h:.1f}" width="{w:.0f}" height="{h:.0f}" aria-hidden="true">'
                + "".join(self.el) + "</svg>")

def cnc():
    s = Scene()
    s.box(0, 0, 0, 10, 8, 1.2)                      # machine table
    s.box(2.5, 2, 1.2, 5.5, 4.5, 2.4)               # workpiece
    z = 3.6
    s.line([(3.2, 2.7, z), (7.3, 2.7, z), (7.3, 3.6, z), (3.2, 3.6, z), (3.2, 4.5, z), (7.3, 4.5, z), (7.3, 5.4, z), (5.6, 5.4, z)])
    s.cyl(5.6, 5.4, 0.55, 4.6, 7.6)                 # end mill
    s.cyl(5.6, 5.4, 1.2, 7.6, 9.4)                  # holder
    return s

def mould():
    s = Scene()
    s.box(0, 0, 0, 9, 7, 2.2)                       # moving half
    s.cyl(0.9, 0.9, 0.4, 2.2, 6.6)
    s.cyl(8.1, 0.9, 0.4, 2.2, 6.6)
    s.cyl(0.9, 6.1, 0.4, 2.2, 6.6)
    s.ring(4.5, 3.5, 2.2, 1.7)                      # cavity
    s.ring(4.5, 3.5, 2.2, 0.8)
    s.cyl(8.1, 6.1, 0.4, 2.2, 6.6)
    s.box(0, 0, 6.6, 9, 7, 2.2)                     # fixed half, lifted
    return s

def laser():
    s = Scene()
    s.box(0, 0, 0, 11, 8, 0.4)                      # sheet
    z = 0.4
    s.line([(6.9, 4.6, z), (6.9, 6.6, z), (2, 6.6, z), (2, 2, z), (4.6, 2, z), (4.6, 4.6, z), (6.9, 4.6, z)])
    s.line([(6.9, 4.6, 5.4), (6.9, 4.6, z)])        # beam
    s.box(6.1, 3.8, 5.4, 1.6, 1.6, 0.6)             # nozzle
    s.box(5.6, 3.3, 6.0, 2.6, 2.6, 2.4)             # head
    return s

def building():
    s = Scene()
    s.box(0, 0, 0, 12, 9, 0.3)                      # ground
    s.box(1, 1, 0.3, 5, 5, 7.5)                     # building
    for z in (2.2, 4.2, 6.2):
        for x0 in (1.8, 3.8):
            s.ink([(x0, 6, z), (x0 + 1.2, 6, z), (x0 + 1.2, 6, z + 0.9), (x0, 6, z + 0.9)], close=True)
        for y0 in (1.8, 3.8):
            s.ink([(6, y0, z), (6, y0 + 1.2, z), (6, y0 + 1.2, z + 0.9), (6, y0, z + 0.9)], close=True)
    s.line([(11.2, 8.2, 0.3), (11.2, 4.5, 0.3), (6, 4.5, 0.3), (6, 4.5, 1.5)])   # supply line
    s.line([(11.2, 7.2, 0.3), (9, 7.2, 0.3), (9, 3.2, 0.3), (6, 3.2, 0.3)])
    return s

def frame():
    s = Scene()
    c, h, L, D = 0.6, 6, 8, 5.5
    s.box(0, 0, 0, c, c, h)
    s.box(L, 0, 0, c, c, h)
    s.box(0, D, 0, c, c, h)
    s.box(0, 0, h, L + c, c, 0.7)
    s.box(0, 0, h, c, D + c, 0.7)
    s.box(L, D, 0, c, c, h)
    s.box(L, 0, h, c, D + c, 0.7)
    s.box(0, D, h, L + c, c, 0.7)
    y = D + c + 1.6                                  # dimension line on the ground
    s.line([(0, y, 0), (L + c, y, 0)])
    s.line([(0, y - 0.6, 0), (0, y + 0.6, 0)])
    s.line([(L + c, y - 0.6, 0), (L + c, y + 0.6, 0)])
    return s

def other():
    s = Scene()
    s.box(0, 0, 0, 3.2, 3.2, 3.2)
    s.box(4.2, 0.4, 0, 2.6, 2.6, 1.8)
    s.cyl(2.2, 5.6, 1.3, 0, 2.6)
    z = 3.2
    # a "+" upright on screen: (1,1,0) projects straight down, (1,-1,0) straight across
    s.line([(1.0, 1.0, z), (2.2, 2.2, z)]); s.line([(2.3, 0.9, z), (0.9, 2.3, z)])
    return s

def program():
    s = Scene()
    s.box(0, 0, 0, 10, 8, 2.6)                      # block
    s.box(3.2, 2.6, 2.6, 3.6, 2.8, 1.6)             # boss left standing
    z = 2.6
    for o in (0.8, 1.6):
        s.line([(3.2 - o, 2.6 - o, z), (6.8 + o, 2.6 - o, z), (6.8 + o, 5.4 + o, z), (3.2 - o, 5.4 + o, z), (3.2 - o, 2.6 - o, z)])
    s.cyl(8.4, 7.0, 0.55, 3.4, 6.6)
    s.cyl(8.4, 7.0, 1.2, 6.6, 8.4)
    return s

def repeat():
    s = Scene()
    for i in range(3):
        x = i * 4.0
        s.box(x, 0, 0, 2.8, 2.8, 1.6)
        s.box(x + 0.8, 0.8, 1.6, 1.2, 1.2, 0.9)
        s.line([(x + 0.4, 0.4, 1.6), (x + 2.4, 0.4, 1.6), (x + 2.4, 2.4, 1.6), (x + 0.4, 2.4, 1.6), (x + 0.4, 0.4, 1.6)])
    s.line([(1.4, 4.4, 0), (9.6, 4.4, 0)])          # the same setup, again and again
    s.line([(8.9, 3.9, 0), (9.6, 4.4, 0), (8.9, 4.9, 0)])
    return s

def drawing():
    s = Scene()
    s.box(0, 0, 0, 11, 8, 0.2)                      # sheet
    z = 0.2
    s.ink([(2, 2, z), (7, 2, z), (7, 4, z), (5, 4, z), (5, 5.8, z), (2, 5.8, z)], close=True)
    s.line([(2, 7, z), (7, 7, z)]); s.line([(2, 6.5, z), (2, 7.5, z)]); s.line([(7, 6.5, z), (7, 7.5, z)])
    s.line([(8.2, 2, z), (8.2, 4, z)]); s.line([(7.7, 2, z), (8.7, 2, z)]); s.line([(7.7, 4, z), (8.7, 4, z)])
    for i in range(3):                               # the counted bars beside it
        s.box(12.2, 0.4 + i * 1.1, 0, 0.8, 0.8, 4.5 - i * 1.2)
    return s

def schedule():
    s = Scene()
    s.box(0, 0, 0, 12, 8, 0.4)                      # board
    bars = [(1, 1.0, 4.2), (3.6, 2.9, 4.0), (6.2, 4.8, 3.6)]
    for x, y, w in bars:
        s.box(x, y, 0.4, w, 1.1, 0.6)
    s.line([(9.8, 0.4, 0.4), (9.8, 7.6, 0.4)])      # the deadline
    s.line([(9.8, 0.4, 0.4), (9.8, 0.4, 3.2)])
    return s

def scattered():
    s = Scene()
    sheets = [(0.5, 0.5, 4.5), (6.5, 0, 2.6), (0, 5, 1.2), (6, 5.2, 5.6)]
    for x, y, z in sheets:
        s.box(x, y, z, 3.6, 2.6, 0.12)
        for k in range(3):
            s.ink([(x + 0.6, y + 0.6 + k * 0.6, z + 0.12), (x + 2.8 - k * 0.6, y + 0.6 + k * 0.6, z + 0.12)])
    x, y, z = sheets[1]
    s.line([(x + 0.6, y + 2.2, z + 0.12), (x + 3.0, y + 2.2, z + 0.12)])
    return s

out = {
    'sector" value="CNC machining"': cnc(),
    'sector" value="Moulds"': mould(),
    'sector" value="Sheet metal and laser"': laser(),
    'sector" value="Construction and building services"': building(),
    'sector" value="Engineering office"': frame(),
    'sector" value="Something else"': other(),
    'time_lost" value="Programming each part"': program(),
    'time_lost" value="Setting up the same things again"': repeat(),
    'time_lost" value="Drawings and quantities"': drawing(),
    'time_lost" value="Estimates and schedules"': schedule(),
    'time_lost" value="Data scattered across files"': scattered(),
    'time_lost" value="Something else"': other(),
}
# Usage, from the repo root: python _src/contact-icons/iso.py index.html
# Replaces the <svg class="cf-ico"> that follows each option's <input> in place.
import re
page = sys.argv[1]
html = open(page, encoding="utf-8").read()
for key, scene in out.items():
    pat = re.compile(r'(name="' + re.escape(key) + r'>)<svg class="cf-ico".*?</svg>')
    html, n = pat.subn(lambda m: m.group(1) + scene.svg(), html)
    if n != 1:
        sys.exit(f"{key}: found {n} times in {page}")
open(page, "w", encoding="utf-8", newline="").write(html)
print(f"{len(out)} scenes written to {page}")

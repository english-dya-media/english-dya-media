"""Line work, labels and water drawn over the 3D frames (cairo + OpenCV)."""
from base import *
import cv2, cairocffi as cairo
NAVY, RED, BLUE, OR, GR, WH, YEL, SOIL = (.086, .196, .310), (.867, .247, .157), (.122, .498, .769), (.910, .576, .165), (.137, .604, .384), (1, 1, 1), (.95, .74, .10), (.60, .40, .25)


def path(c, q, close=False):
    c.new_path(); c.move_to(*q[0]); [c.line_to(*p) for p in q[1:]]
    if close: c.close_path()


class Pic:
    def __init__(s, clip, tl, sp, t):
        s.t, s.v, s.sp, s.tl = t, tl.cam(t), sp, tl; s.z = s._zoom(); s.sh = s._shake(); s.buf = None; s.tags = []
    def _zoom(s):
        """Slow push-in while the camera rests; it eases off after a while."""
        mv = [(a, a + d) for _, _, a, d in s.tl.moves]; rest = [(0, mv[0][0])] + [(mv[i][1], mv[i + 1][0]) for i in range(len(mv) - 1)] + [(mv[-1][1], 1e9)] if mv else [(0, 1e9)]; z = lambda u: 1 + .045 * (1 - math.exp(-u / 11))
        for i, (a, b) in enumerate(rest):
            if a <= s.t <= b: return z(s.t - a)
            if i + 1 < len(rest) and b < s.t < rest[i + 1][0]: return 1 + (z(b - a) - 1) * (1 - ez(s.t, b, rest[i + 1][0] - b))
        return 1.
    def _shake(s):
        for q in s.tl.sfx:
            if q[0] == 'rumble' and len(q) > 4 and q[4]:
                u = s.t - q[1]
                if 0 < u < 1.2: return (q[4] * math.exp(-3 * u) * math.sin(u * 47), q[4] * .85 * math.exp(-3 * u) * math.cos(u * 39))
        return (0, 0)
    def px(s, P): return (project(P, s.v) - (540, 960)) * s.z + (540, 960) + s.sh
    def S(s, y, z, x=.10): return s.px(np.stack(np.broadcast_arrays(np.asarray(x, float), np.asarray(y, float), np.asarray(z, float)), -1).reshape(-1, 3))
    @property
    def c(s):
        if s.buf is None: s.raw = bytearray(H_ * W_ * 4); s.buf = np.frombuffer(s.raw, np.uint8).reshape(H_, W_, 4); s.sf = cairo.ImageSurface.create_for_data(s.raw, cairo.FORMAT_ARGB32, W_, H_, W_ * 4); s.k = cairo.Context(s.sf); s.k.set_line_cap(cairo.LINE_CAP_ROUND); s.k.set_line_join(cairo.LINE_JOIN_ROUND)
        return s.k
    # ---- strokes; q is a list of pixels
    def line(s, q, col=NAVY, w=6, a=1., dash=None, halo=5):
        if a <= .01 or len(q) < 2: return
        c = s.c
        for cc, ww, aa in (((WH, w + halo, a * .8),) if halo else ()) + ((col, w, a),): path(c, q); c.set_source_rgba(*cc, aa); c.set_line_width(ww); c.set_dash(dash or []); c.stroke(); c.set_dash([])
    def glow(s, q, col=RED, w=9, a=1.):
        if a > .01 and len(q) > 1: [s.line(q, col, w * k, a * o, None, 0) for k, o in ((3.2, .22), (1.9, .30), (1, 1))]
    def arrow(s, p, q, col=RED, w=15, a=1., head=2.5): s.curve(np.stack([mix(np.asarray(p, float), np.asarray(q, float), u) for u in np.linspace(0, 1, 12)]), col, w, a, head)
    def curve(s, q, col=RED, w=16, a=1., head=2.7):
        """Arrow along a curve, outlined in white."""
        q = np.asarray(q, float); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))])
        if a <= .01 or L[-1] < 8: return
        h = min(w * head, L[-1] * .62); k = max(1, int(np.searchsorted(L, L[-1] - h))); d = q[-1] - q[k - 1]; d = d / (np.linalg.norm(d) + 1e-9); m = np.array([-d[1], d[0]]); b = q[-1] - d * h; tri = [q[-1] + d * 2, b + m * h * .62, b - m * h * .62]; B_ = np.vstack([q[:k], [b + d * 3]]); c = s.c
        for cc, ex in ((WH, 8), (col, 0)): path(c, B_); c.set_source_rgba(*cc, a); c.set_line_width(w + ex); c.stroke(); path(c, tri, True); c.fill_preserve(); c.set_line_width(ex + 1); c.stroke()
    def dot(s, p, r=8, col=NAVY, a=1., halo=3):
        if a <= .01: return
        c = s.c
        for cc, rr in (((WH, r + halo),) if halo else ()) + ((col, r),): c.new_path(); c.arc(p[0], p[1], rr, 0, 6.2832); c.set_source_rgba(*cc, a); c.fill()
    def poly(s, q, fill=None, fa=.3, col=None, w=5, a=1., dash=None):
        if a <= .01: return
        c = s.c; path(c, q, True)
        if fill: c.set_source_rgba(*fill, fa * a); c.fill_preserve()
        if col: c.set_source_rgba(*col, a); c.set_line_width(w); c.set_dash(dash or []); c.stroke(); c.set_dash([])
        else: c.new_path()
    def cross(s, p, r=30, a=1., col=RED):
        if a > .01 and r > 1: [s.line([(p[0] - r, p[1] - r * k), (p[0] + r, p[1] + r * k)], cc, w, a, None, 0) for cc, w in ((WH, 23), (col, 14)) for k in (1, -1)]
    def check(s, p, r=30, a=1., col=GR):
        if a > .01 and r > 1: [s.line([(p[0] - r, p[1]), (p[0] - r * .25, p[1] + r * .7), (p[0] + r, p[1] - r * .75)], cc, w, a, None, 0) for cc, w in ((WH, 23), (col, 14))]
    def card(s, x, y, w, h, a=1., r=24, fill=WH, op=.94):
        if a <= .01: return
        c = s.c; c.new_path()
        for cx, cy, g in ((x + w - r, y + r, -1.5708), (x + w - r, y + h - r, 0), (x + r, y + h - r, 1.5708), (x + r, y + r, 3.1416)): c.arc(cx, cy, r, g, g + 1.5708)
        c.close_path(); c.set_source_rgba(*fill, op * a); c.fill()
    # ---- text pieces
    def tag(s, n, xy, a=1., t0=None, rot=False):
        if a > .01: s.tags.append((n, float(xy[0]), float(xy[1]), a, -1. if rot else (pop(s.t, t0) if t0 is not None else 1.)))
    def label(s, n, at, xy, a=1., t0=None):
        """Leader from a 3D point to a pill at xy (pixels)."""
        if a > .01: q = s.px([at])[0]; s.line([q, xy], NAVY, 4, a, None, 4); s.dot(q, 7.5, NAVY, a, 3.5); s.tag(n, xy, a, t0)
    # ---- short forms: a = moment it appears, b = moment it is gone; positions are (y, z) on the cut face
    def lab(s, n, at, yz, a, b, x=.10):
        a, b = T_(a), T_(b); f = fade(s.t, a, b); f > .01 and s.label(n, at if len(at) > 2 else (x, *at), s.S(*yz, x)[0], f, a)
    def tg(s, n, yz, a, b, x=.10, pop_=True): a, b = T_(a), T_(b); s.tag(n, s.S(*yz, x)[0], fade(s.t, a, b), a if pop_ else None)
    def ars(s, L, a, b, col=RED, w=15, x=.10, d=.5, head=2.5): [s.ar(p, q, a, b, col, w, x, d, head) for p, q in L]
    def ok(s, yz, a, b, good=True, r=34, x=.10):
        """Tick or cross that pops up on the cut face."""
        a, b = T_(a), T_(b); (s.check if good else s.cross)(s.S(*yz, x)[0], r * pop(s.t, a), fade(s.t, a, b))
    def ar(s, p, q, a, b, col=RED, w=15, x=.10, d=.5, head=2.5):
        a, b = T_(a), T_(b); f = fade(s.t, a, b)
        if f > .01: u = s.S([p[0], q[0]], [p[1], q[1]], x); s.arrow(u[0], mix(u[0], u[1], eo(s.t, a, d)), col, w, f, head)
    def ring(s, P, a, r=40, col=RED, w=8):
        """Pulsing ring around a 3D point."""
        if a > .01: q = s.px([P])[0]; c = s.c; k = 1 + .10 * math.sin(s.t * 7); [(c.new_path(), c.arc(q[0], q[1], r * k, 0, 6.2832), c.set_source_rgba(*cc, a), c.set_line_width(ww), c.stroke()) for cc, ww in ((WH, w + 7), (col, w))]
    def waves(s, P, a, col=BLUE, r=60, sp=.9, n=2):
        """Rings running out from a 3D point (sensors, sound)."""
        if a > .01:
            q = s.px([P])[0]; c = s.c
            for k in range(n): v = (s.t * sp + k / n) % 1; c.new_path(); c.arc(q[0], q[1], 10 + r * v, 0, 6.2832); c.set_source_rgba(*col, a * (1 - v) * .9); c.set_line_width(5); c.stroke()
    def crack(s, q, u, a=1., col=NAVY, w=7):
        """Jagged line that opens along the pixels q; u = share that is open."""
        q = np.asarray(q, float); k = np.linspace(0, len(q) - 1, 40)[:max(2, int(40 * u))]; r = np.stack([np.interp(k, range(len(q)), q[:, i]) for i in (0, 1)], -1); s.line(r, col, w, a, None, 4)
    def plot(s, x, y, w, h, a, name=None, name2=None):
        """White chart card with axes; returns a function (u, v in 0..1) -> pixels."""
        s.card(x, y, w, h, a); c = s.c; x0, y0, x1, y1 = x + 58, y + h - 58, x + w - 30, y + 34; s.line([(x0, y1), (x0, y0), (x1, y0)], NAVY, 5, a, None, 0); name and s.tag(name, ((x0 + x1) / 2, y + h - 29), a); name2 and s.tag(name2, (x + 30, (y0 + y1) / 2), a, None, True); return lambda u, v: np.stack([x0 + (x1 - x0) * np.asarray(u, float), y0 + (y1 - y0) * np.asarray(v, float)], -1)
    # ---- water and rain
    def water(s, ys, z, a, depth=7.5, floor=-16.9, sym=12, x=.10, wave=.07, op=1., ln=True):
        if a <= .01: return
        c = s.c; ys = np.asarray(ys, float); wv = np.asarray(z, float) + wave * np.sin(ys * 1.9 + s.t * 3.1); q = s.S(ys, wv, x); b = s.S(ys, np.maximum(wv - depth, floor), x); c.set_antialias(cairo.ANTIALIAS_NONE)
        for i in range(len(ys) - 1):
            if b[i][1] - q[i][1] < 1: continue
            g = cairo.LinearGradient(q[i][0], q[i][1], b[i][0], b[i][1]); g.add_color_stop_rgba(0, .07, .50, .87, .66 * a * op); g.add_color_stop_rgba(.30, .10, .52, .86, .44 * a * op); g.add_color_stop_rgba(1, .12, .52, .84, 0); path(c, [q[i], q[i + 1], b[i + 1], b[i]], True); c.set_source(g); c.fill()
        c.set_antialias(cairo.ANTIALIAS_DEFAULT); ln and s.line(q, BLUE, 5.5, a, None, 3.5)
        if sym is not None: x0, y0 = q[sym]; s.poly([(x0 - 21, y0 - 40), (x0 + 21, y0 - 40), (x0, y0 - 7)], WH, 1, BLUE, 5, a)
    def rain(s, a, box, top, ground, n=95, seed=3, slant=0.):
        if a <= .01: return
        r = np.random.default_rng(seed); x, y, ph, k = r.uniform(box[0], box[1], n), r.uniform(box[2], box[3], n), r.uniform(0, 1, n), r.uniform(.8, 1.2, n); zb = np.array([float(ground(q)) for q in y]); u = (ph + s.t * 1.45 * k) % 1; z = top - (top - zb) * u; A = s.px(np.stack([x, y, np.minimum(top, z + .95)], -1)); B = s.px(np.stack([x, y, np.maximum(z, zb)], -1)); c = s.c; c.set_line_width(4); c.set_source_rgba(.20, .56, .86, .80 * a)
        for i, j in zip(A, B): c.move_to(*i); c.line_to(*j)
        c.stroke()
    def flow(s, q, n=14, speed=.3, r=6.5, col=BLUE, a=1., tail=True, ph=0.):
        """Dots running along a pixel path."""
        q = np.asarray(q, float); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))])
        if a <= .01 or L[-1] < 4: return
        for k in range(n): u = (s.t * speed + (k + ph) / n) % 1; d = u * L[-1]; e = min(1, u * 8, (1 - u) * 8); s.dot((np.interp(d, L, q[:, 0]), np.interp(d, L, q[:, 1])), r, col, a * e, 2.5)
    def stream(s, q, n=5, speed=.16, L=44, w=5, col=(.82, .94, 1.), a=1., ph=0.):
        """Short streaks that run along a pixel path (current, wind, flow lines)."""
        q = np.asarray(q, float); C_ = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))])
        if a <= .01 or C_[-1] < 20: return
        c = s.c
        for k in range(n):
            u = (s.t * speed + (k + ph) / n) % 1; d = np.linspace(max(0, u * C_[-1] - L), u * C_[-1], 6); e = min(1, u * 9, (1 - u) * 9)
            if d[-1] - d[0] > 6: path(c, np.stack([np.interp(d, C_, q[:, 0]), np.interp(d, C_, q[:, 1])], -1)); c.set_source_rgba(*col, a * e); c.set_line_width(w); c.stroke()
    def dust(s, t1, pts, dur=1.5, up=1.7, seed=1, size=46, col=(.90, .82, .71)):
        u = s.t - t1
        if 0 < u < dur:
            r = np.random.default_rng(seed); c = s.c
            for x, y, z in pts:
                a, k = r.uniform(-.6, .9), r.uniform(.6, 1.2); q = s.px([(x, y + a * u ** .6, z + up * u ** .7 * k)])[0]; R_ = (16 + size * 1.5 * u ** .6) * r.uniform(.7, 1.35); o = .62 * (1 - u / dur) ** 1.3 * min(1, u * 7); g = cairo.RadialGradient(q[0], q[1], 0, q[0], q[1], R_); g.add_color_stop_rgba(0, *col, o); g.add_color_stop_rgba(.45, *col, o * .62); g.add_color_stop_rgba(1, *col, 0); c.set_source(g); c.new_path(); c.arc(q[0], q[1], R_, 0, 6.2832); c.fill()


CSS = """*{margin:0;box-sizing:border-box}body{background:transparent;font-family:P;color:#16324f;width:1080px}.s{position:absolute;left:0;width:1080px;height:300px;display:flex;align-items:center;justify-content:center;text-align:center}
.t b{display:block;font-size:80px;line-height:1.12;font-weight:700;letter-spacing:-1.5px;white-space:nowrap}.t i{display:inline-block;font-style:normal;font-weight:600;font-size:32px;letter-spacing:3px;text-transform:uppercase;color:#fff;background:#e4572e;border-radius:40px;padding:7px 26px 5px;margin-bottom:14px}.h b{font-size:88px;letter-spacing:-2.3px;line-height:1.10}
.c{background:rgba(255,255,255,.93);border-radius:26px;padding:22px 36px;font-weight:600;font-size:45px;line-height:1.32;max-width:900px;text-wrap:balance;box-shadow:0 6px 22px rgba(22,50,79,.16)}
.l{background:#fff;border-radius:16px;padding:9px 22px 8px;font-weight:600;font-size:36px;line-height:1.25;white-space:nowrap;box-shadow:0 3px 12px rgba(22,50,79,.20)}.red{background:#dd3f28;color:#fff}.blue{background:#1f7fc4;color:#fff}.or{background:#e8932a;color:#fff}.navy{background:#16324f;color:#fff}.gr{background:#239a62;color:#fff}.grey{background:#5f7386;color:#fff}
.f{background:rgba(255,255,255,.95);border-radius:24px;padding:14px 30px 16px;box-shadow:0 6px 22px rgba(22,50,79,.16);font-weight:600;font-size:30px;line-height:1.3;white-space:nowrap}.f .m{font-family:X;font-weight:500;font-size:54px;line-height:1.25}.f em{font-style:italic}.f .u{color:#1f7fc4}.f .r{color:#dd3f28}.f .g{color:#239a62}.f .o{color:#d9791a}
.chip{border-radius:60px;padding:20px 40px 17px;font-weight:700;font-size:50px;line-height:1.1;color:#fff;box-shadow:0 6px 18px rgba(22,50,79,.22)}.a{font-weight:600;font-size:30px;white-space:nowrap;line-height:1.2}.qm{font-weight:700;font-size:120px;color:rgba(255,255,255,.62);line-height:1}.big{font-weight:700;font-size:64px;white-space:nowrap;line-height:1.1}"""


def sprites(clip, tl):
    import glob, subprocess
    P = lambda w: glob.glob(ROOT + f'/font/*poppins/package/files/poppins-latin-{w}-normal.woff2')[0]; X = lambda s_: glob.glob(ROOT + f'/font/*stix-two-text/package/files/stix-two-text-latin-500-{s_}.woff2')[0]
    face = "".join(f"@font-face{{font-family:P;font-weight:{w};src:url({P(w)})}}" for w in (500, 600, 700)) + f"@font-face{{font-family:X;font-style:italic;src:url({X('italic')})}}@font-face{{font-family:X;src:url({X('normal')})}}"
    I = [(f'_h{i}', 't h' if not e else 't', f'<div>{f"<i>{e}</i>" if e else ""}<b>{b}</b></div>') for i, (e, b, *_) in enumerate(tl.heads)] + [(f'_s{i}', '', f'<div class=c>{q}</div>') for i, (q, _, _) in enumerate(subs(tl))]
    I += [(n, '', f'<div class="{k if k in ("f", "a", "big", "qm") else "chip " + k[5:] if k.startswith("chip") else "l " + k}">{h}</div>') for n, (h, k) in clip.LABELS.items()]
    w = f'{ROOT}/work/{clip.__name__}'; open(w + '/sp.html', 'w').write(f"<!doctype html><meta charset=utf-8><style>{face}{CSS}</style>" + "".join(f'<div class="s {k}" style="top:{i * 300}px">{h}</div>' for i, (n, k, h) in enumerate(I)))
    subprocess.run(['google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu', '--disable-background-networking', '--disable-component-update', '--no-first-run', '--hide-scrollbars', '--allow-file-access-from-files', '--default-background-color=00000000', f'--window-size=1080,{300 * len(I)}', '--virtual-time-budget=4000', f'--screenshot={w}/sp.png', w + '/sp.html'], check=True, capture_output=True); a = cv2.imread(w + '/sp.png', -1); out = {}
    for i, (n, _, _) in enumerate(I): r = a[i * 300:i * 300 + 300]; ys, xs = np.where(r[..., 3] > 2); out[n] = r[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    return out


_gr = {}
def grains(n=8, seed=4):
    """Grain centres in units of the lens radius: loose heap with gaps, and the same grains packed tight at the bottom."""
    if (n, seed) not in _gr:
        r = np.random.default_rng(seed); s_ = 2.3 / n; L, D_ = [], []; k = 0
        for j in range(n + 3):
            for i in range(-1, n + 1): L.append((-1.15 + s_ * (i + .5 + .30 * (j % 2)) + r.uniform(-.17, .17) * s_, 1.22 - s_ * (j + .5) + r.uniform(-.17, .17) * s_)); D_.append((-1.15 + s_ * .94 * (i + .75 + .5 * (j % 2)), 1.22 - s_ * (.80 * j + .5))); k += 1
        _gr[(n, seed)] = (np.array(L), np.array(D_), r.uniform(.40, .47, k) * s_)
    return _gr[(n, seed)]
def lens(p, xy, R_, a, q=0., shake=0., bg=(.98, .95, .88), col=(.89, .74, .46), at=None, water=0., spread=0., n=8):
    """Magnifier with sand grains. q: 0 loose, 1 dense. at = pixel it looks at. water 0..1 tints the gaps blue; spread lifts grains apart."""
    if a <= .01: return
    c = p.c; x, y = xy; k = pop(p.t, p.t - 1) and 1.; L, D_, rr = grains(n)
    if at is not None: d = np.array(at, float) - (x, y); u = d / (np.linalg.norm(d) + 1e-9); m = np.array([-u[1], u[0]]); c.new_path(); c.move_to(*at); c.line_to(*(np.array((x, y)) + m * R_ * .96)); c.line_to(*(np.array((x, y)) - m * R_ * .96)); c.close_path(); c.set_source_rgba(1, 1, 1, .42 * a); c.fill()
    c.new_path(); c.arc(x, y, R_ + 11, 0, 6.2832); c.set_source_rgba(1, 1, 1, a); c.fill(); c.save(); c.new_path(); c.arc(x, y, R_, 0, 6.2832); c.clip(); b = [mix(i, j, water) for i, j in zip(bg, (.40, .70, .93))]; c.set_source_rgba(*b, a); c.paint(); P = L + (D_ - L) * q
    if spread: P = P * (1 + .10 * spread) + spread * .05 * np.stack([np.sin(p.t * 5 + L[:, 1] * 9), np.cos(p.t * 6 + L[:, 0] * 8)], -1)
    if shake: P = P + shake * .06 * np.stack([np.sin(p.t * 60 + L[:, 1] * 5), np.cos(p.t * 53 + L[:, 0] * 7)], -1)
    for (u, v), r_ in zip(P, rr): c.new_path(); c.arc(x + u * R_, y + v * R_, r_ * R_, 0, 6.2832); c.set_source_rgba(*col, a); c.fill_preserve(); c.set_source_rgba(.45, .31, .15, a); c.set_line_width(3.2); c.stroke()
    c.restore(); c.new_path(); c.arc(x, y, R_ + 4, 0, 6.2832); c.set_source_rgba(*NAVY, a); c.set_line_width(7); c.stroke()


def cards(p, xy, R_, a, salt=1., fall=0., at=None, bg=(.86, .93, .98), stir=0.):
    """Magnifier with clay plates standing like a house of cards. salt: dots at the joints; fall: plates lie down in their own water."""
    if a <= .01: return
    c = p.c; x, y = xy; r = np.random.default_rng(8)
    if at is not None: d = np.array(at, float) - (x, y); u = d / (np.linalg.norm(d) + 1e-9); m = np.array([-u[1], u[0]]); c.new_path(); c.move_to(*at); c.line_to(*(np.array((x, y)) + m * R_ * .96)); c.line_to(*(np.array((x, y)) - m * R_ * .96)); c.close_path(); c.set_source_rgba(1, 1, 1, .42 * a); c.fill()
    c.new_path(); c.arc(x, y, R_ + 11, 0, 6.2832); c.set_source_rgba(1, 1, 1, a); c.fill(); c.save(); c.new_path(); c.arc(x, y, R_, 0, 6.2832); c.clip(); c.set_source_rgba(*[mix(i, j, .75 * fall) for i, j in zip(bg, (.36, .66, .90))], a); c.paint(); P = []; J = []; h, w = .44, .50
    for j in range(-3, 3):
        for i in range(-3, 4):
            o = i * w + (.25 * w if j % 2 else 0); z = -(j * h) - .10; P += [(o - w * .43, z, o - .03, z - h * .88), (o + w * .43, z, o + .03, z - h * .88)]; J += [(o, z - h * .90), (o - w * .47, z - .01)]
            if i % 1 == 0: P.append((o - w * .52, z - h * .95, o + w * .52, z - h * .95))
    for k, (x0, y0, x1, y1) in enumerate(P):
        q = r.uniform(-.055, .055, 4); x0, y0, x1, y1 = x0 + q[0], y0 + q[1], x1 + q[2], y1 + q[3]; cx, cy, L, g = (x0 + x1) / 2, (y0 + y1) / 2, math.hypot(x1 - x0, y1 - y0) / 2, math.atan2(y1 - y0, x1 - x0); g = (g + math.pi / 2) % math.pi - math.pi / 2; f = c01(fall * 1.5 - .5 * r.uniform()); g2 = r.uniform(-.30, .30) + .22 * math.sin(p.t * 2.2 + k) * f; cy2 = 1.05 - (1.05 - cy) * .60 + .03 * math.sin(p.t * 1.9 + k * 2) * f; cx2 = cx + .10 * math.sin(p.t * 1.3 + k * 1.7) * f; g, cx, cy = mix(g, g2, f), mix(cx, cx2, f), mix(cy, cy2, f); jx = stir * .025 * math.sin(p.t * 57 + k * 3); dx, dy = L * math.cos(g), L * math.sin(g)
        for col, ww in (((.27, .36, .46), .098), ((.62, .70, .78), .060)): c.new_path(); c.move_to(x + (cx - dx + jx) * R_, y + (cy - dy) * R_); c.line_to(x + (cx + dx + jx) * R_, y + (cy + dy) * R_); c.set_source_rgba(*col, a); c.set_line_width(ww * R_); c.stroke()
    for k, (u, v) in enumerate(J):
        s_ = c01(salt * 1.6 - .6 * ((k * 37) % 100) / 100) * a
        if s_ > .02: v2 = v + .5 * (1 - s_ / a); [(c.new_path(), c.arc(x + u * R_, y + v2 * R_, rr * R_, 0, 6.2832), c.set_source_rgba(*cc, s_), c.fill()) for cc, rr in (((.80, .36, .10), .072), ((1., .86, .55), .048))]
    c.restore(); c.new_path(); c.arc(x, y, R_ + 4, 0, 6.2832); c.set_source_rgba(*NAVY, a); c.set_line_width(7); c.stroke()


def chains(p, xy, R_, a, q=0., n=8, starts=(-.72, -.24, .24, .72), col=OR, w=11):
    """Paths along which the load runs from grain to grain inside a lens()."""
    if a <= .01: return
    x, y = xy; L, D_, rr = grains(n); P = L + (D_ - L) * q; s_ = 2.3 / n; c = p.c; c.save(); c.new_path(); c.arc(x, y, R_, 0, 6.2832); c.clip()
    for u in starts:
        i = int(np.argmin(np.hypot(P[:, 0] - u, P[:, 1] + 1.05))); q_ = [P[i]]
        while q_[-1][1] < 1.05:
            d = P - q_[-1]; ok = (d[:, 1] > .25 * s_) & (np.hypot(d[:, 0], d[:, 1]) < 1.55 * s_)
            if not ok.any(): break
            j = np.where(ok)[0]; q_.append(P[j[np.argmin(np.abs(d[j, 0]) * 1.2 + .4 * np.abs(P[j, 0] - u) - .5 * d[j, 1])]])
        r = np.array(q_) * R_ + (x, y); path(c, r); c.set_source_rgba(1, 1, 1, a * .9); c.set_line_width(w + 6); c.stroke(); path(c, r); c.set_source_rgba(*col, a); c.set_line_width(w); c.stroke()
    c.restore(); c.new_path(); c.arc(x, y, R_ + 4, 0, 6.2832); c.set_source_rgba(*NAVY, a); c.set_line_width(7); c.stroke()


def sun(p, xy, r, a):
    """Simple sun with slowly turning rays."""
    if a <= .01: return
    x, y = xy; [p.line([(x + r * 1.28 * math.cos(q), y + r * 1.28 * math.sin(q)), (x + r * 1.66 * math.cos(q), y + r * 1.66 * math.sin(q))], (.97, .70, .16), r * .17, a, None, 0) for q in np.arange(12) * math.pi / 6 + p.t * .35]; p.dot((x, y), r, (.99, .78, .22), a, 6)


def swell(p, xy, R_, a, k=0., at=None):
    """Magnifier with stacked clay plates: water slips in between and pushes them apart (k 0 dry .. 1 wet)."""
    if a <= .01: return
    c = p.c; x, y = xy; r = np.random.default_rng(5)
    if at is not None: d = np.array(at, float) - (x, y); u = d / (np.linalg.norm(d) + 1e-9); m = np.array([-u[1], u[0]]); c.new_path(); c.move_to(*at); c.line_to(*(np.array((x, y)) + m * R_ * .96)); c.line_to(*(np.array((x, y)) - m * R_ * .96)); c.close_path(); c.set_source_rgba(1, 1, 1, .42 * a); c.fill()
    c.new_path(); c.arc(x, y, R_ + 11, 0, 6.2832); c.set_source_rgba(1, 1, 1, a); c.fill(); c.save(); c.new_path(); c.arc(x, y, R_, 0, 6.2832); c.clip(); c.set_source_rgba(*[mix(i, j, k) for i, j in zip((.96, .91, .82), (.84, .92, .98))], a); c.paint(); s_ = mix(.165, .335, k) * R_
    for j in range(-6, 7):
        for h in (0, 1):
            w = R_ * r.uniform(.50, .62); cx = x + (-.62 + 1.16 * h + r.uniform(-.06, .06)) * R_; cy = y + j * s_ + 2 * math.sin(p.t * 1.4 + j + h) * k; g = r.uniform(-.035, .035)
            for col, ww in (((.38, .27, .18), .115), ((.72, .55, .40), .075)): c.new_path(); c.move_to(cx - w, cy - g * w); c.line_to(cx + w, cy + g * w); c.set_source_rgba(*col, a); c.set_line_width(ww * R_); c.stroke()
        for i in range(9): q = c01(k * 1.7 - .7 * r.uniform()); vx = x + (-.95 + .235 * i + r.uniform(-.05, .05)) * R_ + 3 * math.sin(p.t * 2 + i * 1.7 + j); vy = y + (j + .5) * s_ + r.uniform(-.02, .02) * R_; q > .02 and p.dot((vx, vy), .038 * R_ * q, (.16, .52, .88), a, 0)
    c.restore(); c.new_path(); c.arc(x, y, R_ + 4, 0, 6.2832); c.set_source_rgba(*NAVY, a); c.set_line_width(7); c.stroke()


def lens(p, cx, cy, R, a, bg=(.93, .84, .66)):
    """Round magnifier."""
    v = np.linspace(0, 2 * math.pi, 72); q = np.stack([np.cos(v), np.sin(v)], -1); c = np.array([cx, cy], float); p.poly(c + q * (R + 13), WH, 1., NAVY, 6, a); p.poly(c + q * R, bg, 1., None, 0, a)
def packs(R, r, seed=3, sp=2.75):
    """Grain centres in a circle: loose (with holes) and dense (settled to the bottom), same number, matched from bottom to top."""
    g = np.random.default_rng(seed); L = []
    for _ in range(9000):
        q = g.uniform(-R + r, R - r, 2)
        if math.hypot(*q) < R - r * 1.02 and all(math.hypot(q[0] - u[0], q[1] - u[1]) > sp * r for u in L): L.append(q)
    L = np.array(L); n = len(L); D = [(x + (j % 2) * 1.03 * r, y) for j, y in enumerate(np.arange(R - r * 1.02, -R, -1.79 * r)) for x in np.arange(-R, R, 2.06 * r)]; D = np.array([q for q in D if math.hypot(*q) < R - r])[:n]; L = L[np.argsort(-L[:, 1])]
    out = np.zeros_like(D); k = 0
    while k < n: e = min(n, k + 7); a_, b_ = L[k:e], D[k:e]; o = np.argsort(a_[:, 0]); s_ = np.argsort(b_[:, 0]); out[k + o] = b_[s_]; k = e                      # neighbours stay neighbours
    return L, out
def packs2(R, r, seed=3, vac=.20):
    """As packs, but a nearly full heap with some empty places that close when it is shaken (the surface drops by about vac)."""
    g = np.random.default_rng(seed); H = np.array([(x + (j % 2) * 1.03 * r, y) for j, y in enumerate(np.arange(R - r * 1.02, -R, -1.79 * r)) for x in np.arange(-R, R, 2.06 * r)]); H = H[np.hypot(H[:, 0], H[:, 1]) < R - r * .98]; keep = np.sort(g.permutation(len(H))[int(len(H) * vac):]); L = H[keep] + g.uniform(-.16, .16, (len(keep), 2)) * r; D = H[:len(keep)].copy(); out = np.zeros_like(D); k = 0; n = len(D); o_ = np.argsort(-L[:, 1]); L = L[o_]
    while k < n: e = min(n, k + 7); out[k + np.argsort(L[k:e, 0])] = D[k:e][np.argsort(D[k:e, 0])]; k = e
    return L, out

"""Clock, camera path and small maths shared by the 3D side and the compositor (no bpy here)."""
import json, math, os, sys, importlib, re
import numpy as np
ROOT = os.path.dirname(os.path.abspath(__file__)); SIDE = os.environ.get('SIDE', '2d'); FPS = 30; W_, H_, FOV = 1080, 1920, 24.


def c01(v): return min(1., max(0., v))
def ez(t, a, d): u = c01((t - a) / d); return u * u * u * (u * (u * 6 - 15) + 10)
def eo(t, a, d): return 1 - (1 - c01((t - a) / d)) ** 3
def ei(t, a, d): return c01((t - a) / d) ** 2.2
def pop(t, a, d=.4): u = c01((t - a) / d); return 0. if u <= 0 else 1 + 2.2 * (u - 1) ** 3 + 1.2 * (u - 1) ** 2
def fade(t, a, b, i=.25, o=.2): return c01((t - a) / i) * c01((b - t) / o)
def inout(t, a, b, i=.34, o=.26): return pop(t, a, i) * (1 - ez(t, b - o, o))                 # machines swell in and shrink out
def mix(a, b, k): return a + (b - a) * k
def sms(a, b, x): u = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def pw(*p): X, Y = [q[0] for q in p], [q[1] for q in p]; return lambda y: np.interp(y, X, Y)


class TL:
    """Storyboard of one clip: spoken lines, events, camera, headings, sounds."""
    def __init__(s, durs=None, cuts=None): s.d = durs; s.c = cuts; s.lines = []; s.E = {}; s.shots = {}; s.moves = []; s.heads = []; s.sfx = []; s.end = 0; s.cur = None; s.first = None
    def say(s, text, at, cap=True): i = len(s.lines); s.mute = getattr(s, 'mute', set()) | (set() if cap else {i}); d = s.d[i] if s.d and i < len(s.d) else len(text) * .061; s.lines.append((text, at, d)); return at + d
    def at(s, frac, i=-1): t = s.lines[i]; return t[1] + t[2] * frac                      # moment inside a line
    def cuts(s, i=-1):                                                                       # start of every caption piece of a line
        i = i % len(s.lines); x, at, d = s.lines[i]
        if s.c and i < len(s.c): return [at] + [at + q for q in s.c[i]]
        n = [len(q.strip()) + 2 for q in x.split('|')]; return [at + d * sum(n[:k]) / sum(n) for k in range(len(n))]
    def cut(s, j, dt=0., i=-1): return s.cuts(i)[j] + dt
    def ev(s, **k): s.E.update(k)
    def shot(s, n, tgt, w, az, el):
        s.shots[n] = np.array([*tgt, w, az, el], float)
        if s.first is None: s.first = s.cur = n
    def move(s, to, at, d=1.0): s.moves.append((s.cur, to, at, d)); s.cur = to; return at + d
    def head(s, eye, title, a, b=1e9): s.heads.append([eye, title, a, b])
    def sound(s, kind, t, *a): s.sfx.append((kind, t, *a))
    def cam(s, t):
        v = s.shots[s.first].copy(); v[3] = math.log(v[3])
        for a, b, t0, d in s.moves:
            if t <= t0: break
            k = ez(t, t0, d); p, q = s.shots[a].copy(), s.shots[b].copy(); p[3], q[3] = math.log(p[3]), math.log(q[3]); v = p + (q - p) * k
        v[3] = math.exp(v[3]); return v
    @property
    def NF(s): return int(round(s.end * FPS))


def basis(v): a, e = math.radians(v[4]), math.radians(v[5]); d = np.array([math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)]); r = np.array([-math.sin(a), math.cos(a), 0]); return v[:3] + d * (v[3] * 16 / 9 / 2 / math.tan(math.radians(FOV / 2))), d, r, np.cross(d, r)
def project(P, v): P = np.atleast_2d(np.asarray(P, float)); o, d, r, u = basis(v); q = P - o; z = -(q @ d); f = H_ / 2 / math.tan(math.radians(FOV / 2)); return np.stack([W_ / 2 + f * (q @ r) / z, H_ / 2 - f * (q @ u) / z], -1)


def load(name):
    """Clip module + its timeline (real speech lengths once the narration exists)."""
    sys.path.insert(0, ROOT + '/clips'); m = importlib.import_module(name); f = f'{ROOT}/work/{name}/speech.json'; J = json.load(open(f)) if os.path.exists(f) else {}; tl = TL(J.get('dur'), J.get('cut')); m.timeline(tl); m.E = tl.E; m.TLX = tl; return m, tl


def subs(tl):
    """Subtitle pieces: '|' in a line marks where the caption changes."""
    out = []
    for i, (x, at, d) in enumerate(tl.lines): c = tl.cuts(i) + [at + d + .3]; out += [[q.strip(), c[k], c[k + 1]] for k, q in enumerate(x.split('|')) if i not in tl.mute]
    for a, b in zip(out, out[1:]): a[2] = min(a[2], b[1] - .03)
    return out


def fit(tl, name, pts, m=38, cy=None):
    """Re-centre a wide shot so the listed points fill the frame width with margin m (and sit around height cy)."""
    v = tl.shots[name]; _, _, r, u = basis(v)
    for _ in range(40):
        q = project(pts, v); a, b = q[:, 0].min(), q[:, 0].max(); v[3] *= (b - a) / (W_ - 2 * m); v[:3] += r * ((a + b) / 2 - W_ / 2) * v[3] / W_ * .9
        if cy: v[:3] -= u * ((q[:, 1].min() + q[:, 1].max()) / 2 - cy) * v[3] / W_ * .9


def when(tl, a):
    """'fall+1.6' or 'fall-.2' or '12.5' -> seconds."""
    m = re.match(r'^([A-Za-z_]\w*)([+-].*)?$', a); return tl.E[m[1]] + float(m[2] or 0) if m else float(a)


# ------------------------------------------------------------------ short forms for clips 41 on
NOW = [0.]; CUR = [None]; _tc = {}
def T_(a):
    """Seconds of 'event+.4' (or a number)."""
    if not isinstance(a, str): return a
    k = (id(CUR[0]), a)
    if k not in _tc: _tc[k] = when(CUR[0], a)
    return _tc[k]
def Z(a, d=.6): return ez(NOW[0], T_(a), d)                                       # smooth 0..1 that starts at event a
def ZI(a, d=1.): return ei(NOW[0], T_(a), d)                                       # the same, slow start and hard end (falling)
def POP(a, d=.4): return pop(NOW[0], T_(a), d)
def IO(a, b, i=.34, o=.26): return inout(NOW[0], T_(a), T_(b), i, o)
def ON(a, b=1e9): return T_(a) <= NOW[0] < T_(b)
def FD(a, b=1e9, i=.25, o=.2): return fade(NOW[0], T_(a), T_(b), i, o)
def HK(d=1.): return NOW[0] < T_('rew') + d                                        # still in the opening scene
_ld = load
def load(name):
    m, tl = _ld(name); CUR[0] = tl
    for k in ('pose', 'overlay'):
        f = getattr(m, k, None)
        if f and not hasattr(f, 'clock'):
            def g(a, f=f, k=k): NOW[0] = a if k == 'pose' else a.t; return f(a)
            g.clock = 1; setattr(m, k, g)
    return m, tl


def shots(s, box, B=None, C=None, D=None, top=(), az=34, el=21, cy=1080, m=34, w=30):
    """A = whole block (fitted), B C D = (y, z, width[, azimuth, elevation]) front views."""
    YL, YH, W, ZB = box; s.shot('A', (-W / 2, 0, ZB / 3), w, az, el)
    for n, q in zip('BCD', (B, C, D)):
        if q: s.shot(n, (0, q[0], q[1]), q[2], *(q[3:] if len(q) > 3 else (13, 8)))
    fit(s, 'A', [(x, y, z) for x in (0, -W) for y in (YL, YH) for z in (0, ZB)] + list(top), m, cy)
def hook(s, text, title, wait=0., **ev):
    """Opening line over the finished scene; the event rew is the moment the story starts."""
    t = max(s.say(text, .5), wait); s.head('', title, 0, t + .2); s.ev(rew=t + .2, **{k: s.cut(j, d) for k, (j, d) in ev.items()}); return t
def beat(s, t, eye, title, text, cam=None, d_=1.15, gap_=.5, hold_=0., **ev):
    """One step of the story: (camera move to cam,) heading, spoken line, events name=(caption piece, offset). Returns the time it is over."""
    gap_ = .2 if cam and len(s.heads) == 1 else gap_; s.heads[-1][3] = min(s.heads[-1][3], t + gap_ - .15)
    if cam: c = s.move(cam, t + gap_, d_); a = c - .1; h = c - .35
    else: a = t + gap_ + .05; h = t + gap_ - .05
    if title: s.head(eye, title, h)
    else: s.heads[-1][3] = 1e9
    t = s.say(text, a); s.ev(**{k: s.cut(j, o) for k, (j, o) in ev.items()}); return t + hold_
def close(s, t, text, title, cam='A', tail=1.7):
    """Last line over the whole block, then the logo."""
    s.heads[-1][3] = t + .45; c = s.move(cam, t + .5, 1.2) if cam else t + .7; s.ev(end=c - .9); s.head('', title, c - .3); t = s.say(text, c - .25, False); s.end = t + tail
def pops(s, names, f=620, g=-30): [s.sound('pop', s.E[k], f, g) for k in names.split()]
def wave(z, a=.16, f=.6, ph=1.): return lambda y: z + a * np.sin(np.asarray(y, float) * f + ph)

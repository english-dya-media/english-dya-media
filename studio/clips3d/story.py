"""Quiz stories for Instagram (GeoWorks), two a day: one about the Short (sN, 12:30), one about the 3D clip (cN, 18:00). Texts: stories.txt; times of the spoken lines: lines.json (mklines.py).
python story.py KEY...                      -> stories/KEY.mp4      (KEY = c3, s12, ... or a range like c3-12)
python story.py KEY... still OUT.jpg S t... -> pictures side by side at scale S, nothing is encoded. r+1.2 counts from the moment of the answer, e-.3 from the end.
python story.py KEY... voice                -> only the voice, checked by speech recognition
Text stays between y = 245 and y = 1710: above and below it the app shows its own bars."""
import os, sys, glob, json, math, re, subprocess
import numpy as np, cv2, cairocffi as cairo, soundfile as sf
R = '/home/claude/v3/'; W, H, FPS, SR = 1080, 1920, 30, 48000; NAVY, OR = (.086, .196, .310), (.894, .341, .180)
TOPC, BOTC = np.array([240., 228, 208]), np.array([233., 241, 245]); BG = (TOPC + (BOTC - TOPC) * np.linspace(0, 1, H)[:, None])[:, None, :]; SKY = np.broadcast_to((BG + .5).astype(np.uint8), (H, W, 3)).copy()
c01 = lambda v: min(1., max(0., v)); mix = lambda a, b, k: a + (b - a) * k
def ez(t, a, d): u = c01((t - a) / d); return u * u * u * (u * (u * 6 - 15) + 10)
Y0, Y1, DY, SH1, SH2 = 386, 440, 50, 1180, 1330                                  # the 3D film, DY lower than in the clip, fades in between Y0 and Y1 (its own title ends above that); top of the white sheet while asking, and with the answer
ROW, TOP1, TOP2 = 126, 1326, 1426                                                # step between the answers, centre of the first one, centre of the right one at the end
SND = dict(q.split('=') for q in 'lightest=lˈITəst loess=lˈOəs geogrid=ʤˈiOɡɹˌɪd geogrids=ʤˈiOɡɹˌɪdz geotextile=ʤˌiOtˈɛkstˌIl geomembrane=ʤˌiOmˈɛmbɹˌAn geosynthetics=ʤˌiOsɪnθˈɛTɪks geofoam=ʤˈiOfˌOm kilonewton=kˈɪlənˌutᵊn kilonewtons=kˈɪlənˌutᵊnz kilopascal=kˈɪləpæskˌæl kilopascals=kˈɪləpæskˌælz megapascals=mˈɛɡəpæskˌælz sandcastle=sˈændkˌæsᵊl atterberg=ˈæTəɹbˌɜɹɡ terzaghi=tɛɹtsˈɑɡi mohr=mˈɔɹ darcy=dˈɑɹsi janssen=jˈɑnsən skempton=skˈɛmptən preconsolidation=pɹˌikənsˌɑlədˈAʃən overconsolidated=ˌOvəɹkənsˈɑlədˌATᵻd tieback=tˈIbˌæk tiebacks=tˈIbˌæks micropile=mˈIkɹOpˌIl micropiles=mˈIkɹOpˌIlz subgrade=sˈʌbɡɹˌAd subbase=sˈʌbbˌAs vajont=vɑjˈɔnt malpasset=mˌælpəsˈA fidenae=fɪdˈini'.split())      # words the voice does not know, with their sounds
UNIT = [(r'ms\b', 'milliseconds'), (r'mm/s', 'millimeters per second'), (r'ml\b', 'milliliters'), (r'kN/m³', 'kilonewtons per cubic meter'), (r'kN/m²', 'kilonewtons per square meter'), (r'kN/m\b', 'kilonewtons per meter'), (r'kPa', 'kilopascals'), (r'MPa', 'megapascals'), (r'kN', 'kilonewtons'), (r'm/s', 'meters per second'), (r'km/h', 'kilometers per hour'), (r'mm', 'millimeters'), (r'cm', 'centimeters'), (r'km', 'kilometers'), (r'm²', 'square meters'), (r'm³', 'cubic meters'), (r'm\b', 'meters'), (r'Hz', 'hertz'), (r'kg', 'kilos'), (r't\b', 'tons'), (r'g\b', 'grams'), (r's\b', 'seconds')]
def spoken(t):
    for a, b in UNIT: t = re.sub(r'(?<=\d) ?' + a, ' ' + b, t)
    t = re.sub(r'\b1 (kilonewton|kilopascal|megapascal|meter|millimeter|centimeter|kilometer|kilo|ton|second)s\b', r'1 \1', t); return t.replace('%', ' percent').replace('°', ' degrees').replace('×', ' times ').replace('  ', ' ')


def book():
    """stories.txt: KEY | question line 1 / line 2 | answer ; *right answer ; answer | why | part of the film | options"""
    B = {}
    for ln in open(R + 'stories.txt', encoding='utf-8'):
        if ln[:1] in '#\n' or '|' not in ln: continue
        p = [x.strip() for x in ln.split('|')]; a = [x.strip() for x in p[2].split(';')]; k = [i for i, x in enumerate(a) if x[0] == '*']; assert len(k) == 1 and len(p) >= 5 and p[1].count(' / ') == 1 and p[0] not in B, ln
        o = dict(x.strip().split('=', 1) for x in p[5].split(';')) if len(p) > 5 and p[5] else {}; B[p[0]] = dict(q=[x.strip() for x in p[1].split(' / ')], a=[x.lstrip('*').strip() for x in a], k=k[0], w=p[3], seg=p[4], o=o)
    return B
Q = book()
def parts(key, s):
    """'3-4' = from the start of spoken line 3 to the end of line 4, 3.5 = the middle of line 3; '14.2s-16s' = seconds; '22.2s*2' or '5.9*2' = the picture at that moment, held for 2 s."""
    L = json.load(open(R + 'lines.json'))[key]; O = []
    def at(x, end):
        if x.endswith('s'): return float(x[:-1])
        v = float(x); i = int(v); f = v - i; return L[i][0] + (L[i][1] - L[i][0]) * f if '.' in x else (L[i][1] + .25 if end else L[i][0] - .1)
    for p in s.replace(' ', '').split(','):
        if '*' in p: a, h = p.split('*'); O.append((at(a, True), at(a, True), float(h)))
        else: a, *b = p.split('-'); O.append((at(a, False), at(b[0] if b else a, True)))
    return O


def voice(key):
    """q.wav and w.wav, checked by speech recognition; needed once per story."""
    d = f'{R}work/story/{key}'; os.makedirs(d, exist_ok=True); s = Q[key]; txt = dict(q=' '.join(s['q']), w=s['w']); say = {k: SND[k.lower()] for k in re.findall(r'[A-Za-z]+', spoken(txt['q'] + ' ' + txt['w'])) if k.lower() in SND}; f = d + '/speech.json'; who = 'am_michael' if key[0] == 'c' else 'af_heart'
    if os.path.exists(f) and (J := json.load(open(f)))['txt'] == txt and J['say'] == say and J['who'] == who: return J
    global KO
    if 'KO' not in globals():
        os.chdir(R + 'voices'); import warnings; warnings.filterwarnings('ignore'); import sherpa_onnx as so; from kokoro_onnx import Kokoro; from misaki import en; w = 'sherpa-onnx-whisper-turbo/turbo-'
        KO = Kokoro('kokoro-v1.0.onnx', 'voices-v1.0.bin'), en.G2P(trf=False, british=False, fallback=None), so.OfflineRecognizer.from_whisper(encoder=w + 'encoder.int8.onnx', decoder=w + 'decoder.int8.onnx', tokens=w + 'tokens.txt', language='en', task='transcribe', num_threads=2); os.chdir(R)
    sys.path.append('/home/claude/english-dya-media/studio/lib'); import textmatch; nm = lambda x: ''.join(textmatch.norm(x)); k, g2p, rec = KO; sr = 24000; dur = {}
    for part, t in txt.items():
        x = t = spoken(t)
        for a, b in say.items(): x = re.sub(rf'\b{a}\b', f'[{a}](/{b}/)', x)
        ph = g2p(x)[0]
        if '❓' in ph: print('NO SOUND', key, part, t, ph, flush=True)
        x = k.create(ph, voice=who, speed=1.1 if key[0] == 'c' else 1.05, is_phonemes=True, trim=False)[0]; e = np.sqrt(np.convolve(x ** 2, np.ones(480) / 480, 'same')); q = np.where(e > .012 * np.abs(x).max())[0]; y = x[max(0, q[0] - 720):min(len(x), q[-1] + 2160)].copy(); y[:288] *= np.linspace(0, 1, 288); y[-1200:] *= np.linspace(1, 0, 1200); sf.write(f'{d}/{part}.wav', y, sr); dur[part] = round(len(y) / sr, 3)
        st = rec.create_stream(); st.accept_waveform(sr, y); rec.decode_stream(st); h = st.result.text.strip()
        if nm(h) != nm(t): print('CHECK', key, part, 'WROTE:', t, '| HEARD:', h, flush=True)
    J = dict(txt=txt, dur=dur, say=say, who=who); json.dump(J, open(f, 'w')); return J


CSS = """*{margin:0;box-sizing:border-box}body{background:transparent;font-family:P;color:#16324f;width:1080px}.s{position:absolute;left:0;width:1080px;height:300px;display:flex;align-items:center;justify-content:center}
.eye{font-weight:600;font-size:32px;letter-spacing:3px;color:#fff;background:#e4572e;border-radius:40px;padding:7px 26px 5px}.q{font-weight:700;letter-spacing:-1.6px;line-height:1.14;text-align:center;white-space:nowrap}.q b{font-weight:700;color:#e4572e}
.r{width:900px;height:108px;border-radius:30px;background:#e9eff4;display:flex;align-items:center;padding:0 26px 0 24px;font-weight:600;font-size:46px;white-space:nowrap}.r i{font-style:normal;width:64px;height:64px;border-radius:50%;background:#16324f;color:#fff;font-weight:700;font-size:36px;display:flex;align-items:center;justify-content:center;margin-right:28px;padding-top:2px;flex:none}
.r.ok{background:#239a62;color:#fff}.r.ok i{background:#fff;color:#239a62}.r.ok svg{margin-left:auto;flex:none}.w{font-weight:500;font-size:43px;line-height:1.36;text-align:center;width:920px;text-wrap:balance}.m{font-weight:600;font-size:34px;color:#5f7386;display:flex;align-items:center;gap:14px}.n{font-weight:700;font-size:58px;letter-spacing:-1px}"""
def sprites(key):
    s = Q[key]; P = lambda w: glob.glob(f'{R}font/*poppins/package/files/poppins-latin-{w}-normal.woff2')[0]; d = f'{R}work/story/{key}'; os.makedirs(d, exist_ok=True); face = ''.join(f'@font-face{{font-family:P;font-weight:{w};src:url({P(w)})}}' for w in (500, 600, 700)); L = max(len(x) for x in s['q']); fs = float(s['o'].get('fs', min(75, int(1560 / L)))); chip = s['o'].get('chip', 'TRUE OR FALSE?' if len(s['a']) == 2 else 'QUICK QUIZ'); h2 = s['o'].get('h', 'True or false?' if len(s['a']) == 2 else s['q'][1])
    tick = '<svg width=52 height=52 viewBox="0 0 52 52"><path d="M8 28 L21 40 L45 13" fill=none stroke=#fff stroke-width=9 stroke-linecap=round stroke-linejoin=round /></svg>'; play = '<svg width=30 height=30 viewBox="0 0 30 30"><circle cx=15 cy=15 r=15 fill=#e4572e /><path d="M12 9 L22 15 L12 21Z" fill=#fff /></svg>'; af = lambda x: '' if len(x) < 29 else f' style="font-size:{int(46 * 29 / len(x))}px"'
    I = [('eye', f'<div class=eye>{chip}</div>'), ('q', f'<div class=q style="font-size:{fs}px">{s["q"][0]}<br><b>{s["q"][1]}</b></div>'), ('q2', f'<div class=q style="font-size:{min(54, int(1500 / len(h2)))}px"><b>{h2}</b></div>'), ('w', f'<div class=w>{s["w"]}</div>'), ('m', f'<div class=m>{play}Full {"clip" if key[0] == "c" else "video"}: today on our page</div>'), ('ok', f'<div class="r ok"{af(s["a"][s["k"]])}><i>{"ABC"[s["k"]]}</i>{s["a"][s["k"]]}{tick}</div>')]
    I += [(f'a{i}', f'<div class=r{af(x)}><i>{"ABC"[i]}</i>{x}</div>') for i, x in enumerate(s['a'])] + [(f'n{i}', f'<div class=n>{i}</div>') for i in range(1, 5)]; html = f'<!doctype html><meta charset=utf-8><style>{face}{CSS}</style>' + ''.join(f'<div class=s style="top:{i * 300}px">{h}</div>' for i, (_, h) in enumerate(I))
    if not (os.path.exists(d + '/sp.png') and os.path.exists(d + '/sp.html') and open(d + '/sp.html').read() == html):
        open(d + '/sp.html', 'w').write(html); subprocess.run(['google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu', '--disable-background-networking', '--disable-component-update', '--no-first-run', '--hide-scrollbars', '--allow-file-access-from-files', f'--user-data-dir={d}/chrome', '--default-background-color=00000000', f'--window-size=1080,{300 * len(I)}', '--virtual-time-budget=4000', f'--screenshot={d}/sp.png', d + '/sp.html'], check=True, capture_output=True); subprocess.run(['rm', '-rf', d + '/chrome'])
    a = cv2.imread(d + '/sp.png', -1); o = {}
    for i, (k, _) in enumerate(I): r = a[i * 300:i * 300 + 300]; ys, xs = np.where(r[..., 3] > 2); o[k] = r[ys.min():ys.max() + 1, xs.min():xs.max() + 1].copy()
    if o['q'].shape[1] > 1000 or o['q2'].shape[1] > 1000: print('WIDE', key, o['q'].shape, o['q2'].shape, flush=True)
    if o['w'].shape[0] > 176: print('LONG', key, o['w'].shape, s['w'], flush=True)
    if max(o[f'a{i}'].shape[1] for i in range(len(s['a']))) > 902: print('ANSWER', key, flush=True)
    g = cv2.imread(R + 'brand/top.png', -1); k = 72 / g.shape[0]; g = g.astype(np.float32); g[..., :3] *= g[..., 3:] / 255; g = cv2.resize(g, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); g[..., :3] /= np.maximum(g[..., 3:] / 255, 1e-3); o['logo'] = np.clip(g + .5, 0, 255).astype(np.uint8); return o


def put(img, o, cx, cy, a=1., s=1.):
    if a <= .01 or s <= .02: return
    if abs(s - 1) > .004: o = cv2.resize(o, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR)
    h, w = o.shape[:2]; x, y = int(round(cx - w / 2)), int(round(cy - h / 2)); x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 > x0 and y1 > y0: o = o[y0 - y:y1 - y, x0 - x:x1 - x]; al = o[..., 3:].astype(np.float32) * (a / 255); r = img[y0:y1, x0:x1]; r[:] = (r * (1 - al) + o[..., :3] * al + .5).astype(np.uint8)
def sheet():
    """White sheet with round upper corners and a soft shadow above it: the upper 160 px as a picture with alpha, the rest is plain white."""
    a = np.zeros((160 * 4, W), np.uint8); cv2.rectangle(a, (0, 80 + 60), (W, 640), 255, -1); cv2.rectangle(a, (60, 80), (W - 60, 640), 255, -1); [cv2.circle(a, (x, 140), 60, 255, -1, cv2.LINE_AA) for x in (60, W - 61)]; b = cv2.GaussianBlur(a, (0, 0), 22).astype(np.float32) / 255 * .22; f = a.astype(np.float32) / 255; al = f + b * (1 - f); c = (f[..., None] * 255 + (b * (1 - f))[..., None] * np.array([79., 50, 22])) / np.maximum(al, 1e-4)[..., None]; return np.dstack([c, al * 255]).clip(0, 255).astype(np.uint8)[:160]
def ground():
    """Soil layers at the foot of the sheet, as in the logo; no information here, the reply bar of the app may cover it."""
    h = 176; S = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, h); c = cairo.Context(S); c.set_source_rgb(1, 1, 1); c.paint(); rng = np.random.default_rng(4); X = np.linspace(-10, W + 10, 80); hexa = lambda q: tuple(int(q[i:i + 2], 16) / 255 for i in (0, 2, 4)); wave = lambda y, a, f, p: y + a * np.sin(X * f + p) + a * .4 * np.sin(X * f * 2.3 + p * 2)
    L = [(wave(14, 5, .0066, 0), 'b9774a'), (wave(66, 8, .0052, 1.4), 'e9c777'), (wave(118, 7, .0060, 3.1), '8d9aa8')]
    for q, (y, col) in enumerate(L):
        c.move_to(-10, h + 10); [c.line_to(a, b) for a, b in zip(X, y)]; c.line_to(W + 10, h + 10); c.close_path(); c.set_source_rgb(*hexa(col)); c.fill()
        for _ in range((46, 60, 22)[q]):
            x = rng.uniform(0, W); y0 = np.interp(x, X, y) + 12; y1 = np.interp(x, X, L[q + 1][0]) - 8 if q < 2 else h - 6; yy = rng.uniform(y0, max(y0 + 1, y1)); r = (rng.uniform(2, 5), rng.uniform(1.2, 2.2), rng.uniform(3, 7))[q]; c.save(); c.translate(x, yy); c.rotate(rng.uniform(-.4, .4)); c.scale(1.5, 1); c.arc(0, 0, r, 0, 7); c.restore(); c.set_source_rgba(*hexa(('8f5733', 'c79f4c', '6f7d8c')[q]), .75); c.fill()
    S.flush(); return np.frombuffer(S.get_data(), np.uint8).reshape(h, W, 4)[..., :3].copy()
GROUND = ground()
def ring(img, x, y, k, a, s):
    """Timer: k = share of the time that is left."""
    S = cairo.ImageSurface(cairo.FORMAT_ARGB32, 180, 180); c = cairo.Context(S); c.translate(90, 90); c.scale(s, s)
    for r, q in ((74, .05), (71, .07), (68, .09)): c.arc(0, 4, r, 0, 7); c.set_source_rgba(*NAVY, q); c.fill()
    c.arc(0, 0, 66, 0, 7); c.set_source_rgb(1, 1, 1); c.fill(); c.set_line_width(11); c.arc(0, 0, 55, 0, 7); c.set_source_rgb(.87, .91, .94); c.stroke(); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if k > .002: c.arc(0, 0, 55, -math.pi / 2, -math.pi / 2 + 2 * math.pi * k); c.set_source_rgb(*OR); c.stroke()
    S.flush(); b = np.frombuffer(S.get_data(), np.uint8).reshape(180, 180, 4).astype(np.float32); x0, y0 = int(x - 90), int(y - 90); r = img[y0:y0 + 180, x0:x0 + 180]; r[:] = (r * (1 - b[..., 3:] / 255 * a) + b[..., :3] * a + .5).astype(np.uint8)
_co = {}
def corner(r):
    if r not in _co: g = (np.arange(r * 4) + .5) / 4; d = np.hypot(r - g[:, None], r - g[None]); _co[r] = cv2.resize((d <= r).astype(np.float32), (r, r), interpolation=cv2.INTER_AREA)[..., None]
    return _co[r]
def rbox(img, x, y, w, h, r, src):
    """Round-cornered box: src = a colour or a picture of w x h."""
    m = corner(r); P = src if isinstance(src, np.ndarray) else None; keep = [(img[a:a + r, b:b + r].copy(), a, b, f) for a, b, f in ((y, x, (1, 1)), (y, x + w - r, (1, -1)), (y + h - r, x, (-1, 1)), (y + h - r, x + w - r, (-1, -1)))]; img[y:y + h, x:x + w] = src
    for o, a, b, f in keep: q = m[::f[0], ::f[1]]; t = img[a:a + r, b:b + r]; t[:] = (o * (1 - q) + t * q + .5).astype(np.uint8)
def rows(a):
    """Rows of a Short's picture between which something is drawn (large shapes, not the grain of the soil)."""
    y = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY); dark = (np.abs(cv2.Sobel(y, cv2.CV_32F, 1, 0, ksize=3))[440:600, 60:820] > 330).sum(1); lo = 478     # a third line of the headline, if there is one, ends above lo
    if dark[42:80].max() > 8:
        e = [i for i in range(60, 130) if dark[i:i + 7].max() < 3]
        if e: lo = 440 + e[0] + 6
    g = cv2.GaussianBlur(y, (0, 0), 5).astype(np.float32); d = np.abs(cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=3))[:, 24:-24]; q = np.where((d > 26).sum(1) >= 4)[0]; q = q[(q > lo + 8) & (q < 1660)]
    if not len(q): return lo, 1460
    a, b = max(lo, q.min() - 56), min(1700, q.max() + 64); c = (a + b) / 2; h = max(640, min(1060, b - a)); a = int(max(lo, min(c - h / 2, 1700 - h))); return a, int(a + h)


def reach(I):
    """Rows of a Short that the answer needs: from the highest to the lowest thing drawn in these pictures."""
    A, B = [], []
    for a in I: g = cv2.GaussianBlur(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), (0, 0), 4).astype(np.float32); d = np.abs(cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=3))[:, 24:-24]; q = np.where((d > 34).sum(1) >= 5)[0]; q = q[(q > 486) & (q < 1840)]; A += [q.min()] if len(q) else []; B += [q.max()] if len(q) else []
    if not A: return 474, 1460
    a, b = max(474, min(A) - 34), min(1866, max(B) + 34)
    if b - a < 986: a = max(474, min(a, b - 986)) if b > 1460 else 474; return int(a), int(a + 986)
    return int(a), int(min(b, a + 1300))


class Story:
    def __init__(s, key, dry=False):
        s.key, s.q, s.kind = key, Q[key], key[0]; n = int(key[1:]); D = voice(key)['dur']; s.sp = sprites(key); s.sh = sheet(); s.tq = .3; s.tc = round(max(3.3, s.tq + D['q'] + .7), 2); s.tr = s.tc + 4.; s.tw = s.tr + .45; s.end = round(s.tw + D['w'] + 1.7, 2); s.na = len(s.q['a']); s.t1 = TOP1 + ROW * (3 - s.na) / 2
        s.film = glob.glob(f'{R}out/{n:02d}_*.mp4')[0] if s.kind == 'c' else (glob.glob(f'/home/claude/geo40/logo/short{n}.mp4') + glob.glob(f'/home/claude/english-dya-media/studio/episodes/{n:02d}_*/build/final.mp4'))[0]
        s.cap = cv2.VideoCapture(s.film); s.nf = int(s.cap.get(7)); s.at = -1; s.last = None; s.dy = int(s.q['o'].get('dy', DY)); s.model() if s.kind == 'c' else s.shot()
        S = parts(key, s.q['seg']); need = s.end - s.tr; hold = sum(q[2] for q in S if len(q) > 2); s.v = min(1.35, max(.7, sum(q[1] - q[0] for q in S if len(q) == 2) / max(.5, need - hold))); s.parts, t = [], 0.
        for a, b, *h in S: d = h[0] if h else (b - a) / s.v; s.parts.append((t, a, b, d)); t += d
        s.cover = round(t - need, 1); s.old = {}
    def model(s):
        """3D clip: the film's first picture (model without words), smaller, between question and sheet."""
        a = s.frame_of_film(0).astype(np.float32); D = a - BG; g = np.linspace(0, 1, W)[None, :, None]; eL, eR = (cv2.blur(np.median(D[:, q], 1).astype(np.float32)[:, None], (1, 41)).reshape(H, 1, 3) for q in (slice(0, 14), slice(W - 14, W))); D -= eL * (1 - g) + eR * g; D[:135] = 0
        m = np.abs(cv2.GaussianBlur(D, (0, 0), 2)).max(2) > 26; ys = np.where(m.sum(1) > 14)[0]; xs = np.where(m.sum(0) > 14)[0]; top, bot = ys.min(), ys.max(); k = float(s.q['o'].get('zoom', min(1., max(.62, 780 / (bot - top))))); y = float(s.q['o'].get('top', 616))
        M = np.array([[k, 0, W / 2 - k * (xs.min() + xs.max()) / 2], [0, k, y - k * top]], np.float32); s.box = (int(top), int(bot), round(float(k), 2)); s.pic = np.clip(BG + cv2.warpAffine(D.astype(np.float32), M, (W, H), flags=cv2.INTER_AREA) + .5, 0, 255).astype(np.uint8)
    def shot(s):
        """Short: a picture from the film (o p = second, default the first one), rows a to b (o rows), in a card."""
        o = s.q['o']; s.pic = s.frame_of_film(float(o.get('p', 0))).copy(); a, b = map(int, o['rows'].split('-')) if 'rows' in o else rows(s.pic); k = min(940 / W, 540 / (b - a)); s.r1 = (a, b, int(W * k) // 2 * 2, int((b - a) * k) // 2 * 2, 884)
        a, b = map(int, o['rows2'].split('-')) if 'rows2' in o else reach([s.frame_of_film(t).copy() for t in sorted(p[0] + (p[1] - p[0]) * f for p in parts(s.key, s.q['seg']) for f in ((.15, .4, .6, .8, .98) if len(p) == 2 else (0,)))]); k = min(944 / W, 860 / (b - a)); s.r2 = (a, b, int(W * k) // 2 * 2, int((b - a) * k) // 2 * 2, 860); s.box = s.r1[:2] + s.r2[:2]
    def frame_of_film(s, t):
        f = min(s.nf - 1, int(round(t * FPS)))
        if s.last is None or f < s.at: s.cap.set(cv2.CAP_PROP_POS_FRAMES, f); s.at = f - 1
        while s.at < f:
            ok, a = s.cap.read(); s.at += 1
            if not ok: break
            s.last = a
        return s.last
    def play(s, r):
        """The film r seconds after the answer. Several parts melt into each other in .3 s."""
        i = max(j for j, q in enumerate(s.parts) if q[0] <= r + 1e-6); t0, a, b, d = s.parts[i]
        if i and i not in s.old: s.old[i] = s.frame_of_film(s.parts[i - 1][2]).copy()
        x = s.frame_of_film(min(b, a + (r - t0) * s.v)); k = c01((r - t0) / .3)
        return cv2.addWeighted(s.old[i], 1 - k, x, k, 0) if i and k < 1 else x
    def frame(s, t):
        r = t - s.tr; k = ez(t, s.tr + .05, .55); top = mix(SH1, SH2, k); img = SKY.copy(); g = ez(t, s.tr + .1, .45); y1 = int(top) + 90; z = 1 + .05 * (1 - math.exp(-t / 7)); A = None
        if s.kind == 'c':
            if g < 1: M = np.array([[z, 0, 540 * (1 - z)], [0, z, 850 * (1 - z)]], np.float32); A = cv2.warpAffine(s.pic, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)[Y0:y1]
            if g > 0: B = s.play(max(0., r))[Y0 - s.dy:y1 - s.dy]; A = B if A is None else cv2.addWeighted(A, 1 - g, B, g, 0)
            img[Y1:y1] = A[Y1 - Y0:]; u = np.linspace(0, 1, Y1 - Y0)[:, None, None]; u = u * u * (3 - 2 * u); img[Y0:Y1] = (img[Y0:Y1] * (1 - u) + A[:Y1 - Y0] * u + .5).astype(np.uint8)
        else:
            a, b, w, h, cy = (mix(p, q, k) for p, q in zip(s.r1, s.r2)); w, h = int(round(w / 2)) * 2, int(round(h / 2)) * 2; x, y = 540 - w // 2, int(round(cy - h / 2)); z = 1 + (z - 1) * (1 - g); fx = w / W * z; fy = h / (b - a) * z; M = np.array([[fx, 0, w / 2 * (1 - z)], [0, fy, h / 2 - fy * (a + b) / 2]], np.float32); view = lambda p: cv2.warpAffine(p, M, (w, h), flags=cv2.INTER_AREA if fx > .8 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) if z > 1.0005 or 0 < k < 1 else cv2.resize(p[int(a):int(b)], (w, h), interpolation=cv2.INTER_AREA)
            if g < 1: A = view(s.pic)
            if g > 0: B = view(s.play(max(0., r))); A = B if A is None else cv2.addWeighted(A, 1 - g, B, g, 0)
            q = (x, y, w, h)
            if getattr(s, 'shq', None) != q: m = np.zeros((H // 8, W // 8), np.uint8); cv2.rectangle(m, (x // 8, y // 8 + 1), ((x + w) // 8, (y + h) // 8 + 2), 255, -1); m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 3.2), (W, H), interpolation=cv2.INTER_LINEAR); s.shq = q; s.shp = cv2.merge([cv2.LUT(m, (np.arange(256) * c * .20).astype(np.uint8)) for c in (.67, .78, .85)])
            img = cv2.subtract(img, s.shp); rbox(img, x - 10, y - 10, w + 20, h + 20, 42, 255); rbox(img, x, y, w, h, 32, A)
        e = ez(t, s.tr, .3); put(img, s.sp['logo'], 540, 276); put(img, s.sp['eye'], 540, 357, 1 - e); put(img, s.sp['q'], 540, 492 - 40 * e, 1 - e); put(img, s.sp['q2'], 540, 366 + 40 * (1 - ez(t, s.tr + .15, .35)), ez(t, s.tr + .15, .35))
        y = int(round(top)); put(img, s.sh, 540, y); img[y + 80:] = 255; img[-GROUND.shape[0]:] = GROUND
        for i in range(s.na):                                                    # the answers stand there from the first picture on; each one nods when the question has been asked
            if i != s.q['k']: put(img, s.sp[f'a{i}'], 540, s.t1 + ROW * i + 60 * k, 1 - ez(t, s.tr, .3), 1 + .035 * s.nod(t, i) - .06 * k)
        i = s.q['k']; yy = mix(s.t1 + ROW * i, TOP2, k); e = ez(t, s.tr, .22); put(img, s.sp[f'a{i}'], 540, yy, 1 - e, 1 + .035 * s.nod(t, i)); put(img, s.sp['ok'], 540, yy, e, 1 + .045 * math.sin(math.pi * c01(r / .4)))
        if t < s.tr + .3: left = c01((s.tr - t) / 4.); q = 1 - ez(t, s.tr, .25); ring(img, 540, y - 4, left, q, max(.05, q)); put(img, s.sp[f'n{max(1, min(4, math.ceil(left * 4 - 1e-6)))}'], 540, y - 2, q, 1 + .16 * (left < 1) * math.exp(-9 * ((t - s.tc) % 1)))
        o = s.sp['w']; q = ez(t, s.tr + .35, .4); y = TOP2 + 80 + o.shape[0] / 2; put(img, o, 540, y + 24 * (1 - q), q); put(img, s.sp['m'], 540, y + o.shape[0] / 2 + 54, ez(t, s.end - 2.6, .35)); return img
    def nod(s, t, i): return math.sin(math.pi * c01((t - s.tc + .75 - .22 * i) / .3))


def sound(s):
    """Voice, light music that ducks under it, a tick every second, three notes with the answer. Same recipe as mixer.py."""
    import librosa; d = f'{R}work/story/{s.key}/'; n = int(s.key[1:]) + (2 if s.kind == 's' else 0); N = int(SR * s.end); T = np.arange(N) / SR; db = lambda v: 10 ** (v / 20); hz = lambda m: 440 * 2 ** ((m - 69) / 12); mu, fx, v = np.zeros((N + SR * 3, 2)), np.zeros((N, 2)), np.zeros(N)
    def filt(x, lo=None, hi=None):
        X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); g = np.ones_like(f)
        if hi: g /= np.sqrt(1 + (f / hi) ** 6)
        if lo: g *= (f / lo) ** 3 / np.sqrt(1 + (f / lo) ** 6)
        return np.fft.irfft(X * g, len(x))
    def add(b, x, t, g=1., pan=0.): i = max(0, int(t * SR)); x = x[:max(0, len(b) - i)]; b[i:i + len(x), 0] += x * g * np.cos((pan + 1) * np.pi / 4) * 1.414; b[i:i + len(x), 1] += x * g * np.sin((pan + 1) * np.pi / 4) * 1.414
    def tone(f, d, h, a=.004, dec=None, rel=.06, det=0.): t = np.arange(int(SR * d)) / SR; x = sum(g * np.sin(2 * np.pi * f * (k + 1) * (1 + det) * t) for k, g in enumerate(h) if f * (k + 1) < 12000); return x * np.minimum(1, t / a) * np.minimum(1, (d - t) / rel) * (np.exp(-t / dec) if dec else 1)
    for k, t in (('q', s.tq), ('w', s.tw)): x, sr = sf.read(f'{d}{k}.wav'); x = librosa.resample(x, orig_sr=sr, target_sr=SR); a = int(t * SR); x = x[:N - a]; v[a:a + len(x)] += x
    sf.write(d + 'v_raw.wav', v / np.abs(v).max() * .8, SR); subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', d + 'v_raw.wav', '-af', 'highpass=f=75,equalizer=f=220:t=q:w=1:g=-1.5,equalizer=f=3300:t=q:w=1.1:g=2.5,equalizer=f=9500:t=q:w=1:g=1.5,acompressor=threshold=-21dB:ratio=2.6:attack=6:release=110:makeup=2.5,alimiter=limit=.9', d + 'v_fx.wav'], check=True)
    v, _ = sf.read(d + 'v_fx.wav'); v = np.pad(v[:N], (0, max(0, N - len(v)))); on = np.abs(v) > .02; v *= db(-17.) / np.sqrt((v[on] ** 2).mean()); env = np.clip(np.sqrt(np.maximum(0, filt(v ** 2, None, 5))) / db(-22), 0, 1); tr = (0, -3, 2, -5, 4)[n % 5]; beat = .5; bar = 4 * beat; o = (s.tr % bar) - bar
    for b in range(int(np.ceil((s.end - o) / bar)) + 1):                         # the bars are laid so that one starts exactly with the answer
        root, ch = ((48, (60, 64, 67, 74)), (43, (59, 62, 67, 74)), (45, (60, 64, 69, 76)), (41, (60, 65, 69, 72)))[(b - round((s.tr - o) / bar)) % 4]; t0 = o + b * bar
        for m in ch:
            for e in (-.002, .002): add(mu, tone(hz(m - 12 + tr), bar + 1., [1 / (q + 1) ** 2 for q in range(6)], a=.7, rel=1., det=e), max(0, t0 - .1), .030, -.7 if e < 0 else .7)
        for q in (0, 2.5):
            if t0 + q * beat >= 0: add(mu, tone(hz(root + tr), 1.2, [1, .30, .08], a=.012, dec=.60), t0 + q * beat, .13)
        for i, p in enumerate((0, 2, 1, 3, 2, 3, 1, 2)):
            tt = t0 + i * beat / 2
            if tt >= 0: x = tone(hz(ch[p] + 12 + tr), 1., [1, .0, .22, .0, .05], a=.002, dec=.17); add(mu, x, tt, .070 * (1.2 if i % 4 == 0 else .85), -.35 if i % 2 else .35); add(mu, x, tt + beat * .75, .020, .7 if i % 2 else -.7)
    mu = mu[:N]; mu *= db(-26.) / np.sqrt((mu ** 2).mean()); mu *= (1 - .52 * env)[:, None] * (np.clip(T / .35, 0, 1) * np.clip((s.end - T) / 1.1, 0, 1))[:, None]
    for i in range(4): u = np.arange(int(SR * .09)) / SR; add(fx, np.sin(2 * np.pi * (1250 if i < 3 else 1560) * u) * np.minimum(1, u / .001) * np.exp(-u / .013), s.tc + i, db(-20))
    for i in range(s.na): u = np.arange(int(SR * .11)) / SR; add(fx, np.sin(2 * np.pi * (560 * u + 500 * u * u)) * np.minimum(1, u / .003) * np.exp(-u / .028), s.tc - .75 + .22 * i, db(-27))
    for i, m in enumerate((72, 79, 84)): add(fx, tone(hz(m + tr), 1.3, [1, .28, .12, .05], a=.002, dec=.30), s.tr + .075 * i, db(-19))
    y = v[:, None] + mu + fx * (1 - .25 * env)[:, None]; sf.write(d + 'mix_raw.wav', np.clip(y, -1, 1), SR, subtype='PCM_24'); subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', d + 'mix_raw.wav', '-af', 'loudnorm=I=-15:TP=-1.5:LRA=9', '-ar', '48000', d + 'mix.wav'], check=True); [os.remove(d + q) for q in ('v_raw.wav', 'v_fx.wav', 'mix_raw.wav')]; return d + 'mix.wav'


def film(key):
    s = Story(key); w = sound(s); NF = int(s.end * FPS); out = f'{R}stories/{key}.mp4'; tmp = f'{R}work/story/{key}/part.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', w, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'faster', '-crf', '18', '-maxrate', '10M', '-bufsize', '15M', '-flags', '+cgop', '-g', '60', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-vf', 'scale=out_color_matrix=bt709', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-ar', '48000', '-shortest', '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
    for f in range(NF): p.stdin.write(cv2.cvtColor(s.frame(f / FPS), cv2.COLOR_BGR2RGB).tobytes())
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, out); os.remove(w); print('STORY', key, 'answer at', round(s.tr, 2), 'length', s.end, 'film x', round(s.v, 2), 'spare', s.cover, 'rows', s.box, os.path.getsize(out) // 1000, 'kB', flush=True)
def keys(a):
    O = []
    for x in a: m = re.match(r'([cs])(\d+)-(\d+)$', x); O += [f'{m[1]}{i}' for i in range(int(m[2]), int(m[3]) + 1)] if m else [x]
    return [x for x in O if x in Q or print('NOT WRITTEN', x)]
if __name__ == '__main__':
    a = sys.argv[1:]
    if a[-1] == 'voice': [voice(x) for x in keys(a[:-1])]; print('voice ok')
    elif 'still' in a:
        i = a.index('still'); I = []; f = float(a[i + 2]); T = a[i + 3:]
        for x in keys(a[:i]):
            s = Story(x); v = [s.frame(s.tr + float(t[1:] or 0) if t[0] == 'r' else s.end + float(t[1:]) if t[0] == 'e' else float(t)) for t in T]; v = [cv2.resize(q, None, fx=f, fy=f, interpolation=cv2.INTER_AREA) for q in v]; cv2.putText(v[0], x, (6, 26), 0, .8, (0, 0, 255), 2); I += v
            if s.cover < -1.2 or s.v in (.7, 1.35): print('PART', x, 'speed', round(s.v, 2), 'spare', s.cover, 'needs', round(s.end - s.tr, 1), 's', flush=True)
        c = int(os.environ.get('COLS', len(T))); I += [np.full_like(I[0], 255)] * (-len(I) % c); cv2.imwrite(a[i + 1], np.vstack([np.hstack(I[j:j + c]) for j in range(0, len(I), c)]), [1, 88])
    else: [film(x) for x in keys(a)]

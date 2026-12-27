"""python story.py NN...                      -> stories/NN.mp4 : quiz story for Instagram about 3D clip NN (question, timer, right answer with the moving part of the film)
python story.py NN still OUT.jpg S t1 t2...  -> single pictures side by side at scale S, nothing is encoded. A time like r+1.2 counts from the moment of the answer.
Text stays between y = 245 and y = 1640: above and below it the app shows its own bars."""
import os, sys, glob, json, math, re, subprocess
import numpy as np, cv2, cairocffi as cairo, soundfile as sf
R = '/home/claude/v3/'; W, H, FPS, SR = 1080, 1920, 30, 48000; sys.path.insert(0, R)
from quiz import Q, SAY
NAVY, OR, GR = (.086, .196, .310), (.894, .341, .180), (.137, .604, .384); BG = (np.array([240., 228, 208]) + (np.array([233., 241, 245]) - np.array([240., 228, 208])) * np.linspace(0, 1, H)[:, None])[:, None, :]; SKY = np.broadcast_to((BG + .5).astype(np.uint8), (H, W, 3)).copy()
c01 = lambda v: min(1., max(0., v)); ez = lambda t, a, d: (lambda u: u * u * u * (u * (u * 6 - 15) + 10))(c01((t - a) / d)); mix = lambda a, b, k: a + (b - a) * k
Y0, Y1, DY, SH1, SH2 = 386, 440, 50, 1180, 1330                                  # the film, DY lower than in the clip, fades in between Y0 and Y1 (its own title ends above that); top of the white sheet while asking, and with the answer
ROW, TOP1, TOP2 = 126, 1326, 1426                                                # step between the answers, centre of the first one, centre of the right one at the end


def voice(n):
    """q.wav and w.wav, checked by speech recognition; needed once per story."""
    d = f'{R}work/story/{n:02d}'; os.makedirs(d, exist_ok=True); s = Q[n]; txt = dict(q=' '.join(s['q']), w=s['w']); say = {k: v for k, v in {**SAY, **s.get('say', {})}.items() if k in txt['q'] + txt['w']}; f = d + '/speech.json'
    if os.path.exists(f) and (J := json.load(open(f)))['txt'] == txt and J.get('say', {}) == say: return J
    global KO
    if 'KO' not in globals():
        os.chdir(R + 'voices'); import warnings; warnings.filterwarnings('ignore'); import sherpa_onnx as so; from kokoro_onnx import Kokoro; from misaki import en; w = 'sherpa-onnx-whisper-turbo/turbo-'
        KO = Kokoro('kokoro-v1.0.onnx', 'voices-v1.0.bin'), en.G2P(trf=False, british=False, fallback=None), so.OfflineRecognizer.from_whisper(encoder=w + 'encoder.int8.onnx', decoder=w + 'decoder.int8.onnx', tokens=w + 'tokens.txt', language='en', task='transcribe', num_threads=2); os.chdir(R)
    sys.path.append('/home/claude/english-dya-media/studio/lib'); import textmatch; nm = lambda x: ''.join(textmatch.norm(x)); k, g2p, rec = KO; sr = 24000; dur = {}
    for key, t in txt.items():
        x = t
        for a, b in say.items(): x = x.replace(a, b)
        ph = g2p(x)[0]; print(*['NO SOUND FOR A WORD IN', n, key, t, ph] if '❓' in ph else '', end='\n' if '❓' in ph else '', flush=True); x = k.create(ph, voice='am_michael', speed=1.1, is_phonemes=True, trim=False)[0]; e = np.sqrt(np.convolve(x ** 2, np.ones(480) / 480, 'same')); q = np.where(e > .012 * np.abs(x).max())[0]; y = x[max(0, q[0] - 720):min(len(x), q[-1] + 2160)].copy(); y[:288] *= np.linspace(0, 1, 288); y[-1200:] *= np.linspace(1, 0, 1200); sf.write(f'{d}/{key}.wav', y, sr); dur[key] = round(len(y) / sr, 3)
        st = rec.create_stream(); st.accept_waveform(sr, y); rec.decode_stream(st); h = st.result.text.strip()
        if nm(h) != nm(t): print('CHECK', n, key, 'WROTE:', t, '| HEARD:', h, flush=True)
    J = dict(txt=txt, dur=dur, say=say); json.dump(J, open(f, 'w')); return J


CSS = """*{margin:0;box-sizing:border-box}body{background:transparent;font-family:P;color:#16324f;width:1080px}.s{position:absolute;left:0;width:1080px;height:300px;display:flex;align-items:center;justify-content:center}
.eye{font-weight:600;font-size:32px;letter-spacing:3px;color:#fff;background:#e4572e;border-radius:40px;padding:7px 26px 5px}.eye.g{background:#239a62}.q{font-weight:700;letter-spacing:-1.6px;line-height:1.14;text-align:center;white-space:nowrap}.q b{font-weight:700;color:#e4572e}
.r{width:900px;height:108px;border-radius:30px;background:#e9eff4;display:flex;align-items:center;padding:0 26px 0 24px;font-weight:600;font-size:46px;white-space:nowrap}.r i{font-style:normal;width:64px;height:64px;border-radius:50%;background:#16324f;color:#fff;font-weight:700;font-size:36px;display:flex;align-items:center;justify-content:center;margin-right:28px;padding-top:2px}
.r.ok{background:#239a62;color:#fff}.r.ok i{background:#fff;color:#239a62}.r.ok svg{margin-left:auto}.w{font-weight:500;font-size:43px;line-height:1.36;text-align:center;width:900px;text-wrap:balance}.m{font-weight:600;font-size:34px;color:#5f7386;display:flex;align-items:center;gap:14px}.n{font-weight:700;font-size:58px;letter-spacing:-1px}"""
def sprites(n):
    s = Q[n]; P = lambda w: glob.glob(f'{R}font/*poppins/package/files/poppins-latin-{w}-normal.woff2')[0]; d = f'{R}work/story/{n:02d}'; os.makedirs(d, exist_ok=True); face = ''.join(f'@font-face{{font-family:P;font-weight:{w};src:url({P(w)})}}' for w in (500, 600, 700)); L = max(len(x) for x in s['q']); fs = s.get('fs', min(75, int(1560 / L)))
    tick = '<svg width=52 height=52 viewBox="0 0 52 52"><path d="M8 28 L21 40 L45 13" fill=none stroke=#fff stroke-width=9 stroke-linecap=round stroke-linejoin=round /></svg>'; play = '<svg width=30 height=30 viewBox="0 0 30 30"><circle cx=15 cy=15 r=15 fill=#e4572e /><path d="M12 9 L22 15 L12 21Z" fill=#fff /></svg>'
    I = [('eye', '<div class=eye>QUICK QUIZ</div>'), ('q', f'<div class=q style="font-size:{fs}px">{s["q"][0]}<br><b>{s["q"][1]}</b></div>'), ('q2', f'<div class=q style="font-size:{min(54, int(1500 / len(s["q"][1])))}px"><b>{s["q"][1]}</b></div>'), ('w', f'<div class=w>{s["w"]}</div>'), ('m', f'<div class=m>{play}Full clip: today on our page</div>'), ('ok', f'<div class="r ok"><i>{"ABC"[s["k"]]}</i>{s["a"][s["k"]]}{tick}</div>')]
    I += [(f'a{i}', f'<div class=r><i>{"ABC"[i]}</i>{x}</div>') for i, x in enumerate(s['a'])] + [(f'n{i}', f'<div class=n>{i}</div>') for i in range(1, 6)]
    open(d + '/sp.html', 'w').write(f'<!doctype html><meta charset=utf-8><style>{face}{CSS}</style>' + ''.join(f'<div class=s style="top:{i * 300}px">{h}</div>' for i, (_, h) in enumerate(I)))
    subprocess.run(['google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu', '--disable-background-networking', '--disable-component-update', '--no-first-run', '--hide-scrollbars', '--allow-file-access-from-files', '--default-background-color=00000000', f'--window-size=1080,{300 * len(I)}', '--virtual-time-budget=4000', f'--screenshot={d}/sp.png', d + '/sp.html'], check=True, capture_output=True)
    a = cv2.imread(d + '/sp.png', -1); o = {}
    for i, (k, _) in enumerate(I): r = a[i * 300:i * 300 + 300]; ys, xs = np.where(r[..., 3] > 2); o[k] = r[ys.min():ys.max() + 1, xs.min():xs.max() + 1].copy()
    if o['q'].shape[1] > 990: print('WIDE', n, o['q'].shape)
    if o['w'].shape[0] > 176: print('LONG', n, o['w'].shape)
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


class Story:
    def __init__(s, n):
        s.n, s.q = n, Q[n]; J = voice(n); D = J['dur']; s.sp = sprites(n); s.sh = sheet(); s.tq = .3; s.tc = round(max(3.3, s.tq + D['q'] + .7), 2); s.tr = s.tc + 4.; s.tw = s.tr + .45; s.end = round(s.tw + D['w'] + 1.7, 2); s.film = glob.glob(f'{R}out/{n:02d}_*.mp4')[0]; s.cap = cv2.VideoCapture(s.film); s.at = -1; s.last = None
        s.pic = s.model(); S = s.q['seg']; S = [S] if isinstance(S[0], (int, float)) else S; hold = sum(q[2] for q in S if len(q) > 2); s.v = min(1.3, max(.72, sum(b - a for a, b, *h in S if not h) / (s.end - s.tr - hold))); s.parts, t = [], 0.
        for a, b, *h in S: d = h[0] if h else (b - a) / s.v; s.parts.append((t, a, b, d)); t += d
        s.old = {}
    def model(s):
        """The film's first picture (model without words), smaller, between question and sheet."""
        ok, a = s.cap.read(); s.at = 0; a = a.astype(np.float32); D = a - BG; g = np.linspace(0, 1, W)[None, :, None]; eL, eR = (cv2.blur(np.median(D[:, q], 1).astype(np.float32)[:, None], (1, 41)).reshape(H, 1, 3) for q in (slice(0, 14), slice(W - 14, W))); D -= eL * (1 - g) + eR * g; D[:135] = 0
        m = np.abs(cv2.GaussianBlur(D, (0, 0), 2)).max(2) > 26; ys = np.where(m.sum(1) > 14)[0]; xs = np.where(m.sum(0) > 14)[0]; top, bot = ys.min(), ys.max(); k = s.q.get('zoom', min(1., max(.62, 780 / (bot - top)))); y = s.q.get('top', 616)
        M = np.array([[k, 0, W / 2 - k * (xs.min() + xs.max()) / 2], [0, k, y - k * top]], np.float32); s.box = (int(top), int(bot), round(k, 2)); return np.clip(BG + cv2.warpAffine(D.astype(np.float32), M, (W, H), flags=cv2.INTER_AREA) + .5, 0, 255).astype(np.uint8)
    def frame_of_film(s, t):
        f = int(round(t * FPS))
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
        r = t - s.tr; k = ez(t, s.tr + .05, .55); top = mix(SH1, SH2, k); img = SKY.copy(); g = ez(t, s.tr + .1, .45); y1 = int(top) + 90
        z = 1 + .05 * (1 - math.exp(-t / 7)); A = None
        if g < 1: M = np.array([[z, 0, 540 * (1 - z)], [0, z, 850 * (1 - z)]], np.float32); A = cv2.warpAffine(s.pic, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)[Y0:y1]
        if g > 0: B = s.play(max(0., r))[Y0 - DY:y1 - DY]; A = B if A is None else cv2.addWeighted(A, 1 - g, B, g, 0)
        img[Y1:y1] = A[Y1 - Y0:]; u = np.linspace(0, 1, Y1 - Y0)[:, None, None]; u = u * u * (3 - 2 * u); img[Y0:Y1] = (img[Y0:Y1] * (1 - u) + A[:Y1 - Y0] * u + .5).astype(np.uint8)
        e = ez(t, s.tr, .3); put(img, s.sp['logo'], 540, 276); put(img, s.sp['eye'], 540, 357, 1 - e); put(img, s.sp['q'], 540, 492 - 40 * e, 1 - e); put(img, s.sp['q2'], 540, 366 + 40 * (1 - ez(t, s.tr + .15, .35)), ez(t, s.tr + .15, .35))
        y = int(round(top)); put(img, s.sh, 540, y); img[y + 80:] = 255; img[-GROUND.shape[0]:] = GROUND
        for i in range(3):                                                       # the answers stand there from the first picture on; each one nods when the question has been asked
            if i != s.q['k']: put(img, s.sp[f'a{i}'], 540, TOP1 + ROW * i + 60 * k, 1 - ez(t, s.tr, .3), 1 + .035 * s.nod(t, i) - .06 * k)
        i = s.q['k']; yy = mix(TOP1 + ROW * i, TOP2, k); e = ez(t, s.tr, .22); put(img, s.sp[f'a{i}'], 540, yy, 1 - e, 1 + .035 * s.nod(t, i)); put(img, s.sp['ok'], 540, yy, e, 1 + .045 * math.sin(math.pi * c01(r / .4)))
        if t < s.tr + .3: left = c01((s.tr - t) / 4.); q = 1 - ez(t, s.tr, .25); ring(img, 540, y - 4, left, q, max(.05, q)); put(img, s.sp[f'n{max(1, min(4, math.ceil(left * 4 - 1e-6)))}'], 540, y - 2, q, 1 + .16 * (left < 1) * math.exp(-9 * ((t - s.tc) % 1)))
        o = s.sp['w']; q = ez(t, s.tr + .35, .4); y = TOP2 + 80 + o.shape[0] / 2; put(img, o, 540, y + 24 * (1 - q), q); put(img, s.sp['m'], 540, y + o.shape[0] / 2 + 54, ez(t, s.end - 2.6, .35)); return img
    def nod(s, t, i): return math.sin(math.pi * c01((t - s.tc + .75 - .22 * i) / .3))


def sound(s):
    """Voice, light music that ducks under it, a tick every second, two notes with the answer. Same recipe as mixer.py."""
    import librosa; d = f'{R}work/story/{s.n:02d}/'; N = int(SR * s.end); rng = np.random.default_rng(s.n); T = np.arange(N) / SR; db = lambda v: 10 ** (v / 20); hz = lambda m: 440 * 2 ** ((m - 69) / 12); mu, fx, v = np.zeros((N + SR * 3, 2)), np.zeros((N, 2)), np.zeros(N)
    def filt(x, lo=None, hi=None):
        X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); g = np.ones_like(f)
        if hi: g /= np.sqrt(1 + (f / hi) ** 6)
        if lo: g *= (f / lo) ** 3 / np.sqrt(1 + (f / lo) ** 6)
        return np.fft.irfft(X * g, len(x))
    def add(b, x, t, g=1., pan=0.): i = max(0, int(t * SR)); x = x[:max(0, len(b) - i)]; b[i:i + len(x), 0] += x * g * np.cos((pan + 1) * np.pi / 4) * 1.414; b[i:i + len(x), 1] += x * g * np.sin((pan + 1) * np.pi / 4) * 1.414
    def tone(f, d, h, a=.004, dec=None, rel=.06, det=0.): t = np.arange(int(SR * d)) / SR; x = sum(g * np.sin(2 * np.pi * f * (k + 1) * (1 + det) * t) for k, g in enumerate(h) if f * (k + 1) < 12000); return x * np.minimum(1, t / a) * np.minimum(1, (d - t) / rel) * (np.exp(-t / dec) if dec else 1)
    for k, t in (('q', s.tq), ('w', s.tw)): x, sr = sf.read(f'{d}{k}.wav'); x = librosa.resample(x, orig_sr=sr, target_sr=SR); a = int(t * SR); x = x[:N - a]; v[a:a + len(x)] += x
    sf.write(d + 'v_raw.wav', v / np.abs(v).max() * .8, SR); subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', d + 'v_raw.wav', '-af', 'highpass=f=75,equalizer=f=220:t=q:w=1:g=-1.5,equalizer=f=3300:t=q:w=1.1:g=2.5,equalizer=f=9500:t=q:w=1:g=1.5,acompressor=threshold=-21dB:ratio=2.6:attack=6:release=110:makeup=2.5,alimiter=limit=.9', d + 'v_fx.wav'], check=True)
    v, _ = sf.read(d + 'v_fx.wav'); v = np.pad(v[:N], (0, max(0, N - len(v)))); on = np.abs(v) > .02; v *= db(-17.) / np.sqrt((v[on] ** 2).mean()); env = np.clip(np.sqrt(np.maximum(0, filt(v ** 2, None, 5))) / db(-22), 0, 1); tr = (0, -3, 2, -5, 4)[s.n % 5]; beat = .5; bar = 4 * beat; o = (s.tr % bar) - bar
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
    for i in range(3): u = np.arange(int(SR * .11)) / SR; add(fx, np.sin(2 * np.pi * (560 * u + 500 * u * u)) * np.minimum(1, u / .003) * np.exp(-u / .028), s.tc - .75 + .22 * i, db(-27))
    for i, m in enumerate((72, 79, 84)): add(fx, tone(hz(m + tr), 1.3, [1, .28, .12, .05], a=.002, dec=.30), s.tr + .075 * i, db(-19))
    y = v[:, None] + mu + fx * (1 - .25 * env)[:, None]; sf.write(d + 'mix_raw.wav', np.clip(y, -1, 1), SR, subtype='PCM_24'); subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', d + 'mix_raw.wav', '-af', 'loudnorm=I=-15:TP=-1.5:LRA=9', '-ar', '48000', d + 'mix.wav'], check=True); return d + 'mix.wav'


def film(n):
    s = Story(n); w = sound(s); NF = int(s.end * FPS); out = f'{R}stories/{n:02d}.mp4'; tmp = f'{R}work/story/{n:02d}/part.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', w, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'faster', '-crf', '18', '-maxrate', '10M', '-bufsize', '15M', '-flags', '+cgop', '-g', '60', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-vf', 'scale=out_color_matrix=bt709', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-ar', '48000', '-shortest', '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
    for f in range(NF): p.stdin.write(cv2.cvtColor(s.frame(f / FPS), cv2.COLOR_BGR2RGB).tobytes())
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, out); print('STORY', n, 'answer at', round(s.tr, 2), 'length', s.end, 'film x', round(s.v, 2), 'model', s.box, os.path.getsize(out) // 1000, 'kB', flush=True)
if __name__ == '__main__':
    a = sys.argv[1:]
    if 'still' in a:
        i = a.index('still'); I = []
        for n in map(int, a[:i]): s = Story(n); print(n, 'answer', round(s.tr, 2), 'end', s.end, 'x', round(s.v, 2), s.box); I.append(np.hstack([cv2.resize(s.frame(s.tr + float(t[1:] or 0) if t[0] == 'r' else float(t)), None, fx=float(a[i + 2]), fy=float(a[i + 2]), interpolation=cv2.INTER_AREA) for t in a[i + 3:]]))
        cv2.imwrite(a[i + 1], np.vstack(I), [1, 90])
    else:
        for n in map(int, a): film(n)

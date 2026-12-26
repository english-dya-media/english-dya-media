"""python voice.py CLIP...   Narration line by line, trimmed, checked by speech recognition."""
import os, sys; os.environ['SIDE'] = '2d'; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.chdir(HERE + '/voices'); sys.path.insert(0, '.')
import warnings; warnings.filterwarnings('ignore')
import numpy as np, soundfile as sf, json, re, importlib, sherpa_onnx as so
from kokoro_onnx import Kokoro; from misaki import en
import base; k = Kokoro('kokoro-v1.0.onnx', 'voices-v1.0.bin'); g2p = en.G2P(trf=False, british=False, fallback=None); SR = 24000; w = 'sherpa-onnx-whisper-turbo/turbo-'; rec = so.OfflineRecognizer.from_whisper(encoder=w + 'encoder.int8.onnx', decoder=w + 'decoder.int8.onnx', tokens=w + 'tokens.txt', language='en', task='transcribe', num_threads=2)
sys.path.append('/home/claude/english-dya-media/studio/lib'); import textmatch; nm = lambda s: [''.join(textmatch.norm(s))]
for n in sys.argv[1:]:
    d = f'{HERE}/work/{n}'; os.makedirs(d + '/v', exist_ok=True); sys.path.insert(0, HERE + '/clips'); m = importlib.import_module(n); tl = base.TL(); m.timeline(tl); D = []; CU = []
    for i, (t, _, _) in enumerate(tl.lines):
        pc = [len(q.strip()) + 2 for q in t.split('|')]; t = t.replace('|', ' ').replace('  ', ' '); t = re.sub(r'<[^>]+>', '', t); sp = getattr(m, 'SAY', {}); s = t
        for a, b in sp.items(): s = s.replace(a, b)
        x = k.create(g2p(s)[0], voice='am_michael', speed=1.13, is_phonemes=True, trim=False)[0]; e = np.sqrt(np.convolve(x ** 2, np.ones(480) / 480, 'same')); q = np.where(e > .012 * np.abs(x).max())[0]; a, b = max(0, q[0] - int(.03 * SR)), min(len(x), q[-1] + int(.09 * SR)); y = x[a:b].copy(); f = int(.012 * SR); y[:f] *= np.linspace(0, 1, f); y[-int(.05 * SR):] *= np.linspace(1, 0, int(.05 * SR)); sf.write(f'{d}/v/{i:02d}.wav', y, SR); D.append(round(len(y) / SR, 3)); h_ = SR // 200; E_ = np.sqrt(np.convolve(y ** 2, np.ones(4 * h_) / 4 / h_, 'same'))[::h_]; low = E_ < .07 * E_.max(); runs = []; k0 = None
        for j, q in enumerate(list(low) + [False]):
            if q and k0 is None: k0 = j
            if not q and k0 is not None: runs.append((k0 / 200, j / 200)); k0 = None
        cu = []
        for j in range(1, len(pc)):
            p = D[-1] * sum(pc[:j]) / sum(pc); c_ = [(b_ - a_ - .22 * abs((a_ + b_) / 2 - p), b_) for a_, b_ in runs if b_ - a_ > .04 and abs((a_ + b_) / 2 - p) < .6 and b_ > (cu[-1] if cu else 0) + .25 and b_ < D[-1] - .2]; cu.append(round(max(c_)[1] - .05 if c_ else p, 3))
        CU.append(cu)
        st = rec.create_stream(); st.accept_waveform(SR, x); rec.decode_stream(st); h = st.result.text.strip()
        if nm(h) != nm(t): print('CHECK', n, i, 'WROTE:', t, '| HEARD:', h, flush=True)
    json.dump(dict(dur=D, cut=CU), open(d + '/speech.json', 'w')); tl = base.TL(D, CU); m.timeline(tl); print('VOICE', n, 'speech', round(sum(D), 1), 'film', round(tl.end, 1), 's', flush=True)

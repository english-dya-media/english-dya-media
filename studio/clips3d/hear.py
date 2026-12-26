import os, sys, re, warnings; warnings.filterwarnings('ignore'); os.environ['SIDE'] = '2d'
from base import *
import soundfile as sf, sherpa_onnx as so
m, tl = load(sys.argv[1]); w = ROOT + '/voices/sherpa-onnx-whisper-turbo/turbo-'; rec = so.OfflineRecognizer.from_whisper(encoder=w + 'encoder.int8.onnx', decoder=w + 'decoder.int8.onnx', tokens=w + 'tokens.txt', language='en', task='transcribe', num_threads=2); x, sr = sf.read(f'/tmp/a16_{sys.argv[1]}.wav', dtype='float32'); sys.path.append('/home/claude/english-dya-media/studio/lib'); import textmatch; nm = lambda s: [''.join(textmatch.norm(s))]; bad = 0
for i, (t, at, d) in enumerate(tl.lines):
    s = rec.create_stream(); s.accept_waveform(sr, x[int(max(0, at - .15) * sr):int((at + d + .15) * sr)]); rec.decode_stream(s); a, b = nm(s.result.text), nm(t.replace('|', ' '))
    if a != b: bad += 1; print('  HEARD', ' '.join(a), '| WROTE', ' '.join(b))
print('HEARD lines', len(tl.lines), 'different', bad)

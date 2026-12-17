#!/usr/bin/env python3
"""Speech recognition used as a stand-in for listening: prints {spec: text} as JSON.
A spec is a wav path, or path@start+duration (seconds) for a slice. Clips must be under 28 s."""
import sys, os, json, soundfile as sf, sherpa_onnx
CACHE = os.environ.get('GEOWORKS_CACHE', os.path.expanduser('~/.cache/geoworks'))
d = f'{CACHE}/sherpa-onnx-whisper-base.en/'
rec = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d + 'base.en-encoder.onnx', decoder=d + 'base.en-decoder.onnx', tokens=d + 'base.en-tokens.txt', num_threads=2, language='en', task='transcribe')
out = {}
for spec in sys.argv[1:]:
    path, _, win = spec.partition('@')
    x, sr = sf.read(path, dtype='float32')
    if x.ndim > 1: x = x.mean(axis=1)
    if win:
        a, b = win.split('+'); i = max(0, int(float(a) * sr)); x = x[i:i + int(float(b) * sr)]
    assert len(x) / sr < 28, f'{spec}: longer than 28 s'
    s = rec.create_stream(); s.accept_waveform(sr, x); rec.decode_stream(s); out[spec] = s.result.text.strip()
print(json.dumps(out))

#!/usr/bin/env python3
"""Render, mix and verify an episode (after lib/voice.py and lib/timeline.py).
usage: python3 lib/finish.py episodes/NN_slug
makes build/final.mp4 and build/final_sheet.jpg (frames taken from the finished file while each line is spoken),
prints a report and exits 1 if any check fails. Look at final_sheet.jpg before publishing."""
import sys, os, json, re, subprocess, threading, glob
sys.path.insert(0, os.path.dirname(__file__)); from textmatch import match
ep = sys.argv[1].rstrip('/'); B = f'{ep}/build'; HERE = os.path.dirname(os.path.abspath(__file__))
def run(cmd, **k):
    r = subprocess.run(cmd, capture_output=True, text=True, **k)
    if r.returncode: sys.exit(f'FAILED: {" ".join(cmd[:4])} ...\n{r.stderr[-900:]}')
    return r
info = json.loads(run(['node', 'episode.js', 'frames'], cwd=ep).stdout)
if not info['warped']: sys.exit('no build/warp.json: run lib/timeline.py first')
warp = json.load(open(f'{B}/warp.json')); meta = json.load(open(f'{B}/clips/meta.json'))['lines']; fr = info['frames']; n = info['scenes']
# 1. render: one encoded file per scene, two workers
groups, load, errs = [[], []], [0, 0], []
for i in sorted(range(n), key=lambda i: fr[i] - fr[i + 1]):
    g = load.index(min(load)); groups[g].append(i); load[g] += fr[i + 1] - fr[i]
def work(g):
    for i in g:
        r = subprocess.run(['node', 'episode.js', 'scene', str(i), f'build/scene{i}.mp4'], cwd=ep, capture_output=True, text=True)
        if r.returncode: errs.append(f'scene {i}: {r.stderr[-500:]}')
ths = [threading.Thread(target=work, args=(g,)) for g in groups]; [t.start() for t in ths]; [t.join() for t in ths]
if errs: sys.exit('FAILED render:\n' + '\n'.join(errs))
open(f'{B}/list.txt', 'w').write(''.join(f"file 'scene{i}.mp4'\n" for i in range(n)))
run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{B}/list.txt', '-c', 'copy', f'{B}/video.mp4'])
# 2. narration: gentle compression, level to about -15.5 LUFS, limiter
PRE = 'aresample=48000:resampler=soxr,highpass=f=70,acompressor=threshold=-24dB:ratio=3:attack=4:release=80:knee=4:makeup=1'
def loud(path, af=''):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-vn', '-af', af + ('' if not af else ',') + 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True)
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r.stderr)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r.stderr)[-1])
gain = round(-15.5 - loud(f'{B}/narration_raw.wav', PRE)[0], 2)
run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{B}/narration_raw.wav', '-af', f'{PRE},volume={gain}dB,alimiter=limit=0.84:attack=3:release=60:level=false', '-ar', '48000', '-ac', '1', '-c:a', 'pcm_s16le', f'{B}/narration.wav'])
# 3. add the sound without touching the picture
run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{B}/video.mp4', '-i', f'{B}/narration.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2', '-movflags', '+faststart', f'{B}/final.part.mp4'])
os.replace(f'{B}/final.part.mp4', f'{B}/final.mp4'); F = f'{B}/final.mp4'
# 4. verify the finished file
fails = []
pr = run(['ffprobe', '-v', 'error', '-count_frames', '-show_entries', 'stream=codec_type,codec_name,width,height,nb_read_frames,duration', '-of', 'json', F]).stdout
st = {s['codec_type']: s for s in json.loads(pr)['streams']}
v, a = st['video'], st['audio']
if int(v['nb_read_frames']) != info['total']: fails.append(f"frames {v['nb_read_frames']} != {info['total']}")
if (v['width'], v['height']) != (1080, 1920): fails.append('size is not 1080x1920')
if abs(float(a['duration']) - float(v['duration'])) > 0.08: fails.append(f"audio {a['duration']} s vs video {v['duration']} s")
dur = float(v['duration'])
if dur > 59.5: fails.append(f'{dur:.1f} s is too long for a Short (keep it under 60 s)')
I, P = loud(F)
if not (-17.0 <= I <= -14.3): fails.append(f'loudness {I} LUFS outside -17..-14.3')
if P > -1.0: fails.append(f'peak {P} dBFS above -1')
run(['ffmpeg', '-y', '-loglevel', 'error', '-i', F, '-vn', '-ac', '1', '-ar', '16000', f'{B}/final_audio.wav'])
cues = warp['cues']; specs = {k: f"{B}/final_audio.wav@{max(0, cues[k] - 0.08):.2f}+{meta[k]['dur'] + 0.3:.2f}" for k in cues}
res = json.loads(run([sys.executable, f'{HERE}/asr.py', *specs.values()]).stdout.strip().splitlines()[-1])
for k in cues:
    m = match(meta[k]['text'], res[specs[k]])
    if m < 0.85: fails.append(f"{k} at {cues[k]:.2f} s heard as: {res[specs[k]]!r}")
for f in glob.glob(f'{B}/chk_*.jpg'): os.remove(f)
ks = list(cues)
for j, k in enumerate(ks):
    run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f"{cues[k] + 0.75 * meta[k]['dur']:.2f}", '-i', F, '-frames:v', '1', '-vf', 'scale=360:-1', f'{B}/chk_{j:02d}.jpg'])
cols = min(7, len(ks)); rows = -(-len(ks) // cols)
run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{B}/chk_%02d.jpg', '-vf', f'tile={cols}x{rows}', '-frames:v', '1', '-q:v', '3', f'{B}/final_sheet.jpg'])
for f in glob.glob(f'{B}/chk_*.jpg'): os.remove(f)
os.remove(f'{B}/final_audio.wav')
print(f"final.mp4: {dur:.2f} s, {v['nb_read_frames']} frames, {os.path.getsize(F) / 1e6:.1f} MB, {I} LUFS, peak {P} dBFS, {len(ks)} lines heard in place")
print('sheet: one frame per line, in order ->', f'{B}/final_sheet.jpg')
print('VERIFY OK' if not fails else 'VERIFY FAILED:\n  ' + '\n  '.join(fails)); sys.exit(1 if fails else 0)

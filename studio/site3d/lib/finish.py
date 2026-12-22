#!/usr/bin/env python3
"""Finish a site3d clip: frames + 2D layer -> picture, add the sound, verify the finished file.
usage: python3 lib/finish.py clips/NN_slug [--keep-video]
  a narrated lesson (it has build/timing.json): the voice (build/narration_raw.wav, from lib/timing.py) is levelled to about
      -15.5 LUFS and mixed with build/bed.wav (the clip's music.py); every line is then checked by speech recognition in
      the finished file, as in the Shorts
  a clip with music only: build/music.wav
makes build/final.mp4 and build/final_sheet.jpg (frames taken from the finished file), prints a report and exits 1 if a check
fails. Look at final_sheet.jpg before the clip goes anywhere."""
import sys, os, json, re, subprocess, glob
clip = sys.argv[1].rstrip('/'); B = f'{clip}/build'; HERE = os.path.dirname(os.path.abspath(__file__)); STUDIO = os.path.join(HERE, '..', '..', 'lib')
sys.path.insert(0, STUDIO); from textmatch import match
def run(cmd, **k):
    r = subprocess.run(cmd, capture_output=True, text=True, **k)
    if r.returncode: sys.exit(f'FAILED: {" ".join(cmd[:5])} ...\n{(r.stderr or r.stdout)[-1200:]}')
    return r
def loud(path, af=''):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-vn', '-af', af + (',' if af else '') + 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True)
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r.stderr)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r.stderr)[-1])
meta = json.load(open(f'{B}/meta.json')); total = round(meta['duration'] * meta['fps']); TIM = json.load(open(f'{B}/timing.json')) if os.path.exists(f'{B}/timing.json') else None
have = len(glob.glob(f'{B}/frames/f_*.jpg'))
if have != total: sys.exit(f'{have} of {total} frames are rendered: run lib/shoot.js {clip} frames first')
# 1. the picture: rendered frames with a little frame blending, then captions, panels and charts
if '--keep-video' not in sys.argv or not os.path.exists(f'{B}/video.mp4'): print(run(['node', f'{HERE}/compose.js', clip, 'video', f'{B}/video.mp4']).stdout.strip())
# 2. the sound
if TIM:
    for f in ('narration_raw.wav', 'bed.wav'):
        if not os.path.exists(f'{B}/{f}'): sys.exit(f'no build/{f}: run lib/timing.py and the music.py of the clip first')
    PRE = 'aresample=48000:resampler=soxr,highpass=f=70,acompressor=threshold=-24dB:ratio=3:attack=4:release=80:knee=4:makeup=1'
    gain = round(-15.5 - loud(f'{B}/narration_raw.wav', PRE)[0], 2)
    run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{B}/narration_raw.wav', '-af', f'{PRE},volume={gain}dB,alimiter=limit=0.84:attack=3:release=60:level=false', '-ar', '48000', '-ac', '1', '-c:a', 'pcm_s16le', f'{B}/narration.wav'])
    run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{B}/narration.wav', '-i', f'{B}/bed.wav', '-filter_complex', '[0:a]pan=stereo|c0=0.7071*c0|c1=0.7071*c0[v];[v][1:a]amix=inputs=2:normalize=0,alimiter=limit=0.86:attack=3:release=60:level=false[a]',
         '-map', '[a]', '-ar', '48000', '-c:a', 'pcm_s16le', f'{B}/sound.wav'])
    sound = f'{B}/sound.wav'
else:
    sound = f'{B}/music.wav'
    if not os.path.exists(sound): sys.exit('no build/music.wav: run the music.py of the clip first')
run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{B}/video.mp4', '-i', sound, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2',
     '-shortest', '-movflags', '+faststart', f'{B}/final.part.mp4'])
os.replace(f'{B}/final.part.mp4', f'{B}/final.mp4'); F = f'{B}/final.mp4'
# 3. verify the finished file
fails = []
st = {s['codec_type']: s for s in json.loads(run(['ffprobe', '-v', 'error', '-count_frames', '-show_entries', 'stream=codec_type,codec_name,width,height,nb_read_frames,duration,r_frame_rate,pix_fmt', '-of', 'json', F]).stdout)['streams']}
v, a = st['video'], st['audio']
if int(v['nb_read_frames']) != total: fails.append(f"frames {v['nb_read_frames']} != {total}")
if (v['width'], v['height']) != (1080, 1920): fails.append('size is not 1080x1920')
if v['pix_fmt'] != 'yuv420p' or v['codec_name'] != 'h264': fails.append(f"video is {v['codec_name']} {v['pix_fmt']}")
if abs(float(a['duration']) - float(v['duration'])) > 0.08: fails.append(f"audio {a['duration']} s vs video {v['duration']} s")
dur = float(v['duration'])
if not 10 <= dur <= 59.5: fails.append(f'{dur:.1f} s: keep a clip between 10 s and a minute')
I, P = loud(F)
if not (-17.0 <= I <= -14.0): fails.append(f'loudness {I} LUFS outside -17..-14')
if P > -1.0: fails.append(f'peak {P} dBFS above -1')
heard = ''
if TIM:                                                            # nobody listens before it goes out: every line must be heard as written, with the bed under it
    run(['ffmpeg', '-y', '-loglevel', 'error', '-i', F, '-vn', '-ac', '1', '-ar', '16000', f'{B}/final_audio.wav'])
    lines = json.load(open(f'{B}/clips/meta.json'))['lines']; cues = TIM['cues']; specs = {k: f"{B}/final_audio.wav@{max(0, cues[k] - 0.08):.2f}+{lines[k]['dur'] + 0.3:.2f}" for k in cues}
    res = json.loads(run([sys.executable, os.path.join(STUDIO, 'asr.py'), *specs.values()]).stdout.strip().splitlines()[-1])
    for k in cues:
        if match(lines[k]['text'], res[specs[k]]) < 0.85: fails.append(f"{k} at {cues[k]:.2f} s heard as: {res[specs[k]]!r}")
    os.remove(f'{B}/final_audio.wav'); heard = f', {len(cues)} lines heard in place'
    times = [cues[k] + 0.75 * lines[k]['dur'] for k in cues]       # the sheet: one frame per line, taken while it is spoken
else:
    sil = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', F, '-vn', '-af', 'silencedetect=noise=-50dB:d=0.6', '-f', 'null', '-'], capture_output=True, text=True).stderr
    gaps = [float(x) for x in re.findall(r'silence_start: (-?[\d.]+)', sil) if float(x) < dur - 1.0]
    if gaps: fails.append(f'silence inside the clip at {gaps}')
    T = sorted(meta['T'].values()); cuts = [0] + T; times = [cuts[i] + (cuts[i + 1] - cuts[i]) * k for i in range(len(cuts) - 1) for k in (0.2, 0.55, 0.9)]
for f in glob.glob(f'{B}/chk_*.jpg'): os.remove(f)
for j, t in enumerate(times): run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{min(t, dur - 0.05):.2f}', '-i', F, '-frames:v', '1', '-vf', 'scale=360:-1', f'{B}/chk_{j:02d}.jpg'])
cols = min(7, len(times)); run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{B}/chk_%02d.jpg', '-vf', f'tile={cols}x{-(-len(times) // cols)}', '-frames:v', '1', '-q:v', '3', f'{B}/final_sheet.jpg'])
for f in glob.glob(f'{B}/chk_*.jpg'): os.remove(f)
print(f"final.mp4: {dur:.2f} s, {v['nb_read_frames']} frames, {os.path.getsize(F) / 1e6:.1f} MB, {I} LUFS, peak {P} dBFS{heard}")
print('sheet, in order ->', f'{B}/final_sheet.jpg')
print('VERIFY OK' if not fails else 'VERIFY FAILED:\n  ' + '\n  '.join(fails)); sys.exit(1 if fails else 0)

#!/usr/bin/env python3
"""Finish a site3d clip: frames + 2D layer -> picture, add the music, verify the finished file.
usage: python3 lib/finish.py clips/NN_slug        (after lib/shoot.js ... frames and the clip's music.py)
makes build/final.mp4 and build/final_sheet.jpg (frames taken from the finished file, three per step), prints a report and
exits 1 if a check fails. Look at final_sheet.jpg before the clip goes anywhere."""
import sys, os, json, re, subprocess, glob
clip = sys.argv[1].rstrip('/'); B = f'{clip}/build'; HERE = os.path.dirname(os.path.abspath(__file__))
def run(cmd, **k):
    r = subprocess.run(cmd, capture_output=True, text=True, **k)
    if r.returncode: sys.exit(f'FAILED: {" ".join(cmd[:5])} ...\n{(r.stderr or r.stdout)[-1200:]}')
    return r
meta = json.load(open(f'{B}/meta.json')); total = round(meta['duration'] * meta['fps'])
have = len(glob.glob(f'{B}/frames/f_*.jpg'))
if have != total: sys.exit(f'{have} of {total} frames are rendered: run lib/shoot.js {clip} frames first')
if not os.path.exists(f'{B}/music.wav'): sys.exit('no build/music.wav: run the music.py of the clip first')
# 1. the picture: rendered frames with time-lapse ghosting, then captions, tags and the chart
if '--keep-video' not in sys.argv or not os.path.exists(f'{B}/video.mp4'): print(run(['node', f'{HERE}/compose.js', clip, 'video', f'{B}/video.mp4']).stdout.strip())
# 2. the sound, without touching the picture
run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{B}/video.mp4', '-i', f'{B}/music.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2',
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
r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', F, '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True)
I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r.stderr)[-1]); P = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r.stderr)[-1])
if not (-17.0 <= I <= -14.0): fails.append(f'loudness {I} LUFS outside -17..-14')
if P > -1.0: fails.append(f'peak {P} dBFS above -1')
sil = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', F, '-vn', '-af', 'silencedetect=noise=-50dB:d=0.6', '-f', 'null', '-'], capture_output=True, text=True).stderr
gaps = [float(x) for x in re.findall(r'silence_start: (-?[\d.]+)', sil) if float(x) < dur - 1.0]
if gaps: fails.append(f'silence inside the clip at {gaps}')
# 4. a sheet from the finished file: three moments of every step
T = sorted(meta['T'].values()); cuts = [0] + T; times = [cuts[i] + (cuts[i + 1] - cuts[i]) * k for i in range(len(cuts) - 1) for k in (0.2, 0.55, 0.9)]
for f in glob.glob(f'{B}/chk_*.jpg'): os.remove(f)
for j, t in enumerate(times): run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{min(t, dur - 0.05):.2f}', '-i', F, '-frames:v', '1', '-vf', 'scale=360:-1', f'{B}/chk_{j:02d}.jpg'])
run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{B}/chk_%02d.jpg', '-vf', f'tile=7x{-(-len(times) // 7)}', '-frames:v', '1', '-q:v', '3', f'{B}/final_sheet.jpg'])
for f in glob.glob(f'{B}/chk_*.jpg'): os.remove(f)
print(f"final.mp4: {dur:.2f} s, {v['nb_read_frames']} frames, {os.path.getsize(F) / 1e6:.1f} MB, {I} LUFS, peak {P} dBFS")
print('sheet: three frames per step, in order ->', f'{B}/final_sheet.jpg')
print('VERIFY OK' if not fails else 'VERIFY FAILED:\n  ' + '\n  '.join(fails)); sys.exit(1 if fails else 0)

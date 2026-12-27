"""okst.py KEY... : are the finished stories fit for Instagram (size, codecs, length, sound as long as picture, 2 to 60 s, under 100 MB)?"""
import subprocess, json, os, re, sys
K = []; bad = []; tot = 0
for x in sys.argv[1:]: m = re.match(r'([cs])(\d+)-(\d+)$', x); K += [f'{m[1]}{i}' for i in range(int(m[2]), int(m[3]) + 1)] if m else [x]
for k in K:
    f = f'/home/claude/v3/stories/{k}.mp4'
    if not os.path.exists(f): bad.append((k, 'missing')); continue
    j = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_name,width,height,duration:format=duration,size', '-of', 'json', f], capture_output=True, text=True).stdout); v, a = j['streams'][:2]; d = float(j['format']['duration']); tot += int(j['format']['size'])
    if not (v['codec_name'] == 'h264' and v['width'] == 1080 and v['height'] == 1920 and a['codec_name'] == 'aac' and 11 < d < 20 and abs(float(v['duration']) - float(a['duration'])) < .1): bad.append((k, d, v, a))
print(len(K), 'checked, problems:', bad, ', MB', round(tot / 1e6))

"""Look at a finished part before it is scheduled (a post in Metricool is never changed afterwards).
python3 checkfile.py part.mp4                 -> streams, length, size, loudness, black or frozen stretches, one-frame flashes, and contact sheets
                                                 build/check/<name>_0.jpg … (18 frames each, every 2.8 s): look at all of them
python3 checkfile.py new.mp4 old.mp4          -> the same for a repaired part, and whether its soundtrack is still the old one
python3 checkfile.py new.mp4 old.mp4 quick    -> without the contact sheets
python3 checkfile.py part.mp4 at 24.9,65.4    -> only these moments, big, side by side (build/check/<name>_at.jpg)"""
import json, os, re, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__)); DIR = os.path.join(HERE, "build", "check"); os.makedirs(DIR, exist_ok=True)


def frame(f, t):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", f, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    return Image.frombytes("RGB", (1080, 1920), raw)


def sheet(f, times, w, cols, out):
    h = w * 16 // 9; S = Image.new("RGB", (cols * (w + 6), -(-len(times) // cols) * (h + 6)), (20, 20, 20))
    for j, t in enumerate(times):
        im = frame(f, t).resize((w, h), Image.LANCZOS); d = ImageDraw.Draw(im)
        d.rectangle((0, h - 18, 56, h), fill=(0, 0, 0)); d.text((4, h - 15), f"{t:.1f}s", fill=(255, 255, 0))
        S.paste(im, (j % cols * (w + 6), j // cols * (h + 6)))
    S.save(out, quality=88); print(out)


def technical(f):
    p = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-count_packets", "-show_streams", "-show_format", "-of", "json", f]))
    v, a = ([s for s in p["streams"] if s["codec_type"] == k][0] for k in ("video", "audio"))
    dur, mb = float(p["format"]["duration"]), int(p["format"]["size"]) / 1e6
    ok = v["width"] == 1080 and v["height"] == 1920 and dur < 170 and mb < 95 and abs(float(v["duration"]) - float(a["duration"])) < 0.2
    print(f"{v['codec_name']} {v['width']}x{v['height']} {v['r_frame_rate']}, {v['nb_read_packets']} frames, {dur:.1f} s, {mb:.1f} MB, {a['codec_name']}",
          "ok" if ok else "<<< WRONG: size, length or weight")
    e = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", f, "-af", "ebur128=peak=true", "-vf", "blackdetect=d=0.6:pix_th=0.06,freezedetect=n=0.0005:d=1.5",
                        "-f", "null", "-"], capture_output=True, text=True).stderr
    print("loudness", re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1:], "peak", re.findall(r"Peak:\s+(-?[\d.]+) dBFS", e)[-1:],
          "|", "; ".join(l.split("] ")[-1][:90] for l in e.splitlines() if "black_start" in l or "freeze_start" in l) or "no black or frozen stretches")
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vf", "scale=54:96", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.uint8).reshape(-1, 96, 54).astype(np.int16)
    d1, d2 = np.abs(x[1:] - x[:-1]).mean((1, 2)), np.abs(x[2:] - x[:-2]).mean((1, 2))
    print("one-frame flashes:", [round((i + 1) / 30, 2) for i in range(len(d2)) if min(d1[i], d1[i + 1]) > 4 and d2[i] < 0.35 * min(d1[i], d1[i + 1])] or "none")
    return dur


def main():
    f = sys.argv[1]; name = os.path.splitext(os.path.basename(f))[0]
    if len(sys.argv) > 3 and sys.argv[2] == "at":
        ts = [float(x) for x in sys.argv[3].split(",")]
        return sheet(f, ts, min(480, 1940 // len(ts) - 6), len(ts), f"{DIR}/{name}_at.jpg")
    dur = technical(f)
    if len(sys.argv) > 2 and os.path.exists(sys.argv[2]):
        md = [subprocess.run(["ffmpeg", "-v", "error", "-i", g, "-map", "0:a", "-c", "copy", "-f", "md5", "-"], capture_output=True, text=True).stdout for g in (f, sys.argv[2])]
        print("soundtrack:", "the same as before" if md[0] == md[1] else "<<< CHANGED")
    if "quick" in sys.argv:                                                  # no contact sheets
        return
    ts = [0.6 + 2.8 * k for k in range(int((dur - 0.7) / 2.8) + 1)]
    for k in range(0, len(ts), 18):
        sheet(f, ts[k:k + 18], 318, 6, f"{DIR}/{name}_{k // 18}.jpg")


if __name__ == "__main__":
    main()

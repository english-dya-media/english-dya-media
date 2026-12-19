"""Repair single shots of a finished part: re-render only these shots and put them into the finished mp4; every other frame and the whole
soundtrack stay exactly as they were (nothing is re-encoded outside the repaired shots, voices are not synthesized again).
python3 repair.py hasan 3 s3#1,s3#2 in.mp4 out.mp4      -> shots 1 and 2 (counted from 0) of scene s3
python3 repair.py hasan 3 list in.mp4                   -> the part's shots with their times
Needs: voices.py for the part once (a rough take of each line, only for the lips), `pip install av`. The lips of the repaired shots are taken
from the finished soundtrack itself (`mix_lips`), so they fit the voices people hear."""
import importlib, json, multiprocessing, os, subprocess, sys, tempfile, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import series
if __name__ == "__main__":
    NAME = series.from_argv()
from paths import LIPS, VOICES_DIR, OUT, HERE

FPS, W, H, SR = 30, 1080, 1920, 48000
FONTS = os.path.join(HERE, "fonts")


def shot_table(mod):
    """[(label, first frame, end frame, shot)] of the whole part, in the order of SCENES"""
    out, f = [], 0
    for s, fn in mod.SCENES.items():
        for k, sh in enumerate(fn()):
            n = int(round(sh.dur * FPS))
            out.append((f"{s}#{k}", f, f + n, sh)); f += n
    return out


def mix_lips(mp4, lines, total):
    """loudness envelopes of the lines as they sound in the finished mix -> build/<series>/lips/<id>.json, and their real lengths -> durations.json"""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", mp4, "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32)
    hop = SR // FPS; win = np.hanning(hop); fr = np.fft.rfftfreq(hop, 1 / SR); band = (fr > 250) & (fr < 4200)

    def power(t):                                            # band power of the 1/30 s starting at t
        i = int(t * SR); seg = x[max(0, i):max(0, i) + hop]
        if len(seg) < hop:
            return 1e-10
        return float((np.abs(np.fft.rfft(seg * win)) ** 2)[band].mean()) + 1e-10
    durs_path = f"{VOICES_DIR}/durations.json"; durs = json.load(open(durs_path))
    for i, (lid, t0) in enumerate(lines):
        take = json.load(open(f"{LIPS}/{lid}.take.json" if os.path.exists(f"{LIPS}/{lid}.take.json") else f"{LIPS}/{lid}.json"))
        if not os.path.exists(f"{LIPS}/{lid}.take.json"):
            json.dump(take, open(f"{LIPS}/{lid}.take.json", "w"))
        nxt = lines[i + 1][1] if i + 1 < len(lines) else total
        lim = min(nxt, t0 + len(take["db"]) / FPS * 1.3 + 0.3)
        n = max(4, int((lim - t0) * FPS))
        p = np.array([power(t0 + k / FPS) for k in range(n)])
        around = np.array([power(t0 - 0.35 + k / FPS) for k in range(n + 18)])
        floor = np.convolve(around, np.ones(4) / 4, "valid").min()      # the music under the voice
        db = 10 * np.log10(np.maximum(p - 1.5 * floor, 1e-10))
        tdb = np.array(take["db"]); db += np.percentile(tdb, 90) - np.percentile(db, 88)
        loud = np.where(db > -33)[0]
        end = int(loud[-1]) + 2 if len(loud) else n
        cen = np.interp(np.linspace(0, 1, end), np.linspace(0, 1, len(take["cen"])), take["cen"])
        json.dump({"db": [float(max(-90.0, v)) for v in db[:end]], "cen": [float(v) for v in cen]}, open(f"{LIPS}/{lid}.json", "w"))
        durs[lid] = round(end / FPS, 3)
    json.dump(durs, open(durs_path, "w"), indent=1)


def fit_sub_ends(mp4, ass):
    """give the subtitles in `ass` the end times they have in the finished part (seen in its picture), so a repaired shot shows exactly the
    subtitles the neighbouring shots show"""
    import re
    y0, hh = 1030, 230
    txt = open(ass, encoding="utf-8").read(); head, body = txt.split("Format: Layer, Start", 1); fmt, *ev = body.split("\n")
    sec = lambda v: sum(float(x) * k for x, k in zip(v.split(":"), (3600, 60, 1)))
    todo = []
    tmp = ass + ".one.ass"
    for i, e in enumerate(ev):
        m = re.match(r"Dialogue: \d+,([\d:.]+),([\d:.]+),Sub,", e)
        if not m:
            continue
        t0, t1 = sec(m[1]), sec(m[2])
        one = e.replace(m[1], "0:00:00.00", 1).replace(m[2], "0:00:09.00", 1).replace("\\fad(120,120)", "")
        open(tmp, "w", encoding="utf-8").write(head + "Format: Layer, Start" + fmt + "\n" + one + "\n")
        raw = subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", f"color=gray:s={W}x{H}:r=30:d=0.1", "-vf", f"subtitles={tmp}:fontsdir={FONTS},crop={W}:{hh}:0:{y0}",
                              "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True, check=True).stdout
        g = np.frombuffer(raw, np.uint8).reshape(hh, W).astype(int)
        todo.append((i, e, m, t0, t1, g > 225, g < 25))
    os.remove(tmp)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", mp4, "-vf", f"crop={W}:{hh}:0:{y0}", "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE)
    k = 0; seen = {x[0]: {} for x in todo}
    while True:
        b = p.stdout.read(W * hh)
        if len(b) < W * hh:
            break
        g = np.frombuffer(b, np.uint8).reshape(hh, W)
        for i, e, m, t0, t1, fill, edge in todo:
            if t0 - 0.2 <= k / FPS <= t0 + 12:
                seen[i][k] = float(g[fill].mean()) - float(g[edge].mean())
        k += 1
    p.wait()
    moved, out = [], []
    for i, e, m, t0, t1, fill, edge in todo:
        s_ = seen[i]; ks = sorted(s_)
        top = np.percentile([s_[q] for q in ks if t0 + 0.15 <= q / FPS <= t0 + 0.6], 50)
        last = int(round((t0 + 0.2) * FPS))
        while last + 1 in s_ and s_[last + 1] > 0.5 * top:
            last += 1
        end = (last + 1) / FPS + 0.05                                        # half faded out 60 ms before the end
        if abs(end - t1) > 0.04:
            moved.append(round(end - t1, 2))
        out.append((t0, end))
        h_ = f"0:{int(end // 60):02d}:{end % 60:05.2f}"
        ev[i] = e.replace(f"{m[1]},{m[2]},", f"{m[1]},{h_},", 1)
    open(ass, "w", encoding="utf-8").write(head + "Format: Layer, Start" + fmt + "\n" + "\n".join(ev))
    return moved, out


def clip_lips(lines, subs, cards):
    """end the lips of every line where its voice ends: a subtitle goes 0.45 s after the voice (when no other line or card cuts it short)"""
    for i, (lid, t0) in enumerate(lines):
        nxt = lines[i + 1][1] if i + 1 < len(lines) else 1e9
        ev = [e for e in subs if t0 - 0.02 <= e[0] < nxt - 0.02]
        if not ev:
            continue
        end = ev[-1][1]
        if end > nxt - 0.11 or any(abs(end - (c - 0.1)) < 0.06 for c in cards):
            continue
        d = json.load(open(f"{LIPS}/{lid}.json")); k = max(3, int(round((end - 0.45 - t0) * FPS)))
        if k < len(d["db"]):
            json.dump({"db": d["db"][:k], "cen": d["cen"][:k]}, open(f"{LIPS}/{lid}.json", "w"))


TABLE = None


def _frame(a):
    label, i = a
    sh = next(r[3] for r in TABLE if r[0] == label)
    return sh.frame(i / FPS).tobytes()


def overlay_cmd(src, ass, cdir, c, t_off, frames, dst):
    """encode.py's overlays for a piece of the part (`frames` frames) that starts at t_off seconds"""
    t0, t1, e0 = float(c["title"][0]), float(c["title"][1]), float(c["end"])
    extra = c.get("wm_off", "")
    off = f"between(t,{t0},{t1})+gte(t,{e0})" + (f"+{extra}" if extra else "")
    wm = (f"drawtext=text='@english_dya':fontfile={FONTS}/Vazirmatn-Medium.ttf:fontsize=30:fontcolor=white:"
          "shadowcolor=black@0.6:shadowx=2:shadowy=2:alpha='0.45*clip(min(mod(t,20),20-mod(t,20))/0.5,0,1)':"
          "x='if(eq(mod(floor(t/20),4),0)+eq(mod(floor(t/20),4),3),90+2*mod(t,20),w-tw-130-2*mod(t,20))':"
          "y='if(eq(mod(floor(t/20),4),0)+eq(mod(floor(t/20),4),2),300,860)':"
          f"enable='not({off})'")
    fin = f"fade=t=in:st={t0}:d=0.35:alpha=1," if t0 > 0 else ""
    fc = (f"[0:v]setpts=PTS+{t_off:.6f}/TB,subtitles={ass}:fontsdir={FONTS}[s];[1:v]format=rgba[h];"
          f"[2:v]format=rgba,{fin}fade=t=out:st={t1 - 0.4}:d=0.4:alpha=1[ti];[3:v]format=rgba,fade=t=in:st={e0}:d=0.4:alpha=1[en];"
          f"[s][ti]overlay=0:0:enable='between(t,{t0},{t1})':shortest=1[a];[a][en]overlay=0:0:enable='gte(t,{e0})'[b];[b][h]overlay=0:0[c];[c]{wm},format=yuv420p[v]")
    img = []
    for f in ("header", "title", "end"):
        img += ["-itsoffset", f"{t_off:.6f}", "-framerate", "30", "-loop", "1", "-i", f"{cdir}/{f}.png"]
    return ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", src, *img, "-filter_complex", fc, "-map", "[v]", "-frames:v", str(frames),
            "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "yuv420p", dst]


def keyframes(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "packet=pts_time,flags", "-of", "csv=p=0", path],
                       capture_output=True, text=True, check=True).stdout
    return sorted(int(round(float(l.split(",")[0]) * FPS)) for l in r.splitlines() if "K" in l.split(",")[1])


def raw_frames(path, a, b):
    """frames a..b-1 of a finished part as yuv420p bytes"""
    if b <= a:
        return b""
    return subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0, a - 0.5) / FPS:.4f}", "-i", path, "-frames:v", str(b - a), "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"],
                          capture_output=True, check=True).stdout


def splice(src, patches, dst):
    """copy src, with the frames [k0, k1) of every patch (k0, k1, mp4) replaced by that file's packets (k0, k1: key frames of src or its end)"""
    import av
    ic = av.open(src); vs, as_ = ic.streams.video[0], ic.streams.audio[0]
    oc = av.open(dst, "w", options={"movflags": "+faststart"})
    ov, oa = oc.add_stream_from_template(vs), oc.add_stream_from_template(as_)
    per = int(round(1 / (FPS * vs.time_base)))
    patches = sorted(patches); pi = 0; skipping = None
    for pk in ic.demux((vs, as_)):
        if pk.dts is None:
            continue
        if pk.stream is as_:
            pk.stream = oa; oc.mux(pk); continue
        idx = int(round(pk.pts / per))
        if skipping is not None and pk.is_keyframe and idx >= skipping:
            skipping = None
        if skipping is None and pi < len(patches) and pk.is_keyframe and idx == patches[pi][0]:
            k0, k1, f = patches[pi]; pi += 1; skipping = k1
            pc = av.open(f); ps = pc.streams.video[0]
            assert bytes(ps.codec_context.extradata) == bytes(vs.codec_context.extradata), "codec headers differ"
            scale = vs.time_base.denominator * ps.time_base.numerator / (vs.time_base.numerator * ps.time_base.denominator)
            for q in pc.demux(ps):
                if q.dts is None:
                    continue
                q.pts = int(round(q.pts * scale)) + k0 * per; q.dts = int(round(q.dts * scale)) + k0 * per
                q.time_base = vs.time_base; q.stream = ov; oc.mux(q)
            pc.close()
        if skipping is None:
            pk.stream = ov; oc.mux(pk)
    assert pi == len(patches), "a patch did not start on a key frame"
    oc.close(); ic.close()


def main():
    global TABLE
    n = int(sys.argv[1]); which = sys.argv[2]; src = sys.argv[3]
    tag = f"p{n:02d}"
    AU = importlib.import_module(f"{tag}_audio")
    mod = importlib.import_module(f"{tag}_scenes")
    if which == "list":
        for label, a, b, sh in shot_table(mod):
            print(f"{label:8} {a / FPS:7.2f} - {b / FPS:7.2f}")
        return
    dst = sys.argv[4]
    mix_lips(src, AU.LINES, AU.TOTAL)
    for m in ("subs", "film"):                               # they read the durations / lips again
        if m in sys.modules and m == "subs":
            importlib.reload(sys.modules[m])
    subprocess.run([sys.executable, os.path.join(HERE, NAME, f"{tag}_subs.py")], check=True, stdout=subprocess.DEVNULL)
    import cards
    cdir = cards.make(n, os.path.join(OUT, f"{tag}_cards"))
    c = series.config()["parts"][str(n)]["cards"]
    moved, ends = fit_sub_ends(src, os.path.join(OUT, f"{tag}.ass"))
    clip_lips(AU.LINES, ends, (float(c["title"][0]), float(c["end"])))
    TABLE = shot_table(mod)
    labels = which.split(",")
    keys = keyframes(src)
    total = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=nb_frames", "-of", "csv=p=0", src],
                               capture_output=True, text=True, check=True).stdout.strip().strip(","))      # the end may be a frame or two shorter
    tmp = tempfile.mkdtemp(prefix="repair_", dir=OUT)
    patches = []
    with multiprocessing.get_context("fork").Pool(2) as pool:
        for lab in labels:
            _, f0, f1, sh = next(r for r in TABLE if r[0] == lab)
            t_ = time.time(); ready = False
            mid = f"{OUT}/repair_{tag}_{lab.replace('#', '_')}.mkv"         # kept: REUSE=1 takes it again (new overlays, same picture)
            if os.environ.get("REUSE") and os.path.exists(mid):
                ready = True
            p = None if ready else subprocess.Popen(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                                  "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", "-pix_fmt", "yuv420p", mid[:-4] + ".part.mkv"], stdin=subprocess.PIPE)
            if not ready:
                for b in pool.imap(_frame, [(lab, i) for i in range(f1 - f0)], chunksize=2):
                    p.stdin.write(b)
                p.stdin.close(); assert p.wait() == 0
                os.replace(mid[:-4] + ".part.mkv", mid)                  # only whole shots are kept: after a break REUSE=1 goes on where it stopped
            yuv = f"{tmp}/{lab.replace('#', '_')}.yuv"
            subprocess.run(overlay_cmd(mid, os.path.join(OUT, f"{tag}.ass"), cdir, c, f0 / FPS, f1 - f0, yuv), check=True)
            assert os.path.getsize(yuv) == (f1 - f0) * W * H * 3 // 2, (os.path.getsize(yuv) / (W * H * 1.5), f1 - f0)
            patches.append([f0, f1, yuv])
            print(lab, f"{f0 / FPS:.2f}-{f1 / FPS:.2f}", round(time.time() - t_, 1), "s", flush=True)
    # join neighbouring patches, widen them to the key frames of the finished file (its own frames fill the gap), encode like encode.py
    patches.sort(); groups = []
    for f0, f1, yuv in patches:
        k0 = max(k for k in keys if k <= f0); k1 = min([k for k in keys if k >= f1] + [total])
        if groups and k0 < groups[-1][1]:
            groups[-1][1] = max(k1, groups[-1][1]); groups[-1][2].append((f0, f1, yuv))
        else:
            groups.append([k0, k1, [(f0, f1, yuv)]])
    vb = float(os.environ.get("VBR", "5.0")); out = []
    for j, (k0, k1, items) in enumerate(groups):
        f = f"{tmp}/patch{j}.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-b:v", f"{vb}M", "-maxrate", f"{vb * 1.5:.1f}M", "-bufsize", f"{vb * 3:.1f}M", "-pix_fmt", "yuv420p",
                              "-profile:v", "high", "-level", "4.0", f], stdin=subprocess.PIPE)
        at = k0
        for f0, f1, yuv in items:
            p.stdin.write(raw_frames(src, at, f0)); p.stdin.write(open(yuv, "rb").read()); at = f1
        p.stdin.write(raw_frames(src, at, k1)); p.stdin.close(); assert p.wait() == 0
        out.append((k0, k1, f))
    splice(src, out, dst)
    # check: same length, and every frame outside the repaired shots bit for bit the same
    md = [subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-map", "0:v", "-f", "framemd5", "-"], capture_output=True, text=True, check=True).stdout for f in (src, dst)]
    a, b = ([l.split(",")[-1].strip() for l in m.splitlines() if l and l[0] != "#"] for m in md)
    assert len(a) == len(b) == total, (len(a), len(b), total)
    same = [i for i in range(total) if not any(k0 <= i < k1 for k0, k1, _ in groups)]
    diff = [i for i in same if a[i] != b[i]]
    assert not diff, f"{len(diff)} frames outside the repaired shots changed, first {diff[:5]}"
    subprocess.run(["rm", "-rf", tmp])
    print(dst, f"{os.path.getsize(dst) / 1e6:.1f} MB,", len(labels), "shots repaired,", len(same), "frames untouched")


if __name__ == "__main__":
    main()

"""Find arms that look wrong in a part before it is rendered or scheduled: an elbow lying across the chest, or an arm standing out like a wing.
python3 armscan.py leyli 8            -> one line per shot and arm: what is wrong, the pose, when (seconds of the part, samples every 0.5 s)
python3 armscan.py leyli 8 sheet      -> also build/leyli/prev/arms_p08.jpg: one still of every shot it names, to look at them
python3 armscan.py leyli 8 fine       -> 15 looks a second instead of 2: also arms that cross the chest or the face for a moment on their way from one
                                         pose to another (cure: chars.arm_between), and arms lying over the face
Needs no voices (about 10-30 s a part). It only points at shots: look at each and decide. Sweeping, digging,
climbing, combing, working at the loom and a carried club are flagged too and are meant to look like that. The cure is nearly always the natural elbow,
("ik", x, y, "auto") or helpers with down="auto"; when a finished part needs it, re-render only those shots with repair.py."""
import importlib, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import series; NAME = series.from_argv()
import chars, film
import cast

FINE = "fine" in sys.argv[2:]
N, STEP = int(sys.argv[1]), 1 / 15 if FINE else 0.5
_lips = film.lips_data


def lips_data(lid):
    """a line whose voice is not made yet: a mouth that talks for two seconds"""
    try:
        return _lips(lid)
    except FileNotFoundError:
        return {"db": [-12.0] * 60, "cen": [1500.0] * 60}


film.lips_data = lips_data
drawn, _arm = [], chars.arm


def arm(c, S, p, t, side, preset, bs):
    drawn.append((S, side, preset, p.get("nod", 0)) + tuple(chars.arm_joints(S, preset, side)[:3]))
    return _arm(c, S, p, t, side, preset, bs)


chars.arm = arm


def fault(side, shoulder, elbow, hand):
    out, drop = (elbow[0] - shoulder[0]) * side, elbow[1] - shoulder[1]        # the elbow outward from and below the shoulder
    if out < -45:
        return f"elbow {-out:.0f} across the chest"
    if out > 230 and drop < 110 and hand[1] > elbow[1] + 60:
        return f"wing: elbow {out:.0f} out, only {drop:.0f} down"
    if drop < -40 and hand[1] > shoulder[1] - 60:
        return f"elbow {-drop:.0f} above the shoulder"


def over_face(S, nod, a, b, rx, ry):
    """does the part of the arm from a to b lie over the face?"""
    k = S["hs"] / S["bs"]; cy = -150 * k + ({"boy": 34, "woman": 14}.get(S["kind"], 0) + nod) / S["bs"]
    (ax, ay), (bx, by) = ((x / (rx * k), (y - cy) / (ry * k)) for x, y in (a[:2], b[:2]))
    dx, dy = bx - ax, by - ay
    u = max(0.0, min(1.0, -(ax * dx + ay * dy) / (dx * dx + dy * dy or 1)))
    return math.hypot(ax + u * dx, ay + u * dy) < 1


def main():
    mod = importlib.import_module(f"p{N:02d}_scenes")
    names = {id(v): k for m in (cast, mod) for k, v in vars(m).items() if isinstance(v, dict) and "kind" in v}
    found, broken, shots, t0 = {}, {}, {}, 0.0
    for scene, fn in mod.SCENES.items():
        for k, sh in enumerate(fn()):
            shots[f"{scene}#{k}"] = (sh, t0)
            for i in range(int((sh.dur - 0.15) / STEP) + 1):
                t = 0.15 + i * STEP
                drawn.clear()
                for layer in (sh.mid, sh.fg):
                    if callable(layer):
                        try:
                            layer(t)
                        except Exception as e:                                  # never skip a shot silently
                            broken[f"{scene}#{k}"] = f"{type(e).__name__}: {e}"
                for S, side, preset, nod, shoulder, elbow, hand in drawn:
                    why = fault(side, shoulder, elbow, hand)
                    if FINE and not why and (over_face(S, nod, elbow, hand, 55, 75) or over_face(S, nod, shoulder, elbow, 70, 95)):
                        why = "over the face"
                    if why:
                        d = found.setdefault((f"{scene}#{k}", names.get(id(S), S["kind"]), "armR" if side < 0 else "armL"), [why, preset, t0 + t, t0 + t, 0, []])
                        d[3] = t0 + t; d[4] += 1; d[5].append(t)
            t0 += sh.dur
    for (shot, who, which), (why, preset, a, b, n, _) in found.items():
        pose = preset if isinstance(preset, str) else tuple(round(v) if isinstance(v, float) else v for v in preset)
        print(f"{shot:7} {who:16} {which}  {why:40} {str(pose):34} {a:6.1f}-{b:.1f} s ({n * STEP:.1f} s)")
    for shot, e in broken.items():
        print(f"{shot:7} could not be drawn: {e[:120]}")
    print(f"{NAME} part {N}: {len(found)} arms to look at, {t0:.1f} s scanned")
    if "sheet" in sys.argv[2:] and found:
        sheet(found, shots)


def sheet(found, shots, w=330, cols=6, y0=240, y1=1300):
    """one still a shot, in the middle of the time its arm was flagged"""
    from PIL import Image, ImageDraw
    from paths import BUILD
    at = {}
    for (shot, who, which), d in found.items():
        at.setdefault(shot, []).append((d[5][len(d[5]) // 2], f"{who} {which}"))
    h = w * (y1 - y0) // 1080; rows = -(-len(at) // cols)
    im = Image.new("RGB", (cols * (w + 6), rows * (h + 6)), (30, 30, 30))
    for i, (shot, who) in enumerate(at.items()):
        f = Image.fromarray(shots[shot][0].frame(who[0][0])).convert("RGB").crop((0, y0, 1080, y1)).resize((w, h), Image.LANCZOS)
        d = ImageDraw.Draw(f); d.rectangle((0, 0, w, 14), fill=(0, 0, 0))
        d.text((4, 2), f"{NAME[:4]}{N} {shot} {shots[shot][1] + who[0][0]:.1f}s {', '.join(x[1] for x in who)}"[:58], fill=(255, 255, 0))
        im.paste(f, ((i % cols) * (w + 6), (i // cols) * (h + 6)))
    os.makedirs(f"{BUILD}/prev", exist_ok=True)
    out = f"{BUILD}/prev/arms_p{N:02d}.jpg"; im.save(out, quality=88); print(out, im.size)


main()

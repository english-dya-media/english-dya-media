"""Measure every shot of a part for staging faults the eye misses on a contact sheet (no voices or rendering needed, ~10 s a part):
 size    a person nearer to us (lower on the ground) is much smaller than one further away: a rider like a toy beside people on foot, a giant behind a tent
 words   a face lies where the subtitles are (y 1040-1240) while somebody speaks
 hidden  a face is covered by somebody standing in front of it
 pop     somebody is suddenly elsewhere in the same picture (sits, the next frame stands), or appears or vanishes in the middle of a shot
 jump    an arm or a head changes its pose from one frame to the next (film.Glide softens it when the shot is rendered again)
 name    the moving page name lies on somebody's eyes or mouth: hide it there (cards.wm_off in parts.json), then repair.py (a bystander or a cheek may stay)
python3 layoutscan.py khosrow 4          -> one line per finding: shot, what, who, when (seconds in the shot), measures
python3 layoutscan.py khosrow 4 sheet    -> also build/khosrow/prev/layout_p04.jpg: a still of every shot it names (except jumps), to look at them
python3 layoutscan.py khosrow 4 glide    -> also build/khosrow/prev/glide_p04.jpg: seven frames of every jump as it looks now, gliding (needs voices.py)
Its last line lists the shots with jumps as repair.py takes them.
It only points at shots: look at each and decide (a dream, a child, somebody far up a hill may be meant). Cure: move or scale the people, lift the
camera (py < 0) or zoom, then repair.py for the shots of a finished part."""
import importlib, math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import series; NAME = series.from_argv()
import chars, film
import cast

N = int(sys.argv[1])
_lips = film.lips_data


def lips_data(lid):
    try:
        return _lips(lid)
    except FileNotFoundError:
        return {"db": [-12.0] * 60, "cen": [1500.0] * 60}


film.lips_data = lips_data
TAG = re.compile(r"<g\b([^>]*)>|</g>|<!--P(\d+)-->")
OP = re.compile(r"(translate|scale|rotate)\(([^)]*)\)")


def mul(a, b):
    return (a[0] * b[0] + a[2] * b[1], a[1] * b[0] + a[3] * b[1], a[0] * b[2] + a[2] * b[3], a[1] * b[2] + a[3] * b[3],
            a[0] * b[4] + a[2] * b[5] + a[4], a[1] * b[4] + a[3] * b[5] + a[5])


def matrix(attrs):
    m = (1, 0, 0, 1, 0, 0)
    tr = re.search(r'transform="([^"]*)"', attrs)
    for op, arg in OP.findall(tr.group(1) if tr else ""):
        v = [float(x) for x in re.split(r"[ ,]+", arg.strip())]
        if op == "translate":
            m = mul(m, (1, 0, 0, 1, v[0], v[1] if len(v) > 1 else 0))
        elif op == "scale":
            m = mul(m, (v[0], 0, 0, v[1] if len(v) > 1 else v[0], 0, 0))
        else:
            a = math.radians(v[0]); c, s = math.cos(a), math.sin(a); x, y = (v[1], v[2]) if len(v) > 2 else (0, 0)
            m = mul(mul(m, (c, s, -s, c, x, y)), (1, 0, 0, 1, -x, -y))
    return m


class Marks(film._Look):
    """chars.GLIDE while we look: every person becomes a mark in the SVG, so its place, size and order can be read from the groups round it"""
    def pose(self, S, p):
        self.people.append((S, p))
        return None


def people(sh, t):
    """[(S, pose, scale, face centre, face radius, ground y, half width, hem y)] of the shot at t, in drawing order, as seen on the screen"""
    lk = Marks(); chars.GLIDE = lk; real = chars.person
    try:
        # person() returns "" for a look: let the place helpers get a mark instead
        def mark(S, p, t_, lw=1.0):
            real(S, p, t_, lw)
            return f"<!--P{len(lk.people) - 1}-->"
        for m in PATCH:
            m.person = mark
        body = sh.mid(t)
    finally:
        for m in PATCH:
            m.person = real
        chars.GLIDE = None
    k, cx, cy, px, py = sh.cam(t)
    stack, out, op = [(k, 0, 0, k, cx + px - k * cx, cy + py - k * cy)], [], [1.0]
    for g in TAG.finditer(body or ""):
        if g.group(0) == "</g>":
            if len(stack) > 1:
                stack.pop(); op.pop()
        elif g.group(2) is not None:
            S, p = lk.people[int(g.group(2))]; m = stack[-1]
            s = math.sqrt(abs(m[0] * m[3] - m[1] * m[2])); bs = S["bs"]; fy = -chars.FEET * bs
            at = lambda x, y: (m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5])
            face = at(0, fy - 150 * S["hs"] + {"boy": 34, "woman": 14}.get(S["kind"], 0) + p.get("nod", 0))
            ground = at(0, 0)[1] if p["legs"] in ("stand", "walk") else (stack[-2][5] if p["legs"] == "none" and len(stack) > 2 else None)
            out.append((S, p, s * bs, face, 78 * S["hs"] * s, ground, 150 * S["build"] * bs * s, at(0, fy + 800 * bs)[1], op[-1]))
        else:
            stack.append(mul(stack[-1], matrix(g.group(1))))
            o = re.search(r'(?<![-\w])opacity="([\d.]+)"', g.group(1)); op.append(op[-1] * (float(o.group(1)) if o else 1.0))
    return out


PATCH = []


def page_name(t, c):
    """(left, top, right, bottom) of the moving page name at second t of the part, as encode.py draws it; None while it is hidden"""
    between = lambda t, a, b: a <= t <= b
    if not c or between(t, *c["title"]) or t >= c["end"] or eval(c.get("wm_off") or "0", {"between": between, "t": t}):
        return None
    m, q = t % 20, int(t // 20) % 4
    x, y = 90 + 2 * m if q in (0, 3) else film.W - 185 - 130 - 2 * m, 300 if q in (0, 2) else 860
    return None if min(m, 20 - m) < 0.2 else (x, y + 6, x + 185, y + 32)


def main():
    mod = importlib.import_module(f"p{N:02d}_scenes"); AU = importlib.import_module(f"p{N:02d}_audio")
    PATCH.extend(m for m in list(sys.modules.values()) if getattr(m, "person", None) is chars.person and m is not chars)
    names = {id(v): k for m in (cast, mod) for k, v in vars(m).items() if isinstance(v, dict) and "kind" in v}
    who = lambda S: names.get(id(S)) or f"{S['kind']} {S['col']}"
    found, shots, t0 = {}, {}, 0.0
    cards = series.config()["parts"].get(str(N), {}).get("cards")
    for scene, fn in mod.SCENES.items():
        for k, sh in enumerate(fn()):
            lab = f"{scene}#{k}"; shots[lab] = sh
            if callable(sh.mid):
                for i in range(int(sh.dur / 0.25)):
                    t = 0.1 + i * 0.25
                    ps = people(sh, t)
                    talk = any(a - 0.1 <= t0 + t <= a + 1.6 for _, a in AU.LINES)
                    nm = page_name(t0 + t, cards)
                    for a, (S, p, s, f, r, g, hw, hem, _) in enumerate(ps):
                        if not (-20 < f[0] < film.W + 20 and 0 < f[1] < film.H) or p.get("blink", 0) > 5:
                            continue
                        if talk and r > 26 and 1030 < f[1] + 0.45 * r and f[1] - 0.2 * r < 1200 and 150 < f[0] < 930:
                            found.setdefault((lab, "words", who(S)), []).append((t, f"face y {f[1]:.0f}, radius {r:.0f}"))
                        if nm and r > 30 and math.hypot((min(max(f[0], nm[0]), nm[2]) - f[0]) / (0.6 * r), (min(max(f[1], nm[1]), nm[3]) - f[1]) / (0.75 * r)) < 1:
                            found.setdefault((lab, "name", who(S)), []).append((t, f"face {f[0]:.0f},{f[1]:.0f}, radius {r:.0f}"))
                        for b, (S2, p2, s2, f2, r2, g2, hw2, hem2, _) in enumerate(ps):
                            if a != b and g is not None and g2 is not None and g > 930 and s2 > 0.12 and S["kind"] != "boy" and g2 < film.H \
                                    and s < 0.6 * s2 * min(1.0, (g - 880) / max(1.0, g2 - 880)):        # a person's size grows with the way below the horizon
                                found.setdefault((lab, "size", f"{who(S)} beside {who(S2)}"), []).append((t, f"{s:.2f} at y {g:.0f} / {s2:.2f} at y {g2:.0f}"))
                            top = f2[1] - r2 * (2.5 if S2["head"] in ("crown", "helmet", "turban", "fur_hat", "horns") else 1.3)
                            if b > a and r > 20 and top < f[1] + 0.7 * r < hem2 and p2["legs"] != "lie":
                                if abs(f[0] - f2[0]) < (0.8 * r2 if f[1] < f2[1] + r2 else 0.7 * hw2):
                                    found.setdefault((lab, "hidden", f"{who(S)} behind {who(S2)}"), []).append((t, f"face {f[0]:.0f},{f[1]:.0f}"))
                n = int(round(sh.dur * film.FPS)); track = []
                for i in range(n):                                          # every frame: where everybody's face is
                    d, c = {}, {}
                    for S, p, s, f, r, g, hw, hem, o in people(sh, i / film.FPS):
                        key = (film._Look.who(S), c.get(film._Look.who(S), 0)); c[key[0]] = key[1] + 1
                        d[key] = (f, r, o, S)
                    track.append(d)
                on = lambda q: 0 < q[0][0] < film.W and 60 < q[0][1] < 1700 and q[1] > 9
                step = lambda i, key: math.dist(track[i][key][0], track[i + 1][key][0]) if 0 <= i < n - 1 and key in track[i] and key in track[i + 1] else None
                for i in range(n - 1):
                    for key in set(track[i]) | set(track[i + 1]):
                        a, b = track[i].get(key), track[i + 1].get(key)
                        if a and b:
                            v = step(i, key)
                            if v > max(12, 0.45 * a[1]) and (on(a) or on(b)) and min(a[2], b[2]) > 0.3 and \
                                    all(x is None or x < 0.4 * v for x in (step(i - 1, key), step(i + 1, key))):
                                found.setdefault((lab, "pop", who(a[3])), []).append((i / film.FPS, f"{v:.0f} px in one frame"))
                        elif on(a or b) and (a or b)[2] > 0.35 and 0 < i < n - 2:
                            found.setdefault((lab, "pop", who((a or b)[3])), []).append((i / film.FPS, "vanishes" if a else "appears"))
                for j, S, what in (sh.glide.jumps() if sh.glide else ()):
                    found.setdefault((lab, "jump", f"{who(S)} {what}"), []).append((j / film.FPS, ""))
            t0 += sh.dur
    look, jumps = {}, {}
    for (lab, kind, w), v in found.items():
        if kind == "jump":
            jumps.setdefault(lab, []).extend(int(round(t * film.FPS)) for t, _ in v)
        if kind not in ("jump", "pop") and len(v) < 3:
            continue                                        # less than three quarters of a second: somebody walking past
        print(f"{lab:7} {kind:7} {w:44} {v[0][0]:.1f}-{v[-1][0]:.1f} s  {v[len(v) // 2][1]}")
        if kind != "jump":
            look.setdefault(lab, v[len(v) // 2][0])
    if "sheet" in sys.argv[2:] and look:
        from PIL import Image, ImageDraw
        from paths import BUILD
        ims = []
        for lab, t in look.items():
            im = Image.fromarray(shots[lab].frame(t)); d = ImageDraw.Draw(im, "RGBA")
            d.rectangle((0, 1040, film.W, 1170), outline=(255, 0, 0, 200), width=3)
            im = im.resize((270, 480)); ImageDraw.Draw(im).text((5, 5), f"{lab} {t:.1f}s", fill=(255, 255, 0)); ims.append(im)
        c = min(7, len(ims)); S = Image.new("RGB", (c * 274, -(-len(ims) // c) * 484))
        for i, im in enumerate(ims):
            S.paste(im, (i % c * 274, i // c * 484))
        os.makedirs(f"{BUILD}/prev", exist_ok=True); S.save(f"{BUILD}/prev/layout_p{N:02d}.jpg", quality=90)
        print(f"{BUILD}/prev/layout_p{N:02d}.jpg", len(ims), "stills")
    if "glide" in sys.argv[2:] and jumps:
        from PIL import Image, ImageDraw
        from paths import BUILD
        rows = []
        for lab, fr in jumps.items():
            last = -99
            for j in sorted(fr):
                if j - last >= 4:
                    rows.append((lab, j)); last = j
        c = 2 if len(rows) > 5 else 1; per = -(-len(rows) // c)
        S = Image.new("RGB", (c * 1130, per * 180), (20, 20, 20)); d = ImageDraw.Draw(S)
        for r, (lab, j) in enumerate(rows):
            x0, y0 = r // per * 1130, r % per * 180
            d.text((x0 + 4, y0 + 70), f"{lab}\n{j / film.FPS:.2f}s", fill=(255, 255, 0))
            for k, o in enumerate((-5, -2, 0, 1, 3, 5, 8)):
                sh = shots[lab]; i = min(max(0, j + o), int(round(sh.dur * film.FPS)) - 1)
                S.paste(Image.fromarray(sh.frame(i / film.FPS)).crop((0, 250, 1080, 1500)).resize((152, 176)), (x0 + 48 + k * 154, y0))
        os.makedirs(f"{BUILD}/prev", exist_ok=True); S.save(f"{BUILD}/prev/glide_p{N:02d}.jpg", quality=90)
        print(f"{BUILD}/prev/glide_p{N:02d}.jpg", len(rows), "jumps")
    print("shots with jumps:", ",".join(jumps) or "none")


if __name__ == "__main__":
    main()

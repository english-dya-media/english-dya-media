"""The daily mix. Owner's rule, 29 Dec 2026: at most 3 clips a day on the page, all kinds together, drawn at random from
every clip there is, the ones already made and the ones still to come (daily reels, trial reels, quote reels, story
parts, game reels, anything else that is a video). Stories are images: they are not clips and are not counted.

Metricool stays the only calendar. This script reads it, draws the days and prints the calls to make; it changes nothing.
<posts …> = the saved results of Metricool's getScheduledPosts (brand 7830959, Europe/Rome, extendedRange false,
_save_result_to_file true), as many files as needed: from today 00:00 to the last scheduled day, at most 7 days a file.

python3 mix.py show   <posts …>                    clips per day, how long the calendar is full, days with more than 3
python3 mix.py check  <posts …> --out m.json       days with more than 3 clips -> which posts move to which free place
python3 mix.py place  <items.json> <posts …> --out m.json [--spread DAYS | --series]
        new clips and stories (the lists of plan.py / cartoon/plan_parts.py) -> a random free place for each
        default         after the calendar's last full day, shuffled (a new week of lessons)
        --spread DAYS   one a day on random days of the next DAYS days, among the others (reels for a game, one-off clips);
                        the clip that has to make room goes to the end of the calendar
        --series        story parts, in the order of the list, one a day at 18:00 Tehran after the last scheduled part
python3 mix.py draw   <posts …> --out m.json       the next days that have not been drawn yet (growth/drawn.json says up to where):
                                                   every lesson clip on them changes places with a random one of its kind out
                                                   of all that are waiting, so the page never follows the order they were made
python3 mix.py mirror <posts …> --games <g.json,…> --out m.json   the games' own page @playenglishh: every game reel that waits
                                                   on @english_dya goes out there too, at the same moment. --games = saved results
                                                   of getScheduledPosts of brand 9456960 over the same days, with commas between
                                                   them, and from a week ago (what went out there is not posted twice).
                                                   All the calls it prints are for that brand (blogId 9456960)
python3 mix.py verify <m.json> <fresh posts …>     after the calls: is everything where it should be, text and tags intact?
                                                   (after a draw it also moves the date in growth/drawn.json)
python3 mix.py tag    <posts …>                    which clip each post is (day58, trial60a, quote71 …), for the growth log

m.json: {"move": [updateScheduledPost calls], "create": [createScheduledPost calls], "notes": [...]}. Send `info` exactly
as printed (invisible characters are written as \\uXXXX so that they survive copying). Options: --seed N repeats a draw,
--most N draws at most N days in one go (default 4), --now "YYYY-MM-DD HH:MM" (Tehran) is for tests.
"""
import glob, json, os, random, re, sys, unicodedata
from collections import defaultdict
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

import youtube

HERE = os.path.dirname(os.path.abspath(__file__))
TEHRAN, ROME = ZoneInfo("Asia/Tehran"), ZoneInfo("Europe/Rome")
MAX_A_DAY = 3
SLOTS = {"trial": ("15:00", "19:00"), "reel": ("21:00",), "quote": ("23:00",), "series": ("18:00",),
         "promo": ("22:00", "21:00", "20:00", "19:00")}
ANY_SLOT = ("15:00", "18:00", "19:00", "20:00", "21:00", "22:00", "23:00", "17:00")
ONCE = ("reel", "quote", "series")          # at most one of these kinds a day (a reel owns two stories of the next day)
REEL_STORIES = ("10:00", "17:00")           # recall and mcq: the day after their daily reel («از ریلز دیروز»)
OWN_STORIES = {"quiz": "13:00", "ask": "22:00"}
LESSONS = ("reel", "trial", "quote")        # made week by week, so these are what `draw` mixes
DRAWN = os.path.join(HERE, "growth", "drawn.json")      # {"until": "YYYY-MM-DD"}: every day up to here has been drawn
GAME = "🎮"                                 # in the caption of every reel for one of Salar's games (and in no other clip)
AHEAD = 10                                  # `draw` goes at most this many days ahead: the rest stays in the pool
# captions that belong to their date: never moved
DATED = ("مبارک", "سال نو", "ولنتاین", "نوروز", "عید", "یلدا", "سپندارمذگان", "چهارشنبه‌سوری", "کریسمس", "رمضان", "فصل امتحان")


def esc(x):
    """compact JSON with every invisible character spelled out"""
    s = json.dumps(x, ensure_ascii=False, separators=(",", ":"))
    return "".join(f"\\u{ord(c):04x}" if unicodedata.category(c) in ("Cf", "Cc", "Zl", "Zp") or c in "\ufe0e\ufe0f\u20e3" else c
                   for c in s)


def kind(info):
    t, text = (info.get("instagramData") or {}).get("type"), info.get("text", "")
    if t == "STORY":
        return "story"
    if t == "TRIAL_REEL":
        return "trial"
    if text.startswith("🎬 قسمت"):
        return "series"
    if "#quotes" in text or text.startswith("“"):
        return "quote"
    return "reel" if "#لغت_روز" in text else "promo"


def dated(info):
    return kind(info) == "series" or any(w in info.get("text", "") for w in DATED)


def tehran(pub):
    return datetime.fromisoformat(pub["dateTime"]).replace(tzinfo=ZoneInfo(pub["timezone"])).astimezone(TEHRAN)


def at(day, slot):
    return datetime(day.year, day.month, day.day, int(slot[:2]), int(slot[3:]), tzinfo=TEHRAN)


def first_line(info):
    return info.get("text", "").split("\n")[0][:60]


class Clip:
    def __init__(self, info, t=None, post=None, label=None):
        self.info, self.post, self.kind = info, post, kind(info)
        self.old = self.t = t
        self.label = label or (first_line(info) or "story")

    day = property(lambda s: s.t.date())
    slot = property(lambda s: s.t.strftime("%H:%M"))


def load(files):
    posts = {}
    for f in files:
        for p in json.load(open(f, encoding="utf-8"))["data"]:
            posts[p["uuid"]] = p
    if not posts:
        raise SystemExit("no posts in these files")
    return [Clip(p, tehran(p["publicationDate"]), p) for p in posts.values() if not p.get("draft")]


class Calendar:
    def __init__(self, clips, now, rng):
        self.now, self.rng, self.notes, self.waiting = now, rng, [], []
        self.clips = [c for c in clips if c.kind != "story"]
        self.stories = [c for c in clips if c.kind == "story"]

    def on(self, day):
        return sorted((c for c in self.clips if c.day == day), key=lambda c: c.t)

    def last(self):
        return max([c.day for c in self.clips] + [self.now.date()])

    def slot(self, k, day):
        """the kind's own time if it is free, else the time farthest from the day's other clips"""
        taken = [c.t for c in self.on(day)]
        gap = lambda s: min([abs((at(day, s) - t).total_seconds()) / 3600 for t in taken] or [24])
        free = [s for s in SLOTS.get(k, ANY_SLOT) if gap(s) >= 1] or [s for s in ANY_SLOT if gap(s) >= 1]
        best = max(map(gap, free))
        return self.rng.choice([s for s in free if gap(s) == best])

    def room(self, k, day, strict=True):
        here = self.on(day)
        return len(here) < MAX_A_DAY and not (strict and k in ONCE and any(c.kind == k for c in here))

    def free_day(self, k, start):
        """first day with room; if only the 'one a day of this kind' wish is in the way for two weeks, ignore it"""
        day = start
        while day <= start + timedelta(days=400):
            if self.room(k, day) or (day > self.last() + timedelta(days=14) and self.room(k, day, False)):
                return day
            day += timedelta(days=1)
        raise SystemExit("no free day found")

    def put(self, c, day, slot=None):
        reel_day = c.t.date() if c.t else None
        c.t = None
        if c not in self.clips:
            self.clips.append(c)
        others = [x for x in self.clips if x is not c]
        self.clips = others
        c.t = at(day, slot or self.slot(c.kind, day))
        self.clips.append(c)
        if c.kind == "reel" and reel_day and reel_day != day:       # its two stories follow it
            for s in self.stories:
                if s.day == reel_day + timedelta(days=1) and s.slot in REEL_STORIES and s.t > self.now + timedelta(hours=2):
                    s.t = at(day + timedelta(days=1), s.slot)
                    s.label = f"story of the reel «{first_line(c.info)}»"

    def movable(self, day):
        soon = self.now + timedelta(hours=2)
        return [c for c in self.on(day) if c.post and c.t > soon and not dated(c.info)]

    def make_room(self, day):
        """one random clip of a full day leaves it; settle() finds it a new place"""
        m = self.movable(day)
        if not m:
            return False
        c = self.rng.choice(m)
        self.clips.remove(c)
        self.waiting.append(c)
        return True

    def settle(self):
        """the clips that had to make room, shuffled, go to the first free places (normally the end of the calendar)"""
        self.rng.shuffle(self.waiting)
        while self.waiting:
            c = self.waiting.pop()
            self.put(c, self.free_day(c.kind, self.now.date() + timedelta(days=2)))


def content(p, t, draft=False):
    """all of a post as it is, for the moment t"""
    ig, r = p["instagramData"], t.astimezone(ROME)
    info = {"autoPublish": p.get("autoPublish", True), "draft": draft, "media": p["media"],
            "providers": [{"network": x["network"]} for x in p["providers"]],
            "publicationDate": {"dateTime": r.strftime("%Y-%m-%dT%H:%M:%S"), "timezone": "Europe/Rome"}, "text": p.get("text", "")}
    if p.get("firstCommentText"):
        info["firstCommentText"] = p["firstCommentText"]
    if "videoCoverMilliseconds" in p:
        info["videoCoverMilliseconds"] = p["videoCoverMilliseconds"]
    info["instagramData"] = {k: ig[k] for k in ("type", "isAiGenerated", "showReelOnFeed", "collaborators", "carouselTags") if ig.get(k) not in (None, [], {})}
    if ig["type"] == "STORY":
        info["instagramData"].pop("showReelOnFeed", None)
    if "youtubeData" in p:
        info["youtubeData"] = p["youtubeData"]
    return info


def move_call(c, t, draft=False):
    return {"label": c.label + (" (take it off: draft)" if draft else ""), "from": c.old.strftime("%Y-%m-%d %H:%M"),
            "to": t.strftime("%Y-%m-%d %H:%M"), "id": str(c.post["id"]), "uuid": c.post["uuid"], "info": esc(content(c.post, t, draft))}


def moves(cal):
    out = []
    for c in sorted(cal.clips + cal.stories, key=lambda c: c.old or c.t):
        if c.post and c.t != c.old:
            out.append(move_call(c, c.t))
    return out


def creates(new):
    out = []
    for c in sorted(new, key=lambda c: c.t):
        r = c.t.astimezone(ROME)
        info = dict(c.info, publicationDate={"dateTime": r.strftime("%Y-%m-%dT%H:%M:%S"), "timezone": "Europe/Rome"})
        out.append({"label": c.label, "to": c.t.strftime("%Y-%m-%d %H:%M"), "date": r.isoformat(), "info": esc(info)})
    return out


def show(cal):
    today, per = cal.now.date(), defaultdict(list)
    for c in cal.clips:
        per[c.day].append(c)
    over = {d: len(v) for d, v in per.items() if len(v) > MAX_A_DAY and d >= today}
    d = today + timedelta(days=1)
    while len(per.get(d, [])) >= MAX_A_DAY:
        d += timedelta(days=1)
    rep = {"clips_waiting": sum(1 for c in cal.clips if c.t > cal.now), "last_day": cal.last().isoformat(),
           "full_until": (d - timedelta(days=1)).isoformat(), "days_full_from_tomorrow": (d - today).days - 1,
           "days_over_3": {k.isoformat(): v for k, v in sorted(over.items())},
           "stories_until": max([s.day for s in cal.stories] + [today]).isoformat()}
    print(json.dumps(rep, ensure_ascii=False, indent=1))
    for k in sorted(per):
        if today <= k <= today + timedelta(days=13):
            print(k, k.strftime("%a"), " | ".join(f"{c.slot} {c.kind}: {first_line(c.info)[:34]}" for c in cal.on(k)))


def check(cal):
    day = cal.now.date()
    while day <= cal.last():
        while len(cal.on(day)) > MAX_A_DAY:
            if not cal.make_room(day):
                cal.notes.append(f"{day}: {len(cal.on(day))} clips, but the rest are story parts, dated or going out now: decide by hand")
                break
        day += timedelta(days=1)
    cal.settle()


def place(cal, items, mode, spread):
    new = [Clip(json.loads(i["info"]) if isinstance(i["info"], str) else i["info"], None, None, i["label"]) for i in items]
    start = cal.now.date() + timedelta(days=2)
    clips, stories = [c for c in new if c.kind != "story"], [c for c in new if c.kind == "story"]
    if mode == "series":
        day = max([start] + [c.day + timedelta(days=1) for c in cal.clips if c.kind == "series"])
        for c in clips:
            while len(cal.on(day)) >= MAX_A_DAY and not cal.make_room(day):
                day += timedelta(days=1)
            cal.put(c, day, "18:00")
            day += timedelta(days=1)
        cal.notes.append("story parts: check that each caption says «فردا ساعت ۶ عصر» for the next part and that the dates in parts.json match")
    elif mode == "spread":
        if spread < len(clips):
            raise SystemExit(f"--spread must be at least {len(clips)} days for {len(clips)} clips")
        days = sorted(cal.rng.sample([start + timedelta(days=i) for i in range(spread)], len(clips)))
        for c, day in zip(clips, days):
            while len(cal.on(day)) >= MAX_A_DAY and not cal.make_room(day):
                day += timedelta(days=1)
            cal.put(c, day)
    else:
        cal.rng.shuffle(clips)
        for c in clips:
            cal.put(c, cal.free_day(c.kind, start))
    cal.settle()
    placed = []
    reel_of = {re.match(r"day(\d+) reel$", c.label).group(1): c for c in clips if re.match(r"day(\d+) reel$", c.label)}
    for s in stories:
        m = re.match(r"day(\d+) story\d \((\w+)\)", s.label)
        n, what = int(m.group(1)), m.group(2)
        if what in ("recall", "mcq"):               # about the daily reel of day n-1: goes out the day after it
            prev = f"{n - 1:02d}"
            reel = reel_of.get(prev)
            if not reel:
                f = os.path.join(HERE, "content", f"day{prev}.json")
                cap = json.load(open(f, encoding="utf-8"))["caption"] if os.path.exists(f) else None
                reel = next((c for c in cal.clips if c.kind == "reel" and c.info["text"] == cap), None)
            if not reel or at(reel.day + timedelta(days=1), "10:00") < cal.now + timedelta(hours=2):
                cal.notes.append(f"{s.label}: its reel (day{prev}) is not ahead in the calendar, story left out")
                continue
            day, slot = reel.day + timedelta(days=1), REEL_STORIES[0] if what == "recall" else REEL_STORIES[1]
            if any(x.day == day and x.slot == slot for x in cal.stories + placed):
                cal.notes.append(f"{s.label}: {day} {slot} already has a story, left out")
                continue
            s.t = at(day, slot)
        else:                                        # quiz and ask need no reel: the first days that have none yet
            day, slot = start, OWN_STORIES[what]
            while any(x.day == day and x.slot == slot for x in cal.stories + placed):
                day += timedelta(days=1)
            s.t = at(day, slot)
        placed.append(s)
    return clips + placed


def swap(cal, a, b):
    """two clips of one kind change places; a daily reel takes the two stories of the day after it along"""
    def own(c):
        return [s for s in cal.stories if c.kind == "reel" and s.day == c.day + timedelta(days=1) and s.slot in REEL_STORIES]
    (sa, sb), (ta, tb) = (own(a), own(b)), (a.t, b.t)
    a.t, b.t = tb, ta
    for c, mine in ((a, sa), (b, sb)):
        for s in mine:
            s.t = at(c.day + timedelta(days=1), s.slot)
            s.label = f"story of the reel «{first_line(c.info)}»"


def draw(cal, most):
    """the first `most` days after the last drawn one, at most AHEAD days from now: every lesson clip on them is drawn from
    all clips of its kind that wait from there on (a shuffle done a few days at a time). Returns the last day drawn."""
    today = cal.now.date()
    until = date.fromisoformat(json.load(open(DRAWN, encoding="utf-8"))["until"]) if os.path.exists(DRAWN) else today
    first = max(until, today) + timedelta(days=1)
    end = min(cal.last(), today + timedelta(days=AHEAD), first + timedelta(days=most - 1))
    for n in range((end - first).days + 1):
        for t in [c.t for c in cal.movable(first + timedelta(days=n)) if c.kind in LESSONS]:
            here = next(c for c in cal.clips if c.t == t and c.kind in LESSONS)
            pool = [c for c in cal.clips if c.kind == here.kind and c.post and c.t >= t and not dated(c.info)]
            pick = cal.rng.choice(sorted(pool, key=lambda c: c.t))
            if pick is not here:
                swap(cal, here, pick)
    return max(end, until)


def mirror(cal, games, files):
    """the games' own page follows this one: same reel, same caption, same moment. Twins are recognised by their caption."""
    soon, key = cal.now + timedelta(minutes=20), lambda text: re.sub(r"\s+", " ", text).strip()
    gone = {key(p["text"]) for f in files for p in json.load(open(f, encoding="utf-8"))["data"] if p.get("draft")}
    here = {key(c.info["text"]): c for c in sorted(cal.clips, key=lambda c: c.t) if GAME in c.info.get("text", "")}
    there = {key(g.info["text"]): g for g in games if g.kind != "story"}
    move, create = [], []
    for k, c in here.items():
        g = there.get(k)
        if c.t <= soon or (g and g.t == c.t):
            continue
        if g is None:
            info = content(c.post, c.t)
            info["providers"] = [{"network": "instagram"}]
            info.pop("youtubeData", None)
            create.append({"label": c.label, "to": c.t.strftime("%Y-%m-%d %H:%M"), "date": c.t.astimezone(ROME).isoformat(), "info": esc(info)})
        elif g.t > soon:
            move.append(move_call(g, c.t))
    for k, g in there.items():
        if k not in here and g.t > soon:
            if k in gone:
                move.append(move_call(g, g.t, draft=True))
            else:
                cal.notes.append(f"{g.t:%Y-%m-%d %H:%M} «{g.label}» is not waiting in these files of @english_dya: if it already went out there, leave this one; if not, read the whole calendar and run this again")
    return move, create


def verify(plan, cal):
    by = {c.post["uuid"]: c.post for c in cal.clips + cal.stories}
    bad = []

    def same(p, want, label):
        for k in ("text", "media", "videoCoverMilliseconds", "youtubeData"):
            if k == "media" and "static.metricool.com" not in want["media"][0]:
                continue
            if k in want and p.get(k) != want[k]:
                bad.append(f"{label}: {k} differs")
        if p["publicationDate"]["dateTime"] != want["publicationDate"]["dateTime"]:
            bad.append(f"{label}: is on {p['publicationDate']['dateTime']}, should be {want['publicationDate']['dateTime']}")
        if p["instagramData"]["type"] != want["instagramData"]["type"]:
            bad.append(f"{label}: type differs")
        if [x["network"] for x in p["providers"]] != [x["network"] for x in want["providers"]]:
            bad.append(f"{label}: networks differ")

    for m in plan["move"]:
        p = by.get(m["uuid"])
        if json.loads(m["info"])["draft"]:          # taken off: load() leaves drafts out
            if p:
                bad.append(f"{m['label']}: is still scheduled")
            continue
        same(p, json.loads(m["info"]), m["label"]) if p else bad.append(f"{m['label']}: not found")
    for c in plan["create"]:
        w = json.loads(c["info"])
        hits = [p for p in by.values() if p["publicationDate"]["dateTime"] == w["publicationDate"]["dateTime"] and p.get("text", "") == w.get("text", "")
                and p["instagramData"]["type"] == w["instagramData"]["type"]]
        if len(hits) != 1:
            bad.append(f"{c['label']}: found {len(hits)} times at {w['publicationDate']['dateTime']}")
        else:
            same(hits[0], w, c["label"])
    print("OK" if not bad else "\n".join(bad))
    if not bad and plan.get("drawn_until"):
        json.dump({"until": plan["drawn_until"]}, open(DRAWN, "w", encoding="utf-8"))
        print("drawn until", plan["drawn_until"])


def tag(cal):
    """captions repeat, YouTube titles don't: match on the title, else on the caption"""
    names = {}
    for f in glob.glob(os.path.join(HERE, "content", "*.json")):
        n, c = os.path.basename(f)[:-5], json.load(open(f, encoding="utf-8"))
        k = "reel" if n.startswith("day") else "trial" if n.startswith("trial") else "quote" if n.startswith("quote") else None
        if k:
            names[youtube.title(k, c)] = (n, k)
            names.setdefault(c["caption"], (n, k))
    for g in glob.glob(os.path.join(HERE, "cartoon", "*", "parts.json")):
        s, cfg = os.path.basename(os.path.dirname(g)), json.load(open(g, encoding="utf-8"))
        for n, p in cfg["parts"].items():
            names[youtube.title("series", dict(p, series_fa=cfg["series_fa"], series_en=cfg["series_en"]), int(n))] = (f"{s}{int(n):02d}", "series")
    out = []
    for c in sorted(cal.clips, key=lambda c: c.t):
        t, k = names.get((c.info.get("youtubeData") or {}).get("title")) or names.get(c.info.get("text")) or (None, "promo")
        out.append({"id": c.post["id"], "tehran": c.t.strftime("%Y-%m-%d %H:%M"), "tag": t, "kind": k, "first_line": first_line(c.info),
                    "urls": [x.get("publicUrl") for x in c.post["providers"] if x.get("publicUrl")]})
    print(json.dumps(out, ensure_ascii=False, indent=0))


def main():
    a, opt = sys.argv[1:], {}
    for k in ("--out", "--seed", "--now", "--spread", "--most", "--games"):
        if k in a:
            i = a.index(k)
            opt[k[2:]] = a[i + 1]
            del a[i:i + 2]
    series = "--series" in a
    a = [x for x in a if x != "--series"]
    if len(a) < 2 or a[0] not in ("show", "check", "place", "draw", "mirror", "verify", "tag"):
        raise SystemExit(__doc__)
    now = datetime.strptime(opt["now"], "%Y-%m-%d %H:%M").replace(tzinfo=TEHRAN) if "now" in opt else datetime.now(TEHRAN)
    seed = int(opt.get("seed") or random.SystemRandom().randrange(10 ** 6))
    cmd, rest = a[0], a[1:]
    first = json.load(open(rest.pop(0), encoding="utf-8")) if cmd in ("place", "verify") else None
    cal = Calendar(load(rest), now, random.Random(seed))
    if cmd == "show":
        return show(cal)
    if cmd == "tag":
        return tag(cal)
    if cmd == "verify":
        return verify(first, cal)
    new, until, twins = [], None, None
    if cmd == "mirror":
        if "games" not in opt:
            raise SystemExit("mirror needs --games <saved posts of brand 9456960>")
        there = {p["uuid"]: p for f in opt["games"].split(",") for p in json.load(open(f, encoding="utf-8"))["data"]}
        twins = mirror(cal, [Clip(p, tehran(p["publicationDate"]), p) for p in there.values() if not p.get("draft")], rest)
    elif cmd == "check":
        check(cal)
    elif cmd == "draw":
        until = draw(cal, int(opt.get("most", 4))).isoformat()
    else:
        new = place(cal, first, "series" if series else "spread" if "spread" in opt else "end", int(opt.get("spread", 0)))
    plan = {"seed": seed, "move": twins[0] if twins else moves(cal), "create": twins[1] if twins else creates(new), "notes": cal.notes}
    if until:
        plan["drawn_until"] = until
    if "out" in opt:
        json.dump(plan, open(opt["out"], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"seed {seed}: {len(plan['move'])} to move, {len(plan['create'])} to create" + ("" if plan["move"] or plan["create"] else " (nothing to do)"))
    for x in plan["move"] + plan["create"]:
        print(f"  {x.get('from', 'new'):16} -> {x['to']}  {x['label']}")
    for n in plan["notes"]:
        print("note:", n)


if __name__ == "__main__":
    main()

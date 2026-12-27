"""overview.py : one PDF with every planned post (three pictures a day, times, titles) and one text file with all captions -> /home/claude/v3/send/"""
import json, glob, os, io, subprocess, datetime as D, sys, re
import cv2, numpy as np
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
S = '/home/claude/english-dya-media/'; O = '/home/claude/v3/send/'; TH = '/home/claude/q2/th/'; os.makedirs(TH, exist_ok=True)
FB = '/usr/share/fonts/truetype/google-fonts/'
for n, q in (('SemiBold', 'Bold'), ('Medium', 'Medium')): pdfmetrics.registerFont(TTFont('P' + n, FB + f'Poppins-{q}.ttf'))
INK, ORG, GREY, BG, LINE = '#16314f', '#d64e12', '#5b6b7b', '#f4f7f9', '#cdd9e2'
A, Z = D.date(2026, 12, 27), D.date(2027, 5, 3); days = [A + D.timedelta(i) for i in range((Z - A).days + 1)]; W = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']; MO = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']; dl = lambda d: f'{W[d.weekday()]}, {d.day} {MO[d.month - 1]} {d.year}'
X = json.load(open('/home/claude/q2/ig/cur.json')); by = {}
for u, p in X.items(): by.setdefault(p['date'][:10], {})[p['date'][11:16]] = p
ep = {r['date'][:10]: r for r in json.load(open(S + 'episodes.json')) if r.get('date')}; fg = {r['date'][:10]: r for r in json.load(open(S + 'figures.json')) if r.get('date')}
cl = {r['n']: r for r in json.load(open(S + 'clips3d.json')) + json.load(open(S + 'studio/site3d/cutaways.json'))}


def thumb(kind, key, src, w, h, at=1.0):
    f = f'{TH}{kind}{key}.jpg'
    if os.path.exists(f) and os.path.getmtime(f) > os.path.getmtime(src): return f
    if src.endswith('.mp4'):
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', str(at), '-i', src, '-frames:v', '1', '/tmp/th.png'], check=True); m = cv2.imread('/tmp/th.png')
    else: m = cv2.imread(src)
    cv2.imwrite(f, cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA), [1, 74]); return f


rows, miss = [], []
for d in days:
    k = d.isoformat(); P = by.get(k, {}); n3 = (d - D.date(2026, 12, 26)).days + 1; T = sorted(P)
    if len(T) != 3 or T[0] != '09:00' or T[1] != '11:00': miss.append((k, T)); continue
    e, c, g = ep[k], cl[n3], fg[k]; q = glob.glob(f"{S}studio/episodes/{e['n']}_*/build/final.mp4"); r = glob.glob(f"{S}studio/figures/{g['id'][1:]}_*/build/figure.png")
    s_ = thumb('s', e['n'], q[0], 290, 516) if q else None; c_ = thumb('c', n3, f'/home/claude/v3/covers/{n3}.jpg', 290, 516); g_ = thumb('f', g['id'], r[0], 413, 516) if r else None
    if not s_: miss.append((k, 'no Short picture', e['n']))
    if not g_: miss.append((k, 'no figure picture', g['id']))
    rows.append((d, [(T[0], 'Short', e['title'], s_, .5625), (T[1], '3D clip', c['title'], c_, .5625), (T[2], 'Figure', g['title'], g_, .8)], [P[t] for t in T]))
print(len(rows), 'days;', miss)
PW, PH, M = 540, 960, 22; c = canvas.Canvas(O + 'GeoWorks_plan.pdf', pagesize=(PW, PH), pageCompression=1); c.setTitle('GeoWorks: all planned posts'); c.setAuthor('GeoWorks')
def wrap(t, font, size, w):
    L = ['']
    for q in t.split():
        if pdfmetrics.stringWidth((L[-1] + ' ' + q).strip(), font, size) > w and L[-1]: L.append(q)
        else: L[-1] = (L[-1] + ' ' + q).strip()
    return L
def page(first, no, n):
    c.setFillColor(BG); c.rect(0, 0, PW, PH, 0, 1); c.setFillColor(GREY); c.setFont('PMedium', 9); c.drawRightString(PW - M, 14, f'{no} / {n}'); y = PH - 24
    if first:
        logo = '/home/claude/v3/brand/top.png'; i = cv2.imread(logo, -1); h = 40; w = h * i.shape[1] / i.shape[0]; c.drawImage(logo, M, PH - 24 - h, w, h, mask='auto'); c.setFillColor(INK); c.setFont('PSemiBold', 21); c.drawString(M, PH - 92, 'All planned posts'); c.setFont('PMedium', 12); c.setFillColor(GREY); c.drawString(M, PH - 112, f'{days[0].day} {MO[days[0].month - 1]} {days[0].year} to {days[-1].day} {MO[days[-1].month - 1]} {days[-1].year}, three a day'); c.drawString(M, PH - 129, 'The same post at the same time on LinkedIn and Instagram (times in Italy)'); y = PH - 150
    return y
H = 222; pages = [[]]; room = 3
for r in rows:
    if len(pages[-1]) == 4: pages.append([])
    pages[-1].append(r)
for no, L in enumerate(pages, 1):
    y = page(no == 1, no, len(pages)); H = (y - 26) / 4
    for d, it, _ in L:
        c.setStrokeColor(LINE); c.setLineWidth(.7); c.line(M, y, PW - M, y); c.setFillColor(INK); c.setFont('PSemiBold', 13); c.drawString(M, y - 18, dl(d)); h = min(188, H - 36); x = M; top = y - 27
        for t, kind, title, pic, ar in it:
            w = h * ar
            if pic: c.drawImage(ImageReader(pic), x, top - h, w, h)
            x += w + 7
        x += 3; ty = top - 9
        for t, kind, title, pic, ar in it:
            c.setFillColor(ORG); c.setFont('PSemiBold', 8.6); c.drawString(x, ty, f'{t}  {kind}'); ty -= 11.5; c.setFillColor(INK); c.setFont('PMedium', 8.8)
            for q in wrap(title, 'PMedium', 8.8, PW - M - x): c.drawString(x, ty, q); ty -= 11.2
            ty -= 9
        y -= H
    c.showPage()
c.save(); print('pages', len(pages), os.path.getsize(O + 'GeoWorks_plan.pdf') // 1024, 'KB')
T = [f'GeoWorks on LinkedIn and Instagram: all captions from {days[0].day} {MO[days[0].month - 1]} {days[0].year} to {days[-1].day} {MO[days[-1].month - 1]} {days[-1].year}', 'Three posts a day: Short 09:00, 3D clip 11:00, figure in the afternoon. Times are Europe/Rome. Both pages get the same text.', '']
for d, it, P in rows:
    T += ['=' * 60, dl(d), '=' * 60, '']
    for (t, kind, *_), p in zip(it, P): T += [f'--- {t}  {kind} ---', '', p['text'].strip(), '']
open(O + 'GeoWorks_LinkedIn_texts.txt', 'w').write('\n'.join(T)); print(len(T), 'lines', os.path.getsize(O + 'GeoWorks_LinkedIn_texts.txt') // 1024, 'KB')

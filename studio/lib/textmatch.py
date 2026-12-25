"""Compare a script line with what the recogniser heard, ignoring how numbers and a few homophones are written."""
import re, difflib
ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS = '_ _ twenty thirty forty fifty sixty seventy eighty ninety'.split()
SAME = {'too': 'two', 'course': 'coarse', 'terzagi': 'terzaghi', 'carl': 'karl', 'alan': 'allen', 'osborn': 'osborne', 'osbourne': 'osborne', 'parked': 'park', 'tons': 'tonnes', 'ton': 'tonne', 'break': 'brake', 'breaks': 'brakes', 'poor': 'pore', 'pour': 'pore', 'metres': 'meters', 'metre': 'meter', 'ok': 'okay',
        'kg': 'kilograms', 'mm': 'millimeters', 'cm': 'centimeters', 'km': 'kilometers', 'kpa': 'kilopascals', 'mpa': 'megapascals', 'kn': 'kilonewtons'}   # units the recogniser abbreviates
def words(n):
    n = int(n)
    if n < 20: return ONES[n]
    if n < 100: return TENS[n // 10] + ('' if n % 10 == 0 else ' ' + ONES[n % 10])
    if n < 1000: return ONES[n // 100] + ' hundred' + ('' if n % 100 == 0 else ' ' + words(n % 100))
    return words(n // 1000) + ' thousand' + ('' if n % 1000 == 0 else ' ' + words(n % 1000))
def norm(t):
    t = t.lower().replace('%', ' percent ').replace('-', ' ').replace('’', "'")
    t = re.sub(r'\[[^\]]*\]|\([^)]*\)', ' ', t)                       # recogniser tags such as [BUZZER]
    t = re.sub(r"\b(1[1-9]\d0)'?s\b", r'\1', t)                         # 1890s -> 1890, and below: eighteen nineties = 1890, eighteen eighty five = 1885
    t = re.sub(r'(\d)([a-z])', r'\1 \2', t)                           # 190mm -> 190 mm
    t = re.sub(r'(\d+)\.(\d+)', lambda m: words(m.group(1)) + ' point ' + ' '.join(ONES[int(c)] for c in m.group(2)), t)
    t = re.sub(r'\d+', lambda m: words(m.group(0)) if len(m.group(0)) < 7 else m.group(0), t.replace(',', ''))
    t = re.sub(r'\band a half\b', 'point five', t)                     # two and a half = 2.5
    t = re.sub(r'\bits\b', 'it is', t)                                 # its and it's sound the same
    t = re.sub(r"'s\b|'re\b|'ve\b|n't\b", lambda m: {"'s": ' is', "'re": ' are', "'ve": ' have', "n't": ' not'}[m.group(0)], t)
    t = re.sub(r'\b(eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen) hundred\b', lambda m: 'one thousand ' + ONES[ONES.index(m.group(1)) - 10] + ' hundred', t)   # twelve hundred = 1200
    t = re.sub(r'\b(eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen) (twent|thirt|fort|fift|sixt|sevent|eight|ninet)(y|ies)\b', lambda m: 'one thousand ' + ONES[ONES.index(m.group(1)) - 10] + ' hundred ' + m.group(2) + 'y', t)
    t = re.sub(r'\b(?:[b-hj-z] )+[b-hj-z]\b', lambda m: m.group(0).replace(' ', ''), re.sub(r'\s+', ' ', re.sub(r'[^a-z ]', ' ', t)))   # C B R = CBR
    toks = t.split()
    return [SAME.get(w, w) for w in toks if w not in ('a', 'the', 'and')]
def match(expected, heard):
    a, b = norm(expected), norm(heard)
    if not a and not b: return 1.0
    if ''.join(a) == ''.join(b): return 1.0                            # lake side = lakeside
    return round(difflib.SequenceMatcher(None, a, b).ratio(), 3)

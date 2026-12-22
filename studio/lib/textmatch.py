"""Compare a script line with what the recogniser heard, ignoring how numbers and a few homophones are written."""
import re, difflib
ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS = '_ _ twenty thirty forty fifty sixty seventy eighty ninety'.split()
SAME = {'poor': 'pore', 'pour': 'pore', 'metres': 'meters', 'metre': 'meter', 'ok': 'okay',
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
    t = re.sub(r'(\d+)\.(\d+)', lambda m: words(m.group(1)) + ' point ' + ' '.join(ONES[int(c)] for c in m.group(2)), t)
    t = re.sub(r'\d+', lambda m: words(m.group(0)) if len(m.group(0)) < 7 else m.group(0), t.replace(',', ''))
    t = re.sub(r"'s\b|'re\b|'ve\b|n't\b", lambda m: {"'s": ' is', "'re": ' are', "'ve": ' have', "n't": ' not'}[m.group(0)], t)
    toks = re.sub(r'[^a-z ]', ' ', t).split()
    return [SAME.get(w, w) for w in toks if w not in ('a', 'the', 'and')]
def match(expected, heard):
    a, b = norm(expected), norm(heard)
    return round(difflib.SequenceMatcher(None, a, b).ratio(), 3) if a or b else 1.0

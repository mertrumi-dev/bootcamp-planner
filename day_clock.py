import datetime as _d
import calendar_plan as C
from templates import DAY, WEEK_TEMPLATES

SLOT, GAP, MEAL = 60, 15, 45
WINDOW = {0: (540, 1380), 1: (540, 1380), 2: (540, 1380), 3: (540, 1380), 4: (540, 1380), 5: (570, 1350), 6: (570, 1350)}
MEALS = ((705, 840), (1110, 1230))
LABS = {0: ("lab_default", (540, 720)), 3: ("lab2_default", (540, 720))}

def to_min(t):
    h, m = t.strip().split(":")
    return int(h) * 60 + int(m)

def rng(t):
    a, b = t.replace("-", "–").split("–")
    return to_min(a), to_min(b)

def hhmm(m):
    return f"{m // 60:02d}:{m % 60:02d}"

def _ceil15(m):
    return -(-m // 15) * 15

def day_of(d):
        for x in C.CAL:
        if x['start'] <= d < x['start'] + _d.timedelta(days=7):
            return x, WEEK_TEMPLATES[x['template']][d.weekday()]
    return None, None

def busy_on(d, with_us=False):
        x, pat = day_of(d)
    if pat is None: return []
    kinds = {"bc", "wr", "uni"} | ({"us"} if with_us else set())
    pre_bc = d < C.BY_N[1]['start']
    busy = [rng(b['time']) for b in DAY[pat] if b['kind'] in kinds and b.get('time') and "–" in b['time'].replace("-", "–")
            and not (pre_bc and b['kind'] == 'bc' and b.get('role') == 'maint')]
    lab = LABS.get(d.weekday())
    if lab and x.get(lab[0]) and d not in C.HOLIDAYS: busy.append(lab[1])
    return sorted(busy)

def _first_free(busy, lo, hi, length, start_from):
    t = _ceil15(max(lo, start_from))
    while t + length <= hi:
        clash = next((b for b in busy if b[0] < t + length and t < b[1]), None)
        if not clash: return t
        t = _ceil15(clash[1])
    return None

def free_slots(d, with_us=False):
        busy = busy_on(d, with_us)
    lo, hi = WINDOW[d.weekday()]
    first = d == C.PLAN_START
    if first: lo = C.PLAN_START_MIN
    for a, b in (() if first else MEALS):
        t = _first_free(busy, a, b + MEAL, MEAL, a)
        if t is not None: busy = sorted(busy + [(t, t + MEAL)])
    out = []
    t = lo
    while True:
        t = _first_free(busy, lo, hi, SLOT, t)
        if t is None: return out
        out.append(t)
        t += SLOT + GAP


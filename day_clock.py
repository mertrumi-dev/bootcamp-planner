# -*- coding: utf-8 -*-
"""Günün saat düzeni (Kaan, 8 Ekim 2026: "saat saat düzeni geri getir, saatleri ben değiştirebileyim").
Şablondaki ders (uni), bootcamp (bc) ve haftalık değerlendirme (wr) saatleri sabittir. Telafi görevleri günün boş
saatlerine 60 dk + 15 dk mola olarak yerleşir; öğle ve akşam yemeği için 45 dk ayrılır. studyhub'da Kaan her görevin
saatini değiştirebilir (bu yalnızca planın önerisidir)."""
import datetime as _d
import calendar_plan as C
from templates import DAY, WEEK_TEMPLATES

SLOT, GAP, MEAL = 60, 15, 45
WINDOW = {0: (540, 1380), 1: (540, 1380), 2: (540, 1380), 3: (540, 1380), 4: (540, 1380), 5: (570, 1350), 6: (570, 1350)}  # 09:00–23:00, hafta sonu 09:30–22:30
MEALS = ((705, 840), (1110, 1230))           # yemek bu aralıklarda başlar: öğle 11:45–14:00, akşam 18:30–20:30
LABS = {0: ("lab_default", (540, 720)), 3: ("lab2_default", (540, 720))}   # Fizik I Lab Pzt, Fizik II Lab Per 09:00–12:00

def to_min(t):
    h, m = t.strip().split(":"); return int(h) * 60 + int(m)

def rng(t):
    a, b = t.replace("-", "–").split("–"); return to_min(a), to_min(b)

def hhmm(m):
    return f"{m // 60:02d}:{m % 60:02d}"

def _ceil15(m):
    return -(-m // 15) * 15

def day_of(d):
    """(takvim haftası, şablon gün deseni) ya da plan dışıysa (None, None)."""
    for x in C.CAL:
        if x['start'] <= d < x['start'] + _d.timedelta(days=7):
            return x, WEEK_TEMPLATES[x['template']][d.weekday()]
    return None, None

def busy_on(d, with_us=False):
    """O günün dolu aralıkları: dersler (+ lab haftasında lab), bootcamp, haftalık değerlendirme (+ istenirse tekrar/hazırlık)."""
    x, pat = day_of(d)
    if pat is None: return []
    kinds = {"bc", "wr", "uni"} | ({"us"} if with_us else set())
    pre_bc = d < C.BY_N[1]['start']                      # bootcamp başlamadan kamp "koruma" bloğu yok (export.py)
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
    """Telafi için boş saatler (başlangıç dakikası listesi), yemekler ayrıldıktan sonra."""
    busy = busy_on(d, with_us)
    lo, hi = WINDOW[d.weekday()]
    first = d == C.PLAN_START and C.PLAN_START_MIN > 0     # plan günün ortasında başladıysa
    if first: lo = C.PLAN_START_MIN                      # ilk gün akşam başlar; yemek öncesinde
    for a, b in (() if first else MEALS):                                   # yemek: aralıkta ilk boş 45 dk
        t = _first_free(busy, a, b + MEAL, MEAL, a)
        if t is not None: busy = sorted(busy + [(t, t + MEAL)])
    out = []; t = lo
    while True:
        t = _first_free(busy, lo, hi, SLOT, t)
        if t is None: return out
        out.append(t); t += SLOT + GAP

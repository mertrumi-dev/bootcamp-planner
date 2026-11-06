# -*- coding: utf-8 -*-
"""Takvim: 15 Ekim 2026 Perşembe'den itibaren (Kaan, 15 Ekim 2026: "15 ekim ilk gün yapalım") her takvim haftası ya bir İÇERİK haftası (40 bootcamp haftasından biri)
ya da bir KAMP haftasıdır (vize/final öncesi 2 hafta + sınav haftaları: bootcamp durur, yalnızca üniversite).

Kural (Kaan, 29 Eylül 2026): "vize ve finallerin 2 hafta öncesini tamamen bootcamp durdurup derslere ayır;
bootcamp'ten kısma, yalnızca kampa sok". Kamp = sınav döneminden önceki 2 tam hafta + sınav dönemi haftaları.
ABÜ 2026–27 resmi takvimi: güz vize 31 Ekim–8 Kasım · dersler 25 Aralık'ta biter · güz final 4–17 Ocak ·
bahar 22 Şubat · bahar vize 10–18 Nisan · dersler 4 Haziran'da biter · bahar final 5–18 Haziran."""
import datetime as _dt

START = _dt.date(2026, 9, 28)          # takvim haftası 1 (Pazartesi); kamp numaraları buna göre sabit
# 21 Ekim 2026 (Kaan): "hiçbir telafi yapmadım, sistemi tamamen sıfırla; 21 Ekim Çarşamba 18.30 vize kampı başlıyor, CS 1011 dahil
# derslerden hiçbir şey bilmeyen bir öğrenciyi 2 haftalık vize kampına sokuyoruz; ders ders ilerle, bir ders bitmeden diğerine geçme".
# Plan artık vize kampıyla başlar (takvim haftası 4'ün Çarşamba akşamı); telafi kuyruğu kalktı, yerine uni_sync.camp_queue geldi.
# Eski not: Plan 15 Ekim Perşembe başlar (Kaan, 15 Ekim 2026: "15 ekim ilk gün yapalım"; önceki denemeler 6, 7, 8, 10 ve 14 Ekim; 14 Ekim'de
# yalnızca CS 1011 telafisinin yapıldığını söyledi). Takvim haftası 3'ün Pazartesi–Çarşamba'sı (12–14 Ekim) plan dışı: o haftanın
# şablonu "_START" sürümüdür (Perşembe–Pazar), Hafta 1'in görevleri bu dört güne sığar.
# 23 Ekim 2026 (Kaan): "matematik L1, L2 8.3'e kadar geldim, gerisini yapamadım; 23 Ekim Cuma 21.47 şu an baştan başlat".
# Kamp yine sıfırdan ama Cuma 21:47'de başlar; Matematik I'de hocanın 1. dersi ve 2. dersin 8.2'ye kadarı bitti (uni_sync.MATH_LECTURES).
# 6 Kasım 2026 (Kaan, vizeler bitti): "9 Kasım bootcamp başlat, dersleri durdur, kod yazmayı öğrenelim; ilk haftadan günde 1 saat
# ders çalışacak şekilde program ayarla, tüm program sıfırlansın, ödev yok". Plan Pazartesi 9 Kasım'da bootcamp Hafta 1 ile başlar;
# vize kampı haftaları (takvim 4–6) plan dışında kalır. Ders çalışması günde 1 saat (templates.DAY, uni_sync.unistudy_fall).
PLAN_START = _dt.date(2026, 11, 9)
PLAN_START_MIN = 0                     # ilk gün normal başlar
# Telafi kuyruğu 21 Ekim 2026'da kaldırıldı; plan güz vize kampıyla başlar (uni_sync.camp_queue_days: ders ders, sıfırdan).
# Lab haftaları (Kaan, 8 Ekim 2026): iki lab ayrı sırayla, iki haftada bir.
#   Fizik I Lab (Pzt, PHYL 1001): 5 Ekim yapıldı → çift numaralı takvim haftaları (5, 19 Ekim, 2 Kasım ...)  → lab_default
#   Fizik II Lab (Per, PHYL 1002): 1 Ekim yapıldı → tek numaralı takvim haftaları (1, 15, 29 Ekim ...)      → lab2_default
LAB_PARITY = 0
LAB2_PARITY = 1
TRM = ['Ocak', 'Şubat', 'Mart', 'Nisan', 'Mayıs', 'Haziran', 'Temmuz', 'Ağustos', 'Eylül', 'Ekim', 'Kasım', 'Aralık']

# Kamp haftaları: takvim haftası numarası -> (sınav türü, dönem, kamp içi sıra, toplam, ders var mı, sınav haftası mı)
CAMPS = {
    4:  ("vize", "fall", 1, 3, True, False),   # 19–25 Ekim
    5:  ("vize", "fall", 2, 3, True, False),   # 26 Ekim – 1 Kasım (29 Ekim tatil; vize 31 Ekim Cts başlar)
    6:  ("vize", "fall", 3, 3, False, True),   # 2–8 Kasım (vize haftası)
    13: ("final", "fall", 1, 4, True, False),  # 21–27 Aralık (dersler 25 Aralık'ta biter)
    14: ("final", "fall", 2, 4, False, False), # 28 Aralık – 3 Ocak (ders yok, 1 Ocak tatil)
    15: ("final", "fall", 3, 4, False, True),  # 4–10 Ocak
    16: ("final", "fall", 4, 4, False, True),  # 11–17 Ocak
    27: ("vize", "spring", 1, 3, True, False), # 29 Mart – 4 Nisan
    28: ("vize", "spring", 2, 3, True, False), # 5–11 Nisan (vize 10 Nisan Cts başlar)
    29: ("vize", "spring", 3, 3, False, True), # 12–18 Nisan
    35: ("final", "spring", 1, 4, True, False),# 24–30 Mayıs
    36: ("final", "spring", 2, 4, True, False),# 31 Mayıs – 6 Haziran (dersler 4 Haziran'da biter, final 5 Haziran Cts)
    37: ("final", "spring", 3, 4, False, True),# 7–13 Haziran
    38: ("final", "spring", 4, 4, False, True),# 14–20 Haziran
}

HOLIDAYS = {  # tarih -> ad
    _dt.date(2026, 10, 29): "Cumhuriyet Bayramı", _dt.date(2027, 1, 1): "Yılbaşı",
    _dt.date(2027, 3, 8): "Ramazan Bayramı", _dt.date(2027, 3, 9): "Ramazan Bayramı", _dt.date(2027, 3, 10): "Ramazan Bayramı", _dt.date(2027, 3, 11): "Ramazan Bayramı",
    _dt.date(2027, 4, 23): "23 Nisan Ulusal Egemenlik ve Çocuk Bayramı", _dt.date(2027, 5, 1): "1 Mayıs Emek ve Dayanışma Günü",
    _dt.date(2027, 5, 15): "Kurban Bayramı", _dt.date(2027, 5, 16): "Kurban Bayramı", _dt.date(2027, 5, 17): "Kurban Bayramı", _dt.date(2027, 5, 18): "Kurban Bayramı", _dt.date(2027, 5, 19): "19 Mayıs Gençlik ve Spor Bayramı",
    _dt.date(2027, 7, 15): "15 Temmuz Demokrasi Bayramı", _dt.date(2027, 8, 30): "30 Ağustos Zafer Bayramı",
}

def semester_of(c):
    """fall: 1–16 (ders 1–13), break: 17–21, spring: 22–38, summer: 39–50, year2: 51+"""
    if c <= 16: return "fall"
    if c <= 21: return "break"
    if c <= 38: return "spring"
    if c <= 50: return "summer"
    return "year2"

def uni_week_of(c):
    s = semester_of(c)
    if s == "fall": return c + 2          # takvim 1 = üni W3 (güz 14 Eylül'de başladı)
    if s == "spring": return c - 21       # takvim 22 = bahar W1
    return None

def has_classes(c):
    s = semester_of(c)
    if s == "fall": return c <= 13
    if s == "spring": return c <= 36
    return False

def week_dates(c):
    st = START + _dt.timedelta(days=7 * (c - 1))
    return st, st + _dt.timedelta(days=6)

def date_str(c):
    a, b = week_dates(c)
    if a.month == b.month: return f"{a.day} – {b.day} {TRM[b.month-1]} {b.year}"
    if a.year == b.year: return f"{a.day} {TRM[a.month-1]} – {b.day} {TRM[b.month-1]} {b.year}"
    return f"{a.day} {TRM[a.month-1]} {a.year} – {b.day} {TRM[b.month-1]} {b.year}"

def holidays_in(c):
    a, _ = week_dates(c)
    return {(a + _dt.timedelta(days=i)).weekday(): HOLIDAYS[a + _dt.timedelta(days=i)] for i in range(7) if (a + _dt.timedelta(days=i)) in HOLIDAYS}

def content_template(c, n):
    """İçerik haftası n takvim haftası c'ye düşünce kullanılacak hafta şablonu."""
    s = semester_of(c); hol = holidays_in(c)
    if s == "fall":
        t = "FALL_A" if n <= 7 else "FALL_B"
        return t + "_START" if week_dates(c)[0] < PLAN_START else t
    if s in ("break", "summer"):
        return "BREAK_HOL_MON" if 0 in hol else "BREAK"
    if s == "spring":
        if set(hol) == {0, 1, 2, 3}: return "HOL_MON_THU"
        if set(hol) == {0, 1, 2}: return "HOL_MON_WED"
        if set(hol) == {4}: return "HOL_FRI"
        if set(hol) == {5}: return "HOL_SAT"
        if set(hol) == {5, 6}: return "HOL_SAT_SUN"
        return "SPRING_B"
    return "YEAR2"

def camp_template(c):
    exam, sem, idx, total, classes, examweek = CAMPS[c]
    hol = holidays_in(c)
    if week_dates(c)[0] < PLAN_START: return "CAMP_CLASS_START"    # plan haftanın ortasında başlar
    if examweek: return "CAMP_EXAM"
    if not classes: return "CAMP_NOCLASS_HOL_FRI" if 4 in hol else "CAMP_NOCLASS"
    if 3 in hol: return "CAMP_CLASS_HOL_THU"
    return "CAMP_CLASS"

def build():
    """[{c, kind, n|camp, start, end, dates, semester, uni_week, template, holidays, lab_default, lab2_default}]"""
    out = []; n = 0; c = 0
    while n < 40:
        c += 1
        a, b = week_dates(c)
        if b < PLAN_START: continue
        base = dict(c=c, start=a, end=b, dates=date_str(c), semester=semester_of(c), uni_week=uni_week_of(c),
                    holidays=holidays_in(c), classes=has_classes(c), lab_default=(has_classes(c) and c % 2 == LAB_PARITY),
                    lab2_default=(has_classes(c) and c % 2 == LAB2_PARITY))
        if c in CAMPS:
            exam, sem, idx, total, classes, examweek = CAMPS[c]
            base.update(kind="camp", camp=dict(exam=exam, sem=sem, idx=idx, total=total, classes=classes, examweek=examweek,
                        label=f"Kamp {'Güz' if sem=='fall' else 'Bahar'} {'Vize' if exam=='vize' else 'Final'} {idx}/{total}"),
                        template=camp_template(c), camp_no=sum(1 for k in CAMPS if k <= c))
        else:
            n += 1
            base.update(kind="content", n=n, template=content_template(c, n))
        out.append(base)
    return out

CAL = build()
BY_N = {w['n']: w for w in CAL if w['kind'] == 'content'}
BY_C = {w['c']: w for w in CAL}

def badge_for(w):
    if w['kind'] == 'camp':
        cp = w['camp']
        if cp['examweek']: return f"KAMP — {'vize' if cp['exam']=='vize' else 'final'} haftası (bootcamp durdu, yalnızca üniversite)"
        return f"KAMP — {'vize' if cp['exam']=='vize' else 'final'} öncesi {cp['idx']}. hafta (bootcamp durdu, yalnızca üniversite)"
    s = w['semester']; parts = []
    if s == 'fall': parts.append("Güz dönemi" + (" · dersler var" if w['classes'] else ""))
    elif s == 'break': parts.append("Dönem arası (üniversite yok) · tam kapasite")
    elif s == 'spring': parts.append("Bahar dönemi (üniversite blokları güz şablonundan; OBS'ye göre kaydır)")
    elif s == 'summer': parts.append("Yaz (üniversite yok) · tam kapasite")
    else: parts.append("2. sınıf güz — OBS programı çıkınca üniversite bloklarını ekle, bootcamp bloklarını boşluklara kaydır")
    if w['holidays']:
        seen = []
        for d, nm in sorted(w['holidays'].items()):
            dd = w['start'] + _dt.timedelta(days=d); lab = f"{dd.day} {TRM[dd.month-1]}"
            seen.append(lab if nm.startswith(lab) else f"{lab} {nm}")
        parts.append("Tatil: " + ", ".join(seen))
    return " · ".join(parts)

if __name__ == "__main__":
    for w in CAL:
        print(w['c'], w['dates'], w['kind'], w.get('n', w.get('camp', {}).get('label')), w['semester'], w['uni_week'], w['template'], w['holidays'])
    print("Program sonu:", CAL[-1]['end'])

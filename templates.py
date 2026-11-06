# -*- coding: utf-8 -*-
"""Gün ve hafta şablonları. Her bootcamp (bc) slotu haftanın tasks listesinden sırayla doldurulur."""

def BC(time, minutes, role="work", lab=None, note=None):
    return {"kind": "bc", "time": time, "min": minutes, "role": role, "lab": lab, "note": note}

def UNI(time, name):
    return {"kind": "uni", "time": time, "name": name}

def US(time, minutes, key, lab=None):
    # üniversite kendi çalışması; metin week["unistudy"][key] (veya "{gün}.{key}") ya da varsayılan
    return {"kind": "us", "time": time, "min": minutes, "key": key, "lab": lab}

FREE = {"kind": "free"}
WR = {"kind": "wr", "time": "16:00–16:45"}
HOL = {"kind": "holiday"}

LAB_MON = "Lab haftası: sabah Fizik I Lab 09:00–12:00 (PHYL 1001). Bu görevi gün içinde labdan sonra yap."
LAB_MON_US = "Lab haftası (Fizik I Lab 09:00–12:00, PHYL 1001): önce lab raporunu yaz."
LAB_THU_US = "Lab haftası (Fizik II Lab 09:00–12:00, PHYL 1002): önce lab raporunu yaz."
LAB_THU = "Lab haftası: sabah Fizik II Lab 09:00–12:00 (PHYL 1002). Önce lab raporunu yaz, sonra bu görev."

DAY = {
    # Ritim (Kaan, 3 Ekim 2026): hafta içi 2 sa bootcamp; Perşembe 7 saat ders olduğu için bootcamp 1 saat, kalan saat Cumartesiye;
    # hafta sonu ağır bootcamp. Slot sayıları eski şablonla aynı (görevler değişmez).
    # Ders çalışması (Kaan, 6 Kasım 2026: "günde 1 saat hangi derse çalışacağım, günlük ders tekrarı da olabilir, derslere gidicem"):
    # her gün tek 60 dk blok, o günün dersi belli (uni_sync.unistudy_fall / DAY_STUDY). Eskiden günde 2 saat (tekrar + hazırlık).
    "fall_mon_A": [BC("09:30–11:30", 120, lab=LAB_MON),
                   UNI("12:00–14:00", "CS 1011 Bilgisayar Mühendisliğine Giriş ve Etik"),
                   UNI("16:00–17:50", "CS 1001 Programlamaya Giriş I"),
                   US("19:00–20:00", 60, "mon", lab=LAB_MON_US)],
    "fall_mon_B": [BC("09:30–10:30", 60, lab=LAB_MON), BC("10:40–11:40", 60, lab=LAB_MON),
                   UNI("12:00–14:00", "CS 1011 Bilgisayar Mühendisliğine Giriş ve Etik"),
                   UNI("16:00–17:50", "CS 1001 Programlamaya Giriş I"),
                   US("19:00–20:00", 60, "mon", lab=LAB_MON_US)],
    "fall_tue":   [BC("09:30–10:30", 60), BC("10:45–11:45", 60),
                   UNI("14:00–16:00", "PHYS 1002 Fizik II"),
                   US("17:00–18:00", 60, "tue")],
    "fall_wed":   [UNI("11:00–12:00", "PHYS 1002 Fizik II"),
                   BC("13:30–14:30", 60), BC("14:40–15:40", 60),
                   US("16:00–17:00", 60, "wed")],
    "fall_thu":   [UNI("09:00–11:00", "MATH 1001 Matematik I"),
                   UNI("11:00–13:00", "PHYS 1001 Fizik I"),
                   UNI("13:00–16:00", "ENEN 1001 Mühendisler için İngilizce I"),
                   UNI("16:00–16:50", "CS 1001 Programlamaya Giriş I"),
                   US("17:30–18:30", 60, "thu", lab=LAB_THU_US),
                   BC("20:15–21:15", 60, note="Uzun ders günü: bootcamp 1 saat, kalan 1 saat Cumartesi bloğunda")],
    "fall_fri":   [UNI("09:00–11:00", "MATH 1001 Matematik I"),
                   UNI("11:00–12:00", "PHYS 1001 Fizik I"),
                   UNI("14:00–15:50", "CS 1001 Programlamaya Giriş I"),
                   BC("16:30–17:30", 60), BC("17:40–18:40", 60),
                   US("19:00–20:00", 60, "fri")],
    "fall_sat_A": [BC("09:30–11:30", 120), BC("11:45–13:45", 120), US("17:00–18:00", 60, "sat"), FREE],
    "fall_sat_B": [BC("09:30–11:30", 120), BC("11:45–13:45", 120), BC("14:30–16:30", 120), US("17:00–18:00", 60, "sat"), FREE],
    "fall_sun":   [BC("10:00–11:30", 90, role="review"), BC("11:45–12:45", 60, role="check"),
                   US("14:00–15:00", 60, "sun"), WR],
    # Sınav haftası (Exam Mode): bootcamp bakım düzeyi, üniversite öncelikli
    "exam_day":   [BC("09:00–10:00", 60, role="maint", note="Sınav saatine göre kaydır; sınav günü sınav sonrasına al"),
                   US("10:30–12:00", 90, "exam1"), US("13:30–15:00", 90, "exam2"), US("16:00–17:30", 90, "exam3"), FREE],
    "exam_sun":   [BC("10:00–11:00", 60, role="review"), US("14:00–16:00", 120, "exam1"), WR],
    # Ders yok, final öncesi hafta
    "prefinal":   [BC("09:30–11:00", 90), BC("11:20–12:30", 70),
                   US("14:00–15:30", 90, "exam1"), US("16:00–17:30", 90, "exam2"), FREE],
    # Dönem arası / yaz: üniversite yok
    "break_3":    [BC("09:30–11:00", 90), BC("11:20–12:30", 70), BC("14:00–15:30", 90), FREE],
    "break_2":    [BC("09:30–11:00", 90), BC("11:20–12:30", 70), FREE],
    "break_sat":  [BC("09:30–11:00", 90), BC("11:20–12:50", 90), FREE],
    "break_sun":  [BC("10:00–11:30", 90, role="review"), BC("11:45–12:45", 60, role="check"), WR],
    # Resmi tatil günü
    "holiday":    [HOL, BC("10:00–11:30", 90), FREE],
    # ---- KAMP günleri: bootcamp durur; yalnızca 20 dk "koruma" bloğu (retrieval, kod yazma yok) ----
    "camp_mon":   [US("09:30–11:00", 90, "c1", lab=LAB_MON_US),
                   UNI("12:00–14:00", "CS 1011 Bilgisayar Mühendisliğine Giriş ve Etik"),
                   US("14:30–15:30", 60, "c2"),
                   UNI("16:00–17:50", "CS 1001 Programlamaya Giriş I"),
                   US("19:00–20:30", 90, "c3"), BC("20:40–21:00", 20, role="maint")],
    "camp_tue":   [US("09:30–11:00", 90, "c1"), US("11:20–12:50", 90, "c2"),
                   UNI("14:00–16:00", "PHYS 1002 Fizik II"),
                   US("16:30–18:00", 90, "c3"), BC("18:10–18:30", 20, role="maint"), FREE],
    "camp_wed":   [US("09:00–10:30", 90, "c1"), UNI("11:00–12:00", "PHYS 1002 Fizik II"),
                   US("13:30–15:00", 90, "c2"), US("15:30–17:00", 90, "c3"), BC("17:10–17:30", 20, role="maint"), FREE],
    "camp_thu":   [UNI("09:00–11:00", "MATH 1001 Matematik I"),    # 21 Ekim 2026 düzeltme: Perşembe 09–11 Matematik dersi var (eskiden boş sanılıyordu)
                   UNI("11:00–13:00", "PHYS 1001 Fizik I"),
                   UNI("13:00–16:00", "ENEN 1001 Mühendisler için İngilizce I"),
                   UNI("16:00–16:50", "CS 1001 Programlamaya Giriş I"),
                   US("17:30–19:00", 90, "c2", lab=LAB_THU_US), BC("19:10–19:30", 20, role="maint"), FREE],
    "camp_fri":   [UNI("09:00–11:00", "MATH 1001 Matematik I"), UNI("11:00–12:00", "PHYS 1001 Fizik I"),
                   US("12:30–13:45", 75, "c1"), UNI("14:00–15:50", "CS 1001 Programlamaya Giriş I"),
                   US("16:15–17:45", 90, "c2"), BC("18:00–18:20", 20, role="maint"), FREE],
    "camp_sat":   [US("09:30–11:00", 90, "c1"), US("11:20–12:50", 90, "c2"), US("14:00–15:30", 90, "c3"), BC("15:40–16:00", 20, role="maint"), FREE],
    "camp_sun":   [US("10:00–11:30", 90, "c1"), US("11:45–13:15", 90, "c2"), US("14:30–16:00", 90, "c3"), BC("16:50–17:10", 20, role="review"), WR],
    # ders yok (final öncesi / sınav haftası): günde 4 blok; sınav günü sınav saatine göre kaydır
    "camp_exam":  [US("09:00–10:30", 90, "c1"), US("11:00–12:30", 90, "c2"), US("14:00–15:30", 90, "c3"), US("16:00–17:30", 90, "c4"), BC("17:40–18:00", 20, role="maint"), FREE],
    "camp_start": [],      # plan başlangıç günü (23 Ekim Cuma 21:47): yalnızca vize kampı kuyruğu (uni_sync.camp_queue)
    "camp_hol":   [HOL, US("10:00–11:30", 90, "c1"), US("14:00–15:30", 90, "c2"), BC("15:40–16:00", 20, role="maint"), FREE],
    # dönem arası, Pazartesi tatil (30 Ağustos gibi)
    "break_hol":  [HOL, BC("10:00–11:30", 90), FREE],
}

DAYNAMES = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"]

WEEK_TEMPLATES = {
    "FALL_A":  ["fall_mon_A", "fall_tue", "fall_wed", "fall_thu", "fall_fri", "fall_sat_A", "fall_sun"],
    "FALL_B":  ["fall_mon_B", "fall_tue", "fall_wed", "fall_thu", "fall_fri", "fall_sat_B", "fall_sun"],
    # Planın ilk haftası (15 Ekim Perşembe başlar): Pazartesi–Çarşamba plan dışı (None), Hafta 1 Perşembe–Pazar'a sığar
    "FALL_A_START": [None, None, None, "fall_thu", "fall_fri", "fall_sat_A", "fall_sun"],
    "FALL_B_START": [None, None, None, "fall_thu", "fall_fri", "fall_sat_B", "fall_sun"],
    "VIZE_LITE_HOL": ["fall_mon_A", "fall_tue", "fall_wed", "holiday", "fall_fri", "exam_day", "exam_sun"],
    "EXAM":    ["exam_day"] * 6 + ["exam_sun"],
    "EXAM_SAT_FREE": ["exam_day"] * 5 + ["break_sat", "break_sun"],
    "PREFINAL":["prefinal", "prefinal", "prefinal", "prefinal", "holiday", "prefinal", "break_sun"],
    "BREAK":   ["break_3", "break_3", "break_2", "break_2", "break_2", "break_sat", "break_sun"],
    "SPRING_B":["fall_mon_B", "fall_tue", "fall_wed", "fall_thu", "fall_fri", "fall_sat_B", "fall_sun"],
    "HOL_MON_THU": ["break_3", "break_3", "break_2", "break_2", "fall_fri", "fall_sat_B", "fall_sun"],
    "VIZE_LITE": ["fall_mon_B", "fall_tue", "fall_wed", "fall_thu", "fall_fri", "exam_day", "exam_sun"],
    "HOL_FRI": ["fall_mon_B", "fall_tue", "fall_wed", "fall_thu", "holiday", "fall_sat_B", "fall_sun"],
    "HOL_SAT": ["fall_mon_B", "fall_tue", "fall_wed", "fall_thu", "fall_fri", "holiday", "fall_sun"],
    "HOL_SAT_SUN": ["fall_mon_B", "fall_tue", "fall_wed", "fall_thu", "fall_fri", "holiday", "break_sun"],
    "HOL_MON_WED": ["break_3", "break_3", "break_2", "fall_thu", "fall_fri", "fall_sat_B", "fall_sun"],
    "BREAK_HOL_MON": ["break_hol", "break_3", "break_3", "break_2", "break_2", "break_sat", "break_sun"],
    "YEAR2":   ["break_2", "break_2", "break_2", "break_2", "break_2", "break_sat", "break_sun"],
    # Kamp şablonları
    "CAMP_CLASS": ["camp_mon", "camp_tue", "camp_wed", "camp_thu", "camp_fri", "camp_sat", "camp_sun"],
    "CAMP_CLASS_START": [None, None, None, None, "camp_start", "camp_sat", "camp_sun"],    # 23 Ekim 2026: plan Cuma 21:47 başlar
    "CAMP_CLASS_HOL_THU": ["camp_mon", "camp_tue", "camp_wed", "camp_hol", "camp_fri", "camp_sat", "camp_sun"],
    "CAMP_NOCLASS": ["camp_exam"] * 6 + ["camp_sun"],
    "CAMP_NOCLASS_HOL_FRI": ["camp_exam"] * 4 + ["camp_hol", "camp_exam", "camp_sun"],
    "CAMP_EXAM": ["camp_exam"] * 6 + ["camp_sun"],
}

def bc_slots(template):
    n = 0
    for d in WEEK_TEMPLATES[template]:
        if d is None:
            continue
        n += sum(1 for b in DAY[d] if b["kind"] == "bc")
    return n

def bc_minutes(template):
    m = 0
    for d in WEEK_TEMPLATES[template]:
        if d is None:
            continue
        m += sum(b["min"] for b in DAY[d] if b["kind"] == "bc")
    return m

def us_minutes(template):
    m = 0
    for d in WEEK_TEMPLATES[template]:
        if d is None:
            continue
        m += sum(b["min"] for b in DAY[d] if b["kind"] == "us")
    return m

# Varsayılan üniversite kendi-çalışma metinleri (hafta içinde override edilebilir)
_EXAM = {
    "exam1": "Sınav çalışması 1: OBS sınav programındaki en yakın ders — konu özeti çıkar + örnek/geçmiş sorular (90 dk)",
    "exam2": "Sınav çalışması 2: ikinci öncelikli ders — problem çözümü, yanlışları listele (90 dk)",
    "exam3": "Sınav çalışması 3: zayıf konular — formül/kavram kartları, kendi kendine test (90 dk)",
}
# Günlük 1 saat ders çalışması (6 Kasım 2026): ders günlerine göre; uni_sync.unistudy_fall haftanın konusu ve videolarıyla doldurur.
US_DEFAULT_FALL = {**_EXAM,
    "mon": "CS 1011 + CS 1001: bugünkü iki dersin tekrarı — ders notunu oku, örnekleri bakmadan yeniden yap (60 dk)",
    "tue": "Fizik II: bugünkü dersin tekrarı — dersteki örnekleri bakmadan çöz + 3 problem (60 dk)",
    "wed": "Fizik II: bugünkü dersin tekrarı — Salı + Çarşamba konusundan 4 problem (60 dk)",
    "thu": "Matematik I: bugünkü dersin tekrarı — dersteki örnekleri bakmadan çöz + 4 problem (60 dk)",
    "fri": "Fizik I: Perşembe + Cuma derslerinin tekrarı — örnekleri bakmadan çöz + 4 problem (60 dk)",
    "sat": "Matematik I: haftanın tekrarı — Perşembe + Cuma konusundan 6 problem (60 dk)",
    "sun": "CS 1001 + İngilizce: haftanın tekrarı — CS 1001 örneklerini bakmadan yaz; İngilizce'de dersteki kalıpla 1 paragraf (60 dk)"}
# Bahar (Şubat 2027): ders adları OBS programı gelince yazılır; şimdilik gün başına 1 saat genel tekrar.
US_DEFAULT_SPRING = {**_EXAM, **{d: "Bugünkü bahar derslerinin tekrarı (ders adı OBS programı gelince yazılacak): ders notunu oku, örnekleri bakmadan çöz + 3 problem (60 dk)"
                                 for d in ("mon", "tue", "wed", "thu", "fri")},
    "sat": "Haftanın tekrarı: bu haftanın en zor bahar dersinden 6 problem (60 dk)",
    "sun": "Haftanın tekrarı: ikinci en zor bahar dersi — örnekleri bakmadan çöz + 4 problem (60 dk)"}
SPRING_UNI_NAME = "Üniversite dersi — bahar programı (OBS'den güncelle; bu saat güz şablonundan)"

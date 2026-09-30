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

LAB_MON = "Lab haftasında bu blok yok: Fizik I Lab 09:00–12:00 (PHYL 1001). Görevi Cumartesi 14:00 bloğuna kaydır."
LAB_MON_US = "Lab haftasında bu blok yok: Fizik I Lab 09:00–12:00 (PHYL 1001); akşam bloğunda lab raporunu yaz."
LAB_THU_US = "Lab haftasında (Fizik II Lab 09:00–12:00, PHYL 1002 — Matematik I ve Fizik I ile çakışır, bölümle teyit et) bu blok labdır; lab raporu akşam bloğuna."
LAB_THU = "Lab haftasında (Fizik II Lab 09:00–12:00, PHYL 1002 — Matematik I ve Fizik I saatleriyle çakışır, bölümle teyit et) bu blokta lab raporu yazılır; bootcamp görevi Cumartesi'ye kayar."

DAY = {
    "fall_mon_A": [BC("09:30–11:00", 90, lab=LAB_MON),
                   UNI("12:00–14:00", "CS 1011 Bilgisayar Mühendisliğine Giriş ve Etik"),
                   US("14:30–15:30", 60, "mon"),
                   UNI("16:00–17:50", "CS 1001 Programlamaya Giriş I"),
                   FREE],
    "fall_mon_B": [BC("09:30–11:00", 90, lab=LAB_MON),
                   UNI("12:00–14:00", "CS 1011 Bilgisayar Mühendisliğine Giriş ve Etik"),
                   US("14:30–15:30", 60, "mon"),
                   UNI("16:00–17:50", "CS 1001 Programlamaya Giriş I"),
                   BC("19:00–20:30", 90)],
    "fall_tue":   [BC("09:30–11:00", 90),
                   UNI("14:00–16:00", "PHYS 1002 Fizik II"),
                   US("16:30–17:30", 60, "tue"),
                   BC("19:00–20:15", 75)],
    "fall_wed":   [BC("09:00–10:30", 90),
                   UNI("11:00–12:00", "PHYS 1002 Fizik II"),
                   BC("13:30–15:00", 90),
                   US("15:30–16:30", 60, "wed"),
                   FREE],
    "fall_thu":   [US("09:00–11:00", 120, "thu"),
                   UNI("11:00–13:00", "PHYS 1001 Fizik I"),
                   UNI("13:00–16:00", "ENEN 1001 Mühendisler için İngilizce I"),
                   UNI("16:00–16:50", "CS 1001 Programlamaya Giriş I"),
                   BC("17:30–18:30", 60, lab=LAB_THU),
                   FREE],
    "fall_fri":   [UNI("09:00–11:00", "MATH 1001 Matematik I"),
                   UNI("11:00–12:00", "PHYS 1001 Fizik I"),
                   BC("12:30–13:45", 75),
                   UNI("14:00–15:50", "CS 1001 Programlamaya Giriş I"),
                   BC("16:15–17:30", 75),
                   FREE],
    "fall_sat_A": [BC("09:30–11:00", 90), BC("11:20–12:50", 90), US("16:00–17:30", 90, "sat"), FREE],
    "fall_sat_B": [BC("09:30–11:00", 90), BC("11:20–12:50", 90), BC("14:00–15:30", 90), US("16:00–17:30", 90, "sat"), FREE],
    "fall_sun":   [BC("10:00–11:30", 90, role="review"), BC("11:45–12:45", 60, role="check"),
                   US("14:00–15:30", 90, "sun"), WR],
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
    "camp_thu":   [US("09:00–11:00", 120, "c1", lab=LAB_THU_US),
                   UNI("11:00–13:00", "PHYS 1001 Fizik I"),
                   UNI("13:00–16:00", "ENEN 1001 Mühendisler için İngilizce I"),
                   UNI("16:00–16:50", "CS 1001 Programlamaya Giriş I"),
                   US("17:30–19:00", 90, "c2"), BC("19:10–19:30", 20, role="maint"), FREE],
    "camp_fri":   [UNI("09:00–11:00", "MATH 1001 Matematik I"), UNI("11:00–12:00", "PHYS 1001 Fizik I"),
                   US("12:30–13:45", 75, "c1"), UNI("14:00–15:50", "CS 1001 Programlamaya Giriş I"),
                   US("16:15–17:45", 90, "c2"), BC("18:00–18:20", 20, role="maint"), FREE],
    "camp_sat":   [US("09:30–11:00", 90, "c1"), US("11:20–12:50", 90, "c2"), US("14:00–15:30", 90, "c3"), BC("15:40–16:00", 20, role="maint"), FREE],
    "camp_sun":   [US("10:00–11:30", 90, "c1"), US("11:45–13:15", 90, "c2"), US("14:30–16:00", 90, "c3"), BC("16:00–16:20", 20, role="review"), WR],
    # ders yok (final öncesi / sınav haftası): günde 4 blok; sınav günü sınav saatine göre kaydır
    "camp_exam":  [US("09:00–10:30", 90, "c1"), US("11:00–12:30", 90, "c2"), US("14:00–15:30", 90, "c3"), US("16:00–17:30", 90, "c4"), BC("17:40–18:00", 20, role="maint"), FREE],
    "camp_hol":   [HOL, US("10:00–11:30", 90, "c1"), US("14:00–15:30", 90, "c2"), BC("15:40–16:00", 20, role="maint"), FREE],
    # dönem arası, Pazartesi tatil (30 Ağustos gibi)
    "break_hol":  [HOL, BC("10:00–11:30", 90), FREE],
}

DAYNAMES = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"]

WEEK_TEMPLATES = {
    "W1":      [None, "fall_tue", "fall_wed", "fall_thu", "fall_fri", "fall_sat_A", "fall_sun"],
    "FALL_A":  ["fall_mon_A", "fall_tue", "fall_wed", "fall_thu", "fall_fri", "fall_sat_A", "fall_sun"],
    "FALL_B":  ["fall_mon_B", "fall_tue", "fall_wed", "fall_thu", "fall_fri", "fall_sat_B", "fall_sun"],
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
US_DEFAULT_FALL = {
    "mon": "CS 1001 hazırlık: son dersin örnek kodlarını bakmadan yeniden yaz; ödev varsa başla (60 dk)",
    "tue": "Fizik II: o haftanın üniversite konusu — ders notu özeti + 6 problem (60 dk)",
    "wed": "Matematik I: o haftanın üniversite konusu — 10 problem, çözümü görmeden (60 dk)",
    "thu": "MATH 1001 Matematik I — derse katıl VEYA aynı saatte kendi çalışması: o haftanın lecture konusu + 10 problem (120 dk)",
    "sat": "Fizik I: o haftanın konusu — ders notu özeti + 8 problem (Serway bölüm sonu), yanlışları hata defterine (90 dk)",
    "sun": "Üniversite haftalık tekrar: Matematik I 8 problem (haftanın konusu) + Fizik II 4 problem + CS 1001 lab/quiz kontrolü + İngilizce/Etik ödev takibi (90 dk)",
    "exam1": "Sınav çalışması 1: OBS sınav programındaki en yakın ders — konu özeti çıkar + örnek/geçmiş sorular (90 dk)",
    "exam2": "Sınav çalışması 2: ikinci öncelikli ders — problem çözümü, yanlışları listele (90 dk)",
    "exam3": "Sınav çalışması 3: zayıf konular — formül/kavram kartları, kendi kendine test (90 dk)",
}
US_DEFAULT_SPRING = {
    "mon": "Bahar dönemi dersi hazırlık: son dersin notları + ödev (60 dk) — dersi OBS programına göre güncelle",
    "tue": "Bahar dönemi: fizik/mühendislik dersi — o haftanın konusu + problem seti (60 dk)",
    "wed": "Bahar dönemi: matematik dersi — o haftanın konusu + 10 problem (60 dk)",
    "thu": "Bahar dönemi: sabah ders bloğu (OBS programına göre) veya kendi çalışması (120 dk)",
    "sat": "Bahar dönemi: fizik/mühendislik dersi — 8 problem (90 dk)",
    "sun": "Üniversite haftalık tekrar: matematik dersi 8 problem + diğer derslerin ödev takibi (90 dk)",
    "exam1": US_DEFAULT_FALL["exam1"], "exam2": US_DEFAULT_FALL["exam2"], "exam3": US_DEFAULT_FALL["exam3"],
}
SPRING_UNI_NAME = "Üniversite dersi — bahar programı (OBS'den güncelle; bu saat güz şablonundan)"

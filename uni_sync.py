# -*- coding: utf-8 -*-
"""Üniversite senkronizasyonu (LMS syllabus'ları, 29 Eylül 2026) + Türkçe video kaynakları (tr_videos) + kamp blokları.
Üniversite haftası artık takvimden gelir (calendar_plan.uni_week_of): güz takvim haftası c → üni W(c+2)."""
import calendar_plan as C
import tr_videos as V

CS1001 = {3: "Data types, variables, casting", 4: "Operators & conditionals (decision making)", 5: "Loops", 6: "Loops & functions (advanced control)",
          7: "Functions deep dive", 8: "Strings + QUIZ 1 (Strings'e kadar)", 9: "Strings & lists + MIDTERM (Lists'e kadar, %30)", 10: "Lists",
          11: "Tuples", 12: "Sets", 13: "Dictionaries + QUIZ 2 (Dictionaries'e kadar)", 14: "File I/O (persistence)", 15: "Dönem sonu / final hazırlığı"}
MATH = {2: "Limits, continuity", 3: "Tangents and derivative, differentiation rules", 4: "Applications of differentiation: max/min, mean value theorem", 5: "Curve sketching, L'Hospital, optimization",
        6: "Area/distance, definite integrals, Fundamental Theorem of Calculus", 7: "Area between curves, volume", 8: "Area between curves, volume (devam)",
        9: "Integration techniques: substitution, by parts", 10: "Midterm (syllabus W10) / integration techniques", 11: "Trigonometric integrals, rational functions",
        12: "Improper integrals, applications", 13: "Further applications of integration", 14: "Further applications of integration", 15: "Final tekrarı"}
PHYS1 = {1: "Physics and measurement", 2: "Units, significant figures, vectors intro", 3: "Motion in one dimension, kinematic equations, free fall", 4: "Vectors: components, addition, scalar multiplication", 5: "Motion in two dimensions, projectile",
         6: "Uniform circular motion, centripetal/tangential acceleration", 7: "Laws of motion: Newton 1–2, force, mass", 8: "Newton 3, friction — MIDTERM dönemi",
         9: "Circular motion, centripetal force, accelerated frames", 10: "Energy: work, scalar product, variable force, spring", 11: "Kinetic energy, work–energy theorem, potential energy",
         12: "Conservation of energy, power, linear momentum", 13: "Collisions, center of mass", 14: "Rotation of a rigid object", 15: "Final tekrarı"}
PHYS2 = {2: "Electric charge, Coulomb's law", 3: "Electric field (point/continuous charges), field lines", 4: "Gauss's law", 5: "Electric potential", 6: "Capacitance, dielectrics",
         7: "Current, resistance, power", 8: "Midterm dönemi (tekrar)", 9: "DC circuits, Kirchhoff", 10: "RC circuits, magnetic field", 11: "Magnetic force, torque, motion in B",
         12: "Biot–Savart, Ampère", 13: "Magnetic flux, Faraday", 14: "Induction (devam), tekrar", 15: "Final tekrarı"}
ENEN = {2: "Course intro; sentence basics", 3: "Evolution of engineering; instructional writing; past tense", 4: "Descriptive paragraph", 5: "Process writing; passive voice", 6: "Space exploration; plagiarism; reflection paragraph",
        7: "Midterm practice (29 Ekim tatil)", 8: "Midterm week (ders yok)", 9: "Cause and effect paragraph", 10: "Energy", 11: "Problem–solution paragraph",
        12: "AI revolutionizing our world", 13: "Space elevators", 14: "Speaking task (group debates)", 15: "Final exam practice"}
CS1011 = {2: "Introduction; what is computing", 3: "Computing & computation: digital vs analog; switches, transistors, gates", 4: "Basic gates, Boolean logic, truth tables", 5: "Binary representation: 2's complement, ASCII, strings",
          6: "Von Neumann architecture: machine instructions, fetch–decode–execute", 7: "Registers (MAR/MDR/IR/PC); assemblers, higher-level languages", 8: "Vize dönemi",
          9: "Other components: BIOS, boot, MBR, OS", 10: "Interrupts; virtual memory, physical/logical addresses", 11: "Computer networks", 12: "Limits of computing",
          13: "Computing and ethics", 14: "Dönem sonu", 15: "Final hazırlığı"}

# CS 1001 konusu hangi bootcamp haftasında işleniyor (senkron cümlesi için)
CS_BW = {3: 1, 4: 1, 5: 2, 6: 4, 7: 4, 8: 5, 9: 6, 10: 6, 11: 5, 12: 7, 13: 7, 14: 7, 15: 8}
COURSE_NAME = {"MATH1001": "Matematik I", "PHYS1001": "Fizik I", "PHYS1002": "Fizik II", "CS1001": "CS 1001", "CS1011": "CS 1011 (Etik)", "ENEN1001": "İngilizce"}
SYL = {"MATH1001": MATH, "PHYS1001": PHYS1, "PHYS1002": PHYS2, "CS1001": CS1001, "CS1011": CS1011, "ENEN1001": ENEN}

def dedupe(links):
    seen = set(); out = []
    for l in links:
        if l[1] not in seen: seen.add(l[1]); out.append(l)
    return out

def blk(text, links=()):
    return {"text": text, "links": list(links)}

def vids(course, u, limit=4):
    out = V.videos_for(course, u, limit)
    if course == "PHYS1001" and u >= 13:
        out += V.videos_for("PHYS1001B", u, 3)
    return out

def unistudy_fall(n, u):
    """İçerik haftası n (güz, dersler var) için üniversite kendi-çalışma blokları — o haftanın konusunun Türkçe videolarıyla."""
    m, p1, p2, cs, en, et = MATH.get(u, "o haftanın konusu"), PHYS1.get(u, "o haftanın konusu"), PHYS2.get(u, "o haftanın konusu"), CS1001.get(u, "o haftanın konusu"), ENEN.get(u, "o haftanın konusu"), CS1011.get(u, "o haftanın konusu")
    bw = CS_BW.get(u)
    if bw is None or bw < n: cs_note = f"bootcamp bunu Hafta {bw}'de yaptı → okul dersi retrieval; okul lab/ödevini bakmadan çöz" if bw else "okul notlarından çalış"
    elif bw == n: cs_note = "bootcamp bu hafta aynı konuda → okul dersi + bootcamp problem seti birbirini tamamlar"
    else: cs_note = f"okul bootcamp'in ÖNÜNDE (bootcamp Hafta {bw}'de derinleştirecek) → LMS ders notunu (Halil Özmen notes) oku, örnekleri kendin yaz; sınav kapsamı"
    mv = vids("MATH1001", u, 6)
    return {
        "mon": blk(f"CS 1001 hazırlık (üni W{u}: {cs}) — {cs_note}. Son dersin örnek kodlarını bakmadan yeniden yaz; lab ödevi varsa başla. (60 dk)"),
        "tue": blk(f"Fizik II (üni W{u}: {p2}): önce videoyu izle (Rehber Mühendis), sonra ders notu özeti + 6 problem (Serway bölüm sonu); yanlışlar hata defterine. (60 dk)", vids("PHYS1002", u, 3)),
        "wed": blk(f"Matematik I (üni W{u}: {m}): BUders videolarını izle (1.25x, durdurup örneği kendin çöz), sonra 10 problem çözümü görmeden. (60 dk)", mv[:3]),
        "thu": blk(f"MATH 1001 Matematik I 09:00–11:00 — derse katıl VEYA aynı saatte kendi çalışması: {m}. Ders notu + BUders videoları + 10 problem; hata defteri. (120 dk)", mv[3:6] or mv[:3]),
        "sat": blk(f"Fizik I (üni W{u}: {p1}): Rehber Mühendis videosu (1.25x; soru çözümü videolarında önce durdur, kendin dene) + ders notu özeti + 8 problem (Serway bölüm sonu), yanlışlar hata defterine. (90 dk)", vids("PHYS1001", u, 4)),
        "sun": blk(f"Üniversite haftalık tekrar: Matematik I ({m}) 8 problem + Fizik II 4 problem + CS 1001 lab/quiz kontrolü + İngilizce ({en}: Hüseyin Demirtaş writing videosu, 1 paragraf yaz) + Etik ({et}: A. E. Akkaya videosu, ödev takibi). (90 dk)", vids("ENEN1001", u, 2) + vids("CS1011", u, 2)),
    }

def uni_note_fall(n, u):
    bw = CS_BW.get(u)
    cs = CS1001.get(u, "")
    if bw is None: sync = ""
    elif bw < n: sync = f" — bootcamp Hafta {bw}'de yapıldı; okul dersi retrieval sayılır, okul ödevlerini practice olarak çöz."
    elif bw == n: sync = " — bootcamp bu hafta aynı konuda; okul anlatımını dinle, bootcamp problem setine ağırlık ver."
    else: sync = f" — DİKKAT: okul bootcamp'in önünde (bootcamp Hafta {bw}'de derinleştirecek). Okul konusunu Pazartesi bloğunda LMS notlarından çalış; quiz/vize kapsamına girer."
    extra = ""
    if u == 9: extra = " CS 1001 syllabus'ta üni W9 = MIDTERM (%30, Lists'e kadar): tarihi OBS/LMS duyurusundan doğrula; kamp haftalarında Lists'e kadar okul notlarından çalışıldı."
    if u == 13: extra = " CS 1001 QUIZ 2 (Dictionaries'e kadar) bu hafta: Pazartesi bloğu quiz tekrarı."
    if u == 14: extra = " Dersler 25 Aralık'ta bitiyor; 21 Aralık'tan itibaren final kampı (bootcamp durur)."
    if u == 10: extra = " Matematik I syllabus'ta W10 'Midterm' yazıyor — resmi vize dönemi geçti, OBS'yi doğrula."
    return (f"CS 1001 (üni W{u}): {cs}{sync}{extra} Matematik I: {MATH.get(u,'—')}. Fizik I: {PHYS1.get(u,'—')}. Fizik II: {PHYS2.get(u,'—')} (LMS'te syllabus yok, tahmini). "
            f"İngilizce: {ENEN.get(u,'—')}. Etik: {CS1011.get(u,'—')}. Her üniversite bloğunda o haftanın Türkçe videosu linkli (BUders / Rehber Mühendis / Akkaya / Demirtaş).")

# ---------------- KAMP ----------------
# Gün → blok anahtarı → ders (güz). Ağırlık: Matematik I (vize %50), Fizik I (%40), CS 1011 (%35), CS 1001 (%30), İngilizce (%40), Fizik II.
ROT_CLASS = {0: {"c1": "MATH1001", "c2": "CS1001", "c3": "PHYS1001"},
             1: {"c1": "MATH1001", "c2": "PHYS1002", "c3": "CS1011"},
             2: {"c1": "PHYS1001", "c2": "MATH1001", "c3": "ENEN1001"},
             3: {"c1": "MATH1001", "c2": "PHYS1002"},
             4: {"c1": "PHYS1001", "c2": "CS1011"},
             5: {"c1": "MATH1001", "c2": "PHYS1001", "c3": "ENEN1001"},
             6: {"c1": "PHYS1002", "c2": "MATH1001", "c3": "CS1001"}}
ROT_EXAM = {0: {"c1": "MATH1001", "c2": "PHYS1001", "c3": "CS1011", "c4": "CS1001"},
            1: {"c1": "MATH1001", "c2": "PHYS1002", "c3": "ENEN1001", "c4": "PHYS1001"},
            2: {"c1": "PHYS1001", "c2": "MATH1001", "c3": "CS1001", "c4": "CS1011"},
            3: {"c1": "MATH1001", "c2": "PHYS1002", "c3": "ENEN1001", "c4": "PHYS1001"},
            4: {"c1": "PHYS1001", "c2": "MATH1001", "c3": "CS1011", "c4": "PHYS1002"},
            5: {"c1": "MATH1001", "c2": "PHYS1001", "c3": "CS1001", "c4": "ENEN1001"},
            6: {"c1": "PHYS1002", "c2": "MATH1001", "c3": "PHYS1001"}}

PHASE = {  # kamp içi sıra → çalışma türü
    1: ("Konu özeti", "her konu için 1 sayfa özet + formül/kavram kartı; videoyu 1.25x izle, örnekte durdur, kendin çöz; sonra ders notundaki çözümlü örnekleri kapatıp yeniden çöz"),
    2: ("Soru çözümü", "geçmiş/örnek sınav soruları ve bölüm sonu problemleri; süre tutmadan ama çözümü görmeden; her yanlış → hata defteri + ilgili videoyu tekrar"),
    3: ("Deneme + sınav", "zamanlı deneme (sınav süresi kadar), sonra yanlış analizi; sınav günü: sabah 45 dk formül kartı, sınav sonrası sonraki derse geç"),
    4: ("Son tekrar", "yalnızca hata defteri + formül kartları + zayıf 3 konu; yeni konu yok; sınav günü sınav saatine göre kaydır"),
}

def scope(course, exam, sem):
    """Sınav kapsamındaki üniversite haftaları."""
    if sem != "fall": return []
    if exam == "vize": return list(range(1, 9))
    return list(range(9, 16)) + list(range(1, 9))   # final kümülatif: önce vize sonrası konular

def camp_unistudy(w):
    from templates import WEEK_TEMPLATES, DAY
    cp = w['camp']; sem = cp['sem']; exam = cp['exam']; idx = cp['idx']
    phase = idx
    ph_name, ph_how = PHASE[phase]
    tpl = WEEK_TEMPLATES[w['template']]
    exam_label = "vize" if exam == "vize" else "final"; EXAM_UP = "VİZE" if exam == "vize" else "FİNAL"
    # 1) hafta içindeki blokları (gün, anahtar, ders) sırasıyla topla
    slots = []
    for di, dpat in enumerate(tpl):
        if dpat is None: continue
        rot = (ROT_EXAM if dpat == "camp_exam" else ROT_CLASS)[di]
        for b in DAY[dpat]:
            if b['kind'] == 'us':
                slots.append((di, b['key'], rot.get(b['key'], "MATH1001")))
    per_course = {}
    for _, _, c in slots: per_course[c] = per_course.get(c, 0) + 1
    out = {}; counters = {}
    CS_HOW = {1: "LMS ders notlarını (Halil Özmen notes) ve slaytları oku; her örneği kapatıp kendin yaz, çalıştır; kavram kartı (tip, operatör, döngü, string/list metodu)",
              2: "geçmiş lab ödevlerini ve ders örneklerini bakmadan yeniden yaz; eski quiz/vize soruları (üst sınıf/LMS); her hata → hata defteri",
              3: "zamanlı deneme: 5 kod yazma + 5 'çıktı ne olur' sorusu (kağıtta trace); sınav günü sabah 30 dk kart tekrarı",
              4: "yalnızca hata defteri + trace pratiği; yeni konu yok"}
    for di, k, course in slots:
        name = COURSE_NAME[course]
        ph_how = CS_HOW[phase] if course == "CS1001" else PHASE[phase][1]
        if sem != "fall":
            out[f"{di}.{k}"] = blk(f"Bahar dersi ({name} slotu) — bahar {exam_label} kampı {idx}. hafta, {ph_name}: OBS'deki bahar dersleri ve sınav programına göre dersi seç (en yüksek ağırlıklı sınav önce). {ph_how}.")
            continue
        syl = SYL[course]; sc = [u for u in scope(course, exam, sem) if syl.get(u)]
        i = counters.get(course, 0); counters[course] = i + 1
        if phase == 1:
            per = max(1, -(-len(sc) // per_course[course]))
            us = sc[i*per:(i+1)*per] or sc[-per:]
            tp = "; ".join(f"W{u}: {syl.get(u,'')}" for u in us)
            links = []
            for u in us: links += vids(course, u, 3)
            out[f"{di}.{k}"] = blk(f"{name} — {exam_label} kampı, {ph_name} ({tp}). {ph_how}. Çıktı: 1 sayfa özet + kartlar.", dedupe(links)[:5])
        elif phase == 2:
            st = (i * 2) % len(sc); us = sc[st:st + 2]
            allv = [l for u in us for l in vids(course, u, 4)]
            links = ([l for l in allv if any(x in l[0] for x in ("Soru", "Örnek", "Sınav", "Problem", "Kontrol", "Hata", "Tekrar"))] or allv)[:3]
            out[f"{di}.{k}"] = blk(f"{name} — {exam_label} kampı, {ph_name}: {'; '.join(syl.get(u,'') for u in us)} → bölüm sonu problemleri (en az 8) + geçmiş sınav soruları (LMS/üst sınıf/ödevler). {ph_how}.", dedupe(links))
        elif phase == 3:
            rv = {"MATH1001": [(V.T["MATH1001"][102], V.YT.format(id=V.IDS["MATH1001"][101], pl=V.SOURCES["MATH1001"]["pl"]) + "&index=102"), (V.T["MATH1001"][82], V.YT.format(id=V.IDS["MATH1001"][81], pl=V.SOURCES["MATH1001"]["pl"]) + "&index=82")],
                  "PHYS1001": [(V.T["PHYS1001"][71], V.YT.format(id=V.IDS["PHYS1001"][70], pl=V.SOURCES["PHYS1001"]["pl"]) + "&index=71")],
                  "PHYS1002": vids("PHYS1002", 8, 3), "ENEN1001": vids("ENEN1001", 8, 2), "CS1011": vids("CS1011", 8, 3), "CS1001": []}.get(course, [])
            out[f"{di}.{k}"] = blk(f"{name} — {EXAM_UP} HAFTASI, {ph_name}: OBS sınav programına göre sırayı değiştir (sınavı en yakın ders öne). {ph_how}. Kapsam: {', '.join(f'W{u}' for u in sc[:8])}.", rv[:3])
        else:
            out[f"{di}.{k}"] = blk(f"{name} — {EXAM_UP} HAFTASI 2, {ph_name}: {ph_how}. Sınavı bitmiş dersi listeden çıkar; kalan derslere böl.")
    return out

CAMP_TASK = {
    "maint": "Bootcamp koruma (20 dk, kod yazma yok): son 3 içerik haftasının kavramlarını not bakmadan 10 madde yaz (retrieval); yanlış/eksikleri 'takıldım' listesine ekle. Kamp bitince ilk blok bunlarla başlar.",
    "review": "Kamp Pazar (20 dk): hata defterindeki tekrar eden hataları say; Weekly Review'de yalnızca üniversite satırlarını doldur (bootcamp puanları boş kalır, normal).",
}

def camp_tasks(w):
    from templates import WEEK_TEMPLATES, DAY
    out = []
    for dpat in WEEK_TEMPLATES[w['template']]:
        for b in DAY[dpat]:
            if b['kind'] == 'bc':
                out.append(CAMP_TASK["review"] if b['role'] == 'review' else CAMP_TASK["maint"])
    return out

def camp_note(w):
    cp = w['camp']; u = w['uni_week']
    if cp['sem'] == 'fall':
        return (f"Bu hafta bootcamp DURUR (Kaan kuralı: sınavdan 2 hafta önce kamp). Üni W{u}: CS 1001 {CS1001.get(u,'—')} · Matematik I {MATH.get(u,'—')} · Fizik I {PHYS1.get(u,'—')} · "
                f"İngilizce {ENEN.get(u,'—')} · Etik {CS1011.get(u,'—')}. Ağırlık sırası: Matematik I (vize %50, final %50) → Fizik I (%40/%60) → CS 1011 (%35/%50) → İngilizce (%40/%40) → CS 1001 (%30/%45) → Fizik II. "
                "Her blokta o konunun Türkçe videosu linkli; video izlemek çalışmak değildir — her videodan sonra en az 5 problem.")
    return ("Bu hafta bootcamp DURUR. Bahar dersleri OBS'de yayınlanınca bu kampın ders isimlerini ve sınav sırasını güncelle (studyhub'da düzenlenebilir). Yöntem aynıdır: 1. hafta konu özeti + kartlar, 2. hafta soru çözümü, sınav haftası deneme + hata defteri.")

def apply(weeks):
    """İçerik haftalarına takvimden tarih/şablon/uni metinleri yazar."""
    for w in weeks:
        n = w['n']; cw = C.BY_N[n]
        w['dates'] = cw['dates']; w['template'] = cw['template']; w['semester'] = cw['semester']; w['cal'] = cw
        w['badge'] = C.badge_for(cw) + (" + " + w['badge'].split('+')[-1].strip() if 'Checkpoint' in w['badge'] else "")
        u = cw['uni_week']
        if cw['semester'] == 'fall' and cw['classes'] and u:
            w['uni'] = uni_note_fall(n, u)
            w['unistudy'] = unistudy_fall(n, u)
        elif cw['semester'] == 'spring':
            w['uni'] = f"Bahar dönemi üni W{u}: ders programı ve syllabus'lar OBS/LMS'te yayınlanınca (Şubat 2027) bu alan ve üniversite blokları güncellenir; şablon güz düzenidir. " + w.get('uni', '')
            w['unistudy'] = {}
        else:
            w['uni'] = ("Üniversite yok (dönem arası/yaz): tam kapasite bootcamp. " if cw['semester'] in ('break', 'summer') else "2. sınıf güz dönemi: OBS programı çıkınca üniversite bloklarını ekle. ") + w.get('uni', '')
            w['unistudy'] = {}

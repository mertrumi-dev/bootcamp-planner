# -*- coding: utf-8 -*-
"""Görev metinlerini adımlara böler ve içindeki kaynak referanslarını doğrudan linke çevirir."""
import re
from resources import R

def U(rid): return R[rid][1]

PYTUT = {3: 'introduction', 4: 'controlflow', 5: 'datastructures', 6: 'modules', 7: 'inputoutput', 8: 'errors', 9: 'classes'}
PROGIT = {1: 'progit_1', 2: 'progit_2', 3: 'progit_3', 5: 'progit_5'}
PG = {'5': 'pg_ddl', '6': 'pg_dml', '7': 'pg_queries', '11': 'pg_idx', '13': 'pg_mvcc', '1': 'pg_start', '2': 'pg_sql'}
N2T = {1: 'n2t_ch1', 2: 'n2t_ch2', 3: 'n2t_ch3', 4: 'n2t_ch4', 5: 'n2t_ch5'}
MS = {'1': 'ms_shell', '2': 'ms_tools', '5': 'ms_cle'}
R6102 = {'02': '6102_test', '03': '6102_review', '04': '6102_spec', '05': '6102_dspec', '06': '6102_adt', '07': '6102_afri', '08': '6102_iface', '13': '6102_debug'}
CS50SQL = {'0': 'cs50sql_0', '1': 'cs50sql_1', '2': 'cs50sql_2', '3': 'cs50sql_3', '5': 'cs50sql_5'}
KURO = {'1': 'kurose_1', '2': 'kurose_2', '3': 'kurose_3'}

# (regex, function(match) -> list of (label, url, howto))
def lec6100(m):
    n = int(m.group(1))
    return [(f"MIT 6.100L — Lecture {n}: OCW video sayfası", U('6100l_videos'), f"Sayfayı aç, listede 'Lecture {n}' videosuna tıkla (her video ~50 dk, altında transcript var)."),
            (f"Aynı ders YouTube playlist'inde ({n}. video)", U('6100l_yt'), ""),
            (f"Lecture {n} slayt + lecture code + finger exercises", U('6100l_mat'), f"'Lecture {n}' satırındaki dosyaları indir.")]
def ps6100(m):
    return [(f"MIT 6.100L Problem Set {m.group(1)} (PDF + başlangıç kodu)", U('6100l_ps'), "Listeden ilgili PS'nin sayfasını aç, PDF'i oku, zip'i indir.")]
def cs50week(m):
    n = m.group(1)
    return [(f"CS50x Week {n} — ders sayfası (Lecture videosu en üstte)", f"https://cs50.harvard.edu/x/weeks/{n}/", "Sayfanın üstünde 'Lecture' bağlantısı videoyu açar; altında Notes ve Shorts var."),
            (f"CS50x Week {n} — Notes (yazılı ders notu)", f"https://cs50.harvard.edu/x/notes/{n}/", ""),
            ("CS50x Shorts (konu başına kısa videolar)", U('cs50_shorts'), "Listeden görevde adı geçen short'u seç.")]
def cs50ps(m):
    n = m.group(1)
    return [(f"CS50x Problem Set {n} — şartnameler", f"https://cs50.harvard.edu/x/psets/{n}/", "İlgili problemin sayfasını aç; 'Specification' bölümünü kağıda özetle.")]
def pytut(m):
    ch = int(m.group(1).split('.')[0])
    if ch in PYTUT:
        return [(f"Python Resmi Tutorial — bölüm {m.group(1)}", f"https://docs.python.org/3/tutorial/{PYTUT[ch]}.html", "Sayfada ilgili alt başlığa in; örnekleri kendin yaz, kopyalama.")]
    return []
def lec6006(m):
    n = m.group(1)
    return [(f"MIT 6.006 — Lecture {n} video", U('6006_videos'), f"Listede 'Lecture {n}'i seç."), (f"6.006 Lecture {n} notları (PDF)", U('6006_notes'), "")]
def seg6042(m):
    return [(f"6.042J — bölüm {m.group(1)} (YouTube playlist, konu başına kısa videolar)", U('6042_yt'), f"Playlist'te '{m.group(1)}' ile başlayan videoları izle."), ("6.042J — MIT Open Learning Library (interaktif)", U('6042_oll'), "")]
def mcs(m):
    return [("Mathematics for Computer Science kitabı (ücretsiz PDF)", U('mcs'), f"PDF'te {m.group(0)} bölümüne git (içindekilerden).")]
def n2t(m):
    n = int(m.group(1))
    out = [("Nand2Tetris Web IDE (tarayıcıda, kurulum yok)", U('n2t_ide'), "Sol menüden projeyi ve chip'i seç; HDL yaz; 'Test' ile doğrula.")]
    if n in N2T: out.insert(0, (f"Nand2Tetris — Chapter {n} (kitap bölümü, PDF)", U(N2T[n]), ""))
    out.append(("Nand2Tetris — projeler sayfası", U('n2t'), ""))
    return out
def ms(m):
    key = m.group(1)
    if key in MS: return [(f"Missing Semester — Lecture {key} (video + notlar + egzersizler)", U(MS[key]), "Sayfanın üstünde video, altında notlar ve 'Exercises' bölümü var.")]
    return []
def msname(m):
    t = m.group(1).lower()
    if 'version' in t: return [("Missing Semester — Version Control (Git)", U('ms_git'), "Video + notlar; egzersizler sayfanın sonunda.")]
    if 'debug' in t: return [("Missing Semester — Debugging and Profiling", U('ms_debug'), "")]
    if 'shipping' in t or 'packaging' in t: return [("Missing Semester 2026 — Packaging and Shipping Code", U('ms26_ship'), "")]
    return []
def progit(m):
    ch = int(m.group(1).split('.')[0])
    if ch in PROGIT: return [(f"Pro Git — Ch.{m.group(1)}", U(PROGIT[ch]), "Sol menüden alt bölüme geç.")]
    return [("Pro Git kitabı", U('progit'), "")]
def tlcl(m):
    return [(f"The Linux Command Line — Ch.{m.group(1)} (PDF)", U('tlcl'), "Sayfadaki 'Download' ile PDF'i indir; içindekilerden bölüme git.")]
def kurose(m):
    k = m.group(1)
    return [(f"Kurose & Ross — Chapter {k} videoları", U(KURO.get(k, 'kurose')), "Sayfada bölümün videoları sıralı; görevde adı geçenleri izle.")]
def pg(m):
    k = m.group(1).split('.')[0]
    if k in PG: return [(f"PostgreSQL dokümantasyonu — Ch.{m.group(1)}", U(PG[k]), "")]
    return [("PostgreSQL Tutorial", U('pg_tut'), "")]
def cs50sql(m):
    k = m.group(1)
    if k in CS50SQL: return [(f"CS50 SQL — Week {k} (video + notlar)", U(CS50SQL[k]), "Sayfanın üstünde Lecture videosu, altında Notes.")]
    return [("CS50 SQL", U('cs50sql'), "")]
def r6102(m):
    k = m.group(1).zfill(2)
    if k in R6102: return [(f"MIT 6.102 — Reading {k} (okuma, ~45–60 dk)", U(R6102[k]), "Okuma sayfası; içindeki küçük alıştırmaları (reading exercises) da yap.")]
    return [("MIT 6.102 okumaları", U('6102'), "")]
def jsinfo(m):
    return [(f"javascript.info — bölüm {m.group(1)}", U('jsinfo'), f"Ana sayfadaki içindekilerden {m.group(1)} numaralı bölümü aç; her bölümün sonunda 'Tasks' var.")]
def mdn(m):
    return [("MDN Learn web development (modül listesi)", U('mdn_learn'), f"'{m.group(1).strip()}' başlıklı modülü/makaleyi aç.")]
def mdnhttp(m):
    t = m.group(1).lower()
    for key, rid in (('overview', 'mdn_http'), ('messages', 'mdn_msgs'), ('method', 'mdn_methods'), ('status', 'mdn_status'), ('header', 'mdn_headers')):
        if key in t: return [(f"MDN — {m.group(1).strip()}", U(rid), "")]
    return []
SIMPLE = [
 (r'Python Tutor', 'pythontutor', "Kodu yapıştır, 'Visualize Execution', ileri/geri okla adım adım izle."),
 (r'CodingBat', 'codingbat', "Soruyu aç, çözümü kutuya yaz, 'Go' ile testleri çalıştır."),
 (r'Practice Python', 'practicepython', ""),
 (r'Exercism', 'exercism', ""),
 (r'VisuAlgo', 'visualgo', "Üst menüden ilgili görselleştirmeyi seç; 'Create' ile kendi girdini ver."),
 (r'Learn Git Branching', 'lgb', "Ana ekranda seviye seç; komutları alttaki terminale yaz."),
 (r'Bandit', 'bandit', "Level 0 sayfasındaki ssh komutuyla bağlan; her seviyenin sayfası ipucu verir."),
 (r'explainshell', 'explainshell', ""),
 (r'PGExercises', 'pgex', ""),
 (r'SQLBolt', 'sqlbolt', ""),
 (r'Flexbox Froggy', 'froggy', ""), (r'Grid Garden', 'garden', ""),
 (r'Flask Quickstart', 'flask_qs', ""), (r'Flask Tutorial', 'flask_tut', ""),
 (r'psycopg', 'psycopg', ""),
 (r'Render', 'render_flask', ""), (r'Neon', 'neon', ""),
 (r'Google Engineering Practices|Google rehberi|Google checklist', 'goog_review', ""),
 (r'Refactoring\.guru|Refactoring\.Guru', 'refguru', ""), (r'Fowler', 'fowler', ""),
 (r'restfulapi\.net', 'rest', ""), (r'Everything curl', 'curlbook', ""), (r'json\.org', 'json', ""),
 (r'learn\.openapis\.org', 'openapi', ""), (r'Make a README', 'readme', ""), (r'semver\.org', 'semver', ""),
 (r'cs50\.readthedocs\.io|libcs50', 'libcs50', "Sayfadaki kurulum komutlarını sırayla uygula."),
 (r'pytest Get Started|pytest', 'pytest', ""), (r'vscode debugging|VS Code debugger dersi|vscode_debug', 'vscode_debug', ""),
 (r'GNU Make manual|Make manual|GNU Make Ch', 'make', ""), (r'cProfile', 'cprofile', ""),
 (r'Postgres\.app', 'pgapp', ""), (r'Big-O cheat sheet', 'bigo', ""),
 (r'Open Learning Library', '6042_oll', ""),
 (r'GitHub Pages|GitHub Hello World', 'gh_hello', ""),
 (r'MDN How does the Internet work', 'mdn_internet', ""), (r'What is a URL', 'mdn_url', ""),
 (r'MDN Structuring content', 'mdn_html', ""), (r'MDN Styling basics|MDN CSS styling', 'mdn_css', ""), (r'MDN CSS layout', 'mdn_layout', ""),
 (r'MDN DOM scripting|MDN Events', 'mdn_js', ""), (r'MDN Fetching data|MDN Client-side', 'mdn_apis', ""), (r'MDN Introducing asynchronous|MDN — Async|How to use promises', 'mdn_async', ""),
 (r'MDN Web forms', 'mdn_forms', ""), (r'MDN Accessibility', 'mdn_a11y', ""), (r'MDN Getting started', 'mdn_gs', ""),
 (r'Beej', 'beej_c', ""), (r'cppreference', 'cppref', ""), (r'Open Data Structures', 'ods', ""),
 (r'Python socket|socket dokümanı', 'socket', ""), (r'http\.server', 'httpserver', ""),
 (r'nodejs\.org', 'jsinfo', ""),
]
PATTERNS = [
 (re.compile(r'(?:MIT )?6\.100L Lecture (\d+)'), lec6100),
 (re.compile(r'\bLecture (\d+) — [A-Z][^(]*\(video'), lec6100),  # "Lecture 9 — Lambda ... (video)" Python haftalarında
 (re.compile(r'6\.100L Problem Set (\d)|6\.100L PS(\d)'), lambda m: ps6100(type('M', (), {'group': lambda s, i: m.group(1) or m.group(2)})())),
 (re.compile(r'CS50 (?:Week|Problem Set|PS) ?(\d+)'), lambda m: cs50ps(m) if 'Problem Set' in m.group(0) or 'PS' in m.group(0) else cs50week(m)),
 (re.compile(r'CS50x Week (\d+)'), cs50week),
 (re.compile(r'Python Tutorial (\d+(?:\.\d+)?)'), pytut),
 (re.compile(r'6\.006 (?:Lecture|L)(\d+)'), lec6006),
 (re.compile(r'6\.042J (\d\.\d+)'), seg6042),
 (re.compile(r'MCS (?:Ch\.?|Chapter )\s?(\d+)'), mcs),
 (re.compile(r'Nand2Tetris (?:Chapter|Project) (\d)|Chapter (\d) \(PDF\)|Project (\d) —'), lambda m: n2t(type('M', (), {'group': lambda s, i: m.group(1) or m.group(2) or m.group(3)})())),
 (re.compile(r'Missing Semester (?:L|Lecture )(\d)'), ms),
 (re.compile(r'Missing Semester(?: 2026)? — ([A-Za-z ]+)'), msname),
 (re.compile(r'Pro Git (\d(?:\.\d)?)'), progit),
 (re.compile(r'TLCL Ch\.(\d+)'), tlcl),
 (re.compile(r'Kurose Ch\.(\d)'), kurose),
 (re.compile(r'PostgreSQL (?:Ch\.|Tutorial Ch\.)(\d+(?:\.\d+)?)'), pg),
 (re.compile(r'CS50 SQL Week (\d)'), cs50sql),
 (re.compile(r'6\.102 Reading (\d+)'), r6102),
 (re.compile(r'javascript\.info (\d+\.\d+)'), jsinfo),
 (re.compile(r'MDN (?:—|-) ([A-Za-z /\-]+?)(?:[.;,+(]| \+ |$)'), lambda m: mdnhttp(m) or mdn(m)),
]

ABBR = ('ör', 'vs', 'dk', 'bkz', 'sa', 'vb', 'no', 'Ch', 'ch', 'PS', 'W', 'L', 'Lecture', 'Week', 'st', 'nd', 'rd', 'th', 'Prof', 'Dr', 'Asst', 'Assoc')
def split_steps(text):
    # Cümle sonlarına böl; kısaltmaları ve ondalık/bölüm numaralarını koru
    parts = re.split(r'(?<=[.!?])\s+(?=[A-ZÇĞİÖŞÜ0-9`\'"(“])', text)
    out = []
    for p in parts:
        if out and (re.search(r'\b(' + '|'.join(ABBR) + r')\.$', out[-1]) or re.search(r'\d\.$', out[-1])):
            out[-1] += ' ' + p
        else:
            out.append(p)
    return [s.strip() for s in out if s.strip()]

def links_for(text):
    seen = set(); out = []
    for rx, fn in PATTERNS:
        for m in rx.finditer(text):
            try:
                for lab, url, how in fn(m):
                    if url not in seen:
                        seen.add(url); out.append((lab, url, how))
            except Exception:
                pass
    for rx, rid, how in SIMPLE:
        if re.search(rx, text):
            url = U(rid)
            if url not in seen:
                seen.add(url); out.append((R[rid][0], url, how))
    return out

def enrich(text):
    return split_steps(text), links_for(text)

HOW_RULES = [
 (r'mikro egzersiz|egzersiz', "Egzersizler: her biri için haftanın `exercises/` klasöründe ayrı dosya aç (`ex01_konu.py` gibi). Kodlamadan önce beklenen çıktıyı dosyanın başına yorum olarak yaz; çalıştır; fark varsa nedenini bulmadan sonrakine geçme."),
 (r'Problem Set|problem(?!i şablon)', "Problemler: `problems/` klasörüne, her problem ayrı dosya. Çözüme bakmadan en az 25 dakika dene; bitince kenar durumlarla (boş girdi, 0, negatif, çok büyük) test et."),
 (r'trace table|trace et|kağıtta.*izle|trace', "Trace: kağıda tablo çiz — sütunlar değişkenler, her satır bir adım; kodu çalıştırmadan önce doldur, sonra çalıştırıp karşılaştır."),
 (r'[Rr]etrieval', "Retrieval: notlar ve ekran kapalı, boş kağıda 10 dakika yaz; sonra notlarla karşılaştır, eksikleri `notes.md`'deki 'zayıf' listesine ekle."),
 (r'mini test|CHECKPOINT|Checkpoint', "Test: kapalı kitap, süreyi tut, kendini puanla; sonucu `review.md`'ye yaz. Yanlış çıkanlar Pazartesi ilk bloğun tekrar konusu."),
 (r'[Kk]od okuma', "Kod okuma: dosyayı aç, hiçbir şeyi çalıştırmadan her satırın sağına `#` ile ne yaptığını yaz; sonra çalıştırıp tahminini doğrula."),
 (r'[Dd]ebug', "Debugging: 6 adım — belirti → hipotez → kanıt (print/debugger) → kök neden → en küçük düzeltme → doğrula. Her adımı `notes.md`'ye 1 satır yaz."),
 (r'video', "Video: 20 dakikada bir durdur, ekranı kapat, gördüğün kavramı kendi cümlelerinle `notes.md`'ye yaz. Anlamadığın yeri geri sar; hızını 1.25x'e çıkarma (ilk izleme)."),
 (r'Weekly Review', "Weekly Review: sayfadaki formu veya `review.md`'yi doldur; puanları dürüst ver — düşük puan planın çalıştığı anlamına gelir."),
 (r'Guided Assignment|Semi-guided|Assignment \d', "Assignment: önce şartnameyi kağıda özetle (girdiler, çıktılar, hata durumları), fonksiyon/sınıf listesini yaz, sonra kodla. Bitince 'temiz klon' testi: klasörü kopyala, sıfırdan çalıştır."),
]
def how_for(text):
    out = []
    for rx, h in HOW_RULES:
        if re.search(rx, text) and h not in out:
            out.append(h)
    return out[:2]

# -*- coding: utf-8 -*-
import html, json, sys, datetime
sys.path.insert(0, '.')
from templates import *
from resources import R
import weeks_01_08, weeks_09_16, weeks_17_24, weeks_25_32, weeks_33_40
import calendar_plan as C
import weeks_patch

WEEKS = weeks_01_08.WEEKS + weeks_09_16.WEEKS + weeks_17_24.WEEKS + weeks_25_32.WEEKS + weeks_33_40.WEEKS
assert [w['n'] for w in WEEKS] == list(range(1, 41))
weeks_patch.apply(WEEKS)
import uni_sync; uni_sync.apply(WEEKS)
from plain import PLAIN, GLOSSARY, HOWTO, CATCHUP
PLAIN.update(weeks_patch.PLAIN_PATCH)
from links import enrich, how_for

FILLERS = [
 "Derinleşme bloğu: bu haftanın problem setinden yarım kalan/çözemediğin problemleri bitir; hepsi bittiyse haftanın ana konusundan 3 yeni problem (CodingBat/Exercism/kendi uydurduğun) — şablon 4 soru.",
 "Kod okuma + retrieval bloğu: bu haftanın kaynak kodunu (lecture code / kendi assignment'ın) satır satır 'yeni gelen birine' anlatır gibi yorumla; sonra önceki 2 haftadan 10 soru not bakmadan (spaced repetition).",
 "Hata defteri bloğu: bu haftanın tüm yanlışlarını topla, her biri için 'neden yaptım / nasıl fark ederim' satırı; en sık 3 hatayı bilerek yeniden üret ve düzelt; kart (Anki) ekle.",
 "Ekstra assignment turu: bu haftanın assignment'ına 1 ek özellik ekle (kendi seçtiğin, kapsamı küçük), testini yaz, README'ye 'neden bu özellik' notu; Git commit.",
]
def fit_tasks(w):
    """Görev listesini takvimden gelen şablonun slot sayısına uydurur (son 2 görev = Pazar review/check sabit kalır)."""
    need = bc_slots(w['template']); t = list(w['tasks'])
    if len(t) == need: return
    if len(t) < need:
        body, tail = t[:-2], t[-2:]
        k = 0
        while len(body) + 2 < need:
            body.append(FILLERS[k % len(FILLERS)]); k += 1
        w['tasks'] = body + tail
    else:
        body, tail = t[:-2], t[-2:]
        while len(body) + 2 > need:
            # en kısa komşu çifti birleştir
            i = min(range(len(body) - 1), key=lambda i: len(body[i]) + len(body[i + 1]))
            body[i:i + 2] = [body[i].rstrip('.') + ". ▸ Aynı blokta devam: " + body[i + 1]]
        w['tasks'] = body + tail
    w['fitted'] = True
for w in WEEKS:
    fit_tasks(w)
    assert bc_slots(w['template']) == len(w['tasks']), w['n']

E = html.escape
MONTHS = {1: "Python ve Programming Fundamentals I", 2: "Python ve Programming Fundamentals II", 3: "C ve Computer Fundamentals",
          4: "Data Structures & Algorithms", 5: "Discrete Math + Computer Architecture", 6: "Developer Tools & Systems",
          7: "Networking + Databases", 8: "Web Fundamentals", 9: "Software Engineering", 10: "Independent Capstone"}

START = datetime.date(2026, 9, 29)
def week_start(n):
    return C.BY_N[n]['start']

def fmt_min(m):
    h = m / 60
    return f"{h:.2f}".rstrip('0').rstrip('.') + " sa"

def render_link(rid, label=None):
    t, u, _, _ = R[rid]
    return f'<a href="{E(u)}" target="_blank" rel="noopener">{E(label or t)}</a>'

# ---------- Task rendering ----------
import re as _re
def render_step(s):
    m = _re.match(r'^(.{3,60}?:)\s(.+)$', s)
    if m and (m.group(2).count(';') >= 2 or m.group(2).count(',') >= 3) and len(m.group(2)) > 60:
        sep = ';' if m.group(2).count(';') >= 2 else ','
        items = [x.strip() for x in m.group(2).rstrip('.').split(sep) if x.strip()]
        return f'<li>{E(m.group(1))}<ul class="sub">' + ''.join(f'<li>{E(i)}</li>' for i in items) + '</ul></li>'
    return f'<li>{E(s)}</li>'
_HOW_SEEN = set()
def render_task(txt):
    steps, links = enrich(txt)
    hows = [h for h in how_for(txt) if h not in _HOW_SEEN]
    _HOW_SEEN.update(hows)
    if len(steps) == 1:
        body = render_step(steps[0]).replace('<li>', '<div class="step1">', 1)[:-5] + '</div>' if not steps[0].startswith('<') else steps[0]
    else:
        body = '<ol class="steps">' + ''.join(render_step(s) for s in steps) + '</ol>'
    lk = ''
    if links:
        lk = '<div class="tlinks"><span class="tl-k">Nereden açılır</span><ul>' + ''.join(f'<li><a href="{E(u)}" target="_blank" rel="noopener">{E(l)}</a>{(" — " + E(h)) if h else ""}</li>' for l, u, h in links) + '</ul></div>'
    hw = ''
    if hows:
        hw = '<div class="thow">' + ''.join(f'<div>{E(h)}</div>' for h in hows) + '</div>'
    return body + lk + hw

# ---------- Day rendering ----------
def us_text(v):
    if isinstance(v, dict):
        lk = ''
        if v.get('links'):
            lk = '<div class="tlinks"><span class="tl-k">İzlenecek videolar (Türkçe)</span><ul>' + ''.join(f'<li><a href="{E(u)}" target="_blank" rel="noopener">{E(l)}</a></li>' for l, u in v['links']) + '</ul></div>'
        return E(v['text']) + lk
    return E(v or '')

CQ = uni_sync.camp_queue_days()       # vize kampı: ders ders sıralı görevler (export.py ile aynı)

def render_day(sec_id, cal, di, pattern, slot_iter, us_txt, key_prefix, generic):
    name = DAYNAMES[di]
    date = cal['start'] + datetime.timedelta(days=di)
    dstr = date.strftime("%d.%m")
    if pattern is None:
        return f'<div class="day day-empty"><div class="day-h"><span class="day-name">{name}</span><span class="day-date">{dstr}</span></div><p class="muted">Plan bu günden sonra başlar.</p></div>'
    blocks = DAY[pattern]
    out = []
    is_mon = pattern in ('fall_mon_A', 'fall_mon_B', 'camp_mon')
    is_thu = pattern in ('fall_thu', 'camp_thu')
    lab_mon = f'<div class="blk blk-lab lab-only"><span class="t">09:00–12:00</span><span class="txt">{"PHYL 1001 Fizik I Laboratuvarı" if not generic else "Laboratuvar (bahar programı)"} — lab haftası</span></div>'
    lab_thu = f'<div class="blk blk-lab lab-only"><span class="t">09:00–12:00</span><span class="txt">{"PHYL 1002 Fizik II Laboratuvarı — Matematik I (09–11) ve Fizik I (11–13) ile çakışır; bölümle teyit et" if not generic else "Laboratuvar (bahar programı)"} — lab haftası</span></div>'
    if is_mon: out.append(lab_mon)
    if is_thu: out.append(lab_thu)
    hol_name = cal['holidays'].get(di, 'Resmi tatil')
    for b in blocks:
        k = b['kind']
        if k == 'bc':
            idx, txt = next(slot_iter)
            role = b['role']
            if role == 'maint' and date < C.BY_N[1]['start']: continue     # bootcamp başlamadan koruma bloğu yok
            cls = 'blk blk-bc' + (' blk-review' if role in ('review', 'check') else '') + (' blk-maint' if role == 'maint' else '')
            note = ''
            if b.get('lab'):
                note = f'<div class="labnote lab-only">↳ Lab haftası: {E(b["lab"])}</div>'
            if b.get('note'):
                note += f'<div class="smallnote">{E(b["note"])}</div>'
            cid = f'{key_prefix}t{idx}'
            out.append(f'<div class="{cls}"><label class="chk"><input type="checkbox" id="{cid}" data-key="{cid}"><span class="box"></span></label><span class="t">{b["time"]}<em>{b["min"]} dk</em></span><span class="txt">{render_task(txt)}{note}</span></div>')
        elif k == 'uni':
            nm = SPRING_UNI_NAME if generic else b['name']
            out.append(f'<div class="blk blk-uni"><span class="t">{b["time"]}</span><span class="txt">{E(nm)}</span></div>')
        elif k == 'us' and date in CQ:
            continue
        elif k == 'us':
            v = us_txt.get(f"{di}.{b['key']}", us_txt.get(b['key'], ''))
            note = f'<div class="labnote lab-only">↳ Lab haftası: {E(b["lab"])}</div>' if b.get('lab') else ''
            out.append(f'<div class="blk blk-us"><span class="t">{b["time"]}<em>{b["min"]} dk</em></span><span class="txt">{us_text(v)}{note}</span></div>')
        elif k == 'wr':
            out.append(f'<div class="blk blk-wr"><span class="t">{b["time"]}<em>45 dk</em></span><span class="txt">Weekly Review — aşağıdaki formu doldur (deep-work saati, problem sayısı, 3 zor konu, açıklayamadığım konu, tekrarlayan hatalar, Mastery Gate, 1–5 puanlar)</span></div>')
        elif k == 'free':
            out.append('<div class="blk blk-free"><span class="t">Akşam</span><span class="txt">Serbest — çalışma yok</span></div>')
        elif k == 'holiday':
            out.append(f'<div class="blk blk-hol"><span class="t">Tatil</span><span class="txt">{E(hol_name)} — üniversite yok; hafif gün, kalan dinlenme</span></div>')
    import day_clock
    for j, (t, v) in enumerate(zip(day_clock.free_slots(date), CQ.get(date, []))):
        out.append(f'<div class="blk blk-us"><span class="t">{day_clock.hhmm(t)}<em>60 dk</em></span><span class="txt">{us_text(v)}</span></div>')
    if date in CQ:                                           # saate göre sırala (saatsiz bloklar: tatil/akşam en sona)
        _t = lambda h: (__import__('re').search(r'class="t">(\d\d:\d\d)', h) or [None, '99'])[1]
        out.sort(key=_t)
    checks = ''.join(f'<label class="chk mini"><input type="checkbox" data-key="{key_prefix}d{di}c{i}"><span class="box"></span>{c}</label>' for i, c in enumerate(["Ders/okuma tamamlandı", "Egzersizler tamamlandı", "Takıldığım sorular işaretlendi", "Kısa tekrar (5 dk) yapıldı"]))
    return f'<div class="day"><div class="day-h"><span class="day-name">{name}</span><span class="day-date">{dstr}</span></div>{"".join(out)}<div class="daychecks">{checks}</div></div>'

def lab_ui_for(cal, key):
    has_lab_ui = cal['classes'] and cal['semester'] in ('fall', 'spring')
    if not has_lab_ui: return '<span class="labtoggle muted">Bu hafta üniversite dersi/labı yok</span>'
    return f'<label class="labtoggle"><input type="checkbox" class="lab-switch" data-week="{key}" {"checked" if cal["lab_default"] else ""}><span class="sw"></span>Lab haftası (Pzt Fizik I Lab ya da Per Fizik II Lab, 09:00–12:00; iki lab haftalık dönüşümlü)</label>'

def render_camp(cal):
    _HOW_SEEN.clear()
    c = cal['c']; cp = cal['camp']; key = f'k{c}'
    days = WEEK_TEMPLATES[cal['template']]
    tasks = uni_sync.camp_tasks(cal)
    us_txt = uni_sync.camp_unistudy(cal)
    slot_iter = iter(enumerate(tasks))
    generic = cal['semester'] == 'spring'
    day_html = ''.join(render_day(key, cal, i, d, slot_iter, us_txt, key, generic) for i, d in enumerate(days))
    usm = us_minutes(cal['template'])
    phase = uni_sync.camp_phase(cal)
    return f'''<section class="week camp" id="camp-{c}" data-week="{key}" data-start="{cal['start'].isoformat()}">
  <header class="wk-h">
    <div class="wk-kicker">{E(cp['label'])} · bootcamp durdu</div>
    <h2>KAMP — {'Güz' if cp['sem']=='fall' else 'Bahar'} {'vize' if cp['exam']=='vize' else 'final'} {'haftası' if cp['examweek'] else 'öncesi ' + str(cp['idx']) + '. hafta'}: {E(phase[0])}</h2>
    <div class="wk-meta"><span class="dates">{E(cal['dates'])}</span><span class="badge">{E(C.badge_for(cal))}</span></div>
    <div class="wk-tools">{lab_ui_for(cal, key)}<span class="progress" data-progress="{key}"></span></div>
  </header>
  <div class="plain"><span class="plain-k">Sade özet</span> {E(uni_sync.camp_note(cal))}</div>
  <div class="wk-grid">
    <div class="card goal"><h3>Bu haftanın yöntemi</h3><p><strong>{E(phase[0])}:</strong> {E(phase[1])}.</p><p class="why"><strong>Neden kamp:</strong> 3.70 hedefi için sınav notu her şeydir; bootcamp'in 2 haftası ertelenir, kaybolmaz (takvim kaydı). Bootcamp'ten kalan tek şey günde 20 dk retrieval — kod yazma yok.</p></div>
    <div class="card track"><h3>Yük</h3><table><tr><th>Üniversite çalışması</th><td>{fmt_min(usm)}</td></tr><tr><th>Bootcamp koruma</th><td>{fmt_min(bc_minutes(cal['template']))}</td></tr></table></div>
  </div>
  <h3 class="sub">Gün gün program</h3>
  <div class="days">{day_html}</div>
</section>'''

def render_week(w):
    _HOW_SEEN.clear()
    n = w['n']; cal = w['cal']
    tpl = w['template']
    days = WEEK_TEMPLATES[tpl]
    slot_iter = iter(enumerate(w['tasks']))
    generic = (w['semester'] == 'spring')
    us_txt = dict(US_DEFAULT_SPRING if generic else US_DEFAULT_FALL)
    us_txt.update(w.get('unistudy', {}))
    day_html = ''.join(render_day(f'w{n}', cal, i, d, slot_iter, us_txt, f'w{n}', generic) for i, d in enumerate(days))
    mins = bc_minutes(tpl); usm = us_minutes(tpl)
    c = w['counts']
    lab_ui = lab_ui_for(cal, str(n))
    res = ''.join(f'<li>{render_link(rid)}{(" — <span class=res-note>" + E(note) + "</span>") if note else ""}</li>' for rid, note in w['resources'])
    topics = ''.join(f'<li>{E(t)}</li>' for t in w['topics'])
    practice = ''.join(f'<li>{E(p)}</li>' for p in w['practice'])
    gate = ''.join(f'<li><label class="chk"><input type="checkbox" data-key="w{n}g{i}"><span class="box"></span><span>{E(g)}</span></label></li>' for i, g in enumerate(w['gate']))
    review = f'''<div class="review" id="review-{n}">
      <h4>Weekly Review — Hafta {n}</h4>
      <div class="rv-grid">
        <label>Gerçek deep-work saati <input type="number" min="0" step="0.5" data-key="w{n}rv_hours"></label>
        <label>Çözülen problem/egzersiz <input type="number" min="0" data-key="w{n}rv_problems"></label>
        <label class="wide">En zorlandığım 3 konu <textarea rows="2" data-key="w{n}rv_hard"></textarea></label>
        <label class="wide">Açıklayamadığım konu <textarea rows="2" data-key="w{n}rv_cannot"></textarea></label>
        <label class="wide">Sürekli yaptığım hatalar <textarea rows="2" data-key="w{n}rv_errors"></textarea></label>
        <label>Mastery Gate geçiyor mu? <select data-key="w{n}rv_gate"><option value="">—</option><option>Evet</option><option>Kısmen</option><option>Hayır</option></select></label>
      </div>
      <div class="scores">{"".join(f'<label>{lbl}<select data-key="w{n}rv_s{i}"><option value="">–</option>' + "".join(f"<option>{s}</option>" for s in range(1,6)) + '</select></label>' for i, lbl in enumerate(["Concept understanding","Coding independently","Debugging","Problem solving","Consistency"]))}</div>
    </div>'''
    badge = E(w['badge'])
    return f'''<section class="week" id="week-{n}" data-week="{n}" data-start="{cal['start'].isoformat()}">
  <header class="wk-h">
    <div class="wk-kicker">Week {n} · Ay {w['month']} — {E(MONTHS[w['month']])}</div>
    <h2>{E(w['title'])}</h2>
    <div class="wk-meta"><span class="dates">{E(w['dates'])}</span><span class="badge">{badge}</span></div>
    <div class="wk-tools">{lab_ui}<span class="progress" data-progress="{n}"></span></div>
  </header>
  <div class="plain"><span class="plain-k">Sade özet</span> {E(PLAIN[n])}</div>
  {('<div class="callout catch">Bu hafta bir kamp döneminden sonra geliyor: ilk bloğun ilk 20 dakikası kamp öncesi 3 haftanın kavramlarını not bakmadan yazmakla başlar.</div>') if C.BY_C.get(cal['c']-1, {}).get('kind') == 'camp' else ''}
  {('<div class="callout catch">' + CATCHUP[n] + '</div>') if n in CATCHUP else ''}
  <div class="wk-grid">
    <div class="card goal"><h3>Ana hedef</h3><p>{E(w['goal'])}</p><p class="why"><strong>Neden bu hafta:</strong> {E(w['why'])}</p></div>
    <div class="card"><h3>Öğrenilecek konular</h3><ul>{topics}</ul></div>
    <div class="card"><h3>Kaynak</h3><ul class="res">{res}</ul></div>
    <div class="card"><h3>Practice</h3><ul>{practice}</ul></div>
    <div class="card"><h3>Assignment</h3><p>{E(w['assignment'])}</p><h3>Project</h3><p>{E(w['project'])}</p></div>
    <div class="card"><h3>University integration</h3><p>{E(w['uni'])}</p></div>
    <div class="card track"><h3>Progress tracking</h3><table><tr><th>Planned deep-work hours</th><td>{fmt_min(mins)}</td></tr><tr><th>Exercises</th><td>{c['exercises']}</td></tr><tr><th>Problems</th><td>{c['problems']}</td></tr><tr><th>Assignments</th><td>{c['assignments']}</td></tr><tr><th>Projects</th><td>{c['projects']}</td></tr><tr><th>University self-study</th><td>{fmt_min(usm)}</td></tr></table></div>
  </div>
  <h3 class="sub">Gün gün program</h3>
  <div class="days">{day_html}</div>
  <div class="card gate"><h3>Mastery Gate — bir sonraki haftaya geçmeden</h3><ul class="gatelist">{gate}</ul></div>
  {review}
</section>'''

# ---------- Front / back matter ----------
def roadmap_table():
    rows = []
    for m in range(1, 11):
        ws = [w for w in WEEKS if w['month'] == m]
        hrs = sum(bc_minutes(w['template']) for w in ws) / 60
        camps = [c for c in C.CAL if c['kind'] == 'camp' and ws[0]['cal']['c'] < c['c'] < ws[-1]['cal']['c']]
        rows.append(f"<tr><td>{m}</td><td>{E(MONTHS[m])}</td><td>Week {ws[0]['n']}–{ws[-1]['n']}</td><td>{E(ws[0]['dates'].split('–')[0].strip())} → {E(ws[-1]['dates'].split('–')[-1].strip())}</td><td>{hrs:.0f} sa</td><td>{('araya ' + str(len(camps)) + ' kamp haftası girer') if camps else '—'}</td></tr>")
    return '<table class="tbl"><tr><th>Ay</th><th>Odak</th><th>Haftalar</th><th>Tarih</th><th>Planlı deep-work</th><th>Kamp</th></tr>' + ''.join(rows) + '</table>'

def totals():
    mins = sum(bc_minutes(w['template']) for w in WEEKS)
    us = sum(us_minutes(w['template']) for w in WEEKS)
    ex = sum(w['counts']['exercises'] for w in WEEKS); pr = sum(w['counts']['problems'] for w in WEEKS)
    asg = sum(w['counts']['assignments'] for w in WEEKS); pj = len({w['project'] for w in WEEKS if not w['project'].startswith('Project yok')})
    return mins, us, ex, pr, asg

def resource_index():
    cats = {}
    for rid, (t, u, d, cat) in R.items():
        cats.setdefault(cat, []).append((t, u, d))
    out = []
    for cat, items in cats.items():
        out.append(f'<h4>{E(cat)}</h4><ul class="res">' + ''.join(f'<li><a href="{E(u)}" target="_blank" rel="noopener">{E(t)}</a>{(" — <span class=res-note>" + E(d) + "</span>") if d else ""}</li>' for t, u, d in items) + '</ul>')
    return ''.join(out)

TRM=['Oca','Şub','Mar','Nis','May','Haz','Tem','Ağu','Eyl','Eki','Kas','Ara']
def navdate(n):
    d=week_start(n); return f'{d.day} {TRM[d.month-1]}'

def nav():
    items = []
    for m in range(1, 11):
        ws = [w for w in WEEKS if w['month'] == m]
        cs = [w['cal']['c'] for w in ws]
        entries = [x for x in C.CAL if cs[0] <= x['c'] <= cs[-1] or (x['kind'] == 'camp' and cs[0] < x['c'] < cs[-1])]
        # aya ait içerik haftalarından hemen sonra gelen kampları da bu aya bağla
        nxt = [x for x in C.CAL if x['kind'] == 'camp' and x['c'] > cs[-1] and all(x['c'] < w['cal']['c'] for w in WEEKS if w['month'] == m + 1)] if m < 10 else []
        entries += nxt
        links = []
        for x in entries:
            if x['kind'] == 'content':
                links.append(f'<a href="#week-{x["n"]}" data-navweek="week-{x["n"]}">W{x["n"]} <span>{navdate_c(x)}</span></a>')
            else:
                links.append(f'<a href="#camp-{x["c"]}" class="nav-camp" data-navweek="camp-{x["c"]}">Kamp <span>{navdate_c(x)}</span></a>')
        items.append(f'<div class="nav-m"><div class="nav-mh">Ay {m} · {E(MONTHS[m])}</div>' + ''.join(links) + '</div>')
    return ''.join(items)
def navdate_c(x):
    d = x['start']; return f'{d.day} {TRM[d.month-1]}'

mins, usm, ex, pr, asg = totals()
CAMP_ROWS = ''.join(f"<tr><td>{E(x['camp']['label'])}</td><td>{E(x['dates'])}</td><td>{E(uni_sync.PHASE[x['camp']['idx']][0])}</td><td>{'Dersler var' if x['classes'] else 'Ders yok'}{' · sınav haftası' if x['camp']['examweek'] else ''}</td></tr>" for x in C.CAL if x['kind'] == 'camp')
BY_N_W = {w['n']: w for w in WEEKS}
CAMP_US = sum(us_minutes(x['template']) for x in C.CAL if x['kind'] == 'camp')
END = C.CAL[-1]['end']

CSS = open('style.css', encoding='utf-8').read()
JS = open('app.js', encoding='utf-8').read()

front = f'''
<div class="hero">
  <p class="eyebrow">Antalya Bilim Üniversitesi · Bilgisayar Mühendisliği 1. sınıf · 2026–2027</p>
  <h1>10-Month Computer Science &amp; Software Engineering Foundation Program</h1>
  <p class="subtitle">University-Integrated • AI-Free • 40 içerik haftası + 14 üniversite kamp haftası</p>
  <p class="lead">{C.PLAN_START.day} {TRM[C.PLAN_START.month-1]} {C.PLAN_START.year} – {END.day} {TRM[END.month-1]} {END.year} ({len(C.CAL)} takvim haftası: 40 bootcamp + {len(C.CAL) - 40} kamp). Toplam planlı deep-work: <strong>{mins/60:.0f} saat</strong> (haftalık {mins/60/40:.1f} ortalama) · üniversite kendi çalışması (bootcamp planı içinde): <strong>{usm/60:.0f} saat</strong> · <strong>{ex}</strong> egzersiz · <strong>{pr}</strong> problem · <strong>{asg}</strong> assignment · Web App 1 + Capstone · 10 checkpoint · kamp haftalarında üniversite çalışması: <strong>{CAMP_US/60:.0f} saat</strong>.</p>
  <div class="hero-actions"><button id="gotoToday" class="btn">Bu haftaya git</button><span id="overall" class="overall"></span></div>
</div>

<section class="front" id="howto">
{HOWTO}
</section>

<section class="front" id="amac">
<h2>1. Programın amacı</h2>
<p>Bu program, sıfıra yakın bağımsız kodlama geçmişiyle başlayan bir bilgisayar mühendisliği öğrencisini 40 haftada, yapay zeka yardımı olmadan, kendi başına düşünebilen, kod yazabilen ve hata ayıklayabilen bir mühendis adayına dönüştürmek için tasarlandı. Hedef teknoloji logosu toplamak değil; programlama mantığı, problem çözme, debugging, bilgisayarın alt katmanı (C ve bellek), algoritma ve veri yapıları, ayrık matematik ve mimari, Linux/Git, ağ ve HTTP, SQL, vanilla web ve yazılım mühendisliği prensiplerinde sağlam bir temel kurmak; sonunda tam yığın bir capstone'u baştan sona tek başına geliştirip savunabilmektir.</p>
<p>Öğrenme sırası her hafta aynıdır: ders → küçük örnek → çok sayıda küçük egzersiz → problem set → debugging → kontrollü assignment → (hazır olunca) mini proje → (en son) bağımsız proje. Bir konu, beş koşul sağlandığında öğrenilmiş sayılır: kendi kelimelerinle açıklayabiliyorsun, ilgili kodu okuyabiliyorsun, küçük bir örneği sıfırdan yazabiliyorsun, hata aldığında debug edebiliyorsun ve kavramı görmediğin bir probleme uygulayabiliyorsun. Her haftanın sonundaki Mastery Gate bu beş koşulu somut maddelere çevirir.</p>
<div class="callout"><strong>Kaynak kararı (2026 doğrulaması):</strong> Stanford CS106A'nın ders videoları 2026 itibarıyla yalnızca Stanford Canvas üzerinden erişilebiliyor; Code in Place portalı da hesap gerektiriyor. Bu yüzden Python omurgası, videoları, finger exercise'ları ve PS0–PS5 problem setleri tamamen açık olan MIT OCW 6.100L (Fall 2022) üzerine kuruldu; CS106A çapraz kontrol kaynağı olarak tutuldu. Tüm diğer kaynaklar (CS50x 2026, MIT 6.006, 6.042J, Nand2Tetris Web IDE, Missing Semester 2026, Pro Git, MDN, PostgreSQL 18 dokümantasyonu, MIT 6.102 Spring 2025) Eylül 2026'da lecture düzeyinde doğrulandı.</div>
</section>

<section class="front" id="kullanim">
<h2>2. Kullanım talimatı</h2>
<ol>
<li><strong>Her sabah</strong> o günün kartını aç; blokları sırayla yap; bittiğinde kutuyu işaretle. İşaretler bu tarayıcıda kalır (başka cihazda görünmez; PDF'i basıp elle de işaretleyebilirsin).</li>
<li><strong>Bloklar 60–90 dakikadır.</strong> Arada 10–20 dakika gerçek mola: ekran yok. Blok bitmeden görev bitmediyse "takıldım" listesine yaz ve geç; Pazar review bloğu bunun için var.</li>
<li><strong>25 dakika kuralı:</strong> Bir problemde çözüme (Stack Overflow dahil) bakmadan en az 25 dakika dene. Baktıysan kapat ve aynı problemi ertesi gün sıfırdan yaz.</li>
<li><strong>Kağıt kuralı:</strong> Her hafta belirtilen trace table, bellek diyagramı, ağaç/graf çizimlerini gerçekten kağıda çiz. Execution flow'u kafada değil kağıtta izlemek programın temel taşıdır.</li>
<li><strong>Problem şablonu (Week 13'ten itibaren her çözümde):</strong> neden çalışıyor? · complexity nedir? · edge case nedir? · alternatif yaklaşım var mı?</li>
<li><strong>Pazar:</strong> yeni konu yok. Retrieval practice (not bakmadan yazma), haftalık mini test, eksik kapatma, üniversite tekrarı ve Weekly Review formu.</li>
<li><strong>Mastery Gate geçilmediyse</strong> takvimi ilerletmek yerine bir sonraki haftanın ilk iki bloğunu tekrar seansı yap; iki hafta üst üste geçilemiyorsa o ayı bir hafta uzat (program esner, sıra değişmez).</li>
<li><strong>Her 4 haftada checkpoint:</strong> closed-book kavram soruları + coding challenge + debugging challenge + sesli anlatım. %75 altı → belirtilen tekrar planı.</li>
<li><strong>Lab haftası anahtarı</strong> her haftanın başındadır; laboratuvar tarihi değişirse anahtarı kapat/aç (bkz. Bölüm 5).</li>
<li><strong>Kamp haftaları (Bölüm 6):</strong> vize ve finallerden 2 hafta önce başlayıp sınav dönemi bitene kadar bootcamp tamamen durur; takvimdeki 40 içerik haftası kaymaz, ertelenir. Kamp haftaları planda mor "KAMP" başlığıyla ayrı bölümdür.</li>
<li><strong>Bahar dönemi (Week 15+):</strong> üniversite blokları güz düzeninden şablon olarak yerleştirildi; OBS'de bahar programı yayınlanınca üniversite saatlerini kaydır, bootcamp bloklarını boşluklara taşı. Bootcamp bloklarının toplam süresi ve sırası değişmez.</li>
</ol>
</section>

<section class="front" id="ai">
<h2>3. AI-free kuralları</h2>
<p>Bootcamp klasöründe ve bootcamp saatlerinde yapay zeka kapalıdır: ChatGPT/Claude/Gemini ile çözüm üretmek, Claude Code veya Cursor ile kod yazdırmak, Copilot ve benzeri satır içi tamamlayıcılar, AI ile debugging, AI ile ödev veya problem çözmek, CS50'nin kendi "duck" asistanı (cs50.ai) ve Codespace içindeki AI özellikleri — hepsi yasak. Editörde AI tamamlama eklentileri bootcamp çalışma alanı için devre dışı bırakılır (VS Code'da ayrı bir "bootcamp" profili aç; Copilot/Cursor kapalı).</p>
<p>Serbest olanlar: üniversite dersleri, ders videoları, kitaplar, resmi dokümantasyon, Google ve Stack Overflow (25 dakika kuralıyla), debugger, terminal, IDE'nin AI dışı özellikleri, otomatik test araçları (pytest, check50 yerel), Python Tutor ve VisuAlgo gibi görselleştiriciler.</p>
<p>Takıldığında sıra: hata mesajını oku → kendi kodunu satır satır oku → print/debugger → ders notu → resmi doküman → arama/Stack Overflow → öğretmen/arkadaş. Yapay zeka ile yürüttüğün iş ve freelance projeleri bu programın tamamen dışındadır; onlar için AI kullanımı bu kuralları etkilemez, ancak bootcamp saatlerine taşınmaz.</p>
</section>

<section class="front" id="uni">
<h2>4. Üniversite takvimi ve GPA katmanı</h2>
<h4>Haftalık ders programı (güz 2026, OBS)</h4>
<div class="tblwrap"><table class="tbl">
<tr><th>Gün</th><th>Dersler</th></tr>
<tr><td>Pazartesi</td><td>PHYL 1001 Fizik I Lab 09:00–12:00 (2 haftada bir) · CS 1011 Bilgisayar Müh. Giriş ve Etik 12:00–14:00 · CS 1001 Programlamaya Giriş I 16:00–17:50</td></tr>
<tr><td>Salı</td><td>PHYS 1002 Fizik II 14:00–16:00</td></tr>
<tr><td>Çarşamba</td><td>PHYS 1002 Fizik II 11:00–12:00</td></tr>
<tr><td>Perşembe</td><td>MATH 1001 Matematik I 09:00–11:00 (katılım zorunlu değil) · PHYL 1002 Fizik II Lab 09:00–12:00 (2 haftada bir; Matematik I ve Fizik I ile çakışır) · PHYS 1001 Fizik I 11:00–13:00 · ENEN 1001 Mühendisler için İngilizce I 13:00–16:00 · CS 1001 16:00–16:50</td></tr>
<tr><td>Cuma</td><td>MATH 1001 09:00–11:00 · PHYS 1001 11:00–12:00 · CS 1001 14:00–15:50</td></tr>
<tr><td>Cumartesi / Pazar</td><td>Üniversite dersi yok</td></tr>
</table></div>
<h4>Akademik takvim 2026–2027 (üniversitenin resmi takvimi; YÖK kararlarıyla değişebilir)</h4>
<ul>
<li>Güz dönemi başlangıcı 14 Eylül 2026 · <strong>Güz vize 31 Ekim – 8 Kasım</strong> → kamp 19 Ekim – 8 Kasım (Week 3 ile 4 arası) · dersler 25 Aralık'ta biter · <strong>Güz final 4 – 17 Ocak 2027</strong> → kamp 21 Aralık – 17 Ocak (Week 9 ile 10 arası) · bütünleme 30 Ocak – 7 Şubat</li>
<li>Dönem arası 18 Ocak – 21 Şubat (Week 10–14 üniversite yok, tam kapasite) · <strong>Bahar başlangıcı 22 Şubat</strong> (Week 15)</li>
<li><strong>Bahar vize 10 – 18 Nisan</strong> → kamp 29 Mart – 18 Nisan (Week 19 ile 20 arası) · dersler 4 Haziran'da biter · <strong>Bahar final 5 – 18 Haziran</strong> → kamp 24 Mayıs – 20 Haziran (Week 24 ile 25 arası) · bütünleme 3 – 11 Temmuz</li>
<li>Yaz 21 Haziran – 12 Eylül (Week 25–36, tam kapasite) · <strong>2. sınıf güz ~13 Eylül 2027</strong> (Week 37–40 capstone; OBS programı çıkınca üniversite blokları eklenir)</li>
<li>Tatiller: 29 Ekim (kamp), 1 Ocak (kamp), Ramazan Bayramı 8–11 Mart (W17), 23 Nisan (W20), 1 Mayıs (W21), Kurban Bayramı 15–19 Mayıs (W23–24), 30 Ağustos (W35)</li>
</ul>
<h4>Ders değerlendirme yapıları (LMS syllabus'larından, 29 Eylül 2026)</h4>
<div class="tblwrap"><table class="tbl">
<tr><th>Ders</th><th>Notlandırma</th><th>Kritik tarihler / kurallar</th></tr>
<tr><td>CS 1001 Programlamaya Giriş I (Aslı Bay, Python 3)</td><td>Quiz %10 · Lab %15 (10 oturum, zorunlu) · Vize %30 · Final %45</td><td>Quiz 1: üni W8 (Strings'e kadar) · Vize: üni W9 (Lists'e kadar) · Quiz 2: üni W13 (Dictionaries'e kadar) · Quiz telafisi yok · Kaynak: Halil Özmen lecture notes, Practical Programming 3rd ed.</td></tr>
<tr><td>CS 1011 Bilgisayar Müh. Giriş ve Etik (Hilal Kazan)</td><td>3 Ödev %15 · Vize %35 · Final %50</td><td>Geç teslim yok · devam ≥%70 takip ediliyor · Kitaplar: Hillis "The Pattern on the Stone", Petzold "Code"</td></tr>
<tr><td>MATH 1001 Matematik I (Sevgi Şengül Ayan)</td><td>Vize %50 · Final %50 (kümülatif)</td><td>Telafi yok · vize haftası duyurulacak (syllabus'ta W10) · Section 1: Per/Cum 09:00–10:50</td></tr>
<tr><td>PHYS 1001 Fizik I</td><td>Vize %40 · Final %60</td><td>Serway & Jewett Part 1 · vize üni W7–8 dolayında</td></tr>
<tr><td>ENEN 1001 Mühendisler için İngilizce (Şenol Sarı)</td><td>Vize %40 · Final %40 · Speaking %10 · Öğretmen değerlendirmesi %10</td><td>Devam ≥%70 zorunlu (aksi FX) · geç teslim yok · ödevlerde üretken AI yalnızca YÖK/SoFL kurallarıyla · Speaking task üni W14</td></tr>
<tr><td>PHYS 1002 Fizik II</td><td>LMS'te syllabus yok</td><td>Chapter 23 Electric Field ile başladı (22–23 Eylül)</td></tr>
</table></div>
<p><strong>Senkron bulgusu:</strong> CS 1001 Python ile işleniyor ve bootcamp'in 1–3 hafta gerisinden gidiyor (okul üni W5'te döngü, bootcamp Week 2'de; okul üni W8'de string, bootcamp Week 5'te; okul üni W13'te dictionary, bootcamp Week 7'de). Bu, GPA için bilinçli bir avantaj: her okul quiz'i ve vizesi, bootcamp'te zaten geçilmiş konuya denk geliyor. Her haftanın "University integration" alanı bu eşlemeyi ve o haftanın gerçek Matematik/Fizik/İngilizce/Etik konusunu gösterir.</p>
<h4>GPA katmanı — 3.70 hedefi için ders bazlı yöntem</h4>
<p>Normal bir güz haftasında üniversite kendi çalışması (dersler hariç) yaklaşık 8 saattir ve şöyle dağılır: Matematik I ≈ 3.5–4 sa (Perşembe 09:00–11:00 ders/kendi çalışması + Çarşamba 60 dk + Pazar 45 dk), Fizik I ≈ 2 sa (Cumartesi 90 dk + Pazar 20 dk), Fizik II ≈ 1.25 sa (Salı 60 dk + Pazar 15 dk), CS 1001 ≈ 1 sa (Pazartesi 60 dk; lablar ders saatinde), İngilizce/Etik ≈ 30 dk (Pazar ödev takibi; ödev haftasında Çarşamba bloğu bunlara kayar). Sınavdan 2 hafta önce kamp başlar: bootcamp tamamen durur, günde 3–4×90 dk üniversite (Bölüm 6). Ağırlık gerekçesi: Matematik I ve Fizik I kredisi yüksek, tamamen sınav notuyla belirlenen ve en çok problem çözümü isteyen dersler; CS 1001 bootcamp'in gerisinden gittiği için daha az ek süre yeterlidir.</p>
<p>Bu blokların içeriği şu ilkelerle doldurulur:</p>
<ul>
<li><strong>Türkçe video kaynağı (her blokta linkli):</strong> Matematik I → BUders Calculus-1 (122 video, syllabus sırasıyla) · Fizik I → Rehber Mühendis Genel Fizik I (Serway sırası + soru çözümleri; dönme için Mekanik Şeyler) · Fizik II → Rehber Mühendis Genel Fizik II · CS 1011 → Abdullah Erhan Akkaya Bilgisayar Mühendisliğine Giriş (Brookshear sırası) · İngilizce → Hüseyin Demirtaş Essay/Writing · CS 1001 → bootcamp'in kendisi (MIT 6.100L). Video izlemek çalışmak değildir: her videodan sonra en az 5 problem/örnek; Biyoloji dersi yok.</li>
<li><strong>Fizik I / Fizik II:</strong> ders notu okumak çalışmak değildir; her hafta Fizik I için Cumartesi 8, Fizik II için Salı 6 problem çözülür, yanlışlar "hata defteri"ne yazılır. Kampta: 1. hafta konu özeti + formül kartları, 2. hafta geçmiş sorular, sınav haftası zamanlı deneme. Lab raporları lab günü akşamı yazılır (lab haftası anahtarı bunu bloklara ekler).</li>
<li><strong>Matematik I:</strong> derse fiziksel katılım zorunlu olmasa da Perşembe 09:00–11:00 bloğu Matematik I'e ayrılmıştır (derse katıl veya aynı saatte lecture konusu + 10 problem). Çarşamba 15:30 bloğu ek problem. Limit/türev/integral, bootcamp'te bisection, tümevarım ve Big-O ile doğrudan bağlanır; bu bağlar haftalarda belirtilmiştir.</li>
<li><strong>CS 1001 Programlamaya Giriş I:</strong> Pazartesi 14:30 bloğu ders hazırlığıdır. Okulda işlenen konu bootcamp'te zaten geçildiyse okul ödevleri "practice" sayılır ve bootcamp giriş videosu atlanır; okul bootcamp'in ilerisindeyse (ör. C'yi erken işliyorsa) bootcamp sırası bozulmaz, okul konusu Pazartesi bloğunda çalışılır.</li>
<li><strong>İngilizce I ve Etik:</strong> Etik ödevleri Çarşamba/Pazar üniversite bloğuna alınır; İngilizce için MDN/ders notlarını İngilizce okumak, dönem ödevleriyle birleştirilir. Bu iki ders GPA'da kolay kaybedilen puanlardır: devamsızlık ve teslim tarihi takibi Pazar review'ünde kontrol edilir.</li>
<li><strong>Kamp</strong> (Bölüm 6) vize/final dönemlerinde üniversiteyi tek önceliğe çıkarır; bootcamp durur, takvim kayar (program {END.day} {TRM[END.month-1]} {END.year}'de biter).</li>
</ul>
</section>

<section class="front" id="lab">
<h2>5. Lab haftası sistemi</h2>
<p>Fizik laboratuvarları iki haftada bir yapılır ve tarihleri değişebilir. Bu nedenle plan iki ayrı müfredat değil, tek bir öğrenme hattı ve bir anahtar kullanır: her haftanın başındaki <strong>"Lab haftası"</strong> anahtarı açıldığında Pazartesi 09:00–12:00 Fizik I Lab ve Perşembe 09:00–12:00 Fizik II Lab blokları takvime girer; Pazartesi 09:30 bootcamp bloğu Cumartesi 14:00'e kayar (Cumartesi'de üçüncü blok olarak yapılır), Perşembe 17:30 bloğu lab raporuna dönüşür ve içindeki bootcamp görevi Cumartesi'ye eklenir. Haftalık bootcamp yükü lab haftasında yaklaşık 1–1.5 saat azalır; hiçbir konu atlanmaz.</p>
<p>İki lab dönüşümlü, ikisi de iki haftada bir: Fizik I Lab (Pazartesi) 5 Ekim, 19 Ekim, 2 Kasım, ...; Fizik II Lab (Perşembe) 1 Ekim, 15 Ekim, 29 Ekim, ... Bu sayfadaki anahtar Fizik I Lab haftalarını işaretler; studyhub iki labı ayrı gösterir. Lab günü değişirse ilgili haftanın anahtarını değiştirmen yeterlidir; seçim tarayıcıda kalır. Perşembe Fizik II Lab'ı Matematik I (09:00–11:00) ve Fizik I (11:00–13:00) ile çakışmaktadır; lab haftasında bu çakışmayı bölümle teyit et ve kaçırılan dersin konusunu Perşembe akşam bloğunda tamamla.</p>
</section>

<section class="front" id="exam">
<h2>6. Kamp sistemi (vize/final)</h2>
<p><strong>Kural:</strong> her vize ve final döneminden 2 hafta önce bootcamp tamamen durur; sınav dönemi bitene kadar yalnızca üniversite çalışılır. Bootcamp'in 40 içerik haftası kısalmaz, kesilmez, "bakım düzeyine" inmez — ertelenir. Bu yüzden program 40 hafta değil {len(C.CAL)} takvim haftası sürer ve {END.day} {TRM[END.month-1]} {END.year}'de biter (son 4 hafta capstone, 2. sınıf güz dönemine denk gelir; istenirse yaz aylarında haftalık yük ~27 saate çıkarılarak 12 Eylül'de bitirilebilir).</p>
<div class="tblwrap"><table class="tbl"><tr><th>Kamp</th><th>Tarih</th><th>Yöntem</th><th>Durum</th></tr>{CAMP_ROWS}</table></div>
<ul>
<li><strong>Kamp haftasında gün:</strong> dersler aynen; ders dışı her blok (günde 3, ders yoksa 4 × 90 dk) bir üniversite dersine ayrılır. Rotasyon ağırlığı: Matematik I (vize %50 / final %50) → Fizik I (%40/%60) → CS 1011 (%35/%50) → İngilizce (%40/%40) → CS 1001 (%30/%45) → Fizik II. OBS sınav programı çıkınca sınavı en yakın ders öne alınır.</li>
<li><strong>Her blokta o konunun Türkçe videosu linklidir</strong> (BUders, Rehber Mühendis, Akkaya, Demirtaş). Sıra: video (1.25x, örnekte durdur) → 1 sayfa özet/formül kartı → problemler → hata defteri.</li>
<li><strong>Bootcamp'ten kalan tek şey:</strong> günde 20 dk "koruma" bloğu — son 3 içerik haftasının kavramlarını not bakmadan yazmak. Kod yazılmaz. Kamp bitince ilk içerik haftasının ilk bloğu bu notlarla başlar (unutma eğrisi için yeter).</li>
<li><strong>Kamp fazları:</strong> 1. hafta KONU ÖZETİ (kapsamın tamamı, özet + kartlar) · 2. hafta SORU ÇÖZÜMÜ (bölüm sonu + geçmiş sorular) · sınav haftası DENEME + SINAV (zamanlı deneme, hata analizi) · final 4. hafta SON TEKRAR (yalnızca hata defteri).</li>
<li><strong>Beklenmedik yoğun üniversite haftası</strong> (proje/ödev): kamp açılmaz; o hafta Cuma 16:15 ve Cumartesi 14:00 bootcamp blokları üniversiteye verilir, görevler Pazar review'ünde "takıldım" listesine yazılır ve sonraki hafta ilk bloklarda kapatılır.</li>
</ul>
</section>

<section class="front" id="roadmap">
<h2>7. 10 aylık roadmap</h2>
<div class="tblwrap">{roadmap_table()}</div>
<h4>Checkpoint'ler (her 4 haftada; closed-book + coding + debugging + sesli anlatım)</h4>
<ul>
<li>Checkpoint 1 — Week 4 Pazar: Python temeli (değişken, koşul, döngü, fonksiyon, float/bisection, debugging protokolü)</li>
<li>Checkpoint 2 — Week 8 Pazar: koleksiyonlar, dosya, exception, class, test</li>
<li>Checkpoint 3 — Week 12 Pazar: C, derleme, pointer, stack/heap, struct, dosya</li>
<li>Checkpoint 4 — Week 17 (köprü haftası): Big-O, arama/sıralama, recursion, linked list, hash table, tree, BFS/DFS</li>
<li>Checkpoint 5 — Week 20: discrete math (ispat, tümevarım, sayma, graf, olasılık) + Nand2Tetris mimarisi</li>
<li>Checkpoint 6 — Week 24: shell, process, Git, debugger, profiler, venv/pip, make</li>
<li>Checkpoint 7 — Week 28 Pazar: networking, HTTP, SQL (Week 30'da yanlış tekrarı)</li>
<li>Checkpoint 8 — Week 32: HTML/CSS/JS/DOM/async/fetch</li>
<li>Checkpoint 9 — Week 36: test, tasarım, refactoring, API, doküman, review</li>
<li>Final Checkpoint — Week 40: 10 ayın tamamı (kavram + pratik) + capstone savunması</li>
</ul>
<h4>Haftalık yük eğrisi</h4>
<p>Week 1–7 (adaptasyon, güz): 13–16 saat · Week 8–9: ~19 saat · dönem arası (Week 10–14): ~22 saat · bahar (Week 15–24): 16–19 saat · yaz (Week 25–36): ~22 saat · 2. sınıf güz (Week 37–40, capstone): ~19 saat · kamp haftaları: bootcamp 2 saat (20 dk/gün), üniversite 28–40 saat. Çarşamba, Cuma ve Cumartesi akşamları her hafta serbesttir; hiçbir blok 22:00'den sonra bitmez.</p>
</section>
'''

back = f'''
<section class="front" id="sozluk">
<h2>Sözlük — planda geçen terimler</h2>
<dl class="gloss">{''.join(f'<dt>{E(t)}</dt><dd>{E(d)}</dd>' for t,d in GLOSSARY)}</dl>
</section>

<section class="front" id="kaynaklar">
<h2>Kaynak indeksi</h2>
<p>Her kaynak Eylül 2026'da erişilebilirlik ve içerik açısından doğrulandı. Tercih sırası: üniversite/resmi materyal → resmi dokümantasyon → kaliteli ücretsiz kitap → interaktif pratik sitesi. YouTube/Udemy içerikleri bilinçli olarak omurgaya alınmadı; MIT/Harvard videoları OCW ve resmi kanallardan izlenir.</p>
{resource_index()}
</section>

<section class="front" id="yetkinlik">
<h2>10 ay sonunda ulaşılacak yetkinlikler</h2>
<ul>
<li><strong>Programlama:</strong> Python ve C'de bağımsız olarak 300–1000 satırlık, fonksiyonlara/modüllere ayrılmış, testli programlar yazmak; JavaScript'te tarayıcı uygulaması geliştirmek; yeni bir dilin sözdizimini bilinen kavramlara eşleyerek 1–2 haftada üretken olmak.</li>
<li><strong>Problem çözme ve algoritma:</strong> bir problemi girdi/çıktı/kısıt olarak tanımlamak, doğru veri yapısını gerekçesiyle seçmek, çözümün doğruluğunu (invariant, tümevarım) ve maliyetini (Big-O) açıklamak; arama, sıralama, recursion, linked list, hash table, tree, BFS/DFS'i uygulamak.</li>
<li><strong>Debugging:</strong> semptom → hipotez → kanıt → kök neden → en küçük düzeltme → doğrulama protokolünü pdb/VS Code/lldb/ASan/DevTools ile uygulamak; bellek hatalarını, asenkron hataları ve entegrasyon hatalarını sistematik bulmak.</li>
<li><strong>Bilgisayar bilimi temeli:</strong> bit'ten Python'a soyutlama katmanlarını (gate → ALU → CPU → machine code → C → Python) anlatmak; bellek modelini (stack/heap/pointer) çizmek; ispat yöntemleri, tümevarım, sayma, graf ve olasılık temeliyle akıl yürütmek.</li>
<li><strong>Sistemler ve araçlar:</strong> shell, process, izinler, pipe; Git ile branch/merge/conflict/PR akışı; venv/pip/make ile tekrarlanabilir kurulum; profiler ile ölçüm.</li>
<li><strong>Ağ, HTTP ve veri:</strong> DNS → TCP → HTTP zincirini açıklamak; elle HTTP isteği yazmak; REST ilkeleriyle API tasarlamak; PostgreSQL'de normalize şema, JOIN/GROUP BY, index ve transaction kullanmak.</li>
<li><strong>Yazılım mühendisliği:</strong> spec yazmak, unit/integration test, cohesion/coupling ve ADT ile tasarım, güvenli refactoring, code review, README/ADR/CHANGELOG ile belgeleme; bir sistemi canlıya almak ve teknik kararlarını savunmak.</li>
<li><strong>Bağımsızlık:</strong> yapay zeka olmadan resmi dokümantasyon ve arama ile öğrenmeye devam edebilmek; yapay zekayı sonraki aşamada bir "anlamadan kopyalama" aracı değil, anlaşılan işi hızlandıran bir kaldıraç olarak kullanabilmek.</li>
</ul>
</section>

<section class="front" id="sonraki">
<h2>Sonraki uzmanlık yolları (Week 40 retrospektifinde seçilir)</h2>
<ul>
<li><strong>Backend / distributed systems:</strong> MIT 6.824 (Distributed Systems) dersleri; "Designing Data-Intensive Applications"; Go veya Rust; PostgreSQL derinliği (query planning, replication); mesaj kuyrukları.</li>
<li><strong>Systems / OS:</strong> CS:APP (Computer Systems: A Programmer's Perspective) + CMU 15-213 labları; MIT 6.S081 (xv6 ile OS); Rust.</li>
<li><strong>Algoritmalar derinlik:</strong> MIT 6.006 kalan dersler (L11–L21: shortest paths, dynamic programming) → 6.046; Erickson'ın kitabı; ölçülü yarışma pratiği.</li>
<li><strong>Veri / ML temeli:</strong> önce lineer cebir (MIT 18.06) ve olasılık/istatistik; sonra Andrew Ng CS229 veya fast.ai; NumPy/pandas.</li>
<li><strong>Güvenlik:</strong> OverTheWire (Natas, Leviathan), PortSwigger Web Security Academy, "The Web Application Hacker's Handbook"; C/bellek bilgisi doğrudan kullanılır.</li>
<li><strong>Frontend derinlik:</strong> ancak vanilla JS ve HTTP anlaşıldıktan sonra React/TypeScript; MDN Frameworks modülü; erişilebilirlik ve performans.</li>
<li><strong>Mobil:</strong> Swift/SwiftUI (Apple resmi tutorial) veya Kotlin/Android; HTTP/JSON bilgisi doğrudan taşınır.</li>
</ul>
</section>

'''

body = f'''<title>Foundation Program 40</title>
<style>{CSS}</style>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:ital,wght@0,400;0,500;0,600;1,400&family=IBM+Plex+Mono:wght@400;500&family=Newsreader:opsz,wght@6..72,500;6..72,600&display=swap">
<div class="app">
<aside class="nav" id="nav"><div class="nav-top"><a href="#top" class="nav-title">Foundation Program 40</a><a href="#howto">Nasıl okunur</a><a href="#amac">Amaç</a><a href="#kullanim">Kullanım</a><a href="#ai">AI-free</a><a href="#uni">Üniversite</a><a href="#lab">Lab</a><a href="#exam">Kamp</a><a href="#roadmap">Roadmap</a></div>{nav()}<div class="nav-top"><a href="#sozluk">Sözlük</a><a href="#kaynaklar">Kaynak indeksi</a><a href="#yetkinlik">Yetkinlikler</a><a href="#sonraki">Sonraki yollar</a></div></aside>
<main class="main" id="top">
<button class="navbtn" id="navbtn" aria-label="Menü">☰ Haftalar</button>
{front}
{''.join(render_week(BY_N_W[x['n']]) if x['kind'] == 'content' else render_camp(x) for x in C.CAL)}
{back}
<footer class="foot">10-Month CS &amp; SE Foundation Program · University-Integrated · AI-Free · 40 Weeks · Hazırlanma: Eylül 2026</footer>
</main>
</div>
<script>{JS}</script>
'''

open('artifact.html', 'w', encoding='utf-8').write(body)
print_html = '<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">' + body.replace('<title>', '<title>', 1) + '</head><body></body></html>'
# for print: put body content inside <body>
print_html = '<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body class="print">' + body + '</body></html>'
open('print.html', 'w', encoding='utf-8').write(print_html)
print("artifact.html", len(body)//1024, "KB; totals:", mins/60, usm/60, ex, pr, asg)

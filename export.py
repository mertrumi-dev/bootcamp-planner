import json, datetime, sys, os, re
sys.path.insert(0, '.')
import build as B
from templates import DAY, WEEK_TEMPLATES, DAYNAMES, US_DEFAULT_FALL, US_DEFAULT_SPRING
import calendar_plan as C
import uni_sync, tr_videos, day_clock
from links import enrich, how_for

KIND = {"bc": "bootcamp", "us": "uni_study", "wr": "review", "holiday": "holiday"}

def us_val(v):
        if isinstance(v, dict): return v["text"], v.get("steps") or [v["text"]], [[t, u, ""] for t, u in v.get("links", [])]
    return (v or ""), [v or ""], []

_DUR = re.compile(r"\s*\(\d+\s*dk\)")
CU_DAYS = uni_sync.camp_queue_days()
FIRST_BC = C.BY_N[1]['start']

def _nodur(t):
    return _DUR.sub("", t or "")

def blocks_for(cal, tasks, us_txt, key_prefix):
    out = []
    ti = 0
    seen_how = set()
    for di, pat in enumerate(WEEK_TEMPLATES[cal['template']]):
        if pat is None: continue
        d = cal['start'] + datetime.timedelta(days=di)
        day0 = len(out)
        cu_day = d in CU_DAYS
        cu_lab = None
        for b in DAY[pat]:
            k = b['kind']
            if k == 'bc' and b['role'] == 'maint' and d < FIRST_BC:
                ti += 1
                continue
            if k == 'bc':
                txt = tasks[ti]
                ti += 1
                steps, links = enrich(txt)
                hows = [h for h in how_for(txt) if h not in seen_how]
                seen_how.update(hows)
                out.append(dict(date=d.isoformat(), day=di, time=b['time'], kind="bootcamp", minutes=b['min'], role=b['role'], text=txt, steps=steps, links=[list(l) for l in links], how=hows, lab_note=b.get('lab')))
            elif k == 'us' and cu_day:
                cu_lab = cu_lab or b.get('lab')
            elif k == 'us':
                v = us_txt.get(f"{di}.{b['key']}", us_txt.get(b['key'], ''))
                text, steps, links = us_val(v)
                out.append(dict(date=d.isoformat(), day=di, time=b['time'], kind="uni_study", minutes=b['min'], role="", text=text, steps=steps, links=links, how=[], lab_note=b.get('lab')))
            elif k == 'wr':
                out.append(dict(date=d.isoformat(), day=di, time=b['time'], kind="review", minutes=45, role="wr", text="Haftalık değerlendirme formunu doldur (Hafta sekmesi).", steps=["Haftalık değerlendirme formunu doldur (Hafta sekmesi)."], links=[], how=[], lab_note=None))
            elif k == 'holiday':
                nm = cal['holidays'].get(di, 'Resmi tatil')
                out.append(dict(date=d.isoformat(), day=di, time="Tatil", kind="holiday", minutes=0, role="", text=f"{nm} — üniversite yok; hafif gün.", steps=[f"{nm} — üniversite yok; hafif gün."], links=[], how=[], lab_note=None))
        slots = day_clock.free_slots(d) if cu_day else []
        for j, cu in enumerate(CU_DAYS.get(d, [])):
            text, steps, links = us_val(cu)
            out.append(dict(date=d.isoformat(), day=di, time=day_clock.hhmm(slots[j]), kind="uni_study", minutes=60, role="camp", text=text, steps=steps, links=links, how=[], lab_note=cu_lab if j == 0 else None))

        day_blocks = out[day0:]
        for x in day_blocks:
            x['clock'] = x['time'][:5] if re.match(r"\d\d:\d\d", x['time'] or "") else ""
        day_blocks.sort(key=lambda x: x['clock'] or "99")
        out[day0:] = day_blocks
        for i, x in enumerate(out[day0:], 1):
            if x['kind'] != 'holiday': x['time'] = f"{i:02d}"
            x['text'] = _nodur(x['text'])
            x['steps'] = [_nodur(st) for st in x['steps']]
    assert ti == len(tasks), (key_prefix, ti, len(tasks))
    return out

def studyhub_weeks():
    out = []
    for x in C.CAL:
        if x['kind'] == 'content':
            w = B.BY_N_W[x['n']]
            us_txt = dict(US_DEFAULT_SPRING if w['semester'] == 'spring' else US_DEFAULT_FALL)
            us_txt.update(w.get('unistudy', {}))
            out.append(dict(n=w['n'], kind="content", title=w['title'], dates=w['dates'], start=x['start'].isoformat(), template=w['template'], month=w['month'], semester=w['semester'],
                            badge=w['badge'], plain=B.PLAIN[w['n']], goal=w['goal'], why=w['why'], topics=w['topics'], resources=[[B.R[r][0], B.R[r][1], note] for r, note in w['resources']],
                            practice=w['practice'], counts=w['counts'], assignment=w['assignment'], project=w['project'], uni=w['uni'], gate=w['gate'], lab_default=x['lab_default'], lab2_default=x['lab2_default'],
                            catchup=B.CATCHUP.get(w['n']), blocks=blocks_for(x, w['tasks'], us_txt, f"w{w['n']}")))
        else:
            cp = x['camp']
            ph = uni_sync.camp_phase(x)
            tasks = uni_sync.camp_tasks(x)
            us_txt = uni_sync.camp_unistudy(x)
            out.append(dict(n=100 + x['c'], kind="camp", title=f"KAMP — {'Güz' if cp['sem']=='fall' else 'Bahar'} {'vize' if cp['exam']=='vize' else 'final'} {'haftası' if cp['examweek'] else 'öncesi ' + str(cp['idx']) + '. hafta'}: {ph[0]}",
                            dates=x['dates'], start=x['start'].isoformat(), template=x['template'], month=0, semester=x['semester'], badge=C.badge_for(x), plain=uni_sync.camp_note(x),
                            goal=f"{ph[0]}: {ph[1]}.", why="3.70 hedefi: sınavdan 2 hafta önce bootcamp durur; içerik haftaları ertelenir, kaybolmaz.", topics=[], resources=[[v['name'], f"https://www.youtube.com/playlist?list={v['pl']}", v['why']] for v in tr_videos.SOURCES.values()],
                            practice=[], counts={"exercises": 0, "problems": 0, "assignments": 0, "projects": 0}, assignment="Yok (kamp)", project="Yok (kamp)", uni=uni_sync.camp_note(x), gate=uni_sync.camp_gate(x),
                            lab_default=x['lab_default'], lab2_default=x['lab2_default'], catchup=None, blocks=blocks_for(x, tasks, us_txt, f"k{x['c']}")))
    return out

def mac_weeks(sh):
    out = []
    for w in sh:
        tasks = [dict(day=DAYNAMES[b['day']], time=(b.get('clock') or b['time']), steps=b['steps'], links=b['links'], how=b['how'], kind=b['kind'], minutes=b['minutes']) for b in w['blocks'] if b['kind'] in ('bootcamp', 'uni_study')]
        out.append(dict(n=w['n'], kind=w['kind'], title=w['title'], dates=w['dates'], start=w['start'], plain=w['plain'], catchup=w.get('catchup'), goal=w['goal'], topics=w['topics'], gate=w['gate'],
                        tasks=tasks, assignment=w['assignment'], project=w['project'], uni=w['uni'], badge=w['badge']))
    return out

HERE = os.path.dirname(os.path.abspath(__file__))
STUDYHUB_DATA = os.environ.get("STUDYHUB_DATA", os.path.join(HERE, "..", "studyhub", "data"))
MAC_OUT = os.environ.get("MAC_OUT", os.path.join(HERE, "out", "mac_setup"))

if __name__ == "__main__":
    sh = studyhub_weeks()
    os.makedirs(STUDYHUB_DATA, exist_ok=True)
    json.dump(sh, open(os.path.join(STUDYHUB_DATA, 'weeks.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    uni = json.load(open(os.path.join(STUDYHUB_DATA, 'university.json'), encoding='utf-8'))
    uni['camps'] = [dict(c=x['c'], start=x['start'].isoformat(), end=x['end'].isoformat(), label=x['camp']['label'], exam=x['camp']['exam'], examweek=x['camp']['examweek']) for x in C.CAL if x['kind'] == 'camp']
    uni['videos'] = {k: dict(name=v['name'], playlist=f"https://www.youtube.com/playlist?list={v['pl']}", why=v['why'], backup=list(v['backup'])) for k, v in tr_videos.SOURCES.items()}
    uni['video_map'] = {course: {str(u): [[t, url] for t, url in tr_videos.videos_for(course, u, 6)] for u in range(1, 16)} for course in ("MATH1001", "PHYS1001", "PHYS1002", "CS1011", "ENEN1001")}
    uni['program_end'] = C.CAL[-1]['end'].isoformat()

    uni['syllabus']['CS1001'] = {str(k): v for k, v in uni_sync.CS1001.items()}
    uni['plan_start'] = C.PLAN_START.isoformat()

    uni['plan_version'] = "2026-10-23-vize-kampi"
    uni['vize_order'] = uni_sync.vize_order()

    uni['reset_progress'] = "2026-10-23-vize-kampi"
    uni.pop('carry_over', None)
    uni['lab_start'] = next(x['start'] for x in C.CAL if x['lab_default']).isoformat()
    json.dump(uni, open(os.path.join(STUDYHUB_DATA, 'university.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    os.makedirs(MAC_OUT, exist_ok=True)
    json.dump(mac_weeks(sh), open(os.path.join(MAC_OUT, 'weeks.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print("studyhub weeks:", len(sh), "| mac weeks:", len(sh), "| end:", uni['program_end'])


# Bootcamp hafta klasörlerini plandan üretir (v5: kamp haftaları + üniversite blokları + Türkçe video linkleri).
# Tekrar çalıştırmak güvenlidir: notes.md / review.md dosyalarına dokunmaz, PLAN.md'yi yeniler.
import json, os
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
weeks = json.load(open(os.path.join(root, '_setup', 'weeks.json'), encoding='utf-8'))
for w in weeks:
    camp = w.get('kind') == 'camp'
    d = os.path.join(root, f"kamp{w['n']-100:02d}" if camp else f"week{w['n']:02d}")
    os.makedirs(d, exist_ok=True)
    if not camp:
        os.makedirs(os.path.join(d, 'exercises'), exist_ok=True); os.makedirs(os.path.join(d, 'problems'), exist_ok=True)
    L = []
    head = f"KAMP {w['n']-100:02d}" if camp else f"Week {w['n']}"
    L.append(f"# {head} — {w['title']}\n\n{w['dates']} · {w.get('badge','')}\n\n> **Sade özet:** {w.get('plain','')}\n")
    if w.get('catchup'): L.append("## Telafi planı\n" + w['catchup'] + "\n")
    L.append("## Ana hedef\n" + w['goal'] + "\n" + ("\n## Konular\n" + "".join(f"- {t}\n" for t in w['topics']) if w['topics'] else ""))
    L.append("\n## Gün gün program\n")
    cur = None
    for t in w['tasks']:
        if t['day'] != cur:
            L.append(f"\n### {t['day']}\n"); cur = t['day']
        tag = "ÜNİVERSİTE" if t.get('kind') == 'uni_study' else "BOOTCAMP"
        L.append(f"\n- [ ] **{t['time']}** ({tag}, {t.get('minutes','')} dk)\n")
        if len(t['steps']) == 1: L.append(f"  {t['steps'][0]}\n")
        else: L.append("".join(f"  {i+1}. {s}\n" for i, s in enumerate(t['steps'])))
        if t['links']:
            L.append(("  İzlenecek videolar (Türkçe):\n" if t.get('kind') == 'uni_study' else "  Nereden açılır:\n") + "".join(f"  - [{l[0]}]({l[1]})" + (f" — {l[2]}" if len(l) > 2 and l[2] else "") + "\n" for l in t['links']))
        if t['how']:
            L.append("".join(f"  > {h}\n" for h in t['how']))
    L.append(f"\n## Assignment\n{w['assignment']}\n\n## Project\n{w['project']}\n\n## University integration\n{w['uni']}\n\n## Mastery Gate\n" + "".join(f"- [ ] {g}\n" for g in w['gate']))
    open(os.path.join(d, 'PLAN.md'), 'w', encoding='utf-8').write("".join(L))
    notes = os.path.join(d, 'notes.md')
    if not os.path.exists(notes):
        open(notes, 'w', encoding='utf-8').write(f"# {head} — notlar ({w['dates']})\n\n## Kendi cümlelerimle (bu haftanın kavramları)\n\n\n## Takıldım listesi\n\n\n## Sürekli yaptığım hatalar (hata defteri)\n\n")
    rev = os.path.join(d, 'review.md')
    if not os.path.exists(rev):
        open(rev, 'w', encoding='utf-8').write(f"# Weekly Review — {head} ({w['dates']})\n\n- Gerçek deep-work saati:\n- Çözülen egzersiz/problem sayısı:\n- En zorlandığım 3 konu:\n- Açıklayamadığım konu:\n- Sürekli yaptığım hatalar:\n- Mastery Gate geçiyor mu? (Evet / Kısmen / Hayır):\n- Puanlar (1–5): concept understanding __ · coding independently __ · debugging __ · problem solving __ · consistency __\n")
print(f"{len(weeks)} klasör hazır (40 week + 14 kamp): {root}")

# bootcamp-planner

Kaan'ın 51 takvim haftalık (40 içerik + 11 üniversite kampı), **AI-free** bilgisayar bilimi / yazılım mühendisliği bootcamp planının kaynak kodu. ABÜ Bilgisayar Mühendisliği 1. sınıf ders programıyla entegre. Genel durum: [`docs/PROJECT_STATUS.md`](docs/PROJECT_STATUS.md).

## Dosyalar
| Dosya | Sorumluluk |
|---|---|
| `weeks_01_08.py` … `weeks_33_40.py` | 40 içerik haftası: hedef, konular, kaynaklar, görevler, Mastery Gate |
| `weeks_patch.py` | Kamp sistemiyle tam haftaya dönüşen haftaların yeniden yazımı + metin düzeltmeleri |
| `calendar_plan.py` | Takvim: hangi takvim haftası içerik, hangisi kamp; tarihler, tatiller, üniversite haftası |
| `templates.py` | Gün/hafta şablonları (saat blokları); `bc_slots` = haftadaki bootcamp slotu sayısı |
| `uni_sync.py` | Syllabus konuları, üniversite çalışma blokları, kamp blokları (ders rotasyonu, fazlar) |
| `tr_videos.py` | Türkçe video kaynakları ve üni haftası → video eşlemesi |
| `resources.py`, `links.py` | Kaynak kataloğu ve görev metnini adımlara bölüp doğrudan linke çeviren çözücüler |
| `plain.py` | Sade özetler, sözlük, "nasıl okunur", telafi planı |
| `build.py` | `artifact.html` + `print.html` üretir (PDF için) |
| `export.py` | studyhub verisi (`../studyhub/data/`) + Mac klasör verisi (`out/mac_setup/weeks.json`) üretir |
| `university/` | LMS'ten çekilen syllabus'lar |
| `mac_setup/make_weeks.py` | Mac'te `~/bootcamp/weekNN` ve `kampNN` klasörlerini üretir |

## Kullanım
```bash
python3 build.py        # artifact.html + print.html (doğrulama: her haftada slot sayısı == görev sayısı)
python3 export.py       # build + studyhub/data/*.json + out/mac_setup/weeks.json
```
İki repo yan yana beklenir (`~/projeler/bootcamp-planner`, `~/projeler/studyhub`); farklıysa `STUDYHUB_DATA=/yol/studyhub/data python3 export.py`.
PDF: `print.html`'i Chromium ile yazdır (Playwright `page.pdf`, A4, arka plan açık).
Mac klasörleri: `out/mac_setup/weeks.json` → `~/bootcamp/_setup/weeks.json`, sonra `python3 ~/bootcamp/_setup/make_weeks.py` (notes/review'a dokunmaz).

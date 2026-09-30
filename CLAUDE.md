# bootcamp-planner — asistan bağlamı

Önce `docs/PROJECT_STATUS.md`'yi oku. Bu repo planın tek kaynağıdır (single source of truth); artifact, PDF, Mac klasörleri ve studyhub verisi buradan üretilir. Üretilen dosyaları elle düzenleme.

## Kurallar
- Bootcamp **AI-free**: planı düzenleyebilirsin, ama Kaan'ın bootcamp egzersizlerini/problemlerini asla çözme ve çözüm kodu yazma. Soru gelirse yalnızca ipucu ve kavram.
- Pedagojik ilkeler: erken proje yok, konu başına tek ana kaynak, spaced repetition, retrieval, kağıtta trace. Kaynaklar resmi/üniversite materyali (MIT OCW, CS50, resmi dokümantasyon).
- Plan dönem sonuna kadar dondurulmuş: yalnızca hata düzeltmesi ya da Kaan açıkça isterse değişiklik.
- Her değişiklikten sonra `python3 build.py` (içindeki `assert`'ler slot ↔ görev tutarlılığını denetler) ve gerekiyorsa `python3 export.py`.
- Takvim değişiklikleri yalnızca `calendar_plan.py`'de; hafta içerikleri `weeks_*.py` / `weeks_patch.py`'de.
- Kaan öğreniyor: kısa Türkçe açıklama, teknik terimler İngilizce; sonunda "What you should understand".

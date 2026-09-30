# -*- coding: utf-8 -*-
# Her hafta için sade Türkçe özet: "Bu hafta ne yapacaksın, neden, nasıl anlarsın bittiğini."
PLAIN = {
1: "Bilgisayara Python'u kuruyorsun ve ilk küçük programlarını yazıyorsun: sayı alan, hesap yapan, koşula göre farklı şey yazdıran 5–20 satırlık programlar. Her gün önce kısa bir ders videosu izliyor, sonra 6–8 küçük alıştırma yapıyorsun. Hafta sonunda 'if/else ile karar veren bir programı bakmadan yazabiliyor muyum?' sorusuna evet diyebilmelisin.",
2: "Döngü öğreniyorsun: bilgisayara bir işi tekrar tekrar yaptırmak (while, for). En önemli alışkanlık bu hafta başlıyor: döngünün her turunda değişkenlerin ne olduğunu kağıda tablo halinde yazmak (trace table). İlk kontrollü ödev (MIT'nin PS1'i) Cumartesi.",
3: "Bilgisayarın ondalık sayıları tam tutamadığını görüyorsun (0.1+0.2 ≠ 0.3) ve bir sayıyı 'aralığı ikiye böle böle' bulmayı (bisection) öğreniyorsun. Ayrıca hata bulmanın (debugging) 6 adımlık yöntemini ve VS Code'daki debugger'ı ilk kez kullanıyorsun.",
4: "Fonksiyon: kodu isimli, tekrar kullanılabilir parçalara bölmek. 'Parametre' fonksiyona verdiğin girdi, 'return' geri aldığın sonuç. Pazar günü ilk ay sınavı (Checkpoint 1): kapalı kitap, 1 saat, kendi kendine.",
5: "Metinlerle (string) çalışmayı ve ilk 'liste' kavramını öğreniyorsun. Hafta ortasından itibaren üniversite vizeleri öne geçiyor; bootcamp yavaşlıyor ama durmuyor.",
6: "Vize haftası. Bootcamp günde 60 dakika: listelerin kopyalanınca aslında kopyalanmadığını (iki ismin aynı listeyi göstermesi = aliasing) küçük deneylerle görüyorsun. Bu fikir C ayında 'pointer' olarak geri gelecek.",
7: "Sözlük yapısı (dict: anahtar→değer, telefon rehberi gibi), küme (set: tekrar yok) ve dosyaya yazıp okumayı öğreniyorsun. Artık program kapanınca veri kaybolmuyor.",
8: "Hataları yakalamak (try/except), kodu dosyalara bölmek (modül), veri ve davranışı bir arada tutan 'sınıf' (class) yazmak ve testleri otomatik çalıştırmak (pytest). Hafta sonunda ilk 'gerçek' program: öğrenci kayıt sistemi. Pazar Checkpoint 2.",
9: "Python'dan C'ye geçiyorsun. Aynı programları (döngü, koşul, fonksiyon) C'de yazarak 'derlenen dil' ne demek görüyorsun: kodu önce makine koduna çeviriyorsun (clang), sonra çalıştırıyorsun. Amaç C uzmanı olmak değil, bilgisayarın altını görmek.",
10: "C'de dizi (array) ve metin: bir dizinin bellekte yan yana kutular olduğunu, C'de metnin sonunda görünmez bir işaret ('\\0') bulunduğunu öğreniyorsun. Komut satırından argüman almayı ve C debugger'ı (lldb) kullanmayı görüyorsun.",
11: "Ayın en zor haftası: bellek. Her değişkenin bir adresi var; 'pointer' o adresi tutan değişken. Programın hafızayı nasıl istediğini (malloc) ve geri verdiğini (free), 'segmentation fault' hatasının ne olduğunu deneyerek öğreniyorsun. Her gün kağıda bellek çizimi yapıyorsun.",
12: "struct: birbirine ait alanları (ad, telefon, e-posta) tek tipte toplamak. Bunlarla küçük bir rehber programı yazıp dosyaya kaydediyorsun. Pazar Checkpoint 3 ile C ayı bitiyor.",
13: "Artık kod yazmaktan 'kodun maliyetini düşünmeye' geçiyorsun: bir yöntem 1000 elemanda hızlı ama 1 milyonda yavaş mı? (Big-O). Sıralı listede arama yapmanın hızlı yolunu (binary search) Python ve C'de yazıyorsun. Her problemde 4 soru: neden çalışıyor, maliyeti ne, uç durum ne, başka yol var mı?",
14: "Sıralama algoritmaları (selection, insertion, merge) ve recursion: bir fonksiyonun kendi kendini daha küçük problemle çağırması. Üniversite dersleri bitti, öğleden sonraları final çalışması.",
15: "Final haftası, bootcamp bakım düzeyi (60 dk/gün): yığın (stack: son giren ilk çıkar), kuyruk (queue: ilk giren ilk çıkar) ve bağlı liste (her eleman bir sonrakini gösterir).",
16: "Final haftası 2: sözlüğün (dict) içinin nasıl çalıştığını (hash table) ve ağaç yapısını (tree) hafif dozda görüyorsun.",
17: "Dönem arası, ilk tam kapasite hafta. Finallerde hafif geçilen veri yapılarını C'de gerçek bellekle yazıyorsun, grafta yol bulmayı (BFS/DFS) öğreniyorsun, Checkpoint 4'ü yapıyorsun ve matematiğe mantık/kümeler ile başlıyorsun.",
18: "Bir iddiayı 'ikna edici' değil 'kanıtlanmış' hale getirmek: ispat yöntemleri ve tümevarım. Tümevarım, geçen ayki recursion'ın matematik hali; algoritmaların doğru olduğunu artık matematikle söyleyebiliyorsun.",
19: "Graf teorisi (düğümler ve bağlantılar), sayma (kaç farklı şifre olabilir?) ve olasılığın temeli. Ayrıca donanıma başlıyorsun: en basit kapıdan (Nand) diğer mantık kapılarını kuruyorsun (Nand2Tetris).",
20: "Kapılardan toplayıcı, toplayıcıdan hesap birimi (ALU), sonra bellek ve en sonunda çalışan bir CPU kuruyorsun. Bu haftanın sonunda 'bilgisayar nasıl çalışır' sorusuna gate'ten Python'a kadar cevap verebiliyorsun. Checkpoint 5.",
21: "Terminal (shell) haftası: dosya sistemi, yollar, izinler, bir programın çıktısını başka programa vermek (pipe). Bandit adlı terminal oyunuyla pratik. Bahar dönemi Pazartesi başlıyor.",
22: "Git: kodun her sürümünü kaydetmek, dallara ayırmak (branch), birleştirmek (merge), çakışmayı çözmek. Tüm bootcamp klasörün Git'e giriyor ve GitHub'a yükleniyor.",
23: "Çalışan program = process. Süreçleri görmek, durdurmak, ortam değişkenleri, tekrarlayan işleri otomatikleştiren küçük shell script'ler.",
24: "Debugger ve profiler'ı derinlemesine (hangi fonksiyon yavaş?), Python paketleri ve sanal ortam (venv), C için Makefile. Bayram haftası, üniversite hafif. Checkpoint 6.",
25: "Ağ: iki program birbirini nasıl bulur (IP, port, DNS) ve nasıl konuşur (TCP). Kendi küçük sunucunu (socket ile) yazıyorsun; başka pencereden bağlanıp mesaj gönderiyorsun.",
26: "HTTP: tarayıcı ile sunucunun konuştuğu metin protokolü. Bir HTTP isteğini elle yazıyorsun, curl ile gerçek sitelere istek atıyorsun, JSON'u öğreniyorsun ve framework'süz küçük bir 'Notes API' sunucusu yazıyorsun.",
27: "Veritabanı: veriyi tablolar halinde tutmak. PostgreSQL kuruyor, tablo oluşturuyor, veri ekliyor, sorguluyor (SELECT), güncelliyor, siliyorsun. Notes API artık verisini veritabanında tutuyor.",
28: "Tabloları birleştirmek (JOIN), özetlemek (GROUP BY), hızlandırmak (index), doğru tasarlamak (normalizasyon) ve işlemleri güvenli yapmak (transaction). Cumartesi vize başlıyor; hafta sonu bakım düzeyi.",
29: "Vize haftası; hafif konu: web sayfasının iskeleti (HTML) ve görünümü (CSS). Günde 60 dakika, çoğu okuma ve küçük deneme.",
30: "Sayfa düzeni: Flexbox ve Grid ile yerleşim, telefona uyan (responsive) tasarım. İlk statik siteni yapıp GitHub Pages'ta yayınlıyorsun; Ay 7'nin tam checkpoint'i Pazar.",
31: "JavaScript: tarayıcının dili. Python bildiğin için hızlı gidiyorsun ama tuzakları (== vs ===, sort'un metin gibi sıralaması) bilinçli öğreniyorsun. Closure: fonksiyonun doğduğu ortamı hatırlaması.",
32: "Sayfayı JavaScript ile canlandırmak (DOM), tıklamalara tepki vermek (event), sunucudan veri çekmek (fetch, async/await). İlk ciddi web uygulaması (Bootcamp Tracker) başlıyor: tarayıcı → senin API'n → veritabanı. Checkpoint 8.",
33: "Backend'i Flask'a taşıyorsun ve Flask'ın senin elle yazdığın sunucudan neyi kolaylaştırdığını görüyorsun. Girdi doğrulama, hata işleme ve pytest ile otomatik test. Bayram, hafta sonu tatil.",
34: "İyi tasarım: kodu parçalara doğru bölmek (modül), parçaların birbirine az bağımlı olması (coupling), 'kötü kokan' kodu tanıyıp testler koruması altında düzeltmek (refactoring). Eski projelerini elden geçiriyorsun.",
35: "Parçaların birlikte çalışmasını test etmek (integration), API'yi kullanan gözüyle tasarlamak, belge yazmak (README, API sözleşmesi) ve kendi koduna 'code review' yapmak.",
36: "Web App 1'i 'bitmiş' sayılacak hale getiriyorsun (testler, doküman, temiz kurulum), Checkpoint 9, ve capstone için problem seçiyorsun. Cumartesi finaller başlıyor.",
37: "Final haftası; capstone'un tasarımı kağıtta: gereksinimler, veritabanı tabloları, API endpoint'leri, ekran taslakları. Kod yok, günde 60 dakika.",
38: "Final haftası 2; capstone iskeleti (repo, veritabanı, test altyapısı, boş ama çalışan sunucu). Cuma finaller bitiyor, hafta sonu ilk özellik.",
39: "Capstone'un ana özelliklerini uçtan uca yazıyorsun: veritabanı → API → arayüz, her gün çalışan bir sürüm, her özellik testli. Yeni konu yok; 10 ayın birleşimi.",
40: "Capstone'u canlıya alıyorsun (Render + Neon), belgeliyorsun, teknik savunmasını yazıp 15 dakikalık sunum kaydediyorsun. Final Checkpoint ve 10 ayın retrospektifi. Program biter.",
}

GLOSSARY = [
 ("Deep work / blok", "Telefonsuz, bildirimsiz, tek işe odaklı 60–90 dakikalık çalışma. Plandaki her bootcamp satırı bir bloktur."),
 ("Lecture", "Ders videosu. 'Lecture 3' = o kursun 3. dersi. Pasif izlenmez: 20 dakikada bir durdurup kendi cümlelerinle not alırsın."),
 ("Finger exercise", "MIT'nin ders sonrası 5–10 dakikalık minik alıştırmaları; parmak ısıtma gibi."),
 ("Mikro egzersiz", "5–15 satırlık, tek kavramı çalıştıran küçük program. '8 mikro egzersiz' = o gün 8 tane böyle program yazacaksın."),
 ("Problem set (PS)", "Birkaç kavramı birleştiren 20–60 satırlık problemler listesi. 'Problem Set W2' bu programın kendi problem seti; 'MIT PS1' MIT'nin ödevi."),
 ("Trace / trace table", "Kodu çalıştırmadan, satır satır kağıtta izleyip her adımda değişkenlerin değerini tabloya yazmak. Programcılığın en önemli alışkanlığı."),
 ("Retrieval practice", "Not bakmadan hatırlamaya çalışmak: 'bu haftanın 5 kavramını yaz' gibi. Yeniden okumaktan çok daha etkili öğrenme yöntemi."),
 ("Spaced repetition", "Bir konuyu öğrendikten 1 hafta, 1 ay sonra tekrar sormak. Bu yüzden her haftada önceki haftalardan sorular var."),
 ("Kod okuma", "Başkasının yazdığı (ders) kodu satır satır okuyup her satırın ne yaptığını yorum olarak yazmak. Yazmak kadar önemli."),
 ("Debugging", "Hata bulma. Plandaki 6 adım: belirti → tahmin (hipotez) → kanıt topla → asıl neden → en küçük düzeltme → doğrula."),
 ("Debugger", "Programı satır satır durdurup değişkenleri gösteren araç (VS Code'da F5, C'de lldb). 'Breakpoint' = durma noktası."),
 ("Guided assignment", "Adımları verilen kontrollü ödev: ne yapacağın belli, sen kodlarsın."),
 ("Semi-guided assignment", "Şartname (ne istendiği) verilir, tasarım (nasıl yapılacağı) senden."),
 ("Independent project", "Her şey senden: problem, tasarım, kod. Yalnızca son ayda."),
 ("Mastery Gate", "Haftanın sonunda 'geçtim mi?' listesi. Hepsini işaretleyemiyorsan sonraki haftanın ilk iki bloğu tekrar olur; sıra değişmez."),
 ("Checkpoint", "Her 4 haftada bir, kendine uyguladığın kapalı kitap sınav: kavram soruları + kod yazma + hata bulma + sesli anlatma. %75 altı → tekrar planı."),
 ("Weekly Review", "Pazar 45 dakika: kaç saat çalıştım, kaç problem çözdüm, en zor 3 konu, açıklayamadığım konu, sürekli hatalarım, 1–5 puanlar."),
 ("Kamp", "Vize/finalden 2 hafta önce başlayıp sınav dönemi bitene kadar süren, bootcamp'in tamamen durduğu, yalnızca üniversite çalışılan haftalar. Bootcamp haftaları kaybolmaz, ertelenir."),
 ("Hata defteri", "Yanlış çözdüğün her sorunun 'ne yaptım / doğrusu ne / neden' satırıyla tutulduğu defter; sınav öncesi son tekrar yalnızca buradan yapılır."),
 ("Lab haftası", "Fizik labının olduğu hafta; sayfadaki anahtarı açınca Pazartesi ve Perşembe blokları buna göre kayar."),
 ("US bloğu (university self-study)", "Ders dışında üniversite için kendi çalışman: problem çözme, ödev, sınav tekrarı. Bootcamp saatine sayılmaz."),
 ("25 dakika kuralı", "Bir problemde çözüme bakmadan en az 25 dakika uğraş. Baktıysan kapat, ertesi gün sıfırdan yaz."),
 ("Problem şablonu (4 soru)", "Week 13'ten itibaren her çözümde: neden çalışıyor? maliyeti (complexity) ne? uç durum (edge case) ne? alternatif var mı?"),
 ("Decomposition", "Büyük problemi küçük fonksiyonlara bölmek."),
 ("Abstraction", "Bir parçayı kullanırken içini bilmek zorunda olmamak (print'in içini bilmeden kullanman gibi)."),
 ("Mental model", "Bir kavramın kafandaki doğru resmi: 'değişken bir kutu değil, bir isim etiketidir' gibi. Plan sözdizimi (syntax) ezberi değil, bu resimleri kurmayı hedefler."),
 ("Big-O / complexity", "Bir algoritmanın girdi büyüdükçe ne kadar yavaşladığının ölçüsü. O(n): iki kat veri, iki kat süre; O(n²): iki kat veri, dört kat süre."),
 ("Edge case", "Uç durum: boş liste, sıfır, negatif sayı, çok büyük girdi. Hataların çoğu burada çıkar."),
 ("Invariant", "Döngünün her turunda doğru kalan cümle; kodun doğru olduğunu göstermenin yolu."),
 ("Prerequisite", "Ön koşul: bir konu, dayandığı konu öğrenilmeden verilmez. Planın sırası buna göre."),
 ("Toolchain", "Kod yazıp çalıştırmak için gereken araç zinciri: editör, derleyici/yorumlayıcı, debugger, terminal."),
 ("ASan (AddressSanitizer)", "C'de bellek hatalarını yakalayan araç; Apple Silicon Mac'te valgrind çalışmadığı için bunu kullanıyoruz."),
 ("Regression", "Bir değişiklikten sonra eskiden çalışan şeyin bozulması. 'Regression test' bunu yakalayan test."),
 ("Refactoring", "Kodun davranışını değiştirmeden yapısını iyileştirmek; ancak testler varken güvenlidir."),
 ("PR / code review", "Değişikliği bir 'pull request' olarak açıp (kendine bile) kontrol listesiyle gözden geçirmek."),
 ("Deployment", "Uygulamayı kendi bilgisayarından çıkarıp internette çalışan bir sunucuya koymak."),
 ("Capstone", "Programın sonundaki bağımsız bitirme projesi: frontend + backend + veritabanı + testler + canlıya alma + savunma."),
]

HOWTO = """
<h2>0. Bu program nasıl okunur</h2>
<p>Her hafta aynı şablona sahiptir; bir kez öğrenince 40 haftayı da okuyabilirsin. Üstte <strong>sade özet</strong> (o hafta ne yapacaksın, günlük dille), sonra <strong>ana hedef</strong> ve <strong>neden bu hafta</strong>, <strong>konular</strong> (öğrenilecek kavram listesi), <strong>kaynak</strong> (hangi dersin hangi videosu/bölümü; tıklanabilir), <strong>practice</strong> (kaç egzersiz, kaç problem), <strong>assignment/project</strong> (varsa), <strong>university integration</strong> (okulda o hafta ne işleniyor, bootcamp'le nasıl bağlanıyor), <strong>progress tracking</strong> (planlı saatler), <strong>gün gün program</strong> ve <strong>Mastery Gate</strong>.</p>
<p><strong>Gün kartı nasıl okunur.</strong> Her satır bir bloktur ve solundaki renk türünü söyler: yeşil çerçeveli satırlar bootcamp bloğu (kutucuğu var, sen işaretlersin), sarı satırlar üniversite dersi (saat OBS'den), sarı çerçeveli gri satırlar üniversite kendi çalışması, mor satırlar lab, kırmızı tatil, gri "serbest". Bir bootcamp satırı örneği:</p>
<div class="callout"><code>09:30–11:00 · 90 dk — MIT 6.100L Lecture 3 — Iteration (video) + notlar. while ile 'kaç kere çalışır?' sorusunu 4 örnekte tahmin et → Python Tutor'da doğrula.</code><br>Okunuşu: 09:30'da otur. MIT'nin Python kursunun 3. dersini (Iteration = döngüler) aç; Kaynak bölümündeki link seni videoya götürür. Videoyu izlerken 20 dakikada bir durdur, kendi cümlelerinle not al. Video bitince (yaklaşık 50 dk) kalan sürede 4 küçük while döngüsü yaz, çalıştırmadan önce kaç kere döneceğini tahmin et, sonra Python Tutor sitesine yapıştırıp adım adım izle. 11:00'de bitir; bitmediyse 'takıldım' listesine yaz ve bırak. Kutucuğu işaretle.</div>
<p><strong>Bir günün akışı.</strong> Sabah: sayfada bugünü aç (veya klasördeki PLAN.md). Bloklar sırayla; arada 10–20 dakika gerçek mola. Gün sonunda günün altındaki 4 küçük kutu: ders/okuma tamamlandı, egzersizler tamamlandı, takıldığım sorular işaretlendi, 5 dakikalık kısa tekrar yapıldı. Pazar: yeni konu yok; review, mini test, üniversite tekrarı, Weekly Review formu.</p>
<p><strong>Kaynaklar nasıl kullanılır.</strong> Her konu için bir ana kaynak var; "yardımcı" yazanlara yalnızca ana kaynak yetmediğinde bak. Linkler tam olarak o derse/bölüme gider. "1.25x" videoyu hızlı izle demektir; "ilk yarı" videonun sadece belirtilen kısmı gerekir demektir.</p>
<p><strong>Sayılar ne anlama geliyor.</strong> "Planned deep-work hours" o haftanın bootcamp blok toplamı; "University self-study" üniversite kendi çalışması (dersler hariç); "Exercises/Problems" o hafta yazacağın küçük program ve problem sayısı. Bunlar hedef, ceza değil: Weekly Review'de gerçekleşeni yazarsın ve iki hafta sonra şablon sana göre ayarlanır.</p>
<p><strong>Terimler.</strong> Belgenin sonundaki sözlük, planda geçen her teknik terimi Türkçe açıklar. Bir terimi anlamadan geçme; sözlükte yoksa not al, sonraki revizyonda eklenir.</p>
"""

CATCHUP = {
1: """<strong>Telafi planı — kaçırılan ders haftası (üni W2, 21–25 Eylül) bu hafta ve gelecek hafta kapatılır; bootcamp blokları değişmez, üniversite blokları ikiye bölünür.</strong>
<ul>
<li><strong>Bugün (Salı) ilk iş, 20 dk:</strong> LMS'te her dersin duyurularını ve OBS devamsızlığı kontrol et; CS 1011'de "Attendance – 28.09" ödevi var, teslim edilmediyse hocaya yaz. Her ders için notlarını paylaşacak bir sınıf arkadaşı belirle.</li>
<li><strong>Matematik I (öncelik 1):</strong> kaçırılan konu limit ve süreklilik, türevin temeli. Çarşamba 60 dk → limit tanımı + 8 limit problemi; Perşembe 09:00–11:00 → ilk saat süreklilik + L'Hospital öncesi limit türleri, ikinci saat bu haftanın konusu (türev kuralları); Pazar 45 dk → türev kuralları 8 problem. Bu hafta Cuma 16:15 bootcamp bloğu da Matematik'e verilir: limit + türev karışık 10 problem (bootcamp görevi Cumartesi'ye kayar, o gün 3 blok).</li>
<li><strong>Fizik I:</strong> kaçırılan konu ölçüm, birimler, boyut analizi, anlamlı basamak (üni W1–2). Cumartesi 90 dk → 40 dk bu konu (LMS: "Physics and Measurements" + Serway Ch.1, 6 problem), 50 dk bu haftanın konusu (tek boyutta hareket, LMS "MotionInOneDimension 01–03" + SampleProblems).</li>
<li><strong>Fizik II:</strong> Salı 60 dk → LMS "Chapter 23: Electric Field" slaytları + "Vector Conversions Example"; Coulomb yasası 4 problem. Vektör tekrarı Fizik I ile ortak.</li>
<li><strong>CS 1001:</strong> Pazartesi bloğu bu hafta yok (hafta Salı başlıyor); LMS'teki "Week 2 slides" (Python_Programming_Lecture_1.pptx) Perşembe 17:30 bootcamp bloğunun ilk 15 dakikasında hızlı geçilir — içeriği bootcamp Week 1 zaten kapsıyor.</li>
<li><strong>İngilizce:</strong> Pazar bloğunun 20 dk'sı → kitapçık Week 2 (hard/soft skills, paraphrasing, present tense); Week 3 dersinde işlenen instructional writing'i derste yakala.</li>
<li><strong>Etik:</strong> Pazar 15 dk → LMS "CS1011_Lecture_1" PDF'ini oku (tarih, algoritma nedir); syllabus'taki ödev/quiz tarihlerini takvime yaz.</li>
</ul>""",
2: """<strong>Telafi planı, 2. ve son hafta:</strong> Pazartesi 14:30 bloğu → CS 1001 Week 2–3 slaytlarını tarayıp okulun lab görevlerini yap (bootcamp ile aynı konu, hızlı). Çarşamba Matematik bloğunda limit/süreklilikten 5 karışık problem (telafi kontrolü) + türev 5 problem. Cumartesi Fizik I bloğunun ilk 20 dk'sı birim/boyut analizi kontrolü (3 problem), kalanı bu haftanın konusu. Pazar bloğunda "telafi bitti mi?" kontrolü: her ders için kaçırılan haftanın 3 problemini çözüp doğru çıkıyorsa telafi kapanır; çıkmıyorsa yalnızca o ders için Week 3 Çarşamba bloğu uzatılır. Bundan sonra program dönem sonuna kadar değişmeden uygulanır.""",
}

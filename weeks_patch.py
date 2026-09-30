# -*- coding: utf-8 -*-
"""Kamp sistemiyle (Eylül 2026) tam haftaya dönüşen eski 'Exam Mode' haftalarının yeniden yazımı.
Şablon slotları: FALL_A=12 (Pzt1 Sal2 Çar2 Per1 Cum2 Cts2 Paz2) · SPRING_B=14 (Pzt2 Sal2 Çar2 Per1 Cum2 Cts3 Paz2)
BREAK=16 (Pzt3 Sal3 Çar2 Per2 Cum2 Cts2 Paz2) · YEAR2=14 (Pzt–Cum 2, Cts2, Paz2)"""

PATCH = {}

PATCH[5] = dict(
 title="Strings derinlik + tuple/list giriş",
 goal="String'lerin değişmez (immutable) bir dizi olduğunu, indeks/dilimleme kurallarını ve tuple/list ile ilk 'koleksiyon' kavramını öğrenmek; string işleme problemlerini bakmadan çözebilmek.",
 why="Metin işleme her programın yarısıdır; indeks/dilim kuralları list, tuple ve (C'de) array için birebir aynı. Okul CS 1001 bu hafta Lists'te (üni W10) — bootcamp string + list girişiyle okulun tam arkasından geliyor; okul lab'ı retrieval sayılır.",
 topics=["String indeksleme, negatif indeks, slicing [a:b:c]", "Immutability: string 'değişmez', yeni string üretilir", "Sık string metotları: upper/lower/strip/split/join/find/replace/count", "in operatörü, len(), string karşılaştırma", "Tuple: değişmez dizi, çoklu dönüş değeri, unpacking", "List'e giriş: oluşturma, indeks, append, len, for ile gezme", "Lambda ve fonksiyon nesneleri (Lecture 9'un ilk kısmı, sezgisel)", "sorted() ile sıralama ve key=len (giriş; derinlik Hafta 6)"],
 practice=["14 string egzersizi", "8 tuple/list egzersizi", "6 problem", "Guided Assignment 5: Metin Analizcisi"],
 counts={"exercises": 22, "problems": 6, "assignments": 1, "projects": 0},
 assignment="Guided Assignment 5 — 'Metin Analizcisi': kullanıcıdan bir paragraf alır; kelime sayısı, en uzun kelime, sesli harf sayısı, her kelimenin ilk harfinden kısaltma, en sık karakter (döngü + count) ve 'tersten yazılışı' çıktılarını basar. Her özellik ayrı fonksiyon; main() hepsini çağırır; 5 test cümlesiyle elle doğrula.",
 project="Project yok",
 gate=["s[1:4], s[::-1], s[-3:] ne döndürür, bakmadan söyleyebiliyorum", "String'in immutable olduğunu ve s[0] = 'a' neden hata verir, açıklayabiliyorum", "split/join ile bir cümlenin kelimelerini tersten yazabiliyorum", "Tuple ile birden çok değer döndüren fonksiyon yazıp unpack edebiliyorum", "Listeyi for ile gezip en büyük elemanı max() kullanmadan bulabiliyorum", "Assignment 5 çalışıyor ve her fonksiyonun tek işi var"],
 tasks=[
  "MIT 6.100L Lecture 9 — Lambda Functions, Tuples, and Lists (video; lambda kısmını sezgisel düzeyde geç). Python Tutorial 3.1.2 Text. Not: 'string = karakter dizisi, indeks 0'dan başlar, dilim üst sınırı hariç'. Kağıda 'hello' için indeks tablosu (0..4 ve −5..−1) çiz.",
  "8 string egzersizi: ilk/son karakter, ters çevirme (slice ile), sesli harfleri sayma, boşlukları temizleme, kelime sayısı (split), baş harfleri büyütme, karakter frekansı (döngü + count), 'aba' alt-dizisini bulma (find). Her egzersizden önce çıktıyı tahmin et, sonra çalıştır.",
  "6 string egzersizi daha + immutability deneyi: `s[0] = 'x'` hatasını al, mesajı açıkla; aynı işi yeni string üreterek yap. CodingBat String-1'den 5 problem (bakmadan; 25 dk kuralı).",
  "Tuple + list giriş: Lecture 9'un tuple/list bölümü tekrar (15 dk) + 6 egzersiz: (min, max) döndüren fonksiyon; unpacking; listeye append ile toplama; listede en büyük eleman (döngüyle, max() kullanmadan); ortalama; indeks bulma.",
  "Lecture 9 finger exercises + bugünün yanlış çözümlerinde debugger: indeks hatalarını (IndexError) Variables panelinde yakala. 'Sürekli hatalar' listesine off-by-one'ı ekle. Python Tutor'da bir slice ifadesini adım adım izle.",
  "Perşembe (60 dk): Kod okuma — Lecture 9 lecture code, tuple/list bölümlerini satır satır açıkla (her satıra yorum). Retrieval: Hafta 1–4'ten 10 hızlı soru (5 dk, not bakmadan).",
  "Problem 1–3 (75 dk): kelime frekansı (split + döngü, dict YOK — iki liste ile), Sezar şifresi (string + fonksiyon; Hafta 4 shift_char'ı kullan), en uzun kelime. Her problemde önce girdi/çıktı örneğini kağıda yaz.",
  "Problem 4–6 (75 dk): (isim, not) tuple listesinden sınıf ortalaması ve en iyi 3; bir cümledeki kelimeleri uzunluğa göre sırala (sorted + key=len); string'de her kelimenin ilk harfinden kısaltma. Problem şablonu: neden çalışıyor / uç durum ne (boş string!).",
  "Guided Assignment 5 — Metin Analizcisi, bölüm 1: fonksiyon iskeletleri (her biri tek iş), kelime sayısı, en uzun kelime, sesli harf sayısı. Her fonksiyonu tek başına test et (print ile), sonra main().",
  "Assignment 5 bölüm 2: kısaltma, en sık karakter, tersten yazılış; 5 test cümlesi (boş, tek kelime, noktalama içeren, büyük/küçük karışık, çok boşluklu). Eksik/yanlışları düzelt; dosyayı bootcamp/week05/problems/ altına koy.",
  "Pazar review (90 dk): haftanın kavramlarını not bakmadan 1 sayfada özetle (indeks/slice kuralları, immutability, tuple vs list, split/join). Yanlış yaptığın 3 egzersizi sıfırdan yeniden yaz. Anki/kart: 10 string metodu.",
  "Pazar check (60 dk): haftalık mini test — 5 'çıktı ne olur' (slice/metot), 2 kod yazma (kelime tersleme, tuple döndüren fonksiyon), 1 hata düzeltme. Weekly Review'ü doldur; Mastery Gate'i işaretle; Hafta 6'nın 'Sade özet'ini oku.",
 ])

PATCH[6] = dict(
 title="Lists derinlik: mutability, aliasing, cloning, nested list, sort/sorted",
 goal="Listenin 'yerinde değişen' bir nesne olduğunu, iki ismin aynı listeyi paylaşabileceğini (aliasing), kopyalamanın nasıl yapıldığını ve iç içe listelerle (matris) çalışmayı öğrenmek; bu bellek modelini kağıda çizebilmek.",
 why="Aliasing, Python'daki en çok hata üreten kavramdır ve C ayında 'pointer' olarak geri gelir. Okul CS 1001 bu hafta Tuples'ta (üni W11) — bootcamp geçen hafta yaptı; okul dersi retrieval. Bu hafta list'i okulun önüne geçerek derinleştiriyorsun (okul lists'i üni W10'da yüzeysel işledi).",
 topics=["List mutability: append/extend/insert/remove/pop/sort yerinde değiştirir; dönüş değeri None tuzağı", "Aliasing: b = a aynı listeyi paylaşır; fonksiyona liste vermek de aliasing'dir (yan etki)", "Cloning: a[:], list(a), copy; sığ kopya vs derin kopya (nested list'te)", "sorted(a) vs a.sort(); key= ve reverse=", "Döngü içinde listeyi değiştirmenin tehlikesi (eleman atlama)", "Nested list (matris): satır/sütun erişimi, [[0]*3]*3 tuzağı", "List of tuples ile küçük kayıt tabloları", "Python Tutor ile bellek diyagramı okuma"],
 resources=[("6100l_videos", "Lecture 10 — Lists, Mutability; Lecture 11 — Aliasing, Cloning"), ("6100l_mat", "Lecture 10–11 finger exercises + lecture code"), ("pythontutor", "Aliasing'i ok (pointer) çizimiyle izle — bu hafta en önemli araç"), ("pytut_ds", "5.1 More on Lists (metot listesi), 5.3 Tuples"), ("codingbat", "List-1, List-2")],
 practice=["18 mikro egzersiz", "6 kod okuma parçası", "6 problem", "Guided Assignment 6: Not Defteri (list of tuples)"],
 counts={"exercises": 18, "problems": 6, "assignments": 1, "projects": 0},
 assignment="Guided Assignment 6 — 'Not Defteri': (isim, [notlar]) kayıtlarını listede tutar; ekle/sil/not gir/ortalama/en iyi öğrenci/sınıf ortalaması komutlarını döngüyle sunar; hiçbir fonksiyon global listeyi gizlice değiştirmez (parametre alır, gerekirse kopya döndürür). Kağıtta her fonksiyon için 'listeyi değiştiriyor mu?' tablosu.",
 project="Project yok",
 gate=["b = a sonrası b.append(1) neden a'yı da değiştirir, Python Tutor çizimiyle açıklayabiliyorum", "Bir listeyi kopyalamanın iki yolunu ve sığ kopyanın nested list'te neden yetmediğini yazabiliyorum", "sorted() ile .sort() arasındaki dönüş değeri farkını biliyorum; `x = a.sort()` hatasını tanıyorum", "3×3 matrisin satır ve sütun toplamlarını iç içe döngüyle yazabiliyorum", "Fonksiyonun listeyi yan etkiyle değiştirmesi ile yeni liste döndürmesi arasındaki farkı örnekle gösterebiliyorum", "Assignment 6 çalışıyor; her fonksiyonun 'değiştiriyor mu' tablosu doğru"],
 tasks=[
  "MIT 6.100L Lecture 10 — Lists, Mutability (video, 1.25x). 4 mikro egzersiz: append vs + farkı, pop dönüş değeri, insert indeks davranışı, `x = a.sort()` sonucu (None!). Her birini Python Tutor'da izle; kağıda 'isim → kutu' oku çiz.",
  "Lecture 10 devam: 5 mikro egzersiz — listedeki çiftleri kaldır (yeni liste üreterek), en büyük iki sayı, listeyi yerinde ters çevir vs reversed kopya, sort vs sorted (key=len ile), listeden tekrarları çıkar (in ile). Lecture 10 finger exercises.",
  "Döngü içinde listeyi değiştirme deneyi: `for x in a: a.remove(x)` — bilerek çalıştır, hangi elemanlar atlandı, neden? Kağıtta indeks/eleman tablosu. Doğru yol: yeni liste üret veya kopya üzerinde gez. 3 egzersiz.",
  "MIT 6.100L Lecture 11 — Aliasing, Cloning (video). En önemli deney: `a = [1,2]; b = a; b.append(3); print(a)`. Ok çizimini kağıda çiz. 3 mikro egzersiz: alias tespiti (is), a[:] ile kopya, list(a) ile kopya.",
  "4 mikro egzersiz: fonksiyona liste verip içini değiştirmek (yan etki) vs yeni liste döndürmek; cloning ile yan etkiyi önlemek; nested list'te sığ kopya tuzağı (`[[0]*3]*3` — bir satırı değiştir, hepsi değişti, neden?). Lecture 11 finger exercises.",
  "Perşembe (60 dk): Kod okuma — Lecture 10–11 lecture code'dan aliasing örnekleri; 'hangi satırda hangi isim hangi nesneye işaret ediyor' tablosu tut (6 parça). Retrieval: Hafta 5 string 8 soru.",
  "Problem 1–3 (75 dk): 3×3 matris — satır toplamları, sütun toplamları, transpoz (yeni matris); (isim, not) tuple listesini nota göre sırala (sorted + key + reverse); iki listenin ortak elemanları (iç içe döngü, set YOK). Şablon 4 soru.",
  "Problem 4–6 (75 dk): 'listeyi döndür' (rotate) — hem yerinde hem kopya ile; en sık tekrar eden eleman (iki paralel liste); alışveriş listesi birleştirme — extend vs + vs append farkını çıktıyla göster. Uç durum: boş liste.",
  "Guided Assignment 6 — Not Defteri bölüm 1: veri modeli (list of (isim, [notlar])); ekle/sil/not gir fonksiyonları; her fonksiyonun üstüne yorum: 'listeyi değiştirir / değiştirmez'. Komut döngüsü (while + input).",
  "Assignment 6 bölüm 2: ortalama, en iyi öğrenci, sınıf ortalaması, listeleme; 'değiştiriyor mu' tablosunu Python Tutor ile doğrula; boş liste ve olmayan isim uç durumları. week06/problems/ altına koy.",
  "Assignment 6 bölüm 3 + CodingBat List-1 (6 problem) + List-2 (4 problem). Assignment'ta bir yan etki hatası bilerek yarat (kopyasız parametre), gözlemle, düzelt; hata defterine 'yan etki' maddesi.",
  "Pazar review (90 dk): haftanın kavramlarını not bakmadan özetle (mutability, aliasing, cloning, sığ/derin kopya, sort/sorted); 3 bellek diyagramını kağıttan yeniden çiz. Hafta 5–6 birleşik retrieval 10 soru.",
  "Pazar check (60 dk): haftalık mini test — 4 'çıktı ne olur' (aliasing), 2 kod yazma (matris sütun toplamı, kopya döndüren fonksiyon), 1 'döngü içinde remove' hatasını düzelt. Weekly Review; Gate'i işaretle; Hafta 7 özetini oku.",
 ])

PATCH[14] = dict(
 title="Sorting (selection, insertion, merge) ve recursion — dönem arası son hafta",
 badge="Dönem arası son hafta · 22 Şubat'ta bahar dönemi başlıyor",
 assignment="Assignment 12 (semi-guided) — 'Sıralama Laboratuvarı': selection/insertion/merge sort'u Python ve C'de yaz; n = 10³, 10⁴, 10⁵ için süre ölç (time / clock), tabloyu ve 'neden' açıklamasını README'ye yaz; rastgele/sıralı/tersten sıralı girdi farkını gözlemle.",
 counts={"exercises": 8, "problems": 6, "assignments": 1, "projects": 0},
 practice=["8 recursion egzersizi", "3 sıralama algoritmasını Python + C'de yaz", "6 kağıt yürütme", "CS50 Sort egzersizi", "6 problem", "Assignment 12: Sıralama Laboratuvarı"],
 gate=["Selection ve insertion sort'u 8 elemanlı dizide kağıtta adım adım yürütebiliyorum", "Merge sort'un neden n log n olduğunu ağaç çizerek anlatabiliyorum", "Faktöriyel, Fibonacci, string ters çevirme ve toplam'ı recursion ile bakmadan yazabiliyorum; base case eksikse ne olur biliyorum", "Recursive çağrıların call stack'te nasıl dizildiğini Python Tutor ile gösterebiliyorum", "Assignment 12 süre tablosu ve açıklaması hazır; C sürümü ASan temiz"],
 tasks=[
  "CS50 Week 3 Lecture — selection/bubble/insertion sort bölümleri (~40 dk) + Shorts: Selection Sort, Insertion Sort. 8 elemanlı diziyi kağıtta selection ve insertion ile sırala (her geçişi yaz). VisuAlgo ile doğrula.",
  "Selection sort + insertion sort: Python'da yaz; her ikisi için invariant cümlesi ('i. geçişten sonra ilk i eleman sıralı') ve O(n²) gerekçesi. Sıralı girdi ile insertion sort'un neden hızlı olduğunu gözlemle.",
  "Aynı iki algoritmayı C'de yaz (array + swap fonksiyonu; ASan ile derle). CS50 Problem Set 3 'Sort' egzersizi: sort1/2/3'ü çalışma süresinden tanı; gerekçeni yaz.",
  "6.100L Lecture 15 — Recursion (video). Python Tutor'da factorial(4) çağrı yığınını izle; kağıtta çiz (Hafta 11'deki stack frame'lerle aynı şey!). 4 recursion egzersizi: faktöriyel, toplam(n), üs alma, basamak toplamı.",
  "6.100L Lecture 16 — Recursion on Non-Numerics (video). 4 egzersiz: string ters çevirme, palindrom, listedeki maksimum, Hanoi kuleleri (adım sayısı). Her birinde base case'i sil ve ne olduğunu gör (RecursionError).",
  "Recursion vs iteration: Hafta 2'deki 3 döngü problemini recursion ile, bugünkü 3 recursion problemini döngüyle yaz. Hangisi daha okunabilir, neden? 5 madde. Python'un recursion limitini (sys.getrecursionlimit) ölç.",
  "6.100L Lecture 24 — Sorting Algorithms (video) + CS50 Week 3 merge sort bölümü + Short: Merge Sort. Merge sort'u 8 elemanlı dizide kağıtta ağaç olarak çiz (böl → birleştir). 'Neden log n seviye, her seviyede n iş' açıklaması.",
  "Merge sort: Python'da yaz (merge yardımcı fonksiyonu ayrı; önce merge'i 5 çift listeyle test et). Sonra C'de (geçici dizi malloc — free unutma, ASan).",
  "Assignment 12 — Sıralama Laboratuvarı bölüm 1: üç algoritma tek dosyada (Python) + zamanlama (time.perf_counter); n = 10³/10⁴/10⁵; rastgele/sıralı/tersten girdi; tablo.",
  "Assignment 12 bölüm 2: C sürümlerinin zamanlaması (clock()), Python ile karşılaştırma; README: tablo + 'neden n² ve n log n böyle görünüyor' + 'insertion sort sıralı girdide neden kazanıyor'. Git commit.",
  "Problem 1–2: (1) sayma sıralaması fikri — 0–100 arası notları O(n) sırala (neden mümkün?); (2) bir listede en yakın iki sayı (önce sırala, sonra komşulara bak) — şablon 4 soru.",
  "Problem 3–4: 'k-inci en küçük eleman' — sıralayıp indeksle (O(n log n)); alternatif fikirleri tartış (yazma). Recursion ile alt küme toplamı var mı (küçük n). Şablon.",
  "Problem 5–6: recursion ile ikili (binary) string'lerin tümünü üretme (n bit) + iterasyona çevirme denemesi; iki sıralı listeyi birleştirme (merge) ile 'k sıralı listeyi birleştirme' (basit yol). Şablon.",
  "Kod okuma: CS50 source3/ sort örnekleri ve 6.100L Lecture 24 lecture code; her fonksiyona Big-O yorumu. Hafta 13–14 retrieval: 8 sıralama/arama sorusu.",
  "Pazar review (90 dk): 'Algoritma analizi ve sıralama' tek sayfa özet (3 sıralama tablo: fikir, invariant, Big-O, ne zaman). Sürekli hatalar listesini güncelle. Bahar dönemi hazırlığı: OBS'de ders programını kontrol et, bootcamp bloklarını gerekirse kaydır.",
  "Pazar check (60 dk): haftalık mini test (40 dk): 1 kağıtta insertion sort, 1 merge adımı, 2 recursion kodlama, 1 'sonsuz recursion'ı düzelt. Weekly Review; Gate'i işaretle. Hafta 15 (stack/queue/linked list) özetini oku.",
 ])

PATCH[15] = dict(
 title="Stack, queue, linked list — bahar dönemi 1. hafta",
 goal="Stack/queue'nun 'sıra kuralı', linked list'in 'düğüm + işaretçi' yapısı olduğunu kavramak; üçünü Python'da sınıf olarak yazıp Big-O maliyetlerini array ile karşılaştırmak; problemlerde doğru yapıyı seçebilmek.",
 why="Bu üç yapı her algoritmanın yapı taşı: call stack (Hafta 11), BFS kuyruğu (Hafta 17), hash table zincirleri (Hafta 16) hepsi bunlardan kurulur. Bahar dönemi başladı; üniversite blokları OBS programına göre kaydırılır.",
 topics=["Stack (LIFO): push/pop/peek; kullanım: call stack, geri al, parantez dengeleme, postfix hesaplama", "Queue (FIFO): enqueue/dequeue; kullanım: sıra simülasyonu, BFS; collections.deque neden list'ten iyi", "Linked list: node {value, next}; başa/sona/ortaya ekleme, silme, arama, ters çevirme", "Array vs linked list: erişim O(1)/O(n), başa ekleme O(n)/O(1); ne zaman hangisi", "Dynamic array (Python list) büyüme fikri: amortized O(1) append (6.006 L2)", "Doubly linked list ve circular buffer (yalnızca kavram)", "Kağıtta düğüm diyagramı — Hafta 11 pointer diliyle"],
 resources=[("cs50_w5", "Lecture Week 5 — ilk yarı: stack/queue, linked lists + Shorts: Stacks, Queues, Singly-Linked Lists"), ("6006_videos", "Lecture 2 — Data Structures and Dynamic Arrays"), ("visualgo", "/list görselleştirmesi"), ("ods", "Ch.3 Linked Lists (3.1 SLList)")],
 practice=["12 egzersiz: Stack/Queue/LinkedList sınıfları + metotları", "8 kağıt diyagramı", "6 problem", "Assignment 13: Metin Editörü Geri-Al"],
 counts={"exercises": 12, "problems": 6, "assignments": 1, "projects": 0},
 assignment="Assignment 13 (semi-guided) — 'Geri Al/Yinele': tek satırlık metin editörü simülasyonu; yaz/sil komutları iki stack ile geri al (undo) ve yinele (redo) edilir; komut geçmişi linked list'te tutulur ve `history` ile listelenir; 10 komutluk senaryo testi + README'de neden iki stack.",
 project="Project yok",
 gate=["Stack ve queue farkını gerçek hayat + programlama örneğiyle söyleyebiliyorum", "Linked list'te başa ekleme, arama ve silme kodunu Python'da bakmadan yazabiliyorum", "Linked list vs array: erişim/ekleme/silme maliyetlerini tablo halinde çıkarabiliyorum", "Parantez dengeleme ve postfix hesaplamayı stack ile çözebiliyorum", "Linked list'i yerinde ters çevirebiliyorum (kağıtta 3 ok çizimi ile)", "Assignment 13 çalışıyor; undo/redo 10 komutluk senaryoda doğru"],
 tasks=[
  "CS50 Week 5 Lecture — stack/queue bölümü (~25 dk) + Shorts: Stacks, Queues. Kağıtta 5 push/2 pop adımını çiz. Python'da Stack sınıfı (list ile push/pop/peek/is_empty) — pop boşken ne olmalı? (exception).",
  "Stack uygulamaları: parantez dengeleme `([]{})` (klasik), postfix ifade hesaplama `3 4 + 2 *`, 'geri al' (undo) simülasyonu. 3 egzersiz + her biri için kağıtta stack durumu.",
  "Queue: collections.deque ile Queue sınıfı (enqueue/dequeue/peek). Neden list.pop(0) O(n)? Ölç: 10⁵ eleman için list vs deque. 'Yazıcı kuyruğu' simülasyonu (5 iş, sırayla) + 'sıcak patates' (Josephus) problemi.",
  "CS50 Week 5 Lecture — linked list bölümü (~35 dk, 1.25x) + Short: Singly-Linked Lists. Kağıtta: 3 düğümlü listeye başa ve ortaya ekleme, ok çizimi (Hafta 11 pointer diyagramıyla aynı dil). Python'da Node + LinkedList: push_front, __str__, __len__.",
  "LinkedList: find, insert_after, delete(value), push_back (tail pointer ile O(1)). Python Tutor'da 3 düğümün heap'te nasıl durduğunu izle. 4 egzersiz.",
  "Perşembe (60 dk): Linked list'i yerinde ters çevirme (prev/cur/next üçlüsü) — önce kağıtta 4 düğümle her adımı çiz, sonra kodla. Retrieval: Hafta 14 sorting 6 soru.",
  "6.006 Lecture 2 — Data Structures and Dynamic Arrays (1.25x): amortized O(1) append fikri. Deney: Python list'in kapasitesini sys.getsizeof ile büyürken gözlemle; tabloyu yaz. Array vs linked list maliyet tablosu (erişim, başa/sona ekleme, silme, arama).",
  "Problem 1–3 (75 dk): (1) iki stack ile queue; (2) linked list'te orta düğümü tek geçişte bul (iki hız); (3) linked list'te döngü var mı (Floyd). Şablon 4 soru; her biri için Big-O.",
  "Assignment 13 — Geri Al/Yinele bölüm 1: komut modeli, iki stack (undo/redo), yaz/sil komutları; her komuttan sonra metin ve iki stack'in durumunu yazdır; 5 komutluk elle senaryo.",
  "Assignment 13 bölüm 2: komut geçmişi linked list (append + history listeleme + son k komutu göster), redo stack'in yeni komutta neden temizlendiği; 10 komutluk senaryo testi; README. Git commit.",
  "Problem 4–6 (90 dk): (4) iki sıralı linked list'i birleştir (merge — Hafta 14 bağı); (5) linked list'ten tekrarları kaldır; (6) 'son k düğüm' — tek geçiş. Kağıtta ok çizimi zorunlu.",
  "Open Data Structures Ch.3.1 SLList okuması (ödevin doğrulaması) + kod okuma: CS50 Week 5 list kodu (C) — her satıra 'heap/stack/pointer' yorumu; Python sürümünle karşılaştır.",
  "Pazar review (90 dk): 3 yapıyı not bakmadan özetle (tanım, işlem, Big-O, kullanım); 3 diyagramı yeniden çiz; Hafta 11 pointer ↔ Python referans eşlemesini 1 paragraf yaz.",
  "Pazar check (60 dk): mini test — stack ile parantez, queue simülasyonu, linked list delete, 1 hata düzeltme (kayıp düğüm). Weekly Review; Gate'i işaretle; Hafta 16 (hash table, BST) özetini oku.",
 ])

PATCH[16] = dict(
 title="Hash table ve binary search tree — dict'in içi, ağacın recursion'ı",
 goal="Hash table'ın 'anahtar → indeks' fikri ve collision'la dict'in ortalama O(1) olduğunu; BST'nin recursive yapısını ve O(log n) aramasını kavramak; ikisini Python'da sıfırdan yazıp ölçmek.",
 why="dict ve set'in (Hafta 7) neden bu kadar hızlı olduğunun cevabı hash table; ağaç ise recursion'ın (Hafta 14) veri yapısı hali ve dosya sistemi/DOM/veritabanı indeksinin (Hafta 28 B-tree) temeli. Checkpoint 4, köprü haftasında (Hafta 17) yapılır.",
 topics=["Hash function, bucket, collision (chaining, open addressing kavramı) — dict'in içi", "Load factor ve rehash: neden ortalama O(1), en kötü O(n)", "Python'da hash(), __hash__/__eq__ sözleşmesi; neden list hashlenemez", "Binary tree, binary search tree: ekleme/arama/min/max recursive", "Traversal: in-order (sıralı çıktı), pre-order, post-order; height", "Dengesiz BST → O(n) (sıralı ekleme); dengeli ağaç fikri (AVL, yalnızca kavram)", "Trie (yalnızca kavram, CS50)"],
 resources=[("cs50_w5", "Lecture Week 5 — ikinci yarı: hash tables, trees, tries + Shorts: Hash Tables, Tries"), ("6006_videos", "Lecture 4 — Hashing (ilk 40 dk); Lecture 6 — Binary Trees I (ilk 30 dk)"), ("visualgo", "/hashtable, /bst"), ("ods", "Ch.5 Hash Tables (5.1), Ch.6 Binary Trees (6.1–6.2)")],
 practice=["12 egzersiz: HashTable ve BST sınıfları", "8 kağıt diyagramı", "6 problem", "Assignment 14: Kelime Sayacı — dict'siz"],
 counts={"exercises": 12, "problems": 6, "assignments": 1, "projects": 0},
 assignment="Assignment 14 (semi-guided) — 'Kelime Sayacı, dict'siz': bir metin dosyasındaki kelime frekanslarını kendi HashTable sınıfınla say (chaining; rehash var), en sık 10 kelimeyi BST ile sıralayarak yazdır; aynı işi dict ile yapan sürümle süre ve doğruluk karşılaştırması README'de.",
 project="Project yok",
 gate=["Hash table'ın 'anahtar → indeks' fikrini ve collision'ı örnekle anlatabiliyorum", "Load factor'ün neden önemli olduğunu ve rehash'in ne zaman tetiklendiğini söyleyebiliyorum", "BST'de arama, ekleme ve in-order traversal'ı recursive olarak bakmadan yazabiliyorum", "Sıralı ekleme ile BST'nin neden O(n)'e düştüğünü çizerek gösterebiliyorum", "Neden dict O(1) ortalama, BST O(log n), linked list O(n) — söyleyebiliyorum", "Assignment 14 doğru sayıyor ve dict sürümüyle sonucu aynı"],
 tasks=[
  "CS50 Week 5 Lecture — hash table bölümü (~30 dk) + Short: Hash Tables. Kağıtta 8 kovalı tablo, 6 anahtar, en az 1 çakışma çiz. Python'da HashTable (list of lists, chaining): hash fonksiyonu (sum of ord % size), put/get.",
  "HashTable: delete, __contains__, __len__; kötü hash fonksiyonu deneyi (hep 0 döndür → hepsi tek kovada → O(n)); iyi/kötü fonksiyonla 10⁴ anahtarda süre ölç. 4 egzersiz.",
  "HashTable: boyut büyütme (rehash) — load factor > 0.75'te 2x; neden gerekli? Rehash öncesi/sonrası kova doluluk histogramı yazdır. 6.006 Lecture 4 — Hashing ilk 40 dk (kavramsal).",
  "Python'da hash(): `hash('a')`, `hash(1) == hash(1.0)`, neden list hashlenemez (TypeError) ama tuple hashlenir; __hash__/__eq__ sözleşmesi (küçük Point sınıfı). 3 egzersiz + Hafta 7 dict/set retrieval 6 soru.",
  "CS50 Week 5 Lecture — trees + tries bölümü (~25 dk). Kağıtta 7 elemanlı BST kur (ekleme sırasına göre şekil değişir — 2 farklı sıra dene). Python'da BST: Node, insert (recursive), search (recursive). Python Tutor'da recursive çağrıyı izle.",
  "Perşembe (60 dk): BST — in-order traversal (sıralı çıktı verdiğini gör), min/max, height (recursive). Kağıtta 3 traversal sırasını 7 düğümlü ağaçta yaz.",
  "6.006 Lecture 6 — Binary Trees I (ilk 30 dk): sequence/set interface'i ve ağaç yüksekliği. Deney: 1..1000 sıralı ekle → height ölç; rastgele ekle → height ölç; süre farkı. 'Dengeli ağaç neden lazım' 1 paragraf.",
  "Problem 1–3 (75 dk): (1) iki listenin kesişimi — önce iç içe döngü O(n²), sonra kendi HashTable'ınla O(n); (2) BST'de k-inci en küçük (in-order + sayaç); (3) BST geçerli mi (min/max aralık ile recursive). Şablon.",
  "Assignment 14 — Kelime Sayacı bölüm 1: dosya okuma (Hafta 7), kelime temizleme (Hafta 5), HashTable ile sayım; 3 farklı metinle doğrula (dict sürümüyle karşılaştırarak).",
  "Assignment 14 bölüm 2: (kelime, sayı) çiftlerini sayıya göre BST'ye ekle, in-order (tersten) ile en sık 10; süre karşılaştırması (HashTable vs dict), README (hash fonksiyonu seçimi, load factor, gözlemler). Git commit.",
  "Problem 4–6 (90 dk): (4) BST silme (3 durum: yaprak, tek çocuk, iki çocuk — önce kağıtta); (5) ağaç level-order traversal (queue ile — Hafta 15 bağı); (6) 'anagram grupları' — anahtar = sorted(kelime), kendi HashTable'ın. Şablon.",
  "Open Data Structures 5.1 + 6.1–6.2 okuması; kod okuma: CS50 Week 5 hash table C kodu — her satıra pointer/malloc yorumu; Python sürümünle eşle. Trie'yi kağıtta 5 kelimeyle çiz (yalnızca kavram).",
  "Pazar review (90 dk): Ay 4 yapıları için Big-O tablosu (array, linked list, stack, queue, hash table, BST): ekleme/silme/arama/erişim. Hafta 13–16 birleşik retrieval 12 soru. Hafta 17 köprü haftası + Checkpoint 4 planını oku.",
  "Pazar check (60 dk): mini test — hash tablo çizimi (çakışmalı), BST insert/search kodlama, in-order çıktısı, 1 'sonsuz recursion' hatası. Weekly Review; Gate'i işaretle.",
 ])

PATCH[28] = dict(
 title="JOIN, GROUP BY, index, normalization, transactions/ACID + Checkpoint 7",
 badge="Yaz (üniversite yok) · tam kapasite + Ay 7 Checkpoint",
 practice=["PGExercises Basic (tamamı) + Joins (ilk 12) + Aggregates (ilk 6)", "24 JOIN/GROUP BY sorgusu", "3 normalizasyon egzersizi", "index ölçümü (önce/sonra)", "Checkpoint 7 (Pazar)"],
 counts={"exercises": 34, "problems": 3, "assignments": 1, "projects": 0},
 assignment="Semi-guided Assignment 14 — 'Okul Veritabanı' (Hafta 27 şeması): 3NF'e getir, 20 satırlık gerçekçi veri, 12 rapor sorgusu (JOIN + GROUP BY + HAVING + subquery), 2 index (EXPLAIN ANALYZE ile gerekçe), 1 transaction senaryosu (kayıt + kontenjan düşürme, hata durumunda ROLLBACK), tümü `schema.sql`, `seed.sql`, `queries.sql` dosyalarında; README.",
 gate=["INNER ve LEFT JOIN farkını sonuç satır sayısıyla gösterebiliyorum", "GROUP BY + HAVING ile 'en az 2 dersi olan öğrenciler' sorgusunu bakmadan yazabiliyorum", "Bir tablonun neden 3NF olmadığını ve nasıl bölüneceğini açıklayabiliyorum", "Index'in neyi hızlandırıp neyi yavaşlattığını EXPLAIN ile gösterebiliyorum", "ACID'in 4 harfini birer senaryo ile açıklayabiliyorum", "Checkpoint 7'den ≥ %75 aldım"],
 tasks=[
  "PostgreSQL Ch.7.2 (joins) + CS50 SQL Week 1'in join kısmı (tekrar 15 dk). 10 JOIN sorgusu: öğrenci–ders eşleşmeleri, hiç dersi olmayan öğrenciler (LEFT JOIN + IS NULL), 3 tablolu join, join + ORDER BY. Her sorgu için beklenen satır sayısını önce tahmin et.",
  "GROUP BY/HAVING (Ch.7.2.3): 8 sorgu — ders başına ortalama, en kalabalık ders, HAVING COUNT ≥ 2, ders başına en yüksek not (join + group). PGExercises Basic bölümünü bitir.",
  "Subquery/CTE (Ch.7.8): 6 sorgu — ortalamanın üstündekiler (scalar subquery), WHERE IN, WITH ile iki adımlı rapor, EXISTS. Aynı soruyu JOIN ile ve subquery ile yaz; EXPLAIN ile planları karşılaştır.",
  "CS50 SQL Week 2 — Designing (video + notlar): normalization. 3 egzersiz: (1) tek tabloda tutulan 'sipariş' verisini 3 tabloya böl, anomalileri göster; (2) Hafta 27 şemanı 1NF→3NF kontrolünden geçir; (3) many-to-many için ara tablo. Assignment 14 schema.sql.",
  "PostgreSQL Ch.11 Indexes + CS50 SQL Week 5 (index kısmı). Deney: 100k satırlık tablo üret (generate_series), `EXPLAIN ANALYZE SELECT ... WHERE email = ...` önce/sonra CREATE INDEX; süre farkı; INSERT yavaşlar mı? B-tree = Hafta 16 BST'nin disk hali.",
  "Index derinlik: composite index ve sütun sırası, LIKE 'abc%' index kullanır mı, index'in kullanılmadığı sorgu (fonksiyon sarmalı). 4 deney + tablo. PGExercises Joins ilk 6.",
  "PostgreSQL Ch.13.1–13.2 + CS50 SQL Week 5 (transaction kısmı). ACID senaryoları: iki psql penceresi, BEGIN'de değişiklik diğerinde görünmüyor (isolation); hata → ROLLBACK (atomicity). Assignment 14 transaction senaryosu (kontenjan) — psycopg ile de yaz.",
  "Views (CREATE VIEW) + kısa: neden view; 3 rapor view'ı. PGExercises Joins 7–12 + Aggregates ilk 6.",
  "Assignment 14 — seed.sql (20 gerçekçi satır) + 12 rapor sorgusu (queries.sql); her sorguya yorum satırı: 'ne soruyor, beklenen satır'.",
  "Assignment 14 — 2 index + EXPLAIN gerekçesi, transaction senaryosu, README (şema diyagramı, 3NF kararları); temiz DB'de `psql -f` ile baştan kurulum testi. Git commit.",
  "Problem 1–3: (1) 'en çok dersi olan öğrenci' — üç farklı yazım (subquery, CTE, window ROW_NUMBER — kavramsal); (2) 'hiç notu olmayan dersler'; (3) 'aylara göre kayıt sayısı' (date_trunc). Şablon 4 soru (complexity yerine: plan).",
  "Kod okuma: PGExercises'ın çözümlerini (kendi çözdükten sonra) oku; 5 sorguda farkı açıkla. Sorgularını 'başkası okuyacak' gibi biçimle (girinti, alias, büyük anahtar kelime).",
  "Ay 7 kapsamlı review (Hafta 25–28): networking + HTTP + SQL tek sayfa 'istemci → DNS → TCP → HTTP → sunucu → SQL → tablo' zinciri; mini test yanlışlarını yeniden çöz; retrieval 20 soru.",
  "Notes API (Hafta 26–27) veritabanı katmanına JOIN'li bir endpoint ekle (ör. /notes?tag=) + index; EXPLAIN ile önce/sonra. Git commit.",
  "Pazar: CHECKPOINT 7 (90 dk, closed-book + psql): 6 kavram (join türleri, 3NF, index, ACID, TCP vs UDP, HTTP status), 4 sorgu yazma, 1 şema düzeltme, 1 'yavaş sorgu'yu EXPLAIN ile teşhis. Puanla; <75 ise Hafta 29'un ilk iki bloğu tekrar.",
  "Pazar check (60 dk): checkpoint yanlışlarını analiz et; Ay 7'nin 5 en zayıf noktasını yaz. Weekly Review; Gate'i işaretle; Hafta 29 (HTML/CSS) özetini oku.",
 ])

PATCH[29] = dict(
 title="HTML semantiği + CSS temelleri: belge yapısı, seçiciler, box model, cascade",
 badge="Yaz (üniversite yok) · tam kapasite · Ay 8 Web başlıyor",
 goal="Web sayfasının anlam katmanını (semantik HTML) ve görünüm katmanını (CSS: seçici, specificity, cascade, box model) öğrenmek; DevTools ile herhangi bir sitenin yapısını okuyabilmek; ilk 4 sayfayı elle yazmak.",
 why="Ay 7'de HTTP ile 'metin' olarak gelen şey işte bu HTML. Semantik + box model olmadan Hafta 30 layout ve Hafta 32 DOM anlaşılmaz; DevTools ise web'in debugger'ı.",
 practice=["12 egzersiz (HTML) + 10 egzersiz (CSS)", "4 sayfa elle", "DevTools ile 6 site incelemesi", "4 problem", "Assignment 15: Kişisel Sayfa"],
 counts={"exercises": 22, "problems": 4, "assignments": 1, "projects": 0},
 assignment="Assignment 15 (semi-guided) — 'Kişisel Sayfa v1': semantik iskeletli (header/nav/main/section/footer) 3 sayfalı site (hakkımda, projeler tablosu, iletişim formu — form gönderimi yok); tek style.css; box model ve seçicilerle tutarlı tipografi; her sayfa HTML validator'dan geçer; GitHub'a push.",
 gate=["Semantik etiketlerle 'blog yazısı' iskeletini bakmadan yazabiliyorum", "Specificity sırasını (inline > id > class > element) ve cascade'i açıklayabiliyorum; bir çakışmada hangi kuralın kazanacağını hesaplayabiliyorum", "Box model'i DevTools'ta gösterip margin/padding farkını ve box-sizing'i söyleyebiliyorum", "Inheritance'ın hangi özelliklerde çalıştığını (color evet, margin hayır) deneyle gösterebiliyorum", "Assignment 15 validator'dan temiz geçiyor ve 3 sayfa ortak CSS kullanıyor"],
 tasks=[
  "MDN Getting started — Environment setup + Your first website (okuma) + MDN Structuring content — Basic HTML syntax, What's in the head, Headings/paragraphs → `index.html`: doctype, head (meta charset, viewport, title), h1, 3 paragraf. Tarayıcıda aç; DevTools Elements'ta ağacı gör (DOM'un ilk görünümü).",
  "MDN — Emphasis, Lists, Links, Images → sayfa 2: ders notu (liste, bağlantı, görsel, alt metni). Mutlak/göreli URL (Hafta 25 URL parçaları!). 6 egzersiz: iç içe liste, sayfa içi bağlantı (#id), figure/figcaption, yeni sekmede açma, e-posta bağlantısı, görsel boyutu.",
  "MDN — Structuring documents (semantic) → sayfa 3: header/nav/main/article/aside/footer ile 'haftalık rapor' iskeleti. 2 haber sitesini DevTools'ta incele: semantik kullanıyorlar mı? div soup örneğini semantik hale çevir (egzersiz).",
  "Tablo ve form etiketlerine giriş: MDN Tables (temel) + form/input/label/button (yalnızca yapı; davranış Hafta 32) → sayfa 4: notlar tablosu + iletişim formu. HTML validator (validator.w3.org) ile 4 sayfayı kontrol et; her hatayı düzelt ve nedenini yaz.",
  "MDN Styling basics — What is CSS + Getting started + Basic selectors → `style.css` bağla; element/class/id/attribute seçicileri, combinator'lar (a b, a > b, a + b). Specificity deneyi: aynı elemana 4 kural, hangisi kazandı, neden? (0,1,0) notasyonuyla hesapla.",
  "MDN — Box model → DevTools 'Computed' sekmesinde box'ı incele; padding/margin/border deneyi 3 kutuyla; display block vs inline vs inline-block; box-sizing: border-box neden herkes kullanıyor? Margin collapsing deneyi.",
  "Cascade + inheritance: color miras alınır, margin alınmaz — dene; inherit/initial/unset; !important neden kaçınılır. 5 egzersiz. MDN 'Handling conflicts' makalesi.",
  "Renk/yazı tipi/birimler: rem vs px vs em vs %, line-height, Google Fonts bağlama, sistem font stack; renk (hex/rgb/hsl), kontrast (WCAG oranı kontrolü). Tipografi ölçeği kur (1.25 oranı) ve 4 sayfaya uygula.",
  "DevTools derinlik: 6 sitede 'bu stil nereden geliyor' takibi (Styles panelinde üstü çizili kuralları oku — cascade'in görselleşmesi); bir sitenin CSS'ini canlı değiştir; Network sekmesinde HTML/CSS isteklerini gör (Hafta 26 HTTP bağı).",
  "Assignment 15 — Kişisel Sayfa bölüm 1: iskelet (3 sayfa, ortak header/nav/footer), içerik, semantik kontrol, validator.",
  "Assignment 15 bölüm 2: style.css — değişkenler (--renk), tipografi ölçeği, kutu stilleri, nav görünümü, tablo stili; DevTools ile her kuralın etkisini doğrula. GitHub'a push (Hafta 22 Git akışı).",
  "Problem 1–4: (1) verilen 'div soup' sayfayı semantik + erişilebilir hale getir; (2) specificity bulmacası (6 kural, sonucu tahmin et, sonra dene); (3) kutu ölçüleri hesaplama (content-box vs border-box, kağıtta); (4) 'CSS çalışmıyor' hata avı (yol, selector, yazım). Şablon: neden çalışıyor / alternatif.",
  "Kod okuma: MDN örnek sayfalarından 2 tanesinin HTML+CSS'ini satır satır açıkla; erişilebilirlik giriş (alt, label-for, başlık hiyerarşisi) — MDN Accessibility ilk makale.",
  "Retrieval + hata defteri: Hafta 25–28 (HTTP/SQL) 10 soru; bu haftanın 10 CSS kavramı için kart. Hafta 30 layout ön okuma: MDN CSS layout 'Introduction' (yalnızca oku).",
  "Pazar review (90 dk): HTML/CSS temel özet 1 sayfa (etiketler, seçiciler, specificity hesabı, box model çizimi, cascade sırası). Assignment 15'i telefondan aç — neden bozuk görünüyor? (Hafta 30'un motivasyonu).",
  "Pazar check (60 dk): mini test — semantik iskelet yazma, 3 specificity sorusu, box model hesabı, 1 'stil uygulanmıyor' hatası. Weekly Review; Gate'i işaretle; Hafta 30 özetini oku.",
 ])

PATCH[36] = dict(
 title="Web App 1 tamamlama + Checkpoint 9 + capstone fikri, gereksinimler ve veri modeli taslağı",
 badge="Yaz son haftası (üniversite yok) · Ay 9 Checkpoint · 13 Eylül'de 2. sınıf başlıyor",
 practice=["Web App 1 DoD kontrol listesi (20 madde)", "Checkpoint 9", "Capstone: 3 aday problem karşılaştırma + seçim + 10 kullanıcı hikayesi + ER taslağı + risk listesi"],
 project="WEB APP 1 — tamamlanır (v1.0 tag). CAPSTONE — problem seçimi, ön gereksinimler, veri modeli taslağı ve riskler (docs/capstone/00-idea.md, 01-requirements.md taslak, 02-risks.md, ER taslağı).",
 gate=["Web App 1 temiz klonda README ile 10 dakikada çalışıyor ve `make test` yeşil", "Checkpoint 9'dan ≥ %75 aldım", "Capstone problemini 3 alternatif arasından gerekçeli seçtim; kapsam dışı listem var", "10 kullanıcı hikayesinin kabul kriterleri yazılı; ER taslağı 3NF", "Web App 1 retrospektifini (en büyük bug + nasıl bulundu) yazdım", "2. sınıf güz programı için bootcamp bloklarını kaydırma planım hazır"],
 tasks=[
  "Definition of Done listesi (20 madde) → Web App 1'i madde madde kontrol et; eksikleri issue olarak GitHub'a aç (etiket: bug/docs/test). Teknik borç envanteri: 10 madde, öncelik.",
  "Web App 1 son sprint 1: en yüksek öncelikli 3 issue (PR + self-review). Temiz klon testi: başka klasöre `git clone` → README adımları → çalıştı mı?",
  "Web App 1 son sprint 2: kalan kritik issue'lar; test kapsamını ölç (pytest --cov) ve en zayıf modüle 3 test ekle.",
  "Web App 1 son sprint 3: CHANGELOG v1.0, tag `v1.0`, GitHub Release notu. Retrospektif: docs/retro.md — en büyük bug, nasıl bulundu (araç + yöntem), tekrar yapsam ne değişir (5 madde).",
  "Ay 9 kapsamlı review: test/tasarım/refactoring/API/doküman/review özetlerini birleştir; Hafta 33–35 mini test yanlışlarını yeniden çöz. Retrieval: 20 soru (Ay 7–9).",
  "'Ürün demo': Web App 1 için 3 dakikalık ekran kaydı veya yazılı demo senaryosu; GitHub README'sine ekran görüntüsü. Bu, capstone savunmasının provası.",
  "CHECKPOINT 9 (closed-book + repo, 90 dk): (a) 6 kavram (test piramidi, cohesion/coupling, RI, idempotency, ADR, review), (b) 2 pratik: verilen kötü modülü refactor et (testli); verilen API'ye integration test yaz, (c) 1 PR review (5 sorun), (d) Web App 1 mimarisini 5 dk sesli savun. <75 ise capstone tasarım haftasında 2 tekrar bloğu.",
  "Checkpoint 9 analizi (60 dk): yanlışları çöz, Ay 9'un 5 zayıf noktası; Hafta 37–40 için 'kaçınılacak hatalar' listesi.",
  "Capstone fikir: 3 aday problem (ör. 'ders/ödev takip + not hesaplayıcı', 'kişisel kütüphane/ödünç takibi', 'antrenman/alışkanlık günlüğü') — her biri için: kullanıcı, 3 tablo, 6 endpoint, 4 haftada yapılabilir mi, risk. Karşılaştırma tablosu → seçim + gerekçe (docs/capstone/00-idea.md).",
  "10 kullanıcı hikayesi + kabul kriterleri + kapsam dışı listesi (docs/capstone/01-requirements.md taslak). 'Şunları yapmayacağım' listesi en az 8 madde. 6.102 Reading 04 spec dili.",
  "Capstone veri modeli ilk taslak — kağıtta ER diyagramı (tablolar, alanlar, ilişkiler; Hafta 28 3NF); her hikaye hangi tabloları kullanıyor tablosu.",
  "Capstone riskleri: 5 risk + azaltma planı (docs/capstone/02-risks.md); 2. sınıf güz programının (OBS) bootcamp bloklarına etkisi: hangi bloklar nereye kayar — takvimi güncelle.",
  "Kod okuma: kendi Web App 1 kodunu 'yeni gelen geliştirici' gözüyle oku; 10 iyileştirme notu (yapılmayacak, yalnızca öğrenme). En iyi 3'ünü capstone'da uygulayacak şekilde not et.",
  "Portfolyo: GitHub profil README (Ay 1–9 projeleri, her biri 1 cümle + link); Web App 1 ve en iyi 3 assignment'ı sabitle.",
  "Pazar review (90 dk): Ay 9 kapanış notu; 10 ayın tüm assignment/proje listesini çıkar (ne öğrendim sütunu). Weekly Review; Gate'i işaretle.",
  "Pazar check (60 dk): Hafta 37 tasarım görevlerini oku; docs/capstone klasörünü düzenle; 2. sınıf ilk hafta programına göre Hafta 37 bloklarını kaydır.",
 ])

PATCH[37] = dict(
 title="Capstone tasarım fazı: gereksinim, veri modeli, API sözleşmesi, ekran taslakları, mimari, test planı",
 badge="2. sınıf güz 1. hafta — OBS programı çıkınca üniversite bloklarını ekle, bootcamp bloklarını kaydır",
 goal="Capstone'un tüm tasarım kararlarını yazılı hale getirmek: gereksinimler kesinleşir, veri modeli 3NF'e getirilir ve schema.sql yazılır, API sözleşmesi OpenAPI yapısında yazılır, ekran taslakları çizilir, mimari ve test planı belgelenir; iş planı günlere bölünür.",
 practice=["8 tasarım belgesi", "3 tasarım review turu (tutarlılık)", "schema.sql psql'de kurulur"],
 counts={"exercises": 0, "problems": 0, "assignments": 0, "projects": 1},
 assignment="Assignment yok (capstone tasarım)",
 gate=["Must/should/could/won't listesi kesin ve 'must' 3 haftaya sığıyor", "schema.sql psql'de hatasız kuruluyor; 3NF ve tüm FK/CHECK kısıtları yazılı", "Her ekranın hangi endpoint'i çağırdığı tabloda; her endpoint'in hata formatı yazılı", "Test planında her must-hikayenin en az 1 testi var", "07-plan.md'de Hafta 38–40 günlük hedefler ve kesme sırası var"],
 tasks=[
  "Gereksinimler: 01-requirements.md kesinleştir — MoSCoW; her must hikayesi için kabul kriteri + spec dili (girdi/çıktı/hata). Kapsam dışı listesi. 6.102 Reading 05 kontrol listesiyle gözden geçir.",
  "Gereksinim review: her hikayeyi 'nasıl test ederim' sorusuyla oku; belirsiz olanları yeniden yaz; öncelik sırası (must 1..n).",
  "Veri modeli: ER diyagramı → 02-data-model.md; her ilişki için kardinalite; 3NF kontrolü; 2 index kararı ve gerekçesi (Hafta 28).",
  "schema.sql (tipler, PK/FK, UNIQUE, CHECK, NOT NULL, ON DELETE davranışı) — psql'de temiz DB'ye kur, `\\d` ile doğrula; seed.sql taslağı (5 satır/tablo). PostgreSQL Ch.5 referans.",
  "API sözleşmesi: 03-api.yaml (paths, methods, request/response şemaları, hata formatı, sayfalama/filtre) — Hafta 35 YAML'ı şablon; learn.openapis.org Structure/Paths.",
  "API review: her must hikayesi → hangi endpoint'ler; eksik/fazla endpoint; idempotency ve status code tablosu (Hafta 26); örnek curl komutları listesi.",
  "Ekran taslakları: 04-screens.md — sayfa listesi, her sayfa için kağıt taslağı (fotoğraf) + kullanılan endpoint'ler + hata/boş/yükleniyor durumları.",
  "Mimari: 05-architecture.md — katmanlar (route/service/repo), modül listesi ve sorumluluklar, bağımlılık yönü, ADT'ler (spec + RI), yapılandırma (env), hata stratejisi, logging. Hafta 34 belgesini şablon al.",
  "Test planı: 06-test-plan.md (unit/integration/manuel; her must hikayesi → test; test DB stratejisi — Hafta 33 conftest). 'Bitti' tanımı (DoD) capstone için.",
  "İş planı: 07-plan.md — Hafta 38 (iskelet + must 1–2), 39 (must 3..n + should), 40 (kalite, deploy, savunma); günlük hedefler + 'zaman kalmazsa kesilecekler' sırası; üniversite sınav/ödev tarihleri (OBS) plana işlenir.",
  "Tutarlılık review 1: API ↔ ekran ↔ şema çapraz kontrol tablosu (her alan 3 yerde de aynı isimde mi?); tutarsızlıkları düzelt.",
  "Deployment ön kararı: Render (+ Neon) mı, kendi VDS'in (Docker + Caddy) mi? Artı/eksi tablosu, env değişkenleri listesi, docs/deploy.md taslağı. ADR olarak yaz.",
  "Pazar review (90 dk): tüm tasarım belgelerini baştan oku; 'bir yabancı bunu okuyup yapabilir mi' testi; eksikleri kapat. 2. sınıf ders programına göre Hafta 38 bloklarını kaydır.",
  "Pazar check (60 dk): Weekly Review; Gate'i işaretle; Hafta 38 iskelet görevlerini oku; repo adı ve README başlığını belirle.",
 ])

PATCH[38] = dict(
 title="Capstone iskelet (repo, şema, migration, test altyapısı, health endpoint, frontend iskeleti) + ilk 2 must özelliği",
 badge="2. sınıf güz — üniversite bloklarını OBS'ye göre ekle",
 goal="Capstone için 'boş ama çalışan' iskeleti kurmak: repo, venv, Makefile, şema + seed, test altyapısı, health endpoint, frontend iskeleti, deployment hesapları; ardından ilk iki must özelliğini uçtan uca (DB → API → UI, testli) bitirmek.",
 practice=["6 iskelet görevi", "must 1 ve must 2 uçtan uca", "2 PR + self-review"],
 counts={"exercises": 0, "problems": 0, "assignments": 0, "projects": 1},
 assignment="Assignment yok (capstone)",
 project="CAPSTONE — iskelet: repo + araçlar + şema + test altyapısı + health endpoint + frontend iskeleti + deployment hesapları; must özelliği 1 ve 2 (uçtan uca, testli).",
 gate=["`git clone` → `make setup` → `make db-reset` → `make test` → `make run` zinciri temiz makinede çalışıyor", "health endpoint + hata işleyiciler + logging hazır", "Test altyapısı gerçek DB ile izole çalışıyor", "Deployment hesapları/sunucu hazır, env değişkenleri listelendi", "Must 1 ve must 2 uçtan uca çalışıyor; her biri integration testli ve PR ile merge edildi"],
 tasks=[
  "Repo: `capstone/` — venv, requirements (flask, psycopg[binary], pytest), Makefile (setup/run/test/lint/db-reset), .gitignore, .env.example, README iskeleti (amaç + kurulum). İlk commit + GitHub.",
  "DB: schema.sql (tasarımdan) + seed.sql + `make db-reset` (dropdb/createdb/psql -f). psql'de tabloları ve kısıtları doğrula (`\\d`).",
  "Backend iskelet: app factory, config (env: DATABASE_URL, PORT), `/api/v1/health`, 404/400/500 handler'ları + logging, repo katmanı bağlantı yardımcıları. curl ile health.",
  "Test altyapısı: conftest (test DB, şema kurulumu, transaction rollback fixture), Flask test client; 3 test (health, 404 formatı, DB bağlantısı). `make test` yeşil.",
  "Frontend iskelet: index.html (semantik + Hafta 30 layout), style.css (değişkenler, tipografi), api.js (fetch sarmalayıcı: hata/JSON/timeout), ui.js (render yardımcıları), boş durum ekranı.",
  "Deployment hazırlığı: Render + Neon hesapları VEYA VDS'de Docker + Caddy (Hafta 37 ADR'ine göre); uzak DB'ye psql ile bağlan (Hafta 25 port/DNS!), env listesi docs/deploy.md; `make check` (test + lint).",
  "Must özelliği 1 — repo + service katmanı, test-first (önce integration test, sonra kod); spec (Hafta 34 ADT dili) fonksiyon başlarına.",
  "Must özelliği 1 — endpoint + hata durumları + UI (fetch + render + hata/boş durum); PR + self-review (Google checklist) + merge.",
  "Must özelliği 2 — spec + testler (kırmızı), repo/service; kağıtta veri akışı: UI → API → service → repo → DB.",
  "Must özelliği 2 — endpoint + UI; PR + self-review + merge; temiz klon testi; README güncelle (özellik listesi, ekran görüntüsü).",
  "Kalite turu: iki özelliğin testlerini gözden geçir (edge case: boş, yetkisiz, olmayan id), logging çıktısını oku; ilk deploy denemesi (health endpoint canlıda).",
  "Retrieval + hata defteri: Ay 9 kavramlarından 10 soru; bu haftanın 'tekrar eden hatası' ne? 07-plan.md'yi gerçek hıza göre güncelle (kesme sırası).",
  "Pazar review (90 dk): must 3..n'in tasarımı (spec + testler yazılır, kod gelecek hafta); iskeletin temiz klon testi; iş planı güncelle.",
  "Pazar check (60 dk): Weekly Review + Hafta 39 günlük planını güncelle (kalan must listesi, kesme sırası). Gate'i işaretle.",
 ])

# Küçük metin düzeltmeleri (kamp sistemi öncesi ifadeler)
REPLACE = {
 13: [("Son ders haftası", "Güz dönemi"), ("Exam Mode", "final kampı")],
 17: [("Final dönemine denk gelen veri yapılarını", "Hafta 15–16'daki veri yapılarını"), ("(finaller nedeniyle taşındı)", ""), ("finaller nedeniyle taşındı", ""), ("sınav haftalarında bakım düzeyinde kalan konuları 24 saatlik bir haftada tam derinliğe çıkarıyoruz", "Hafta 15–16'nın Python'da yazılan veri yapılarını C'de gerçek bellekle yeniden kurup graf gezintisiyle tamamlıyoruz")],
 27: [("VİZE 10–18 Nisan (gelecek hafta Cumartesi başlıyor). Bu hafta üniversite blokları vize tekrarı: her ders için konu listesi ve çözülmüş problem sayısı takip et. Hafta 28 Perşembe'den itibaren Exam Mode-lite, Hafta 29 tam Exam Mode.", "")],
 33: [("Tatil Pazar — check", "Pazar — check"), ("Tatil Pazar — review", "Pazar — review"), ("Final planını kontrol et.", "")],
 35: [("Final planı: Hafta 36 Cumartesi'den (5 Haziran) itibaren Exam Mode.", "Hafta 36 planını (Web App 1 kapanışı + capstone fikri) oku.")],
 39: [("Bütünleme 3–11 Temmuz — girmen gerekiyorsa Hafta 40 sonrası için Exam Mode uygulanır; capstone teslimi 1 hafta kayar (bu normaldir).", "Bütünleme gerekmediyse yaz planı aynen; gerekirse (3–11 Temmuz 2027) yaz haftalarından biri kamp olur, takvim 1 hafta kayar.")],
 40: [("Bütünleme (3–11 Temmuz) gerekiyorsa: Hafta 40'ı Exam Mode yap, deployment ve savunmayı 5–11 Temmuz'a kaydır — program 41. haftaya uzar, bu planlanmış esnekliktir.", "Program sonu: capstone savunması + 10 ay retrospektifi; 2. sınıf güz dersleriyle birlikte yürür (OBS'ye göre bloklar kaydırılır).")],
 30: [("Ay 7 tam checkpoint (Pazar)", "Ay 7 checkpoint tekrarı (Pazar)"), ("+ tam Checkpoint 7", "+ Checkpoint 7 tekrarı"),
      ("Checkpoint sonrası review (60 dk): Ay 7 tam özet", "Ay 7 tekrar bloğu (60 dk): Hafta 28 Checkpoint 7'nin yanlışlarını yeniden çöz; Ay 7 özet")],
}

UNI_NEUTRAL = {15: "Bahar dönemi 1. haftası: OBS programı yayınlanınca üniversite bloklarını yerleştir; ilk hafta ödev/quiz yükü düşüktür.",
               16: "Bahar dönemi 2. haftası: her dersin syllabus'unu LMS'ten indir, sınav tarihlerini takvime işle (kamp tarihleri sabit: 29 Mart, 24 Mayıs).",
               28: "", 29: "", 36: "", 37: "", 38: "", 5: "", 6: "", 14: ""}
def apply(weeks):
    for w in weeks:
        p = PATCH.get(w['n'])
        if p:
            w.update(p)
            if w['n'] in UNI_NEUTRAL: w['uni'] = UNI_NEUTRAL[w['n']]
        for a, b in REPLACE.get(w['n'], []):
            for k in ('title', 'badge', 'goal', 'why', 'uni', 'assignment', 'project'):
                if isinstance(w.get(k), str): w[k] = w[k].replace(a, b)
            w['tasks'] = [t.replace(a, b) for t in w['tasks']]
            w['gate'] = [t.replace(a, b) for t in w['gate']]
            w['practice'] = [t.replace(a, b) for t in w['practice']]

PLAIN_PATCH = {
 5: "Metinlerle (string) çalışmayı ve ilk 'liste' kavramını öğreniyorsun: harflere indeksle ulaşmak, parça almak (slice), kelimelere bölmek. Hafta sonunda ilk metin analiz programın (kelime sayısı, en uzun kelime, kısaltma) çalışıyor. Vize kampından dönüş haftası: ilk blok kamp öncesi kavramların hızlı tekrarıyla başlar.",
 6: "Listelerin 'kopyalanınca aslında kopyalanmadığını' (iki ismin aynı listeyi göstermesi = aliasing) deneylerle görüyorsun ve bellek çizimi yapmayı öğreniyorsun. Bu fikir C ayında 'pointer' olarak geri gelecek. Matris (iç içe liste) ve sıralama (sort/sorted) de bu hafta; hafta sonunda Not Defteri programı.",
 13: "Artık kod yazmaktan 'kodun maliyetini düşünmeye' geçiyorsun: bir yöntem 1000 elemanda hızlı ama 1 milyonda yavaş mı? (Big-O). Sıralı listede arama yapmanın hızlı yolunu (binary search) Python ve C'de yazıyorsun. Dönem arası: üniversite yok, tam kapasite.",
 14: "Sıralama algoritmaları (selection, insertion, merge) ve recursion: bir fonksiyonun kendi kendini daha küçük problemle çağırması. Dönem arasının son haftası; Pazartesi bahar dönemi başlıyor.",
 15: "Bahar dönemi ilk hafta. Yığın (stack: son giren ilk çıkar), kuyruk (queue: ilk giren ilk çıkar) ve bağlı liste (her eleman bir sonrakini gösterir) — üçünü de kendin yazıyorsun; hafta sonunda geri al/yinele (undo/redo) programı.",
 16: "Sözlüğün (dict) içinin nasıl çalıştığını (hash table) ve ağaç yapısını (binary search tree) sıfırdan yazıyorsun; hangisinin ne zaman hızlı olduğunu ölçüyorsun. Hafta sonunda dict kullanmadan kelime sayan program.",
 17: "Ramazan Bayramı haftası (Pazartesi–Perşembe ders yok, bootcamp tam gün). Veri yapılarını C'de gerçek bellekle yazıyorsun, grafta yol bulmayı (BFS/DFS) öğreniyorsun, Checkpoint 4'ü yapıyorsun ve matematiğe mantık/kümeler ile başlıyorsun.",
 28: "Tabloları birleştirmek (JOIN), özetlemek (GROUP BY), hızlandırmak (index), doğru tasarlamak (normalizasyon) ve işlemleri güvenli yapmak (transaction). Yaz, tam kapasite; Pazar Ay 7 Checkpoint.",
 29: "Web ayı başlıyor: sayfanın iskeleti (HTML — anlamlı etiketler) ve görünümü (CSS — seçiciler, kutu modeli, hangi kural kazanır). 4 sayfayı elle yazıyorsun, DevTools ile gerçek siteleri söküp inceliyorsun; hafta sonunda kişisel sayfan GitHub'da.",
 30: "Sayfa düzeni: Flexbox ve Grid ile yerleşim, telefona uyan (responsive) tasarım. İlk statik siteni yapıp GitHub Pages'ta yayınlıyorsun; Pazar Ay 7 checkpoint yanlışlarının tekrarı.",
 33: "Backend'i Flask'a taşıyorsun ve Flask'ın senin elle yazdığın sunucudan neyi kolaylaştırdığını görüyorsun. Girdi doğrulama, hata işleme ve pytest ile otomatik test. Yaz, tam kapasite.",
 36: "Web App 1'i 'bitmiş' sayılacak hale getiriyorsun (testler, doküman, temiz kurulum), Checkpoint 9, ve capstone için problem seçip gereksinimleri ve veri modelini taslaklıyorsun. Yazın son haftası; Pazartesi 2. sınıf başlıyor.",
 37: "2. sınıf ilk hafta. Capstone'un tasarımı kağıtta ve dosyada: gereksinimler, veritabanı şeması (psql'de kurulu), API endpoint'leri, ekran taslakları, mimari, test planı, günlük iş planı. Kod yok; iyi tasarım = 3 haftada biten proje.",
 38: "Capstone iskeleti (repo, veritabanı, test altyapısı, boş ama çalışan sunucu, arayüz iskeleti) ve ilk iki 'olmazsa olmaz' özellik uçtan uca: veritabanı → API → arayüz, testli.",
}

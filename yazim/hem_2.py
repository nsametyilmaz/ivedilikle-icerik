from yazim import *
from kaynakca import UTD
from kaynakca_hem import *
from kaynakca_noro import NICE_MSCC

CH = "hematoloji-ve-onkoloji"

# ---------------------------------------------------------------- DİK
konu("dic", "DİK (dissemine intravasküler koagülasyon)", CH, "ISTH 2001 skoru + ISTH 2013 rehberi",
 ["DİK bir hastalık değil, altta yatan hastalığın (sepsis, travma, malignite, obstetrik komplikasyon, ağır pankreatit) sonucudur.",
  "Laboratuvar: trombositopeni, uzamış PT, düşük fibrinojen, yüksek D-dimer; zamanla değişen değerler tek ölçümden değerlidir.",
  "ISTH skoru ≥ 5 aşikâr DİK.",
  "Tedavi altta yatan nedeni düzeltmektir; ürün yalnız kanayan veya girişim gereken hastaya.",
  "Akut promiyelositik lösemide (APL) DİK: hemen ATRA ve hematoloji."],
 [
  B("skor", "ISTH skoru", 3,
    formul("isth", "ISTH aşikâr DİK skoru",
           [gir("plt", "Trombosit", "×10³/mm³", 60, 1, 600, 1), gir("dd", "D-dimer (0 artmamış, 2 orta artış, 3 belirgin artış)", "", 3, 0, 3, 1),
            gir("pt", "PT uzaması (normalin üstünde)", "saniye", 4, 0, 60, 0.5), gir("fib", "Fibrinojen", "g/L", 1.2, 0, 10, 0.1)],
           [cik("Skor", "(plt < 50 ? 2 : (plt <= 100 ? 1 : 0)) + dd + (pt > 6 ? 2 : (pt >= 3 ? 1 : 0)) + (fib < 1 ? 1 : 0)", "puan", 0)],
           note="≥ 5: aşikâr DİK; günlük tekrarla. < 5: aşikâr olmayan DİK olabilir, 1-2 günde tekrarla. Fibrinojen 1 g/L = 100 mg/dL.")),
  B("tedavi", "Tedavi", 2,
    tb(["Durum", "Ürün"],
       ["Kanama + trombosit < 50.000", "Trombosit"],
       ["Kanama + uzamış PT/aPTT", "TDP 15-30 mL/kg"],
       ["Kanama + fibrinojen < 1,5 g/L", "Kriyopresipitat veya fibrinojen konsantresi"],
       ["Trombozun baskın olduğu DİK (purpura fulminans, malignite)", "Profilaktik veya terapötik heparin (uzman)"],
       refs=["isthdic"]),
    li("Traneksamik asit genellikle DİK'te kontrendikedir (tromboz); APL ve hiperfibrinolitik durumlar istisna olabilir [T].",
       refs=["isthdic"])),
  enteresan(
    "DİK'in eski adı 'tüketim koagülopatisi'dir: pıhtılaşma faktörleri ve trombositler damar içinde yaygın pıhtılar oluşturarak tükenir, sonuçta hasta hem tromboz hem kanama yaşar."),
  hatirlatma(
    "Nedeni tedavi et.",
    "ISTH ≥ 5.",
    "Ürün yalnız kanamada.",
    "APL: hemen ATRA."),
  sinav(
    "DİK'te fibrinojen düşük, D-dimer yüksek; TTP'de koagülasyon testleri normaldir.",
    "En sık DİK nedeni sepsistir."),
  pratik(
    "Septik hastada trombosit düşüşünü ve PT uzamasını günlük izle; DİK'i erken yakala.",
    "Yeni tanı lösemide yaygın ekimoz ve kanamada APL'yi düşün; hematoloji ile aynı saatte ATRA başlat."),
  vakalar(
    vaka("Kurgu vaka", "Septik şokta hasta, venöz yollardan sızıntı; trombosit 38.000, PT 7 sn uzamış, fibrinojen 0,8 g/L, D-dimer belirgin yüksek.",
         "Skor ve tedavi?",
         "ISTH = 2 + 3 + 2 + 1 = 8: aşikâr DİK. Sepsisin kaynak kontrolü ve antibiyotik; kanama varken trombosit, TDP ve kriyopresipitat.")),
 ],
 [ISTH_DIC, UTD("Disseminated intravascular coagulation in adults", "disseminated intravascular coagulation")])

# ---------------------------------------------------------------- Trombositopeni
konu("trombositopeni", "Trombositopeni", CH, "ASH 2019 İTP + ASH 2018 HIT",
 ["Önce yalancı trombositopeniyi (EDTA kümeleşmesi) periferik yayma veya sitratlı tüple dışla.",
  "Acil nedenler: TTP/HÜS, DİK, HIT, ilaç, sepsis, lösemi, HELLP.",
  "İTP: izole trombositopeni; kanama veya < 30.000'de steroid (deksametazon 40 mg/gün 4 gün veya prednizon 1 mg/kg) ± IVIG 1 g/kg.",
  "Hayatı tehdit eden kanamada: trombosit transfüzyonu + IVIG + yüksek doz steroid ± traneksamik asit.",
  "HIT: heparini kes, heparin dışı antikoagülan (argatroban, fondaparinuks, DOAK) başla; trombosit verme."],
 [
  B("hit", "HIT ve 4T skoru", 3,
    formul("4t", "4T skoru",
           [gir("t1", "Trombositopeni (2: > %50 düşüş ve nadir ≥ 20.000; 1: %30-50 veya nadir 10-19.000; 0: < %30 veya < 10.000)", "", 2, 0, 2, 1),
            gir("t2", "Zamanlama (2: heparin sonrası 5-10. gün veya son 30 günde maruziyet ile ≤ 1 gün; 1: > 10. gün veya belirsiz; 0: < 4 gün, yeni maruziyet yok)", "", 2, 0, 2, 1),
            gir("t3", "Tromboz (2: yeni tromboz, deri nekrozu, sistemik reaksiyon; 1: ilerleyen/tekrarlayan veya şüpheli; 0: yok)", "", 0, 0, 2, 1),
            gir("t4", "Başka neden (2: yok; 1: olası; 0: kesin)", "", 1, 0, 2, 1)],
           [cik("4T", "t1 + t2 + t3 + t4", "puan", 0)],
           note="0-3 düşük (HIT olasılığı < %5; heparine devam edilebilir); 4-5 orta, 6-8 yüksek: heparini kes, heparin dışı antikoagülan başla, anti-PF4 testi."),
    li("HIT'te varfarini trombosit > 150.000 olana kadar başlama (venöz gangren); başlanmışsa K vitamini ver.",
       "HIT'te trombosit transfüzyonu yalnız kanama veya yüksek riskli girişimde.",
       refs=["ashhit18", "4t"])),
  B("itp", "İTP ve diğer", 2,
    tb(["Durum", "Yaklaşım"],
       ["İTP, trombosit ≥ 30.000 ve kanama yok", "Gözlem, hematoloji polikliniği"],
       ["İTP, < 30.000 veya mukozal kanama", "Deksametazon 40 mg/gün 4 gün veya prednizon 1 mg/kg"],
       ["İTP, hızlı yükselme gerekli", "IVIG 1 g/kg (1-2 gün)"],
       ["İTP, hayatı tehdit eden kanama", "Trombosit transfüzyonu + IVIG + metilprednizolon 1 g; TXA"],
       ["Çocukta İTP", "Çoğu kendiliğinden düzelir; kanama yoksa gözlem"],
       refs=["ashitp19"])),
  enteresan(
    "HIT paradoks bir hastalıktır: trombosit düşük olduğu halde asıl risk kanama değil trombozdur; antikor trombositleri aktive eder."),
  hatirlatma(
    "Yalancı trombositopeniyi dışla.",
    "İTP: steroid ± IVIG.",
    "HIT: heparini kes, heparin dışı antikoagülan.",
    "4T ≥ 4 ise test ve tedavi."),
  sinav(
    "HIT tipik olarak heparin başladıktan 5-10 gün sonra gelişir.",
    "İTP bir dışlama tanısıdır; yaymada büyük trombositler.",
    "HELLP: hemoliz, karaciğer enzim yüksekliği, düşük trombosit."),
  pratik(
    "Yeni trombositopenisi olan hastanın ilaç listesini gözden geçir (heparin, vankomisin, linezolid, kinin, valproat).",
    "İTP hastasına IM enjeksiyon ve NSAİİ önerme."),
  vakalar(
    vaka("Kurgu vaka", "Ortopedik cerrahi sonrası enoksaparin alan hasta, 7. gün trombosit 250.000'den 95.000'e düşmüş; sağ bacakta yeni DVT.",
         "Yaklaşım?",
         "4T: 2 + 2 + 2 + 2 = 8 (yüksek). Enoksaparini kes, argatroban veya fondaparinuks başla, anti-PF4 testi; trombosit verme.")),
 ],
 [ASH_ITP, ASH_HIT, HIT4T, UTD("Approach to the adult with unexplained thrombocytopenia", "thrombocytopenia evaluation")])

# ---------------------------------------------------------------- Hemofili
konu("hemofili", "Hemofili", CH, "Dünya Hemofili Federasyonu (WFH) 2020",
 ["Hemofili A: faktör VIII, hemofili B: faktör IX eksikliği; ciddi hastalıkta (< %1) kendiliğinden eklem ve kas kanamaları.",
  "Önce faktör, sonra tetkik: kafa travması veya ciddi kanama şüphesinde BT'yi beklemeden faktör replasmanı.",
  "Hastanın hematoloji merkezini ve tedavi kartını kullan; çoğu hasta dozunu bilir ve faktörünü yanında taşır.",
  "İnhibitörü olan hastada baypas ajanları (rFVIIa); emisizumab kullananlarda aPCC'den kaçın (trombotik mikroanjiyopati).",
  "IM enjeksiyon yapma; NSAİİ ve aspirinden kaçın; mukozal kanamada traneksamik asit."],
 [
  B("doz", "Faktör dozu", 3,
    formul("fakt", "Faktör replasman dozu",
           [gir("kg", "Ağırlık", "kg", 70, 3, 200, 1), gir("hedef", "Hedef düzey artışı", "%", 80, 10, 100, 5), gir("tip", "Hemofili tipi (1 = A, 2 = B)", "", 1, 1, 2, 1)],
           [cik("Doz", "tip == 1 ? kg*hedef*0.5 : kg*hedef*1", "U", 0)],
           note="FVIII: her 1 U/kg düzeyi yaklaşık %2 artırır (doz = kg × hedef × 0,5). FIX (plazma kaynaklı veya standart rekombinant): 1 U/kg yaklaşık %1 artırır (doz = kg × hedef); uzun etkili ürünlerde farklıdır [T]."),
    tb(["Kanama", "Hedef faktör düzeyi"],
       ["Kafa içi, boğaz-boyun, GİS, iliopsoas, majör cerrahi", "%80-100"],
       ["Eklem (hemartroz), kas", "%40-60"],
       ["Mukozal, diş", "Traneksamik asit ± düşük doz faktör"],
       refs=["wfh20"])),
  B("diger", "Diğer", 1,
    li("Hafif hemofili A ve von Willebrand hastalığı tip 1: desmopressin 0,3 µg/kg IV (en çok 20 µg) [T].",
       "İliopsoas kanaması kalça fleksiyon kontraktürü ve femoral sinir basısı yapar; apandisiti taklit eder.",
       refs=["wfh20"])),
  enteresan(
    "Hemofili 'kraliyet hastalığı' olarak bilinir: Kraliçe Victoria taşıyıcıydı ve hastalık Rus, İspanyol ve Alman kraliyet ailelerine yayıldı; genetik analizler bunun hemofili B olduğunu gösterdi."),
  hatirlatma(
    "Önce faktör, sonra BT.",
    "FVIII: kg × hedef × 0,5.",
    "FIX: kg × hedef.",
    "IM enjeksiyon yok."),
  sinav(
    "Hemofilide aPTT uzun, PT ve trombosit normal.",
    "X'e bağlı resesif; erkekler etkilenir.",
    "Emisizumab FVIII'i taklit eden bispesifik antikordur; aPTT'yi normalleştirir (laboratuvar yanıltıcı)."),
  pratik(
    "Hemofili hastasının şikâyetini ciddiye al: 'eklemimde bir sıcaklık var' bile kanamanın erken belirtisidir.",
    "Faktör ürününü hasta getirmişse onu kullan; eczaneden temin süresi uzun olabilir."),
  vakalar(
    vaka("Kurgu vaka", "Ağır hemofili A'lı 22 yaşında, 70 kg, merdivenden düşüp başını çarpmış; nörolojik muayene normal.",
         "Yaklaşım?",
         "BT'den önce FVIII 3500 U (70 × 100 × 0,5) ile %100 hedefle; ardından BT; hematoloji ile izlem ve tekrar dozlar.")),
 ],
 [WFH, UTD("Hemophilia A and B: Routine management including prophylaxis", "hemophilia bleeding emergency")])

# ---------------------------------------------------------------- Tümör lizis
konu("tumor-lizis-sendromu", "Tümör lizis sendromu", CH, "Howard 2011 (NEJM) + Cairo-Bishop",
 ["Hızlı hücre yıkımı: hiperkalemi, hiperfosfatemi, hiperürisemi, hipokalsemi; AKI, aritmi, nöbet.",
  "Yüksek risk: Burkitt lenfoma, ALL, yüksek lökositli AML, yüksek tümör yükü; kemoterapiden sonra 12-72 saat, nadiren kendiliğinden.",
  "Önleme ve tedavi: agresif hidrasyon (2-3 L/m²/gün), allopurinol veya rasburikaz.",
  "Rasburikaz 0,2 mg/kg: G6PD eksikliğinde kontrendike (hemoliz, methemoglobinemi).",
  "Asemptomatik hipokalsemiyi tedavi etme (kalsiyum fosfat çökmesi); semptomatikse düşük doz kalsiyum glukonat."],
 [
  B("tani", "Tanı ve tedavi", 3,
    tb(["Cairo-Bishop laboratuvar ölçütü (2 veya daha fazla)", "Değer"],
       ["Ürik asit", "≥ 8 mg/dL"],
       ["Potasyum", "≥ 6 mmol/L"],
       ["Fosfat", "≥ 4,5 mg/dL (erişkin)"],
       ["Kalsiyum", "≤ 7 mg/dL"],
       refs=["tlsnejm"]),
    li("Klinik TLS: laboratuvar TLS + AKI, aritmi veya nöbet.",
       "Hiperkalemi tedavisi standart; diyaliz eşiği düşük tutulmalı (fosfat ve potasyum hızla yükselir).",
       "İdrar alkalinizasyonu artık önerilmez (kalsiyum fosfat çökmesini artırır).",
       refs=["tlsnejm"])),
  enteresan(
    "Rasburikaz ürik asidi suda çok daha iyi çözünen allantoine çevirir; ürik asit düzeyini saatler içinde düşürür. Ancak örnek oda sıcaklığında beklerse enzim tüpte de çalışır ve ürik asit yanlış düşük çıkar; örnek buzda taşınmalıdır."),
  hatirlatma(
    "K, P, ürik asit yüksek; Ca düşük.",
    "Hidrasyon.",
    "Rasburikaz öncesi G6PD.",
    "Asemptomatik hipokalsemiye kalsiyum yok."),
  sinav(
    "TLS en sık hematolojik malignitelerde, özellikle Burkitt lenfomada görülür.",
    "Hiperfosfatemi sekonder hipokalsemiye yol açar."),
  pratik(
    "Yeni tanı lösemi veya lenfoma ile gelen hastada kemoterapi öncesi de TLS laboratuvarlarını iste.",
    "Rasburikaz alan hastanın ürik asit örneğini buzla laboratuvara gönder."),
  vakalar(
    vaka("Kurgu vaka", "Burkitt lenfoma, kemoterapiden 24 saat sonra K 6,4, fosfat 8,2, ürik asit 14, kalsiyum 6,8 (asemptomatik), kreatinin 2,6.",
         "Tedavi?",
         "Klinik TLS (AKI): hiperkalemi tedavisi, agresif hidrasyon (idrar çıkışı izlemi), rasburikaz 0,2 mg/kg (G6PD normalse), kalsiyum verme (asemptomatik), nefroloji ile acil diyaliz.")),
 ],
 [TLS, UTD("Tumor lysis syndrome: Prevention and treatment", "tumor lysis syndrome treatment")])

# ---------------------------------------------------------------- Hiperviskozite
konu("hiperviskozite", "Hiperviskozite", CH, "Derlemeler",
 ["Nedenler: paraproteinemi (Waldenström makroglobulinemisi, IgM; miyelom), lökostaz (AML'de lökosit > 100.000), polisitemi.",
  "Belirtiler: mukozal kanama, görme bozukluğu (retinal ven dolgunluğu, kanama), nörolojik belirtiler (baş ağrısı, vertigo, konfüzyon), kalp yetmezliği.",
  "Paraproteinemide plazmaferez; lökostazda lökoferez + hidroksiüre ve hızlı kemoterapi.",
  "Viskozite azaltılmadan eritrosit transfüzyonundan kaçın.",
  "Hidrasyon ve hematoloji ile acil koordinasyon."],
 [
  B("tablo", "Nedene göre", 3,
    tb(["Neden", "İpucu", "Tedavi"],
       ["Waldenström (IgM)", "Yüksek total protein, rulo dizilimi", "Plazmaferez (1-2 seans belirtileri hızla düzeltir), sonra kemoterapi"],
       ["Multipl miyelom (IgA, IgG3)", "Böbrek yetmezliği, hiperkalsemi, kemik ağrısı", "Plazmaferez, tedavi"],
       ["Lökostaz (AML, KML blastik kriz)", "Lökosit > 100.000, hipoksi, nörolojik bulgu", "Hidroksiüre, lökoferez (seçilmiş), TLS profilaksisi, acil kemoterapi"],
       ["Polisitemi", "Hematokrit > %55-60", "Flebotomi"],
       refs=["hipervis"]),
    li("Lökostazda kan gazında yalancı hipoksemi (lökositler örnekte oksijen tüketir); nabız oksimetresine güven.",
       "Lökostazda yalancı hiperkalemi ve hipoglisemi de görülebilir.",
       refs=["hipervis"])),
  enteresan(
    "Fundoskopide 'sosis dizisi' görünümlü genişlemiş ve segmentlere ayrılmış retinal venler hiperviskozitenin klasik bulgusudur."),
  hatirlatma(
    "IgM: plazmaferez.",
    "Lökostaz: hidroksiüre + lökoferez.",
    "Transfüzyonu geciktir.",
    "Hidrasyon."),
  sinav(
    "Waldenström makroglobulinemisi en sık hiperviskozite nedenidir (IgM pentamer).",
    "Lökostazda yalancı hipoksemi."),
  pratik(
    "Görme bulanıklığı ve burun kanamasıyla gelen yaşlı hastada total protein-albümin farkına bak.",
    "Lökosit sayısı çok yüksek hastada anemiyi transfüzyonla düzeltmeden önce hematolojiye danış."),
  vakalar(
    vaka("Kurgu vaka", "70 yaşında erkek, burun kanaması, bulanık görme, baş ağrısı; total protein 11,5, albümin 3,0, IgM çok yüksek.",
         "Yaklaşım?",
         "Waldenström'e bağlı hiperviskozite: hidrasyon, acil plazmaferez için hematoloji, transfüzyondan kaçın, göz muayenesi.")),
 ],
 [HIPERVIS, UTD("Hyperviscosity syndromes", "hyperviscosity syndrome")])

# ---------------------------------------------------------------- VKS
konu("vks-sendromu", "Vena kava superior (VKS) sendromu", CH, "Wilson 2007 (NEJM) + derlemeler",
 ["En sık neden malignite (akciğer kanseri, lenfoma); giderek artan bir oranı kateter ve cihaz ilişkili trombozdur.",
  "Belirtiler: yüz ve boyunda ödem, kolda şişlik, göğüs duvarında venöz dolgunluk, dispne, öne eğilince artan baş dolgunluğu.",
  "Acil olan durumlar: stridor/laringeal ödem ve beyin ödemi (konfüzyon, koma); bunlarda acil endovasküler stent.",
  "Tanı: kontrastlı toraks BT; doku tanısı olmadan steroid veya radyoterapi verme (lenfoma tanısını bozar).",
  "Başını yükselt, oksijen; üst ekstremiteden damar yolu ve kontrast vermekten mümkünse kaçın."],
 [
  B("yaklasim", "Yaklaşım", 3,
    tb(["Durum", "Yaklaşım"],
       ["Stridor, laringeal ödem, koma", "Havayolu, acil endovasküler stent (girişimsel radyoloji)"],
       ["Stabil, tanı yok", "BT + doku tanısı (biyopsi) öncelikli; steroid verme"],
       ["Küçük hücreli akciğer kanseri, lenfoma", "Kemoterapi (hızlı yanıt)"],
       ["Kateter ilişkili tromboz", "Antikoagülasyon ± kateter çıkarılması, gerekirse trombektomi"],
       refs=["svcnejm"]),
    li("Steroid yalnız steroide duyarlı tümörde (lenfoma, timoma) veya radyoterapi ödeminde; havayolu tehdidinde uzmanla [T].",
       "Diüretik etkinliği kanıtlanmamıştır.",
       refs=["svcnejm"])),
  enteresan(
    "VKS sendromunu ilk kez 1757'de William Hunter sifilitik aort anevrizmasına bağlı olarak tanımladı; antibiyotikler öncesi en sık nedenler sifiliz ve tüberkülozdu."),
  hatirlatma(
    "Malignite veya kateter.",
    "Stridor veya beyin ödemi: stent.",
    "Önce doku tanısı.",
    "Baş yukarı."),
  sinav(
    "VKS sendromunun en sık nedeni akciğer kanseridir (özellikle küçük hücreli).",
    "Pemberton bulgusu: kollar başın üstüne kaldırılınca yüzde pletore ve dispne."),
  pratik(
    "Kemoterapi portu olan hastada yeni kol ve yüz şişliği: kateter trombozunu düşün.",
    "Entübasyon gerekirse zor havayolu hazırlığıyla, deneyimli kişi tarafından yap; ödem hızla artabilir."),
  vakalar(
    vaka("Kurgu vaka", "58 yaşında sigara içen erkek, 2 haftadır artan yüz ve boyun şişliği, sabahları belirgin; stridor yok, bilinç açık.",
         "Yaklaşım?",
         "Başı yükselt, kontrastlı toraks BT; mediastinal kitle görülürse acil steroid vermeden onkoloji ve göğüs cerrahisi ile biyopsi planı.")),
 ],
 [VKS, UTD("Malignancy-related superior vena cava syndrome", "superior vena cava syndrome")])

# ---------------------------------------------------------------- Malign spinal kord basısı
konu("malign-spinal-kord-basisi", "Malign spinal kord basısı", CH, "NICE NG234 (2023)",
 ["Kanserli hastada yeni sırt ağrısı spinal metastaz kabul edilir, aksi kanıtlanana kadar.",
  "Uyarıcılar: torakal ağrı, gece veya yatarken artan ağrı, öksürük ve ıkınmayla artan ağrı, kuşak tarzı ağrı, güçsüzlük, his kaybı, idrar-gaita yakınması.",
  "Nörolojik bulgu varsa 24 saat içinde tüm omurga MR.",
  "Deksametazon 16 mg yükleme (oral veya IV), ardından günde 16 mg; mide koruması ve kan şekeri izlemi.",
  "Kesin tedavi: cerrahi dekompresyon ve/veya radyoterapi; ayrıntı için Nöroloji bölümündeki 'Spinal kord basısı' konusuna bak."],
 [
  B("ozet", "Acil adımlar", 2,
    tb(["Adım", "Ayrıntı"],
       ["Muayene", "Kas gücü, his seviyesi, rektal tonus, mesane (rezidü)"],
       ["Görüntüleme", "Tüm omurga MR (çoklu seviye sık); MR yapılamıyorsa BT"],
       ["Steroid", "Deksametazon 16 mg, sonra 16 mg/gün"],
       ["Konsültasyon", "Onkoloji, radyasyon onkolojisi, beyin/omurga cerrahisi"],
       ["Ağrı ve tromboprofilaksi", "Opioid; hareketsiz hastada DVT profilaksisi"],
       refs=["niceng234"])),
  enteresan(
    "Tanı anında yürüyebilen hastaların çoğu tedaviden sonra da yürür; yürüyemeyenlerde bu oran belirgin düşer. Bu yüzden zaman kaybetmemek fonksiyonel sonucun en güçlü belirleyicisidir."),
  hatirlatma(
    "Kanser + sırt ağrısı = metastaz şüphesi.",
    "Tüm omurga MR.",
    "Deksametazon 16 mg.",
    "Yürüme durumu prognozu belirler."),
  sinav(
    "En sık torakal omurgada görülür.",
    "En sık nedenler: meme, akciğer, prostat kanseri, miyelom."),
  pratik(
    "Onkoloji hastasında ağrıyı 'bilinen kemik metastazı' diye geçiştirme; yeni nörolojik bulguyu ara.",
    "Steroidi MR'ı beklemeden başlat (lenfoma şüphesi yoksa)."),
  vakalar(
    vaka("Kurgu vaka", "Prostat kanserli 72 yaşında erkek, 2 haftadır gece artan sırt ağrısı, bugün bacaklarda güçsüzlük ve idrar yapamama.",
         "Yaklaşım?",
         "Deksametazon 16 mg, mesane kateteri, acil tüm omurga MR, onkoloji ve omurga cerrahisi ile aynı gün karar.")),
 ],
 [NICE_MSCC, UTD("Clinical features and diagnosis of neoplastic epidural spinal cord compression", "malignant spinal cord compression")])

# ---------------------------------------------------------------- Onkolojik hiperkalsemi
konu("onkolojik-hiperkalsemi", "Onkolojik hiperkalsemi", CH, "Endocrine Society 2023",
 ["Malignite hastanede hiperkalseminin en sık nedenidir; çoğu PTHrP (humoral), osteolitik metastaz veya kalsitriol aracılı.",
  "Belirtiler: yorgunluk, konfüzyon, poliüri, dehidratasyon, kabızlık, bulantı, kısa QT.",
  "Tedavi: IV serum fizyolojik (idrar 100-150 mL/saat), ardından zoledronik asit 4 mg veya denosumab (böbrek yetmezliğinde).",
  "Kalsitonin 4 U/kg hızlı ama kısa süreli etki eder (ağır hiperkalsemide köprü).",
  "Furosemid yalnız hacim yüklenmesinde; ayrıntılı hesap için Elektrolit bölümündeki 'Kalsiyum ve magnezyum bozuklukları' konusuna bak."],
 [
  B("tedavi", "Tedavi", 2,
    tb(["İlaç", "Doz", "Etki başlangıcı"],
       ["Serum fizyolojik", "1-2 L bolus, sonra idrar çıkışına göre", "Saatler"],
       ["Kalsitonin", "4 U/kg SC/IM, 12 saatte bir (48 saatten fazla etkisiz)", "4-6 saat"],
       ["Zoledronik asit", "4 mg IV 15 dakikada (böbrek fonksiyonuna göre ayar)", "2-4 gün"],
       ["Denosumab", "120 mg SC (bifosfonata dirençli veya böbrek yetmezliği)", "Günler"],
       ["Glukokortikoid", "Lenfoma veya kalsitriol aracılı hiperkalsemide", "Günler"],
       refs=["escahm23"]),
    li("Ağır hiperkalsemi ve böbrek yetmezliğinde diyaliz (düşük kalsiyumlu diyalizat).",
       "Düzeltilmiş Ca = ölçülen Ca + 0,8 × (4 − albümin); mümkünse iyonize kalsiyum.",
       refs=["escahm23"])),
  enteresan(
    "Malignite hiperkalsemisi kötü prognoz göstergesidir: tanıdan sonraki ortanca sağkalım tarihsel olarak birkaç ay civarındaydı; yeni tedavilerle uzasa da hastayla hedefleri konuşmak gerekir."),
  hatirlatma(
    "SF ile hidrasyon.",
    "Kalsitonin köprü.",
    "Zoledronik asit veya denosumab.",
    "Furosemid rutin değil."),
  sinav(
    "En sık mekanizma PTHrP salınımıdır (skuamöz hücreli kanserler).",
    "Denosumab sonrası hipokalsemi riski."),
  pratik(
    "Konfüzyonla gelen kanser hastasında ilk istenecek tetkiklerden biri kalsiyumdur.",
    "Kalsiyum içeren sıvılar ve tiazidleri kes."),
  vakalar(
    vaka("Kurgu vaka", "Akciğer skuamöz hücreli kanseri olan hasta, 3 gündür uykuya meyil; düzeltilmiş Ca 15,2 mg/dL, kreatinin 1,6.",
         "Tedavi?",
         "SF bolus ve idrar çıkışı izlemi, kalsitonin 4 U/kg, zoledronik asit 4 mg (böbreğe göre ayarla) veya denosumab; onkoloji.")),
 ],
 [ES_CA, UTD("Hypercalcemia of malignancy: Mechanisms", "hypercalcemia of malignancy treatment")])

# ---------------------------------------------------------------- İmmünoterapi
konu("immunoterapi-yan-etkileri", "İmmünoterapi yan etkileri", CH, "ASCO 2021 irAE rehberi",
 ["İmmün kontrol noktası inhibitörleri (pembrolizumab, nivolumab, ipilimumab, atezolizumab) her organda otoimmün yan etki (irAE) yapabilir.",
  "Sık: dermatit, kolit, tiroidit, hepatit, pnömonit; ciddi ve sinsi: miyokardit, hipofizit, adrenal yetmezlik, tip 1 diyabet (DKA), miyozit, ensefalit.",
  "Derece 2'de ilacı beklet ± prednizon 0,5-1 mg/kg; derece 3-4'te ilacı kes ve metilprednizolon 1-2 mg/kg.",
  "Miyokardit nadir ama ölümcül (%25-50); troponin, EKG, ekokardiyografi; yüksek doz steroid.",
  "Her ateşli hastada enfeksiyonu da dışla; steroidle iyileşmeyen kolitte infliksimab (onkoloji)."],
 [
  B("derece", "Derece ve tedavi", 3,
    tb(["Organ", "Ciddi bulgu", "İlk yaklaşım"],
       ["Kolit", "≥ 7 dışkılama/gün, kanlı dışkı, karın ağrısı", "Metilprednizolon 1-2 mg/kg; C. difficile dışla; BT"],
       ["Pnömonit", "Hipoksi, yaygın infiltrat", "Metilprednizolon; enfeksiyon için ampirik antibiyotik"],
       ["Hepatit", "AST/ALT > 5 × normal", "Metilprednizolon; diğer nedenleri dışla"],
       ["Miyokardit", "Troponin yüksekliği, ileti bozukluğu, kalp yetmezliği", "Metilprednizolon 1 g/gün; kardiyoloji, monitör"],
       ["Endokrin", "Hipotansiyon, hiponatremi, hipoglisemi; DKA", "Stres dozu hidrokortizon (100 mg); DKA protokolü"],
       ["Nörolojik", "Güçsüzlük, miyastenik kriz, Guillain-Barré", "Metilprednizolon, IVIG/plazmaferez; nöroloji"],
       refs=["ascoirae21"]),
    li("Endokrin irAE'lerde (tiroid, adrenal, diyabet) yüksek doz steroid gerekmez; hormon yerine konur.",
       "Adrenal yetmezlik şüphesinde kortizol örneği al, ama tedaviyi bekletme.",
       refs=["ascoirae21"])),
  enteresan(
    "Kontrol noktası inhibitörlerini geliştiren James Allison ve Tasuku Honjo 2018 Nobel Tıp Ödülü'nü aldı; ilacın yan etkileri, bağışıklık sisteminin 'freni' kaldırıldığında ne olduğunu gösterir."),
  hatirlatma(
    "Her organ etkilenebilir.",
    "Derece 3-4: ilacı kes, steroid.",
    "Miyokardit: troponin.",
    "Endokrin: hormon replasmanı."),
  sinav(
    "İpilimumab (anti-CTLA-4) en sık kolit ve hipofizit yapar; anti-PD-1 tiroidit ve pnömonit.",
    "irAE'ler tedaviden aylar sonra, ilaç kesildikten sonra bile başlayabilir."),
  pratik(
    "Kanser hastasına 'immünoterapi alıyor musunuz?' diye ayrıca sor; kemoterapi ile karıştırılır.",
    "Hastanın onkoloji kartını veya ilaç adını kaydet; onkoloğa erken haber ver."),
  vakalar(
    vaka("Kurgu vaka", "Melanom için nivolumab + ipilimumab alan hasta, günde 9 kez sulu ishal, karın ağrısı.",
         "Yaklaşım?",
         "Derece 3 kolit: immünoterapiyi kes, sıvı ve elektrolit, C. difficile ve dışkı kültürü, BT, IV metilprednizolon 1-2 mg/kg, onkoloji; 3 günde yanıt yoksa infliksimab.")),
 ],
 [ASCO_IRAE, UTD("Toxicities associated with immune checkpoint inhibitors", "immune checkpoint inhibitor toxicity")])

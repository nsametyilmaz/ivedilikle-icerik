from yazim import *
from kaynakca import UTD
from kaynakca_orto import *

CH = "ortopedi-ve-yumusak-doku"

# ---------------------------------------------------------------- Omuz
konu("omuz-cikigi-ve-reduksiyon", "Omuz çıkığı ve redüksiyon", CH, "Cochrane 2014 + FARES çalışması",
 ["Çıkıkların %95'i öne (anterior) çıkıktır: kol hafif abdüksiyon ve dış rotasyonda, omuz yuvarlaklığı kaybolmuş (apoletli omuz).",
  "Redüksiyon öncesi ve sonrası nörovasküler muayene: aksiller sinir (deltoid üstü his).",
  "İlk çıkık, travma > 40 yaş veya kırık şüphesinde redüksiyon öncesi grafi; tekrarlayan atraumatik çıkıkta grafi atlanabilir [T].",
  "Sedasyonsuz yöntemler (FARES, Cunningham, dış rotasyon, skapular manipülasyon) çoğu hastada başarılıdır; intraartiküler lidokain sedasyona alternatiftir.",
  "Arka çıkık nöbet ve elektrik çarpmasında; kol iç rotasyonda kilitli, AP grafide 'ampul işareti' — kaçırılmaya yatkın."],
 [
  B("yontem", "Redüksiyon yöntemleri", 3,
    tb(["Yöntem", "Kısaca", "Not"],
       ["FARES", "Kol ekstansiyonda, hafif traksiyon; dikey küçük salınımlarla yavaşça abdüksiyon, 90° üstünde dış rotasyon", "Sedasyonsuz yüksek başarı"],
       ["Cunningham", "Hasta oturur, dirsek 90° fleksiyonda; biseps, deltoid ve trapez masajı, omuzları geriye çekme", "Sabır ve gevşeme gerekir"],
       ["Dış rotasyon (Hennepin)", "Kol yanda, dirsek 90°; yavaşça dış rotasyon", "Tek kişi"],
       ["Skapular manipülasyon", "Skapula alt ucunu içe, üst ucunu dışa itme", "Yüzükoyun veya oturur"],
       ["Stimson", "Yüzükoyun, kol sarkık, bileğe 2-5 kg ağırlık, 15-20 dk", "Gözetim gerekir"],
       ["Hipokrat / traksiyon-karşı traksiyon", "Sedasyonla", "Daha travmatik"],
       refs=["omuzcoch", "fares"]),
    li("İntraartiküler lidokain: %1 lidokain 20 mL lateral akromion altından eklem içine.",
       "Redüksiyon sonrası grafi, kol askısı; ortopedi poliklinik kontrolü (genç hastada tekrar riski yüksek, yaşlıda rotator manşet yırtığı).",
       refs=["omuzcoch"])),
  enteresan(
    "Hipokrat yöntemi 2400 yıldır kullanılıyor: hekim ayağını hastanın koltuk altına koyup kolu çeker. Bugün daha nazik yöntemler varken, bu teknik hâlâ eski bir öğretinin yaşayan örneği."),
  hatirlatma(
    "Anterior en sık.",
    "Aksiller siniri muayene et.",
    "Önce sedasyonsuz yöntem dene.",
    "Arka çıkığı kaçırma."),
  sinav(
    "Hill-Sachs: humerus başı posterolateral çökme kırığı; Bankart: glenoid ön dudak lezyonu.",
    "Arka çıkık: nöbet, elektrik çarpması; 'ampul' görünümü.",
    "Luxatio erecta: kol başın üstünde kilitli (alt çıkık)."),
  pratik(
    "Hastanın kasları gevşemeden yapılan zorlama başarısız olur; konuş, rahatlat, zaman ver.",
    "Yaşlı hastada redüksiyon sonrası kolu kaldıramıyorsa rotator manşet yırtığını düşün."),
  vakalar(
    vaka("Kurgu vaka", "25 yaşında hentbolcu, ilk kez sağ omuz çıkığı; deltoid üstü his normal, grafide kırık yok.",
         "Yaklaşım?",
         "Sedasyonsuz FARES veya Cunningham; başarısızsa intraartiküler lidokain veya prosedürel sedasyon; redüksiyon sonrası nörovasküler muayene, grafi, askı, ortopedi kontrolü.")),
 ],
 [OMUZ_COCH, FARES, UTD("Shoulder dislocation and reduction", "anterior shoulder dislocation reduction")])

# ---------------------------------------------------------------- Dirsek
konu("dirsek", "Dirsek yaralanmaları", CH, "AAOS 2012 suprakondiler kırık rehberi + derlemeler",
 ["Erişkinde dirsek ekstansiyonunu tam yapabiliyorsa kırık olasılığı çok düşüktür (dirsek ekstansiyon testi) [T].",
  "Grafide arka yağ yastığı her zaman patolojiktir (gizli kırık); ön yağ yastığının kalkması ('yelken işareti') da önemli.",
  "Çocukta suprakondiler humerus kırığı: brakiyal arter ve median/ön interosseöz sinir (OK işareti) hasarı; kompartman.",
  "Dadı dirseği (radius başı subluksasyonu, 1-4 yaş): hiperpronasyon veya supinasyon-fleksiyon ile redüksiyon; grafi gerekmez.",
  "Dirsek çıkığı genellikle arkaya; redüksiyon öncesi ve sonrası nörovasküler muayene."],
 [
  B("tablo", "Sık tablolar", 3,
    tb(["Durum", "İpucu", "Yaklaşım"],
       ["Radius başı kırığı (erişkin)", "Lateral hassasiyet, supinasyon ağrılı, yağ yastığı", "Kısa süreli askı, erken hareket"],
       ["Suprakondiler kırık (çocuk)", "Düşme, dirsekte şişlik; Gartland I-III", "Tip I: alçı; II-III: ortopedi (cerrahi); nabızsız el acil"],
       ["Lateral kondil kırığı (çocuk)", "Lateral hassasiyet, ince fragman", "Kaymalı ise cerrahi; sık kaçırılır"],
       ["Olekranon kırığı", "Aktif ekstansiyon yok", "Ayrışmış ise cerrahi"],
       ["Dadı dirseği", "Kol yanda pronasyonda, kullanmıyor, şişlik yok", "Hiperpronasyon (daha başarılı) veya supinasyon-fleksiyon"],
       refs=["suprakon"]),
    li("Ön humeral çizgi lateral grafide kapitellumun orta üçte birinden geçmelidir; geçmiyorsa suprakondiler kırık.",
       "Radyokapitellar çizgi her projeksiyonda kapitellumdan geçmelidir; geçmiyorsa radius başı çıkığı (Monteggia'yı ara).",
       "Çocukta ossifikasyon merkezleri sırası CRITOE: Kapitellum, Radius başı, İç (medial) epikondil, Troklea, Olekranon, Dış (lateral) epikondil.",
       refs=["suprakon"])),
  enteresan(
    "Dadı dirseği adını çocuğun elinden tutup ani çeken veya kaldıran yetişkinlerden alır; anüler ligaman radius başının üzerinden kayar. Redüksiyonda duyulan 'klik' sesi çoğu zaman hekimin en tatmin edici anlarından biridir."),
  hatirlatma(
    "Arka yağ yastığı = kırık.",
    "Suprakondiler: nabız ve sinir.",
    "Dadı dirseği: grafi yok.",
    "Monteggia'yı ara."),
  sinav(
    "Monteggia: ulna proksimal kırığı + radius başı çıkığı. Galeazzi: radius distal kırığı + distal radioulnar eklem çıkığı.",
    "Suprakondiler kırıkta en sık yaralanan sinir ön interosseöz sinirdir (OK işareti yapamaz).",
    "Volkmann iskemik kontraktürü kompartman sendromunun geç sonucudur."),
  pratik(
    "Dadı dirseği redüksiyonundan 10-15 dk sonra çocuğun kolu kullanıp kullanmadığını gözle; kullanmıyorsa grafi.",
    "Çocukta karşılaştırmalı dirsek grafisi rutin değildir ama ossifikasyon merkezi şüphesinde yardımcıdır."),
  vakalar(
    vaka("Kurgu vaka", "6 yaşında çocuk ağaçtan düşmüş; dirsek çok şiş, el soğuk, radial nabız alınamıyor; grafide Gartland III suprakondiler kırık.",
         "Yaklaşım?",
         "Acil ortopedi: hafif fleksiyonda nazik atel, analjezi; el perfüzyonu bozuksa acil kapalı redüksiyon ve tespit. Kompartmanı izle.")),
 ],
 [SUPRAKON, UTD("Evaluation and management of elbow injuries in adults", "elbow injury evaluation")])

# ---------------------------------------------------------------- El bileği ve el
konu("el-bilegi-ve-el-kiriklari", "El bileği ve el kırıkları", CH, "AAOS 2020 distal radius + Cochrane 2015 skafoid",
 ["Distal radius kırığı en sık üst ekstremite kırığıdır; Colles (dorsal açılanma) en sık tip.",
  "Skafoid kırığı: enfiye çukuru hassasiyeti, skafoid tüberkül hassasiyeti, başparmak aksiyel yüklemede ağrı. İlk grafi normal olabilir.",
  "Skafoid şüphesinde başparmak spika atel ve 7-14 gün sonra tekrar grafi veya erken MR/BT; avasküler nekroz riski.",
  "Boksör kırığı (5. metakarp boynu): rotasyon kusuru yoksa çoğu konservatif; yumruk ısırığı yarasını ara.",
  "Perilunat çıkık ve lunat çıkığı kaçırılmaya yatkın; lateral grafide kapitat-lunat-radius hizasına bak."],
 [
  B("tablo", "Sık kırıklar", 3,
    tb(["Kırık", "İpucu", "İlk yaklaşım"],
       ["Colles", "Çatal sırtı deformitesi", "Hematom bloğu veya Bier bloğu ile redüksiyon, atel"],
       ["Smith", "Volar açılanma", "Çoğu cerrahi"],
       ["Barton", "Eklem içi dudak kırığı + subluksasyon", "Cerrahi"],
       ["Skafoid", "Enfiye çukuru hassasiyeti", "Başparmak spika atel; tekrar görüntüleme"],
       ["Boksör (5. metakarp boynu)", "Kemik çıkıntısı kayıp, rotasyon?", "Ulnar oluk atel; rotasyon kusurunda ortopedi"],
       ["Bennett / Rolando", "1. metakarp tabanı eklem içi", "Cerrahi (ortopedi/el cerrahisi)"],
       ["Gamekeeper (kayakçı başparmağı)", "Başparmak MKF ulnar kollateral bağ", "Spika atel; Stener lezyonunda cerrahi"],
       refs=["aaosdrf20", "skafoid"]),
    li("Kabul edilebilir distal radius dizilimi (erişkin, yaklaşık): radyal kısalma < 3 mm, dorsal açılanma < 10°, eklem içi basamak < 2 mm [T].",
       "Redüksiyon sonrası median sinir muayenesi (akut karpal tünel).",
       "Parmakta rotasyon kusuru: parmaklar bükülünce birbirinin üstüne biniyorsa (makaslama).",
       refs=["aaosdrf20"])),
  enteresan(
    "Skafoid kanlanmasını distalden proksimale alır; bu yüzden proksimal kutup kırıkları kansız kalabilir ve avasküler nekroz riski kırığın yerine göre %30'a kadar çıkabilir."),
  hatirlatma(
    "Enfiye çukuru = skafoid gibi davran.",
    "Redüksiyon sonrası median sinir.",
    "Rotasyonu kontrol et.",
    "Perilunat çıkığı kaçırma."),
  sinav(
    "FOOSH (gergin el üstüne düşme) en sık mekanizma.",
    "Terry Thomas işareti: skafolunat aralık > 3 mm (skafolunat bağ yırtığı).",
    "Lunat çıkığında lateral grafide 'devrilmiş çay fincanı'."),
  pratik(
    "Hematom bloğu: kırık hattına aspirasyonla kan gelince 10 mL %1 lidokain; çoğu redüksiyon için yeterli.",
    "El bileği burkulması tanısı koymadan önce skafoidi ve distal radius büyüme plağını (çocuk) düşün."),
  vakalar(
    vaka("Kurgu vaka", "22 yaşında kaykaycı, gergin el üstüne düşmüş; enfiye çukurunda hassasiyet, 4 yönlü skafoid grafisi normal.",
         "Yaklaşım?",
         "Klinik skafoid kırığı: başparmak spika atel, analjezi; erken MR (varsa) veya 10-14 gün sonra tekrar değerlendirme ve grafi.")),
 ],
 [AAOS_RADIUS, SKAFOID, UTD("Distal radius fractures in adults", "distal radius fracture")])

# ---------------------------------------------------------------- Kalça kırığı
konu("kalca-kirigi", "Kalça kırığı", CH, "NICE CG124 + AAOS 2021",
 ["Yaşlıda düşme sonrası kalça ağrısı, bacakta kısalık ve dış rotasyon: kalça kırığı.",
  "Grafi normal ve şüphe sürüyorsa MR (veya MR yoksa BT); gizli kırık %5-10.",
  "Erken analjezi: parasetamol + gerekirse opioid; fasiya iliaka veya femoral sinir bloğu önerilir (opioid ihtiyacı ve deliryumu azaltır).",
  "Cerrahi ideal olarak 24-48 saat içinde; antikoagülanlı hastada geri döndürme planı ortopedi ve anesteziyle.",
  "Düşmenin nedenini ara: senkop, inme, enfeksiyon, ilaç, hipoglisemi; deliryumu tara."],
 [
  B("blok", "Fasiya iliaka bloğu", 3,
    formul("fib", "Fasiya iliaka bloğu: lokal anestezik üst sınır",
           [gir("kg", "Ağırlık", "kg", 60, 30, 150, 1), gir("kons", "Bupivakain/levobupivakain konsantrasyonu", "%", 0.25, 0.125, 0.5, 0.125)],
           [cik("Bupivakain üst doz (2 mg/kg)", "min(2*kg, 150)", "mg", 0),
            cik("Bu konsantrasyonda en çok hacim", "min(2*kg, 150) / (kons*10)", "mL", 0)],
           note="Tipik uygulama: %0,25 bupivakain veya levobupivakain 30-40 mL (yaşlı ve zayıfta azalt). Bupivakain üst doz 2 mg/kg, en çok 150 mg [T]. Lipid emülsiyonunu hazır bulundur (LAST)."),
    li("Ultrason eşliğinde inguinal ligamanın üstünden (suprainguinal) veya altından enjeksiyon.",
       "Blok sonrası bacakta güçsüzlük olur; düşme önlemi.",
       refs=["fibcoch", "nicecg124"])),
  B("tip", "Kırık tipleri", 1,
    tb(["Tip", "Not"],
       ["İntrakapsüler (femur boynu)", "Avasküler nekroz riski; ayrışmışsa genellikle artroplasti"],
       ["Ekstrakapsüler (intertrokanterik, subtrokanterik)", "Daha çok kan kaybı; internal tespit"],
       refs=["aaoship21"])),
  enteresan(
    "Kalça kırığı geçiren yaşlıların yaklaşık dörtte biri bir yıl içinde ölür; bu oran birçok kanser türüyle yarışır. Erken cerrahi, iyi analjezi ve ortogeriatrik bakım sonuçları belirgin iyileştirir."),
  hatirlatma(
    "Kısalık ve dış rotasyon.",
    "Grafi normalse MR.",
    "Fasiya iliaka bloğu.",
    "Düşmenin nedenini ara."),
  sinav(
    "Femur boynu kırıklarında Garden sınıflaması kullanılır.",
    "Gizli kalça kırığında en duyarlı tetkik MR'dır."),
  pratik(
    "Acilde bloğu erken yap; hasta grafiye ve yatağa daha rahat taşınır.",
    "Uzun süre yerde kalmış hastada rabdomiyoliz, basınç yarası ve hipotermi ara."),
  vakalar(
    vaka("Kurgu vaka", "84 yaşında kadın, evde düşmüş; sağ bacak kısa ve dış rotasyonda, ağrı 9/10, kreatinin normal, 55 kg.",
         "Yaklaşım?",
         "Grafi, parasetamol, ultrason eşliğinde fasiya iliaka bloğu (%0,25 bupivakain 30 mL, 75 mg < 110 mg), EKG ve düşme nedenleri, deliryum taraması, ortopedi ile 24-48 saatte cerrahi.")),
 ],
 [NICE_KALCA, AAOS_KALCA, FIB_COCH, UTD("Hip fractures in adults", "hip fracture management")])

# ---------------------------------------------------------------- Diz
konu("diz-yaralanmalari-ottawa", "Diz yaralanmaları (Ottawa)", CH, "Ottawa diz kuralı (Stiell 1995)",
 ["Ottawa diz kuralı akut diz travmasında gereksiz grafiyi azaltır; duyarlılığı yaklaşık %98-100.",
  "Bağ yaralanmaları: ön çapraz bağ (Lachman en duyarlı), medial kollateral bağ, menisküs (McMurray, Thessaly).",
  "Akut hemartroz (2 saat içinde şişlik): ön çapraz bağ yırtığı, osteokondral kırık veya patella çıkığı düşün.",
  "Diz çıkığı (tibiofemoral) kendiliğinden yerine oturmuş olabilir; popliteal arter yaralanması: ABI < 0,9 ise BT anjiyografi.",
  "Ekstansör mekanizma (kuadriseps veya patellar tendon) yırtığı: düz bacak kaldırma yapamaz."],
 [
  B("kural", "Ottawa diz kuralı", 3,
    skor("ottawadiz", "Ottawa diz kuralı",
         [("Yaş ≥ 55", 1), ("Yalnız patellada hassasiyet", 1), ("Fibula başında hassasiyet", 1), ("Dizi 90° bükemiyor", 1),
          ("Hemen ve acilde 4 adım yük veremiyor (topallayarak da olsa)", 1)],
         [(0, 0, "Grafi gerekmez", "low", None), (1, 5, "Diz grafisi çek", "high", None)],
         note="18 yaş üstü (çocukta da kullanılabilir, 5 yaş üstünde doğrulandı [T]); bilinç bozukluğu, çoklu travma ve 7 günden eski yaralanmada uygulanmaz."),
    li("Pittsburgh kuralı alternatiftir: düşme veya künt travma + yaş < 12 veya > 50 ya da 4 adım yürüyememe.",
       refs=["ottawaknee"])),
  enteresan(
    "Ottawa kuralları acil tıpta kanıta dayalı karar kurallarının öncüsüdür; Ian Stiell'in ekibi bu kurallarla Kanada'da gereksiz grafi sayısını yaklaşık üçte bir azalttı."),
  hatirlatma(
    "Ottawa: 5 madde.",
    "Hemartroz = ön çapraz bağ?",
    "Diz çıkığı: ABI.",
    "Düz bacak kaldırma testi."),
  sinav(
    "Segond kırığı (lateral tibia platosu avülsiyonu) ön çapraz bağ yırtığına işaret eder.",
    "Unhappy triad: ön çapraz bağ, medial kollateral bağ, medial menisküs.",
    "Tibia platosu kırığı grafide gözden kaçabilir; lipohemartroz (yağ-sıvı seviyesi) eklem içi kırığı gösterir."),
  pratik(
    "Akut dizde muayene ağrı nedeniyle sınırlı olabilir; hastaya bir hafta sonra yeniden muayene için kontrol öner.",
    "Diz çıkığı şüphesinde normal nabız popliteal arter yaralanmasını dışlamaz; ABI ölç."),
  vakalar(
    vaka("Kurgu vaka", "30 yaşında futbolcu, ani dönüş sonrası 'pat' sesi ve 1 saatte belirgin şişlik; 4 adım yürüyebiliyor, kemik hassasiyeti yok, dizi 90° bükebiliyor.",
         "Grafi gerekli mi?",
         "Ottawa negatif: grafi gerekmez. Hemartroz ön çapraz bağ yırtığını düşündürür: buz, kompresyon, ağrı kesici, koltuk değneği, ortopedi kontrolü ve MR.")),
 ],
 [OTT_DIZ, UTD("Approach to the adult with knee pain likely of musculoskeletal origin", "Ottawa knee rule")])

# ---------------------------------------------------------------- Ayak bileği
konu("ayak-bilegi-ottawa", "Ayak bileği yaralanmaları (Ottawa)", CH, "Ottawa ayak bileği kuralları + Bachmann 2003 meta-analizi",
 ["Ottawa ayak bileği ve orta ayak kuralları kırığı dışlamada duyarlılığı yaklaşık %98'dir (meta-analiz).",
  "Malleol bölgesinde ağrı + kuralın herhangi bir maddesi: ayak bileği grafisi. Orta ayakta ağrı + madde: ayak grafisi.",
  "Lateral bağ burkulması: RICE, erken yük verme ve fonksiyonel destek (ateller), alçıdan daha iyi.",
  "Maisonneuve: medial malleol hasarı + proksimal fibula kırığı; fibula başını muayene et.",
  "5. metatars tabanı avülsiyonu ile Jones kırığı (diafiz-metafiz bileşkesi) ayrımı önemlidir: Jones kırığı kaynamama riski taşır."],
 [
  B("kural", "Ottawa ayak bileği kuralı", 3,
    skor("ottawaayak", "Ottawa ayak bileği ve orta ayak kuralı",
         [("Lateral malleol arka kenar veya ucunda (distal 6 cm) hassasiyet", 1), ("Medial malleol arka kenar veya ucunda (distal 6 cm) hassasiyet", 1),
          ("5. metatars tabanında hassasiyet", 1), ("Naviküler kemikte hassasiyet", 1),
          ("Hemen ve acilde 4 adım yük veremiyor", 1)],
         [(0, 0, "Grafi gerekmez", "low", None), (1, 5, "Grafi çek (malleol maddeleri: ayak bileği; 5. metatars ve naviküler: ayak)", "high", None)],
         note="18 yaş altında da kullanılabilir (çocukta duyarlılık yüksek) [T]; zehirlenme, bilinç bozukluğu, his kaybı ve dikkat dağıtıcı yaralanmada güvenilmez."),
    li("Jones kırığı: ortopedi, yük vermeme; avülsiyon kırığı: yürüme botu ile yük verme.",
       "Ayak bileği burkulmasında Weber sınıflaması: A (sindesmoz altı, stabil), B (sindesmoz seviyesi), C (üstü, instabil).",
       refs=["ottawaankle", "ottawaankle_ma"])),
  enteresan(
    "Ottawa ayak bileği kuralı yayımlanmadan önce acile ayak bileği travmasıyla gelen hemen herkesin grafisi çekiliyordu ve bunların yalnızca %15 kadarında kırık vardı."),
  hatirlatma(
    "Arka kenar ve uç, 6 cm.",
    "4 adım.",
    "Fibula başını muayene et.",
    "Jones kırığı farklıdır."),
  sinav(
    "Ottawa kuralı kırığı dışlar, tanı koymaz (özgüllük düşük).",
    "Maisonneuve kırığı: proksimal fibula + sindesmoz hasarı.",
    "Aşil tendon yırtığında Thompson testi pozitiftir."),
  pratik(
    "Burkulmada erken hareket ve yük verme iyileşmeyi hızlandırır; uzun süre alçı önermeyin.",
    "Diyabetik nöropatili hastada Ottawa kuralını kullanma (Charcot ayak riski)."),
  vakalar(
    vaka("Kurgu vaka", "35 yaşında kadın, merdivende ayak bileği içe dönmüş; lateral malleol önünde şişlik ve hassasiyet, kemik ucunda ve arka kenarda hassasiyet yok, topallayarak 4 adım yürüyor.",
         "Grafi gerekli mi?",
         "Ottawa negatif: grafi gerekmez. Lateral bağ burkulması: buz, elevasyon, NSAİİ, fonksiyonel destek ve erken yük verme.")),
 ],
 [OTT_AYAK, OTT_AYAK_MA, ASIL, UTD("Ankle sprain in adults: Evaluation and diagnosis", "Ottawa ankle rules")])

from yazim import *
from kaynakca import UTD
from kaynakca_gis import *

CH = "gastrointestinal"

# ---------------------------------------------------------------- Karın ağrısı
konu("karin-agrisi-yaklasimi", "Karın ağrısı yaklaşımı", CH, "Derlemeler (AFP) + WSES",
 ["Önce hayatı tehdit eden nedenleri düşün: rüptüre AAA, mezenter iskemi, perforasyon, obstrüksiyon, ektopik gebelik, MI, aort diseksiyonu, DKA.",
  "Doğurganlık çağındaki her kadına gebelik testi.",
  "Yaşlı, immünsüprese ve diyabetik hastada bulgular silik: aynı şikâyetle gelen gence göre cerrahi neden ve mortalite çok daha yüksek.",
  "Erken analjezi (opioid dahil) tanıyı gizlemez; ağrıyı tedavi et.",
  "Yatak başı ultrason (AAA, safra, serbest sıvı, hidronefroz) ilk dakikalarda yön verir."],
 [
  B("yer", "Yere göre ayırıcı tanı", 3,
    tb(["Bölge", "Düşün"],
       ["Sağ üst kadran", "Kolesistit, kolanjit, hepatit, sağ alt lob pnömonisi, perfore ülser"],
       ["Epigastrium", "Peptik ülser, pankreatit, MI, aort diseksiyonu, erken apandisit"],
       ["Sol üst kadran", "Dalak rüptürü veya enfarktı, pankreatit, pnömoni"],
       ["Göbek çevresi", "Erken apandisit, ince bağırsak obstrüksiyonu, mezenter iskemi, AAA"],
       ["Sağ alt kadran", "Apandisit, over torsiyonu, ektopik gebelik, Crohn, üreter taşı, inguinal herni"],
       ["Sol alt kadran", "Divertikülit, over torsiyonu, ektopik, üreter taşı, sigmoid volvulus"],
       ["Yaygın", "Peritonit, mezenter iskemi, obstrüksiyon, DKA, orak hücre krizi, porfiri, kurşun"],
       ["Yan ağrısı", "Renal kolik, piyelonefrit, AAA (yaşlıda 'renal kolik' AAA olabilir)"],
       refs=["afpabd"])),
  B("yaklasim", "Yaklaşım", 3,
    li("Kırmızı bayraklar: hipotansiyon, taşikardi, peritonit bulguları, ağrıyla orantısız muayene (mezenter iskemi), ani ve şiddetli başlangıç, senkop, > 65 yaş.",
       "Laboratuvar: tam kan, elektrolit, böbrek ve karaciğer fonksiyonları, lipaz, laktat, idrar, gebelik testi, EKG (> 50 yaş, epigastrik ağrı).",
       "Görüntüleme: ultrason (safra yolları, jinekoloji, AAA, çocuk ve gebe), BT (yaşlı, tanı belirsiz, cerrahi şüphe); ayakta grafi rutin değil.",
       "Analjezi: parasetamol, NSAİİ (böbrek ve kanama riski yoksa), IV opioid titrasyonu.",
       "Tanı konulamayan ağrıyla taburcu edilen hastaya yazılı uyarılar ve 12-24 saat içinde yeniden değerlendirme ayarla.",
       refs=["afpabd"])),
  enteresan(
    "Acil servisteki karın ağrılarının yaklaşık dörtte biri 'nonspesifik karın ağrısı' tanısıyla taburcu edilir; bu hastaların küçük ama önemli bir kısmında sonradan apandisit veya malignite çıkar.",
    "Morfinin karın muayenesini bozarak tanıyı geciktirdiği inancı randomize çalışmalarla desteklenmedi."),
  hatirlatma(
    "Gebelik testi herkese (doğurganlık çağı).",
    "Yaşlıda eşik düşük.",
    "Analjezi tanıyı gizlemez.",
    "AAA ve MI'ı unutma."),
  sinav(
    "Kehr bulgusu: sol omuz ağrısı, dalak rüptürü veya diyafram irritasyonu.",
    "Mezenter iskemi: muayeneyle orantısız şiddetli ağrı.",
    "Psoas ve obturator bulguları retroçekal veya pelvik apandisitte pozitif olabilir."),
  pratik(
    "Taburcu öncesi hastayı yeniden muayene et ve yürüt; ağrısı geçmeden 'gastrit' tanısıyla gönderme.",
    "Epigastrik ağrılı diyabetik ve yaşlı hastada EKG ve troponin iste."),
  vakalar(
    vaka("Kurgu vaka", "72 yaşında erkek, sol yan ağrısı ve kusma, 'böbrek taşı' düşünülüyor. KB 98/60, nabız 110. İlk kez taş ağrısı.",
         "Sonraki adım?",
         "İlk kez 'renal kolik' yaşayan yaşlı hipotansif hasta: rüptüre AAA'yı dışlamak için hemen yatak başı ultrason; pozitifse damar cerrahisi ve kan hazırlığı.")),
 ],
 [ACEP_AP, UTD("Evaluation of the adult with abdominal pain in the emergency department", "abdominal pain adult emergency department evaluation")])

# ---------------------------------------------------------------- Üst GİS kanaması
konu("ust-gis-kanama", "Üst GİS kanama", CH, "ACG 2021 + ESGE 2021",
 ["Resüsitasyon: iki geniş damar yolu, kısıtlayıcı transfüzyon (Hb < 7 g/dL; kardiyovasküler hastalıkta < 8).",
  "Glasgow-Blatchford skoru (GBS) 0-1 olan hasta endoskopisiz ayaktan izlenebilir.",
  "Endoskopi stabilizasyondan sonra 24 saat içinde; daha erken (< 6 saat) rutin yarar sağlamaz. Varis şüphesinde 12 saat içinde.",
  "Endoskopi öncesi PPİ (80 mg IV) düşünülebilir ama endoskopiyi geciktirmemeli.",
  "Siroz + kanama: vazoaktif ilaç (oktreotid veya terlipressin) ve antibiyotik profilaksisi (seftriakson 1 g/gün)."],
 [
  B("risk", "Risk değerlendirme", 4,
    formul("gbs", "Glasgow-Blatchford skoru",
           [gir("ure", "Üre", "mg/dL", 60, 5, 500, 1), gir("hb", "Hemoglobin", "g/dL", 11, 3, 20, 0.1), gir("cins", "Cinsiyet (1 erkek, 0 kadın)", "", 1, 0, 1, 1),
            gir("skb", "Sistolik KB", "mmHg", 115, 50, 250, 1), gir("nb", "Nabız", "/dk", 95, 30, 220, 1),
            gir("mel", "Melena (1 evet, 0 hayır)", "", 1, 0, 1, 1), gir("sen", "Senkop (1/0)", "", 0, 0, 1, 1),
            gir("kc", "Karaciğer hastalığı (1/0)", "", 0, 0, 1, 1), gir("kky", "Kalp yetmezliği (1/0)", "", 0, 0, 1, 1)],
           [cik("BUN (üre / 2,14)", "ure/2.14", "mg/dL", 1),
            cik("GBS", "(ure/2.14 > 70 ? 6 : (ure/2.14 >= 28 ? 4 : (ure/2.14 >= 22.4 ? 3 : (ure/2.14 >= 18.2 ? 2 : 0)))) + (cins == 1 ? (hb < 10 ? 6 : (hb < 12 ? 3 : (hb < 13 ? 1 : 0))) : (hb < 10 ? 6 : (hb < 12 ? 1 : 0))) + (skb < 90 ? 3 : (skb < 100 ? 2 : (skb < 110 ? 1 : 0))) + (nb >= 100 ? 1 : 0) + mel + 2*sen + 2*kc + 2*kky", "puan", 0)],
           note="0-1: çok düşük risk, endoskopisiz ayaktan izlem düşünülebilir (ACG, ESGE). ≥ 7: endoskopik tedavi gereksinimi yüksek. Türkiye'de üre ölçülür; BUN = üre / 2,14."),
    li("Rockall skoru endoskopi sonrası mortaliteyi; AIMS65 hastane mortalitesini öngörür.",
       "Hematemez, kahve telvesi kusma, melena; hızlı hematokezi + instabilite üst GİS kaynaklı olabilir.",
       refs=["acgugib21", "esgeugib21", "gbsskor"])),
  B("tedavi", "Tedavi", 3,
    akis("Üst GİS kanaması",
         bas("ABC, iki geniş damar yolu, kan grubu ve cross-match"),
         adim("Kısıtlayıcı transfüzyon (Hb < 7; KVH'de < 8); masif kanamada masif transfüzyon protokolü"),
         adim("Antikoagülan ve antiagregan: kanama şiddetine göre geri döndür (kardiyoloji ile)"),
         karar("Siroz veya varis şüphesi?", "Oktreotid veya terlipressin + seftriakson 1 g; 12 saat içinde endoskopi (band ligasyonu)", "PPİ 80 mg IV; 24 saat içinde endoskopi"),
         karar("Endoskopik hemostaz başarısız veya yeniden kanama?", "İkinci endoskopi, transarteriyel embolizasyon veya cerrahi", "Yüksek riskli ülserde 72 saat yüksek doz PPİ"),
         son("H. pylori testi ve eradikasyon; NSAİİ'yi kes"),
         refs=["acgugib21", "esgeugib21", "baveno7"]),
    li("Eritromisin 250 mg IV endoskopiden 30-120 dakika önce mideyi boşaltarak görüşü iyileştirir.",
       "Traneksamik asit üst GİS kanamasında önerilmez (HALT-IT).",
       "Nazogastrik lavaj rutin değil.",
       "Varis kanamasında kontrol edilemeyen kanamada Sengstaken-Blakemore veya Minnesota tüpü köprü tedavisi; erken TIPS.",
       refs=["acgugib21", "esgeugib21"])),
  enteresan(
    "TRIGGER ve TRICC benzeri çalışmalarda kısıtlayıcı transfüzyon stratejisi üst GİS kanamasında mortaliteyi azalttı; fazla kan portal basıncı artırarak varis kanamasını kötüleştirir."),
  hatirlatma(
    "Hb < 7'de transfüzyon.",
    "GBS 0-1: ayaktan.",
    "Endoskopi 24 saat içinde.",
    "Siroz: vazoaktif + antibiyotik.",
    "TXA yok."),
  sinav(
    "Forrest sınıflaması endoskopik yeniden kanama riskini gösterir (Ia fışkıran, Ib sızan, IIa görünür damar, IIb yapışık pıhtı).",
    "Üre/kreatinin oranının yüksekliği üst GİS kaynağını düşündürür.",
    "Mallory-Weiss: öğürme sonrası gastroözofageal bileşkede yırtık, çoğu kendiliğinden durur."),
  pratik(
    "Rektal tuşede melena görmek tanıyı hızlandırır; demir ve bizmut da siyah dışkı yapar ama yapışkan ve kötü kokulu değildir.",
    "Antikoagülan kullanan hastada geri döndürme kararını kanama şiddeti ve tromboz riskiyle birlikte ver."),
  vakalar(
    vaka("Kurgu vaka", "58 yaşında erkek, NSAİİ kullanımı, 2 gündür melena. Nabız 92, KB 128/80, üre 40 mg/dL, Hb 13,5, ek hastalık yok.",
         "Risk ve yaklaşım?",
         "BUN 18,7 (2 puan) + melena (1) = GBS 3; ayaktan izlem eşiğinin (0-1) üstünde. Yatış, PPİ, 24 saat içinde endoskopi.")),
 ],
 [ACG_UGIB, ESGE_UGIB, GBS_SKOR, BAVENO, UTD("Approach to acute upper gastrointestinal bleeding in adults", "upper gastrointestinal bleeding adults")])

# ---------------------------------------------------------------- Alt GİS kanaması
konu("alt-gis-kanama", "Alt GİS kanama", CH, "ACG 2023 alt GİS kanaması kılavuzu",
 ["En sık nedenler: divertikül, anjiyodisplazi, hemoroid, kolit (iskemik, enfeksiyöz, inflamatuvar), polipektomi sonrası, tümör.",
  "Hematokezi + hemodinamik instabilite: üst GİS kaynağını (yaklaşık %10-15) dışla.",
  "Oakland skoru ≤ 8 olan hasta güvenle taburcu edilip ayaktan kolonoskopiye yönlendirilebilir.",
  "Aktif kanama + instabilite: BT anjiyografi, ardından transkateter embolizasyon.",
  "Acil (24 saat içinde) kolonoskopinin rutin yararı gösterilmedi."],
 [
  B("risk", "Risk değerlendirme", 3,
    formul("oak", "Oakland skoru",
           [gir("yas", "Yaş", "yıl", 65, 18, 110, 1), gir("cins", "Cinsiyet (1 erkek, 0 kadın)", "", 1, 0, 1, 1),
            gir("onc", "Önceki alt GİS kanaması (1/0)", "", 0, 0, 1, 1), gir("rt", "Rektal tuşede kan (1/0)", "", 1, 0, 1, 1),
            gir("nb", "Nabız", "/dk", 85, 30, 200, 1), gir("skb", "Sistolik KB", "mmHg", 135, 50, 250, 1), gir("hb", "Hemoglobin", "g/dL", 13.5, 3, 20, 0.1)],
           [cik("Oakland", "(yas >= 70 ? 2 : (yas >= 40 ? 1 : 0)) + cins + onc + rt + (nb >= 110 ? 3 : (nb >= 90 ? 2 : (nb >= 70 ? 1 : 0))) + (skb >= 160 ? 0 : (skb >= 130 ? 2 : (skb >= 120 ? 3 : (skb >= 90 ? 4 : 5)))) + (hb >= 16 ? 0 : (hb >= 13 ? 4 : (hb >= 11 ? 8 : (hb >= 9 ? 13 : (hb >= 7 ? 17 : 22)))))", "puan", 0)],
           note="≤ 8: güvenli taburculuk olasılığı yüksek (ACG 2023). Yüksek skor: yatış ve kolonoskopi."),
    li("Şok indeksi (nabız / sistolik KB) > 1 aktif kanamayı düşündürür; BT anjiyografi endikasyonu.",
       refs=["acglgib23", "oakland"])),
  B("tedavi", "Tedavi", 2,
    li("Kısıtlayıcı transfüzyon: Hb < 7 g/dL (kardiyovasküler hastalıkta < 8).",
       "Antikoagülanı kanama şiddetine göre beklet veya geri döndür; aspirin sekonder korumada genellikle sürdürülür.",
       "Aktif kanama ve instabilite: BT anjiyo, pozitifse embolizasyon; negatifse ve kanama sürüyorsa üst endoskopi.",
       "Kolonoskopi yatış süresinde, uygun barsak hazırlığından sonra.",
       "Cerrahi: tüm yöntemlerin başarısız olduğu ve lokalize edilmiş kanamada.",
       refs=["acglgib23"])),
  enteresan(
    "Divertiküler kanama çoğunlukla sağ kolondan gelir, divertikülit ise çoğunlukla sol kolonda görülür; iki hastalığın yer tercihi farklıdır."),
  hatirlatma(
    "Hematokezi + şok: üst GİS'i dışla.",
    "Oakland ≤ 8: taburcu.",
    "İnstabilite: BT anjiyo.",
    "Acil kolonoskopi rutin değil."),
  sinav(
    "Divertiküler kanama ağrısızdır ve çoğu kendiliğinden durur.",
    "İskemik kolit: yaşlıda ani kramp tarzı ağrı ve ardından kanlı ishal; sol kolon (dalak köşesi) sık.",
    "Meckel divertikülü: çocukta ağrısız masif rektal kanama, teknesyum taraması."),
  pratik(
    "Hemoroid kanaması tanısını koymadan önce yaşlıda veya anemisi olan hastada kolonoskopi planla.",
    "Kanama miktarını yatak çarşafı veya klozet tarifinden tahmin etmek güvenilmez; hemodinamiye ve Hb'ye güven."),
  vakalar(
    vaka("Kurgu vaka", "45 yaşında kadın, bir kez parlak kırmızı rektal kanama. Nabız 76, KB 135/80, Hb 13,6, rektal tuşede kan izi, önceki kanama yok.",
         "Yaklaşım?",
         "Oakland: yaş 1 + kadın 0 + rektal kan 1 + nabız 1 + KB 2 + Hb 4 = 9; eşiğin hemen üstünde, kısa gözlem ve yatış değerlendirmesi; stabil kalırsa erken ayaktan kolonoskopi.")),
 ],
 [ACG_LGIB, OAKLAND, UTD("Approach to acute lower gastrointestinal bleeding in adults", "lower gastrointestinal bleeding adults")])

# ---------------------------------------------------------------- Akut pankreatit
konu("akut-pankreatit", "Akut pankreatit", CH, "ACG 2024 + revize Atlanta 2012",
 ["Tanı: 3 ölçütten 2'si: tipik epigastrik (sırta yayılan) ağrı, lipaz (veya amilaz) > 3 kat, tipik görüntüleme.",
  "Tanı klinik ve lipazla konduysa ilk 72 saatte BT gerekmez; tanı belirsizse veya kötüleşme varsa BT.",
  "Sıvı: ılımlı, hedefe yönelik (Ringer laktat); agresif sıvı (WATERFALL) sıvı yüklenmesini artırdı, yarar sağlamadı.",
  "Erken oral beslenme (ağrı azalınca, 24-48 saat içinde); profilaktik antibiyotik yok.",
  "Safra taşı pankreatitinde aynı yatışta kolesistektomi; kolanjit varsa 24 saat içinde ERCP."],
 [
  B("tani", "Tanı ve şiddet", 3,
    tb(["Şiddet (revize Atlanta)", "Tanım"],
       ["Hafif", "Organ yetmezliği ve lokal komplikasyon yok"],
       ["Orta ağır", "Geçici organ yetmezliği (< 48 saat) veya lokal/sistemik komplikasyon"],
       ["Ağır", "Kalıcı organ yetmezliği (> 48 saat)"],
       refs=["atlanta12"]),
    skor("bisap", "BISAP",
         [("BUN > 25 mg/dL (üre > 53,5 mg/dL)", 1), ("Bilinç bozukluğu", 1), ("SIRS (≥ 2 ölçüt)", 1), ("Yaş > 60", 1), ("Plevral efüzyon", 1)],
         [(0, 2, "Mortalite düşük (< %2)", "low", None), (3, 5, "Mortalite artmış (yaklaşık %5-20)", "high", None)],
         note="İlk 24 saatte hesaplanır."),
    li("Nedenler: safra taşı (en sık), alkol, hipertrigliseridemi (> 1000 mg/dL), ERCP sonrası, hiperkalsemi, ilaçlar, travma.",
       "Etiyoloji için ilk gün sağ üst kadran ultrasonu, trigliserit ve kalsiyum.",
       refs=["acgap24"])),
  B("tedavi", "Tedavi", 3,
    li("Ringer laktat: hipovolemide 10 mL/kg bolus, sonra yaklaşık 1,5 mL/kg/saat; idrar çıkışı, nabız, üre ve hematokritle titre et (WATERFALL).",
       "Analjezi: parasetamol, NSAİİ (böbrek uygunsa), opioid (güvenli).",
       "Ağrı ve bulantı düzelince düşük yağlı katı diyet; oral alamıyorsa enteral (nazogastrik) beslenme, parenteral değil.",
       "Antibiyotik yalnız enfekte nekroz veya pankreas dışı enfeksiyonda.",
       "Hipertrigliseridemik pankreatitte insülin infüzyonu; ağırda plazmaferez.",
       "Ağır pankreatit: yoğun bakım; nekroz ve koleksiyonların girişimi 4 haftadan sonra (duvarlanma).",
       refs=["acgap24", "waterfall"])),
  enteresan(
    "Lipaz düzeyi pankreatitin şiddetini göstermez; çok yüksek lipaz hafif bir atakta, normale yakın lipaz ise ağır pankreatitte görülebilir."),
  hatirlatma(
    "3 ölçütten 2'si.",
    "İlk 72 saatte rutin BT yok.",
    "Ilımlı Ringer laktat.",
    "Erken oral beslenme.",
    "Profilaktik antibiyotik yok."),
  sinav(
    "En sık iki neden: safra taşı ve alkol.",
    "Grey-Turner (yan) ve Cullen (göbek) bulguları retroperitoneal kanamayı gösterir.",
    "ERCP sonrası pankreatit en sık iyatrojenik nedendir."),
  pratik(
    "Pankreatitli hastanın sıvısını 'tek sabit hızla' bırakma; 6-12 saatte bir yeniden değerlendir.",
    "İlk atakta etiyoloji belirlenemediyse trigliserit ve kalsiyumu iste."),
  vakalar(
    vaka("Kurgu vaka", "48 yaşında kadın, epigastrik ve sırta yayılan ağrı, lipaz normalin 8 katı. Ultrasonda safra kesesi taşı. Organ yetmezliği yok.",
         "Tedavi?",
         "Hafif safra taşı pankreatiti: Ringer laktat (hedefe yönelik), analjezi, erken oral beslenme; aynı yatışta laparoskopik kolesistektomi. Kolanjit bulgusu yoksa ERCP gerekmez.")),
 ],
 [ACG_AP, ATLANTA, WATERFALL, UTD("Management of acute pancreatitis", "acute pancreatitis management")])

# ---------------------------------------------------------------- Kolesistit ve kolanjit
konu("akut-kolesistit-ve-kolanjit", "Akut kolesistit ve kolanjit", CH, "Tokyo Kılavuzları 2018",
 ["Kolesistit tanısı (TG18): lokal inflamasyon (Murphy bulgusu, sağ üst kadran ağrısı) + sistemik inflamasyon (ateş, CRP, lökosit) + görüntüleme.",
  "Ultrason ilk tercih: duvar kalınlaşması > 4 mm, perikolesistik sıvı, sonografik Murphy, taş.",
  "Kolanjit: ateş, sarılık, sağ üst kadran ağrısı (Charcot); hipotansiyon ve konfüzyon eklenirse Reynolds.",
  "Kolanjitte antibiyotik ve biliyer drenaj (ERCP); ağır (derece III) kolanjitte acil drenaj.",
  "Kolesistitte erken (72 saat içinde, en geç 7 gün) laparoskopik kolesistektomi; cerrahi için uygun değilse perkütan kolesistostomi."],
 [
  B("tani", "Tanı ve şiddet", 4,
    tb(["Tokyo 2018", "Kolesistit", "Kolanjit"],
       ["A", "Lokal: Murphy, sağ üst kadran ağrısı/kitle/hassasiyet", "Sistemik inflamasyon: ateş/titreme, laboratuvar"],
       ["B", "Sistemik: ateş, CRP, lökosit", "Kolestaz: bilirubin ≥ 2 mg/dL, karaciğer testleri yüksek"],
       ["C", "Görüntüleme bulgusu", "Görüntüleme: safra yolu dilatasyonu veya neden (taş, darlık)"],
       ["Kesin tanı", "A + B + C", "A + B + C"],
       refs=["tg18"]),
    tb(["Derece", "Kolesistit", "Kolanjit"],
       ["I (hafif)", "Organ yetmezliği yok", "Organ yetmezliği yok"],
       ["II (orta)", "Lökosit > 18.000, palpabl kitle, > 72 saat, lokal komplikasyon (gangren, apse)", "Lökosit > 12.000 veya < 4000, ateş ≥ 39, yaş ≥ 75, bilirubin ≥ 5, albümin düşük"],
       ["III (ağır)", "Organ yetmezliği (kardiyovasküler, nörolojik, solunum, böbrek, karaciğer, hematolojik)", "Organ yetmezliği"],
       refs=["tg18"])),
  B("tedavi", "Tedavi", 3,
    li("Antibiyotik (toplum kökenli, hafif-orta): seftriakson + metronidazol veya ampisilin-sulbaktam; ağır veya nozokomiyal: piperasilin-tazobaktam veya meropenem.",
       "Kolanjitte biliyer drenaj: derece III acil (24 saat içinde, mümkünse daha erken), derece II erken (24-48 saat), derece I antibiyotiğe yanıt yoksa.",
       "Kolesistit: erken laparoskopik kolesistektomi; yüksek riskli hastada perkütan kolesistostomi.",
       "Akalküloz kolesistit: kritik hastada (yanık, travma, uzun yoğun bakım); kolesistostomi sık gerekir.",
       "Analjezi: NSAİİ (diklofenak veya ketorolak) ve opioid.",
       refs=["tg18"])),
  enteresan(
    "Murphy bulgusu yaşlılarda duyarlılığını kaybeder; yaşlı hastaların önemli bir kısmında ateş ve lökositoz olmadan gangrenli kolesistit gelişebilir."),
  hatirlatma(
    "Kolesistit: A + B + C.",
    "Ultrason ilk tercih.",
    "Kolanjit: antibiyotik + drenaj.",
    "Erken kolesistektomi."),
  sinav(
    "Charcot üçlüsü: ateş, sarılık, sağ üst kadran ağrısı. Reynolds beşlisi: + hipotansiyon, konfüzyon.",
    "Amfizematöz kolesistit: diyabetik erkek, gaz yapan bakteriler, acil cerrahi.",
    "Mirizzi sendromu: sistik kanaldaki taşın ana safra kanalına bası yapması."),
  pratik(
    "Septik şokta kaynağı bulunamayan yaşlı hastada safra yollarını ultrasonla tara.",
    "Kolanjit hastasında ERCP ekibini erken ara; antibiyotik tek başına yetmez."),
  vakalar(
    vaka("Kurgu vaka", "79 yaşında, ateş 39,2, sarılık, sağ üst kadran ağrısı, KB 85/50, konfüzyon. Bilirubin 6,2, USG'de koledok 12 mm.",
         "Tanı ve tedavi?",
         "Ağır (derece III) kolanjit: sıvı, vazopressör, kültürler, piperasilin-tazobaktam, acil ERCP ile biliyer drenaj.")),
 ],
 [TG18, UTD("Acute calculous cholecystitis: Clinical features and diagnosis", "acute cholecystitis diagnosis"), UTD("Acute cholangitis: Clinical manifestations, diagnosis, and management", "acute cholangitis")])

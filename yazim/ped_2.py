from yazim import *
from kaynakca import UTD
from kaynakca_ped import *
from kaynakca_travma import PECARN
from kaynakca_solunum import GINA26, GINA26_OZET

CH = "pediatri"

# ---------------------------------------------------------------- Astım
konu("pediatrik-astim", "Pediatrik astım atağı", CH, "GINA 2026 + PRAM skoru",
 ["Şiddeti değerlendir (PRAM skoru, SpO₂, konuşma, bilinç); 'sessiz akciğer' ağır atak bulgusudur.",
  "Salbutamol ölçülü doz inhaler + aralık odası (spacer), nebülizer kadar etkilidir. **GINA 2026 dozu:** hafif 4 puf, orta 4-6 puf, ağır 6-10 puf (≤ 5 yaşta 4-6 puf); yanıta göre tekrarla.",
  "Orta-ağır atakta ipratropium (en çok 3 doz) ve ilk saatte sistemik steroid. Anafilaksi varsa önce IM adrenalin.",
  "Ağır ve yanıtsız atakta IV magnezyum sülfat 40-50 mg/kg (en çok 2 g) 20 dakikada.",
  "**Oksijeni SpO₂ < %92 ise başlat:** hedef 6-11 yaşta %92-95, ≤ 5 yaşta ≥ %92. Kan gazında normal veya yüksek pCO₂ yorgunluğu gösterir."],
 [
  B("pram", "PRAM skoru", 3,
    formul("pram", "PRAM (Pediatrik Solunum Değerlendirme Ölçeği)",
           [gir("sat", "SpO₂ (0: ≥ %95, 1: %92-94, 2: < %92)", "", 1, 0, 2, 1),
            gir("supra", "Suprasternal çekilme (0 yok, 2 var)", "", 2, 0, 2, 2),
            gir("skalen", "Skalen kas kasılması (0 yok, 2 var)", "", 0, 0, 2, 2),
            gir("hava", "Hava girişi (0 normal, 1 bazallerde azalmış, 2 yaygın azalmış, 3 yok/minimal)", "", 1, 0, 3, 1),
            gir("wh", "Hışıltı (0 yok, 1 yalnız ekspiratuvar, 2 insp + eksp, 3 stetoskopsuz duyulur veya sessiz akciğer)", "", 1, 0, 3, 1)],
           [cik("PRAM", "sat + supra + skalen + hava + wh", "puan", 0)],
           note="0-3 hafif, 4-7 orta, 8-12 ağır. GINA 2026: 8-10 ağır, 11-12 hayatı tehdit eden."),
    tb(["İlaç", "Doz"],
       ["Salbutamol ve ipratropium", "Şiddete göre: aşağıdaki 'Şiddete göre tedavi' bölümü"],
       ["Prednizolon", "1-2 mg/kg (en çok 40 mg) 3-5 gün"],
       ["Deksametazon", "0,3-0,6 mg/kg (en çok 16 mg) 1-2 doz"],
       ["Magnezyum sülfat IV", "40-50 mg/kg (en çok 2 g) 20 dakikada [T]; ≤ 5 yaşta yalnız ≥ 2 yaş ve yanıtsız ağır atakta düşün"],
       refs=["gina26", "gina26ozet", "pram"])),
  B("tedavi", "Şiddete göre tedavi", 4,
    tb(["Şiddet (PRAM)", "6-11 yaş (ve ergen)", "≤ 5 yaş"],
       ["Hafif (1-3), SpO₂ ≥ %94", "Salbutamol 4 puf ya da budesonid-formoterol 160/4,5 µg 2 puf; gerekirse 30-60 dk sonra bir kez daha", "Salbutamol 4 puf ya da nebül 2,5 mg; gerekirse 30-60 dk sonra bir kez daha"],
       ["Orta (4-7), SpO₂ ≥ %92", "Salbutamol 4-6 puf + ipratropium 4 puf; ya da nebül 2,5 mg + 0,25 mg. Steroid", "Salbutamol 4-6 puf + ipratropium 4 puf; ya da nebül 2,5 mg + 0,25 mg. Steroid"],
       ["Ağır (8-10), SpO₂ < %92", "Salbutamol 6-10 puf + ipratropium 4 puf; ya da nebül 5 mg + 0,25 mg. O₂, steroid, IV magnezyumu düşün", "Salbutamol 4-6 puf + ipratropium 4 puf; ya da nebül 2,5 mg + 0,25 mg. O₂, steroid, IV magnezyumu düşün"],
       ["Hayatı tehdit eden (11-12; uykuya meyil, konfüzyon, siyanoz)", "Nebül salbutamol + ipratropium, %100 O₂, steroid, IV magnezyum; çocuk yoğun bakım veya anestezi", "60 dk sürekli nebül salbutamol + ipratropium, %100 O₂, IV/IM steroid, IV magnezyum; çocuk yoğun bakım veya anestezi"],
       refs=["gina26"]),
    li("Orta ve ağır atakta doz gerekirse 20-30 dakika arayla en çok 3 kez tekrarlanır; en geç 1 saatte PRAM'ı yeniden hesapla.",
       "Puf başına salbutamol 100 µg, ipratropium 20 µg. Spacer'a her seferinde tek puf, **her puftan önce çalkala**; ≤ 5 yaşta her puftan sonra 5-6 normal soluk, gerekirse yüz maskesi.",
       "≤ 5 yaşta solunum sayısı > 40/dk ağır atak ölçütüdür (≥ 6 yaşta > 30/dk).",
       "≤ 5 yaşta astım dışı nedenleri düşün: krup, bronşiyolit, yabancı cisim.",
       refs=["gina26"]),
    tb(["Taburculuğu düşün", "Yatışı düşün"],
       ["Son salbutamolden sonra en az 1-2 saat 'hafif' ölçütlerde", "Düzelme yok ya da 1-2 saatten sık SABA ihtiyacı"],
       ["SpO₂ ≥ %92 (oda havası); ≥ 6 yaşta PEF > %70", "SpO₂ < %92 (oda havası)"],
       ["Evde yeterli olanak", "Steroidden 4-6 saat sonra süren dispne; takip güçlüğü"],
       refs=["gina26"]),
    p("6-11 yaşta herkesi inhaler steroid içeren tedaviyle gönder; kontrol 2-5 gün içinde. ≤ 5 yaşta orta-ağır atak sonrası ya da ataklar arasında sık yakınma varsa inhaler steroid başla veya artır; kontrol ideal olarak 1-3 gün içinde.", "gina26")),
  enteresan(
    "Spacer ile verilen inhaler, çocuklarda nebülizere en az eşit etkilidir, daha az taşikardi yapar ve acilde kalış süresini kısaltır; üstelik çocuk evde de aynı yöntemi kullanabilir."),
  hatirlatma(
    "Spacer + salbutamol: hafif 4, orta 4-6 puf.",
    "O₂ yalnız SpO₂ < %92.",
    "Erken steroid.",
    "Ağırda IV Mg.",
    "Normal pCO₂ = yorgunluk."),
  sinav(
    "Sessiz akciğer hayatı tehdit eden atak bulgusudur.",
    "5 yaş altında tekrarlayan hışıltının çoğu viral tetiklenir; astım tanısı zorlaşır."),
  pratik(
    "Taburcu ederken spacer kullanımını göster ve yazılı eylem planı ver.",
    "Antibiyotik rutin değildir; ateş ve fokal bulgu yoksa vermeyin."),
  vakalar(
    vaka("Kurgu vaka", "7 yaşında astımlı, SpO₂ %91, suprasternal çekilme, yaygın azalmış hava girişi, insp ve eksp hışıltı, skalen kasılma yok.",
         "PRAM ve tedavi?",
         "PRAM = 2 + 2 + 0 + 2 + 2 = 8 (ağır): O₂ (hedef %92-95), salbutamol 6-10 puf + ipratropium 4 puf (gerekirse 20-30 dk arayla en çok 3 kez), prednizolon veya deksametazon; 1 saatte yanıt yoksa IV magnezyum ve yatış.")),
  degisiklik(
    degisim("2026", "SpO₂ hedefi %94-98'di; salbutamol 6 yaşa kadar 6, üstünde 12 puf veriliyordu.",
            "GINA 2026: oksijen yalnız SpO₂ < %92 ise (6-11 yaş hedef %92-95, ≤ 5 yaş ≥ %92); salbutamol şiddete göre 4 ile 10 puf arası, ≤ 5 yaşta en çok 6 puf.", refs=["gina26"])),
 ],
 [GINA26, GINA26_OZET, PRAM, UTD("Acute asthma exacerbations in children younger than 12 years: Emergency department management", "pediatric asthma exacerbation")],
 notu="GINA 2026 akış şemalarına göre güncellendi: oksijen SpO₂ < %92 iken, yaşa ve şiddete göre daha düşük salbutamol dozları, taburculuk ve yatış ölçütleri.")

# ---------------------------------------------------------------- Pnömoni
konu("pnomoni", "Çocukta toplum kökenli pnömoni", CH, "PIDS/IDSA 2011 + SAFER ve CAP-IT çalışmaları",
 ["Ateş, öksürük, takipne (yaşa göre), çekilme; okul öncesi çocuklarda çoğu viral.",
  "İyi görünümlü, ayaktan tedavi edilecek çocukta rutin akciğer grafisi ve kan tetkiki gerekmez.",
  "Ayaktan tedavi: yüksek doz amoksisilin 90 mg/kg/gün 2 doza bölünerek; 5 gün çoğu çocukta yeterli.",
  "5 yaş üstünde atipik (Mycoplasma) şüphesinde azitromisin.",
  "Yatış: SpO₂ < %90-92, < 3-6 ay, solunum sıkıntısı, oral alamama, komplikasyon (ampiyem)."],
 [
  B("tedavi", "Tedavi", 3,
    tb(["Durum", "Antibiyotik"],
       ["Ayaktan, bakteriyel şüphe", "Amoksisilin 90 mg/kg/gün 2 doz (en çok 4 g/gün), 5 gün"],
       ["Penisilin alerjisi (hafif)", "Sefuroksim aksetil veya sefdinir; ağır alerjide klindamisin veya levofloksasin"],
       ["Atipik şüphe (> 5 yaş)", "Azitromisin 10 mg/kg 1. gün, sonra 5 mg/kg 4 gün"],
       ["Yatan, aşılı", "Ampisilin 150-200 mg/kg/gün 4 doz"],
       ["Yatan, aşısız veya ağır", "Seftriakson 50-100 mg/kg/gün"],
       ["Ampiyem, nekrotizan veya MRSA şüphesi", "+ vankomisin veya klindamisin; göğüs cerrahisi"],
       refs=["pidspneu11", "safer"]),
    tb(["Yaş", "Takipne eşiği (WHO)"],
       ["< 2 ay", "≥ 60/dk"],
       ["2-12 ay", "≥ 50/dk"],
       ["1-5 yaş", "≥ 40/dk"],
       ["> 5 yaş", "≥ 20-30/dk"],
       refs=["pidspneu11"])),
  enteresan(
    "SAFER ve CAP-IT çalışmaları, çocuk pnömonisinde 5 günlük (hatta 3 günlük) amoksisilinin 10 günlük tedavi kadar etkili olduğunu gösterdi; bu, antibiyotik direncine karşı basit ama güçlü bir adımdır."),
  hatirlatma(
    "Amoksisilin 90 mg/kg/gün.",
    "5 gün.",
    "Grafi rutin değil.",
    "Takipne en iyi bulgu."),
  sinav(
    "Takipne çocuk pnömonisinin en duyarlı bulgusudur.",
    "Okul çağında Mycoplasma en sık atipik etkendir."),
  pratik(
    "Solunum sayısını çocuk sakinken tam 1 dakika say.",
    "Ateş düştükten sonra takipne sürüyorsa pnömoniyi daha çok düşündürür."),
  vakalar(
    vaka("Kurgu vaka", "3 yaşında, 15 kg, 3 gündür ateş ve öksürük; solunum sayısı 44, sağ bazalde raller, SpO₂ %96, iyi besleniyor.",
         "Tedavi?",
         "Ayaktan pnömoni: amoksisilin 90 mg/kg/gün (yaklaşık 675 mg günde 2 kez) 5 gün; 48-72 saatte kontrol.")),
 ],
 [IDSA_PNO, SAFER, UTD("Community-acquired pneumonia in children: Outpatient treatment", "pediatric pneumonia")])

# ---------------------------------------------------------------- Dehidratasyon
konu("dehidratasyon-ve-gastroenterit", "Dehidratasyon ve gastroenterit", CH, "ESPGHAN 2014 + Klinik Dehidratasyon Skalası",
 ["Akut gastroenteritin çoğu viraldir (rotavirüs, norovirüs); tedavi sıvı tedavisidir.",
  "Hafif-orta dehidratasyonda oral rehidratasyon solüsyonu (ORS) ilk seçenek; az ve sık (5 mL her 1-2 dakikada).",
  "Ondansetron (0,15 mg/kg, en çok 8 mg) kusmayı azaltır ve oral rehidratasyon başarısını artırır.",
  "Ağır dehidratasyon veya şok: 10-20 mL/kg izotonik bolus, tekrar değerlendir.",
  "Antibiyotik ve antidiyareik (loperamid) rutin önerilmez; probiyotik (L. rhamnosus GG, S. boulardii) ishal süresini kısaltabilir [T]."],
 [
  B("cds", "Klinik Dehidratasyon Skalası", 3,
    formul("cds", "Klinik Dehidratasyon Skalası (CDS)",
           [gir("gorunum", "Genel görünüm (0 normal, 1 susamış/huzursuz/letarjik ama uyarılınca huzursuz, 2 uykulu, gevşek, soğuk, terli ± komatöz)", "", 1, 0, 2, 1),
            gir("goz", "Gözler (0 normal, 1 hafif çökük, 2 çok çökük)", "", 1, 0, 2, 1),
            gir("mukoza", "Mukoza (0 nemli, 1 yapışkan, 2 kuru)", "", 1, 0, 2, 1),
            gir("gozyasi", "Gözyaşı (0 var, 1 azalmış, 2 yok)", "", 0, 0, 2, 1)],
           [cik("CDS", "gorunum + goz + mukoza + gozyasi", "puan", 0)],
           note="0: dehidratasyon yok; 1-4: hafif-orta (ORS 50-100 mL/kg, 4 saatte); 5-8: orta-ağır (IV düşün)."),
    formul("sivi", "Sıvı açığı ve idame (Holliday-Segar)",
           [gir("kg", "Ağırlık", "kg", 12, 2, 80, 0.5), gir("dh", "Dehidratasyon", "%", 5, 0, 10, 1)],
           [cik("Açık", "kg*dh*10", "mL", 0),
            cik("İdame (4-2-1 kuralı)", "kg <= 10 ? 4*kg : (kg <= 20 ? 40 + 2*(kg-10) : 60 + (kg-20))", "mL/saat", 0),
            cik("ORS (4 saatte açık)", "kg*dh*10/4", "mL/saat", 0)],
           note="IV idamede izotonik sıvı (dengeli kristaloid veya SF + %5 dekstroz) önerilir; hipotonik sıvı hiponatremi riski taşır."),
    li("Ondansetron ağırlığa göre: 8-15 kg 2 mg, 15-30 kg 4 mg, > 30 kg 8 mg oral (ağızda dağılan tablet).",
       "Kanlı ishal, yüksek ateş, < 3 ay: bakteriyel etken, HÜS (E. coli O157) ve invajinasyonu düşün.",
       "Glukozu kontrol et (ketotik hipoglisemi).",
       refs=["espghan14", "cds"])),
  enteresan(
    "Oral rehidratasyon solüsyonu 20. yüzyılın en önemli tıbbi buluşlarından biri sayılır; 1971 Bangladeş savaşında mülteci kamplarında kolera ölümlerini %30'dan %3'ün altına düşürdü."),
  hatirlatma(
    "ORS önce.",
    "Ondansetron.",
    "Şokta 10-20 mL/kg.",
    "İzotonik idame."),
  sinav(
    "Dehidratasyonun en iyi tek bulgusu kilo kaybıdır; klinikte kapiller dolum, deri turgoru ve solunum paterni en yararlı bulgulardır.",
    "Hipernatremik dehidratasyonda deri hamur kıvamında olur ve klinik bulgular dehidratasyonu az gösterir."),
  pratik(
    "ORS'yi şırınga veya kaşıkla, 1-2 dakikada 5 mL vererek başla; çocuk kussa bile çoğu sıvı emilir.",
    "Taburcu öncesi ebeveyne ORS'nin evde hazırlanışını ve dönüş belirtilerini anlat."),
  vakalar(
    vaka("Kurgu vaka", "2 yaşında, 12 kg, 2 gündür kusma ve ishal; huzursuz, gözler hafif çökük, mukoza yapışkan, gözyaşı var.",
         "Skor ve tedavi?",
         "CDS 3 (hafif-orta, yaklaşık %5): ondansetron 2 mg, ORS 600 mL'yi 4 saatte (150 mL/saat), az ve sık; tolere ederse taburcu.")),
 ],
 [ESPGHAN, CDS, UTD("Treatment of hypovolemia (dehydration) in children in resource-abundant settings", "pediatric dehydration")])

# ---------------------------------------------------------------- Febril konvülsiyon
konu("febril-konvulsiyon", "Febril konvülsiyon", CH, "AAP 2011",
 ["6 ay-5 yaş, ateşle birlikte, MSS enfeksiyonu ve önceki afebril nöbet olmadan görülen nöbet; çocukların %2-5'inde.",
  "Basit: jeneralize, < 15 dakika, 24 saatte tek. Komplike: fokal, ≥ 15 dakika veya 24 saatte tekrar.",
  "Basit febril konvülsiyonda kan tetkiki, EEG ve görüntüleme rutin gerekmez; ateşin nedenini ara.",
  "LP: menenjit bulgusu varsa; 6-12 ay ve aşıları eksikse veya önceden antibiyotik alıyorsa düşün.",
  "5 dakikadan uzun süren nöbette benzodiazepin (bkz. Status epileptikus); antipiretikler tekrarı önlemez."],
 [
  B("yaklasim", "Yaklaşım", 2,
    tb(["Durum", "Yaklaşım"],
       ["Basit, iyi görünümlü", "Ateş nedenini bul, aileyi bilgilendir, taburcu"],
       ["Komplike", "Daha ayrıntılı değerlendirme, gözlem; nörolojik bulgu varsa görüntüleme ve nöroloji"],
       ["Menenjit bulgusu, toksik görünüm", "LP, antibiyotik"],
       ["Süren nöbet > 5 dk", "Bukkal/intranazal midazolam 0,3 mg/kg (en çok 10 mg) veya IV lorazepam 0,1 mg/kg"],
       refs=["aapfs11"]),
    li("Tekrarlama riski yaklaşık %30; < 18 ay, aile öyküsü, düşük ateşte nöbet ve kısa ateş süresi riski artırır.",
       "Basit febril konvülsiyon sonrası epilepsi riski toplumdan çok az fazladır (%1-2).",
       refs=["aapfs11"])),
  enteresan(
    "Febril konvülsiyon çoğu zaman ateşin yükseldiği ilk saatlerde, bazen ateş fark edilmeden önce olur; bu yüzden ateş düşürücüler tekrarı önleyemez ve ailenin suçluluk duymasına gerek yoktur."),
  hatirlatma(
    "6 ay-5 yaş.",
    "Basit: < 15 dk, jeneralize, tek.",
    "Rutin tetkik yok.",
    "Antipiretik önlemez."),
  sinav(
    "Basit febril konvülsiyonda EEG ve BT/MR endike değildir.",
    "Komplike febril konvülsiyon epilepsi riskini daha çok artırır."),
  pratik(
    "Aileye nöbet sırasında çocuğu yan yatırmayı, ağzına bir şey koymamayı ve 5 dakikayı aşarsa 112'yi aramayı öğret.",
    "Tekrarlayan uzun nöbetlerde evde bukkal midazolam reçetesi düşünülebilir (nöroloji)."),
  vakalar(
    vaka("Kurgu vaka", "18 aylık, aşıları tam, 39,5 °C ateş sırasında 2 dk süren jeneralize nöbet; şimdi uyanık ve oyun oynuyor, kulak zarı kızarık.",
         "Yaklaşım?",
         "Basit febril konvülsiyon: akut otit tedavisi, aileyi bilgilendir, rutin tetkik gerekmez, taburcu.")),
 ],
 [AAP_FK, UTD("Clinical features and evaluation of febrile seizures", "febrile seizure")])

# ---------------------------------------------------------------- Kafa travması
konu("pediatrik-kafa-travmasi-pecarn", "Pediatrik kafa travması (PECARN)", CH, "PECARN (Kuppermann 2009)",
 ["Çocuklarda BT radyasyonu ilerde kanser riskini artırır; PECARN kuralı gereksiz BT'yi güvenle azaltır.",
  "PECARN < 2 yaş ve ≥ 2 yaş için ayrı kurallardır; yüksek risk bulgusu varsa BT, ara riskte gözlem veya BT.",
  "Ara riskte 4-6 saat gözlem çoğu zaman BT ihtiyacını ortadan kaldırır; kötüleşme, çoklu bulgu, ebeveyn tercihi veya < 3 ay BT lehine.",
  "Bebekte öyküyle uyumsuz kafa travması: istismar (bkz. Çocuk istismarı).",
  "Sarsıntı (konküzyon) sonrası 24-48 saat bilişsel ve fiziksel dinlenme, sonra kademeli dönüş."],
 [
  B("pecarn", "PECARN", 3,
    tb(["< 2 yaş", "≥ 2 yaş"],
       ["GKS < 15, bilinç değişikliği, palpabl kafatası kırığı → BT (ciTBI riski ≈ %4,4)", "GKS < 15, bilinç değişikliği, kafa tabanı kırığı bulgusu → BT (≈ %4,3)"],
       ["Oksipital/paryetal/temporal hematom, ≥ 5 sn bilinç kaybı, ağır mekanizma, ebeveyne göre normal değil → gözlem veya BT (≈ %0,9)", "Bilinç kaybı, kusma, ağır mekanizma, şiddetli baş ağrısı → gözlem veya BT (≈ %0,8)"],
       ["Hiçbiri → BT gerekmez (< %0,02)", "Hiçbiri → BT gerekmez (< %0,05)"],
       refs=["pecarn"]),
    li("Ağır mekanizma: araçtan fırlama, devrilme, araçta ölüm; kasksız yaya veya bisikletliye araç çarpması; < 2 yaşta > 0,9 m, ≥ 2 yaşta > 1,5 m düşme; yüksek hızlı cisimle darbe.",
       "Kural GKS 14-15 ve 24 saat içinde gelen çocuklar için geçerlidir; penetran travma, bilinen beyin tümörü, kanama bozukluğu, VP şant varsa uygulanmaz.",
       refs=["pecarn"])),
  enteresan(
    "PECARN kuralı 42.000'den fazla çocukla geliştirildi ve doğrulandı; bugüne kadar yapılmış en büyük pediatrik acil tıp çalışmalarından biridir."),
  hatirlatma(
    "< 2 ve ≥ 2 yaş ayrı.",
    "Ara riskte gözlem.",
    "İstismarı düşün.",
    "Konküzyonda kademeli dönüş."),
  sinav(
    "ciTBI: ölüm, nöroşirürji, ≥ 2 gece yatış ile entübasyon gerektiren beyin hasarı.",
    "Bebekte frontal dışı (oksipital, paryetal, temporal) skalp hematomu daha anlamlıdır."),
  pratik(
    "Gözlem süresince çocuğun beslenmesini, oyun oynamasını ve kusmasını izle; normal davranış güven verir.",
    "Taburcu yönergesini yazılı ver: tekrarlayan kusma, uykudan uyandırılamama, nöbet, davranış değişikliğinde dönüş."),
  vakalar(
    vaka("Kurgu vaka", "14 aylık bebek, 60 cm yükseklikteki kanepeden düşmüş; ön alnında şişlik, bilinç kaybı yok, GKS 15, ailesine göre davranışı normal.",
         "BT gerekli mi?",
         "PECARN < 2 yaş: frontal hematom ara risk ölçütü değildir, mekanizma hafif: BT gerekmez; aileyi bilgilendir ve taburcu et.")),
 ],
 [PECARN, UTD("Minor head trauma in infants and children: Evaluation", "PECARN head injury")])

from yazim import *
from kaynakca import UTD
from kaynakca_solunum import DAS
from kaynakca_havayolu import *

CH = "havayolu"

# ---------------------------------------------------------------- Zor havayolu tahmini
konu("zor-havayolu-tahmini", "Zor havayolu tahmini", CH, "DAS 2015 + ASA 2022",
 ["Her entübasyondan önce dört zorluğu ayrı ayrı değerlendir: laringoskopi, maske ventilasyonu, supraglottik cihaz ve cerrahi havayolu.",
  "LEMON zor laringoskopiyi, MOANS zor maske ventilasyonunu, RODS zor supraglottik cihazı, SMART zor krikotirotomiyi düşündürür.",
  "Acil hastada Mallampati ve 3-3-2 çoğu zaman yapılamaz; HEAVEN ölçütleri acile özgüdür.",
  "Hiçbir ölçüt zor havayolunu kesin dışlamaz: her entübasyonda B, C ve D planı hazır olmalı.",
  "Anatomik zorluk kadar fizyolojik zorluk (hipoksi, hipotansiyon, asidoz) da önemlidir."],
 [
  B("olcutler", "Ölçütler", 4,
    tb(["Kısaltma", "Ne öngörür", "Maddeler"],
       ["LEMON", "Zor laringoskopi", "Look (dış görünüm), Evaluate 3-3-2 (ağız açıklığı 3, hyoid-mentum 3, tiroid-ağız tabanı 2 parmak), Mallampati, Obstruction/Obesity, Neck mobility"],
       ["MOANS", "Zor maske ventilasyonu", "Mask seal (sakal, yüz travması), Obesity/Obstruction, Age > 55, No teeth, Stiff lungs (astım, ARDS)"],
       ["RODS", "Zor supraglottik cihaz", "Restricted mouth opening, Obstruction, Distorted anatomy, Stiff lungs"],
       ["SMART", "Zor krikotirotomi", "Surgery (boyun cerrahisi), Mass, Access/Anatomy (obez, kısa boyun), Radiation, Tumor"],
       ["HEAVEN", "Acilde zor laringoskopi", "Hypoxemia, Extremes of size, Anatomic challenge, Vomit/blood, Exsanguination, Neck mobility"],
       refs=["das15", "asa22", "heaven"]),
    li("Ağız açıklığı < 3 parmak, kısa tiromental mesafe, geri çene, boyun hareket kısıtlılığı (servikal immobilizasyon) en sık anatomik sorunlardır.",
       "Boyun cildi üzerinden krikotiroid membranı yatak başında işaretle; obez hastada ultrasonla bul.",
       refs=["das15"])),
  B("plan", "Plan A-B-C-D (DAS)", 2,
    tb(["Plan", "Amaç", "Yöntem"],
       ["A", "Trakeal entübasyon", "En iyi koşullar, en çok 3 (+1) deneme, video laringoskop, buji"],
       ["B", "Oksijenasyonu sürdür", "Supraglottik cihaz (ikinci nesil), en çok 3 deneme"],
       ["C", "Son yüz maskesi denemesi", "İki kişiyle maske, oral-nazal havayolu; nöromüsküler blokajı tamamla"],
       ["D", "Entübe edilemiyor, oksijenlenemiyor (CICO)", "Skalpel-buji-tüp krikotirotomi"],
       refs=["das15"])),
  enteresan(
    "Acil entübasyonlarda zor havayolu olayları çoğunlukla öngörülen anatomik zorluktan değil, kan, kusmuk ve hipoksi gibi durumsal etkenlerden kaynaklanır; bu yüzden HEAVEN gibi acile özgü ölçütler geliştirildi."),
  hatirlatma(
    "Dört zorluğu ayrı değerlendir.",
    "LEMON, MOANS, RODS, SMART.",
    "Krikotiroid membranı önceden işaretle.",
    "A-B-C-D planını ekiple paylaş."),
  sinav(
    "Mallampati III-IV zor laringoskopiyle ilişkilidir.",
    "3-3-2 kuralı: ağız açıklığı, hyomental ve tiroid-ağız tabanı mesafeleri.",
    "CICO durumunda DAS önerisi: skalpel-buji-tüp krikotirotomi."),
  pratik(
    "Entübasyondan önce ekibe yüksek sesle plan söyle: 'İki denemeden sonra i-gel, sonra krikotirotomi'.",
    "Zor havayolu arabasının yerini ve içeriğini nöbet başında kontrol et."),
  vakalar(
    vaka("Kurgu vaka", "BMI 42, kısa boyunlu, sakallı, OSAS'lı 60 yaşında hasta, pnömoni ve solunum yetmezliği nedeniyle entübasyon gerekiyor.",
         "Zorluk analizi?",
         "Zor laringoskopi (obezite, kısa boyun), zor maske (sakal, obezite, yaş, OSAS), zor krikotirotomi (obez boyun). Baş yukarı pozisyon, NIV ile preoksijenasyon, video laringoskop, ikinci nesil SGA hazır, krikotiroid membranı ultrasonla işaretle; uyanık entübasyonu düşün.")),
 ],
 [DAS, ASA22, HEAVEN, UTD("Approach to the anatomically difficult airway in adults outside the operating room", "difficult airway adults emergency")])

# ---------------------------------------------------------------- RSI ilaçları
konu("rsi-ilaclari", "RSI ilaçları", CH, "DAS 2018 kritik hasta entübasyonu + RSI çalışması",
 ["Hızlı seri entübasyon (RSI): preoksijenasyon sonrası indüksiyon ajanı ve nöromüsküler blokerin ardışık verilmesi.",
  "İndüksiyon: ketamin 1-2 mg/kg veya etomidat 0,3 mg/kg; şokta dozu yarıya indir (0,5-1 mg/kg ketamin).",
  "Kas gevşetici: rokuronyum 1,2 mg/kg veya süksinilkolin 1,5 mg/kg (gerçek ağırlıkla).",
  "Ketamin ve etomidat arasında 28 günlük mortalite farkı gösterilmedi; ketaminde peri-entübasyon hipotansiyonu biraz daha sık [T].",
  "Entübasyondan sonra analjezi ve sedasyonu hemen başlat (paralize ama uyanık hasta riski)."],
 [
  B("doz", "Dozlar", 4,
    formul("rsi", "RSI dozları",
           [gir("kg", "Ağırlık", "kg", 80, 3, 250, 1), gir("sok", "Şok indeksi > 1 veya hipotansiyon (1 evet, 0 hayır)", "", 0, 0, 1, 1)],
           [cik("Ketamin (1-2 mg/kg; şokta 0,5-1)", "sok == 1 ? 0.75*kg : 1.5*kg", "mg", 0),
            cik("Etomidat (0,3 mg/kg; şokta 0,15-0,2)", "sok == 1 ? 0.15*kg : 0.3*kg", "mg", 0),
            cik("Propofol (1-2 mg/kg; şokta kaçın)", "sok == 1 ? 0 : 1.5*kg", "mg", 0),
            cik("Rokuronyum (1,2 mg/kg)", "1.2*kg", "mg", 0),
            cik("Süksinilkolin (1,5 mg/kg)", "1.5*kg", "mg", 0),
            cik("Sugammadeks acil geri döndürme (16 mg/kg)", "16*kg", "mg", 0)],
           note="İndüksiyon ajanı dozunu ideal veya yağsız ağırlığa göre, kas gevşeticiyi gerçek ağırlığa göre hesapla [T]. Şokta indüksiyon dozunu azalt ama kas gevşeticiyi azaltma (dolaşım yavaş, etki gecikir)."),
    tb(["İlaç", "Avantaj", "Dikkat"],
       ["Ketamin", "Hemodinamiyi görece korur, bronkodilatör", "Katekolamin deposu tükenmiş hastada hipotansiyon; hipertansiyon, taşikardi"],
       ["Etomidat", "Hemodinamik nötr", "Adrenal baskılanma (klinik önemi tartışmalı), miyoklonus"],
       ["Propofol", "Bronkodilatör, antikonvülzan", "Belirgin hipotansiyon"],
       ["Midazolam", "Yaygın, ucuz", "Yavaş başlangıç, hipotansiyon; RSI için ideal değil"],
       ["Rokuronyum", "Kontrendikasyonu az, sugammadeksle geri döner", "Uzun etki (45-70 dk)"],
       ["Süksinilkolin", "Hızlı ve kısa etki", "Hiperkalemi (yanık > 24 saat, ezilme, denervasyon, nöromüsküler hastalık, uzun immobilizasyon), malign hipertermi, bradikardi (çocuk)"],
       refs=["dasicu18", "rsitrial"])),
  B("sonra", "Entübasyon sonrası", 1,
    li("Fentanil 1-2 µg/kg bolus + infüzyon; propofol veya midazolam infüzyonu (hemodinamiye göre); ketamin infüzyonu alternatif.",
       "ETCO2 dalga formuyla tüp yerini doğrula; akciğer grafisi tüp derinliği için.",
       "Ventilatör: 6-8 mL/kg ideal ağırlık, PEEP 5, plato < 30 cmH2O; metabolik asidozda dakika ventilasyonunu yüksek tut.",
       refs=["dasicu18"])),
  enteresan(
    "Süksinilkolin aslında iki asetilkolin molekülünün birleşmesinden oluşur; bu yüzden reseptörü uyarıp fasikülasyon yaptıktan sonra depolarizasyon bloğu oluşturur."),
  hatirlatma(
    "Ketamin 1-2, şokta 0,5-1 mg/kg.",
    "Etomidat 0,3 mg/kg.",
    "Rokuronyum 1,2, süksinilkolin 1,5 mg/kg.",
    "Sugammadeks 16 mg/kg.",
    "Hemen sedasyon başlat."),
  sinav(
    "Süksinilkolin potasyumu yaklaşık 0,5 mmol/L artırır; denervasyonda ölümcül hiperkalemi yapabilir.",
    "Malign hipertermi tedavisi dantrolen.",
    "Çocukta tekrarlayan süksinilkolin dozunda bradikardi: atropin hazır."),
  pratik(
    "İlaçları dozlarıyla birlikte etiketli enjektörlere çek ve ekipte sesli tekrar et.",
    "Şoktaki hastada entübasyondan önce sıvı veya vazopressör başla; bolus adrenalin veya fenilefrin hazır olsun."),
  vakalar(
    vaka("Kurgu vaka", "80 kg septik hasta, KB 82/50, nabız 125, entübasyon gerekiyor.",
         "İlaçlar?",
         "Önce resüsitasyon (norepinefrin başla). Ketamin 60 mg (0,75 mg/kg) veya etomidat 12-16 mg + rokuronyum 100 mg (1,2 mg/kg gerçek ağırlık). Entübasyon sonrası fentanil ve düşük doz sedasyon.")),
 ],
 [DAS_ICU, RSITRIAL, UTD("Rapid sequence intubation in adults for emergency medicine and critical care", "rapid sequence intubation adults")])

# ---------------------------------------------------------------- Preoksijenasyon
konu("preoksijenasyon-ve-apneik-oksijenasyon", "Preoksijenasyon ve apneik oksijenasyon", CH, "DAS 2018 + PREOXI + PreVent",
 ["Amaç akciğerdeki nitrojeni oksijenle yıkamak (denitrojenasyon) ve güvenli apne süresini uzatmak.",
  "Rezervuarlı maskeyle 3 dakika normal soluma, akışı en yüksek ('flush') açarak; veya 8 derin nefes.",
  "Hipoksemik hastada NIV ile preoksijenasyon peri-entübasyon hipoksemisini azaltır (PREOXI).",
  "Baş yukarı (20-30 derece) veya ters Trendelenburg pozisyonu, özellikle obezde.",
  "Apneik oksijenasyon: nazal kanül 15 L/dk (veya YANO) entübasyon sırasında yerinde bırakılır."],
 [
  B("yontem", "Yöntemler", 3,
    tb(["Yöntem", "Kimde", "Not"],
       ["Rezervuarlı maske + nazal kanül 15 L/dk", "Oksijenlenmesi iyi hasta", "Maskeyi sıkı oturt; flush akış FiO2'yi artırır"],
       ["Ambu-maske + PEEP valfi (5-10 cmH2O), spontan solunumla", "Hipoksemik hasta", "Sıkı maske oturması şart"],
       ["NIV (BiPAP)", "Hipoksemik hasta (PREOXI)", "En etkili; kusma riskinde dikkat"],
       ["YANO 60 L/dk", "Hipoksemi, apneik dönem", "Preoksijenasyonda NIV'den az etkili ama apne sırasında sürdürülebilir"],
       ["Gecikmeli seri entübasyon (DSI)", "Ajite, maskeyi tolere etmeyen hasta", "Ketamin 1 mg/kg ile sakinleştir, sonra preoksijenasyon"],
       refs=["dasicu18", "preoxi"]),
    li("Hedef: SpO2 ≥ %93-95 ve mümkünse ekspirasyon sonu O2 ≥ %85-90.",
       "İndüksiyon ile laringoskopi arasında ambu-maske ventilasyonu (PreVent) ağır hipoksemiyi azalttı, aspirasyonu artırmadı.",
       "SpO2 düşmeye başladığında (%93 altı) denemeyi bırak ve yeniden oksijenle; 'bir deneme daha' tuzağına düşme.",
       refs=["prevent", "dasicu18"])),
  enteresan(
    "Oda havasında soluyan sağlıklı erişkinde apne sonrası SpO2 yaklaşık 1 dakikada düşmeye başlar; iyi preoksijenasyonla bu süre 8 dakikaya kadar uzayabilir. Kritik hastada ise birkaç dakikaya iner."),
  hatirlatma(
    "3 dakika veya 8 derin nefes.",
    "Hipoksemide NIV ile.",
    "Baş yukarı.",
    "Nazal kanül 15 L/dk yerinde kalsın.",
    "Gerekirse ambu-maske ventilasyonu."),
  sinav(
    "Şant fizyolojisinde (ARDS, pnömoni) preoksijenasyon PEEP olmadan yetersiz kalır.",
    "Obezde fonksiyonel rezidüel kapasite azaldığı için desatürasyon çok hızlıdır."),
  pratik(
    "Rezervuarlı maskede rezervuarın dolu ve maske ile yüz arasında boşluk olmadığından emin ol.",
    "Desatürasyon başladığında monitör sesini artır; ekip herkesin duyacağı şekilde SpO2'yi takip etsin."),
  vakalar(
    vaka("Kurgu vaka", "Pnömonili hasta, rezervuarlı maskeyle SpO2 %86, ajite.",
         "Preoksijenasyon stratejisi?",
         "Ketamin 1 mg/kg ile gecikmeli seri entübasyon; NIV (PEEP 5-10, FiO2 1,0) ile 3-5 dakika preoksijenasyon; nazal kanül 15 L/dk; indüksiyon sonrası gerekirse ambu-maske ventilasyonu.")),
 ],
 [DAS_ICU, PREOXI, PREVENT, UTD("Preoxygenation and apneic oxygenation for airway management for anesthesia", "preoxygenation apneic oxygenation")])

# ---------------------------------------------------------------- Video/direkt laringoskopi
konu("video-direkt-laringoskopi", "Video/direkt laringoskopi", CH, "DEVICE çalışması + DAS 2018",
 ["Kritik erişkinde video laringoskop ilk geçiş başarısını direkt laringoskopa göre artırır (DEVICE: yaklaşık %85'e karşı %71).",
  "Macintosh tipi video bıçak hem direkt hem video görüş sağlar; hiperangüle bıçakta önceden şekillendirilmiş stile gerekir.",
  "Buji ilk girişimde kullanıldığında ilk geçiş başarısını artırabilir.",
  "Hiperangüle bıçakta 'gördüm ama tüpü geçiremiyorum' sorunu sıktır.",
  "Kan, kusmuk ve sekresyonda video kamerası kirlenir: aspiratör hazır, direkt görüş becerisini koru."],
 [
  B("teknik", "Teknik ipuçları", 3,
    tb(["Konu", "Öneri"],
       ["Pozisyon", "Kulak tragusu sternum hizasında (koklama pozisyonu); obezde rampa"],
       ["Direkt laringoskopi", "Bıçağı valekulaya yerleştir, kaldır (bilekten çevirme yok); görüşü bimanüel laringeal manipülasyonla iyileştir"],
       ["Hiperangüle video", "Bıçağı orta hattan gir, epiglottu fazla kaldırma (glottisi ekranın üst yarısında tut); tüpü 60-90 derece stileyle ver"],
       ["Buji", "Trakeal halkaların 'tıkırtısı' ve 'durma' hissi doğru yeri gösterir; tüpü 90 derece saat yönünün tersine çevirerek ilerlet"],
       ["Doğrulama", "Sürekli dalga formlu ETCO2 (altın standart); görüş, dinleme ve ultrason destekleyici"],
       refs=["device", "dasicu18"]),
    li("Cormack-Lehane derece 3-4 görüşte buji, harici manipülasyon veya bıçak değişimi.",
       "Her deneme bir değişiklik içermeli (pozisyon, bıçak, uygulayıcı, buji); aynı şeyi tekrarlamak sonucu değiştirmez.",
       "Üç denemeden sonra (deneyimli uygulayıcıyla dördüncü) plan B'ye geç.",
       refs=["das15"])),
  enteresan(
    "Dalga formlu kapnografi olmadan yapılan entübasyonlarda özofageal entübasyonun fark edilmemesi önlenebilir ölümlerin başlıca nedenlerinden biridir: 'Dalga formu yoksa tüp yanlış yerdedir' (No trace = wrong place)."),
  hatirlatma(
    "Video laringoskop ilk tercih.",
    "Hiperangüle bıçakta stile.",
    "Her deneme bir değişiklik.",
    "ETCO2 dalga formu şart."),
  sinav(
    "Cormack-Lehane: 1 tam glottis, 2 arka kısım, 3 yalnız epiglot, 4 epiglot da görülmüyor.",
    "Arrest sırasında ETCO2 düşük olabilir ama dalga formu yine de görülür."),
  pratik(
    "Entübasyondan önce aspiratörü çalıştırıp yastığın altına koy; kanlı havayolunda büyük çaplı aspirasyon ucu kullan.",
    "Video ekranını ekip de görebilsin; asistan harici manipülasyonu ekrana bakarak yapar."),
  vakalar(
    vaka("Kurgu vaka", "Hiperangüle video laringoskopla glottis görülüyor ama tüp aritenoidlere takılıyor.",
         "Ne yaparsın?",
         "Bıçağı biraz geri çekip glottisi ekranın üst-orta kısmına al, stileyi biraz geri çekerek tüpü ilerlet veya tüpü saat yönünde çevir; olmazsa buji ile dene.")),
 ],
 [DEVICE, DAS_ICU, DAS, UTD("Direct laryngoscopy and endotracheal intubation in adults", "laryngoscopy intubation adults")])

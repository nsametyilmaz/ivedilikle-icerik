from yazim import *
from kaynakca import UTD
from kaynakca_ped import *
from kaynakca_obs import ERC_NLS

CH = "pediatri"

# ---------------------------------------------------------------- BLS/ALS
konu("pediatrik-bls-als", "Pediatrik BLS/ALS", CH, "ERC 2025 Pediatrik Yaşam Desteği",
 ["Çocukta arrest çoğunlukla hipoksik veya dolaşım yetmezliği kökenlidir; solunum ve dolaşımı erken tanı ve destek en önemli adımdır.",
  "BLS: 5 kurtarıcı solukla başla, sonra 15:2 (tek kurtarıcı sağlık çalışanı da 15:2 kullanabilir); bası derinliği göğsün 1/3'ü (bebekte ≈ 4 cm, çocukta ≈ 5 cm), hız 100-120/dk.",
  "Adrenalin 10 µg/kg IV/IO (en çok 1 mg), 3-5 dakikada bir; şok edilemeyen ritimde en kısa sürede.",
  "Şok edilebilen ritim: 4 J/kg; 3. ve 5. şoktan sonra amiodaron 5 mg/kg (en çok 300 mg).",
  "Geri döndürülebilir nedenler (4H-4T); çocukta hipoksi ve hipovolemi en sık."],
 [
  B("doz", "Arrest dozları", 3,
    formul("pals", "Pediatrik arrest dozları",
           [gir("kg", "Ağırlık", "kg", 20, 3, 80, 1)],
           [cik("Adrenalin (10 µg/kg, en çok 1 mg)", "min(0.01*kg, 1)", "mg", 2),
            cik("Adrenalin 0,1 mg/mL hacmi", "min(0.01*kg, 1)*10", "mL", 1),
            cik("Defibrilasyon 4 J/kg", "4*kg", "J", 0),
            cik("Amiodaron 5 mg/kg (en çok 300 mg)", "min(5*kg, 300)", "mg", 0),
            cik("SF bolusu 10 mL/kg", "10*kg", "mL", 0),
            cik("%10 dekstroz 2 mL/kg", "2*kg", "mL", 0)],
           note="Adrenalin 1 mg/mL ampul 9 mL SF ile 10 mL'ye sulandırılırsa 0,1 mg/mL olur. Defibrilasyonda üst sınır erişkin dozudur [T]."),
    tb(["Yaş", "Bası tekniği", "Derinlik"],
       ["Bebek (< 1 yaş)", "İki başparmak sarma tekniği (iki kişi) veya iki parmak", "≈ 4 cm"],
       ["Çocuk", "Tek veya iki el", "≈ 5 cm"],
       ["Ergen", "İki el", "5-6 cm"],
       refs=["erc25pls"])),
  B("periarrest", "Arrest öncesi", 2,
    li("Bradikardi < 60/dk + kötü perfüzyon: önce oksijenasyon ve ventilasyon, düzelmezse bası ve adrenalin.",
       "SVT: stabilde vagal manevra, adenozin 0,1 mg/kg hızlı bolus (en çok 6 mg), ikinci doz 0,2 mg/kg (en çok 12 mg); instabilde senkronize kardiyoversiyon 1 J/kg, sonra 2 J/kg.",
       "Şokta sıvı bolusu 10 mL/kg, her bolustan sonra yeniden değerlendir.",
       refs=["erc25pls"])),
  enteresan(
    "Çocuklarda hastane dışı arrestlerin çoğu evde ve uyku sırasında görülür; bebeklerde ani beklenmedik ölüm en sık nedendir. Hastane içinde ise arrestlerin çoğundan önce saatler süren solunum veya dolaşım bozulması vardır."),
  hatirlatma(
    "5 kurtarıcı soluk, 15:2.",
    "Adrenalin 10 µg/kg.",
    "4 J/kg.",
    "Amiodaron 5 mg/kg."),
  sinav(
    "Çocukta en sık arrest ritmi asistoli veya nabızsız elektriksel aktivitedir.",
    "Bebekte nabız brakiyal, çocukta karotis veya femoral arterden alınır."),
  pratik(
    "Arrest geldiğinde ilk iş kiloyu tahmin et ve dozları bir kâğıda veya tahtaya yaz; bant veya bu hesaplayıcıyı kullan.",
    "İO yolu bebekte ve çocukta 60 saniye içinde damar yolu açılamazsa hemen tercih edilir."),
  vakalar(
    vaka("Kurgu vaka", "4 yaşında, tahmini 16 kg çocuk havuzdan çıkarılmış; nabız yok, monitörde asistoli.",
         "Dozlar?",
         "5 kurtarıcı soluk, 15:2 CPR, İO yol, adrenalin 0,16 mg (0,1 mg/mL'den 1,6 mL) 3-5 dakikada bir; hipoksi ve hipotermi düzeltilir.")),
 ],
 [ERC_PLS, UTD("Pediatric advanced life support (PALS)", "pediatric cardiac arrest")])

# ---------------------------------------------------------------- Neonatal resüsitasyon
konu("neonatal-resusitasyon", "Neonatal resüsitasyon", CH, "ERC 2025 Yenidoğan Yaşam Desteği",
 ["Yenidoğanların çoğu yalnız kurulanma, ısıtma ve uyarılmayla solumaya başlar; az bir kısmı ventilasyon, çok azı göğüs basısı gerektirir.",
  "İyi durumdaki bebekte kordon klempini en az 60 saniye geciktir.",
  "Solumuyorsa: hava yolunu aç, 5 şişirme solunumu (2-3 sn, term bebekte 30 cmH₂O), sonra 30/dk ventilasyon. Göğüs kalkmıyorsa önce maskeyi ve pozisyonu düzelt.",
  "Etkin ventilasyona rağmen 30 saniye sonra kalp hızı < 60/dk ise 3:1 göğüs basısı ve %100 oksijen.",
  "Adrenalin IV/UVK 20 µg/kg (10-30 µg/kg); sıvı 10 mL/kg; glukoz."],
 [
  B("spo2", "Hedefler ve oksijen", 3,
    tb(["Zaman", "Kabul edilebilir preduktal SpO₂ (sağ el)"],
       ["2 dk", "%65"],
       ["5 dk", "%85"],
       ["10 dk", "%90"],
       refs=["erc25nls"]),
    tb(["Gebelik haftası", "Başlangıç O₂"],
       ["≥ 32 hafta", "%21 (oda havası)"],
       ["28-31 hafta", "%21-30"],
       ["< 28 hafta", "%30"],
       refs=["erc25nls"]),
    li("Kalp hızını göğüs dinleme veya EKG ile değerlendir; EKG nabız oksimetreden daha hızlı ve doğrudur.",
       "Mekonyumlu ve canlı olmayan bebekte rutin trakeal aspirasyon önerilmez; havayolu tıkanıklığı varsa aspirasyon.",
       "Prematürede (< 32 hafta) kurulamadan plastik torba veya sargı, ısıtıcı; ısıyı 36,5-37,5 °C tut.",
       refs=["erc25nls"])),
  enteresan(
    "Yenidoğan resüsitasyonunda en sık yapılan hata etkisiz ventilasyondur: göğüs kalkmadan göğüs basısına geçmek yararsızdır. Kılavuzun neredeyse tamamı 'önce akciğerleri havalandır' fikrine dayanır."),
  hatirlatma(
    "Kurula, ısıt, uyar.",
    "5 şişirme solunumu.",
    "KH < 60: 3:1 bası.",
    "Adrenalin 20 µg/kg."),
  sinav(
    "Yenidoğanda bası-ventilasyon oranı 3:1'dir (dakikada 90 bası, 30 soluk).",
    "Göbek ven kateteri yenidoğanda en hızlı damar yoludur."),
  pratik(
    "Doğum öncesi ekibi ve malzemeyi kontrol et: ısıtıcı, havlu, uygun boy maske, aspiratör, nabız oksimetre.",
    "Acilde doğumda bebek iyi görünse bile ısı kaybını önle; hipotermi yenidoğan için ciddi risktir."),
  vakalar(
    vaka("Kurgu vaka", "Acilde doğan term bebek, kurulanıp uyarılmasına rağmen solumuyor, kalp hızı 80/dk.",
         "Yaklaşım?",
         "Havayolunu aç, 5 şişirme solunumu (oda havası), göğüs kalkışını kontrol et, 30/dk ventilasyon; 30 sn sonra kalp hızını değerlendir; < 60 ise 3:1 bası ve %100 O₂.")),
 ],
 [ERC_NLS, UTD("Neonatal resuscitation in the delivery room", "neonatal resuscitation")])

# ---------------------------------------------------------------- Ateşli bebek
konu("atesli-cocuk-ve-atesli-bebek-0-90-gun", "Ateşli çocuk ve ateşli bebek (0-90 gün)", CH, "AAP 2021 + PECARN 2019 + NICE NG143",
 ["Ateş: rektal ≥ 38 °C. 90 günden küçük bebekte ciddi bakteriyel enfeksiyon (idrar yolu enfeksiyonu en sık, bakteriyemi, menenjit) riski yüksektir.",
  "Toksik görünümlü her bebek: tam sepsis tetkiki (idrar, kan, BOS), hemen antibiyotik ve yatış.",
  "İyi görünümlü 8-60 günlük bebekte AAP 2021 yaşa göre basamaklı yaklaşım önerir.",
  "Antibiyotik: ≤ 28 gün ampisilin + seftazidim (veya gentamisin); > 28 gün seftriakson (menenjit dozu 100 mg/kg/gün). HSV riski varsa asiklovir.",
  "3 ay-3 yaş aşılı çocukta en sık ciddi bakteriyel enfeksiyon idrar yolu enfeksiyonudur."],
 [
  B("aap", "İyi görünümlü 8-60 günlük bebek (AAP 2021)", 3,
    tb(["Yaş", "Tetkik", "Karar"],
       ["8-21 gün", "İdrar, kan kültürü, BOS", "Yatış + parenteral antibiyotik"],
       ["22-28 gün", "İdrar, kan kültürü, inflamatuvar belirteçler (İB)", "İB anormalse BOS ve yatış; normal ve idrar normalse BOS yapılabilir veya yapılmayabilir, yakın izlem [T]"],
       ["29-60 gün", "İdrar, kan kültürü, İB", "İB normal + idrar normal: evden izlem (24-36 saatte kontrol); idrar pozitif: oral antibiyotik; İB anormal: BOS düşün"],
       refs=["aapfebinf21"]),
    li("Anormal İB (AAP): prokalsitonin > 0,5 ng/mL, CRP > 2 mg/dL, mutlak nötrofil > 4000-5200/mm³ veya ateş > 38,5 °C [T].",
       "PECARN kuralı (≤ 60 gün): idrar negatif + nötrofil ≤ 4090/mm³ + prokalsitonin ≤ 1,71 ng/mL: düşük risk.",
       "Bronşiyolit veya grip gibi viral enfeksiyonda idrar yolu enfeksiyonu riski azalır ama sıfır değildir.",
       refs=["aapfebinf21", "pecarnfi"])),
  B("trafik", "Daha büyük çocuk (NICE trafik ışığı)", 2,
    tb(["Kırmızı (yüksek risk)", "Sarı (orta)"],
       ["Soluk, alacalı veya siyanotik görünüm", "Solukluk (ebeveyn ifadesiyle)"],
       ["Uyandırılamıyor, zayıf veya tiz ağlama", "Uyanması zor, aktivite azalmış"],
       ["İnleme, solunum sayısı > 60, belirgin çekilme", "Burun kanadı solunumu, SpO₂ ≤ %95, raller"],
       ["Deri turgoru azalmış", "Kapiller dolum ≥ 3 sn, idrar azalmış, mukoza kuru"],
       ["3 ay altında ≥ 38 °C; solmayan döküntü, ense sertliği, status, fokal bulgu", "3-6 ay ≥ 39 °C, ≥ 5 gün ateş, eklem veya ekstremitede şişlik"],
       refs=["niceng143"])),
  enteresan(
    "Rutin konjuge pnömokok ve Hib aşıları, aşılı çocuklarda gizli bakteriyemiyi %1'in altına düşürdü; bu yüzden 3 aydan büyük, iyi görünümlü, aşıları tam çocukta kan sayımı ve kültür rutin olarak gerekmez."),
  hatirlatma(
    "0-21 gün: tam tetkik + yatış.",
    "İdrar her bebekte.",
    "≤ 28 gün: ampisilin.",
    "Toksik görünüm: yaşa bakma."),
  sinav(
    "Yenidoğanda en sık etkenler: GBS, E. coli, Listeria (ampisilin bu yüzden).",
    "Yenidoğanda seftriakson hiperbilirubinemi ve kalsiyumlu sıvılarla çökme nedeniyle tercih edilmez."),
  pratik(
    "İdrar örneğini kateterle al; torba idrarı kültür için güvenilmez.",
    "Ebeveynin 'bu bebek normal değil' cümlesini ciddiye al."),
  vakalar(
    vaka("Kurgu vaka", "35 günlük bebek, 38,4 °C ateş, iyi görünümlü, aşıları yaşına uygun; idrar tahlili normal, prokalsitonin 0,2, CRP 0,5 mg/dL, nötrofil 3200.",
         "Yaklaşım?",
         "29-60 gün, İB normal, idrar normal: kan kültürü alındıktan sonra BOS gerekmez; antibiyotiksiz evde izlem ve 24-36 saatte kontrol (aile güvenilir ve ulaşım uygunsa).")),
 ],
 [AAP_ATES, PECARN_ATES, NICE_ATES, UTD("The febrile infant (29 to 90 days of age): Management", "febrile infant")])

# ---------------------------------------------------------------- Bronşiyolit
konu("bronsiyolit", "Bronşiyolit", CH, "AAP 2014 + NICE NG9",
 ["2 yaş altında (en sık 2-6 ay) viral alt solunum yolu enfeksiyonu; en sık RSV. Burun akıntısı, öksürük, sonra hışıltı, raller, çekilme.",
  "Tanı kliniktir; rutin akciğer grafisi, kan tetkiki ve viral test gerekmez.",
  "Tedavi destekleyicidir: burun aspirasyonu, beslenme ve sıvı desteği, gerekirse oksijen (SpO₂ < %90-92).",
  "Salbutamol, adrenalin, steroid, antibiyotik ve göğüs fizyoterapisi rutin önerilmez.",
  "Ağır vakada yüksek akımlı nazal kanül (HFNC) veya CPAP; apne özellikle prematüre ve < 2 aylık bebekte."],
 [
  B("yatis", "Yatış ve risk", 3,
    tb(["Yatış düşündüren", "Ciddi hastalık riski"],
       ["SpO₂ sürekli < %90-92", "Prematürite (< 35 hafta)"],
       ["Solunum sayısı > 60-70/dk, belirgin çekilme, inleme", "< 3 aylık"],
       ["Beslenmenin < %50-75'e düşmesi, dehidratasyon", "Hemodinamik anlamlı konjenital kalp hastalığı"],
       ["Apne", "Kronik akciğer hastalığı, immün yetmezlik, nöromüsküler hastalık"],
       refs=["aapbronch14", "niceng9"]),
    li("Beslenemeyen bebekte nazogastrik veya IV sıvı (izotonik).",
       "Hipertonik salin yalnız yatan hastada ve yatış süresini kısaltmak için düşünülebilir [T].",
       "Hastalık 3-5. günde en ağır olur; öksürük 3-4 hafta sürebilir.",
       refs=["aapbronch14"])),
  enteresan(
    "Yeni uzun etkili monoklonal antikor nirsevimab ve gebelikte uygulanan RSV aşısı, uygulandıkları ülkelerde bebeklerde RSV'ye bağlı yatışları belirgin azalttı."),
  hatirlatma(
    "Klinik tanı.",
    "Destek tedavisi.",
    "Bronkodilatör ve steroid rutin değil.",
    "Apneye dikkat."),
  sinav(
    "En sık etken RSV.",
    "Bronşiyolitte rutin akciğer grafisi gereksiz antibiyotik kullanımını artırır."),
  pratik(
    "Muayeneden önce burnu aspire et; çekilme ve SpO₂ çoğu zaman belirgin düzelir.",
    "Aileye 3-5. günde kötüleşebileceğini ve dönüş belirtilerini (beslenememe, apne, çekilme) anlat."),
  vakalar(
    vaka("Kurgu vaka", "3 aylık bebek, 3 gündür burun akıntısı ve öksürük; solunum sayısı 64, subkostal çekilme, SpO₂ %89, beslenmesi yarıya inmiş.",
         "Yaklaşım?",
         "Orta-ağır bronşiyolit: burun aspirasyonu, O₂ (gerekirse HFNC), NG veya IV sıvı, yatış ve apne izlemi; salbutamol ve steroid rutin değil.")),
 ],
 [AAP_BRONS, NICE_BRONS, UTD("Bronchiolitis in infants and children: Treatment, outcome, and prevention", "bronchiolitis treatment")])

# ---------------------------------------------------------------- Krup
konu("krup", "Krup", CH, "Cochrane 2018 + Westley skoru",
 ["6 ay-3 yaşta, çoğunlukla parainfluenza; havlar tarzda öksürük, inspiratuvar stridor, ses kısıklığı, gece kötüleşme.",
  "Her şiddette tek doz deksametazon 0,15-0,6 mg/kg oral (hafifte 0,15 mg/kg yeterli).",
  "Orta-ağır krupta nebulize adrenalin (1:1000, 0,5 mL/kg, en çok 5 mL); etkisi 1-2 saat, sonrasında en az 2-3 saat gözlem.",
  "Çocuğu sakin tut, ebeveynin kucağında muayene et; gereksiz boğaz muayenesi ve girişimden kaçın.",
  "Ayırıcı tanı: bakteriyel trakeit (toksik görünüm, adrenaline yanıtsız), epiglottit (salya, tripod pozisyonu), yabancı cisim, retrofaringeal apse."],
 [
  B("skor", "Westley skoru", 3,
    formul("westley", "Westley krup skoru",
           [gir("bilinc", "Bilinç (0 normal, 5 dezoryante)", "", 0, 0, 5, 5),
            gir("siyanoz", "Siyanoz (0 yok, 4 ajitasyonla, 5 istirahatte)", "", 0, 0, 5, 1),
            gir("stridor", "Stridor (0 yok, 1 ajitasyonla, 2 istirahatte)", "", 1, 0, 2, 1),
            gir("hava", "Hava girişi (0 normal, 1 azalmış, 2 belirgin azalmış)", "", 0, 0, 2, 1),
            gir("cekilme", "Çekilme (0 yok, 1 hafif, 2 orta, 3 ağır)", "", 1, 0, 3, 1)],
           [cik("Westley", "bilinc + siyanoz + stridor + hava + cekilme", "puan", 0)],
           note="≤ 2 hafif: deksametazon, taburcu. 3-5 orta: deksametazon + gerekirse nebulize adrenalin, gözlem. 6-11 ağır: adrenalin + deksametazon, yatış. ≥ 12: solunum yetmezliği yakın."),
    tb(["İlaç", "Doz"],
       ["Deksametazon", "0,15-0,6 mg/kg oral (en çok 10-16 mg) [T]; kusuyorsa IM/IV"],
       ["Prednizolon (alternatif)", "1-2 mg/kg"],
       ["Budesonid nebül", "2 mg (kusan çocukta)"],
       ["Adrenalin nebül (1:1000)", "0,5 mL/kg (en çok 5 mL)"],
       refs=["krupcoch", "westley"])),
  enteresan(
    "Krup için uzun yıllar 'buhar' ve nemli hava önerildi; randomize çalışmalar nemlendirilmiş havanın etkisiz olduğunu gösterdi. Gece soğuk havaya çıkınca düzelme ise krupun doğal dalgalanmasıyla açıklanabilir."),
  hatirlatma(
    "Her krupa deksametazon.",
    "Orta-ağır: adrenalin nebül.",
    "Adrenalin sonrası 2-3 saat gözlem.",
    "Çocuğu ağlatma."),
  sinav(
    "Boyun AP grafisinde 'çan kulesi' (steeple) işareti.",
    "Epiglottitte 'başparmak' işareti (lateral grafi).",
    "Bakteriyel trakeit en sık S. aureus ile."),
  pratik(
    "Oral deksametazonu tablet ezilerek veya IV formu oral verilerek kolayca uygulayabilirsin.",
    "Taburcu ederken istirahatte stridor olmadığından emin ol."),
  vakalar(
    vaka("Kurgu vaka", "2 yaşında, gece başlayan havlar öksürük ve istirahatte stridor; hafif çekilme, hava girişi normal, siyanoz yok, bilinç normal.",
         "Skor ve tedavi?",
         "Westley 3 (stridor 2 + çekilme 1): orta krup. Deksametazon 0,6 mg/kg oral, nebulize adrenalin 0,5 mL/kg, 2-3 saat gözlem; istirahatte stridor kalmazsa taburcu.")),
 ],
 [KRUP_COCH, WESTLEY, UTD("Croup: Clinical features, evaluation, and diagnosis", "croup management")])

from yazim import *
from kaynakca import UTD, AHA_BLS, ERC_EXEC
from kaynakca_havayolu import *

CH = "havayolu"

# ---------------------------------------------------------------- Uyanık entübasyon
konu("uyanik-entubasyon", "Uyanık entübasyon", CH, "DAS 2020 uyanık trakeal entübasyon kılavuzu",
 ["Öngörülen zor havayolunda (özellikle zor maske ve zor cerrahi havayolu birlikteyse) spontan solunumu koruyarak entübasyon.",
  "DAS 'sTOP' yaklaşımı: sedasyon (isteğe bağlı, hafif), topikalizasyon, oksijenasyon, işlem (performance).",
  "Topikal lidokain en çok 9 mg/kg (yağsız ağırlık).",
  "Fleksibl bronkoskop veya video laringoskopla yapılabilir.",
  "Acilde kullanım sınırlı: işbirliği yapamayan, hızla kötüleşen veya kanayan havayolunda uygun olmayabilir."],
 [
  B("teknik", "sTOP", 4,
    tb(["Adım", "Uygulama"],
       ["Sedasyon (isteğe bağlı)", "Düşük doz remifentanil veya deksmedetomidin; ketamin 0,25-0,5 mg/kg [T]; hasta uyanık ve konuşabilir kalmalı"],
       ["Topikalizasyon", "Lidokain %4 nebül veya atomizer ile dil kökü, farenks, larinks; nazal yolda vazokonstriktör; toplam ≤ 9 mg/kg"],
       ["Oksijenasyon", "YANO 30-70 L/dk veya nazal kanül"],
       ["İşlem", "Fleksibl bronkoskop veya video laringoskop; tüp kayarak ilerletilir, kapnografiyle doğrulanır, sonra indüksiyon"],
       refs=["dasati20"]),
    li("Antisialog (glikopirolat 0,2 mg IV) sekresyonu azaltıp topikal anestezinin etkisini artırır.",
       "Topikalizasyon yeterliliğini dil kökü ve orofarinkse ilerletilen aspiratör veya laringoskop bıçağına tolerans ile test et.",
       "En çok 3 deneme; başarısızlıkta planı değiştir (cerrahi havayolu dahil).",
       refs=["dasati20"])),
  enteresan(
    "Uyanık entübasyonun başarı oranı DAS verilerinde %98'in üzerindedir; asıl risk aşırı sedasyonla hastanın spontan solunumunu ve havayolu tonusunu kaybetmesidir."),
  hatirlatma(
    "sTOP.",
    "Lidokain ≤ 9 mg/kg.",
    "Hafif sedasyon, hasta konuşabilsin.",
    "Tüp yerinde doğrulandıktan sonra indüksiyon."),
  sinav(
    "Lidokain toksisitesi: perioral uyuşukluk, kulak çınlaması, nöbet, aritmi; tedavi lipid emülsiyonu.",
    "Anjiyoödem, boyun kitlesi, yanık havayolu uyanık entübasyon düşündürür."),
  pratik(
    "Hastaya her adımı anlat; işbirliği başarıyı belirler.",
    "Cerrahi havayolu kitini ve krikotiroid membran işaretini uyanık entübasyon sırasında da hazır tut."),
  vakalar(
    vaka("Kurgu vaka", "Boyunda büyük apse, trismus, stridor yok, SpO2 %95, hasta işbirliği yapabiliyor.",
         "Havayolu stratejisi?",
         "Ameliyathane veya hazırlıklı ortamda uyanık fleksibl bronkoskopik entübasyon (topikal lidokain, hafif sedasyon, YANO); KBB ekibi cerrahi havayolu için hazır.")),
 ],
 [DAS_ATI, UTD("Flexible scope intubation for anesthesia", "awake tracheal intubation")])

# ---------------------------------------------------------------- Fizyolojik zor havayolu
konu("fizyolojik-zor-havayolu", "Fizyolojik zor havayolu", CH, "Mosier 2015 + DAS 2018",
 ["Anatomik zorluk olmasa da entübasyon sırasında kardiyak arrest riski taşıyan hasta: hipoksemi, hipotansiyon, ağır metabolik asidoz, sağ ventrikül yetmezliği.",
  "Önce resüsite et, sonra entübe et: oksijenasyon, sıvı veya vazopressör, asidozda ventilasyon planı.",
  "Şok indeksi > 0,9 veya hipotansiyonda entübasyon öncesi vazopressör (norepinefrin infüzyonu, puşe adrenalin) hazır.",
  "Ağır metabolik asidozda apne süresini kısa tut ve hastanın kendi dakika ventilasyonunu ventilatörde eşleştir.",
  "Sağ ventrikül yetmezliğinde (masif PE, pulmoner hipertansiyon) entübasyon ve pozitif basınç kollapsa yol açabilir; mümkünse kaçın."],
 [
  B("tablo", "Fizyolojik zorluklar ve önlemler", 4,
    tb(["Sorun", "Risk", "Önlem"],
       ["Hipoksemi", "Hızlı desatürasyon, bradikardi, arrest", "NIV ile preoksijenasyon, apneik oksijenasyon, PEEP, baş yukarı, ambu-maske ventilasyonu"],
       ["Hipotansiyon/şok", "İndüksiyon ve pozitif basınçla kollaps", "Sıvı, vazopressör, ketamin/etomidat düşük doz, kas gevşetici tam doz"],
       ["Ağır metabolik asidoz", "Apne sırasında pH hızla düşer, arrest", "Kısa apne, entübasyondan hemen sonra yüksek dakika ventilasyonu (SS 25-30), ETCO2'yi entübasyon öncesine yakın tut; mümkünse NIV veya entübasyondan kaçın"],
       ["Sağ ventrikül yetmezliği", "Pozitif basınç ve hipotansiyonla RV kollapsı", "Norepinefrin (± vazopressin), düşük doz indüksiyon, düşük PEEP ve tidal volüm, hiperkapni ve hipoksiden kaçın"],
       ["Nörolojik (KİBAS)", "Hipotansiyon ve hipoksi ikincil hasarı artırır", "MAP koru, normokapni (PaCO2 35-40), ETCO2 izle"],
       refs=["mosier15", "dasicu18"]),
    li("Puşe adrenalin: 10 µg/mL çözelti, 0,5-2 mL (5-20 µg) IV [T].",
       "Entübasyon kontrol listesi kullanmak hazırlık eksiklerini ve komplikasyonları azaltır.",
       refs=["dasicu18"])),
  enteresan(
    "Kritik hastada acil entübasyonların yaklaşık %45'inde ağır hipotansiyon, hipoksemi veya arrest gibi büyük bir peri-entübasyon olayı yaşandığı çok merkezli INTUBE çalışmasında gösterildi."),
  hatirlatma(
    "Önce resüsite et.",
    "Vazopressör hazır.",
    "Asidozda apneyi kısalt, ventilasyonu yüksek tut.",
    "RV yetmezliğinde entübasyondan kaçın."),
  sinav(
    "HOp killers: Hipotansiyon, Oksijenasyon, pH.",
    "Salisilat zehirlenmesinde entübasyon sonrası hipoventilasyon ani kötüleşme ve ölüm yapabilir."),
  pratik(
    "Entübasyon öncesi ekipten birini yalnızca hemodinamiyi izlemek ve vazopressör vermekle görevlendir.",
    "DKA veya salisilat zehirlenmesinde entübasyon gerekiyorsa ventilatörü önceden yüksek dakika ventilasyonuna ayarla."),
  vakalar(
    vaka("Kurgu vaka", "Ağır DKA (pH 6,95, PCO2 14), bilinç bulanık, kusuyor; havayolu koruması tartışılıyor.",
         "Risk ve plan?",
         "Ağır metabolik asidoz: entübasyon sonrası arrest riski yüksek. Mümkünse havayolunu koruyarak (yan pozisyon, NG) tedaviye devam et; entübasyon şartsa kısa apne, ketamin + rokuronyum, hemen SS 28-30 ve yüksek tidal volümle (8 mL/kg) ETCO2'yi düşük tut, kan gazıyla izle.")),
 ],
 [MOSIER, DAS_ICU, UTD("Induction agents for rapid sequence intubation in adults for emergency medicine and critical care", "physiologically difficult airway")])

# ---------------------------------------------------------------- Yabancı cisim aspirasyonu
konu("yabanci-cisim-aspirasyonu", "Yabancı cisim aspirasyonu", CH, "AHA 2025 + ERC 2025 + derlemeler",
 ["Bilinci açık, öksürebilen hastayı öksürmeye teşvik et; müdahale etme.",
  "Etkisiz öksürük (konuşamıyor, ses çıkaramıyor): erişkin ve 1 yaş üstü çocukta 5 sırta vuruş + 5 karın baskısı (Heimlich), dönüşümlü.",
  "Bebekte (< 1 yaş): 5 sırta vuruş + 5 göğüs baskısı; karın baskısı yapılmaz.",
  "Bilinç kaybolursa KPR başla; her havayolu açılışında ağza bak, görünen cismi çıkar (kör parmak süpürmesi yok).",
  "Acilde: laringoskop ve Magill forsepsi; çocukta alt havayolu cisminde rijit bronkoskopi."],
 [
  B("yonetim", "Yönetim", 3,
    akis("Tıkanmış havayolu (boğulma)",
         bas("Ani nefes darlığı, öksürük, boğazını tutma"),
         karar("Öksürük etkili mi?", "Öksürmeye teşvik et, izle", "Bilinç açık mı?"),
         karar("Bilinç açık?", "5 sırta vuruş, 5 karın baskısı (bebekte göğüs baskısı); tekrarla", "112, KPR başla; havayolunu açtıkça ağıza bak"),
         son("Acilde: laringoskop + Magill forsepsi; çıkarılamıyorsa entübasyonla cismi sağ ana bronşa it veya krikotirotomi"),
         refs=["aha25bls", "erc25exec"]),
    li("Alt havayolu cismi (çoğunlukla 1-3 yaş, fıstık, fındık): ani öksürük nöbeti öyküsü, tek taraflı wheezing veya azalmış solunum sesi.",
       "Grafi: radyoopak cisim; ekspiryum veya lateral dekübit grafide tek taraflı hava hapsi. Normal grafi aspirasyonu dışlamaz.",
       "Şüphe yüksekse grafi normal olsa da bronkoskopi.",
       "Karın baskısı sonrası hasta iç organ yaralanması açısından değerlendirilmeli.",
       refs=["aha25bls"])),
  enteresan(
    "Japonya'da yılbaşında mochi (yapışkan pirinç keki) nedeniyle boğulma vakaları o kadar sıktır ki her yıl kamu uyarıları yapılır; Türkiye'de çocukta en sık neden kuruyemişlerdir."),
  hatirlatma(
    "Öksürebiliyorsa müdahale yok.",
    "5 sırt + 5 karın (bebekte göğüs).",
    "Bilinç kaybı = KPR.",
    "Kör parmak süpürmesi yok."),
  sinav(
    "Çocukta aspirasyonlarda cisim sıklıkla sağ ana bronştadır (daha dik ve geniş); küçük çocukta iki taraf neredeyse eşit.",
    "Ekspiryum grafisinde etkilenen tarafta hava hapsi ve mediasten karşı tarafa kayar."),
  pratik(
    "Tek taraflı wheezing ile gelen ve astım öyküsü olmayan küçük çocukta yabancı cisim aspirasyonunu sor.",
    "Gebe ve obez hastada karın yerine göğüs baskısı uygula."),
  vakalar(
    vaka("Kurgu vaka", "2 yaşında çocuk, fındık yerken ani öksürük nöbeti; şimdi sakin, sağda solunum sesi azalmış. İnspiryum grafisi normal.",
         "Yaklaşım?",
         "Alt havayolu yabancı cismi şüphesi: ekspiryum veya lateral dekübit grafi (hava hapsi), normal olsa da öykü güçlü olduğu için çocuk göğüs cerrahisi ile rijit bronkoskopi.")),
 ],
 [AHA_BLS, ERC_EXEC, UTD("Airway foreign bodies in children", "airway foreign body children")])

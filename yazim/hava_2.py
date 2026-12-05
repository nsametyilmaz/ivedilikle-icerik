from yazim import *
from kaynakca import UTD, AHA_BLS
from kaynakca_solunum import DAS, ERS_NIV, ERS_HFNC, BTS_O2, ROX
from kaynakca_havayolu import *

CH = "havayolu"

# ---------------------------------------------------------------- Supraglottik cihazlar
konu("supraglottik-cihazlar", "Supraglottik cihazlar", CH, "DAS 2015 (Plan B)",
 ["Entübasyon başarısız olduğunda oksijenasyonu sürdürmek için kurtarıcı cihaz (Plan B); kardiyak arrestte de kullanılabilir.",
  "İkinci nesil cihazları (i-gel, LMA Supreme, ProSeal) tercih et: gastrik drenaj kanalı ve daha iyi sızdırmazlık.",
  "Boyut çoğunlukla ağırlığa göre (i-gel) veya cinsiyete göre (erişkin kadın 3-4, erkek 4-5).",
  "Supraglottik cihaz aspirasyona karşı tam koruma sağlamaz.",
  "Yerleştirdikten sonra yeterli ventilasyon varsa dur ve düşün: uyandır, cihazdan entübe et veya cerrahi havayolu."],
 [
  B("boyut", "Boyut ve yerleştirme", 3,
    tb(["i-gel boyutu", "Ağırlık"],
       ["1", "2-5 kg"], ["1,5", "5-12 kg"], ["2", "10-25 kg"], ["2,5", "25-35 kg"],
       ["3", "30-60 kg"], ["4", "50-90 kg"], ["5", "> 90 kg"],
       refs=["das15"]),
    li("Kafayı koklama pozisyonuna getir, cihazı damak boyunca kaydırarak dirençle karşılaşana kadar ilerlet.",
       "Kaflı cihazlarda kaf basıncı < 60 cmH2O.",
       "Doğru yer: kapnografide dalga formu, göğüs hareketi, sızıntının az olması; gastrik kanaldan sonda geçebilmesi.",
       "En çok 3 deneme; boyut değiştir veya cihaz tipini değiştir.",
       "Cihaz üzerinden fiberoptik rehberli entübasyon (Aintree kateteri) yapılabilir.",
       refs=["das15"])),
  enteresan(
    "Hastane dışı kardiyak arrestte supraglottik cihaz (i-gel) ile entübasyonun karşılaştırıldığı AIRWAYS-2 çalışmasında fonksiyonel sonuç açısından fark bulunmadı; arrestte iyi uygulanan basit havayolu çoğu zaman yeterlidir."),
  hatirlatma(
    "Plan B = SGA.",
    "İkinci nesil tercih.",
    "En çok 3 deneme.",
    "Oksijenlenince dur ve düşün."),
  sinav(
    "Supraglottik cihaz kesin havayolu değildir.",
    "Ağız açıklığı < 2 cm supraglottik cihaz yerleştirmeyi zorlaştırır (RODS)."),
  pratik(
    "Her entübasyonda uygun boyutta i-gel'i açılmış ve kayganlaştırılmış halde hazır tut.",
    "Ventilasyon sırasında yüksek basınç gerekiyorsa sızıntı ve mide distansiyonuna dikkat et; gastrik kanaldan sonda yerleştir."),
  vakalar(
    vaka("Kurgu vaka", "İki başarısız entübasyon denemesi, SpO2 %85'e düşüyor. 75 kg kadın.",
         "Sonraki adım?",
         "Plan B: i-gel boyut 4 yerleştir, kapnografiyle doğrula, oksijenle. Oksijenasyon sağlanınca dur ve düşün: hastayı uyandırma, cihaz üzerinden fiberoptik entübasyon veya elektif cerrahi havayolu.")),
 ],
 [DAS, UTD("Extraglottic devices for emergency airway management in adults", "supraglottic airway devices")])

# ---------------------------------------------------------------- Krikotirotomi
konu("krikotirotomi", "Krikotirotomi", CH, "DAS 2015 (Plan D)",
 ["Entübe edilemiyor, oksijenlenemiyor (CICO) durumu ilan edildiğinde hemen cerrahi havayolu.",
  "DAS önerisi: skalpel-buji-tüp tekniği (no. 10 bisturi, buji, 6,0 kaflı tüp).",
  "Krikotiroid membranı palpe edilemiyorsa 8-10 cm dikey cilt kesisi ve parmakla diseksiyon.",
  "Tam nöromüsküler blokaj ve baş ekstansiyonu işlemi kolaylaştırır.",
  "8-10 yaş altı çocukta iğne krikotirotomi (kanül) tercih edilir."],
 [
  B("teknik", "Skalpel-buji-tüp tekniği", 4,
    akis("CICO: cerrahi krikotirotomi",
         bas("'Entübe edemiyorum, oksijenleyemiyorum' ilan et; yüksek akım oksijen üst havayolundan sürsün"),
         adim("Baş ekstansiyonda, nöromüsküler blokaj tam"),
         adim("Laringeal el sıkışma: tiroid kıkırdağı sabitle, krikotiroid membranı bul"),
         karar("Membran palpe ediliyor mu?", "Transvers bıçak kesisi (bıçak keskin kenarı hastanın ayaklarına), 90 derece çevir", "8-10 cm dikey cilt kesisi, parmakla diseksiyon, sonra transvers kesi"),
         adim("Bıçağı çevirip lateral çek; bujiyi bıçak boyunca trakeaya ilerlet"),
         adim("6,0 kaflı tüpü buji üzerinden ilerlet, kafı şişir"),
         son("Kapnografiyle doğrula ve tespit et"),
         refs=["das15"]),
    li("Kanama genellikle tüp yerleştirildikten sonra baskıyla kontrol edilir.",
       "İğne krikotirotomi ve jet ventilasyon erişkinde yüksek başarısızlık ve barotravma riski taşır.",
       "Ultrasonla krikotiroid membranın önceden işaretlenmesi zor boyunlu hastada başarıyı artırır.",
       refs=["das15"])),
  enteresan(
    "Cerrahi havayoluna giden en büyük engel teknik değil karar gecikmesidir; DAS bu yüzden 'CICO'yu sesli ilan etmeyi önerir."),
  hatirlatma(
    "CICO ilan et.",
    "Skalpel-buji-tüp.",
    "Palpe edilemiyorsa dikey kesi.",
    "6,0 kaflı tüp.",
    "Küçük çocukta iğne krikotirotomi."),
  sinav(
    "Krikotiroid membran tiroid ve krikoid kıkırdakları arasındadır.",
    "Krikotirotomi 10-12 yaş altında genellikle önerilmez (dar membran, subglottik darlık riski).",
    "Trakeostomi acil durumda krikotirotomiden daha yavaş ve zordur."),
  pratik(
    "Simülasyon maketinde yılda birkaç kez bu tekniği eller-kafa koordinasyonuyla çalış.",
    "Kitini (bisturi no. 10, buji, 6,0 kaflı tüp) önceden birlikte paketlenmiş halde zor havayolu arabasında tut."),
  vakalar(
    vaka("Kurgu vaka", "Yüz travması, entübasyon ve i-gel başarısız, maskeyle ventilasyon yapılamıyor, SpO2 %70 ve düşüyor.",
         "Ne yaparsın?",
         "CICO ilan et; nöromüsküler blokajı tamamla; skalpel-buji-tüp krikotirotomi (membran palpe edilemezse dikey kesi); 6,0 kaflı tüp, kapnografi ile doğrula.")),
 ],
 [DAS, UTD("Emergency cricothyrotomy (cricothyroidotomy)", "emergency cricothyrotomy")])

# ---------------------------------------------------------------- NIV
konu("niv-cpap-bipap", "NIV (CPAP/BiPAP)", CH, "ERS/ATS 2017 NIV kılavuzu",
 ["CPAP tek basınç (PEEP) uygular: oksijenasyonu ve kardiyojenik pulmoner ödemde ön-art yükü iyileştirir.",
  "BiPAP iki basınç (IPAP/EPAP): fark (basınç desteği) ventilasyonu artırır; hiperkapnide tercih.",
  "En güçlü endikasyonlar: hiperkapnik asidotik KOAH alevlenmesi ve kardiyojenik pulmoner ödem.",
  "1-2 saatte pH, PaCO2, solunum sayısı ve bilinçte düzelme yoksa entübasyonu geciktirme.",
  "Ayrıntılı endikasyon tablosu ve ROX indeksi: Solunum bölümünde 'Akut solunum yetmezliği' konusunda."],
 [
  B("ayar", "Başlangıç ve titrasyon", 3,
    tb(["Durum", "Mod", "Başlangıç [T]", "Titrasyon"],
       ["KOAH alevlenmesi (hiperkapni)", "BiPAP", "IPAP 10-12 / EPAP 4-5", "IPAP'ı 2-3 cmH2O artırarak 15-25; hedef pH ve PCO2 düzelmesi"],
       ["Kardiyojenik pulmoner ödem", "CPAP veya BiPAP", "CPAP 8-10 veya IPAP 10-12 / EPAP 5-8", "Nitrat ve diüretikle birlikte"],
       ["Obezite hipoventilasyonu", "BiPAP", "IPAP 14-16 / EPAP 8-10", "EPAP üst havayolu tıkanıklığını açar"],
       ["Hipoksemik yetmezlik (immünsüprese)", "BiPAP veya CPAP", "Düşük tidal volüm hedefle", "Başarısızlık belirtilerini yakından izle"],
       refs=["ersniv", "btso2"]),
    li("Ağız-burun (oronazal) maske acilde ilk tercihtir; doğru boyut ve sıkı ama aşırı olmayan bağlama.",
       "Asidoz düzelmeden önce oksijeni SpO2 %88-92 hedefine göre ayarla (hiperkapni riski).",
       "Sedasyon gerekirse düşük doz deksmedetomidin veya morfin; derin sedasyon yok.",
       "Başarısızlık belirtileri: kötüleşen pH, bilinç bulanıklığı, kusma, hemodinamik bozulma, sekresyonları atamama.",
       refs=["ersniv"])),
  enteresan(
    "KOAH alevlenmesinde NIV entübasyon ihtiyacını ve mortaliteyi belirgin azaltan az sayıdaki tedaviden biridir; tedavi edilmesi gereken hasta sayısı yaklaşık 10'dur."),
  hatirlatma(
    "CPAP = oksijenasyon; BiPAP = ventilasyon.",
    "KOAH ve pulmoner ödem en güçlü endikasyon.",
    "1-2 saatte kan gazı.",
    "Kötüleşirse entübe et."),
  sinav(
    "Basınç desteği = IPAP - EPAP.",
    "NIV kontrendikasyonları: arrest, havayolunu koruyamama, kusma, yüz travması, drene edilmemiş pnömotoraks, şok."),
  pratik(
    "Maskeyi önce hastanın yüzüne elle tut, sonra bağla; ilk dakikalarda yanında kal.",
    "Tidal volüm ve sızıntı değerlerini cihaz ekranından takip et; büyük sızıntı etkinliği azaltır."),
  vakalar(
    vaka("Kurgu vaka", "KOAH'lı hasta, pH 7,26, PaCO2 72, solunum sayısı 30, bilinci açık.",
         "Ayar?",
         "BiPAP IPAP 12 / EPAP 5, SpO2 %88-92; 15-30 dakikada bir uyumu ve IPAP'ı titre et; 1-2 saat sonra kan gazı; düzelme yoksa entübasyon.")),
 ],
 [ERS_NIV, BTS_O2, UTD("Noninvasive ventilation in adults with acute respiratory failure: Practical aspects of initiation", "noninvasive ventilation initiation adults")])

# ---------------------------------------------------------------- HFNC
konu("hfnc", "HFNC (yüksek akışlı nazal oksijen)", CH, "ERS 2022 YANO kılavuzu",
 ["Isıtılmış ve nemlendirilmiş oksijen 30-60 L/dk akışla, FiO2 0,21-1,0.",
  "Etkiler: sabit FiO2, ölü boşluk yıkanması (CO2 azalır), hafif PEEP etkisi, solunum işinin azalması, konfor.",
  "Hipoksemik akut solunum yetmezliğinde standart oksijene (entübasyon azalır) ve NIV'e tercih edilebilir.",
  "ROX indeksi ((SpO2/FiO2)/solunum sayısı) 2, 6 ve 12. saatlerde başarıyı öngörür; ≥ 4,88 iyi.",
  "Entübasyon sırasında apneik oksijenasyon ve ekstübasyon sonrası destek için de kullanılır."],
 [
  B("ayar", "Başlangıç ve izlem", 3,
    li("Başlangıç: akış 40-60 L/dk (tolere ettikçe), FiO2 hedef SpO2'ye göre (%92-96; hiperkapni riskinde %88-92), ısı 34-37 °C.",
       "Ağız kapalı solumak PEEP etkisini artırır.",
       "Kanül, burun deliklerinin yaklaşık yarısını doldurmalı.",
       "Önce FiO2'yi, sonra akışı azaltarak kes (FiO2 < 0,4 ve akış < 20-30 L/dk ise standart oksijene geç).",
       refs=["ershfnc"]),
    formul("rox2", "ROX indeksi",
           [gir("spo2", "SpO2", "%", 94, 50, 100, 1), gir("fio2", "FiO2", "%", 60, 21, 100, 1), gir("ss", "Solunum sayısı", "/dk", 28, 5, 70, 1)],
           [cik("ROX", "spo2/(fio2/100)/ss", "", 2)],
           note="≥ 4,88 (2, 6 veya 12. saat): başarı olası. 2. saatte < 2,85, 6. saatte < 3,47, 12. saatte < 3,85: başarısızlık riski yüksek.")),
  enteresan(
    "FLORALI çalışmasında hipoksemik solunum yetmezliğinde YANO, standart oksijen ve NIV'e göre 90 günlük mortaliteyi azalttı; bu çalışma YANO'nun yaygınlaşmasını hızlandırdı."),
  hatirlatma(
    "40-60 L/dk.",
    "Hipoksemide ilk tercih olabilir.",
    "ROX ≥ 4,88 iyi.",
    "Önce FiO2'yi düşür."),
  sinav(
    "Her 10 L/dk akış ağız kapalıyken yaklaşık 1 cmH2O PEEP etkisi yapar.",
    "YANO hiperkapnik KOAH'ta NIV'in yerine ilk tercih değildir."),
  pratik(
    "YANO'daki hastada FiO2 ihtiyacı artıyorsa ve ROX düşükse entübasyon kararını geciktirme.",
    "Konuşabilmesi ve yiyebilmesi YANO'yu NIV'e göre daha iyi tolere edilir kılar; palyatif hastada da düşün."),
  vakalar(
    vaka("Kurgu vaka", "COVID-19 olmayan viral pnömoni, SpO2 %90, FiO2 %70 YANO, solunum sayısı 32 (6. saat).",
         "ROX ve yorum?",
         "ROX = (90/0,7)/32 = 4,0. 6. saat için > 3,47 ama < 4,88: belirsiz bölge; yakın izlem, 12. saatte tekrar hesapla, kötüleşmede entübasyon.")),
 ],
 [ERS_HFNC, ROX, UTD("Heated and humidified high-flow nasal oxygen in adults: Practical considerations and potential applications", "high flow nasal cannula adults")])

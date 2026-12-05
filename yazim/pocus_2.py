from yazim import *
from kaynakca import UTD
from kaynakca_pocus import *
from galeri_pocus import GALERI, NOT
from kaynakca_kardiyo import ESC_ACS

CH = "pocus-ve-goruntuleme"

# ---------------------------------------------------------------- Aort USG
konu("aort-usg", "Aort USG", CH, "Rubano 2013 meta-analizi",
 ["Acil hekiminin abdominal aort USG'si AAA için duyarlılık ≈ %99, özgüllük ≈ %98.",
  "Aort duvardan duvara (dış-dış) ölçülür; > 3 cm anevrizma, > 5 cm rüptür riski yüksek.",
  "Tarama: ksifoidden bifurkasyona kadar enine ve boylamasına; çölyak ve süperior mezenterik arter rehber noktalar.",
  "Rüptür çoğu zaman retroperitonealdir; USG kanamayı göstermeyebilir. Anevrizma + instabil hasta = rüptür kabul et, vasküler cerrahi.",
  "Aort kökü > 4 cm, intimal flep veya perikard sıvısı diseksiyonu düşündürür (parasternal uzun eksen)."],
 [
  GALERI["aort-usg"],
  B("teknik", "Teknik ve tuzaklar", 2,
    tb(["Konu", "Not"],
       ["Prob", "Konveks, ksifoidden başla"],
       ["Ayırım", "Aort kalın duvarlı, sol tarafta, vertebranın hemen önünde; VCİ sağda, ince duvarlı, solunumla değişir"],
       ["Ölçüm", "Dış duvardan dış duvara, kesit aortaya dik"],
       ["Zorluk", "Barsak gazı: prob basısı, hastayı sol yana çevirme"],
       ["Trombüs", "Lümen içi trombüsü duvar sanma; dış sınırı ölç"],
       refs=["aaama"])),
  enteresan(
    "Albert Einstein abdominal aort anevrizması rüptürü nedeniyle öldü; daha önce ameliyat edilmiş ama anevrizma büyümeye devam etmişti ve ikinci bir ameliyatı reddetti."),
  hatirlatma(
    "> 3 cm anevrizma.",
    "Dış-dış ölçüm.",
    "Retroperitoneal kanama görülmez.",
    "AAA + instabil = cerrahi."),
  sinav(
    "AAA rüptürünün klasik üçlüsü: ağrı, hipotansiyon, pulsatil kitle (az hastada tam).",
    "Renal kolik sanılan yaşlı hastada AAA'yı düşün."),
  pratik(
    "50 yaş üstü yan ağrısı veya senkopla gelen her hastada 1 dakikalık aort taraması yap.",
    "Rüptür şüphesinde permisif hipotansiyon (bilinç korunuyorsa)."),
  vakalar(
    vaka("Kurgu vaka", "70 yaşında erkek, sol yan ağrısı ve senkop; KB 85/50, POCUS'ta 7 cm infrarenal aort.",
         "Yaklaşım?",
         "Rüptüre AAA: vasküler cerrahi ve ameliyathane, kan ürünleri, permisif hipotansiyon; BT yalnız stabilse.")),
 ],
 [AAA_MA, UTD("Clinical features and diagnosis of abdominal aortic aneurysm", "bedside ultrasound abdominal aortic aneurysm")], notu=NOT)

# ---------------------------------------------------------------- Göz USG
konu("goz-usg", "Göz USG", CH, "Sistematik derlemeler",
 ["Kapalı göz kapağı üzerinden bol jel ve lineer prob; göze bası yapma.",
  "Retina dekolmanı: optik sinire bağlı, göz hareketiyle sınırlı salınan kalın ekojenik membran.",
  "Vitre dekolmanı ve kanaması: daha ince, serbestçe dalgalanan membran veya ekojenik bulanıklık; optik sinire bağlı değil.",
  "Optik sinir kılıf çapı (glob arkasından 3 mm'de) > 5-6 mm KİBAS'ı düşündürebilir [T].",
  "Globus rüptürü şüphesinde USG yapma (bası)."],
 [
  GALERI["goz-usg"],
  B("tablo", "Bulgular", 3,
    tb(["Durum", "Bulgu"],
       ["Retina dekolmanı", "Kalın, parlak, optik disk ile ora serrata arasına tutunan membran; hareket az"],
       ["Arka vitre dekolmanı", "İnce membran, göz hareketiyle serbest 'dalga' hareketi"],
       ["Vitre kanaması", "Hareketli, düşük ekojeniteli bulanıklık"],
       ["Lens çıkığı", "Lensin normal yerinde olmaması"],
       ["KİBAS", "Optik sinir kılıfı genişlemesi, papil kabarıklığı"],
       ["Retrobülber hematom", "Arka bölmede hematom, globun öne itilmesi"],
       refs=["gozus"])),
  enteresan(
    "Göz, sıvıyla dolu yapısı sayesinde ultrason için 'mükemmel pencere' sunar; acil hekiminin yaptığı göz USG'sinin retina dekolmanı tanısındaki duyarlılığı %90'ın üzerindedir."),
  hatirlatma(
    "Kapak kapalı, bol jel.",
    "Bası yok.",
    "Retina dekolmanı optik sinire bağlıdır.",
    "Rüptürde yapma."),
  sinav(
    "Retina dekolmanı ora serrata ve optik diske tutunur; koroid dekolmanı optik diske tutunmaz.",
    "Optik sinir kılıf çapı glob arkasından 3 mm'de ölçülür."),
  pratik(
    "Göz hareketlerini yaptırarak dinamik inceleme yap (sağa-sola bak).",
    "Kazanç (gain) ayarını artırarak vitre kanamasını daha iyi görebilirsin."),
  vakalar(
    vaka("Kurgu vaka", "60 yaşında, ani görme alanında perde; göz USG'de optik diske bağlı, göz hareketiyle az salınan kalın membran.",
         "Tanı?",
         "Retina dekolmanı: aynı gün göz hekimi.")),
 ],
 [GOZ_US, UTD("Ocular ultrasound / approach to acute visual loss", "ocular ultrasound retinal detachment")], notu=NOT)

# ---------------------------------------------------------------- USG damar yolu
konu("usg-esliginde-damar-yolu", "USG eşliğinde damar yolu", CH, "Meta-analizler",
 ["Zor damar yolu olan hastada (iki başarısız deneme, obezite, IV ilaç kullanımı, kronik hastalık) USG eşliğinde periferik kateter başarıyı artırır.",
  "Ven seçimi: 0,3-1,5 cm derinlikte, en az 4 mm çaplı; derin venlerde uzun kateter (en az 2/3'ü damar içinde kalmalı).",
  "Kısa eksen (enine) kolay, uzun eksen iğne ucunu sürekli gösterir; ikisi birlikte kullanılabilir.",
  "Arteri kompresyonla ayırt et: ven kapanır, arter pulsatil ve kapanmaz; brakiyal ven yakınında brakiyal arter ve median sinir var.",
  "Uzun periferik (midline) kateter zor damar yolunda seçenek."],
 [
  GALERI["usg-esliginde-damar-yolu"],
  B("teknik", "Teknik", 2,
    tb(["Adım", "Ayrıntı"],
       ["Hazırlık", "Turnike, steril jel veya şeffaf örtü, lineer prob"],
       ["Seçim", "Düz, yüzeyel, geniş ven; kompresyonla kapanıyor"],
       ["Giriş", "İğneyi probdan derinlik kadar uzaktan, 30-45° açıyla"],
       ["Takip", "İğne ucunu izle (prob ucu takip ederek ilerlet)"],
       ["Doğrulama", "SF flush ile vende türbülans görülmesi"],
       refs=["pivus"])),
  enteresan(
    "Zor damar yolu hastalarında USG eşliği ortalama deneme sayısını ve santral kateter ihtiyacını azaltır; böylece kateter ilişkili kan dolaşımı enfeksiyonları da azalır."),
  hatirlatma(
    "Zor damar yolunda USG.",
    "Uzun kateter.",
    "İğne ucunu izle.",
    "Arteri ayırt et."),
  sinav(
    "Kateterin en az %65'i damar içinde kalmalı.",
    "Ven kompresyonla kapanır; arter kapanmaz ve pulsatildir."),
  pratik(
    "Basılic ven genellikle derin ve büyüktür; brakiyal arter ve median sinire dikkat.",
    "Turnikeyi iyice sık, damarı genişlet."),
  vakalar(
    vaka("Kurgu vaka", "Diyaliz hastası, iki başarısız deneme; acil antibiyotik gerekiyor.",
         "Yaklaşım?",
         "USG eşliğinde basılik veya sefalik vene uzun periferik kateter (fistül kolu dışında); başarısızsa İO veya santral.")),
 ],
 [PIV_US, UTD("Peripheral venous access in adults", "ultrasound guided peripheral IV")], notu=NOT)

# ---------------------------------------------------------------- EKG
konu("ekg-yorumlama-omi-stemi-esdegerleri-sgarbossa", "EKG yorumlama (OMI, STEMİ eşdeğerleri, Sgarbossa)", CH, "ESC 2023 AKS + Smith-modifiye Sgarbossa",
 ["Asıl hedef koroner tıkanmayı (OMI) bulmaktır; klasik STEMİ ölçütleri tıkanmaların bir kısmını kaçırır.",
  "STEMİ eşdeğerleri: posterior MI (V1-V3 ST çökmesi + V7-V9 ST yükselmesi), De Winter T dalgaları, aVR ST yükselmesi + yaygın ST çökmesi, hiperakut T dalgaları, Wellens (reperfüze, kritik LAD darlığı).",
  "Sol dal bloğu ve pace ritminde Smith-modifiye Sgarbossa ölçütleri kullanılır.",
  "Seri EKG: 15-30 dakikada bir tekrar; belirtiler değiştikçe yeniden çek.",
  "Ayırıcı: erken repolarizasyon, perikardit, sol ventrikül hipertrofisi, Brugada, anevrizma, hiperkalemi."],
 [
  B("sgarbossa", "Smith-modifiye Sgarbossa", 3,
    formul("sgar", "Smith-modifiye Sgarbossa (diskordan ST/S oranı)",
           [gir("st", "En belirgin diskordan ST yükselmesi", "mm", 3, 0, 15, 0.5), gir("s", "Aynı derivasyonda S dalgası derinliği", "mm", 10, 1, 50, 0.5),
            gir("konk", "Konkordan ST yükselmesi ≥ 1 mm veya V1-V3'te konkordan ST çökmesi ≥ 1 mm (0 yok, 1 var)", "", 0, 0, 1, 1)],
           [cik("ST/S oranı", "st/s", "", 2),
            cik("OMI ölçütü (1 = pozitif)", "konk == 1 ? 1 : (st/s >= 0.25 ? 1 : 0)", "", 0)],
           note="Herhangi biri: (1) ≥ 1 derivasyonda konkordan ST yükselmesi ≥ 1 mm, (2) V1-V3'te konkordan ST çökmesi ≥ 1 mm, (3) diskordan ST yükselmesi ≥ 1 mm ve ST/S oranı ≥ %25."),
    tb(["Patern", "Bulgu", "Anlam"],
       ["Posterior MI", "V1-V3 ST çökmesi, büyük R, dik T; V7-V9'da ST yükselmesi ≥ 0,5 mm", "Sirkumfleks/RCA tıkanması"],
       ["De Winter", "V1-V6 yukarı eğimli ST çökmesi + uzun simetrik T, aVR'de hafif ST yükselmesi", "Proksimal LAD tıkanması"],
       ["Wellens", "V2-V3 derin simetrik veya bifazik T (ağrısız dönemde)", "Kritik LAD darlığı; stres testi yapma"],
       ["aVR yükselmesi + yaygın ST çökmesi", "Sol ana veya çok damar, yaygın iskemi", "Acil kardiyoloji"],
       ["Hiperakut T", "Geniş tabanlı, QRS'e göre büyük T", "Erken OMI"],
       refs=["omi", "smithsgar", "esc23acs"])),
  enteresan(
    "OMI paradigmasını geliştirenlerden biri Türk kardiyolog Emre Aslanger'dir; ekip, klasik STEMİ ölçütlerinin akut koroner tıkanmaların önemli bir kısmını kaçırdığını gösterdi."),
  hatirlatma(
    "Hedef OMI.",
    "STEMİ eşdeğerlerini bil.",
    "Sol dal blokta Sgarbossa.",
    "Seri EKG."),
  sinav(
    "Wellens sendromunda EKG ağrısız dönemde çekilir; kritik LAD darlığı.",
    "Posterior MI'da V1-V3 ST çökmesi ayna görüntüsüdür; arka derivasyonlar tanıyı doğrular."),
  pratik(
    "Göğüs ağrılı hastada EKG'yi önceki EKG ile karşılaştır; yeni değişiklik daha anlamlıdır.",
    "Şüphede kardiyologla EKG'yi görüntü olarak paylaş; 'STEMİ değil' demeden önce eşdeğerleri ara."),
  vakalar(
    vaka("Kurgu vaka", "Sol dal bloklu hasta, göğüs ağrısı; V3'te 4 mm diskordan ST yükselmesi, S dalgası 12 mm.",
         "Yorum?",
         "ST/S = 4/12 = 0,33 ≥ 0,25: Smith-modifiye Sgarbossa pozitif, OMI kabul et; acil kateterizasyon.")),
 ],
 [OMI, SGARBOSSA, ESC_ACS, UTD("Electrocardiogram in the diagnosis of myocardial ischemia and infarction", "STEMI equivalents Sgarbossa")])

# ---------------------------------------------------------------- Röntgen BT
konu("rontgen-ve-bt-okuma-temelleri", "Röntgen ve BT okuma temelleri", CH, "Derlemeler",
 ["Sistematik oku: hasta bilgisi ve teknik, sonra her yapıyı sırayla; 'gözden kaçan ikinci bulgu' en sık hatadır.",
  "Akciğer grafisi: ABCDE (Airway, Bones, Cardiac, Diaphragm, Everything else) veya benzeri sıralama; kör noktalar (apeks, kalp arkası, diyafram altı, hiler).",
  "Kranial BT: 'Blood Can Be Very Bad' (Blood, Cisterns, Brain, Ventricles, Bone) sıralaması; kemik ve subdural pencere ayrı bak.",
  "Servikal grafi/BT: dizilim (4 çizgi), kemik, kıkırdak (aralıklar), yumuşak doku (prevertebral).",
  "Radyoloji raporu çıkmadan acil karar verilmesi gerekiyorsa kendi okumanı kaydet; rapor gelince karşılaştır."],
 [
  B("kibt", "Kranial BT", 3,
    tb(["Adım", "Bak"],
       ["Kan (Blood)", "Epidural (bikonveks), subdural (hilal), SAK (sisternler), intraparenkimal, intraventriküler"],
       ["Sisternler (Cisterns)", "Bazal ve perimezensefalik sisternler açık mı (herniasyon)?"],
       ["Beyin (Brain)", "Gri-beyaz madde ayrımı (iskemi), kitle, ödem, orta hat kayması"],
       ["Ventriküller (Ventricles)", "Hidrosefali, kan"],
       ["Kemik (Bone)", "Kırık, pnömosefali, sinüslerde sıvı"],
       refs=["radyo"]),
    tb(["Akciğer grafisi tuzağı", "Not"],
       ["Sırtüstü pnömotoraks", "Derin sulkus işareti"],
       ["Kalp arkası pnömoni", "Sol alt lob; diyafram konturunun kaybı"],
       ["Diyafram altı serbest hava", "Ayakta grafi; sağda daha kolay görülür"],
       ["Mediastinal genişleme", "Aort yaralanması, diseksiyon"],
       refs=["radyo"])),
  enteresan(
    "'Doyum hatası' (satisfaction of search): ilk anlamlı bulgu bulunduktan sonra okuyucunun aramayı bırakması; travma grafilerinde ikinci kırığın en sık kaçırılma nedenidir."),
  hatirlatma(
    "Sistematik oku.",
    "Kör noktalar.",
    "BCBVB (kranial BT).",
    "İkinci bulguyu ara."),
  sinav(
    "Epidural hematom bikonveks, sütürleri geçmez; subdural hilal, sütürleri geçer.",
    "Derin sulkus işareti sırtüstü pnömotoraksı gösterir."),
  pratik(
    "Kemik penceresine her kranial BT'de bak; kafatası kırığı ve pnömosefali kolay kaçırılır.",
    "Önceki görüntülerle karşılaştır; yeni olanı bul."),
  vakalar(
    vaka("Kurgu vaka", "Antikoagülan kullanan 80 yaşında, düşme sonrası konfüzyon; BT'de sol hemisfer boyunca hilal şeklinde hiperdens koleksiyon, 6 mm orta hat kayması.",
         "Tanı ve yaklaşım?",
         "Akut subdural hematom: antikoagülanı geri döndür, beyin cerrahisi, KİBAS önlemleri.")),
 ],
 [RADYO, UTD("Approach to the interpretation of chest radiographs / head CT", "emergency head CT interpretation")])

# ---------------------------------------------------------------- Kontrast nefropatisi
konu("kontrast-nefropatisi", "Kontrast nefropatisi", CH, "ACR-NKF 2020 konsensusu",
 ["IV iyotlu kontrastın böbreğe zararı eskiden sanıldığından çok daha azdır; eGFR ≥ 45 mL/dk/1,73 m²'de risk anlamlı değildir.",
  "eGFR < 30 (AKI veya diyaliz dışı) en yüksek riskli gruptur; profilaktik IV SF (ör. 1 mL/kg/saat, işlem öncesi ve sonrası) önerilir.",
  "Hayatı tehdit eden durumlarda (inme, PE, travma, diseksiyon) böbrek fonksiyonu nedeniyle kontrastlı tetkik geciktirilmemelidir.",
  "Metformin: eGFR < 30 veya AKI'de kontrast sonrası 48 saat kes [T].",
  "N-asetilsistein ve bikarbonat yararlı bulunmamıştır (PRESERVE çalışması)."],
 [
  B("egfr", "eGFR (CKD-EPI 2021)", 3,
    formul("egfr", "eGFR (CKD-EPI 2021, ırksız)",
           [gir("kr", "Serum kreatinin", "mg/dL", 1.2, 0.2, 15, 0.1), gir("yas", "Yaş", "yıl", 65, 18, 110, 1), gir("cins", "Cinsiyet (1 erkek, 2 kadın)", "", 1, 1, 2, 1)],
           [cik("eGFR", "cins == 1 ? 142*pow(min(kr/0.9, 1), -0.302)*pow(max(kr/0.9, 1), -1.2)*pow(0.9938, yas) : 142*pow(min(kr/0.7, 1), -0.241)*pow(max(kr/0.7, 1), -1.2)*pow(0.9938, yas)*1.012", "mL/dk/1,73 m²", 0)],
           note="AKI'de eGFR formülleri güvenilir değildir (kreatinin dengede değil)."),
    tb(["eGFR", "Öneri"],
       ["≥ 45", "Profilaksi gerekmez"],
       ["30-44", "Genellikle gerekmez; yüksek risklide bireysel karar"],
       ["< 30 (diyaliz dışı) veya AKI", "Gerekiyorsa kontrast; profilaktik IV SF"],
       ["Diyaliz", "Kontrast verilebilir; ek diyaliz rutin gerekmez"],
       refs=["acrnkf20", "ckdepi21"])),
  enteresan(
    "Kontrast nefropatisine dair eski çalışmaların çoğunda kontrol grubu yoktu; kontrastsız BT çekilen benzer hastalarda da kreatinin yükselmesinin aynı oranda görüldüğü gösterilince 'kontrast korkusu' büyük ölçüde azaldı."),
  hatirlatma(
    "eGFR ≥ 45: endişe yok.",
    "< 30: IV SF.",
    "Hayatı tehdit edende geciktirme.",
    "NAC yararsız."),
  sinav(
    "Kontrast ilişkili AKI: 48-72 saatte kreatinin artışı.",
    "Gadolinyum ağır böbrek yetmezliğinde nefrojenik sistemik fibroz riski (grup II ajanlarla çok düşük)."),
  pratik(
    "İnme kodu veya PE şüphesinde kreatinin sonucunu beklemeden BTA çek.",
    "Kontrast öncesi hidrasyonu kalp yetmezliği olan hastada dikkatle planla."),
  vakalar(
    vaka("Kurgu vaka", "70 yaşında erkek, kreatinin 1,2 mg/dL; PE şüphesiyle BTPA gerekiyor.",
         "Profilaksi?",
         "eGFR ≈ 65: profilaksi gerekmez; BTPA'yı geciktirme.")),
 ],
 [ACR_NKF, CKDEPI, UTD("Contrast-associated and contrast-induced acute kidney injury: Clinical features, diagnosis, and management", "contrast nephropathy")])

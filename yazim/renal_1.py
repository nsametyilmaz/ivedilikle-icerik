from yazim import *
from kaynakca import UTD
from kaynakca_renal import *

CH = "renal-ve-uriner"

# ---------------------------------------------------------------- AKI
konu("akut-bobrek-hasari", "Akut böbrek hasarı", CH, "KDIGO 2012 AKI kılavuzu",
 ["Tanım (KDIGO): kreatininde 48 saatte ≥ 0,3 mg/dL artış, 7 günde bazalin ≥ 1,5 katı veya 6 saat süren idrar < 0,5 mL/kg/saat.",
  "Prerenal, renal (ATN, glomerülonefrit, interstisyel nefrit) ve postrenal (tıkanıklık) nedenleri ayır; postrenali ultrasonla hızla dışla.",
  "İlaçları gözden geçir: NSAİİ, ACEİ/ARB, diüretik, metformin, aminoglikozid, kontrast; dozları böbrek fonksiyonuna göre ayarla.",
  "Hipovolemide sıvı ver, ama sıvı yüklenmesinden kaçın; dengeli kristaloid tercih.",
  "Acil diyaliz endikasyonları (AEIOU): dirençli asidoz, elektrolit (K), intoksikasyon, sıvı yüklenmesi, üremi komplikasyonları."],
 [
  B("tani", "Evreleme ve hesaplar", 4,
    formul("kdigo", "KDIGO evresi ve eGFR (CKD-EPI 2021)",
           [gir("cr", "Güncel kreatinin", "mg/dL", 2.4, 0.2, 20, 0.1), gir("baz", "Bazal kreatinin", "mg/dL", 1.0, 0.2, 15, 0.1),
            gir("yas", "Yaş", "yıl", 65, 18, 110, 1), gir("kadin", "Kadın (1) / erkek (0)", "", 0, 0, 1, 1)],
           [cik("Kreatinin oranı", "cr/baz", "kat", 1),
            cik("KDIGO evresi (kreatinine göre)", "max(cr/baz >= 3 ? 3 : (cr/baz >= 2 ? 2 : (cr/baz >= 1.5 ? 1 : 0)), cr >= 4 ? 3 : 0)", "", 0),
            cik("eGFR (kararlı durumda geçerli)", "142 * pow(min(cr/(kadin == 1 ? 0.7 : 0.9), 1), kadin == 1 ? -0.241 : -0.302) * pow(max(cr/(kadin == 1 ? 0.7 : 0.9), 1), -1.2) * pow(0.9938, yas) * (kadin == 1 ? 1.012 : 1)", "mL/dk/1,73 m²", 0)],
           note="Evre 1: 1,5-1,9 kat veya ≥ 0,3 mg/dL artış; evre 2: 2-2,9 kat; evre 3: ≥ 3 kat, kreatinin ≥ 4 mg/dL veya diyaliz. İdrar ölçütleri ayrıca değerlendirilir. AKI'de kreatinin kararlı olmadığı için eGFR gerçek fonksiyonu olduğundan iyi gösterir."),
    tb(["Grup", "İpucu", "Örnek"],
       ["Prerenal", "Hipovolemi, BUN/kreatinin > 20, FENa < %1 (diüretik alıyorsa FEÜre < %35)", "Kusma-ishal, kanama, kalp yetmezliği, siroz, NSAİİ/ACEİ"],
       ["Renal", "İdrar sedimentinde granüler silendir (ATN), eritrosit silendiri (GN), lökosit silendiri ve eozinofil (AİN)", "Sepsis, rabdomiyoliz, nefrotoksin, vaskülit"],
       ["Postrenal", "Ultrasonda hidronefroz, mesanede yüksek rezidü", "BPH, taş, tümör, kateter tıkanıklığı"],
       refs=["kdigoaki"])),
  B("tedavi", "Tedavi", 2,
    li("Hemodinamiyi optimize et (MAP ≥ 65), hipovolemiyi düzelt; dengeli kristaloid.",
       "Nefrotoksinleri kes; kontrastlı tetkik gerekiyorsa tanısal yarar ağır basıyorsa yap (kontrast nefropati riski abartılmış olabilir).",
       "Diüretik AKI'yi tedavi etmez; yalnız sıvı yüklenmesinde.",
       "Potasyum, asidoz, sıvı dengesi ve idrar çıkışını izle; mesane sondası tıkanıklık şüphesinde.",
       "Acil diyaliz: dirençli hiperkalemi, pH < 7,1-7,15, diüretiğe dirençli pulmoner ödem, üremik perikardit veya ensefalopati, diyalizle atılan zehirler (metanol, lityum, salisilat).",
       refs=["kdigoaki"])),
  enteresan(
    "Kreatinin ancak böbrek fonksiyonunun yaklaşık yarısı kaybedildikten sonra belirgin yükselir ve 24-48 saat gecikmeli artar; bu yüzden erken AKI'de idrar çıkışı kreatininden daha hızlı uyarı verir."),
  hatirlatma(
    "0,3 mg/dL / 48 saat veya 1,5 kat.",
    "Önce postrenali dışla.",
    "Nefrotoksinleri kes, dozları ayarla.",
    "AEIOU."),
  sinav(
    "FENa < %1 prerenal; > %2 ATN.",
    "Çamur kahvesi renkli granüler silendirler ATN'yi gösterir.",
    "Hiperkalemi + metabolik asidoz + üremi en sık acil diyaliz endikasyonlarıdır."),
  pratik(
    "Yaşlı erkekte AKI'de önce mesane ultrasonu yap; sonda takılınca 'AKI' düzelebilir.",
    "Metformin kullanan AKI hastasında laktik asidozu kan gazıyla kontrol et."),
  vakalar(
    vaka("Kurgu vaka", "70 yaşında, 3 gündür ishal, NSAİİ ve ACEİ kullanıyor. Bazal kreatinin 1,0, şimdi 2,4. İdrar azalmış.",
         "Evre ve yaklaşım?",
         "Kreatinin 2,4 kat: KDIGO evre 2, prerenal (hipovolemi + NSAİİ + ACEİ). İlaçları kes, dengeli kristaloid, potasyum ve idrar izlemi, mesane ultrasonu.")),
 ],
 [KDIGO_AKI, CKDEPI21, UTD("Evaluation of acute kidney injury among hospitalized adult patients", "acute kidney injury evaluation")])

# ---------------------------------------------------------------- Renal kolik
konu("renal-kolik", "Renal kolik", CH, "EAU 2025 ürolitiyazis kılavuzu",
 ["Yandan kasığa yayılan kolik ağrı, hematüri, bulantı; hasta yerinde duramaz.",
  "İlk tercih analjezik: NSAİİ (diklofenak, ibuprofen, ketorolak); alternatif metamizol, parasetamol; opioid ikinci basamak.",
  "Görüntüleme: düşük doz kontrastsız BT altın standart; gebede, çocukta ve gençte ultrason.",
  "Distal üreter taşı > 5 mm: medikal ekspulsif tedavi (tamsulosin 0,4 mg/gün).",
  "Ateş + tıkanıklık (enfekte tıkalı böbrek) acil drenaj gerektirir (stent veya nefrostomi)."],
 [
  B("tani", "Tanı ve ayırıcı tanı", 3,
    li("İdrar tetkiki (hematüri yaklaşık %85'te), kreatinin, gebelik testi; ateşte tam kan, kültür.",
       "Yaşlıda ilk kez 'renal kolik' AAA'yı taklit edebilir: yatak başı ultrason.",
       "Ayırıcı tanı: AAA, apandisit, divertikülit, over torsiyonu, ektopik gebelik, piyelonefrit, mezenter iskemi, safra kolik.",
       "Ultrasonda hidronefroz ve mesane jetinin yokluğu tıkanıklığı destekler.",
       refs=["eautas"]),
    tb(["Taş boyutu", "Kendiliğinden düşme olasılığı (yaklaşık)"],
       ["< 4-5 mm", "%70-90"], ["5-10 mm", "%40-50"], ["> 10 mm", "Düşük; girişim"],
       refs=["eautas"])),
  B("tedavi", "Tedavi ve taburculuk", 3,
    li("Diklofenak 75 mg IM/IV veya ketorolak 15-30 mg IV veya ibuprofen; böbrek yetmezliği, ülser, gebelikte NSAİİ'den kaçın.",
       "Metamizol 1 g IV veya parasetamol 1 g IV; yetersizse morfin titrasyonu.",
       "Medikal ekspulsif tedavi: tamsulosin 0,4 mg/gün (distal taş > 5 mm), 4 haftaya kadar.",
       "Acil üroloji: ateş + tıkanıklık, tek böbrek veya iki taraflı tıkanıklık, AKI, dirençli ağrı veya kusma, gebelik komplikasyonu.",
       "Taburculuk: analjezi, sıvı, idrar süzme, 1-2 hafta içinde kontrol görüntüleme ve üroloji.",
       refs=["eautas"])),
  enteresan(
    "Renal kolik ağrısının şiddeti taşın boyutuyla değil tıkanıklığın aniden oluşmasıyla ilişkilidir; küçük bir taş en şiddetli ağrıyı yapabilir."),
  hatirlatma(
    "NSAİİ ilk tercih.",
    "Düşük doz BT veya ultrason.",
    "> 5 mm distal taş: tamsulosin.",
    "Ateş + tıkanıklık = acil drenaj.",
    "Yaşlıda AAA'yı dışla."),
  sinav(
    "En sık taş tipi kalsiyum oksalat.",
    "Ürik asit taşı radyolüsendir (direkt grafide görünmez, BT'de görünür).",
    "Struvit taşı üreaz üreten bakterilerle (Proteus) ilişkilidir; staghorn taş."),
  pratik(
    "Ateşli renal kolikte antibiyotik tek başına yetmez; üroloji ile aynı saatlerde drenaj planla.",
    "Tekrarlayan taşta BT dozunu sınırlamak için ultrason ve düşük doz BT kullan."),
  vakalar(
    vaka("Kurgu vaka", "35 yaşında erkek, sağ yan ağrısı, mikroskopik hematüri, ateş yok, kreatinin normal. BT'de distal üreterde 6 mm taş, hafif hidronefroz.",
         "Yaklaşım?",
         "Diklofenak IM, tamsulosin 0,4 mg/gün, sıvı, idrar süzme; ateş, kusma veya dirençli ağrıda geri gelmesi; 1-2 hafta içinde üroloji kontrolü.")),
 ],
 [EAU_TAS, UTD("Kidney stones in adults: Diagnosis and acute management of suspected nephrolithiasis", "nephrolithiasis acute management")])

# ---------------------------------------------------------------- ÜSE ve piyelonefrit
konu("uriner-sistem-enfeksiyonu-ve-piyelonefrit", "Üriner sistem enfeksiyonu ve piyelonefrit", CH, "IDSA 2025 komplike ÜSE + EAU 2025",
 ["Komplike olmayan sistit (gebe olmayan kadın): nitrofurantoin 100 mg 2x1 5 gün veya fosfomisin 3 g tek doz.",
  "IDSA 2025: ateş, yan ağrısı, titreme veya böbrek tutulumu, tıkanıklık, kateter veya stent varsa komplike ÜSE (piyelonefrit dahil).",
  "Komplike ÜSE ampirik: 3./4. kuşak sefalosporin, piperasilin-tazobaktam veya florokinolon; sepsiste karbapenem de seçenek. Son 12 ayda florokinolon kullanana florokinolon verme.",
  "Süre: düzelen hastada florokinolonla 5-7 gün, diğer ilaçlarla 7 gün (10-14 yerine); gram negatif bakteriyemide 7 gün.",
  "Nitrofurantoin ve fosfomisin piyelonefritte uygun değildir (doku düzeyi düşük)."],
 [
  B("tedavi", "Tedavi tablosu", 4,
    tb(["Durum", "Ampirik tedavi", "Not"],
       ["Komplike olmayan sistit (kadın)", "Nitrofurantoin 100 mg 2x1, 5 gün veya fosfomisin 3 g tek doz", "TMP-SMX yalnız direnç < %20 ise (Türkiye'de genellikle yüksek) [T]"],
       ["Piyelonefrit, ayaktan", "Seftriakson 1 g IV/IM tek doz, sonra kültüre göre oral; florokinolon (siprofloksasin 500 mg 2x1, 7 gün) yerel direnç düşükse", "Kültür al"],
       ["Komplike ÜSE, sepsis yok", "Seftriakson 1-2 g/gün veya piperasilin-tazobaktam veya florokinolon", "Önceki kültürde dirençli ilaçtan kaçın"],
       ["Komplike ÜSE, sepsis veya ESBL riski", "Karbapenem (meropenem) veya piperasilin-tazobaktam", "Kültüre göre daralt, oral geç"],
       ["Gebede asemptomatik bakteriüri veya sistit", "Sefaleksin, amoksisilin-klavulanat, fosfomisin (kültüre göre)", "Tedavi edilir; piyelonefrit riskini azaltır"],
       ["Erkekte ateşsiz ÜSE", "Kültüre göre 7 gün", "Prostatit şüphesinde 10-14 gün"],
       refs=["idsacuti25", "eauinf"]),
    li("Ultrason veya BT: sepsis, 48-72 saatte düzelmeme, taş veya tıkanıklık şüphesi, emfizematöz piyelonefrit (diyabetik).",
       "Kateterli hastada asemptomatik bakteriüri tedavi edilmez; semptomatik enfeksiyonda kateteri değiştir ve yeni kateterden kültür al.",
       "Yaşlıda asemptomatik bakteriüri sık; konfüzyonu tek başına ÜSE'ye bağlama.",
       refs=["idsacuti25", "eauinf"])),
  enteresan(
    "IDSA 2025 kılavuzu, diyabet veya ürolojik anomali tek başına olan hastayı artık otomatik olarak 'komplike' saymıyor; belirleyici olan sistemik bulgular ve tıkanıklık-kateter varlığı."),
  hatirlatma(
    "Sistit: nitrofurantoin 5 gün veya fosfomisin.",
    "Piyelonefrit: kültür + seftriakson veya florokinolon.",
    "Süre 7 gün yeterli.",
    "Asemptomatik bakteriüri yalnız gebede tedavi."),
  sinav(
    "En sık etken E. coli.",
    "Gebelikte florokinolon ve 3. trimesterde nitrofurantoin/TMP-SMX dikkat.",
    "Emfizematöz piyelonefrit: kontrolsüz diyabet, gaz oluşturan bakteri, acil üroloji."),
  pratik(
    "Taburcu edeceğin piyelonefrit hastasının kültür sonucunu takip edecek bir sistem kur (telefon veya aile hekimi).",
    "Hastanın son bir yılda kullandığı antibiyotikleri sor; ampirik seçimi buna göre yap."),
  vakalar(
    vaka("Kurgu vaka", "28 yaşında kadın, ateş 38,8, sağ yan ağrısı, kusma yok, sepsis bulgusu yok. 6 ay önce siprofloksasin kullanmış.",
         "Tedavi?",
         "Piyelonefrit (komplike ÜSE): idrar kültürü, son 12 ayda florokinolon kullanımı var: seftriakson 1 g IV, ardından kültüre göre oral tedavi (toplam 7 gün); 48-72 saatte düzelmezse ultrason.")),
 ],
 [IDSA_CUTI, EAU_INF, UTD("Acute complicated urinary tract infection (including pyelonephritis) in adults and adolescents", "acute pyelonephritis adults")])

# ---------------------------------------------------------------- İdrar retansiyonu
konu("akut-idrar-retansiyonu", "Akut idrar retansiyonu", CH, "EAU 2025 erkek alt üriner sistem semptomları kılavuzu",
 ["Ağrılı, ele gelen mesane ve idrar yapamama; yaşlı erkekte en sık neden BPH.",
  "Tetikleyiciler: antikolinerjik ve sempatomimetik ilaçlar, opioid, alkol, kabızlık, enfeksiyon, cerrahi sonrası, nörolojik hastalık.",
  "Üretral kateterle hemen ve tamamen boşalt; kademeli boşaltma veya klempleme gerekmez.",
  "Alfa bloker (tamsulosin 0,4 mg/gün) başla ve 2-3 gün sonra kateter çekme denemesi (TWOC).",
  "Nörolojik bulgu, bel ağrısı veya eyer anestezisi: kauda ekina ve spinal kord basısını dışla."],
 [
  B("yonetim", "Yönetim", 3,
    li("Mesane ultrasonu: hacim > 300-400 mL retansiyonu doğrular.",
       "Kateter takılamıyorsa: daha büyük veya Coudé (kıvrık uçlu) kateter, bol lidokainli jel; olmazsa suprapubik kateter (üroloji).",
       "Kateter sonrası hematüri (ex vacuo) ve hipotansiyon genellikle geçicidir; post-obstrüktif diürezde (> 200 mL/saat) sıvı ve elektrolit izle.",
       "Kreatinin ve elektrolitler; tıkanıklığa bağlı AKI.",
       "Kadında retansiyon nadir: pelvik kitle, prolapsus, nörolojik neden araştır.",
       refs=["eauluts"])),
  enteresan(
    "Kademeli boşaltma (her 200 mL'de klempleme) ile hematüri ve hipotansiyonun önlenebileceği inancı kanıta dayanmaz; hızlı ve tam boşaltma güvenlidir."),
  hatirlatma(
    "Tam boşalt, klempleme yok.",
    "Tamsulosin + TWOC.",
    "İlaçları gözden geçir.",
    "Nörolojik bulguyu ara."),
  sinav(
    "En sık neden BPH.",
    "Antihistaminikler, trisiklikler ve antikolinerjikler retansiyon yapar.",
    "Post-obstrüktif diürez: kateter sonrası saatte > 200 mL idrar."),
  pratik(
    "Kateter takarken penil anestezi için lidokainli jeli üretraya enjekte edip birkaç dakika bekle.",
    "Taburculukta kateter bakımını ve TWOC randevusunu yazılı ver."),
  vakalar(
    vaka("Kurgu vaka", "78 yaşında erkek, soğuk algınlığı için psödoefedrin ve antihistaminik almış; 12 saattir idrar yapamıyor. USG'de mesane 900 mL.",
         "Yaklaşım?",
         "Üretral kateterle tam boşaltma, ilaçları kes, tamsulosin 0,4 mg başla, kreatinin kontrolü, 2-3 gün sonra kateter çekme denemesi (üroloji).")),
 ],
 [EAU_LUTS, UTD("Acute urinary retention", "acute urinary retention")])

# ---------------------------------------------------------------- Testis torsiyonu
konu("testis-torsiyonu", "Testis torsiyonu", CH, "EAU pediatrik üroloji + TWIST",
 ["Ani başlayan şiddetli skrotal ağrı, bulantı-kusma; en sık yenidoğan ve ergenlik.",
  "Zaman kritik: ilk 6 saatte kurtarılma oranı > %90, 24 saatten sonra çok düşük.",
  "Klinik şüphe yüksekse (TWIST ≥ 5) ultrasonu beklemeden acil üroloji ve cerrahi eksplorasyon.",
  "Kremasterik refleks yokluğu ve testisin yüksek, yatay yerleşimi torsiyonu destekler.",
  "Cerrahi gecikecekse manuel detorsiyon denenebilir (çoğunlukla içten dışa, 'kitap açar gibi')."],
 [
  B("tani", "Tanı", 3,
    skor("twist", "TWIST skoru",
         [("Testis şişliği", 2), ("Sert testis", 2), ("Kremasterik refleks yok", 1), ("Bulantı veya kusma", 1), ("Yüksek yerleşimli testis", 1)],
         [(0, 2, "Düşük risk: torsiyon olasılığı düşük, ultrason ile değerlendir", "low", None),
          (3, 4, "Orta risk: acil Doppler ultrason", "mid", None),
          (5, 7, "Yüksek risk: görüntülemeyi bekletmeden acil cerrahi", "high", None)],
         note="Çocuklarda geliştirildi; erişkinde de yol gösterici."),
    li("Doppler ultrason: azalmış veya olmayan kan akımı, spermatik kordda 'girdap' işareti. Normal akım parsiyel veya aralıklı torsiyonu dışlamaz.",
       "Ayırıcı tanı: apendiks testis torsiyonu (mavi nokta), epididimit, inkarsere herni, travma, Henoch-Schönlein.",
       refs=["twist"])),
  B("tedavi", "Tedavi", 1,
    li("Acil skrotal eksplorasyon, detorsiyon ve iki taraflı orşiopeksi.",
       "Manuel detorsiyon: analjezi sonrası testisi orta hattan dışa (laterale) doğru 'kitap açar gibi' 180-360 derece çevir (torsiyonların çoğu içe doğrudur); ağrı artarsa ters yöne dene. Ağrının azalması başarıyı gösterir ama cerrahi yine gerekir [T].",
       refs=["twist"])),
  enteresan(
    "Torsiyona yatkınlık yaratan 'çan tokmağı' (bell clapper) anomalisi çoğunlukla iki taraflıdır; bu yüzden ameliyatta karşı testis de sabitlenir."),
  hatirlatma(
    "6 saat kuralı.",
    "TWIST ≥ 5: doğrudan cerrahi.",
    "Normal Doppler tam güvence değil.",
    "İki taraflı orşiopeksi."),
  sinav(
    "Prehn bulgusu (testisi kaldırınca ağrının azalması) güvenilir değildir.",
    "Apendiks testis torsiyonunda üst kutupta mavi nokta.",
    "Yenidoğanda ekstravajinal torsiyon."),
  pratik(
    "Karın ağrısı ve kusma ile gelen ergen erkekte mutlaka skrotumu muayene et; torsiyon karın ağrısı olarak başvurabilir.",
    "Üroloji ve ameliyathaneyi ultrasonla eş zamanlı haberdar et."),
  vakalar(
    vaka("Kurgu vaka", "14 yaşında, 2 saattir ani sol skrotal ağrı ve kusma. Testis şiş, sert, yüksek yerleşimli, kremasterik refleks yok.",
         "Yaklaşım?",
         "TWIST 7: yüksek risk. Analjezi, acil üroloji ve cerrahi eksplorasyon; ameliyat gecikecekse manuel detorsiyon denemesi.")),
 ],
 [TWIST, UTD("Testicular torsion", "testicular torsion")])

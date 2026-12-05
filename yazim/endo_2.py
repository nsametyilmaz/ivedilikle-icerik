from yazim import *
from kaynakca import UTD
from kaynakca_endo import *

CH = "endokrin"

# ---------------------------------------------------------------- Tiroid fırtınası
konu("tiroid-firtinasi", "Tiroid fırtınası", CH, "ATA 2016 + Burch-Wartofsky skoru",
 ["Tirotoksikozun hayatı tehdit eden dekompanzasyonu: ateş, taşikardi veya AF, kalp yetmezliği, ajitasyon-deliryum, kusma-ishal, sarılık.",
  "Tanı kliniktir; Burch-Wartofsky skoru ≥ 45 fırtına, 25-44 yaklaşan fırtına.",
  "Tedavi sırası: beta bloker, tionamid (PTU veya metimazol), en az 1 saat sonra iyot, glukokortikoid, destek ve tetikleyici tedavisi.",
  "Ateşte parasetamol ve soğutma; aspirin verme (tiroid hormonunu bağlanma yerinden ayırır).",
  "Yanıtsız hastada plazmaferez veya acil tiroidektomi."],
 [
  B("skor", "Burch-Wartofsky skoru", 3,
    formul("bws", "Burch-Wartofsky skoru",
           [gir("ates", "Vücut ısısı", "°C", 38.6, 35, 43, 0.1), gir("nb", "Nabız", "/dk", 135, 40, 250, 1),
            gir("ssk", "MSS (0 yok, 10 hafif ajitasyon, 20 deliryum/psikoz/letarji, 30 nöbet/koma)", "", 10, 0, 30, 10),
            gir("gis", "GİS-karaciğer (0 yok, 10 ishal/bulantı/kusma/karın ağrısı, 20 sarılık)", "", 10, 0, 20, 10),
            gir("kky", "Kalp yetmezliği (0 yok, 5 ayak ödemi, 10 bibaziler ral, 15 pulmoner ödem)", "", 0, 0, 15, 5),
            gir("af", "Atriyal fibrilasyon (1/0)", "", 1, 0, 1, 1), gir("tet", "Tetikleyici olay (1/0)", "", 1, 0, 1, 1)],
           [cik("Skor", "(ates >= 40 ? 30 : (ates >= 39.4 ? 25 : (ates >= 38.9 ? 20 : (ates >= 38.3 ? 15 : (ates >= 37.8 ? 10 : (ates >= 37.2 ? 5 : 0)))))) + (nb >= 140 ? 25 : (nb >= 130 ? 20 : (nb >= 120 ? 15 : (nb >= 110 ? 10 : (nb >= 90 ? 5 : 0))))) + ssk + gis + kky + 10*af + 10*tet", "puan", 0)],
           note="≥ 45: tiroid fırtınası olası; 25-44: yaklaşan fırtına; < 25: olası değil. Skor tanıya yardımcıdır, klinik yargının yerini almaz.")),
  B("tedavi", "Tedavi", 4,
    tb(["Hedef", "İlaç ve doz [T]"],
       ["Adrenerjik etkiler", "Propranolol 60-80 mg PO 4 saatte bir veya 0,5-1 mg IV yavaş (tekrarlanabilir); esmolol infüzyonu (kalp yetmezliğinde dikkat)"],
       ["Hormon sentezi", "PTU 500-1000 mg yükleme, sonra 250 mg 4 saatte bir (T4→T3 dönüşümünü de azaltır) veya metimazol 60-80 mg/gün"],
       ["Hormon salınımı", "Tionamidden en az 1 saat sonra iyot: SSKI 5 damla 6 saatte bir veya Lugol 8-10 damla 6-8 saatte bir"],
       ["Periferik dönüşüm, adrenal destek", "Hidrokortizon 300 mg yükleme, sonra 100 mg 8 saatte bir"],
       ["Ateş", "Parasetamol, dış soğutma; aspirin yok"],
       ["Destek", "Sıvı, dekstroz, tiamin; AF'de hız kontrolü ve antikoagülasyon değerlendirmesi"],
       refs=["ata16"]),
    li("Tetikleyiciler: enfeksiyon, cerrahi, travma, iyotlu kontrast, amiodaron, tedavinin kesilmesi, doğum, DKA.",
       "Gebelikte ilk trimesterde PTU, sonra metimazol tercih edilir.",
       refs=["ata16"])),
  enteresan(
    "İyot tionamidden önce verilirse tiroid onu yeni hormon sentezinde 'yakıt' olarak kullanabilir (Jod-Basedow etkisi); bu yüzden sıralama önemlidir."),
  hatirlatma(
    "Beta bloker, tionamid, 1 saat sonra iyot, steroid.",
    "Aspirin yok.",
    "BWS ≥ 45.",
    "Tetikleyiciyi bul."),
  sinav(
    "PTU T4'ün T3'e dönüşümünü de inhibe eder; ağır hepatotoksisite riski vardır.",
    "Metimazol ilk trimesterde teratojeniktir (aplazia kutis).",
    "Apatetik tirotoksikoz: yaşlıda letarji, depresyon, AF ile seyreden tablo."),
  pratik(
    "Açıklanamayan taşikardi, ateş ve deliryumu olan hastada TSH ve serbest T4 iste.",
    "Kalp yetmezliği eşlik ediyorsa beta blokeri kısa etkili (esmolol) ve dikkatle başlat."),
  vakalar(
    vaka("Kurgu vaka", "35 yaşında, tedavisini bırakmış Graves hastası; pnömoni sonrası ateş 39,6, nabız 150 (AF), ajitasyon, ishal, bibaziler ral.",
         "Skor ve tedavi?",
         "BWS: 25 + 25 + 10 + 10 + 10 + 10 + 10 = 100: tiroid fırtınası. Propranolol (veya esmolol), PTU 500-1000 mg, 1 saat sonra Lugol, hidrokortizon 300 mg, parasetamol ve soğutma, pnömoni tedavisi, yoğun bakım.")),
 ],
 [ATA16, BWS, UTD("Thyroid storm", "thyroid storm treatment")])

# ---------------------------------------------------------------- Miksödem koma
konu("miksodem-koma", "Miksödem koma", CH, "ATA 2014 hipotiroidi kılavuzu",
 ["Uzun süreli, tedavi edilmemiş hipotiroidinin dekompanzasyonu: bilinç bozukluğu, hipotermi, bradikardi, hipoventilasyon (hiperkapni), hiponatremi, hipoglisemi.",
  "Genellikle yaşlı kadın, kış ayları, tetikleyici (enfeksiyon, soğuk, sedatif, opioid, cerrahi, ilaç kesilmesi).",
  "Önce hidrokortizon 100 mg IV 8 saatte bir (eşlik eden adrenal yetmezlik dışlanana kadar).",
  "IV levotiroksin yüklemesi 200-400 µg, sonra 50-100 µg/gün IV (yaşlı ve kalp hastasında düşük doz) [T].",
  "Destek: havayolu ve ventilasyon, pasif ısıtma, hiponatremi ve hipoglisemi tedavisi."],
 [
  B("tedavi", "Tanı ve tedavi", 3,
    li("Tedavi öncesi TSH, serbest T4 ve kortizol al; sonucu bekleme.",
       "Levotiroksin: 200-400 µg IV yükleme (yaşlı, koroner hastalık veya düşük ağırlıkta alt uç), sonra 1,6 µg/kg/gün tam dozun %75'i IV.",
       "Bazı uzmanlar ek olarak düşük doz T3 (liotironin 5-20 µg yükleme, sonra 2,5-10 µg 8 saatte bir) önerir [T].",
       "Hipotermide aktif dış ısıtma vazodilatasyonla kollaps yapabilir; pasif ısıtma tercih edilir.",
       "Hiponatremide sıvı kısıtlaması; ağırsa hipertonik salin.",
       "Sedatif ve opioidlerden kaçın; ilaç metabolizması yavaştır.",
       refs=["ata14"])),
  enteresan(
    "'Miksödem koma' adına rağmen hastaların çoğu komada değil, letarjik veya konfüzedir; tanıyı koymak için komayı beklememek gerekir."),
  hatirlatma(
    "Önce hidrokortizon.",
    "IV levotiroksin yükleme.",
    "Pasif ısıtma.",
    "Ventilasyon desteği."),
  sinav(
    "Miksödem komada hiponatremi SIADH benzeri mekanizmayla gelişir.",
    "Hipotiroidide EKG: bradikardi, düşük voltaj, perikardiyal efüzyon."),
  pratik(
    "Hipotermik, bradikardik ve konfüze yaşlı hastanın boynunda tiroidektomi skarı ara; ilaç kullanımını sor.",
    "Yüksek doz tiroid hormonu sırasında monitörde iskemi ve aritmi izle."),
  vakalar(
    vaka("Kurgu vaka", "78 yaşında kadın, kışın evde letarjik bulunmuş; vücut ısısı 34,2, nabız 44, Na 124, PCO2 62. Levotiroksini aylardır kullanmıyor.",
         "Tedavi?",
         "Miksödem koma: hidrokortizon 100 mg IV, levotiroksin 200 µg IV yükleme (yaşlı), NIV veya entübasyon, pasif ısıtma, hiponatremi ve glukoz izlemi, enfeksiyon taraması.")),
 ],
 [ATA14, UTD("Myxedema coma", "myxedema coma")])

# ---------------------------------------------------------------- Feokromositoma krizi
konu("feokromositoma-krizi", "Feokromositoma krizi", CH, "Endocrine Society 2014",
 ["Paroksismal veya sürekli ağır hipertansiyon, baş ağrısı, terleme, çarpıntı; kardiyomiyopati, aritmi, pulmoner ödem, şok olabilir.",
  "Tetikleyiciler: beta bloker (alfa blokaj olmadan), metoklopramid, glukokortikoidler, anestezi, cerrahi, tümöre bası.",
  "Alfa blokaj olmadan beta bloker verme (karşılanmamış alfa etkisi krizi kötüleştirir).",
  "Hipertansif kriz: fentolamin 1-5 mg IV (tekrarlanabilir), nitroprusid, nikardipin veya klevidipin; magnezyum sülfat yardımcı.",
  "Tanı: plazma serbest veya idrar fraksiyone metanefrinleri."],
 [
  B("tedavi", "Tedavi", 3,
    tb(["Durum", "Tedavi"],
       ["Hipertansif kriz", "Fentolamin 1-5 mg IV bolus, gerekirse tekrar veya infüzyon; alternatif nikardipin, klevidipin, nitroprusid; MgSO4 2-4 g [T]"],
       ["Taşiaritmi (alfa blokaj sonrası)", "Esmolol veya diğer beta blokerler"],
       ["Katekolamin kaynaklı kardiyomiyopati ve şok", "Destek, gerekirse mekanik dolaşım desteği; vazopressör ihtiyacı paradoks olarak artabilir"],
       refs=["feo14"]),
    li("Benzer tablo: kokain, amfetamin, MAO inhibitörü + tiramin, klonidin kesilmesi, hipoglisemi, tirotoksikoz, panik bozukluk.",
       "Kontrastlı BT güvenli kabul edilir; iyotlu kontrast artık kriz tetikleyicisi olarak görülmez.",
       refs=["feo14"])),
  enteresan(
    "Feokromositomanın 'onlar kuralı' (%10 bilateral, %10 malign, %10 ekstra-adrenal, %10 kalıtsal) artık geçerli değil; hastaların yaklaşık %30-40'ında kalıtsal bir mutasyon bulunur."),
  hatirlatma(
    "Önce alfa, sonra beta.",
    "Fentolamin 1-5 mg.",
    "Metoklopramid ve steroid tetikler.",
    "Metanefrinler."),
  sinav(
    "Klasik üçlü: baş ağrısı, terleme, çarpıntı.",
    "MEN 2A ve 2B, von Hippel-Lindau, nörofibromatozis tip 1 ile ilişkili.",
    "Preoperatif hazırlık: fenoksibenzamin veya doksazosin, sonra beta bloker."),
  pratik(
    "Ağır paroksismal hipertansiyonu olan genç hastada beta blokerle başlamadan önce feokromositomayı düşün.",
    "Kokain kullanımını da sor; tedavi yaklaşımı benzerdir (benzodiazepin, alfa bloker, beta blokerden kaçınma)."),
  vakalar(
    vaka("Kurgu vaka", "38 yaşında, baş ağrısı, çarpıntı ve terleme atakları; acilde KB 240/130, nabız 135. Bulantı için metoklopramid sonrası başlamış.",
         "Tedavi?",
         "Feokromositoma krizi şüphesi: metoklopramidi verme, fentolamin 1-5 mg IV (veya nikardipin), alfa blokaj sağlandıktan sonra taşikardiye beta bloker; plazma metanefrinleri, görüntüleme.")),
 ],
 [FEO, UTD("Pheochromocytoma and paraganglioma: Management", "pheochromocytoma crisis")])

# ---------------------------------------------------------------- Öglisemik DKA
konu("oglisemik-dka-sglt2", "Öglisemik DKA (SGLT2)", CH, "ADA/EASD/JBDS/AACE/DTS 2024",
 ["DKA glukoz < 250 mg/dL iken de olabilir: SGLT2 inhibitörleri (empagliflozin, dapagliflozin vb.), gebelik, açlık, alkol, düşük karbonhidrat diyeti.",
  "SGLT2 inhibitörü kullanan, kusan veya halsiz hastada glukoz normal olsa da keton ve kan gazı bak.",
  "Tedavi: DKA protokolü, ancak başlangıçtan itibaren dekstroz (%5-10) + insülin (hipoglisemisiz keton baskılaması).",
  "SGLT2 inhibitörünü kes; ameliyattan 3 gün önce (ertugliflozin 4 gün) kesilmesi önerilir.",
  "Tip 1 diyabette ve kalp yetmezliği tedavisinde de kullanıldığı için ilaç listesini mutlaka sor."],
 [
  B("tani", "Tanı ve tedavi", 3,
    li("Tanı: BHB ≥ 3 mmol/L, pH < 7,3 veya HCO3 < 18; glukoz normal veya hafif yüksek.",
       "Tetikleyiciler: cerrahi, akut hastalık, kusma, yetersiz beslenme, insülin dozunun azaltılması, alkol.",
       "Sıvı ve potasyum DKA'daki gibi; insülin 0,05-0,1 U/kg/saat ve glukozu 150-200 mg/dL'de tutacak kadar dekstroz.",
       "Keton ve asidoz düzelip hasta beslenene kadar insülini kesme.",
       refs=["dka24"])),
  enteresan(
    "SGLT2 inhibitörleri böbrekten glukoz atılımını artırarak kan şekerini düşük tutar; insülin gereksinimi azalır, glukagon artar ve keton üretimi glukoz yükselmeden başlar."),
  hatirlatma(
    "Glukoz normal olsa da DKA.",
    "SGLT2 inhibitörünü sor.",
    "Baştan dekstroz + insülin.",
    "Cerrahi öncesi 3 gün kes."),
  sinav(
    "Gebelikte DKA daha düşük glukoz düzeylerinde gelişebilir.",
    "Öglisemik DKA'da idrar ketonu düşük çıkabilir; serum BHB ölç."),
  pratik(
    "Kalp yetmezliği nedeniyle dapagliflozin kullanan ve ameliyat sonrası kusan hastada kan gazı ve keton iste.",
    "Taburculukta hastaya hastalık günlerinde SGLT2 inhibitörünü geçici bırakmasını öğret."),
  vakalar(
    vaka("Kurgu vaka", "Empagliflozin kullanan tip 2 diyabetik, laparoskopik kolesistektomi sonrası 2. gün kusma ve takipne; glukoz 182, pH 7,15, HCO3 9, BHB 5,4.",
         "Tedavi?",
         "Öglisemik DKA: empagliflozini kes, izotonik sıvı + potasyum, insülin 0,05-0,1 U/kg/saat ve başlangıçtan %10 dekstroz; keton ve pH düzelene kadar devam.")),
 ],
 [DKA, UTD("Euglycemic diabetic ketoacidosis", "euglycemic diabetic ketoacidosis SGLT2")])

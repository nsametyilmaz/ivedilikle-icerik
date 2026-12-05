from yazim import *
from kaynakca import UTD
from kaynakca_obs import *

CH = "obstetri-ve-jinekoloji"

# ---------------------------------------------------------------- Ektopik
konu("ektopik-gebelik", "Ektopik gebelik", CH, "ACOG 2018 + NICE NG126",
 ["Doğurganlık çağındaki her kadında karın ağrısı, vajinal kanama veya senkopta gebelik testi yap.",
  "Pozitif test + intrauterin gebelik görülmüyor = bilinmeyen lokalizasyonlu gebelik; ektopik dışlanana kadar dikkat.",
  "Hemodinamik instabilite + serbest sıvı (Morison poşu dahil): acil cerrahi, beklemeden kadın doğum.",
  "Ayrımsal β-hCG zonu (TVUSG'de intrauterin gebeliğin görülmesi beklenen düzey) yaklaşık 3500 mIU/mL; tek değer ektopiği ne koyar ne dışlar.",
  "Stabil hastada seçenekler: bekleme, metotreksat (50 mg/m² IM), laparoskopi. Rh negatifse anti-D (12 hafta altında NICE bazı durumlarda gerekmez der [T])."],
 [
  B("mtx", "Metotreksat", 3,
    formul("mtx", "Metotreksat tek doz (50 mg/m²)",
           [gir("boy", "Boy", "cm", 165, 120, 200, 1), gir("kg", "Ağırlık", "kg", 65, 30, 200, 1)],
           [cik("Vücut yüzey alanı (Mosteller)", "sqrt(boy*kg/3600)", "m²", 2), cik("Metotreksat dozu", "50*sqrt(boy*kg/3600)", "mg IM", 0)],
           note="Uygun aday: stabil, rüptür yok, β-hCG < 5000 (NICE < 1500 ideal), kitle < 35 mm, fetal kalp atımı yok, izleme uyumlu, KC/böbrek/kan sayımı normal. 4. ve 7. günde β-hCG; %15 düşmezse ikinci doz."),
    tb(["Bulgular", "Olasılık"],
       ["Boş uterus + adneksiyel kitle (halka işareti)", "Ektopik yüksek"],
       ["Boş uterus + serbest ekojenik sıvı", "Rüptür olası"],
       ["İntrauterin gebelik kesesi + yolk sac", "Ektopik olasılığı çok düşük (heterotopik: IVF'de 1/100'e kadar)"],
       refs=["acogekt18", "niceng126"])),
  enteresan(
    "Ektopik gebeliklerin %95'i tubadadır, ama gebelik over, serviks, sezaryen skarı ve hatta karın içinde de yerleşebilir; abdominal gebeliklerde nadiren canlı doğum bildirilmiştir."),
  hatirlatma(
    "Her doğurganlık çağı kadına test.",
    "Instabil + sıvı = ameliyathane.",
    "MTX 50 mg/m².",
    "Rh negatifse anti-D."),
  sinav(
    "En önemli risk faktörleri: geçirilmiş ektopik, tubal cerrahi, PID, rahim içi araç ile gebelik, IVF.",
    "β-hCG normal gebelikte 48 saatte en az yaklaşık %35-50 artar.",
    "Metotreksat sonrası 'ayrılma ağrısı' olabilir; rüptürden ayırt et."),
  pratik(
    "Acilde POCUS ile Morison poşunda sıvı görmek kararı hızlandırır.",
    "Metotreksat alan hastaya folik asit, NSAİİ ve alkolden kaçınmasını söyle."),
  vakalar(
    vaka("Kurgu vaka", "28 yaşında kadın, 7 haftalık amenore, sol alt kadran ağrısı ve senkop; KB 80/50, nabız 125; POCUS'ta Morison poşunda sıvı.",
         "Yaklaşım?",
         "Rüptüre ektopik gebelik: iki geniş damar yolu, kan grubu ve çapraz karşılaştırma, kan ürünü (masif transfüzyon protokolü gerekebilir), acil kadın doğum ve ameliyathane; Rh negatifse anti-D.")),
 ],
 [ACOG_EKT, NICE_EKT, UTD("Ectopic pregnancy: Clinical manifestations and diagnosis", "ectopic pregnancy")])

# ---------------------------------------------------------------- Erken gebelik kanaması
konu("erken-gebelik-kanamasi", "Erken gebelik kanaması", CH, "NICE NG126",
 ["İlk trimesterde kanama yaygındır (%20-40); yarısı düşükle sonuçlanır.",
  "Ayırıcı tanı: ektopik gebelik (önce dışla), düşük (tehdit, kaçınılmaz, inkomplet, komplet, missed), mol gebelik, servikal neden.",
  "Kanama ve servikal os'ta doku: halka forsepsiyle çıkarmak vagal şoku (servikal şok) düzeltir.",
  "Rh negatif kadına cerrahi veya ilaçla boşaltma yapılırsa anti-D; NICE'a göre yalnız tıbbi tedavi ve tehdit düşükte 12 haftadan önce gerekmez [T].",
  "Ağır kanamada misoprostol veya cerrahi (vakum aspirasyon) kararı kadın doğumla."],
 [
  B("tip", "Düşük tipleri", 3,
    tb(["Tip", "Os", "USG", "Yaklaşım"],
       ["Tehdit", "Kapalı", "Canlı gebelik", "Gözlem; kanama artarsa başvuru"],
       ["Kaçınılmaz", "Açık", "Gebelik ürünü uterusta", "Bekleme, misoprostol veya cerrahi"],
       ["İnkomplet", "Açık", "Kalıntı", "Bekleme, misoprostol veya cerrahi"],
       ["Komplet", "Kapalı", "Boş uterus", "β-hCG takibi (ektopik dışlanmadıysa)"],
       ["Missed (gecikmiş)", "Kapalı", "Fetal kalp atımı yok", "Bekleme, misoprostol (± mifepriston) veya cerrahi"],
       refs=["niceng126"]),
    li("Fetal kalp atımı olmadığını söylemek için: CRL ≥ 7 mm veya ortalama kese çapı ≥ 25 mm ve embriyo yok (TVUSG); sınırdaysa 7-14 gün sonra tekrar.",
       "Mol gebelik: çok yüksek β-hCG, şiddetli bulantı-kusma, erken preeklampsi, 'kar fırtınası' görünümü.",
       refs=["niceng126"])),
  enteresan(
    "Klinik olarak tanınan gebeliklerin yaklaşık %10-15'i düşükle sonuçlanır; bunların çoğu fetüste kromozom anomalisine bağlıdır ve annenin yaptığı bir şeyle ilgili değildir. Hastaya bunu söylemek suçluluk duygusunu azaltır."),
  hatirlatma(
    "Önce ektopiği dışla.",
    "Os'taki dokuyu çıkar.",
    "Anti-D kararı.",
    "Duygusal destek."),
  sinav(
    "Tehdit düşükte os kapalı ve fetüs canlıdır.",
    "Servikal şok: os'ta sıkışmış dokuya bağlı bradikardi ve hipotansiyon."),
  pratik(
    "Spekulum muayenesi kanamanın kaynağını ve os durumunu hızla gösterir.",
    "Taburcu ederken ağır kanama (saatte bir pedi 2 saat boyunca dolduran), ateş ve şiddetli ağrıda dönmesini söyle."),
  vakalar(
    vaka("Kurgu vaka", "9 haftalık gebe, yoğun kanama ve kramp; nabız 52, KB 85/50; spekulumda os'ta doku.",
         "Yaklaşım?",
         "Servikal şok: halka forseps ile dokuyu çıkar (bradikardi düzelir), IV sıvı, hemogram ve kan grubu, Rh negatifse anti-D, kadın doğum.")),
 ],
 [NICE_EKT, UTD("Pregnancy loss (miscarriage): Clinical presentations, diagnosis, and initial evaluation", "miscarriage")])

# ---------------------------------------------------------------- Preeklampsi
konu("preeklampsi-ve-eklampsi", "Preeklampsi ve eklampsi", CH, "ISSHP 2021 + ACOG 2020 + Magpie",
 ["Preeklampsi: 20. haftadan sonra yeni hipertansiyon (≥ 140/90) + proteinüri veya organ hasarı (böbrek, karaciğer, nörolojik, hematolojik, uteroplasental).",
  "Postpartum 6 haftaya kadar gelişebilir; postpartum baş ağrısı ve hipertansiyonda düşün.",
  "Ağır hipertansiyon (≥ 160/110) 15 dakika içinde doğrulanırsa 30-60 dakika içinde tedavi: labetalol IV, nifedipin oral veya hidralazin IV.",
  "Magnezyum sülfat eklampsi önleme ve tedavisinde ilk seçenek: 4 g IV yükleme (15-20 dk), 1 g/saat infüzyon (24 saat).",
  "Kesin tedavi doğumdur; zamanlamayı kadın doğum belirler."],
 [
  B("mg", "Magnezyum ve antihipertansif", 3,
    tb(["İlaç", "Doz", "Not"],
       ["Magnezyum sülfat", "4 g IV 15-20 dk (bazı protokoller 6 g), ardından 1 g/saat (2 g/saat)", "Nöbet tekrarlarsa 2 g ek bolus"],
       ["Labetalol", "20 mg IV, sonra 40, 80, 80 mg her 10 dk (en çok 300 mg)", "Astım ve bradikardide kaçın"],
       ["Nifedipin (hızlı salım)", "10-20 mg oral, 20-30 dk'da tekrar", "Dil altı değil"],
       ["Hidralazin", "5-10 mg IV, 20 dk'da tekrar", "Hipotansiyon"],
       refs=["acoght20", "isshp21", "magpie"]),
    li("Magnezyum toksisitesi: patella refleksi kaybı (≈ 7-10 mEq/L), solunum depresyonu, arrest. Antidot: kalsiyum glukonat 1 g IV (%10, 10 mL).",
       "Böbrek yetmezliğinde idame dozunu azalt; idrar çıkışı ve refleksleri saatlik izle.",
       "Hedef KB yaklaşık 140-150/90-100; aşırı düşürme fetüse zararlı.",
       refs=["acoght20"])),
  enteresan(
    "Magpie çalışmasında 33 ülkeden 10.000'den fazla preeklamptik kadında magnezyum sülfat eklampsi riskini yaklaşık yarıya indirdi; ucuz bir ilacın dünya çapında anne ölümlerini azaltmasının en güzel örneklerinden biridir."),
  hatirlatma(
    "≥ 160/110: 30-60 dk içinde tedavi.",
    "Mg 4 g + 1 g/saat.",
    "Antidot kalsiyum glukonat.",
    "Postpartum da olur."),
  sinav(
    "Eklamptik nöbette fenitoin veya diazepam değil magnezyum sülfat birinci seçenektir.",
    "Proteinüri artık preeklampsi tanısı için zorunlu değildir.",
    "PRES: eklampside görülen posterior beyin ödemi."),
  pratik(
    "20. haftadan sonraki her gebede baş ağrısı, görme bozukluğu veya epigastrik ağrıda KB ve idrar proteinine bak.",
    "Eklamptik nöbet sırasında hastayı sol yan yatır, havayolunu koru, magnezyumu başlat, sonra kadın doğum."),
  vakalar(
    vaka("Kurgu vaka", "34 haftalık gebe, baş ağrısı ve görme bulanıklığı; KB 172/114 (15 dk sonra 168/112), proteinüri ++.",
         "Yaklaşım?",
         "Ağır özellikli preeklampsi: labetalol 20 mg IV (veya nifedipin oral), magnezyum sülfat 4 g yükleme + 1 g/saat, fetal izlem, HELLP tetkikleri, kadın doğumla doğum planı.")),
 ],
 [ISSHP, ACOG_HT, MAGPIE, UTD("Preeclampsia: Antepartum management and timing of delivery", "preeclampsia severe features")])

# ---------------------------------------------------------------- HELLP
konu("hellp", "HELLP sendromu", CH, "Haram 2009 (BMC) + ACOG 2020",
 ["HELLP: hemoliz, karaciğer enzim yüksekliği, düşük trombosit; preeklampsinin ağır bir şeklidir ama %15-20'sinde hipertansiyon veya proteinüri yoktur.",
  "Sağ üst kadran veya epigastrik ağrı, bulantı, halsizlik: 'gastrit' sanılıp kaçırılabilir.",
  "Tedavi: magnezyum sülfat, KB kontrolü, doğum (34. haftadan önce kortikosteroid ile akciğer olgunlaşması değerlendirilir).",
  "Ölümcül komplikasyonlar: karaciğer subkapsüler hematomu ve rüptürü, DİK, plasenta dekolmanı, AKI.",
  "Ayırıcı: gebeliğin akut yağlı karaciğeri (hipoglisemi, belirgin koagülopati), TTP/HÜS."],
 [
  B("tani", "Tanı (Tennessee ölçütleri)", 3,
    tb(["Ölçüt", "Değer"],
       ["Hemoliz", "LDH ≥ 600 U/L, şistositler, bilirubin ≥ 1,2 mg/dL"],
       ["Karaciğer", "AST veya ALT ≥ 70 U/L (normalin 2 katı)"],
       ["Trombosit", "< 100.000/mm³"],
       refs=["hellprev"]),
    li("Trombosit < 50.000 ve sezaryen planlanıyorsa trombosit transfüzyonu (bazı merkezler < 50.000'de) [T].",
       "Şiddetli sağ üst kadran ağrısı veya şok: karaciğer hematomu için USG veya BT.",
       refs=["hellprev", "acoght20"])),
  enteresan(
    "HELLP adını 1982'de Louis Weinstein verdi; adın İngilizcedeki 'help' (yardım) kelimesine benzemesi, durumun aciliyetini hatırlatan bir tesadüftür."),
  hatirlatma(
    "Hemoliz, KC, trombosit.",
    "Hipertansiyon olmayabilir.",
    "Mg + doğum.",
    "Karaciğer rüptürüne dikkat."),
  sinav(
    "HELLP en sık 27-37. haftalar arasında, %30'a kadarı postpartum dönemde görülür.",
    "Gebeliğin akut yağlı karaciğeri: hipoglisemi ve uzamış PT belirgin."),
  pratik(
    "Üçüncü trimester gebede epigastrik ağrıda antiasit verip göndermeden önce hemogram ve karaciğer enzimlerine bak.",
    "Laboratuvarı birkaç saatte bir tekrarla; hızla kötüleşebilir."),
  vakalar(
    vaka("Kurgu vaka", "32 haftalık gebe, epigastrik ağrı, KB 145/95; trombosit 68.000, AST 240, LDH 820.",
         "Yaklaşım?",
         "HELLP: magnezyum sülfat, antihipertansif gerekirse, kortikosteroid (akciğer olgunlaşması), kadın doğum ile doğum planı, koagülasyon ve DİK takibi.")),
 ],
 [HELLP_REV, ACOG_HT, UTD("HELLP syndrome (hemolysis, elevated liver enzymes, and low platelets)", "HELLP syndrome")])

# ---------------------------------------------------------------- Acil doğum
konu("acil-dogum", "Acil doğum", CH, "NICE NG235 + ERC 2025 Yenidoğan",
 ["Acilde doğum genellikle hızlıdır ve sorunsuz geçer; ekip, yenidoğan canlandırma malzemesi ve ısıtıcı hazırla.",
  "Başın kontrollü doğumu, kordon dolanmasını kontrol et; omuz distosisinde HELPERR yaklaşımı.",
  "Doğum sonrası bebeği kurula, ısıt; iyi durumdaysa kordon klempini en az 60 saniye geciktir.",
  "Aktif üçüncü evre: oksitosin 10 U IM, kontrollü kordon traksiyonu; plasenta ve uterus tonusunu kontrol et.",
  "Kordon sarkması: prezente kısmı elle yukarı it, diz-göğüs pozisyonu, acil sezaryen; kordonu elle tutma."],
 [
  B("distosi", "Omuz distosisi (HELPERR)", 3,
    tb(["Adım", "Uygulama"],
       ["H (Help)", "Yardım çağır (kadın doğum, pediatri)"],
       ["E (Evaluate episiotomy)", "Epizyotomiyi değerlendir"],
       ["L (Legs)", "McRoberts: bacakları karına doğru büktür"],
       ["P (Pressure)", "Suprapubik bası (fundal bası yok)"],
       ["E (Enter)", "İç manevralar: Rubin, Woods vida"],
       ["R (Remove)", "Arka kolu çıkar"],
       ["R (Roll)", "Dört ayak pozisyonu (Gaskin)"],
       refs=["niceng235"]),
    li("'Kaplumbağa işareti': baş doğduktan sonra perineye geri çekilir.",
       "Fundal bası omuz distosisinde kontrendikedir.",
       refs=["niceng235"])),
  B("yenidogan", "Yenidoğan", 2,
    tb(["Durum", "Yaklaşım"],
       ["İyi tonus, ağlıyor", "Anneye ten tene, kurula, ısıt"],
       ["Solunum yok veya yetersiz", "Hava yolunu aç, 5 şişirme solunumu (term için oda havası), sonra ventilasyon"],
       ["Nabız < 60/dk (etkin ventilasyona rağmen)", "Göğüs basısı 3:1, oksijeni artır"],
       refs=["erc25nls"]),
    li("APGAR 1. ve 5. dakikada; canlandırma kararlarını APGAR beklemeden ver.",
       refs=["erc25nls"])),
  enteresan(
    "McRoberts manevrası adını 1980'lerde onu yaygınlaştıran Teksaslı kadın doğum uzmanı William McRoberts'tan alır; basit bir bacak pozisyonu omuz distosisi vakalarının yarısından fazlasını çözer."),
  hatirlatma(
    "Malzemeyi ve ısıtıcıyı hazırla.",
    "McRoberts + suprapubik bası.",
    "Kordonu 60 sn sonra klemple.",
    "Oksitosin 10 U IM."),
  sinav(
    "Omuz distosisinin en sık komplikasyonu brakiyal pleksus yaralanmasıdır (Erb-Duchenne).",
    "Kordon sarkmasında prezente kısmı yukarı itmek kordon basısını önler."),
  pratik(
    "Doğum sonrası anne kanamasını yakından izle; uterus masajı ve oksitosin hazır olsun.",
    "Prematüre bebekte (< 32 hafta) plastik poşet veya sargı ile ısı kaybını önle."),
  vakalar(
    vaka("Kurgu vaka", "Acile gelen multipar gebe, baş görünüyor; baş doğuyor ve geri çekiliyor, omuzlar takılıyor.",
         "Yaklaşım?",
         "Omuz distosisi: yardım çağır, McRoberts + suprapubik bası; başarısızsa iç manevralar ve arka kol; fundal bası yok; yenidoğan canlandırmaya hazır ol.")),
 ],
 [NICE_DOGUM, ERC_NLS, UTD("Shoulder dystocia: Intrapartum diagnosis, management, and outcome", "emergency delivery shoulder dystocia")])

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

# Üst ve alt GİS kanaması: yazim/gis_kanama.py (10 Ara 2026)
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

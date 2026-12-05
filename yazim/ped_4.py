from yazim import *
from kaynakca import UTD
from kaynakca_ped import *

CH = "pediatri"

# ---------------------------------------------------------------- Sedasyon
konu("pediatrik-sedasyon", "Pediatrik sedasyon", CH, "AAP/AAPD 2019 + ACEP 2014",
 ["Önce ilaçsız yöntemler ve analjezi: ebeveyn varlığı, dikkat dağıtma, lokal anestezi, intranazal fentanil.",
  "Ketamin acilde çocuk sedasyonunda en sık ve güvenli seçenektir: IV 1-1,5 mg/kg, IM 4-5 mg/kg; havayolu refleksleri ve solunum korunur.",
  "Açlık süresi sedasyonu geciktirmek için tek başına neden değildir (ACEP); aspirasyon riski çok düşüktür.",
  "Hazırlık: monitör (SpO₂, kapnografi), yaşa uygun havayolu malzemesi, aspiratör, oksijen, deneyimli ikinci kişi.",
  "Taburculuk: başlangıç bilinç düzeyine dönüş, yardımsız oturma (yaşa uygun), sıvı alabilme."],
 [
  B("ilac", "İlaçlar", 3,
    tb(["İlaç", "Doz", "Not"],
       ["Ketamin IV", "1-1,5 mg/kg, gerekirse 0,5 mg/kg ek", "Kusma (%10), laringospazm (nadir), çıkış ajitasyonu"],
       ["Ketamin IM", "4-5 mg/kg", "Damar yolu yokken"],
       ["Midazolam intranazal", "0,2-0,3 mg/kg (en çok 10 mg)", "Anksiyoliz, kısa işlemler"],
       ["Fentanil intranazal", "1,5 µg/kg (en çok 100 µg)", "Analjezi (kırık, yanık)"],
       ["Propofol", "1 mg/kg, sonra 0,5 mg/kg", "Analjezi yok; hipotansiyon, apne"],
       ["Ketofol", "Ketamin + propofol 0,5 + 0,5 mg/kg", "Daha az kusma"],
       ["Azot protoksit (%50-70)", "İnhaler", "Kısa işlemler, > 4 yaş"],
       refs=["aapsed19", "acepsed14"]),
    li("Ketamin kontrendikasyonları: 3 aydan küçük (göreceli), aktif solunum yolu enfeksiyonu (laringospazm), psikoz, ağır kardiyovasküler hastalık.",
       "Laringospazm: çene itme, larenks çentiğine bası (Larson noktası), pozitif basınçlı O₂; düzelmezse düşük doz süksinilkolin.",
       "Ondansetron ketamin ilişkili kusmayı azaltır.",
       refs=["aapsed19"])),
  enteresan(
    "Ketamin 1960'larda Vietnam savaşında sahada kullanılan bir anestezik olarak yaygınlaştı; çocuklarda halüsinasyon ve kabus gibi çıkış reaksiyonları erişkinlere göre çok daha azdır."),
  hatirlatma(
    "Önce analjezi.",
    "Ketamin IV 1-1,5, IM 4-5 mg/kg.",
    "Kapnografi.",
    "Açlık kural değil."),
  sinav(
    "Ketamin disosiyatif bir ajandır; nistagmus normaldir.",
    "Sedasyon derinlikleri: minimal, orta, derin, genel anestezi."),
  pratik(
    "İntranazal ilaçlar için atomizer kullan, iki burun deliğine böl; damar yolu gerekmeden hızlı etki.",
    "Sedasyon öncesi ebeveyne kusma ve çıkış ajitasyonu olasılığını anlat."),
  vakalar(
    vaka("Kurgu vaka", "5 yaşında, 18 kg, alında 4 cm kesi; çok huzursuz, damar yolu yok.",
         "Seçenek?",
         "Ketamin IM 4-5 mg/kg (72-90 mg) veya intranazal midazolam 0,3 mg/kg (5,4 mg) + lokal anestezi; monitör, havayolu malzemesi hazır.")),
 ],
 [AAP_SED, ACEP_SED, UTD("Procedural sedation in children: Selection of medications", "pediatric procedural sedation ketamine")])

# ---------------------------------------------------------------- Yabancı cisim
konu("cocukta-yabanci-cisim-yutma-kulak-burun", "Çocukta yabancı cisim (yutma, kulak, burun)", CH, "NASPGHAN 2015 + Poison Control düğme pil rehberi",
 ["Düğme pil özofagusta = acil: 2 saat içinde mukozal yanık başlar; acil endoskopi.",
  "Düğme pil yutulduysa ve 12 saat geçmediyse, 1 yaş üstünde endoskopiye kadar bal (10 mL, 10 dakikada bir, en çok 6 doz) verilebilir.",
  "Birden fazla mıknatıs (veya mıknatıs + metal) barsak duvarlarını sıkıştırıp perforasyon yapar: acil gastroenteroloji/cerrahi.",
  "Özofagusta bozuk para: belirti yoksa 12-24 saat içinde çıkarılır; salya, yutamama veya solunum belirtisi varsa acil.",
  "Kulakta canlı böcek: önce lidokain veya mineral yağ ile öldür, sonra çıkar. Burunda pil veya mıknatıs: acil çıkar (septum nekrozu)."],
 [
  B("goruntu", "Grafi ve karar", 3,
    tb(["Cisim", "Yer", "Karar"],
       ["Düğme pil", "Özofagus", "Acil endoskopi (< 2 saat)"],
       ["Düğme pil", "Mide ve ötesi", "Belirti yoksa ve > 5 yaşsa, pil < 20 mm ise izlem; aksi halde endoskopi [T]"],
       ["Çoklu mıknatıs", "Herhangi", "Acil gastroenteroloji/cerrahi"],
       ["Sivri cisim", "Özofagus veya mide", "Endoskopi"],
       ["Bozuk para", "Özofagus", "Belirtisizse 24 saat içinde; belirtiliyse acil"],
       ["Bozuk para", "Mide", "İzlem; 2-4 haftada geçmezse endoskopi"],
       ["Gıda tıkanması", "Özofagus", "Salyasını yutamıyorsa acil endoskopi"],
       refs=["naspghanfb", "ncpcbattery"]),
    li("Düğme pil AP grafide 'çift halka' veya 'hale', lateralde basamak görünümü verir; parayla karıştırma.",
       "Burunda yabancı cisim: 'anne öpücüğü' (karşı burun deliği kapalıyken ağızdan kısa güçlü üfleme) veya ambu ile pozitif basınç.",
       "Kulakta pil: sıvı damlatma yok, hemen çıkar.",
       refs=["naspghanfb", "ncpcbattery"])),
  enteresan(
    "20 mm'lik lityum düğme pil özofagusta sıkıştığında, çevredeki dokuda hidroksit oluşturarak 2 saat içinde ciddi yanık yapabilir; balın koruyucu bir tabaka oluşturduğu hayvan çalışmaları sonrası ilk yardım önerilerine girdi."),
  hatirlatma(
    "Pil özofagusta: < 2 saat.",
    "Bal: > 1 yaş, ≤ 12 saat.",
    "Çoklu mıknatıs: acil.",
    "Böceği önce öldür."),
  sinav(
    "Özofagusun en sık takılma yeri krikofaringeal bölgedir (üst özofagus sfinkteri).",
    "Düğme pil burunda septum perforasyonu yapabilir."),
  pratik(
    "Ne yuttuğu bilinmeyen çocukta boyun-göğüs-karın grafisini tek filmde çek; pil şüphesinde büyütüp kenarı incele.",
    "Endoskopi beklerken çocuğu aç tut (bal hariç)."),
  vakalar(
    vaka("Kurgu vaka", "2 yaşında çocuk, 1 saat önce kumanda pilini yutmuş olabilir; salya artışı var, grafide üst özofagusta çift halkalı yuvarlak opasite.",
         "Yaklaşım?",
         "Özofagusta düğme pil: bal 10 mL 10 dakikada bir, acil endoskopi (< 2 saat); hiçbir şey kusturma.")),
 ],
 [NASPGHAN_YC, NCPC_PIL, UTD("Foreign bodies of the esophagus and gastrointestinal tract in children", "button battery ingestion")])

# ---------------------------------------------------------------- Yenidoğan acilleri
konu("yenidogan-acilleri", "Yenidoğan acilleri", CH, "THE MISFITS + AAP 2022 bilirubin",
 ["Ağır hasta yenidoğanda ayırıcı tanı için 'THE MISFITS': Travma (istismar), Heart (kalp), Endokrin, Metabolik, Inborn errors (doğumsal metabolik), Sepsis, Formül hataları, Intestinal felaketler, Toksinler, Seizure (nöbet).",
  "Sepsis şüphesinde beklemeden ampisilin + gentamisin (veya sefotaksim/seftazidim) ± asiklovir.",
  "Duktusa bağımlı kalp hastalığı (ilk 2 hafta, siyanoz veya şok, kalp yetmezliği): prostaglandin E1 infüzyonu; apne riski.",
  "Hipoglisemi: %10 dekstroz 2 mL/kg; konjenital adrenal hiperplazide (tuz kaybı) hidrokortizon.",
  "İlk 24 saatte sarılık her zaman patolojiktir; bilirubin eşikleri gebelik haftası ve risk faktörlerine göre (AAP 2022)."],
 [
  B("misfits", "Hızlı yaklaşım", 3,
    tb(["Durum", "İpucu", "İlk tedavi"],
       ["Sepsis", "Ateş veya hipotermi, beslenememe, letarji", "Ampisilin 50 mg/kg + gentamisin 4-5 mg/kg; HSV şüphesinde asiklovir 20 mg/kg"],
       ["Duktusa bağımlı kalp", "Hiperoksi testine yanıtsız siyanoz, femoral nabız zayıf, şok", "Alprostadil (PGE1) 0,05-0,1 µg/kg/dk [T]; apneye hazırlık"],
       ["Hipoglisemi", "Titreme, letarji, nöbet", "%10 dekstroz 2 mL/kg"],
       ["KAH (tuz kaybı)", "Kusma, şok, hiponatremi, hiperkalemi, belirsiz genitalya", "SF, hidrokortizon 25-50 mg/m² (≈ 12,5-25 mg)"],
       ["Doğumsal metabolik hastalık", "Hiperamonyemi, asidoz, ketonüri, açıklanamayan ensefalopati", "Beslenmeyi kes, %10 dekstroz, metabolik merkez"],
       ["Malrotasyon-volvulus", "Safralı kusma", "NG, sıvı, acil cerrahi"],
       ["Nekrotizan enterokolit", "Prematüre, distansiyon, kanlı dışkı", "NG, antibiyotik, cerrahi"],
       refs=["misfits"]),
    li("Bilirubin: yenidoğan sarılığında fototerapi eşiğini AAP 2022 eğrilerinden belirle; ilk 24 saatte sarılık, hızlı artış veya nörolojik bulguda acil.",
       "Akut bilirubin ensefalopatisi: letarji, hipotoni, tiz ağlama, opistotonus: acil kan değişimi.",
       refs=["aapbili22"])),
  enteresan(
    "Fototerapi, 1950'lerde İngiltere'de bir hemşirenin güneş ışığı alan pencere kenarındaki bebeklerin sarılığının azaldığını fark etmesiyle keşfedildi."),
  hatirlatma(
    "THE MISFITS.",
    "Sepsis: ampisilin + gentamisin.",
    "Siyanoz + şok: PGE1.",
    "Safralı kusma: volvulus."),
  sinav(
    "Yenidoğanda siyanoz + şok + ilk 2 hafta: duktus kapanması ile ortaya çıkan kalp hastalığı (sol kalp tıkanıklığı, ör. hipoplastik sol kalp, koarktasyon).",
    "Fizyolojik sarılık ilk 24 saatten sonra başlar."),
  pratik(
    "Ağır hasta yenidoğanda kan şekerine ilk dakikalarda bak.",
    "Annenin gebelik ve doğum bilgilerini (GBS, uzun süren membran rüptürü, HSV) sor."),
  vakalar(
    vaka("Kurgu vaka", "10 günlük bebek, beslenememe ve gri renk; femoral nabızlar zayıf, karaciğer büyük, SpO₂ ölçülemiyor.",
         "Yaklaşım?",
         "Duktusa bağımlı sol kalp tıkanıklığı şüphesi (ör. koarktasyon): PGE1 infüzyonu, havayolu hazırlığı (apne), sepsis tetkiki ve antibiyotik, kan şekeri, çocuk kardiyolojisi ve EKO.")),
 ],
 [MISFITS, AAP_BILI, UTD("Approach to the ill-appearing infant (younger than 90 days of age)", "neonatal emergencies")])

# ---------------------------------------------------------------- Pediatrik ilaç dozları
konu("pediatrik-ilac-dozlari", "Pediatrik ilaç dozları", CH, "ERC 2025 + APLS + ilaç kartları",
 ["Gerçek kilo bilinmiyorsa uzunluğa dayalı bant veya yaş formülü kullan; formül tahminleri bant kadar doğru değildir.",
  "Her dozu iki kez kontrol et; çocuk dozları erişkin üst sınırını geçmemelidir.",
  "Dozları mL olarak yaz ve sözel siparişte tekrar ettir (kapalı döngü iletişim).",
  "Resüsitasyon dozları için Pediatrik BLS/ALS konusundaki hesaplayıcıyı da kullan.",
  "İlaçlar sekmesinde her ilacın ayrıntılı kartı (doz, kontrendikasyon, etkileşim) vardır."],
 [
  B("kilo", "Kilo ve ekipman", 3,
    formul("pedkilo", "Yaşa göre kilo ve endotrakeal tüp",
           [gir("yas", "Yaş", "yıl", 4, 1, 12, 1)],
           [cik("Tahmini kilo (APLS)", "yas <= 5 ? 2*yas + 8 : 3*yas + 7", "kg", 0),
            cik("Kaflı tüp iç çapı (yaş/4 + 3,5)", "yas/4 + 3.5", "mm", 1),
            cik("Oral tüp derinliği (yaş/2 + 12)", "yas/2 + 12", "cm", 1)],
           note="1 yaş altında kilo ≈ (ay/2) + 4. Kaflı tüp, kafsızdan 0,5 mm küçük seçilir; yanında yarım boy küçük ve büyük tüp hazır tut.")),
  B("doz", "Sık acil dozlar", 3,
    formul("peddoz", "Sık kullanılan pediatrik dozlar",
           [gir("kg", "Ağırlık", "kg", 15, 2, 80, 0.5)],
           [cik("Parasetamol 15 mg/kg (en çok 1 g)", "min(15*kg, 1000)", "mg", 0),
            cik("İbuprofen 10 mg/kg (en çok 400 mg)", "min(10*kg, 400)", "mg", 0),
            cik("Adrenalin IM anafilaksi 0,01 mg/kg (en çok 0,5 mg)", "min(0.01*kg, 0.5)", "mg", 2),
            cik("Midazolam bukkal/IN 0,3 mg/kg (en çok 10 mg)", "min(0.3*kg, 10)", "mg", 1),
            cik("Lorazepam IV 0,1 mg/kg (en çok 4 mg)", "min(0.1*kg, 4)", "mg", 1),
            cik("Levetirasetam 60 mg/kg (en çok 4500 mg)", "min(60*kg, 4500)", "mg", 0),
            cik("Ketamin IV 1-2 mg/kg (üst)", "2*kg", "mg", 0),
            cik("Roküronyum 1 mg/kg", "kg", "mg", 0),
            cik("Seftriakson 50 mg/kg (en çok 2 g; menenjitte 100 mg/kg, en çok 4 g/gün)", "min(50*kg, 2000)", "mg", 0),
            cik("Deksametazon krup 0,6 mg/kg (en çok 16 mg)", "min(0.6*kg, 16)", "mg", 1),
            cik("Ondansetron 0,15 mg/kg (en çok 8 mg)", "min(0.15*kg, 8)", "mg", 1),
            cik("Salbutamol nebül", "kg < 20 ? 2.5 : 5", "mg", 1)],
           note="Dozlar tipik acil dozlarıdır; böbrek yetmezliği, yenidoğan ve özel durumlarda ilgili ilaç kartını ve kaynağı kontrol et [T]."),
    tb(["Durum", "İlaç ve doz"],
       ["Anafilaksi", "Adrenalin IM 0,01 mg/kg (1 mg/mL), en çok 0,5 mg; 5 dk'da tekrar"],
       ["Status epileptikus", "Midazolam bukkal 0,3 mg/kg veya IV lorazepam 0,1 mg/kg; sonra levetirasetam 60 mg/kg"],
       ["Hipoglisemi", "%10 dekstroz 2 mL/kg"],
       ["Hiperkalemi", "Kalsiyum glukonat %10 0,5 mL/kg (en çok 20 mL); salbutamol; insülin 0,1 U/kg + dekstroz"],
       ["SVT", "Adenozin 0,1 mg/kg (en çok 6 mg), sonra 0,2 mg/kg (en çok 12 mg)"],
       ["Opioid zehirlenmesi", "Nalokson 0,1 mg/kg (en çok 2 mg); bağımlı ergende düşük dozla başla"],
       refs=["erc25pls", "apls"])),
  enteresan(
    "Broselow bandı 1985'te iki acil hekimi tarafından geliştirildi; çocuğun boyu üzerinden kilo tahmini yaparak renk kodlu bölgelerde ilaç dozlarını ve ekipman boylarını tek bakışta gösterir."),
  hatirlatma(
    "Kilo: 2 × yaş + 8 (1-5), 3 × yaş + 7 (6-12).",
    "Tüp: yaş/4 + 3,5.",
    "Erişkin dozunu aşma.",
    "Çift kontrol."),
  sinav(
    "Çocuklarda en sık ilaç hatası 10 kat doz hatasıdır (ondalık nokta).",
    "Adrenalin IM anafilakside uyluk ön-dış yüzüne yapılır."),
  pratik(
    "Ondalık sayılarda başa sıfır koy (0,5 mg), sona sıfır koyma (5,0 değil 5).",
    "Ailenin bildiği güncel kiloyu sor; çoğu zaman en doğru bilgidir."),
  vakalar(
    vaka("Kurgu vaka", "6 yaşında, kilo bilinmiyor, anafilaksi.",
         "Doz?",
         "Tahmini kilo 3 × 6 + 7 = 25 kg; adrenalin IM 0,25 mg (1 mg/mL'den 0,25 mL) uyluk dış yüzüne, 5 dakikada yanıt yoksa tekrar.")),
 ],
 [ERC_PLS, APLS, UTD("Pediatric advanced life support (PALS)", "pediatric drug dosing emergency")])

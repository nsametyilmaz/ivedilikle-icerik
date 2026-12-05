from yazim import *
from kaynakca import UTD
from kaynakca_sok import EUTRAUMA
from kaynakca_travma import *

CH = "travma"

CRASH2 = K("crash2", "Effects of tranexamic acid on death, vascular occlusive events, and blood transfusion in trauma patients with significant haemorrhage (CRASH-2)", "CRASH-2 trial collaborators", "Lancet. 2010;376:23-32", 2010, "rct", "paid", "https://pubmed.ncbi.nlm.nih.gov/20554319/")
PROPPR = K("proppr", "Transfusion of plasma, platelets, and red blood cells in a 1:1:1 vs a 1:1:2 ratio (PROPPR)", "Holcomb JB, et al.", "JAMA. 2015;313(5):471-482", 2015, "rct", "paid", "https://pubmed.ncbi.nlm.nih.gov/25647203/")

# ---------------------------------------------------------------- Primer ve sekonder bakı
konu("primer-ve-sekonder-baki", "Primer ve sekonder bakı", CH, "ATLS 10. baskı + Avrupa travma kılavuzu 2023",
 ["Primer bakı: xABCDE; ölümcül olanı bulduğun anda tedavi et.",
  "x = dış kanama kontrolü (bası, turnike) havayolundan bile önce gelir.",
  "Primer bakıya ek: EKG, SpO2, EtCO2, kan gazı, FAST/eFAST, akciğer ve pelvis grafisi.",
  "Sekonder bakı yalnızca primer bakı tamamlanıp hasta stabilleşince: baştan ayağa muayene ve AMPLE öyküsü.",
  "Tersiyer bakı (24 saat içinde) atlanan yaralanmaları yakalar."],
 [
  B("primer", "Primer bakı (xABCDE)", 3,
    tb(["Adım", "Değerlendir", "Hemen yap"],
       ["x: ölümcül dış kanama", "Fışkıran kanama, ekstremite amputasyonu", "Doğrudan bası, turnike, hemostatik pansuman"],
       ["A: havayolu + servikal omurga", "Konuşabiliyor mu? Stridor, yüz yaralanması, GKS ≤ 8", "Çene itme, aspirasyon, havayolu; servikal koruma (manuel)"],
       ["B: solunum", "SS, SpO2, göğüs hareketi, solunum sesleri, eFAST", "O2; tansiyon pnömotoraks dekompresyonu; açık pnömotoraksa valfli örtü"],
       ["C: dolaşım", "Nabız, KB, kapiller dolum, FAST, pelvis", "İki geniş damar yolu (veya IO), kan, TXA, pelvik kuşak"],
       ["D: nörolojik", "GKS, pupiller, lateralizan bulgu, glukoz", "Hipoksi ve hipotansiyonu önle (sekonder beyin hasarı)"],
       ["E: açığa çıkar", "Tüm vücut, log-roll ile sırt", "Hipotermiyi önle: ısıtılmış sıvı, battaniye"],
       refs=["atls10", "eutrauma23"]),
    p("Ekip yaklaşımında xABCDE aynı anda (yatay) yürütülür: ekip lideri sesli özetler, her üye bir adımdan sorumludur.", "atls10")),
  B("ekler", "Ekler ve sekonder bakı", 2,
    li("eFAST: perikard, sağ ve sol üst kadran, pelvis, iki taraflı akciğer kayması.",
       "Grafiler: akciğer (sırtüstü), pelvis (instabil hastada).",
       "Kateterler: idrar sondası öncesi meatusta kan ve perine hematomuna bak; nazogastrik sonda öncesi kafa tabanı kırığı bulgusuna bak.",
       "**AMPLE öyküsü:** alerji, ilaçlar (antikoagülan!), geçmiş hastalık/gebelik, son yemek, olay (mekanizma).",
       "Sekonder bakı: kafa derisi, kulak zarı (hemotimpanum), yüz, boyun, göğüs, karın, pelvis, perine, ekstremiteler, sırt, nörolojik muayene.",
       refs=["atls10"])),
  enteresan(
    "ATLS 10. baskı, ABC yerine xABCDE kavramını yaygınlaştırdı; askeri deneyim, travmada önlenebilir ölümlerin en sık nedeninin kontrol edilmeyen ekstremite kanaması olduğunu gösterdi.",
    "Antikoagülan kullanan yaşlı hastada 'hafif' düşme bile ölümcül intrakraniyal kanamaya yol açabilir; AMPLE'deki 'M' (ilaçlar) bu yüzden kritik."),
  hatirlatma(
    "xABCDE.",
    "Bul ve hemen tedavi et.",
    "AMPLE: alerji, ilaç, geçmiş, son yemek, olay.",
    "Ölümcül üçlü: hipotermi, asidoz, koagülopati."),
  sinav(
    "Primer bakıda saptanan ölümcül toraks yaralanmaları: havayolu obstrüksiyonu, tansiyon pnömotoraks, açık pnömotoraks, masif hemotoraks, yelken göğüs, tamponad.",
    "Hemotimpanum, Battle bulgusu, rakun gözleri, BOS rinore/otore = kafa tabanı kırığı.",
    "Kafa tabanı kırığında nazogastrik sonda yerine orogastrik."),
  pratik(
    "Ekip gelmeden önce rolleri dağıt (havayolu, sol taraf, sağ taraf, kayıt) ve ambulanstan alınan MIST bilgisini (mekanizma, yaralanmalar, bulgular, tedavi) sesli tekrarla.",
    "Her müdahaleden sonra ABC'ye geri dön: entübasyon, transfer ve pozisyon değişikliği sonrası yeniden değerlendir.",
    "Sedyeye yatırırken kayma tahtası kullan; sert tahtada uzun süre bekletme bası yarası ve solunum kısıtlılığı yapar."),
  vakalar(
    vaka("Kurgu vaka", "Araç içi trafik kazası, 35 yaşında erkek. Sol uyluktan fışkıran kanama, SS 32, sağda solunum sesi yok, KB 80/50.",
         "Öncelik sırası?",
         "x: uyluğa turnike. A: havayolu açık mı, servikal koruma. B: sağ göğüste tansiyon pnömotoraks şüphesi, iğne veya parmak torakostomi. C: iki damar yolu, kan, TXA, pelvik kuşak, FAST. Sonra D ve E.")),
 ],
 [ATLS, EUTRAUMA, UTD("Initial management of trauma in adults", "initial management of trauma adults")])

# ---------------------------------------------------------------- Hemorajik şok ve masif transfüzyon
konu("hemorajik-sok-ve-masif-transfuzyon", "Hemorajik şok ve masif transfüzyon", CH, "Avrupa travma kılavuzu 2023 + PROPPR",
 ["Masif transfüzyon: 24 saatte ≥ 10 ünite eritrosit ya da 1 saatte ≥ 3-4 ünite; erken öngörü için ABC skoru veya şok indeksi.",
  "Erken kan ürünleri: eritrosit:TDP:trombosit 1:1:1'e yakın oran; kristaloidi sınırla.",
  "Hedefler: sistolik 80-90 mmHg (TBH yoksa), Hb 7-9, fibrinojen > 1,5 g/L, iyonize Ca > 1,1 mmol/L, ısı > 36 °C.",
  "TXA ilk 3 saatte; viskoelastik test (ROTEM/TEG) varsa hedefe yönelik tedavi.",
  "Antikoagülan kullanan hastada hızlı geri döndürme."],
 [
  B("protokol", "Masif transfüzyon protokolü", 3,
    akis("Masif transfüzyon",
         bas("ABC ≥ 2 veya şok indeksi > 1 + kanama"),
         adim("Protokolü aktive et; kan bankasına haber ver"),
         adim("İlk paket: 4 eritrosit + 4 TDP (+ 1 aferez trombosit)"),
         adim("TXA 1 g + kalsiyum; ısıtılmış ürünler, hızlı infüzör"),
         adim("30-60 dakikada bir: kan gazı (Hb, laktat, iyonize Ca), koagülasyon, fibrinojen veya ROTEM/TEG"),
         karar("Kanama kontrol altında mı?", "Protokolü sonlandır, hedefe yönelik tedavi", "Sonraki paket; cerrahi/girişimsel kanama kontrolü"),
         refs=["eutrauma23", "proppr"]),
    tb(["Antikoagülan", "Geri döndürme"],
       ["Varfarin", "4F-PKK 25-50 Ü/kg (INR'ye göre) + K vitamini 10 mg IV yavaş"],
       ["Dabigatran", "İdarusizumab 5 g IV"],
       ["Apiksaban, rivaroksaban, edoksaban", "Andeksanet alfa (bulunuyorsa) ya da 4F-PKK 25-50 Ü/kg"],
       ["Heparin", "Protamin: son 2-3 saatte verilen her 100 Ü için 1 mg (en fazla 50 mg)"],
       ["Antiagregan", "Rutin trombosit transfüzyonu önerilmez; cerrahi gerekirse düşün"],
       refs=["eutrauma23"])),
  B("hesap", "Hesaplayıcılar", 2,
    formul("kan-hacmi", "Tahmini kan hacmi ve kayıp",
           [gir("kg", "Ağırlık", "kg", 70, 3, 200, 1), gir("yuzde", "Tahmini kayıp", "%", 30, 0, 100, 5)],
           [cik("Kan hacmi (70 mL/kg)", "70*kg", "mL", 0), cik("Tahmini kayıp", "70*kg*yuzde/100", "mL", 0)],
           note="Erişkinde kan hacmi yaklaşık 70 mL/kg, çocukta 80 mL/kg."),
    ornek("80 kg erkek, sınıf III kanama (%31-40).",
          ["Kan hacmi = 80 × 70 = 5600 mL", "%35 kayıp = 1960 mL"],
          "Yaklaşık 2 L kan kaybı: kristaloid değil, erken kan ve kanama kontrolü.")),
  enteresan(
    "Tam kan (whole blood) askeri ve bazı sivil merkezlerde yeniden kullanılmaya başladı: tek üründe eritrosit, plazma ve trombosit bulunduğu için seyreltmeyi azaltıyor.",
    "Hipokalsemi masif transfüzyonda sık ve sinsidir: sitrat kalsiyumu bağlar; iyonize kalsiyum < 1 mmol/L mortalite ile ilişkili."),
  hatirlatma(
    "1:1:1'e yakın.",
    "Fibrinojen > 1,5 g/L, iCa > 1,1.",
    "Varfarin: PKK + K vitamini.",
    "Dabigatran: idarusizumab 5 g."),
  sinav(
    "Masif transfüzyon tanımı: 24 saatte ≥ 10 ünite eritrosit.",
    "Sitrat toksisitesi: hipokalsemi, hipotansiyon, QT uzaması.",
    "TDP'de tüm pıhtılaşma faktörleri; kriyopresipitatta fibrinojen, faktör VIII, vWF, faktör XIII."),
  pratik(
    "Masif transfüzyonda bir kişiyi yalnızca ürünleri saymak, saat ve laboratuvar takibi ile görevlendir.",
    "0 Rh negatif kan doğurganlık çağındaki kadınlarda; erkeklerde 0 Rh pozitif kullanılabilir (kurum politikası).",
    "ROTEM'de FIBTEM A5 düşükse fibrinojen, EXTEM CT uzunsa TDP/PKK."),
  vakalar(
    vaka("Kurgu vaka", "Apiksaban kullanan 78 yaşında kadın, merdivenden düşme, pelvik kırık ve aktif kanama. KB 85/50.",
         "Geri döndürme ve kan ürünü planı?",
         "Masif transfüzyon protokolü, TXA, pelvik kuşak. Apiksaban için andeksanet (yoksa 4F-PKK 25-50 Ü/kg). Kalsiyum ve fibrinojeni izle; anjiyoembolizasyon veya preperitoneal paketleme.")),
 ],
 [EUTRAUMA, PROPPR, UTD("Massive blood transfusion", "massive transfusion trauma")])

# ---------------------------------------------------------------- TXA
konu("txa", "TXA", CH, "CRASH-2 + CRASH-3 + Avrupa travma kılavuzu 2023",
 ["Traneksamik asit: kanayan veya kanama riski yüksek travma hastasına yaralanmadan sonraki ilk 3 saatte.",
  "Doz: 1 g IV 10 dakikada, ardından 1 g 8 saatte (infüzyon).",
  "3 saatten sonra başlanması önerilmez (CRASH-2'de kanamaya bağlı ölüm arttı).",
  "Hafif-orta TBH'de (GKS 9-15) ilk 3 saatte TXA kafa travmasına bağlı ölümü azalttı (CRASH-3).",
  "Postpartum kanamada da 1 g, ilk 3 saatte (WOMAN)."],
 [
  B("kullanim", "Kullanım", 2,
    tb(["Durum", "Öneri"],
       ["Travmada kanama", "1 g IV 10 dk + 1 g 8 saat; ilk 3 saat (ideal 1 saat)"],
       ["TBH (GKS 9-15, BT'de kanama veya hafif)", "Aynı doz, ilk 3 saat (CRASH-3)"],
       ["Postpartum kanama", "1 g IV 10 dk; 30 dk sonra kanama sürerse ikinci 1 g"],
       ["GİS kanama", "Önerilmez (HALT-IT: yarar yok, tromboz arttı)"],
       ["Epistaksis", "Topikal TXA kullanılabilir [T]"],
       refs=["crash2", "crash3", "eutrauma23"]),
    formul("txa", "TXA dozu (çocuk)",
           [gir("kg", "Ağırlık", "kg", 20, 3, 100, 1)],
           [cik("Yükleme (15 mg/kg, en fazla 1 g)", "min(15*kg, 1000)", "mg", 0), cik("İnfüzyon (2 mg/kg/saat, 8 saat)", "2*kg", "mg/saat", 0)],
           note="Çocukta doz kaynaklar arasında değişir (15 mg/kg yükleme + 2 mg/kg/saat ya da 15 mg/kg tekrar) [T]. Erişkinde 1 g + 1 g.")),
  enteresan(
    "TXA'nın etkisi zamanla hızla azalır: CRASH-2 analizinde her 15 dakikalık gecikme yararı yaklaşık %10 azaltıyordu.",
    "PATCH-Trauma (2023) çalışmasında prehospital TXA 6 ayda iyi fonksiyonel sonucu artırmadı, ancak 24 saatte ve 28 günde mortalite daha düşüktü."),
  hatirlatma(
    "1 g + 1 g, ilk 3 saat.",
    "3 saatten sonra verme.",
    "GİS kanamada yok.",
    "TBH (GKS 9-15) yararlı."),
  sinav(
    "TXA plazminojenin lizin bağlama bölgesini bloke ederek fibrinolizi inhibe eder.",
    "Nöbet yüksek dozlarda yan etkidir.",
    "HALT-IT: üst ve alt GİS kanamada TXA mortaliteyi azaltmadı, venöz trombozu artırdı."),
  pratik(
    "Ambulans ilk dozu verdiyse saatini kaydet; ikinci dozu (8 saat infüzyon) acilde başlat.",
    "Yaralanma saati bilinmiyorsa en kötü senaryoyu düşün; 3 saati geçtiği kesinse verme.",
    "TXA'yı 100 mL SF içinde 10 dakikada ver; hızlı bolus hipotansiyon yapabilir."),
  vakalar(
    vaka("Kurgu vaka", "Düşme sonrası 2 saat içinde getirilen 70 yaşında erkek, GKS 13, BT'de küçük subdural hematom, başka kanama yok.",
         "TXA verir misin?",
         "Evet. CRASH-3'e göre hafif-orta TBH'de ilk 3 saatte 1 g IV 10 dakikada + 1 g 8 saatte kafa travmasına bağlı ölümü azaltır. Antikoagülan kullanımını sor ve gerekirse geri döndür.")),
 ],
 [CRASH2, CRASH3, EUTRAUMA, UTD("Tranexamic acid: Drug information", "tranexamic acid trauma")])

# ---------------------------------------------------------------- Kafa travması
konu("kafa-travmasi-ve-bt-kurallari", "Kafa travması ve BT kuralları", CH, "NICE NG232 (2023) + Kanada BT kafa kuralı + BTF 4. baskı",
 ["Hafif kafa travmasında (GKS 13-15) BT ihtiyacı için Kanada BT kafa kuralı veya NICE ölçütleri.",
  "Antikoagülan kullananda düşük eşik: NICE'a göre başka risk yoksa bile 8 saat içinde BT.",
  "Ağır TBH'de sekonder beyin hasarını önle: SpO2 > %94, sistolik ≥ 100-110 mmHg, PaCO2 35-45, normoglisemi, normotermi.",
  "Herniasyon bulgusunda (anizokori, Cushing, GKS düşüşü) hipertonik salin veya mannitol, kısa süreli hiperventilasyon, nöroşirürji.",
  "GKS'yi bileşenleriyle yaz (E, V, M)."],
 [
  B("gks", "GKS", 2,
    formul("gks", "Glasgow Koma Skalası",
           [gir("e", "Göz (1-4)", "", 4, 1, 4, 1), gir("v", "Sözel (1-5)", "", 5, 1, 5, 1), gir("m", "Motor (1-6)", "", 6, 1, 6, 1)],
           [cik("GKS", "e+v+m", "", 0)],
           note="Göz: 4 kendiliğinden, 3 sesle, 2 ağrıyla, 1 yok. Sözel: 5 oryante, 4 konfüze, 3 uygunsuz kelimeler, 2 anlamsız sesler, 1 yok. Motor: 6 emre uyar, 5 ağrıyı lokalize eder, 4 çeker, 3 anormal fleksiyon, 2 ekstansiyon, 1 yok."),
    tb(["Ağırlık", "GKS"], ["Hafif", "13-15"], ["Orta", "9-12"], ["Ağır", "≤ 8"], refs=["btf4"])),
  B("bt", "BT kuralları", 3,
    skor("cchr", "Kanada BT kafa kuralı",
         [("Yüksek risk: 2. saatte GKS < 15", 1), ("Yüksek risk: açık veya çökme kırığı şüphesi", 1), ("Yüksek risk: kafa tabanı kırığı bulgusu", 1),
          ("Yüksek risk: ≥ 2 kez kusma", 1), ("Yüksek risk: yaş ≥ 65", 1),
          ("Orta risk: olay öncesi ≥ 30 dk amnezi", 1), ("Orta risk: tehlikeli mekanizma (araç çarpan yaya, araçtan fırlama, > 1 m veya 5 basamaktan düşme)", 1)],
         [(0, 0, "Kural negatif: BT gerekmez", "low", "Kural yalnızca uygun hastada geçerli"),
          (1, None, "En az bir ölçüt: BT çek", "high", None)],
         note="Uygulama koşulu: GKS 13-15 ve tanıklı bilinç kaybı, amnezi veya dezoryantasyon. Antikoagülan kullananda, < 16 yaşta, nöbet sonrası ve açık kafa yaralanmasında kullanılmaz."),
    tb(["NICE NG232: 1 saat içinde BT", ""],
       ["İlk değerlendirmede GKS < 13 ya da 2. saatte < 15", ""],
       ["Açık, çökme veya kafa tabanı kırığı şüphesi", ""],
       ["Travma sonrası nöbet", ""],
       ["Fokal nörolojik defisit", ""],
       ["> 1 kez kusma", ""],
       refs=["niceng232"]),
    p("NICE: bilinç kaybı/amnezi + (≥ 65 yaş, kanama bozukluğu, tehlikeli mekanizma, > 30 dk retrograd amnezi) ise 8 saat içinde BT. Antikoagülan kullananda başka ölçüt olmasa da 8 saat içinde BT [T].", "niceng232")),
  B("agir", "Ağır TBH yönetimi", 2,
    li("Havayolu: GKS ≤ 8 veya korumasız havayolu; entübasyonda hipotansiyon ve hipoksiden kaçın.",
       "BTF: sistolik ≥ 100 mmHg (50-69 yaş), ≥ 110 mmHg (15-49 ve > 70 yaş).",
       "Herniasyon: %3 NaCl 250 mL (veya %23,4 30 mL santral) ya da mannitol 0,25-1 g/kg; geçici hiperventilasyon (PaCO2 30-35).",
       "Baş 30°, boyun düz, servikal yaka sıkmasın.",
       "Antikoagülanı geri döndür; trombosit ve fibrinojeni düzelt.",
       "Erken nöbet profilaksisi: levetirasetam veya fenitoin 7 gün (ağır TBH).",
       refs=["btf4"])),
  enteresan(
    "Kanada BT kafa kuralı, hafif kafa travmalı hastalarda nöroşirürjik girişim gerektiren yaralanmalar için %100'e yakın duyarlılık gösterdi ve BT kullanımını belirgin azalttı.",
    "Tek bir hipotansiyon atağı (sistolik < 90) ağır TBH'de mortaliteyi yaklaşık iki katına çıkarır."),
  hatirlatma(
    "GKS ≤ 8 = ağır, entübe.",
    "Hipoksi ve hipotansiyon = sekonder hasar.",
    "Antikoagülan + kafa travması = BT.",
    "Herniasyon: hipertonik salin/mannitol + PaCO2 30-35 kısa süre."),
  sinav(
    "Epidural hematom: bikonveks, orta meningeal arter, lusid aralık.",
    "Subdural hematom: hilal şeklinde, köprü venler, yaşlı ve alkolik.",
    "Cushing üçlüsü: hipertansiyon, bradikardi, düzensiz solunum.",
    "Unkal herniasyon: aynı taraf pupil dilatasyonu, karşı taraf hemiparezi."),
  pratik(
    "Taburcu edilen hafif kafa travmalı hastaya yazılı uyarı ver ve yanında 24 saat bir yetişkin kalmasını öner.",
    "Yaşlıda geç subdural hematom olabilir; antikoagülan kullananda tekrar BT kararı kurum protokolüne göre [T].",
    "Sarhoş hastada GKS düşüklüğünü alkole bağlama; BT çek."),
  vakalar(
    vaka("Kurgu vaka", "68 yaşında erkek, merdivenden düştü, birkaç saniye bilinç kaybı. GKS 15, kusma yok, antikoagülan kullanmıyor.",
         "Kanada kuralına göre BT gerekir mi?",
         "Evet: yaş ≥ 65 yüksek risk ölçütüdür. BT çek.")),
 ],
 [NICE_HI, CCHR, BTF, CRASH3, UTD("Management of acute moderate and severe traumatic brain injury", "traumatic brain injury management")])

# ---------------------------------------------------------------- Servikal omurga
konu("servikal-omurga-nexus-kanada-c-spine", "Servikal omurga: NEXUS ve Kanada C-spine", CH, "NEXUS + Kanada C-spine kuralı + NICE NG232",
 ["Uyanık ve stabil hastada görüntüleme ihtiyacını NEXUS veya Kanada C-spine kuralı belirler; Kanada kuralı daha duyarlı ve özgül.",
  "Görüntüleme gerekiyorsa erişkinde ince kesit BT (grafi değil).",
  "Bilinci kapalı hastada BT; BT normal ve klinik muayene yapılamıyorsa yaka çıkarılabilir (EAST) [T].",
  "Sert boyunluk uzun süre kullanılmamalı: bası yarası, KİBAS, havayolu güçlüğü; hareket kısıtlaması (motion restriction) yeterli.",
  "Nörolojik defisit varsa BT normal olsa da MR."],
 [
  B("kurallar", "Kurallar", 3,
    skor("nexus", "NEXUS (5 ölçüt)",
         [("Orta hat servikal hassasiyet var", 1), ("Fokal nörolojik defisit var", 1), ("Bilinç düzeyi değişik", 1),
          ("İntoksikasyon kanıtı var", 1), ("Dikkat dağıtıcı ağrılı yaralanma var", 1)],
         [(0, 0, "Hiçbiri yok: görüntüleme gerekmez", "low", None),
          (1, None, "En az biri var: görüntüle", "high", None)]),
    akis("Kanada C-spine kuralı (GKS 15, stabil, ≥ 16 yaş)",
         bas("Uyanık, stabil travma hastası"),
         karar("Yüksek risk: yaş ≥ 65, tehlikeli mekanizma ya da ekstremitede parestezi?", "Görüntüle (BT)", "Devam"),
         karar("Düşük risk faktörü var mı? (basit arkadan çarpma, acilde oturur pozisyon, herhangi bir anda yürüyebilmiş, gecikmiş boyun ağrısı, orta hat hassasiyeti yok)", "Aktif rotasyonu test et", "Görüntüle (BT)"),
         karar("Boynunu sağa ve sola 45° çevirebiliyor mu?", "Görüntüleme gerekmez", "Görüntüle (BT)"),
         refs=["ccsr"]),
    p("Tehlikeli mekanizma: > 1 m veya 5 basamaktan düşme, başa aksiyel yük (dalma), yüksek hızlı veya devrilme/fırlama ile kaza, motorlu araç kazası, bisiklet çarpışması.", "ccsr")),
  enteresan(
    "Kanada C-spine kuralı, doğrudan karşılaştırmada NEXUS'a göre daha duyarlı (%99,4'e karşı %90,7) ve daha özgül bulundu (Stiell, NEJM 2003).",
    "Sert boyunluk takılan hastalarda KİBAS artışı ve havayolu güçlüğü gösterildi; birçok sistem artık sert yaka yerine 'hareket kısıtlaması' öneriyor."),
  hatirlatma(
    "NEXUS: hassasiyet, defisit, bilinç, intoksikasyon, dikkat dağıtıcı yaralanma.",
    "Kanada: ≥ 65, tehlikeli mekanizma, parestezi = görüntüle.",
    "Erişkinde BT, grafi değil.",
    "Defisit = MR."),
  sinav(
    "Jefferson kırığı: C1 halkası (aksiyel yük).",
    "Hangman kırığı: C2 pedikülleri (hiperekstansiyon).",
    "Odontoid tip II en sık ve en instabil.",
    "SCIWORA: çocukta radyolojik bulgusuz spinal kord yaralanması."),
  pratik(
    "Kanada kuralını uygularken boyun rotasyonunu hasta kendisi yapmalı; sen çevirme.",
    "Yaşlıda düşük enerjili düşme bile C2 kırığı yapabilir; ≥ 65 yaş tek başına görüntüleme nedeni.",
    "Ankilozan spondilit ve DISH'te küçük travma ile instabil kırık: düşük eşikle BT ve gerekirse MR."),
  vakalar(
    vaka("Kurgu vaka", "32 yaşında kadın, düşük hızlı arkadan çarpma. Kazadan sonra yürümüş, acilde oturuyor, boyun ağrısı birkaç saat sonra başlamış, orta hat hassasiyeti yok, boynunu iki yana 45° çevirebiliyor.",
         "Görüntüleme gerekir mi?",
         "Hayır. Yüksek risk faktörü yok, düşük risk faktörleri var ve aktif rotasyon yapabiliyor: Kanada C-spine kuralına göre görüntüleme gerekmez.")),
 ],
 [NEXUS, CCSR, NICE_HI, UTD("Evaluation and acute management of cervical spinal column injuries in adults", "cervical spine injury evaluation")])

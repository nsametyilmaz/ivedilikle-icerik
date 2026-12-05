from yazim import *
from kaynakca import UTD
from kaynakca_travma import *

CH = "travma"

ABA = K("aba", "ABA Guidelines for Burn Patient Referral (2022) ve Advanced Burn Life Support", "American Burn Association", "ABA, 2022", 2022, "guideline", "free-copyright", "https://ameriburn.org/resources/burn-center-referral-resources/")
ISBI = K("isbi", "ISBI Practice Guidelines for Burn Care", "ISBI Practice Guidelines Committee", "Burns. 2016;42(5):953-1021", 2016, "guideline", "paid", "https://pubmed.ncbi.nlm.nih.gov/27542292/")

# ---------------------------------------------------------------- Ekstremite vasküler yaralanması
konu("ekstremite-vaskuler-yaralanmasi", "Ekstremite vasküler yaralanması", CH, "ATLS 10 + EAST 2012 penetran ekstremite",
 ["Kesin (hard) bulgular: pulsatil kanama, büyüyen hematom, nabız yokluğu, üfürüm/thrill, distal iskemi = doğrudan cerrahi.",
  "Şüpheli (soft) bulgular: stabil hematom, azalmış nabız, büyük damar komşuluğu, sinir defisiti = arteriyel basınç indeksi (API/ABI) ve gerekirse BT anjiyo.",
  "API < 0,9 = BT anjiyo; ≥ 0,9 ise klinik izlem.",
  "Turnike: kontrol edilemeyen ekstremite kanamasında hemen; saati yaz.",
  "Diz çıkığında popliteal arter yaralanması sık: her olguda API ölç."],
 [
  B("yaklasim", "Yaklaşım", 3,
    akis("Ekstremite yaralanması + vasküler şüphe",
         bas("Penetran veya ciddi künt ekstremite yaralanması"),
         karar("Kesin bulgu var mı?", "Kanama kontrolü (bası/turnike), doğrudan ameliyathane", "API ölç"),
         karar("API < 0,9 mu?", "BT anjiyografi", "Seri muayene, gözlem"),
         son("Revaskülarizasyon sonrası kompartman sendromunu izle"),
         refs=["atls10", "east12ext"]),
    formul("api", "Arteriyel basınç indeksi (API)",
           [gir("yarali", "Yaralı ekstremite distal sistolik (Doppler)", "mmHg", 100, 0, 300, 5), gir("saglam", "Sağlam kol sistolik", "mmHg", 130, 40, 300, 5)],
           [cik("API", "yarali/saglam", "", 2)],
           note="< 0,9: arteriyel yaralanma olasılığı yüksek, BT anjiyografi."),
    li("Turnike: yaranın 5-7 cm proksimaline, nabız kaybolana kadar sık; 2 saatin altında komplikasyon düşük. Gerekirse ikinci turnikeyi hemen proksimaline koy.",
       "Hemostatik pansuman: kavşak bölgelerinde (kasık, aksilla) bası ile birlikte.",
       refs=["atls10"])),
  enteresan(
    "Askeri deneyimle turnikenin erken ve geniş kullanımı önlenebilir ölümleri belirgin azalttı; Boston Maraton saldırısı sonrası sivil 'Stop the Bleed' programları yaygınlaştı.",
    "Diz çıkıklarının bir kısmı hastaneye gelmeden kendiliğinden yerine oturur; normal görünen dizde de popliteal arter yaralanması olabilir."),
  hatirlatma(
    "Kesin bulgu = ameliyathane.",
    "API < 0,9 = BT anjiyo.",
    "Turnike saatini yaz.",
    "Diz çıkığı = API."),
  sinav(
    "Popliteal arter yaralanmasında 6-8 saatten sonra amputasyon oranı belirgin artar.",
    "Supracondyler humerus kırığında brakiyal arter yaralanması (çocuk).",
    "Nabız alınması arter yaralanmasını dışlamaz."),
  pratik(
    "Turnikeyi gevşetip 'kontrol etmek' kanama ve reperfüzyon hasarına yol açabilir; cerrahiye kadar dokunma.",
    "Doppler'i hem el hem ayak bileğinde kullanmayı alışkanlık edin; API hızlı ve ucuz bir taramadır.",
    "Kasık yaralanmasında turnike işe yaramaz: parmakla doğrudan bası, yarayı gazlı bezle doldur (packing)."),
  vakalar(
    vaka("Kurgu vaka", "Uyluk iç yüzünden bıçaklanma, kanama durmuş, stabil hematom. Ayak nabızları zayıf, API 0,78.",
         "Sonraki adım?",
         "Şüpheli bulgu + API < 0,9: BT anjiyografi ve damar cerrahisi konsültasyonu.")),
 ],
 [ATLS,
  K("east12ext", "Evaluation and management of penetrating lower extremity arterial trauma: an EAST practice management guideline", "Fox N, et al.", "J Trauma Acute Care Surg. 2012;73(5 Suppl 4):S315-S320", 2012, "guideline", "paid", "https://pubmed.ncbi.nlm.nih.gov/23114487/"),
  UTD("Severe lower extremity injury in the adult patient", "extremity vascular injury")])

# ---------------------------------------------------------------- Kompartman sendromu
konu("kompartman-sendromu", "Kompartman sendromu", CH, "BOA/BAPRAS standartları + ATLS 10",
 ["Kapalı fasya bölmesinde basınç artışı: kas ve sinir iskemisi. En sık tibia kırığı ve ön bacak kompartmanı.",
  "En erken ve en güvenilir bulgu: yaralanmayla orantısız ağrı ve pasif germe ile ağrı. Nabız kaybı çok geç bulgudur.",
  "Ölçüm: delta basınç (diyastolik KB - kompartman basıncı) < 30 mmHg ya da mutlak basınç > 30 mmHg = fasiyotomi.",
  "Sıkı alçı ve bandajları hemen gevşet, ekstremiteyi kalp hizasında tut (yükseltme).",
  "Acil fasiyotomi; gecikme kalıcı hasar ve rabdomiyoliz yapar."],
 [
  B("tani", "Tanı ve tedavi", 3,
    li("Risk: tibia ve önkol kırıkları, ezilme, reperfüzyon (revaskülarizasyon sonrası), yanık (çevresel eskar), sıkı alçı, uzun süre yerde kalma, antikoagülan.",
       "Klinik: orantısız ağrı, pasif germe ağrısı, gergin kompartman, parestezi. Bilinci kapalı hastada ölçüm gerekir.",
       "Ölçüm: ticari basınç monitörü veya arteriyel hat düzeneği; kırığın 5 cm yakınında.",
       refs=["boa", "atls10"]),
    formul("delta-p", "Delta basınç",
           [gir("dkb", "Diyastolik KB", "mmHg", 70, 20, 150, 1), gir("kp", "Kompartman basıncı", "mmHg", 45, 0, 150, 1)],
           [cik("Delta (diyastolik - kompartman)", "dkb-kp", "mmHg", 0)],
           note="< 30 mmHg: fasiyotomi endikasyonu. Hipotansif hastada mutlak basınç yanıltıcı olabilir; delta daha güvenilir."),
    p("Tedavi: alçı/bandajı gevşet, ekstremite kalp hizasında, hipotansiyonu düzelt, analjezi; ortopedi ile acil fasiyotomi (alt bacakta iki insizyonla dört kompartman).", "boa")),
  enteresan(
    "Delta basınç < 30 mmHg ölçütü, McQueen ve Court-Brown'ın tibia kırıklarındaki çalışmasından çıktı; mutlak basınç eşiğine göre gereksiz fasiyotomiyi azalttı.",
    "Kompartman sendromu kırık olmadan da gelişebilir: uzun süre yerde kalan, ilaç zehirlenmesi veya alkol nedeniyle kendi uzvu üzerinde yatan hastalar."),
  hatirlatma(
    "Orantısız ağrı + pasif germe ağrısı.",
    "Delta < 30 = fasiyotomi.",
    "Ekstremiteyi yükseltme, kalp hizasında tut.",
    "Nabız kaybı geç bulgudur."),
  sinav(
    "Alt bacakta dört kompartman: ön, lateral, yüzeyel arka, derin arka.",
    "Volkmann kontraktürü: tedavi edilmemiş önkol kompartman sendromu sonrası.",
    "Fasiyotomi sonrası rabdomiyoliz ve hiperkalemi izle."),
  pratik(
    "Ağrısı opioide rağmen artan tibia kırığı hastasında alçıyı hemen boydan boya aç.",
    "Rejyonel blok yapılan hastada ağrı maskelenebilir; ortopediyle konuşmadan sinir bloğu yapma.",
    "CK'yı seri takip et, idrar çıkışını 1-2 mL/kg/saat hedefle (rabdomiyoliz)."),
  vakalar(
    vaka("Kurgu vaka", "Tibia kırığı için alçı yapılan 24 yaşında erkek, 6 saat sonra şiddetli ağrı; ayak başparmağını pasif germek çok ağrılı. KB 120/70, kompartman basıncı 48 mmHg.",
         "Delta basınç ve karar?",
         "Delta = 70 - 48 = 22 mmHg (< 30): kompartman sendromu. Alçıyı aç, ekstremiteyi kalp hizasında tut, acil fasiyotomi için ortopedi.")),
 ],
 [K("boa", "BOAST: Diagnosis and Management of Compartment Syndrome of the Limbs", "British Orthopaedic Association", "BOA, 2016", 2016, "guideline", "free-copyright", "https://www.boa.ac.uk/resource/boast-10-pdf.html"),
  ATLS, UTD("Acute compartment syndrome of the extremities", "acute compartment syndrome")])

# ---------------------------------------------------------------- Yanıklar ve sıvı
konu("yaniklar-ve-sivi-tedavisi", "Yanıklar ve sıvı tedavisi", CH, "ATLS 10 + ABA + ISBI",
 ["Yanık alanı (TYVA): erişkinde dokuzlar kuralı, çocukta Lund-Browder; yüzeyel (1. derece) yanık hesaba katılmaz.",
  "Sıvı: ATLS 10 başlangıç hızı erişkinde 2 mL/kg/%TYVA (çocukta 3, elektrik yanığında 4); yarısı ilk 8 saatte. Klasik Parkland 4 mL/kg/%TYVA.",
  "Sıvıyı formüle değil idrar çıkışına göre titre et: erişkin 0,5 mL/kg/saat, çocuk (< 30 kg) 1 mL/kg/saat, elektrik 1-1,5 mL/kg/saat.",
  "Aşırı sıvı (fluid creep): kompartman sendromu ve ARDS riski.",
  "Yanık merkezine sevk ölçütlerini bil; çevresel derin yanıkta eskarotomi."],
 [
  B("alan", "Yanık alanı ve derinlik", 2,
    tb(["Bölge", "Erişkin %", "Bebek %"],
       ["Baş ve boyun", "9", "18"],
       ["Her kol", "9", "9"],
       ["Gövde önü", "18", "18"],
       ["Gövde arkası", "18", "18"],
       ["Her bacak", "18", "14"],
       ["Perine", "1", "1"],
       refs=["atls10"]),
    li("Hastanın avuç içi (parmaklar dahil) yaklaşık %1 TYVA'dır; dağınık yanıklarda kullanışlı.",
       "Derinlik: yüzeyel (eritem), yüzeyel kısmi kalınlık (bül, nemli, ağrılı), derin kısmi kalınlık (soluk, ağrı azalmış), tam kalınlık (beyaz-deri gibi, ağrısız).",
       refs=["atls10"])),
  B("sivi", "Sıvı hesabı", 3,
    formul("parkland", "Yanık sıvı hesabı",
           [gir("kg", "Ağırlık", "kg", 70, 3, 250, 1), gir("tyva", "Yanık alanı (2. ve 3. derece)", "%", 30, 1, 100, 1),
            gir("katsayi", "Katsayı (erişkin 2, çocuk 3, elektrik 4, Parkland 4)", "mL/kg/%", 2, 1, 4, 1),
            gir("gecen", "Yanıktan bu yana geçen süre", "saat", 1, 0, 7.5, 0.5)],
           [cik("24 saatlik toplam", "katsayi*kg*tyva", "mL", 0),
            cik("İlk 8 saatte verilecek", "katsayi*kg*tyva/2", "mL", 0),
            cik("İlk 8 saat hızı (geçen süre düşülerek)", "(katsayi*kg*tyva/2)/(8-gecen)", "mL/saat", 0),
            cik("Sonraki 16 saat hızı", "(katsayi*kg*tyva/2)/16", "mL/saat", 0)],
           note="Ringer laktat. İlk 8 saat yanık anından itibaren sayılır, acile geliş anından değil. Daha önce verilen sıvıyı düş. Çocukta ayrıca idame sıvısı (dekstrozlu) ekle. Formül yalnızca başlangıç; idrar çıkışına göre titre et."),
    ornek("80 kg erişkin, %40 kısmi ve tam kalınlık termal yanık, 2 saat sonra acilde.",
          ["ATLS 10: 2 × 80 × 40 = 6400 mL / 24 saat", "İlk 8 saat: 3200 mL; 2 saat geçmiş, kalan 6 saatte: 3200 / 6 ≈ 533 mL/saat",
           "Sonraki 16 saat: 3200 / 16 = 200 mL/saat", "Hedef idrar: 0,5 mL/kg/saat = 40 mL/saat"],
          "Başlangıç ≈ 530 mL/saat Ringer laktat; idrar 30-50 mL/saat aralığında kalacak şekilde saatlik ayarla.")),
  B("sevk", "Sevk ve özel durumlar", 2,
    li("Yanık merkezine sevk (ABA): > %10 kısmi kalınlık, tam kalınlık yanık, yüz-el-ayak-genital-perine ve büyük eklem yanıkları, elektrik ve kimyasal yanık, inhalasyon hasarı, ciddi eşlik eden hastalık veya travma, çocuk ve bakım gereksinimi.",
       "Çevresel tam kalınlık göğüs yanığı: ventilasyon güçlüğünde eskarotomi; ekstremitede distal iskemi bulgusu varsa eskarotomi.",
       "Kimyasal yanık: bol suyla en az 20-30 dakika yıka (alkali daha uzun); hidroflorik asitte kalsiyum glukonat jel.",
       "Elektrik yanığı: EKG, CK, miyoglobinüri; görünen yanık iç hasarı yansıtmaz.",
       "Tetanoz profilaksisi; profilaktik sistemik antibiyotik önerilmez.",
       refs=["aba", "isbi", "atls10"])),
  enteresan(
    "ATLS 10. baskı, sıvı yüklenmesi (fluid creep) nedeniyle başlangıç hızını Parkland'ın 4 mL'sinden 2 mL/kg/%TYVA'ya indirdi; amaç yine idrar çıkışına göre titrasyon.",
    "Yanık hastalarında hipotermi hızla gelişir; soğuk su ile uzun süre yıkama büyük yanıklarda zararlıdır (yalnız ilk 20 dakika, küçük alanda)."),
  hatirlatma(
    "Dokuzlar kuralı; avuç = %1.",
    "ATLS: 2 mL (erişkin), 3 mL (çocuk), 4 mL (elektrik).",
    "Yarısı ilk 8 saat (yanık anından).",
    "İdrar 0,5 / 1 / 1-1,5 mL/kg/saat."),
  sinav(
    "Yüzeyel (1. derece) yanık sıvı hesabına girmez.",
    "Çocukta baş oranı büyük: bebekte baş %18.",
    "Elektrik yanığında rabdomiyoliz ve aritmi; idrar hedefi daha yüksek.",
    "Karbon monoksit SpO2'yi yanlış normal gösterir."),
  pratik(
    "Yanık alanını genellikle fazla tahmin ederiz; özellikle yüzeyel yanığı hesaba katmak gereksiz sıvıya yol açar.",
    "Kısmi kalınlık yanıkta bülleri temiz örtüyle kapat, gümüşlü veya yapışmayan pansuman; streç film ilk taşımada iyi bir geçici örtüdür.",
    "Yüksek sıvı hızında karın içi basıncı (mesane basıncı) izle."),
  vakalar(
    vaka("Kurgu vaka", "20 kg, 5 yaşında çocuk; kaynar suyla göğüs ve iki kolda %20 kısmi kalınlık yanık, 1 saat önce.",
         "Sıvı planı?",
         "ATLS 10 çocuk: 3 × 20 × 20 = 1200 mL/24 saat. İlk 8 saatte 600 mL; 1 saat geçtiği için kalan 7 saatte ≈ 86 mL/saat Ringer laktat. Ek olarak dekstrozlu idame sıvısı. Hedef idrar 1 mL/kg/saat = 20 mL/saat. Yanık merkezine sevk (çocuk, %20).")),
  degisiklik(
    degisim("2018", "Parkland: 4 mL/kg/%TYVA, tüm erişkinler.",
            "ATLS 10: termal yanıkta erişkin 2, çocuk 3, elektrik 4 mL/kg/%TYVA ile başla; idrara göre titre et.", refs=["atls10"])),
 ],
 [ATLS, ABA, ISBI, UTD("Emergency care of moderate and severe thermal burns in adults", "thermal burns emergency care")])

# ---------------------------------------------------------------- İnhalasyon hasarı
konu("inhalasyon-hasari", "İnhalasyon hasarı", CH, "ATLS 10 + ABA + ISBI",
 ["Kapalı alan yangını, yüzde yanık, yanık burun kılları, ağızda kurum, ses kısıklığı, stridor = inhalasyon hasarı düşün.",
  "Üst havayolu ödemi saatler içinde artar: stridor, ses değişikliği, derin yüz-boyun yanığında erken entübasyon (geniş tüp, ≥ 8,0).",
  "Karbon monoksit: SpO2 normal görünebilir; COHb ölç, %100 O2 (gerekirse hiperbarik).",
  "Siyanür: kapalı alan yangını + bilinç bozukluğu/şok + laktat > 8 mmol/L = hidroksokobalamin 5 g IV.",
  "Alt havayolu hasarı: bronkospazm, atelektazi, pnömoni; nebülize heparin ve N-asetilsistein kanıtı sınırlı."],
 [
  B("havayolu", "Havayolu kararı", 2,
    li("Entübasyon endikasyonları: stridor, solunum sıkıntısı, ses değişikliği, derin yüz ve boyun yanığı, orofaringeal ödem, bilinç bozukluğu, büyük yanık (> %40) ve uzun transfer.",
       "Yalnızca yüzde yanık veya burun kılı yanığı tek başına entübasyon nedeni değil; fiberoptik değerlendirme veya yakın gözlem [T].",
       "Geniş tüp (≥ 8,0): bronkoskopi ve sekresyon temizliği için.",
       "Süksinilkolin ilk 24 saatte güvenli; sonra hiperkalemi riski.",
       refs=["atls10", "isbi"])),
  B("toksik", "Karbon monoksit ve siyanür", 3,
    tb(["Toksin", "Tanı", "Tedavi"],
       ["Karbon monoksit", "COHb (venöz gaz yeterli); sigara içmeyende > %3, içende > %10 anlamlı; baş ağrısı, konfüzyon, kardiyak iskemi", "%100 O2 (rezervuarlı maske veya entübe); hiperbarik O2: bilinç kaybı, nörolojik bulgu, gebelik, COHb > %25, iskemi [T]"],
       ["Siyanür", "Laktat > 8 mmol/L, açıklanamayan şok veya bilinç bozukluğu, yüksek venöz O2", "Hidroksokobalamin 5 g IV 15 dk'da (çocuk 70 mg/kg); gerekirse ikinci 5 g"],
       refs=["isbi"]),
    p("Hidroksokobalamin idrarı ve cildi kırmızıya boyar ve bazı laboratuvar ölçümlerini (kolorimetrik testler, CO-oksimetri) bozar; vermeden önce kan örneklerini al.")),
  enteresan(
    "Yangından kurtulan hastalarda ölümün en sık nedeni yanık değil, inhalasyon hasarı ve karbon monoksittir.",
    "Hidroksokobalamin, siyanürü bağlayarak siyanokobalamine (B12 vitamini) dönüştürür ve idrarla atılır."),
  hatirlatma(
    "Stridor, ses kısıklığı = erken entübasyon.",
    "SpO2 CO'da yanıltır.",
    "Laktat > 8 + yangın = siyanür, hidroksokobalamin 5 g.",
    "Tüp ≥ 8,0."),
  sinav(
    "CO'nun hemoglobine afinitesi oksijenden yaklaşık 200-250 kat fazladır.",
    "%100 O2 ile COHb yarı ömrü yaklaşık 60-90 dakika; hiperbarik O2 ile yaklaşık 20-30 dakika.",
    "Siyanür sitokrom oksidazı inhibe eder: venöz kan arteriyelleşir."),
  pratik(
    "Yangından gelen hastada ilk gazı CO-oksimetreyle iste (COHb ve methemoglobin).",
    "Entübasyonu erteleme kararı verdiysen hastayı izlemsiz bırakma; ödem 24-48 saat içinde zirve yapar.",
    "Gebede CO zehirlenmesinde fetal hemoglobin CO'yu daha çok bağlar; hiperbarik O2 için eşik düşük."),
  vakalar(
    vaka("Kurgu vaka", "Ev yangınından çıkarılan 45 yaşında erkek, ağızda kurum, ses kısık, GKS 12, KB 85/50, laktat 11 mmol/L, SpO2 %98.",
         "Yönetim?",
         "İnhalasyon hasarı + olası CO ve siyanür zehirlenmesi. Erken entübasyon (geniş tüp), %100 O2, COHb ölçümü, örnekleri aldıktan sonra hidroksokobalamin 5 g IV 15 dakikada. Şok için sıvı ve vazopresör; hiperbarik O2 değerlendirmesi.")),
 ],
 [ATLS, ISBI, UTD("Inhalation injury from heat, smoke, or chemical irritants", "smoke inhalation injury")])

# ---------------------------------------------------------------- Maksillofasiyal travma
konu("maksillofasiyal-travma", "Maksillofasiyal travma", CH, "ATLS 10 + AO CMF",
 ["Öncelik havayolu: kanama, ödem, instabil mandibula veya orta yüz kırığı havayolunu tıkayabilir.",
  "Le Fort I-III kırıkları; orta yüzün hareketliliği ile muayene.",
  "Retrobulber hematom: proptozis, görme kaybı, göz içi basıncı > 40 mmHg = acil lateral kantotomi.",
  "Orbita taban kırığında yukarı bakış kısıtlılığı (inferior rektus sıkışması) ve infraorbital uyuşukluk.",
  "Septal hematom: drenaj (eyer burun ve apse riski)."],
 [
  B("yaralanmalar", "Yaralanmalar", 3,
    tb(["Yaralanma", "Bulgu", "Acil yaklaşım"],
       ["Le Fort I", "Üst çene ve damak hareketli", "Havayolu, cerrahi"],
       ["Le Fort II", "Burun ve üst çene birlikte hareketli (piramidal)", "Havayolu; nazal entübasyon ve nazogastrik sondadan kaçın"],
       ["Le Fort III", "Tüm yüz kafatasından ayrık (kraniofasiyal ayrılma)", "Havayolu, BOS kaçağı, kafa tabanı kırığı"],
       ["Mandibula", "Maloklüzyon, dil altı hematom, alt dudak uyuşması", "Açık kırık: antibiyotik; iki taraflı kırıkta dil geriye kaçar"],
       ["Orbita tabanı (blowout)", "Diplopi, yukarı bakış kısıtlı, enoftalmi, infraorbital uyuşukluk", "BT; kas sıkışmasında (özellikle çocuk) acil cerrahi"],
       ["Retrobulber hematom", "Proptozis, ağrı, görme kaybı, RAPD, yüksek GİB", "Lateral kantotomi + kantolizis (dakikalar önemli)"],
       ["Septal hematom", "Septumda mor şişlik", "İnsizyon ve drenaj, tampon"],
       refs=["atls10"])),
  B("havayolu", "Havayolu", 2,
    li("Hastayı oturt veya öne eğ (omurga yaralanması dışlanmışsa) kanın dışarı akmasını sağla.",
       "İki taraflı mandibula kırığında dili öne çekmek için dil dikişi veya çene itme.",
       "Zor havayolu: çift aspirasyon, video laringoskop, cerrahi havayolu (krikotirotomi) setini aç.",
       "Ağır orta yüz kanamasında: posterior tampon (Foley), anterior tampon, TXA.",
       refs=["atls10"])),
  enteresan(
    "Le Fort, 1901'de kadavraların başlarını farklı yüksekliklerden masa kenarına çarparak kırık hatlarını tanımladı.",
    "Çocuklarda orbita taban kırığı 'beyaz göz' (white-eyed blowout) şeklinde, dış bulgu olmadan kas sıkışması ve bradikardi-kusma (okülokardiyak refleks) ile gelebilir; acil cerrahi gerekir."),
  hatirlatma(
    "Havayolu önce.",
    "Retrobulber hematom = kantotomi.",
    "Le Fort II-III'te nazal tüp yok.",
    "Septal hematom = drenaj."),
  sinav(
    "Lateral kantotomi endikasyonu: GİB > 40 mmHg + görme kaybı veya proptozis.",
    "İnfraorbital sinir uyuşukluğu orbita taban veya zigoma kırığını gösterir.",
    "Zigomatikomaksiller kompleks kırığında trismus olabilir."),
  pratik(
    "Retrobulber hematomda görüntüleme için zaman kaybetme; görme kaybı 90-120 dakikada kalıcı olabilir.",
    "Yüz kesilerinde parotis kanalı ve fasiyal sinir dallarını muayene et.",
    "Diş avülsiyonunda dişi kökünden tutma, süt veya tuzlu suda sakla, 60 dakika içinde yerine koy (kalıcı diş)."),
  vakalar(
    vaka("Kurgu vaka", "Yumruk darbesi sonrası sağ gözde ağrı, belirgin proptozis, görme bulanık, RAPD pozitif, göz içi basıncı 52 mmHg.",
         "Ne yaparsın?",
         "Retrobulber hematom ve görmeyi tehdit eden orbital kompartman sendromu. BT beklemeden lateral kantotomi ve inferior kantolizis; sonra göz ve BT.")),
 ],
 [ATLS, UTD("Initial evaluation and management of facial trauma in adults", "facial trauma evaluation")])

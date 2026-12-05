from yazim import *
from kaynakca import UTD
from kaynakca_travma import *

CH = "travma"

# ---------------------------------------------------------------- Penetran boyun
konu("penetran-boyun-yaralanmasi", "Penetran boyun yaralanması", CH, "WTA 2013/2020 + EAST",
 ["Platizmayı geçen yaralanma ciddi kabul edilir; yarayı acilde derinlemesine keşfetme veya sonda ile yoklama.",
  "Kesin bulgular (aktif kanama, büyüyen/pulsatil hematom, üfürüm, yaradan hava kabarcığı, havayolu tehlikesi, hemoptizi, şok, nörolojik defisit) = ameliyathane.",
  "Kesin bulgu yoksa bölgeden bağımsız ('no-zone') yaklaşım: BT anjiyografi.",
  "Havayolu: erken ve en deneyimli kişi tarafından; cerrahi havayolu hazır.",
  "Venöz yaralanmada hava embolisi riski: Trendelenburg, yarayı kapat."],
 [
  B("yaklasim", "Yaklaşım", 3,
    akis("Penetran boyun yaralanması",
         bas("Platizmayı geçen yaralanma"),
         karar("Havayolu tehlikede mi?", "Entübasyon (deneyimli kişi), cerrahi havayolu hazır", "Devam"),
         karar("Kesin bulgu var mı?", "Doğrudan ameliyathane (parmakla bası, Foley balon tamponu)", "BT anjiyografi (boyun + toraks üst kısmı)"),
         son("BT normal ve asemptomatik: gözlem"),
         refs=["wta"]),
    tb(["Bölge", "Sınırlar"],
       ["I", "Klavikula ile krikoid arası (büyük damarlar, üst mediasten)"],
       ["II", "Krikoid ile mandibula açısı arası (en sık)"],
       ["III", "Mandibula açısının üstü, kafa tabanına kadar"],
       refs=["wta"]),
    p("Bölgeler anatomik tanım için kullanılmaya devam ediyor ama yönetim kararı artık bölgeye değil klinik bulguya ve BT anjiyografiye dayanıyor.", "wta")),
  enteresan(
    "Kanayan boyun yarasına Foley sonda yerleştirip balonu şişirmek, ameliyathaneye kadar etkili bir geçici tampon sağlayabilir.",
    "Boynun bölge sistemi 1969'da tanımlandı; BT anjiyografinin yaygınlaşmasıyla 'no-zone' yaklaşımı zorunlu boyun eksplorasyonunu büyük ölçüde azalttı."),
  hatirlatma(
    "Kesin bulgu = ameliyathane.",
    "Yoksa BT anjiyo.",
    "Yarayı acilde yoklama.",
    "Hava embolisi: Trendelenburg ve kapat."),
  sinav(
    "Yaradan hava çıkması laringotrakeal yaralanmayı gösterir.",
    "Özofagus yaralanması geç tanı alır; mediastinit riski.",
    "Horner sendromu karotis yaralanmasını düşündürebilir."),
  pratik(
    "Servikal yaka penetran boyun yaralanmasında rutin gerekmez ve hematomu gizleyebilir.",
    "Entübasyonu 'hasta iyi görünüyor' diye erteleme: büyüyen hematom dakikalar içinde havayolunu kapatabilir.",
    "Krikotirotomi setini açık tut; anatomi bozulduysa trakeostomi gerekebilir."),
  vakalar(
    vaka("Kurgu vaka", "Boyun sol tarafından (bölge II) bıçaklanma. Büyüyen hematom, ses değişikliği başlıyor, KB 110/70.",
         "Öncelik?",
         "Kesin bulgu (büyüyen hematom) + havayolu tehlikede: deneyimli kişi tarafından erken entübasyon, cerrahi havayolu hazır, doğrudan ameliyathane.")),
 ],
 [K("wta", "Western Trauma Association critical decisions in trauma: penetrating neck trauma", "Sperry JL, et al.", "J Trauma Acute Care Surg. 2013;75(6):936-940", 2013, "guideline", "paid", "https://pubmed.ncbi.nlm.nih.gov/24256663/"),
  ATLS, UTD("Penetrating neck injuries: Initial evaluation and management", "penetrating neck trauma")])

# ---------------------------------------------------------------- Geriatrik travma
konu("geriatrik-travma", "Geriatrik travma", CH, "ATLS 10 + EAST geriatrik travma",
 ["Yaşlıda 'normal' vital bulgular şoku gizleyebilir: beta-bloker, hipertansiyon öyküsü, azalmış fizyolojik rezerv.",
  "≥ 65 yaşta sistolik < 110 mmHg şok olarak değerlendirilmeli [T]; travma ekibi aktivasyonu için düşük eşik.",
  "Düşük enerjili düşme bile ciddi yaralanma (subdural hematom, servikal kırık, kot kırıkları) yapabilir.",
  "Antikoagülan ve antiagregan sorgusu; hızlı geri döndürme.",
  "Kot kırıkları mortaliteyi artırır: agresif analjezi ve solunum fizyoterapisi."],
 [
  B("ozellik", "Yaşlıda farklar", 3,
    tb(["Konu", "Dikkat"],
       ["Vital bulgular", "Beta-bloker taşikardiyi maskeler; normalde hipertansif hastada 120 mmHg göreceli hipotansiyon olabilir"],
       ["Laktat ve baz açığı", "Gizli hipoperfüzyonu gösterir; erken ölç"],
       ["Kafa travması", "Atrofi nedeniyle subdural hematom geç belirti verebilir; antikoagülanla düşük eşikte BT"],
       ["Servikal omurga", "Kanada kuralına göre ≥ 65 yaş = görüntüleme; C1-C2 kırıkları sık"],
       ["Toraks", "Her ek kot kırığında mortalite ve pnömoni riski artar"],
       ["İlaçlar", "Antikoagülan, antiagregan, beta-bloker, insülin; polifarmasi"],
       ["Neden", "Düşmenin nedenini ara: senkop, aritmi, inme, enfeksiyon, hipoglisemi"],
       refs=["atls10", "eastger"]),
    p("Kırılganlık (frailty) ölçeği prognozu tahmin etmede yaştan daha iyidir; erken palyatif bakım ve hasta tercihleri konuşulmalıdır.", "eastger")),
  enteresan(
    "Yaşlı travma hastaları sıklıkla 'alt triyaj' edilir: aynı yaralanma şiddetinde gençlere göre daha az travma merkezine gönderilir ve mortaliteleri daha yüksektir.",
    "Kalça kırığı ile gelen yaşlıların yaklaşık %30'u bir yıl içinde ölür; erken (48 saat içinde) cerrahi ve ortogeriatri katkısı sonuçları iyileştirir."),
  hatirlatma(
    "≥ 65 yaş: sistolik < 110 = şok olabilir [T].",
    "Antikoagülan sor, geri döndür.",
    "Düşmenin nedenini ara.",
    "Kot kırığı + yaşlı = yoğun analjezi."),
  sinav(
    "Yaşlıda travmaya bağlı ölümün en sık mekanizması düşmedir.",
    "Santral kord sendromu yaşlıda hiperekstansiyon yaralanmasıyla gelir.",
    "Fasya iliaka bloğu kalça kırığında opioid ihtiyacını azaltır."),
  pratik(
    "Yaşlı hastanın evdeki ilaç listesini aileden veya eczane kaydından al.",
    "Uzun süre yerde kalmış hastada CK, potasyum ve basınç yaralarını kontrol et.",
    "Deliryumu önle: gözlük ve işitme cihazı, yakını yanında, gereksiz sondalardan kaçın."),
  vakalar(
    vaka("Kurgu vaka", "82 yaşında kadın, ayakta düşme; metoprolol ve varfarin kullanıyor. KB 112/70, nabız 72, GKS 15, baş ağrısı.",
         "Değerlendirme?",
         "Beta-bloker taşikardiyi maskeleyebilir; laktat ve Hb'ye bak. Varfarin + kafa travması: hemen BT, INR; kanama varsa 4F-PKK + K vitamini. Düşmenin nedenini (senkop, aritmi) araştır.")),
 ],
 [ATLS,
  K("eastger", "Evaluation and management of geriatric trauma: an EAST practice management guideline", "Calland JF, et al.", "J Trauma Acute Care Surg. 2012;73(5 Suppl 4):S345-S350", 2012, "guideline", "paid", "https://pubmed.ncbi.nlm.nih.gov/23114492/"),
  UTD("Geriatric trauma: Initial evaluation and management", "geriatric trauma")])

# ---------------------------------------------------------------- Gebe travması
konu("gebe-travmasi", "Gebe travması", CH, "ATLS 10 + ACOG",
 ["Annenin resüsitasyonu fetüsü kurtarmanın en iyi yoludur.",
  "≥ 20 hafta: uterusu elle sola it (veya sol yan eğim); aortokaval basıyı kaldır.",
  "Gebelikte fizyolojik değişiklikler: kan hacmi %40-50 artar; %30'a varan kayıpta vital bulgular normal kalabilir (fetüs ise erkenden etkilenir).",
  "≥ 20-24 hafta: en az 4-6 saat kardiyotokografi (dekolman için).",
  "Rh negatif anneye anti-D immünoglobulin; gerekli görüntüleme (BT dahil) esirgenmemeli."],
 [
  B("yonetim", "Yönetim", 3,
    ol("xABCDE; oksijen bol ver (fetal hipoksiyi önle).",
       "Uterus yer değiştirme (≥ 20 hafta); omurga koruması gerekiyorsa sırt tahtasını sola eğ.",
       "İki geniş damar yolu; sıvı ve kan; vazopresörler uterus kan akımını azaltabilir ama gerekiyorsa kullan.",
       "FAST; fetal kalp sesi ve gebelik haftası (fundus yüksekliği).",
       "Kardiyotokografi: ≥ 20-24 hafta, en az 4-6 saat; kasılma, hassasiyet, vajinal kanama veya anormal trase varsa daha uzun.",
       "Kleihauer-Betke; Rh negatifte anti-D (genellikle 300 mcg, KB testine göre ek doz).",
       "Gerekli BT'yi yap; fetal doz çoğu travma BT'sinde düşük.",
       "Arrestte perimortem sezaryen (bkz. Gebelikte arrest).",
       refs=["atls10", "acog"])),
  B("ozel", "Özel tablolar", 2,
    li("**Plasenta dekolmanı:** vajinal kanama, uterus hassasiyeti, kasılmalar, fetal distres; künt travmadan saatler sonra bile olabilir; US duyarlılığı düşük.",
       "**Uterus rüptürü:** şok, karın ağrısı, fetal parçaların palpasyonu.",
       "**Fizyolojik değerler:** nabız 10-15/dk artar, KB ikinci trimesterde 5-15 mmHg düşer, PaCO2 30 mmHg civarı normaldir (35-40 göreceli hiperkapni), fibrinojen yüksektir.",
       "**Aile içi şiddet:** gebelikte artar; yalnız görüşme ve tarama.",
       refs=["atls10", "acog"])),
  enteresan(
    "Gebelikteki hipervolemi nedeniyle anne kan hacminin %30'unu kaybedene kadar vital bulgular normal kalabilir, ama uteroplasental akım erkenden azalır; fetal taşikardi veya bradikardi annenin ilk şok bulgusu olabilir.",
    "Emniyet kemerinin yanlış (karın üstünden) takılması plasenta dekolmanı riskini artırır; kucak kemeri karın altından, pelvis kemiklerinin üzerinden geçmeli."),
  hatirlatma(
    "Anneyi kurtar, fetüsü kurtar.",
    "≥ 20 hafta: uterusu sola it.",
    "4-6 saat CTG.",
    "Rh negatif = anti-D."),
  sinav(
    "Gebelikte PaCO2 normali yaklaşık 30 mmHg'dir.",
    "Dekolman künt travmada fetal ölümün en sık nedenidir.",
    "Fibrinojen gebelikte yüksektir; 'normal' değer DİK'i gizleyebilir."),
  pratik(
    "Kadın doğum ekibini erkenden çağır; fetal monitörizasyonu acil serviste başlat.",
    "Gebelik testini doğurganlık çağındaki tüm travma kadınlarında yap.",
    "Taburculukta: kanama, sıvı gelmesi, kasılma ve bebek hareketlerinde azalma için uyarı."),
  vakalar(
    vaka("Kurgu vaka", "32 haftalık gebe, düşük hızlı trafik kazası; şikâyeti yok, vital bulgular normal, Rh negatif.",
         "Plan?",
         "Uterusu sola it, FAST, en az 4-6 saat kardiyotokografi, Kleihauer-Betke ve anti-D immünoglobulin. Kasılma, kanama veya anormal trase yoksa uyarılarla taburculuk.")),
 ],
 [ATLS,
  K("acog", "Obstetric Care Consensus/Committee Opinion: Trauma in pregnancy (ACOG)", "American College of Obstetricians and Gynecologists", "ACOG", 2019, "guideline", "free-copyright", "https://www.acog.org/clinical"),
  UTD("Initial evaluation and management of major trauma in pregnancy", "trauma in pregnancy")])

# ---------------------------------------------------------------- Pediatrik travma
konu("pediatrik-travma", "Pediatrik travma", CH, "ATLS 10 + PECARN + APLS",
 ["Çocuk küçük erişkin değildir: hipotansiyon geç ve ani gelir; taşikardi ve kapiller dolum erken uyarır.",
  "Sıvı: ATLS 10'a göre 20 mL/kg kristaloid bolus, yanıt yoksa erken kan (10-20 mL/kg).",
  "Kafa travmasında BT kararı için PECARN kuralları (< 2 yaş ve ≥ 2 yaş ayrı).",
  "Kilo tahmini, ilaç ve ekipman için uzunluğa dayalı bant veya formül.",
  "İstismar şüphesi: öyküyle uyumsuz yaralanma, TEN-4-FACESp bulguları."],
 [
  B("degerlendirme", "Fizyoloji ve kilo", 3,
    formul("cocuk-kilo", "Kilo tahmini ve sıvı (APLS)",
           [gir("yas", "Yaş", "yıl", 4, 1, 12, 1)],
           [cik("Tahmini kilo", "yas<=5 ? 2*yas+8 : 3*yas+7", "kg", 0),
            cik("Sıvı bolusu 20 mL/kg", "20*(yas<=5 ? 2*yas+8 : 3*yas+7)", "mL", 0),
            cik("Kan 10 mL/kg", "10*(yas<=5 ? 2*yas+8 : 3*yas+7)", "mL", 0),
            cik("Alt sınır sistolik KB (70 + 2 × yaş)", "70+2*yas", "mmHg", 0)],
           note="APLS formülü (1-5 yaş: 2 × yaş + 8; 6-12 yaş: 3 × yaş + 7). Mümkünse uzunluğa dayalı bant veya gerçek kilo kullan."),
    tb(["Yaş", "Nabız", "Sistolik KB alt sınırı", "Solunum"],
       ["< 1 yaş", "110-160", "> 70", "30-40"],
       ["1-2 yaş", "100-150", "> 70 + 2 × yaş", "25-35"],
       ["2-5 yaş", "95-140", "> 70 + 2 × yaş", "25-30"],
       ["5-12 yaş", "80-120", "> 70 + 2 × yaş", "20-25"],
       ["> 12 yaş", "60-100", "> 90", "15-20"],
       refs=["atls10"])),
  B("pecarn", "PECARN kafa travması kuralı", 3,
    tb(["< 2 yaş", "≥ 2 yaş"],
       ["GKS < 15, bilinç değişikliği veya palpabl kafatası kırığı → BT", "GKS < 15, bilinç değişikliği veya kafa tabanı kırığı bulgusu → BT"],
       ["Oksipital/paryetal/temporal hematom, ≥ 5 sn bilinç kaybı, ağır mekanizma, ebeveyne göre normal değil → gözlem veya BT", "Bilinç kaybı öyküsü, kusma, ağır mekanizma, şiddetli baş ağrısı → gözlem veya BT"],
       ["Hiçbiri yok → BT gerekmez (risk < %0,02)", "Hiçbiri yok → BT gerekmez (risk < %0,05)"],
       refs=["pecarn"]),
    p("Ağır mekanizma: araçtan fırlama, devrilme, ölümle sonuçlanan kaza, kasksız bisiklet-araç çarpışması, < 2 yaşta > 90 cm, ≥ 2 yaşta > 1,5 m düşme, yüksek hızlı cisimle darbe.", "pecarn")),
  B("istismar", "İstismar şüphesi", 1,
    li("**TEN-4-FACESp:** 4 yaş altında gövde (torso), kulak, boyun ekimozu; 4 aydan küçükte herhangi bir ekimoz; frenulum, açı (çene), yanak, göz kapağı, subkonjonktival ekimoz; desenli yara.",
       "Öyküyle uyumsuz, gelişim düzeyine uymayan yaralanma, gecikmiş başvuru, farklı evrede kırıklar.",
       "Şüphede sosyal hizmet ve adli bildirim yükümlülüğü (Türkiye'de yasal bildirim zorunluluğu) [T].",
       refs=["atls10"])),
  enteresan(
    "Çocukların göğüs duvarı esnek olduğu için kot kırığı olmadan ciddi akciğer kontüzyonu gelişebilir; çocukta kot kırığı varsa yüksek enerjili travma veya istismar düşün.",
    "Çocukta hipotansiyon kan hacminin %30-45'i kaybedildiğinde ortaya çıkar; bu nedenle hipotansif çocuk 'arreste yakın' kabul edilir."),
  hatirlatma(
    "Kilo: 1-5 yaş 2 × yaş + 8; 6-12 yaş 3 × yaş + 7.",
    "Sistolik alt sınır 70 + 2 × yaş.",
    "20 mL/kg kristaloid, sonra 10-20 mL/kg kan.",
    "PECARN: < 2 ve ≥ 2 yaş ayrı."),
  sinav(
    "SCIWORA: radyolojik bulgusuz spinal kord yaralanması; MR gerekir.",
    "Çocukta en sık ölüm nedeni kafa travmasıdır.",
    "IO erişim: proksimal tibia, tüberositas tibianın 1-2 cm altı ve medial."),
  pratik(
    "Uzunluğa dayalı bant (Broselow) kullanmak ilaç ve ekipman hatalarını azaltır.",
    "Çocuğu ebeveyniyle birlikte değerlendir; sakinleşen çocukta muayene daha güvenilir.",
    "Radyasyonu azaltmak için seçici BT: PECARN ve gözlem stratejisi."),
  vakalar(
    vaka("Kurgu vaka", "4 yaşında erkek çocuk, 1 metre yükseklikten düşme; GKS 15, bilinç kaybı yok, kusma yok, baş ağrısı hafif, davranışı normal.",
         "PECARN'a göre BT gerekir mi?",
         "≥ 2 yaş: GKS 15, bilinç değişikliği yok, kafa tabanı kırığı bulgusu yok; bilinç kaybı, kusma, ağır mekanizma (1 m < 1,5 m) ve şiddetli baş ağrısı yok. Çok düşük risk: BT gerekmez, uyarılarla taburculuk.")),
 ],
 [ATLS, PECARN, UTD("Trauma management: Approach to the unstable child", "pediatric trauma initial approach")])

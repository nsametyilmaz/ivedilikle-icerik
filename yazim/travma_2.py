from yazim import *
from kaynakca import UTD
from kaynakca_sok import EUTRAUMA
from kaynakca_travma import *

CH = "travma"

WSES_PELV = K("wses17pelvis", "Pelvic trauma: WSES classification and guidelines", "Coccolini F, et al.", "World J Emerg Surg. 2017;12:5", 2017, "guideline", "open-commercial", "https://pubmed.ncbi.nlm.nih.gov/28115984/")
EAUTRAUMA = K("eautrauma", "EAU Guidelines on Urological Trauma", "European Association of Urology", "EAU, 2025", 2025, "guideline", "free-copyright", "https://uroweb.org/guidelines/urological-trauma")

# ---------------------------------------------------------------- Spinal kord yaralanması
konu("spinal-kord-yaralanmasi", "Spinal kord yaralanması", CH, "ATLS 10 + AANS/CNS 2013",
 ["Defisit düzeyini ve tamlığını belirle (ASIA/ISNCSCI); sakral koruma (perianal duyu, istemli anal kasılma) varsa yaralanma tam değildir.",
  "Nörojenik şok (T6 üstü): hipotansiyon + bradikardi + sıcak cilt; önce kanamayı dışla.",
  "OAB hedefi ilk 7 gün 85-90 mmHg (AANS/CNS 2013) [T].",
  "Yüksek doz metilprednizolon rutin önerilmez.",
  "Yüksek servikal yaralanmada (C5 ve üstü) solunum yetmezliği: erken havayolu."],
 [
  B("degerlendirme", "Değerlendirme", 3,
    tb(["Sendrom", "Bulgu"],
       ["Santral kord", "Kollarda bacaklardan daha fazla güçsüzlük; yaşlı, hiperekstansiyon, servikal darlık"],
       ["Anterior kord", "Motor kayıp + ağrı/ısı kaybı; propriosepsiyon korunur; kötü prognoz"],
       ["Brown-Séquard", "Aynı taraf motor ve propriosepsiyon kaybı, karşı taraf ağrı/ısı kaybı; penetran yaralanma; iyi prognoz"],
       ["Konus medullaris / kauda ekuina", "Eyer anestezisi, idrar retansiyonu, anal tonus kaybı"],
       refs=["atls10"]),
    tb(["Şok tipi", "Bulgular"],
       ["Nörojenik şok", "Hipotansiyon, bradikardi, sıcak ve kuru cilt; sempatik kayıp"],
       ["Spinal şok", "Yaralanma altında geçici arefleksi ve flask paralizi (hemodinamik değil)"],
       refs=["atls10"])),
  B("tedavi", "Tedavi", 2,
    ol("Omurga hareket kısıtlaması; log-roll.",
       "Havayolu: C5 ve üstünde erken entübasyon (video laringoskop, manuel inline stabilizasyon). Süksinilkolin ilk 48 saatte güvenli; sonra hiperkalemi riski.",
       "Hipotansiyonda önce kanamayı dışla; sıvı, sonra noradrenalin (bradikardide), atropin.",
       "OAB hedefi 85-90 mmHg (7 gün) [T].",
       "Mesane sondası, nazogastrik sonda (ileus), bası yaralarının önlenmesi, DVT profilaksisi.",
       "Erken (< 24 saat) cerrahi dekompresyon için omurga cerrahisi.",
       refs=["atls10"])),
  enteresan(
    "NASCIS çalışmalarından sonra yıllarca rutin uygulanan yüksek doz metilprednizolon, artan enfeksiyon ve GİS kanama riski nedeniyle bugün rutin önerilmiyor.",
    "Nörojenik şokta bradikardi, trakeal aspirasyon gibi vagal uyarılarla asistoliye kadar ilerleyebilir; aspirasyon öncesi atropin hazır tut."),
  hatirlatma(
    "Nörojenik şok: hipotansiyon + bradikardi + sıcak cilt.",
    "Önce kanamayı dışla.",
    "Sakral koruma = tam olmayan yaralanma.",
    "Rutin steroid yok."),
  sinav(
    "C3-4-5 diyaframı canlı tutar (frenik sinir).",
    "Priapizm yüksek spinal kord yaralanmasının bulgusu olabilir.",
    "Otonomik disrefleksi: T6 üstü kronik yaralanmada mesane/barsak distansiyonu ile ağır hipertansiyon."),
  pratik(
    "Nörolojik muayeneyi zamanlı olarak kaydet; ilerleme cerrahi kararını değiştirir.",
    "Sert tahtadan ilk fırsatta indir; bası yaraları saatler içinde başlar.",
    "Spinal kord yaralanmalı hastada karın muayenesi güvenilmez; düşük eşikle BT."),
  vakalar(
    vaka("Kurgu vaka", "Sığ suya atlayan 20 yaşında erkek, kollarda ve bacaklarda güçsüzlük. KB 82/50, nabız 52, cilt sıcak. FAST negatif, pelvis stabil.",
         "Şokun nedeni ve tedavi?",
         "Servikal spinal kord yaralanmasına bağlı nörojenik şok (kanama dışlandı). Omurga koruması, solunumu izle (gerekirse erken entübasyon), dikkatli sıvı, noradrenalin, bradikardide atropin; OAB hedefi 85-90 [T], BT ve MR, omurga cerrahisi.")),
 ],
 [ATLS, UTD("Acute traumatic spinal cord injury", "acute traumatic spinal cord injury")])

# ---------------------------------------------------------------- Toraks travması
konu("toraks-travmasi", "Toraks travması", CH, "ATLS 10 + EAST",
 ["Ölümcül altılı (primer bakıda): havayolu obstrüksiyonu, tansiyon pnömotoraks, açık pnömotoraks, masif hemotoraks, yelken göğüs, tamponad.",
  "Tansiyon pnömotoraks klinik tanıdır: iğne (5. aralık ön-orta aksiller hat) veya parmak torakostomi.",
  "Masif hemotoraks: ilk tüpte > 1500 mL ya da 2-4 saat boyunca > 200 mL/saat drenaj = torakotomi.",
  "Kot kırıklarında ağrı kontrolü (rejyonel blok) solunum komplikasyonlarını azaltır.",
  "Künt aort yaralanması: geniş mediasten, BT anjiyo; kalp hızı < 100 ve sistolik < 100 mmHg hedefi."],
 [
  B("yaralanmalar", "Yaralanmalar", 4,
    tb(["Yaralanma", "Bulgu", "Tedavi"],
       ["Tansiyon pnömotoraks", "Solunum sesi yok, hipotansiyon, JVD", "İğne/parmak torakostomi, göğüs tüpü"],
       ["Açık pnömotoraks", "Emici göğüs yarası", "Valfli göğüs örtüsü (veya üç kenarı bantlı), göğüs tüpü"],
       ["Masif hemotoraks", "Matite, şok", "Göğüs tüpü (28-32 F yeterli), kan; > 1500 mL veya > 200 mL/saat ise torakotomi"],
       ["Yelken göğüs", "Paradoks hareket, ≥ 2 kotta ≥ 2 yerde kırık", "Analjezi, O2, gerekirse NIV/entübasyon; kot fiksasyonu tartışılır"],
       ["Pulmoner kontüzyon", "Hipoksi, 24-48 saatte kötüleşme", "Dikkatli sıvı, O2, ventilasyon"],
       ["Künt kalp yaralanması", "Aritmi, troponin yüksekliği", "EKG + troponin normalse dışlanır; anormalse monitör ve eko"],
       ["Künt aort yaralanması", "Geniş mediasten, sol apikal başlık", "BT anjiyo; HR < 100, sistolik < 100; TEVAR"],
       ["Trakeobronşiyal yaralanma", "Dirençli hava kaçağı, cilt altı amfizem", "Bronkoskopi, cerrahi"],
       ["Diyafram yaralanması", "Göğüste barsak, nazogastrik sonda göğüste", "Cerrahi"],
       refs=["atls10"])),
  B("hesap", "Kot kırığı ve analjezi", 2,
    li("Yaşlıda kot kırığı yüksek mortaliteyle ilişkili: her ek kot kırığında risk artar.",
       "Multimodal analjezi: parasetamol, NSAİİ (kontrendikasyon yoksa), düşük doz ketamin, opioid; rejyonel bloklar (serratus anterior, erector spinae).",
       "Teşvik edici spirometri ve erken mobilizasyon.",
       refs=["atls10"])),
  enteresan(
    "Parmak torakostomi, iğne dekompresyonuna göre daha güvenilir: iğnenin göğüs duvarını geçemediği ya da kıvrıldığı olgular %40'a kadar bildirilmiş.",
    "Künt aort yaralanmasına uğrayanların büyük çoğunluğu olay yerinde ölür; hastaneye ulaşanlarda yırtık genellikle ligamentum arteriozum hizasında ve adventisya tarafından tamponlanmıştır."),
  hatirlatma(
    "1500 mL veya 200 mL/saat = torakotomi.",
    "Tansiyon = klinik tanı, hemen dekompresyon.",
    "Açık pnömotoraks = valfli örtü.",
    "Kot kırığı + yaşlı = agresif analjezi."),
  sinav(
    "İğne dekompresyonu: ATLS 10 erişkinde 4-5. interkostal aralık ön-orta aksiller hat (çocukta 2. aralık orta klavikular).",
    "Beck üçlüsü: tamponad.",
    "Sternal kırık künt kalp yaralanmasını düşündürür."),
  pratik(
    "Göğüs tüpünü 4-5. aralık, orta-ön aksiller hat, 'güvenli üçgen'den tak; kotun üst kenarından gir.",
    "Ventile travma hastasında tek taraflı bulgu varsa grafi beklemeden parmak torakostomi.",
    "Göğüs tüpünden ilk 1500 mL gelirse klempleme yapma; cerrahiyi ara ve kanı hazırla."),
  vakalar(
    vaka("Kurgu vaka", "Bıçaklanma, sağ göğüs. Göğüs tüpünden ilk anda 1800 mL kan geliyor, KB 85/50.",
         "Sonraki adım?",
         "Masif hemotoraks (> 1500 mL): acil torakotomi için göğüs cerrahisi, masif transfüzyon protokolü, TXA.")),
 ],
 [ATLS, UTD("Initial evaluation and management of blunt thoracic trauma in adults", "blunt chest trauma")])

# ---------------------------------------------------------------- Abdominal travma ve FAST
konu("abdominal-travma-ve-fast", "Abdominal travma ve FAST", CH, "ATLS 10 + WSES",
 ["İnstabil hasta + FAST pozitif = laparotomi (veya kanama kontrolü); stabil hastada kontrastlı BT.",
  "FAST'ın negatif olması, özellikle retroperitoneal ve içi boş organ yaralanmasını dışlamaz.",
  "Emniyet kemeri izi + Chance kırığı = içi boş organ yaralanması düşün.",
  "Solid organ (karaciğer, dalak) yaralanmalarının çoğu stabil hastada konservatif/anjiyoembolizasyonla izlenir.",
  "Penetran yaralanma: peritonit, şok veya evisserasyon = laparotomi; stabil bıçaklanmada BT, seri muayene veya lokal yara keşfi."],
 [
  B("fast", "FAST ve eFAST", 2,
    li("Pencereler: Morison (sağ üst kadran), splenorenal (sol üst kadran), pelvis (mesane arkası), subksifoid (perikard); eFAST'ta iki taraflı akciğer kayması.",
       "Morison boşluğu en duyarlı penceredir; karaciğerin alt ucuna (kaudal uç) bak.",
       "Yaklaşık 200 mL'nin üzerindeki serbest sıvıyı gösterir [T]; dolu mesane pelvis penceresini iyileştirir.",
       "Tekrarlanabilir: klinik değişiklikte yeniden yap.",
       refs=["atls10"]),
    akis("Künt abdominal travma",
         bas("Künt karın travması"),
         karar("Hemodinamik instabil mi?", "FAST", "Kontrastlı BT"),
         karar("FAST pozitif mi?", "Laparotomi / kanama kontrolü", "Başka kanama kaynağı ara (göğüs, pelvis, uzun kemik, dış); FAST tekrarı"),
         refs=["atls10"])),
  B("ozel", "Özel durumlar", 2,
    li("**Dalak yaralanması:** stabil hastada konservatif; kontrast kaçağı varsa anjiyoembolizasyon. Splenektomi sonrası aşılar.",
       "**Karaciğer:** çoğu konservatif; instabilde paketleme (hasar kontrol).",
       "**İçi boş organ:** BT'de açıklanamayan serbest sıvı, bağırsak duvarı kalınlaşması, mezenter hematomu; seri muayene.",
       "**Pankreas ve duodenum:** geç bulgu verir; amilaz/lipaz yükselmesi, BT tekrarı.",
       "**Penetran (bıçak):** ön karında stabil hasta seri muayene veya BT; ateşli silah yaralanmasında periton penetrasyonu çoğunlukla laparotomi.",
       refs=["atls10"])),
  enteresan(
    "FAST'ın duyarlılığı yaklaşık %70-90; ama instabil hastada FAST pozitifliği için özgüllük %95'in üzerindedir. Bu yüzden FAST 'dahil etme' aracıdır, 'dışlama' aracı değildir.",
    "Dalağı alınmış hastalarda kapsüllü bakterilerle (pnömokok, meningokok, H. influenzae) yaşam boyu fulminan sepsis riski vardır."),
  hatirlatma(
    "İnstabil + FAST pozitif = ameliyathane.",
    "Stabil = BT.",
    "Emniyet kemeri izi = içi boş organ.",
    "FAST negatif dışlamaz."),
  sinav(
    "Kehr bulgusu: dalak yaralanmasında sol omuz ağrısı.",
    "Grey Turner ve Cullen bulguları retroperitoneal kanamayı gösterir.",
    "Chance kırığı (lomber fleksiyon-distraksiyon) ile içi boş organ yaralanması birlikteliği."),
  pratik(
    "Seri karın muayenesini aynı hekimin yapması değişiklikleri yakalamayı kolaylaştırır.",
    "Sarhoş veya entübe hastada karın muayenesi güvenilmez; düşük eşikle BT.",
    "Antikoagülan kullanan hastada geç dalak rüptürüne karşı taburculuk uyarısı ver."),
  vakalar(
    vaka("Kurgu vaka", "Trafik kazası, 30 yaşında kadın. KB 78/40, nabız 135, FAST'ta Morison ve splenorenal boşlukta sıvı. Pelvis stabil.",
         "Ne yaparsın?",
         "İnstabil + FAST pozitif: masif transfüzyon, TXA, acil laparotomi (BT'ye götürme).")),
 ],
 [ATLS, UTD("Initial evaluation and management of blunt abdominal trauma in adults", "blunt abdominal trauma")])

# ---------------------------------------------------------------- Pelvik kırık
konu("pelvik-kirik", "Pelvik kırık", CH, "WSES 2017 + Avrupa travma kılavuzu 2023",
 ["Yüksek enerjili travmada instabil pelvik kırık ciddi retroperitoneal kanama yapar; kanamanın çoğu venöz pleksustan.",
  "Pelvik kuşak, büyük trokanterler hizasına; pelvisi tekrar tekrar sıkıştırarak muayene etme.",
  "İnstabil hastada: kan, TXA, pelvik kuşak; sonra preperitoneal paketleme ve/veya anjiyoembolizasyon (merkeze göre); gerekirse REBOA.",
  "Meatusta kan, perine hematomu, yüksek prostat = üretra yaralanması; sonda takmadan önce retrograd üretrografi.",
  "Açık pelvik kırık (rektum, vajina) yüksek mortaliteli; antibiyotik ve diversiyon."],
 [
  B("tedavi", "Yönetim", 3,
    akis("Pelvik kırık + hemodinamik instabilite",
         bas("Pelvik kırık + şok"),
         adim("Pelvik kuşak (büyük trokanter), kan ürünleri, TXA"),
         adim("FAST: karın içi kanama?"),
         karar("FAST pozitif mi?", "Laparotomi + preperitoneal paketleme", "Anjiyoembolizasyon ve/veya preperitoneal paketleme"),
         adim("Eksternal fiksasyon"),
         son("Dirençli şok: REBOA (merkeze göre)"),
         refs=["wses17pelvis", "eutrauma23"]),
    tb(["Young-Burgess", "Mekanizma ve risk"],
       ["APC (ön-arka bası, 'açık kitap')", "Simfizis ayrılması; APC II-III yüksek kanama riski"],
       ["LC (yan bası)", "En sık; çoğu stabil, LC III daha ağır"],
       ["VS (dikey kayma)", "Yüksekten düşme; en instabil"],
       ["Kombine", "Birden fazla mekanizma"],
       refs=["wses17pelvis"])),
  enteresan(
    "Pelvik kuşak yanlışlıkla iliak kanatlara takılırsa etkisiz kalır, hatta kırığı açabilir; doğru yer büyük trokanterlerdir.",
    "İnstabil pelvik kırıklı hastaların yaklaşık %85'inde kanama venöz pleksus ve kırık yüzeylerinden kaynaklanır; bu yüzden anjiyoembolizasyon her zaman yeterli olmaz ve preperitoneal paketleme gerekir."),
  hatirlatma(
    "Kuşak = büyük trokanter.",
    "Pelvisi tekrar tekrar sıkıştırma.",
    "Meatusta kan = önce retrograd üretrografi.",
    "Venöz kanama = paketleme; arteriyel = anjiyo."),
  sinav(
    "APC kırıklarında pelvik hacim artar, kanama riski en yüksektir.",
    "Morel-Lavallée lezyonu: büyük trokanter üzerinde deri altı yağın fasyadan ayrılması.",
    "Destot bulgusu: inguinal ligament üstünde veya skrotumda hematom."),
  pratik(
    "Kuşak yoksa çarşafı trokanterler hizasında sıkıca bağla ve klemple.",
    "Kuşağı takınca dizleri ve ayak bileklerini birbirine bağlamak iç rotasyonu korur.",
    "Kuşağın altında cilt basısı olur; 24 saat içinde çıkarılmak veya kesin tespit yapılmalı."),
  vakalar(
    vaka("Kurgu vaka", "Motosiklet kazası, 40 yaşında erkek; KB 80/50, pelvis grafisinde simfizis ayrılması (açık kitap), FAST negatif, meatusta kan.",
         "Yönetim?",
         "APC tipi instabil pelvik kırık. Büyük trokanterlere pelvik kuşak, masif transfüzyon, TXA, FAST negatif olduğu için anjiyoembolizasyon ve/veya preperitoneal paketleme. Meatusta kan: sonda takma, retrograd üretrografi, gerekirse suprapubik kateter.")),
 ],
 [WSES_PELV, EUTRAUMA, ATLS, UTD("Pelvic trauma: Initial evaluation and management", "pelvic fracture hemorrhage")])

# ---------------------------------------------------------------- Üriner sistem travması
konu("uriner-sistem-travmasi", "Üriner sistem travması", CH, "EAU Ürolojik travma kılavuzu + ATLS 10",
 ["Böbrek yaralanmalarının çoğu künt ve konservatif izlenir; instabilite veya devam eden kanamada anjiyoembolizasyon veya cerrahi.",
  "Görüntüleme endikasyonu: makroskopik hematüri, mikroskopik hematüri + hipotansiyon, ciddi deselerasyon veya ilgili yaralanmalar; kontrastlı BT + geç (ekskresyon) faz.",
  "Mesane rüptürü: intraperitoneal (cerrahi onarım) ve ekstraperitoneal (çoğunlukla sonda drenajı).",
  "Üretra yaralanması: meatusta kan, perine hematomu, idrar yapamama; sonda öncesi retrograd üretrografi.",
  "Testis travması: US; rüptürde erken cerrahi."],
 [
  B("yaralanmalar", "Yaralanmalar", 3,
    tb(["Organ", "Tanı", "Tedavi"],
       ["Böbrek", "BT (arteriyel + venöz + ekskresyon fazı), AAST derecesi I-V", "Çoğu konservatif; aktif kanamada anjiyoembolizasyon; instabil hastada cerrahi"],
       ["Üreter", "Geç tanı sık; BT ekskresyon fazında kontrast kaçağı", "Stent veya cerrahi onarım"],
       ["Mesane", "BT veya retrograd sistografi (en az 300-350 mL kontrast)", "İntraperitoneal: cerrahi. Ekstraperitoneal: sonda 10-14 gün (komplike olanlar cerrahi)"],
       ["Posterior üretra", "Pelvik kırık + meatusta kan; retrograd üretrografi", "Suprapubik kateter, gecikmiş veya erken endoskopik onarım"],
       ["Anterior üretra", "Ata biner tarzı düşme; perine hematomu (kelebek)", "Suprapubik veya üroloji ile dikkatli sonda"],
       ["Testis", "US: tunika albuginea bütünlüğü", "Rüptürde 72 saat içinde cerrahi"],
       refs=["eautrauma", "atls10"])),
  enteresan(
    "Hematüri miktarı böbrek yaralanmasının derecesiyle iyi ilişkili değildir; renal pedikül yaralanmasında hematüri hiç olmayabilir.",
    "Ekstraperitoneal mesane rüptürlerinin çoğu pelvik kırık fragmanlarıyla ilişkilidir; intraperitoneal rüptür ise dolu mesaneye künt darbe (örneğin emniyet kemeri) ile kubbeden olur."),
  hatirlatma(
    "Meatusta kan = sonda yok, önce üretrografi.",
    "Böbrek: çoğu konservatif.",
    "İntraperitoneal mesane = cerrahi.",
    "BT'de geç faz unutulmasın."),
  sinav(
    "Posterior üretra yaralanması pelvik kırıkla; anterior üretra ata biner tarzı düşmeyle.",
    "Rektal muayenede yüksek yerleşimli prostat posterior üretra yaralanmasını düşündürür (güvenilirliği düşük).",
    "Çocukta mikroskopik hematüri bile böbrek yaralanmasını gösterebilir."),
  pratik(
    "Retrograd üretrografi: 60 mL enjektör, 20-30 mL kontrast, hasta 30-45° oblik; kontrast kaçağı = yaralanma.",
    "Penetran yan ve sırt yaralanmalarında böbrek ve üreteri BT geç fazla mutlaka değerlendir.",
    "Testis travmasında 'hematom' tanısıyla taburcu etmeden önce US ile rüptürü dışla."),
  vakalar(
    vaka("Kurgu vaka", "Merdivenden düşüp sol beline çarpan 25 yaşında erkek; makroskopik hematüri, hemodinamik stabil.",
         "Görüntüleme ve tedavi?",
         "Makroskopik hematüri: kontrastlı BT (arteriyel + venöz + ekskresyon fazı). Stabil hastada böbrek yaralanması çoğunlukla konservatif (yatak istirahati, seri Hb, idrar izlemi); aktif kontrast kaçağında anjiyoembolizasyon.")),
 ],
 [EAUTRAUMA, ATLS, UTD("Management of blunt and penetrating renal trauma", "genitourinary trauma")])

from yazim import *
from kaynakca import UTD
from kaynakca_gir import *
from kaynakca_ped import ERC_PLS

CH = "analjezi-sedasyon-girisimler"

# ---------------------------------------------------------------- Arteriyel kateter
konu("arteriyel-kateter", "Arteriyel kateter", CH, "Scheer 2002 + derlemeler",
 ["Endikasyonlar: sürekli KB izlemi (vazopresör, hipertansif acil), sık kan gazı, kardiyak arrest sonrası.",
  "Radial arter ilk tercih (düşük komplikasyon); femoral alternatif.",
  "USG eşliği ilk denemede başarıyı artırır.",
  "Basınç dönüştürücüsü sağ atriyum seviyesinde (flebostatik eksen: 4. interkostal aralık, orta aksiller hat) sıfırlanır.",
  "Dalga şeklinde aşırı sönümlenme (damping) KB'yi düşük, yetersiz sönümlenme yüksek gösterir; flush testi ile kontrol et."],
 [
  B("islem", "İşlem", 2,
    tb(["Adım", "Ayrıntı"],
       ["Pozisyon", "El bileği hafif ekstansiyonda (rulo)"],
       ["USG", "Kısa eksende arteri ortala, uzun eksende iğneyi izle"],
       ["Teknik", "Kateter-iğne üzerinden veya Seldinger (entegre tel)"],
       ["Sabitleme", "Dikiş veya şeffaf örtü; basınç seti bağla, sıfırla"],
       ["Komplikasyon", "Tromboz, iskemi, hematom, enfeksiyon, psödoanevrizma"],
       refs=["arter"]),
    li("Modifiye Allen testinin iskemiyi öngörme değeri zayıftır; rutin kullanımı tartışmalıdır.",
       refs=["arter"])),
  enteresan(
    "Stephen Hales 1733'te bir atın boyun arterine cam boru takarak kanın yaklaşık 2,5 metre yükseldiğini gösterdi; bu, invaziv kan basıncı ölçümünün ilk kaydıdır."),
  hatirlatma(
    "Radial önce.",
    "USG eşliği.",
    "Flebostatik eksende sıfırla.",
    "Flush testi."),
  sinav(
    "Ortalama arter basıncı damping'den en az etkilenen değerdir.",
    "Dikrotik çentik aort kapağının kapanmasını gösterir."),
  pratik(
    "Hasta pozisyonu değişince dönüştürücü seviyesini de ayarla.",
    "Elde soğukluk veya solukluk varsa kateteri hemen çıkar."),
  vakalar(
    vaka("Kurgu vaka", "Septik şokta noradrenalin alan hasta, manşon ölçümleri tutarsız.",
         "Yaklaşım?",
         "USG eşliğinde radial arter kateteri, flebostatik eksende sıfırlama, flush testi; OAB ≥ 65 mmHg hedefiyle titrasyon.")),
 ],
 [ARTER, UTD("Arterial catheterization techniques for invasive monitoring", "arterial line placement")])

# ---------------------------------------------------------------- İO
konu("intraosseoz-erisim", "İntraosseöz erişim", CH, "ERC 2025 + Petitpas 2016",
 ["Periferik damar yolu hızla açılamayan kritik hastada (arrest, şok) ilk alternatiftir; çocukta ve erişkinde.",
  "Yerleşim yerleri: proksimal humerus (erişkinde yüksek akım), proksimal tibia (tibial tüberozitenin 2 cm medial ve 1 cm distali; çocukta 1-2 cm altı), distal tibia, distal femur (bebek).",
  "Tüm resüsitasyon ilaçları, kan ürünleri ve sıvılar verilebilir; akım için basınçlı torba.",
  "Bilinçli hastada infüzyon ağrılıdır: önce 40 mg (çocukta 0,5 mg/kg) %2 lidokain yavaşça, 60 sn bekle.",
  "Kontrendikasyon: o kemikte kırık, önceki İO denemesi, enfeksiyon, protez; 24 saatten uzun bırakma."],
 [
  B("tablo", "Yer ve iğne", 2,
    tb(["Yer", "Not"],
       ["Proksimal humerus", "Kol iç rotasyonda, el göbek üzerinde; büyük tüberkül; uzun iğne (45 mm)"],
       ["Proksimal tibia", "Kolay, en sık; erişkinde 25 mm, obezde 45 mm"],
       ["Distal tibia", "Medial malleolün 2 cm proksimali"],
       ["Distal femur", "Bebekte; patella 1-2 cm proksimali, orta hat"],
       refs=["io", "erc25pls"]),
    li("Doğru yerleşim: iğne kendiliğinden dik durur, aspirasyonda kemik iliği (gelmeyebilir), serbest flush, ekstravazasyon yok.",
       "Komplikasyon: ekstravazasyon ve kompartman sendromu (nadir), osteomiyelit.",
       refs=["io"])),
  enteresan(
    "İO yol ilk kez 1920'lerde tarif edildi ve İkinci Dünya Savaşı'nda yaygın kullanıldı; sonra unutulup 1980'lerde pediatrik resüsitasyonla yeniden keşfedildi."),
  hatirlatma(
    "Damar yolu yoksa hemen İO.",
    "Humerus yüksek akım.",
    "Bilinçliye lidokain.",
    "24 saatten fazla değil."),
  sinav(
    "İO yoldan verilen ilaçların etkisi IV ile benzerdir.",
    "Kırık kemiğe İO yapılmaz."),
  pratik(
    "İO hattını sık kontrol et; bacak şişiyorsa infüzyonu durdur.",
    "Kemik iliği aspiratı glukoz ve kan grubu için kullanılabilir (laboratuvara bildir)."),
  vakalar(
    vaka("Kurgu vaka", "Kardiyak arrestte obez hasta, iki deneme sonrası damar yolu yok.",
         "Yaklaşım?",
         "Proksimal humerusa 45 mm iğneyle İO, flush, adrenalin; basınçlı torba ile sıvı.")),
 ],
 [IO, ERC_PLS, UTD("Intraosseous infusion", "intraosseous access adult")])

# ---------------------------------------------------------------- Göğüs tüpü
konu("gogus-tupu", "Göğüs tüpü", CH, "BTS 2023 plevra rehberi",
 ["Endikasyonlar: tansiyon pnömotoraks (önce dekompresyon), büyük veya semptomatik pnömotoraks, hemotoraks, ampiyem, malign efüzyon.",
  "Güvenli üçgen: latissimus dorsi ön kenarı, pektoralis major lateral kenarı ve meme başı seviyesi (5. interkostal aralık) arasında, orta aksiller hat.",
  "Çoğu pnömotoraks ve sıvıda küçük çaplı (≤ 14 F) Seldinger tüpü yeterli; travmatik hemotoraksta 28-32 F (bazı kanıtlar 14 F'nin de yeterli olabileceğini gösterir) [T].",
  "Primer spontan pnömotoraksta belirti azsa konservatif izlem veya aspirasyon ilk seçenektir (BTS 2023).",
  "Travmada masif hemotoraks: ilk drenaj > 1500 mL veya saatte > 200 mL 2-4 saat: torakotomi."],
 [
  B("islem", "Açık (künt diseksiyon) teknik", 3,
    tb(["Adım", "Ayrıntı"],
       ["1", "Pozisyon: kol başın arkasında; güvenli üçgen"],
       ["2", "Lokal anestezi (cilt, kot periostu, plevra) ± sistemik analjezi"],
       ["3", "Kot üst kenarına paralel 2-3 cm kesi (nörovasküler demet kot alt kenarında)"],
       ["4", "Künt diseksiyon, plevrayı delme, parmakla kontrol (yapışıklık, akciğer)"],
       ["5", "Tüpü apikal-posteriora yönlendir, sabitle, su altı drenaj"],
       ["6", "Akciğer grafisi; dalgalanma ve hava kaçağını kontrol et"],
       refs=["btspl23"]),
    li("Tansiyon pnömotoraksta iğne dekompresyonu erişkinde 4.-5. interkostal aralık orta aksiller hat veya 2. interkostal aralık orta klavikular hat; ardından göğüs tüpü.",
       "Tüp sonrası hızlı genişleme ödemi: büyük, uzun süreli pnömotoraksta yavaş drenaj.",
       refs=["btspl23"])),
  enteresan(
    "Kapalı su altı drenaj sistemi 1875'te Hewett tarafından ampiyem için tanımlandı; tek yönlü valf prensibi bugün de aynıdır."),
  hatirlatma(
    "Güvenli üçgen.",
    "Kotun üst kenarı.",
    "Çoğuna küçük tüp yeter.",
    "> 1500 mL: torakotomi."),
  sinav(
    "Göğüs tüpü kotun üst kenarından girer (interkostal damarlar alt kenarda).",
    "Primer spontan pnömotoraks genç, uzun boylu, sigara içen erkeklerde sık."),
  pratik(
    "Parmakla plevra içini yoklamadan tüpü sokma; diyafram altına girme riskini azaltır.",
    "Tüp kenetlenmeden (klemp) taşınmamalı, drenaj şişesi hasta seviyesinin altında tutulmalı."),
  vakalar(
    vaka("Kurgu vaka", "Künt travma, sol hemitoraksta solunum sesi azalmış, eFAST'ta sol plevral sıvı, KB 95/60.",
         "Yaklaşım?",
         "Hemotoraks: sol güvenli üçgenden göğüs tüpü, drenajı ölç (ilk > 1500 mL veya saatte > 200 mL ise torakotomi), kan ürünleri, TXA.")),
 ],
 [BTS_PL, UTD("Placement and management of thoracostomy tubes and catheters in adults and children", "chest tube insertion")])

# ---------------------------------------------------------------- Perikardiyosentez
konu("perikardiyosentez", "Perikardiyosentez", CH, "ESC 2025 perikardit rehberi",
 ["Kardiyak tamponadda hayat kurtarıcıdır: hipotansiyon, taşikardi, JVD, pulsus paradoksus; EKO'da sağ atriyum ve sağ ventrikül diyastolik kollapsı, dilate VKİ.",
  "Travmatik tamponadda tercih cerrahi (torakotomi veya sternotomi); perikardiyosentez geçici köprü olabilir.",
  "Aort diseksiyonuna bağlı tamponadda perikardiyosentezden kaçın (kanamayı artırır), acil cerrahi.",
  "USG eşliğinde, en çok sıvının ve en kısa mesafenin olduğu nokta seçilir (subksifoid, apikal veya parasternal).",
  "Az miktarda sıvı (50-100 mL) bile hemodinamiyi belirgin düzeltebilir; pigtail kateter bırakılabilir."],
 [
  B("islem", "USG eşliğinde perikardiyosentez", 3,
    tb(["Adım", "Ayrıntı"],
       ["Pozisyon", "Baş 30-45° yukarı"],
       ["Yer", "USG ile en büyük sıvı cebi; karaciğer veya akciğer yolu üzerinde olmamalı"],
       ["Parasternal yaklaşım", "İnternal torasik arterden kaçınmak için sternumdan 3-5 cm lateral"],
       ["Subksifoid", "Ksifoid altından sol omuza doğru, 30-45° açıyla"],
       ["Doğrulama", "Çalkalanmış SF enjeksiyonu ile perikardda kabarcık görülmesi"],
       ["Sonra", "Pigtail kateter, sıvı analizi, kardiyoloji"],
       refs=["escperi"])),
  enteresan(
    "Beck üçlüsü (hipotansiyon, JVD, boğuk kalp sesleri) 1935'te tanımlandı; ancak gerçek hastaların az bir kısmında üçü birlikte bulunur. Bugün tanının anahtarı POCUS'tur."),
  hatirlatma(
    "Tamponad: EKO ile tanı.",
    "USG eşliğinde.",
    "Travma ve diseksiyonda cerrahi.",
    "Az sıvı, büyük fark."),
  sinav(
    "Pulsus paradoksus: inspirasyonda sistolik KB'de > 10 mmHg düşüş.",
    "Elektriksel alternans büyük perikard sıvısında görülür."),
  pratik(
    "Tamponadlı hastada entübasyon ve pozitif basınçlı ventilasyon arreste yol açabilir; önce drenaj.",
    "Sıvı bolusu (500 mL) perikardiyosentez hazırlanırken geçici yarar sağlayabilir."),
  vakalar(
    vaka("Kurgu vaka", "Akciğer kanserli hasta, dispne ve hipotansiyon (80/50), JVD; POCUS'ta büyük perikard sıvısı ve sağ ventrikül diyastolik kollapsı.",
         "Yaklaşım?",
         "Malign tamponad: sıvı bolusu, USG eşliğinde perikardiyosentez (pigtail), sıvı analizi ve sitoloji, kardiyoloji; entübasyondan kaçın.")),
 ],
 [ESC_PER, UTD("Emergency pericardiocentesis", "pericardiocentesis ultrasound guided")])

# ---------------------------------------------------------------- LP
konu("lomber-ponksiyon", "Lomber ponksiyon", CH, "Nath 2018 (Lancet) + Hasbun 2001",
 ["LP öncesi BT gerektirenler: bilinç bozukluğu, fokal nörolojik bulgu, papil ödemi, yeni nöbet, immünsüpresyon, bilinen SSS lezyonu.",
  "Bakteriyel menenjit şüphesinde BT veya LP için antibiyotiği geciktirme; önce kan kültürü, deksametazon ve antibiyotik.",
  "Atravmatik (kalem uçlu) iğne post-dural ponksiyon baş ağrısını belirgin azaltır.",
  "Antikoagülan ve trombositopenide (genellikle < 40-50.000) spinal hematom riski; kılavuzlara göre bekle veya düzelt [T].",
  "Açılış basıncı yan yatar pozisyonda ölçülür (normal 10-20 cmH₂O)."],
 [
  B("bos", "BOS yorumu", 3,
    tb(["Tablo", "Hücre", "Protein", "Glukoz (BOS/serum)"],
       ["Normal", "< 5 lenfosit", "15-45 mg/dL", "> 0,6"],
       ["Bakteriyel", "Yüksek, nötrofil", "Yüksek", "< 0,4"],
       ["Viral", "Lenfosit", "Normal-hafif yüksek", "Normal"],
       ["Tüberküloz, mantar", "Lenfosit", "Çok yüksek", "Düşük"],
       ["SAK", "Eritrosit; ksantokromi (≥ 12 saat sonra)", "Yüksek", "Normal"],
       refs=["hasbun"]),
    li("Travmatik LP'de eritrosit sayısı tüp 1'den tüp 4'e azalır; SAK'ta sabit kalır (güvenilir değil, ksantokromi daha iyi).",
       "Post-dural ponksiyon baş ağrısı: ayağa kalkınca artar; sıvı, kafein, analjezik; dirençte epidural kan yaması.",
       refs=["lpigne"])),
  enteresan(
    "Heinrich Quincke 1891'de LP'yi hidrosefali tedavisi için tanımladı; sonraki yüzyılda iğne ucunun şekli baş ağrısını belirleyen en önemli etken olarak ortaya çıktı."),
  hatirlatma(
    "BT gerekenleri bil.",
    "Antibiyotiği geciktirme.",
    "Atravmatik iğne.",
    "Açılış basıncı yan yatarak."),
  sinav(
    "LP L3-L4 veya L4-L5 aralığından yapılır (krista iliakaların üst hizası L4).",
    "Ksantokromi SAK'tan en az 12 saat sonra güvenilir."),
  pratik(
    "Obez hastada USG ile orta hattı ve aralığı işaretle.",
    "Oturur pozisyon daha kolaydır ama açılış basıncı için yan yatar pozisyon gerekir."),
  vakalar(
    vaka("Kurgu vaka", "25 yaşında, ateş, baş ağrısı, ense sertliği; bilinç açık, fokal bulgu yok, papil ödemi yok, immünsüpresyon yok.",
         "BT gerekli mi?",
         "Hayır (Hasbun ölçütleri negatif): kan kültürü, deksametazon ve seftriakson (+ gerekirse vankomisin, ampisilin), ardından atravmatik iğneyle LP.")),
 ],
 [LP_IGNE, HASBUN, UTD("Lumbar puncture: Technique, contraindications, and complications in adults", "lumbar puncture technique")])

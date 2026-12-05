from yazim import *
from kaynakca import UTD
from kaynakca_pocus import *
from galeri_pocus import GALERI, NOT

CH = "pocus-ve-goruntuleme"

# ---------------------------------------------------------------- eFAST
konu("efast", "EFAST", CH, "ACEP 2023 + Cochrane 2018",
 ["eFAST: sağ üst kadran (Morison), sol üst kadran (splenorenal), pelvis, subksifoid kardiyak + iki taraflı akciğer (pnömotoraks, hemotoraks).",
  "Hemodinamik instabil künt travmada pozitif FAST: laparotomi; negatif FAST başka kanama kaynağını araştırmayı gerektirir.",
  "Stabil hastada negatif FAST organ yaralanmasını dışlamaz (duyarlılık sınırlı); BT gerekir.",
  "Pnömotoraks: akciğer kayması yok, B çizgisi yok, M modda 'barkod' işareti; akciğer noktası tanı koydurucudur.",
  "Seri FAST tekrarları ilk 30 dakikadan sonra duyarlılığı artırır; en az 200-500 mL serbest sıvı gerekir (Trendelenburg ile Morison'da daha az)."],
 [
  GALERI["efast"],
  B("pencere", "Pencereler", 3,
    tb(["Pencere", "Bakılan", "İpucu"],
       ["Sağ üst kadran", "Morison poşu, karaciğer ucu, sağ diyafram üstü", "Karaciğerin kaudal ucu en duyarlı nokta"],
       ["Sol üst kadran", "Dalak çevresi (subfrenik), splenorenal", "Prob daha arka ve yukarı"],
       ["Pelvis", "Mesane arkası (Douglas)", "Mesane doluyken daha iyi"],
       ["Subksifoid", "Perikard sıvısı", "Olmazsa parasternal uzun eksen"],
       ["Akciğer (ön göğüs)", "Kayma, B çizgisi, akciğer noktası", "Lineer veya fazlı dizi"],
       refs=["acepus23", "fastcoch"])),
  enteresan(
    "FAST 1990'larda Kuzey Amerika'da travma bakımına girdi; ancak Almanya ve Japonya'da cerrahlar 1970'lerden beri karın ultrasonunu travmada kullanıyordu."),
  hatirlatma(
    "4 + 2 pencere.",
    "İnstabil + pozitif = ameliyathane.",
    "Negatif FAST dışlamaz.",
    "Seri tekrar."),
  sinav(
    "Morison poşu en duyarlı FAST penceresidir.",
    "Kostofrenik açıda 'spine sign' hemotoraksı gösterir."),
  pratik(
    "FAST'ı birincil bakı (C/dolaşım) sırasında yap; hastayı taşımadan karar ver.",
    "Pelvik kırıkta pozitif pelvik pencere ekstraperitoneal kanamayı da gösterebilir; dikkatli yorumla."),
  vakalar(
    vaka("Kurgu vaka", "Motosiklet kazası, KB 80/50, nabız 130; eFAST'ta Morison poşunda sıvı, akciğer kayması iki tarafta var.",
         "Karar?",
         "İnstabil + pozitif FAST: masif transfüzyon, TXA, acil laparotomi; BT için bekletme.")),
 ],
 [ACEP_US, FAST_COCH, UTD("Emergency ultrasound in adults with abdominal and thoracic trauma", "eFAST")], notu=NOT)

# ---------------------------------------------------------------- RUSH
konu("rush", "RUSH", CH, "Perera 2010",
 ["RUSH: şokta 'pompa, tank, borular' sırasıyla hızlı POCUS taraması.",
  "Pompa: perikard sıvısı (tamponad), sol ventrikül fonksiyonu, sağ ventrikül genişlemesi (PE).",
  "Tank: VCİ (çap ve solunum değişimi), FAST, plevral sıvı, akciğer (pnömotoraks, ödem).",
  "Borular: abdominal aort (anevrizma), aort kökü (diseksiyon), DVT (iki nokta kompresyon).",
  "Bulgu kombinasyonu şok tipini (hipovolemik, kardiyojenik, obstrüktif, distributif) belirlemeye yardım eder."],
 [
  GALERI["rush"],
  B("tablo", "Şok tipine göre RUSH", 3,
    tb(["Şok", "Pompa", "Tank", "Borular"],
       ["Hipovolemik", "Hiperdinamik, küçük kalp", "Küçük, kollabe VCİ; serbest sıvı?", "AAA? Diseksiyon?"],
       ["Kardiyojenik", "Zayıf kasılma, dilate", "Dolgun VCİ, B çizgileri, plevral sıvı", "Normal"],
       ["Obstrüktif", "Tamponad, sağ ventrikül dilatasyonu", "Dolgun VCİ; kayma yok (pnömotoraks)", "DVT"],
       ["Distributif", "Hiperdinamik (erken)", "Normal veya küçük VCİ", "Normal"],
       refs=["rush"])),
  enteresan(
    "RUSH'ın 'pompa, tank, borular' benzetmesi, karmaşık şok fizyolojisini bir tesisatçının bakış açısıyla basitleştirdiği için eğitimde çok sevilir."),
  hatirlatma(
    "Pompa, tank, borular.",
    "Tamponad, PE, pnömotoraks ara.",
    "AAA ve diseksiyon.",
    "Tekrar değerlendir."),
  sinav(
    "McConnell işareti: sağ ventrikül serbest duvar hipokinezisi, apeks korunmuş (akut PE).",
    "Dolgun ve solunumla değişmeyen VCİ obstrüktif veya kardiyojenik şoku düşündürür."),
  pratik(
    "Sıvı yanıtını VCİ yerine pasif bacak kaldırma + VTI ile değerlendirmek daha güvenilirdir.",
    "Her müdahaleden sonra bulguları tekrar kontrol et."),
  vakalar(
    vaka("Kurgu vaka", "Açıklanamayan hipotansiyon; POCUS'ta dilate sağ ventrikül, D şekilli sol ventrikül, dolgun VCİ, sağ femoral vende kompresyonla kapanmayan trombüs.",
         "Tanı ve yaklaşım?",
         "Obstrüktif şok, masif PE: sistemik tromboliz (kontrendikasyon yoksa), dikkatli sıvı, noradrenalin.")),
 ],
 [RUSH, UTD("Emergency ultrasound in adults with undifferentiated hypotension", "RUSH exam shock ultrasound")], notu=NOT)

# ---------------------------------------------------------------- Akciğer USG
konu("akciger-usg-blue", "Akciğer USG (BLUE)", CH, "Lichtenstein 2008 + uluslararası öneriler 2012",
 ["A çizgileri: plevraya paralel tekrarlayan yansımalar, normal havalanma (veya pnömotoraks, kayma yoksa).",
  "B çizgileri: plevradan derine uzanan, A çizgilerini silen dikey çizgiler; bir alanda ≥ 3 B çizgisi interstisyel sendrom (ödem, pnömoni, ARDS).",
  "Akciğer kayması yokluğu + akciğer noktası: pnömotoraks.",
  "Konsolidasyon: hepatizasyon, dinamik hava bronkogramı (pnömoni); plevral sıvı: anekoik alan, 'sinüzoid' işareti.",
  "BLUE protokolü akut solunum yetmezliğinde tanı doğruluğunu artırır (%90'a yakın)."],
 [
  GALERI["akciger-usg-blue"],
  B("blue", "BLUE profilleri", 3,
    tb(["Profil", "Bulgu", "Tanı"],
       ["A profili + DVT", "İki tarafta A çizgisi, kayma var, DVT var", "PE"],
       ["A profili, DVT yok, PLAPS var", "Posterolateral alveolar/plevral sendrom", "Pnömoni"],
       ["A profili, DVT yok, PLAPS yok", "Normal profil", "KOAH veya astım"],
       ["B profili", "İki tarafta yaygın B çizgisi, kayma var", "Akciğer ödemi"],
       ["B' profili", "B çizgileri + kayma yok", "Pnömoni"],
       ["A/B profili", "Bir tarafta A, diğer tarafta B", "Pnömoni"],
       ["C profili", "Ön konsolidasyon", "Pnömoni"],
       ["A' profili + akciğer noktası", "Kayma yok, A çizgisi", "Pnömotoraks"],
       refs=["blue", "luskons"])),
  enteresan(
    "Uzun yıllar 'hava ultrasonun düşmanıdır' denildi; Daniel Lichtenstein'ın çalışmaları, akciğerin artefaktlarının kendisinin tanı koydurduğunu göstererek bu görüşü değiştirdi."),
  hatirlatma(
    "A normal, B ödem.",
    "Kayma yok + akciğer noktası = pnömotoraks.",
    "PLAPS = pnömoni.",
    "BLUE + DVT = PE."),
  sinav(
    "M modda 'deniz kıyısı' işareti normal kaymayı, 'barkod' işareti pnömotoraksı gösterir.",
    "Akciğer noktası pnömotoraks için %100'e yakın özgüldür."),
  pratik(
    "Dispneli hastada akciğer grafisi beklenirken 2 dakikalık akciğer USG ödem ile KOAH'ı ayırabilir.",
    "Entübasyon sonrası tek taraflı kayma yokluğu sağ ana bronş entübasyonunu düşündürür."),
  vakalar(
    vaka("Kurgu vaka", "72 yaşında, akut dispne, SpO₂ %85; USG'de iki tarafta yaygın B çizgileri, akciğer kayması var, küçük plevral sıvılar.",
         "Tanı?",
         "B profili: kardiyojenik akciğer ödemi; CPAP/NIV, nitrat, diüretik.")),
 ],
 [BLUE, LUS_KONS, LUS_VERI, UTD("Bedside pleural and lung ultrasonography in adults", "lung ultrasound BLUE protocol")], notu=NOT)

# ---------------------------------------------------------------- Kardiyak POCUS
konu("kardiyak-pocus", "Kardiyak POCUS", CH, "Uluslararası öneriler 2014",
 ["Odaklı kardiyak USG 5 soruya cevap arar: perikard sıvısı, sol ventrikül fonksiyonu, sağ ventrikül genişlemesi, VCİ, kardiyak aktivite (arrestte).",
  "Pencereler: parasternal uzun ve kısa eksen, apikal dört boşluk, subksifoid.",
  "Sol ventrikül fonksiyonu göz kararı (iyi, orta, kötü) ve E noktası septal ayrılma (EPSS > 7 mm düşük EF).",
  "Sağ ventrikül/sol ventrikül oranı > 1 ve D şekilli septum: sağ ventrikül yüklenmesi (PE, pulmoner hipertansiyon).",
  "Arrestte kontrol sırasında 10 saniyeyi aşma; kayıt yapıp sonra izle."],
 [
  GALERI["kardiyak-pocus"],
  B("tablo", "Bulgular", 3,
    tb(["Soru", "Bulgu", "Anlam"],
       ["Perikard sıvısı", "Kalp çevresinde anekoik alan; sağ kalp diyastolik kollapsı", "Tamponad"],
       ["Sol ventrikül", "Hiperdinamik / normal / azalmış", "Şok tipini ayırma"],
       ["Sağ ventrikül", "Dilate, McConnell, septum D", "PE, sağ ventrikül yetmezliği"],
       ["VCİ", "< 2 cm ve > %50 kollaps / > 2 cm ve < %50", "Düşük / yüksek sağ atriyum basıncı"],
       ["Arrest", "Kalp hareketi var/yok", "Prognoz, PEA'da yalancı PEA"],
       refs=["focus"]),
    li("Perikard yağı sadece önde görülür ve ekojeniktir; sıvı ise arkada (inen aortun önünde) birikir.",
       refs=["focus"])),
  enteresan(
    "Yalancı PEA'da monitörde ritim var, nabız alınamıyor, ama POCUS'ta kalp kasılıyor; bu hastalar gerçek PEA'dan çok daha iyi prognozludur ve vazopresöre yanıt verebilir."),
  hatirlatma(
    "5 soru.",
    "4 pencere.",
    "Arrestte 10 saniye.",
    "Sıvı arkada, yağ önde."),
  sinav(
    "Plevral sıvı inen aortun arkasında, perikard sıvısı önünde görülür (parasternal uzun eksen).",
    "EPSS > 7 mm düşük ejeksiyon fraksiyonunu düşündürür."),
  pratik(
    "Subksifoid pencerede hastanın dizlerini bükmek karın kaslarını gevşetir.",
    "Bulguları kayıt altına al ve tıbbi kayda yaz."),
  vakalar(
    vaka("Kurgu vaka", "Arrest, monitörde dar kompleksli ritim 50/dk, nabız yok; POCUS'ta zayıf ama koordine kalp kasılması.",
         "Anlamı?",
         "Yalancı PEA (çok düşük debi): CPR'ye devam, adrenalin; geri döndürülebilir nedenleri ara; bazı merkezler vazopresör infüzyonu ile bası olmadan desteklemeyi tartışır [T].")),
 ],
 [FOCUS, UTD("Emergency ultrasound in adults with undifferentiated hypotension", "focused cardiac ultrasound")], notu=NOT)

# ---------------------------------------------------------------- DVT USG
konu("dvt-usg", "DVT USG", CH, "Meta-analiz 2019",
 ["Acil hekiminin yaptığı iki bölge (veya genişletilmiş) kompresyon USG'nin DVT için duyarlılığı ve özgüllüğü yüksektir (≈ %95).",
  "Bölge 1: ortak femoral ven ve safenofemoral bileşke, femoral ven bifurkasyonu. Bölge 2: popliteal ven (popliteal fossa) ve trifurkasyona kadar.",
  "Normal ven prob basısıyla tamamen kapanır; kapanmıyorsa DVT.",
  "İki nokta USG negatif ama klinik şüphe yüksekse 1 hafta sonra tekrar veya tüm bacak USG.",
  "Doppler akım tanı için gerekmez; kompresyon esastır."],
 [
  GALERI["dvt-usg"],
  B("teknik", "Teknik", 2,
    tb(["Adım", "Ayrıntı"],
       ["Pozisyon", "Baş hafif yukarı, bacak dış rotasyon ve diz hafif fleksiyonda"],
       ["Prob", "Lineer, enine kesit"],
       ["Femoral", "Arter-ven yan yana; safen birleşim yerinden femoral bifurkasyonun distaline kadar 1-2 cm aralarla bas"],
       ["Popliteal", "Ven arterin yüzeyinde (ekranda üstte)"],
       ["Yorum", "Ven tamamen kapanıyor = normal; kapanmıyor = DVT"],
       refs=["dvtma"])),
  enteresan(
    "Popliteal fossada ven arterin üstünde (yüzeyel) yer alır; 'popliteal ven ekranda üstte' kuralı yeni başlayanların en sık yaptığı hatayı önler."),
  hatirlatma(
    "İki bölge.",
    "Kompresyon esas.",
    "Kapanmıyorsa DVT.",
    "Şüphe sürerse tekrar."),
  sinav(
    "Baker kisti DVT'yi taklit edebilir.",
    "Akut trombüs genellikle anekoik ve hafif genişlemiş vende."),
  pratik(
    "Arteri bastırmamaya dikkat et; yeterli basınç arterin hafif deforme olduğu kadardır.",
    "Wells skoru ve D-dimer ile birlikte kullan."),
  vakalar(
    vaka("Kurgu vaka", "Sol baldırda şişlik, Wells 2; POCUS'ta sol ortak femoral ven kompresyonla kapanmıyor.",
         "Yaklaşım?",
         "Proksimal DVT: antikoagülasyon (DOAK), PE belirtilerini sor.")),
 ],
 [DVT_MA, UTD("Clinical presentation and diagnosis of the nonpregnant adult with suspected deep vein thrombosis of the lower extremity", "point of care ultrasound DVT")], notu=NOT)

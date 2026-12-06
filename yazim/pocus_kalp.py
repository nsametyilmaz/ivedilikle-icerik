from yazim import *
from kaynakca import UTD
from kaynakca_pocus import *
from galeri_pocus import g, SUB, VCI

CH = "pocus-ve-goruntuleme"
NOTU = ("Genişletildi: 12 açılır alt başlık (pencereler, kısa eksen düzeyleri, apikal 5 boşluk, TAPSE, MAPSE, 60/60, LVOT VTI, "
        "acil serviste EF ölçümü), 14 yeni görsel ve her pencere ile ölçüm için Yanıltır / Yanıtlar.")

# ---------------------------------------------------------------- alt başlıklar
PENCERELER = alt(
    "Pencereler ve prob",
    g("kardiyak-pencereler", "Dört temel pencere", "Parasternal uzun ve kısa eksen, apikal dört boşluk ve subksifoid; fazlı dizi prob. Kardiyoloji ön ayarında ekran işareti sağdadır."),
    p("Fazlı dizi (sektör) prob, kardiyak ön ayar. Kardiyoloji düzeninde ekran işareti sağdadır; abdominal ön ayarla bakıyorsan bütün görüntü ayna gibi ters döner, etiketleri buna göre oku."),
    tb(["Soru", "Bulgu", "Anlam"],
       ["Perikard sıvısı", "Kalp çevresinde anekoik alan; sağ kalp diyastolik kollapsı", "Tamponad"],
       ["Sol ventrikül", "Hiperdinamik / normal / azalmış", "Şok tipini ayırma"],
       ["Sağ ventrikül", "Dilate, McConnell, D işareti, TAPSE düşük", "PE, sağ ventrikül yetmezliği"],
       ["VCİ", "< 2 cm ve > %50 kollaps / > 2 cm ve < %50", "Düşük / yüksek sağ atriyum basıncı"],
       ["Arrest", "Kalp hareketi var/yok", "Prognoz, yalancı PEA"],
       refs=["focus"]),
    yaniltir("Ön ayarı kontrol etmeden yorum yapmak: abdominal ön ayarda sağ ve sol yer değiştirir.",
             "Tek pencereye güvenmek: her bulguyu en az iki pencerede doğrula."),
    yanitlar("Hastayı sol yana çevirmek ve sol kolu başın üstüne almak parasternal ve apikal pencereleri belirgin iyileştirir.",
             "Görüntüyü kaydet (klip) ve yavaş oynat; kısa bakışta kaçan hareket bozukluğu kayıtta görülür."),
    sub="Prob, ön ayar ve 5 temel soru")

PSLA = alt(
    "Parasternal uzun eksen",
    g("kardiyak-psla-normal", "Parasternal uzun eksen: normal", "Sternumun solunda 3-4. aralık, işaret sağ omza. Önde sağ ventrikül, ortada sol ventrikül ve mitral kapak, sağda aort kökü ve sol atriyum, arkada inen aorta."),
    g("kardiyak-psla-perikard-plevra", "Perikard mı, plevra mı?", "Perikard sıvısı inen aortanın önünde ve AV oluğunda incelir; plevral sıvı inen aortanın arkasına uzanır."),
    g("kardiyak-tamponad", "Tamponad", "Çevresel sıvı ve sağ ventrikül serbest duvarının diyastolde içe çökmesi; VCİ dolgun."),
    p("Sternumun solunda 3-4. aralık, prob işareti sağ omza. Sol ventrikül ekranda yatay uzanmalı; apeks ekranın solunda, aort kökü sağında. Sol ventrikül işlevi, perikard sıvısı, aort kökü ve mitral hareket bu pencerede en kolay görülür."),
    yaniltir("Perikard yağı: önde, ekojen ve kalple birlikte hareket eder; sıvı sanılır. Gerçek sıvı arkada birikir.",
             "Plevral sıvı: inen aortanın arkasına uzanır; perikard sıvısı önünde kalır.",
             "Eğik kesit sol ventrikülü kısaltır; EPSS ve fraksiyonel kısalma yanlış çıkar."),
    yanitlar("Aort kökü, sol atriyum ve sağ ventrikül çıkış yolu aşağı yukarı eşit çaptadır (1:1:1); biri belirgin büyükse dikkat.",
             "Aort kökü > 4 cm veya kökte flep: diseksiyon ve anevrizma açısından ileri görüntüleme.",
             "Tamponadda en erken bulgu çoğunlukla sağ atriyumun sistolik, sonra sağ ventrikülün diyastolik çökmesidir."),
    sub="İlk bakılacak pencere")

PSSA = alt(
    "Parasternal kısa eksen: tabandan apekse",
    g("kardiyak-pssa-duzeyler", "Kısa eksen: 5 düzey", "Uzun eksenden probu 90° saat yönünde çevir (işaret sol omza). Prob yerinde kalır; ışını sağ omuzdan sol kalçaya doğru yelpazeleyerek pulmoner arterden apekse in."),
    g("kardiyak-pssa-pulmoner", "1. Pulmoner arter düzeyi", "Aort düzeyinden ışını biraz daha tabana yönelt: ana pulmoner arter ve sağ-sol dallanması. 60/60 için PW kapısı RVOT'ta, pulmoner kapağın hemen proksimaline konur."),
    g("kardiyak-pssa-aort", "2. Aort kapağı düzeyi", "Ortada üç yaprakçıklı aort kapağı ('Mercedes'), çevresinde saat yönünde sağ atriyum, triküspit, RVOT, pulmoner kapak; arkada sol atriyum."),
    g("kardiyak-pssa-mitral", "3. Mitral düzeyi", "Diyastolde açılan, sistolde kapanan 'balık ağzı'. Mitral darlık ve yaprakçık hareketi; bazal segmentler."),
    g("kardiyak-pssa-normal", "4. Papiller kas düzeyi", "Sol ventrikül yuvarlak (O), iki papiller kas görünür, sağ ventrikül yanında hilal. Üç koroner arterin beslediği segmentler aynı kesitte: duvar hareketi için en değerli düzey."),
    g("kardiyak-pssa-apeks", "5. Apeks düzeyi", "Küçük kavite, papiller kas yok. Apikal segmentler (LAD alanı), apikal trombüs ve anevrizma."),
    g("kardiyak-pssa-d-isareti", "D işareti", "Sağ ventrikül basınç/hacim yükünde septum düzleşir, sol ventrikül D şeklini alır."),
    tb(["Düzey", "Ne görülür", "Ne için"],
       ["Pulmoner arter", "Ana PA ve dallanma", "RVOT Doppler (60/60), PA'da trombüs nadiren"],
       ["Aort kapağı", "Mercedes, RVOT, sol atriyum", "Aort kapağı, triküspit, RVOT çapı"],
       ["Mitral", "Balık ağzı", "Mitral darlık, bazal duvar"],
       ["Papiller kas", "Yuvarlak sol ventrikül, iki papiller kas", "EF göz kararı, duvar hareketi, D işareti"],
       ["Apeks", "Küçük kavite", "Apikal duvar, trombüs"],
       refs=["ase2015"]),
    yaniltir("Oval sol ventrikül eğik kesittir; D işareti sanılır. Önce yuvarlak kesiti bul.",
             "Papiller kaslar kitle veya trombüs sanılabilir; iki taneler ve duvara bağlıdırlar.",
             "D işareti tek başına PE demek değildir: kronik pulmoner hipertansiyon ve sağ ventrikül infarktında da olur."),
    yanitlar("Septum yalnız diyastolde düzleşiyorsa hacim yükü, sistolde de düzleşiyorsa basınç yükü düşün.",
             "Papiller düzeyde sol ventrikülü saat kadranı gibi düşün: üç koroner alanını tek kesitte karşılaştırırsın."),
    sub="Pulmoner arter, aort kapağı, mitral, papiller kas, apeks")

A4C = alt(
    "Apikal dört boşluk",
    g("kardiyak-a4c-normal", "Apikal dört boşluk: normal", "Apeks vurusu (5. aralık), işaret hastanın soluna. Sağ ventrikül/sol ventrikül oranı normalde < 1 (≈ 0,6); apeksi sol ventrikül oluşturur."),
    g("kardiyak-a4c-sag-ventrikul", "Sağ ventrikül genişlemesi", "Sağ ventrikül ≥ sol ventrikül ve apeksi paylaşıyor. McConnell işareti: serbest duvar hareketsiz, apeks kasılıyor (akut PE)."),
    p("Apeks vurusunun olduğu yerde (çoğunlukla 5. aralık, ön-orta aksiller hat), işaret hastanın soluna, ışın sağ omza. Septum ekranın ortasında dikey durmalı. Sağ-sol ventrikül oranı, TAPSE, MAPSE, triküspit yetersizliği hızı ve Simpson EF bu pencereden ölçülür."),
    yaniltir("Apeksi kısaltma (foreshortening): prob apeksin bir aralık yukarısındaysa sol ventrikül kısa ve yuvarlak görünür, hacim ve EF yanlış çıkar.",
             "Prob fazla mediale kayarsa sağ ventrikül küçük, laterale kayarsa büyük görünür; sağ-sol oranını yanlış hesaplatır.",
             "Sağ ventrikül genişlemesi kronik akciğer hastalığında ve kronik pulmoner hipertansiyonda da vardır; serbest duvar kalınlığı > 5 mm kroniği düşündürür."),
    yanitlar("Hastayı sol yana çevir, apeks vurusunu elle bul ve probu oraya koy.",
             "Septum dikey ve ekran ortasında, apeks ekranın tepesinde sivri: doğru kesit.",
             "McConnell + akut tablo: PE olasılığı yüksek; ama McConnell sağ ventrikül infarktında da görülebilir."),
    sub="Sağ-sol karşılaştırma, TAPSE, MAPSE, Simpson")

A5C = alt(
    "Apikal beş boşluk",
    g("kardiyak-a5c", "Apikal beş boşluk", "Dört boşluktan ışını hafif öne eğ (probun kuyruğunu indir): LVOT ve aort kapağı ortaya çıkar. PW kapısı LVOT'ta, kapağın yaklaşık 0,5 cm proksimalinde."),
    p("Dört boşluk görüntüsü alındıktan sonra prob yerinden oynatılmadan ışın hafifçe öne yöneltilir; ekranın ortasında, iki atriyum arasında aort kökü ('beşinci boşluk') belirir. Kullanım: LVOT VTI (atım hacmi, sıvı yanıtı), aort darlığında CW Doppler, LVOT obstrüksiyonu."),
    yaniltir("Doppler açısı > 20° hızları ve VTI'yi olduğundan düşük ölçer.",
             "Kapı aort kapağının içine veya ötesine konursa hız yükselir, darlık sanılır; çok proksimale konursa mitral giriş akımı karışır.",
             "Hipertrofik kardiyomiyopati ve hipovolemide LVOT'ta dinamik daralma olabilir (geç tepe yapan 'hançer' biçimli zarf)."),
    yanitlar("Doğru kapı yerinde zarfın sonunda kapak kapanma tıkı (klik) görülür, açılma tıkı görülmez.",
             "Akım LVOT'tan uzaklaştığı için zarf taban çizgisinin altındadır; ekranda ölçeği ve taban çizgisini buna göre ayarla."),
    sub="LVOT ve aort kapağı")

SUBX = alt(
    "Subksifoid ve VCİ",
    *SUB, VCI[0], VCI[2], VCI[3],
    p("Ksifoidin altında prob neredeyse yatık, ışın sol omza, işaret hastanın sağına. Karaciğer akustik pencere olur. Arrestte ve ventile hastada en sık kullanılan pencere; göğüs basısını kesmeden bakılabilir."),
    yaniltir("VCİ ile aortu karıştırmak: aort sol tarafta, kalın duvarlı ve pulsatildir; VCİ sağ atriyuma girer.",
             "Mekanik ventilasyonda VCİ inspiryumda genişler; spontan solunumdaki kollaps kuralları geçerli değildir.",
             "Karın içi basınç artışı ve sağ kalp yetmezliği VCİ'yi dolgun gösterir; tek başına sıvı yanıtını öngörmez."),
    yanitlar("Dizleri bükmek karın kaslarını gevşetir, görüntü belirgin iyileşir.",
             "Subksifoid alınamıyorsa arrestte parasternal uzun eksene geç; göğüs basısı sırasında değil, nabız kontrolünde bak (< 10 sn)."),
    sub="Perikard sıvısı, arrest, VCİ")

TAPSE_MAPSE = alt(
    "TAPSE ve MAPSE",
    g("kardiyak-tapse", "TAPSE", "Apikal dört boşlukta M mod imleci lateral triküspit anulusundan geçer. Diyastol sonundan sistol tepesine anulusun apekse doğru hareketi. Normal ≥ 17 mm."),
    g("kardiyak-mapse", "MAPSE", "Aynı yöntem lateral mitral anulusta. ≥ 10 mm EF'nin büyük olasılıkla normal, < 8 mm düşük (< %50) olduğunu düşündürür [T]."),
    tb(["Ölçüm", "Normal", "Anlam"],
       ["TAPSE", "≥ 17 mm", "< 17 mm sağ ventrikül sistolik işlevi bozuk; PE'de < 16 mm sağ ventrikül disfonksiyonu (ESC 2019)"],
       ["MAPSE (lateral)", "≥ 10 mm", "< 8 mm sol ventrikül EF düşüklüğünü düşündürür; şokta kötü prognozla ilişkili"],
       refs=["ase_sv", "mapse"]),
    yaniltir("M mod imleci anulus hareket yönüne paralel değilse ölçüm olduğundan küçük çıkar.",
             "TAPSE yalnız uzun eksen kısalmasını ölçer: kalp cerrahisi sonrası düşük, ağır triküspit yetersizliğinde normal görünebilir.",
             "MAPSE bölgesel hareket bozukluğunda (lateral ile septal farklı) tek başına yanıltır."),
    yanitlar("Endokard sınırı kötü görülen hastada bile anulus parlak ve kolay izlenir: düşük görüntü kalitesinde en güvenilir sayılardan biri.",
             "TAPSE düşüklüğü + sağ ventrikül genişlemesi + McConnell, PE'de riski yükseltir; hemodinamik bozulmayı yakın izle."),
    sub="Anulus hareketi: sağ ve sol ventrikül")

SIXTY = alt(
    "60/60 işareti",
    g("kardiyak-6060", "60/60 işareti", "RVOT'ta PW Doppler ile akselerasyon zamanı < 60 ms VE triküspit yetersizliği gradyanı < 60 mmHg (ama yüksek): akut PE lehine."),
    p("Akselerasyon zamanı (AT): pulmoner akımın başlangıcından tepe hıza kadar geçen süre; kısa parasternal eksende, RVOT'ta pulmoner kapağın hemen proksimalinde PW Doppler ile ölçülür. TR gradyanı: dört boşlukta CW Doppler ile tepe hız (v), gradyan = 4v²."),
    p("Mantık: sağ ventrikül ani yüke uğradığında yüksek basınç üretemez; pulmoner basınç yükselir (AT kısalır) ama gradyan 60 mmHg'yi geçmez. Kronik pulmoner hipertansiyonda güçlenmiş sağ ventrikül daha yüksek gradyan üretir.", "6060"),
    yaniltir("Duyarlılığı düşüktür (yaklaşık üçte bir hastada): yokluğu PE'yi dışlamaz.",
             "Triküspit yetersizliği jeti yoksa veya açısı kötüyse gradyan ölçülemez ya da düşük çıkar.",
             "Önceden pulmoner hipertansiyonu olan hastada akut PE'de gradyan > 60 olabilir."),
    yanitlar("60/60 veya McConnell bulgusu varsa PE için özgüllük yüksektir (≈ %94-100).",
             "RVOT zarfında orta sistolik çentik pulmoner basınç yüksekliğini destekler."),
    sub="RVOT akselerasyon zamanı + TR gradyanı")

VTI = alt(
    "Atım hacmi: LVOT VTI",
    g("kardiyak-lvot-cap", "LVOT çapı", "Parasternal uzun eksende, büyütülmüş görüntüde, mezosistolde, aort kapağı tutunma yerinde içten içe. Normal ≈ 1,8-2,2 cm."),
    g("kardiyak-lvot-vti", "LVOT VTI", "Apikal 5 boşlukta PW Doppler; zarfın altındaki alan (VTI) cm cinsinden: kanın bir atımda aldığı yol. Normal ≈ 18-22 cm."),
    tb(["Değer", "Formül / eşik"],
       ["Atım hacmi (mL)", "LVOT alanı (cm²) × VTI (cm)"],
       ["LVOT alanı", "0,785 × çap² (π × r²)"],
       ["Kalp debisi", "Atım hacmi × nabız"],
       ["Düşük debi", "VTI < 15 cm (kardiyojenik şokta < 10 cm ağır)"],
       ["Sıvı yanıtı", "Pasif bacak kaldırma veya küçük sıvı yüklemesiyle VTI artışı ≥ %10-15"],
       refs=["vti"]),
    ornek("LVOT çapı 2,0 cm, VTI 20 cm, nabız 80/dk.",
          ["LVOT alanı = 0,785 × 2,0² = 3,14 cm²", "Atım hacmi = 3,14 × 20 ≈ 63 mL", "Kalp debisi = 63 × 80 ≈ 5,0 L/dk"],
          "Normal debi. Aynı hastada izlemde çap değişmez: VTI'yi izlemek yeterlidir."),
    yaniltir("Çap hatası karesiyle büyür: 2 mm hata atım hacminde %20'ye varan hata yapar.",
             "Doppler açısı > 20° VTI'yi düşük ölçer.",
             "Atriyal fibrilasyonda tek atım yanıltır: 5-10 atımın ortalamasını al. Aort darlığında ve LVOT obstrüksiyonunda formül geçersiz."),
    yanitlar("Mutlak sayı yerine değişim: aynı yerden, aynı açıyla ölçülen VTI'nin sıvı veya inotrop sonrası değişimi en değerli bilgidir.",
             "VTI tek başına güçlü bir prognoz göstergesidir; çap ölçmeden de kullanılır."),
    sub="Kalp debisi ve sıvı yanıtı")

# --------- EF yöntemleri (iç içe alt başlıklar)
EF_GOZ_ALT = alt(
    "Göz kararı (visual EF)",
    g("ef-goz-karari", "EF göz kararı", "Kısa eksende diyastol ve sistol: endokard içe hareketi ve duvar kalınlaşması. Hiperdinamik > %70, normal %50-70, orta düşük %30-50, ağır düşük < %30."),
    p("Acilde en hızlı ve en sık kullanılan yöntem. Deneyimli acil hekiminin kategorik tahmini kardiyoloğun ölçümüne yakındır.", "efgoz"),
    yaniltir("Taşikardi ve hipovolemi hiperdinamik görüntü verir; altta yatan düşük EF'yi gizleyebilir.",
             "Tek pencere ve eğik kesit, düşük görüntü kalitesi."),
    yanitlar("En az iki pencereden bak; klip kaydedip yavaş oynat.",
             "Sınırda kalınca EPSS veya MAPSE ile destekle."),
    sub="Hızlı, kategorik")
EF_EPSS_ALT = alt(
    "EPSS (E noktası septal ayrılma)",
    g("kardiyak-epss", "EPSS ölçümü", "Parasternal uzun eksende M mod çizgisi mitral ön yaprakçığın ucundan geçer. E noktası ile septum arası > 7 mm ise sol ventrikül EF'si düşüktür."),
    p("Normalde erken diyastolde (E dalgası) mitral ön yaprakçık septuma neredeyse değer. EF düştükçe sol ventrikül genişler ve akım azalır, yaprakçık septumdan uzak kalır. > 7 mm düşük EF'yi düşündürür; 0-7 mm normal.", "epss"),
    yaniltir("Mitral darlık ve mitral protez/onarım: yaprakçık iyi açılmaz, EPSS yüksek çıkar.",
             "Aort yetersizliği jeti ön yaprakçığı iter; asimetrik septal hipertrofi mesafeyi değiştirir.",
             "Apikal hareket bozukluğu olan hastada EPSS normal olabilir."),
    yanitlar("Tek ölçüm, yarım dakika; görüntü kalitesi kötüyse bile çoğunlukla alınır.",
             "M mod yoksa donmuş görüntüde yaprakçık ile septum arasındaki en kısa mesafeyi ölç."),
    sub="M mod, uzun eksen")
EF_MAPSE_ALT = alt(
    "MAPSE",
    p("Lateral mitral anulusun apekse doğru hareketi; görseli 'TAPSE ve MAPSE' alt başlığında. ≥ 10 mm EF'nin büyük olasılıkla normal, < 8 mm düşük olduğunu düşündürür [T].", "mapse"),
    yaniltir("Bölgesel hareket bozukluğu ve mitral anulus kalsifikasyonu.",
             "İmleç ile hareket yönü arasındaki açı ölçümü küçültür."),
    yanitlar("Endokard sınırı görülmeyen hastada EF için en güvenilir hızlı yöntemlerden biri.",
             "Mümkünse lateral ve septal anulusun ortalamasını al."),
    sub="M mod, dört boşluk")
EF_FS_ALT = alt(
    "Fraksiyonel kısalma (FS)",
    g("ef-fs-mmod", "Fraksiyonel kısalma", "Uzun eksende mitral uçları düzeyinde M mod: diyastol sonu (DSÇ) ve sistol sonu (SSÇ) iç çap. FS = (DSÇ − SSÇ) / DSÇ; normal ≈ %25-45."),
    p("Teichholz formülü çaplardan hacim ve EF hesaplar; cihazlar bunu otomatik yapar. Ancak yalnız bazal bir kesiti ölçtüğünden bölgesel bozuklukta güvenilmez.", "ase2015"),
    yaniltir("Eğik kesit (imleç sol ventrikül uzun eksenine dik değil) çapları büyütür.",
             "Septumun paradoks hareketi (sol dal bloğu, pacemaker, sağ ventrikül yükü) FS'yi bozar."),
    yanitlar("İmleci mitral uçlarının hemen altına, uzun eksene dik koy.",
             "FS < %25 düşük işlev lehine."),
    sub="M mod, çaplar")
EF_SIMPSON_ALT = alt(
    "Simpson (disk toplama)",
    g("ef-simpson", "Simpson yöntemi", "Dört (ve iki) boşlukta diyastol sonu ve sistol sonu endokard sınırı çizilir; cihaz diskleri toplayarak hacmi ve EF'yi hesaplar."),
    p("Kılavuzların önerdiği yöntemdir (iki düzlem). Normal EF erkekte ≥ %52, kadında ≥ %54; %41-51 hafif, %30-40 orta, < %30 ağır düşük.", "ase2015"),
    yaniltir("Apeksi kısaltma hacmi küçültür ve EF'yi yanlış verir.",
             "Endokard sınırı iyi görülmüyorsa sonuç güvenilmez; zaman alır, şoktaki hastada ilk tercih değildir."),
    yanitlar("Acilde tek düzlem (dört boşluk) kaba bir sayı verir; izlem için aynı yöntemi kullan.",
             "Yeni cihazlardaki otomatik (yapay zekâ destekli) EF ölçümleri hızlıdır ama görüntü kalitesine bağlıdır; göz kararıyla karşılaştır."),
    sub="Hacimden EF, referans yöntem")

EF = alt(
    "Acil serviste EF ölçümü",
    p("Acilde amaç kesin sayı değil, kategori: hiperdinamik, normal, düşük, ağır düşük. Bir yöntemle başla, sınırda kalırsan ikinci bir yöntemle destekle."),
    tb(["Yöntem", "Pencere", "Eşik", "Hız"],
       ["Göz kararı", "Uzun + kısa eksen, 4 boşluk", "Kategori", "Saniyeler"],
       ["EPSS", "Uzun eksen, M mod", "> 7 mm düşük", "< 1 dk"],
       ["MAPSE", "4 boşluk, M mod", "< 8 mm düşük, ≥ 10 mm normal", "< 1 dk"],
       ["FS / Teichholz", "Uzun eksen, M mod", "FS < %25 düşük", "1-2 dk"],
       ["Simpson", "4 (+2) boşluk", "EF < %52-54 düşük", "Birkaç dk"],
       ["LVOT VTI", "5 boşluk, PW", "VTI < 15 cm düşük debi", "1-2 dk"],
       refs=["ase2015", "epss", "mapse"]),
    EF_GOZ_ALT, EF_EPSS_ALT, EF_MAPSE_ALT, EF_FS_ALT, EF_SIMPSON_ALT,
    sub="Göz kararı, EPSS, MAPSE, FS, Simpson")

ARREST = alt(
    "Arrestte kardiyak POCUS",
    p("Nabız kontrolü sırasında, 10 saniyeyi aşmadan; tercihen subksifoid veya parasternal uzun eksen. Kaydı başlat, bası yeniden başlasın, kaydı sonra izle."),
    tb(["Bulgu", "Anlam"],
       ["Koordine kasılma, nabız yok", "Yalancı PEA: çok düşük debi; prognozu gerçek PEA'dan iyi"],
       ["Hareket yok (standstill)", "Kötü prognoz; tek başına sonlandırma ölçütü değil"],
       ["Fibrilasyon dalgalanması", "Monitörde asistoli görünse de ince VF olabilir"],
       ["Tamponad, dilate sağ ventrikül", "Perikardiyosentez, trombolitik düşün"],
       refs=["focus"]),
    yaniltir("Kapak hareketini veya bası sonrası kanın çalkalanmasını kasılma sanmak.",
             "Bakarken nabız kontrolünü uzatmak: bası kesintisi sağkalımı düşürür."),
    yanitlar("Bir kişi bakar, bir kişi süreyi sayar; görüntüyü kaydet.",
             "Transözofageal eko kullanılabilen merkezlerde bası kalitesi de izlenir."),
    sub="10 saniye kuralı")

# ---------------------------------------------------------------- konu
konu("kardiyak-pocus", "Kardiyak POCUS", CH, "Uluslararası öneriler 2014, ASE/EACVI 2015",
 ["Odaklı kardiyak USG 5 soruya cevap arar: perikard sıvısı, sol ventrikül işlevi, sağ ventrikül genişlemesi, VCİ, kardiyak aktivite (arrestte).",
  "Pencereler: parasternal uzun eksen, kısa eksen (pulmoner arterden apekse 5 düzey), apikal 4 ve 5 boşluk, subksifoid.",
  "Ölçümler: TAPSE (≥ 17 mm), MAPSE (≥ 10 mm), 60/60 işareti (akut PE), LVOT VTI ile atım hacmi (normal 18-22 cm).",
  "EF acilde kategori olarak değerlendirilir: göz kararı, EPSS (> 7 mm düşük), MAPSE, FS, Simpson.",
  "Aşağıdaki alt başlıklara dokun: aynı sayfada açılır. Her birinde görseller ve Yanıltır / Yanıtlar kutuları var."],
 [
  ozet_bolumu(B("alt", "Alt başlıklar", 12,
                PENCERELER, PSLA, PSSA, A4C, A5C, SUBX, TAPSE_MAPSE, SIXTY, VTI, EF, ARREST)),
  enteresan(
    "Yalancı PEA'da monitörde ritim var, nabız alınamıyor, ama POCUS'ta kalp kasılıyor; bu hastalar gerçek PEA'dan çok daha iyi prognozludur ve vazopresöre yanıt verebilir.",
    "60/60 işareti 2002'de Polonya'dan tanımlandı: sağ ventrikülün 'zayıflığını' gösteren bir bulgunun, yüksek basıncı göstermeyen bir gradyanla birlikte anlamlı olması, akut ile kronik pulmoner hipertansiyonu ayırmanın zarif bir yoludur."),
  hatirlatma(
    "Sıvı arkada, yağ önde.",
    "Kısa eksen: PA, aort, mitral, papiller, apeks.",
    "TAPSE ≥ 17, MAPSE ≥ 10, EPSS ≤ 7 mm.",
    "60/60: AT < 60 ms + gradyan < 60 mmHg.",
    "VTI 18-22 cm; < 15 düşük debi.",
    "Arrestte 10 saniye."),
  sinav(
    "Plevral sıvı inen aortun arkasında, perikard sıvısı önünde görülür (parasternal uzun eksen).",
    "EPSS > 7 mm düşük ejeksiyon fraksiyonunu düşündürür; mitral darlık ve aort yetersizliğinde yanıltır.",
    "ESC 2019 PE kılavuzunda TAPSE < 16 mm sağ ventrikül disfonksiyonu bulgusudur.",
    "Atım hacmi = 0,785 × LVOT çapı² × VTI."),
  pratik(
    "Subksifoid pencerede hastanın dizlerini bükmek karın kaslarını gevşetir.",
    "Sıvı vermeden önce ve sonra VTI ölç; artış ≥ %10-15 sıvı yanıtı demektir.",
    "Bulguları kayıt altına al ve tıbbi kayda yaz."),
  vakalar(
    vaka("Kurgu vaka", "Arrest, monitörde dar kompleksli ritim 50/dk, nabız yok; POCUS'ta zayıf ama koordine kalp kasılması.",
         "Anlamı?",
         "Yalancı PEA (çok düşük debi): CPR'ye devam, adrenalin; geri döndürülebilir nedenleri ara; bazı merkezler vazopresör infüzyonu ile bası olmadan desteklemeyi tartışır [T]."),
    vaka("Kurgu vaka", "58 yaşında, ani dispne ve senkop; KB 95/60. POCUS: sağ ventrikül sol ventrikülden büyük, D işareti, TAPSE 13 mm, RVOT AT 52 ms, TR gradyanı 42 mmHg.",
         "Yorum?",
         "Akut sağ ventrikül yüklenmesi ve 60/60 işareti: akut PE olasılığı yüksek. Orta-yüksek / yüksek risk açısından değerlendir; hemodinami bozulursa reperfüzyon (trombolitik) düşün.")),
 ],
 [FOCUS, ASE_2015, ASE_SV, KURZYNA, ESC_PE19, EPSS_ED, MAPSE_SOK, VTI_BLANCO, EF_GOZ, ACEP_US,
  UTD("Emergency ultrasound in adults with undifferentiated hypotension", "focused cardiac ultrasound")], notu=NOTU)

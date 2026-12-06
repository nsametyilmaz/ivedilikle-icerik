from yazim import *
from kaynakca import *

CH = "resusitasyon"

# ---------------------------------------------------------------- Erişkin TYD (temel yaşam desteği, BLS)
konu("eriskin-bls", "Erişkin TYD", CH, "AHA 2025 Part 7 + ERC 2025",
 ["Yanıtsız ve normal solumayan (gasping dahil) erişkin arrest kabul edilir; nabız kontrolü en fazla 10 saniye.",
  "Göğüs kompresyonu: 100-120/dk, 5-6 cm derinlik, tam geri dönüş, sternumun alt yarısı.",
  "Danışıksız havayolu yokken 30:2; her nefes 1 saniye, göğsü kaldıracak kadar.",
  "Defibrilatör gelene kadar CPR'ye devam; şoktan sonra ritim kontrolü yapmadan hemen kompresyon.",
  "2025 yeniliği: erişkinde ciddi yabancı cisim tıkanmasında 5 sırta vuruş + 5 karın baskısı dönüşümlü."],
 [
  B("tanima", "Tanıma ve başlama", 2,
    p("Yanıtsız bir erişkinde solunum yoksa ya da yalnızca **agonal (gasping) solunum** varsa kardiyak arrest kabul edilir. Agonal solunum hastane dışı arrestlerin %40-60'ında görülür ve en sık atlanan bulgudur.", "aha25bls"),
    ol("Güvenliği sağla, hastayı uyar (omuzdan sars, seslen).",
       "Yanıt yoksa yardım çağır, acil sistemi ve defibrilatörü iste. Tek başına ve telefonun varsa hoparlöre al, aynı anda başla.",
       "Solunumu ve (sağlık çalışanıysan) nabzı **aynı anda, en fazla 10 saniye** değerlendir.",
       "Kesin nabız yoksa kompresyonla başla. Sağlık çalışanı da tek başınaysa solukla değil kompresyonla başlar.",
       "Nabız var ama solunum yoksa: 6 saniyede bir soluk (10/dk), 2 dakikada bir nabız kontrolü; opioid şüphesinde nalokson.", refs=["aha25bls"])),
  B("kompresyon", "Kaliteli CPR", 3,
    tb(["Parametre", "Hedef"],
       ["Hız", "100-120/dk"],
       ["Derinlik", "En az 5 cm, 6 cm'yi geçme"],
       ["Geri dönüş", "Her baskıdan sonra tam; arada göğse yaslanma"],
       ["El yeri", "Sternumun alt yarısı, bir avuç içi diğerinin üstünde"],
       ["Oran (ileri havayolu yok)", "30:2, her nefes yaklaşık 1 saniye"],
       ["İleri havayolu varsa", "Kesintisiz kompresyon + 6 saniyede bir soluk (10/dk)"],
       ["Kompresyon fraksiyonu", "En az %60 (hedef %80)"],
       ["Kompresyoncu değişimi", "Yaklaşık 2 dakikada bir (5 döngü), ritim kontrolü sırasında"],
       refs=["aha25bls"]),
    p("Şok öncesi ve sonrası duraklamaları kısa tut. Şarj sırasında kompresyona devam et; şoktan sonra ritme bakmadan hemen kompresyona dön.", "aha25bls", "erc25als"),
    p("Hastanede yatakta CPR yapılıyorsa yatağın **CPR modu** veya sert tahta kullan. Hastanın gövdesi kurtarıcının diz hizasında olmalı; gerekirse basamak kullan.", "aha25bls"),
    uyari("Hiperventilasyondan kaçın. Fazla ve hızlı soluk intratorasik basıncı artırır, venöz dönüşü ve koroner perfüzyonu düşürür.")),
  B("aed", "AED ve defibrilasyon", 2,
    li("Defibrilatör gelene kadar CPR'ye devam et. Pedler yerleşir yerleşmez ritim analizi.",
       "Tanıklı ve monitörlü VF/nabızsız VT'de, ped zaten takılıysa hemen şok ver.",
       "Ped yeri: anterolateral (sağ klavikula altı + sol orta aksiller hat, koltuk altının hemen altı) veya anteroposterior. Ped çapı > 8 cm.",
       "Sutyeni çıkarmak yerine kaydırmak yeterli olabilir; göğüs kılı yoğunsa hızlıca tıraş et.",
       "Pacemaker/ICD varsa pedi cihazdan en az 8 cm uzağa yerleştir.", refs=["aha25bls", "erc25als"]),
    p("Bir kayıt çalışmasında ilk şok başarısı 6 dakika içinde %93 iken 16 dakikadan sonra %75'e düşmüş; her dakikalık gecikme taburculukta sağkalımı yaklaşık %6 azaltmış.", "aha25bls")),
  B("ycto", "Yabancı cisim tıkanması", 2,
    akis("Erişkin yabancı cisim tıkanması (AHA 2025)",
         bas("Boğulma belirtisi: konuşamıyor, öksüremiyor, elleri boğazında"),
         karar("Etkili öksürük var mı?", "Hafif tıkanma: öksürmeye teşvik et, izle", "Ciddi tıkanma"),
         adim("Acil sistemi çağır"),
         adim("5 sırta vuruş (kürek kemikleri arasına) + 5 karın baskısı (Heimlich), dönüşümlü"),
         adim("Gebe veya karnı kavranamayan obez hastada karın yerine göğüs baskısı"),
         karar("Bilinç kaybı oldu mu?", "Yere yatır, CPR başlat (kompresyonla)", "Cisim çıkana kadar sürdür"),
         son("Soluk vermeden önce ağzı kontrol et, görünen cismi çıkar; körlemesine parmakla süpürme yapma"),
         refs=["aha25bls"]),
    p("Karın baskısından sonra iç organ yaralanması olabileceği için kurtarılan hasta muayene edilmeli.", "erc25exec")),
  enteresan(
    "AHA 2025 ile erişkin boğulmada ilk kez Avrupa'daki gibi **sırta vuruş + karın baskısı** dönüşümlü sıralaması benimsendi. Daha önce AHA erişkinde yalnız karın baskısı öneriyordu.",
    "Kompresyon derinliği 6 cm'yi geçtiğinde kaburga ve sternum kırığı gibi yaralanmalar artıyor; bu yüzden derinlik için bir de **üst sınır** var.",
    "Kompresyon sırasında hastanın uyanması (CPR'ye bağlı bilinç) giderek daha sık bildiriliyor. ERC 2025 böyle durumlarda düşük doz sedatif/analjezik (fentanil, ketamin, midazolam) verilebileceğini söylüyor; tek başına kas gevşetici verilmemeli."),
  hatirlatma(
    "**100-120 / 5-6 / 30:2 / 10 saniye:** hız, derinlik (cm), oran, nabız kontrolü süresi.",
    "Gasping = arrest. Normal soluma sayma.",
    "Şok → hemen kompresyon (ritme bakma).",
    "2 dakikada bir kompresyoncu değiştir.",
    "İleri havayolu varsa 10 soluk/dk, kompresyonlar kesintisiz."),
  sinav(
    "Kompresyon hızı ve derinliği (100-120/dk, 5-6 cm) sık sorulur; '>6 cm' ve '<100/dk' çeldiricidir.",
    "Tek kurtarıcı sağlık çalışanı da kompresyonla başlar (C-A-B), solukla değil.",
    "Solunum arresti + nabız var: 6 saniyede 1 soluk (10/dk).",
    "Kompresyon fraksiyonu en az %60 hedeflenir.",
    "Yabancı cisimde körlemesine parmakla süpürme zararlıdır (Sınıf 3).",
    "Kardiyak arrestte krikoid bası önerilmez."),
  pratik(
    "Ekip liderini belirle ve **2 dakikalık sayacı yüksek sesle** yönet: 'Bir dakika kaldı, şarj et' dedirt; şok hazırken kompresyon sürsün.",
    "Kompresyon kalitesini dalga formlu kapnografi ile izle: EtCO2 < 10 mmHg ise kompresyonu düzelt ya da kişiyi değiştir.",
    "Sedyede CPR ve taşıma sırasında manuel kompresyon kalitesi düşer; mekanik cihaz bu durumda düşünülebilir.",
    "Agonal solunumu 'nefes alıyor' diye yorumlayan telefon arayanları bekle: '10 saniyede normal soluyor mu?' sorusu en iyi ayırıcıdır."),
  vakalar(
    vaka("Kurgu vaka", "Bekleme salonunda 58 yaşında erkek yere yığılıyor. Gözleri açık, birkaç saniyede bir derin, horlamalı soluk alıyor. Nabzını 10 saniyede net alamıyorsun.",
         "Ne yaparsın?",
         "Gasping solunumu olan yanıtsız erişkin arrest kabul edilir. Yardım ve defibrilatör iste, hemen kompresyona başla (100-120/dk, 5-6 cm). Nabız 'şüpheli' ise kompresyon geciktirilmez.")),
  degisiklik(
    degisim("2025", "Erişkinde ciddi yabancı cisim tıkanmasında yalnızca karın baskısı (AHA 2020).",
            "5 sırta vuruş + 5 karın baskısı dönüşümlü (AHA 2025).", refs=["aha25bls"])),
 ],
 [AHA_BLS, AHA_EXEC, ERC_ALS, ERC_EXEC, UTD("Adult basic life support (BLS) for health care providers", "adult basic life support")])

# Erişkin İKYD (ALS) ayrı dosyada: yazim/resusitasyon_ikyd.py

# ---------------------------------------------------------------- Şoklanabilir ritimler
konu("soklanabilir-ritimler", "Şoklanabilir ritimler", CH, "AHA 2025 Part 9 + ERC 2025 ALS",
 ["VF ve nabızsız VT: tek şok, hemen 2 dakika CPR, sonra ritim kontrolü.",
  "Bifazik enerji: üretici önerisi; bilinmiyorsa en yüksek enerji. Sonraki şoklarda enerji artırılabilir.",
  "Tanıklı monitörlü arrestte (kateter lab, KVC sonrası) ped takılıysa en fazla 3 ardışık şok.",
  "Üç şoka dirençli VF'de ped yönünü değiştir (anteroposterior); çift ardışık defibrilasyonun yeri henüz net değil.",
  "Polimorfik VT'de senkronize olmayan şok; torsades'te magnezyum."],
 [
  B("tanim", "Tanım ve şok", 2,
    li("**VF:** düzensiz, organize QRS'siz elektriksel aktivite. İnce VF asistoliyle karışabilir; iki derivasyonda bak ve kazancı artır.",
       "**Nabızsız VT:** geniş QRS'li düzenli taşikardi, nabız yok. Şoklanabilir ritim olarak ele alınır.",
       "**Polimorfik VT:** nabız olsa bile çoğu zaman senkronizasyon yapılamaz; **senkronize olmayan şok** verilir.",
       refs=["aha25als"]),
    tb(["Cihaz", "İlk şok enerjisi"],
       ["Bifazik (kesik üstel, rektilineer)", "En az 150 J (ERC); AHA: üretici önerisi (çoğu 120-200 J)"],
       ["Pulsed bifazik", "130-150 J"],
       ["Bilinmiyor", "Cihazın en yüksek enerjisi"],
       ["Monofazik", "360 J"],
       refs=["erc25als", "aha25als", "rcuk25als"]),
    li("Tek şok stratejisi, şoktan sonra ritme bakmadan kompresyon.",
       "Obez hastada standart enerji kullanılır.",
       "Hastane içinde şoklanabilir ritimde hedef 3 dakika içinde şok.", refs=["rcuk25als"])),
  B("refrakter", "Dirençli (refrakter) VF", 3,
    p("**Tanım:** üç ardışık şoka rağmen süren VF. Tekrarlayan VF (şokla düzelip yeniden gelen) ayrıdır ama ilaç zamanlaması aynıdır.", "rcuk25als"),
    ol("Ped yerinin doğru olduğunu kontrol et (lateral ped orta aksiller hatta, koltuk altının hemen altında). Gerekirse tıraş et.",
       "**Vektör değişikliği:** 3. şok başarısızsa bir sonraki ritim kontrolü için yeni pedlerle anteroposterior konum (ön ped sternumun solunda, arka ped aynı hizada sol skapulanın hemen medialinde).",
       "Amiodaron 300 mg + 150 mg ya da lidokain.",
       "Geri döndürülebilir neden ara: koroner tıkanma, hiperkalemi, hipotermi, toksin.",
       "Uygun hastada erken ECPR ve koroner anjiyografi için transferi düşün (mekanik CPR ile).",
       refs=["rcuk25als", "erc25als", "aha25als"]),
    p("**Çift ardışık defibrilasyon (DSED):** DOSE-VF çalışmasında (2022) DSED ve vektör değişikliği standart şoka göre sağkalımı artırdı. Yine de 2025 kılavuzları kanıtı sınırlı buldu: AHA 'yararı belirsiz' (Sınıf 2b) diyor, ERC rutin önermiyor.", "aha25als", "erc25als", "dosevf"),
    uyari("DSED iki cihazla yapılır ve cihaz hasarı riski vardır; kurumunda protokol yoksa ilk tercih vektör değişikliğidir.")),
  B("ozel", "Özel durumlar", 2,
    li("**Tanıklı, monitörlü, ped takılı arrest** (kateter lab, kalp cerrahisi sonrası): en fazla 3 ardışık şok, sonra CPR. Bu üç şok, adrenalin ve amiodaron zamanlamasında tek 'ilk şok' sayılır [T].",
       "**ICD'li hasta:** ICD şok verirken kompresyon yapılabilir (eldiven). ICD başarısızsa harici şok, ped cihazdan > 8 cm uzakta.",
       "**Torsades de pointes:** şok + magnezyum sülfat 2 g IV; QT uzatan ilaçları kes, potasyumu düzelt.",
       "**Hipotermi (< 30 °C):** ERC: en fazla 3 şok, ısınana kadar bekle. AHA: 1 şok dene, başarısızsa 30 °C üstüne kadar ertele.",
       refs=["rcuk25als", "erc25als", "aha25sc"])),
  enteresan(
    "VF'de ilk dakikalarda kalp 'elektriksel faz'dadır ve şoka iyi yanıt verir. Yaklaşık 4-10. dakikalar 'dolaşım fazı'dır: bu dönemde şoktan önce kısa süre kompresyon yapmak miyokardı şoka hazırlayabilir. Kılavuzlar bunu rutin önermiyor ama tanıksız arrestte 'defibrilatör hazırlanırken CPR' bu mantığa dayanır.",
    "Ped yerleşimi sanıldığından önemli: lateral pedin fazla önde (göğüs ön yüzüne yakın) konması akımın kalbin büyük kısmını ıskalamasına yol açabiliyor."),
  hatirlatma(
    "VF/nVT: şok → 2 dk CPR → ritim.",
    "3. şok başarısız → vektör değiştir, amiodaron 300 mg.",
    "5. şok → amiodaron 150 mg.",
    "Polimorfik VT = senkronize olmayan şok.",
    "Torsades = magnezyum 2 g."),
  sinav(
    "Nabızsız VT'de senkronize kardiyoversiyon değil, defibrilasyon yapılır.",
    "Senkronize kardiyoversiyonda R dalgası tanınmazsa (polimorfik VT) şok gecikir; bu yüzden senkronize olmayan şok seçilir.",
    "Dirençli VF tanımı: 3 ardışık şoka rağmen süren VF.",
    "DOSE-VF: DSED ve vektör değişikliği standarda göre daha iyi sağkalım (tek RKÇ)."),
  pratik(
    "İnce VF'de 'asistoli' demeden önce kazancı artır ve iki derivasyona bak; şüphede CPR'ye devam etmek şok vermekten daha az zararlıdır.",
    "Arka pedi CPR'ye başlamadan önce koymak zor; hasta ilk kez yan çevrildiğinde (örneğin sırt tahtası konurken) arka pedi yerleştirmek zamanı kısaltır.",
    "Dirençli VF'de akut koroner tıkanma en olası nedendir: mekanik CPR ile kateter laboratuvarı ya da ECPR merkeziyle erken iletişim kur."),
  vakalar(
    vaka("Kurgu vaka", "48 yaşında erkek, göğüs ağrısıyla gelirken triyajda VF. Üç şok, 2 mg adrenalin, 300 mg amiodaron sonrası VF sürüyor. Pedler anterolateral.",
         "Bir sonraki adım ne olmalı?",
         "Dirençli VF. Bir sonraki ritim kontrolü için yeni pedlerle anteroposterior konuma geç (vektör değişikliği), 5. şoktan sonra amiodaron 150 mg. Muhtemel koroner tıkanma: mekanik CPR, ECPR ve acil anjiyografi seçeneğini erken başlat.")),
  degisiklik(
    degisim("2025", "Dirençli VF için özel bir ped stratejisi yoktu.",
            "ERC 2025: 3. şoktan sonra anteroposterior konuma geçiş (vektör değişikliği) öneriliyor.", refs=["erc25als", "rcuk25als"])),
 ],
 [AHA_ALS, ERC_ALS, RCUK_ALS, AHA_SC,
  K("dosevf", "Defibrillation strategies for refractory ventricular fibrillation (DOSE VF)", "Cheskes S, et al.", "N Engl J Med. 2022;387:1947-1956", 2022, "rct", "paid", "https://pubmed.ncbi.nlm.nih.gov/36342151/"),
  UTD("Therapies of uncertain benefit in basic and advanced cardiac life support", "refractory ventricular fibrillation")])

# ---------------------------------------------------------------- PEA / asistoli
konu("pea-asistoli", "PEA/asistoli", CH, "AHA 2025 Part 9 + ERC 2025 ALS",
 ["Şoklanamayan ritimler: kaliteli CPR ve **en kısa sürede adrenalin 1 mg**, sonra 3-5 dakikada bir.",
  "PEA'da asıl iş nedeni bulmak: hipovolemi, tansiyon pnömotoraks, tamponad, PE, hiperkalemi, toksinler.",
  "Dar QRS'li PEA çoğunlukla mekanik nedenlidir (tamponad, tansiyon pnömotoraks, PE, hipovolemi); geniş QRS'li PEA metabolik nedenlidir (hiperkalemi, Na kanal blokerleri).",
  "Asistolide atropin ve pacing önerilmez."],
 [
  B("yaklasim", "Yaklaşım", 3,
    akis("Şoklanamayan ritim",
         bas("PEA veya asistoli"),
         adim("CPR 2 dk; IV/IO aç ve adrenalin 1 mg'ı hemen ver"),
         adim("Havayolu, kapnografi; geri döndürülebilir nedenleri sesli say"),
         karar("Ritim kontrolü: şoklanabilir mi?", "Şoklanabilir ritim algoritması", "CPR'ye devam, adrenalin 3-5 dk'da bir"),
         karar("Organize ritim var mı?", "Nabız kontrolü (≤ 10 s); nabız varsa ROSC bakımı", "CPR"),
         son("Nedene yönelik tedavi: sıvı, iğne dekompresyonu, perikardiyosentez, trombolitik, kalsiyum/bikarbonat"),
         refs=["aha25als", "erc25als"]),
    p("Asistoli kabul etmeden önce derivasyon bağlantılarını ve kazancı kontrol et; P dalgası olan asistoli (ventriküler duraklama) pacing ile tedavi edilebilir ve nadir istisnadır.", "erc25als")),
  B("qrs", "QRS genişliğine göre düşün", 2,
    tb(["PEA tipi", "Olası nedenler ve ilk tedavi"],
       ["Dar QRS, hızlı", "Mekanik: tamponad (perikardiyosentez), tansiyon pnömotoraks (dekompresyon), masif PE (trombolitik), hipovolemi (sıvı/kan)"],
       ["Geniş QRS, yavaş", "Metabolik/toksik: hiperkalemi (kalsiyum klorür + bikarbonat), Na kanal blokeri/TCA (bikarbonat), iskemi"],
       refs=["littmann"]),
    p("Bu basit ayrım (Littmann ve arkadaşları, 2014) kanıt düzeyi düşük bir uzman önerisidir, ama nöbette hangi tedaviyi önce deneyeceğini hızla seçtirir.", "littmann")),
  B("pocus", "Ultrasonla PEA", 2,
    li("Kalp hareketi var ama nabız yok ('psödo-PEA'): çok düşük debi. Neden ara, adrenalin, CPR'ye devam.",
       "Perikardiyal sıvı + sağ ventrikül diyastolik kollapsı: tamponad.",
       "Kayan akciğer yok, tek taraflı: tansiyon pnömotoraks şüphesi (klinik bulguyla birlikte).",
       "Boş, hiperdinamik ventrikül: hipovolemi.",
       "Görüntüyü ritim kontrolündeki 10 saniyeye sığdır; kaydet ve kompresyon sürerken yorumla.", refs=["erc25als", "aha25als"])),
  enteresan(
    "Arrest sırasında ultrasonda 'kalp hareketi var' görülen PEA hastalarında sağkalım, hareket görülmeyenlere göre belirgin daha yüksek. Ama hareket yokluğu tek başına sonlandırma nedeni değil; çünkü gözlemciler arası uyum düşük.",
    "Hastane içi arrestlerin yarıdan fazlası şoklanamayan ritimle başlar ve sağkalım şoklanabilir ritme göre birkaç kat düşüktür."),
  hatirlatma(
    "Şoklanamayan ritim = adrenalin hemen.",
    "Dar QRS → mekanik neden; geniş QRS → metabolik/toksik.",
    "Asistoliyi iki derivasyonda doğrula.",
    "Atropin yok, pacing yok."),
  sinav(
    "PEA tanımı: organize elektriksel aktivite + nabız yok.",
    "Asistolide atropin 2010'dan beri algoritmada yok.",
    "Arrestte transkutan pacing rutin önerilmez (Sınıf 3).",
    "Psödo-PEA: kalp hareketi var, nabız alınamıyor."),
  pratik(
    "Her ritim kontrolünde birinin 5H 5T listesini yüksek sesle okumasını iste; neden aramak PEA'da ilacı vermekten daha önemlidir.",
    "Diyaliz hastası, kalıcı kateter veya fistülü olan geniş QRS'li PEA'da beklemeden kalsiyum klorür ver.",
    "Travma veya santral kateter sonrası dar QRS'li PEA'da önce iki taraflı göğüs dekompresyonu."),
  vakalar(
    vaka("Kurgu vaka", "Haftada üç kez diyalize giren 70 yaşında kadın, son seansını kaçırmış. Arrest sırasında monitörde 30/dk, çok geniş QRS'li ritim; nabız yok.",
         "İlk tedavin ne?",
         "Geniş QRS'li, yavaş PEA + kaçırılmış diyaliz: hiperkalemi. CPR ve adrenalinle birlikte %10 kalsiyum klorür 10 mL IV, sodyum bikarbonat 50 mmol, insülin 10 Ü + glukoz 25 g. ROSC sonrası acil diyaliz; dirençli vakada ECPR düşün.")),
  degisiklik(
    degisim("2025", "Şoklanamayan ritimde adrenalin zamanlaması için zayıf öneri.",
            "AHA 2025 algoritması şoklanamayan ritimde adrenalinin olabildiğince erken verilmesini vurguluyor.", refs=["aha25exec"])),
 ],
 [AHA_ALS, ERC_ALS, AHA_EXEC,
  K("littmann", "Simplified and structured teaching tool for the evaluation and management of pulseless electrical activity", "Littmann L, Bustin DJ, Haley MW", "Med Princ Pract. 2014;23(1):1-6", 2014, "review", "open-nc", "https://pubmed.ncbi.nlm.nih.gov/23949188/"),
  UTD("Pulseless electrical activity and asystole", "pulseless electrical activity")])


# ---------------------------------------------------------------- 5H 5T
konu("geri-dondurulebilir-nedenler-4h-4t", "Geri döndürülebilir nedenler (5H 5T)", CH, "ERC 2025 ALS + AHA 2025 Part 9-10",
 ["5H: Hipoksi, Hipovolemi, Hidrojen iyonu (asidoz), Hipo/Hiperkalemi (ve diğer metabolik: hipoglisemi, hipomagnezemi), Hipotermi (ve hipertermi).",
  "5T: Tansiyon pnömotoraks, Tamponad (kardiyak), Toksinler, Tromboz (pulmoner), Tromboz (koroner).",
  "ERC ve AHA aynı nedenleri '4H-4T' ya da 'Hs and Ts' adıyla sayar; Türkçe literatürde yerleşik ad 5H 5T'dir (asidoz ayrı H, iki tromboz ayrı T).",
  "Her ritim kontrolünde listeyi sesli tara; öykü, muayene, POCUS ve kan gazı en hızlı araçlar.",
  "Her nedenin kendine özgü tedavisi var; standart İKYD tek başına bunları çözmez."],
 [
  B("tablo", "5H: nedenler ve tedavi", 3,
    tb(["H", "İpucu ve arrest sırasında tedavi"],
       ["**Hipoksi**", "Boğulma, asfiksi, astım, havayolu tıkanıklığı. Yüksek akım O2, etkin ventilasyon, ileri havayolu; tüp yerini dalga formlu kapnografiyle doğrula."],
       ["**Hipovolemi**", "Kanama, sepsis, anafilaksi, yanık. Sıvı ve kan; dış kanama kontrolü (turnike, pelvik kuşak), TXA."],
       ["**Hidrojen iyonu (asidoz)**", "Uzamış arrest, DKA, laktik asidoz, böbrek yetmezliği, toksik alkoller. Önce etkin ventilasyon. Rutin bikarbonat yok (AHA: yararsız); hiperkalemi ve TCA/Na kanal blokeri zehirlenmesinde 50 mmol (1 mEq/kg)."],
       ["**Hipo/Hiperkalemi ve metabolik**", "Hiperkalemi (diyaliz, geniş QRS): %10 kalsiyum klorür 10 mL IV, insülin 10 Ü + glukoz 25 g, bikarbonat 50 mmol; ROSC sonrası diyaliz, dirençli olguda ECPR. Hipokalemi/hipomagnezemi: K+ ve magnezyum 2 g. Hipoglisemi: %10 dekstroz 250 mL ya da %50 dekstroz 50 mL [T]."],
       ["**Hipotermi (ve hipertermi)**", "< 30 °C: ERC en fazla 3 şok ve ısınana kadar adrenalin yok; 30-35 °C: ilaç aralıklarını iki katına çıkar; ECLS ile ısıtma. Hipertermi (sıcak çarpması, uyarıcılar): buzlu su ile hızlı soğutma (≥ 0,15 °C/dk)."],
       refs=["erc25als", "rcuk25als", "aha25sc"])),
  B("tablo-t", "5T: nedenler ve tedavi", 3,
    tb(["T", "İpucu ve arrest sırasında tedavi"],
       ["**Tansiyon pnömotoraks**", "Travma, pozitif basınçlı ventilasyon, tek taraflı solunum sesi yokluğu, ventilasyonda zorluk. İğne ya da parmak torakostomi (4-5. aralık, ön-orta aksiller hat)."],
       ["**Tamponad (kardiyak)**", "Penetran yaralanma, kalp cerrahisi sonrası, POCUS'ta perikardiyal sıvı. Perikardiyosentez; travmada resüsitatif torakotomi."],
       ["**Toksinler**", "Öykü, ilaç kutusu, toksidrom. Spesifik antidot (aşağıda), uzamış CPR ve ECPR."],
       ["**Tromboz (pulmoner)**", "DVT, immobilizasyon, dar QRS'li PEA. Kesin ya da güçlü şüphede trombolitik (alteplaz 50 mg [T]); sonra CPR'ye 60-90 dk devam. Cerrahi/perkütan embolektomi, ECPR."],
       ["**Tromboz (koroner)**", "Göğüs ağrısı öyküsü, dirençli VF. Mekanik CPR ile kateter laboratuvarı; seçilmiş hastada ECPR + anjiyografi."],
       refs=["erc25als", "rcuk25als", "aha25sc"])),
  B("toksin", "Arrestte antidotlar", 2,
    tb(["Toksin", "Antidot (erişkin)"],
       ["Opioid", "Nalokson (solunum arrestinde; arrestte CPR önceliklidir)"],
       ["Lokal anestezik (LAST)", "%20 lipid emülsiyon 1,5 mL/kg bolus, sonra 0,25 mL/kg/dk [T]"],
       ["TCA, Na kanal blokerleri", "Sodyum bikarbonat 1-2 mEq/kg bolus"],
       ["Beta-bloker", "Glukagon 1-5 mg IV (AHA destek metni), yüksek doz insülin"],
       ["Kalsiyum kanal blokeri", "Kalsiyum, yüksek doz insülin, vazopresör"],
       ["Digoksin", "Digoksin spesifik Fab"],
       ["Siyanür", "Hidroksokobalamin 5 g IV"],
       refs=["aha25sc", "erc25als"]),
    p("Zehirlenmede genç ve önceden sağlıklı hastalar uzamış CPR ve ECPR'den yarar görebilir; sonlandırma kararında acele etme.", "erc25als")),
  B("adlandirma", "4H-4T mi, 5H 5T mi?", 1,
    tb(["Kaynak", "Adı", "Fark"],
       ["ERC 2025 / RCUK", "4H-4T", "Hipo/hiperkalemi 'metabolik' ile birlikte; hidrojen iyonu ayrı H değil. Tromboz tek T (koroner veya pulmoner)."],
       ["AHA 2025", "H's and T's", "Hidrojen iyonu ayrı H; tromboz koroner ve pulmoner olarak ikiye ayrılır (5H-5T ile aynı mantık)."],
       ["Türkçe literatür ve eğitimler", "5H 5T", "AHA düzeni: 5 H + 5 T. Bu uygulamada kullanılan ad."],
       refs=["erc25als", "aha25als"]),
    p("İçerik aynıdır, yalnızca sayma biçimi değişir. Ekipte herkes aynı listeyi kullanmalı.")),
  enteresan(
    "ERC 2025, arrestte ultrasonun en çok **tamponad ve tansiyon pnömotoraks** için yararlı olduğunu ve izole sağ ventrikül dilatasyonunun PE kanıtı sayılmaması gerektiğini vurguluyor; çünkü arrestte sağ ventrikül zaten genişler.",
    "Avrupa kılavuzu 4H-4T, Amerikan kılavuzu 'H'ler ve T'ler' der; Türkçe kurslarda yerleşen 5H 5T, Amerikan düzenine karşılık gelir. Arrest arabasına yapıştırılmış tek bir kart, ekipte herkesin aynı listeyi okumasını sağlar."),
  hatirlatma(
    "5H: Hipoksi, Hipovolemi, Hidrojen iyonu (asidoz), Hipo/Hiperkalemi, Hipotermi.",
    "5T: Tansiyon pnömotoraks, Tamponad, Toksinler, Tromboz (pulmoner), Tromboz (koroner).",
    "Kalsiyum klorür %10 10 mL ≈ kalsiyum glukonat %10 30 mL."),
  sinav(
    "Hiperkalemik arrestte ilk ilaç kalsiyumdur (membran stabilizasyonu).",
    "Asidozda ilk tedavi etkin ventilasyondur; rutin bikarbonat önerilmez.",
    "PE'ye bağlı arrestte trombolitik verildiyse CPR'ye 60-90 dakika devam edilir.",
    "Hipotermik arrestte 'ısıtılmadan ölü sayılmaz'."),
  pratik(
    "Arrestte ilk kan gazından (venöz bile olsa) pH, potasyum, glukoz, hemoglobin ve laktatı 2 dakikada alırsın; her arrestte erkenden gaz al.",
    "Öyküyü getiren kişiye (ambulans ekibi, yakın) ilk 2 dakikada üç soru sor: ne zaman, ne oldu, hangi ilaçları kullanıyor.",
    "Masif PE şüphesinde trombolitiği ROSC'a kadar ertelemene gerek yok; arrestte bolus verilebilir."),
  vakalar(
    vaka("Kurgu vaka", "Ortopedik ameliyattan 5 gün sonra taburcu olan 55 yaşında kadın, evde nefes darlığı sonrası arrest. Dar QRS'li PEA, POCUS'ta perikardiyal sıvı yok, sağ ventrikül genişlemiş.",
         "Ne düşünür, ne yaparsın?",
         "Postoperatif dönem + dar QRS PEA: pulmoner tromboz (masif PE) olasılığı yüksek (sağ ventrikül genişlemesi tek başına kanıt değil ama öyküyle uyumlu). Arrestte trombolitik (alteplaz 50 mg IV bolus [T]) ve CPR'ye 60-90 dk devam; mümkünse ECPR.")),
  degisiklik(
    degisim("2025", "Arrestte POCUS ile sağ ventrikül dilatasyonu PE lehine yorumlanıyordu.",
            "İzole sağ ventrikül dilatasyonu PE tanısı için kullanılmamalı (ERC 2025).", refs=["erc25als"])),
 ],
 [ERC_ALS, RCUK_ALS, AHA_SC, AHA_ALS, UTD("Advanced cardiac life support (ACLS) in adults", "reversible causes cardiac arrest")],
 notu="Başlık ve düzen 5H 5T'ye çevrildi: hidrojen iyonu (asidoz) ayrı H, pulmoner ve koroner tromboz ayrı T.",
 baslik="Geri döndürülebilir nedenler artık 5H 5T")

# ---------------------------------------------------------------- Defibrilasyon (şoklanabilir + şoklanamaz ritimler birleşti)
def _birlestir():
    tp = {e["topic"]["id"]: e for e in TOPICS}
    a, b = tp["soklanabilir-ritimler"], tp["pea-asistoli"]
    TOPICS.remove(a); TOPICS.remove(b)
    A, Bt = a["topic"], b["topic"]
    kutular = ["enteresan", "hatirlatma", "sinav", "pratik", "vaka", "degisiklik"]
    def ana(t, onek, ad):
        out = []
        for s in t["sections"]:
            if s["key"] in kutular: continue
            s = dict(s); s["key"] = onek + s["key"]; s["title"] = ad + ": " + s["title"]; out.append(s)
        return out
    bol = ana(A, "s-", "Şoklanabilir ritimler") + ana(Bt, "n-", "Şoklanamaz ritimler")
    for k in kutular:
        sa = [s for s in A["sections"] if s["key"] == k]; sb = [s for s in Bt["sections"] if s["key"] == k]
        if not sa and not sb: continue
        base = dict((sa or sb)[0]); bl = []
        for s in sa + sb:
            bl += s["blocks"]
        if k in ("hatirlatma", "sinav", "pratik"):
            bl = [{"type": "callout", "kind": bl[0]["kind"], "items": [x for blk in bl for x in blk.get("items", [])]}]
        base["blocks"] = bl; base["minutes"] = max(s["minutes"] for s in sa + sb); bol.append(base)
    src, seen = [], set()
    for s in A["sources"] + Bt["sources"]:
        key = s["url"]
        if s["id"] in seen or key in {x["url"] for x in src}: continue
        seen.add(s["id"]); src.append(s)
    # tekrarlanan DOSE-VF kaynağını tek kimliğe indir
    for s in bol:
        def fix(bl):
            for x in bl:
                if "refs" in x: x["refs"] = ["dosevf" if r == "doseVF" else r for r in x["refs"]]
                fix(x.get("blocks", []))
        fix(s["blocks"])
    konu("defibrilasyon", "Defibrilasyon", CH, "AHA 2025 Part 9 + ERC 2025 ALS",
         A["summary"] + Bt["summary"], bol, src,
         notu="Şoklanabilir ritimler ve PEA/asistoli (şoklanamaz ritimler) tek başlıkta birleşti; içerik aynı.",
         baslik="Yeni başlık: Defibrilasyon (şoklanabilir + şoklanamaz ritimler)")

_birlestir()

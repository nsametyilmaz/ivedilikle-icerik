from yazim import *
from kaynakca import UTD
from kaynakca_pocus import *
from galeri_pocus import GALERI

CH = "pocus-ve-goruntuleme"
YENI = "Yeni POCUS konusu: görsel galeri (prob yeri, normal ve patolojik görüntü şemaları) ile."

# ---------------------------------------------------------------- Safra kesesi
konu("safra-kesesi-usg", "Safra kesesi USG", CH, "Ross 2011 meta-analizi, Tokyo 2018",
 ["Acil hekiminin safra kesesi USG'si taş için duyarlılık ≈ %90, özgüllük ≈ %88; radyoloji USG'sine yakın.",
  "Taş: parlak ekojenik odak + temiz akustik gölge + pozisyonla yer değiştirme.",
  "Akut kolesistit: taş + ultrasonografik Murphy en güçlü ikili; duvar > 3 mm ve perikolesistik sıvı destekler.",
  "Duvar kalınlaşması tek başına özgül değil: asit, kalp/böbrek/karaciğer yetmezliği, hipoalbüminemi, tokluk.",
  "Koledok iç-iç < 6 mm (60 yaş üstü her 10 yıl +1 mm); genişse koledok taşı ve kolanjiti düşün."],
 [
  GALERI["safra-kesesi-usg"],
  B("teknik", "Teknik", 2,
    tb(["Adım", "Not"],
       ["Hazırlık", "Mümkünse 4-6 saat açlık; tok kese büzülür ve duvarı kalın görünür"],
       ["Pencere", "Sağ subkostal, orta klavikular hat; olmazsa interkostal (8-10. aralık) veya sol yan yatış + derin nefes"],
       ["Kesitler", "Uzun eksende boyundan fundusa, sonra kısa eksende baştan sona tara; boyun taşını kaçırma"],
       ["Rehber", "Ana lob fissürü kese boynunu portal vene bağlar ('ünlem işareti')"],
       ["Ölçüm", "Duvarı ön duvardan, kesiye dik ölç (arka duvar akustik güçlenmeyle kalın görünür)"],
       ["Murphy", "Probla en hassas nokta kesenin tam üstündeyse pozitif; opioid sonrası maskelenebilir"],
       refs=["safraus"])),
  B("bulgular", "Bulgular ve ayırıcı tanı", 3,
    tb(["Bulgu", "Anlamı"],
       ["Taş + gölge, hareketli", "Kolelitiazis"],
       ["Boyunda sabit taş", "Obstrüksiyon; kolesistit riski yüksek"],
       ["Duvar-eko-gölge (WES)", "Taşla dolu, büzülmüş kese: iki parlak çizgi arasında ince karanlık bant ve gölge"],
       ["Çamur (sludge)", "Gölgesiz, katmanlaşan, yavaş hareket eden eko; açlık, TPN, kritik hasta"],
       ["Polip", "Duvara yapışık, gölgesiz, hareketsiz; > 10 mm cerrahi değerlendirme"],
       ["Duvarda hava, membran", "Amfizematöz veya gangrenöz kolesistit: acil cerrahi"],
       ["Koledok > 6 mm", "Koledok taşı, kolanjit, pankreas başı kitlesi"],
       refs=["tokyo18"])),
  enteresan(
    "'Duvar-eko-gölge' (WES) işaretinde kese hiç sıvı içermez; ön duvar, hemen arkasında taşların parlak yüzeyi ve dev bir gölge görülür. Keseyi bulamadım sanılan hastaların bir kısmı aslında taşla dolu kesedir."),
  hatirlatma(
    "Taş = parlak + gölge + hareket.",
    "Taş + Murphy = kolesistit.",
    "Duvarı ön duvardan ölç.",
    "Koledok < 6 mm."),
  sinav(
    "Ultrasonografik Murphy + taşın pozitif kestirim değeri kolesistit için > %90'dır.",
    "Tokyo 2018: lokal inflamasyon (Murphy, sağ üst kadran kitle/ağrı) + sistemik inflamasyon (ateş, CRP, lökosit) + görüntüleme bulgusu = kesin tanı.",
    "Taşsız (akalküloz) kolesistit kritik hastada görülür; duvar kalınlaşması ve perikolesistik sıvıya bak."),
  pratik(
    "Kese görünmüyorsa hastayı sol yana çevir ve derin nefes aldır; karaciğer keseyi aşağı iter.",
    "Duodenum gazı taş taklidi yapar: gölgesi 'kirli'dir ve peristaltizmle değişir.",
    "Kolesistit görünümü + sarılık veya koledok genişliği: kolanjit açısından ateşe ve karaciğer testlerine bak."),
  vakalar(
    vaka("Kurgu vaka", "45 yaşında kadın, yağlı yemek sonrası 6 saattir sağ üst kadran ağrısı, ateş 38,4 °C. POCUS: kese boynunda sabit 15 mm taş, ön duvar 5 mm, probla en hassas nokta kesenin üstünde.",
         "Tanı ve yaklaşım?",
         "Akut taşlı kolesistit (taş + ultrasonografik Murphy + duvar kalınlaşması). Analjezi, antibiyotik, genel cerrahi konsültasyonu; koledok çapını ve karaciğer testlerini kolanjit açısından kontrol et.")),
 ],
 [SAFRA_US, TOKYO18, ACEP_US, UTD("Acute calculous cholecystitis: clinical features and diagnosis", "acute cholecystitis ultrasound diagnosis")], notu=YENI)

# ---------------------------------------------------------------- Böbrek ve mesane
konu("bobrek-mesane-usg", "Böbrek ve mesane USG", CH, "Smith-Bindman 2014, Wong 2018 meta-analizi",
 ["Renal kolikte POCUS ile başlamak, ilk BT stratejisine göre radyasyonu azaltır; ciddi tanı kaçırma ve komplikasyon farkı yok (Smith-Bindman 2014).",
  "Hidronefroz taş için tek başına orta duyarlılıktadır (≈ %70); yokluğu taşı dışlamaz, orta-ağır hidronefroz büyük taşı düşündürür.",
  "Derece: hafif (pelvis ayrışması), orta (ayı pençesi kaliksler), ağır (balon, ince korteks).",
  "Mesane hacmi ≈ uzunluk × genişlik × derinlik × 0,52; işeme sonrası > 100-150 mL anlamlı rezidü.",
  "Yaşlı hastada 'renal kolik' öncesi aortaya bak: AAA en tehlikeli taklitçi."],
 [
  GALERI["bobrek-mesane-usg"],
  B("teknik", "Teknik", 2,
    tb(["Adım", "Not"],
       ["Sağ böbrek", "Orta-arka aksiller hat, karaciğer penceresi; prob kaburgalar arasında hafif oblik"],
       ["Sol böbrek", "Daha arka ve yukarı (arka aksiller hat); dalak penceresi, parmak eklemleri yatağa değsin"],
       ["Kesitler", "Uzun ve kısa eksen; iki böbreği aynı ayarla kıyasla"],
       ["Mesane", "Suprapubik transvers ve sagital; hacim, taş, kitle, kateter balonu"],
       ["Üreter jeti", "Renkli Doppler ile mesanede; tek tarafta yokluğu obstrüksiyonu destekler"],
       refs=["bobrekma"])),
  B("bulgular", "Bulgular ve tuzaklar", 3,
    tb(["Durum", "Not"],
       ["Hafif hidronefroz", "Dolu mesane, gebelik, aşırı sıvı, ekstrarenal pelvis taklit eder; işeme sonrası tekrar bak"],
       ["Parapelvik kist", "Birbiriyle bağlantısız, yuvarlak anekoik alanlar; hidronefrozdan ayır"],
       ["Böbrek taşı", "Sinüste parlak odak + gölge; renkli Doppler'de 'parıltı' (twinkling) artefaktı"],
       ["Ateş + obstrüksiyon", "Enfekte obstrüktif üropati: acil dekompresyon (üroloji / girişimsel)"],
       ["Tek böbrek / transplant", "Herhangi bir hidronefroz acil üroloji"],
       ["Retansiyon", "Hacim çoğunlukla > 400 mL; kateter sonrası hacmi tekrar ölç"],
       refs=["stonenejm"])),
  enteresan(
    "Renkli Doppler'de taşın arkasında beliren renkli, titrek 'parıltı' (twinkling) artefaktı, gölgesi zayıf küçük taşları göstermede B moddan daha duyarlı olabilir."),
  hatirlatma(
    "Hidronefroz yok ≠ taş yok.",
    "İki böbreği kıyasla.",
    "Hacim: U × G × D × 0,52.",
    "Önce aortaya bak (> 50 yaş)."),
  sinav(
    "Ateşli hastada obstrüktif taş acil drenaj gerektirir; antibiyotik tek başına yetmez.",
    "Gebelikte sağda fizyolojik hidronefroz sıktır.",
    "Renal kolikte görüntüleme tercihi: genç, stabil, tipik hastada önce USG."),
  pratik(
    "Taş öyküsü olan tipik genç hastada POCUS'ta hafif hidronefroz + normal aort varsa BT çoğu zaman gerekmez; ateş, böbrek yetmezliği, tek böbrek ve dirençli ağrı istisnadır.",
    "Kateter takmadan önce mesane hacmini ölç: boş mesaneye kateter girişimi gereksizdir.",
    "Sol böbreği bulamazsan probu daha arkaya ve yukarı al; hastayı sağ yana çevir."),
  vakalar(
    vaka("Kurgu vaka", "32 yaşında erkek, sol yan ağrısı ve hematüri; ateş yok, kreatinin normal. POCUS: solda hafif hidronefroz, sağ böbrek normal, aort 1,8 cm.",
         "Yaklaşım?",
         "Tipik renal kolik + hafif hidronefroz: analjezi (NSAİİ), alfa bloker tartışılabilir, ayaktan izlem. Ateş, böbrek yetmezliği, tek böbrek veya dirençli ağrı yoksa BT gerekmez.")),
 ],
 [STONE_NEJM, BOBREK_MA, ACEP_US, UTD("Diagnosis and acute management of suspected nephrolithiasis in adults", "renal colic point of care ultrasound hydronephrosis")], notu=YENI)

# ---------------------------------------------------------------- Erken gebelik
konu("erken-gebelik-usg", "Erken gebelik USG", CH, "Stein 2010 meta-analizi, ACOG 2018",
 ["Acil POCUS'un erken gebelikteki amacı: rahim içi gebeliği (RİG) göstermek ve ektopik bulgularını aramak.",
  "Kesin RİG: uterus içindeki kesede yolk kesesi veya embriyo; yalnız kese yetmez (psödokese olabilir).",
  "Acil hekiminin RİG göstermesi ektopiği büyük ölçüde dışlar (Stein 2010: RİG yoksa ektopik duyarlılık ≈ %99).",
  "β-hCG pozitif + boş uterus + serbest sıvı = aksi kanıtlanana dek ektopik; Morison'da sıvı ağır kanamadır.",
  "Heterotopik gebelik (yardımcı üreme tedavisinde artmış) RİG görülse de ektopiği dışlamaz."],
 [
  GALERI["erken-gebelik-usg"],
  B("teknik", "Teknik", 2,
    tb(["Adım", "Not"],
       ["Transabdominal", "Konveks prob, dolu mesane; sagital (işaret başa) ve transvers. RİG genellikle 6. haftadan sonra görülür"],
       ["Transvajinal", "Daha erken (5. hafta) ve daha duyarlı; eğitim ve onam gerekir"],
       ["Uterusu tanı", "Mesane arkasında, vajina çizgisiyle devam eden yapı; endometrium çizgisini bul"],
       ["Kese yeri", "Endometrium içinde ve her yönde ≥ 5-8 mm miyometriyumla çevrili olmalı"],
       ["Kalp hızı", "M mod ile ölç; erken gebelikte pulsed Doppler kullanma (ALARA)"],
       ["Her zaman", "Douglas ve Morison poşuna bak (sıvı)"],
       refs=["ektopikus"])),
  B("bulgular", "Bulgular ve yorum", 3,
    tb(["Bulgu", "Yorum"],
       ["Kese + yolk kesesi / embriyo", "Kesin RİG (heterotopik risk düşükse ektopik büyük ölçüde dışlanır)"],
       ["Kese, içi boş", "Belirsiz: erken RİG veya psödokese; kadın doğum takibi, β-hCG"],
       ["Boş uterus, sıvı yok", "Lokalizasyonu bilinmeyen gebelik; stabilse β-hCG takibi, kadın doğum"],
       ["Boş uterus + sıvı", "Ektopik varsay; ekojenik sıvı (pıhtı) veya Morison'da sıvı = acil cerrahi"],
       ["Adneksiyel kitle / halka", "Ektopik ('tubal halka'); içinde yolk/embriyo görülebilir"],
       ["Fundus kenarında kese", "Miyometriyum < 5 mm: interstisyel ektopik"],
       ["Kese + kalp atımı yok", "Erken gebelik kaybı ölçütleri kadın doğuma ait; acilde kesin söyleme"],
       refs=["acog193"])),
  enteresan(
    "'Çift desidual halka' işareti (kesenin çevresinde iki ekojenik halka) yolk kesesinden önce RİG'i düşündürebilir; ancak acilde güvenilir ölçüt yolk kesesi veya embriyodur, çünkü psödokese tek halka ile kanla dolu ve ortada yerleşir."),
  hatirlatma(
    "Yolk kesesi veya embriyo = RİG.",
    "Boş uterus + sıvı = ektopik.",
    "Morison'a bak.",
    "Doppler yok, M mod."),
  sinav(
    "Ayırt edici β-hCG düzeyi (transvajinalde ≈ 1500-3500 mIU/mL) üstünde RİG görülmemesi ektopik olasılığını artırır; altında ektopik dışlanmaz.",
    "Psödokese ortada, desidua ile çevrili tek halka; gerçek kese eksantrik, endometrium içine gömülü.",
    "Yardımcı üreme tekniklerinde heterotopik gebelik sıklığı belirgin artar."),
  pratik(
    "Doğurganlık çağındaki her senkop, karın ağrısı ve vajinal kanamada önce gebelik testi, sonra POCUS.",
    "İnstabil gebe + Morison'da sıvı: görüntülemeye zaman kaybetmeden kadın doğum ve ameliyathane.",
    "Kesin RİG göremiyorsan raporuna 'RİG gösterilemedi' yaz; 'normal' yazma."),
  vakalar(
    vaka("Kurgu vaka", "28 yaşında, son adet 7 hafta önce, kasık ağrısı ve baş dönmesi; KB 90/60, β-hCG pozitif. Transabdominal POCUS: uterus boş, Douglas'ta ekojenik sıvı, Morison poşunda ince sıvı şeridi.",
         "Yaklaşım?",
         "Rüptüre ektopik gebelik: iki geniş damar yolu, kan grubu ve çapraz eşleşme, kan ürünü, acil kadın doğum ve ameliyathane. BT veya ek görüntüleme bekleme.")),
 ],
 [EKTOPIK_US, ACOG_EKT, ACEP_US, UTD("Ectopic pregnancy: clinical manifestations and diagnosis", "ectopic pregnancy emergency ultrasound")], notu=YENI)

# ---------------------------------------------------------------- Yumuşak doku
konu("yumusak-doku-usg", "Yumuşak doku USG", CH, "Subramaniam 2016 meta-analizi",
 ["USG apse tanısında fizik muayeneden üstün (duyarlılık ≈ %97, özgüllük ≈ %83) ve yönetimi değiştirir.",
  "Selülit: 'kaldırım taşı' görünümü, koleksiyon yok; apse: hipo-anekoik, basıyla dalgalanan, merkezde akım olmayan koleksiyon.",
  "Drenaj öncesi Doppler ile damar ve anevrizmayı (psödoanevrizma) dışla; koleksiyon derinliğini ve boyutunu ölç.",
  "Nekrotizan fasiit (STAFF): cilt altı kalınlaşma, hava, fasyal sıvı > 2-4 mm; normal USG dışlamaz.",
  "Yabancı cisim: tahta röntgende görünmez, USG'de hiperekoik + gölge; metal ve cam kuyruklu yıldız."],
 [
  GALERI["yumusak-doku-usg"],
  B("teknik", "Teknik", 2,
    tb(["Adım", "Not"],
       ["Prob", "Lineer, yüksek frekans; derin lezyonda (kalça, uyluk) konveks"],
       ["Jel", "Bol jel, hafif bası; ağrılı alanda jel yastığı gibi kullan"],
       ["Tarama", "Lezyonun ötesine kadar iki düzlemde; sınırları cilde kalemle çiz"],
       ["Karşılaştır", "Karşı tarafın aynı bölgesi"],
       ["Doppler", "Koleksiyon merkezinde akım yok; damar, lenf nodu ve psödoanevrizmayı ayırır"],
       ["Bası testi", "Probla bası: apse içeriği dalgalanır (squish)"],
       refs=["apsema"])),
  B("bulgular", "Bulgular", 3,
    tb(["Durum", "Bulgu"],
       ["Selülit", "Kalınlaşmış, ekojen cilt altı; yağ lobülleri arasında anekoik ödem (kaldırım taşı)"],
       ["Apse", "Yuvarlak-düzensiz, hipo-anekoik koleksiyon, döküntü, arkada akustik güçlenme"],
       ["Lenf nodu", "Oval, hipoekoik korteks + ekojen hilus, hilustan Doppler akımı"],
       ["Nekrotizan enfeksiyon", "Hava (kirli gölge), fasyal sıvı, kalınlaşma: acil cerrahi"],
       ["Yabancı cisim", "Hiperekoik cisim ± hipoekoik halka; gölge veya yankılanma"],
       ["Peritonsiller apse", "İntraoral lineer/endokaviter prob; karotisle mesafeyi ölç"],
       refs=["apsema"])),
  enteresan(
    "Selülit sanılıp USG yapılan çocuk ve erişkinlerin yaklaşık yarısında yönetim değişir: kimi zaman beklenmedik bir apse bulunur, kimi zaman gereksiz bir insizyon önlenir."),
  hatirlatma(
    "Kaldırım taşı = ödem, apse değil.",
    "Apse merkezinde akım yok.",
    "Drenajdan önce Doppler.",
    "Normal USG nekrotizanı dışlamaz."),
  sinav(
    "Kasık bölgesinde 'apse' drenajından önce femoral psödoanevrizmayı Doppler ile dışla (özellikle damar içi madde kullanımı, kateter girişimi).",
    "Nekrotizan fasiitte cilt altı hava: kirli akustik gölge ve yankılanma.",
    "Apse boşluğu < 1 cm ise drenaj yerine antibiyotik ve takip düşünülebilir."),
  pratik(
    "İnsizyon yerini en yüzeyel ve en büyük noktaya göre işaretle; derinliği ölç.",
    "Yabancı cisim çıkarırken iğneyi USG altında cismin iki yanına yerleştirip rehber olarak kullan.",
    "Selülitte koleksiyon yoksa 48 saat sonra kontrol USG planla."),
  vakalar(
    vaka("Kurgu vaka", "38 yaşında, uyluğunda 3 gündür artan kızarık, ağrılı şişlik; ateş yok. Lineer probla 2,5 × 1,5 cm, döküntülü, hipoekoik, basıyla dalgalanan, merkezinde akım olmayan koleksiyon; derinlik 8 mm.",
         "Yaklaşım?",
         "Apse: insizyon ve drenaj (USG ile işaretlenen yerden). Çevre selülit yoksa ve bağışıklık normalse antibiyotik çoğu zaman gerekmez; yerel direnç durumuna göre karar ver.")),
 ],
 [APSE_MA, ACEP_US, UTD("Techniques for skin abscess drainage", "skin abscess ultrasound emergency")], notu=YENI)

# ---------------------------------------------------------------- Kırık
konu("kirik-usg", "Kırık USG", CH, "Douma-den Hamer 2016 meta-analizi",
 ["Çocukta distal ön kol kırığında USG'nin duyarlılığı ≈ %97, özgüllüğü ≈ %95; radyasyonsuz ve ağrısız tarama.",
  "Kırık: parlak korteks çizgisinde kesinti, basamak veya açılanma; üstünde hipoekoik hematom.",
  "Torus kırığı: kortekste kabarma, kesinti yok.",
  "Fizis (büyüme plağı) düzgün kenarlı anekoik boşluktur; kırık sanma, karşı tarafla kıyasla.",
  "Kaburga ve sternum kırığında röntgenden duyarlı; aynı pencerede pnömotoraks ve hemotoraksa bak."],
 [
  GALERI["kirik-usg"],
  B("teknik", "Teknik", 2,
    tb(["Adım", "Not"],
       ["Prob", "Lineer, yüksek frekans; bol jel, ağrılı bölgede bası yok"],
       ["Tarama", "Önce kemiğin uzun ekseni, sonra kısa eksen; distal ön kolda dorsal, volar, radial, ulnar 4 yüz"],
       ["Kıyas", "Karşı taraf aynı bölge; özellikle fizis ve kemik çıkıntıları"],
       ["Redüksiyon", "Hematom bloğu ve redüksiyon sonrası basamak kontrolü USG ile"],
       ["Kaburga", "Ağrılı noktanın tam üstünde, kaburga boyunca; sonra plevra"],
       refs=["kirikus"])),
  B("kullanim", "Nerede işe yarar?", 2,
    tb(["Bölge", "Not"],
       ["Çocuk distal ön kol", "En iyi kanıt; ayaktan ön tarama ve redüksiyon kontrolü"],
       ["Kaburga, sternum", "Röntgenden duyarlı; ağrı kontrolü ve blok planı"],
       ["Klavikula (çocuk)", "Kolay ve güvenilir"],
       ["Kafa (bebek)", "Kafatası kırığı (yalnız deneyimli elde)"],
       ["Uzun kemik (kaynaksız ortam)", "Femur, tibia; sinir bloğu öncesi"],
       ["Sınırlı", "Eklem içi, karmaşık, kalça ve omurga kırıkları: röntgen / BT"],
       refs=["kirikus"])),
  enteresan(
    "Femur kırığında USG eşliğinde femoral sinir veya fasya iliaka bloğu aynı probla yapılabilir: aynı cihaz önce tanıya, sonra analjeziye hizmet eder."),
  hatirlatma(
    "Korteks kesintisi = kırık.",
    "Torus: kabarma, kesinti yok.",
    "Fizisi kırık sanma.",
    "Kaburgada plevraya da bak."),
  sinav(
    "Çocukta distal radius torus kırığı stabil kırıktır; atel yeterlidir.",
    "Lipohemartroz (eklemde yağ-sıvı seviyesi) eklem içi kırığı düşündürür."),
  pratik(
    "Redüksiyondan hemen sonra USG ile basamağı kontrol et; kötü redüksiyonu atel sarılmadan düzeltebilirsin.",
    "USG ile kırık saptadıysan da ameliyat planı ve eklem tutulumu için röntgen genellikle gerekir."),
  vakalar(
    vaka("Kurgu vaka", "7 yaşında çocuk, açık elin üstüne düşmüş; distal radiusta hassasiyet, deformite yok. POCUS: dorsal korteksinde kabarma, kesinti ve basamak yok; fizis karşı tarafla aynı.",
         "Tanı ve yaklaşım?",
         "Distal radius torus kırığı: hazır atel veya kısa kol ateli, analjezi; ortopedi takibi genellikle gerekmez (yerel protokole göre).")),
 ],
 [KIRIK_US, ACEP_US, UTD("Distal radius fractures in children", "pediatric forearm fracture ultrasound")], notu=YENI)

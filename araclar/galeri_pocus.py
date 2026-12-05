# POCUS konularının "Görsel galeri" bölümleri. Görseller: content/images/pocus/ (araclar/gorsel/uret.py üretir).
from yazim import B, p, gorsel

D = "images/pocus/"
NB = "Görüntü: Northumbria Specialist Emergency Care Hospital, COVID-19 LUS veri seti (Born ve ark. 2021) · Lisans: CC BY-NC 4.0 · Etiketler eklendi"


def g(ad, baslik, aciklama, credit=None):
    if credit:
        return gorsel(D + ad + ".svg", aciklama, baslik, credit)
    return gorsel(D + ad + ".svg", aciklama, baslik)


def h(metin):
    return p("**" + metin + "**")


GIRIS = "Her pencere için önce probun yeri ve yönü, sonra normal ve patolojik görüntü. Görsele dokun: tam ekran açılır, iki parmakla büyütülür, sağa-sola kaydırılır. Turuncu nokta prob işaretini ve ekrandaki karşılığını gösterir."

# ---------------------------------------------------------------- ortak görseller
RUQ = [g("efast-ruq-prob", "Sağ üst kadran: prob", "Konveks prob sağ orta aksiller hatta, 8-11. interkostal aralıkta; işaret başa. Probu kaudale kaydırarak karaciğerin alt ucunu mutlaka tara."),
       g("efast-ruq-normal", "Sağ üst kadran: normal", "Karaciğer ile böbrek arasındaki Morison poşu ince parlak bir çizgidir. Diyaframın üstünde karaciğerin ayna görüntüsü normaldir; omurga diyaframda biter."),
       g("efast-ruq-pozitif", "Sağ üst kadran: serbest sıvı", "Morison poşunda ve karaciğerin kaudal ucunda anekoik (siyah) şerit. Kaudal uç, sıvının ilk görüldüğü ve en duyarlı noktadır.")]
LUQ = [g("efast-luq-prob", "Sol üst kadran: prob", "Prob sağdakinden daha arkada ve yukarıda: sol arka aksiller hat, 6-9. interkostal aralık; işaret başa. Parmak eklemlerin yatağa değmeli."),
       g("efast-luq-normal", "Sol üst kadran: normal", "Diyafram, dalak ve böbrek. Diyafram ile dalak arası (subfrenik alan) ve splenorenal aralık temiz."),
       g("efast-luq-pozitif", "Sol üst kadran: subfrenik sıvı", "Solda sıvı önce diyafram ile dalak arasında birikir (frenikokolik bağ splenorenal aralığa akışı sınırlar); sonra splenorenal aralığa geçer.")]
PELVIS = [g("efast-pelvis-prob", "Pelvis: prob", "Simfizin hemen üstünde transvers (işaret hastanın sağına) ve sagital (işaret başa) iki kesit; probu kaudale, pelvise yönelt."),
          g("efast-pelvis-normal", "Pelvis sagital: normal (kadın)", "Mesane önde, uterus arkasında, rektum en derinde. Douglas poşu sıvısız."),
          g("efast-pelvis-pozitif", "Pelvis sagital: Douglas'ta sıvı", "Kadında sıvı uterusun arkasında (Douglas) ve mesane ile uterus arasında toplanır. Doğurganlık çağında az miktar fizyolojik olabilir; travmada dikkatli yorumla."),
          g("efast-pelvis-transvers-pozitif", "Pelvis transvers: sıvı (erkek)", "Erkekte sıvı mesanenin hemen arkasında (rektovezikal poş) keskin köşeli anekoik alan olarak görülür. Mesane arkasındaki akustik güçlenmeyi sıvı sanma.")]
SUB = [g("efast-subksifoid-prob", "Subksifoid: prob", "Ksifoidin altına neredeyse yatık tutulan prob; ışın sol omza, işaret hastanın sağına. Karaciğeri akustik pencere olarak kullan."),
       g("efast-subksifoid-normal", "Subksifoid: normal", "Üstte karaciğer, sonra sağ ventrikül; apeks ekranın sağında. Perikard kalbi saran tek parlak çizgidir."),
       g("efast-subksifoid-sivi", "Subksifoid: perikard sıvısı", "Karaciğer ile sağ ventrikül arasında ve kalbin arkasında anekoik şerit. Hipotansiyon + sağ ventrikülün diyastolik çökmesi = tamponad.")]
AKC_PROB = g("efast-akciger-prob", "Ön göğüs: prob", "Lineer (veya konveks) prob orta klavikular hatta 2-3. interkostal aralıkta, sagital, işaret başa. Sırtüstü hastada pnömotoraks havası öne ve yukarı toplanır.")
AKC_NORMAL = g("akciger-normal", "Akciğer: normal (yarasa işareti)", "İki kaburga gölgesi arasında, kaburga yüzeyinden yaklaşık 0,5 cm derinde parlak plevra çizgisi. Altında eşit aralıklı A çizgileri. Gerçek zamanda plevra kayar (ışıldar).")
MMOD_N = g("akciger-mmod-deniz-kiyisi", "M mod: deniz kıyısı", "Plevranın üstü hareketsiz duvar (yatay çizgiler = dalgalar), altı kayan akciğer (granüler = kum). Bu noktada pnömotoraks yok.")
MMOD_P = g("akciger-mmod-barkod", "M mod: barkod (stratosfer)", "Plevranın altı da yatay çizgilerden oluşur: kayma yok. Pnömotoraksı düşündürür; apne, ana bronş entübasyonu, plevral yapışıklıkta da kayma kaybolur.")
LPOINT = g("akciger-mmod-akciger-noktasi", "Akciğer noktası", "Solunumla kayan akciğerin sınırı: M modda kum ve barkod dönüşümlü. Pnömotoraks için tanı koydurucudur (özgüllük ≈ %100); yeri pnömotoraksın büyüklüğü hakkında fikir verir.")
HEMO = g("efast-hemotoraks", "Hemotoraks: omurga işareti", "Diyaframın üstünde anekoik sıvı; omurga diyaframın üstünde de devam eder (spine sign). Ayna görüntüsü kaybolur, sıvıda atelektatik akciğer yüzebilir.")
BLINE = g("akciger-b-cizgileri", "B çizgileri", "Plevradan çıkıp ekranın dibine kadar sönmeden uzanan, A çizgilerini silen ve kaymayla hareket eden dikey çizgiler. Bir aralıkta ≥ 3 tane: interstisyel sendrom.")

# ---------------------------------------------------------------- eFAST
EFAST = B("galeri", "Görsel galeri", 4,
          p(GIRIS),
          g("efast-genel", "eFAST: 6 pencere", "Sağ üst kadran, sol üst kadran, pelvis ve subksifoid (FAST) + iki taraflı ön göğüs (genişletilmiş). Üst kadranlarda kostofrenik açılara da bak: hemotoraks."),
          h("1. Sağ üst kadran (Morison)"), *RUQ,
          h("2. Sol üst kadran"), *LUQ,
          h("3. Subksifoid"), *SUB,
          h("4. Pelvis"), *PELVIS,
          h("5-6. Ön göğüs: pnömotoraks"), AKC_PROB, AKC_NORMAL, MMOD_N, MMOD_P, LPOINT,
          h("Kostofrenik açı: hemotoraks"), HEMO)

# ---------------------------------------------------------------- RUSH
VCI = [g("rush-vci-prob", "VCİ: prob", "Subksifoid, orta hattın 1-2 cm sağında sagital kesit; işaret başa. VCİ'nin sağ atriyuma girdiğini ve hepatik venin katıldığını gör."),
       g("rush-vci-normal", "VCİ: normal", "Yaklaşık 1,5-2,1 cm; inspiryumda > %50 küçülür. Sağ atriyuma girişten yaklaşık 2 cm uzakta (hepatik ven birleşiminin hemen distalinde) ölç."),
       g("rush-vci-kucuk", "VCİ: küçük ve kollabe", "Çapı < 1,5 cm ve solunumla tamamen çöküyor: hipovolemi veya distributif şok. Sıvı yanıtını tek başına öngörmez."),
       g("rush-vci-dolgun", "VCİ: dolgun (pletorik)", "Çapı > 2,1 cm, solunumla < %50 değişiyor: yüksek sağ atriyum basıncı. Şokta obstrüktif (tamponad, PE, tansiyon pnömotoraks) veya kardiyojenik nedeni düşündür.")]
RUSH_G = B("galeri", "Görsel galeri", 4,
           p(GIRIS),
           g("rush-genel", "RUSH: pompa, tank, borular", "Pompa (kalp), tank (VCİ, eFAST, plevra, akciğer) ve borular (aort, DVT) sırasıyla. Her bulguyu şok tipine göre yorumla."),
           h("Pompa"),
           g("efast-subksifoid-sivi", "Perikard sıvısı", "Tamponad: sıvı + sağ ventrikül diyastolik çökmesi + dolgun VCİ."),
           g("kardiyak-psla-normal", "Sol ventrikül kasılması", "Parasternal uzun eksen: sol ventrikülün kasılmasını göz kararı değerlendir (hiperdinamik, normal, azalmış)."),
           g("kardiyak-a4c-sag-ventrikul", "Sağ ventrikül genişlemesi", "Sağ ventrikül ≥ sol ventrikül: masif PE'yi düşündürür (şokta trombolitik kararını destekler)."),
           h("Tank"), *VCI,
           g("efast-ruq-pozitif", "Karın içinde serbest sıvı", "Hipovolemik şokta kanama kaynağı: eFAST pencereleri."),
           BLINE,
           g("akciger-mmod-barkod", "Kayma yok", "Barkod işareti: tansiyon pnömotoraksı düşündürür (klinikle birlikte)."),
           h("Borular"),
           g("aort-aaa-transvers", "Abdominal aort anevrizması", "Aort > 3 cm + şok = rüptüre AAA kabul et; retroperitoneal kanama USG'de genellikle görülmez."),
           g("dvt-kompresyon-dvt", "DVT", "Kompresyonla kapanmayan ven: şok + sağ ventrikül genişlemesi ile birlikte PE'yi güçlendirir."))

# ---------------------------------------------------------------- akciğer (BLUE)
BLUE_G = B("galeri", "Görsel galeri", 4,
           p(GIRIS),
           g("blue-noktalar", "BLUE noktaları", "Her hemitoraksta üst ve alt BLUE noktası ile PLAPS noktası. Sırtüstü hastada PLAPS, alt noktanın hizasında arka aksiller hattadır."),
           AKC_PROB,
           h("A profili (normal havalanma)"), AKC_NORMAL, MMOD_N,
           h("B profili"), BLINE,
           h("Pnömotoraks"), MMOD_P, LPOINT,
           h("Konsolidasyon ve plevral sıvı (PLAPS)"),
           g("akciger-konsolidasyon", "Konsolidasyon", "Karaciğer benzeri doku (hepatizasyon), içinde dinamik hava bronkogramları; derin sınırı düzensiz (parçalı işaret). Pnömoniyi düşündürür."),
           g("akciger-plevral-sivi", "Plevral sıvı: şema", "Diyafram üstünde anekoik alan ve içinde yüzen atelektatik akciğer. M modda akciğer çizgisi solunumla sıvıya yaklaşıp uzaklaşır (sinüzoid işareti)."),
           gorsel(D + "akciger-gercek-plevral-sivi.svg", "Gerçek hastada büyük plevral sıvı ve içinde salınan atelektatik akciğer (\"denizanası\"). Konveks prob, alt lateral göğüs.", "Gerçek görüntü: plevral sıvı", NB))

# ---------------------------------------------------------------- kardiyak
KARD_G = B("galeri", "Görsel galeri", 4,
           p(GIRIS + " Kalp görüntüleri kardiyoloji ön ayarındadır (ekran işareti sağda)."),
           g("kardiyak-pencereler", "Dört pencere", "Parasternal uzun ve kısa eksen, apikal dört boşluk ve subksifoid; fazlı dizi prob."),
           h("Parasternal uzun eksen"),
           g("kardiyak-psla-normal", "Parasternal uzun eksen: normal", "Sternumun solunda 3-4. aralık, işaret sağ omza. Önde sağ ventrikül, ortada sol ventrikül ve mitral kapak, sağda aort kökü ve sol atriyum, arkada inen aorta."),
           g("kardiyak-psla-perikard-plevra", "Perikard mı, plevra mı?", "Perikard sıvısı inen aortanın önünde ve AV oluğunda incelir; plevral sıvı inen aortanın arkasına uzanır."),
           g("kardiyak-tamponad", "Tamponad", "Çevresel sıvı ve sağ ventrikül serbest duvarının diyastolde içe çökmesi; VCİ dolgun."),
           g("kardiyak-epss", "EPSS ölçümü", "M mod çizgisi mitral ön yaprakçığın ucundan geçer. E noktası ile septum arası > 7 mm ise sol ventrikül EF'si düşüktür."),
           h("Parasternal kısa eksen"),
           g("kardiyak-pssa-normal", "Kısa eksen: normal", "Aynı yerde probu 90° saat yönünde çevir (işaret sol omza). Papiller kas düzeyinde sol ventrikül yuvarlak (O), sağ ventrikül yanında hilal."),
           g("kardiyak-pssa-d-isareti", "D işareti", "Sağ ventrikül basınç/hacim yükünde septum düzleşir, sol ventrikül D şeklini alır."),
           h("Apikal dört boşluk"),
           g("kardiyak-a4c-normal", "Apikal dört boşluk: normal", "Apeks vurusu (5. aralık), işaret hastanın soluna. Sağ ventrikül/sol ventrikül oranı normalde < 1 (≈ 0,6); apeksi sol ventrikül oluşturur."),
           g("kardiyak-a4c-sag-ventrikul", "Sağ ventrikül genişlemesi", "Sağ ventrikül ≥ sol ventrikül ve apeksi paylaşıyor. McConnell işareti: serbest duvar hareketsiz, apeks kasılıyor (akut PE)."),
           h("Subksifoid"), *SUB[1:])

# ---------------------------------------------------------------- DVT
DVT_G = B("galeri", "Görsel galeri", 3,
          p(GIRIS),
          g("dvt-prob", "İki bölge kompresyon", "Bölge 1: kasıkta ortak femoral ven, safen birleşimi ve femoral ven ayrımı. Bölge 2: diz arkasında popliteal ven. Lineer prob transvers; 1-2 cm aralıklarla bas."),
          g("dvt-femoral-normal", "Kasık: Mickey Mouse", "Ortak femoral ven (medial, büyük), ortak femoral arter (lateral) ve venin önüne katılan büyük safen ven: Mickey Mouse görünümü."),
          g("dvt-kompresyon-normal", "Kompresyon: normal", "Arteri hafifçe deforme edecek kadar bas: ven tamamen kapanır, arter yuvarlak kalır."),
          g("dvt-kompresyon-dvt", "Kompresyon: DVT", "Ven basıyla kapanmıyor, lümeninde ekojenik trombüs (akut trombüs anekoik de olabilir). Kapanmama tanı için yeterlidir; Doppler gerekmez."),
          g("dvt-popliteal-normal", "Diz arkası", "Popliteal ven probe yakın (ekranda üstte), arter onun derininde. Derindeki arteri ven sanıp 'kapanmıyor' demek sık hatadır."))

# ---------------------------------------------------------------- aort
AORT_G = B("galeri", "Görsel galeri", 3,
           p(GIRIS),
           g("aort-prob", "Prob: üç nokta", "Ksifoidden göbeğe (bifurkasyon) proksimal, orta, distal; önce transvers (işaret hastanın sağına), sonra sagital. Gazı sabit ve sürekli bası ile it."),
           g("aort-transvers-normal", "Transvers: normal", "Vertebranın hemen önünde, ekranın sağında yuvarlak kalın duvarlı aort; solunda yassı, basıyla çöken VCİ. Önde SMA ve onun üstünden geçen splenik ven rehber yapılardır."),
           g("aort-aaa-transvers", "AAA: transvers ölçüm", "Dış duvardan dış duvara, aortaya dik kesitte ölç. Duvar trombüsünü duvar sanıp yalnız lümeni ölçersen anevrizmayı kaçırırsın."),
           g("aort-aaa-uzun", "AAA: uzunlamasına", "Sagital kesitte iğ biçimli genişleme; transvers ölçümü uzun eksende doğrula, iliak arterlere kadar in."))

# ---------------------------------------------------------------- göz
GOZ_G = B("galeri", "Görsel galeri", 3,
          p(GIRIS),
          g("goz-prob", "Prob: kapalı göz kapağı", "Lineer prob, bol jel, göze bası yok; elini burun köküne dayayarak sabitle. Göz ön ayarı (düşük mekanik indeks). Globus rüptürü şüphesinde yapma."),
          g("goz-normal", "Normal göz", "Vitre tamamen anekoik; önde lens, arkada optik sinir kılıfı hipoekoik bant olarak uzanır."),
          g("goz-retina-dekolmani", "Retina dekolmanı", "Kalın, parlak, optik diske tutunan (V şekli) ve göz hareketiyle az salınan membran. Aynı gün göz hekimi; makula tutulumu aciliyeti belirler."),
          g("goz-vitre", "Arka vitre dekolmanı ve vitre kanaması", "İnce, serbestçe dalgalanan, optik diske tutunmayan membran (arka vitre dekolmanı) ve hareketli ekojenik bulanıklık (kanama). Kazancı artırmak kanamayı daha iyi gösterir."),
          g("goz-oskc", "Optik sinir kılıf çapı", "Globun 3 mm arkasında, enine ölç; iki göz ve iki düzlemin ortalamasını al. Erişkinde > 5-6 mm KİBAS'ı düşündürür [T]."))

# ---------------------------------------------------------------- damar yolu
DAMAR_G = B("galeri", "Görsel galeri", 3,
            p(GIRIS),
            g("damar-prob", "Prob ve ven seçimi", "Turnike, lineer prob kolun iç yüzünde. 0,3-1,5 cm derinde, en az 4 mm çaplı, düz seyirli ve basıyla kapanan ven seç."),
            g("damar-kisa-eksen", "Kısa eksen: hedef işareti", "Prob damara dik. İğne ucu ven içinde parlak nokta olarak görülür; ucu kaybedersen iğneyi değil probu ilerlet. Arter pulsatildir ve basıyla kapanmaz; yanında median sinir."),
            g("damar-uzun-eksen", "Uzun eksen: iğnenin tamamı", "Prob damar boyunca; iğnenin gövdesi ve ucu tek kesitte görülür. Arka duvarı delmemek için ucu sürekli izle; kateterin en az 2/3'ü damar içinde kalmalı."))

GALERI = {"efast": EFAST, "rush": RUSH_G, "akciger-usg-blue": BLUE_G, "kardiyak-pocus": KARD_G, "dvt-usg": DVT_G,
          "aort-usg": AORT_G, "goz-usg": GOZ_G, "usg-esliginde-damar-yolu": DAMAR_G}
NOT = "Görsel galeri eklendi: prob yerleşimi, normal ve patolojik görüntü şemaları."

# ---------------------------------------------------------------- safra kesesi
SAFRA_G = B("galeri", "Görsel galeri", 3,
            p(GIRIS),
            g("safra-prob", "Prob: sağ subkostal", "Konveks prob sağ kosta kenarının altında, orta klavikular hatta; işaret başa (uzun eksen), sonra 90° çevir. Kese görünmezse interkostal pencere veya sol yan yatış ve derin nefes."),
            g("safra-normal", "Normal safra kesesi", "Anekoik, armut biçimli kese; ön duvar < 3 mm. Ana lob fissürü kese boynunu portal vene bağlar ('ünlem işareti'): keseyi bulmak için rehber."),
            g("safra-tas", "Safra taşı", "Parlak ekojenik odak ve arkasında temiz akustik gölge; hasta yan çevrilince yer değiştirir. Boyuna oturmuş taş hareket etmez ve kolay kaçar."),
            g("safra-kolesistit", "Akut kolesistit", "Taş + ultrasonografik Murphy en güçlü ikili. Ön duvar > 3 mm ve perikolesistik sıvı destekler; duvar kalınlaşması asit, KKY, hipoalbüminemi ve toklukta da görülür."),
            g("safra-koledok", "Koledok çapı", "Porta hepatiste 'Mickey Mouse': portal ven baş, koledok ve hepatik arter kulaklar. İç duvardan iç duvara < 6 mm; 60 yaş üstünde her 10 yıl için +1 mm, kolesistektomi sonrası 10 mm'ye kadar normal olabilir. Ayırmak için renkli Doppler."))

# ---------------------------------------------------------------- böbrek ve mesane
BOBREK_G = B("galeri", "Görsel galeri", 3,
             p(GIRIS),
             g("bobrek-prob", "Prob: böbrekler ve mesane", "Sağ böbrek orta-arka aksiller hatta karaciğer penceresinden; sol böbrek daha arkada ve yukarıda. Uzun ve kısa eksen, iki tarafı karşılaştır. Mesane suprapubik."),
             g("bobrek-normal", "Normal böbrek", "Hipoekoik korteks ve piramitler, ortada parlak (yağlı) renal sinüs. Sinüs ortasında ayrışma yok. Erişkinde uzunluk yaklaşık 10-12 cm."),
             g("bobrek-hidronefroz-hafif", "Hidronefroz: hafif", "Sinüs ortasında ince anekoik ayrışma (genişlemiş pelvis). Dolu mesane, gebelik ve ekstrarenal pelvis de benzer görünüm verebilir: mesane boşaldıktan sonra tekrar bak."),
             g("bobrek-hidronefroz-orta", "Hidronefroz: orta", "Pelvis ve kaliksler genişlemiş, 'ayı pençesi' görünümü; korteks kalınlığı korunmuş."),
             g("bobrek-hidronefroz-agir", "Hidronefroz: ağır", "Balon gibi genişlemiş toplayıcı sistem, incelmiş korteks. Renal kolikte orta-ağır hidronefroz daha büyük taşı ve girişim gereksinimini düşündürür."),
             g("bobrek-mesane-hacmi", "Mesane hacmi", "Transvers kesitte genişlik ve derinlik, sagital kesitte uzunluk; çarpım × 0,52. İşeme sonrası > 100-150 mL anlamlı rezidü; akut retansiyonda çoğunlukla > 400 mL."))

# ---------------------------------------------------------------- erken gebelik
GEBELIK_G = B("galeri", "Görsel galeri", 3,
              p(GIRIS),
              g("gebelik-prob", "Prob: transabdominal", "Konveks prob suprapubik, mesane dolu: sagital (işaret başa) ve transvers (işaret hastanın sağına). Ardından Morison poşuna bak. Transvajinal inceleme daha erken ve daha duyarlıdır."),
              g("gebelik-rig", "Rahim içi gebelik", "Uterus içinde, ekojenik desidua halkasıyla çevrili gebelik kesesi. Kese içinde yolk kesesi veya embriyo görmek kesin RİG demektir; yalnız kese (psödokese olabilir) yetmez."),
              g("gebelik-embriyo-mmod", "Embriyo ve kalp hızı", "Fetal kutup içinde kalp atımı; kalp hızını M mod ile ölç. Erken gebelikte pulsed Doppler kullanma (ALARA)."),
              g("gebelik-bos-uterus", "Boş uterus + serbest sıvı", "β-hCG pozitif, uterus boş ve Douglas'ta (özellikle ekojenik) sıvı: aksi kanıtlanana dek ektopik. Morison'da sıvı varsa kanama büyüktür: kadın doğum ve ameliyathane."),
              g("gebelik-interstisyel", "Uterus kenarında kese", "Kese fundusun kenarında ve çevresindeki miyometriyum < 5 mm ise interstisyel (kornual) ektopik düşün; endometrium çizgisi keseye ulaşmaz. Bu hastalar geç ve ağır kanar."))

# ---------------------------------------------------------------- yumuşak doku
YUMUSAK_G = B("galeri", "Görsel galeri", 3,
              p(GIRIS),
              g("yumusak-prob", "Prob: lineer, iki düzlem", "Lineer prob lezyonun üstünde ve çevresinde; bol jel, hafif bası. Enine ve boyuna tara, sınırları çiz; karşı tarafla kıyasla. Doppler koleksiyonu damardan ayırır."),
              g("yumusak-normal", "Normal katmanlar", "Parlak deri, lobüllü cilt altı yağ, parlak fasya çizgisi ve altında çizgili kas."),
              g("yumusak-selulit", "Selülit: kaldırım taşı", "Yağ lobülleri arasında ödem, 'kaldırım taşı' görünümü. Sıvı koleksiyonu yok: drenaj gerekmez. Kaldırım taşı görünümü ödemde de olur, kliniği birlikte yorumla."),
              g("yumusak-apse", "Apse", "Hipo-anekoik, içinde döküntü olan, düzensiz sınırlı koleksiyon; arkasında akustik güçlenme. Basıyla içerik dalgalanır (squish), merkezde Doppler akımı yok. Derinliği ve büyüklüğü ölç, insizyon yerini işaretle."),
              g("yumusak-nekrotizan", "Nekrotizan enfeksiyon şüphesi", "STAFF: cilt altı kalınlaşma, hava (kirli gölge) ve fasya boyunca sıvı (> 2-4 mm). Normal USG dışlamaz; şüphe varsa görüntüleme cerrahiyi geciktirmemeli."),
              g("yumusak-yabanci", "Yabancı cisim", "Hiperekoik cisim, çevresinde hipoekoik halka. Tahta ve taş gölge, metal ve cam kuyruklu yıldız (yankılanma) yapar. Tahta röntgende görünmez, USG'de görünür."))

# ---------------------------------------------------------------- kırık
KIRIK_G = B("galeri", "Görsel galeri", 3,
            p(GIRIS),
            g("kirik-prob", "Prob: kemik boyunca", "Lineer prob hassas noktanın üstünde, kemiğin uzun ekseni boyunca; sonra kısa eksen. Distal ön kolda dorsal, volar, radial ve ulnar 4 yüzü tara; karşı tarafla kıyasla."),
            g("kirik-normal", "Normal korteks", "Düz, kesintisiz, parlak korteks çizgisi ve arkasında tam akustik gölge. Çocukta fizis (büyüme plağı) düzgün kenarlı anekoik bir boşluktur; kırık sanma."),
            g("kirik-kirik", "Kırık: korteks kesintisi", "Korteks çizgisinde kesinti ve basamak, üstünde hipoekoik hematom. Redüksiyondan sonra basamağın düzeldiğini USG ile anında kontrol et."),
            g("kirik-torus", "Torus (buckle) kırığı", "Çocukta distal radius metafizinde korteksin kabarması; kesinti yok. Atel ile tedavi edilir."),
            g("kirik-kaburga", "Kaburga kırığı", "Ağrılı noktanın tam üstünde, kaburga boyunca korteks kesintisi veya basamak. Aynı pencerede plevrayı da kontrol et: pnömotoraks, hemotoraks. Röntgenden daha duyarlıdır."))

GALERI.update({"safra-kesesi-usg": SAFRA_G, "bobrek-mesane-usg": BOBREK_G, "erken-gebelik-usg": GEBELIK_G,
               "yumusak-doku-usg": YUMUSAK_G, "kirik-usg": KIRIK_G})

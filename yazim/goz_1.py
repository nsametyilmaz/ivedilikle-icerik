from yazim import *
from kaynakca import UTD
from kaynakca_goz import *

CH = "goz"

# ---------------------------------------------------------------- Kırmızı göz
konu("kirmizi-goz", "Kırmızı göz", CH, "AAO 2023 konjonktivit + AFP derlemesi",
 ["Görme keskinliği gözün vital bulgusudur; her göz hastasında ölç.",
  "Tehlike işaretleri: görme kaybı, şiddetli ağrı, fotofobi, silier kızarıklık (limbus çevresi), pupilla anormalliği, kornea opasitesi, kontakt lens kullanımı, travma.",
  "Konjonktivit çoğunlukla viraldir; bakteriyelde topikal antibiyotik, alerjikte antihistaminik/mast hücre stabilizatörü.",
  "Kontakt lens kullananda kırmızı göz: Pseudomonas keratiti dışlanana kadar; lensi çıkar, florokinolon damla, ertesi gün göz.",
  "Topikal steroidi göz hekimi önermeden başlatma (herpes keratiti kötüleşir, glokom, katarakt)."],
 [
  B("ayirici", "Ayırıcı tanı", 3,
    tb(["Durum", "İpucu", "Yaklaşım"],
       ["Viral konjonktivit", "Sulu akıntı, preauriküler LAP, önce bir sonra iki göz", "Soğuk kompres, yapay gözyaşı; çok bulaşıcı"],
       ["Bakteriyel konjonktivit", "Pürülan akıntı, kirpikler yapışık", "Topikal antibiyotik (ör. kloramfenikol, ofloksasin)"],
       ["Gonokokal konjonktivit", "Hiperakut, çok yoğun pürülan akıntı", "Sistemik seftriakson, göz acil"],
       ["Alerjik", "Kaşıntı, iki taraflı, mevsimsel", "Antihistaminik damla"],
       ["Subkonjonktival kanama", "Ağrısız, keskin sınırlı kırmızılık", "Güvence; tekrarlarsa KB ve antikoagülan gözden geçir"],
       ["Keratit", "Ağrı, fotofobi, kornea lekesi (floresein)", "Göz acil; lens kullanıcısında florokinolon"],
       ["Ön üveit (iritis)", "Ağrı, fotofobi, silier kızarıklık, küçük pupilla", "Göz acil (steroid göz hekimi kararıyla)"],
       ["Akut açı kapanma glokomu", "Şiddetli ağrı, orta dilate pupilla, buğulu kornea, kusma", "Acil tedavi (ayrı konu)"],
       ["Skleritis", "Derin, kemiren ağrı, mor kızarıklık", "Göz, romatoloji"],
       refs=["aaokonj", "kirmizigoz"])),
  enteresan(
    "Yenidoğan konjonktiviti önlemek için doğumda göze damla uygulaması 1880'lerde Credé'nin gümüş nitrat yöntemiyle başladı; bu uygulama gonokokal körlüğü Avrupa'da büyük ölçüde ortadan kaldırdı."),
  hatirlatma(
    "Görme keskinliği.",
    "Tehlike işaretlerini ara.",
    "Lens + kırmızı göz = keratit.",
    "Steroid yok."),
  sinav(
    "Fotofobi ve silier kızarıklık konjonktivitte beklenmez; keratit veya iritis düşün.",
    "Herpes keratitinde floreseinle dendritik görünüm."),
  pratik(
    "Floresein boyamayı ve mavi ışık incelemesini rutin yap; çoğu kornea sorununu acilde görebilirsin.",
    "Viral konjonktivitte el yıkama ve havlu paylaşmama önerisi ver."),
  vakalar(
    vaka("Kurgu vaka", "28 yaşında, kontakt lensle uyuyan kadın; sağ gözde ağrı, fotofobi, bulanık görme; korneada 2 mm beyaz infiltrat.",
         "Yaklaşım?",
         "Kontakt lens ilişkili bakteriyel keratit (Pseudomonas): lensi çıkar, sık florokinolon damla, ertesi gün (veya hemen) göz konsültasyonu; yama yapma.")),
 ],
 [AAO_KONJ, KIRMIZI, UTD("The red eye: Evaluation and management", "red eye")])

# ---------------------------------------------------------------- Akut açı kapanma
konu("akut-aci-kapanma-glokomu", "Akut açı kapanma glokomu", CH, "AAO 2020 açı kapanma",
 ["Ani şiddetli göz ağrısı, baş ağrısı, bulantı-kusma, bulanık görme ve ışık çevresinde haleler.",
  "Muayene: kırmızı göz, buğulu kornea, orta dilate ve ışığa yanıtsız pupilla, taş gibi sert göz; GİB genellikle > 40-50 mmHg.",
  "Tetikleyici: karanlık ortam, antikolinerjik veya sempatomimetik ilaçlar (ör. ipratropium, antihistaminik, topiramat).",
  "Tedavi: topikal beta bloker (timolol), alfa agonist (apraklonidin/brimonidin), pilokarpin; sistemik asetazolamid 500 mg IV/oral; gerekirse mannitol.",
  "Kesin tedavi lazer periferik iridotomi: göz hekimi acil."],
 [
  B("tedavi", "Acil tedavi", 3,
    tb(["İlaç", "Doz", "Not"],
       ["Timolol %0,5", "1 damla", "Astım, bradikardi, KOAH'ta dikkat"],
       ["Apraklonidin %1 veya brimonidin %0,2", "1 damla", "Küçük çocukta brimonidin yok"],
       ["Pilokarpin %1-2", "1 damla, 15 dk arayla 2 kez (GİB düşmeye başlayınca)", "Çok yüksek GİB'de iris iskemik, etkisiz olabilir"],
       ["Asetazolamid", "500 mg IV veya oral", "Sülfonamid alerjisi, böbrek yetmezliği, orak hücre"],
       ["Mannitol", "1-2 g/kg IV 45 dakikada", "Dirençli GİB; KY ve böbrek yetmezliğinde dikkat"],
       ["Topikal steroid (prednizolon asetat %1)", "Göz hekimiyle", "İnflamasyon"],
       refs=["aaopacg"]),
    li("Hastayı sırtüstü yatır, analjezi ve antiemetik ver.",
       "Karşı göz de risk altındadır; profilaktik iridotomi planlanır.",
       refs=["aaopacg"])),
  enteresan(
    "Açı kapanma glokomu Asya kökenli insanlarda ve hipermetroplarda daha sıktır; göz küresi kısa olduğu için iris ile kornea arasındaki açı dardır."),
  hatirlatma(
    "Ağrı + kusma + halo.",
    "Orta dilate, yanıtsız pupilla.",
    "Timolol + apraklonidin + pilokarpin + asetazolamid.",
    "Göz hekimi acil."),
  sinav(
    "Bulantı-kusma ve baş ağrısı nedeniyle migren veya GİS hastalığı sanılabilir.",
    "Midriyatik damlalar (göz dibi için) dar açılı gözde atağı tetikleyebilir."),
  pratik(
    "Tonometre yoksa göz kapağı üzerinden iki parmakla sertlik karşılaştırması kaba fikir verir.",
    "Gece başlayan şiddetli göz ağrısında 'migren' tanısını koymadan pupillaya ve korneaya bak."),
  vakalar(
    vaka("Kurgu vaka", "68 yaşında kadın, sinemadan sonra başlayan sol göz ağrısı, kusma ve bulanık görme; sol pupilla 5 mm ve yanıtsız, kornea buğulu, GİB 58 mmHg.",
         "Tedavi?",
         "Akut açı kapanma: timolol, apraklonidin, pilokarpin damlaları, asetazolamid 500 mg IV, antiemetik ve analjezi; yanıtsızsa mannitol; acil göz hekimi (lazer iridotomi).")),
 ],
 [AAO_PACG, UTD("Angle-closure glaucoma", "acute angle closure glaucoma")])

# ---------------------------------------------------------------- SRAT
konu("santral-retinal-arter-tikanikligi", "Santral retinal arter tıkanıklığı", CH, "AHA 2021 bilimsel bildirgesi",
 ["Ani, ağrısız, tek gözde ciddi görme kaybı; göz dibinde soluk retina ve 'kiraz kırmızısı nokta'.",
  "SRAT bir göz inmesidir: inme gibi yönet; acil nöroloji / inme merkezi.",
  "Klasik yöntemler (göz masajı, ön kamara parasentezi, karbojen) etkisizdir ve önerilmez.",
  "İlk 4,5 saatte IV tromboliz bazı merkezlerde inme protokolüyle uygulanabilir; kanıt gelişmekte [T].",
  "50 yaş üstünde dev hücreli arteriti (temporal arterit) düşün: ESR, CRP; şüphede hemen yüksek doz steroid."],
 [
  B("yaklasim", "Yaklaşım", 3,
    tb(["Adım", "Ayrıntı"],
       ["Zaman", "Belirti başlangıcını kesinleştir"],
       ["Tetkik", "ESR, CRP, trombosit (dev hücreli arterit); EKG, karotis görüntüleme, EKO"],
       ["Tedavi", "İnme merkezi; uygunsa tromboliz; ikincil inme önleme"],
       ["DHA şüphesi", "Metilprednizolon 1 g IV veya prednizolon 1 mg/kg; temporal arter biyopsisi veya USG"],
       refs=["ahacrao", "eulargca"]),
    li("SRAT sonrası ilk haftalarda inme riski yüksektir; tam inme değerlendirmesi yapılmalı.",
       refs=["ahacrao"])),
  enteresan(
    "Retina beyin dokusunun bir uzantısıdır; insan retinasının iskemiye dayanma süresi yaklaşık 90-240 dakika olarak hesaplanır, bu da tedavi penceresinin inmeye benzer olduğunu gösterir."),
  hatirlatma(
    "Ani ağrısız görme kaybı.",
    "Kiraz kırmızısı nokta.",
    "Göz inmesi: inme merkezi.",
    "DHA'yı düşün."),
  sinav(
    "Amarozis fugaks geçici retinal iskemidir ve TİA gibi değerlendirilir.",
    "Siliyoretinal arter varsa santral görme korunabilir."),
  pratik(
    "Ani görme kaybı olan yaşlıda çene kladikasyonu, baş ağrısı ve saçlı deri hassasiyetini sor.",
    "Göz hekimi ve nörolojiye aynı anda haber ver; zaman kaybetme."),
  vakalar(
    vaka("Kurgu vaka", "72 yaşında erkek, 1 saat önce başlayan sağ gözde ani ağrısız görme kaybı; sadece el hareketi görüyor, relatif afferent pupilla defekti var.",
         "Yaklaşım?",
         "SRAT şüphesi: inme kodu, acil nöroloji ve göz, ESR ve CRP (DHA), BT/BTA; uygunsa tromboliz değerlendirmesi.")),
 ],
 [AHA_CRAO, GCA, UTD("Central and branch retinal artery occlusion", "central retinal artery occlusion")])

# ---------------------------------------------------------------- Kimyasal yanık
konu("kimyasal-goz-yanigi", "Kimyasal göz yanığı", CH, "Derlemeler",
 ["Gerçek göz acili: muayene ve görme ölçümünden önce hemen irigasyon başla.",
  "Topikal anestezik damlat, göz kapağını açık tut, en az 1-2 litre SF veya Ringer laktat ile yıka; pH 7-7,5 olana kadar.",
  "Alkali yanıklar (kireç, çamaşır suyu, lavabo açıcı, amonyak) asitlerden daha derin hasar yapar.",
  "Kapak altındaki partikülleri kapağı çevirerek temizle (özellikle kireç).",
  "Limbal iskemi (beyazlama) ve kornea opaklaşması ağır yanık: göz hekimi acil."],
 [
  B("tedavi", "Tedavi", 2,
    tb(["Adım", "Ayrıntı"],
       ["İrigasyon", "pH 7-7,5 olana dek; 5-10 dk sonra pH tekrar ölç (alkali yeniden yükselebilir)"],
       ["Ağrı", "Topikal anestezik, sistemik analjezi, sikloplejik"],
       ["Enfeksiyon", "Topikal antibiyotik"],
       ["Ağır yanık", "Göz: topikal steroid, askorbat, doksisiklin, amniyotik membran"],
       refs=["kimyasalgoz"])),
  enteresan(
    "Alkaliler hücre zarlarındaki yağları sabunlaştırarak dokunun derinine ilerler; asitler ise proteinleri pıhtılaştırarak kendi yollarına bir bariyer oluşturur. Hidroflorik asit bu kuralın istisnasıdır ve derin hasar yapar."),
  hatirlatma(
    "Önce yıka.",
    "pH 7-7,5.",
    "Kapağı çevir.",
    "Alkali daha kötü."),
  sinav(
    "Limbal iskeminin derecesi prognozu belirler (Roper-Hall, Dua sınıflaması).",
    "Hidroflorik asit sistemik hipokalsemi de yapabilir."),
  pratik(
    "İrigasyon için Morgan lensi yoksa SF setinin ucunu göz kenarından akıtacak şekilde tut; hastayı yan yatır.",
    "Kimyasalın şişesini veya güvenlik bilgi formunu getirt."),
  vakalar(
    vaka("Kurgu vaka", "İnşaat işçisinin gözüne kireç sıçramış; ağrı, blefarospazm.",
         "Yaklaşım?",
         "Topikal anestezik ve hemen bol irigasyon (en az 2 L), kapağı çevirip kireç partiküllerini temizle, pH 7-7,5 olana kadar devam; görme ve floresein, limbal iskemi varsa göz acil.")),
 ],
 [KIMYASAL, UTD("Topical chemical burns: Initial assessment and management", "ocular chemical burn")])

# ---------------------------------------------------------------- Globus rüptürü
konu("globus-rupturu", "Globus rüptürü (açık göz yaralanması)", CH, "StatPearls 2023 + derlemeler",
 ["Şüphe: penetran veya künt göz travması, gözyaşı damlası şeklinde pupilla, ön kamara sığ, 360° subkonjonktival kanama, Seidel pozitif (floresein akışı).",
  "Göze bası yapma: tonometri, kapak açma zorlaması ve göz pedi yok; sert koruyucu kalkan (göz siperi) kullan.",
  "Batmış cismi çıkarma; sabitle.",
  "Antiemetik (Valsalva ve kusma içerik çıkışına yol açar), analjezi, tetanoz, IV antibiyotik (ör. florokinolon veya vankomisin + seftazidim).",
  "Kontrastsız orbita BT (ince kesit); metal yabancı cisim şüphesinde MR yapılmaz. Acil göz cerrahisi."],
 [
  B("yaklasim", "Yaklaşım", 2,
    tb(["Yap", "Yapma"],
       ["Sert göz siperi", "Göz pedi veya bası"],
       ["Antiemetik, analjezi", "Tonometre"],
       ["IV antibiyotik, tetanoz", "Topikal damla"],
       ["Baş 30° yukarıda", "Batmış cismi çıkarmak"],
       ["Orbita BT", "MR (metal şüphesi)"],
       refs=["globrev"]),
    li("Ketaminin GİB'i artırabileceği eski bilgisi tartışmalıdır; gerekiyorsa sedasyon kullanılabilir [T].",
       "Süksinilkolin GİB'i hafif artırır; RSI'da roküronyum tercih edilebilir.",
       refs=["globrev"])),
  enteresan(
    "Açık göz yaralanmalarında travmatik endoftalmi riski yaklaşık %5-10'dur ve göz içi yabancı cisim varlığında daha yüksektir; bu yüzden erken sistemik antibiyotik önerilir."),
  hatirlatma(
    "Bası yok.",
    "Sert siper.",
    "Antiemetik + antibiyotik.",
    "BT, MR yok."),
  sinav(
    "Gözyaşı damlası pupilla, iris dokusunun rüptür yerine doğru prolapsusunu gösterir.",
    "Seidel testi: floresein, yaradan akan humor aköz ile seyrelir."),
  pratik(
    "Siper yoksa plastik bir bardağın tabanını keserek kullanabilirsin.",
    "Hastanın ağızdan bir şey almamasını sağla (cerrahi)."),
  vakalar(
    vaka("Kurgu vaka", "Çekiçle metal döverken gözüne bir şey sıçrayan işçi; görme azalmış, pupilla gözyaşı şeklinde.",
         "Yaklaşım?",
         "Açık göz yaralanması + göz içi metal yabancı cisim şüphesi: sert siper, antiemetik, analjezi, tetanoz, IV antibiyotik, orbita BT (MR yok), acil göz cerrahisi.")),
 ],
 [GLOB, UTD("Open globe injuries: Emergency evaluation and initial management", "open globe injury")])

# ---------------------------------------------------------------- Retrobulber hematom
konu("retrobulber-hematom-ve-lateral-kantotomi", "Retrobülber hematom ve lateral kantotomi", CH, "Derlemeler",
 ["Orbita kompartman sendromu: yüz travması (veya cerrahi) sonrası orbita içi kanama optik siniri sıkıştırır; dakikalar-saatler içinde kalıcı körlük.",
  "Bulgular: proptozis, taş gibi sert göz, ağrı, görme kaybı, relatif afferent pupilla defekti, göz hareket kısıtlılığı; GİB > 40 mmHg.",
  "Tanı kliniktir: BT'yi bekleme, hemen lateral kantotomi ve kantoliz.",
  "Hedef 90-120 dakikadan önce dekompresyon.",
  "Sonra: göz hekimi, GİB ölçümü, BT."],
 [
  B("islem", "Lateral kantotomi ve kantoliz", 3,
    tb(["Adım", "Ayrıntı"],
       ["1. Anestezi", "Lateral kantusa adrenalinli lidokain"],
       ["2. Ezme", "Hemostat ile lateral kantusu 1-2 dakika sıkıştır (kanamayı azaltır)"],
       ["3. Kantotomi", "Ezilen hat boyunca orbita kenarına doğru 1-2 cm yatay kesi"],
       ["4. Kantoliz", "Alt kapağı aşağı çek, inferior lateral kantal tendonu hisset ve kes (makas uçları aşağı-arkaya)"],
       ["5. Kontrol", "Alt kapak serbestçe hareket etmeli; GİB, görme ve proptozis tekrar değerlendir; gerekirse üst krus da kesilir"],
       refs=["kantotomi"]),
    li("Endikasyon (klinik): retrobülber hematom bulgusu + görme kaybı veya RAPD veya GİB > 40 mmHg.",
       "Kontrendikasyon: globus rüptürü şüphesi.",
       refs=["kantotomi"])),
  enteresan(
    "Lateral kantotomi acil hekiminin görmeyi kurtarabileceği nadir girişimlerden biridir; birkaç dakikalık işlem kalıcı körlüğü önleyebilir."),
  hatirlatma(
    "Proptozis + sert göz + görme kaybı.",
    "BT bekleme.",
    "Kantotomi + kantoliz.",
    "90-120 dk."),
  sinav(
    "Orbita kompartman sendromunda BT tanı için gerekli değildir.",
    "Kantoliz yapılmadan kantotomi tek başına yetersizdir."),
  pratik(
    "Yüz travmalı her hastada görme keskinliği ve pupilla muayenesini erken yap; entübe hastada proptozis ve göz sertliğine bak.",
    "Kantotomi setini (hemostat, düz makas, lidokain) acilde hazır tut."),
  vakalar(
    vaka("Kurgu vaka", "Yumruk darbesi sonrası sol gözde proptozis, göz taş gibi sert, sadece ışık hissi var, RAPD pozitif.",
         "Yaklaşım?",
         "Retrobülber hematom: hemen lateral kantotomi ve inferior kantoliz; ardından GİB ve görme kontrolü, göz hekimi ve BT.")),
 ],
 [KANTOTOMI, UTD("Lateral canthotomy and cantholysis", "lateral canthotomy")])

# ---------------------------------------------------------------- Korneal abrazyon
konu("korneal-abrazyon-ve-yabanci-cisim", "Korneal abrazyon ve yabancı cisim", CH, "AFP 2013 + Waldman 2014",
 ["Floresein ile mavi ışıkta yeşil boyanan epitel defekti; dikey çizgiler kapak altında yabancı cisim gösterir (kapağı çevir).",
  "Topikal antibiyotik (kontakt lens kullanıcısında psödomonasa etkili florokinolon); göz kapatma (pedi) önerilmez.",
  "Analjezi: oral analjezik, topikal NSAİİ; kısa süreli (24-48 saat) seyreltik topikal anestezik güvenli bulunmuştur ama yaygın uygulama değildir [T].",
  "Kornea yabancı cismi: topikal anestezi sonrası ıslak pamuklu çubuk veya 25-27G iğne ucu ile; metal pas halkası 24 saatte göz hekimiyle.",
  "Yüksek hızlı mekanizma (taşlama, çekiç) göz içi yabancı cisim için BT gerektirir."],
 [
  B("tedavi", "Tedavi", 2,
    tb(["Durum", "Yaklaşım"],
       ["Basit abrazyon", "Topikal antibiyotik (eritromisin pomad veya kloramfenikol), analjezi; çoğu 24-72 saatte iyileşir"],
       ["Kontakt lens", "Florokinolon damla, lens kullanma; 24 saatte kontrol"],
       ["Yabancı cisim", "Çıkar; pas halkası varsa göz kontrolü"],
       ["Büyük defekt, infiltrat, görme azalması", "Göz hekimi"],
       refs=["abrazyon", "tetrakain"])),
  enteresan(
    "Kornea vücudun en yoğun sinir uçlarına sahip dokularından biridir; derinin yaklaşık 300-600 katı sinir ucu içerir. Bu yüzden minicik bir çizik bile şiddetli ağrı yapar."),
  hatirlatma(
    "Floresein.",
    "Kapağı çevir.",
    "Pedi yok.",
    "Lens: florokinolon."),
  sinav(
    "Göz pedi abrazyon iyileşmesini hızlandırmaz.",
    "Siderozis: göz içinde kalan demir yabancı cisim retina toksisitesi yapar."),
  pratik(
    "Topikal anestezik damlası ağrıyı hemen geçirirse sorunun kornea yüzeyinde olduğu anlaşılır (tanısal ipucu).",
    "Taburcu ederken 24-48 saatte iyileşmezse göz kontrolü öner."),
  vakalar(
    vaka("Kurgu vaka", "Taşlama makinesiyle çalışan işçi, sol gözde batma hissi; korneada metal yabancı cisim ve çevresinde pas halkası.",
         "Yaklaşım?",
         "Görme, topikal anestezi, iğne ucu ile çıkarma, antibiyotik; yüksek hızlı mekanizma nedeniyle göz içi yabancı cisim için BT düşün; pas halkası için 24 saatte göz hekimi.")),
 ],
 [ABRAZYON, TETRAKAIN, UTD("Corneal abrasions and corneal foreign bodies: Management", "corneal abrasion")])

# ---------------------------------------------------------------- Ani görme kaybı
konu("ani-gorme-kaybi", "Ani görme kaybı", CH, "AFP derlemeleri + AHA 2021",
 ["Ağrılı mı ağrısız mı, tek mi iki göz mü, geçici mi kalıcı mı? Bu üç soru ayırıcı tanıyı daraltır.",
  "Ağrısız tek taraflı: SRAT, retina ven tıkanıklığı, vitre kanaması, retina dekolmanı, iskemik optik nöropati (DHA).",
  "Ağrılı: akut açı kapanma glokomu, optik nörit (göz hareketiyle ağrı), keratit, üveit, endoftalmi.",
  "İki taraflı veya homonim alan defekti: oksipital inme, hipofiz apopleksisi, PRES, idiyopatik intrakranial hipertansiyon.",
  "Geçici tek taraflı (amarozis fugaks): TİA gibi acil değerlendir."],
 [
  B("tablo", "Ayırıcı tanı", 3,
    tb(["Tanı", "İpucu", "Acil adım"],
       ["SRAT", "Ani, ağrısız, kiraz kırmızısı nokta", "İnme kodu, DHA tetkiki"],
       ["Retina dekolmanı", "Uçuşmalar, ışık çakması, perde", "Aynı gün göz (makula tutulmadan)"],
       ["Vitre kanaması", "Diyabet, ani 'is' veya bulanıklık", "Göz"],
       ["Dev hücreli arterit (AAİON)", "> 50 yaş, baş ağrısı, çene kladikasyonu, yüksek ESR/CRP", "Hemen steroid"],
       ["Optik nörit", "Genç kadın, göz hareketiyle ağrı, RAPD, renk görme kaybı", "Nöroloji, MR"],
       ["Endoftalmi", "Göz cerrahisi veya enjeksiyon sonrası ağrı, hipopiyon", "Göz acil"],
       ["Oksipital inme", "Homonim hemianopsi", "İnme kodu"],
       refs=["gormekaybi", "ahacrao"]),
    li("POCUS ile retina dekolmanı ve vitre kanaması acilde görülebilir (göz kapalıyken lineer prob, bol jel).",
       refs=["gormekaybi"])),
  enteresan(
    "Retina dekolmanında hastalar görme alanına inen bir 'perde' veya 'gölge' tarif eder; makula ayrılmadan yapılan cerrahi merkezi görmeyi korur, bu yüzden saatler önemlidir."),
  hatirlatma(
    "Ağrılı / ağrısız.",
    "Tek / iki göz.",
    "Geçici / kalıcı.",
    "DHA'yı unutma."),
  sinav(
    "RAPD (Marcus Gunn pupillası) optik sinir veya geniş retina hastalığını gösterir.",
    "Amarozis fugaksın en sık nedeni karotis kaynaklı embolidir."),
  pratik(
    "Görme keskinliğini her göz için ayrı ölç ve kaydet; parmak sayma, el hareketi, ışık hissi gibi tanımları kullan.",
    "Göz POCUS'unu yaparken globus rüptürü şüphesi varsa bası yapma."),
  vakalar(
    vaka("Kurgu vaka", "55 yaşında miyop erkek, 2 gündür sağ gözde ışık çakmaları ve uçuşmalar, bugün alt tarafta perde.",
         "Yaklaşım?",
         "Retina dekolmanı şüphesi: POCUS (dalgalı membran), aynı gün göz hekimi; makula tutulmadan cerrahi.")),
 ],
 [GORME, AHA_CRAO, UTD("Approach to the adult with acute persistent visual loss", "sudden vision loss")])

from yazim import *
from kaynakca import UTD
from kaynakca_kbb import *

CH = "kbb-ve-dis"

# ---------------------------------------------------------------- Epistaksis
konu("epistaksis", "Epistaksis", CH, "AAO-HNS 2020 burun kanaması rehberi",
 ["%90 anterior (Kiesselbach pleksusu); posterior kanama daha yaşlı, hipertansif ve antikoagülanlı hastada, daha ağır.",
  "İlk adım: hasta öne eğik oturur, burun yumuşak kısmından 10-15 dakika kesintisiz bası.",
  "Pıhtıları sümkürt, vazokonstriktör (oksimetazolin veya adrenalinli pamuk) + topikal anestezik; kanayan noktayı gör.",
  "Görülen nokta: gümüş nitrat koterizasyonu (tek taraf septum). Durmazsa ön tampon (emilebilir veya şişen tampon).",
  "Posterior kanama veya ön tampona rağmen süren kanama: posterior balon/Foley tamponu, KBB; antikoagülasyonu tek başına kesme kararını hekimle ver."],
 [
  B("adim", "Basamaklı yaklaşım", 3,
    tb(["Basamak", "Uygulama"],
       ["1. Bası", "10-15 dk, öne eğik, burun kanatlarına"],
       ["2. Vazokonstriktör", "Oksimetazolin sprey veya pamuk (adrenalin 1:10.000 + lidokain)"],
       ["3. Kaynağı gör", "Işık, spekulum, aspirasyon"],
       ["4. Koter", "Gümüş nitrat, 5-10 sn, kanama noktasının çevresinden merkeze; iki tarafa aynı anda yapma (septum perforasyonu)"],
       ["5. Ön tampon", "Şişen tampon (SF ile ıslat) veya emilebilir hemostatik malzeme"],
       ["6. Posterior", "Çift balonlu kateter veya Foley; monitör, yatış, KBB"],
       refs=["aaoepi20"]),
    li("Topikal traneksamik asit (500 mg / 5 mL'ye batırılmış pamuk) bazı çalışmalarda yararlı, NoPAC çalışmasında üstün bulunmadı [T].",
       "Tampon sonrası profilaktik sistemik antibiyotik rutin önerilmez.",
       "Tekrarlayan kanamada kanama bozukluğu, HHT (Osler-Weber-Rendu) ve tümörü düşün.",
       refs=["aaoepi20", "nopac"])),
  enteresan(
    "Kiesselbach pleksusu septumun ön kısmında beş arterin birleştiği bölgedir: ön ve arka etmoidal, sfenopalatin, büyük palatin ve üst dudak arterinin septal dalı."),
  hatirlatma(
    "15 dk bası.",
    "Vazokonstriktör + anestezik.",
    "Görülen noktaya koter.",
    "Posterior: balon ve KBB."),
  sinav(
    "Posterior kanamanın kaynağı genellikle sfenopalatin arterdir.",
    "Posterior tamponlu hastada hipoksi ve bradikardi (nazopulmoner refleks) görülebilir."),
  pratik(
    "Hastaya basıyı sen göster; çoğu hasta burun kemiğine bastırır veya her dakika bırakıp bakar.",
    "Hipertansiyonu acil düşürmek kanamayı durdurmaz; ağrı ve kaygıyı tedavi et."),
  vakalar(
    vaka("Kurgu vaka", "75 yaşında, apiksaban kullanan erkek; 1 saattir sağ burundan kanama, 15 dk bası ve oksimetazoline rağmen ağızdan kan geliyor, ön septumda kaynak görülmüyor.",
         "Yaklaşım?",
         "Posterior kanama şüphesi: hemogram, kan grubu, sıvı; posterior balon tamponu, monitör, KBB, yatış; apiksaban için kanama ciddiyetine göre karar (bkz. Antikoagülan ilgili kanama).")),
 ],
 [AAO_EPI, NOPAC, UTD("Approach to the adult with epistaxis", "epistaxis")])

# ---------------------------------------------------------------- Peritonsiller apse
konu("peritonsiller-apse", "Peritonsiller apse", CH, "AFP 2017",
 ["Boğaz ağrısı + 'sıcak patates' sesi + trismus + uvula deviasyonu + tonsil üst kutbunda tek taraflı şişlik.",
  "Ayırıcı tanı peritonsiller selülitten: USG (intraoral veya submandibular) veya BT.",
  "Tedavi: iğne aspirasyonu veya insizyon-drenaj + antibiyotik; ağrı, sıvı ve tek doz steroid (deksametazon 10 mg) yararlı olabilir.",
  "Antibiyotik: amoksisilin-klavulanat veya klindamisin (penisilin alerjisinde) 10-14 gün.",
  "Aspirasyon güvenliği: iğneyi üst kutupta, 1 cm'den derin sokma (karotis medial ve arkada); iğne koruyucusunu keserek derinlik sınırla."],
 [
  B("islem", "İğne aspirasyonu", 3,
    tb(["Adım", "Ayrıntı"],
       ["Hazırlık", "Oturur pozisyon, ışık, aspiratör, topikal anestezik sprey, lidokain-adrenalin infiltrasyonu"],
       ["İğne", "18G iğne, 10 mL enjektör; iğne koruyucusunun ucu 1 cm bırakılarak kesilir"],
       ["Yer", "En çok şişen nokta, genellikle üst kutup (tonsil üst kutbu ile uvula tabanının kesişim noktası)"],
       ["Sonuç", "Pü gelmezse daha aşağıda dene; yine yoksa BT veya KBB"],
       refs=["pta"]),
    li("Ağır trismus, havayolu tehlikesi, sepsis, tekrarlayan apse veya başarısız aspirasyonda KBB (tonsillektomi seçeneği).",
       refs=["pta"])),
  enteresan(
    "Peritonsiller apse baş-boyunun en sık derin enfeksiyonudur ve genellikle ergen ve genç erişkinlerde görülür; sigara içmek önemli bir risk faktörüdür."),
  hatirlatma(
    "Trismus + uvula deviasyonu.",
    "USG ile apseyi doğrula.",
    "Aspirasyon 1 cm'den derin değil.",
    "Antibiyotik 10-14 gün."),
  sinav(
    "Uvula sağlıklı tarafa itilir.",
    "Karotis arter tonsilin yaklaşık 2,5 cm arkasında ve lateralindedir."),
  pratik(
    "İntraoral USG için endokaviter prob kullan; apse boşluğunu ve karotisi görerek aspire et.",
    "Hasta oral alamıyorsa IV sıvı ve IV antibiyotikle başla."),
  vakalar(
    vaka("Kurgu vaka", "20 yaşında, 4 gündür boğaz ağrısı, ağzını 2 cm açabiliyor, uvula sağa itilmiş, sol üst tonsil kutbunda dalgalı şişlik.",
         "Yaklaşım?",
         "Sol peritonsiller apse: analjezi, IV sıvı, intraoral USG eşliğinde iğne aspirasyonu, deksametazon 10 mg, amoksisilin-klavulanat 10-14 gün; başarısızsa KBB.")),
 ],
 [PTA, UTD("Peritonsillar cellulitis and abscess", "peritonsillar abscess")])

# ---------------------------------------------------------------- Derin boyun
konu("derin-boyun-enfeksiyonlari", "Derin boyun enfeksiyonları", CH, "Derlemeler",
 ["Ludwig anjini: submandibular, sublingual ve submental boşlukların iki taraflı selüliti; çoğu diş kaynaklı (2. ve 3. alt azılar).",
  "Retrofaringeal apse: çoğu < 5 yaş; ateş, boyun sertliği, boynu uzatamama (ekstansiyon), salya, stridor.",
  "Havayolu en büyük tehlike: dil ve ağız tabanı yukarı-geri itilir; uyanık fiberoptik entübasyon veya cerrahi havayolu planı (KBB ve anestezi hazır).",
  "Tetkik: kontrastlı boyun BT (havayolu güvenliyse); lateral boyun grafisinde prevertebral yumuşak doku genişlemesi.",
  "IV geniş spektrumlu antibiyotik (ampisilin-sulbaktam veya piperasilin-tazobaktam ± vankomisin), cerrahi drenaj."],
 [
  B("tablo", "Boşluklar", 3,
    tb(["Boşluk", "Kaynak", "İpucu"],
       ["Submandibular (Ludwig)", "Alt azı dişler", "Ağız tabanında tahta sertliği, dil yukarıda, salya"],
       ["Parafaringeal", "Tonsil, diş, parotis", "Trismus, lateral boyun şişliği; karotis ve jugular tutulum"],
       ["Retrofaringeal", "Çocukta lenf nodu, erişkinde travma veya yabancı cisim", "Boyun ekstansiyonunda kısıtlılık"],
       ["Prevertebral / tehlike boşluğu", "", "Mediastene yayılım (mediastinit)"],
       refs=["boyunenf"]),
    li("Lemierre sendromu: orofarenks enfeksiyonu sonrası internal juguler ven septik tromboflebiti (Fusobacterium necrophorum), septik akciğer embolileri.",
       "Lateral grafide C2 önünde prevertebral doku > 7 mm (erişkin) veya C6 önünde > 22 mm anormal.",
       refs=["boyunenf"])),
  enteresan(
    "Ludwig anjini adını 1836'da hastalığı tanımlayan Alman hekim Wilhelm Friedrich von Ludwig'den alır; antibiyotiklerden önce ölüm oranı %50'nin üzerindeydi."),
  hatirlatma(
    "Önce havayolu.",
    "Kontrastlı BT.",
    "Geniş spektrum IV antibiyotik.",
    "Cerrahi drenaj."),
  sinav(
    "Ludwig anjini en sık diş enfeksiyonundan kaynaklanır.",
    "Lemierre: Fusobacterium necrophorum + juguler ven trombozu."),
  pratik(
    "Ağız tabanı şiş ve salya akan hastayı sırtüstü yatırma; oturur pozisyonda tut ve havayolu ekibini çağır.",
    "Sedasyonu ve RSI'yı dikkatle planla; 'yapamazsam ne yaparım' (krikotirotomi) hazır olsun."),
  vakalar(
    vaka("Kurgu vaka", "45 yaşında erkek, 3 gündür alt azı diş ağrısı; şimdi ağız tabanında sert şişlik, dil yukarı itilmiş, salya akıyor, ses boğuk, SpO₂ %95.",
         "Yaklaşım?",
         "Ludwig anjini: oturur pozisyon, O₂, anestezi ve KBB ile acil havayolu planı (uyanık fiberoptik, ön boyun erişimi hazır), IV ampisilin-sulbaktam + gerekirse vankomisin, deksametazon düşünülebilir, BT havayolu güvenliyse, cerrahi.")),
 ],
 [BOYUN, UTD("Deep neck space infections in adults", "Ludwig angina")])

# ---------------------------------------------------------------- Epiglottit
konu("epiglottit", "Epiglottit", CH, "Derlemeler",
 ["Hib aşısıyla çocuklarda nadirleşti; bugün daha çok erişkinlerde (streptokok, S. aureus, Hib).",
  "Bulgular: ani boğaz ağrısı, yutma güçlüğü ve yutkunurken şiddetli ağrı, salya, boğuk ses, tripod pozisyonu; boğaz muayenesi orantısız normal olabilir.",
  "Çocukta: ağzını açtırmaya, boğaza dil basacağı koymaya ve damar yolu açmaya çalışma; ağlatmak tıkanmayı tetikleyebilir. Ebeveyn kucağında tut, ameliyathaneye götür.",
  "Erişkinde: stabilse fiberoptik nazofaringolaringoskopi tanı koyar; lateral boyun grafisinde 'başparmak' işareti.",
  "Tedavi: havayolu güvenliği (gerekirse ameliyathanede, cerrahi havayolu hazır), seftriakson 2 g IV (± vankomisin), deksametazon düşünülebilir."],
 [
  B("havayolu", "Havayolu", 3,
    tb(["Durum", "Yaklaşım"],
       ["Stridor, solunum sıkıntısı, hızlı ilerleme", "Ameliyathane, deneyimli anestezi + KBB, uyanık fiberoptik entübasyon; cerrahi havayolu hazır"],
       ["Stabil erişkin, havayolu sıkıntısı yok", "Yoğun bakımda yakın izlem, IV antibiyotik"],
       ["Ani tıkanma", "Torba-maske çoğu zaman etkili olabilir; başarısızsa krikotirotomi"],
       refs=["epiglot"])),
  enteresan(
    "ABD'nin ilk başkanı George Washington'ın 1799'daki ölümünün, belirtiler ve hızlı seyir göz önüne alındığında akut epiglottite bağlı olduğu düşünülür; o dönem tedavisi kan alma idi."),
  hatirlatma(
    "Salya + yutma ağrısı + boğuk ses.",
    "Çocuğu ağlatma.",
    "Ameliyathanede havayolu.",
    "Seftriakson."),
  sinav(
    "Lateral grafide başparmak işareti.",
    "Hasta hiç yutkunamıyorsa (salya) havayolu tehlikesi yüksektir."),
  pratik(
    "Erişkinde 'boğaz ağrısı ama tonsil normal' tablosunda epiglottiti düşün.",
    "Hastayı tetkik için yalnız gönderme; havayolu malzemesi ve hekim eşlik etsin."),
  vakalar(
    vaka("Kurgu vaka", "42 yaşında erkek, 6 saattir şiddetli boğaz ağrısı, salyasını yutamıyor, sesi boğuk, öne eğik oturuyor; orofarenks normal görünüyor.",
         "Yaklaşım?",
         "Epiglottit şüphesi: oturur pozisyonda tut, O₂, anestezi ve KBB çağır, havayolu stabilse fiberoptik muayene; seftriakson 2 g IV; gerekirse ameliyathanede uyanık entübasyon.")),
 ],
 [EPIGLOT, UTD("Epiglottitis (supraglottitis): Management", "epiglottitis adult")])

# ---------------------------------------------------------------- Anjiyoödem
konu("anjiyoodem-acei-herediter", "Anjiyoödem (ACEi, herediter)", CH, "WAO/EAACI 2021 HAE rehberi",
 ["Bradikinin aracılı anjiyoödemde (ACE inhibitörü, herediter, edinsel C1-inhibitör eksikliği) ürtiker ve kaşıntı yoktur; adrenalin, antihistaminik ve steroid genellikle etkisizdir.",
  "Önce havayolu: dil, ağız tabanı, larenks tutulumu; fiberoptik değerlendirme, gerekirse uyanık fiberoptik entübasyon.",
  "ACE inhibitörü anjiyoödemi: ilacı kalıcı olarak kes; çoğu 24-72 saatte geriler. İkatibant RKÇ'de plaseboya üstün bulunmadı.",
  "Herediter anjiyoödem atağı: C1-inhibitör konsantresi 20 U/kg IV veya ikatibant 30 mg SC; bulunamazsa taze donmuş plazma.",
  "Histamin aracılı anjiyoödem (alerjik, ürtikerli): anafilaksi gibi tedavi et (adrenalin IM)."],
 [
  B("ayrim", "Ayrım", 3,
    tb(["Özellik", "Histaminerjik", "Bradikinin aracılı"],
       ["Ürtiker, kaşıntı", "Var", "Yok"],
       ["Başlangıç", "Dakikalar", "Saatler"],
       ["Süre", "< 24 saat", "2-5 gün"],
       ["Tetikleyici", "Alerjen, NSAİİ", "ACEi, travma, diş tedavisi, östrojen"],
       ["Tedavi", "Adrenalin, antihistaminik, steroid", "C1-INH, ikatibant, TDP; havayolu"],
       refs=["waohae21", "aceianj"]),
    li("ARB, DPP-4 inhibitörleri ve sakubitril-valsartan da bradikinin aracılı anjiyoödem yapabilir.",
       "Herediter anjiyoödemde karın ağrısı atakları (barsak duvarı ödemi) sık; gereksiz laparotomiye yol açabilir.",
       "Tanı: C4 düşük (HAE), C1-INH düzeyi/fonksiyonu.",
       refs=["waohae21"])),
  enteresan(
    "ACE inhibitörü anjiyoödemi tedavinin ilk haftalarında olabileceği gibi yıllar sonra da başlayabilir; Afrika kökenli hastalarda riski birkaç kat yüksektir."),
  hatirlatma(
    "Ürtiker yok = bradikinin.",
    "Havayolu önce.",
    "ACEi'yi kes.",
    "HAE: C1-INH veya ikatibant."),
  sinav(
    "Herediter anjiyoödem otozomal dominant, C1-inhibitör eksikliği veya fonksiyon bozukluğu.",
    "ACE inhibitörleri bradikinin yıkımını azaltır."),
  pratik(
    "Dil şişliğiyle gelen hastanın ilaç listesinde ACE inhibitörünü ara; sık kaçırılır.",
    "Ses değişikliği, stridor ve salya varsa erken entübasyon kararı ver."),
  vakalar(
    vaka("Kurgu vaka", "62 yaşında, 3 yıldır ramipril kullanan kadın; uyanınca dil ve alt dudakta belirgin şişlik, kaşıntı ve ürtiker yok, ses normal.",
         "Yaklaşım?",
         "ACE inhibitörü anjiyoödemi: ramipril kalıcı olarak kesilir, fiberoptik larenks değerlendirmesi, havayolu ekibi hazır, monitörde izlem; adrenalin ve antihistaminik etkisi sınırlı; ilerlerse uyanık fiberoptik entübasyon.")),
 ],
 [WAO_HAE, ACEI_ANJ, UTD("ACE inhibitor-induced angioedema", "hereditary angioedema acute treatment")])

from yazim import *
from kaynakca import UTD
from kaynakca_cevre import *
from kaynakca_enf import KUDUZ, TETANOZ

CH = "cevresel-aciller"

# ---------------------------------------------------------------- Elektrik ve yıldırım
konu("elektrik-ve-yildirim-yaralanmasi", "Elektrik ve yıldırım yaralanması", CH, "WMS 2023 yıldırım rehberi + derlemeler",
 ["Yüksek voltaj (> 1000 V) derin doku hasarı yapar; deri yanığı küçük görünse de kas nekrozu, rabdomiyoliz ve kompartman sendromu olabilir.",
  "Düşük voltaj (ev elektriği): belirtisiz hastada EKG normalse ve bilinç kaybı yoksa taburculuk güvenlidir.",
  "Alternatif akım tetani yapar ('yapışıp kalma'); doğru akım ve yıldırım genellikle hastayı fırlatır (travma).",
  "Yıldırımda asistoli ve solunum arresti sık; 'ters triyaj': yanıtsız ve nefes almayanları önce canlandır.",
  "Ağır yanıkta Parkland formülü elektrik yanığında sıvı ihtiyacını hafife alır; idrar çıkışına göre ayarla."],
 [
  B("degerlendirme", "Değerlendirme", 3,
    tb(["Bulgu veya durum", "Yaklaşım"],
       ["Düşük voltaj, belirtisiz, EKG normal", "Taburcu"],
       ["Bilinç kaybı, anormal EKG, yüksek voltaj, gebelik, ıslak deri ile temas, göğüsten geçen akım", "Monitör, EKG; troponin ve CK; 24 saate kadar izlem [T]"],
       ["Koyu idrar, CK yüksek", "Rabdomiyoliz: SF, idrar çıkışı 1-1,5 mL/kg/saat"],
       ["Gergin ekstremite, ağrı", "Kompartman basıncı, fasiyotomi için cerrahi"],
       ["Yıldırım", "Kulak zarı perforasyonu, keraunoparalizi (geçici paralizi), Lichtenberg figürleri"],
       refs=["elekrev", "wmslight23"]),
    li("Gebe kadında elektrik çarpması sonrası düşük voltajda da fetal izlem önerilir (obstetri).",
       "Ağız köşesi yanığı (çocukta kablo ısırma): labiyal arter kanaması 1-2 hafta sonra olabilir.",
       "Katarakt aylar sonra gelişebilir.",
       refs=["elekrev"])),
  enteresan(
    "Yıldırım çarpmasının ölüm oranı yaklaşık %10'dur; çarpılan çoğu kişi yaşar. Lichtenberg figürleri ise bir yanık değil, deride eğreltiotu yaprağına benzeyen ve saatler içinde kaybolan geçici bir izdir."),
  hatirlatma(
    "Küçük yanık, büyük hasar.",
    "EKG her hastaya.",
    "Rabdomiyoliz ve kompartman.",
    "Yıldırım: ters triyaj."),
  sinav(
    "Alternatif akım doğru akımdan daha tehlikelidir (tetani, VF).",
    "Yıldırımda en sık ölüm nedeni kardiyak arresttir (asistoli).",
    "Keraunoparalizi saatler içinde düzelir."),
  pratik(
    "Elektrik çarpan işçide giriş ve çıkış yanığını ara; aradaki hat derin hasarın yolunu gösterir.",
    "Önce kaynağın kesildiğinden emin ol; kurtarıcı yaralanmasın."),
  vakalar(
    vaka("Kurgu vaka", "Trafo bakımında 10 kV'luk hatta temas eden işçi; sağ elde ve sol ayakta küçük yanıklar, EKG'de sinüs taşikardisi, idrar koyu.",
         "Yaklaşım?",
         "Yüksek voltaj: monitör, CK ve miyoglobin, SF ile idrar çıkışı hedefi, kompartman takibi, yanık merkezi ve cerrahi konsültasyon.")),
 ],
 [ELEKTRIK, WMS_YILDIRIM, UTD("Electrical injuries and lightning strikes: Evaluation and management", "electrical injury")])

# ---------------------------------------------------------------- Dalgıç hastalığı
konu("dalgic-hastaligi", "Dalgıç hastalığı (dekompresyon hastalığı)", CH, "Vann 2011 (Lancet) + UHMS",
 ["Dekompresyon hastalığı (DCS): hızlı çıkışta dokuda çözünen azotun kabarcık oluşturması. Belirtiler çoğunlukla dalıştan sonraki ilk 6 saatte.",
  "Tip I: eklem ağrısı ('bends'), deri ve lenfatik bulgular. Tip II: nörolojik (spinal kord, beyin), solunum ('chokes'), iç kulak.",
  "Arteriyel gaz embolisi (AGE): akciğer barotravması; çıkıştan dakikalar sonra ani nörolojik bulgu, inme benzeri.",
  "Tedavi: %100 oksijen (rezervuarlı maske), sıvı, hiperbarik oksijen (HBO) merkezine hızlı sevk.",
  "Uçakla nakil yapılacaksa düşük irtifa veya basınçlı kabin; Türkiye'de hiperbarik merkezlere danış."],
 [
  B("tablo", "Dalış yaralanmaları", 3,
    tb(["Durum", "Zaman", "Bulgular", "Tedavi"],
       ["DCS tip I", "Saatler", "Eklem ağrısı, kaşıntı, cutis marmorata", "O₂, HBO"],
       ["DCS tip II", "Saatler", "Parestezi, paraparezi, idrar retansiyonu, vertigo, dispne", "O₂, sıvı, acil HBO"],
       ["AGE", "Dakikalar (< 10 dk)", "Bilinç kaybı, hemiparezi, nöbet", "O₂, yatay pozisyon, acil HBO"],
       ["Pnömotoraks, mediastinal amfizem", "Çıkışta", "Göğüs ağrısı, krepitasyon", "Göğüs tüpü (HBO öncesi pnömotoraks tedavisi şart)"],
       ["Orta kulak barotravması", "İnişte", "Kulak ağrısı, işitme kaybı", "Dekonjestan, analjezi"],
       refs=["dcslancet", "uhms"]),
    li("Bulgular düzelse bile HBO önerilir (geç kötüleşme).",
       "Trendelenburg pozisyonu artık önerilmez.",
       "Dalıştan sonraki 24 saat içinde uçuş DCS riskini artırır.",
       refs=["dcslancet"])),
  enteresan(
    "Dekompresyon hastalığı ilk kez 19. yüzyılda köprü temelleri için kullanılan basınçlı kesonlarda çalışan işçilerde tanımlandı; Brooklyn Köprüsü'nün yapımında 'keson hastalığı' yüzünden işçiler ve baş mühendis Washington Roebling etkilendi."),
  hatirlatma(
    "%100 oksijen.",
    "HBO merkezine sevk.",
    "AGE: dakikalar içinde.",
    "Pnömotoraksı HBO öncesi tedavi et."),
  sinav(
    "'Bends' eklem ağrısıdır; en sık omuz ve dirsek.",
    "Patent foramen ovale AGE ve nörolojik DCS riskini artırır.",
    "Boyle yasası barotravmayı, Henry yasası DCS'yi açıklar."),
  pratik(
    "Dalgıcın dalış bilgisayarındaki derinlik, süre ve çıkış hızını kaydet; HBO merkezi isteyecektir.",
    "Belirsiz bel ağrısı ve idrar yapamayan dalgıçta spinal DCS'yi düşün."),
  vakalar(
    vaka("Kurgu vaka", "30 m'den hızlı çıkış yapan dalgıç, 2 saat sonra bacaklarda uyuşma ve idrar yapamama.",
         "Yaklaşım?",
         "Spinal (tip II) DCS: %100 O₂, IV sıvı, mesane kateteri, akciğer grafisi (pnömotoraks?), acil hiperbarik merkezine sevk.")),
 ],
 [DCS_LANCET, UHMS, UTD("Complications of SCUBA diving", "decompression sickness")])

# ---------------------------------------------------------------- Yüksek irtifa
konu("yuksek-irtifa-hastaligi", "Yüksek irtifa hastalığı", CH, "WMS 2024 irtifa rehberi + Lake Louise 2018",
 ["2500 m üstüne hızlı çıkışta görülür; akut dağ hastalığı (AMS), yüksek irtifa beyin ödemi (HACE), yüksek irtifa akciğer ödemi (HAPE).",
  "Tüm tiplerde temel tedavi inmektir (300-1000 m); ek olarak oksijen.",
  "AMS önleme: kademeli çıkış (3000 m üstünde günde en çok 500 m uyku yüksekliği artışı); yüksek risklide asetazolamid 125 mg günde 2 kez.",
  "HACE: deksametazon 8 mg, sonra 4 mg 6 saatte bir + iniş. HAPE: iniş, oksijen; nifedipin uzatılmış salımlı 30 mg 12 saatte bir.",
  "Taşınabilir hiperbarik torba (Gamow) inemiyorsa geçici çözümdür."],
 [
  B("skor", "Lake Louise AMS skoru", 3,
    formul("lls", "Lake Louise AMS skoru (2018)",
           [gir("ba", "Baş ağrısı (0 yok, 1 hafif, 2 orta, 3 şiddetli)", "", 2, 0, 3, 1),
            gir("gis", "Bulantı, kusma, iştahsızlık (0-3)", "", 1, 0, 3, 1),
            gir("yor", "Yorgunluk, halsizlik (0-3)", "", 1, 0, 3, 1),
            gir("bas", "Baş dönmesi (0-3)", "", 0, 0, 3, 1),
            gir("fon", "Klinik fonksiyon etkisi (0 yok, 1 belirti var ama etkilenmiyor, 2 aktiviteyi azaltıyor, 3 yatıyor)", "", 1, 0, 3, 1)],
           [cik("Semptom skoru (ilk 4)", "ba + gis + yor + bas", "puan", 0),
            cik("AMS (1 = var, 0 = yok)", "ba >= 1 ? (ba + gis + yor + bas >= 3 ? 1 : 0) : 0", "", 0)],
           note="Son 6 saatte çıkış + baş ağrısı + ilk dört maddenin toplamı ≥ 3: AMS. 3-5 hafif, 6-9 orta, 10-12 ağır. Klinik fonksiyon maddesi toplamda kullanılmaz, ayrı bildirilir."),
    tb(["Durum", "Bulgular", "Tedavi"],
       ["AMS", "Baş ağrısı, bulantı, yorgunluk, uykusuzluk", "Dinlen, yükselme; parasetamol/ibuprofen; orta-ağırda asetazolamid 250 mg 2×1, iniş"],
       ["HACE", "Ataksi, konfüzyon, bilinç bozukluğu", "Acil iniş, O₂, deksametazon 8 mg + 4 mg 6 saatte bir"],
       ["HAPE", "Eforla dispne, öksürük, siyanoz, raller; efor kapasitesi düşer", "Acil iniş, O₂ (SpO₂ > %90), nifedipin; ısın ve dinlen"],
       refs=["wmsalt24", "lls18"])),
  enteresan(
    "HAPE'de akciğer ödemi kalp yetmezliğine değil, düzensiz hipoksik pulmoner vazokonstriksiyona ve kapiller 'stres yetmezliğine' bağlıdır; bu yüzden diüretik değil iniş ve pulmoner vazodilatör işe yarar."),
  hatirlatma(
    "İn, in, in.",
    "Asetazolamid önleme.",
    "HACE: deksametazon.",
    "HAPE: nifedipin + O₂."),
  sinav(
    "HACE'nin en erken bulgusu genellikle ataksidir (tandem yürüyüş).",
    "HAPE en sık ikinci gece görülür.",
    "Asetazolamid karbonik anhidraz inhibitörüdür; sülfonamid alerjisi çapraz reaksiyonu nadirdir."),
  pratik(
    "Türkiye'de Ağrı Dağı, Erciyes ve Palandöken gibi yüksek irtifalarda dağcılık yapanlarda uygulanır; dağcıya hızlı çıkış programını sor.",
    "Uçakla yüksek irtifaya varan turistte ilk 1-2 gün yavaş aktivite öner."),
  vakalar(
    vaka("Kurgu vaka", "4200 m'de 2. gece, dağcı eforla nefes darlığı ve köpüklü balgam; SpO₂ %68, bilinç açık, yürüyüş düzgün.",
         "Tanı ve tedavi?",
         "HAPE: hemen iniş (en az 500-1000 m), O₂ ile SpO₂ > %90, inemiyorsa hiperbarik torba, nifedipin uzatılmış salımlı 30 mg 12 saatte bir.")),
 ],
 [WMS_IRTIFA, LAKE_LOUISE, UTD("High altitude illness: Physiology, risk factors, and general prevention", "high altitude illness")])

# ---------------------------------------------------------------- Hayvan ısırıkları
konu("hayvan-isiriklari", "Hayvan ısırıkları", CH, "IDSA 2014 + Sağlık Bakanlığı kuduz rehberi 2019",
 ["Önce bol su ve sabunla en az 15 dakika yıka; bu kuduz ve enfeksiyon riskini en çok azaltan adımdır.",
  "Kuduz riskini her ısırıkta değerlendir (bkz. Enfeksiyon bölümündeki kuduz konusu); tetanoz profilaksisini kontrol et.",
  "Profilaktik antibiyotik (amoksisilin-klavulanat 3-5 gün): kedi ısırığı, el-yüz-genital bölge, derin delici yara, ödem/ezilme, bağışıklığı baskılanmış veya asplenik hasta.",
  "El ve yüz dışındaki yüksek riskli yaraları genellikle açık bırak; yüz yaraları kozmetik nedenle primer kapatılabilir.",
  "İnsan ısırığı ve 'yumruk ısırığı' (dövüş ısırığı) eklem ve tendon enfeksiyonu açısından tehlikeli; el cerrahisi."],
 [
  B("antibiyotik", "Antibiyotik ve patojenler", 3,
    tb(["Hayvan", "Önemli patojen", "Enfeksiyon riski", "Seçim"],
       ["Köpek", "Pasteurella, Capnocytophaga (asplenide sepsis), S. aureus, anaeroblar", "%5-25", "Amoksisilin-klavulanat"],
       ["Kedi", "Pasteurella multocida (saatler içinde hızlı selülit)", "%30-50'ye kadar", "Amoksisilin-klavulanat"],
       ["İnsan", "Eikenella corrodens, streptokok, S. aureus, anaeroblar", "Yüksek (özellikle el)", "Amoksisilin-klavulanat"],
       ["Penisilin alerjisi", "", "", "Doksisiklin veya TMP-SMX + metronidazol/klindamisin; moksifloksasin"],
       refs=["idsassti14", "isirikcoch"]),
    li("Amoksisilin-klavulanat 875/125 mg günde 2 kez; profilakside 3-5 gün, tedavide 5-14 gün.",
       "Ağır enfeksiyonda IV ampisilin-sulbaktam.",
       "Yumruk ısırığında el yumrukken muayene et (tendon hasarı), grafide kırık ve yabancı cisim (diş).",
       "Kemirgen (fare, sıçan) ısırığında kuduz riski çok düşüktür; sıçan ısırığı ateşi nadir.",
       refs=["idsassti14"])),
  enteresan(
    "Kedi dişleri ince ve sivri olduğundan derin, küçük delikler açar; yüzey kapanır ve bakteriler kapalı derin bir boşlukta kalır. Bu yüzden kedi ısırıkları köpek ısırıklarından çok daha sık enfekte olur."),
  hatirlatma(
    "Bol su ve sabun.",
    "Kuduz ve tetanoz.",
    "Kedi, el, derin: antibiyotik.",
    "Yumruk ısırığı: el cerrahisi."),
  sinav(
    "Kedi ısırığından 24 saat içinde hızlı gelişen selülit: Pasteurella multocida.",
    "Asplenik hastada köpek ısırığı sonrası sepsis: Capnocytophaga canimorsus.",
    "İnsan ısırığında Eikenella corrodens."),
  pratik(
    "Isıran köpeğin sahipli olup olmadığını ve 10 günlük gözlem imkânını kaydet; kuduz kararını etkiler.",
    "Isırık yarasını kapatmadan önce derinliğini ve tendon hareketini kontrol et."),
  vakalar(
    vaka("Kurgu vaka", "Ev kedisi tarafından el sırtından ısırılan 45 yaşında kadın; 1 cm derin iki delik, ödem yok, olay 2 saat önce.",
         "Yaklaşım?",
         "Bol yıkama, yarayı kapatma; amoksisilin-klavulanat 3-5 gün profilaksi; tetanoz durumu; kuduz risk değerlendirmesi (sahipli, aşılı, gözlenebilir kedi).")),
 ],
 [IDSA_SSTI, ISIRIK_COCH, KUDUZ, TETANOZ, UTD("Animal bites (dogs, cats, and other mammals): Evaluation and management", "animal bites")])

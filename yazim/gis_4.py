from yazim import *
from kaynakca import UTD
from kaynakca_gis import *

CH = "gastrointestinal"

# ---------------------------------------------------------------- Gastroenterit
konu("gastroenterit", "Gastroenterit", CH, "ESPGHAN 2014 + IDSA 2017",
 ["Çoğu viral ve kendi kendini sınırlar; temel tedavi oral rehidrasyon.",
  "Dehidratasyonu klinik olarak değerlendir (çocukta Klinik Dehidratasyon Skalası).",
  "Hafif-orta dehidratasyonda oral rehidrasyon tuzu (ORS); kusan çocukta ondansetron sonrası küçük yudumlarla.",
  "Antibiyotik çoğu hastada gereksiz; kanlı ishal + ateş, sepsis, bağışıklık baskılanması, kolera, şigella veya ağır turist ishalinde.",
  "Kanlı ishalde antimotilite ilaç (loperamid) verme; STEC şüphesinde antibiyotik HÜS riskini artırabilir."],
 [
  B("dehidratasyon", "Dehidratasyon değerlendirme (çocuk)", 3,
    formul("cds", "Klinik Dehidratasyon Skalası",
           [gir("g", "Genel görünüm (0 normal, 1 susamış-huzursuz veya letarjik ama irritabl, 2 uykulu-gevşek-soğuk-terli)", "", 0, 0, 2, 1),
            gir("go", "Gözler (0 normal, 1 hafif çökük, 2 çok çökük)", "", 1, 0, 2, 1),
            gir("m", "Mukoza (0 nemli, 1 yapışkan, 2 kuru)", "", 1, 0, 2, 1),
            gir("t", "Gözyaşı (0 var, 1 azalmış, 2 yok)", "", 0, 0, 2, 1)],
           [cik("Toplam (0: yok, 1-4: hafif-orta, 5-8: orta-ağır)", "g + go + m + t", "puan", 0)],
           note="Kapiller dolum süresi > 2 sn, anormal turgor ve anormal solunum en güvenilir tek bulgulardır."),
    tb(["Dehidratasyon", "Tedavi"],
       ["Yok", "Normal beslenme, her ishalde ORS (< 2 yaş 50-100 mL, > 2 yaş 100-200 mL)"],
       ["Hafif-orta", "ORS 50-100 mL/kg, 3-4 saatte; kusmada 5 mL'lik yudumlar, ondansetron"],
       ["Ağır veya oral başarısız", "IV izotonik sıvı 20 mL/kg bolus, sonra hızlı rehidrasyon; nazogastrik ORS alternatif"],
       refs=["espghan14"])),
  B("tedavi", "Tedavi ve antibiyotik", 2,
    li("Ondansetron (6 ay üstü) kusmayı azaltır ve IV sıvı ihtiyacını azaltır.",
       "Laktozsuz diyet rutin değil; beslenmeye erken dön.",
       "Erişkinde ateşsiz sulu ishalde loperamid kullanılabilir.",
       "Antibiyotik gerekiyorsa erişkinde azitromisin 1 g tek doz veya 500 mg/gün 3 gün (kinolon direnci yüksek); çocukta azitromisin 10 mg/kg/gün 3 gün.",
       "Son kullanılan antibiyotik veya hastane yatışı + ishal: C. difficile (oral vankomisin veya fidaksomisin).",
       "Dışkı kültürü: kanlı ishal, ateş, ağır hastalık, salgın, bağışıklık baskılanması, > 7 gün süren ishal.",
       refs=["espghan14", "idsadia17"])),
  enteresan(
    "Dünya Sağlık Örgütü'nün oral rehidrasyon tuzu 20. yüzyılın en önemli tıbbi gelişmelerinden biri sayılır; sodyum ve glukozun bağırsakta birlikte emilmesi (SGLT1) ilkesine dayanır."),
  hatirlatma(
    "ORS her zaman ilk seçenek.",
    "Kusan çocuğa ondansetron.",
    "Kanlı ishalde loperamid yok.",
    "Antibiyotik seçilmiş hastaya."),
  sinav(
    "HÜS: mikroanjiyopatik hemolitik anemi, trombositopeni, AKI; çoğunlukla STEC (O157:H7) sonrası.",
    "Rotavirüs çocukta en sık ağır gastroenterit nedeni (aşıyla azaldı).",
    "Bacillus cereus toksini: kızarmış pilav, 1-6 saatte kusma."),
  pratik(
    "Gastroenteritli çocuğu taburcu ederken ORS'nin nasıl hazırlanacağını ve hangi belirtilerde (idrar azalması, uykuya meyil, kanlı ishal) geri geleceklerini göster.",
    "Kusması olan her çocuğu gastroenterit sayma: invajinasyon, DKA, menenjit, idrar yolu enfeksiyonu, kafa içi basınç artışını düşün."),
  vakalar(
    vaka("Kurgu vaka", "2 yaşında, 12 kg, 2 gündür ishal ve kusma. Gözler hafif çökük, mukoza yapışkan, gözyaşı azalmış, genel durum huzursuz.",
         "Yaklaşım?",
         "CDS 4: hafif-orta dehidratasyon. Ondansetron 2 mg, 4 saatte 600-1200 mL ORS küçük yudumlarla; başarısızsa nazogastrik ORS veya IV sıvı.")),
 ],
 [ESPGHAN, IDSA_DIA, UTD("Approach to the child with acute diarrhea in resource-rich countries", "acute diarrhea child")])

# ---------------------------------------------------------------- Yabancı cisim yutma
konu("yabanci-cisim-yutma", "Yabancı cisim yutma", CH, "ESGE 2016 + Ulusal Zehir Merkezi (ABD) düğme pil kılavuzu",
 ["Özofagusta düğme pil: acil endoskopi (ideal 2 saat içinde); birkaç saatte ağır yanık ve fistül yapar.",
  "Düğme pil yutulduysa ve 12 saatten kısa süre geçtiyse, 1 yaş üstü çocukta endoskopiye kadar 10 dakikada bir 10 mL bal (en çok 6 doz).",
  "Birden fazla mıknatıs (veya mıknatıs + metal): bağırsak duvarını sıkıştırıp perforasyon yapar; acil gastroenteroloji veya cerrahi.",
  "Özofagusta keskin cisim ve tam tıkanıklık yapan gıda: acil endoskopi; diğer özofagus cisimleri 24 saat içinde.",
  "Glukagon gıda tıkanıklığında etkisizdir ve önerilmez."],
 [
  B("yonetim", "Cisme göre yaklaşım", 4,
    tb(["Cisim", "Yer", "Yaklaşım"],
       ["Düğme pil", "Özofagus", "Acil endoskopi (< 2 saat); öncesinde bal (≥ 1 yaş, < 12 saat) [T]"],
       ["Düğme pil", "Mide ve ötesi", "Belirtisizse çoğu geçer; < 5 yaş ve ≥ 20 mm pilde endoskopi düşünülebilir [T]; grafiyle takip"],
       ["Birden fazla mıknatıs", "Herhangi", "Acil çıkarım veya yakın izlem (gastroenteroloji, cerrahi)"],
       ["Keskin cisim (iğne, kemik)", "Özofagus", "Acil endoskopi"],
       ["Keskin cisim", "Mide", "Ulaşılabiliyorsa endoskopik çıkarım"],
       ["Gıda tıkanıklığı", "Özofagus", "Tam tıkanıklık (salyasını yutamıyor): acil (< 6 saat); kısmi: 24 saat içinde endoskopi; eozinofilik özofajit araştırması"],
       ["Madeni para", "Özofagus", "24 saat içinde endoskopi (belirtili ise acil)"],
       ["Uzun cisim (> 6 cm), büyük cisim (> 2,5 cm)", "Mide", "Endoskopik çıkarım"],
       ["Paket (body packer)", "Bağırsak", "Endoskopiyle çıkarma yok (yırtılma); toksisite veya tıkanıklıkta cerrahi"],
       refs=["esgefb16", "ncpcbb"]),
    li("Görüntüleme: boyundan anüse kadar direkt grafi (ön-arka ve yan); düğme pilde 'çift halka' (halo) işareti ve yan grafide basamak.",
       "Radyolüsen cisimde (balık kemiği, plastik) ve komplikasyon şüphesinde BT.",
       "Salya akıtma, yutamama, göğüs ağrısı, stridor: özofagus tıkanıklığı veya hasar.",
       refs=["esgefb16"])),
  enteresan(
    "Düğme pil özofagus mukozasıyla temas edince hidroksit iyonu üreterek alkali yanık yapar; doku hasarı 2 saat içinde başlar. Bal pilin yüzeyini kaplayarak bu reaksiyonu yavaşlatır."),
  hatirlatma(
    "Özofagusta pil = 2 saat.",
    "Bal: ≥ 1 yaş, < 12 saat, 10 mL x 6.",
    "Çoklu mıknatıs tehlikeli.",
    "Glukagon yok."),
  sinav(
    "Çocukta özofagusta en sık takılma yeri krikofaringeus (üst sfinkter) seviyesidir.",
    "Erişkinde gıda tıkanıklığı altta yatan eozinofilik özofajit veya darlığı düşündürür.",
    "Düğme pil ve madeni parayı grafide ayır: pilde çift kontur."),
  pratik(
    "Bilinmeyen yutma ve salya akıtan küçük çocukta pil yutmayı düşün ve grafiyi hemen çek.",
    "Bal yalnız 1 yaşından büyük çocuklara verilir (botulizm riski)."),
  vakalar(
    vaka("Kurgu vaka", "3 yaşında çocuk, 1 saat önce kumanda pili yuttuğu düşünülüyor, salya akıtıyor. Grafide üst özofagusta çift halkalı yuvarlak opasite.",
         "Yaklaşım?",
         "Özofagusta düğme pil: 10 dakikada bir 10 mL bal (endoskopi hazırlanırken, en çok 6 doz), acil endoskopi (2 saat içinde); çıkarım sonrası özofagus hasarı için izlem.")),
 ],
 [ESGE_FB, NCPC_BB, UTD("Foreign bodies of the esophagus and gastrointestinal tract in children", "ingested foreign body children")])

# ---------------------------------------------------------------- Anorektal aciller
konu("anorektal-aciller", "Anorektal aciller", CH, "ASCRS hemoroid (2018) ve anorektal apse (2022) kılavuzları",
 ["Trombozlu dış hemoroid: ilk 72 saatte eksizyon en hızlı rahatlamayı sağlar; daha geçse konservatif.",
  "Anal fissür: arka orta hatta, defekasyonla şiddetli ağrı; oturma banyosu, lif, topikal nitrat veya diltiazem.",
  "Perianal apse: insizyon ve drenaj; antibiyotik yalnız selülit, sistemik bulgu, diyabet veya immünsüpresyonda.",
  "Fournier gangreni: perine ağrısı muayeneyle orantısız, krepitasyon; geniş spektrumlu antibiyotik ve acil cerrahi debridman.",
  "Rektal kanamada hemoroid tanısından önce yaşlı ve anemik hastada malignite dışla."],
 [
  B("tablo", "Durumlar ve tedavi", 4,
    tb(["Durum", "İpucu", "Tedavi"],
       ["Trombozlu dış hemoroid", "Ani ağrılı mavi-mor şişlik", "< 72 saat: lokal anestezi ile eliptik eksizyon; > 72 saat: oturma banyosu, analjezi, lif"],
       ["İç hemoroid prolapsusu/kanama", "Ağrısız parlak kırmızı kanama", "Lif, sıvı; inkarsere ise redüksiyon ve cerrahi"],
       ["Anal fissür", "Defekasyonda yırtılma ağrısı, arka orta hat", "Oturma banyosu, lif, topikal gliseril trinitrat %0,2-0,4 veya diltiazem %2; kronikte botulinum veya sfinkterotomi"],
       ["Perianal apse", "Fluktuan, hassas şişlik", "İnsizyon ve drenaj (acilde yüzeyel); derin veya iskiorektal apse cerrahi"],
       ["Pilonidal apse", "Sakrokoksigeal bölgede", "Orta hattın dışından insizyon ve drenaj"],
       ["Rektal prolapsus", "Konsantrik halka şeklinde mukoza", "Redüksiyon (şeker ödemi azaltır); strangülasyonda cerrahi"],
       ["Rektal yabancı cisim", "Öykü bazen eksik", "Grafi; perforasyon yoksa sedasyonla çıkarım; sonrası sigmoidoskopi"],
       ["Fournier gangreni", "Diyabet, ağrı, krepitasyon, sistemik toksisite", "Piperasilin-tazobaktam veya meropenem + vankomisin + klindamisin; acil debridman"],
       refs=["ascrshem18", "ascrsabs22"]),
    li("Lateral yerleşimli veya çok sayıda fissür: Crohn, HIV, TB, sifiliz, malignite düşün.",
       "Drenaj sonrası tampon rutin gerekmez; oturma banyosu ve analjezi.",
       refs=["ascrsabs22"])),
  enteresan(
    "Anal fissürün iyileşmemesinin nedeni iç sfinkter spazmının arka orta hattaki zaten zayıf kan akımını daha da azaltmasıdır; topikal nitrat ve diltiazem sfinkteri gevşetip kanlanmayı artırarak etki eder."),
  hatirlatma(
    "Trombozlu hemoroid < 72 saat: eksizyon.",
    "Fissür arka orta hat.",
    "Apse: drenaj, antibiyotik seçilmiş hastaya.",
    "Fournier: acil debridman."),
  sinav(
    "Fournier gangreni polimikrobiyal nekrotizan fasiittir; diyabet en önemli risk faktörüdür.",
    "Goodsall kuralı perianal fistül trasesini tahmin eder.",
    "İç hemoroid ağrısız kanar, dış hemoroid trombozu ağrılıdır."),
  pratik(
    "Perianal apseli diyabetik hastada ateş ve yayılan selülitte Fournier'i ekarte etmek için BT çek.",
    "Trombozlu hemoroidi yalnız insizyonla boşaltma; tekrar trombozu önlemek için eliptik eksizyon yap."),
  vakalar(
    vaka("Kurgu vaka", "38 yaşında, 36 saattir anal bölgede ani başlayan şiddetli ağrı ve mavimsi sert şişlik.",
         "Tedavi?",
         "Trombozlu dış hemoroid (< 72 saat): lokal anestezi altında eliptik eksizyon, oturma banyosu, lif, analjezi.")),
 ],
 [ASCRS_HEM, ASCRS_ABS, UTD("Approach to the adult with anorectal pain", "anorectal pain adult")])

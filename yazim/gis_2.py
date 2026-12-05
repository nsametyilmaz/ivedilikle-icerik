from yazim import *
from kaynakca import UTD
from kaynakca_gis import *

CH = "gastrointestinal"

# ---------------------------------------------------------------- Apandisit
konu("apandisit", "Apandisit", CH, "WSES Kudüs kılavuzu 2020",
 ["Klasik öykü: göbek çevresinden sağ alt kadrana göç eden ağrı, iştahsızlık, bulantı, hafif ateş.",
  "Skorlar (Alvarado, AIR, Erişkin Apandisit Skoru) düşük riskli hastayı ayırmada ve görüntüleme kararında yardımcıdır.",
  "Görüntüleme: çocuk, gebe ve genç kadında önce ultrason; erişkinde düşük doz BT; gebede ultrason tanısızsa MR.",
  "Komplike olmayan apandisitte antibiyotikle tedavi seçilmiş hastada seçenek; apendikolit varsa başarısızlık ve komplikasyon riski artar.",
  "Perforasyon riski semptom süresiyle artar; analjeziyi geciktirme."],
 [
  B("tani", "Tanı", 4,
    skor("alv", "Alvarado skoru",
         [("Sağ alt kadrana göç eden ağrı", 1), ("İştahsızlık", 1), ("Bulantı veya kusma", 1), ("Sağ alt kadranda hassasiyet", 2),
          ("Rebound hassasiyeti", 1), ("Ateş ≥ 37,3 °C", 1), ("Lökositoz > 10.000", 2), ("Sola kayma (nötrofil > %75)", 1)],
         [(0, 4, "Düşük olasılık", "low", "Başka tanılar düşün; tekrar değerlendirme"),
          (5, 6, "Belirsiz", "mid", "Görüntüleme"),
          (7, 10, "Yüksek olasılık", "high", "Cerrahi konsültasyon; görüntüleme kurum pratiğine göre")],
         note="Alvarado kadınlarda ve çocuklarda daha az isabetlidir; AIR skoru CRP'yi de içerir."),
    li("Ultrason: kompresyonla basılmayan, > 6 mm çaplı apendiks, periapendiküler yağ inflamasyonu, apendikolit.",
       "BT: erişkinde duyarlılık ve özgüllük > %95; düşük doz protokol yeterli.",
       "Gebelikte apendiks yukarı yer değiştirir; ultrason tanısızsa kontrastsız MR.",
       refs=["wsesapp20", "alvarado"])),
  B("tedavi", "Tedavi", 2,
    li("Laparoskopik apendektomi standart tedavi.",
       "Antibiyotik öncelikli tedavi (CODA): komplike olmayan, apendikoliti olmayan seçilmiş hastada seçenek; 90 günde yaklaşık %30 apendektomi gerekir.",
       "Preoperatif antibiyotik: sefazolin/seftriakson + metronidazol veya ampisilin-sulbaktam.",
       "Apse (> 3-4 cm) ile başvuran komplike apandisit: antibiyotik + perkütan drenaj; elektif cerrahi kararı sonra.",
       refs=["wsesapp20", "coda"])),
  enteresan(
    "CODA çalışmasında antibiyotikle tedavi edilen hastaların yaklaşık %70'i ilk 90 günde ameliyatsız kaldı; ancak apendikolit varsa bu oran belirgin düştü ve komplikasyonlar arttı."),
  hatirlatma(
    "Göç eden ağrı + iştahsızlık.",
    "Çocuk ve gebe: önce ultrason.",
    "Erişkin: düşük doz BT.",
    "Apendikolit = antibiyotik başarısızlığı."),
  sinav(
    "McBurney noktası: spina iliaka anterior superior ile göbek arasındaki hattın dış üçte biri.",
    "Rovsing: sol alt kadrana basınca sağ alt kadranda ağrı.",
    "Gebelikte en sık cerrahi gerektiren non-obstetrik acil apandisittir."),
  pratik(
    "Sağ alt kadran ağrılı genç kadında over torsiyonu, ektopik gebelik ve pelvik inflamatuvar hastalığı da düşün; gebelik testi ve pelvik ultrason.",
    "Belirsiz hastayı 'kısa gözlem + tekrar muayene' ile izle; zaman en iyi tanı aracıdır."),
  vakalar(
    vaka("Kurgu vaka", "22 yaşında erkek, 18 saattir göbek çevresinden sağ alt kadrana göç eden ağrı, iştahsızlık, bulantı, ateş 37,8. Sağ alt kadranda hassasiyet ve rebound, lökosit 14.000, nötrofil %82.",
         "Skor ve yaklaşım?",
         "Alvarado 10: yüksek olasılık. Analjezi, antibiyotik, genel cerrahi; kurum pratiğine göre ultrason veya düşük doz BT, laparoskopik apendektomi.")),
 ],
 [WSES_APP, CODA, ALVARADO, UTD("Acute appendicitis in adults: Diagnostic evaluation", "acute appendicitis adults diagnosis")])

# ---------------------------------------------------------------- İnce bağırsak obstrüksiyonu
konu("ince-bagirsak-obstruksiyonu", "İnce bağırsak obstrüksiyonu", CH, "Bologna (WSES) yapışıklığa bağlı ince bağırsak obstrüksiyonu kılavuzu 2017",
 ["En sık neden geçirilmiş cerrahiye bağlı yapışıklıklar; ardından herniler ve tümörler.",
  "Kolik ağrı, kusma, distansiyon, gaz-gaita çıkaramama.",
  "BT tanı, neden ve strangülasyon bulgularını gösterir (kapalı lup, azalmış duvar kontrastlanması, mezenterik ödem, serbest sıvı).",
  "Strangülasyon belirtisi yoksa konservatif tedavi: aç bırakma, sıvı-elektrolit, nazogastrik dekompresyon.",
  "Suda çözünür kontrast (Gastrografin) tanı ve tedavide yardımcıdır: 24 saatte kolonda kontrast görülmesi konservatif başarıyı öngörür."],
 [
  B("tani", "Tanı", 3,
    tb(["Strangülasyon işaretleri", ""],
       ["Klinik", "Sürekli ağrı, ateş, taşikardi, peritonit bulgusu"],
       ["Laboratuvar", "Lökositoz, laktat yüksekliği, metabolik asidoz (normal laktat dışlamaz)"],
       ["BT", "Kapalı lup, azalmış duvar kontrastlanması, pnömatozis, portal venöz gaz, mezenterik ödem, serbest sıvı"],
       refs=["wsessbo17"]),
    li("Ayakta direkt grafi duyarlılığı sınırlı; BT tercih edilir. Yatak başı ultrason dilate (> 2,5 cm) ve 'çalkalanan' ansları gösterebilir.",
       "Hiç cerrahi geçirmemiş hastada obstrüksiyon: herni, tümör, safra taşı ileusu, Crohn; cerrahi eşiği düşük.",
       refs=["wsessbo17"])),
  B("tedavi", "Tedavi", 2,
    li("Sıvı resüsitasyonu, elektrolit (potasyum), nazogastrik tüp (kusma ve distansiyonda), idrar sondası.",
       "Gastrografin 50-150 mL NG'den; 8-24 saatte kolonda kontrast varsa konservatif tedavi başarılı olası.",
       "Konservatif tedavi en çok 72 saat; düzelme yoksa cerrahi.",
       "Strangülasyon, peritonit veya kapalı lupta acil cerrahi.",
       refs=["wsessbo17"])),
  enteresan(
    "Yapışıklığa bağlı obstrüksiyonların yaklaşık %70-80'i ameliyatsız düzelir; buna rağmen strangülasyonu klinik olarak tanımak zordur, bu yüzden seri muayene şarttır."),
  hatirlatma(
    "Yapışıklık en sık neden.",
    "BT ile strangülasyonu ara.",
    "NG + sıvı + elektrolit.",
    "Gastrografin.",
    "72 saatte düzelmezse cerrahi."),
  sinav(
    "Safra taşı ileusu: pnömobili + ince bağırsak obstrüksiyonu + ektopik taş (Rigler üçlüsü).",
    "Kapalı lup obstrüksiyonu strangülasyon riski yüksektir.",
    "Hiç ameliyat olmamış hastada en sık neden herni."),
  pratik(
    "Her obstrüksiyon hastasında kasık ve göbek bölgesini herni açısından muayene et; özellikle obez kadında femoral herni gözden kaçar.",
    "Nazogastrik tüpü takmadan önce antiemetik ve analjezi ver."),
  vakalar(
    vaka("Kurgu vaka", "65 yaşında, geçirilmiş kolektomi, 1 gündür kolik ağrı, safralı kusma, distansiyon. Ateş yok, peritonit yok, laktat 1,4. BT'de geçiş bölgesi, strangülasyon bulgusu yok.",
         "Tedavi?",
         "Yapışıklığa bağlı obstrüksiyon: NG dekompresyon, sıvı ve potasyum, Gastrografin; seri muayene; 72 saatte düzelmezse veya strangülasyon bulgusu çıkarsa cerrahi.")),
 ],
 [WSES_SBO, UTD("Management of small bowel obstruction in adults", "small bowel obstruction management adults")])

# ---------------------------------------------------------------- Volvulus
konu("volvulus", "Volvulus", CH, "ASCRS 2021 kolonik volvulus kılavuzu",
 ["Sigmoid volvulus: yaşlı, kronik kabız, kurumda yaşayan veya nörolojik hastalıklı hasta; büyük karın distansiyonu.",
  "Grafide 'kahve çekirdeği' görünümü; BT'de 'girdap (whirl)' işareti.",
  "İskemi veya perforasyon yoksa endoskopik detorsiyon, ardından aynı yatışta elektif sigmoid rezeksiyonu (nüks %60'a kadar).",
  "Çekum volvulusu: endoskopik detorsiyon genellikle başarısız; cerrahi (sağ hemikolektomi).",
  "Mide volvulusu: Borchardt üçlüsü (şiddetli epigastrik ağrı, kusamadan öğürme, NG tüpün geçmemesi)."],
 [
  B("tani", "Tanı ve tedavi", 4,
    tb(["Tip", "Kim", "Görüntüleme", "Tedavi"],
       ["Sigmoid", "Yaşlı, kabız, nörolojik hastalık", "Kahve çekirdeği; BT'de girdap", "Endoskopik detorsiyon + rektal tüp; sonra elektif rezeksiyon. İskemi/perforasyonda acil cerrahi"],
       ["Çekum", "Daha genç, gebelik, geçirilmiş cerrahi", "Sol üst kadrana yer değiştirmiş dilate çekum", "Cerrahi (sağ hemikolektomi)"],
       ["Mide", "Paraözofageal herni, yaşlı", "Toraks veya üst batında 'baş aşağı' mide", "NG dekompresyon (geçebilirse), acil cerrahi"],
       ["Orta bağırsak (midgut)", "Yenidoğan ve bebek, malrotasyon", "Safralı kusma; ultrasonda girdap, kontrastlı grafi", "Acil cerrahi (Ladd)"],
       refs=["volvulus"]),
    li("Peritonit, ateş, laktat yüksekliği, endoskopide mukozal iskemi: acil cerrahi.",
       "Sıvı-elektrolit düzeltme ve antibiyotik (iskemi şüphesinde).",
       refs=["volvulus"])),
  enteresan(
    "Sigmoid volvulus 'volvulus kuşağı' denilen Afrika, Güney Amerika ve Orta Doğu'da (Türkiye dahil) lif zengin beslenme ve yüksek rakım nedeniyle görece sık görülür."),
  hatirlatma(
    "Kahve çekirdeği = sigmoid volvulus.",
    "İskemi yoksa endoskopik detorsiyon.",
    "Çekum volvulusu cerrahi.",
    "Safralı kusan bebek: midgut volvulus."),
  sinav(
    "Borchardt üçlüsü: mide volvulusu.",
    "Yenidoğanda safralı kusma malrotasyon ve midgut volvulus dışlanana kadar cerrahi acildir.",
    "Ogilvie sendromu (psödoobstrüksiyon) mekanik tıkanıklık olmadan kolon dilatasyonudur; neostigmin kullanılabilir."),
  pratik(
    "Yaşlı bakımevi hastasında belirgin distansiyon ve kabızlığı 'fekalom' sanma; grafi veya BT ile volvulusu dışla.",
    "Çekum çapı > 12 cm ise perforasyon riski yüksektir."),
  vakalar(
    vaka("Kurgu vaka", "82 yaşında, Parkinson hastası, 3 gündür gaz-gaita çıkaramıyor, karın çok distandü. Peritonit yok. Grafide büyük ters U şeklinde kolon ansı.",
         "Yaklaşım?",
         "Sigmoid volvulus: sıvı ve elektrolit, endoskopik detorsiyon ve rektal tüp; mukozal iskemi yoksa aynı yatışta elektif sigmoid rezeksiyonunu cerrahla planla.")),
 ],
 [WSES_VOL, UTD("Sigmoid volvulus", "sigmoid volvulus")])

# ---------------------------------------------------------------- Mezenter iskemi
konu("mezenter-iskemi", "Mezenter iskemi", CH, "WSES 2022 akut mezenter iskemi kılavuzu",
 ["Muayeneyle orantısız şiddetli karın ağrısı: özellikle AF, yakın MI, periferik arter hastalığı olan yaşlıda.",
  "Laktat normal olabilir; normal laktat mezenter iskemiyi dışlamaz.",
  "Şüphede hemen BT anjiyografi (böbrek fonksiyonunu beklemeden).",
  "Tedavi: resüsitasyon, heparin, geniş spektrumlu antibiyotik, acil revaskülarizasyon (endovasküler veya açık) ve nekrotik bağırsak rezeksiyonu.",
  "Mortalite %50-80; zaman en önemli belirleyici."],
 [
  B("tip", "Tipler", 3,
    tb(["Tip", "Oran", "Özellik"],
       ["Arteriyel emboli (SMA)", "Yaklaşık %40-50", "AF, ani şiddetli ağrı, boşaltma (kusma, ishal)"],
       ["Arteriyel tromboz", "Yaklaşık %25", "Ateroskleroz, öyküde postprandiyal ağrı ve kilo kaybı (intestinal angina)"],
       ["Non-oklüzif (NOMİ)", "Yaklaşık %20", "Şok, vazopressör, kalp yetmezliği, diyaliz, digoksin"],
       ["Mezenter venöz tromboz", "Yaklaşık %10", "Trombofili, malignite, siroz, oral kontraseptif; daha sinsi başlangıç"],
       refs=["wsesami22"])),
  B("tedavi", "Tanı ve tedavi", 3,
    li("BT anjiyografi (arteriyel ve portal venöz faz): tıkanıklık, duvar kontrastlanması, pnömatozis, portal venöz gaz.",
       "Sıvı resüsitasyonu, NG dekompresyon, oksijen.",
       "UFH bolus (80 U/kg) ve infüzyon, kontrendikasyon yoksa hemen.",
       "Geniş spektrumlu antibiyotik (bakteriyel translokasyon).",
       "Arteriyel tıkanıklıkta acil revaskülarizasyon (endovasküler veya embolektomi), peritonitte laparotomi ve gerekirse 'second look'.",
       "Venöz trombozda antikoagülasyon esastır.",
       "NOMİ: altta yatan şoku düzelt, vazokonstriktörleri azalt; intraarteriyel papaverin.",
       refs=["wsesami22"])),
  enteresan(
    "SMA embolisi çoğunlukla arterin ilk dalından (orta kolik arter) birkaç cm sonra yerleşir; bu yüzden jejunumun ilk kısmı ve transvers kolon korunabilir. Trombozda ise tıkanıklık arterin başlangıcındadır ve iskemi daha yaygındır."),
  hatirlatma(
    "Ağrı muayeneyle orantısız.",
    "Normal laktat dışlamaz.",
    "Hemen BT anjiyo.",
    "Heparin + antibiyotik + revaskülarizasyon."),
  sinav(
    "En sık neden SMA embolisi (AF).",
    "Venöz tromboz trombofili ile ilişkilidir ve antikoagülanla tedavi edilir.",
    "NOMİ'nin klasik hastası şokta ve vazopressör alan yoğun bakım hastasıdır."),
  pratik(
    "AF'li yaşlı hastada 'gastroenterit' tanısı koymadan önce mezenter iskemiyi düşün; ağrı şiddetli ama karın yumuşaksa alarm ver.",
    "Kreatinin sonucunu beklemek için BT anjiyoyu geciktirme; mortalite riski kontrast nefropatisi riskinden çok yüksektir."),
  vakalar(
    vaka("Kurgu vaka", "78 yaşında, AF, antikoagülan kullanmıyor; 3 saattir şiddetli karın ağrısı, bir kez ishal. Karın yumuşak, hafif hassas. Laktat 2,1.",
         "Yaklaşım?",
         "Akut mezenter iskemi (SMA embolisi) şüphesi: hemen BT anjiyo, heparin, sıvı, antibiyotik; damar ve genel cerrahiyle acil revaskülarizasyon.")),
 ],
 [WSES_AMI, UTD("Overview of intestinal ischemia in adults", "acute mesenteric ischemia")])

# ---------------------------------------------------------------- Divertikülit
konu("divertikulit", "Divertikülit", CH, "WSES 2020 + AGA 2021",
 ["Sol alt kadran ağrısı, ateş, lökositoz; kesin tanı için BT (özellikle ilk atakta).",
  "Komplike olmayan, immünkompetan, sistemik bulgusu olmayan hastada antibiyotiksiz ayaktan izlem seçenektir (DIABOLO, AVOD).",
  "Antibiyotik gerekenler: immünsüpresyon, sistemik inflamasyon, ağır komorbidite, gebelik, ağızdan alamama.",
  "Apse > 3-4 cm: perkütan drenaj + antibiyotik; daha küçük apse antibiyotikle.",
  "Pürülan veya fekal peritonit (Hinchey III-IV): acil cerrahi."],
 [
  B("siniflama", "Sınıflama", 2,
    tb(["Hinchey (modifiye)", "Bulgu", "Tedavi"],
       ["0", "Hafif klinik divertikülit", "Ayaktan, seçilmiş hastada antibiyotiksiz"],
       ["Ia", "Perikolik inflamasyon veya flegmon", "Antibiyotik"],
       ["Ib", "Perikolik veya mezokolik apse", "Antibiyotik ± drenaj"],
       ["II", "Pelvik veya uzak apse", "Perkütan drenaj + antibiyotik"],
       ["III", "Pürülan peritonit", "Acil cerrahi"],
       ["IV", "Fekal peritonit", "Acil cerrahi"],
       refs=["wsesdiv20"])),
  B("tedavi", "Tedavi", 2,
    li("Ayaktan antibiyotik gerekiyorsa: amoksisilin-klavulanat veya siprofloksasin + metronidazol, 4-7 gün.",
       "Yatış: ağrı kontrolü, oral alamama, komplike hastalık, yaşlı ve komorbid hasta.",
       "Atak sonrası 6-8 hafta içinde kolonoskopi: özellikle komplike atak veya henüz yapılmamışsa (malignite dışlama).",
       refs=["wsesdiv20", "agadiv21"])),
  enteresan(
    "Kuruyemiş, mısır ve çekirdekli meyvelerin divertikülit yaptığı inancı büyük kohort çalışmalarla çürütüldü; bu yiyeceklerin yasaklanması gerekmez."),
  hatirlatma(
    "BT ile tanı.",
    "Komplike değilse antibiyotiksiz izlem seçeneği.",
    "Apse > 3-4 cm: drenaj.",
    "Hinchey III-IV: cerrahi."),
  sinav(
    "Divertikülit sol kolonda, divertiküler kanama sağ kolonda daha sıktır.",
    "Kolovezikal fistül: pnömatüri ve fekalüri.",
    "Hinchey sınıflaması peritonit evresini gösterir."),
  pratik(
    "Antibiyotiksiz izlenen hastaya ateş, kusma veya artan ağrıda geri gelmesini söyle ve 2-3 gün içinde kontrol planla.",
    "Yaşlı, immünsüprese hastada bulgular silik: BT eşiğini düşük tut."),
  vakalar(
    vaka("Kurgu vaka", "55 yaşında, sağlıklı, sol alt kadran ağrısı, ateş 37,9, lökosit 12.500. BT'de sigmoid divertikülit, apse ve serbest hava yok; ağızdan alıyor.",
         "Yaklaşım?",
         "Komplike olmayan divertikülit: ayaktan analjezi ve sıvı diyet; sistemik bulgu yok sayılırsa antibiyotiksiz izlem seçeneği, 2-3 gün sonra kontrol; daha önce yapılmadıysa 6-8 hafta sonra kolonoskopi.")),
 ],
 [WSES_DIV, AGA_DIV, UTD("Acute colonic diverticulitis: Medical management", "acute diverticulitis management")])

# ---------------------------------------------------------------- Perforasyon
konu("perforasyon", "Perforasyon (içi boş organ)", CH, "WSES 2020 peptik ülser perforasyonu kılavuzu",
 ["Ani başlayan şiddetli karın ağrısı, tahta gibi karın; yaşlı ve steroid kullananlarda bulgular silik.",
  "Ayakta akciğer grafisinde diyafram altında serbest hava (duyarlılık yaklaşık %75); BT çok daha duyarlı.",
  "Tedavi: resüsitasyon, NG dekompresyon, IV PPİ, geniş spektrumlu antibiyotik, acil cerrahi (laparoskopik veya açık onarım).",
  "Özofagus perforasyonu (Boerhaave): şiddetli kusma sonrası göğüs ağrısı, subkutan amfizem; BT özofagografi.",
  "Sepsis varsa kaynak kontrolü saatler içinde yapılmalı."],
 [
  B("tani", "Tanı ve tedavi", 4,
    tb(["Perforasyon", "İpucu", "Görüntüleme", "Tedavi"],
       ["Peptik ülser", "NSAİİ, sigara, H. pylori; epigastrik ani ağrı", "Serbest hava (grafi, BT)", "Cerrahi onarım (omentoplasti); seçilmiş stabil hastada konservatif"],
       ["Kolon", "Divertikülit, tümör, kolonoskopi sonrası", "BT", "Cerrahi (Hartmann veya rezeksiyon)"],
       ["Özofagus (Boerhaave)", "Kusma sonrası göğüs ağrısı, Mackler üçlüsü", "BT özofagografi (suda çözünür kontrast)", "Göğüs cerrahisi; stent veya onarım"],
       ["İyatrojenik", "Endoskopi, ERCP sonrası", "BT", "Duruma göre endoskopik veya cerrahi"],
       refs=["wsespud20"]),
    li("Antibiyotik: seftriakson + metronidazol veya piperasilin-tazobaktam; özofagus perforasyonunda antifungal eklenebilir [T].",
       "Boey skoru (şok, > 24 saat gecikme, ağır komorbidite) peptik ülser perforasyonunda mortaliteyi öngörür.",
       "Yatak başı ultrasonda karaciğer önünde serbest havaya bağlı 'artırılmış peritoneal çizgi' görülebilir.",
       refs=["wsespud20"])),
  enteresan(
    "Serbest havayı görmek için hastanın grafiden önce 10 dakika dik oturması gerekir; ayağa kalkamayan hastada sol lateral dekübit grafi çekilebilir."),
  hatirlatma(
    "Serbest hava = cerrahi.",
    "BT grafiden duyarlı.",
    "PPİ + antibiyotik + NG + cerrahi.",
    "Kusma sonrası göğüs ağrısı: Boerhaave."),
  sinav(
    "Mackler üçlüsü: kusma, alt göğüs ağrısı, subkutan amfizem (Boerhaave).",
    "Rigler işareti: bağırsak duvarının iki yüzünün de görülmesi (serbest hava).",
    "Peptik ülser perforasyonu en sık duodenum ön yüzündedir."),
  pratik(
    "Steroid veya immünsüpresif kullanan hastada peritonit bulgusu olmasa da serbest hava için BT eşiğini düşük tut.",
    "Analjezi ve antibiyotiği cerrahi konsültasyonunu beklemeden başlat."),
  vakalar(
    vaka("Kurgu vaka", "60 yaşında, NSAİİ kullanan, 2 saattir ani epigastrik ağrı, karın tahta gibi. Ayakta grafide diyafram altında hava.",
         "Tedavi?",
         "Peptik ülser perforasyonu: sıvı, analjezi, NG, pantoprazol 80 mg IV, seftriakson + metronidazol, acil cerrahi onarım; H. pylori testi.")),
 ],
 [WSES_PUD, UTD("Overview of gastrointestinal tract perforation", "gastrointestinal perforation")])

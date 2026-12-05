from yazim import *
from kaynakca import UTD
from kaynakca_enf import *

CH = "enfeksiyon"

# ---------------------------------------------------------------- Sıtma
konu("sitma", "Sıtma", CH, "WHO sıtma kılavuzu 2025 + CDC",
 ["Son 1 yıl içinde (falciparum için çoğunlukla 1 ay) endemik bölgeye seyahat eden her ateşli hastada sıtmayı düşün.",
  "Tanı: kalın ve ince yayma ve/veya hızlı tanı testi; negatifse 12-24 saat arayla toplam 3 kez tekrarla.",
  "Ağır sıtma: bilinç bozukluğu, halsizlik (prostrasyon), tekrarlayan nöbet, asidoz, hipoglisemi, ağır anemi, AKI, sarılık, pulmoner ödem, kanama, şok veya yüksek parazitemi.",
  "Ağır sıtmada IV artesunat 2,4 mg/kg (< 20 kg çocukta 3 mg/kg) 0, 12, 24. saatte, sonra günde bir; oral alınca tam kür artemisinin kombinasyonu.",
  "Komplike olmayan falciparum: artemeter-lumefantrin (4 tablet 0 ve 8. saatte, sonra 2x1 2 gün; yağlı yiyecekle)."],
 [
  B("tani", "Tanı ve ağırlık", 3,
    li("Belirtiler özgül değil: ateş, titreme, baş ağrısı, kas ağrısı, ishal, öksürük; ateş periyodik olmayabilir.",
       "Laboratuvar: trombositopeni (çok sık), anemi, hiperbilirubinemi, AKI, hipoglisemi.",
       "Parazitemi > %2 (sıtmaya bağışık olmayan gezginde) veya > %5-10 yüksek risk kabul edilir.",
       "Türkiye'de sıtma bildirimi zorunludur; ilaçlar İl Sağlık/Halk Sağlığı Müdürlüğü aracılığıyla sağlanır [T].",
       refs=["whomal", "yellow26"])),
  B("tedavi", "Tedavi", 3,
    formul("artes", "IV artesunat dozu",
           [gir("kg", "Ağırlık", "kg", 70, 3, 200, 1)],
           [cik("Doz (≥ 20 kg: 2,4 mg/kg; < 20 kg: 3 mg/kg)", "kg >= 20 ? 2.4*kg : 3*kg", "mg", 0)],
           note="0, 12 ve 24. saatte, sonra oral alana kadar günde bir. Tedaviden 1-3 hafta sonra gecikmiş hemoliz için Hb kontrolü."),
    li("Artesunat yoksa IV kinin (yükleme 20 mg/kg tuz, 4 saatte; sonra 10 mg/kg 8 saatte bir) [T]; hipoglisemi ve QT uzamasına dikkat.",
       "P. vivax ve ovale: klorokin veya artemisinin kombinasyonu + karaciğer (hipnozoit) için primakin (G6PD testi sonrası).",
       "Destek: glukoz izlemi (hipoglisemi sık), dikkatli sıvı (pulmoner ödem riski), nöbet tedavisi, gerekirse diyaliz.",
       refs=["whomal"])),
  enteresan(
    "Artemisinin, Çin halk tıbbında kullanılan pelin otundan (Artemisia annua) elde edildi; bu buluş Tu Youyou'ya 2015 Nobel Tıp Ödülü'nü kazandırdı."),
  hatirlatma(
    "Seyahat + ateş = sıtma düşün.",
    "3 kez yayma.",
    "Ağır sıtma: IV artesunat.",
    "Glukozu izle."),
  sinav(
    "P. falciparum en ağır seyreden türdür; serebral sıtma yapar.",
    "P. vivax ve ovale karaciğerde hipnozoit bırakır; nüks için primakin gerekir.",
    "Primakin G6PD eksikliğinde hemoliz yapar."),
  pratik(
    "Ateşli hastaya her zaman 'son bir yılda yurt dışına çıktınız mı?' diye sor; özellikle Afrika dönüşü işçiler ve hacı-umre dönüşü hastalar.",
    "Tek negatif yayma sıtmayı dışlamaz; hastayı izlemde tut."),
  vakalar(
    vaka("Kurgu vaka", "Nijerya'dan 2 hafta önce dönen 45 yaşında inşaat işçisi, ateş, konfüzyon; trombosit 42.000, glukoz 52, parazitemi %8 (P. falciparum).",
         "Tedavi?",
         "Ağır sıtma: IV artesunat 168 mg (2,4 mg/kg; 70 kg) 0, 12, 24. saatte ve sonra günlük; dekstroz, yoğun bakım, dikkatli sıvı; bildirim.")),
 ],
 [WHO_MAL, YELLOW, UTD("Treatment of severe malaria", "severe malaria treatment")])

# ---------------------------------------------------------------- Tetanoz
konu("tetanoz-ve-profilaksi", "Tetanoz ve profilaksi", CH, "CDC yara profilaksisi",
 ["Her yarada aşı öyküsünü ve yaranın türünü (temiz-küçük veya kirli-büyük) değerlendir.",
  "Temiz küçük yara: son dozdan 10 yıl geçtiyse Td; aşı < 3 doz veya bilinmiyorsa Td.",
  "Kirli veya büyük yara: son dozdan 5 yıl geçtiyse Td; aşı < 3 doz veya bilinmiyorsa Td + TİG 250 IU (farklı bölgeye).",
  "Tetanoz hastalığı: trismus, risus sardonicus, opistotonus, uyaranla tetiklenen ağrılı spazmlar; bilinç açık.",
  "Hastalık tedavisi: TİG, yara debridmanı, metronidazol, benzodiazepin ve magnezyumla spazm kontrolü, havayolu, yoğun bakım; iyileşince aşı serisi."],
 [
  B("profilaksi", "Profilaksi", 2,
    tb(["Aşı öyküsü", "Temiz küçük yara", "Kirli/büyük yara"],
       ["Bilinmiyor veya < 3 doz", "Td", "Td + TİG 250 IU"],
       ["≥ 3 doz", "Son doz > 10 yıl ise Td", "Son doz > 5 yıl ise Td"],
       refs=["cdctet"]),
    p("Ayrıntılı doz ve uygulama bilgisi için İlaçlar sekmesinde 'Tetanoz aşısı (Td) ve tetanoz immünoglobulini (TİG)'.")),
  B("hastalik", "Tetanoz hastalığı", 3,
    li("Kuluçka 3-21 gün (genellikle 8); yara kaynak bulunamayabilir.",
       "Tanı kliniktir; spatula testi: farinkse dokununca öğürme yerine dişlerle ısırma.",
       "TİG 500 IU IM (3000-6000 IU da kullanılır) [T]; metronidazol 500 mg IV 6-8 saatte bir; debridman.",
       "Spazm: benzodiazepin (yüksek doz), magnezyum sülfat, gerekirse nöromüsküler blokaj ve ventilasyon; sessiz ve karanlık oda.",
       "Otonom disfonksiyon (labil KB, taşikardi, aritmi): magnezyum, kısa etkili ajanlar.",
       "Hastalık bağışıklık bırakmaz: aşı serisi başlanır.",
       refs=["cdctet"])),
  enteresan(
    "Tetanoz toksini o kadar güçlüdür ki hastalığa yol açan miktar bağışıklık yanıtı oluşturmaya yetmez; bu yüzden tetanoz geçiren kişi de aşılanmalıdır."),
  hatirlatma(
    "Temiz: 10 yıl; kirli: 5 yıl.",
    "< 3 doz + kirli: Td + TİG.",
    "Hastalıkta TİG + metronidazol + spazm kontrolü.",
    "İyileşince aşı."),
  sinav(
    "Tetanoz toksini inhibitör nöronlarda GABA ve glisin salınımını engeller.",
    "Neonatal tetanoz göbek bakımının kötü olduğu ve annenin aşısız olduğu yerlerde görülür."),
  pratik(
    "Aşı kartı olmayan yaşlı hastayı 'aşısız' kabul et; çoğu Türkiye'de yaşlı erişkin seriyi tamamlamamıştır.",
    "Td'yi uygularken aile hekimine 1. ay ve 6-12. ay dozları için yönlendir."),
  vakalar(
    vaka("Kurgu vaka", "72 yaşında, 10 gün önce bahçede ayağına diken batmış; şimdi çene açamama ve boyunda kasılmalar.",
         "Tanı ve tedavi?",
         "Tetanoz: sessiz ortam, havayolu hazırlığı, TİG IM, metronidazol, yara debridmanı, benzodiazepin ve magnezyum, yoğun bakım; iyileşince Td serisi.")),
 ],
 [TETANOZ, UTD("Tetanus", "tetanus treatment")])

# ---------------------------------------------------------------- Kuduz profilaksisi
konu("kuduz-profilaksisi", "Kuduz profilaksisi", CH, "Sağlık Bakanlığı Kuduz Profilaksi Rehberi 2019",
 ["Yara bakımı ilk ve en önemli adım: sabunlu suyla en az 15 dakika yıka, sonra antiseptik uygula.",
  "Kategori I (dokunma, sağlam derinin yalanması): profilaksi yok. Kategori II (kanamasız sıyrık): aşı. Kategori III (deriyi delen ısırık, mukoza teması, baş-boyun, parmak uçları): aşı + kuduz immünoglobulini.",
  "Aşı şeması: 0, 3, 7 ve 14-28. günlerde IM (deltoid; küçük çocukta uyluk); alternatif 0. gün 2 doz, 7 ve 21. gün birer doz.",
  "Sağlıklı ve gözlenebilen kedi-köpek 10 gün izlenir; hayvan sağlıklı kalırsa aşı kesilir.",
  "Türkiye verilerine göre kemirgen ve kümes hayvanı temasında profilaksi gerekmez; yarasa temasında il kuduz merkezine danış."],
 [
  B("kategori", "Temas kategorileri", 3,
    tb(["Kategori", "Temas", "Yaklaşım"],
       ["I", "Dokunma, besleme, sağlam derinin yalanması", "Profilaksi yok"],
       ["II", "Kanamasız tırmalama veya sıyrık", "Yara bakımı + aşı"],
       ["III", "Deriyi delen ısırık, mukozada salya, baş-boyun ve parmak uçları", "Yara bakımı + aşı + KİG"],
       ["IV (Türkiye)", "Kuduz riski olan yabani hayvan", "Gözlem beklemeden aşı ± KİG"],
       refs=["tckuduz"]),
    li("KİG: insan kaynaklı 20 IU/kg, at kaynaklı 40 IU/kg; mümkün olanın tamamı yara içine ve çevresine, kalanı uzak bir bölgeye IM; ilk aşıdan sonraki 7 gün içinde.",
       "Önceden tam aşılı kişi: 0 ve 3. gün aşı, KİG yok.",
       "Yara mümkünse dikilmez; gerekirse KİG uygulandıktan sonra gevşek dikiş.",
       "Tetanoz profilaksisi ve gerekirse antibiyotik (amoksisilin-klavulanat).",
       "Ayrıntılı doz hesabı: İlaçlar sekmesinde 'Kuduz aşısı ve kuduz immünoglobulini'.",
       refs=["tckuduz"])),
  enteresan(
    "Türkiye'de her yıl yüz binlerce kişi riskli temas nedeniyle kuduz profilaksisi alır; insan kuduz vakaları ise çok nadirdir. Bu tablo profilaksinin etkinliğini gösterir."),
  hatirlatma(
    "15 dakika yıka.",
    "Kat. II aşı, kat. III aşı + KİG.",
    "0-3-7-14/28.",
    "Kedi-köpek 10 gün gözlem."),
  sinav(
    "Kuduz virüsü periferik sinirlerle MSS'ye ilerler; baş-boyun ısırıklarında kuluçka kısa.",
    "KİG ilk aşı dozundan 7 gün sonra verilmez.",
    "Hidrofobi ve aerofobi ensefalitik kuduzun klasik bulgularıdır."),
  pratik(
    "Hastayı ilçe veya il kuduz aşı merkezine yönlendirirken aşı kartını doldur ve sonraki dozların tarihlerini yaz.",
    "Hayvanın sahibini ve gözlem olanağını kayda geçir; bildirim formunu doldur."),
  vakalar(
    vaka("Kurgu vaka", "25 yaşında, sokak köpeği tarafından bacağından ısırılmış, kanamalı delici yara; köpek kaçmış.",
         "Profilaksi?",
         "Kategori III, hayvan gözlenemiyor: yarayı 15 dakika yıka, insan KİG 20 IU/kg (yaraya infiltrasyon), aşı 0-3-7-14/28, tetanoz profilaksisi, amoksisilin-klavulanat.")),
 ],
 [KUDUZ, UTD("Rabies immune globulin and vaccine", "rabies postexposure prophylaxis")])

# ---------------------------------------------------------------- PEP
konu("mesleki-kan-temasi-pep", "Mesleki kan teması (PEP)", CH, "CDC mesleki maruziyet (2013) ve temas sonrası profilaksi (2025) kılavuzları",
 ["Hemen yarayı sabunlu suyla yıka, mukozayı bol suyla irrigasyon yap; yarayı sıkma, çamaşır suyu veya dezenfektan uygulama.",
  "Kaynak hastadan onam alarak hızlı HIV, HBsAg ve anti-HCV testi iste.",
  "HIV PEP mümkünse 2 saat içinde, en geç 72 saatte başla; 28 gün: tercih edilen rejim integraz inhibitörü bazlı (ör. bictegravir/emtrisitabin/tenofovir alafenamid veya dolutegravir + tenofovir/emtrisitabin) [T: Türkiye'de bulunabilirlik].",
  "HBV: aşısız veya yanıtsız çalışanda kaynak HBsAg pozitif veya bilinmiyorsa HBİG + aşı; aşılı ve anti-HBs ≥ 10 mIU/mL ise işlem yok.",
  "HCV için profilaksi yok; erken HCV RNA ile takip ve gerekirse tedavi."],
 [
  B("risk", "Risk ve takip", 3,
    tb(["Virüs", "Perkütan bulaş riski (yaklaşık)", "Yaklaşım"],
       ["HIV", "%0,3 (mukoza %0,09)", "PEP 28 gün; HIV testi başlangıç, 6. hafta ve 4. ay (4. kuşak test)"],
       ["HBV", "%6-30 (HBeAg durumuna göre)", "Aşı durumuna göre HBİG ± aşı"],
       ["HCV", "Yaklaşık %0,2-1,8", "Başlangıç anti-HCV; 3-6 haftada HCV RNA; pozitifse tedavi"],
       refs=["cdcopep", "cdchbv13"]),
    li("PEP öncesi: gebelik testi, kreatinin, karaciğer testleri; ilaç etkileşimi kontrolü.",
       "Kaynak HIV negatif çıkarsa (ve akut HIV belirtisi yoksa) PEP kesilir.",
       "Kaynak HIV pozitif ve viral yükü saptanamıyorsa da PEP önerilir (bulaş riski çok düşük ama sıfır değil; uzman görüşü).",
       "Mesleki temas olayını iş sağlığı birimine bildir; kayıt tutulması yasal haktır.",
       refs=["cdcopep", "cdcnpep25"])),
  enteresan(
    "Mesleki HIV bulaşı belgelenmiş vaka sayısı PEP ve güvenli iğne uygulamalarının yaygınlaşmasından sonra dramatik biçimde azaldı; ABD'de 1999'dan sonra doğrulanmış yalnız bir vaka bildirildi."),
  hatirlatma(
    "Yıka, sıkma.",
    "Kaynak testleri hızlı.",
    "HIV PEP 2 saat içinde, en geç 72 saat, 28 gün.",
    "HBV: aşı durumuna bak.",
    "HCV: takip."),
  sinav(
    "En yüksek bulaş riski içi boş, kanlı iğne batmasıdır.",
    "HBV, HIV ve HCV arasında en bulaşıcı olanı HBV'dir."),
  pratik(
    "Gece nöbetinde PEP ilacına ulaşma yolunu (eczane, enfeksiyon kliniği) önceden öğren; ilk dozu geciktirme.",
    "Çalışanın aşı kartında anti-HBs düzeyi yazıyorsa test beklemeden kararı ver."),
  vakalar(
    vaka("Kurgu vaka", "Hemşire, HIV durumu bilinmeyen hastaya kullanılan içi boş iğneyle derin batma yaşamış; hemşire aşılı, anti-HBs 120 mIU/mL. Kaynak hastanın hızlı HIV testi pozitif.",
         "Yaklaşım?",
         "Yarayı yıka; HIV PEP hemen başla (28 gün, integraz inhibitörü bazlı), gebelik testi ve başlangıç testleri; HBV için işlem yok (anti-HBs ≥ 10); kaynak ve çalışan için HCV testi; takip 6. hafta ve 4. ay.")),
 ],
 [CDC_OPEP, CDC_NPEP, CDC_HBV, UTD("Management of health care personnel exposed to HIV", "occupational HIV exposure PEP")])

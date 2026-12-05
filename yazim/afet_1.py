from yazim import *
from kaynakca import UTD
from kaynakca_afet import *
from kaynakca_travma import ATLS

CH = "hastane-oncesi-afet-yonetim"

# ---------------------------------------------------------------- Triyaj
konu("triyaj-sistemleri", "Triyaj sistemleri", CH, "ESI v5 + START/SALT + Sağlık Bakanlığı tebliği",
 ["Günlük acil serviste triyaj: hastayı aciliyete göre sıralar; Türkiye'de renk kodlu (kırmızı, sarı, yeşil) sistem kullanılır, birçok hastane 5 basamaklı ESI'yi de uygular [T].",
  "ESI: önce 'hemen hayat kurtarıcı girişim gerekiyor mu?' (ESI 1), sonra 'yüksek risk, bilinç bozukluğu, şiddetli ağrı' (ESI 2), sonra beklenen kaynak sayısı (ESI 3-5).",
  "Kitlesel olayda amaç en çok kişiyi kurtarmaktır: START (erişkin), JumpSTART (çocuk), SALT.",
  "START: yürüyebilen yeşil; solumuyor (havayolu açıldıktan sonra) siyah; solunum > 30, radial nabız yok veya kapiller dolum > 2 sn, basit emirlere uymuyor: kırmızı; diğerleri sarı.",
  "Triyaj dinamiktir; düzenli tekrar değerlendir (yeniden triyaj)."],
 [
  B("start", "START ve ESI", 3,
    tb(["START basamağı", "Sonuç"],
       ["Yürüyebiliyor", "Yeşil (gecikebilir)"],
       ["Solunum yok, havayolu açınca da yok", "Siyah (beklenen ölüm)"],
       ["Solunum > 30/dk", "Kırmızı (hemen)"],
       ["Radial nabız yok / kapiller dolum > 2 sn", "Kırmızı; kanamayı durdur"],
       ["Basit emirlere uymuyor", "Kırmızı"],
       ["Hiçbiri", "Sarı (geciktirilebilir)"],
       refs=["start", "salt"]),
    tb(["ESI", "Tanım"],
       ["1", "Hemen hayat kurtarıcı girişim"],
       ["2", "Yüksek risk, konfüzyon/letarji, şiddetli ağrı veya sıkıntı; tehlikeli vital bulgular"],
       ["3", "≥ 2 kaynak beklenir (laboratuvar, görüntüleme, IV sıvı, konsültasyon)"],
       ["4", "1 kaynak"],
       ["5", "Kaynak gerekmez"],
       refs=["esi5", "trtriyaj"])),
  enteresan(
    "'Triyaj' kelimesi Fransızca 'trier' (ayıklamak) kökünden gelir; Napolyon'un cerrahı Baron Larrey yaralıları rütbeye göre değil yaralanmanın ağırlığına göre sıralayan ilk sistemi kurdu."),
  hatirlatma(
    "Triyaj dinamik.",
    "ESI: 1-2 aciliyet, 3-5 kaynak.",
    "START: yürü, solu, dolaşım, emir.",
    "Yeniden triyaj."),
  sinav(
    "START'ta yalnız iki hayat kurtarıcı girişim yapılır: havayolunu açma ve dış kanamayı durdurma.",
    "JumpSTART'ta çocuk solumuyorsa 5 kurtarıcı soluk verilir."),
  pratik(
    "Triyaj hemşiresinin 'bu hasta kötü görünüyor' sezgisi ESI 2 için yeterli bir nedendir.",
    "Bekleme salonundaki hastaları belirli aralıklarla yeniden değerlendir."),
  vakalar(
    vaka("Kurgu vaka", "Otobüs kazası, sahada 20 yaralı; bir hasta yürüyemiyor, solunum 34/dk, radial nabız var, emirlere uyuyor.",
         "START kategorisi?",
         "Solunum > 30: kırmızı (hemen).")),
 ],
 [ESI, START, SALT, TR_TEBLIG, UTD("Mass casualty incident response / emergency department triage", "triage START ESI")])

# ---------------------------------------------------------------- Afet ve ezilme
konu("coklu-yaralanma-ve-afet-tibbi-deprem-ezilme-sendromu", "Çoklu yaralanma ve afet tıbbı (deprem, ezilme sendromu)", CH, "ERA Böbrek Afet Görev Gücü 2012 (Sever ve Vanholder)",
 ["Afet planı: hastane afet kodu, komuta yapısı (Hastane Afet ve Acil Durum Planı, HAP), alanların ayrılması (kırmızı, sarı, yeşil, siyah), iletişim, kayıt.",
  "Deprem sonrası en önemli ölüm nedenlerinden biri ezilme sendromu: rabdomiyoliz, hiperkalemi, hipovolemi, AKI, kompartman sendromu.",
  "Enkaz altındayken (kurtarma öncesi) IV SF başla: erişkinde ilk saatte yaklaşık 1 L, sonra 500 mL/saat; kurtarma uzarsa toplam sıvı ve idrar çıkışına göre ayarla.",
  "Kurtarılınca hiperkalemi ani arreste yol açabilir: EKG, K ölçümü, hiperkalemi tedavisi; diyaliz kapasitesi kritik.",
  "Fasiyotomi rutin değildir (enfeksiyon, kanama); yalnız kompartman basıncı yüksek ve nabızsız ekstremitede."],
 [
  B("ezilme", "Ezilme sendromu yönetimi", 3,
    tb(["Evre", "Öneri"],
       ["Enkaz altında", "IV SF ~1 L/saat (erişkin), sonra 500 mL/saat; potasyumlu sıvı verme"],
       ["Kurtarma sırasında", "EKG monitör, hiperkalemi tedavisine hazır ol"],
       ["Hastanede", "Hedef idrar ≥ 200-300 mL/saat; 3-6 L/gün sıvı (çıkışa göre); CK, K, kreatinin, kan gazı"],
       ["Hiperkalemi", "Kalsiyum, insülin + glukoz, salbutamol; diyaliz"],
       ["Oligüri, sıvı yüklenmesi", "Sıvıyı kısıtla, diyaliz"],
       refs=["ezilme12"]),
    li("Turnike yalnız hayatı tehdit eden kanamada; 'ezilme öncesi turnike' rutin önerilmez [T].",
       "Bikarbonat ve mannitol rutin değil; seçilmiş hastada uzmanla.",
       "Hastaneden diyaliz merkezlerine erken sevk planı yap (1999 ve 2023 depremleri deneyimi).",
       refs=["ezilme12"])),
  enteresan(
    "Ezilme sendromu ilk kez 1941'de Londra'daki hava saldırılarında Bywaters ve Beall tarafından tanımlandı. 1999 Marmara depreminde Türk nefrologların topladığı veriler, bugün dünyada kullanılan ezilme sendromu önerilerinin temelini oluşturdu."),
  hatirlatma(
    "Enkaz altında sıvıya başla.",
    "Hiperkalemi = erken ölüm.",
    "İdrar çıkışını izle.",
    "Fasiyotomi rutin değil."),
  sinav(
    "Ezilme sendromunda ilk günlerin en sık ölüm nedeni hiperkalemidir.",
    "Miyoglobinüri idrarın koyu renk alması ve dipstikte kan pozitifliği (eritrosit yok) ile tanınır."),
  pratik(
    "Afette her hastaya kimlik bileziği ve kayıt; kayıp ve karışıklığı önler.",
    "Afet tatbikatlarına katıl; planı kriz anında öğrenmek çok geçtir."),
  vakalar(
    vaka("Kurgu vaka", "Depremde 14 saat enkaz altında kalan 30 yaşında erkek, sağ bacak ezilmiş, kurtarıldı; nabız 120, idrar koyu, K 7,1, EKG'de sivri T.",
         "Yaklaşım?",
         "Ezilme sendromu + hiperkalemi: kalsiyum glukonat, insülin + glukoz, salbutamol, IV SF (idrar çıkışına göre), CK ve böbrek, acil diyaliz planı; kompartmanı izle.")),
 ],
 [EZILME, UTD("Crush-related acute kidney injury", "crush syndrome earthquake")])

# ---------------------------------------------------------------- KBRN
konu("kbrn", "KBRN (kimyasal, biyolojik, radyolojik, nükleer)", CH, "CHEMM + REMM",
 ["Güvenlik önce: kirli hasta acil servise girmeden önce dekontaminasyon (giysileri çıkarmak kirliliğin %80-90'ını giderir); personel uygun koruyucu ekipman giyer.",
  "Sinir ajanı (organofosfat benzeri): miyozis, sekresyon, bronkospazm, bradikardi, fasikülasyon, nöbet. Atropin 2 mg IV, 5 dakikada bir doz iki katına çıkararak sekresyonlar kuruyana kadar; pralidoksim; diazepam.",
  "Siyanür: ani bilinç kaybı, laktik asidoz; hidroksokobalamin 5 g IV.",
  "Radyasyon: hayat kurtarıcı tedavi dekontaminasyondan önce gelir; radyasyon yaralanması nadiren hemen ölümcüldür. Radyoaktif iyot salınımında potasyum iyodür (erişkin 130 mg).",
  "Biyolojik ajanlar (şarbon, çiçek, veba): olağan dışı küme hastalıklarında düşün, halk sağlığına bildir."],
 [
  B("ajan", "Ajanlar", 3,
    tb(["Ajan", "Bulgu", "Tedavi"],
       ["Sinir ajanları (sarin, VX)", "Kolinerjik kriz", "Atropin, pralidoksim 30 mg/kg yükleme + infüzyon, benzodiazepin"],
       ["Siyanür", "Koma, nöbet, asidoz, kardiyovasküler kollaps", "Hidroksokobalamin 5 g (çocukta 70 mg/kg)"],
       ["Klor, fosgen", "Öksürük, bronkospazm, gecikmiş akciğer ödemi (fosgen)", "Destek, O₂, bronkodilatör; fosgende 24 saat izlem"],
       ["Vezikanlar (hardal)", "Gecikmiş deri yanıkları, göz, solunum", "Dekontaminasyon, destek"],
       ["Radyasyon (dış)", "Bulantı-kusma başlangıç zamanı, lenfosit kinetiği doz tahmini", "Destek, hematoloji"],
       ["İç kontaminasyon", "Radyonüklide göre", "KI (iyot), Prusya mavisi (sezyum), DTPA (plütonyum)"],
       refs=["chemm", "remm"])),
  enteresan(
    "1995 Tokyo metrosundaki sarin saldırısında hastaneye başvuran 5000'den fazla kişinin çoğu olay yerinde dekontamine edilmemişti; bazı sağlık çalışanları hastaların giysilerinden yayılan buharla zehirlendi."),
  hatirlatma(
    "Önce güvenlik ve dekontaminasyon.",
    "Sinir ajanı: atropin + pralidoksim.",
    "Siyanür: hidroksokobalamin.",
    "Radyasyonda hayat kurtarıcı önce."),
  sinav(
    "Atropin muskarinik etkileri, pralidoksim nikotinik etkileri (kas güçsüzlüğü) düzeltir.",
    "Radyasyonda kusmanın erken başlaması yüksek doz maruziyeti gösterir."),
  pratik(
    "KBRN olayında hastane afet planındaki dekontaminasyon alanını ve sorumluları önceden bil.",
    "Ulusal Zehir Danışma Merkezi (114) ve AFAD ile iletişim kur."),
  vakalar(
    vaka("Kurgu vaka", "Kapalı alanda olay sonrası çok sayıda hasta; miyozis, salya, hırıltı, kusma, kas seğirmesi.",
         "Yaklaşım?",
         "Sinir ajanı şüphesi: koruyucu ekipman, giysileri çıkar ve yıka, atropin 2 mg IV (iki katına çıkararak), pralidoksim, nöbette diazepam/midazolam; AFAD ve UZEM'e bildir.")),
 ],
 [CHEMM, REMM, UTD("Chemical terrorism: Rapid recognition and initial medical management", "nerve agent mass casualty")])

# ---------------------------------------------------------------- Ateşli silah
konu("atesli-silah-yaralanmasi", "Ateşli silah yaralanması", CH, "ATLS 10 + adli tıp önerileri",
 ["Önce ATLS: masif kanama kontrolü (turnike, bası, hemostatik gazlı bez), havayolu, solunum, dolaşım.",
  "Mermi yolu öngörülemez; giriş-çıkış delikleri yalnız ipucudur. Gövdeye penetran yaralanmada instabil hasta doğrudan ameliyathaneye.",
  "Torakoabdominal (meme başı ile kot kenarı arası) yaralanmada diyafram ve karın yaralanmasını düşün.",
  "Adli yönden: giysileri yara deliklerinden kesme, kâğıt torbalarda sakla, mermi çekirdeğini metal olmayan aletle al, kayda geçir; delil zinciri.",
  "Yarayı 'giriş/çıkış' diye kesin tanımlama; boyut, şekil, kenar, çevredeki barut izlerini tarif et ve fotoğrafla."],
 [
  B("tablo", "Yaklaşım", 3,
    tb(["Bölge", "Stabil", "İnstabil"],
       ["Boyun", "BTA, havayolu izlemi", "Ameliyathane; havayolu kontrolü"],
       ["Göğüs", "Akciğer grafisi, eFAST, BT", "Göğüs tüpü, tamponad için perikard; torakotomi kararı"],
       ["Karın", "BT veya laparotomi (çoğu)", "Laparotomi"],
       ["Ekstremite", "ABI < 0,9 ise BTA", "Turnike, cerrahi"],
       refs=["atls10"]),
    li("Tetanoz profilaksisi ve antibiyotik (açık kırık, barsak yaralanması).",
       "Kurşunun vücutta kalması uzun dönemde kurşun zehirlenmesine (özellikle eklem içi) yol açabilir.",
       refs=["atls10"])),
  enteresan(
    "Yüksek hızlı mermiler dokuda geçici bir boşluk (kavitasyon) oluşturur; bu boşluk merminin çapının birkaç katına ulaşabilir ve mermi yolundan uzak dokulara da hasar verir."),
  hatirlatma(
    "Önce kanama kontrolü.",
    "Mermi yolu öngörülemez.",
    "İnstabil gövde: ameliyathane.",
    "Delili koru, tanımla."),
  sinav(
    "Torakoabdominal bölge yaralanmasında diyafram yaralanması kaçırılabilir.",
    "Yakın atışta yara çevresinde barut izi (tatuaj) görülür."),
  pratik(
    "Adli rapor için yaraları vücut diyagramına çiz ve ölç; 'giriş' yerine 'yuvarlak, kenarı sıyrıklı 0,8 cm yara' gibi tarif kullan.",
    "Polis ile iletişimi hasta bakımını aksatmadan kur."),
  vakalar(
    vaka("Kurgu vaka", "Karın sol üst kadranından ateşli silah yaralanması, KB 75/40, nabız 140.",
         "Yaklaşım?",
         "Masif transfüzyon, TXA, permisif hipotansiyon, eFAST, acil laparotomi; giysileri kâğıt torbaya, adli bildirim.")),
 ],
 [ATLS, ATK_RAPOR, UTD("Initial evaluation and management of abdominal gunshot wounds in adults", "gunshot wound emergency")])

# ---------------------------------------------------------------- Transfer
konu("hasta-guvenligi-ve-transfer", "Hasta güvenliği ve transfer", CH, "ICS/FICM 2019 transfer rehberi + WHO",
 ["Kritik hastanın nakli riskli bir işlemdir: önce stabilize et, ekip ve ekipmanı hastanın ihtiyacına göre seç.",
  "Nakil öncesi kontrol listesi: havayolu güvenli mi, damar yolları, ilaçlar ve infüzyonlar, oksijen yeterli mi, monitör, belgeler.",
  "Devir teslim yapılandırılmış olmalı: SBAR (Durum, Arka plan, Değerlendirme, Öneri) veya ISBAR.",
  "Hasta güvenliğinde en sık hatalar: iletişim, ilaç, kimlik doğrulama, devir; kapalı döngü iletişim ve çift kontrol kullan.",
  "Türkiye'de hastaneler arası sevk ulusal sevk sistemi ve 112 üzerinden; kabul eden hekimle doğrudan konuş ve kaydet [T]."],
 [
  B("kontrol", "Nakil kontrol listesi", 3,
    tb(["Alan", "Kontrol"],
       ["Havayolu", "Entübasyon gerekiyorsa nakilden önce; tüp sabit, kapnografi"],
       ["Solunum", "Ventilatör ayarları, O₂ ihtiyacı × süre × 2"],
       ["Dolaşım", "İki damar yolu, infüzyon pompaları şarjlı, vazopresör yedek"],
       ["Nöroloji", "Sedasyon yeterli, nöbet tedavisi"],
       ["Ekipman", "Monitör, defibrilatör, aspiratör, havayolu çantası"],
       ["Belgeler", "Epikriz, görüntüler, laboratuvar, onam"],
       ["İletişim", "Kabul eden birim, tahmini varış süresi, aile"],
       refs=["transfer19", "whosafety"])),
  enteresan(
    "Havacılıkta kullanılan kontrol listesi kültürü tıbba DSÖ'nün 2008 Güvenli Cerrahi Kontrol Listesi ile girdi; bu basit liste cerrahi ölüm ve komplikasyonları yaklaşık üçte bir azalttı."),
  hatirlatma(
    "Önce stabilize et.",
    "Kontrol listesi.",
    "SBAR.",
    "O₂ × 2."),
  sinav(
    "Nakil sırasında en sık olaylar ekipman kaynaklıdır (batarya, oksijen, bağlantılar).",
    "SBAR: Situation, Background, Assessment, Recommendation."),
  pratik(
    "Nakil öncesi 'beklenmedik bir şey olursa ne yapacağım?' sorusunu ekiple konuş.",
    "Kritik ilaçları (sedasyon, vazopresör) önceden çekili ve etiketli götür."),
  vakalar(
    vaka("Kurgu vaka", "Entübe, noradrenalin alan septik şok hastası, 90 dakikalık yolla yoğun bakım için başka hastaneye sevk edilecek.",
         "Hazırlık?",
         "Kontrol listesi: tüp sabit ve kapnografi, O₂ hesabı (dk hacmi × 90 dk × 2), iki damar yolu, yedek noradrenalin ve sedasyon, şarjlı pompalar, defibrilatör, SBAR ile devir; kabul eden hekimle görüşme kaydı.")),
 ],
 [TRANSFER, WHO_GUV, UTD("Interfacility transport of critically ill patients / patient safety", "critical care transport checklist")])

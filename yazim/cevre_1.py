from yazim import *
from kaynakca import UTD, ERC_SC
from kaynakca_cevre import *

CH = "cevresel-aciller"

# ---------------------------------------------------------------- Hipotermi
konu("hipotermi", "Hipotermi", CH, "ERC 2025 Özel Durumlar + WMS 2019",
 ["Kaza hipotermisi: çekirdek ısı < 35 °C. Ölçüm: özofageal (en doğru), epitimpanik veya rektal; normal termometre düşük değerleri ölçemez.",
  "Evreleme bilinç ve titremeye göre yapılabilir (Swiss sistemi); sahada ısı ölçülemese de yol gösterir.",
  "Hafif hipotermide pasif ve aktif dış ısıtma yeterli; orta-ağırda nazik taşıma (VF tetiklenir), ısıtılmış sıvı, aktif ısıtma.",
  "Hipotermik kardiyak arrestte uzamış CPR ve ECLS (ECMO) ile ısıtma; nörolojik olarak iyi sağkalım mümkündür.",
  "< 30 °C'de adrenalin verme ve şokları en fazla 3 ile sınırla; 30-35 °C'de adrenalin aralığını iki katına çıkar."],
 [
  B("evre", "Evreleme ve tedavi", 3,
    tb(["Evre", "Bulgular", "Tahmini ısı", "Yaklaşım"],
       ["Hafif (I)", "Bilinç açık, titreme var", "32-35 °C", "Islak giysiyi çıkar, battaniye, sıcak içecek, aktif dış ısıtma"],
       ["Orta (II)", "Bilinç bulanık, titreme yok olabilir", "28-32 °C", "Yatay ve nazik taşıma, monitör, aktif dış ve ısıtılmış IV sıvı (38-42 °C)"],
       ["Ağır (III)", "Bilinç kapalı, vital bulgular var", "24-28 °C", "Yukarıdakiler + ECLS olanağı olan merkeze nakil"],
       ["Arrest (IV)", "Vital bulgu yok", "< 24 °C (arrest 30 °C altında da olabilir)", "CPR, ECLS ile ısıtma"],
       refs=["erc25sc", "wmshipo19"]),
    li("Nabzı ve solunumu 1 dakikaya kadar kontrol et; çok yavaş ve zayıf olabilir.",
       "Hipotermi ölümü kesinleştirmez: 'Isınmadan ölü sayılmaz' (açık ölüm bulguları, donmuş göğüs, ölümcül yaralanma veya çığda 60 dakikadan uzun gömülme + hava yolu tıkalı + K > 7 mmol/L gibi durumlar hariç) [T].",
       "Entübasyon gerekiyorsa yap; VF tetikleme riski düşüktür.",
       refs=["erc25sc"])),
  B("ozel", "Arrest ve laboratuvar", 2,
    tb(["Konu", "Not"],
       ["Adrenalin ve amiodaron", "< 30 °C: verme; 30-35 °C: aralığı 2 katına çıkar (6-10 dk)"],
       ["Defibrilasyon", "< 30 °C'de 3 şok; başarısızsa ısı > 30 °C olana kadar ertele"],
       ["Mekanik CPR", "Uzun nakilde tercih edilir; aralıklı CPR (5 dk CPR, ≤ 5 dk ara) gerekirse"],
       ["EKG", "Osborn (J) dalgası, bradikardi, AF, uzun QT"],
       ["Kan gazı", "Isıya göre düzeltme yapılmaz (alfa-stat)"],
       refs=["erc25sc", "hiponejm"])),
  enteresan(
    "1999'da Norveç'te buzlu su altında kalan genç bir doktor 13,7 °C çekirdek ısı ile ve 3 saatten uzun CPR sonrası ECMO ile ısıtılarak nörolojik sekel olmadan yaşadı; bu vaka hipotermik arrestte ECLS kullanımının simgesi oldu."),
  hatirlatma(
    "< 35 °C hipotermi.",
    "Nazik taşı.",
    "< 30 °C: adrenalin yok, en fazla 3 şok.",
    "Arrestte ECLS."),
  sinav(
    "Osborn J dalgası hipoterminin klasik EKG bulgusudur.",
    "'Afterdrop': ısıtma başlayınca çekirdek ısının bir süre daha düşmesi.",
    "Titreme yaklaşık 32 °C'nin altında kaybolur."),
  pratik(
    "Yaşlı, alkollü veya hipotiroidik hastada 'normal' görünen düşük ısıyı düşük-ölçen termometreyle doğrula.",
    "Hipotermik hastada hipoglisemi, sepsis, travma ve intoksikasyonu ara."),
  vakalar(
    vaka("Kurgu vaka", "Kışın parkta bulunan 60 yaşında erkek, GKS 9, titreme yok, rektal ısı 27,5 °C, nabız 38/dk ve düzenli.",
         "Yaklaşım?",
         "Ağır (evre III) hipotermi: yatay ve nazik taşı, ıslak giysileri çıkar, aktif dış ısıtma ve ısıtılmış SF, glukoz kontrolü, ECLS olanağı olan merkezle iletişim; arrest gelişirse CPR + ECLS.")),
 ],
 [ERC_SC, WMS_HIPO, HIPO_NEJM, UTD("Accidental hypothermia in adults", "accidental hypothermia")])

# ---------------------------------------------------------------- Sıcak çarpması
konu("sicak-carpmasi", "Sıcak çarpması", CH, "WMS 2024 sıcak hastalıkları rehberi",
 ["Sıcak çarpması: çekirdek ısı genellikle > 40 °C + santral sinir sistemi bozukluğu (konfüzyon, nöbet, koma). Terleme olabilir.",
  "Klasik (yaşlı, kronik hasta, sıcak hava dalgası) ve egzersize bağlı (genç, sporcu, asker) iki tipi vardır.",
  "Tedavi hızlı soğutmadır: 'Önce soğut, sonra nakil'; en etkili yöntem soğuk suya daldırma.",
  "Hedef 30 dakika içinde < 39 °C; 38,5-39 °C'de soğutmayı durdur (aşırı soğutmayı önle).",
  "Antipiretikler etkisizdir; dantrolen önerilmez."],
 [
  B("ayirici", "Sıcak hastalıkları", 2,
    tb(["Durum", "Isı", "Bilinç", "Yaklaşım"],
       ["Sıcak ödemi, kramp, senkop", "Normal", "Normal", "Serin ortam, sıvı ve tuz"],
       ["Sıcak bitkinliği", "< 40 °C", "Normal", "Serin ortam, oral/IV sıvı, gözlem"],
       ["Sıcak çarpması", "Genellikle > 40 °C", "Bozuk", "Acil soğutma"],
       refs=["wmsheat24"])),
  B("sogutma", "Soğutma", 3,
    tb(["Yöntem", "Hız (yaklaşık)", "Not"],
       ["Soğuk/buzlu suya daldırma (boyuna kadar)", "0,15-0,35 °C/dk", "Altın standart, özellikle egzersize bağlı"],
       ["Örtü ıslatma (ıslak çarşaf, buz havlu döndürme)", "Orta", "Daldırma yoksa"],
       ["Buharlaştırma (ılık su spreyi + fan)", "0,04-0,08 °C/dk", "Klasik tipte pratik seçenek"],
       ["Buz paketi (boyun, koltuk altı, kasık)", "Düşük", "Tek başına yetersiz; yanaklar, avuç içi ve ayak tabanı daha etkili olabilir"],
       ["Soğuk IV SF", "Yardımcı", "Hacim durumuna göre"],
       refs=["wmsheat24"]),
    li("Rektal veya özofageal ısıyı sürekli veya 5 dakikada bir ölç.",
       "Komplikasyonlar: rabdomiyoliz, AKI, DİK, karaciğer hasarı, hipoglisemi, hiperkalemi.",
       "Titremeyi benzodiazepinle kontrol et.",
       refs=["wmsheat24"])),
  enteresan(
    "Soğuk suya daldırılan sporcularda ölüm neredeyse sıfırdır; ilk 30 dakikada soğutulan egzersiz ilişkili sıcak çarpması hemen her zaman sağkalımla sonuçlanır. Ölüme götüren asıl faktör hipertermide geçen süredir."),
  hatirlatma(
    "> 40 °C + bilinç bozukluğu.",
    "Önce soğut, sonra taşı.",
    "38,5-39 °C'de dur.",
    "Antipiretik yok."),
  sinav(
    "Sıcak çarpmasını sıcak bitkinliğinden ayıran santral sinir sistemi bozukluğudur.",
    "Klasik sıcak çarpmasında terleme olmayabilir, egzersize bağlıda genellikle vardır.",
    "Ayırıcı tanı: NMS, serotonin sendromu, malign hipertermi, tiroid fırtınası, sempatomimetik zehirlenme, sepsis."),
  pratik(
    "Acilde daldırma için ceset torbası veya brandaya buzlu su doldurmak ('taco yöntemi') hızlı ve etkilidir.",
    "Sıcak hava dalgalarında yaşlı hastanın ilaçlarını gözden geçir (diüretik, antikolinerjik, beta bloker, antipsikotik)."),
  vakalar(
    vaka("Kurgu vaka", "Yazın maraton koşan 24 yaşında erkek 35. km'de yere düşmüş; konfüze, rektal ısı 41,6 °C, nabız 140/dk, KB 95/55.",
         "Yaklaşım?",
         "Egzersize bağlı sıcak çarpması: hemen buzlu suya daldır, ısıyı sürekli izle, 39 °C'de çıkar; ardından IV sıvı, glukoz, CK, elektrolit, karaciğer ve koagülasyon tetkikleri.")),
 ],
 [WMS_SICAK, UTD("Severe nonexertional hyperthermia (classic heat stroke) in adults", "heat stroke")])

# ---------------------------------------------------------------- Donma
konu("donma", "Donma (frostbite)", CH, "WMS 2024 donma rehberi",
 ["Donma dokunun donmasıdır; el, ayak, kulak, burun en sık. Önce hipotermiyi ve travmayı tedavi et.",
  "Yeniden donma riski varsa sahada ısıtma; çözülen doku tekrar donarsa hasar artar.",
  "Isıtma: 37-39 °C dolaşan suda 15-30 dakika (doku yumuşayıp kırmızı-mor olana kadar); kuru ısı ve ovma yok.",
  "Ağır donmada (proksimal falankslara uzanan) 24 saat içinde trombolitik (tPA) veya 72 saat içinde iloprost düşün.",
  "Amputasyon kararı haftalar sonra verilir: 'Ocakta donar, temmuzda kesilir.'"],
 [
  B("siniflama", "Sınıflama ve tedavi", 3,
    tb(["Derece (ısıtma sonrası)", "Bulgu", "Sonuç"],
       ["1", "Hiperemi, ödem, bül yok", "Tam iyileşme"],
       ["2", "Berrak bül", "Genellikle iyileşir"],
       ["3", "Hemorajik (kanlı) bül", "Doku kaybı olabilir"],
       ["4", "Kemik ve kasa uzanan, siyanoz, nekroz", "Amputasyon riski yüksek"],
       refs=["wmsfrost24"]),
    li("İbuprofen 12 mg/kg/gün iki doza bölünerek (en çok 2400 mg/gün) [T].",
       "Berrak bülleri boşaltılabilir, hemorajik büllere dokunma; aloe vera jel, gevşek steril pansuman, ödem için ekstremiteyi yükselt.",
       "Ağrı ısıtma sırasında şiddetlidir; opioid ver.",
       "Tetanoz profilaksisi.",
       "Teknesyum kemik sintigrafisi veya MR anjiyografi ağır donmada trombolitik kararına ve canlılığa yardımcı.",
       refs=["wmsfrost24"]),
    uyari("Trombolitik ve iloprost kararı uzmanla; kanama kontrendikasyonlarını gözden geçir. tPA ağır donmada amputasyon oranını azaltabilir [T].")),
  enteresan(
    "Napolyon'un Rusya seferinde ordu cerrahı Baron Larrey, donmuş askerlerin kar ile ovulup ateş başında ısıtılmasının yararsız ve zararlı olduğunu gözlemledi; ateşe en yakın oturanların en çok doku kaybettiğini kaydetti."),
  hatirlatma(
    "Yeniden donma riski varsa ısıtma.",
    "37-39 °C su, 15-30 dk.",
    "Ovma yok.",
    "Ağırda tPA veya iloprost."),
  sinav(
    "Hızlı ısıtma, yavaş ısıtmadan daha iyi sonuç verir.",
    "Siper ayağı (trench foot) donma olmadan soğuk ve ıslağa uzun süre maruziyettir.",
    "Erken amputasyon gereksizdir; demarkasyon 1-3 ay sürebilir."),
  pratik(
    "Isıtma suyunu termometreyle ölç; 'elle sıcak' su yanığa yol açabilir.",
    "Uyuşukluk geçtikten sonra şiddetli ağrı olur; analjeziyi önceden ver."),
  vakalar(
    vaka("Kurgu vaka", "Dağcı, 12 saattir uyuşuk sol ayak parmakları; ısıtma sonrası 4 parmakta proksimal falankslara uzanan hemorajik bül ve siyanoz; olay 14 saat önce.",
         "Yaklaşım?",
         "Derece 3-4 donma: analjezi, ibuprofen, tetanoz, yükseltme; kontrendikasyon yoksa 24 saat içinde tPA (veya 72 saate kadar iloprost) için uzmanla değerlendir; amputasyon kararı demarkasyondan sonra.")),
 ],
 [WMS_DONMA, UTD("Frostbite: Emergency care and prevention", "frostbite treatment")])

# ---------------------------------------------------------------- Boğulma
konu("bogulma", "Boğulma", CH, "ERC 2025 + WMS 2024",
 ["Boğulmada temel sorun hipoksidir; tedavinin özü oksijenasyon ve ventilasyondur.",
  "Arrestte ERC: 5 kurtarıcı solukla başla, sonra 30:2; mümkün olan en erken zamanda oksijen.",
  "Rutin servikal immobilizasyon gerekmez; yalnız dalış, kayma yaralanması, alkol veya travma bulgusu varsa.",
  "Heimlich ile su boşaltmaya çalışma; aspirasyonu artırır.",
  "Tatlı ve tuzlu su arasında klinik fark yoktur; tedavi aynıdır."],
 [
  B("siddet", "Szpilman sınıflaması", 3,
    tb(["Derece", "Bulgu", "Yaklaşım"],
       ["Kurtarma", "Öksürük yok, akciğer normal", "Sahada değerlendir, taburcu"],
       ["1", "Öksürük, akciğer normal", "Dinlenme, ısıtma; genellikle taburcu"],
       ["2", "Bazı alanlarda raller", "Düşük akım oksijen, 6-8 saat gözlem"],
       ["3", "Akciğer ödemi, hipotansiyon yok", "Yüksek akım O₂ / CPAP veya entübasyon, yoğun bakım"],
       ["4", "Akciğer ödemi + hipotansiyon", "Entübasyon, sıvı, vazopresör"],
       ["5", "Solunum arresti", "Ventilasyon"],
       ["6", "Kardiyak arrest", "CPR (5 kurtarıcı solukla başla)"],
       refs=["szpilman", "wmsdrown24"]),
    li("Belirtisiz veya hafif belirtili hasta 4-6 saat gözlem sonrası SpO₂ normal ve akciğer temizse taburcu edilebilir.",
       "Profilaktik antibiyotik ve steroid önerilmez; ateş ve infiltrat sonraki günlerde gelişirse pnömoni tedavisi.",
       "Hipotermiye eşlik edebilir; ısıyı ölç.",
       "PEEP ile koruyucu ventilasyon; ARDS gelişebilir.",
       refs=["wmsdrown24", "erc25sc"])),
  enteresan(
    "Soğuk suda boğulmalarda 'memeli dalış refleksi' ve hızlı hipotermi beyni koruyabilir; özellikle çocuklarda uzun süreli suda kalmaya rağmen iyi nörolojik sonuçlar bildirilmiştir."),
  hatirlatma(
    "Hipoksi asıl sorun.",
    "5 kurtarıcı soluk.",
    "Rutin boyunluk yok.",
    "Profilaktik antibiyotik yok."),
  sinav(
    "Boğulmada arrest kardiyak değil asfiktik kökenlidir; bu yüzden ventilasyon önceliklidir.",
    "Suda kalma süresi > 25 dakika kötü prognoz göstergesidir (soğuk su istisna olabilir)."),
  pratik(
    "Havuz veya denizden getirilen çocukta istismar ve dikkatsizlik değerlendirmesini unutma.",
    "Sığ suya dalış öyküsünde boyun travmasını mutlaka düşün."),
  vakalar(
    vaka("Kurgu vaka", "Denizden çıkarılan 30 yaşında yüzücü, öksürüklü, iki tarafta bazal raller, SpO₂ %89, KB normal.",
         "Derece ve yaklaşım?",
         "Szpilman 3'e yakın (raller, hipoksi): yüksek akım O₂ veya CPAP, akciğer grafisi, izlem; kötüleşirse entübasyon. Antibiyotik rutin verilmez.")),
 ],
 [ERC_SC, WMS_BOGULMA, SZPILMAN, UTD("Drowning (submersion injuries)", "drowning")])

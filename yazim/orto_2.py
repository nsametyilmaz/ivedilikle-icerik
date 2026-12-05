from yazim import *
from kaynakca import UTD
from kaynakca_orto import *
from kaynakca_noro import NICE_MSCC
from kaynakca_enf import TETANOZ

CH = "ortopedi-ve-yumusak-doku"

# ---------------------------------------------------------------- Bel ağrısı
konu("bel-agrisi-ve-kirmizi-bayraklar", "Bel ağrısı ve kırmızı bayraklar", CH, "ACP 2017 + NICE NG59",
 ["Akut bel ağrısının %90'dan fazlası mekanik ve kendini sınırlayıcıdır; kırmızı bayrak yoksa görüntüleme gerekmez.",
  "Kırmızı bayraklar ciddi nedenleri (kauda ekina, kanser, enfeksiyon, kırık, AAA) düşündürür.",
  "Kauda ekina: idrar retansiyonu (veya taşma inkontinansı), eyer anestezisi, iki taraflı siyatik, güçsüzlük: acil MR.",
  "Tedavi: aktif kal, ısı, NSAİİ; kas gevşetici kısa süre. Opioidler ve parasetamol tek başına zayıf etkili; yatak istirahati önerilmez.",
  "Mesane rezidüsü > 200 mL kauda ekina olasılığını artırır; normal rezidü onu dışlamaz."],
 [
  B("bayrak", "Kırmızı bayraklar", 3,
    tb(["Düşündüren", "Bulgular"],
       ["Kauda ekina / kord basısı", "Eyer anestezisi, idrar-gaita bozukluğu, iki taraflı veya ilerleyen nörolojik defisit"],
       ["Malignite", "Kanser öyküsü, kilo kaybı, gece ağrısı, > 50 yaş"],
       ["Enfeksiyon (epidural apse, osteomiyelit)", "Ateş, IV ilaç kullanımı, immünsüpresyon, yakın zamanda girişim veya bakteriyemi"],
       ["Kırık", "Travma, osteoporoz, uzun süreli steroid, ileri yaş"],
       ["Vasküler (AAA, diseksiyon)", "Ani şiddetli ağrı, hipotansiyon, pulsatil kitle, > 50 yaş"],
       ["Aksiyel spondiloartrit", "< 45 yaş, sabah tutukluğu, hareketle azalan ağrı"],
       refs=["niceng59", "acpbel17"]),
    li("Spinal epidural apse: ateş yalnız hastaların yaklaşık yarısında; CRP/ESR yüksekliği ve risk faktörü varsa MR.",
       "Siyatikte düz bacak kaldırma testi duyarlı, çapraz düz bacak kaldırma özgüldür.",
       refs=["acpbel17"])),
  enteresan(
    "Bel ağrısı dünyada engelli yaşanan yılların bir numaralı nedenidir; ancak akut ataklarda hastaların çoğu 6 hafta içinde belirgin düzelir."),
  hatirlatma(
    "Kırmızı bayrak yoksa görüntüleme yok.",
    "Kauda ekina: acil MR.",
    "Aktif kal.",
    "Epidural apseyi unutma."),
  sinav(
    "Kauda ekinanın en duyarlı bulgusu idrar retansiyonudur.",
    "L5 kökü: ayak başparmağı dorsifleksiyonu; S1: aşil refleksi ve plantar fleksiyon."),
  pratik(
    "Kauda ekina şüphesinde perianal his ve anal tonusu muayene et, mesane ultrasonu ile rezidüye bak.",
    "Kanser öyküsü olan hastada yeni bel ağrısını metastaz gibi değerlendir (bkz. Malign spinal kord basısı)."),
  vakalar(
    vaka("Kurgu vaka", "42 yaşında erkek, 3 gündür bel ağrısı, bugün iki bacağa yayılan ağrı, perianal uyuşma ve idrar yapmakta zorluk; rezidü 450 mL.",
         "Yaklaşım?",
         "Kauda ekina sendromu: mesane kateteri, acil lomber MR, beyin cerrahisi; analjezi.")),
 ],
 [ACP_BEL, NICE_BEL, NICE_MSCC, UTD("Evaluation of low back pain in adults", "low back pain red flags")])

# ---------------------------------------------------------------- Gut
konu("gut-ve-psodogut", "Gut ve psödogut", CH, "ACR 2020 gut + EULAR CPPD",
 ["Akut monoartritte septik artrit dışlanana kadar artrosentez; kristal görülmesi enfeksiyonu dışlamaz.",
  "Gut: monosodyum ürat, negatif çift kırılımlı iğne şekilli kristaller; psödogut (CPPD): pozitif zayıf çift kırılımlı eşkenar dörtgen kristaller.",
  "Akut gut tedavisi: NSAİİ, kolşisin (düşük doz) veya steroid; seçim komorbiditeye göre.",
  "Atak sırasında ürat düşürücü (allopurinol) başlanabilir; kullanıyorsa kesme.",
  "Serum ürik asit atakta normal olabilir."],
 [
  B("tedavi", "Akut atak tedavisi", 3,
    tb(["İlaç", "Doz", "Dikkat"],
       ["Kolşisin", "İlk 24 saatte 1 mg, 1 saat sonra 0,5 mg; sonra 0,5 mg günde 1-2 kez", "Böbrek yetmezliği, CYP3A4 / P-gp inhibitörleri (klaritromisin)"],
       ["NSAİİ (naproksen, indometazin)", "Tam doz, 5-7 gün", "Böbrek, GİS kanama, KY"],
       ["Prednizolon", "30-40 mg/gün 5 gün (veya azaltarak)", "Diyabet"],
       ["İntraartiküler steroid", "Büyük eklemde", "Septik artrit dışlandıktan sonra"],
       refs=["acrgout20", "eularcppd"]),
    li("Psödogut tedavisi gutla benzerdir; altta yatan hiperparatiroidi, hemokromatozis, hipomagnezemiyi ara.",
       "Grafide kondrokalsinoz (diz menisküsü, el bileği üçgen fibrokartilaj) CPPD'yi düşündürür.",
       refs=["eularcppd"])),
  enteresan(
    "Gut tarihte 'kralların hastalığı' olarak anılırdı; et, alkol ve şeker zengin diyetle ilişkiliydi. Ürik asit kristalleri ilk kez 17. yüzyılda Leeuwenhoek'in mikroskobuyla görüldü."),
  hatirlatma(
    "Önce septik artriti dışla.",
    "Gut: negatif, iğne.",
    "CPPD: pozitif, eşkenar dörtgen.",
    "Allopurinolü kesme."),
  sinav(
    "Podagra: 1. MTP eklemi gutu.",
    "Psödogut en sık dizde.",
    "Tiazid ve düşük doz aspirin ürik asidi yükseltir."),
  pratik(
    "Kolşisin zehirlenmesi ciddi ve gecikmelidir; yüksek doz rejim önermeyin.",
    "Ateşli monoartritte sinovyal sıvı kültürü ve Gram boyamasını istemeden hastayı gut diye taburcu etme."),
  vakalar(
    vaka("Kurgu vaka", "58 yaşında erkek, gece başlayan sağ ayak başparmağında kızarık, sıcak, çok ağrılı şişlik; ateş yok, kreatinin normal, tiazid kullanıyor.",
         "Tedavi?",
         "Klinik gut (podagra): naproksen veya düşük doz kolşisin ya da prednizolon; tiazidi gözden geçir, poliklinikte ürat düşürücü planı.")),
 ],
 [ACR_GUT, EULAR_CPPD, UTD("Treatment of gout flares", "acute gout treatment")])

# ---------------------------------------------------------------- Tendon
konu("tendon-yaralanmalari", "Tendon yaralanmaları", CH, "AAOS Aşil rehberi + derlemeler",
 ["Eldeki kesilerde her tendonu tek tek ve dirence karşı muayene et; kısmi kesiler hareketi koruyabilir.",
  "Fleksör tendon kesisi (özellikle zon II, 'kimsenin bölgesi'): el cerrahisi; acilde deri kapatılıp atel.",
  "Ekstansör tendon kesileri bazen acilde onarılabilir (zon IV-VI, deneyimliyse) [T].",
  "Çekiç parmak (mallet finger): DİF ekstansiyon ateli 6-8 hafta, sürekli; atel çıkarılırsa süre baştan başlar.",
  "Aşil tendon yırtığı: Thompson testi; konservatif (fonksiyonel ortez) ve cerrahi tedavi benzer sonuç verir, karar ortopediyle."],
 [
  B("tablo", "Sık yaralanmalar", 3,
    tb(["Yaralanma", "Muayene", "Acilde"],
       ["Fleksör digitorum profundus (FDP)", "PİF tutulurken DİF fleksiyonu", "Atel, 1 hafta içinde el cerrahisi"],
       ["Fleksör digitorum süperfisialis (FDS)", "Diğer parmaklar ekstansiyonda tutulurken PİF fleksiyonu", "Atel, el cerrahisi"],
       ["Jersey finger (FDP avülsiyonu)", "Yüzük parmağı DİF fleksiyonu yok", "Erken cerrahi (7-10 gün)"],
       ["Çekiç parmak", "DİF aktif ekstansiyon yok", "DİF ekstansiyon ateli (PİF serbest)"],
       ["Butonniere", "PİF fleksiyon, DİF hiperekstansiyon (gecikmiş)", "PİF ekstansiyon ateli"],
       ["Aşil yırtığı", "Thompson pozitif, palpe edilen boşluk", "Ekin pozisyonunda atel (equinus), ortopedi"],
       ["Kuadriseps / patellar tendon", "Düz bacak kaldıramıyor", "Ekstansiyonda atel, ortopedi (erken cerrahi)"],
       refs=["ashil"]),
    li("Florokinolon ve steroid kullanımı tendon yırtığı riskini artırır.",
       "Aşil yırtığının yaklaşık %20'si ilk başvuruda kaçırılır; yürüyebiliyor olması yırtığı dışlamaz.",
       refs=["ashil"])),
  enteresan(
    "Aşil tendonu vücudun en güçlü tendonudur ve koşarken vücut ağırlığının 10-12 katı yük taşır; buna karşın orta kısmının kanlanması zayıf olduğu için yırtıkların çoğu kalkaneusun 2-6 cm üstünde olur."),
  hatirlatma(
    "Her tendonu tek tek test et.",
    "Fleksör: el cerrahisi.",
    "Çekiç parmak: kesintisiz atel.",
    "Thompson testi."),
  sinav(
    "Zon II fleksör tendon yaralanması en kötü prognozlu bölgedir.",
    "Jersey finger en sık yüzük parmağında.",
    "Butonniere: santral kayma (central slip) yaralanması."),
  pratik(
    "Cam kesisinde grafi ile yabancı cisim ara; tendon muayenesini yarayı açıp doğrudan görerek de yap.",
    "Çekiç parmakta kemik avülsiyonu varsa grafi çek; büyük fragman ve subluksasyonda el cerrahisi."),
  vakalar(
    vaka("Kurgu vaka", "40 yaşında erkek, haftasonu basketbolda ani 'arkadan tekme yemiş' hissi; topallayarak yürüyor, Thompson testi pozitif.",
         "Yaklaşım?",
         "Akut Aşil yırtığı: ekin pozisyonunda atel, koltuk değneği, yük verme yok, ortopedi ile konservatif veya cerrahi kararı; DVT riski konuşulmalı.")),
 ],
 [ASIL, UTD("Flexor tendon injury of the hand", "flexor tendon injury")])

# ---------------------------------------------------------------- Yara bakımı
konu("yara-bakimi-ve-sutur", "Yara bakımı ve sütür", CH, "AFP 2017 + sistematik derlemeler",
 ["İrigasyon temiz musluk suyu veya SF ile yapılabilir; enfeksiyon oranı farkı yoktur. Hacim önemli (yaklaşık 50-100 mL/cm).",
  "Kapatma zamanı: çoğu yara 18-24 saat içinde güvenle kapatılabilir; yüz ve saçlı deri daha geç bile kapatılabilir.",
  "Temiz basit yaralarda profilaktik antibiyotik gerekmez; ısırık, el yarası, ağır kirlenme ve açık kırık istisnadır.",
  "Steril eldiven yerine temiz eldiven basit yaralarda enfeksiyonu artırmaz.",
  "Parmak ve burunda adrenalinli lidokain güvenlidir."],
 [
  B("la", "Lokal anestezik dozu", 3,
    formul("la", "Lokal anestezik üst doz",
           [gir("kg", "Ağırlık", "kg", 70, 3, 150, 1), gir("kons", "Lidokain konsantrasyonu", "%", 1, 0.5, 2, 0.5), gir("adr", "Adrenalin (0 yok, 1 var)", "", 0, 0, 1, 1)],
           [cik("Üst doz", "adr == 1 ? min(7*kg, 500) : min(4.5*kg, 300)", "mg", 0),
            cik("En çok hacim", "(adr == 1 ? min(7*kg, 500) : min(4.5*kg, 300)) / (kons*10)", "mL", 0)],
           note="Lidokain: adrenalinsiz 4,5 mg/kg (en çok 300 mg), adrenalinli 7 mg/kg (en çok 500 mg). %1 = 10 mg/mL. Bupivakain: 2 mg/kg (adrenalinli 3 mg/kg) [T]."),
    li("Ağrıyı azaltmak: tamponlama (lidokaine 1/10 sodyum bikarbonat), ısıtma, ince iğne, yavaş ve yara kenarından enjeksiyon.",
       refs=["yarabmj"])),
  B("sutur", "Sütür seçimi ve alınma zamanı", 2,
    tb(["Bölge", "Sütür", "Alınma"],
       ["Yüz", "6/0 monoflaman", "5 gün"],
       ["Saçlı deri", "Zımba veya 4/0; saç düğümü (hair apposition)", "7-10 gün"],
       ["Gövde, kol", "4/0", "7-10 gün"],
       ["El", "4/0-5/0", "10-14 gün"],
       ["Bacak, eklem üstü", "4/0", "10-14 gün"],
       ["Çocukta yüz ve basit yara", "Doku yapıştırıcısı veya emilebilir sütür", ""],
       refs=["yarabmj"]),
    li("Tetanoz profilaksisini her yarada kontrol et (bkz. Enfeksiyon bölümü).",
       "Yabancı cisim şüphesinde grafi (cam çoğu zaman görünür) veya ultrason.",
       refs=["yarabmj", "cdctet"])),
  enteresan(
    "Musluk suyunun steril SF kadar güvenli olduğu birçok randomize çalışma ve Cochrane derlemesiyle gösterildi; sütür için 'altın saat' kavramı ise çoğu yarada artık geçerli değil."),
  hatirlatma(
    "Bol irigasyon.",
    "Lidokain: 4,5 / 7 mg/kg.",
    "Basit yaraya antibiyotik yok.",
    "Tetanozu kontrol et."),
  sinav(
    "Vermilyon sınırını geçen dudak yarasında ilk sütür vermilyon sınırına konur.",
    "Kaş traş edilmez (tekrar uzamayabilir, kenar kaybolur)."),
  pratik(
    "Çocukta yüz yarasında doku yapıştırıcısı hızlı ve ağrısızdır; gerilimli yerlerde kullanma.",
    "Taburcu ederken yara bakımı, yıkama zamanı ve enfeksiyon belirtilerini yaz."),
  vakalar(
    vaka("Kurgu vaka", "70 kg erkek, önkolda 8 cm temiz kesi, 6 saat önce; %1 lidokain adrenalinsiz kullanılacak.",
         "En fazla ne kadar lidokain?",
         "4,5 × 70 = 315 mg, üst sınır 300 mg: %1 lidokainden en çok 30 mL. Bol irigasyon, 4/0 sütür, 10 günde alma, tetanoz kontrolü.")),
 ],
 [YARA, YARA_ZAMAN, TETANOZ, UTD("Skin laceration repair with sutures", "laceration repair")])

# ---------------------------------------------------------------- Amputasyon
konu("amputasyon", "Travmatik amputasyon ve replantasyon", CH, "Derlemeler",
 ["Önce yaşam: kanama kontrolü (doğrudan bası, turnike), ATLS yaklaşımı.",
  "Ampute parça: SF ile nemlendirilmiş gazlı beze sar, temiz poşete koy, poşeti buzlu suya yerleştir; doğrudan buza temas yok.",
  "Soğuk iskemi süresi: parmak 12-24 saat, kas içeren proksimal parça yaklaşık 6 saat [T].",
  "Replantasyon için güçlü adaylar: başparmak, çoklu parmak, el bileği ve önkol (özellikle temiz kesi), çocukta hemen her parça.",
  "Profilaktik antibiyotik (sefazolin), tetanoz, analjezi; replantasyon merkezine erken haber."],
 [
  B("karar", "Replantasyon kararı", 3,
    tb(["Lehte", "Aleyhte"],
       ["Başparmak", "Ezilme veya avülsiyon ile yaygın hasar"],
       ["Çoklu parmak", "Tek parmak (özellikle zon II, işaret veya serçe) [T]"],
       ["El, bilek, önkol seviyesi", "Uzun sıcak iskemi"],
       ["Çocuk", "Ciddi komorbidite, çoklu travma"],
       ["Temiz (giyotin) kesi", "Kirli, kontamine yara"],
       refs=["replant"]),
    li("Güdüğü SF ile yıka, nemli gazlı bezle kapat, yükselt; damar klemplemekten kaçın.",
       "Parsiyel amputasyonda parçayı hizalı atelle, soğuk paket dışarıdan.",
       "Son kararı replantasyon cerrahı verir; hastaya beklentiyi acilde vaat etme.",
       refs=["replant"])),
  enteresan(
    "İlk başarılı kol replantasyonu 1962'de Boston'da 12 yaşındaki bir çocukta yapıldı; mikrocerrahinin gelişimiyle bugün parmak ucu replantasyonu bile mümkün."),
  hatirlatma(
    "Önce kanama.",
    "Nemli gazlı bez + poşet + buzlu su.",
    "Doğrudan buz yok.",
    "Erken replantasyon merkezi."),
  sinav(
    "Ampute parça doğrudan buza konursa donma hasarı olur.",
    "Kas içeren parçalar iskemiye daha duyarlıdır."),
  pratik(
    "112 veya sevk eden ekibe parçanın nasıl taşınacağını telefonda tarif et.",
    "Parmak ucu amputasyonlarının çoğu (kemik açıkta değilse) sekonder iyileşmeyle iyi sonuç verir."),
  vakalar(
    vaka("Kurgu vaka", "Marangoz, testereyle başparmağını proksimal falanks seviyesinden kesmiş; parça kuru kağıt havluda getirilmiş, 1 saat önce.",
         "Yaklaşım?",
         "Güdükte kanama kontrolü, parçayı SF ile nemli gazlı beze sar, poşet ve buzlu suya koy; sefazolin, tetanoz, analjezi; replantasyon merkezine hemen haber (başparmak güçlü endikasyon).")),
 ],
 [REPLANT, UTD("Overview of finger, hand, and wrist fractures", "digit amputation replantation")])

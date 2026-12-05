from yazim import *
from kaynakca import UTD
from kaynakca_derm import *
from kaynakca_kbb import EAACI_URT

CH = "dermatoloji"

# ---------------------------------------------------------------- Nekrotizan fasiit
konu("nekrotizan-fasiit-ayirici-tanisi", "Nekrotizan fasiit ayırıcı tanısı", CH, "LRINEC (Wong 2004) + meta-analiz 2019",
 ["Erken bulgu: muayeneyle orantısız şiddetli ağrı; eritemin sınırlarını aşan sertlik ve hassasiyet, hızlı ilerleme, sistemik toksisite.",
  "Geç bulgular: bül, morarma, deri nekrozu, krepitasyon, his kaybı (sinir hasarı).",
  "LRINEC skoru duyarlı değildir (yaklaşık %68); düşük skor tanıyı dışlamaz. Klinik şüphe cerrahi eksplorasyon için yeterlidir.",
  "BT'de fasya boyunca gaz veya sıvı destekler; görüntüleme cerrahiyi geciktirmemelidir.",
  "Tedavi: acil cerrahi debridman + geniş spektrumlu antibiyotik (karbapenem veya piperasilin-tazobaktam + vankomisin/linezolid + klindamisin)."],
 [
  B("lrinec", "LRINEC skoru", 3,
    formul("lrinec", "LRINEC",
           [gir("crp", "CRP", "mg/L", 160, 0, 600, 1), gir("wbc", "Lökosit", "×10³/mm³", 18, 0, 80, 0.1),
            gir("hb", "Hemoglobin", "g/dL", 12, 3, 20, 0.1), gir("na", "Sodyum", "mmol/L", 133, 100, 170, 1),
            gir("kr", "Kreatinin", "mg/dL", 1.2, 0.1, 15, 0.1), gir("glu", "Glukoz", "mg/dL", 150, 20, 1000, 1)],
           [cik("LRINEC", "(crp >= 150 ? 4 : 0) + (wbc > 25 ? 2 : (wbc >= 15 ? 1 : 0)) + (hb < 11 ? 2 : (hb <= 13.5 ? 1 : 0)) + (na < 135 ? 2 : 0) + (kr > 1.6 ? 2 : 0) + (glu > 180 ? 1 : 0)", "puan", 0)],
           note="≤ 5 düşük, 6-7 orta, ≥ 8 yüksek risk. Düşük skor nekrotizan enfeksiyonu dışlamaz; klinik şüphede cerrahi."),
    tb(["Durum", "İpucu"],
       ["Selülit", "Sınırlı eritem, ağrı orantılı, yavaş"],
       ["Nekrotizan fasiit", "Orantısız ağrı, sertlik, bül, hızlı ilerleme, şok"],
       ["Gazlı gangren (Clostridium)", "Travma veya cerrahi sonrası, krepitasyon, bronz renk"],
       ["Fournier gangreni", "Perine ve genital bölge (bkz. Renal/üroloji)"],
       ["Piyomiyozit", "Kas içi apse, USG/MR"],
       refs=["lrinec", "nfma"]),
    li("'Parmak testi': lokal anestezi altında küçük kesi; fasyanın parmakla kolayca ayrılması, 'bulaşık suyu' sıvı ve kanamama tanıyı destekler (cerrahla).",
       "Tip 1 polimikrobiyal (diyabet, perine); tip 2 grup A streptokok (genç, sağlıklı, travma) — toksik şok olabilir; klindamisin toksin üretimini baskılar.",
       refs=["nfma"])),
  enteresan(
    "Medyada 'et yiyen bakteri' olarak anılan grup A streptokok aslında dokuyu yemez; salgıladığı toksin ve enzimler fasya boyunca hızla yayılan doku ölümüne yol açar."),
  hatirlatma(
    "Orantısız ağrı.",
    "LRINEC dışlamaz.",
    "Cerrahi gecikmesin.",
    "Antibiyotiğe klindamisin ekle."),
  sinav(
    "Ölümün en güçlü belirleyicisi cerrahi debridmandaki gecikmedir.",
    "Vibrio vulnificus: deniz suyu veya çiğ deniz ürünü + karaciğer hastalığı."),
  pratik(
    "Selülit tanısıyla taburcu edilecek hastada ağrı şiddetini ve sınırları kalemle işaretleyip saatlik takip et.",
    "Şüphede genel cerrahi veya plastik cerrahiyi erken çağır; görüntülemeyi beklerken antibiyotiği başlat."),
  vakalar(
    vaka("Kurgu vaka", "Diyabetik 55 yaşında erkek, bacağında 1 gündür çok şiddetli ağrı, hafif eritem; nabız 118, KB 95/60; CRP 220, lökosit 24, Hb 12, Na 131, kreatinin 1,9, glukoz 310.",
         "LRINEC ve yaklaşım?",
         "LRINEC = 4 + 1 + 1 + 2 + 2 + 1 = 11 (yüksek): sepsis tedavisi, meropenem + vankomisin + klindamisin, acil cerrahi eksplorasyon ve debridman.")),
 ],
 [LRINEC, NF_MA, UTD("Necrotizing soft tissue infections", "necrotizing fasciitis")])

# ---------------------------------------------------------------- Peteşi ve purpura
konu("petesi-ve-purpura", "Peteşi ve purpura", CH, "NICE NG240 (2024)",
 ["Peteşi (< 2 mm) ve purpura (> 2 mm) basmakla solmaz (cam bardak testi).",
  "Ateş + solmayan döküntü: aksi kanıtlanana kadar meningokoksemi; hemen IV/IM seftriakson (erişkin 2 g, çocuk 80 mg/kg), kültürü bekleme.",
  "Ateşsiz peteşi: ITP, lösemi, TTP, DİK, vaskülit, ilaç (antikoagülan, antiagregan) ve trombosit fonksiyon bozukluğunu düşün.",
  "Yalnız süperior vena kava bölgesinde (yüz, boyun, göğüs üstü) peteşi: öksürük, kusma veya ıkınma (Valsalva) sonrası olabilir; iyi görünümlü çocukta gözlem yeterli olabilir.",
  "IgA vasküliti (Henoch-Schönlein): bacak ve kalçada palpabl purpura, eklem ağrısı, karın ağrısı, böbrek tutulumu; trombosit normal."],
 [
  B("tablo", "Ayırıcı tanı", 3,
    tb(["Durum", "İpucu", "İlk adım"],
       ["Meningokoksemi", "Ateş, hızla yayılan purpura, toksik görünüm", "Seftriakson, sıvı, sepsis tedavisi"],
       ["ITP", "İyi görünüm, izole trombositopeni", "Hemogram, yayma"],
       ["Lösemi", "Solukluk, kemik ağrısı, organomegali", "Hemogram, yayma, hematoloji"],
       ["IgA vasküliti", "Bacak/kalça palpabl purpura, trombosit normal", "İdrar tahlili, KB"],
       ["TTP/HÜS", "Anemi, trombositopeni, şistosit, böbrek", "Hematoloji (bkz. TTP/HÜS)"],
       ["DİK", "Septik, kanama", "Koagülasyon (bkz. DİK)"],
       ["Purpura fulminans", "Ekstremitede hızla genişleyen nekrotik purpura", "Sepsis + DİK tedavisi"],
       refs=["niceng240"]),
    li("Ateşli peteşili çocukta hemogram, CRP, koagülasyon, kan kültürü ve meningokok PCR; iyi görünse bile 4-6 saat gözlem önerilir.",
       refs=["niceng240"])),
  enteresan(
    "Cam bardak testi 1990'larda İngiltere'de bir annenin önerisiyle kamuoyu kampanyasına dönüştü; ebeveynlere solmayan döküntüyü fark etmeyi öğreterek meningokok hastalığında erken başvuruyu artırmayı amaçladı."),
  hatirlatma(
    "Solmayan döküntü + ateş = meningokok.",
    "Hemen seftriakson.",
    "Ateşsizse trombositi kontrol et.",
    "IgA vasküliti: trombosit normal."),
  sinav(
    "Meningokoksemide döküntü erken dönemde makülopapüler olabilir.",
    "Waterhouse-Friderichsen: meningokoksemide adrenal kanama."),
  pratik(
    "Döküntüyü kalemle işaretle, saatlik takip et; yayılıyorsa ciddi kabul et.",
    "Meningokok temaslılarına kemoprofilaksi (siprofloksasin 500 mg tek doz veya rifampisin) planla."),
  vakalar(
    vaka("Kurgu vaka", "3 yaşında, 6 saattir ateş ve halsizlik; bacaklarda solmayan peteşiler, kapiller dolum 4 sn, nabız 170.",
         "Yaklaşım?",
         "Meningokoksemi şüphesi: hemen seftriakson 80 mg/kg IV/IO, 10 mL/kg sıvı bolusları, kan kültürü (bekletmeden), sepsis tedavisi, çocuk yoğun bakım; temaslılara profilaksi.")),
 ],
 [NICE_MEN, UTD("Approach to the child with bleeding symptoms", "non-blanching rash fever")])

# ---------------------------------------------------------------- Herpes zoster
konu("herpes-zoster", "Herpes zoster", CH, "Cohen 2013 (NEJM)",
 ["Tek taraflı, dermatomal, ağrılı veziküler döküntü; döküntüden önce günlerce ağrı olabilir (göğüs ağrısı, akut karın sanılabilir).",
  "Antiviral 72 saat içinde (veya yeni lezyon çıkıyorsa daha sonra da): valasiklovir 1 g günde 3 kez 7 gün veya asiklovir 800 mg günde 5 kez.",
  "Oftalmik zona (trigeminal V1): burun ucunda lezyon (Hutchinson işareti) göz tutulumunu düşündürür; göz hekimi.",
  "Yaygın veya bağışıklığı baskılanmış hastada: IV asiklovir 10 mg/kg 8 saatte bir.",
  "Lezyonlar kabuklanana kadar bulaşıcıdır (suçiçeği geçirmemiş gebe, yenidoğan, immünsüprese kişilere)."],
 [
  B("ozel", "Özel durumlar", 2,
    tb(["Durum", "Not"],
       ["Ramsay Hunt", "Kulak kepçesi veziküleri + periferik fasiyal paralizi ± işitme kaybı: antiviral + steroid, KBB"],
       ["Dissemine zoster", "> 3 dermatom veya yaygın: IV asiklovir, izolasyon"],
       ["Böbrek yetmezliği", "Asiklovir/valasiklovir dozunu ayarla (nörotoksisite)"],
       ["Postherpetik nevralji", "Gabapentin/pregabalin, trisiklik; aşı ile önleme"],
       refs=["zonanejm"])),
  enteresan(
    "Zona, çocuklukta geçirilen suçiçeği virüsünün sinir ganglionlarında on yıllarca uykuda kaldıktan sonra uyanmasıdır; yaşam boyu risk yaklaşık üçte birdir."),
  hatirlatma(
    "72 saat içinde antiviral.",
    "Hutchinson işareti: göz.",
    "İmmünsüpresede IV.",
    "Böbreğe göre doz."),
  sinav(
    "Hutchinson işareti nazosiliyer sinir tutulumunu gösterir.",
    "Rekombinant zoster aşısı (Shingrix) 50 yaş üstünde önerilir."),
  pratik(
    "Tek taraflı göğüs ağrısında deriye bak; döküntü sonradan çıkabilir.",
    "Ağrıyı ciddiye al; yeterli analjezi postherpetik nevralji riskini azaltabilir."),
  vakalar(
    vaka("Kurgu vaka", "70 yaşında kadın, 2 gündür sağ alında ve burun ucunda veziküller, sağ gözde kızarıklık.",
         "Yaklaşım?",
         "Oftalmik zona (Hutchinson pozitif): valasiklovir 1 g günde 3 kez 7 gün, analjezi, aynı gün göz hekimi.")),
 ],
 [ZONA, UTD("Treatment of herpes zoster in the immunocompetent host", "herpes zoster ophthalmicus")])

# ---------------------------------------------------------------- Uyuz ve bit
konu("uyuz-ve-bit", "Uyuz ve bit", CH, "IUSTI 2017 + AAP 2022",
 ["Uyuz: geceleri artan yoğun kaşıntı, parmak araları, el bilekleri, koltuk altı, genital bölgede papüller ve tüneller; aile bireylerinde benzer kaşıntı.",
  "Tedavi: permetrin %5 krem tüm vücuda (çene altından ayak tabanına, bebekte saçlı deri dahil), 8-12 saat sonra yıka; 7-14 gün sonra tekrar.",
  "Alternatif: oral ivermektin 200 µg/kg, 1. ve 8. gün (15 kg altında ve gebelikte önerilmez).",
  "Tüm temaslılar aynı anda tedavi edilir; çarşaf ve giysiler 60 °C'de yıkanır veya 72 saat kapalı poşette bekletilir.",
  "Baş biti: permetrin %1 veya dimetikon, 7-10 gün sonra tekrar; ince dişli tarakla ıslak tarama."],
 [
  B("tablo", "Özet", 2,
    tb(["Durum", "Tedavi"],
       ["Klasik uyuz", "Permetrin %5, 1 hafta sonra tekrar; temaslılar"],
       ["Kabuklu (Norveç) uyuzu", "Permetrin + ivermektin (birden çok doz), izolasyon; immünsüprese ve yaşlıda"],
       ["Baş biti", "Permetrin %1 veya dimetikon, 7-10 günde tekrar"],
       ["Kasık biti", "Permetrin %1; partner tedavisi, CYBE taraması"],
       refs=["iustiuyuz", "aapbit22"]),
    li("Tedaviden sonra kaşıntı 2-4 hafta sürebilir; tedavi başarısızlığı değildir. Antihistaminik ve nemlendirici öner.",
       refs=["iustiuyuz"])),
  enteresan(
    "Uyuz akarı Sarcoptes scabiei deride günde 2-3 mm tünel kazar; ortalama bir hastada vücutta yalnızca 10-15 dişi akar vardır ama kaşıntı alerjik bir tepkidir ve ilk enfestasyondan 3-6 hafta sonra başlar."),
  hatirlatma(
    "Gece kaşıntısı.",
    "Permetrin, 1 hafta sonra tekrar.",
    "Temaslılar birlikte.",
    "Kaşıntı haftalarca sürebilir."),
  sinav(
    "Kabuklu uyuz çok bulaşıcıdır ve kaşıntı az olabilir.",
    "Uyuz kurumlarda (huzurevi) salgın yapar."),
  pratik(
    "Acilde uyuz şüphesinde dermatoskop yoksa mürekkep testi ile tünel görülebilir.",
    "Huzurevinden gelen kaşıntılı yaşlıda kabuklu uyuz ve salgını düşün."),
  vakalar(
    vaka("Kurgu vaka", "Yurtta kalan 20 yaşında öğrenci, 3 haftadır geceleri artan kaşıntı; parmak aralarında papüller ve ince tüneller; oda arkadaşında da kaşıntı.",
         "Tedavi?",
         "Uyuz: permetrin %5, 1 hafta sonra tekrar; oda arkadaşları aynı gün tedavi; çarşaf ve giysiler 60 °C'de yıkanır; kaşıntı için antihistaminik.")),
 ],
 [IUSTI_UYUZ, AAP_BIT, UTD("Scabies: Management", "scabies treatment")])

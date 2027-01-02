from yazim import *
from kaynakca import UTD
from kaynakca_gir import *
from kaynakca_brady import HERSH

CH = "analjezi-sedasyon-girisimler"

# ---------------------------------------------------------------- Parasentez
konu("parasentez", "Parasentez", CH, "AASLD 2021",
 ["Tanısal parasentez: yeni asit, siroz hastasında ateş, karın ağrısı, ensefalopati, AKI veya GİS kanama ile yatış (SBP taraması).",
  "SBP: asit nötrofil (PMN) ≥ 250/mm³; seftriakson veya sefotaksim + albümin (1. gün 1,5 g/kg, 3. gün 1 g/kg).",
  "Koagülopati (INR yüksekliği) ve trombositopeni rutin olarak ürün gerektirmez; DİK veya belirgin fibrinoliz istisna.",
  "Büyük hacimli parasentezde (> 5 L) çekilen her litre için 6-8 g albümin.",
  "USG ile sol alt kadranda, epigastrik damarların lateralinde; Z-tekniği sızıntıyı azaltır."],
 [
  B("hesap", "Hesaplar", 3,
    formul("asit", "SAAG ve albümin",
           [gir("sal", "Serum albümin", "g/dL", 2.8, 0.5, 6, 0.1), gir("aal", "Asit albümin", "g/dL", 0.9, 0, 5, 0.1), gir("litre", "Çekilen hacim", "L", 6, 0, 20, 0.5)],
           [cik("SAAG", "sal - aal", "g/dL", 1),
            cik("Portal hipertansiyon (SAAG ≥ 1,1)", "sal - aal >= 1.1 ? 1 : 0", "1 = evet", 0),
            cik("Albümin (> 5 L ise 8 g/L)", "litre > 5 ? 8*litre : 0", "g", 0)],
           note="SAAG ≥ 1,1: portal hipertansiyon (siroz, KY, Budd-Chiari). < 1,1: peritoneal karsinomatoz, tüberküloz, pankreatit, nefrotik sendrom."),
    tb(["Test", "Neden"],
       ["Hücre sayımı + ayırıcı", "SBP (PMN ≥ 250)"],
       ["Albümin, total protein", "SAAG, sekonder peritonit"],
       ["Kültür (kan kültürü şişesine yatak başında)", "Etken"],
       ["Glukoz, LDH, amilaz, sitoloji", "Seçilmiş"],
       refs=["aaslda21"])),
  enteresan(
    "Asit sıvısını kan kültürü şişesine yatak başında ekmek kültür pozitifliğini yaklaşık %50'den %80'e çıkarır."),
  hatirlatma(
    "Her siroz yatışında tanısal parasentez.",
    "PMN ≥ 250 = SBP.",
    "> 5 L: albümin 6-8 g/L.",
    "INR rutin düzeltilmez."),
  sinav(
    "SBP en sık E. coli, Klebsiella ve streptokoklarla.",
    "Sekonder peritonit: çoklu organizma, glukoz düşük, LDH ve protein yüksek."),
  pratik(
    "İğne giriş yerini USG ile seç; distandü barsak ve damarlardan kaçın.",
    "Parasentez sonrası sızıntıda tek bir dikiş veya basınçlı pansuman."),
  vakalar(
    vaka("Kurgu vaka", "Sirozlu hasta, karın ağrısı ve ateş; asit PMN 620/mm³, serum albümin 2,8, asit albümin 0,9.",
         "Yaklaşım?",
         "SAAG 1,9 (portal hipertansiyon), SBP: seftriakson 2 g/gün + albümin 1,5 g/kg (1. gün) ve 1 g/kg (3. gün); kültür sonuçlarını izle.")),
 ],
 [AASLD_ASIT, UTD("Diagnostic and therapeutic abdominal paracentesis", "paracentesis")])

# ---------------------------------------------------------------- Torasentez
konu("torasentez", "Torasentez", CH, "BTS 2023 + Light ölçütleri",
 ["Endikasyon: tanı (yeni efüzyon), semptomatik büyük efüzyonun boşaltılması.",
  "USG eşliğinde yap (pnömotoraks ve organ yaralanması azalır).",
  "Tek seferde 1-1,5 L'den fazla boşaltma veya göğüs ağrısı, öksürük olursa dur (yeniden genişleme ödemi).",
  "Light ölçütleriyle transüda-eksüda ayrımı yapılır.",
  "Ampiyem veya pH < 7,2 parapnömonik efüzyonda göğüs tüpü."],
 [
  B("light", "Light ölçütleri", 3,
    formul("light", "Light ölçütleri",
           [gir("pp", "Plevra sıvısı protein", "g/dL", 4, 0, 10, 0.1), gir("sp", "Serum protein", "g/dL", 6.5, 2, 12, 0.1),
            gir("pl", "Plevra sıvısı LDH", "U/L", 300, 0, 5000, 1), gir("sl", "Serum LDH", "U/L", 250, 50, 5000, 1),
            gir("ul", "Serum LDH üst sınırı", "U/L", 250, 100, 500, 1)],
           [cik("Protein oranı", "pp/sp", "", 2), cik("LDH oranı", "pl/sl", "", 2),
            cik("Eksüda (1 = evet)", "((pp/sp > 0.5 ? 1 : 0) + (pl/sl > 0.6 ? 1 : 0) + (pl > 0.67*ul ? 1 : 0)) > 0 ? 1 : 0", "", 0)],
           note="Herhangi biri pozitifse eksüda. Diüretik alan KY hastasında yanlış eksüda olabilir: serum-plevra albümin farkı > 1,2 g/dL transüdayı destekler."),
    tb(["Transüda", "Eksüda"],
       ["Kalp yetmezliği", "Parapnömonik, ampiyem"],
       ["Siroz (hepatik hidrotoraks)", "Malignite"],
       ["Nefrotik sendrom", "Tüberküloz"],
       ["Hipoalbüminemi", "PE, pankreatit, otoimmün"],
       refs=["light", "btspl23"])),
  enteresan(
    "Richard Light'ın 1972'de tanımladığı ölçütler 50 yıldır neredeyse değişmeden kullanılıyor; duyarlılığı yaklaşık %98, ama özgüllüğü daha düşük."),
  hatirlatma(
    "USG eşliği.",
    "1-1,5 L'de dur.",
    "Light ölçütleri.",
    "pH < 7,2: tüp."),
  sinav(
    "Hepatik hidrotoraks en sık sağ taraftadır.",
    "Tüberküloz efüzyonunda ADA yüksek ve lenfosit baskın."),
  pratik(
    "Hasta oturur, öne eğik, kollar masaya dayalı; arka aksiller hatta kotun üst kenarından gir.",
    "Kan gazı şırıngasına sıvı alıp pH ölç (havayla temas etmeden)."),
  vakalar(
    vaka("Kurgu vaka", "Pnömoni ile yatan hasta, sağ efüzyon; plevra pH 7,05, glukoz 30 mg/dL, Gram boyamada bakteri.",
         "Yaklaşım?",
         "Komplike parapnömonik efüzyon / ampiyem: göğüs tüpü drenajı, antibiyotik, göğüs hastalıkları; gerekirse intraplevral fibrinolitik + DNaz.")),
 ],
 [LIGHT, BTS_PL, UTD("Thoracentesis", "thoracentesis Light criteria")])

# ---------------------------------------------------------------- Kardiyoversiyon
konu("kardiyoversiyon", "Kardiyoversiyon", CH, "AHA 2025 ALS + ESC 2024 AF",
 ["Senkronize kardiyoversiyon: nabızlı ve instabil taşiaritmide (hipotansiyon, şok, iskemi, akut KY, bilinç bozukluğu) acil.",
  "Senkronizasyon R dalgasına kilitlenir; T dalgasında şok VF tetikleyebilir. Her şoktan önce senkron modu kontrol et.",
  "AF ve flutterde stabil hasta: süre kesin < 24 saat ise kardiyoversiyon ya da bekle-gör; ≥ 24 saat veya bilinmiyorsa önce 3 hafta antikoagülan veya TÖE (ESC 2024).",
  "Ped yerleşimi: ön-arka veya ön-yan; AF'de belirgin fark yok. Enerji ve ped teması daha önemli.",
  "Sedasyon: propofol veya etomidat, düşük doz; havayolu hazırlığı."],
 [
  B("enerji", "Başlangıç enerjileri (bifazik)", 3,
    tb(["Ritim", "Başlangıç", "Not"],
       ["AF", "≥ 200 J", "Başarısızsa en yüksek enerji, ped üstüne bastır"],
       ["Atriyal flutter", "≤ 100 J (ESC 2019) veya 200 J (AHA 2025)", "İkisi de kabul edilir"],
       ["SVT", "70-120 J (ERC 2025) veya 50-100 J", "AHA 2025: cihazın önerdiği; bilinmiyorsa en yüksek. Pratikte 100 J"],
       ["Monomorfik VT (nabızlı)", "120-150 J (ERC 2025)", "Artırarak. UpToDate 100 J ile başlar"],
       ["Polimorfik VT, VF", "Senkronize değil: defibrilasyon (200 J veya üretici önerisi)", ""],
       refs=["aha25als2", "escaf24"]),
    li("Digoksin toksisitesinde kardiyoversiyondan kaçın (VF riski) veya düşük enerjiyle.",
       "Pacemaker veya ICD'li hastada pedleri cihazdan en az 8 cm uzağa yerleştir, sonra cihaz kontrolü.",
       refs=["aha25als2"])),
  enteresan(
    "Bernard Lown 1962'de doğru akım ve R dalgasıyla senkronizasyonu kullanarak güvenli kardiyoversiyonu tanımladı; önceki alternatif akım cihazları sıklıkla VF'ye yol açıyordu."),
  hatirlatma(
    "İnstabil + nabız = senkronize şok.",
    "Her şokta senkronu kontrol et.",
    "AF ve flutter: 24 saat sorusu, 3 hafta önce, 4 hafta sonra.",
    "Ön-arka pedler."),
  sinav(
    "Polimorfik VT'de senkronizasyon güvenilir değildir; defibrilasyon yapılır.",
    "Kardiyoversiyon sonrası en az 4 hafta antikoagülasyon (AF'de)."),
  pratik(
    "Bazı defibrilatörler şoktan sonra senkron modundan çıkar; tekrar şok öncesi yeniden seç.",
    "Kardiyoversiyon öncesi K ve Mg düzeylerine bak."),
  vakalar(
    vaka("Kurgu vaka", "AF hızlı ventrikül yanıtlı (170/dk), KB 75/40, konfüze.",
         "Yaklaşım?",
         "İnstabil AF: hemen senkronize kardiyoversiyon 200 J (ön-arka ped), kısa sedasyon (etomidat 0,1 mg/kg); başarısızsa enerji artır; ardından antikoagülasyon planı.")),
 ],
 [AHA_ACLS, ESC_AF, UTD("Cardioversion for specific arrhythmias", "synchronized cardioversion energy")],
 notu="Nabızlı VT enerjisi ERC 2025'e göre 120-150 J olarak güncellendi.")

# ---------------------------------------------------------------- TCP
konu("transkutan-pace", "Transkutan pace", CH, "AHA 2025 + ERC 2025",
 ["Endikasyon: atropine yanıtsız semptomatik bradikardi (özellikle Mobitz II, tam blok), transvenöz pace'e köprü.",
  "Pedler ön-arka (sol göğüs ön ve skapulalar arası) veya ön-yan yerleşir.",
  "Mod: talebe göre (demand); hız 60-80/dk; akımı yakalama sağlanana kadar artır, sonra 10 mA üstüne ayarla.",
  "Elektriksel yakalama: her pace işaretinden sonra geniş QRS **ve** T dalgası. Mekanik yakalamayı POCUS ile doğrula; ele gelen nabız yanıltır.",
  "Ağrılıdır: analjezi ve sedasyon (fentanil, midazolam veya ketamin)."],
 [
  B("adim", "Adımlar", 2,
    tb(["Adım", "Ayrıntı"],
       ["1", "Monitör derivasyonlarını bağla (bazı cihazlarda zorunlu)"],
       ["2", "Pedler ön-arka"],
       ["3", "Hız 70/dk, akım 0'dan başla veya 70-80 mA'den başlayıp artır"],
       ["4", "Elektriksel yakalamayı EKG'de doğrula"],
       ["5", "Mekanik yakalamayı POCUS ile doğrula. 2026 verisinde nabız gerçek yakalamayla yalnız %15 örtüştü; karotise hiç güvenme"],
       ["6", "Analjezi, sedasyon; transvenöz pace için kardiyoloji"],
       refs=["aha25als2"]),
    li("Hiperkalemi, beta bloker veya kalsiyum kanal bloker zehirlenmesi gibi geri döndürülebilir nedenleri tedavi et.",
       "Asistolide TCP önerilmez. İstisna: P dalgaları süren asistoli (ERC).",
       "Ayrıntı, doğrulama verileri ve transvenöz pil: 'Geçici pil: transkutan ve transvenöz' konusu.",
       refs=["aha25als2", "tcppre26"])),
  enteresan(
    "Transkutan pace ilk kez 1952'de Paul Zoll tarafından kullanıldı; o dönemde çok ağrılı olduğu için uzun süre unutuldu ve 1980'lerde geniş pedlerle yeniden yaygınlaştı."),
  hatirlatma(
    "Atropine yanıtsız bradikardi.",
    "Elektriksel + mekanik yakalama.",
    "Önce EKG'de QRS + T, sonra POCUS.",
    "Analjezi."),
  sinav(
    "Karotis nabzı TCP'de kas kasılması nedeniyle yanıltıcı olabilir.",
    "Asistolide rutin pace yararsızdır."),
  pratik(
    "Ped yerleştirmeyi bradikardik hastada erken yap; kötüleşirse sadece açman yeterli olur.",
    "Akım ihtiyacı yüksekse (> 100 mA) ped yerini değiştir."),
  vakalar(
    vaka("Kurgu vaka", "Tam AV blok, nabız 32/dk, KB 70/40, atropin 1 mg'a yanıt yok.",
         "Yaklaşım?",
         "TCP (ön-arka, hız 70, yakalama sağlanana kadar akım artır), POCUS ile mekanik yakalama, fentanil/ketamin; adrenalin veya dopamin infüzyonu; transvenöz pace için kardiyoloji; K ve ilaçları kontrol et.")),
 ],
 [AHA_ACLS, HERSH, UTD("Temporary cardiac pacing", "transcutaneous pacing")],
 notu="Yakalamayı doğrulama 2026 verilerine göre düzeltildi: nabız yanıltır, EKG'de QRS + T ve POCUS.")

# ---------------------------------------------------------------- Artrosentez
konu("artrosentez", "Artrosentez", CH, "AFP 2011 + derlemeler",
 ["Akut monoartritte septik artriti dışlamak için en önemli tetkik.",
  "Kontrendikasyon: eklem üzerinde selülit (giriş yolu); antikoagülasyon göreceli.",
  "Diz: patellanın üst-lateral köşesi veya medial; eklem gerilince sıvı daha kolay gelir; USG eşliği yararlı.",
  "Sıvı: hücre sayımı ve ayırıcı, Gram boyama, kültür (kan kültürü şişesine), kristal.",
  "Protez eklem: aspirasyonu ortopedi yapar veya onunla birlikte."],
 [
  B("sivi", "Sinovyal sıvı", 3,
    tb(["Tip", "Lökosit (/mm³)", "Nötrofil", "Örnek"],
       ["Normal", "< 200", "< %25", ""],
       ["İnflamatuvar olmayan", "200-2000", "< %25", "Osteoartrit, travma"],
       ["İnflamatuvar", "2000-50.000", "> %50", "Gut, psödogut, RA"],
       ["Septik", "> 50.000 (genellikle)", "> %90", "Bakteriyel; düşük değer dışlamaz"],
       ["Hemartroz", "Kan", "", "Travma, koagülopati"],
       refs=["artro"]),
    li("Lökosit > 50.000/mm³ septik artrit olasılığını belirgin artırır; ancak hastaların bir kısmında daha düşüktür.",
       "Kristal görülmesi enfeksiyonu dışlamaz.",
       refs=["artro"])),
  enteresan(
    "Septik artritte eklem kıkırdağı birkaç gün içinde geri dönüşümsüz hasar görür; bu yüzden şüphede beklemeden aspirasyon ve antibiyotik önerilir."),
  hatirlatma(
    "Monoartritte aspirasyon.",
    "Selülit üzerinden girme.",
    "Kültür + kristal.",
    "> 50.000 septik."),
  sinav(
    "Septik artritte en sık etken S. aureus; genç cinsel aktif erişkinde gonokok.",
    "Kalça septik artriti çocukta acil cerrahi drenaj gerektirir."),
  pratik(
    "USG ile sıvıyı gör ve en yakın, damarsız noktadan gir.",
    "Büyük efüzyonun boşaltılması ağrıyı da azaltır."),
  vakalar(
    vaka("Kurgu vaka", "60 yaşında, 2 gündür ateşli ve şiş sağ diz; aspirasyonda bulanık sıvı, lökosit 85.000/mm³, %95 nötrofil.",
         "Yaklaşım?",
         "Septik artrit: kan kültürü, IV antibiyotik (ör. sefazolin veya MRSA riski varsa vankomisin; gonokok şüphesinde seftriakson), ortopedi ile eklem lavajı.")),
 ],
 [ARTRO, UTD("Joint aspiration or injection in adults: Technique and indications", "arthrocentesis knee")])

from yazim import *
from kaynakca import UTD
from kaynakca_renal import *

CH = "renal-ve-uriner"

# ---------------------------------------------------------------- Epididimit
konu("epididimit", "Epididimit", CH, "CDC 2021 cinsel yolla bulaşan enfeksiyon kılavuzu",
 ["Yavaş başlayan (günler) skrotal ağrı ve şişlik, epididimde hassasiyet; ateş ve dizüri eşlik edebilir.",
  "Torsiyonu dışla: ani başlangıç, kusma, yüksek testis, kremasterik refleks yokluğu torsiyonu düşündürür; Doppler'de epididimde artmış akım epididimiti destekler.",
  "Cinsel yolla bulaşan (klamidya, gonore) olasılığında: seftriakson 500 mg IM tek doz + doksisiklin 100 mg 2x1, 10 gün.",
  "Enterik organizma olasılığında (yaşlı, enstrümantasyon, insertif anal ilişki): levofloksasin 500 mg/gün 10 gün (insertif anal ilişkide seftriaksonla birlikte).",
  "Destek: skrotal elevasyon, NSAİİ, partner tedavisi."],
 [
  B("tedavi", "Tedavi", 3,
    tb(["Olası etken", "Tedavi (CDC 2021)"],
       ["Klamidya veya gonore", "Seftriakson 500 mg IM (≥ 150 kg: 1 g) + doksisiklin 100 mg 2x1, 10 gün"],
       ["Klamidya, gonore ve enterik (insertif anal ilişki)", "Seftriakson 500 mg IM + levofloksasin 500 mg/gün, 10 gün"],
       ["Yalnız enterik (yaşlı, son ürolojik girişim, BPH)", "Levofloksasin 500 mg/gün, 10 gün"],
       refs=["cdcsti21"]),
    li("Tetkik: idrar tetkiki ve kültürü, idrarda klamidya-gonore NAAT; HIV ve sifiliz testi önerilir.",
       "Apse, testis enfarktı veya yanıtsızlık: ultrason ve üroloji.",
       "Çocukta epididimit nadirdir; idrar yolu anomalisi araştırılır.",
       refs=["cdcsti21"])),
  enteresan(
    "Amiodaron kullanan hastalarda ilaca bağlı, enfeksiyöz olmayan epididimit görülebilir; genellikle doz azaltılınca düzelir."),
  hatirlatma(
    "Önce torsiyonu dışla.",
    "Genç: seftriakson + doksisiklin.",
    "Yaşlı/enterik: levofloksasin.",
    "Partner tedavisi."),
  sinav(
    "35 yaş altında en sık etken C. trachomatis ve N. gonorrhoeae.",
    "Epididimitte Doppler'de artmış akım; torsiyonda azalmış veya yok."),
  pratik(
    "Kinolon direnci yüksek bölgelerde enterik epididimitte kültür sonucuna göre tedaviyi düzenle [T].",
    "Taburcu ederken 72 saatte düzelme yoksa geri gelmesini söyle."),
  vakalar(
    vaka("Kurgu vaka", "24 yaşında erkek, 3 gündür artan sağ skrotal ağrı, dizüri. Epididim hassas, testis normal yerleşimli, kremasterik refleks var. Doppler'de epididimde artmış akım.",
         "Tedavi?",
         "Seftriakson 500 mg IM + doksisiklin 100 mg 2x1 10 gün, NAAT, HIV-sifiliz testi, skrotal elevasyon, NSAİİ, partner bildirimi.")),
 ],
 [CDC_STI, UTD("Evaluation of acute scrotal pain in adults", "acute epididymitis")])

# ---------------------------------------------------------------- Fournier gangreni
konu("fournier-gangreni", "Fournier gangreni", CH, "WSES/SIS-E 2022 deri ve yumuşak doku enfeksiyonu uzlaşısı",
 ["Perine, skrotum ve penisin nekrotizan fasiiti; polimikrobiyal.",
  "Risk: diyabet, alkol, immünsüpresyon, obezite, perianal apse, ürolojik girişim.",
  "Muayeneyle orantısız ağrı, ödem, krepitasyon, deri renk değişikliği, sistemik toksisite.",
  "Geniş spektrumlu antibiyotik + klindamisin (toksin baskılama) + acil cerrahi debridman (gecikme mortaliteyi artırır).",
  "LRINEC skoru düşük olsa da klinik şüphe yüksekse cerrahi eksplorasyon."],
 [
  B("tedavi", "Tanı ve tedavi", 3,
    li("Tanı kliniktir; BT yayılımı (gaz, fasya kalınlaşması) gösterir ama cerrahiyi geciktirmemeli.",
       "Antibiyotik: piperasilin-tazobaktam veya meropenem + vankomisin (veya linezolid) + klindamisin.",
       "Sepsis resüsitasyonu, glukoz kontrolü.",
       "Acil ve tekrarlanan debridman; gerekirse fekal veya üriner diversiyon.",
       "Hiperbarik oksijen yardımcı tedavidir, cerrahiyi geciktirmemeli.",
       refs=["fournier"])),
  enteresan(
    "Hastalık adını 1883'te beş genç erkekte açıklanamayan skrotal gangren tanımlayan Fransız venerolog Jean-Alfred Fournier'den alır; bugün ise hastaların çoğu diyabetik ve orta yaşlıdır."),
  hatirlatma(
    "Ağrı muayeneyle orantısız.",
    "Krepitasyon.",
    "Antibiyotik + klindamisin.",
    "Acil debridman."),
  sinav(
    "Fournier gangreninin en önemli risk faktörü diyabettir.",
    "Mortalite %20-40; debridmanın gecikmesi en önemli belirleyici."),
  pratik(
    "Perianal apseli diyabetik hastanın tüm perinesini muayene et; deri altı krepitasyonu ara.",
    "Cerrahı ararken 'nekrotizan fasiit şüphesi' ifadesini kullan; aciliyeti netleştirir."),
  vakalar(
    vaka("Kurgu vaka", "58 yaşında diyabetik erkek, 3 gündür perine ağrısı; skrotumda morarma ve krepitasyon, ateş 39, KB 92/58.",
         "Yaklaşım?",
         "Fournier gangreni + septik şok: sıvı, vazopressör, kültürler, piperasilin-tazobaktam + vankomisin + klindamisin, acil cerrahi debridman.")),
 ],
 [FOURNIER, UTD("Necrotizing soft tissue infections", "Fournier gangrene")])

# ---------------------------------------------------------------- Priapizm
konu("priapizm", "Priapizm", CH, "AUA/SMSNA 2022 priapizm kılavuzu",
 ["Cinsel uyarı olmadan 4 saatten uzun süren ereksiyon.",
  "İskemik (düşük akımlı): ağrılı, sert korpus kavernozum, glans yumuşak; acil.",
  "Non-iskemik (yüksek akımlı): ağrısız, genellikle travma sonrası arteriyokavernöz fistül; acil değil.",
  "Ayrım için kavernozal kan gazı: iskemikte koyu kan, pO2 < 30, pCO2 > 60, pH < 7,25.",
  "İskemik priapizm: aspirasyon ± irrigasyon ve intrakavernöz fenilefrin; sorun sürerse üroloji (şant)."],
 [
  B("tedavi", "Tedavi", 3,
    akis("İskemik priapizm",
         bas("> 4 saat, ağrılı sert ereksiyon"),
         adim("Analjezi, penil blok (dorsal veya halka blok)"),
         adim("Korpus kavernozuma 16-18 G kanülle aspirasyon (kavernozal kan gazı), gerekirse SF ile irrigasyon"),
         adim("Fenilefrin intrakavernöz 100-200 µg (100-500 µg/mL), 3-5 dakikada bir, en çok 1 saat; monitörle"),
         karar("Detümesans var mı?", "Gözlem ve nedene yönelik tedavi", "Üroloji: cerrahi şant"),
         son("Orak hücre hastasında priapizm tedavisi aynı; eş zamanlı hidrasyon, oksijen ve hematoloji"),
         refs=["auapri22"]),
    li("Nedenler: intrakavernöz ilaçlar, PDE5 inhibitörleri (nadiren), antipsikotikler, trazodon, orak hücre hastalığı, lösemi, kokain.",
       "Fenilefrinde hipertansiyon, bradikardi ve aritmi açısından izle; kardiyovasküler hastalıkta dikkat.",
       refs=["auapri22"])),
  enteresan(
    "İskemik priapizm bir tür kompartman sendromudur; 24-48 saatten sonra kalıcı erektil disfonksiyon oranı %90'a yaklaşır."),
  hatirlatma(
    "> 4 saat = priapizm.",
    "Ağrılı = iskemik = acil.",
    "Aspirasyon + fenilefrin.",
    "Orak hücrede de aynı tedavi."),
  sinav(
    "Trazodon ve antipsikotikler alfa blokaj ile priapizm yapabilir.",
    "Non-iskemik priapizm perineal veya penil travma sonrası, ağrısızdır."),
  pratik(
    "Fenilefrini 1 mL'de 100-200 µg olacak şekilde sulandırıp küçük dozlarla ver; tekrarlar arasında 3-5 dakika bekle.",
    "Hastaya sorunun tekrarlayabileceğini ve 4 saatten önce başvurması gerektiğini anlat."),
  vakalar(
    vaka("Kurgu vaka", "32 yaşında, orak hücre hastası, 6 saattir ağrılı ereksiyon. Kavernozal kanda pH 7,10.",
         "Tedavi?",
         "İskemik priapizm: penil blok, aspirasyon ve irrigasyon, intrakavernöz fenilefrin 200 µg 3-5 dakikada bir (en çok 1 saat), aynı anda hidrasyon ve oksijen; yanıt yoksa üroloji ile şant.")),
 ],
 [AUA_PRI, UTD("Priapism", "priapism ischemic management")])

# ---------------------------------------------------------------- Hematüri
konu("hematuri", "Hematüri", CH, "AUA/SUFU mikrohematüri kılavuzu + derlemeler",
 ["Makroskopik hematüri, aksi kanıtlanana kadar malignite (mesane, böbrek) açısından araştırılmalı.",
  "Pıhtı retansiyonu: üç yollu büyük çaplı (20-24 F) kateter, pıhtı aspirasyonu ve sürekli mesane irrigasyonu.",
  "Antikoagülan kullanımı hematürinin altındaki nedeni ortadan kaldırmaz; araştırma yine gerekir.",
  "Dipstikte kan pozitif ama mikroskopide eritrosit yoksa miyoglobinüri veya hemoglobinüri düşün.",
  "Ağrılı hematüri: taş, enfeksiyon; ağrısız hematüri: malignite."],
 [
  B("yaklasim", "Yaklaşım", 3,
    tb(["Durum", "Yaklaşım"],
       ["Pıhtı retansiyonu", "Üç yollu kateter, pıhtı boşaltma, sürekli irrigasyon; Hb kontrolü"],
       ["Hemodinamik instabilite", "Resüsitasyon, transfüzyon, antikoagülan geri döndürme, acil üroloji (sistoskopi) veya girişimsel radyoloji"],
       ["Travma", "BT ürografi veya kontrastlı BT"],
       ["Ateş + hematüri", "ÜSE, piyelonefrit"],
       ["Proteinüri, ödem, hipertansiyon, AKI", "Glomerülonefrit: idrar sedimenti, nefroloji"],
       refs=["auahem25"]),
    li("Taburcu edilen makroskopik hematürili hastaya üroloji randevusu (BT ürografi ve sistoskopi) ayarla; özellikle > 35 yaş ve sigara içen.",
       "Siklofosfamid ve pelvik radyoterapi hemorajik sistite neden olur.",
       refs=["auahem25"])),
  enteresan(
    "Pancar, böğürtlen, rifampisin, fenazopiridin ve porfiri idrarı kırmızıya boyar ama idrarda kan yoktur; 'kırmızı idrar her zaman hematüri değildir'."),
  hatirlatma(
    "Makroskopik hematüri = malignite araştır.",
    "Pıhtıda üç yollu kateter.",
    "Antikoagülan nedeni açıklamaz.",
    "Dipstik pozitif, eritrosit yok: miyoglobin."),
  sinav(
    "Ağrısız makroskopik hematürinin en sık ciddi nedeni mesane kanseridir.",
    "Dismorfik eritrositler ve eritrosit silendiri glomerüler kaynağı gösterir."),
  pratik(
    "Üç yollu kateterle irrigasyon başlattığında giriş ve çıkış hacimlerini kaydet; çıkış azalırsa kateter tıkanmıştır.",
    "Pıhtıyı 50 mL'lik kateter uçlu enjektörle elle aspire et."),
  vakalar(
    vaka("Kurgu vaka", "72 yaşında, apiksaban kullanan, sigara içen erkek; makroskopik hematüri ve 6 saattir idrar yapamıyor. Hb 12,5, hemodinami stabil.",
         "Yaklaşım?",
         "Pıhtı retansiyonu: üç yollu 22 F kateter, pıhtı aspirasyonu, sürekli irrigasyon; Hb izlemi; apiksabanı geçici beklet; üroloji ile BT ürografi ve sistoskopi planla.")),
 ],
 [AUA_HEM, UTD("Evaluation of gross hematuria in adults", "gross hematuria evaluation")])

# ---------------------------------------------------------------- Diyaliz hastası
konu("diyaliz-hastasinin-acilleri", "Diyaliz hastasının acilleri", CH, "UKKA 2023 hiperkalemi + derlemeler",
 ["En sık hayatı tehdit edenler: hiperkalemi, sıvı yüklenmesi ve pulmoner ödem, damar yolu kanaması, kateter enfeksiyonu ve sepsis.",
  "Seans kaçıran hastada hiperkalemiyi EKG ve kan gazıyla hemen değerlendir; EKG normal olsa da tehlikeli olabilir.",
  "Pulmoner ödem: oturur pozisyon, NIV, yüksek doz nitrat; diüretik çoğunlukla etkisiz; acil diyaliz.",
  "Fistül veya greft kanaması: 10-20 dakika parmakla doğrudan bası; çevresel turnike yalnız masif kanamada.",
  "Fistül kolundan tansiyon ölçme, kan alma ve damar yolu açma."],
 [
  B("tablo", "Durumlar ve yaklaşım", 4,
    tb(["Durum", "Yaklaşım"],
       ["Hiperkalemi", "Kalsiyum glukonat, insülin-glukoz, salbutamol; acil diyaliz (kesin tedavi)"],
       ["Pulmoner ödem", "NIV, nitrat infüzyonu, acil diyaliz"],
       ["Fistül kanaması", "Doğrudan bası (10-20 dk), protamin (heparin sonrası), lokal hemostatik; anevrizma rüptürü: turnike ve damar cerrahisi"],
       ["Fistül trombozu (titreşim ve üfürüm yok)", "Damar cerrahisi veya girişimsel radyoloji, 24-48 saat içinde"],
       ["Tünelli kateter enfeksiyonu, ateş", "Kan kültürleri (kateter ve periferik), vankomisin + gram negatif kapsayan antibiyotik (seftazidim, sefepim)"],
       ["Diyaliz sırasında hipotansiyon", "Ultrafiltrasyonu durdur, Trendelenburg, SF bolus; kanama, sepsis, perikardiyal efüzyon, MI düşün"],
       ["Dengesizlik (disequilibrium) sendromu", "İlk seanslarda baş ağrısı, bulantı, konfüzyon, nöbet; seansı durdur, hipertonik salin veya mannitol"],
       ["Üremik perikardit", "Yoğun diyaliz; tamponadda perikardiyosentez"],
       refs=["ukka23", "dializ"]),
    li("Diyaliz hastasında böbrekten atılan ilaçların dozunu ayarla (enoksaparin, morfin, gabapentin, vankomisin, metformin yok).",
       "Morfin yerine fentanil veya hidromorfon tercih et (aktif metabolit birikmesi) [T].",
       "Gadolinyumlu kontrast: nefrojenik sistemik fibroz riski; gerekirse grup II ajan ve sonrasında diyaliz.",
       refs=["dializ"])),
  enteresan(
    "Diyaliz hastalarında ani kardiyak ölüm en sık ölüm nedenidir ve özellikle haftanın en uzun ara döneminden (hafta sonu) sonraki ilk gün sıklaşır."),
  hatirlatma(
    "Seans kaçırdıysa K'yı hemen ölç.",
    "Pulmoner ödem: NIV + nitrat + diyaliz.",
    "Fistül kanamasında doğrudan bası.",
    "Fistül koluna dokunma."),
  sinav(
    "Diyaliz hastasında süksinilkolin hiperkalemide kontrendikedir.",
    "Kalsifilaksi: ağrılı, nekrotik deri lezyonları, diyaliz hastalarında."),
  pratik(
    "Hastanın diyaliz merkezini ve nefroloğunu erkenden ara; acil seans planlamak zaman alır.",
    "Kuru ağırlığı ve son seans tarihini her diyaliz hastasında sor ve kaydet."),
  vakalar(
    vaka("Kurgu vaka", "Hemodiyaliz hastası, iki seans kaçırmış; nefes darlığı, SpO2 %84, ral, KB 190/100, K 6,8, EKG'de sivri T.",
         "Yaklaşım?",
         "Hiperkalemi + pulmoner ödem: kalsiyum glukonat, insülin-glukoz, salbutamol; NIV ve yüksek doz nitrat; acil hemodiyaliz.")),
 ],
 [UKKA, DIALIZ, UTD("Overview of the management of chronic kidney disease in adults", "hemodialysis complications emergency")])

# ---------------------------------------------------------------- Rabdomiyoliz
konu("rabdomiyoliz", "Rabdomiyoliz", CH, "Derlemeler (NEJM) + McMahon skoru",
 ["Kas yıkımı: kas ağrısı, güçsüzlük, koyu idrar; CK genellikle normalin 5 katı (> 1000 U/L) üzerinde.",
  "Nedenler: travma ve ezilme, uzun süre yerde kalma, aşırı egzersiz, nöbet, ilaçlar (statin), alkol ve uyuşturucu, hipertermi, enfeksiyon, elektrolit bozuklukları.",
  "Ana komplikasyonlar: AKI, hiperkalemi, hipokalsemi (erken), kompartman sendromu, DİK.",
  "Tedavi: erken ve yeterli izotonik sıvı; bikarbonat ve mannitolün üstünlüğü gösterilmedi.",
  "McMahon skoru ≥ 6: diyaliz veya ölüm riski artmış."],
 [
  B("tani", "Tanı ve risk", 3,
    li("Dipstikte kan pozitif, mikroskopide eritrosit yok: miyoglobinüri.",
       "CK, elektrolitler (K, Ca, fosfat), kreatinin, ürik asit, kan gazı, koagülasyon, EKG.",
       "Ekstremitede gergin, ağrılı kompartman: kompartman basıncı ölç, fasiotomi.",
       refs=["rabdonejm"]),
    skor("mcm", "McMahon skoru",
         [("Yaş 51-70", 1.5), ("Yaş 71-80", 2.5), ("Yaş > 80", 3), ("Kadın", 1),
          ("İlk kreatinin 1,4-2,2 mg/dL", 1.5), ("İlk kreatinin > 2,2 mg/dL", 3), ("İlk kalsiyum < 7,5 mg/dL", 2),
          ("İlk CK > 40.000 U/L", 2), ("İlk fosfat 4,0-5,4 mg/dL", 1.5), ("İlk fosfat > 5,4 mg/dL", 3), ("İlk bikarbonat < 19 mmol/L", 2),
          ("Neden nöbet, senkop, egzersiz, statin veya miyozit değil", 3)],
         [(0, 5.5, "Düşük risk (diyaliz veya ölüm yaklaşık %3)", "low", None), (6, None, "Yüksek risk (yaklaşık %52'ye kadar)", "high", "Yakın izlem, nefroloji")],
         note="Yaş, kreatinin ve fosfat maddelerinden yalnız birer tane seç.")),
  B("tedavi", "Tedavi", 2,
    li("İzotonik kristaloid erken başla; hedef idrar çıkışı yaklaşık 200-300 mL/saat (1-3 mL/kg/saat) [T], sıvı yüklenmesine dikkat.",
       "Hiperkalemiyi tedavi et; hipokalsemiyi yalnız semptomatik veya hiperkalemi varsa düzelt (sonra rebound hiperkalsemi).",
       "Ezilme yaralanmasında sıvıyı kurtarma öncesi başlat.",
       "Diyaliz: dirençli hiperkalemi, asidoz, sıvı yüklenmesi, anüri.",
       "Nefrotoksik ilaçlardan kaçın; statini kes.",
       refs=["rabdonejm"])),
  enteresan(
    "1940'ta Londra bombardımanında enkaz altından çıkarılan kişilerde kurtarıldıktan sonra gelişen böbrek yetmezliğini tanımlayan Bywaters, rabdomiyolizin modern tanımını yaptı."),
  hatirlatma(
    "CK > 5 kat.",
    "Dipstik kan +, eritrosit yok.",
    "Erken izotonik sıvı.",
    "Hiperkalemi ve kompartman sendromu."),
  sinav(
    "Hipokalsemi erken dönemde (kalsiyum kasta çöker), geç dönemde hiperkalsemi.",
    "Statin + fibrat veya statin + CYP3A4 inhibitörü (klaritromisin) rabdomiyoliz riskini artırır.",
    "Ezilme sendromunda kurtarma öncesi sıvı başlanmalıdır."),
  pratik(
    "Yerde uzun süre kalmış yaşlı hastada CK, kreatinin ve potasyumu iste, bası bölgelerini muayene et.",
    "Aşırı egzersiz sonrası koyu idrar şikâyetiyle gelen genç hastayı sıvı tedavisiyle izle; CK'nın zirvesi 24-72 saatte."),
  vakalar(
    vaka("Kurgu vaka", "78 yaşında kadın, evde düşüp 2 gün yerde kalmış. CK 52.000, kreatinin 2,4, K 5,9, fosfat 5,8, bikarbonat 17.",
         "Risk ve tedavi?",
         "McMahon: yaş 2,5 + kadın 1 + kreatinin 3 + CK 2 + fosfat 3 + bikarbonat 2 + neden 3 = 16,5: yüksek risk. İzotonik sıvı, hiperkalemi tedavisi, idrar çıkışı izlemi, kompartman muayenesi, nefroloji (diyaliz olasılığı).")),
 ],
 [RABDO, MCMAHON, UTD("Clinical manifestations and diagnosis of rhabdomyolysis", "rhabdomyolysis")])

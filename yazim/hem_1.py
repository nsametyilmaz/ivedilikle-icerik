from yazim import *
from kaynakca import UTD
from kaynakca_hem import *

CH = "hematoloji-ve-onkoloji"

# ---------------------------------------------------------------- Antikoagülan geri döndürme
konu("antikoagulan-ilgili-kanama-ve-geri-dondurme", "Antikoagülan ilgili kanama ve geri döndürme", CH, "CHEST 2026 + ACC 2020 uzman uzlaşı yolu",
 ["Kanamayı majör (hayatı tehdit eden, kritik bölge: kafa içi, perikard, spinal, retroperiton, kompartman) veya majör olmayan diye sınıfla.",
  "Son doz saati, böbrek fonksiyonu ve ilaç düzeyi (varsa) karar için önemlidir.",
  "Varfarin + majör kanama: 4F-PKK (INR'ye göre 25-50 U/kg) + IV K vitamini 10 mg.",
  "Dabigatran: idarusizumab 5 g IV. Xa inhibitörleri: **4F-PKK 50 U/kg veya sabit 2000 U** [T]. Andeksanet Aralık 2025'te ABD pazarından çekildi.",
  "Heparin: protamin (son 2-3 saatteki doz için 1 mg / 100 U); enoksaparin: son 8 saatte 1 mg / 1 mg (kısmi etki)."],
 [
  B("doz", "Dozlar", 4,
    formul("pkk", "Varfarin için 4F-PKK dozu",
           [gir("kg", "Ağırlık", "kg", 80, 3, 200, 1), gir("inr", "INR", "", 4.5, 1.5, 15, 0.1)],
           [cik("4F-PKK doz/kg (INR 2-<4: 25, 4-6: 35, > 6: 50 U/kg)", "inr > 6 ? 50 : (inr >= 4 ? 35 : 25)", "U/kg", 0),
            cik("Toplam 4F-PKK (en çok 100 kg'a göre)", "(inr > 6 ? 50 : (inr >= 4 ? 35 : 25)) * min(kg, 100)", "U", 0)],
           note="Alternatif sabit doz: 1000-1500 U (ACC 2020). Her zaman K vitamini 10 mg IV ile birlikte. 30 dakika sonra INR kontrolü."),
    tb(["İlaç", "Geri döndürme", "Ek"],
       ["Varfarin", "4F-PKK + K vitamini 10 mg IV (yavaş)", "PKK yoksa TDP 10-15 mL/kg (hacim yükü)"],
       ["Dabigatran", "İdarusizumab 5 g IV (2 × 2,5 g)", "Yoksa 4F-PKK 50 U/kg; diyaliz edilebilir"],
       ["Apiksaban, rivaroksaban, edoksaban", "4F-PKK 50 U/kg veya sabit 2000 U [T]", "Son 2-4 saatte alındıysa aktif kömür. Andeksanet yalnız ruhsatlı ve bulunan yerde; tromboz riski yüksek"],
       ["Anfraksiyone heparin", "Protamin 1 mg / 100 U (son 2-3 saatteki doz), en çok 50 mg", "Yavaş IV, anafilaksiye dikkat"],
       ["Enoksaparin", "Son 8 saatte: 1 mg protamin / 1 mg enoksaparin; 8-12 saat: 0,5 mg / 1 mg", "Yalnız kısmi nötralizasyon"],
       ["Antiagregan", "Trombosit transfüzyonu rutin değil (intrakraniyal kanamada zararlı olabilir)", "Desmopressin 0,3 µg/kg düşünülebilir [T]"],
       ["Trombolitik", "Kriyopresipitat (fibrinojen > 150-200 mg/dL), traneksamik asit", ""],
       refs=["accbleed20"])),
  B("chest", "CHEST 2026 ne diyor", 2,
    p("CHEST'in 2026 kılavuzunda güçlü öneri yok; aşağıdakilerin hepsi koşullu, çünkü kanıt sınırlı.", "chest26oak"),
    tb(["Durum", "Öneri (koşullu)"],
       ["Varfarin + majör kanama", "TDP yerine PKK ile geri döndür"],
       ["Varfarin + acil cerrahi", "Geri döndürmemek yerine TDP veya PKK ile geri döndür"],
       ["DOAK + majör kanama", "Kanamayı durdurma ya da sınırlama olasılığı varsa geri döndür"],
       ["Varfarin veya DOAK, majör kanama sonrası", "Antikoagülana yeniden başla"],
       refs=["chest26oak"]),
    tanim("Andeksanet neden geri planda?",
          items=["FDA, pazarlama sonrası verilerde ciddi ve ölümcül tromboembolik olay artışı nedeniyle risklerin yarardan ağır bastığına karar verdi. ABD'de satış Aralık 2025'te bitti.",
                 "FDA'nın aktardığı randomize çalışma verisinde tromboz %14,6'ya karşı olağan bakımda %6,9; 30 günde tromboza bağlı ölüm %2,5'e karşı %0,9.",
                 "Avrupa İlaç Ajansı sayfasında koşullu ruhsatı sürüyor görünüyor (Aralık 2026)."],
          tone="turuncu", tag="ABD'de piyasadan çekildi", refs=["andeks25", "emaondexxya"])),
  B("genel", "Genel yaklaşım", 1,
    li("Majör olmayan kanamada yerel önlemler (bası, tampon, cerrahi hemostaz) ve antikoagülanın geçici kesilmesi çoğu zaman yeterli.",
       "Majör kanama durduktan sonra antikoagülana yeniden başlamak önerilir (CHEST 2026, koşullu); zamanını kanama yeri ve tromboz riski birlikte belirler.",
       refs=["accbleed20", "chest26oak"])),
  enteresan(
    "Varfarin etkisi INR normale dönse de K vitamini verilmezse saatler sonra geri döner (rebound); çünkü PKK'nın yarılanma ömrü varfarinden kısadır."),
  hatirlatma(
    "Varfarin: PKK + K vitamini.",
    "Dabigatran: idarusizumab.",
    "Xa inhibitörü: 4F-PKK.",
    "Heparin: protamin.",
    "Antiagregana trombosit yok."),
  sinav(
    "4F-PKK faktör II, VII, IX, X ve protein C, S içerir.",
    "Protamin enoksaparini yalnız yaklaşık %60 nötralize eder; fondaparinuksu etkilemez."),
  pratik(
    "Kafa travmalı ve antikoagülan kullanan yaşlıda BT sonucunu beklerken geri döndürme ajanını hazırla.",
    "Hastanın son antikoagülan dozunun saatini yakınlarından mutlaka öğren."),
  vakalar(
    vaka("Kurgu vaka", "80 kg, varfarin kullanan hasta, GİS kanaması ve şok; INR 4,5.",
         "Geri döndürme?",
         "4F-PKK 35 U/kg = 2800 U + K vitamini 10 mg IV; resüsitasyon, transfüzyon, endoskopi; 30 dakika sonra INR.")),
 degisiklik(
    degisim("2025-2026", "Xa inhibitörü kanamasında andeksanet ilk seçenekler arasındaydı.",
            "Andeksanet ABD pazarından çekildi (Aralık 2025); sayfada 4F-PKK öne alındı.", refs=["andeks25"]),
    degisim("2026", "ACC 2020 uzlaşı yolu tek ana kaynaktı.",
            "CHEST 2026: varfarinde TDP yerine PKK, DOAK majör kanamasında yarar beklenen hastada geri döndürme, kanama sonrası antikoagülana yeniden başlama (hepsi koşullu).", refs=["chest26oak"])),
 ],
 [CHEST26_OAK, ACC_BLEED, ANDEKS_CEKILDI, ONDEXXYA_EMA, UTD("Management of warfarin-associated bleeding or supratherapeutic INR", "anticoagulant reversal bleeding")],
 notu="Xa inhibitörü kanamasında 4F-PKK öne alındı; andeksanetin ABD pazarından çekildiği eklendi. CHEST 2026 önerileri tablo olarak girdi.")

# ---------------------------------------------------------------- Transfüzyon
konu("kan-transfuzyonu-ve-reaksiyonlari", "Kan transfüzyonu ve reaksiyonları", CH, "AABB 2023 + derlemeler",
 ["Eritrosit: çoğu stabil hastada Hb < 7 g/dL (kardiyak cerrahi, ortopedi, KVH'de < 7,5-8). Aktif kanama ve şokta Hb'ye değil kliniğe göre.",
  "Trombosit: profilaktik < 10.000; kanama veya girişimde < 50.000; intrakraniyal kanama veya nöroşirürjide < 100.000.",
  "TDP 10-15 mL/kg; kriyopresipitat kanayan hastada fibrinojen < 150 mg/dL.",
  "Herhangi bir reaksiyonda transfüzyonu durdur, hasta kimliğini ve ürünü kontrol et, kan merkezine bildir.",
  "Masif kanamada 1:1:1 oranlı ürün, kalsiyum ve traneksamik asit (travma)."],
 [
  B("reaksiyon", "Reaksiyonlar", 4,
    tb(["Reaksiyon", "Zaman ve bulgu", "Yaklaşım"],
       ["Akut hemolitik (ABO uyumsuzluğu)", "Dakikalar; ateş, yan ağrısı, hipotansiyon, hemoglobinüri, DİK", "Durdur, sıvı, idrar çıkışı > 1 mL/kg/saat, DAT, hemoliz testleri"],
       ["Febril non-hemolitik", "Ateş ve titreme, stabil", "Durdur, hemolizi dışla, parasetamol"],
       ["Alerjik (ürtiker)", "Yalnız ürtiker", "Antihistaminik; düzelirse yavaşça devam edilebilir"],
       ["Anafilaksi (IgA eksikliği)", "Hipotansiyon, bronkospazm, anjiyoödem", "Adrenalin IM, durdur"],
       ["TRALI", "6 saat içinde nonkardiyojenik pulmoner ödem, hipoksi, ateş, hipotansiyon", "Destek, ventilasyon; diüretik yararsız"],
       ["TACO", "Sıvı yüklenmesi, hipertansiyon, BNP yüksek", "Durdur, diüretik, NIV"],
       ["Septik (özellikle trombosit)", "Ateş, hipotansiyon, titreme", "Durdur, kültürler (hasta ve ürün), geniş spektrumlu antibiyotik"],
       ["Gecikmiş hemolitik", "3-14 gün; Hb düşüşü, sarılık", "DAT, antikor taraması"],
       ["Masif transfüzyon", "Hipokalsemi, hiperkalemi, hipotermi, koagülopati", "Kalsiyum, ısıtıcı, ürün oranı"],
       refs=["transreak"]),
    li("Bir ünite eritrosit erişkinde Hb'yi yaklaşık 1 g/dL artırır.",
       "Işınlanmış ürün: transfüzyonla ilişkili graft-versus-host hastalığı riski olanlarda (immünsüpresyon, akraba bağışı).",
       refs=["aabb23", "transreak"])),
  enteresan(
    "TRALI ve TACO transfüzyona bağlı ölümlerin en sık iki nedenidir; ikisi de pulmoner ödem yapar ama tedavileri zıttır: TACO'da diüretik yararlı, TRALI'de değildir."),
  hatirlatma(
    "Hb < 7.",
    "Reaksiyon: durdur, kontrol et, bildir.",
    "TRALI: 6 saat, nonkardiyojenik.",
    "TACO: diüretik."),
  sinav(
    "ABO uyumsuzluğu en sık kimlik hatasından kaynaklanır.",
    "IgA eksikliği olan hastada anafilaksi; yıkanmış ürün.",
    "Sitrat iyonize kalsiyumu düşürür."),
  pratik(
    "Transfüzyon başlarken ilk 15 dakika hastanın yanında kal; ciddi reaksiyonların çoğu bu sürede başlar.",
    "Yaşlı ve kalp yetmezliği olan hastada üniteyi yavaş ver ve sıvı dengesini izle."),
  vakalar(
    vaka("Kurgu vaka", "Transfüzyondan 2 saat sonra ağır nefes darlığı, SpO2 %82, KB 88/50, ateş; grafide bilateral infiltrat, BNP normal.",
         "Tanı ve yaklaşım?",
         "TRALI olası: transfüzyonu durdur, oksijen ve gerekirse ventilasyon (koruyucu), hemodinamik destek, diüretik verme; kan merkezine bildir.")),
 ],
 [AABB23, TRANSREAK, UTD("Approach to the patient with a suspected acute transfusion reaction", "transfusion reactions")])

# ---------------------------------------------------------------- Orak hücre krizi
konu("orak-hucre-krizi", "Orak hücre krizi", CH, "NHLBI 2014 + ASH 2020 ağrı kılavuzu",
 ["Vazo-oklüzif ağrı krizi: başvurudan sonra 60 dakika içinde IV veya SC opioid; 15-30 dakikada bir yeniden değerlendir.",
  "Akut göğüs sendromu: yeni infiltrat + ateş veya solunum belirtisi; antibiyotik (seftriakson + makrolid), oksijen, insentif spirometri, transfüzyon.",
  "Ateş (≥ 38,5 °C): fonksiyonel aspleni; kültürler ve hemen seftriakson.",
  "Akut inme: acil kan değişimi (exchange) transfüzyonu; çocukta TCD taraması önemli.",
  "Splenik sekestrasyon (çocuk) ve aplastik kriz (parvovirüs B19): ani Hb düşüşü, transfüzyon."],
 [
  B("tablo", "Komplikasyonlar", 4,
    tb(["Durum", "İpucu", "Yaklaşım"],
       ["Vazo-oklüzif kriz", "Kemik, sırt, göğüs ağrısı", "Hızlı opioid (hasta planına göre), NSAİİ (böbrek uygunsa), sıvı ihtiyaca göre (bolus değil), ısı"],
       ["Akut göğüs sendromu", "Göğüs ağrısı, ateş, hipoksi, yeni infiltrat", "Seftriakson + azitromisin, oksijen, insentif spirometri, basit veya exchange transfüzyon"],
       ["Ateş", "Pnömokok sepsisi riski", "Kan kültürü, seftriakson"],
       ["İnme", "Fokal defisit", "Exchange transfüzyon (HbS < %30), görüntüleme"],
       ["Splenik sekestrasyon", "Dalak büyümesi, Hb düşüşü, şok", "Transfüzyon (az miktarda)"],
       ["Aplastik kriz", "Retikülositopeni", "Transfüzyon, izolasyon (parvovirüs)"],
       ["Priapizm", "> 4 saat", "Aspirasyon + fenilefrin"],
       refs=["nhlbiscd14", "ashscd20"]),
    li("Transfüzyon hedefi Hb ≤ 10 g/dL; aşırı transfüzyon viskoziteyi artırır.",
       "Oksijen yalnız hipoksemide.",
       "Hidroksiüre kronik tedavide kriz sıklığını azaltır.",
       refs=["nhlbiscd14"])),
  enteresan(
    "Orak hücre taşıyıcılığı sıtmaya karşı kısmi koruma sağlar; bu yüzden geni Akdeniz, Afrika ve Orta Doğu gibi sıtmanın yaygın olduğu bölgelerde, Türkiye'de de Çukurova bölgesinde sıktır."),
  hatirlatma(
    "60 dakika içinde opioid.",
    "Ateş = seftriakson.",
    "ATS: antibiyotik + transfüzyon.",
    "İnme: exchange."),
  sinav(
    "Akut göğüs sendromu orak hücre hastalarında en sık ölüm nedenlerinden biridir.",
    "Fonksiyonel aspleni kapsüllü bakterilere (pnömokok) yatkınlık yapar.",
    "Parvovirüs B19 aplastik kriz yapar."),
  pratik(
    "Hastanın bireysel ağrı planı veya önceki etkili dozları varsa onu kullan; 'ilaç arayıcı' önyargısından kaçın.",
    "Vazo-oklüzif krizdeki hastada göğüs ağrısı başlarsa akciğer grafisi tekrarla; ATS sinsi gelişir."),
  vakalar(
    vaka("Kurgu vaka", "19 yaşında orak hücre hastası, 2 gündür sırt ağrısı; bugün ateş 38,6, göğüs ağrısı, SpO2 %90, grafide yeni sol alt lob infiltratı.",
         "Tedavi?",
         "Akut göğüs sendromu: seftriakson + azitromisin, oksijen, insentif spirometri, analjezi, hematoloji ile transfüzyon (Hb düşükse basit; ağırsa exchange).")),
 ],
 [NHLBI_SCD, ASH_SCDPAIN, UTD("Overview of the management and prognosis of sickle cell disease", "sickle cell disease acute complications")])

# ---------------------------------------------------------------- TTP/HUS
konu("ttp-hus", "TTP/HUS", CH, "ISTH 2020 TTP kılavuzu + PLASMIC",
 ["Trombotik mikroanjiyopati: mikroanjiyopatik hemolitik anemi (şistosit, LDH yüksek, haptoglobin düşük, Coombs negatif) + trombositopeni + organ hasarı.",
  "TTP (ADAMTS13 < %10): nörolojik bulgular, ateş, böbrek hasarı genellikle hafif; tedavi edilmezse mortalite %90.",
  "TTP şüphesinde ADAMTS13 sonucunu beklemeden acil plazma değişimi + steroid; kaplasizumab eklenebilir.",
  "Trombosit transfüzyonu hayatı tehdit eden kanama dışında verilmez.",
  "HÜS: STEC (çocukta kanlı ishal sonrası) destek tedavisi; atipik HÜS'te ekulizumab."],
 [
  B("skor", "PLASMIC skoru", 2,
    skor("plasmic", "PLASMIC skoru",
         [("Trombosit < 30.000", 1), ("Hemoliz (retikülosit > %2,5, haptoglobin saptanamaz veya indirekt bilirubin > 2 mg/dL)", 1),
          ("Aktif kanser yok", 1), ("Solid organ veya kök hücre nakli yok", 1), ("MCV < 90 fL", 1), ("INR < 1,5", 1), ("Kreatinin < 2,0 mg/dL", 1)],
         [(0, 4, "Düşük olasılık (şiddetli ADAMTS13 eksikliği < %5)", "low", None),
          (5, 5, "Orta olasılık", "mid", None),
          (6, 7, "Yüksek olasılık: plazma değişimi", "high", None)])),
  B("tedavi", "Tedavi", 2,
    tb(["Durum", "Tedavi"],
       ["TTP (edinsel)", "Plazma değişimi (acil, günlük), metilprednizolon 1 g/gün 3 gün veya prednizon 1 mg/kg, kaplasizumab, rituksimab"],
       ["Plazma değişimi hemen yapılamıyorsa", "TDP infüzyonu (köprü)"],
       ["STEC-HÜS", "Destek, sıvı, diyaliz; antibiyotik ve antimotilite yok"],
       ["Atipik HÜS", "Ekulizumab veya ravulizumab (meningokok aşısı/profilaksi)"],
       refs=["isthttp20"])),
  enteresan(
    "TTP'nin klasik beşlisi (ateş, nörolojik bulgu, böbrek hasarı, MAHA, trombositopeni) hastaların yalnız küçük bir kısmında birlikte görülür; tanı için beşini birden bekleme."),
  hatirlatma(
    "MAHA + trombositopeni = TMA.",
    "PLASMIC ≥ 6: plazma değişimi.",
    "Trombosit verme.",
    "STEC-HÜS: antibiyotik yok."),
  sinav(
    "TTP'de ADAMTS13 aktivitesi < %10.",
    "Periferik yaymada şistositler (parçalanmış eritrositler).",
    "Gebelik, HIV, ilaçlar (kinin, klopidogrel, kalsinörin inhibitörü) TMA tetikleyebilir."),
  pratik(
    "Trombositopeni + anemiyle gelen hastada periferik yaymaya kendin bak veya hematolojiden iste; şistosit tanıyı hızlandırır.",
    "Plazmaferez merkezini erken ara; transfer gerekebilir."),
  vakalar(
    vaka("Kurgu vaka", "35 yaşında kadın, konfüzyon, peteşi; trombosit 12.000, Hb 8, LDH 1400, şistosit bol, INR 1,1, kreatinin 1,3, MCV 88.",
         "Yaklaşım?",
         "PLASMIC 7: TTP yüksek olasılık. Acil plazma değişimi (yoksa TDP), metilprednizolon, kaplasizumab için hematoloji; trombosit transfüzyonu yok; ADAMTS13 örneğini tedavi öncesi al.")),
 ],
 [ISTH_TTP, PLASMIC, UTD("Diagnosis of immune TTP", "thrombotic thrombocytopenic purpura")])

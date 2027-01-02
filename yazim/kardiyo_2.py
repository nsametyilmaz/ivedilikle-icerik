from yazim import *
from kaynakca import UTD, AHA_ALS, ERC_ALS, RCUK_ALS
from kaynakca_kardiyo import *

CH = "kardiyovaskuler"

# ---------------------------------------------------------------- Senkop
konu("senkop", "Senkop", CH, "ESC 2018 Senkop + ACEP",
 ["Senkop: global serebral hipoperfüzyona bağlı, hızlı başlayan, kısa süreli ve kendiliğinden tam düzelen bilinç kaybı.",
  "Üç ana grup: refleks (vazovagal, durumsal), ortostatik, kardiyak (aritmi, yapısal).",
  "Her hastada öykü, muayene (ortostatik ölçüm dahil) ve EKG.",
  "Yüksek risk bulguları: efor sırasında veya sırtüstü senkop, çarpıntı, ani ölüm aile öyküsü, yapısal kalp hastalığı, anormal EKG.",
  "Kanada Senkop Risk Skoru ve ESC ölçütleri taburculuk kararına yardım eder."],
 [
  B("degerlendirme", "Değerlendirme", 3,
    li("Gerçekten senkop mu? Nöbet, hipoglisemi, intoksikasyon, travmatik bilinç kaybı ve psikojenik psödosenkopu ayır.",
       "Ortostatik ölçüm: yatar ve ayakta 3. dakika; sistolik ≥ 20 veya diyastolik ≥ 10 mmHg düşüş ya da sistolik < 90 mmHg + semptom.",
       "EKG'de ara: bradikardi/blok, Mobitz II, bifasiküler blok, pre-eksitasyon, uzun veya kısa QT, Brugada paterni, epsilon dalgası (ARVC), HCM bulguları, Q dalgası.",
       "Kan: hemoglobin, glukoz; troponin ve BNP yalnız klinik şüphede.",
       refs=["esc18syn"]),
    tb(["Yüksek risk (ESC 2018)", "Düşük risk"],
       ["Yeni göğüs ağrısı, dispne, karın ağrısı, baş ağrısı", "Tipik prodrom (bulantı, terleme, sıcaklık hissi)"],
       ["Efor sırasında veya sırtüstü senkop", "Hoş olmayan görüntü, koku, ses, ağrı sonrası"],
       ["Ani başlayan çarpıntı sonrası senkop", "Uzun süre ayakta kalma, kalabalık-sıcak ortam"],
       ["Ailede genç yaşta ani ölüm", "Yemek sırasında veya sonrası"],
       ["Yapısal kalp hastalığı, düşük EF, eski MI", "Öksürük, işeme, dışkılama ile tetiklenme"],
       ["Açıklanamayan sistolik KB < 90, GİS kanama bulgusu", "Baş çevirme, karotis basısı (sinüs karotis)"],
       ["Anormal EKG (yukarıdaki bulgular)", "Yıllardır benzer ataklar, yapısal kalp hastalığı yok"],
       refs=["esc18syn"])),
  B("skor", "Kanada Senkop Risk Skoru", 2,
    skor("csrs", "Kanada Senkop Risk Skoru",
         [("Vazovagal yatkınlık (sıcak ortam, uzun ayakta kalma, korku/ağrı)", -1),
          ("Kalp hastalığı öyküsü (KAH, AF/flutter, KY, kapak)", 1),
          ("Acilde herhangi bir sistolik KB < 90 veya > 180", 2),
          ("Troponin > 99. persentil", 2),
          ("Anormal QRS aksı (< -30° veya > 100°)", 1),
          ("QRS > 130 ms", 1),
          ("QTc > 480 ms", 2),
          ("Acil tanısı: vazovagal senkop", -2),
          ("Acil tanısı: kardiyak senkop", 2)],
         [(None, -2, "Çok düşük risk (-3 ile -2)", "low", "30 günde ciddi olay < %1"),
          (-1, 0, "Düşük risk (-1 ile 0)", "low", "Taburculuk genellikle uygun"),
          (1, 3, "Orta risk (1-3)", None, "Gözlem/izlem kararı bireysel"),
          (4, 5, "Yüksek risk (4-5)", "high", None),
          (6, None, "Çok yüksek risk (≥ 6)", "high", "Yatış ve monitörizasyon")],
         note="Acil serviste tanısı konamamış ciddi neden olmayan hastalarda geliştirilmiştir (Thiruganasambandamoorthy, 2016). Eşikler kaynağa göre doğrulanmalı [T]."),
    p("San Francisco Senkop Kuralı (CHESS: konjestif KY öyküsü, Hct < %30, anormal EKG, dispne, sistolik KB < 90) dış doğrulamada daha düşük duyarlılık gösterdi.")),
  enteresan(
    "Senkop sonrası kısa süreli miyoklonik kasılmalar (konvülsif senkop) sık görülür ve epilepsi ile karışır; ayırıcı ipucu kasılmaların bilinç kaybından sonra başlaması ve birkaç saniye sürmesidir.",
    "Laktat ve CK, nöbeti senkoptan ayırmada sınırlı değere sahip; yan dil ısırması ise nöbet lehine güçlü bir bulgu."),
  hatirlatma(
    "Senkop: hızlı, kısa, tam ve kendiliğinden düzelen.",
    "Herkese EKG + ortostatik ölçüm.",
    "Efor sırasında veya yatarken senkop = kardiyak düşün.",
    "Kanada skoru ≤ 0 = düşük risk."),
  sinav(
    "Efor sırasında senkop: HCM, aort darlığı, katekolaminerjik VT; efor sonrası senkop daha çok refleks.",
    "Brugada paterni: V1-V2'de coved tip ST yükselmesi.",
    "Epsilon dalgası ARVC'yi düşündürür.",
    "Subklavyen çalma: kolu kullanınca senkop."),
  pratik(
    "Rutin BT, EEG ve karotis Doppler senkopta tanı değeri düşük; yalnızca klinik şüphede iste.",
    "Yaşlıda senkop ilk bulgusu olabilecek üç tehlikeli neden: GİS kanama, aort darlığı, AV blok.",
    "Taburcu ederken araç kullanımı konusunda bilgi ver; ülkeye göre süreler değişir, mevzuatı kontrol et [T]."),
  vakalar(
    vaka("Kurgu vaka", "19 yaşında erkek, futbol oynarken bayılıyor, birkaç saniyede kendine geliyor. Amcası 30 yaşında ani ölmüş. EKG'de V1-V2'de coved tip ST yükselmesi.",
         "Taburcu edilebilir mi?",
         "Hayır. Efor sırasında senkop + ailede genç yaşta ani ölüm + Brugada paterni: yüksek risk. Monitörize yatış, ateşi düşür (ateş Brugada'yı tetikler), elektrofizyoloji değerlendirmesi ve ICD tartışması.")),
 ],
 [ESC_SYN,
  K("csrs", "Development of the Canadian Syncope Risk Score to predict serious adverse events after ED assessment of syncope", "Thiruganasambandamoorthy V, et al.", "CMAJ. 2016;188(12):E289-E298", 2016, "cohort", "open-nc", "https://pubmed.ncbi.nlm.nih.gov/27378464/"),
  UTD("Syncope in adults: Risk assessment and additional diagnostic evaluation", "syncope risk assessment emergency")])

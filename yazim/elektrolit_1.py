from yazim import *
from kaynakca import UTD
from kaynakca_renal import UKKA
from kaynakca_elektrolit import *

CH = "sivi-elektrolit-asit-baz"

# ---------------------------------------------------------------- Hiperkalemi
konu("hiperkalemi", "Hiperkalemi", CH, "UK Kidney Association 2023",
 ["Şiddet: hafif 5,5-5,9, orta 6,0-6,4, ağır ≥ 6,5 mmol/L.",
  "Üç adım: miyokardı koru (kalsiyum), potasyumu hücre içine kaydır (insülin-glukoz, salbutamol), vücuttan at (bağlayıcılar, diyaliz).",
  "EKG değişikliği veya K ≥ 6,5: %10 kalsiyum glukonat 30 mL IV.",
  "İnsülin 10 U + glukoz 25 g; sonrasında 6 saat glukoz izlemi (hipoglisemi sık).",
  "Psödohiperkalemi (hemoliz, trombositoz, lökositoz, yumruk sıkma) şüphesinde kan gazında tekrar ölç."],
 [
  B("tedavi", "Tedavi", 4,
    akis("Hiperkalemi (UKKA)",
         bas("K ≥ 5,5: EKG, kan gazı ile hızlı K, monitör"),
         karar("EKG değişikliği var mı veya K ≥ 6,5?", "%10 kalsiyum glukonat 30 mL IV 10 dakikada (EKG düzelmezse tekrar)", "Kalsiyum gerekmez"),
         adim("K ≥ 6,0: insülin 10 U + glukoz 25 g IV 15 dakikada; başlangıç glukozu < 126 mg/dL ise %10 dekstroz 50 mL/saat 5 saat"),
         adim("K ≥ 6,5: ek olarak salbutamol 10-20 mg nebül"),
         adim("Atım: sodyum zirkonyum siklosilikat 10 g 3x1 veya patiromer; idrar yapıyorsa ve hipervolemikse loop diüretik"),
         son("Dirençli veya ağır böbrek yetmezliği: acil diyaliz"),
         refs=["ukka23"]),
    tb(["EKG sırası (tipik)", ""],
       ["Erken", "Sivri, dar tabanlı T dalgası"],
       ["Orta", "PR uzaması, P dalgası düzleşmesi veya kaybı"],
       ["İleri", "QRS genişlemesi, bradikardi, sinüs dalgası"],
       ["Terminal", "VF, asistoli, nabızsız elektriksel aktivite"],
       refs=["ukka23"]),
    li("Sodyum bikarbonat yalnız eşlik eden ağır metabolik asidozda; tek başına etkisi zayıf.",
       "Nedenler: böbrek yetmezliği, ilaçlar (ACEİ/ARB, spironolakton, trimetoprim, NSAİİ, heparin, digoksin), rabdomiyoliz, tümör lizisi, DKA, adrenal yetmezlik.",
       refs=["ukka23"])),
  enteresan(
    "EKG hiperkalemi için duyarsızdır: K > 7 olan hastaların bir kısmında EKG neredeyse normal olabilir, buna karşılık kronik böbrek hastaları yüksek düzeyleri daha iyi tolere eder."),
  hatirlatma(
    "Koru, kaydır, at.",
    "Kalsiyum glukonat 30 mL.",
    "10 U insülin + 25 g glukoz.",
    "Glukozu 6 saat izle.",
    "Diyaliz kesin tedavi."),
  sinav(
    "Kalsiyum potasyumu düşürmez; etkisi 30-60 dakika sürer.",
    "Salbutamol ve insülin etkileri toplanır.",
    "Hiperkalemide süksinilkolin kontrendikedir."),
  pratik(
    "Hemolizli örnekte K yüksek çıkarsa kan gazından hızlı K ölçerek tedavi kararını geciktirme.",
    "İnsülin-glukoz sonrası glukozu saatlik ölçme talimatını yaz."),
  vakalar(
    vaka("Kurgu vaka", "Spironolakton ve ramipril kullanan kalp yetmezliği hastası, halsizlik; K 7,1, EKG'de geniş QRS.",
         "Tedavi?",
         "Kalsiyum glukonat 30 mL, insülin 10 U + glukoz 25 g, salbutamol 10-20 mg nebül, ilaçları kes, potasyum bağlayıcı; dirençliyse diyaliz.")),
 ],
 [UKKA, UTD("Treatment and prevention of hyperkalemia in adults", "hyperkalemia treatment adults")])

# ---------------------------------------------------------------- Hipokalemi
konu("hipokalemi", "Hipokalemi", CH, "Derlemeler + prospektüs",
 ["Hafif 3,0-3,4, orta 2,5-2,9, ağır < 2,5 mmol/L veya EKG/semptom varlığı.",
  "En sık nedenler: diüretikler, kusma-ishal, hücre içine kayma (insülin, beta agonist, alkaloz), hipomagnezemi.",
  "Önce magnezyumu düzelt; hipomagnezemi varsa potasyum yükselmez.",
  "Oral replasman güvenli ve tercih edilen yol; IV periferden ≤ 10 mmol/saat (monitörle santralden 20 mmol/saat).",
  "Ağır hipokalemi: aritmi (özellikle digoksin kullananlarda), kas güçsüzlüğü, paralizi, rabdomiyoliz."],
 [
  B("tani", "Değerlendirme ve tedavi", 3,
    tb(["İdrar K (spot)", "Yorum"],
       ["< 20 mmol/L", "Böbrek dışı kayıp (ishal) veya alım azlığı, kayma"],
       ["> 20-30 mmol/L", "Böbrekten kayıp: diüretik, kusma (metabolik alkalozla), hiperaldosteronizm, RTA, hipomagnezemi"],
       refs=["litflab"]),
    li("EKG: T düzleşmesi, U dalgası, ST çökmesi, QT(U) uzaması, ventriküler ektopi.",
       "Oral KCl 20-40 mmol 2-4 kez/gün; IV KCl serum fizyolojik içinde (dekstrozlu sıvı potasyumu hücre içine kaydırır).",
       "Tirotoksik veya ailesel periyodik paralizi: toplam potasyum normal, kayma var; düşük doz potasyum ve propranolol; rebound hiperkalemiye dikkat.",
       "Ayrıntılı doz tablosu: İlaçlar sekmesinde 'Potasyum replasmanı'.",
       refs=["litflab"])),
  enteresan(
    "Serum potasyumundaki 1 mmol/L düşüş, kabaca 200-400 mmol toplam vücut açığına karşılık gelir; çünkü potasyumun %98'i hücre içindedir."),
  hatirlatma(
    "Önce magnezyum.",
    "Oral tercih.",
    "IV periferden ≤ 10 mmol/saat.",
    "Dekstrozlu sıvıya ekleme."),
  sinav(
    "Hipokalemide U dalgası.",
    "Gitelman: hipokalemi, hipomagnezemi, hipokalsiüri. Bartter: hiperkalsiüri.",
    "Tirotoksik periyodik paralizi: Asyalı genç erkek, karbonhidratlı yemek sonrası paralizi."),
  pratik(
    "Ani güçsüzlük ve hipokalemiyle gelen genç erkekte tiroid fonksiyonlarını kontrol et.",
    "Digoksin kullanan hastada K'yı ≥ 4 tut."),
  vakalar(
    vaka("Kurgu vaka", "Tiazid kullanan 70 yaşında kadın, halsizlik; K 2,7, Mg 1,3 mg/dL, EKG'de U dalgası.",
         "Tedavi?",
         "Magnezyum sülfat 2 g IV, KCl 10 mmol/saat IV (monitör) ve oral KCl; tiazidi gözden geçir, 4-6 saatte kontrol.")),
 ],
 [LITFL_AB, UTD("Clinical manifestations and treatment of hypokalemia in adults", "hypokalemia treatment adults")])

# ---------------------------------------------------------------- Hiponatremi
konu("hiponatremi", "Hiponatremi", CH, "ESE/ESICM/ERBP 2014 + SALSA + Endocrine Reviews 2023",
 ["Ağır semptomlu hiponatremi (kusma, nöbet, bilinç bozukluğu, kardiyorespiratuvar distres): %3 NaCl 150 mL 20 dakikada, Na 5 mmol/L artana kadar 2-3 kez tekrar.",
  "Düzeltme sınırı: ilk 24 saatte ≤ 10 mmol/L (ozmotik demiyelinizasyon riski yüksekse ≤ 8), sonraki her 24 saatte ≤ 8.",
  "Yüksek risk: alkolizm, malnütrisyon, hipokalemi, siroz, Na ≤ 105, tiazid kullanımı.",
  "Kronik ve hafif semptomlu hastada nedeni bul: hacim durumu, idrar osmolalitesi ve idrar Na.",
  "Aşırı düzeltmede: %5 dekstroz (10 mL/kg) ± desmopressin 2 µg IV ile düzeltmeyi geri al."],
 [
  B("tani", "Tanısal yaklaşım", 3,
    akis("Hiponatremi",
         bas("Na < 135 mmol/L"),
         adim("Serum osmolalitesi: normal veya yüksekse psödohiponatremi veya hiperglisemi (düzeltilmiş Na)"),
         karar("İdrar osmolalitesi ≤ 100 mOsm/kg?", "Primer polidipsi, düşük solüt alımı (bira içicisi, çay-tost)", "İdrar Na'ya bak"),
         karar("İdrar Na ≤ 30 mmol/L?", "Etkin dolaşım hacmi azalmış: hipovolemi (kusma, ishal), kalp yetmezliği, siroz", "Diüretik, böbrek, SIADH, adrenal yetmezlik, hipotiroidi"),
         son("SIADH tanısı için diüretik kullanımı, adrenal ve tiroid yetmezliği dışlanmalı"),
         refs=["esena14"]),
    formul("na", "Sodyum hesapları",
           [gir("na", "Serum Na", "mmol/L", 118, 90, 160, 1), gir("kg", "Ağırlık", "kg", 60, 3, 200, 1),
            gir("f", "TBW katsayısı (erkek 0,6; kadın veya yaşlı erkek 0,5; yaşlı kadın 0,45)", "", 0.5, 0.4, 0.6, 0.05),
            gir("inf", "İnfüzyon Na (SF 154, %3 NaCl 513)", "mmol/L", 513, 0, 1000, 1), gir("glu", "Glukoz", "mg/dL", 100, 50, 2000, 1)],
           [cik("1 L infüzyonla beklenen Na değişimi (Adrogué-Madias)", "(inf - na)/(kg*f + 1)", "mmol/L", 1),
            cik("150 mL %3 NaCl ile beklenen değişim", "(513 - na)/(kg*f + 1)*0.15", "mmol/L", 1),
            cik("Glukoza göre düzeltilmiş Na (×1,6)", "na + 1.6*(glu - 100)/100", "mmol/L", 0)],
           note="Formül tahminidir; idrar çıkışı ve su diürezi (özellikle hipovolemi düzelince) hızlı yükselişe yol açar. Na'yı ilk saatlerde 2-4 saatte bir ölç.")),
  B("tedavi", "Tedavi", 3,
    tb(["Durum", "Tedavi"],
       ["Ağır semptom", "%3 NaCl 150 mL (veya 2 mL/kg) 20 dakikada, 2-3 kez; hedef +5 mmol/L"],
       ["Orta semptom (bulantı, konfüzyon, baş ağrısı)", "Tek doz %3 NaCl 150 mL; nedene yönelik tedavi"],
       ["Hipovolemik, hafif semptom", "Serum fizyolojik veya dengeli kristaloid 0,5-1 mL/kg/saat; su diürezine dikkat"],
       ["SIADH (uygunsuz ADH)", "Sıvı kısıtlaması (< 1000 mL/gün); ikinci basamak üre veya tolvaptan"],
       ["Hipervolemik (KY, siroz)", "Sıvı kısıtlaması, altta yatan hastalık; loop diüretik"],
       refs=["esena14", "salsa"]),
    p("SALSA çalışmasında %3 NaCl'nin aralıklı bolus olarak verilmesi sürekli infüzyon kadar güvenliydi, hedefe daha hızlı ulaştı ve aşırı düzeltmeyi artırmadı.", "salsa")),
  B("siad", "Uygunsuz ADH sendromu (SIADH, SIAD)", 3,
    p("Vücut su fazlasına rağmen ADH etkisi sürer, idrar seyrelemez. Yeni adı uygunsuz antidiürez sendromudur (SIAD). Bir dışlama tanısıdır.", "siad23"),
    tb(["Ölçüt", "Değer"],
       ["Serum osmolalitesi", "< 275 mOsm/kg"],
       ["İdrar osmolalitesi", "> 100 mOsm/kg"],
       ["İdrar Na", "> 30 mmol/L (normal tuz alımıyla)"],
       ["Hacim durumu", "Klinik olarak övolemik"],
       ["Dışlanacaklar", "Diüretik (özellikle tiazid), böbrek yetmezliği, adrenal yetmezlik, ağır hipotiroidi"],
       refs=["siad23"]),
    tb(["Neden", "Örnek"],
       ["Kanser", "En çok küçük hücreli akciğer kanseri (hastaların %10-15'i); baş-boyun tümörleri"],
       ["Kanser ilaçları", "Vinkristin, siklofosfamid, sisplatin, ifosfamid"],
       ["Diğer ilaçlar", "SSRI, karbamazepin, okskarbazepin, opioid, desmopressin, MDMA (ekstazi)"],
       ["Akciğer ve beyin", "Pnömoni; subaraknoid kanama, inme, menenjit, kafa travması"],
       ["Geçici", "Ağrı, bulantı, ameliyat sonrası"],
       refs=["siad23"]),
    li("Ağır belirti varsa neden aranmadan önce %3 NaCl ver.",
       "Hafif veya kronikse nedeni düzelt, sıvıyı 1000 mL/günün altına kısıtla. İdrar osmolalitesi > 500 ise kısıtlama çoğu kez yetmez; üre veya tolvaptan için nefroloji ya da endokrinolojiye danış.",
       "Serum fizyolojik SIADH'yi düzeltmez; idrar çok yoğunsa Na'yı daha da düşürebilir.",
       "Adrenal yetmezlikten şüpheleniyorsan kortizol örneğini al, hidrokortizonu sonucu beklemeden ver.",
       "Beyin hasarı olan hastada hipovolemi varsa serebral tuz kaybını düşün: sıvı kısıtlama, tuz ve sıvı ver.",
       "Belirgin neden yoksa toraks ve beyin görüntülemesiyle tümör ara.",
       refs=["siad23", "esena14"])),
  enteresan(
    "Maraton koşucularında egzersizle ilişkili hiponatremi aşırı su içmekten kaynaklanır; nöbetle gelen koşucuda tedavi sıvı değil hipertonik salindir."),
  hatirlatma(
    "Ağır semptom: %3 NaCl 150 mL bolus.",
    "24 saatte ≤ 10 (riskli ≤ 8).",
    "Aşırı düzeltmede D5W + desmopressin.",
    "Nedeni bul."),
  sinav(
    "Ozmotik demiyelinizasyon 2-6 gün sonra: dizartri, disfaji, kuadriparezi.",
    "SIADH: hipotonik hiponatremi, idrar osm > 100, idrar Na > 30, övolemi.",
    "Hiperglisemide her 100 mg/dL artış Na'yı yaklaşık 1,6-2,4 mmol/L düşürür."),
  pratik(
    "Hipovolemik hiponatremiyi SF ile düzeltirken saatlik idrar çıkışını izle; > 100 mL/saat açık idrar su diürezini ve hızlı yükselişi gösterir.",
    "Kronik hiponatremili yaşlı hastayı 'düzeltelim' diye hızlı tedavi etme.",
    "Sigara içen hastada açıklanamayan SIADH küçük hücreli akciğer kanserinin ilk bulgusu olabilir; toraks BT iste."),
  vakalar(
    vaka("Kurgu vaka", "65 yaşında kadın, tiazid kullanıyor, Na 112, kusma ve konfüzyon, 55 kg.",
         "Tedavi?",
         "Ağır semptomlu hiponatremi: %3 NaCl 150 mL 20 dakikada, Na +5 olana kadar tekrar; tiazidi kes; ODS riski yüksek (tiazid, Na < 120): 24 saatte ≤ 8 mmol/L; 2-4 saatte bir Na.")),
 ],
 [ESE_NA, SALSA, SIAD23, UTD("Overview of the treatment of hyponatremia in adults", "hyponatremia treatment adults")],
 notu="Uygunsuz ADH sendromu (SIADH, SIAD) bölümü eklendi: tanı ölçütleri, kanser ve ilaç nedenleri, tedavi.")

# ---------------------------------------------------------------- Hipernatremi
konu("hipernatremi", "Hipernatremi", CH, "Adrogué ve Madias derlemesi",
 ["Hipernatremi neredeyse her zaman su kaybı ve suya erişimin olmamasıdır (yaşlı, bakıma muhtaç, entübe, bebek).",
  "Önce hipovolemiyi izotonik sıvıyla düzelt, sonra serbest su açığını kapat.",
  "Kronik (> 48 saat) hipernatremide düzeltme ≤ 10-12 mmol/L/gün (beyin ödemi riski).",
  "Akut (saatler) hipernatremide (ör. tuz zehirlenmesi) daha hızlı düzeltme güvenlidir.",
  "Poliüri varsa diyabetes insipidus düşün: idrar osmolalitesi düşük."],
 [
  B("hesap", "Hesap ve tedavi", 3,
    formul("suacik", "Serbest su açığı",
           [gir("na", "Serum Na", "mmol/L", 160, 145, 200, 1), gir("kg", "Ağırlık", "kg", 60, 3, 200, 1),
            gir("f", "TBW katsayısı (erkek 0,6; kadın/yaşlı 0,5; yaşlı kadın 0,45)", "", 0.5, 0.4, 0.6, 0.05)],
           [cik("Su açığı", "kg*f*(na/140 - 1)", "L", 1),
            cik("1 L %5 dekstrozla beklenen Na değişimi", "(0 - na)/(kg*f + 1)", "mmol/L", 1),
            cik("1 L %0,45 NaCl ile beklenen Na değişimi", "(77 - na)/(kg*f + 1)", "mmol/L", 1)],
           note="Süregen kayıpları (idrar, ishal, ateş) ekle. Hedef günlük düşüş ≤ 10-12 mmol/L; Na'yı 4-6 saatte bir ölç."),
    li("Oral veya nazogastrik su en güvenli yoldur.",
       "Santral diyabetes insipidus: desmopressin; nefrojenik: tiazid, NSAİİ, lityumu kes.",
       "Hiperglisemik hiperozmolar durumda düzeltilmiş Na'yı izle.",
       refs=["hiperna"])),
  enteresan(
    "Bebeklerde yanlış hazırlanmış mama (az su) ve emzirme yetersizliği hipernatremik dehidratasyonun önemli nedenleridir; düzeltme sırasında nöbet riski yüksektir."),
  hatirlatma(
    "Önce hacim, sonra su.",
    "≤ 10-12 mmol/L/gün.",
    "Oral su güvenli.",
    "Poliüri: DI."),
  sinav(
    "Hipernatremi her zaman hiperozmolaliteyi gösterir.",
    "Lityum nefrojenik DI'nin en sık ilaç nedenidir."),
  pratik(
    "Bakımevinden gelen yaşlıda hipernatremi ihmal ve yetersiz bakım göstergesi olabilir; sosyal hizmeti bilgilendir.",
    "Hipernatremik hastanın idame sıvısını da hesaplamaya kat."),
  vakalar(
    vaka("Kurgu vaka", "88 yaşında, bakımevinde yaşayan kadın, 50 kg, konfüzyon, Na 162, hipotansif değil.",
         "Tedavi?",
         "Su açığı = 50 × 0,45 × (162/140 - 1) ≈ 3,5 L; nazogastrik su veya %5 dekstrozla 48-72 saatte, günlük ≤ 10 mmol/L düşüş; 4-6 saatte bir Na; enfeksiyon ve nedeni araştır.")),
 ],
 [HIPERNA, UTD("Treatment of hypernatremia in adults", "hypernatremia treatment adults")])

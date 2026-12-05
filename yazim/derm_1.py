from yazim import *
from kaynakca import UTD
from kaynakca_derm import *

CH = "dermatoloji"

# ---------------------------------------------------------------- SJS/TEN
konu("sjs-ten", "SJS/TEN", CH, "İngiliz Dermatoloji Derneği 2016 + SCORTEN",
 ["Stevens-Johnson sendromu (SJS, < %10 VYA ayrılması) ve toksik epidermal nekroliz (TEN, > %30) aynı hastalığın uçlarıdır; arası örtüşme.",
  "Tetikleyici çoğunlukla ilaç (allopurinol, karbamazepin, lamotrijin, fenitoin, sülfonamidler, NSAİİ [oksikam]); 4-28 gün sonra.",
  "Prodrom (ateş, boğaz ağrısı), ardından ağrılı koyu eritemli maküller, büller, Nikolsky pozitif, ≥ 2 mukoza tutulumu.",
  "En önemli adım şüpheli ilacı hemen kesmek; ardından yanık ünitesi veya yoğun bakım.",
  "Destek: sıvı (yanıktan daha az ihtiyaç), ısı, ağrı, yara bakımı, göz (oftalmoloji), enfeksiyon izlemi; sistemik tedaviler (siklosporin, IVIG, etanersept) uzmanla."],
 [
  B("scorten", "SCORTEN", 3,
    skor("scorten", "SCORTEN (ilk 24 saatte)",
         [("Yaş ≥ 40", 1), ("Malignite", 1), ("Nabız ≥ 120/dk", 1), ("Epidermal ayrılma > %10 VYA", 1),
          ("Üre > 10 mmol/L (BUN > 28 mg/dL)", 1), ("Glukoz > 14 mmol/L (> 252 mg/dL)", 1), ("Bikarbonat < 20 mmol/L", 1)],
         [(0, 1, "Ölüm ≈ %3", "low", None), (2, 2, "Ölüm ≈ %12", "mid", None), (3, 3, "Ölüm ≈ %35", "high", None),
          (4, 4, "Ölüm ≈ %58", "high", None), (5, 7, "Ölüm > %90", "high", None)]),
    li("Nikolsky işareti: hafif yanal basıyla epidermisin kayması.",
       "Ayırıcı tanı: eritema multiforme (hedef lezyon, ekstremite, genellikle HSV), stafilokokal haşlanmış deri sendromu (mukoza tutulmaz, çocuk), DRESS, AGEP.",
       refs=["badsjs16", "scorten"])),
  enteresan(
    "Karbamazepin ilişkili SJS/TEN, HLA-B*15:02 geni taşıyan Güneydoğu Asyalılarda çok daha sıktır; bu nedenle bazı ülkelerde ilaç başlamadan önce genetik test önerilir."),
  hatirlatma(
    "İlacı hemen kes.",
    "SCORTEN.",
    "Yanık ünitesi.",
    "Göz ve mukoza bakımı."),
  sinav(
    "SJS < %10, örtüşme %10-30, TEN > %30 vücut yüzey alanı.",
    "Allopurinol erişkinlerde en sık SJS/TEN nedenlerindendir."),
  pratik(
    "Son 8 haftada başlanan tüm ilaçları listele; en yeni başlanan değil, uygun zaman aralığındaki ilaç şüphelidir.",
    "Ağız ve göz lezyonlarını ilk gün değerlendir; sinekiler kalıcı görme kaybı yapabilir."),
  vakalar(
    vaka("Kurgu vaka", "50 yaşında, 3 hafta önce allopurinol başlanan hasta; ateş, ağız ve gözde erozyonlar, gövdede %15 ayrılmış deri, nabız 125, üre ve glukoz normal, bikarbonat 22.",
         "Yaklaşım?",
         "SJS/TEN örtüşmesi: allopurinolü kes; SCORTEN 3 (yaş, nabız, > %10) ≈ %35 ölüm; yanık ünitesi veya yoğun bakım, sıvı, ağrı, göz ve dermatoloji konsültasyonu.")),
 ],
 [BAD_SJS, SCORTEN, UTD("Stevens-Johnson syndrome and toxic epidermal necrolysis: Management, prognosis, and long-term sequelae", "toxic epidermal necrolysis management")])

# ---------------------------------------------------------------- DRESS
konu("dress", "DRESS", CH, "RegiSCAR + derlemeler",
 ["DRESS: eozinofili ve sistemik belirtilerle seyreden ilaç reaksiyonu; ilaç başladıktan 2-8 hafta sonra.",
  "Ateş, yaygın döküntü, yüz ödemi, lenfadenopati, eozinofili, atipik lenfosit ve organ tutulumu (en sık karaciğer, sonra böbrek, akciğer, kalp).",
  "Sık ilaçlar: antiepileptikler (karbamazepin, fenitoin, lamotrijin), allopurinol, sülfonamidler, vankomisin, minosiklin.",
  "Tedavi: ilacı kes, destek; organ tutulumu belirginse sistemik steroid (prednizolon 0,5-1 mg/kg) ve yavaş azaltma (haftalarca).",
  "İyileşme sonrası aylar içinde otoimmün tiroidit ve diyabet gelişebilir."],
 [
  B("regiscar", "RegiSCAR ve laboratuvar", 2,
    tb(["Ölçüt", "Not"],
       ["Ateş > 38,5 °C", ""],
       ["Lenfadenopati (≥ 2 bölge)", ""],
       ["Eozinofili, atipik lenfosit", "Eozinofil ≥ 700/mm³ veya ≥ %10"],
       ["Döküntü (≥ %50 VYA, tipik görünüm)", "Yüz ödemi sık"],
       ["Organ tutulumu", "KC enzimleri, kreatinin, troponin"],
       ["Süre ≥ 15 gün", "Diğer nedenler dışlanmış"],
       refs=["regiscar", "dressrev"])),
  enteresan(
    "DRESS'te HHV-6 başta olmak üzere herpes virüslerinin yeniden aktivasyonu gösterilmiştir; hastalığın dalgalı ve uzun seyri bununla ilişkilendirilir."),
  hatirlatma(
    "2-8 hafta sonra.",
    "Döküntü + eozinofili + organ.",
    "İlacı kes.",
    "Steroid yavaş azaltılır."),
  sinav(
    "DRESS'te en sık tutulan iç organ karaciğerdir.",
    "Aromatik antiepileptikler arasında çapraz reaksiyon sıktır."),
  pratik(
    "Yeni döküntüsü ve ateşi olan hastada hemogram (eozinofil) ve karaciğer-böbrek testlerine bak.",
    "Antiepileptik değiştirilecekse levetirasetam veya valproat gibi aromatik olmayan seç (nöroloji ile)."),
  vakalar(
    vaka("Kurgu vaka", "5 hafta önce karbamazepin başlanan hasta; ateş, yüzde ödem, yaygın döküntü, servikal LAP, eozinofil 2200/mm³, ALT 380.",
         "Yaklaşım?",
         "DRESS: karbamazepini kes (alternatif antiepileptik: levetirasetam), yatış, organ tutulumu izlemi, sistemik steroid, dermatoloji.")),
 ],
 [REGISCAR, DRESS_REV, UTD("Drug reaction with eosinophilia and systemic symptoms (DRESS)", "DRESS syndrome")])

# ---------------------------------------------------------------- Eritroderma
konu("eritroderma", "Eritroderma", CH, "Derlemeler",
 ["Vücut yüzeyinin > %90'ında yaygın kızarıklık ve pullanma; deri yetmezliği tablosu.",
  "Nedenler: önceden var olan dermatoz (psoriazis, egzama), ilaç reaksiyonu, kutanöz T hücreli lenfoma (Sézary), idiyopatik.",
  "Komplikasyonlar: sıvı ve protein kaybı, hipotermi, yüksek debili kalp yetmezliği, sepsis, elektrolit bozukluğu.",
  "Yaklaşım: yatış (çoğu), ısı kontrolü, sıvı-elektrolit, nemlendirici ve ıslak pansuman, düşük-orta potent topikal steroid, şüpheli ilaçları kes.",
  "Psoriazis hastasında sistemik steroidin ani kesilmesi eritrodermik veya püstüler psoriazisi tetikleyebilir."],
 [
  B("tablo", "Değerlendirme", 2,
    tb(["Konu", "Ayrıntı"],
       ["Öykü", "Önceki deri hastalığı, yeni ilaç, steroid kesilmesi, kilo kaybı"],
       ["Muayene", "Isı, nabız, ödem, lenfadenopati, tırnak bulguları"],
       ["Laboratuvar", "Elektrolit, albümin, böbrek, kan kültürü (ateşte), periferik yayma (Sézary hücresi)"],
       ["Tedavi", "Sıcak ortam, sıvı, nemlendirici, topikal steroid, antihistaminik, enfeksiyon tedavisi"],
       refs=["eritrorev"])),
  enteresan(
    "Eritrodermide deri kan akımı o kadar artar ki kalbin debisinin önemli bir kısmı deriye gider; yaşlı hastada yüksek debili kalp yetmezliği gelişebilir."),
  hatirlatma(
    "> %90 kızarıklık.",
    "Isı, sıvı, protein kaybı.",
    "İlaçları gözden geçir.",
    "Sistemik steroidi aniden kesme."),
  sinav(
    "Eritrodermanın en sık nedeni önceden var olan dermatoz (psoriazis, egzama).",
    "Sézary sendromu: eritroderma + lenfadenopati + kanda atipik T hücreleri."),
  pratik(
    "Eritrodermik hastayı soğuk ortamda bekletme; hipotermi gelişebilir.",
    "Kan kültürlerini ateş veya hipotermi varsa erken al."),
  vakalar(
    vaka("Kurgu vaka", "65 yaşında psoriazis hastası, başka bir hekimin verdiği prednizolonu birden kesmiş; tüm vücutta kızarıklık ve pullanma, titreme, ısı 35,6 °C, bacaklarda ödem.",
         "Yaklaşım?",
         "Eritrodermik psoriazis: yatış, ısıtma, sıvı-elektrolit, albümin, enfeksiyon taraması, nemlendirici ve ıslak pansuman, dermatoloji ile sistemik tedavi (siklosporin vb.).")),
 ],
 [ERITRO, UTD("Erythroderma in adults", "erythroderma")])

# ---------------------------------------------------------------- Pemfigus
konu("pemfigus", "Pemfigus ve büllöz pemfigoid", CH, "EADV 2020 pemfigus rehberi",
 ["Pemfigus vulgaris: gevşek, kolay patlayan büller ve erozyonlar, ağız mukozası çoğu zaman ilk tutulan yer; Nikolsky pozitif.",
  "Büllöz pemfigoid: yaşlılarda gergin büller, kaşıntı, mukoza nadiren; Nikolsky negatif. Pemfigustan daha sık.",
  "Acil sorunlar: yaygın erozyonlara bağlı sıvı kaybı, enfeksiyon (S. aureus, HSV), ağız lezyonlarına bağlı beslenememe.",
  "Tedavi dermatolojiyle: pemfigusta sistemik steroid + rituksimab; pemfigoidde güçlü topikal steroid.",
  "İlaçlar tetikleyebilir: pemfigusta penisilamin, kaptopril; pemfigoidde DPP-4 inhibitörleri (gliptinler)."],
 [
  B("ayrim", "Ayrım", 2,
    tb(["Özellik", "Pemfigus vulgaris", "Büllöz pemfigoid"],
       ["Yaş", "40-60", "> 70"],
       ["Bül", "Gevşek, kolay patlar", "Gergin"],
       ["Mukoza", "Hemen her zaman", "Nadiren"],
       ["Nikolsky", "Pozitif", "Negatif"],
       ["Seviye", "İntraepidermal (desmoglein)", "Subepidermal (BP180/230)"],
       refs=["eadvpemf20"])),
  enteresan(
    "Pemfigus adı Yunanca 'pemphix' (kabarcık) kelimesinden gelir; steroidlerin kullanımından önce pemfigus vulgarisin ölüm oranı %75'in üzerindeydi."),
  hatirlatma(
    "Gevşek bül + ağız = pemfigus.",
    "Gergin bül + yaşlı = pemfigoid.",
    "Sıvı ve enfeksiyon.",
    "Dermatoloji."),
  sinav(
    "Pemfigus vulgaris desmoglein 3 (ve 1) antikorları ile oluşur.",
    "Büllöz pemfigoid hemidesmozom (BP180, BP230) antikorları ile oluşur."),
  pratik(
    "Büllü hastada eldivenle nazik muayene et; Nikolsky işaretini dene.",
    "Lezyon üzerine yeni ve ağrılı erozyonlar çıkarsa HSV süperenfeksiyonunu düşün."),
  vakalar(
    vaka("Kurgu vaka", "78 yaşında, 2 aydır sitagliptin kullanan diyabetik; kaşıntılı, gergin büller, mukoza normal.",
         "Olası tanı ve yaklaşım?",
         "Büllöz pemfigoid (gliptin ilişkili olabilir): dermatoloji, biyopsi, güçlü topikal steroid; sitagliptinin kesilmesi düşünülür; enfeksiyon ve sıvı durumu.")),
 ],
 [EADV_PEMF, UTD("Pemphigus vulgaris: Initial management", "pemphigus vulgaris")])

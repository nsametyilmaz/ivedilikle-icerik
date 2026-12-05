from yazim import *
from kaynakca import UTD
from kaynakca_endo import *

CH = "endokrin"

# ---------------------------------------------------------------- DKA
konu("diyabetik-ketoasidoz", "Diyabetik ketoasidoz", CH, "ADA/EASD/JBDS/AACE/DTS 2024 hiperglisemik kriz uzlaşısı",
 ["Tanı (2024): glukoz ≥ 200 mg/dL (veya bilinen diyabet) + keton (beta-hidroksibütirat ≥ 3,0 mmol/L veya idrarda ≥ 2+) + pH < 7,3 ve/veya HCO3 < 18 mmol/L.",
  "Sıralama: sıvı, potasyum, insülin; potasyum < 3,5 ise insülini beklet.",
  "İlk saat 1-1,5 L izotonik kristaloid (dengeli kristaloid veya SF), sonra hidrasyona göre 250-500 mL/saat.",
  "Regüler insülin 0,1 U/kg/saat (veya bolussuz 0,14); glukoz < 250 mg/dL olunca dekstroz ekle ve insülini 0,05'e azalt.",
  "Düzelme: BHB < 0,6 mmol/L ve pH ≥ 7,3 veya HCO3 ≥ 18; SC bazal insülini IV kesilmeden 1-2 saat önce yap."],
 [
  B("tani", "Tanı ve şiddet", 3,
    tb(["", "Hafif", "Orta", "Ağır"],
       ["pH", "7,25-7,30", "7,00-7,24", "< 7,00"],
       ["HCO3 (mmol/L)", "15-18", "10-14,9", "< 10"],
       ["Bilinç", "Açık", "Açık veya uykulu", "Stupor veya koma"],
       refs=["dka24"]),
    formul("dkah", "DKA hesapları",
           [gir("na", "Na", "mmol/L", 132, 100, 180, 1), gir("cl", "Cl", "mmol/L", 96, 60, 140, 1), gir("hco3", "HCO3", "mmol/L", 8, 1, 40, 1),
            gir("glu", "Glukoz", "mg/dL", 520, 50, 2000, 1)],
           [cik("Anyon açığı", "na - cl - hco3", "mmol/L", 0),
            cik("Düzeltilmiş Na (×1,6)", "na + 1.6*(glu - 100)/100", "mmol/L", 0),
            cik("Efektif osmolalite", "2*na + glu/18", "mOsm/kg", 0)],
           note="Düzeltilmiş Na tedavi sırasında yükseliyorsa (glukoz düşerken) su açığını yansıtır; ani düşüş beyin ödemi riskidir."),
    li("Tetikleyiciler: enfeksiyon, insülin atlanması, yeni tanı diyabet, MI, inme, pankreatit, ilaçlar (steroid, SGLT2 inhibitörü, antipsikotik), alkol ve madde, gebelik.",
       "Venöz kan gazı yeterli; keton için kapiller veya serum BHB idrar ketonundan daha iyi izlem sağlar.",
       refs=["dka24"])),
  B("tedavi", "Tedavi", 4,
    tb(["Adım", "Uygulama (erişkin)"],
       ["Sıvı", "İlk saat 1-1,5 L; sonra 250-500 mL/saat; düzeltilmiş Na normal-yüksekse %0,45 NaCl düşünülebilir; glukoz < 250'de %5-10 dekstroz ekle"],
       ["Potasyum", "< 3,5: insülini beklet, 10-20 mmol/saat KCl; 3,5-5,0: her litre sıvıya 20-30 mmol; > 5,0: verme, 2 saatte bir ölç"],
       ["İnsülin", "0,1 U/kg/saat (± 0,1 U/kg bolus) veya 0,14 U/kg/saat; glukoz saatte 50-75 mg/dL düşmüyorsa artır"],
       ["Bikarbonat", "Yalnız pH < 7,0 ise düşünülebilir"],
       ["Fosfat", "Yalnız < 1 mg/dL veya kalp-solunum yetmezliğinde"],
       ["Hafif-orta DKA (seçilmiş hasta)", "SC hızlı etkili analog insülin protokolü kullanılabilir [T]"],
       refs=["dka24"]),
    p("Çocukta (ISPAD): insülin bolusu yok, 0,05-0,1 U/kg/saat; sıvı ilk 1 saatte 10-20 mL/kg, açık 24-48 saate yayılarak; beyin ödemi belirtilerinde (baş ağrısı, bradikardi, bilinç bozulması) mannitol 0,5-1 g/kg veya %3 NaCl 2,5-5 mL/kg.", "ispad22")),
  enteresan(
    "DKA'da başlangıç potasyumu genellikle normal veya yüksektir; ama toplam vücut potasyumu ciddi azalmıştır (3-5 mmol/kg). İnsülin başlayınca potasyum hücre içine kayar ve ölümcül hipokalemi gelişebilir."),
  hatirlatma(
    "Sıvı, potasyum, insülin.",
    "K < 3,5: insülin bekler.",
    "Glukoz < 250: dekstroz ekle, insülini kesme.",
    "BHB < 0,6 ve pH ≥ 7,3 = düzelme.",
    "SC bazal 1-2 saat önce."),
  sinav(
    "DKA'da en sık tetikleyici enfeksiyon ve insülin uyumsuzluğu.",
    "Çocukta DKA'nın en önemli ölüm nedeni beyin ödemi.",
    "Kussmaul solunumu metabolik asidozun solunumsal kompanzasyonudur."),
  pratik(
    "DKA hastasında ilk 2 saatte potasyumu sık ölç; kan gazı cihazı hızlı sonuç verir.",
    "Karın ağrısı DKA'nın kendisinden olabilir ama asidoz düzelince geçmiyorsa cerrahi nedeni ara."),
  vakalar(
    vaka("Kurgu vaka", "19 yaşında tip 1 diyabetik, 70 kg, kusma ve karın ağrısı; glukoz 520, pH 7,08, HCO3 8, BHB 6,2, K 4,6, Na 132, Cl 96.",
         "Tedavi?",
         "Orta-ağır DKA (AA 28). 1 L izotonik kristaloid ilk saatte, sonra 250-500 mL/saat + her litreye 20-30 mmol KCl; regüler insülin 7 U/saat; glukoz < 250'de %10 dekstroz ve 3,5 U/saat; tetikleyiciyi ara (enfeksiyon, insülin atlama).")),
 ],
 [DKA, ISPAD, UTD("Diabetic ketoacidosis and hyperosmolar hyperglycemic state in adults: Treatment", "diabetic ketoacidosis treatment adults")])

# ---------------------------------------------------------------- HHS
konu("hiperozmolar-hiperglisemik-durum", "Hiperozmolar hiperglisemik durum", CH, "ADA/EASD/JBDS/AACE/DTS 2024",
 ["Tanı: glukoz ≥ 600 mg/dL, efektif osmolalite > 300 mOsm/kg (total > 320), belirgin ketoz ve asidoz yok (pH ≥ 7,3, HCO3 ≥ 15, BHB < 3).",
  "Genellikle yaşlı tip 2 diyabetlide, günler içinde gelişen dehidratasyon; sıvı açığı 100-200 mL/kg.",
  "Önce sıvı: izotonik kristaloid; sıvıyla glukoz düşmeyi bırakınca insülin (0,05 U/kg/saat).",
  "Osmolaliteyi yavaş düşür: saatte 3-8 mOsm/kg; Na düşüşü 24 saatte ≤ 10 mmol/L.",
  "Tromboz riski yüksek: VTE profilaksisi."],
 [
  B("tedavi", "Tedavi", 3,
    li("Sıvı: ilk saat 1 L, sonra 250-500 mL/saat; yaşlı ve kalp hastasında yakın izlem; ilk 24 saatte açığın yaklaşık yarısı.",
       "Glukoz sıvıyla saatte 50-100 mg/dL düşer; düşüş durursa insülin 0,05 U/kg/saat başla (ketoz varsa erken başla).",
       "Glukoz < 300 mg/dL olunca %5 dekstroz ekle; hedef ilk 24 saatte 250-300 mg/dL.",
       "Düzeltilmiş Na başlangıçta yükselebilir; osmolalite düştüğü sürece kabul edilebilir.",
       "Potasyum DKA protokolündeki gibi.",
       "Tetikleyici: enfeksiyon (pnömoni, ÜSE), inme, MI, ilaçlar (steroid, diüretik, antipsikotik).",
       refs=["dka24"])),
  enteresan(
    "HHS mortalitesi DKA'dan yaklaşık 10 kat yüksektir; bunun nedeni hastaların yaşlı ve çok hastalıklı olması ile tetikleyici hastalığın ağırlığıdır."),
  hatirlatma(
    "Önce sıvı.",
    "İnsülin düşük doz ve geç.",
    "Osmolaliteyi yavaş düşür.",
    "VTE profilaksisi."),
  sinav(
    "HHS'de bilinç bozukluğu osmolalite > 320 ile ilişkilidir; daha düşük osmolalitede koma varsa başka neden ara.",
    "DKA ve HHS birlikte (karma) olabilir."),
  pratik(
    "Yaşlı hastada sıvı tedavisi sırasında akciğer ve kalbi sık değerlendir; ultrasonla VCI ve B çizgilerini izle.",
    "Na ve glukozu 1-2 saatte bir ölç; ilk 6 saat hesap tablosu tut."),
  vakalar(
    vaka("Kurgu vaka", "82 yaşında tip 2 diyabetik, 4 gündür az yemiş içmiş, konfüzyon; glukoz 980, Na 148, pH 7,34, BHB 0,8.",
         "Tanı ve tedavi?",
         "HHS (efektif osm ≈ 2 × 148 + 54 = 350). İzotonik kristaloid, glukoz düşüşü durunca insülin 0,05 U/kg/saat, osmolaliteyi saatte 3-8 düşür, potasyum, VTE profilaksisi, tetikleyiciyi (pnömoni, ÜSE) ara.")),
 ],
 [DKA, UTD("Diabetic ketoacidosis and hyperosmolar hyperglycemic state in adults: Treatment", "hyperosmolar hyperglycemic state")])

# ---------------------------------------------------------------- Hipoglisemi
konu("hipoglisemi", "Hipoglisemi", CH, "ADA 2026",
 ["Düzey 1: < 70 mg/dL; düzey 2: < 54 mg/dL; düzey 3: yardım gerektiren ağır olay (bilinç değişikliği).",
  "Bilinci açıkta 15-20 g oral glukoz, 15 dakika sonra tekrar ölç (15-15 kuralı).",
  "Bilinç bozuk: 25 g IV dekstroz (%10 250 mL tercih); IV yoksa glukagon 1 mg IM veya 3 mg intranazal.",
  "Sülfonilüre veya uzun etkili insülin kaynaklı hipoglisemi tekrarlar: yatış, dekstroz infüzyonu, sülfonilürede oktreotid.",
  "Diyabeti olmayan hastada hipoglisemi: alkol, sepsis, karaciğer veya böbrek yetmezliği, adrenal yetmezlik, insülinoma, gizli ilaç kullanımı."],
 [
  B("yonetim", "Yönetim ve taburculuk", 3,
    tb(["Neden", "Gözlem ve tedavi"],
       ["Kısa etkili insülin, bilinen neden (öğün atlama)", "Düzeldikten sonra yemek yiyip 2-4 saat normal kalırsa taburcu düşünülebilir"],
       ["Uzun etkili insülin (aşırı doz)", "Uzun süre (24 saat ve üstü) dekstroz infüzyonu ve izlem"],
       ["Sülfonilüre", "En az 24 saat izlem (böbrek yetmezliğinde daha uzun); oktreotid 50 µg SC 6-8 saatte bir"],
       ["Alkol", "Tiamin, dekstroz, beslenme"],
       ["Sepsis, karaciğer yetmezliği", "Altta yatan hastalığın tedavisi, infüzyon"],
       refs=["ada26"]),
    li("Whipple üçlüsü: hipoglisemi belirtileri + düşük glukoz + glukoz verilince düzelme.",
       "Diyabeti olmayan hastada tedavi öncesi kan örneği (glukoz, insülin, C-peptid, beta-hidroksibütirat, sülfonilüre taraması) altta yatan nedeni bulmaya yarar.",
       "Ayrıntılı dozlar: İlaçlar sekmesinde 'Dekstroz'.",
       refs=["ada26"])),
  enteresan(
    "Yüksek insülin ve düşük C-peptid dışarıdan insülin verildiğini gösterir; yüksek insülin ve yüksek C-peptid ise insülinoma veya sülfonilüre kullanımını."),
  hatirlatma(
    "15-15 kuralı.",
    "Bilinç bozuk: 25 g IV dekstroz.",
    "Glukagon 1 mg IM.",
    "Sülfonilüre: en az 24 saat, oktreotid."),
  sinav(
    "Beta blokerler hipogliseminin adrenerjik belirtilerini maskeler (terleme maskelenmez).",
    "Glukagon glikojen depoları boş olan (alkolik, açlık) hastada etkisizdir."),
  pratik(
    "Hipoglisemi nedeniyle gelen yaşlı diyabetik hastanın ilaçlarını gözden geçir; sülfonilüreyi kesip daha güvenli seçenek öner.",
    "Ambulansla gelip düzelen hastanın 'evde kalmak' isteğini değerlendirirken ilacın türünü ve yalnız yaşayıp yaşamadığını sor."),
  vakalar(
    vaka("Kurgu vaka", "75 yaşında, glimepirid kullanan, kreatinin 2,1; bilinç bulanıklığı, glukoz 32. Dekstrozla düzeliyor.",
         "Yaklaşım?",
         "Sülfonilüre hipoglisemisi + böbrek yetmezliği: %10 dekstroz infüzyonu, oktreotid 50 µg SC 6-8 saatte bir, en az 24 saat (muhtemelen daha uzun) izlem; glimepiridi kes.")),
 ],
 [ADA, UTD("Hypoglycemia in adults with diabetes mellitus", "hypoglycemia adults diabetes")])

# ---------------------------------------------------------------- Adrenal kriz
konu("adrenal-kriz", "Adrenal kriz", CH, "Endocrine Society 2016",
 ["Hipotansiyon ve şok (sıvı ve vazopressöre yanıtsız olabilir), kusma, karın ağrısı, konfüzyon; hiponatremi, hiperkalemi, hipoglisemi.",
  "Risk: bilinen adrenal yetmezlik (Addison), uzun süreli steroid kullanımı ve ani kesilmesi, hipofiz hastalığı, sepsis, adrenal kanama (antikoagülan, meningokoksemi).",
  "Tedaviyi bekletme: hidrokortizon 100 mg IV/IM hemen, sonra 200 mg/24 saat.",
  "İzotonik sıvı (ilk saat 1 L), hipoglisemide dekstroz.",
  "Tetikleyiciyi tedavi et (enfeksiyon en sık)."],
 [
  B("tedavi", "Tanı ve tedavi", 3,
    li("Tedavi öncesi mümkünse kortizol ve ACTH için kan al; sonucu bekleme.",
       "Hidrokortizon 100 mg IV bolus, ardından 50 mg 6 saatte bir veya 200 mg/24 saat infüzyon; 24-72 saat sonra azaltılarak oral doza.",
       "Hidrokortizon yoksa deksametazon 4 mg IV (mineralokortikoid etkisi yok) [T].",
       "Çocuk: 50-100 mg/m² (bebek 25 mg, 1-12 yaş 50 mg, ergen 100 mg).",
       "Hastalık kuralları: ateş veya hastalıkta oral dozu 2-3 katına çıkar; kusmada IM hidrokortizon; acil kartı ve enjeksiyon kiti.",
       refs=["endoai16"])),
  enteresan(
    "Primer adrenal yetmezlikte ACTH yüksekliğine bağlı deri ve mukozalarda hiperpigmentasyon görülür; John F. Kennedy'nin bronz teni de Addison hastalığıyla ilişkilendirilir."),
  hatirlatma(
    "Hidrokortizon 100 mg hemen.",
    "Kortizolü al, bekleme.",
    "Sıvı + dekstroz.",
    "Tetikleyiciyi bul."),
  sinav(
    "Hiponatremi + hiperkalemi + hipoglisemi + hipotansiyon: adrenal kriz.",
    "Sekonder (hipofizer) yetmezlikte mineralokortikoid korunur, hiperkalemi olmaz.",
    "Waterhouse-Friderichsen: meningokoksemide iki taraflı adrenal kanama."),
  pratik(
    "Steroid kullanan ve vazopressöre yanıtsız şoktaki hastada adrenal krizi düşün ve hidrokortizon ver.",
    "Adrenal yetmezlikli hastaların çoğu yanlarında acil kartı taşır; çantasını kontrol et."),
  vakalar(
    vaka("Kurgu vaka", "Romatoid artrit için yıllardır prednizolon kullanan, 1 haftadır kesmiş hasta; kusma, KB 78/40, Na 129, glukoz 58.",
         "Tedavi?",
         "Adrenal kriz (steroid kesilmesi): hidrokortizon 100 mg IV, izotonik sıvı ve dekstroz, sonra 200 mg/24 saat; tetikleyiciyi ara.")),
 ],
 [ADRENAL, UTD("Treatment of adrenal insufficiency in adults", "adrenal crisis treatment")])

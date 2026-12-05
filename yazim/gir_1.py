from yazim import *
from kaynakca import UTD
from kaynakca_gir import *
from kaynakca_orto import FIB_COCH

CH = "analjezi-sedasyon-girisimler"

# ---------------------------------------------------------------- Multimodal analjezi
konu("acil-serviste-analjezi-multimodal", "Acil serviste analjezi (multimodal)", CH, "ACEP 2020 opioid politikası + Chang 2017",
 ["Ağrıyı ölç (0-10) ve yeniden değerlendir; yetersiz analjezi acilde en sık sorunlardan biridir.",
  "Multimodal: parasetamol + NSAİİ temeldir; çoğu kas-iskelet ağrısında opioid kadar etkili (Chang 2017).",
  "Opioid gerekiyorsa en düşük etkili doz, kısa süre; taburculukta 3 günden az reçete.",
  "Alternatifler: düşük doz ketamin (0,1-0,3 mg/kg IV, 10-15 dk'da), rejyonal blok, IV lidokain (renal kolik, seçilmiş), topikal NSAİİ, sıcak-soğuk uygulama.",
  "Özel gruplar: yaşlıda NSAİİ ve opioid dikkatli; böbrek yetmezliğinde morfinden kaçın (metabolit birikimi)."],
 [
  B("doz", "Basamaklar", 3,
    tb(["İlaç", "Erişkin doz", "Dikkat"],
       ["Parasetamol", "1 g oral/IV, 6 saatte bir (en çok 4 g/gün; KC hastalığı, < 50 kg: 15 mg/kg)", "Karaciğer"],
       ["İbuprofen", "400 mg oral (400 mg üstünde analjezik tavan)", "GİS, böbrek, KY"],
       ["Ketorolak", "10-15 mg IV/IM (tavan etkisi; 30 mg ek yarar sağlamaz)", "GİS, böbrek"],
       ["Morfin", "0,05-0,1 mg/kg IV, titre", "Hipotansiyon, böbrek yetmezliği"],
       ["Fentanil", "1 µg/kg IV veya 1,5 µg/kg intranazal", "Hızlı, hemodinamik stabil"],
       ["Ketamin (subdisosiyatif)", "0,1-0,3 mg/kg IV yavaş", "Disfori; psikozda kaçın"],
       ["Lidokain IV", "1,5 mg/kg 10 dk (en çok 200 mg) [T]", "Aritmi, KC; seçilmiş hasta"],
       refs=["acepopi20", "chang17", "ketan"]),
    formul("analjezi", "Ağırlığa göre analjezik dozları",
           [gir("kg", "Ağırlık", "kg", 70, 30, 200, 1)],
           [cik("Morfin 0,1 mg/kg", "0.1*kg", "mg", 1), cik("Fentanil 1 µg/kg", "kg", "µg", 0),
            cik("Ketamin 0,3 mg/kg", "0.3*kg", "mg", 0), cik("Parasetamol (< 50 kg ise 15 mg/kg)", "kg < 50 ? 15*kg : 1000", "mg", 0)],
           note="Yaşlı ve kırılgan hastada başlangıç dozlarını yarıya indir ve titre et.")),
  enteresan(
    "Ketorolakın analjezik etkisi 10 mg'da tavan yapar; 30 mg aynı ağrı kontrolünü sağlar ama daha fazla yan etki riski taşır. 'Daha çok her zaman daha iyi' değildir."),
  hatirlatma(
    "Ağrıyı ölç ve tekrar ölç.",
    "Parasetamol + NSAİİ temel.",
    "Opioid: düşük doz, kısa süre.",
    "Ketamin ve blok alternatif."),
  sinav(
    "Renal kolikte NSAİİ opioidlerden daha etkili veya eşittir.",
    "Böbrek yetmezliğinde morfin-6-glukuronid birikir."),
  pratik(
    "Triyajda ağrı kesiciyi erken başlatan protokoller hastanın memnuniyetini ve bekleme deneyimini iyileştirir.",
    "Taburcu ederken ağrı kesicinin nasıl ve ne kadar alınacağını yazılı ver."),
  vakalar(
    vaka("Kurgu vaka", "35 yaşında, ayak bileği burkulması, ağrı 8/10, 70 kg, alerji yok.",
         "Analjezi?",
         "Parasetamol 1 g + ibuprofen 400 mg oral, buz ve elevasyon; 30-60 dk sonra yeniden değerlendir; gerekirse kısa etkili opioid değil önce fonksiyonel destek ve tekrar NSAİİ.")),
 ],
 [ACEP_OPI, CHANG, KETAMIN_AN, UTD("Evaluation and management of acute pain in the emergency department", "emergency department analgesia multimodal")])

# ---------------------------------------------------------------- Ketamin
konu("ketamin", "Ketamin", CH, "Green 2011 + ASRA 2018",
 ["NMDA reseptör antagonisti; doza göre analjezi, disosiyatif sedasyon veya anestezi sağlar.",
  "Solunum ve havayolu refleksleri büyük ölçüde korunur; KB ve nabzı genellikle artırır (katekolamin tükenmiş şokta düşürebilir).",
  "Dozlar: analjezi 0,1-0,3 mg/kg IV; disosiyatif sedasyon 1-1,5 mg/kg IV veya 4-5 mg/kg IM; RSI indüksiyon 1-2 mg/kg IV (şokta 0,5-1 mg/kg).",
  "Yan etkiler: çıkış reaksiyonu (erişkinde daha sık), kusma, hipersalivasyon, laringospazm (nadir), hipertansiyon.",
  "Eski bilginin aksine kafa travmasında KİBAS'ı anlamlı artırmaz; kullanılabilir."],
 [
  B("doz", "Doz hesaplayıcı", 3,
    formul("ket", "Ketamin dozları",
           [gir("kg", "Ağırlık", "kg", 70, 3, 200, 1)],
           [cik("Analjezi 0,2 mg/kg IV", "0.2*kg", "mg", 0),
            cik("Sedasyon 1 mg/kg IV", "kg", "mg", 0),
            cik("Sedasyon 4 mg/kg IM", "4*kg", "mg", 0),
            cik("RSI 1,5 mg/kg IV", "1.5*kg", "mg", 0),
            cik("Ajitasyon 4 mg/kg IM (en çok 500 mg) [T]", "min(4*kg, 500)", "mg", 0)],
           note="Şok ve yaşlıda indüksiyon dozunu azalt. Obezde yağsız ağırlık kullan."),
    tb(["Kontrendikasyon veya dikkat", "Not"],
       ["< 3 ay", "Havayolu komplikasyonu riski (göreceli)"],
       ["Bilinen psikoz", "Kötüleşme"],
       ["Kontrolsüz hipertansiyon, AKS, aort diseksiyonu", "Sempatik uyarı"],
       ["Aktif üst solunum yolu enfeksiyonu, havayolu girişimi", "Laringospazm"],
       refs=["ketsed", "ketan"])),
  enteresan(
    "Ketamin 1962'de fensiklidinin (PCP) daha güvenli bir türevi olarak sentezlendi; Dünya Sağlık Örgütü'nün temel ilaçlar listesindedir ve dünyada en yaygın kullanılan anesteziklerden biridir."),
  hatirlatma(
    "0,1-0,3 analjezi.",
    "1-1,5 IV / 4-5 IM sedasyon.",
    "Havayolu korunur.",
    "Kafa travmasında kullanılabilir."),
  sinav(
    "Disosiyatif sedasyonda nistagmus ve gözler açık olabilir.",
    "Laringospazm tedavisi: çene itme, pozitif basınç, gerekirse süksinilkolin."),
  pratik(
    "Analjezik dozu 10-15 dakikada infüzyon olarak vermek disforiyi azaltır.",
    "Çıkış reaksiyonu için sessiz ortam; gerekirse midazolam 1-2 mg."),
  vakalar(
    vaka("Kurgu vaka", "80 kg erkek, omuz çıkığı redüksiyonu için sedasyon gerekiyor; KB 130/80.",
         "Doz?",
         "Ketamin 1-1,5 mg/kg IV (80-120 mg) yavaş, gerekirse 0,5 mg/kg ek; monitör, kapnografi, havayolu malzemesi hazır.")),
 ],
 [KETAMIN_SED, KETAMIN_AN, UTD("Ketamine: Drug information / procedural sedation in adults", "ketamine emergency department")])

# ---------------------------------------------------------------- Prosedürel sedasyon
konu("prosedurel-sedasyon", "Prosedürel sedasyon", CH, "ACEP 2014 + çok disiplinli konsensus 2019",
 ["Hazırlık: endikasyon, ASA sınıfı, havayolu değerlendirmesi, onam, açlık durumu (sedasyonu geciktirme nedeni değil, risk değerlendirmesinin parçası).",
  "Ekip: sedasyonu yapan ve işlemi yapan ayrı kişi olmalı; monitör (SpO₂, EKG, KB, kapnografi), O₂, aspiratör, havayolu malzemesi, antidotlar.",
  "Kapnografi hipoventilasyonu SpO₂ düşmeden önce gösterir.",
  "İlaç seçimi işleme göre: kısa ağrılı işlem için propofol ± fentanil, ketamin, ketofol; anksiyolizde midazolam.",
  "Taburculuk: bazal bilinç, stabil vital bulgular, sıvı alabilme; refakatçi ve yazılı öneriler."],
 [
  B("ilac", "İlaçlar (erişkin)", 3,
    tb(["İlaç", "Doz", "Not"],
       ["Propofol", "0,5-1 mg/kg IV, sonra 0,25-0,5 mg/kg", "Analjezi yok, hipotansiyon, apne; hızlı derlenme"],
       ["Ketamin", "1-1,5 mg/kg IV", "Havayolu refleksleri korunur"],
       ["Ketofol", "Ketamin + propofol 0,5 + 0,5 mg/kg", "Hemodinamik denge"],
       ["Etomidat", "0,1-0,15 mg/kg IV", "Miyoklonus, hemodinamik stabil"],
       ["Midazolam + fentanil", "Midazolam 0,02-0,05 mg/kg + fentanil 1 µg/kg", "Titre et; antidotları var"],
       ["Nalokson / flumazenil", "0,04-0,4 mg / 0,2 mg", "Flumazenil kronik benzodiazepin kullananda nöbet yapabilir"],
       refs=["icaps20", "ketsed"]),
    tb(["ASA", "Tanım"],
       ["I", "Sağlıklı"],
       ["II", "Hafif sistemik hastalık"],
       ["III", "Ciddi sistemik hastalık"],
       ["IV", "Yaşamı sürekli tehdit eden hastalık"],
       refs=["icaps20"])),
  enteresan(
    "Acil serviste prosedürel sedasyon sırasında ciddi advers olay (aspirasyon, entübasyon, ölüm) binde birin altındadır; olayların büyük kısmı geçici desatürasyondur ve basit havayolu manevralarıyla düzelir."),
  hatirlatma(
    "Ayrı kişi sedasyon yapar.",
    "Kapnografi.",
    "Açlık kural değil.",
    "Antidotlar hazır."),
  sinav(
    "Sedasyon derinlikleri: minimal (anksiyoliz), orta, derin, genel anestezi.",
    "Propofol yumurta veya soya alerjisinde kontrendike değildir (güncel kanıt)."),
  pratik(
    "İşlem öncesi 'kontrol listesi' oku: kim ne yapacak, malzeme tam mı?",
    "Yaşlıda propofolü yarı dozla ve yavaş titre et."),
  vakalar(
    vaka("Kurgu vaka", "60 yaşında, 80 kg, ASA II; atriyal flutter için elektif kardiyoversiyon.",
         "Sedasyon?",
         "Propofol 0,5 mg/kg (40 mg) yavaş, gerekirse 20 mg ek veya etomidat 0,1 mg/kg; kapnografi, O₂, havayolu malzemesi hazır.")),
 ],
 [ICAPS, KETAMIN_SED, UTD("Procedural sedation in adults in the emergency department: General considerations, preparation, monitoring, and mitigating complications", "procedural sedation adults")])

# ---------------------------------------------------------------- Rejyonal bloklar
konu("rejyonal-bloklar-femoral-fasya-iliaka-serratus", "Rejyonal bloklar (femoral, fasya iliaka, serratus)", CH, "Cochrane 2020 + ASRA LAST",
 ["USG eşliğinde bloklar acilde opioid ihtiyacını azaltır; kalça kırığında fasya iliaka, kot kırıklarında serratus anterior plan bloğu.",
  "Lokal anestezik toksisitesi (LAST): perioral uyuşma, metalik tat, kulak çınlaması, nöbet, aritmi, arrest; tedavi %20 lipid emülsiyonu.",
  "Toplam dozu önceden hesapla (bupivakain 2 mg/kg, ropivakain 3 mg/kg, lidokain 4,5 mg/kg).",
  "Her 3-5 mL'de bir aspire et, iğne ucunu her zaman gör, enjeksiyonda direnç olursa dur.",
  "Kompartman sendromu riski olan ekstremitede (tibia kırığı) bloğu ortopediyle konuş."],
 [
  B("bloklar", "Bloklar", 3,
    tb(["Blok", "Endikasyon", "Hedef", "Hacim (tipik)"],
       ["Fasya iliaka (suprainguinal)", "Kalça ve femur proksimal kırığı", "Fasya iliaka altı, iliak kas üzeri", "30-40 mL"],
       ["Femoral sinir", "Femur cisim kırığı, diz önü", "Femoral arterin lateralinde", "10-20 mL"],
       ["Serratus anterior plan", "Kot kırıkları, göğüs duvarı", "Orta aksiller hatta serratus üstü veya altı", "20-30 mL"],
       ["Hematom bloğu", "Distal radius kırığı", "Kırık hattı", "10 mL %1 lidokain"],
       ["Digital blok", "Parmak", "Parmak tabanı", "2-4 mL"],
       refs=["fibcoch", "serratus"]),
    formul("last", "Lokal anestezik üst doz",
           [gir("kg", "Ağırlık", "kg", 70, 10, 150, 1)],
           [cik("Bupivakain (2 mg/kg, en çok 150 mg)", "min(2*kg, 150)", "mg", 0),
            cik("Ropivakain (3 mg/kg, en çok 225 mg) [T]", "min(3*kg, 225)", "mg", 0),
            cik("Lidokain adrenalinsiz (4,5 mg/kg, en çok 300 mg)", "min(4.5*kg, 300)", "mg", 0),
            cik("Lipid %20 bolus (1,5 mL/kg)", "1.5*kg", "mL", 0)],
           note="LAST: lipid %20 1,5 mL/kg 2-3 dk bolus, sonra 0,25 mL/kg/dk; nöbet için benzodiazepin; arrestte düşük doz adrenalin (≤ 1 µg/kg)."),
    li("LAST'ta propofol (kardiyak depresyon) ve vazopressin önerilmez; uzamış CPR gerekebilir.",
       refs=["last20"])),
  enteresan(
    "Lipid emülsiyonunun LAST'taki etkisi 1998'de Guy Weinberg'in sıçan deneyleriyle keşfedildi; lipitin, yağda çözünen lokal anesteziği kalpten 'çekip aldığı' (lipid sink) düşünülür."),
  hatirlatma(
    "Dozu önceden hesapla.",
    "İğne ucunu gör, aspire et.",
    "Lipid %20 hazır.",
    "Kompartman riskini konuş."),
  sinav(
    "LAST'ta erken belirtiler: perioral uyuşma, metalik tat, tinnitus.",
    "Bupivakain kardiyotoksisitesi lidokainden fazladır."),
  pratik(
    "Blok yapacağın her yerde lipid emülsiyonu ve LAST kontrol listesi bulunsun.",
    "Bloktan önce ve sonra nörolojik muayeneyi kaydet."),
  vakalar(
    vaka("Kurgu vaka", "Kot kırıkları olan 70 kg yaşlı hasta, derin solunum yapamıyor, opioide rağmen ağrı 8/10.",
         "Seçenek?",
         "USG eşliğinde serratus anterior plan bloğu (ör. %0,25 bupivakain 25-30 mL, 140 mg sınırının altında), solunum fizyoterapisi; LAST için monitör ve lipid hazır.")),
 ],
 [FIB_COCH, SERRATUS, LAST, UTD("Overview of peripheral nerve blocks", "fascia iliaca block emergency")])

# ---------------------------------------------------------------- Santral venöz kateter
konu("santral-venoz-kateter", "Santral venöz kateter", CH, "Cochrane 2015 + 3SITES 2015",
 ["Endikasyonlar: vazopresör, periferik yolu olmayan hasta, irritan ilaçlar, hemodiyaliz, transvenöz pace.",
  "İnternal juguler ve femoral girişte USG eşliği komplikasyonları azaltır (Cochrane); subklavyende de USG kullanılabilir.",
  "Tam steril önlemler: kep, maske, steril önlük, eldiven, büyük örtü; klorheksidin-alkol cilt antisepsisi.",
  "Seldinger tekniği: iğne, kılavuz tel, dilatör, kateter; teli hiç bırakma.",
  "Subklavyen giriş enfeksiyon ve tromboz açısından en düşük, pnömotoraks açısından en yüksek risklidir (3SITES)."],
 [
  B("yer", "Giriş yerleri", 3,
    tb(["Yer", "Avantaj", "Dezavantaj"],
       ["İnternal juguler", "USG ile kolay, basılabilir", "Pnömotoraks (az), hasta konforu"],
       ["Subklavyen", "Düşük enfeksiyon ve tromboz", "Pnömotoraks, basılamaz kanama"],
       ["Femoral", "CPR sırasında, hızlı, pnömotoraks yok", "Daha yüksek enfeksiyon ve tromboz"],
       refs=["3sites", "usgcvc"]),
    li("Yerleşim sonrası: venöz kan rengi/basıncı, USG ile telin vende görülmesi, akciğer grafisi (IJ/subklavyen) veya USG 'kabarcık testi'.",
       "Arter ponksiyonu fark edilirse dilatasyon yapma; damar cerrahisine danış.",
       "Komplikasyonlar: arter yaralanması, pnömotoraks, hava embolisi, aritmi, enfeksiyon, tromboz.",
       refs=["usgcvc"])),
  enteresan(
    "1929'da Werner Forssmann kendi koluna üriner kateter takıp floroskopi eşliğinde kalbine kadar ilerletti ve röntgenini çekti; bu cesur deney ona 1956'da Nobel Ödülü kazandırdı."),
  hatirlatma(
    "USG eşliği.",
    "Tam steril önlem.",
    "Teli bırakma.",
    "Arter ponksiyonunu dilate etme."),
  sinav(
    "Hava embolisini önlemek için IJ ve subklavyen girişte Trendelenburg pozisyonu.",
    "Kateter ucu ideal olarak süperior vena kava ile sağ atriyum birleşimindedir."),
  pratik(
    "Tel ve kateteri tek tek sayarak set sayımını işlem sonunda yap.",
    "Mümkünse vazopresörü önce iyi bir periferik yoldan başlat; santral yolu sakin yerleştir."),
  vakalar(
    vaka("Kurgu vaka", "Septik şokta, noradrenalin periferik yoldan başlanmış, yüksek doz gerekiyor; INR 1,8, trombosit 60.000.",
         "Yer seçimi?",
         "USG eşliğinde internal juguler (basılabilir bölge, koagülopati), tam steril önlem; femoral alternatif. Rutin TDP/trombosit gerekmez.")),
 ],
 [USG_CVC, SITES3, UTD("Central venous access in adults: General principles", "central venous catheter ultrasound")])

from yazim import *
from kaynakca import UTD
from kaynakca_toks import LITFL, EX_MET, EX_EG
from kaynakca_elektrolit import *

CH = "sivi-elektrolit-asit-baz"

# ---------------------------------------------------------------- Kalsiyum ve magnezyum
konu("kalsiyum-ve-magnezyum-bozukluklari", "Kalsiyum ve magnezyum bozuklukları", CH, "Endocrine Society 2023 malignite hiperkalsemisi + derlemeler",
 ["Total kalsiyumu albümine göre düzelt veya iyonize kalsiyumu ölç.",
  "Hiperkalsemi (en sık hiperparatiroidi ve malignite): ağır (> 14 mg/dL) veya semptomatikse IV SF, kalsitonin, bisfosfonat (zoledronik asit 4 mg) veya denosumab.",
  "Semptomatik hipokalsemi (tetani, nöbet, QT uzaması): %10 kalsiyum glukonat 10-20 mL 10 dakikada, sonra infüzyon; magnezyumu düzelt.",
  "Hipomagnezemi: magnezyum sülfat 1-2 g IV (torsades'ta 2 g bolus); dirençli hipokalemi ve hipokalseminin nedenidir.",
  "Hipermagnezemi (böbrek yetmezliği, preeklampsi tedavisi): refleks kaybı, hipotansiyon, solunum depresyonu; kalsiyum glukonat ve diyaliz."],
 [
  B("hesap", "Düzeltilmiş kalsiyum", 1,
    formul("ca", "Albümine göre düzeltilmiş kalsiyum",
           [gir("ca", "Total kalsiyum", "mg/dL", 8.0, 3, 20, 0.1), gir("alb", "Albümin", "g/dL", 2.5, 1, 6, 0.1)],
           [cik("Düzeltilmiş Ca", "ca + 0.8*(4 - alb)", "mg/dL", 1)],
           note="Formül kritik hastada güvenilir değildir; mümkünse iyonize kalsiyum (kan gazı) kullan.")),
  B("tedavi", "Tedavi", 4,
    tb(["Durum", "Tedavi"],
       ["Hiperkalsemi, ağır veya semptomatik", "SF 200-300 mL/saat (idrar 100-150 mL/saat hedefi), kalsitonin 4 IU/kg IM/SC 12 saatte bir (48 saat), zoledronik asit 4 mg IV 15 dakikada (böbrek yetmezliğinde denosumab); loop diüretik yalnız sıvı yüklenmesinde"],
       ["Hiperkalsemi + böbrek yetmezliği veya kalp yetmezliği", "Hemodiyaliz (düşük kalsiyumlu diyalizat)"],
       ["Granülomatöz hastalık, lenfoma (D vitamini aracılı)", "Glukokortikoid"],
       ["Hipokalsemi, semptomatik", "%10 kalsiyum glukonat 10-20 mL 10 dakikada, sonra 50-100 mL %10'u 1 L %5 dekstroz veya SF içinde 50 mL/saat [T]"],
       ["Hipomagnezemi", "MgSO4 1-2 g IV 15-60 dakikada; ağırda 4-8 g/gün; oral alabilende oral"],
       ["Torsades de pointes", "MgSO4 2 g IV 1-2 dakikada"],
       ["Hipermagnezemi, semptomatik", "%10 kalsiyum glukonat 10-20 mL, diürez veya diyaliz"],
       refs=["escahm23"]),
    li("Hiperkalsemi belirtileri: 'taşlar, kemikler, karın ağrıları ve psişik inlemeler': böbrek taşı, kemik ağrısı, kabızlık, pankreatit, konfüzyon; EKG'de kısa QT.",
       "Hipokalsemi belirtileri: perioral parestezi, karpopedal spazm, Chvostek ve Trousseau bulguları, nöbet, laringospazm, QT uzaması.",
       "Tiroid veya paratiroid cerrahisi sonrası hipokalsemiye dikkat.",
       refs=["escahm23"])),
  enteresan(
    "Trousseau bulgusu (tansiyon manşonunu sistolik basıncın üstünde 3 dakika şişirince karpal spazm) hipokalsemide Chvostek bulgusundan daha duyarlı ve özgüldür."),
  hatirlatma(
    "Albümine göre düzelt.",
    "Hiperkalsemi: önce SF.",
    "Semptomatik hipokalsemi: Ca glukonat + Mg.",
    "Torsades: Mg 2 g."),
  sinav(
    "Ayaktan hastada en sık hiperkalsemi nedeni primer hiperparatiroidi; yatanlarda malignite.",
    "Hiperkalsemide EKG: kısa QT, Osborn benzeri J dalgası.",
    "Hipomagnezemi PTH salınımını bozarak hipokalsemi yapar."),
  pratik(
    "Masif transfüzyon alan hastada iyonize kalsiyumu izle; sitrat kalsiyumu bağlar.",
    "Kalsiyum glukonatı bikarbonatla aynı yoldan verme."),
  vakalar(
    vaka("Kurgu vaka", "Meme kanseri olan kadın, konfüzyon ve kusma; Ca 15,2 mg/dL, albümin 3,2, kreatinin 1,4.",
         "Tedavi?",
         "Düzeltilmiş Ca ≈ 15,8: SF 200-300 mL/saat, kalsitonin 4 IU/kg, zoledronik asit 4 mg (veya böbrek fonksiyonuna göre denosumab), onkoloji.")),
 ],
 [ES_CA, LITFL_AB, UTD("Treatment of hypercalcemia", "hypercalcemia treatment")])

# ---------------------------------------------------------------- Fosfat
konu("fosfat", "Fosfat bozuklukları", CH, "ASPEN 2020 refeeding uzlaşısı + derlemeler",
 ["Hipofosfatemi (< 2,5 mg/dL; ağır < 1,0): refeeding sendromu, alkolizm, DKA tedavisi, solunum alkalozu, malnütrisyon.",
  "Ağır hipofosfatemi: solunum kası güçsüzlüğü, kalp yetmezliği, rabdomiyoliz, hemoliz, konfüzyon.",
  "Refeeding riski olan hastada beslenmeyi yavaş başlat, tiamin ver, fosfat, potasyum ve magnezyumu izle.",
  "Hiperfosfatemi: böbrek yetmezliği, tümör lizis sendromu, rabdomiyoliz; hipokalsemiye yol açar.",
  "DKA'da fosfat yalnız < 1 mg/dL veya kalp-solunum yetmezliğinde verilir."],
 [
  B("tedavi", "Tedavi", 3,
    tb(["Durum", "Tedavi [T]"],
       ["Hafif-orta hipofosfatemi (1,0-2,5 mg/dL), oral alabilen", "Oral fosfat 1-2 g/gün (fosfor) bölünmüş"],
       ["Ağır (< 1,0) veya semptomatik", "IV sodyum veya potasyum fosfat 0,08-0,16 mmol/kg, 6 saatte (en çok 0,5 mmol/kg); böbrek yetmezliğinde dikkat"],
       ["Hiperfosfatemi, akut", "Fosfat alımını kes, hidrasyon; ağır ve semptomatikse diyaliz"],
       ["Tümör lizis sendromu", "Agresif hidrasyon, rasburikaz (ürik asit), hiperkalemi tedavisi, diyaliz"],
       refs=["aspenrefeed"]),
    li("Refeeding risk faktörleri: BMI < 16-18,5, son 10 günde çok az besin alımı, belirgin kilo kaybı, başlangıçta düşük K/P/Mg, alkol veya kemoterapi.",
       "Refeeding'de ilk 24 saatte günlük enerji 10-20 kcal/kg ile başla, tiamin 100-300 mg/gün ver.",
       refs=["aspenrefeed"])),
  enteresan(
    "Refeeding sendromu ilk kez II. Dünya Savaşı'ndan sonra uzun açlıktan kurtarılan esirlerde, beslendikten sonra ortaya çıkan ani kalp yetmezliği ve ölümlerle tanımlandı."),
  hatirlatma(
    "Refeeding: yavaş besle, tiamin, P-K-Mg izle.",
    "Ağır hipofosfatemi: IV fosfat.",
    "Hiperfosfatemi: tümör lizisi, böbrek yetmezliği."),
  sinav(
    "Refeeding sendromunun biyokimyasal işareti hipofosfatemidir.",
    "Tümör lizis: hiperkalemi, hiperfosfatemi, hiperürisemi, hipokalsemi."),
  pratik(
    "Uzun süre yerde kalmış, alkolik veya yeme bozukluğu olan hastada beslenmeye başlamadan önce fosfatı ölç ve tiamin ver.",
    "IV fosfatı kalsiyum içeren sıvıyla aynı yoldan verme."),
  vakalar(
    vaka("Kurgu vaka", "Anoreksiya nervoza, BMI 14, nazogastrik beslenme başlanmış; 2. gün halsizlik ve nefes darlığı, fosfat 0,8 mg/dL.",
         "Tanı ve tedavi?",
         "Refeeding sendromu: beslenme hızını azalt, IV fosfat (ör. 0,16 mmol/kg 6 saatte), potasyum ve magnezyum replasmanı, tiamin, kardiyak monitör.")),
 ],
 [REFEED, UTD("Hypophosphatemia: Evaluation and treatment", "hypophosphatemia treatment")])

# ---------------------------------------------------------------- Kan gazı yorumu
konu("kan-gazi-yorumu", "Kan gazı yorumu", CH, "Berend 2014 (NEJM) fizyolojik yaklaşım",
 ["Basamaklar: pH (asidemi/alkalemi), birincil bozukluk (HCO3 mü PCO2 mi), kompanzasyon beklenen düzeyde mi, anyon açığı, delta oranı, osmolar açık.",
  "Metabolik asidozda beklenen PCO2 (Winter): 1,5 × HCO3 + 8 (± 2).",
  "Metabolik alkalozda beklenen PCO2: 0,7 × HCO3 + 21 (± 2).",
  "Venöz kan gazı pH ve HCO3 için arteriyele yakın; venöz PCO2 normalse arteriyel hiperkapni büyük ölçüde dışlanır.",
  "Anyon açığını albümine göre düzelt: her 1 g/dL albümin düşüşü açığı yaklaşık 2,5 azaltır."],
 [
  B("hesap", "Hesaplayıcı", 4,
    formul("abg", "Kan gazı analizi",
           [gir("ph", "pH", "", 7.25, 6.5, 7.8, 0.01), gir("pco2", "PCO2", "mmHg", 30, 5, 150, 1), gir("hco3", "HCO3", "mmol/L", 12, 2, 60, 1),
            gir("na", "Na", "mmol/L", 138, 100, 180, 1), gir("cl", "Cl", "mmol/L", 104, 60, 140, 1), gir("alb", "Albümin", "g/dL", 4, 1, 6, 0.1)],
           [cik("Anyon açığı", "na - cl - hco3", "mmol/L", 0),
            cik("Albümine göre düzeltilmiş AA", "na - cl - hco3 + 2.5*(4 - alb)", "mmol/L", 0),
            cik("Metabolik asidozda beklenen PCO2 (Winter)", "1.5*hco3 + 8", "mmHg", 0),
            cik("Metabolik alkalozda beklenen PCO2", "0.7*hco3 + 21", "mmHg", 0),
            cik("Delta oranı (ΔAA / ΔHCO3)", "(na - cl - hco3 + 2.5*(4 - alb) - 12)/(24 - hco3)", "", 2)],
           note="Delta oranı < 0,4: hiperkloremik (normal AA) asidoz; 0,4-0,8: karma; 1-2: saf AA artmış asidoz; > 2: eşlik eden metabolik alkaloz veya önceden yüksek HCO3. Normal AA kurumun laboratuvarına göre 8-12."),
    tb(["Birincil bozukluk", "Beklenen kompanzasyon"],
       ["Metabolik asidoz", "PCO2 = 1,5 × HCO3 + 8 ± 2"],
       ["Metabolik alkaloz", "PCO2 = 0,7 × HCO3 + 21 ± 2 (en çok yaklaşık 55)"],
       ["Akut solunumsal asidoz", "PCO2'deki her 10 mmHg artışta HCO3 +1"],
       ["Kronik solunumsal asidoz", "Her 10 mmHg artışta HCO3 +3,5-4"],
       ["Akut solunumsal alkaloz", "Her 10 mmHg düşüşte HCO3 -2"],
       ["Kronik solunumsal alkaloz", "Her 10 mmHg düşüşte HCO3 -4-5"],
       refs=["berend14"])),
  enteresan(
    "Salisilat zehirlenmesinin klasik kan gazı tablosu karma solunumsal alkaloz ve anyon açığı yüksek metabolik asidozdur; pH normal görünebilir, bu yüzden kompanzasyon hesabı yapmadan 'normal' deme."),
  hatirlatma(
    "pH, birincil bozukluk, kompanzasyon, AA, delta.",
    "Winter: 1,5 × HCO3 + 8.",
    "AA'yı albüminle düzelt.",
    "Venöz gaz çoğu zaman yeterli."),
  sinav(
    "Kompanzasyon hiçbir zaman pH'ı normalin ötesine taşımaz.",
    "Beklenenden yüksek PCO2 eşlik eden solunumsal asidozu gösterir.",
    "Hipoalbüminemi anyon açığını gizler."),
  pratik(
    "Kan gazında laktat, glukoz, K, Na ve iyonize Ca'yı da hızlıca oku; çoğu karar biyokimyayı beklemeden verilir.",
    "Şokta veya ağır hipoperfüzyonda venöz ve arteriyel değerler arasındaki fark artar."),
  vakalar(
    vaka("Kurgu vaka", "DKA'lı hasta: pH 7,10, PCO2 32, HCO3 10, Na 136, Cl 100, albümin 4.",
         "Yorum?",
         "AA = 26 (yüksek). Beklenen PCO2 = 1,5 × 10 + 8 = 23 ± 2; ölçülen 32: eşlik eden solunumsal asidoz (yorgunluk, solunum yetmezliği riski). Delta oranı = 14/14 = 1: saf AA artmış asidoz.")),
 ],
 [ASITBAZ, LITFL_AB, UTD("Simple and mixed acid-base disorders", "acid base disorders interpretation")])

# ---------------------------------------------------------------- Metabolik asidoz
konu("metabolik-asidoz-ve-anyon-acigi", "Metabolik asidoz ve anyon açığı", CH, "Berend 2014 + BICAR-ICU + BICARICU-2",
 ["Anyon açığı yüksek asidoz: laktik asidoz, ketoasidoz (diyabetik, alkolik, açlık), böbrek yetmezliği, toksik alkoller, salisilat, 5-oksoprolin (parasetamol).",
  "Anyon açığı normal (hiperkloremik) asidoz: ishal, renal tübüler asidoz, büyük hacimli SF, üreterosigmoidostomi, asetazolamid.",
  "Laktat yüksekliği her zaman hipoperfüzyon değildir: metformin, beta agonist (salbutamol), adrenalin, karaciğer yetmezliği, nöbet, tiamin eksikliği.",
  "Tedavi altta yatan nedene yöneliktir.",
  "Sodyum bikarbonat: pH ≤ 7,2 + orta-ağır AKI'de **diyaliz ihtiyacını azaltır, mortaliteyi azaltmaz** (BICARICU-2, 2025). Hipervolemik-oligürik hastada diyaliz tercih edilir; diğer durumlarda rutin değil."],
 [
  B("ayirici", "Ayırıcı tanı", 3,
    tb(["Anyon açığı yüksek (GOLD MARK)", ""],
       ["G", "Glikoller (etilen, propilen glikol)"],
       ["O", "5-Oksoprolin (kronik parasetamol)"],
       ["L", "L-laktat"],
       ["D", "D-laktat (kısa bağırsak)"],
       ["M", "Metanol"],
       ["A", "Aspirin (salisilat)"],
       ["R", "Renal yetmezlik"],
       ["K", "Ketoasidoz"],
       refs=["berend14"]),
    li("Normal AA asidozda idrar anyon açığı (Na + K - Cl): negatifse GİS kaybı (ishal), pozitifse RTA.",
       "Osmolar açık yüksek + AA yüksek: toksik alkol düşün (bkz. 'Osmolar açık').",
       "Öglisemik DKA: SGLT2 inhibitörü kullanan hastada glukoz < 250 mg/dL olabilir; keton ölç.",
       refs=["berend14"])),
  B("tedavi", "Tedavi", 2,
    li("Nedene yönelik: perfüzyonu düzelt, DKA'da insülin ve sıvı, toksik alkolde fomepizol ve diyaliz, salisilatta alkalinizasyon ve diyaliz.",
       "Bikarbonat düşün: pH ≤ 7,2 + KDIGO evre 2-3 AKI (hasta hipervolemik değilse; amaç diyalizden kaçınmak); hiperkalemi; trisiklik veya sodyum kanal bloker zehirlenmesi; salisilat; normal AA asidozda bikarbonat kaybı.",
       "Kanıt: BICAR-ICU (2018) genel grupta mortaliteyi değiştirmedi, AKI alt grubunda yarar işareti verdi. Bunu test eden BICARICU-2 (2025, n = 627, pH ≤ 7,20 + orta-ağır AKI): 90. gün mortalite %62,1'e %61,7 (fark yok), diyaliz %35'e %50 (azaldı).",
       "Laktik asidoz (şok) ve DKA'da bikarbonat sonucu iyileştirmez; önce nedeni tedavi et (DKA'da yalnız çok ağır asidozda, pH < 6,9-7,0).",
       "Hedef HCO3 20-22, pH > 7,2; açık ≈ 0,5 × kg × (hedef − ölçülen HCO3), ilk 24 saatte yarısı. Hesaplayıcı ve hız tablosu: 'Akut böbrek hasarı' konusu, bikarbonat bölümü.",
       "Bikarbonat yan etkileri: hipernatremi, sıvı yüklenmesi, hipokalsemi, hücre içi asidoz (ventilasyon artırılmazsa).",
       "Entübe ediyorsan dakika ventilasyonunu hastanın önceki düzeyine yakın tut.",
       refs=["bicaricu", "bicaricu2"])),
  enteresan(
    "Normal salin yaklaşık 154 mmol/L klor içerir; plazmanın 100 mmol/L civarındaki klorundan çok fazladır. Büyük hacim SF bu yüzden hiperkloremik asidoz yapar."),
  hatirlatma(
    "AA yüksek: GOLD MARK.",
    "AA normal: ishal, RTA, SF.",
    "Laktat her zaman şok değildir.",
    "Bikarbonat seçilmiş hastaya."),
  sinav(
    "Tip 1 RTA (distal): idrar pH > 5,5, hipokalemi, taş. Tip 4 RTA: hiperkalemi (hipoaldosteronizm).",
    "Alkolik ketoasidozda beta-hidroksibütirat baskındır; idrar dipstik ketonu düşük çıkabilir.",
    "D-laktat standart laktat testinde ölçülmez.",
    "BICARICU-2: ağır asidoz + orta-ağır AKI'de bikarbonat mortaliteyi değiştirmedi, diyaliz ihtiyacını azalttı."),
  pratik(
    "Astımlı hastada yüksek laktatı salbutamol etkisi olarak düşün ama hipoperfüzyonu da dışla.",
    "Metformin kullanan AKI'li hastada laktat > 20 mmol/L ya da pH ≤ 7,0 ise diyaliz (EXTRIP); laktat 15-20 ya da pH 7,0-7,1 ise diyalizi tartış."),
  vakalar(
    vaka("Kurgu vaka", "Kronik alkolik, kusma, pH 7,22, HCO3 11, AA 26, glukoz 92, laktat 2,5, osmolar açık 8.",
         "Tanı?",
         "Alkolik ketoasidoz (glukoz normal, beta-hidroksibütirat yüksek). Tedavi: tiamin, dekstrozlu sıvı, elektrolit (K, Mg, P) replasmanı; insülin gerekmez.")),
 ],
 [ASITBAZ, BICAR, BICAR2, LITFL_AB, UTD("Approach to the adult with metabolic acidosis", "metabolic acidosis approach adults")])

# ---------------------------------------------------------------- Metabolik alkaloz
konu("metabolik-alkaloz", "Metabolik alkaloz", CH, "AJKD 2022 metabolik alkaloz derlemesi",
 ["En sık nedenler: kusma veya nazogastrik aspirasyon, diüretikler, hipovolemi (kontraksiyon).",
  "İdrar klorürü ayırıcı tanıda yol gösterir: < 20 mmol/L klora yanıtlı (kusma, eski diüretik kullanımı), > 20 mmol/L klora dirençli (mineralokortikoid fazlalığı, aktif diüretik, ağır hipokalemi).",
  "Klora yanıtlı alkalozda serum fizyolojik ve KCl.",
  "Kompanzasyon: PCO2 = 0,7 × HCO3 + 21; hipoventilasyon hipoksemi yapabilir.",
  "Ağır alkaloz (pH > 7,55) aritmi, nöbet ve tetani yapabilir."],
 [
  B("tani", "Ayırıcı tanı ve tedavi", 3,
    tb(["İdrar Cl", "Örnek", "Tedavi"],
       ["< 20 mmol/L (klora yanıtlı)", "Kusma, NG aspirasyon, geçmiş diüretik, posthiperkapni", "SF + KCl; NG aspirasyonda PPİ"],
       ["> 20 mmol/L, hipertansif", "Primer hiperaldosteronizm, Cushing, meyankökü, renal arter darlığı", "Nedene yönelik; spironolakton"],
       ["> 20 mmol/L, normotansif", "Aktif diüretik, Bartter, Gitelman, ağır hipokalemi", "Potasyum ve magnezyum, diüretiği gözden geçir"],
       refs=["alkaloz", "berend14"]),
    li("Kalp yetmezliği veya ödemli hastada asetazolamid 250-500 mg (bikarbonatüri).",
       "Ağır ve dirençli alkalozda nadiren seyreltik HCl infüzyonu veya düşük bikarbonatlı diyaliz.",
       "Süt-alkali sendromu: kalsiyum ve alkali alımı, hiperkalsemi, AKI.",
       refs=["alkaloz"])),
  enteresan(
    "Meyankökü (glisirizin) 11-beta-hidroksisteroid dehidrogenazı inhibe ederek kortizolün mineralokortikoid reseptörlere bağlanmasına izin verir; sonuç hipertansiyon, hipokalemi ve metabolik alkalozdur."),
  hatirlatma(
    "İdrar Cl < 20: SF ile düzelir.",
    "KCl ver.",
    "Ödemli hastada asetazolamid."),
  sinav(
    "Kusmada hipokloremik, hipokalemik metabolik alkaloz.",
    "Pilor stenozu (bebek): hipokloremik hipokalemik metabolik alkaloz, fışkırır tarzda kusma.",
    "Kusmada idrar Na yüksek olabilir (bikarbonatüri), bu yüzden idrar Cl daha güvenilirdir."),
  pratik(
    "Uzun süre NG aspirasyonu yapılan cerrahi hastada elektrolitleri günlük izle; PPİ asit kaybını azaltır.",
    "Diüretik kullanan hastada alkaloz varsa diüretik dozunu ve potasyumu gözden geçir."),
  vakalar(
    vaka("Kurgu vaka", "6 haftalık bebek, fışkırır tarzda safrasız kusma; Cl 88, K 3,0, HCO3 34, pH 7,52.",
         "Tanı ve tedavi?",
         "İnfantil hipertrofik pilor stenozu: SF bolus ve %5 dekstrozlu idame + KCl ile elektrolitleri düzelt, ultrason, ardından piloromiyotomi (alkaloz düzelmeden anestezi verilmez).")),
 ],
 [ALKALOZ, ASITBAZ, UTD("Causes of metabolic alkalosis", "metabolic alkalosis causes")])

# ---------------------------------------------------------------- Osmolar açık
konu("osmolar-acik", "Osmolar açık", CH, "EXTRIP metanol ve etilen glikol + LITFL",
 ["Osmolar açık = ölçülen osmolalite - hesaplanan osmolalite; normal < 10 mOsm/kg.",
  "Hesaplanan osmolalite = 2 × Na + glukoz/18 + BUN/2,8 (Türkiye'de üre ölçülür: BUN = üre/2,14) + etanol/3,7.",
  "Yüksek osmolar açık + yüksek anyon açığı: metanol veya etilen glikol düşün.",
  "Zehirlenmenin erken döneminde osmolar açık yüksek, anyon açığı normal; geç dönemde tersine döner. Normal osmolar açık toksik alkolü dışlamaz.",
  "Diğer nedenler: etanol, izopropanol (asidoz yapmaz, keton yapar), mannitol, propilen glikol, DKA, laktik asidoz, böbrek yetmezliği."],
 [
  B("hesap", "Hesaplayıcı", 3,
    formul("osm", "Osmolar açık",
           [gir("olc", "Ölçülen osmolalite", "mOsm/kg", 320, 200, 500, 1), gir("na", "Na", "mmol/L", 140, 100, 180, 1),
            gir("glu", "Glukoz", "mg/dL", 100, 20, 2000, 1), gir("ure", "Üre", "mg/dL", 30, 5, 500, 1), gir("et", "Etanol", "mg/dL", 0, 0, 600, 1)],
           [cik("Hesaplanan osmolalite", "2*na + glu/18 + ure/2.14/2.8 + et/3.7", "mOsm/kg", 0),
            cik("Osmolar açık", "olc - (2*na + glu/18 + ure/2.14/2.8 + et/3.7)", "mOsm/kg", 0)],
           note="Ölçülen osmolalite donma noktası yöntemiyle ölçülmelidir. Açık > 10 şüpheli, > 25 toksik alkol için anlamlı kabul edilir [T]."),
    tb(["Toksik alkol", "Toksik metabolit", "Bulgular"],
       ["Metanol", "Formik asit", "Görme bulanıklığı, 'kar fırtınası' görme, optik disk ödemi, bazal ganglion hasarı"],
       ["Etilen glikol", "Glikolik ve oksalik asit", "Böbrek yetmezliği, idrarda kalsiyum oksalat kristali, hipokalsemi"],
       ["İzopropanol", "Aseton", "Ketozis, asidoz yok, hemorajik gastrit"],
       refs=["extripmet", "extripeg"]),
    li("Tedavi: fomepizol (veya etanol), folat/tiamin-piridoksin, bikarbonat, hemodiyaliz endikasyonları için EXTRIP (ayrıntı: Toksikoloji bölümü).",
       refs=["extripmet", "extripeg"])),
  enteresan(
    "Türkiye'de kaçak veya sahte alkollü içkilere bağlı metanol zehirlenmesi salgınları tekrar tekrar görülmüştür; aynı içki kaynağından birden çok hasta gelmesi önemli bir ipucudur."),
  hatirlatma(
    "Normal < 10.",
    "BUN = üre/2,14.",
    "Erken OA yüksek, geç AA yüksek.",
    "Normal OA dışlamaz."),
  sinav(
    "İzopropanol asidoz olmadan ketozis ve osmolar açık yapar.",
    "Etilen glikolde idrarda zarf şeklinde kalsiyum oksalat kristalleri.",
    "Fomepizol alkol dehidrogenazı inhibe eder."),
  pratik(
    "Ölçülen osmolalite her laboratuvarda acil çalışılmayabilir; kurumundaki saatleri öğren ve toksik alkol şüphesinde fomepizolü bekletme.",
    "Etanol düzeyini mutlaka hesaba kat; aksi halde osmolar açık yanlışlıkla yüksek çıkar."),
  vakalar(
    vaka("Kurgu vaka", "Ölçülen osmolalite 330, Na 138, glukoz 108, üre 32, etanol 0; pH 7,12, AA 28.",
         "Yorum?",
         "Hesaplanan ≈ 276 + 6 + 5,3 = 287; osmolar açık ≈ 43 + AA yüksek: toksik alkol (metanol veya etilen glikol). Fomepizol, bikarbonat, folat/tiamin-piridoksin, acil hemodiyaliz.")),
 ],
 [EX_MET, EX_EG, LITFL, LITFL_AB, UTD("Serum anion gap and osmolal gap in adults", "osmolal gap")])

from yazim import *
from kaynakca import UTD
from kaynakca_ped import *

CH = "pediatri"

# ---------------------------------------------------------------- İnvajinasyon
konu("invajinasyon", "İnvajinasyon", CH, "Derlemeler",
 ["6 ay-3 yaş arasında en sık akut obstrüksiyon nedeni; çoğu ileokolik ve idiyopatik (lenfoid hiperplazi).",
  "Klasik: aralıklı kolik karın ağrısı (bacakları karına çekme), arada sakin dönem, kusma; 'frambuaz jölesi' dışkı geç bulgu.",
  "Bazen yalnız letarji veya uykuya meyil ile gelir; açıklanamayan letarjik bebekte düşün.",
  "Tanı: USG (hedef veya 'donut' işareti), duyarlılık ve özgüllük > %95.",
  "Tedavi: radyolojik (hava veya hidrostatik) lavman redüksiyonu, başarı %80-90; peritonit, perforasyon veya şokta cerrahi."],
 [
  B("yaklasim", "Yaklaşım", 2,
    tb(["Adım", "Ayrıntı"],
       ["Stabilizasyon", "Damar yolu, sıvı bolusu, analjezi, NG (kusma varsa)"],
       ["Tanı", "USG; düz grafi normal olabilir"],
       ["Redüksiyon", "Radyolojide lavman; cerrahi ekip haberdar"],
       ["Kontrendikasyon", "Peritonit, serbest hava, şok"],
       ["Sonrası", "Tekrar riski %10 (çoğu ilk 24-72 saatte)"],
       refs=["invaj"]),
    li("3 aydan küçük veya 5 yaştan büyük çocukta patolojik öncü nokta (Meckel divertikülü, polip, lenfoma, Henoch-Schönlein purpurası) daha olasıdır.",
       refs=["invaj"])),
  enteresan(
    "Hava lavmanıyla redüksiyon tekniği 1920'lerde Çin'de geliştirildi ve batıda ancak 1980'lerde yaygınlaştı; bugün dünyada en çok kullanılan yöntemlerden biri."),
  hatirlatma(
    "Aralıklı ağrı + sakin dönem.",
    "Letarjik bebek.",
    "USG: hedef işareti.",
    "Lavman redüksiyonu."),
  sinav(
    "Klasik üçlü (ağrı, kusma, kanlı dışkı) hastaların yalnız küçük bir kısmında bulunur.",
    "Rotavirüs aşısı sonrası küçük bir risk artışı bildirilmiştir."),
  pratik(
    "Muayene sakin dönemde normal olabilir; ağrı atağını gözlemek için bekle ve tekrar muayene et.",
    "POCUS ile hedef işaretini acilde görmek tanıyı hızlandırır."),
  vakalar(
    vaka("Kurgu vaka", "10 aylık bebek, 15-20 dakikada bir ağlama atakları, arada uykulu, 3 kez kusma; sağ üst kadranda sosis benzeri kitle.",
         "Yaklaşım?",
         "İnvajinasyon: damar yolu ve sıvı, analjezi, USG (hedef işareti), cerrahi ekip bilgilendirilerek radyolojik hava lavmanı redüksiyonu.")),
 ],
 [INVAJ, UTD("Intussusception in children", "intussusception")])

# ---------------------------------------------------------------- Pilor stenozu
konu("pilor-stenozu", "Pilor stenozu", CH, "Derlemeler",
 ["2-8 haftalık bebekte (en sık 3-6 hafta) beslenme sonrası fışkırır tarzda safrasız kusma; bebek aç ve hemen tekrar beslenmek ister.",
  "Metabolik bozukluk: hipokloremik, hipokalemik metabolik alkaloz (geç bulgu, erken tanıda sıklıkla yok).",
  "Tanı USG: pilor kas kalınlığı ≥ 3 mm, uzunluk ≥ 15-17 mm.",
  "Önce sıvı ve elektrolit düzelt (alkaloz anestezi sonrası apneye yol açar), sonra piloromiyotomi.",
  "Safralı kusma pilor stenozu değildir: yenidoğanda malrotasyon ve volvulus dışlanana kadar cerrahi acil."],
 [
  B("sivi", "Sıvı tedavisi", 2,
    tb(["Adım", "Ayrıntı"],
       ["Bolus (dehidratasyon varsa)", "SF 10-20 mL/kg"],
       ["İdame + açık", "%0,9 NaCl + %5 dekstroz, 1,5 kat idame; idrar çıkınca KCl 20 mmol/L"],
       ["Hedef", "Cl ≥ 100 mmol/L, HCO₃ < 28-30 mmol/L, normal K, ardından cerrahi"],
       refs=["pilor"])),
  enteresan(
    "İlk 2 haftada eritromisin (ve azitromisin) kullanımı pilor stenozu riskini belirgin artırır; bu yüzden yenidoğanda boğmaca tedavisi verilirken aileler bilgilendirilir."),
  hatirlatma(
    "Fışkırır, safrasız, aç bebek.",
    "Hipokloremik alkaloz.",
    "USG ≥ 3 mm.",
    "Önce elektrolit, sonra cerrahi."),
  sinav(
    "Zeytin benzeri kitle epigastrik bölgede palpe edilebilir.",
    "İlk doğan erkek bebeklerde daha sık."),
  pratik(
    "Safralı kusan yenidoğanda zaman kaybetmeden cerrahi ve kontrastlı üst GİS grafisi; volvulus saatler içinde barsağı öldürebilir.",
    "Kusma tarzını ebeveynden ayrıntılı dinle; reflüden ayırt etmek kolaydır."),
  vakalar(
    vaka("Kurgu vaka", "4 haftalık erkek bebek, 1 haftadır her beslenmeden sonra fışkırır kusma, kilo alamıyor; kan gazında pH 7,52, Cl 88, K 3,1.",
         "Yaklaşım?",
         "Pilor stenozu: USG, SF bolus, %0,9 NaCl + %5 dekstroz ve KCl ile alkalozu düzelt, sonra çocuk cerrahisi (piloromiyotomi).")),
 ],
 [PILOR, UTD("Infantile hypertrophic pyloric stenosis", "pyloric stenosis")])

# ---------------------------------------------------------------- DKA çocuk
konu("dka-cocuk", "Çocukta DKA", CH, "ISPAD 2022 + PECARN FLUID",
 ["Tanı: kan şekeri > 200 mg/dL (veya bilinen diyabet), pH < 7,3 veya HCO₃ < 18, ketonemi (β-hidroksibutirat ≥ 3 mmol/L).",
  "Sıvı: şokta 20 mL/kg, şok yoksa 10-20 mL/kg izotonik bolus (20-30 dk); kalan açık 24-48 saatte, izotonik veya 0,45-0,9 NaCl.",
  "İnsülin: sıvıdan 1 saat sonra 0,05-0,1 U/kg/saat infüzyon, bolus yok.",
  "Potasyum: idrar çıkışı varsa ve K < 5,5 ise sıvıya 40 mmol/L.",
  "Beyin ödemi en korkulan komplikasyon: baş ağrısı, bradikardi, hipertansiyon, bilinç bozulması; mannitol veya %3 NaCl hemen."],
 [
  B("hesap", "Sıvı hesabı", 3,
    formul("dkac", "Çocuk DKA sıvı ve insülin",
           [gir("kg", "Ağırlık", "kg", 30, 3, 80, 1), gir("dh", "Tahmini dehidratasyon", "%", 7, 3, 10, 1)],
           [cik("Bolus 10 mL/kg", "10*kg", "mL", 0),
            cik("İdame (4-2-1)", "kg <= 10 ? 4*kg : (kg <= 20 ? 40 + 2*(kg-10) : 60 + (kg-20))", "mL/saat", 0),
            cik("Açık 48 saate yayılırsa", "kg*dh*10/48", "mL/saat", 0),
            cik("Toplam hız (idame + açık)", "(kg <= 10 ? 4*kg : (kg <= 20 ? 40 + 2*(kg-10) : 60 + (kg-20))) + kg*dh*10/48", "mL/saat", 0),
            cik("İnsülin 0,05-0,1 U/kg/saat", "0.1*kg", "U/saat (üst)", 1)],
           note="Ortalama DKA'da dehidratasyon %5-10 kabul edilir; hafif DKA %5, orta %7, ağır %10. Kan şekeri 250-300 mg/dL altına inince sıvıya %5-10 dekstroz ekle; insülini kesme."),
    tb(["Beyin ödemi tedavisi", "Doz"],
       ["Mannitol", "0,5-1 g/kg IV, 10-15 dk"],
       ["veya %3 NaCl", "2,5-5 mL/kg IV, 10-15 dk"],
       ["Ek", "Başı 30° kaldır, sıvı hızını azalt, yoğun bakım; görüntüleme tedaviyi geciktirmemeli"],
       refs=["ispad22"]),
    li("Bikarbonat önerilmez (beyin ödemi riski); yalnız ağır asidozda hayatı tehdit eden hiperkalemi gibi istisnalarda.",
       "PECARN FLUID çalışması: sıvı hızı ve NaCl konsantrasyonu nörolojik sonucu etkilemedi; şok düzeltilirken sıvıdan korkulmamalı.",
       refs=["ispad22", "pecarnfluid"])),
  enteresan(
    "Beyin ödeminin uzun süre hızlı sıvıya bağlandığı düşünüldü; PECARN FLUID çalışması 1255 DKA atağında bunun böyle olmadığını, beyin ödeminin daha çok DKA'nın kendisiyle ilişkili olduğunu gösterdi."),
  hatirlatma(
    "Bolus 10-20 mL/kg.",
    "İnsülin 0,05-0,1 U/kg/saat, bolus yok.",
    "K 40 mmol/L.",
    "Beyin ödemi: mannitol veya %3 NaCl."),
  sinav(
    "Beyin ödemi en sık tedavinin 4-12. saatinde görülür.",
    "Yeni tanı, < 5 yaş, ağır asidoz, düşük pCO₂ ve yüksek BUN beyin ödemi riskini artırır."),
  pratik(
    "Saatlik nörolojik muayene ve kan şekeri; 2-4 saatte bir elektrolit ve kan gazı.",
    "Kusma ve karın ağrısıyla gelen çocukta 'gastroenterit' demeden önce kan şekerine bak."),
  vakalar(
    vaka("Kurgu vaka", "9 yaşında, 30 kg, yeni tanı; KŞ 520, pH 7,08, HCO₃ 6, K 5,0; şok yok.",
         "İlk saatler?",
         "Ağır DKA (%10 dehidratasyon kabul): SF 10 mL/kg (300 mL) 30 dk, sonra idame + açık 48 saate (≈ 70 + 63 = 133 mL/saat); 1. saatten sonra insülin 0,05-0,1 U/kg/saat; K 40 mmol/L; saatlik nörolojik izlem.")),
 ],
 [ISPAD, FLUID, UTD("Diabetic ketoacidosis in children: Treatment and complications", "pediatric diabetic ketoacidosis")])

# ---------------------------------------------------------------- Çocuk istismarı
konu("cocuk-istismari", "Çocuk istismarı", CH, "NICE CG89 + TEN-4-FACESp",
 ["İstismar ipuçları: öyküyle uyumsuz veya gelişim düzeyine uymayan yaralanma, değişen öykü, gecikmiş başvuru, tekrarlayan başvurular.",
  "TEN-4-FACESp ekimoz kuralı: 4 yaş altında gövde, kulak, boyun; frenulum, çene açısı, yanak, göz kapağı, subkonjonktiva; < 4 ayda herhangi bir ekimoz; desenli yara.",
  "'Nöbetçi yaralanma' (sentinel): yürümeyen bebekte küçük ekimoz veya ağız içi yaralanma ileride ağır istismarın habercisi olabilir.",
  "2 yaş altında şüphede iskelet taraması; istismarla uyumlu kafa travmasında kranial görüntüleme ve göz dibi muayenesi.",
  "Türkiye'de şüphe bildirimi yasal zorunluluktur: hastane sosyal hizmeti, polis/savcılık; Çocuk İzlem Merkezi (ÇİM)."],
 [
  B("bulgu", "Şüphe uyandıran bulgular", 3,
    tb(["Bulgu", "Not"],
       ["Posterior kot kırıkları", "Yüksek özgüllük (sıkma)"],
       ["Metafiz köşe (kova sapı) kırıkları", "Yüksek özgüllük (sarsma, çekme)"],
       ["Farklı evrede kırıklar", "Tekrarlayan travma"],
       ["Subdural hematom + retina kanamaları", "İstismarla uyumlu kafa travması (sarsılmış bebek)"],
       ["Sigara veya ütü yanığı, eldiven-çorap tarzı daldırma yanığı", "Kasıtlı yanık"],
       ["Isırık izi (kanin arası > 3 cm)", "Erişkin ısırığı"],
       refs=["nicecg89", "ten4"]),
    li("Ayırıcı tanı: kanama bozukluğu (koagülasyon tetkikleri), osteogenezis imperfekta, Moğol lekesi, kültürel uygulamalar.",
       "Kardeşleri de değerlendirmeye al.",
       "Bulguları fotoğraf ve çizimle, ebeveynin ifadesini tırnak içinde, yorumsuz kaydet.",
       refs=["nicecg89"])),
  enteresan(
    "Sarsılmış bebek sendromu tanımı 1970'lerde yapıldı; sarsılan bebeğin kafası gövdesine göre büyük ve boyun kasları zayıf olduğu için dışarıdan hiçbir yara izi olmadan ölümcül beyin hasarı gelişebilir."),
  hatirlatma(
    "Öykü ile bulgu uyumsuz.",
    "TEN-4-FACESp.",
    "< 2 yaş: iskelet taraması.",
    "Bildirim zorunlu."),
  sinav(
    "Yürümeyen bebekte ekimoz istismar açısından anlamlıdır ('dolaşmayan bebek morarmaz').",
    "Retina kanamaları ve subdural hematom birlikteliği istismarla uyumlu kafa travmasını düşündürür."),
  pratik(
    "Aileyi suçlayıcı olmadan, çocuğun güvenliğini öncelikli tutarak konuş; bildirim yükümlülüğünü açıkça belirt.",
    "Taburcu kararını sosyal hizmet değerlendirmesinden önce verme."),
  vakalar(
    vaka("Kurgu vaka", "3 aylık bebek, 'kanepeden düştü' öyküsü; kulak arkasında ve gövdede ekimozlar, huzursuz.",
         "Yaklaşım?",
         "TEN-4-FACESp pozitif (< 4 ay, kulak, gövde): kafa BT, iskelet taraması, göz dibi, koagülasyon tetkikleri; sosyal hizmet ve adli bildirim; bebeği güvenli ortamda (yatış) tut.")),
 ],
 [NICE_ISTISMAR, TEN4, UTD("Physical child abuse: Recognition", "child abuse recognition")])

# ---------------------------------------------------------------- Kawasaki ve MIS-C
konu("kawasaki-ve-mis-c", "Kawasaki ve MIS-C", CH, "AHA 2017 + ACR 2022",
 ["Kawasaki: ≥ 5 gün ateş + 5 bulgudan ≥ 4'ü: iki taraflı non-eksüdatif konjonktivit, ağız değişiklikleri (çilek dil, çatlak dudak), döküntü, el-ayak değişiklikleri (ödem, eritem, sonra soyulma), tek taraflı servikal LAP ≥ 1,5 cm.",
  "İnkomplet Kawasaki (özellikle < 6 ay) sık; ateş + 2-3 bulgu + laboratuvar (CRP, ESR yüksek) veya EKO bulgusu.",
  "Tedavi: IVIG 2 g/kg (10-12 saatte) + aspirin; 10. günden önce başlanırsa koroner anevrizma riski belirgin azalır.",
  "MIS-C: SARS-CoV-2 sonrası 2-6 hafta; ateş, yüksek inflamasyon, ≥ 2 organ tutulumu (özellikle kalp, GİS), şok sık.",
  "MIS-C tedavisi: IVIG + steroid (metilprednizolon 1-2 mg/kg/gün), düşük doz aspirin; şokta yoğun bakım."],
 [
  B("ayrim", "Kawasaki ve MIS-C", 3,
    tb(["Özellik", "Kawasaki", "MIS-C"],
       ["Yaş", "Çoğu < 5 yaş", "Okul çağı ve ergen"],
       ["GİS belirtileri", "Az", "Belirgin (karın ağrısı, ishal)"],
       ["Şok, miyokard disfonksiyonu", "Nadir", "Sık"],
       ["Laboratuvar", "Trombositoz (2. haftada)", "Lenfopeni, trombositopeni, yüksek troponin ve BNP"],
       ["Koroner tutulum", "Anevrizma", "Genellikle geçici genişleme"],
       refs=["ahakawa17", "acrmisc"]),
    li("Aspirin: orta (30-50 mg/kg/gün) veya yüksek doz (80-100 mg/kg/gün) ateş düşene kadar, sonra 3-5 mg/kg/gün (EKO normalleşene kadar) [T].",
       "IVIG'e direnç (36 saat sonra ateş): ikinci IVIG, steroid veya infliksimab.",
       refs=["ahakawa17"])),
  enteresan(
    "Kawasaki hastalığını 1967'de Japon pediatrist Tomisaku Kawasaki 50 çocukla tanımladı; bugün gelişmiş ülkelerde çocuklarda edinsel kalp hastalığının en sık nedenidir ve nedeni hâlâ kesin bilinmiyor."),
  hatirlatma(
    "≥ 5 gün ateş + 4/5.",
    "IVIG 2 g/kg + aspirin.",
    "10 gün içinde tedavi.",
    "MIS-C: şok ve GİS."),
  sinav(
    "Kawasaki'de en ciddi komplikasyon koroner arter anevrizmasıdır.",
    "BCG skarında kızarıklık Kawasaki için ipucu olabilir.",
    "Aspirin + influenza/varisella: Reye sendromu riski."),
  pratik(
    "5 günden uzun açıklanamayan ateşli çocukta Kawasaki bulgularını tek tek sor; bulgular farklı günlerde gelip geçmiş olabilir.",
    "Bebekte uzamış ateş ve yüksek CRP'de inkomplet Kawasaki için EKO iste."),
  vakalar(
    vaka("Kurgu vaka", "3 yaşında, 6 gündür ateş; iki taraflı konjonktival kızarıklık, çatlak dudaklar, gövdede döküntü, ellerde ödem; CRP 12 mg/dL.",
         "Tanı ve tedavi?",
         "Komplet Kawasaki: IVIG 2 g/kg 10-12 saatte + aspirin; EKO, çocuk kardiyolojisi.")),
 ],
 [AHA_KAWA, ACR_MISC, UTD("Kawasaki disease: Initial treatment and prognosis", "Kawasaki disease")])

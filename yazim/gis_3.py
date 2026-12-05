from yazim import *
from kaynakca import UTD
from kaynakca_gis import *
from kaynakca_toks import APAP23

CH = "gastrointestinal"

# ---------------------------------------------------------------- Herni
konu("insuler-herni", "İnkarsere ve strangüle herni", CH, "WSES 2017 komplike karın duvarı hernisi kılavuzu",
 ["İnkarsere herni: içerik geri itilemiyor; strangüle herni: içeriğin kanlanması bozulmuş (cerrahi acil).",
  "Strangülasyon işaretleri: sürekli ağrı, hassasiyet, ciltte kızarıklık veya renk değişikliği, ateş, taşikardi, obstrüksiyon, laktat yüksekliği.",
  "Strangülasyon işareti yoksa analjezi ve sedasyon altında redüksiyon denenebilir.",
  "Strangüle herniyi zorla redükte etme: nekrotik bağırsak karın içine itilir.",
  "Femoral herni (özellikle yaşlı kadın) inkarserasyona en yatkın tiptir; düşük eşikle cerrahi."],
 [
  B("yonetim", "Yönetim", 3,
    akis("Redükte edilemeyen herni",
         bas("Ağrılı, geri itilemeyen herni"),
         karar("Strangülasyon işareti (cilt değişikliği, peritonit, sistemik bulgu, laktat, BT bulgusu)?", "Redüksiyon deneme; antibiyotik, sıvı, acil cerrahi", "Analjezi ± prosedürel sedasyon, Trendelenburg, soğuk uygulama"),
         adim("Nazik ve sürekli basınçla herni boynundan redüksiyon"),
         karar("Redüksiyon başarılı mı?", "Gözlem (peritonit bulgusu için 6-12 saat [T]); elektif onarım", "Acil cerrahi"),
         son("Taburculukta geri dönme belirtilerini anlat"),
         refs=["wseshernia17"]),
    li("BT: obstrüksiyon, bağırsak duvarı ve içerik değerlendirmesi; tanı belirsizse ve hasta stabilse.",
       "Redüksiyon sonrası karın ağrısı artarsa veya peritonit gelişirse 'kitle halinde redüksiyon' (mass reduction) veya perforasyon düşün.",
       refs=["wseshernia17"])),
  enteresan(
    "Richter hernisinde bağırsak duvarının yalnız bir kısmı sıkışır; obstrüksiyon yapmadan strangülasyon ve perforasyon gelişebilir, bu yüzden sinsi seyreder."),
  hatirlatma(
    "Strangülasyon = redüksiyon yok, acil cerrahi.",
    "Femoral herni yüksek risk.",
    "Redüksiyondan sonra gözlem."),
  sinav(
    "Femoral herni inguinal ligamentin altında, pubik tüberkülün lateralinde.",
    "Direkt inguinal herni Hesselbach üçgeninden, indirekt herni internal halkadan çıkar.",
    "Spigelian, obturator hernileri tanısı zor hernilerdir (obturator: yaşlı zayıf kadın, Howship-Romberg bulgusu)."),
  pratik(
    "İnce bağırsak obstrüksiyonuyla gelen her hastada kasık ve femoral bölgeyi açıkta muayene et.",
    "Redüksiyonu acele etmeden, sedasyon altında ve kasları gevşemiş halde dene."),
  vakalar(
    vaka("Kurgu vaka", "80 yaşında kadın, sağ kasıkta 1 gündür ağrılı, kızarık şişlik, kusma. Laktat 3,2.",
         "Yaklaşım?",
         "Strangüle femoral herni şüphesi: redüksiyon deneme; sıvı, analjezi, antibiyotik, acil cerrahi.")),
 ],
 [WSES_HER, UTD("Overview of treatment for inguinal and femoral hernia in adults", "incarcerated inguinal femoral hernia")])

# ---------------------------------------------------------------- Akut karaciğer yetmezliği
konu("akut-karaciger-yetmezligi", "Akut karaciğer yetmezliği", CH, "EASL 2017 akut karaciğer yetmezliği kılavuzu",
 ["Tanım: önceden karaciğer hastalığı olmayan kişide 26 hafta içinde gelişen koagülopati (INR ≥ 1,5) ve ensefalopati.",
  "En sık neden: parasetamol (Batı); Türkiye'de viral hepatit, ilaç ve toksinler (mantar dahil) önemli.",
  "Tüm akut karaciğer yetmezliğinde N-asetilsistein: parasetamolde zorunlu, diğer nedenlerde erken ensefalopati evresinde transplantsız sağkalımı artırabilir.",
  "Erken transplant merkeziyle iletişim (King's College ölçütleri).",
  "Hipoglisemi, enfeksiyon ve beyin ödemi (amonyak > 150-200 µmol/L) başlıca tehlikelerdir."],
 [
  B("yonetim", "Değerlendirme ve tedavi", 4,
    li("Laboratuvar: INR, bilirubin, transaminazlar, glukoz, laktat, amonyak, fosfat, kreatinin, kan gazı, parasetamol düzeyi, viral seroloji, toksikoloji, gebelik testi.",
       "Glukoz izlemi (saatlik) ve dekstroz infüzyonu.",
       "N-asetilsistein (parasetamol protokolü).",
       "Mantar (Amanita) zehirlenmesi şüphesinde: aktif kömür, NAC, silibinin [T], penisilin G (kanıt zayıf), transplant merkezi.",
       "Koagülopatiyi kanama veya girişim olmadan rutin düzeltme (INR prognostik bir belirteçtir).",
       "Ensefalopati derece 3-4: entübasyon, baş 30 derece, normonatremi (hipertonik salinle Na 145-150), amonyak düşürme için sürekli diyaliz.",
       "Sedatiflerden kaçın; nöbetleri tedavi et.",
       refs=["easlalf17"]),
    tb(["King's College ölçütleri (transplant gerekliliği)", ""],
       ["Parasetamol", "Arteriyel pH < 7,3 (sıvıdan sonra) veya INR > 6,5 + kreatinin > 3,4 mg/dL + derece 3-4 ensefalopati (aynı 24 saatte); laktat > 3,5 (4. saat) veya > 3,0 (12. saat) ek ölçüt"],
       ["Parasetamol dışı", "INR > 6,5 veya şunlardan 3'ü: yaş < 10 veya > 40, elverişsiz etiyoloji, sarılıktan ensefalopatiye > 7 gün, INR > 3,5, bilirubin > 17,5 mg/dL"],
       refs=["easlalf17"])),
  enteresan(
    "Amanita phalloides zehirlenmesinde ilk 6-12 saat belirtisizdir; ardından şiddetli ishal ve kusma gelir, bir 'yalancı düzelme' döneminden sonra 2-4. günde karaciğer yetmezliği gelişir."),
  hatirlatma(
    "INR ≥ 1,5 + ensefalopati.",
    "NAC herkese.",
    "Glukozu izle.",
    "Transplant merkezini erken ara."),
  sinav(
    "Akut karaciğer yetmezliğinde ölüm nedenleri: beyin ödemi ve sepsis.",
    "Wilson hastalığına bağlı fulminan yetmezlik: Coombs negatif hemolitik anemi, düşük ALP, yüksek bilirubin.",
    "Gebelikte akut yağlı karaciğer ve HELLP: acil doğum."),
  pratik(
    "Mantar yiyen ve 6 saatten sonra ishal başlayan hastayı 'gastroenterit' diye taburcu etme; karaciğer testlerini 24-48 saat izle.",
    "Parasetamol düzeyi tedavi aralığında olsa da tekrarlayan aşırı dozda NAC başla."),
  vakalar(
    vaka("Kurgu vaka", "30 yaşında, 3 gün önce parasetamol aşırı dozu; konfüzyon, INR 5,2, pH 7,25, kreatinin 2,8.",
         "Yaklaşım?",
         "Parasetamole bağlı akut karaciğer yetmezliği: NAC, glukoz, yoğun bakım; pH < 7,3 King's ölçütünü karşılıyor, transplant merkezine hemen sevk.")),
 ],
 [EASL_ALF, APAP23, UTD("Acute liver failure in adults: Management and prognosis", "acute liver failure management")])

# ---------------------------------------------------------------- Siroz komplikasyonları
konu("sirozun-komplikasyonlari-sbp-ensefalopati-varis", "Sirozun komplikasyonları (SBP, ensefalopati, varis)", CH, "EASL 2018 dekompanse siroz + Baveno VII",
 ["Asitli sirozlu hasta her yatışta tanısal parasentez: asit nötrofil ≥ 250/mm³ = spontan bakteriyel peritonit (SBP).",
  "SBP: seftriakson veya sefotaksim (nozokomiyalde daha geniş) + albümin (1. gün 1,5 g/kg, 3. gün 1 g/kg).",
  "Hepatik ensefalopati: tetikleyiciyi bul (enfeksiyon, GİS kanaması, ilaç, elektrolit, kabızlık) + laktuloz; rifaksimin ek.",
  "Varis kanaması: vazoaktif ilaç + antibiyotik + 12 saat içinde endoskopik band ligasyonu.",
  "Parasentez öncesi rutin TDP veya trombosit gerekmez."],
 [
  B("sbp", "Asit ve SBP", 3,
    li("Tanısal parasentez: hücre sayımı, albümin (serum-asit albümin farkı ≥ 1,1 g/dL portal hipertansiyon), protein, kültür (kan kültür şişelerine).",
       "SBP: nötrofil ≥ 250/mm³; ateş veya karın ağrısı olmayabilir (ensefalopati, AKI tek bulgu olabilir).",
       "Antibiyotik: toplum kökenli seftriakson 1-2 g/gün; nozokomiyalde piperasilin-tazobaktam veya karbapenem.",
       "Albümin: tanıda 1,5 g/kg, 3. günde 1 g/kg (hepatorenal sendromu önler).",
       "Büyük hacimli parasentez (> 5 L): çekilen her litre için 6-8 g albümin.",
       refs=["easldc18"]),
    formul("alb", "Albümin dozları",
           [gir("kg", "Ağırlık", "kg", 70, 30, 200, 1), gir("lt", "Çekilen asit", "L", 6, 0, 20, 0.5)],
           [cik("SBP 1. gün (1,5 g/kg)", "1.5*kg", "g", 0), cik("SBP 3. gün (1 g/kg)", "kg", "g", 0),
            cik("Parasentez sonrası (8 g/L, > 5 L ise)", "lt > 5 ? 8*lt : 0", "g", 0)],
           note="%20 albümin 100 mL = 20 g.")),
  B("he", "Hepatik ensefalopati", 2,
    tb(["West Haven", "Bulgu"],
       ["1", "Dikkat azalması, uyku düzeni bozukluğu, öfori veya anksiyete"],
       ["2", "Letarji, oryantasyon bozukluğu, asteriksis"],
       ["3", "Somnolans ama uyandırılabilir, belirgin konfüzyon"],
       ["4", "Koma"],
       refs=["aasldhe14"]),
    li("Laktuloz 25 mL 1-2 saatte bir, günde 2-3 yumuşak dışkıya kadar; sonra titre. Ağızdan alamayanda lavman.",
       "Rifaksimin 550 mg 2x1 (tekrarlayan HE'de ek).",
       "Amonyak düzeyi tanı için şart değil; normal amonyak HE'yi büyük ölçüde dışlar.",
       "Derece 3-4'te havayolu koruması; benzodiazepinden kaçın.",
       refs=["aasldhe14"])),
  B("varis", "Varis kanaması (özet)", 1,
    li("Hedef Hb 7-8 g/dL; fazla transfüzyon portal basıncı artırır.",
       "Oktreotid 50 µg + 50 µg/saat veya terlipressin 2 mg 4 saatte bir; seftriakson 1 g/gün; 12 saat içinde band ligasyonu.",
       "Child C (10-13 puan) veya Child B + aktif kanama: 72 saat içinde erken (preemptif) TIPS.",
       refs=["baveno7"])),
  enteresan(
    "SBP'de albümin eklenmesi böbrek yetmezliğini yaklaşık %30'dan %10'a, mortaliteyi de yaklaşık yarıya indirdi (Sort ve ark. 1999)."),
  hatirlatma(
    "Asitli her yatışta parasentez.",
    "PMN ≥ 250 = SBP.",
    "SBP: seftriakson + albümin.",
    "HE: tetikleyiciyi bul + laktuloz.",
    "Varis: vazoaktif + antibiyotik + band."),
  sinav(
    "SAAG ≥ 1,1 g/dL portal hipertansiyon; < 1,1 peritoneal karsinomatoz, TB, pankreatit.",
    "En sık SBP etkeni E. coli.",
    "Hepatorenal sendrom tedavisi: terlipressin + albümin."),
  pratik(
    "Sirozlu hastada açıklanamayan kötüleşmede (konfüzyon, AKI, hipotansiyon) önce parasentez yap.",
    "Parasentezi INR yüksek diye erteleme; kanama komplikasyonu çok nadirdir."),
  vakalar(
    vaka("Kurgu vaka", "Alkolik sirozlu, 70 kg, asitli hasta; 2 gündür konfüzyon, ateş yok. Asit PMN 480/mm³, kreatinin 1,6.",
         "Tedavi?",
         "SBP + hepatik ensefalopati: seftriakson 2 g/gün, albümin 105 g (1. gün) ve 70 g (3. gün), laktuloz; diğer tetikleyicileri (GİS kanaması, elektrolit) ara.")),
 ],
 [EASL_DC, AASLD_HE, BAVENO, UTD("Spontaneous bacterial peritonitis in adults: Treatment and prophylaxis", "spontaneous bacterial peritonitis treatment")])

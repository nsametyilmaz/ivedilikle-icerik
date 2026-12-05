from yazim import *
from kaynakca import UTD
from kaynakca_enf import *

CH = "enfeksiyon"

# ---------------------------------------------------------------- Selülit ve apse
konu("selulit-ve-apse", "Selülit ve apse", CH, "IDSA 2014 + WSES 2022 deri ve yumuşak doku enfeksiyonu",
 ["Pürülan olmayan selülit (çoğunlukla streptokok): sefaleksin veya sefazolin; tedavi süresi 5 gün (yanıt yoksa uzat).",
  "Apse: insizyon ve drenaj esastır; küçük-orta apsede TMP-SMX veya klindamisin eklemek iyileşmeyi artırır.",
  "MRSA riski (önceki MRSA, IV ilaç kullanımı, pürülan lezyon): TMP-SMX, doksisiklin, klindamisin; ağırda vankomisin.",
  "Ultrason selülit ile apseyi ayırmada muayeneden daha iyidir.",
  "Muayeneyle orantısız ağrı, hızlı yayılım, büller, krepitasyon, sistemik toksisite: nekrotizan enfeksiyon."],
 [
  B("tedavi", "Tedavi", 4,
    tb(["Durum", "Tedavi (erişkin)"],
       ["Pürülan olmayan selülit, hafif", "Sefaleksin 500 mg 4x1 veya amoksisilin-klavulanat; 5 gün"],
       ["Pürülan olmayan selülit, sistemik bulgu", "Sefazolin 1-2 g IV 8 saatte bir; MRSA riski varsa vankomisin eklenir"],
       ["Apse, basit", "İnsizyon ve drenaj ± TMP-SMX 160/800 mg 2x1 (veya klindamisin 300 mg 3x1), 5-7 gün"],
       ["Apse + sistemik bulgu, immünsüpresyon, büyük veya çoklu lezyon", "Drenaj + antibiyotik (MRSA kapsayan)"],
       ["Ağır, sepsis", "Vankomisin + piperasilin-tazobaktam; nekrotizan şüphede cerrahi"],
       ["Hayvan ısırığı ile ilişkili", "Amoksisilin-klavulanat (Pasteurella)"],
       ["Tatlı su veya tuzlu su teması", "Aeromonas (doksisiklin + siprofloksasin), Vibrio vulnificus (doksisiklin + seftriakson)"],
       refs=["idsassti14", "wsesssti22"]),
    li("Selülitin sınırlarını kalemle işaretle; ilk 24-48 saatte hafif ilerleme beklenebilir.",
       "Ekstremiteyi elevasyona al; tinea pedis, ödem ve venöz yetmezliği tedavi et (tekrarı azaltır).",
       "İki taraflı 'selülit' çoğunlukla staz dermatiti veya lipodermatoskleroz olur; ateş yoksa antibiyotikten önce düşün.",
       refs=["idsassti14"])),
  enteresan(
    "İki taraflı bacak kızarıklığı nadiren selülittir; çalışmalarda selülit tanısıyla yatırılan hastaların yaklaşık üçte birinin aslında 'yalancı selülit' (staz dermatiti, kontakt dermatit, gut) olduğu bulundu."),
  hatirlatma(
    "Pürülan değil: streptokok, sefaleksin.",
    "Apse: drenaj + TMP-SMX.",
    "5 gün çoğu zaman yeterli.",
    "Ultrasonla apse ara."),
  sinav(
    "Erizipel: üst dermis ve lenfatik, keskin sınırlı, yükseltili; çoğunlukla A grubu streptokok.",
    "Orbital selülit ile preseptal selülit ayrımı: göz hareketlerinde ağrı veya kısıtlılık, proptozis = orbital (BT, IV antibiyotik)."),
  pratik(
    "Drenaj sonrası kaviteyi tamponla doldurmak rutin olarak gerekmez; ılık kompres ve 48 saatte kontrol yeterli.",
    "Diyabetik hastada ayak selülitinde kemik tutulumunu (probe-to-bone) ara."),
  vakalar(
    vaka("Kurgu vaka", "30 yaşında, uylukta 4 cm, fluktuan, kızarık şişlik; ateş yok. Ultrasonda sıvı koleksiyonu.",
         "Tedavi?",
         "İnsizyon ve drenaj, TMP-SMX 160/800 mg 2x1 5-7 gün, ılık kompres, 48 saat sonra kontrol.")),
 ],
 [IDSA_SSTI, WSES_SSTI, UTD("Acute cellulitis and erysipelas in adults: Treatment", "cellulitis treatment adults")])

# ---------------------------------------------------------------- Septik artrit
konu("septik-artrit", "Septik artrit", CH, "Derlemeler + Kocher kriterleri",
 ["Akut sıcak, şiş, ağrılı eklem septik artrit dışlanana kadar ortopedik acildir.",
  "Antibiyotikten önce artrosentez: hücre sayımı, Gram boyama, kültür, kristal.",
  "Sinovyal lökosit > 50.000/mm³ septik artriti destekler; daha düşük değer dışlamaz. Kristal varlığı enfeksiyonu dışlamaz.",
  "Ampirik: vankomisin + seftriakson (gonokok ve gram negatif kapsar); cerrahi veya artroskopik drenaj.",
  "Çocukta kalça ağrısı: Kocher kriterleri septik artriti geçici sinovitten ayırmaya yardımcı."],
 [
  B("tani", "Tanı", 3,
    tb(["Sinovyal lökosit (/mm³)", "Yorum"],
       ["< 2000", "Non-inflamatuvar"],
       ["2000-50.000", "İnflamatuvar (kristal, romatoid); septik dışlanmaz"],
       ["> 50.000", "Septik artrit olasılığı yüksek (LR yaklaşık 4-7)"],
       ["> 100.000", "Septik artrit olasılığı çok yüksek"],
       refs=["septikart"]),
    skor("kocher", "Kocher kriterleri (çocuk, kalça)",
         [("Yük verememe", 1), ("Ateş > 38,5 °C", 1), ("Sedimentasyon > 40 mm/saat", 1), ("Lökosit > 12.000/mm³", 1)],
         [(0, 0, "Septik artrit olasılığı < %1", "low", None), (1, 1, "Yaklaşık %3", "low", None),
          (2, 2, "Yaklaşık %40", "mid", "Ultrason ve aspirasyon düşün"), (3, 4, "%93-99", "high", "Aspirasyon ve ortopedi")],
         note="CRP > 2 mg/dL eklenmesi (Caird) ayırt ediciliği artırır. Validasyon çalışmalarında oranlar daha düşük bulundu.")),
  B("tedavi", "Tedavi", 2,
    li("Kan kültürü + artrosentez sonrası hemen ampirik antibiyotik: vankomisin 15-20 mg/kg + seftriakson 2 g/gün.",
       "Genç cinsel aktif hastada gonokok (göçmen poliartralji, tenosinovit, püstüler döküntü): seftriakson 1 g/gün.",
       "Eklem drenajı: tekrarlanan iğne aspirasyonu, artroskopi veya açık drenaj (ortopedi).",
       "Protez eklem: ortopediye danışmadan antibiyotik başlama (stabil hastada), kültür önemli.",
       refs=["septikart"])),
  enteresan(
    "Septik artritte kristal saptanması enfeksiyonu dışlamaz; gut ve enfeksiyon birlikte görülebilir, bu yüzden kültür her zaman gönderilir."),
  hatirlatma(
    "Antibiyotikten önce artrosentez.",
    "> 50.000 septik düşündürür.",
    "Vankomisin + seftriakson.",
    "Drenaj şart."),
  sinav(
    "En sık etken S. aureus; genç cinsel aktif erişkinde N. gonorrhoeae.",
    "Orak hücrede Salmonella osteomiyeliti ve septik artriti.",
    "Çocukta septik kalça acil cerrahi drenaj gerektirir (avasküler nekroz riski)."),
  pratik(
    "Selülit üzerinden eklem ponksiyonu yapma; farklı giriş yeri seç.",
    "Ponksiyon sıvısını kan kültür şişesine de inokule et; üreme oranı artar."),
  vakalar(
    vaka("Kurgu vaka", "65 yaşında, diyabetik, sağ dizde 2 gündür şişlik, ateş 38,4. Artrosentezde lökosit 85.000, Gram boyamada gram pozitif kok.",
         "Tedavi?",
         "Septik artrit: kan kültürü, vankomisin + seftriakson, ortopedi ile acil drenaj (artroskopik veya tekrarlanan aspirasyon).")),
 ],
 [SEPTIK, KOCHER, UTD("Septic arthritis in adults", "septic arthritis adults")])

# ---------------------------------------------------------------- Osteomiyelit
konu("osteomiyelit", "Osteomiyelit", CH, "IWGDF/IDSA 2023 + IDSA 2015 vertebral osteomiyelit",
 ["Diyabetik ayak: kemiğe ulaşan yara (probe-to-bone pozitif), sedimentasyon > 70 mm/saat, kemik görünen ülser osteomiyelit düşündürür.",
  "Vertebral osteomiyelit: yeni veya artan sırt ağrısı + ateş veya bakteriyemi, IV ilaç kullanımı, yakın girişim; MR tanı koydurur.",
  "Stabil hastada antibiyotikten önce kemik biyopsisi veya kan kültürü ile etkeni belirle.",
  "Sepsis, nörolojik defisit veya epidural apsede beklemeden ampirik antibiyotik (vankomisin + seftriakson veya sefepim) ve cerrahi.",
  "Direkt grafi erken dönemde normal olabilir (2 hafta)."],
 [
  B("tablo", "Tipler ve yaklaşım", 3,
    tb(["Tip", "İpucu", "Yaklaşım"],
       ["Diyabetik ayak", "Derin ülser, probe-to-bone, yüksek sedimentasyon", "Grafi, MR; kemik kültürü; ampirik antibiyotik enfeksiyon şiddetine göre; damar değerlendirmesi"],
       ["Vertebral", "Sırt ağrısı + ateş, IV madde kullanımı, bakteriyemi", "MR, kan kültürü, BT eşliğinde biyopsi; nörolojik bulguda acil cerrahi"],
       ["Hematojen (çocuk)", "Metafizde ağrı, topallama, ateş", "MR, kan kültürü; sefazolin veya MRSA riskinde klindamisin/vankomisin"],
       ["Travma sonrası, protez", "Açık kırık, implant", "Ortopedi; kültür"],
       refs=["iwgdf23", "idsavo15"]),
    li("Diyabetik ayakta orta-ağır enfeksiyon ampirik: amoksisilin-klavulanat veya ampisilin-sulbaktam; ağırda piperasilin-tazobaktam ± vankomisin.",
       "Tedavi süresi genellikle 6 hafta; cerrahi rezeksiyonla kısalabilir.",
       refs=["iwgdf23", "idsavo15"])),
  enteresan(
    "Probe-to-bone testi (steril metal sondayla kemiğe dokunma) diyabetik ayak yarasında osteomiyelit için basit ve oldukça değerli bir yatak başı testidir."),
  hatirlatma(
    "Probe-to-bone + sedimentasyon.",
    "MR en iyi görüntüleme.",
    "Stabilse önce kültür.",
    "Nörolojik defisit = acil."),
  sinav(
    "Vertebral osteomiyelitte en sık etken S. aureus.",
    "IV ilaç kullanıcılarında Pseudomonas da etken olabilir.",
    "Brucella spondiliti Türkiye'de önemli bir vertebral enfeksiyon nedenidir."),
  pratik(
    "IV madde kullanan ve sırt ağrısı olan hastayı nörolojik muayenesiz taburcu etme; epidural apseyi düşün.",
    "Diyabetik ayak yarasını ayakkabı ve çorap çıkarılmış halde muayene et ve fotoğrafla kaydet."),
  vakalar(
    vaka("Kurgu vaka", "IV eroin kullanan 32 yaşında, 2 haftadır bel ağrısı, ateş 38,7, bacaklarda yeni güçsüzlük.",
         "Yaklaşım?",
         "Vertebral osteomiyelit + epidural apse şüphesi: kan kültürleri, vankomisin + sefepim hemen (nörolojik defisit), acil MR (gadolinyumlu), beyin cerrahisi.")),
 ],
 [IWGDF, IDSA_VO, UTD("Vertebral osteomyelitis and discitis in adults", "vertebral osteomyelitis")])

# ---------------------------------------------------------------- HIV acilleri
konu("hiv-ile-ilgili-aciller", "HIV ile ilgili aciller", CH, "NIH/CDC/IDSA fırsatçı enfeksiyon kılavuzu",
 ["CD4 sayısı riski belirler: < 200 PCP, < 100 toksoplazma ve kriptokok, < 50 CMV ve MAC.",
  "PCP: subakut nefes darlığı, kuru öksürük, eforla desatürasyon, LDH yüksek; TMP-SMX + (PaO2 < 70 veya A-a > 35 ise) prednizon.",
  "Halkasal kontrastlanan beyin lezyonu: toksoplazma (veya lenfoma); başağrısı ve ateş: kriptokok menenjiti (açılış basıncı yüksek).",
  "Yeni HIV tanısı acilde konabilir: test önerisi rutin olmalı; tanı alan hastayı enfeksiyon hastalıklarına yönlendir.",
  "Antiretroviral ilaçların etkileşimleri sık (özellikle ritonavir/kobisistat ile)."],
 [
  B("tablo", "Fırsatçı enfeksiyonlar", 4,
    tb(["Hastalık (CD4)", "Bulgu", "Tedavi (özet)"],
       ["PCP (< 200)", "Subakut dispne, hipoksi, bilateral interstisyel infiltrat, LDH yüksek", "TMP-SMX 15-20 mg/kg/gün (TMP) 3-4 doza, 21 gün; PaO2 < 70: prednizon 40 mg 2x1 5 gün, 40 mg 5 gün, 20 mg 11 gün"],
       ["Toksoplazma (< 100)", "Fokal defisit, nöbet, halkasal kontrastlanan lezyonlar", "Pirimetamin + sülfadiazin + folinik asit (alternatif TMP-SMX)"],
       ["Kriptokok menenjiti (< 100)", "Baş ağrısı, ateş, yüksek açılış basıncı", "Amfoterisin B (lipozomal) + flusitozin; tekrarlanan LP ile basınç düşürme; ART'yi 4-6 hafta ertele"],
       ["CMV retiniti (< 50)", "Görme kaybı, uçuşan cisimler", "Gansiklovir veya valgansiklovir; göz"],
       ["Tüberküloz (her düzeyde)", "Ateş, gece terlemesi, atipik grafi", "İzolasyon, balgam ve GeneXpert; 4'lü tedavi"],
       refs=["dhhsoi"]),
    li("İmmün yeniden yapılanma sendromu (IRIS): ART başladıktan sonraki haftalarda bilinen enfeksiyonun paradoks kötüleşmesi.",
       "Abakavir aşırı duyarlılığı (HLA-B*5701): ateş, döküntü, GİS ve solunum belirtileri; ilacı kes ve bir daha verme.",
       "PCP profilaksisi: CD4 < 200'de TMP-SMX 1x1.",
       refs=["dhhsoi"])),
  enteresan(
    "Etkin antiretroviral tedaviyle virüsü baskılanmış (saptanamayan düzeyde) kişiler HIV'i cinsel yolla bulaştırmaz: 'Saptanamayan = Bulaştırmayan' (U=U)."),
  hatirlatma(
    "CD4 eşikleri: 200, 100, 50.",
    "PCP: TMP-SMX + steroid (PaO2 < 70).",
    "Kriptokok: açılış basıncı.",
    "ART etkileşimlerini kontrol et."),
  sinav(
    "PCP'de pnömotoraks gelişebilir.",
    "Toksoplazma ile lenfoma ayrımı: tedaviye 2 haftada yanıt, EBV PCR, talyum SPECT.",
    "Kriptokok antijeni (CrAg) serum ve BOS'ta tanı koydurur."),
  pratik(
    "HIV'li hastaya yeni ilaç yazmadan önce (ör. statin, kortikosteroid, benzodiazepin) etkileşim kontrolü yap (Liverpool HIV etkileşim veri tabanı).",
    "CD4 sayısı bilinmiyorsa lenfosit sayısı < 1000 düşük CD4'ü düşündürür."),
  vakalar(
    vaka("Kurgu vaka", "34 yaşında, 3 haftadır kuru öksürük ve eforla nefes darlığı; oda havasında PaO2 62, LDH yüksek, grafide bilateral interstisyel infiltrat. Hızlı HIV testi pozitif.",
         "Tedavi?",
         "PCP: TMP-SMX 15-20 mg/kg/gün (TMP) + PaO2 < 70 olduğundan prednizon 40 mg 2x1; tüberküloz için izolasyon ve balgam; enfeksiyon hastalıkları konsültasyonu, CD4 ve viral yük.")),
 ],
 [DHHS_OI, UTD("Approach to the HIV-infected patient in the emergency department", "HIV emergency department opportunistic infections")])

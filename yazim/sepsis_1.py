from yazim import *
from kaynakca import UTD
from kaynakca_sok import *

CH = "enfeksiyon"

IDSA_SSTI = K("idsa14ssti", "Practice guidelines for the diagnosis and management of skin and soft tissue infections: 2014 update by IDSA", "Stevens DL, et al.",
              "Clin Infect Dis. 2014;59(2):e10-e52", 2014, "guideline", "paid", "https://pubmed.ncbi.nlm.nih.gov/24973422/")

# ---------------------------------------------------------------- Sepsis ve septik şok
# Sepsis ve septik şok: yazim/sepsis_master.py

# ---------------------------------------------------------------- Ateşli nötropeni
konu("atesli-notropeni", "Ateşli nötropeni", CH, "IDSA/ASCO 2018 + ESMO 2016",
 ["Tanım: tek ölçümde ≥ 38,3 °C ya da 1 saat süren ≥ 38,0 °C + mutlak nötrofil sayısı < 500/mm³ (ya da 48 saatte < 500'e düşmesi beklenen).",
  "Kemoterapi alan hastada ateş = ateşli nötropeni varsay; antibiyotik 1 saat içinde.",
  "Ampirik tedavi: antipsödomonal beta-laktam tek başına (sefepim, piperasilin-tazobaktam veya meropenem).",
  "Vankomisin yalnızca: hemodinamik instabilite, kateter enfeksiyonu, deri-yumuşak doku enfeksiyonu, pnömoni veya MRSA kolonizasyonu.",
  "MASCC ≥ 21 ve klinik olarak iyi hasta, seçilmiş merkezlerde ayaktan oral tedavi alabilir."],
 [
  B("yaklasim", "Yaklaşım", 3,
    ol("Triyajda öncelik: kemoterapi öyküsü + ateş = 15 dakikada değerlendirme.",
       "Kan kültürü: periferden ve (varsa) her kateter lümeninden; idrar, balgam, ilgili odaklar. Grafi.",
       "Rektal muayene ve rektal ateş ölçümü yapılmaz.",
       "1 saat içinde ampirik antibiyotik.",
       "Risk değerlendirmesi: MASCC skoru (≥ 21 düşük risk).",
       refs=["idsaasco18", "esmo16fn"]),
    tb(["İlaç", "Doz (erişkin, normal böbrek)"],
       ["Sefepim", "2 g IV 8 saatte bir"],
       ["Piperasilin-tazobaktam", "4,5 g IV 6 saatte bir"],
       ["Meropenem", "1 g IV 8 saatte bir (ESBL kolonizasyonu, ağır sepsis)"],
       ["Vankomisin (endikasyon varsa)", "Yükleme 25-30 mg/kg, sonra düzeye göre [T]"],
       ["Ayaktan oral (düşük risk)", "Siprofloksasin 750 mg × 2 + amoksisilin-klavulanat 875/125 mg × 2"],
       refs=["idsaasco18", "esmo16fn"])),
  B("mascc", "MASCC skoru", 2,
    skor("mascc", "MASCC risk indeksi",
         [("Hastalık yükü: semptom yok veya hafif", 5), ("Hastalık yükü: orta (yerine 3)", 3), ("Hipotansiyon yok (sistolik > 90)", 5),
          ("KOAH yok", 4), ("Solid tümör ya da önceden fungal enfeksiyon geçirmemiş hematolojik malignite", 4),
          ("IV sıvı gerektiren dehidratasyon yok", 3), ("Ateş başladığında ayaktan hasta", 3), ("Yaş < 60", 2)],
         [(None, 20, "Yüksek risk (< 21)", "high", "Yatış, IV antibiyotik"),
          (21, None, "Düşük risk (≥ 21)", "low", "Seçilmiş hastada ayaktan oral tedavi")],
         note="Hastalık yükünden yalnızca birini işaretle (5 veya 3). En yüksek puan 26.")),
  enteresan(
    "Nötropenik hastada inflamatuvar yanıt zayıf olduğu için pnömonide infiltrat, idrar yolu enfeksiyonunda piyüri ve menenjitte BOS pleositozu olmayabilir. Ateş çoğu zaman tek bulgudur.",
    "Ateşli nötropenide kan kültürlerinin yalnızca %20-30'u pozitif çıkar; negatif kültür antibiyotiği kesmek için yeterli değildir."),
  hatirlatma(
    "≥ 38,3 tek ya da ≥ 38,0 bir saat + ANC < 500.",
    "1 saat içinde antipsödomonal beta-laktam.",
    "Rutin vankomisin yok.",
    "MASCC ≥ 21 düşük risk."),
  sinav(
    "En sık izole edilen etkenler gram pozitif koklar (kateter), ama gram negatifler (Pseudomonas) daha ölümcül.",
    "Nötropenik enterokolit (tiflit): sağ alt kadran ağrısı, ateş; anaerop kapsamı gerekir.",
    "5-7 günden uzun süren ateşte invaziv fungal enfeksiyon düşün (aspergillus, kandida)."),
  pratik(
    "Hasta laboratuvar sonucunu beklemeden antibiyotiği başlat; kemoterapiden 7-14 gün sonra nötropeni beklenir.",
    "Port kateterden kültür alırken periferik kültürü de al: pozitiflik zaman farkı kateter enfeksiyonunu gösterir.",
    "Ayaktan tedavi düşündüğün hastanın 1 saat içinde hastaneye ulaşabilmesi ve evde bakıcısı olmalı."),
  vakalar(
    vaka("Kurgu vaka", "Meme kanseri için kemoterapi alan 48 yaşında kadın, 10. günde 38,5 °C ateş. ANC 300/mm³, KB 120/75, genel durumu iyi, KOAH yok, ayaktan.",
         "MASCC ve plan?",
         "Hafif semptom (5) + hipotansiyon yok (5) + KOAH yok (4) + solid tümör (4) + dehidratasyon yok (3) + ayaktan (3) + yaş < 60 (2) = 26: düşük risk. Kültürler alındıktan sonra ilk doz IV antibiyotik; uygun koşullarda ayaktan oral siprofloksasin + amoksisilin-klavulanat ve 24 saat içinde kontrol.")),
 ],
 [K("idsaasco18", "Outpatient management of fever and neutropenia in adults treated for malignancy: ASCO and IDSA Clinical Practice Guideline Update", "Taplitz RA, et al.", "J Clin Oncol. 2018;36(14):1443-1453", 2018, "guideline", "paid", "https://pubmed.ncbi.nlm.nih.gov/29461916/"),
  K("esmo16fn", "Management of febrile neutropaenia: ESMO Clinical Practice Guidelines", "Klastersky J, et al.", "Ann Oncol. 2016;27(suppl 5):v111-v118", 2016, "guideline", "free-copyright", "https://pubmed.ncbi.nlm.nih.gov/27664247/"),
  UTD("Overview of neutropenic fever syndromes", "neutropenic fever")])

# ---------------------------------------------------------------- Nekrotizan yumuşak doku enfeksiyonu
konu("nekrotizan-yumusak-doku-enfeksiyonu", "Nekrotizan yumuşak doku enfeksiyonu", CH, "IDSA 2014 + WSES/SIS 2018",
 ["Muayene bulgusuyla orantısız şiddetli ağrı, hızlı yayılım, sistemik toksisite = nekrotizan fasiit düşün.",
  "Tanı kliniktir; LRINEC'in duyarlılığı düşük, normal skor dışlamaz. Görüntüleme cerrahiyi geciktirmemeli.",
  "Kesin tedavi acil cerrahi debridman (saatler içinde); tekrar debridman sık gerekir.",
  "Ampirik: geniş spektrum (piperasilin-tazobaktam veya karbapenem) + MRSA kapsamı (vankomisin/linezolid) + klindamisin (toksin baskılama).",
  "Fournier gangreni: perine ve genital bölgenin nekrotizan enfeksiyonu; diyabetik erkeklerde sık."],
 [
  B("tani", "Tanı", 3,
    li("Erken: ağrı muayeneyle orantısız, ödem eritemin ötesinde, sert (odunsu) doku.",
       "Geç: bül (hemorajik), krepitasyon, cilt anestezisi, gri-mor renk değişikliği, nekroz.",
       "Görüntüleme: BT'de fasya boyunca gaz ve sıvı; US'de fasyada sıvı (POCUS). Normal görüntüleme dışlamaz.",
       "Parmak testi: lokal anestezi altında 2 cm kesi; fasyada direnç yokluğu, 'bulaşık suyu' gibi sıvı, kanama olmaması tanıyı destekler.",
       refs=["idsa14ssti"]),
    skor("lrinec", "LRINEC skoru",
         [("CRP ≥ 150 mg/L", 4), ("Lökosit 15-25 × 10³/mm³", 1), ("Lökosit > 25 × 10³/mm³ (yerine 2)", 2),
          ("Hemoglobin 11-13,5 g/dL", 1), ("Hemoglobin < 11 g/dL (yerine 2)", 2), ("Sodyum < 135 mmol/L", 2),
          ("Kreatinin > 1,6 mg/dL", 2), ("Glukoz > 180 mg/dL", 1)],
         [(None, 5, "Düşük risk (≤ 5)", "low", "Klinik şüphe varsa yine cerrahi!"),
          (6, 7, "Orta risk (6-7)", None, None),
          (8, None, "Yüksek risk (≥ 8)", "high", None)],
         note="Lökosit ve hemoglobinde yalnızca bir seçenek işaretle. Duyarlılığı düşük; skor düşük diye cerrahiyi erteleme.")),
  B("tedavi", "Tedavi", 2,
    tb(["Kalem", "Öneri"],
       ["Cerrahi", "Acil debridman; 24-48 saatte tekrar değerlendirme"],
       ["Geniş spektrum", "Piperasilin-tazobaktam 4,5 g 6 saatte veya meropenem 1 g 8 saatte"],
       ["MRSA", "Vankomisin (yükleme 25-30 mg/kg) veya linezolid 600 mg 12 saatte"],
       ["Toksin baskılama", "Klindamisin 900 mg IV 8 saatte"],
       ["Vibrio (deniz suyu, karaciğer hastalığı)", "Doksisiklin + seftazidim"],
       refs=["idsa14ssti"]),
    p("SSC 2026 sepsiste IVIG'i genel olarak önermiyor; streptokokal toksik şokta IVIG kullanımı uzman kararıyla tartışmalıdır.", "ssc26")),
  enteresan(
    "Nekrotizan fasiitte ilk saatlerde cilt neredeyse normal görünebilir; çünkü enfeksiyon fasya boyunca yayılır ve cilt en son etkilenir. 'Ağrı çok, bulgu az' en önemli ipucudur.",
    "Klindamisin bakteriyel protein sentezini durdurarak toksin üretimini azaltır ve büyük bakteri yükünde etkinliğini kaybetmez (Eagle etkisi yok)."),
  hatirlatma(
    "Orantısız ağrı = fasiit düşün.",
    "LRINEC ≥ 6 şüphe, ama düşük skor dışlamaz.",
    "Cerrahi + geniş spektrum + MRSA + klindamisin.",
    "Görüntüleme cerrahiyi geciktirmesin."),
  sinav(
    "Tip I polimikrobiyal (diyabet, Fournier), tip II grup A streptokok (± S. aureus), tip III Vibrio/Clostridium.",
    "Gazlı gangren: Clostridium perfringens, krepitasyon, hızlı ilerleme.",
    "NSAİİ kullanımı streptokokal NSTI belirtilerini maskeleyebilir."),
  pratik(
    "Cilt sınırlarını kalemle işaretle ve saatini yaz; 1 saatte yayılım cerrahi aciliyetin göstergesidir.",
    "Şüphede genel cerrahi veya plastik cerrahiyi ara; 'yarın bakalım' denmez.",
    "Diyabetik ayak enfeksiyonunda krepitasyon veya gaz görülürse NSTI kabul et."),
  vakalar(
    vaka("Kurgu vaka", "56 yaşında diyabetik erkek, 2 gündür perinede ağrı ve şişlik, ateş 39,2. Skrotum ödemli, morumsu, krepitasyon var. KB 92/60.",
         "Tanı ve yönetim?",
         "Fournier gangreni ile septik şok. Sıvı, noradrenalin, hemen piperasilin-tazobaktam (veya meropenem) + vankomisin + klindamisin, acil üroloji/genel cerrahi ile debridman.")),
 ],
 [IDSA_SSTI, SSC26,
  K("lrinec", "The LRINEC score: a tool for distinguishing necrotizing fasciitis from other soft tissue infections", "Wong CH, et al.", "Crit Care Med. 2004;32(7):1535-1541", 2004, "cohort", "paid", "https://pubmed.ncbi.nlm.nih.gov/15241098/"),
  UTD("Necrotizing soft tissue infections", "necrotizing soft tissue infection")])

# ---------------------------------------------------------------- Toksik şok sendromu
konu("toksik-sok-sendromu", "Toksik şok sendromu", CH, "CDC tanı ölçütleri + IDSA 2014",
 ["Süperantijen toksinlere bağlı ateş, yaygın eritrodermi, hipotansiyon ve çoklu organ tutulumu.",
  "Stafilokokal TSS: tampon, nazal tampon, cerrahi yara; kan kültürü sıklıkla negatif.",
  "Streptokokal TSS: çoğunlukla nekrotizan yumuşak doku enfeksiyonu ile; kan kültürü sıklıkla pozitif, mortalite yüksek.",
  "Tedavi: kaynağı uzaklaştır (tamponu çıkar, debridman), sepsis yönetimi, klindamisin + vankomisin (± beta-laktam).",
  "1-2 hafta sonra avuç içi ve ayak tabanında soyulma tanıyı destekler."],
 [
  B("tani", "Tanı", 2,
    tb(["Stafilokokal TSS ölçütü (CDC)", ""],
       ["Ateş ≥ 38,9 °C", ""],
       ["Yaygın maküler eritrodermi", ""],
       ["1-2 hafta sonra deskuamasyon (avuç içi, ayak tabanı)", ""],
       ["Hipotansiyon (sistolik ≤ 90)", ""],
       ["≥ 3 organ tutulumu: GİS (kusma, ishal), kas (CK yüksek), mukoza hiperemisi, böbrek, karaciğer, trombositopeni, SSS", ""],
       refs=["cdctss"]),
    p("Streptokokal TSS: grup A streptokok izolasyonu + hipotansiyon + ≥ 2 organ tutulumu (böbrek, koagülopati, karaciğer, ARDS, yaygın eritem, yumuşak doku nekrozu).", "cdctss")),
  B("tedavi", "Tedavi", 2,
    ol("Kaynağı hemen uzaklaştır: tampon, nazal tampon, yara açma; nekrotizan enfeksiyonda cerrahi.",
       "Sepsis yönetimi: sıvı, noradrenalin, antibiyotik.",
       "Ampirik: vankomisin + klindamisin 900 mg IV 8 saatte (± piperasilin-tazobaktam veya karbapenem). Streptokok doğrulanırsa penisilin G + klindamisin.",
       "IVIG: streptokokal TSS'de seçilmiş olgularda tartışılır; SSC 2026 sepsiste rutin önermiyor [T].",
       refs=["idsa14ssti", "ssc26"])),
  enteresan(
    "Stafilokokal TSS 1980'lerde süper emici tampon kullanımıyla salgın yaptı; bu ürünler piyasadan çekildikten sonra menstrüel olgular belirgin azaldı.",
    "Süperantijenler T hücrelerinin %20'sine kadarını antijen işlemeden doğrudan uyarır; normal antijenler bu oranın yaklaşık 10.000'de birini uyarır."),
  hatirlatma(
    "Ateş + eritrodermi + hipotansiyon + çoklu organ.",
    "Kaynağı çıkar.",
    "Klindamisin + vankomisin.",
    "Geç deskuamasyon."),
  sinav(
    "TSST-1 stafilokokal TSS'nin klasik toksinidir.",
    "Stafilokokal TSS'de kan kültürü genellikle negatif, streptokokalde pozitif.",
    "Kawasaki, Stevens-Johnson, Rocky Mountain benekli ateşi ve meningokoksemi ayırıcı tanıdadır."),
  pratik(
    "Ateşli ve hipotansif genç kadında jinekolojik muayeneyi atlama: unutulmuş tampon tek başına tanı koydurur.",
    "Postoperatif yarası 'temiz görünen' hastada da stafilokokal TSS olabilir; yarayı aç ve kültür al.",
    "Eritrodermi koyu tende zor görülür; mukoza hiperemisi ve konjonktivaya bak."),
  vakalar(
    vaka("Kurgu vaka", "19 yaşında kadın, menstrüasyonun 3. günü; ateş 39,6, kusma, ishal, yaygın kızarıklık. KB 78/40, CK yüksek, trombosit 85.000.",
         "Tanı ve ilk adım?",
         "Stafilokokal toksik şok sendromu. Tamponu hemen çıkar, sıvı ve noradrenalin, vankomisin + klindamisin; yoğun bakım.")),
 ],
 [K("cdctss", "Toxic Shock Syndrome (Other Than Streptococcal) 2011 Case Definition; Streptococcal Toxic Shock Syndrome 2010 Case Definition", "CDC NNDSS", "CDC", 2011, "guideline", "open-commercial", "https://ndc.services.cdc.gov/case-definitions/toxic-shock-syndrome-2011/"),
  IDSA_SSTI, SSC26, UTD("Staphylococcal toxic shock syndrome", "toxic shock syndrome")])

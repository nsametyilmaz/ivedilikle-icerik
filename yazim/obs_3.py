from yazim import *
from kaynakca import UTD
from kaynakca_obs import *

CH = "obstetri-ve-jinekoloji"

# ---------------------------------------------------------------- PID
konu("pid", "Pelvik inflamatuvar hastalık (PİH)", CH, "CDC 2021 CYBE rehberi",
 ["Cinsel aktif kadında alt karın ağrısı + serviks hareket hassasiyeti, uterus veya adneks hassasiyeti: ampirik PİH tedavisi başla.",
  "Etkenler: Chlamydia, gonore, Mycoplasma genitalium, vajinal flora anaerobları; çoğu polimikrobiyal.",
  "Önce gebeliği dışla; ektopik gebelik, apandisit, over torsiyonu ayırıcı tanıda.",
  "Ayaktan tedavi: seftriakson 500 mg IM tek doz + doksisiklin 100 mg günde 2 kez 14 gün + metronidazol 500 mg günde 2 kez 14 gün.",
  "Partner(ler) de tedavi edilmeli; HIV ve sifiliz testi öner."],
 [
  B("yatis", "Yatış ölçütleri ve IV tedavi", 3,
    tb(["Yatış endikasyonu", "IV rejim"],
       ["Cerrahi acil dışlanamıyor (apandisit)", "Seftriakson 1 g IV/gün + doksisiklin 100 mg 2×1 + metronidazol 500 mg 2×1"],
       ["Tubo-ovaryan apse", "veya Sefoksitin 2 g IV 6 saatte bir + doksisiklin"],
       ["Gebelik", "veya Klindamisin 900 mg IV 8 saatte bir + gentamisin"],
       ["Ağır hastalık, yüksek ateş, kusma", ""],
       ["Oral tedaviye yanıtsızlık (72 saat)", ""],
       refs=["cdcsti21"]),
    li("Rahim içi araç rutin olarak çıkarılmaz; 48-72 saatte düzelme yoksa değerlendirilir.",
       "Fitz-Hugh-Curtis: karaciğer kapsülü inflamasyonu, sağ üst kadran ağrısı.",
       refs=["cdcsti21"])),
  enteresan(
    "PİH'in en sinsi sonucu sessiz tubal hasardır: tek atak sonrası infertilite riski yaklaşık %10'dur ve her atakla belirgin artar; bu yüzden eşik düşük tutulup ampirik tedavi önerilir."),
  hatirlatma(
    "Düşük eşikle ampirik tedavi.",
    "Seftriakson + doksi + metro.",
    "Partneri tedavi et.",
    "Gebeliği dışla."),
  sinav(
    "Tubo-ovaryan apse PİH'in komplikasyonudur; rüptürü cerrahi acildir.",
    "Uzun dönem sonuçları: infertilite, ektopik gebelik, kronik pelvik ağrı."),
  pratik(
    "14 günlük tedavi uyumunu konuş; doksisiklinle güneş korunması ve bol su öner.",
    "48-72 saat içinde kontrole çağır."),
  vakalar(
    vaka("Kurgu vaka", "22 yaşında kadın, 4 gündür alt karın ağrısı, vajinal akıntı, ateş 38,2 °C; serviks hareket hassasiyeti, gebelik testi negatif, USG'de apse yok.",
         "Tedavi?",
         "Ayaktan PİH: seftriakson 500 mg IM + doksisiklin + metronidazol 14 gün, partner tedavisi, CYBE testleri, 72 saatte kontrol.")),
 ],
 [CDC_STI, UTD("Pelvic inflammatory disease: Treatment in adults and adolescents", "pelvic inflammatory disease treatment")])

# ---------------------------------------------------------------- Vajinal kanama
konu("vajinal-kanama", "Gebelik dışı vajinal kanama", CH, "FIGO PALM-COEIN + ACOG 2013",
 ["Önce gebelik testi ve hemodinamik değerlendirme.",
  "Nedenler (PALM-COEIN): polip, adenomiyozis, leiomiyom, malignite; koagülopati, ovulatuvar disfonksiyon, endometriyal, iatrojenik, sınıflanamayan.",
  "Akut ağır kanamada adolesan ve genç kadında von Willebrand hastalığını düşün.",
  "Menopoz sonrası kanama endometriyum kanseri dışlanana kadar ciddiye alınır: jinekoloji polikliniği.",
  "Akut tedavi: traneksamik asit, hormonal tedavi (yüksek doz kombine OKS veya progestin), gerekirse IV östrojen; instabilde balon tamponad ve kadın doğum."],
 [
  B("tedavi", "Akut ağır kanama", 3,
    tb(["İlaç", "Doz", "Not"],
       ["Traneksamik asit", "1,3 g oral 8 saatte bir 5 gün veya 10 mg/kg IV (en çok 600 mg) [T]", "Tromboz öyküsünde dikkat"],
       ["Kombine OKS (35 µg EE)", "1 tablet günde 3 kez 7 gün", "Östrojen kontrendikasyonları"],
       ["Medroksiprogesteron", "20 mg günde 3 kez 7 gün", "Östrojen kontrendikeyse"],
       ["Konjuge östrojen IV", "25 mg 4-6 saatte bir (en çok 24 saat)", "Hastane ortamında"],
       refs=["acogaub13"]),
    li("Hemogram, ferritin, koagülasyon; gerekirse transfüzyon.",
       "Östrojen kontrendikasyonları: tromboz öyküsü, auralı migren, meme kanseri, karaciğer hastalığı, kontrolsüz hipertansiyon.",
       refs=["acogaub13", "figoaub"])),
  enteresan(
    "Ağır menstrüel kanama nedeniyle başvuran ergenlerin yaklaşık beşte birinde altta yatan bir kanama bozukluğu, en sık von Willebrand hastalığı bulunur."),
  hatirlatma(
    "Önce gebelik testi.",
    "PALM-COEIN.",
    "TXA + hormon.",
    "Menopoz sonrası kanama poliklinikte araştırılır."),
  sinav(
    "Kanamanın en sık yapısal nedeni leiomiyomdur.",
    "Anovulatuvar kanama menarş ve perimenopozda sıktır."),
  pratik(
    "Ped sayısını ve pıhtı boyutunu sorarak kanama miktarını değerlendir.",
    "Hastanın kullandığı antikoagülan ve SSRI gibi ilaçları sor."),
  vakalar(
    vaka("Kurgu vaka", "15 yaşında kız, ilk 6 aydır ağır adet; bugün yoğun kanama, Hb 7,2, hemodinamik stabil, gebelik testi negatif.",
         "Yaklaşım?",
         "Akut ağır kanama: TXA, kombine OKS günde 3 kez (kontrendikasyon yoksa), demir; von Willebrand için koagülasyon tetkiki ve hematoloji; jinekoloji.")),
 ],
 [FIGO_AUB, ACOG_AUB, UTD("Abnormal uterine bleeding in nonpregnant reproductive-age patients: Management", "acute abnormal uterine bleeding")])

# ---------------------------------------------------------------- Cinsel saldırı
konu("cinsel-saldiri-sonrasi-yaklasim", "Cinsel saldırı sonrası yaklaşım", CH, "WHO 2013 + CDC 2021 + CDC PEP 2025",
 ["Önce yaşamı tehdit eden yaralanmaları tedavi et; ardından güvenli, özel ve yargılamayan bir ortam sağla.",
  "Türkiye'de cinsel saldırı adli bildirim gerektirir; çocuklarda bildirim zorunludur. Adli muayene ve delil toplama hastanın onamıyla, mümkünse yetkili ekip veya Çocuk İzlem Merkezi ile.",
  "Delil kaybını önlemek için hastanın muayene öncesi yıkanmamasını, giysilerini ayrı kağıt torbalara koymayı öner (onamıyla).",
  "Gebelik önleme: acil kontrasepsiyon (bkz. Acil kontrasepsiyon).",
  "HIV PEP: 72 saat içinde, 28 gün; CYBE profilaksisi ve hepatit B aşısı; psikolojik destek ve izlem."],
 [
  B("profilaksi", "Profilaksi", 3,
    tb(["Hedef", "Rejim (erişkin)"],
       ["Gonore", "Seftriakson 500 mg IM tek doz (≥ 150 kg ise 1 g)"],
       ["Chlamydia", "Doksisiklin 100 mg günde 2 kez 7 gün (gebede azitromisin 1 g)"],
       ["Trikomonas", "Metronidazol 500 mg günde 2 kez 7 gün (kadın)"],
       ["HIV PEP (72 saat içinde)", "Biktegravir/emtrisitabin/TAF veya dolutegravir + tenofovir/emtrisitabin, 28 gün [T]"],
       ["Hepatit B", "Aşısızsa aşı ± HBIG (kaynak pozitifse)"],
       ["Gebelik", "Levonorgestrel 1,5 mg, ulipristal 30 mg veya bakır RİA"],
       refs=["cdcsti21", "cdcpep25", "whosv13"]),
    li("Bazal testler: gebelik, HIV, hepatit B/C, sifiliz.",
       "İlaç veya alkolle bilinç bulanıklığı varsa idrar ve kan örneğini erken al ('uyuşturucu ile kolaylaştırılmış saldırı').",
       refs=["whosv13"])),
  enteresan(
    "WHO, cinsel şiddet sonrası ilk desteği 'LIVES' ile özetler: dinle (Listen), ihtiyaçları sor (Inquire), onayla (Validate), güvenliği artır (Enhance safety), destek ver (Support). Bu basit adımlar hastanın travmasını azaltır."),
  hatirlatma(
    "Önce yaşam ve güvenlik.",
    "Onam ve adli bildirim.",
    "PEP 72 saat.",
    "Acil kontrasepsiyon."),
  sinav(
    "HIV PEP ne kadar erken başlanırsa o kadar etkili; 72 saatten sonra önerilmez.",
    "Çocukta cinsel istismar şüphesinde bildirim yasal zorunluluktur."),
  pratik(
    "Hastanın kendi ifadesini tırnak içinde, yorum katmadan kaydet.",
    "Taburcu öncesi güvenli bir yere gideceğini doğrula; sosyal hizmet ve psikiyatri desteği planla."),
  vakalar(
    vaka("Kurgu vaka", "25 yaşında kadın, 10 saat önce tanımadığı biri tarafından cinsel saldırı; yaralanma yok, korunmasız vajinal temas.",
         "Yaklaşım?",
         "Güvenli ortam, onam, adli bildirim ve delil toplama; gebelik testi, acil kontrasepsiyon, HIV PEP (28 gün), seftriakson + doksisiklin + metronidazol, hepatit B aşısı; psikososyal destek ve izlem.")),
 ],
 [WHO_CS, CDC_STI, CDC_PEP, UTD("Evaluation and management of adult and adolescent sexual assault victims", "sexual assault emergency")])

# ---------------------------------------------------------------- Acil kontrasepsiyon
konu("acil-kontrasepsiyon", "Acil kontrasepsiyon", CH, "FSRH 2023",
 ["Korunmasız ilişkiden sonra ne kadar erken o kadar etkili; en etkili yöntem bakır rahim içi araçtır (5 gün içinde, %99'dan fazla).",
  "Levonorgestrel 1,5 mg tek doz: 72 saat içinde (96 saate kadar azalan etki).",
  "Ulipristal asetat 30 mg: 120 saat içinde, levonorgestrelden daha etkili; Türkiye'de bulunabilirliği değişken [T].",
  "Kilo > 70 kg veya VKİ > 26'da levonorgestrel etkisi azalabilir; FSRH 3 mg (çift doz) önerir veya ulipristal / bakır RİA [T].",
  "Enzim indükleyici ilaç (karbamazepin, rifampisin) kullananlarda levonorgestrel 3 mg veya bakır RİA."],
 [
  B("tablo", "Seçenekler", 3,
    tb(["Yöntem", "Süre", "Not"],
       ["Bakır RİA", "≤ 120 saat (veya ovulasyondan 5 gün sonrasına kadar)", "En etkili; uzun süreli kontrasepsiyon"],
       ["Ulipristal 30 mg", "≤ 120 saat", "Sonraki 5 gün hormonal kontrasepsiyon başlanmaz"],
       ["Levonorgestrel 1,5 mg", "≤ 72 (96) saat", "Hemen hormonal kontrasepsiyon başlanabilir"],
       refs=["fsrhec"]),
    li("Kusma 3 saat içinde olursa dozu tekrarla.",
       "Sonraki adet 7 günden fazla gecikirse gebelik testi.",
       "Acil kontrasepsiyon mevcut gebeliği sonlandırmaz ve fetüse zarar vermez.",
       refs=["fsrhec"])),
  enteresan(
    "Acil kontrasepsiyon hapları esas olarak ovulasyonu geciktirerek etki eder; ovulasyon olduktan sonra etkileri belirgin azalır. Bu yüzden 'sabah sonrası hap' adı yanıltıcıdır: mümkün olan en erken saat önemlidir."),
  hatirlatma(
    "Bakır RİA en etkili.",
    "LNG 72 saat, UPA 120 saat.",
    "Kilo yüksekse doz veya yöntem değiştir.",
    "Kusma: tekrar doz."),
  sinav(
    "Levonorgestrel acil kontrasepsiyonun kontrendikasyonu yok denecek kadar azdır.",
    "Ulipristal emzirmede 1 hafta süt sağılıp atılması önerilir [T]."),
  pratik(
    "Acil kontrasepsiyon reçete ederken düzenli kontrasepsiyonu ve CYBE riskini konuş.",
    "Cinsel saldırı sonrası her kadına acil kontrasepsiyon öner."),
  vakalar(
    vaka("Kurgu vaka", "23 yaşında kadın, 80 saat önce kondom yırtılmış; 78 kg, düzenli ilaç kullanmıyor.",
         "Seçenek?",
         "72 saati aştığı ve kilo > 70 kg olduğu için bakır RİA (en etkili) veya ulipristal 30 mg; ulaşılamıyorsa levonorgestrel 3 mg [T]; 3 hafta sonra gebelik testi.")),
 ],
 [FSRH_EC, UTD("Emergency contraception", "emergency contraception")])

# ---------------------------------------------------------------- Gebelikte ilaç ve görüntüleme
konu("gebelikte-ilac-ve-goruntuleme", "Gebelikte ilaç ve görüntüleme", CH, "ACOG 2017 görüntüleme + LactMed",
 ["Gerekli görüntülemeyi gebelik nedeniyle erteleme: tanı konmamış hastalık fetüs için radyasyondan daha tehlikelidir.",
  "50 mGy (5 rad) altındaki fetal dozlarda anomali, büyüme geriliği veya düşük riski artmaz; tek bir BT genellikle bunun çok altındadır.",
  "USG ve MR (gadolinyumsuz) ilk tercihtir; iyotlu kontrast gerekiyorsa verilebilir.",
  "İlaç seçiminde en uzun süredir güvenle kullanılanları tercih et; gerçek risk çoğu zaman tedavi edilmeyen hastalıktır.",
  "20. haftadan sonra arrest: uterusu elle sola it; 4 dakikada dönüş yoksa perimortem sezaryen (bkz. Resüsitasyon)."],
 [
  B("goruntu", "Fetal radyasyon dozları (yaklaşık)", 3,
    tb(["Tetkik", "Fetal doz"],
       ["Akciğer grafisi (2 yön)", "0,0005-0,01 mGy"],
       ["Kranial BT", "< 0,01 mGy"],
       ["BT pulmoner anjiyografi", "0,01-0,66 mGy"],
       ["V/Q sintigrafi", "0,1-0,5 mGy"],
       ["Abdominal BT", "1,3-35 mGy"],
       ["Abdomen-pelvis BT", "10-50 mGy"],
       refs=["acogimg"]),
    li("Gadolinyumdan kaçın (yalnız çok gerekliyse); emzirmede iyotlu ve gadolinyumlu kontrast sonrası emzirmeye ara vermek gerekmez.",
       refs=["acogimg"])),
  B("ilac", "Sık acil ilaçlar", 3,
    tb(["Güvenli kabul edilen", "Kaçınılan veya dikkat"],
       ["Parasetamol", "NSAİİ: 20. haftadan sonra (oligohidramnios), 30. haftadan sonra kesinlikle (duktus kapanması)"],
       ["Penisilin, sefalosporin, azitromisin, nitrofurantoin (son haftalar hariç)", "Tetrasiklin, florokinolon (göreceli), aminoglikozit (göreceli)"],
       ["DMAH, heparin", "Varfarin, DOAK"],
       ["Labetalol, nifedipin, metildopa, hidralazin", "ACE inhibitörü, ARB"],
       ["Metoklopramid, doksilamin-piridoksin; ondansetron (ilk trimesterde dikkat)", "Valproat, fenitoin, karbamazepin (gerekliyse uzmanla)"],
       ["İnsülin", "Statin, izotretinoin, metotreksat, misoprostol"],
       ["Opioidler kısa süre", "Uzun süre opioid: yenidoğan yoksunluğu"],
       refs=["lactmed"]),
    li("Emzirmede ilaç güvenliği için LactMed (NIH) ücretsiz ve günceldir.",
       refs=["lactmed"])),
  enteresan(
    "Talidomid faciası (1957-1961) gebelikte ilaç güvenliği düzenlemelerinin doğmasına yol açtı; ilacı ABD'de onaylamayan FDA hekimi Frances Kelsey bu yüzden ödüllendirildi."),
  hatirlatma(
    "< 50 mGy güvenli.",
    "USG ve MR önce.",
    "Parasetamol, penisilin, DMAH güvenli.",
    "NSAİİ, ACEi, varfarin yok."),
  sinav(
    "Organogenez (3-8. hafta) teratojenler için en hassas dönemdir.",
    "ACE inhibitörleri 2. ve 3. trimesterde fetal böbrek hasarı yapar."),
  pratik(
    "Görüntüleme kararı ve radyasyon dozunu hastayla konuşup dosyaya kaydet.",
    "Gebelik testi sonucu bilinmeden doğurganlık çağındaki kadına teratojen ilaç başlama."),
  vakalar(
    vaka("Kurgu vaka", "26 haftalık gebe, sağ alt kadran ağrısı, USG'de apendiks görülemedi.",
         "Sonraki görüntüleme?",
         "Kontrastsız MR (radyasyonsuz); MR yoksa BT gecikmemeli (fetal doz genellikle < 50 mGy). Analjezide parasetamol, gerekirse opioid; NSAİİ yok.")),
 ],
 [ACOG_GORUNTU, LACTMED, UTD("Diagnostic imaging in pregnant and lactating patients", "imaging during pregnancy radiation")])

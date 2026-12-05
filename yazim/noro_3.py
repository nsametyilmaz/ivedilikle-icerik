from yazim import *
from kaynakca import UTD
from kaynakca_noro import *

CH = "noroloji"

# ---------------------------------------------------------------- Deliryum
konu("deliryum", "Deliryum", CH, "NICE CG103 + 4AT",
 ["Deliryum: akut başlayan, dalgalanan dikkat ve bilinç bozukluğu; bir hastalığın belirtisidir, tanı değil.",
  "Acildeki yaşlı hastaların yaklaşık %10'unda vardır ve çoğu fark edilmez (özellikle hipoaktif tip).",
  "4AT hızlı tarama testidir: ≥ 4 puan deliryum olasılığını gösterir.",
  "Altta yatan nedeni ara: enfeksiyon, ilaç, metabolik bozukluk, idrar retansiyonu, kabızlık, ağrı, hipoksi, yoksunluk.",
  "İlaç dışı önlemler esastır; antipsikotik yalnız hasta veya çevre için tehlike ya da ağır sıkıntı varsa, en düşük dozda ve kısa süre."],
 [
  B("tani", "Tarama: 4AT", 3,
    skor("4at", "4AT",
         [("Uyanıklık belirgin anormal (aşırı uykulu veya ajite)", 4),
          ("AMT4 (yaş, doğum tarihi, yer, yıl): 1 hata", 1), ("AMT4: ≥ 2 hata veya test yapılamıyor", 2),
          ("Dikkat (ayları sondan başa): < 7 ay doğru söylüyor", 1), ("Dikkat: başlayamıyor veya test yapılamıyor", 2),
          ("Akut değişiklik veya dalgalanan seyir", 4)],
         [(0, 0, "Deliryum veya ağır bilişsel bozukluk olasılığı düşük", "low", None),
          (1, 3, "Bilişsel bozukluk olası; deliryum dışlanmadı", "mid", None),
          (4, 12, "Deliryum olası; nedenini araştır", "high", None)],
         note="AMT4 ve dikkat maddelerinin her birinden yalnız birini seç. 4AT eğitimsiz uygulanabilir ve yaklaşık 2 dakika sürer."),
    tb(["Tip", "Özellik"],
       ["Hiperaktif", "Ajitasyon, huzursuzluk, halüsinasyon; kolay fark edilir"],
       ["Hipoaktif", "Uykulu, sessiz, içe kapanık; en sık ve en sık atlanan, prognozu daha kötü"],
       ["Mikst", "İkisi arasında dalgalanma"],
       refs=["nicecg103"])),
  B("neden", "Neden ve tedavi", 3,
    li("Enfeksiyon (idrar yolu, pnömoni), ilaçlar (antikolinerjik, benzodiazepin, opioid, steroid, polifarmasi), elektrolit (Na, Ca), glukoz, hipoksi, hiperkapni, idrar retansiyonu, fekalom, ağrı, alkol veya benzodiazepin yoksunluğu, inme, subdural hematom, MI.",
       "Tetkik: glukoz, tam kan, elektrolit (Ca dahil), böbrek ve karaciğer fonksiyonu, idrar, kan gazı, EKG, mesane ultrasonu; seçilmiş hastada BT, LP.",
       "İlaç dışı: aile ve tanıdık eşyalar, gözlük ve işitme cihazı, gün ışığı ve saat, uyku düzeni, hidrasyon, mobilizasyon, fiziksel kısıtlamadan kaçın.",
       "İlaç (gerekirse): haloperidol 0,5-1 mg PO/IM, en çok 5 mg/gün [T]; Parkinson veya Lewy cisimcikli demansta haloperidol yerine düşük doz ketiapin.",
       "Benzodiazepin yalnız alkol veya benzodiazepin yoksunluğunda.",
       refs=["nicecg103"])),
  enteresan(
    "Deliryum geçiren yaşlı hastada sonraki yıllarda demans gelişme riski belirgin artar; deliryum beyin için bir 'stres testi' gibidir."),
  hatirlatma(
    "4AT ≥ 4: deliryum.",
    "Hipoaktif tip sık ve atlanır.",
    "Nedeni bul.",
    "Antipsikotik son çare, benzodiazepin yoksunluk dışında yok."),
  sinav(
    "Deliryumun temel özelliği dikkat bozukluğudur; demansta dikkat erken dönemde korunur.",
    "Demans yavaş, deliryum akut başlar ve dalgalanır.",
    "Antikolinerjik yük deliryumun en önemli ilaç nedenidir."),
  pratik(
    "Yakınına 'her zamanki haline göre farklı mı?' diye sor; bu soru 4AT'nin en önemli maddesini yanıtlar.",
    "Ajite yaşlıda önce mesaneyi ultrasonla kontrol et; retansiyon sık ve kolay tedavi edilir."),
  vakalar(
    vaka("Kurgu vaka", "84 yaşında kadın, 2 gündür uykulu ve az konuşuyor. Ateş yok. Ayları geriye sayamıyor, yılı bilemiyor. Yeni başlanan oksibutinin.",
         "Tanı ve yaklaşım?",
         "Hipoaktif deliryum (4AT: 2 + 2 + 4 = 8). Antikolinerjik ilacı kes, idrar ve elektrolitleri kontrol et, mesane ultrasonu, ilaç dışı önlemler.")),
 ],
 [NICE_DEL, AT4, UTD("Diagnosis of delirium and confusional states", "delirium diagnosis older adults")])

# ---------------------------------------------------------------- Vertigo
konu("vertigo-hints", "Vertigo (HINTS)", CH, "GRACE-3 2023 (SAEM) akut baş dönmesi kılavuzu",
 ["Baş dönmesini tanımlama biçimine (döner, sersemlik) değil zamanlama ve tetikleyiciye göre sınıfla.",
  "Akut vestibüler sendrom (sürekli, günlerce, nistagmus): HINTS + 'Plus' (yeni işitme kaybı) santral nedeni ayırır.",
  "Tetiklenen kısa ataklar (baş pozisyonu): BPPV; Dix-Hallpike ve Epley manevrası.",
  "BT posterior dolaşım inmesini dışlamaz; ilk 48 saatte MR bile küçük enfarktları kaçırabilir.",
  "HINTS yalnız eğitimli uygulayıcıda ve sürekli vertigo + nistagmusu olan hastada güvenilir."],
 [
  B("sinif", "Zamanlama ve tetikleyici", 3,
    tb(["Sendrom", "Özellik", "Benign neden", "Tehlikeli neden"],
       ["Akut vestibüler sendrom", "Sürekli, günler, bulantı, nistagmus, yürüme bozukluğu", "Vestibüler nörit, labirentit", "Serebellar veya beyin sapı inmesi"],
       ["Tetiklenen epizodik", "Saniyeler-dakika, pozisyon değişikliğiyle", "BPPV, ortostatik hipotansiyon", "Santral pozisyonel nistagmus (tümör, inme)"],
       ["Spontan epizodik", "Dakikalar-saatler, tetikleyicisiz", "Vestibüler migren, Meniere", "Vertebrobaziler TİA, aritmi"],
       refs=["grace3"])),
  B("hints", "HINTS ve muayene", 4,
    tb(["Test", "Periferik (benign)", "Santral (tehlikeli)"],
       ["Head Impulse (baş itme testi)", "Anormal: düzeltici sakkad", "Normal (sürekli vertigoda normal test endişe vericidir)"],
       ["Nystagmus", "Tek yönlü, horizontal, bakışla yön değiştirmez", "Bakış yönüyle yön değiştiren, vertikal veya saf torsiyonel"],
       ["Test of Skew (örtme testi)", "Yok", "Vertikal düzeltme hareketi var"],
       ["Plus: işitme", "-", "Yeni tek taraflı işitme kaybı (AICA enfarktı)"],
       refs=["hints09", "grace3"]),
    li("HINTS'ten herhangi biri santral ise veya yürüyemiyorsa: MR (difüzyon), nöroloji.",
       "Yürüme testi: destek almadan yürüyemeyen hasta santral açıdan yüksek risklidir.",
       "Dix-Hallpike: arka kanal BPPV'de geç başlayan, kısa süren, torsiyonel-yukarı vuran ve yorulan nistagmus. Tedavi Epley manevrası.",
       "Yatay kanal BPPV: supine roll testi; tedavi Lempert (barbekü) manevrası.",
       refs=["grace3"])),
  B("tedavi", "Tedavi", 1,
    li("Vestibüler supresanlar (dimenhidrinat, meklizin, benzodiazepin) yalnız kısa süreli, birkaç gün; uzun kullanım kompansasyonu geciktirir.",
       "BPPV'de ilaç yerine manevra; hastaya ev egzersizleri öğretilebilir.",
       "Vestibüler nöritte steroid tartışmalı [T]; erken vestibüler rehabilitasyon.",
       refs=["grace3"])),
  enteresan(
    "HINTS, eğitimli nöro-oftalmologlar tarafından yapıldığında inme için erken MR'dan daha duyarlı bulundu; ilk 48 saatte difüzyon MR posterior inmelerin yaklaşık %10-20'sini kaçırabilir."),
  hatirlatma(
    "Zamanlama + tetikleyici.",
    "HINTS yalnız sürekli vertigo + nistagmusta.",
    "Normal baş itme testi endişe verici.",
    "BT inmeyi dışlamaz.",
    "BPPV: Dix-Hallpike + Epley."),
  sinav(
    "INFARCT: Impulse normal, Fast-phase alternating, Refixation on cover test = santral.",
    "Meniere: epizodik vertigo, dalgalı işitme kaybı, tinnitus, kulakta dolgunluk.",
    "Wallenberg (lateral medüller) sendrom: vertigo, ipsilateral yüz ve kontralateral gövde duyu kaybı, Horner, disfaji."),
  pratik(
    "Baş itme testini nistagmusu olmayan hastada yapma; normal sonuç yanlış alarm verir.",
    "Hastayı taburcu etmeden önce mutlaka yürüt.",
    "Vasküler risk faktörlü, ilk kez sürekli vertigo yaşayan hastada eşiğini düşük tut."),
  vakalar(
    vaka("Kurgu vaka", "62 yaşında hipertansif erkek, 10 saattir sürekli baş dönmesi ve kusma. Sola bakışta sola, sağa bakışta sağa vuran nistagmus, baş itme testi normal, destekle yürüyor.",
         "Yorum?",
         "Yön değiştiren nistagmus + normal baş itme testi: santral (posterior dolaşım inmesi). BT normal olsa da MR difüzyon ve BT anjiyo, nöroloji.")),
 ],
 [GRACE3, HINTS, UTD("Evaluation of the patient with vertigo", "vertigo evaluation")])

# ---------------------------------------------------------------- Guillain-Barré
konu("guillain-barr", "Guillain-Barré sendromu", CH, "EAN/PNS 2023 GBS kılavuzu",
 ["Simetrik, yükselen güçsüzlük ve azalmış veya kaybolmuş refleksler; çoğunlukla enfeksiyon sonrası (Campylobacter, viral).",
  "Solunum yetmezliği sinsi gelişir: SpO2 geç bozulur; vital kapasite ve maksimum inspiratuvar basınç izlenir.",
  "20-30-40 kuralı: VK < 20 mL/kg, MİP > -30 cmH2O (daha zayıf), MEP < 40 cmH2O ise entübasyonu düşün.",
  "Tedavi: IVIG 0,4 g/kg/gün 5 gün (toplam 2 g/kg) veya plazmaferez, yürüyemeyen hastada ilk 2 hafta içinde.",
  "Steroid etkisiz. Otonom disfonksiyon (aritmi, labil KB) ölüm nedenidir."],
 [
  B("tani", "Tanı", 3,
    li("Klinik: her iki bacak ve kolda ilerleyici güçsüzlük, refleks azalması; zirve genellikle 2-4 hafta içinde.",
       "Destekleyici: distal parestezi, sırt ağrısı, yüz felci, otonom bulgular.",
       "LP: albüminositolojik disosiasyon (protein yüksek, hücre < 50/mm³); ilk haftada normal olabilir.",
       "Elektrofizyoloji (EMG) tipi belirler (AIDP, AMAN).",
       "Miller Fisher varyantı: oftalmopleji, ataksi, arefleksi (anti-GQ1b).",
       "Ayırıcı tanı: spinal kord basısı (seviye, sfinkter), miyastenia, botulizm, kene paralizisi, hipokalemi, transvers miyelit.",
       refs=["gbs23"]),
    uyari("Belirgin duyusal seviye, erken sfinkter bozukluğu, belirgin asimetri veya BOS'ta > 50 hücre GBS'ye uymaz; spinal MR ve başka nedenleri araştır.", refs=["gbs23"])),
  B("yonetim", "Yönetim", 3,
    li("Solunum: VK, MİP, MEP 2-6 saatte bir; tek nefeste 20'ye kadar sayamama kaba bir göstergedir.",
       "Entübasyon için yaygın eşikler: VK < 20 mL/kg, MİP daha zayıf olarak > -30 cmH2O, MEP < 40 cmH2O, hızlı düşüş (%30), bulber tutulum ve aspirasyon.",
       "Süksinilkolinden kaçın (hiperkalemi).",
       "EGRIS skoru (güçsüzlük başlangıcından başvuruya geçen gün, yüz/bulber güçsüzlük, MRC toplam skoru) ilk haftada mekanik ventilasyon riskini öngörür.",
       "IVIG 2 g/kg 5 günde veya plazmaferez (5 seans); ikisinin kombinasyonu ek yarar sağlamaz.",
       "Monitör (otonom disfonksiyon), VTE profilaksisi, ağrı kontrolü (gabapentinoid), basınç yarası önleme.",
       refs=["gbs23", "egris"])),
  enteresan(
    "Zika virüsü salgınları sırasında GBS vakaları belirgin arttı; Campylobacter jejuni ise en iyi bilinen tetikleyicidir ve sinir gangliozitleriyle moleküler benzerlik gösterir."),
  hatirlatma(
    "Yükselen simetrik güçsüzlük + arefleksi.",
    "20-30-40 kuralı.",
    "IVIG veya plazmaferez; steroid yok.",
    "Süksinilkolin yok."),
  sinav(
    "Albüminositolojik disosiasyon: protein yüksek, hücre normal.",
    "Miller Fisher: oftalmopleji, ataksi, arefleksi.",
    "GBS'de ölüm sebepleri: solunum yetmezliği ve otonom disfonksiyon."),
  pratik(
    "SpO2 normal diye güvenme; ventilatuar kas yetmezliği geç dönemde desatürasyon yapar. Yatak başı VK ölç.",
    "Hızla ilerleyen güçsüzlüğü olan hastayı yoğun bakım izlemi olan yere yatır."),
  vakalar(
    vaka("Kurgu vaka", "34 yaşında, 2 hafta önce ishal; 4 gündür bacaklarda güçsüzlük, bugün kollarda da. Refleksler yok. VK 18 mL/kg, yutkunma güçlüğü başlıyor.",
         "Yaklaşım?",
         "GBS; bulber tutulum ve VK < 20 mL/kg: elektif entübasyon (süksinilkolin yok), yoğun bakım, IVIG 0,4 g/kg/gün 5 gün, otonom izlem.")),
 ],
 [GBS23, EGRIS, UTD("Guillain-Barré syndrome in adults: Treatment and prognosis", "Guillain-Barre syndrome treatment")])

# ---------------------------------------------------------------- Miyastenik kriz
konu("miyastenik-kriz", "Miyastenik kriz", CH, "MG uluslararası uzlaşı 2020",
 ["Miyastenik kriz: miyastenia gravisli hastada solunum kası veya bulber güçsüzlük nedeniyle mekanik ventilasyon gerektiren durum.",
  "Tetikleyiciler: enfeksiyon, cerrahi, ilaçlar (aminoglikozid, florokinolon, makrolid, magnezyum, beta bloker, immün kontrol noktası inhibitörleri), steroid başlangıcı.",
  "Solunumu VK ve MİP ile izle: VK < 20 mL/kg, MİP > -20 ile -30 cmH2O (daha zayıf) entübasyon düşündürür.",
  "Tedavi: IVIG (2 g/kg, 2-5 günde) veya plazmaferez; ardından immünoterapi (steroid).",
  "Entübasyonda süksinilkolin direnci, non-depolarizan gevşeticilere aşırı duyarlılık: rokuronyumu azaltılmış dozda ver, sugammadeks hazır olsun."],
 [
  B("yonetim", "Yönetim", 4,
    tb(["Konu", "Yaklaşım"],
       ["Solunum izlemi", "VK, MİP, tek nefeste sayma; boyun fleksiyon güçsüzlüğü diyafram zayıflığıyla ilişkili"],
       ["NIV", "Hiperkapni gelişmeden, bulber tutulum ağır değilse BiPAP entübasyonu önleyebilir"],
       ["Entübasyon", "Rokuronyum 0,5-0,6 mg/kg [T]; süksinilkolin gerekiyorsa daha yüksek doz (dirençli)"],
       ["IVIG", "2 g/kg, 2-5 günde (böbrek, tromboz riski)"],
       ["Plazmaferez", "5 seans; daha hızlı etki, kateter gerekir"],
       ["Piridostigmin", "Entübe hastada salgıyı artırdığı için genellikle geçici kesilir"],
       ["Steroid", "Yüksek doz başlangıçta geçici kötüleşme yapabilir; IVIG/plazmaferezle birlikte başlanır"],
       refs=["mg20"]),
    li("Kolinerjik kriz (aşırı piridostigmin): salivasyon, terleme, ishal, miyozis, bradikardi, fasikülasyon; günümüzde nadir.",
       "Kaçınılacak ilaçlar listesini hastanın dosyasına ekle: aminoglikozidler, florokinolonlar, makrolidler, IV magnezyum, beta blokerler, prokainamid, botulinum toksini.",
       refs=["mg20"])),
  enteresan(
    "Buz paketi testi: pitozlu göz kapağına 2 dakika buz uygulandığında asetilkolinesteraz aktivitesi azalır ve pitoz düzelir; yatak başı ucuz bir tanı ipucudur."),
  hatirlatma(
    "VK < 20 mL/kg.",
    "IVIG veya plazmaferez.",
    "Florokinolon, makrolid, aminoglikozid, magnezyum yok.",
    "Rokuronyum düşük doz, sugammadeks hazır."),
  sinav(
    "MG'de güçsüzlük gün içinde ve tekrarlayan kullanımla artar.",
    "Timoma araştırması (toraks BT) yapılmalı.",
    "Lambert-Eaton: proksimal güçsüzlük, tekrarla düzelen güç, küçük hücreli akciğer kanseri."),
  pratik(
    "Enfeksiyon nedeniyle başvuran MG hastasına antibiyotik seçerken florokinolon ve makrolidden kaçın; beta-laktam tercih et.",
    "Hastanın nefes darlığını SpO2 ile değil boyun fleksiyon gücü, konuşma ve tek nefeste sayma ile izle."),
  vakalar(
    vaka("Kurgu vaka", "MG tanılı 50 yaşında kadın, pnömoni için siprofloksasin başlanmış; 2 gündür nefes darlığı, yutkunma güçlüğü, burundan konuşma. VK 15 mL/kg.",
         "Yaklaşım?",
         "Miyastenik kriz (florokinolon tetikleyici). Entübasyon (rokuronyum azaltılmış doz, sugammadeks hazır), siprofloksasini kes, beta-laktam, IVIG veya plazmaferez, yoğun bakım.")),
 ],
 [MG20, UTD("Myasthenic crisis", "myasthenic crisis management")])

# ---------------------------------------------------------------- Spinal kord basısı
konu("spinal-kord-basisi", "Spinal kord basısı", CH, "NICE NG234 (2023) metastatik spinal kord basısı",
 ["Kanser hastasında yeni veya artan sırt ağrısı, özellikle torakal, gece veya öksürükle artan ağrı: metastatik spinal kord basısını düşün.",
  "Nörolojik defisit varsa tüm omurga MR hemen (en geç 24 saat içinde); yalnız ağrı varsa 1 hafta içinde [NICE].",
  "Deksametazon: nörolojik defisitli hastada 16 mg (oral veya IV), sonra günlük; ağrı tek başına ise rutin değil [T].",
  "Kesin tedavi: cerrahi dekompresyon ve stabilizasyon veya radyoterapi; nörolojik sonuç tedavi öncesi yürüme durumuna bağlı.",
  "Epidural apse (ateş, IV ilaç kullanımı, diyabet) ve epidural hematom (antikoagülan) diğer acil nedenlerdir."],
 [
  B("tani", "Tanı", 3,
    tb(["Bulgu", "Önem"],
       ["Ağrı (radiküler, kuşak tarzı, gece, öksürükle artan)", "En erken belirti; günler-haftalar önce"],
       ["Güçsüzlük, yürüme bozukluğu", "Geç; acil tedavi"],
       ["Duyu seviyesi", "Basının yaklaşık seviyesini gösterir"],
       ["Sfinkter bozukluğu", "Geç bulgu; kötü prognoz"],
       refs=["niceng234"]),
    li("Tüm omurga MR (çoklu seviye sık); MR yapılamıyorsa BT miyelografi veya BT.",
       "En sık primerler: meme, prostat, akciğer, böbrek, miyelom, lenfoma.",
       "Ateş + sırt ağrısı + IV madde kullanımı, diyabet veya yakın spinal girişim: epidural apse (MR gadolinyumlu, kan kültürü, antibiyotik, cerrahi).",
       refs=["niceng234"])),
  B("tedavi", "Tedavi", 2,
    li("Deksametazon 16 mg PO/IV (nörolojik defisitte), mide koruması ve glukoz izlemi [T].",
       "Omurga instabilitesi şüphesinde düz yatış ve hizalı çevirme.",
       "Onkoloji ve omurga cerrahisiyle aynı gün görüş; radyoterapi tedavi kararından sonra 24 saat içinde.",
       "Ağrı kontrolü, VTE profilaksisi, idrar retansiyonu için kateter.",
       refs=["niceng234"])),
  enteresan(
    "Spinal kord basısı tanısı konduğunda yürüyebilen hastaların çoğu yürümeye devam eder; yürüyemeyen hastaların ise az bir kısmı yeniden yürür. Bu yüzden zaman ve erken tanı her şeydir."),
  hatirlatma(
    "Kanser + yeni sırt ağrısı = MR düşün.",
    "Defisit varsa hemen tüm omurga MR.",
    "Deksametazon 16 mg.",
    "Yürüme durumu prognozu belirler."),
  sinav(
    "Spinal metastazlar en sık torakal omurgadadır.",
    "Epidural apsenin en sık etkeni S. aureus.",
    "Sfinkter bozukluğu geç ve kötü prognostik bulgudur."),
  pratik(
    "Kanser öyküsü olan hastanın sırt ağrısını mekanik ağrı diye taburcu etmeden önce gece ağrısı, torakal yerleşim ve nörolojik muayeneyi sorgula.",
    "MR'ı yalnız ağrının olduğu seviyeyle sınırlama; tüm omurgayı iste."),
  vakalar(
    vaka("Kurgu vaka", "70 yaşında prostat kanseri, 3 haftadır torakal sırt ağrısı, 2 gündür bacaklarda güçsüzlük ve T10 duyu seviyesi.",
         "Yaklaşım?",
         "Metastatik spinal kord basısı: deksametazon 16 mg IV, hemen tüm omurga MR, aynı gün onkoloji ve omurga cerrahisi (dekompresyon veya radyoterapi).")),
 ],
 [NICE_MSCC, UTD("Clinical features and diagnosis of neoplastic epidural spinal cord compression", "spinal cord compression malignancy")])

# ---------------------------------------------------------------- Kauda ekina
konu("kauda-ekina", "Kauda ekina sendromu", CH, "Derlemeler + NHS GIRFT yolu",
 ["Lomber disk hernisi en sık neden; tümör, apse, hematom ve travma da yapabilir.",
  "Kırmızı bayraklar: iki taraflı siyatik, eyer anestezisi, idrar retansiyonu veya inkontinans, fekal inkontinans, cinsel işlev kaybı.",
  "Klinik muayene güvenilmez; şüphede acil MR (lumbosakral).",
  "Miksiyon sonrası rezidü idrar (mesane ultrasonu) > 200 mL retansiyonu destekler; düşük rezidü tanıyı dışlamaz.",
  "Tamamlanmamış (CES-I) evrede acil dekompresyon fonksiyonu korur; retansiyon (CES-R) evresinde sonuç kötüleşir."],
 [
  B("tani", "Tanı", 3,
    tb(["Evre", "Özellik", "Önem"],
       ["Şüpheli (CES-S)", "İki taraflı radiküler ağrı, sfinkter bulgusu yok", "Acil MR"],
       ["Tamamlanmamış (CES-I)", "İdrar algısı azalmış, zorlanma, eyer bölgesinde azalmış duyu", "Acil dekompresyon; prognoz iyi"],
       ["Retansiyonlu (CES-R)", "Ağrısız retansiyon, taşma inkontinansı, eyer anestezisi", "Prognoz daha kötü"],
       refs=["cesgirft"]),
    li("Muayene: alt ekstremite nörolojik muayenesi, perianal duyu (iğne), anal tonus ve isteğe bağlı kasılma (gizlilik ve refakatçi ile).",
       "Mesane ultrasonu: miksiyon sonrası rezidü.",
       "MR yapılamıyorsa BT miyelografi; sevk gerektiren hastayı bekletme.",
       refs=["cesgirft"])),
  enteresan(
    "Kauda ekina şüphesiyle MR çekilen hastaların yalnız küçük bir kısmında sendrom doğrulanır; yine de kaçırılan vakalar en sık tıbbi hukuk davaları arasındadır, bu yüzden düşük eşik doğru stratejidir."),
  hatirlatma(
    "Bilateral siyatik + sfinkter + eyer = kauda ekina.",
    "Acil MR.",
    "Rezidü idrar > 200 mL.",
    "CES-I evresinde ameliyat."),
  sinav(
    "Kauda ekina alt motor nöron bulguları verir (refleks kaybı); konus medullaris daha simetrik ve erken sfinkter bulgusuyla gelir.",
    "En sık neden L4-L5 veya L5-S1 santral disk hernisi."),
  pratik(
    "Bel ağrılı her hastaya idrar yapmada değişiklik ve tuvalet kâğıdını hissetme sorusunu sor; yazılı olarak kaydet.",
    "Taburcu ettiğin bel ağrılı hastaya kauda ekina uyarı belirtilerini anlat ve yazılı ver."),
  vakalar(
    vaka("Kurgu vaka", "40 yaşında, 1 haftadır bel ağrısı, bugün iki bacağa yayılan ağrı, idrar yaparken zorlanma. Perianal duyu azalmış. Rezidü 350 mL.",
         "Yaklaşım?",
         "Kauda ekina (CES-I/R sınırında): acil lumbosakral MR, beyin cerrahisi, sonda; acil dekompresyon.")),
 ],
 [GIRFT_CES, UTD("Acute lumbosacral radiculopathy: cauda equina syndrome", "cauda equina syndrome")])

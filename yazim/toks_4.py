from yazim import *
from kaynakca import UTD
from kaynakca_toks import *

CH = "toksikoloji"

# ---------------------------------------------------------------- Uyarıcılar
konu("uyaricilar-kokain-amfetamin", "Uyarıcılar: kokain, amfetamin, MDMA", CH, "LITFL + AHA kokain bildirisi 2008",
 ["Sempatomimetik toksidrom: ajitasyon, taşikardi, hipertansiyon, midriyazis, terleme, hipertermi, nöbet.",
  "İlk tedavi benzodiazepindir: ajitasyon, taşikardi, hipertansiyon ve göğüs ağrısının çoğu buna yanıt verir.",
  "Hipertermi (> 40 °C) ölümcüldür: hızlı soğutma, sedasyon, gerekirse paralizi ve entübasyon. Antipiretik etkisizdir.",
  "Kokain göğüs ağrısı: benzodiazepin, aspirin, nitrat; STEMI'de PKG. Akut dönemde beta-bloker tartışmalıdır.",
  "MDMA: hiponatremi (ADH + aşırı su içme), serotonin sendromu, hipertermi."],
 [
  B("tedavi", "Tedavi", 4,
    tb(["Sorun", "Tedavi"],
       ["Ajitasyon", "Diazepam 10 mg IV (5 dakikada bir tekrar) veya midazolam 5-10 mg IM; dirençlide ketamin veya propofol, entübasyon"],
       ["Hipertermi", "Buzlu su ile soğutma, sedasyon; > 41 °C ve rijiditede nondepolarizan paralizi + entübasyon"],
       ["Hipertansiyon", "Benzodiazepin; dirençlide nitrat veya fentolamin, kalsiyum kanal blokeri"],
       ["Göğüs ağrısı (kokain)", "Benzodiazepin, aspirin, nitrogliserin; EKG ve troponin; STEMI'de PKG"],
       ["Geniş QRS (kokain, sodyum kanal blokajı)", "Sodyum bikarbonat 1-2 mEq/kg"],
       ["Nöbet", "Benzodiazepin"],
       ["Hiponatremi (MDMA), nöbet veya bilinç bozukluğu", "%3 NaCl 100-150 mL bolus"],
       refs=["ahacocaine", "litfltox"]),
    p("AHA'nın 2008 bildirisi akut kokain zehirlenmesinde beta-blokerden kaçınmayı önermişti (karşılanmamış alfa etkisi teorisi). Sonraki gözlemsel çalışmalar zararı tutarlı biçimde göstermedi; yine de acil serviste önce benzodiazepin ve nitrat kullanmak, beta-blokeri ise karma alfa-beta blokeri (labetalol veya karvedilol) olarak ve dikkatle düşünmek yaygın yaklaşımdır [T].", "ahacocaine")),
  B("ozel", "Özel durumlar", 2,
    li("Paketçi (body packer): paket yırtılması belirtilerinde (sempatomimetik toksidrom) acil cerrahi; asemptomatikte tüm barsak irigasyonu ve izlem.",
       "Kokain ve alkol birlikte alındığında karaciğerde kokaetilen oluşur; daha uzun etkili ve daha kardiyotoksiktir.",
       "Rabdomiyoliz, akut böbrek hasarı, aort diseksiyonu, inme, subaraknoid kanama, pnömotoraks (inhalasyon) ve barsak iskemisi akılda tutulmalı.",
       refs=["litfltox"])),
  enteresan(
    "Kokain hem sempatomimetik (katekolamin geri alım inhibisyonu) hem de sınıf I antiaritmik gibi sodyum kanal blokeri etkisi gösterir; bu yüzden geniş QRS'li taşikardi yapabilir.",
    "Ölümcül sonuçlanan uyarıcı zehirlenmelerinde en güçlü kötü prognoz belirteci hipertermidir; erken ve agresif soğutma hayat kurtarır."),
  hatirlatma(
    "Önce benzodiazepin.",
    "Hipertermiyi agresif soğut.",
    "Kokain + geniş QRS = bikarbonat.",
    "MDMA: hiponatremi ara."),
  sinav(
    "Kokaine bağlı göğüs ağrısında ilk basamak benzodiazepin ve nitrattır.",
    "MDMA serotonerjiktir; serotonin sendromu ve hiponatremi yapar.",
    "Sempatomimetik toksidromda cilt terli, antikolinerjikte kuru."),
  pratik(
    "Fiziksel kısıtlama tek başına yapıldığında hasta kısıtlamaya karşı kasılır ve ısı üretimi artar; hemen ardından kimyasal sedasyon yap.",
    "Ajite hastada glukoz, oksijenasyon ve kafa travmasını atlama."),
  vakalar(
    vaka("Kurgu vaka", "24 yaşında erkek, gece kulübünden getirilmiş. Ajite, ateş 41,2 °C, nabız 160/dk, KB 190/110, terli, midriyazis. CK 12.000.",
         "Tedavi?",
         "Sempatomimetik toksidrom + ağır hipertermi. Benzodiazepin IV, buzlu su ile hızlı soğutma; ajitasyon ve rijidite sürerse paralizi ve entübasyon; sıvı, rabdomiyoliz takibi, sodyum ve EKG.")),
 ],
 [COKAIN, LITFL, UTD("Cocaine: Acute intoxication", "cocaine acute intoxication")])

# ---------------------------------------------------------------- Sentetik kannabinoidler
konu("sentetik-kannabinoidler", "Sentetik kannabinoidler", CH, "LITFL + derlemeler",
 ["Türkiye'de 'bonzai', 'jamaika' gibi adlarla satılan bitki karışımlarına püskürtülmüş sentetik kannabinoid reseptör agonistleri.",
  "Esrardan çok daha güçlü ve öngörülemez: ajitasyon, psikoz, nöbet, taşikardi, bradikardi, hipokalemi, akut böbrek hasarı, miyokard iskemisi.",
  "Rutin idrar uyuşturucu taramasında genellikle saptanmaz.",
  "Tedavi destekleyici: benzodiazepin, sıvı, elektrolit, EKG ve troponin.",
  "Kannabinoid hiperemezis sendromu: döngüsel kusma, sıcak duşla rahatlama; haloperidol ve topikal kapsaisin işe yarayabilir."],
 [
  B("klinik", "Klinik ve tedavi", 3,
    tb(["Sistem", "Bulgular", "Tedavi"],
       ["Nörolojik", "Ajitasyon, psikoz, bilinç bulanıklığı, koma, nöbet", "Benzodiazepin; koma ve solunum depresyonunda havayolu"],
       ["Kardiyovasküler", "Taşikardi veya bradikardi, hipertansiyon, aritmi, miyokard infarktüsü", "EKG, troponin; kardiyoloji"],
       ["Metabolik", "Hipokalemi, hiperglisemi, rabdomiyoliz", "Elektrolit düzeltme, sıvı"],
       ["Böbrek", "Akut böbrek hasarı", "Sıvı, kreatinin takibi"],
       refs=["litfltox"]),
    tb(["Kannabinoid hiperemezis sendromu", ""],
       ["Klinik", "Uzun süreli esrar/kannabinoid kullanımı, döngüsel bulantı-kusma, karın ağrısı, sık sıcak duş alma"],
       ["Tedavi", "Haloperidol 2,5-5 mg IV veya droperidol; topikal kapsaisin karın cildine; standart antiemetikler çoğu zaman etkisiz"],
       ["Kesin tedavi", "Kullanımı bırakmak"],
       refs=["litfltox"])),
  enteresan(
    "Sentetik kannabinoidler esrardaki THC'nin aksine CB1 reseptörüne tam agonisttir ve yüzlerce kat daha güçlü olabilir; ayrıca esrarda bulunan ve psikozu dengeleyebilen kannabidiol (CBD) içermezler.",
    "Üreticiler yasal düzenlemelerden kaçmak için molekülü sürekli değiştirdiğinden, her yeni seri farklı ve öngörülemez etkiler yapabilir."),
  hatirlatma(
    "İdrar testinde çıkmaz.",
    "Ajitasyon ve nöbet: benzodiazepin.",
    "EKG, troponin, potasyum, kreatinin.",
    "Hiperemezis: haloperidol, kapsaisin."),
  sinav(
    "Sentetik kannabinoidler CB1 reseptöründe tam agonisttir.",
    "Kannabinoid hiperemezis sendromunun tipik öyküsü sık sıcak duş almadır."),
  pratik(
    "Genç ve açıklanamayan nöbet, psikoz veya göğüs ağrısı ile gelen hastaya madde kullanımını sor; aile veya arkadaşlardan da öykü al.",
    "Bilinç bozukluğunda hipoglisemi, kafa travması ve eşlik eden zehirlenmeleri dışla."),
  vakalar(
    vaka("Kurgu vaka", "17 yaşında erkek, arkadaşlarıyla 'bonzai' içtikten sonra jeneralize nöbet. Postiktal, nabız 130/dk, K 2,9 mmol/L. İdrar uyuşturucu taraması negatif.",
         "Yaklaşım?",
         "Sentetik kannabinoid zehirlenmesi (rutin tarama negatif olabilir). Benzodiazepin, potasyum replasmanı, EKG ve troponin, kreatinin; gözlem.")),
 ],
 [LITFL, UTD("Synthetic cannabinoids: Acute intoxication", "synthetic cannabinoids acute intoxication")])

# ---------------------------------------------------------------- Methemoglobinemi
konu("methemoglobinemi", "Methemoglobinemi", CH, "LITFL + derlemeler",
 ["Nabız oksimetresi %85 civarında takılır ve oksijene yanıt vermez; PaO2 normaldir ('satürasyon açığı').",
  "Kan çikolata kahvesi renginde; tanı kan gazında CO-oksimetri ile methemoglobin yüzdesi.",
  "Türkiye'de sık nedenler: prilokain (sünnet, diş, EMLA), benzokain spreyler, dapson, nitrit-nitrat (kuyu suyu, sebze), rasburikaz.",
  "Metilen mavisi 1-2 mg/kg IV 5 dakikada; belirtili hastada veya MetHb > %20-30'da.",
  "G6PD eksikliğinde metilen mavisi etkisiz ve hemolitik olabilir; serotonerjik ilaç kullananlarda serotonin sendromu riski."],
 [
  B("klinik", "Klinik", 2,
    tb(["MetHb", "Klinik (anemi ve kalp hastalığında daha ağır)"],
       ["< %15", "Siyanoz, genellikle belirtisiz"],
       ["%15-30", "Baş ağrısı, yorgunluk, taşikardi"],
       ["%30-50", "Nefes darlığı, konfüzyon, göğüs ağrısı"],
       ["%50-70", "Aritmi, nöbet, koma, asidoz"],
       ["> %70", "Ölüm riski"],
       refs=["litfltox"])),
  B("tedavi", "Tedavi", 3,
    formul("metmavi", "Metilen mavisi dozu",
           [gir("kg", "Vücut ağırlığı", "kg", 70, 2, 200, 1), gir("doz", "Doz", "mg/kg", 1, 1, 2, 0.5)],
           [cik("Doz", "kg*doz", "mg", 0), cik("%1 çözelti (10 mg/mL)", "kg*doz/10", "mL", 1)],
           note="5 dakikada IV ver; 30-60 dakika sonra yanıt yetersizse tekrarlanabilir (toplam 7 mg/kg'ı geçme). Metilen mavisi nabız oksimetresini geçici olarak daha da düşürebilir."),
    li("Endikasyon: belirtili hasta veya MetHb > %20 (anemi, kalp veya akciğer hastalığında > %10) [T].",
       "Nedeni kaldır ve %100 oksijen ver.",
       "Metilen mavisine yanıtsızlık: G6PD eksikliği, sülfhemoglobinemi, devam eden maruziyet (dapsonun uzun yarılanma ömrü).",
       "Alternatif: askorbik asit (yavaş etkili), kan değişimi, hiperbarik oksijen.",
       refs=["litfltox"])),
  enteresan(
    "Methemoglobinde demir ferrik (Fe3+) durumdadır ve oksijen bağlayamaz; ayrıca kalan hemoglobinin oksijeni bırakmasını zorlaştırarak eğriyi sola kaydırır.",
    "Konjenital methemoglobinemi (sitokrom b5 redüktaz eksikliği) olan kişiler %10-20 MetHb ile yıllarca belirtisiz yaşayabilir; 'mavi insanlar' olarak bilinen Kentucky'deki Fugate ailesi bunun ünlü örneğidir."),
  hatirlatma(
    "SpO2 %85'te takılı, PaO2 normal.",
    "Çikolata kahvesi kan.",
    "Metilen mavisi 1-2 mg/kg.",
    "G6PD'de verme."),
  sinav(
    "Satürasyon açığı: SpO2 ile PaO2'den hesaplanan SaO2 arasındaki fark (methemoglobinemi, CO zehirlenmesi).",
    "Metilen mavisi NADPH-methemoglobin redüktaz yoluyla etki eder; G6PD eksikliğinde NADPH yetersizdir.",
    "Dapson kaynaklı methemoglobinemi uzun yarılanma ömrü nedeniyle tekrarlar."),
  pratik(
    "Sünnet sonrası siyanotik bebekte prilokain kaynaklı methemoglobinemi düşün; venöz kan gazında CO-oksimetri yeterlidir.",
    "Metilen mavisi vermeden önce serotonerjik ilaç kullanımını sor."),
  vakalar(
    vaka("Kurgu vaka", "6 yaşında erkek, sünnetten 2 saat sonra dudaklarda morarma. SpO2 %84, oksijenle değişmiyor, akciğerler temiz. Venöz kanda MetHb %32.",
         "Tedavi?",
         "Prilokaine bağlı methemoglobinemi, belirtili. Oksijen, metilen mavisi 1 mg/kg IV 5 dakikada (G6PD öyküsü yoksa), 30-60 dakika sonra MetHb kontrolü.")),
 ],
 [LITFL, UTD("Methemoglobinemia", "methemoglobinemia")])

# ---------------------------------------------------------------- Yılan ve akrep
konu("yilan-ve-akrep-sokmasi", "Yılan ve akrep sokması", CH, "WHO yılan sokması kılavuzu 2016 + UZEM",
 ["Türkiye'deki zehirli yılanların çoğu engerek (Viperidae) ailesindendir: yerel şişlik, ağrı, ekimoz, koagülopati ve şok.",
  "Yapılmaması gerekenler: turnike, kesme, emme, buz, alkol. Ekstremiteyi sabitle, yüzük ve takıları çıkar.",
  "Antivenom: yayılan şişlik, sistemik bulgular veya koagülopatide (orta-ağır envenomasyon); doz ürüne göre, UZEM'e danış.",
  "Akrep: Güneydoğu Anadolu'da Androctonus crassicauda ve Leiurus abdullahbayrami en tehlikeli türler; çocuklar daha ağır etkilenir.",
  "Akrepte yalnız yerel ağrı varsa analjezi ve gözlem; sistemik bulgu (terleme, kusma, salivasyon, taşikardi, pulmoner ödem) varsa antivenom ve yoğun destek."],
 [
  B("yilan", "Yılan sokması", 4,
    tb(["Derece", "Bulgular", "Yaklaşım"],
       ["0", "Diş izi var, şişlik ve sistemik bulgu yok (kuru ısırık)", "Gözlem (en az 12 saat; çocukta 24 saat) [T]"],
       ["1 (hafif)", "Isırık bölgesinde şişlik ve ağrı, sistemik bulgu yok", "Gözlem, analjezi, tekrar değerlendirme"],
       ["2 (orta)", "Isırığın ötesine yayılan şişlik, hafif sistemik bulgular, laboratuvar değişiklikleri", "Antivenom"],
       ["3 (ağır)", "Yaygın şişlik ve ekimoz, şok, ağır koagülopati veya kanama", "Antivenom (yüksek doz), yoğun bakım"],
       refs=["whosnake", "uzem"]),
    li("Laboratuvar: tam kan (trombosit), PT/INR, aPTT, fibrinojen, CK, kreatinin; 20 dakikalık tam kan pıhtılaşma testi başucunda kullanılabilir.",
       "Şişliğin sınırını kalemle işaretle ve saatlik izle.",
       "Antivenom öncesi adrenalin hazır tut; erken anafilaktik reaksiyon olabilir. Rutin premedikasyon kanıtla desteklenmez.",
       "Tetanoz profilaksisi. Rutin antibiyotik gerekmez.",
       "Kompartman sendromu şüphesinde fasiyotomi yapmadan önce kompartman basıncını ölç; şişlik çoğu zaman cilt altıdır ve antivenomla geriler.",
       refs=["whosnake"])),
  B("akrep", "Akrep sokması", 3,
    tb(["Derece", "Bulgular", "Tedavi"],
       ["I (yerel)", "Ağrı, parestezi, hafif şişlik", "Analjezi (gerekirse lokal anestezik), gözlem"],
       ["II (sistemik, hafif)", "Terleme, salivasyon, kusma, taşikardi, hipertansiyon, ajitasyon, priapizm", "Antivenom, semptomatik tedavi, monitörde izlem"],
       ["III (ağır)", "Kardiyojenik şok, pulmoner ödem, koma, nöbet", "Antivenom, yoğun bakım, inotrop (dobutamin), NIV veya entübasyon"],
       refs=["uzem", "litfltox"]),
    p("Türkiye'de Androctonus crassicauda'ya karşı üretilmiş monovalan akrep antivenomu bulunmaktadır; doz ve temin için UZEM'e danış [T]. Prazosin, adrenerjik fırtınaya bağlı hipertansiyon ve kardiyomiyopatide bazı ülkelerde kullanılmaktadır.", "uzem")),
  enteresan(
    "Yılan ısırıklarının yaklaşık dörtte biri 'kuru ısırık'tır, yani zehir enjekte edilmez; yine de her hasta gözlemlenmelidir çünkü bulgular saatler içinde gelişebilir.",
    "Akrep zehri sodyum kanallarını açık tutarak masif katekolamin ve asetilkolin salınımına yol açar; aynı hastada hem sempatik hem parasempatik bulgular görülebilir."),
  hatirlatma(
    "Turnike, kesme, emme, buz yok.",
    "Şişliği işaretle, izle.",
    "Yılanda orta-ağır = antivenom.",
    "Akrepte sistemik bulgu = antivenom.",
    "Adrenalin hazır."),
  sinav(
    "Engerek zehiri sitotoksik ve hemotoksiktir; koagülopati ve yerel doku hasarı yapar.",
    "Akrep zehirlenmesinin en ağır sonucu çocuklarda kardiyojenik şok ve pulmoner ödemdir."),
  pratik(
    "Yılanın fotoğrafını çekmek tür tanısına yardım eder ama yılanı yakalamaya çalışmak yeni ısırıklara yol açar.",
    "Antivenom miktarı hastanın yaşına değil zehrin miktarına göre belirlenir; çocuğa erişkin dozu verilir.",
    "Antivenom temininde UZEM 114 ve il sağlık müdürlüğü yardımcı olur."),
  vakalar(
    vaka("Kurgu vaka", "8 yaşında çocuk, Şanlıurfa, 1 saat önce ayağından akrep sokmuş. Ajite, terli, kusuyor, nabız 150/dk, KB 140/90, salivasyon.",
         "Derece ve tedavi?",
         "Derece II (sistemik bulgular). Akrep antivenomu (UZEM'e danışarak), monitörde izlem, analjezi; pulmoner ödem veya şok gelişirse yoğun bakım, dobutamin, ventilasyon desteği.")),
 ],
 [WHO_SNAKE, UZEM, LITFL, UTD("Snakebites worldwide: Management", "snakebite management")])

# ---------------------------------------------------------------- Arı sokması
konu("ari-sokmasi", "Arı ve eşek arısı sokması", CH, "Dünya Alerji Örgütü anafilaksi + LITFL",
 ["En sık ve en tehlikeli sonuç anafilaksidir: adrenalin 0,5 mg IM (çocukta 0,01 mg/kg, en çok 0,5 mg).",
  "İğneyi kazıyarak veya çekerek ama hızla çıkar; yöntemden çok hız önemlidir.",
  "Büyük yerel reaksiyon (> 10 cm, 24-48 saatte artan): soğuk uygulama, antihistaminik, gerekirse kısa süre steroid; antibiyotik çoğu zaman gerekmez.",
  "Çoklu sokma (erişkinde > 50-100, çocukta daha az): doğrudan zehir etkisi; rabdomiyoliz, hemoliz, akut böbrek hasarı, miyokard hasarı.",
  "Anafilaksi geçirenlere adrenalin oto-enjektörü ve alerji uzmanına sevk (venom immünoterapisi çok etkilidir)."],
 [
  B("tedavi", "Reaksiyon tipleri", 3,
    tb(["Reaksiyon", "Klinik", "Tedavi"],
       ["Yerel", "Ağrı, kızarıklık, şişlik (< 10 cm)", "Soğuk uygulama, analjezik"],
       ["Büyük yerel", "> 10 cm, 1-2 günde artar, 1 haftada geçer", "Antihistaminik, soğuk, kısa süre oral steroid"],
       ["Anafilaksi", "Ürtiker, anjiyoödem, bronkospazm, hipotansiyon", "Adrenalin IM, sıvı, oksijen (bkz. Anafilaksi)"],
       ["Çoklu sokma (toksik)", "Kusma, ishal, hipotansiyon; saatler-günler içinde rabdomiyoliz, hemoliz, böbrek hasarı", "Sıvı, idrar çıkışı izlemi, CK, kreatinin, tam kan; 24 saat izlem"],
       ["Geç", "Serum hastalığı, vaskülit, nöropati (nadir)", "Semptomatik"],
       refs=["litfltox"]),
    kutu("practice", "Kounis sendromu: anafilaksi ile birlikte akut koroner sendrom. Arı sokması sonrası göğüs ağrısında EKG çek; adrenalin kontrendike değildir ama dikkatli titre edilir.", refs=["litfltox"])),
  enteresan(
    "Bal arısı iğnesinde geri dönük çıkıntılar vardır ve zehir kesesiyle birlikte deride kalır; eşek arısı iğnesini geri çekip defalarca sokabilir.",
    "Venom immünoterapisi, böcek sokmasına bağlı sistemik reaksiyon riskini %50-60'tan %5'in altına indirebilir."),
  hatirlatma(
    "Anafilaksi = adrenalin IM.",
    "İğneyi hızla çıkar.",
    "Çoklu sokma: rabdomiyoliz izle.",
    "Oto-enjektör ve alerji sevki."),
  sinav(
    "Hymenoptera anafilaksisinde ilk tedavi adrenalin IM'dir; antihistaminik ve steroid yardımcıdır.",
    "Çoklu sokmada ölüm nedeni doğrudan toksik etki (hemoliz, rabdomiyoliz, böbrek yetmezliği) olabilir."),
  pratik(
    "Çok sayıda sokması olan, iyi görünen hastayı hemen taburcu etme; geç rabdomiyoliz ve hemoliz için laboratuvar ve izlem planla.",
    "Arıcılara ve ailelerine oto-enjektör kullanımını öğret."),
  vakalar(
    vaka("Kurgu vaka", "40 yaşında arıcı, 10 dakika önce boynundan arı sokmuş. Yaygın ürtiker, ses kısıklığı, KB 80/50.",
         "Tedavi?",
         "Anafilaksi: adrenalin 0,5 mg IM (uyluk dış yanı), 5 dakikada bir tekrar; sıvı bolusu, oksijen, havayolu izlemi. Taburculukta oto-enjektör ve alerji sevki.")),
 ],
 [LITFL, UTD("Bee, yellow jacket, wasp, and other Hymenoptera stings: Reaction types and acute management", "hymenoptera stings management")])

# ---------------------------------------------------------------- Lipid emülsiyon
konu("lipid-emulsiyon-tedavisi", "Lipid emülsiyon tedavisi", CH, "AACT 2016 + ASRA LAST",
 ["Kesin endikasyon: lokal anestezik sistemik toksisitesi (LAST), özellikle bupivakain.",
  "Diğer lipofilik ilaç zehirlenmelerinde (bupivakain dışı) yalnız diğer tedavilere dirençli, hayatı tehdit eden durumda kurtarma tedavisi olarak.",
  "Doz (%20): 1,5 mL/kg bolus 2-3 dakikada (≥ 70 kg'da 100 mL), sonra 0,25 mL/kg/dk infüzyon.",
  "LAST'ta KPR: adrenalin dozunu azalt (≤ 1 µg/kg); vazopressin, kalsiyum kanal blokeri, beta-bloker ve lokal anestezik verme.",
  "Laboratuvar testlerini bozar, pankreatit ve ECMO devresinde tıkanma yapabilir."],
 [
  B("last", "Lokal anestezik sistemik toksisitesi", 3,
    tb(["Evre", "Bulgular"],
       ["Erken nörolojik", "Ağız çevresinde uyuşma, metalik tat, kulak çınlaması, baş dönmesi, ajitasyon"],
       ["Ağır nörolojik", "Nöbet, koma"],
       ["Kardiyovasküler", "Hipertansiyon ve taşikardi, sonra bradikardi, geniş QRS, ventriküler aritmi, asistoli"],
       refs=["asralast"]),
    akis("LAST yönetimi",
         bas("Enjeksiyonu durdur, yardım çağır"),
         adim("Havayolu ve %100 oksijen; hiperventilasyon asidozu azaltır"),
         adim("Nöbet: benzodiazepin (hemodinamik bozuklukta propofolden kaçın)"),
         adim("Lipid emülsiyon %20: bolus + infüzyon"),
         karar("Kardiyak arrest?", "KPR, adrenalin ≤ 1 µg/kg; uzun KPR gerekebilir, ECMO düşün", "Hemodinami izlemi, en az 4-6 saat gözlem"),
         son("Lipid infüzyonunu hemodinami stabil olduktan sonra en az 10 dakika sürdür"),
         refs=["asralast", "ile16"]),
    formul("lipid", "Lipid emülsiyon %20 dozu",
           [gir("kg", "Vücut ağırlığı (yağsız)", "kg", 70, 3, 200, 1)],
           [cik("Bolus (1,5 mL/kg; ≥ 70 kg'da 100 mL)", "kg >= 70 ? 100 : 1.5*kg", "mL", 0),
            cik("İnfüzyon (0,25 mL/kg/dk)", "0.25*kg", "mL/dk", 1),
            cik("İlk 30 dakika üst sınırı (12 mL/kg)", "12*kg", "mL", 0)],
           note="Yanıt yoksa bolus 1-2 kez tekrarlanabilir ve infüzyon hızı iki katına çıkarılabilir. ASRA, ≥ 70 kg'da infüzyonu 200-250 mL'yi 15-20 dakikada vermek şeklinde de tanımlar.")),
  B("diger", "Diğer zehirlenmeler", 2,
    p("AACT 2016 önerilerine göre lipid emülsiyon bupivakain dışındaki zehirlenmelerde birinci basamak tedavi değildir. Amitriptilin, bupropion, kalsiyum kanal blokerleri, beta-blokerler gibi lipofilik ilaçlarda, diğer tedavilere dirençli kardiyak arrest veya şokta kurtarma tedavisi olarak düşünülebilir.", "ile16"),
    uyari("Lipid emülsiyon sonrası alınan kan örneklerinde glukoz, elektrolit ve karaciğer testleri lipemiden etkilenir; mümkünse örnekleri lipid vermeden önce al.", refs=["ile16"])),
  enteresan(
    "Lipid emülsiyonun etkisi başlangıçta 'lipid havuzu' teorisiyle açıklandı (lipofilik ilaç kanda yağ fazına çekilir); bugün ayrıca doğrudan kardiyotonik ve hızlı redistribüsyon etkileri olduğu düşünülüyor.",
    "Lipid emülsiyonun LAST'ta etkinliği ilk olarak 1998'de sıçan deneylerinde gösterildi; insanlarda ilk başarılı kullanım 2006'da bildirildi."),
  hatirlatma(
    "LAST = lipid.",
    "1,5 mL/kg bolus, 0,25 mL/kg/dk.",
    "KPR'de adrenalin ≤ 1 µg/kg.",
    "Diğer ilaçlarda yalnız kurtarma."),
  sinav(
    "LAST'ta vazopressin, kalsiyum kanal blokerleri, beta-blokerler ve lokal anestezikler (lidokain) kullanılmaz.",
    "Bupivakain kardiyotoksisitesi en yüksek lokal anesteziktir."),
  pratik(
    "Rejyonel blok yapılan her yerde lipid emülsiyon ve LAST kontrol listesi hazır bulunmalı.",
    "Lokal anestezik maksimum dozlarını önceden hesapla: lidokain 4,5 mg/kg (adrenalinli 7 mg/kg), bupivakain 2,5 mg/kg [T]."),
  vakalar(
    vaka("Kurgu vaka", "65 kg kadın, el ameliyatı için aksiller blok sırasında bupivakain sonrası metalik tat, ardından nöbet ve geniş QRS'li bradikardi.",
         "Tedavi?",
         "LAST. Enjeksiyonu durdur, oksijen, benzodiazepin, lipid %20: 100 mL bolus (yaklaşık 1,5 mL/kg) ve 16 mL/dk infüzyon; arrestte KPR ve düşük doz adrenalin, ECMO düşün.")),
 ],
 [LIPID, LAST, LITFL, UTD("Local anesthetic systemic toxicity", "local anesthetic systemic toxicity")])

# ---------------------------------------------------------------- Antidot listesi
konu("antidot-listesi", "Antidot listesi", CH, "LITFL + UZEM + ilgili konu kaynakları",
 ["Antidot zehirlenme tedavisinin yalnız bir parçasıdır; önce destek tedavisi.",
  "Bu liste erişkin başlangıç dozlarını özetler; ayrıntı ve hesaplayıcılar ilgili konu sayfalarındadır.",
  "Nadir antidotlar (fomepizol, digoksin-Fab, antivenom, hidroksokobalamin) her hastanede bulunmayabilir; UZEM (114) temin konusunda yardımcı olur.",
  "Fizostigmin Türkiye'de bulunmamaktadır.",
  "Dozları kullanmadan önce prospektüs ve kurum protokolüyle karşılaştır."],
 [
  B("liste", "Antidotlar", 6,
    tb(["Antidot", "Zehir", "Erişkin başlangıç dozu [T]"],
       ["N-asetilsistein", "Parasetamol", "200 mg/kg 4 saatte + 100 mg/kg 16 saatte (veya 3 torba rejimi)"],
       ["Nalokson", "Opioid", "0,04-0,4 mg IV, titre; apnede 0,4-2 mg; intranazal 4 mg"],
       ["Flumazenil", "Benzodiazepin (yalnız iyatrojenik, kullanmayan kişi)", "0,2 mg IV, 1 dakikada bir, en çok 1 mg"],
       ["Atropin", "Organofosfat, karbamat, muskarinik mantar, bradikardi", "1-3 mg IV, 5 dakikada bir iki katına"],
       ["Pralidoksim", "Organofosfat", "30 mg/kg IV, sonra 8 mg/kg/saat"],
       ["Fomepizol", "Metanol, etilen glikol", "15 mg/kg IV, sonra 10 mg/kg 12 saatte bir"],
       ["Etanol", "Metanol, etilen glikol (fomepizol yoksa)", "Hedef kan düzeyi 100-150 mg/dL"],
       ["Hidroksokobalamin", "Siyanür", "5 g IV 15 dakikada, tekrar 5 g"],
       ["Metilen mavisi", "Methemoglobinemi", "1-2 mg/kg IV 5 dakikada"],
       ["Desferrioksamin", "Demir", "15 mg/kg/saat IV"],
       ["Digoksin-Fab", "Digoksin, kardiyak glikozitler", "Kronik 1-2 flakon; akut 5-10 flakon; formülle hesapla"],
       ["Kalsiyum glukonat %10", "KKB, hiperkalemi, hidroflorik asit", "30 mL IV (kalsiyum klorür %10: 10 mL)"],
       ["Yüksek doz insülin", "KKB, beta-bloker", "1 U/kg bolus, 1-10 U/kg/saat + dekstroz"],
       ["Glukagon", "Beta-bloker", "5 mg IV (0,05 mg/kg), sonra 1-5 mg/saat"],
       ["Sodyum bikarbonat %8,4", "TCA, sodyum kanal blokerleri, salisilat", "1-2 mEq/kg IV bolus"],
       ["Lipid emülsiyon %20", "Lokal anestezik (LAST), dirençli lipofilik ilaç", "1,5 mL/kg bolus, 0,25 mL/kg/dk"],
       ["Oktreotid", "Sülfonilüre", "50 µg SC/IV 6 saatte bir"],
       ["Dekstroz", "Hipoglisemi (insülin, sülfonilüre)", "%50 50 mL veya %10 250 mL IV"],
       ["Piridoksin", "İzoniazid, giromitrin", "Alınan izoniazid gramı kadar gram (bilinmiyorsa 5 g IV)"],
       ["Tiamin", "Alkol, Wernicke, etilen glikol", "100-500 mg IV"],
       ["Folinik asit", "Metanol, metotreksat", "Metanolde 50 mg IV 6 saatte bir"],
       ["K vitamini", "Varfarin, süperwarfarin rodentisitler", "5-10 mg IV (yavaş)"],
       ["Protrombin kompleks konsantresi", "Varfarin, Xa inhibitörleri (andeksanet yoksa) kanaması", "25-50 U/kg (INR'ye göre)"],
       ["İdarusizumab", "Dabigatran", "5 g IV"],
       ["Protamin", "Heparin", "Son 2-3 saatte verilen her 100 U heparin için 1 mg (en çok 50 mg)"],
       ["Dantrolen", "Malign hipertermi, NMS (ağır)", "1-2,5 mg/kg IV"],
       ["Siproheptadin", "Serotonin sendromu", "12 mg PO, sonra 2 mg 2 saatte bir"],
       ["Biperiden", "Akut distoni", "2-5 mg IV/IM"],
       ["Silibinin", "Amatoksin", "5 mg/kg yükleme, 20 mg/kg/gün infüzyon"],
       ["Antivenom", "Yılan, akrep", "Ürüne göre; UZEM'e danış"],
       ["Botulinum antitoksini", "Botulizm", "Sağlık Bakanlığı aracılığıyla; UZEM ve il sağlık müdürlüğü"],
       ["BAL, DMSA (süksimer)", "Arsenik, kurşun, cıva", "Toksikoloji danışmasıyla"],
       refs=["litfltox", "uzem"])),
  enteresan(
    "Gerçek anlamda 'antidot' olan ilaç sayısı sınırlıdır; zehirlenmelerin büyük çoğunluğunda hasta yalnız iyi destek tedavisiyle iyileşir.",
    "Hidroksokobalamin aslında B12 vitamininin bir formudur; siyanürü bağlayarak idrarla atılan zararsız siyanokobalamine dönüştürür."),
  hatirlatma(
    "Önce destek tedavisi.",
    "Nadir antidotlar: UZEM 114.",
    "Dozu prospektüsle doğrula."),
  sinav(
    "Antidot-zehir eşleştirmeleri: NAC-parasetamol, fomepizol-metanol/EG, hidroksokobalamin-siyanür, metilen mavisi-methemoglobin, desferrioksamin-demir, oktreotid-sülfonilüre, piridoksin-izoniazid.",
    "Flumazenil ve fizostigmin TCA zehirlenmesinde kontrendikedir."),
  pratik(
    "Acil servisinde hangi antidotların bulunduğunu ve nerede durduğunu önceden öğren; eksikleri eczaneyle planla.",
    "İzoniazid zehirlenmesinde nöbet benzodiazepine yanıt vermeyebilir; piridoksin ver."),
  vakalar(
    vaka("Kurgu vaka", "Tüberküloz tedavisi alan 25 yaşında kadın, bilinmeyen sayıda izoniazid tablet almış. Tekrarlayan nöbet, diazepama yanıtsız, pH 6,95.",
         "Antidot?",
         "Piridoksin: alınan miktar bilinmediği için 5 g IV (nöbet sürüyorsa tekrarlanabilir); benzodiazepinle birlikte. Asidoz için destek, havayolu.")),
 ],
 [LITFL, UZEM, UTD("General approach to drug poisoning in adults", "antidote poisoning")])

from yazim import *
from kaynakca import UTD
from kaynakca_kardiyo import *

CH = "kardiyovaskuler"

# ---------------------------------------------------------------- Endokardit
konu("endokardit", "Endokardit", CH, "ESC 2023 Endokardit + Duke-ISCVID 2023",
 ["Ateş + yeni üfürüm, emboli, risk faktörü (protez kapak, IV ilaç kullanımı, önceki endokardit, kalıcı cihaz) = endokardit düşün.",
  "Antibiyotikten önce farklı yerlerden en az 3 set kan kültürü.",
  "Tanı: modifiye Duke (ESC 2023) / Duke-ISCVID ölçütleri; TTE, gerekirse TÖE, PET-BT ve kalp BT.",
  "Ampirik tedavi, kapak türüne ve toplumdan/hastaneden kazanılmaya göre seçilir (aşağıda).",
  "Acil cerrahi endikasyonları: kapak yetersizliğine bağlı KY, kontrol edilemeyen enfeksiyon (apse, psödoanevrizma), büyük vejetasyonla emboli riski."],
 [
  B("tani", "Tanı", 3,
    tb(["Majör ölçüt", "Ayrıntı"],
       ["Mikrobiyoloji", "İki ayrı kültürde tipik mikroorganizma (S. aureus, viridans streptokok, S. gallolyticus, HACEK, E. faecalis) ya da sürekli bakteriyemi; Coxiella seroloji pozitifliği"],
       ["Görüntüleme", "Ekoda vejetasyon, apse, psödoanevrizma, fistül, yeni protez kapak ayrışması; PET-BT'de protez çevresi tutulum"],
       refs=["esc23ie"]),
    tb(["Minör ölçüt", ""],
       ["Yatkınlık: kalp hastalığı veya IV ilaç kullanımı", ""],
       ["Ateş > 38 °C", ""],
       ["Vasküler olaylar: emboli, mikotik anevrizma, intrakraniyal kanama, Janeway lezyonları, konjonktival kanama", ""],
       ["İmmünolojik olaylar: glomerülonefrit, Osler nodülleri, Roth lekeleri, romatoid faktör", ""],
       ["Majör ölçütü karşılamayan mikrobiyolojik kanıt", ""],
       refs=["esc23ie"]),
    p("Kesin tanı: 2 majör ya da 1 majör + 3 minör ya da 5 minör. Olası tanı: 1 majör + 1 minör ya da 3 minör.", "esc23ie")),
  B("tedavi", "Ampirik tedavi", 3,
    tb(["Durum", "Ampirik rejim (ESC, erişkin, normal böbrek)"],
       ["Toplum kökenli doğal kapak veya geç protez kapak (≥ 12 ay)", "Ampisilin 12 g/gün (4-6 doz) + (flu)kloksasilin 12 g/gün (4-6 doz) + gentamisin 3 mg/kg/gün tek doz [T]"],
       ["Penisilin alerjisi", "Vankomisin 30 mg/kg/gün (2 doz) + gentamisin 3 mg/kg/gün [T]"],
       ["Erken protez kapak (< 12 ay) veya sağlık bakımı ilişkili", "Vankomisin 30 mg/kg/gün + gentamisin 3 mg/kg/gün + rifampisin 900-1200 mg/gün (2-3 doz) [T]"],
       refs=["esc23ie"]),
    uyari("Gentamisin dozlarını ve vankomisin hedef düzeylerini klinik mikrobiyoloji ve böbrek fonksiyonuna göre ayarla; ampirik rejimler yerel direnç verisine göre değişebilir.")),
  enteresan(
    "Streptococcus gallolyticus (eski adıyla S. bovis) endokarditi saptanan hastada kolonoskopi yapılmalı: kolorektal tümörle güçlü ilişkisi var.",
    "IV ilaç kullananlarda endokardit en sık triküspit kapakta görülür ve septik pulmoner emboliler (çok sayıda periferik nodül) ile gelir."),
  hatirlatma(
    "Antibiyotikten önce 3 set kültür.",
    "Duke: 2 majör / 1 majör + 3 minör / 5 minör.",
    "Protez kapak + ateş = endokardit dışlanana kadar.",
    "S. gallolyticus = kolonoskopi."),
  sinav(
    "Kültür negatif endokardit: önceki antibiyotik, Coxiella, Bartonella, Brucella, HACEK, Tropheryma whipplei.",
    "Janeway lezyonları ağrısız (emboli), Osler nodülleri ağrılı (immünolojik).",
    "S. aureus bakteriyemisi her zaman eko gerektirir."),
  pratik(
    "Septik görünen hastada kültürleri hızla al ama antibiyotiği geciktirme; stabil hastada kültür sonucu beklenebilir.",
    "Ateşli IV ilaç kullanıcısında akciğer BT'sinde çoklu nodül, triküspit endokardit lehinedir.",
    "Nörolojik defisitli endokardit hastasında trombolitik verme (mikotik anevrizma, kanama)."),
  vakalar(
    vaka("Kurgu vaka", "35 yaşında, IV madde kullanan erkek; 1 haftadır ateş, öksürük. Triküspit odakta yeni sistolik üfürüm, BT'de iki akciğerde çok sayıda periferik nodül.",
         "Ne düşünür, ne yaparsın?",
         "Sağ kalp (triküspit) endokarditi ve septik pulmoner emboliler. 3 set kan kültürü, eko, ampirik vankomisin + gentamisin (MRSA riski) [T]; enfeksiyon hastalıkları ve kalp cerrahisi ile birlikte izlem.")),
  degisiklik(
    degisim("2023", "2015 ESC modifiye Duke ölçütleri.",
            "ESC 2023: BT ve PET-BT görüntülemesi majör ölçütlere eklendi; Duke-ISCVID 2023 ayrıca güncellendi.", refs=["esc23ie"])),
 ],
 [ESC_IE, UTD("Antimicrobial therapy of left-sided native valve endocarditis", "infective endocarditis empiric therapy")])

# ---------------------------------------------------------------- Akut kapak acilleri
konu("akut-kapak-acilleri", "Akut kapak acilleri", CH, "ESC/EACTS 2025 Kapak hastalıkları",
 ["Akut mitral yetersizliği (papiller kas rüptürü, kordal kopma, endokardit): ani pulmoner ödem ve şok; üfürüm sessiz olabilir.",
  "Akut aort yetersizliği (diseksiyon, endokardit): kardiyojenik şok; acil cerrahi. İntraaortik balon pompası kontrendike.",
  "Ağır aort darlığı: ön yüke bağımlı; nitrat, vazodilatör ve aşırı diürezden kaçın.",
  "Protez kapak trombozu: yeni dispne, emboli, metalik kapak sesinin kaybolması; acil eko ve kardiyak cerrahi.",
  "Mitral darlığı + AF: hız kontrolü (diyastolik doluşu uzat) ve antikoagülan (varfarin)."],
 [
  B("tablolar", "Tablolar ve yaklaşım", 4,
    tb(["Tablo", "Bulgular", "Acil yaklaşım"],
       ["Akut MY", "MI sonrası 2-7. gün ani KY; hiperdinamik sol ventrikül", "Ard yük azaltma (nitroprussid/nitrat, KB izin verirse), IABP, acil cerrahi"],
       ["Akut AY", "Diyastolik üfürüm kısa veya duyulmaz, nabız basıncı dar olabilir", "Taşikardiyi koru (bradikardi zararlı), inotrop/vazodilatör; acil cerrahi. IABP kontrendike"],
       ["Ağır AS dekompansasyonu", "Senkop, angina, KY; sistolik ejeksiyon üfürümü", "Dikkatli sıvı, fenilefrin/noradrenalin; nitrat ve hızlı diürezden kaçın; TAVI/balon valvüloplasti"],
       ["Mitral darlığı", "Gebelik, AF ile ani pulmoner ödem", "Beta-bloker ile hız kontrolü; diüretik; antikoagülan"],
       ["Protez kapak trombozu", "Emboli, KY, kapak sesinin azalması", "Heparin, acil cerrahi; cerrahi riski yüksekse fibrinolitik [T]"],
       ["Protez kapak endokarditi", "Ateş, yeni üfürüm, AV blok (apse)", "Kültür, TÖE, kalp cerrahisi"],
       refs=["esc25vhd"])),
  enteresan(
    "Papiller kas rüptüründe üfürüm çoğu zaman yumuşak ve kısa ya da hiç duyulmaz; çünkü sol atriyum basıncı hızla ventrikül basıncına yaklaşır. 'Sessiz' akut MY'yi ancak eko gösterir.",
    "Posteromedial papiller kas tek koroner (genellikle sağ koroner veya sirkumfleks) ile beslendiği için inferior MI sonrası daha sık rüptüre olur."),
  hatirlatma(
    "Akut AY: IABP yok, bradikardi yok.",
    "Ağır AS: ön yük bağımlı, nitrat yok.",
    "MI sonrası ani ödem + yeni üfürüm = papiller kas veya VSD.",
    "Mekanik kapak = varfarin, DOAK yok."),
  sinav(
    "Ağır AS üçlüsü: angina, senkop, KY.",
    "Akut AY'de Austin Flint üfürümü ve geniş nabız basıncı kronik AY'ye göre daha az belirgindir.",
    "MI sonrası VSD ile papiller kas rüptürü ayrımı: ekoda şant, sağ kalpte O2 basamaklanması."),
  pratik(
    "Ağır AS'li hastada sedasyon ve entübasyonda hipotansiyon ölümcül olabilir: vazopresör hazır, düşük doz indüksiyon.",
    "Mekanik kapaklı hastada INR'yi ve kapak tipini sor; kanamada antikoagülanı tersine çevirmek kapak trombozu riskini artırır, kardiyolojiyle birlikte karar ver.",
    "Yeni başlayan AF + pulmoner ödem + diyastolik rulman: mitral darlığını düşün."),
  vakalar(
    vaka("Kurgu vaka", "3 gün önce inferior MI geçiren 70 yaşında kadın, ani nefes darlığı ve hipotansiyon. Akciğerlerde yaygın raller, yumuşak sistolik üfürüm. Ekoda hiperdinamik sol ventrikül, mitral yaprakta çırpınma.",
         "Tanı ve yönetim?",
         "Papiller kas rüptürüne bağlı akut mitral yetersizliği. Ard yük azaltma (KB izin verirse nitrat/nitroprussid), inotrop, IABP veya mekanik destek, acil kalp cerrahisi.")),
 ],
 [ESC_VHD, UTD("Acute mitral regurgitation in adults", "acute valvular emergencies")])

# ---------------------------------------------------------------- Ani kardiyak ölüm sendromları
konu("ani-kardiyak-olum-sendromlari-brugada-uzun-qt-hcm-wpw", "Ani kardiyak ölüm sendromları (Brugada, uzun QT, HCM, WPW)", CH, "ESC 2022 Ventriküler aritmiler",
 ["Genç hastada senkop + anormal EKG = kalıtsal aritmi sendromu düşün.",
  "Brugada: V1-V2'de coved (tip 1) ST yükselmesi; ateşi düşür, tetikleyici ilaçlardan kaçın.",
  "Uzun QT: QTc ≥ 480 ms (ESC tanı eşiği) ya da ≥ 460 ms + senkop; ≥ 500 ms yüksek risk. Torsades'te magnezyum.",
  "HCM: dinamik çıkış yolu darlığında sıvı ver, vazodilatör ve inotroptan kaçın; beta-bloker ve fenilefrin.",
  "WPW: kısa PR + delta dalgası; AF ile gelirse AV düğüm blokeri verme."],
 [
  B("sendromlar", "Sendromlar", 4,
    tb(["Sendrom", "EKG", "Acil yaklaşım"],
       ["Brugada", "V1-V2'de ≥ 2 mm coved ST yükselmesi + negatif T (tip 1); ateş veya ilaçla ortaya çıkabilir", "Ateşi düşür, sodyum kanal blokerlerinden kaçın (brugadadrugs.org); elektriksel fırtınada izoproterenol veya kinidin"],
       ["Uzun QT", "QTc uzun, T dalgası çentikli/geniş", "QT uzatan ilaçları kes, K ve Mg'yi yükselt, beta-bloker (propranolol, nadolol); torsades'te magnezyum"],
       ["Kısa QT", "QTc ≤ 320-360 ms, sivri T", "ICD değerlendirmesi"],
       ["HCM", "Sol ventrikül hipertrofisi, derin septal Q, dev negatif T (apikal)", "Dinamik LVOT obstrüksiyonu: sıvı, beta-bloker, fenilefrin; nitrat, diüretik, inotrop yok"],
       ["WPW", "Kısa PR (< 120 ms), delta dalgası, geniş QRS", "AF + WPW: kardiyoversiyon veya prokainamid; AV düğüm blokeri yok"],
       ["ARVC", "V1-V3'te T negatifliği, epsilon dalgası; sol dal bloğu morfolojili VT", "VT tedavisi, efor kısıtlaması"],
       ["CPVT", "İstirahat EKG normal; eforla bidireksiyonel VT", "Beta-bloker, flekainid"],
       refs=["esc22va"]),
    formul("qtc", "QTc hesaplama",
           [gir("qt", "QT", "ms", 440, 200, 700, 10), gir("hr", "Kalp hızı", "/dk", 75, 30, 200, 1)],
           [cik("RR", "60/hr", "sn", 2), cik("QTc (Bazett)", "qt / sqrt(60/hr)", "ms", 0), cik("QTc (Fridericia)", "qt / pow(60/hr, 1/3)", "ms", 0)],
           note="Bazett yüksek hızda QTc'yi olduğundan uzun gösterir; taşikardide Fridericia daha doğru."),
    ornek("QT 440 ms, kalp hızı 100/dk.",
          ["RR = 60/100 = 0,6 sn", "Bazett: 440 / √0,6 = 440 / 0,775 = 568 ms", "Fridericia: 440 / ∛0,6 = 440 / 0,843 = 522 ms"],
          "Her iki formülde de belirgin uzun QTc (> 500 ms): torsades riski yüksek, QT uzatan ilaçları kes.")),
  enteresan(
    "Brugada paterni ateş sırasında ortaya çıkabilir; ateşli bir genç hastada ani ölüm aile öyküsü varsa ateşi agresif düşürmek önleyici tedavidir.",
    "Uzun QT tip 1'de yüzme, tip 2'de ani ses (alarm saati), tip 3'te uyku sırasında aritmi tetiklenir."),
  hatirlatma(
    "Senkop + anormal EKG + aile öyküsü = yatır.",
    "Brugada = ateşi düşür.",
    "QTc ≥ 500 ms = yüksek risk.",
    "HCM: sıvı + beta-bloker + fenilefrin.",
    "WPW + AF: AV düğüm blokeri yok."),
  sinav(
    "Brugada'da SCN5A mutasyonu; sodyum kanal blokerleri (prokainamid, flekainid) tanısal testte kullanılır.",
    "HCM, genç sporcularda ani ölümün en sık nedenlerinden biridir.",
    "Uzun QT'de torsades tedavisi magnezyum; dirençliyse hız artırma (pacing/izoproterenol).",
    "Epsilon dalgası ARVC'ye özgüdür."),
  pratik(
    "QT'yi derivasyon II veya V5'ten, T dalgasının sonunu teğet yöntemiyle ölç; makinenin otomatik QTc'sine güvenme.",
    "QT uzatan ilaçlar listesi için crediblemeds.org'a bak.",
    "HCM'de dinamik obstrüksiyonu hipovolemi, taşikardi ve vazodilatasyon kötüleştirir; bu hastaya 'kalp yetmezliği' diye nitrat-diüretik vermek tabloyu ağırlaştırır."),
  vakalar(
    vaka("Kurgu vaka", "17 yaşında kız, havuzda yüzerken bayılıyor. Kardeşi 15 yaşında ani ölmüş. EKG'de QT 480 ms, hız 70/dk.",
         "QTc ve tanı?",
         "RR = 0,857 sn; Bazett QTc = 480 / 0,926 ≈ 518 ms. Yüzmeyle tetiklenen senkop + aile öyküsü: uzun QT tip 1. Monitörize yatış, K ve Mg kontrolü, QT uzatan ilaçlardan kaçınma, beta-bloker; elektrofizyoloji ve genetik.")),
 ],
 [ESC_VA, UTD("Congenital long QT syndrome: Diagnosis", "inherited arrhythmia syndromes sudden cardiac death")])

# ---------------------------------------------------------------- Periferik arter oklüzyonu
konu("periferik-arter-okluzyonu", "Periferik arter oklüzyonu", CH, "ESC 2024 Periferik arter ve aort + ESVS 2020 ALI",
 ["Akut ekstremite iskemisi: 6P (ağrı, solukluk, nabızsızlık, parestezi, paralizi, soğukluk).",
  "Nedenler: emboli (çoğunlukla AF), in situ tromboz (önceki periferik arter hastalığı), diseksiyon, travma.",
  "Hemen UFH bolus ve infüzyon (kontrendikasyon yoksa); damar cerrahisi ile Rutherford sınıfına göre revaskülarizasyon.",
  "Duyu kaybı ve kas güçsüzlüğü (Rutherford IIb) acil revaskülarizasyon gerektirir; III geri dönüşsüz.",
  "Revaskülarizasyon sonrası kompartman sendromu ve reperfüzyon hasarı (hiperkalemi, rabdomiyoliz) için izle."],
 [
  B("siniflama", "Rutherford sınıflaması", 2,
    tb(["Sınıf", "Bulgular ve yaklaşım"],
       ["I (yaşayabilir)", "Duyu ve motor normal; Doppler arter ve ven sesi var. Acil görüntüleme, saatler içinde revaskülarizasyon."],
       ["IIa (sınırda tehdit)", "Ayak parmaklarında hafif duyu kaybı, motor normal; arter sesi çoğunlukla yok. Hızlı revaskülarizasyon."],
       ["IIb (acil tehdit)", "Ayak parmaklarının ötesinde duyu kaybı ve istirahat ağrısı, hafif-orta güçsüzlük. Acil revaskülarizasyon."],
       ["III (geri dönüşsüz)", "Derin duyu kaybı, paralizi, kas rijiditesi; arter ve ven sesi yok. Amputasyon."],
       refs=["esvs2020", "esc24aort"])),
  B("tedavi", "Tedavi", 2,
    ol("Damar cerrahisini hemen ara.",
       "UFH: yaklaşık 5000 Ü ya da 80 Ü/kg IV bolus, ardından 18 Ü/kg/saat infüzyon, aPTT hedefli [T].",
       "Analjezi; ekstremiteyi ısıtma veya yükseltme.",
       "Görüntüleme: BT anjiyografi (IIb'de görüntüleme revaskülarizasyonu geciktirmemeli).",
       "Revaskülarizasyon: embolektomi, kateter yönlendirmeli tromboliz, by-pass; kaynağı ara (eko, EKG: AF).",
       refs=["esvs2020", "esc24aort"])),
  enteresan(
    "Emboliye bağlı iskemi genellikle daha ani ve şiddetlidir; çünkü önceden gelişmiş kollateral dolaşım yoktur. Kronik periferik arter hastalığında gelişen trombozda bulgular daha sinsi olabilir.",
    "Nabızsızlık yanıltıcıdır: kronik hastalıkta karşı bacakta da nabız alınamayabilir; karşı bacağı mutlaka karşılaştır."),
  hatirlatma(
    "6P.",
    "Önce heparin, sonra görüntüleme.",
    "IIb = acil revaskülarizasyon; III = amputasyon.",
    "Reperfüzyon sonrası kompartman ve hiperkalemi."),
  sinav(
    "En erken bulgu ağrı ve parestezi; paralizi geç ve kötü prognoz bulgusudur.",
    "Akut ekstremite iskemisinin en sık emboli kaynağı sol atriyumdur (AF).",
    "Mavi parmak sendromu: ateroemboli; nabızlar alınabilir."),
  pratik(
    "El Doppler'i ile ayak bileği-kol indeksi ölç: < 0,9 periferik arter hastalığı.",
    "Kateterizasyon sonrası femoral psödoanevrizma veya diseksiyon da akut iskemi yapabilir; giriş yerine bak.",
    "Eskizden kaçın: 'soğuk bacak' şikâyetiyle gelen yaşlıda nabız muayenesi yapılmazsa tanı saatlerce gecikebilir."),
  vakalar(
    vaka("Kurgu vaka", "80 yaşında kadın, antikoagülan kullanmayan AF. Sağ bacakta 3 saattir ani ağrı, soğukluk; ayak parmaklarının ötesinde duyu kaybı, ayak bileği dorsifleksiyonu zayıf. Arter Doppler sesi yok.",
         "Sınıf ve yönetim?",
         "Rutherford IIb (acil tehdit). UFH bolus + infüzyon, analjezi, acil damar cerrahisi (embolektomi). Revaskülarizasyon sonrası kompartman, potasyum ve CK izle; uzun dönem antikoagülan.")),
 ],
 [ESC_AORT,
  K("esvs2020", "ESVS 2020 Clinical Practice Guidelines on the Management of Acute Limb Ischaemia", "Björck M, et al.", "Eur J Vasc Endovasc Surg. 2020;59(2):173-218", 2020, "guideline", "open-nc", "https://pubmed.ncbi.nlm.nih.gov/31899099/"),
  UTD("Acute arterial occlusion of the lower extremities (acute limb ischemia)", "acute limb ischemia")])

# ---------------------------------------------------------------- DVT
konu("dvt", "DVT", CH, "ESVS 2021 Venöz tromboz + ASH 2020",
 ["Klinik olasılık: Wells DVT skoru; olası değilse D-dimer, olasıysa doğrudan ultrason.",
  "Yaşa göre D-dimer eşiği: > 50 yaşta yaş × 10 ng/mL (FEU).",
  "Tanı: proksimal iki nokta veya tüm bacak kompresyon ultrasonu.",
  "Tedavi: DOAK ilk tercih (rivaroksaban veya apiksaban yükleme ile); aktif kanserde DOAK veya DMAH; ağır böbrek yetmezliğinde UFH/varfarin.",
  "Çoğu hasta ayaktan tedavi edilir; masif iliofemoral DVT veya phlegmasia cerulea dolens'te girişimsel tedavi."],
 [
  B("tani", "Tanı", 3,
    skor("wells-dvt", "Wells DVT skoru",
         [("Aktif kanser (son 6 ay tedavi veya palyatif)", 1), ("Paralizi, parezi veya bacakta yakın zamanda alçı", 1),
          ("3 günden uzun yatak istirahati veya son 12 haftada büyük cerrahi", 1), ("Derin ven trasesi boyunca hassasiyet", 1),
          ("Tüm bacakta şişlik", 1), ("Baldır çevresi karşı taraftan > 3 cm fazla", 1), ("Yalnız semptomlu bacakta gode bırakan ödem", 1),
          ("Yüzeyel kollateral venler (varis değil)", 1), ("Önceden belgelenmiş DVT", 1), ("Alternatif tanı en az DVT kadar olası", -2)],
         [(None, 1, "DVT olası değil (≤ 1)", "low", "D-dimer; negatifse DVT dışlanır"),
          (2, None, "DVT olası (≥ 2)", "high", "Kompresyon ultrasonu")]),
    formul("ddimer-yas", "Yaşa göre D-dimer eşiği",
           [gir("yas", "Yaş", "yıl", 72, 18, 110, 1)],
           [cik("Eşik", "yas>50 ? yas*10 : 500", "ng/mL (FEU)", 0)],
           note="Yalnızca FEU birimli testlerde. DDU biriminde eşik yarıdır. Klinik olasılığı yüksek hastada D-dimer kullanılmaz."),
    p("Tek bir kompresyon ultrasonu negatif ama klinik olasılık yüksekse 5-7 gün sonra tekrar ya da tüm bacak ultrasonu.", "esvs2021")),
  B("tedavi", "Tedavi", 3,
    tb(["İlaç", "Doz"],
       ["Rivaroksaban", "15 mg × 2/gün, 21 gün; sonra 20 mg × 1/gün (yemekle)"],
       ["Apiksaban", "10 mg × 2/gün, 7 gün; sonra 5 mg × 2/gün"],
       ["Edoksaban / dabigatran", "En az 5 gün parenteral antikoagülan sonrası: edoksaban 60 mg × 1 (≤ 60 kg veya CrCl 15-50: 30 mg), dabigatran 150 mg × 2"],
       ["Enoksaparin", "1 mg/kg SC × 2/gün ya da 1,5 mg/kg × 1/gün; CrCl < 30: 1 mg/kg × 1/gün"],
       ["UFH", "80 Ü/kg bolus + 18 Ü/kg/saat (ağır böbrek yetmezliği, tromboliz adayı) [T]"],
       refs=["esvs2021", "ash2020"]),
    li("Süre: provoke DVT (geçici risk) 3 ay; provoke olmayan veya kalıcı riskte uzun süreli tedavi düşün.",
       "İzole distal (baldır) DVT: semptomlu veya yüksek riskte tedavi; aksi halde 1-2 hafta sonra ultrason tekrarı.",
       "Phlegmasia cerulea dolens (mor, ödemli, ağrılı bacak, iskemi): acil damar cerrahisi, kateter yönlendirmeli tromboliz.",
       refs=["esvs2021"])),
  enteresan(
    "Yaşa göre ayarlanmış D-dimer eşiği (ADJUST-PE, PE için geliştirildi) yaşlılarda gereksiz görüntülemeyi belirgin azaltıyor; DVT'de de benzer şekilde kullanılıyor.",
    "Üst ekstremite DVT'lerinin çoğu kateter, kalp pili ya da kanserle ilişkili; efora bağlı olan (Paget-Schroetter) genç sporcularda görülür."),
  hatirlatma(
    "Wells ≤ 1 + D-dimer negatif = dışla.",
    "Yaş > 50: D-dimer eşiği yaş × 10.",
    "Rivaroksaban 15 × 2 (21 gün) → 20 × 1.",
    "Apiksaban 10 × 2 (7 gün) → 5 × 2."),
  sinav(
    "Gebelikte DVT tedavisi DMAH; DOAK ve varfarin kullanılmaz.",
    "Antifosfolipid sendromunda (özellikle üçlü pozitif) DOAK yerine varfarin.",
    "Homans bulgusu güvenilir değildir."),
  pratik(
    "Taburcu ederken: ilk doz acilde, reçete ve yükleme dozu süresi açıkça yazılı, böbrek fonksiyonu ve kilo kontrolü.",
    "Kanser taraması rutin değil; yaşa uygun taramaları ve muayeneyi yap.",
    "DOAK başlamadan önce etkileşimlere bak: rifampisin, karbamazepin, azol antifungaller."),
  vakalar(
    vaka("Kurgu vaka", "68 yaşında erkek, diz protezi ameliyatından 3 hafta sonra sol baldırda şişlik ve ağrı. Baldır farkı 4 cm, gode bırakan ödem, cerrahi öyküsü.",
         "Wells skoru ve sonraki adım?",
         "Cerrahi (1) + baldır farkı (1) + gode ödem (1) + derin ven hassasiyeti varsa (1): ≥ 2, DVT olası. Doğrudan kompresyon ultrasonu; DVT varsa provoke DVT için 3 ay DOAK (örneğin rivaroksaban 15 mg × 2, 21 gün).")),
 ],
 [K("esvs2021", "ESVS 2021 Clinical Practice Guidelines on the Management of Venous Thrombosis", "Kakkos SK, et al.", "Eur J Vasc Endovasc Surg. 2021;61(1):9-82", 2021, "guideline", "open-nc", "https://pubmed.ncbi.nlm.nih.gov/33334670/"),
  K("ash2020", "American Society of Hematology 2020 guidelines for management of venous thromboembolism: treatment of DVT and PE", "Ortel TL, et al.", "Blood Adv. 2020;4(19):4693-4738", 2020, "guideline", "open-nc", "https://pubmed.ncbi.nlm.nih.gov/33007077/"),
  UTD("Overview of the treatment of lower extremity deep vein thrombosis", "deep vein thrombosis treatment")])

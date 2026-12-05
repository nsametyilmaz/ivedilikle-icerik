from yazim import *
from kaynakca import UTD
from kaynakca_psi import *

CH = "psikiyatri-ve-davranis"

# ---------------------------------------------------------------- Madde kullanım bozukluğu
konu("madde-kullanim-bozuklugu", "Madde kullanım bozukluğu", CH, "D'Onofrio 2015 (JAMA) + ASAM",
 ["Acil servis, madde kullanım bozukluğu olan kişiyle sağlık sisteminin çoğu zaman tek temas noktasıdır; kısa müdahale ve yönlendirme fark yaratır.",
  "Opioid kullanım bozukluğunda acilde başlanan buprenorfin, tedaviye bağlanmayı belirgin artırır (RKÇ).",
  "Buprenorfin, orta yoksunluk (COWS ≥ 8-12) varken başlanır; erken verilirse yoksunluğu tetikler.",
  "Yüksek riskli kullanıcıya ve yakınlarına nalokson ve aşırı doz eğitimi; damar içi kullananda HIV, HBV, HCV testi ve aşılar.",
  "Türkiye'de buprenorfin-nalokson reçetesi kısıtlıdır (yetkili merkez/AMATEM); yerel düzenlemeye göre yönlendir [T]."],
 [
  B("bup", "Opioid yoksunluğu ve buprenorfin", 3,
    tb(["Adım", "Ayrıntı"],
       ["Değerlendirme", "Son kullanım (kısa etkili > 12 saat, metadon > 24-72 saat), COWS skoru"],
       ["Başlangıç", "COWS ≥ 8-12: buprenorfin 4-8 mg dil altı"],
       ["Değerlendirme", "30-60 dk sonra; gerekirse 4-8 mg daha (ilk gün 16-24 mg'a kadar)"],
       ["Yönlendirme", "Bağımlılık merkezi; reçete düzenlemesi"],
       ["Buprenorfin yoksa", "Belirti tedavisi: klonidin, ondansetron, loperamid, NSAİİ"],
       refs=["bupds15"]),
    tb(["Madde", "Acil sorun"],
       ["Opioid", "Solunum depresyonu (nalokson), yoksunluk"],
       ["Alkol", "Yoksunluk, Wernicke"],
       ["Benzodiazepin", "Yoksunluk nöbetleri; ani kesme"],
       ["Stimülan (kokain, amfetamin)", "Ajitasyon, hipertermi, AKS, inme"],
       ["Sentetik kannabinoid ('bonzai')", "Ajitasyon, psikoz, nöbet, AKI"],
       refs=["bupds15"])),
  enteresan(
    "D'Onofrio ve arkadaşlarının 2015 çalışmasında acilde buprenorfin başlanan hastaların %78'i 30. günde tedavideyken, yalnız yönlendirme yapılanlarda bu oran %37'ydi."),
  hatirlatma(
    "Kısa müdahale ve yönlendirme.",
    "COWS ≥ 8-12'de buprenorfin.",
    "Nalokson ver.",
    "Damar içi kullanımda testler."),
  sinav(
    "Buprenorfin kısmi µ agonisttir; tavan etkisi nedeniyle solunum depresyonu riski düşüktür.",
    "Erken buprenorfin 'tetiklenmiş yoksunluk' yapar."),
  pratik(
    "Damgalayıcı dil kullanma: 'bağımlı' yerine 'madde kullanım bozukluğu olan kişi'.",
    "Aşırı doz sonrası taburcu edilen hastaya nalokson ve sosyal destek bilgisi ver."),
  vakalar(
    vaka("Kurgu vaka", "28 yaşında eroin kullanan erkek, son kullanım 18 saat önce; esneme, rinore, midriyazis, kas ağrısı, kusma; COWS 14. Tedavi istiyor.",
         "Yaklaşım?",
         "Orta yoksunluk: buprenorfin 4-8 mg dil altı, 1 saat sonra değerlendir; bağımlılık merkezine yönlendir, nalokson eğitimi, HIV/HBV/HCV testleri.")),
 ],
 [BUP_ED, UTD("Opioid use disorder: Pharmacologic management", "emergency department buprenorphine")])

# ---------------------------------------------------------------- Panik atak
konu("panik-atak", "Panik atak", CH, "NICE CG113",
 ["Ani başlayan, dakikalar içinde zirve yapan yoğun korku: çarpıntı, göğüs ağrısı, nefes darlığı, terleme, titreme, parestezi, ölüm korkusu.",
  "Panik atak bir dışlama tanısıdır: AKS, PE, aritmi (SVT), hipoglisemi, tirotoksikoz, astım, zehirlenme ve yoksunluğu yaş ve risk faktörlerine göre dışla.",
  "Acil tedavi: sakin ortam, güvence, nefes egzersizi; şiddetli atakta kısa süreli benzodiazepin (lorazepam 1 mg) düşünülebilir.",
  "Uzun süreli tedavi: bilişsel davranışçı terapi ve SSRI; benzodiazepin reçetesi uzun süreli önerilmez.",
  "Hiperventilasyonda kâğıt torbaya soluma önerilmez (hipoksi riski)."],
 [
  B("ayirici", "Dikkat edilecek ayırıcı tanılar", 2,
    tb(["Durum", "İpucu"],
       ["AKS", "Risk faktörleri, eforla ilişki, EKG ve troponin"],
       ["PE", "Hipoksi, taşikardi, risk faktörleri"],
       ["SVT", "Ani başlayıp ani biten çarpıntı, EKG"],
       ["Hipertiroidi", "Kilo kaybı, sıcak intoleransı, tremor"],
       ["Hipoglisemi", "Diyabet, glukoz"],
       ["Feokromositoma", "Paroksismal hipertansiyon, baş ağrısı"],
       refs=["nicecg113"])),
  enteresan(
    "Panik atak sırasında hissedilen el ve ağız çevresi uyuşması hiperventilasyonun neden olduğu solunumsal alkaloz ve buna bağlı iyonize kalsiyum düşüşüyle açıklanır."),
  hatirlatma(
    "Dışlama tanısı.",
    "EKG ve glukoz.",
    "Güvence ve nefes.",
    "Torbaya soluma yok."),
  sinav(
    "Panik bozukluğu: tekrarlayan beklenmedik ataklar + en az 1 ay süren yeni atak korkusu.",
    "Agorafobi panik bozukluğuna sık eşlik eder."),
  pratik(
    "Tetkikler normal çıktıktan sonra hastaya bulguların gerçek olduğunu ama tehlikeli olmadığını açıkla.",
    "Tekrar başvurularda yeni belirti olup olmadığına bak; 'yine panik' diye ön yargıyla değerlendirme."),
  vakalar(
    vaka("Kurgu vaka", "24 yaşında kadın, sınav öncesi ani çarpıntı, göğüs sıkışması, elde uyuşma ve ölüm korkusu; EKG sinüs taşikardisi, glukoz normal, SpO₂ %99.",
         "Yaklaşım?",
         "Panik atak olası: sakin ortam, güvence, nefes egzersizi; gerekirse tek doz lorazepam; psikiyatri/aile hekimine yönlendirme (BDT, SSRI).")),
 ],
 [NICE_PANIK, UTD("Panic disorder in adults: Epidemiology, clinical manifestations, and diagnosis", "panic attack emergency")])

# ---------------------------------------------------------------- Katatoni
konu("katatoni", "Katatoni", CH, "Bush-Francis ölçeği + derlemeler",
 ["Katatoni bir sendromdur: stupor, mutizm, negativizm, katalepsi, postür alma, ekolali/ekopraksi, mum gibi esneklik.",
  "Nedenler: duygudurum bozuklukları (en sık), şizofreni, tıbbi nedenler (ensefalit, nöbet, metabolik), ilaç ve yoksunluk.",
  "Lorazepam testi: 1-2 mg IV; belirgin düzelme tanıyı destekler ve tedavi de lorazepamdır.",
  "Malign katatoni: ateş ve otonomik instabilite; NMS'ye benzer, ölümcül olabilir; acil EKT.",
  "Antipsikotiklerden kaçın (NMS ve malign katatoniye ilerleme)."],
 [
  B("bfcrs", "Bush-Francis tarama maddeleri (14)", 2,
    tb(["Madde", "Madde"],
       ["Eksitasyon", "Ekolali / ekopraksi"],
       ["İmmobilite / stupor", "Stereotipi"],
       ["Mutizm", "Mannerizm"],
       ["Bakakalma (staring)", "Verbijerasyon"],
       ["Postür alma / katalepsi", "Rijidite"],
       ["Grimas", "Negativizm"],
       ["Mum gibi esneklik", "Geri çekilme (withdrawal)"],
       refs=["bfcrs", "katatoni"]),
    li("Taramada 2 veya daha fazla madde pozitifse katatoni düşün.",
       "Komplikasyonlar: dehidratasyon, malnütrisyon, DVT/PE, basınç yarası, aspirasyon.",
       refs=["katatoni"])),
  enteresan(
    "Katatoni uzun süre yalnız şizofreninin bir alt tipi sanıldı; bugün en sık bipolar bozukluk ve depresyonda görüldüğü ve tedaviye çok iyi yanıt verdiği biliniyor."),
  hatirlatma(
    "Stupor + mutizm + postür.",
    "Lorazepam testi.",
    "Antipsikotik yok.",
    "Malign katatoni: EKT."),
  sinav(
    "Lorazepam yanıtı katatonide %70-80'dir.",
    "Malign katatoni ile NMS klinik olarak çok benzer."),
  pratik(
    "Konuşmayan ve hareket etmeyen hastayı 'psikiyatrik' diye geçme; katatoniyi ve nonkonvülsif statusu düşün (EEG).",
    "DVT profilaksisi ve sıvı-beslenme desteğini unutma."),
  vakalar(
    vaka("Kurgu vaka", "35 yaşında bipolar bozukluğu olan kadın, 2 gündür konuşmuyor, yemiyor, kolunu kaldırınca o pozisyonda kalıyor; vital bulgular normal.",
         "Yaklaşım?",
         "Katatoni: lorazepam 2 mg IV (test ve tedavi), tıbbi nedenleri dışla (glukoz, elektrolit, CK, EEG gerekirse), sıvı, psikiyatri; antipsikotikten kaçın.")),
 ],
 [BFCRS, KATATONI, UTD("Catatonia in adults: Treatment and prognosis", "catatonia lorazepam")])

# ---------------------------------------------------------------- Tıbbi açıdan stabil
konu("tibbi-acidan-stabil-ilan-etme", "Tıbbi açıdan stabil ilan etme", CH, "ACEP 2017 klinik politika",
 ["Psikiyatrik başvuruda amaç psikiyatrik belirtileri açıklayabilecek veya güvenli psikiyatrik bakımı engelleyecek tıbbi durumu bulmaktır.",
  "Öykü, fizik muayene ve vital bulgular normal, bilinen psikiyatrik hastalığı olan ve yeni bir tıbbi şikâyeti olmayan erişkinde rutin laboratuvar gerekmez (ACEP).",
  "Rutin idrar toksikoloji taraması acil kararını nadiren değiştirir; uyanık ve öyküsü uyumlu hastada zorunlu değildir.",
  "Tetkik gerektirenler: ilk psikotik atak, yaşlı, anormal vital bulgu, bilinç değişikliği, ciddi tıbbi hastalık, zehirlenme şüphesi.",
  "Bilinç düzeyi dalgalanıyorsa deliryum düşün: bu bir tıbbi acildir, psikiyatrik değil."],
 [
  B("liste", "Kontrol listesi", 2,
    tb(["Konu", "Kontrol"],
       ["Vital bulgular", "Ateş, taşikardi, hipoksi, hipertansiyon"],
       ["Bilinç ve oryantasyon", "Dalgalanma, dikkat bozukluğu (deliryum)"],
       ["Zehirlenme / yoksunluk", "Öykü, toksidrom, paket, ilaç listesi"],
       ["Travma", "Kafa travması, kendine zarar"],
       ["Kronik hastalık", "Diyabet (glukoz), böbrek, epilepsi"],
       ["İlaç düzeyleri", "Lityum, valproat, karbamazepin (klinik gereklilikte)"],
       ["Gebelik", "Doğurganlık çağında test (ilaç seçimi)"],
       refs=["acepsych17"])),
  enteresan(
    "Psikiyatrik başvurularda gözden kaçan tıbbi tanıların çoğu laboratuvarla değil, iyi bir öykü ve fizik muayeneyle yakalanabilir; özellikle vital bulguların ve oryantasyonun atlanması en sık hatadır."),
  hatirlatma(
    "Öykü + muayene + vital.",
    "Rutin tetkik zorunlu değil.",
    "Dalgalı bilinç = deliryum.",
    "İlk atakta organik tarama."),
  sinav(
    "'Medical clearance' kavramı yerine ACEP 'tıbbi değerlendirme' terimini önerir.",
    "Deliryum psikiyatrik bir tanı değil, tıbbi bir acildir."),
  pratik(
    "Psikiyatriye devretmeden önce vital bulguları ve muayeneyi kendin tekrar et.",
    "Kurumunla psikiyatri arasında ortak bir 'tıbbi değerlendirme' kontrol listesi hazırla."),
  vakalar(
    vaka("Kurgu vaka", "Bilinen şizofreni hastası, 30 yaş, ilaçlarını kesmiş, işitsel halüsinasyon; vital bulgular normal, oryante, muayene normal, yeni tıbbi şikâyet yok.",
         "Laboratuvar gerekli mi?",
         "ACEP'e göre rutin laboratuvar gerekmez; tıbbi açıdan değerlendirildiği kaydedilerek psikiyatriye yönlendirilebilir (kurum politikasına göre).")),
 ],
 [ACEP_PSI, UTD("Medical evaluation of the adult psychiatric patient in the emergency department", "medical clearance psychiatric patient")])

from yazim import *
from kaynakca import UTD
from kaynakca_psi import *

CH = "psikiyatri-ve-davranis"

# ---------------------------------------------------------------- Ajitasyon
konu("ajite-hastanin-yonetimi-ve-kimyasal-sinirlama", "Ajite hastanın yönetimi ve kimyasal sınırlama", CH, "Project BETA 2012 + ACEP 2023",
 ["Önce güvenlik: ekip, çıkış yolu açık, tehlikeli eşyaları uzaklaştır; sözel yatıştırma ilk adımdır.",
  "Ajitasyonun tıbbi nedenini ara: hipoglisemi, hipoksi, zehirlenme, yoksunluk, kafa travması, enfeksiyon, deliryum.",
  "Hasta işbirliği yapıyorsa oral ilaç öner (lorazepam, olanzapin ODT, risperidon).",
  "Ağır ajitasyonda IM: haloperidol 5 mg + midazolam 5 mg, olanzapin 10 mg veya ketamin 4-5 mg/kg (çok ağır, sempatomimetik).",
  "Fiziksel kısıtlama son çare: yetişmiş ekip, sırtüstü pozisyon (yüzüstü yok), sık izlem, en kısa süre; kayıt."],
 [
  B("ilac", "İlaç seçimi", 3,
    tb(["Durum", "Seçenek", "Not"],
       ["İşbirlikçi, hafif-orta", "Lorazepam 1-2 mg oral, olanzapin 5-10 mg ODT, risperidon 2 mg", "Hasta seçsin"],
       ["Bilinen psikoz", "Olanzapin 10 mg IM veya haloperidol 5 mg + midazolam 5 mg IM", "Antipsikotik + benzodiazepin"],
       ["Alkol veya sedatif yoksunluğu, sempatomimetik", "Benzodiazepin (midazolam 5 mg IM, lorazepam)", "Antipsikotik tek başına uygun değil"],
       ["Alkol intoksikasyonu", "Haloperidol 5 mg (benzodiazepinden kaçın veya düşük doz)", "Solunum depresyonu"],
       ["Çok ağır, hemen kontrol", "Ketamin 4-5 mg/kg IM veya 1-2 mg/kg IV", "Laringospazm, hipersalivasyon; monitör"],
       ["Yaşlı, deliryum", "Düşük doz haloperidol 0,5-1 mg veya ketiapin 12,5-25 mg", "Benzodiazepinden kaçın"],
       refs=["beta12", "acepagit23"]),
    li("IM olanzapin ile parenteral benzodiazepini 1 saat içinde birlikte verme (hipotansiyon, solunum depresyonu).",
       "QT uzaması öyküsünde EKG; haloperidolde distoni için biperiden veya difenhidramin hazır.",
       "Sedasyon sonrası SpO₂, solunum ve bilinç izlemi; kapnografi idealdir.",
       refs=["acepagit23"])),
  enteresan(
    "Ajite hastayla konuşurken sesini alçaltmak, yavaş konuşmak ve hastanın bir isteğini hemen karşılamak (su, telefon, battaniye) sözel yatıştırmanın etkili ve kanıta dayalı adımlarıdır."),
  hatirlatma(
    "Önce güvenlik ve sözel yatıştırma.",
    "Tıbbi nedeni ara.",
    "Oral önce, IM sonra.",
    "Yüzüstü kısıtlama yok."),
  sinav(
    "Ani ölüm riski: yüzüstü kısıtlama, sempatomimetik zehirlenme, hipertermi (ajite deliryum).",
    "Olanzapin IM + IV benzodiazepin kombinasyonundan kaçınılır."),
  pratik(
    "Kısıtlanan hastayı 15 dakikada bir değerlendir ve gerekçeyi dosyaya yaz.",
    "Sedasyon sonrası glukoz, ısı ve EKG'ye bak."),
  vakalar(
    vaka("Kurgu vaka", "30 yaşında erkek, çok ajite, terli, taşikardik (140), ısı 38,6 °C, pupiller geniş; kokain kullanımı öyküsü.",
         "Yaklaşım?",
         "Sempatomimetik zehirlenme + ajitasyon: midazolam 5-10 mg IM (veya ketamin), soğutma, IV sıvı, EKG ve CK; fiziksel kısıtlamayı en aza indir.")),
 ],
 [BETA, ACEP_AJ, UTD("Assessment and emergency management of the acutely agitated or violent adult", "acute agitation emergency")])

# ---------------------------------------------------------------- İntihar
konu("intihar-riski-degerlendirmesi", "İntihar riski değerlendirmesi", CH, "NICE NG225 (2022) + NIMH ASQ",
 ["İntihar düşüncesini doğrudan sormak riski artırmaz; tersine kişinin konuşmasını kolaylaştırır.",
  "Tarama: ASQ (Ask Suicide-Screening Questions), 10 yaş üstü tüm hastalarda kısa ve geçerli.",
  "Risk skorları tek başına taburculuk veya yatış kararı için kullanılmamalı (NICE); bireysel, ihtiyaca odaklı psikososyal değerlendirme yap.",
  "Kendine zarar verme sonrası her hastada tıbbi tedavi (zehirlenme, yara) + psikososyal değerlendirme.",
  "Güvenlik planı ve öldürücü araçlara erişimin kısıtlanması (ilaçlar, ateşli silah) taburculukta en etkili adımlardır."],
 [
  B("asq", "ASQ tarama soruları (son birkaç hafta)", 3,
    tb(["Soru", "Not"],
       ["1. Ölmüş olmayı diledin mi?", ""],
       ["2. Sen ve ailen ölsen daha iyi olacağını hissettin mi?", ""],
       ["3. Kendini öldürmeyi düşündün mü?", ""],
       ["4. Daha önce kendini öldürmeye çalıştın mı?", ""],
       ["Herhangi biri evet ise: 5. Şu anda kendini öldürmeyi düşünüyor musun?", "Evet: akut risk, güvenliği sağla, acil psikiyatri"],
       refs=["nimhasq"]),
    tb(["Risk faktörü", "Koruyucu faktör"],
       ["Önceki girişim (en güçlü)", "Sosyal destek, aile"],
       ["Psikiyatrik hastalık, madde kullanımı", "Çocuklar, sorumluluklar"],
       ["Umutsuzluk, ajitasyon, plan ve hazırlık", "Tedaviye bağlılık"],
       ["Öldürücü araçlara erişim", "Dini ve kültürel inanç"],
       ["Yakın kayıp, kronik ağrı, sosyal izolasyon", "Problem çözme becerisi"],
       refs=["niceng225"])),
  enteresan(
    "Köprülere bariyer konması ve parasetamol paketlerinin küçültülmesi gibi araç kısıtlama önlemleri, toplum düzeyinde intihar oranlarını azaltan en güçlü kanıta sahip müdahalelerdendir."),
  hatirlatma(
    "Doğrudan sor.",
    "ASQ.",
    "Skora değil kişiye bak.",
    "Güvenlik planı + araç kısıtlama."),
  sinav(
    "İntihar için en güçlü risk faktörü önceki girişimdir.",
    "Erkeklerde tamamlanmış intihar, kadınlarda girişim daha sıktır."),
  pratik(
    "Yüksek riskli hastayı yalnız bırakma; kemer, kablo, kesici eşya gibi araçları odadan çıkar.",
    "Aileyle, hastanın onayıyla, güvenlik planını paylaş."),
  vakalar(
    vaka("Kurgu vaka", "19 yaşında kadın, ayrılık sonrası 20 tablet parasetamol almış; ASQ 5. soruya 'evet' diyor.",
         "Yaklaşım?",
         "Parasetamol zehirlenmesi tedavisi (4. saat düzeyi, NAC) + akut intihar riski: gözetim altında tut, tehlikeli eşyaları kaldır, acil psikiyatri değerlendirmesi.")),
 ],
 [NICE_SH, ASQ, UTD("Suicidal ideation and behavior in adults", "suicide risk assessment emergency")])

# ---------------------------------------------------------------- Akut psikoz
konu("akut-psikoz", "Akut psikoz", CH, "APA 2020 + ACEP 2017",
 ["Yeni başlayan psikozda önce organik nedeni dışla: deliryum, zehirlenme veya yoksunluk, ensefalit (otoimmün dahil), tümör, epilepsi, endokrin (tiroid, Cushing), steroid.",
  "Organik ipuçları: > 40 yaşta ilk atak, ani başlangıç, görsel halüsinasyon, dalgalı bilinç, oryantasyon bozukluğu, anormal vital bulgular, nörolojik bulgu.",
  "Tedavi: ajitasyon varsa güvenlik ve sakinleştirme; antipsikotik (olanzapin, risperidon, haloperidol).",
  "Antipsikotik yan etkileri: akut distoni, akatizi, NMS, QT uzaması, ortostatik hipotansiyon.",
  "Postpartum psikoz psikiyatrik acildir (bebeğe zarar riski)."],
 [
  B("yan", "Antipsikotik yan etkileri", 3,
    tb(["Yan etki", "Bulgu", "Tedavi"],
       ["Akut distoni", "Tortikolis, okülojirik kriz, dil protrüzyonu", "Biperiden 2-5 mg IM/IV veya difenhidramin 50 mg IV"],
       ["Akatizi", "Huzursuzluk, yerinde duramama", "Propranolol, benzodiazepin; dozu azalt"],
       ["NMS", "Rijidite, hipertermi, otonomik instabilite, yüksek CK", "İlacı kes, soğut, benzodiazepin, dantrolen/bromokriptin, yoğun bakım"],
       ["QT uzaması", "EKG", "Elektrolit düzelt, ilacı değiştir"],
       refs=["apasz20"]),
    li("Organik şüphede glukoz, elektrolit, böbrek-karaciğer, hemogram, TSH, idrar toksikoloji, gerektiğinde BT/MR ve LP.",
       refs=["acepsych17"])),
  enteresan(
    "Anti-NMDA reseptör ensefaliti genç kadınlarda ilk olarak psikozla başvurabilir; ardından nöbet, diskinezi ve otonomik bozukluk gelişir. Over teratomu ile ilişkilidir ve tedavi edilebilir."),
  hatirlatma(
    "Önce organik neden.",
    "Görsel halüsinasyon: organik?",
    "Distoni: biperiden.",
    "NMS'yi tanı."),
  sinav(
    "NMS ile serotonin sendromunu ayıran: NMS'de rijidite ve bradikinezi, serotonin sendromunda klonus ve hiperrefleksi.",
    "Klozapin agranülositoz yapabilir."),
  pratik(
    "Psikotik hastanın vital bulgularını ve glukozunu mutlaka ölç.",
    "Kullandığı antipsikotiği ve son doz değişikliğini sor."),
  vakalar(
    vaka("Kurgu vaka", "55 yaşında, psikiyatrik öyküsü olmayan kadın; 2 gündür görsel halüsinasyon ve konfüzyon, ateş 38,2 °C.",
         "Yaklaşım?",
         "İlk atak, ileri yaş, görsel halüsinasyon, ateş: deliryum/ensefalit düşün; kapsamlı tetkik, BT, LP, asiklovir; psikiyatriye 'tıbbi açıdan stabil' denmeden önce organik neden dışlanmalı.")),
 ],
 [APA_SZ, ACEP_PSI, UTD("Psychosis in adults: Initial assessment", "acute psychosis medical causes")])

# ---------------------------------------------------------------- Alkol yoksunluğu ve DT
konu("alkol-yoksunlugu-ve-deliryum-tremens", "Alkol yoksunluğu ve deliryum tremens", CH, "ASAM 2020",
 ["Yoksunluk son içkiden 6-24 saat sonra başlar; nöbetler 12-48 saatte, deliryum tremens (DT) 48-96 saatte.",
  "DT: dalgalı bilinç, oryantasyon bozukluğu, halüsinasyon, belirgin otonomik hiperaktivite (taşikardi, hipertansiyon, ateş, terleme); ölümcül olabilir.",
  "Benzodiazepinler temel tedavidir; belirtiye göre (CIWA-Ar) veya ağır vakada ön yükleme. DT'de yüksek dozlar gerekebilir.",
  "Benzodiazepine dirençli yoksunlukta fenobarbital (yükleme 10 mg/kg IV, ideal kiloya göre) veya propofol/deksmedetomidin (yoğun bakım).",
  "Her hastaya glukozdan önce veya birlikte tiamin: Wernicke şüphesinde 500 mg IV günde 3 kez."],
 [
  B("tedavi", "Tedavi", 3,
    tb(["Durum", "Yaklaşım"],
       ["Hafif (CIWA < 10)", "Destek, tiamin, gerekirse oral benzodiazepin"],
       ["Orta (CIWA 10-18)", "Diazepam 10-20 mg veya lorazepam 2-4 mg, saatlik değerlendirme"],
       ["Ağır, DT", "Diazepam 10-20 mg IV 5-10 dakikada bir (veya lorazepam 2-4 mg IV) sakin uyanıklık sağlanana dek; yoğun bakım"],
       ["Dirençli", "Fenobarbital 10 mg/kg IV (30 dk) veya yoğun bakımda propofol"],
       ["Yoksunluk nöbeti", "Benzodiazepin (fenitoin etkisiz)"],
       refs=["asamaw20"]),
    li("PAWSS (Prediction of Alcohol Withdrawal Severity Scale) ≥ 4 ağır yoksunluk riskini gösterir.",
       "Hipomagnezemi, hipokalemi, hipofosfatemi ve hipoglisemiyi düzelt.",
       "Antipsikotikler yoksunluk tedavisinde tek başına kullanılmaz (nöbet eşiğini düşürür); yalnız benzodiazepine ek olarak halüsinasyonda.",
       "Ayrıntılı CIWA-Ar puanlaması için Toksikoloji bölümündeki 'Alkol ve yoksunluk' konusuna bak.",
       refs=["asamaw20"])),
  enteresan(
    "Deliryum tremens hastalarının klasik olarak gördüğü küçük hayvanlar ve böcekler (mikrozoopsi) yüzyıllardır tarif edilir; tedavi edilmezse ölüm oranı %15'e kadar çıkabilirken modern tedaviyle %1'in altına inmiştir."),
  hatirlatma(
    "6-24 saat, nöbet 12-48, DT 48-96.",
    "Benzodiazepin.",
    "Dirençte fenobarbital.",
    "Glukozdan önce tiamin."),
  sinav(
    "Alkolik halüsinoz bilinç açıkken görülür; DT'de bilinç bulanıktır.",
    "Wernicke üçlüsü (konfüzyon, ataksi, oftalmopleji) hastaların azında tam bulunur."),
  pratik(
    "Yoksunluk belirtisi olan hastada travma, enfeksiyon, GİS kanama ve hipoglisemiyi ara.",
    "Benzodiazepin dozunu kiloya değil yanıtına göre titre et."),
  vakalar(
    vaka("Kurgu vaka", "48 yaşında, son içki 3 gün önce; ajite, konfüze, böcek görüyor, nabız 135, KB 170/100, ısı 38,4 °C, terli.",
         "Yaklaşım?",
         "Deliryum tremens: diazepam 10-20 mg IV 5-10 dakikada bir (sakin uyanıklığa dek), tiamin 500 mg IV, elektrolit (Mg, K, P), sıvı, enfeksiyon taraması; benzodiazepine dirençte fenobarbital ve yoğun bakım.")),
 ],
 [ASAM_AW, UTD("Management of moderate and severe alcohol withdrawal syndromes", "delirium tremens treatment")])

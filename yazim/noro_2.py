from yazim import *
from kaynakca import UTD
from kaynakca_noro import *

CH = "noroloji"

# ---------------------------------------------------------------- Baş ağrısı yaklaşımı
konu("bas-agrisi-yaklasimi", "Baş ağrısı yaklaşımı", CH, "ACEP 2019 akut baş ağrısı klinik politikası",
 ["Acildeki baş ağrılarının çoğu primer (migren, gerilim tipi); amaç tehlikeli sekonder nedenleri kaçırmamak.",
  "Kırmızı bayraklar (SNOOP): sistemik belirti, nörolojik bulgu, ani başlangıç, 50 yaş üstünde yeni başlangıç, örüntü değişikliği, pozisyonel, gebelik, bağışıklık baskılanması.",
  "Gök gürültüsü baş ağrısı: SAK, reversibl serebral vazokonstriksiyon sendromu (RCVS), diseksiyon, serebral venöz tromboz, hipofiz apopleksisi.",
  "Ağrının tedaviye yanıt vermesi ciddi nedeni dışlamaz.",
  "Opioidlerden kaçın: yeniden başvuruyu artırır, ilaç aşırı kullanım baş ağrısına yol açar."],
 [
  B("kirmizi", "Kırmızı bayraklar ve olası nedenler", 4,
    tb(["Bulgu", "Düşün"],
       ["Ani başlangıç, saniyeler içinde zirve", "SAK, RCVS, diseksiyon, hipofiz apopleksisi, SVT"],
       ["Ateş, ense sertliği, döküntü", "Menenjit, ensefalit"],
       ["Fokal defisit, nöbet, bilinç değişikliği", "Kanama, tümör, apse, SVT"],
       ["> 50 yaş, yeni başlangıç, çene kladikasyonu, temporal hassasiyet", "Dev hücreli arterit (sedimentasyon, CRP; görme kaybını önlemek için steroid)"],
       ["Göz ağrısı, kırmızı göz, halolar, bulanık görme", "Akut açı kapanması glokomu"],
       ["Gebelik veya lohusalık", "Preeklampsi, SVT, PRES, RCVS, hipofiz apopleksisi"],
       ["Ev halkında aynı anda baş ağrısı, kışın, sobayla", "Karbonmonoksit zehirlenmesi"],
       ["Pozisyonel (yatınca artan / ayakta artan)", "İntrakraniyal basınç artışı / spontan intrakraniyal hipotansiyon"],
       ["Bağışıklık baskılanması, kanser", "Fırsatçı enfeksiyon, metastaz"],
       ["Boyun ağrısı + Horner veya travma sonrası", "Karotis veya vertebral diseksiyon"],
       refs=["acepha19"]),
    li("Görüntüleme gerekmeyenler: tipik primer baş ağrısı öyküsü ve normal nörolojik muayene.",
       "Kontrastsız BT: ani başlangıç, nörolojik bulgu, bağışıklık baskılanması, antikoagülan kullanımı, > 50 yaşta yeni ağrı, travma.",
       "Vasküler nedenden şüphede BT anjiyo veya BT venografi; papilödemde LP öncesi görüntüleme.",
       refs=["acepha19"])),
  B("tedavi", "Acilde ağrı tedavisi", 2,
    tb(["İlaç", "Doz", "Not"],
       ["Metoklopramid", "10 mg IV (15 dakikada)", "Akatiziye dikkat"],
       ["Ketorolak veya deksketoprofen", "Ketorolak 15-30 mg IV/IM", "Böbrek ve GİS riski"],
       ["Parasetamol", "1 g IV/PO", "Gebelikte güvenli"],
       ["Deksametazon", "10 mg IV", "Migrende 72 saatlik tekrarı azaltır"],
       ["Büyük oksipital sinir bloğu", "Bupivakain %0,5 2-3 mL", "Migren ve küme baş ağrısında"],
       ["Küme baş ağrısı", "%100 oksijen 12-15 L/dk rezervuarlı maske, 15 dakika; sumatriptan 6 mg SC", ""],
       refs=["ahsed16", "acepha19"])),
  enteresan(
    "Karbonmonoksit zehirlenmesi kışın 'grip' veya 'migren' tanısı alan hastalar arasında gizlenir; aynı evden birden fazla kişinin baş ağrısıyla gelmesi en önemli ipucudur."),
  hatirlatma(
    "Kırmızı bayrak yoksa görüntüleme yok.",
    "Ani başlangıç: SAK yolağı.",
    "Tedaviye yanıt ciddi nedeni dışlamaz.",
    "Opioid yok."),
  sinav(
    "> 50 yaşta yeni baş ağrısı + yüksek sedimentasyon: dev hücreli arterit, steroidi biyopsiyi beklemeden başla.",
    "İdiyopatik intrakraniyal hipertansiyon: genç obez kadın, papilödem, açılış basıncı > 25 cmH2O.",
    "Post-LP baş ağrısı ayağa kalkınca artar; tedavide kafein, epidural kan yaması."),
  pratik(
    "Her baş ağrılı hastada fundoskopi yapmaya çalış; papilödem görüntüleme ve LP kararını değiştirir.",
    "Taburcu ederken hangi belirtilerde geri gelmesi gerektiğini (ateş, nörolojik bulgu, en şiddetli ağrı) yazılı ver."),
  vakalar(
    vaka("Kurgu vaka", "68 yaşında kadın, 3 haftadır sağ şakak ağrısı, çiğnerken çene ağrısı, son gün sağ gözde bulanık görme. Sedimentasyon 92.",
         "Tanı ve tedavi?",
         "Dev hücreli arterit, görme tehdidi var: hemen yüksek doz steroid (görme kaybında IV metilprednizolon 500-1000 mg), göz ve romatoloji konsültasyonu, temporal arter biyopsisi veya ultrasonu.")),
 ],
 [ACEP_HA, AHS_ED, UTD("Evaluation of headache in adults", "headache evaluation adults emergency")])

# ---------------------------------------------------------------- Migren
konu("migren", "Migren", CH, "AHS 2016 acil servis parenteral tedavi değerlendirmesi",
 ["Migren: 4-72 saat süren, tek taraflı, zonklayıcı, eforla artan ağrı; bulantı veya fotofobi-fonofobi eşlik eder.",
  "Acilde ilk seçenekler: metoklopramid 10 mg IV (veya proklorperazin), NSAİİ (ketorolak), sumatriptan 6 mg SC.",
  "Deksametazon 10 mg IV taburculuk sonrası 72 saatlik tekrarı azaltır.",
  "Opioidlerden ve tek başına IV sıvıdan kaçın.",
  "Tipik olmayan özellikler (ilk kez aura, uzun aura, motor güçsüzlük, yaş > 50'de ilk atak) ileri araştırma gerektirir."],
 [
  B("tani", "Tanı (ICHD-3, özet)", 2,
    li("En az 5 atak; 4-72 saat süre.",
       "Şunlardan en az 2'si: tek taraflı, zonklayıcı, orta-şiddetli, günlük aktiviteyle artma.",
       "Şunlardan en az 1'i: bulantı veya kusma; fotofobi ve fonofobi.",
       "Aura: 5-60 dakika süren, tamamen geri dönen görsel, duyusal veya konuşma belirtileri; yavaş yayılım tipiktir (inmede ani başlangıç).",
       refs=["ahsed16"])),
  B("tedavi", "Acil tedavi", 3,
    tb(["İlaç", "Doz", "Not (AHS 2016)"],
       ["Metoklopramid", "10 mg IV, 15 dakikada", "Önerilmeli (must offer); akatizi için difenhidramin"],
       ["Proklorperazin", "10 mg IV [T: Türkiye'de bulunabilirlik]", "Önerilmeli"],
       ["Sumatriptan", "6 mg SC", "Önerilmeli; koroner hastalık, kontrolsüz HT, gebelikte kaçın"],
       ["Ketorolak", "15-30 mg IV/IM", "Düşünülebilir"],
       ["Deksametazon", "10 mg IV (tekrar önleme)", "Önerilmeli"],
       ["Valproat", "500-1000 mg IV [T]", "Düşünülebilir, kanıt zayıf"],
       ["Opioid (morfin, hidromorfon)", "-", "Kaçınılmalı"],
       refs=["ahsed16"]),
    li("Status migrenozus (> 72 saat): yukarıdakiler + deksametazon, büyük oksipital sinir bloğu, nöroloji.",
       "Gebelikte: parasetamol, metoklopramid; NSAİİ 3. trimesterde kontrendike; triptanlar dikkatle.",
       "Taburculukta: kurtarıcı tedavi (NSAİİ veya triptan + antiemetik), atak günlüğü, sık ataklarda koruyucu tedavi için nöroloji.",
       refs=["ahsed16"])),
  enteresan(
    "Metoklopramid migrende yalnız bulantıyı değil ağrının kendisini de azaltır; plasebo kontrollü çalışmalarda bulantısı olmayan hastalarda da etkilidir.",
    "Migren auralı kadınlarda iskemik inme riski artmıştır; östrojen içeren kontraseptif ve sigara bu riski katlar."),
  hatirlatma(
    "Metoklopramid 10 mg IV + NSAİİ.",
    "Sumatriptan 6 mg SC.",
    "Deksametazon 10 mg tekrarı önler.",
    "Opioid yok."),
  sinav(
    "Triptanlar 5-HT1B/1D agonistidir; koroner arter hastalığında kontrendikedir.",
    "Auralı migren + östrojenli kontraseptif = inme riski.",
    "Migren aurası yavaş yayılır; inme defisiti ani başlar."),
  pratik(
    "Tekrar tekrar gelen migren hastasında ilaç aşırı kullanım baş ağrısını sorgula (ayda > 10-15 gün ağrı kesici).",
    "Metoklopramidi yavaş infüzyonla vererek akatiziyi önle; hastayı huzursuzluk konusunda uyar."),
  vakalar(
    vaka("Kurgu vaka", "28 yaşında kadın, bilinen migren, 10 saattir tipik ağrı, kusma. Nörolojik muayene normal.",
         "Tedavi?",
         "Metoklopramid 10 mg IV 15 dakikada + ketorolak 30 mg IV; deksametazon 10 mg IV; düzelince kurtarıcı tedavi planıyla taburcu. Görüntüleme gerekmez.")),
 ],
 [AHS_ED, ACEP_HA, UTD("Acute treatment of migraine in adults", "acute treatment migraine adults")])

# ---------------------------------------------------------------- İlk nöbet
konu("ilk-nobet", "İlk nöbet", CH, "ACEP nöbet klinik politikası",
 ["Önce bunun gerçekten nöbet olup olmadığını belirle: senkop, psikojenik nöbet ve konvülzif senkop taklit eder.",
  "Provoke (glukoz, sodyum, alkol yoksunluğu, ilaç, travma, enfeksiyon) ve provoke olmayan nöbeti ayır.",
  "Tetkik: glukoz, sodyum, gebelik testi; nörolojik olarak tam düzelen erişkinde diğer laboratuvarlar seçici.",
  "Nörolojik muayenesi normale dönen ilk provoke olmayan nöbette acilde antiepileptik başlamak gerekmez (nöroloji kararı).",
  "Araç kullanma, yüzme, yüksekte çalışma konusunda uyar."],
 [
  B("ayirici", "Nöbet mi, senkop mu?", 2,
    tb(["Özellik", "Nöbet", "Senkop", "Psikojenik"],
       ["Tetikleyici", "Genellikle yok", "Ayakta durma, ağrı, sıcak", "Duygusal stres"],
       ["Süre", "1-2 dakika", "Saniyeler", "Uzun, dalgalı"],
       ["Gözler", "Açık", "Kapanabilir", "Sıkıca kapalı"],
       ["Dil ısırığı", "Yan tarafta", "Nadir", "Uçta"],
       ["Sonrası", "Postiktal konfüzyon", "Hızlı düzelme", "Değişken"],
       refs=["acepsz24"]),
    p("Senkop sırasında kısa süreli kas seğirmeleri (konvülzif senkop) sıktır; tek başına nöbet göstergesi değildir.")),
  B("yonetim", "Değerlendirme ve taburculuk", 3,
    li("Glukoz, sodyum ve doğurganlık çağındaki kadında gebelik testi.",
       "Görüntüleme: ilk nöbette beyin BT (travma, antikoagülan, fokal bulgu, kalıcı bilinç değişikliği, bağışıklık baskılanması, > 40 yaş varsa acil); tam düzelen hastada MR ayaktan yapılabilir.",
       "EKG: uzun QT, Brugada gibi nöbeti taklit eden aritmilere bak.",
       "Ateş veya meningeal bulgu: LP.",
       "Normale dönen hasta yatış gerektirmez; nöroloji polikliniği ve EEG ayarlanır.",
       "Epilepsi hastasında tetikleyici: ilaç uyumsuzluğu, uykusuzluk, alkol, enfeksiyon, ilaç etkileşimi. Kesilmiş ilacı yeniden başlat; levetirasetam yükleme düşünülebilir.",
       refs=["acepsz24"])),
  enteresan(
    "İlk provoke olmayan nöbetten sonra 2 yıllık tekrar riski yaklaşık %30-40; tedavi bu riski azaltır ama uzun dönem remisyon oranını değiştirmez."),
  hatirlatma(
    "Glukoz, sodyum, gebelik testi.",
    "Tam düzelen hastada acil AED şart değil.",
    "Sürüş kısıtlaması anlat."),
  sinav(
    "Yan dil ısırığı nöbet için oldukça özgüldür.",
    "Alkol yoksunluk nöbetleri genellikle son içkiden 6-48 saat sonra.",
    "Hiponatremi, hipoglisemi, hipokalsemi provoke nöbet nedenleridir."),
  pratik(
    "Nöbeti gören kişiyi bul ve videosu varsa izle; tanının en değerli parçası tanık öyküsüdür.",
    "Taburcu ederken 'tek başına yüzme, banyoda küvet yerine duş, ateşle yemek yapma' gibi somut güvenlik önerileri ver."),
  vakalar(
    vaka("Kurgu vaka", "24 yaşında erkek, uykusuz bir gece sonrası jeneralize nöbet, 2 dakika. Acilde bilinci tam, muayene normal; glukoz ve sodyum normal, BT normal.",
         "Yaklaşım?",
         "İlk provoke olmayan nöbet (uykusuzluk tetikleyici). Antiepileptik başlamadan nöroloji polikliniği, EEG ve MR; araç kullanmaması ve uyku düzeni konusunda bilgilendir.")),
 ],
 [ACEP_SZ, UTD("Evaluation and management of the first seizure in adults", "first seizure adults")])

# ---------------------------------------------------------------- Koma
konu("bilinc-bozuklugu-ve-koma", "Bilinç bozukluğu ve koma", CH, "Derlemeler + FOUR skoru",
 ["Önce ABC; sonra hemen kapiller glukoz.",
  "Opioid şüphesinde nalokson (solunum depresyonu varsa); alkolik veya malnütrisyonlu hastada tiamin.",
  "Yapısal (kanama, inme, tümör) ve metabolik-toksik nedenleri ayırmak için öykü, pupiller, lateralizan bulgu ve BT.",
  "GKS ≤ 8 tek başına entübasyon endikasyonu değildir; havayolunu koruyup koruyamadığına bak.",
  "Nedeni açıklanamayan komada nonkonvülzif status için EEG."],
 [
  B("skor", "Skorlar", 3,
    formul("gks", "Glasgow koma skalası",
           [gir("g", "Göz (1-4)", "", 4, 1, 4, 1), gir("s", "Sözel (1-5; entübe ise 1)", "", 5, 1, 5, 1), gir("m", "Motor (1-6)", "", 6, 1, 6, 1)],
           [cik("GKS", "g + s + m", "", 0)],
           note="Göz: 4 spontan, 3 sese, 2 basıya, 1 yok. Sözel: 5 oryante, 4 konfüze, 3 uygunsuz kelimeler, 2 anlamsız sesler, 1 yok. Motor: 6 emre uyar, 5 lokalize eder, 4 normal fleksiyon (çekme), 3 anormal fleksiyon, 2 ekstansiyon, 1 yok."),
    p("FOUR skoru (göz, motor, beyin sapı refleksleri, solunum; her biri 0-4) entübe hastada da kullanılabilir ve beyin sapı fonksiyonunu ayrıca değerlendirir.", "four")),
  B("neden", "Nedenler ve yaklaşım", 3,
    tb(["Grup", "Örnekler", "İpucu"],
       ["Yapısal", "Kanama, inme (baziler), tümör, apse, herniasyon", "Lateralizan bulgu, asimetrik pupil"],
       ["Metabolik", "Hipo-/hiperglisemi, hiponatremi, üremi, hepatik ensefalopati, hipotiroidi, hiperkapni", "Pupil reaksiyonları korunur"],
       ["Toksik", "Opioid, sedatif, alkol, CO, antikolinerjik, salisilat", "Toksidrom, pupil boyutu"],
       ["Enfeksiyon", "Menenjit, ensefalit, sepsis", "Ateş, ense sertliği"],
       ["Nöbet", "Postiktal durum, nonkonvülzif status", "Göz deviasyonu, seğirmeler"],
       ["Diğer", "Hipotermi, hipertermi, hipertansif ensefalopati", "Vücut ısısı, KB"],
       refs=["four"]),
    li("İnceleme: glukoz, kan gazı (CO-Hb dahil), elektrolitler, böbrek ve karaciğer fonksiyonu, amonyak, toksikoloji, EKG, BT; gerekirse BT anjiyo (baziler), LP, EEG.",
       "Herniasyon belirtisi (tek taraflı fiks dilate pupil, Cushing triadı): başı 30 derece kaldır, hipertonik salin veya mannitol, nöroşirürji.",
       "Psikojenik yanıtsızlık: göz kapağına dirençle kapatma, kol düşürme testinde yüze düşmeme; tanı ancak organik nedenler dışlanınca.")),
  enteresan(
    "Baziler arter tıkanıklığı 'açıklanamayan koma' olarak gelebilir; erken BT anjiyo trombektomi şansını korur."),
  hatirlatma(
    "Glukoz ilk dakikada.",
    "Nalokson ve tiamin.",
    "Pupil + lateralizasyon = yapısal mı?",
    "Açıklanamayan koma: EEG ve BT anjiyo."),
  sinav(
    "Toplu iğne başı pupil + koma: opioid veya pontin kanama.",
    "Metabolik komada pupil ışık refleksi genellikle korunur.",
    "Cushing triadı: hipertansiyon, bradikardi, düzensiz solunum."),
  pratik(
    "Alkol kokan komadaki hastayı 'sarhoş' diye bırakma: travma, hipoglisemi ve kafa içi kanama sık eşlik eder; BT eşiğini düşük tut.",
    "Ailenin ve ambulans ekibinin getirdiği ilaç kutularını ve boş blisterleri incele."),
  vakalar(
    vaka("Kurgu vaka", "60 yaşında, aniden yanıtsız bulunmuş. GKS 6, pupiller iğne ucu, solunum 8/dk. Glukoz 105.",
         "Ayırıcı tanı ve ilk adımlar?",
         "Opioid zehirlenmesi ve pontin kanama. Havayolu ve ventilasyon desteği, nalokson 0,4 mg IV titre; yanıt yoksa acil BT (pons kanaması) ve BT anjiyo.")),
 ],
 [FOUR, UTD("Stupor and coma in adults", "stupor coma adults evaluation")])

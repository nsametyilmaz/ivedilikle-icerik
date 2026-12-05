from yazim import *
from kaynakca import UTD
from kaynakca_kbb import *

CH = "kbb-ve-dis"

# ---------------------------------------------------------------- Ani işitme kaybı
konu("ani-isitme-kaybi", "Ani işitme kaybı", CH, "AAO-HNS 2019",
 ["Ani sensörinöral işitme kaybı (SNİK): 72 saat içinde gelişen, ardışık 3 frekansta ≥ 30 dB kayıp; otolojik acil.",
  "İlk adım iletim tipi (buşon, otit, yabancı cisim) ile sensörinöral ayrımı: Weber ve Rinne (diyapazon).",
  "SNİK'te Weber sağlam kulağa lateralize olur, Rinne normal (hava > kemik).",
  "Tedavi: 2 hafta içinde başlanırsa oral steroid (prednizolon 1 mg/kg, en çok 60 mg, 7-14 gün) veya intratimpanik steroid; KBB'ye erken yönlendir.",
  "Eşlik eden nörolojik bulgu (vertigo + ataksi, diplopi): posterior dolaşım inmesi (AICA) olabilir."],
 [
  B("muayene", "Diyapazon testleri", 3,
    tb(["Test", "İletim tipi (etkilenen kulak)", "Sensörinöral (etkilenen kulak)"],
       ["Weber (512 Hz, alın ortası)", "Etkilenen kulağa lateralize", "Sağlam kulağa lateralize"],
       ["Rinne (mastoid → kulak önü)", "Kemik > hava (negatif)", "Hava > kemik (pozitif)"],
       refs=["aaosnhl19"]),
    li("Tek taraflı SNİK'te vestibüler schwannoma için MR (KBB tarafından).",
       "Rutin laboratuvar ve BT önerilmez.",
       "Spontan düzelme %30-65; prognoz yaş, kayıp derecesi ve vertigoya bağlı.",
       refs=["aaosnhl19"])),
  enteresan(
    "Ani işitme kaybı yaşayanların bir kısmı sabah uyanınca fark eder; çoğu 'kulak tıkanıklığı' sanıp başvuruyu geciktirir. Diyapazon testi 1 dakikada iletim tipinden ayırır."),
  hatirlatma(
    "Weber ve Rinne.",
    "SNİK = otolojik acil.",
    "Steroid 2 hafta içinde.",
    "AICA inmesini düşün."),
  sinav(
    "Weber SNİK'te sağlam kulağa, iletim tipinde hasta kulağa lateralize olur.",
    "Ani SNİK'in çoğu idiyopatiktir."),
  pratik(
    "Telefonunda diyapazon uygulaması yerine gerçek 512 Hz diyapazon kullan.",
    "Diyabetik hastada steroid başlarken kan şekeri planı yap."),
  vakalar(
    vaka("Kurgu vaka", "48 yaşında kadın, sabah uyanınca sol kulakta işitme azlığı ve çınlama; kulak zarı normal, Weber sağa lateralize, Rinne iki tarafta pozitif.",
         "Yaklaşım?",
         "Sol ani SNİK: nörolojik muayene (inme dışlama), prednizolon 1 mg/kg (en çok 60 mg), birkaç gün içinde KBB ve odyometri.")),
 ],
 [AAO_SNHL, UTD("Sudden sensorineural hearing loss in adults: Evaluation, management, and prognosis", "sudden sensorineural hearing loss")])

# ---------------------------------------------------------------- Trakeostomi
konu("trakeostomi-acilleri", "Trakeostomi acilleri", CH, "NTSP 2012 algoritması",
 ["Önce hastanın trakeostomili (üst havayolu açık) mi yoksa laringektomili (ağızla bağlantı yok) mi olduğunu öğren: başucu tabelası, hasta kartı.",
  "Her iki boşluğa (yüz ve stoma) oksijen ver; trakeostomi tüpünden kapnografi ile açıklığı değerlendir.",
  "Tıkanma şüphesi: iç kanülü çıkar, kafı söndür, aspirasyon sondası geçir. Sonda geçmiyorsa tüpü çıkar.",
  "Tüp çıktıktan sonra: laringektomide stomadan, trakeostomide ağızdan veya stomadan oksijenasyon ve ventilasyon (pediatrik maske stomaya).",
  "Trakeostomiden kanama: küçükse lokal; ilk 3-4 hafta sonra masif kanama trakeo-innominat fistül: kafı aşırı şişir, parmakla öne bası, acil cerrahi."],
 [
  B("algoritma", "NTSP yaklaşımı (kısaca)", 3,
    tb(["Adım", "Uygulama"],
       ["1", "Yardım çağır; yüz ve stomaya yüksek akım O₂"],
       ["2", "Kapnografi / nefes kontrolü; spontan soluyor mu?"],
       ["3", "Ek parçaları ve iç kanülü çıkar"],
       ["4", "Aspirasyon sondası geçiyor mu? Geçiyorsa aspire et"],
       ["5", "Geçmiyorsa kafı söndür; düzelmiyorsa tüpü çıkar"],
       ["6", "Nefes alıyorsa O₂ ver; almıyorsa: ağız-burun (yalnız trakeostomi) veya stoma yoluyla ventilasyon"],
       ["7", "Gerekirse stomadan küçük tüp/endotrakeal tüp (fiberoptik ile) veya ağızdan entübasyon (yalnız trakeostomi)"],
       refs=["ntsp"]),
    li("Yeni açılmış trakeostomide (< 7 gün) trakt oturmamıştır; körlemesine yeniden takma yanlış yola (pretrakeal) girebilir.",
       "Laringektomili hastada ağızdan entübasyon mümkün değildir.",
       refs=["ntsp"])),
  enteresan(
    "Trakeostomi en eski cerrahi girişimlerden biridir; Mısır tabletlerinde ve antik Hint metinlerinde tasvir edildiği düşünülür. Ancak trakeo-innominat arter fistülü gibi komplikasyonlar modern uzun süreli kullanımla ortaya çıkmıştır."),
  hatirlatma(
    "Trakeostomi mi laringektomi mi?",
    "Yüz ve stomaya O₂.",
    "İç kanül, kaf, sonda.",
    "Masif kanama: kafı şişir, bası."),
  sinav(
    "Trakeo-innominat fistülden önce genellikle küçük 'uyarıcı kanama' görülür.",
    "Laringektomili hastada üst havayolu ile trakea bağlantısı yoktur."),
  pratik(
    "Acilde trakeostomili hasta için yedek tüp (aynı ve bir boy küçük), obturatör ve aspiratör hazır tut.",
    "Ailenin ve hastanın kendi bakım bilgisini kullan; çoğu tüpü evde kendileri değiştirir."),
  vakalar(
    vaka("Kurgu vaka", "Ev ventilatöründeki trakeostomili hasta, ani desatürasyon ve kapnografide dalga yok; aspirasyon sondası ilerlemiyor.",
         "Yaklaşım?",
         "Tüp tıkanması: iç kanülü çıkar, kafı söndür; düzelmiyorsa tüpü çıkar; ağızdan ve stomadan O₂; stomadan yeni tüp veya ağızdan entübasyon (laringektomi değilse).")),
 ],
 [NTSP, UTD("Overview of tracheostomy", "tracheostomy emergency")])

# ---------------------------------------------------------------- Diş travması
konu("dis-travmasi-ve-avulsiyon", "Diş travması ve avülsiyon", CH, "IADT 2020",
 ["Daimi diş avülsiyonu: dişi kökünden tutma, tacından tut; kirliyse 10 sn suyla durula, hemen yerine yerleştir (ideal: 15-20 dk içinde).",
  "Hemen yerleştirilemiyorsa saklama: süt, SF, hastanın tükürüğü (yanağında) veya özel saklama solüsyonu; suda saklama.",
  "Ağız dışında kuru süre 60 dakikayı geçerse prognoz kötüleşir.",
  "Süt dişi (yaklaşık 6 yaş altında) yerine yerleştirilmez (daimi diş tomurcuğuna zarar).",
  "Yerine konan diş esnek atelle sabitlenir; tetanoz, antibiyotik (doksisiklin > 12 yaş veya amoksisilin) ve 24-48 saatte diş hekimi."],
 [
  B("kirik", "Diş kırıkları (Ellis)", 2,
    tb(["Sınıf", "Tutulum", "Yaklaşım"],
       ["Ellis I", "Mine", "Pürüzleri düzelt, diş hekimine rutin"],
       ["Ellis II", "Dentin (sarı)", "Kalsiyum hidroksit veya cam iyonomer ile kapat, 24 saatte diş hekimi"],
       ["Ellis III", "Pulpa (pembe, kanama)", "Diş acil; nemli gazlı bezle kapat, analjezi"],
       refs=["iadt20"]),
    li("Kayıp diş parçası bulunamazsa aspirasyon (akciğer grafisi) ve dudak içinde yabancı cisim düşün.",
       refs=["iadt20"])),
  enteresan(
    "Avülse dişin kök yüzeyindeki periodontal ligament hücreleri kurudukça ölür; sütte saklanan diş, bu hücreleri saatlerce canlı tutabilir. Bu yüzden 'süte koy' kuralı okul ve spor kulüplerinde öğretilir."),
  hatirlatma(
    "Tacından tut.",
    "Hemen yerine koy.",
    "Süt veya tükürük.",
    "Süt dişi yerine konmaz."),
  sinav(
    "Avülse daimi dişte en önemli prognostik faktör ağız dışı kuru süredir.",
    "Ellis III kırıkta pulpa açığa çıkmıştır."),
  pratik(
    "Telefonda arayan ebeveyne dişi tacından tutup yıkamadan (ya da 10 sn durulayıp) yerine koymasını öğret.",
    "Yüz travmalı hastada diş sayısını kontrol et; eksik diş aspirasyon olabilir."),
  vakalar(
    vaka("Kurgu vaka", "14 yaşında, basketbolda üst ön kesici dişi çıkmış, 20 dakikadır sütte.",
         "Yaklaşım?",
         "Daimi diş avülsiyonu: dişi SF ile nazikçe durula, yuvayı yıka, dişi tacından tutarak yerine yerleştir, esnek atel (diş hekimi), doksisiklin, tetanoz; 24-48 saatte diş hekimi.")),
 ],
 [IADT, UTD("Evaluation and management of dental injuries in children", "tooth avulsion")])

# ---------------------------------------------------------------- Dental enfeksiyon
konu("dental-enfeksiyon", "Dental enfeksiyon", CH, "ADA 2019 antibiyotik rehberi",
 ["Pulpitis ve lokal periapikal apsede antibiyotik çoğu zaman gerekmez; asıl tedavi diş hekiminin drenaj ve kanal tedavisi veya çekimidir.",
  "Antibiyotik endikasyonu: sistemik bulgular (ateş, halsizlik), yayılan şişlik veya selülit, lenfadenopati, ağız açmada kısıtlılık.",
  "Seçim: amoksisilin 500 mg günde 3 kez veya penisilin V 500 mg günde 4 kez, 3-7 gün; alerjide azitromisin veya klindamisin (C. difficile riski).",
  "Analjezi: ibuprofen 400 mg + parasetamol 1 g kombinasyonu opioidlerden daha etkili.",
  "Yayılma bulgusu (ağız tabanı şişliği, trismus, yutma güçlüğü, boyun şişliği): derin boyun enfeksiyonu, BT ve KBB/çene cerrahisi."],
 [
  B("tablo", "Karar", 2,
    tb(["Durum", "Antibiyotik", "Diğer"],
       ["Pulpitis, lokal ağrı", "Hayır", "Analjezi, diş hekimi"],
       ["Lokal apse, sistemik bulgu yok", "Hayır (drenaj hemen yapılamıyorsa düşünülebilir)", "Drenaj, diş hekimi"],
       ["Sistemik bulgu veya yayılan şişlik", "Evet", "Diş hekimi 24 saat içinde"],
       ["Trismus, ağız tabanı, boyun şişliği", "IV", "BT, cerrahi, havayolu"],
       refs=["adaab19"])),
  enteresan(
    "Diş ağrısı için yazılan antibiyotikler, toplumdaki antibiyotik reçetelerinin önemli bir kısmını oluşturur; oysa çoğu diş ağrısında antibiyotik ağrıyı azaltmaz."),
  hatirlatma(
    "Drenaj asıl tedavi.",
    "Sistemik bulgu varsa antibiyotik.",
    "İbuprofen + parasetamol.",
    "Yayılmayı ara."),
  sinav(
    "Alt azı dişlerin enfeksiyonu submandibular boşluğa yayılır (Ludwig).",
    "Üst köpek dişi enfeksiyonu kavernöz sinüs trombozuna yol açabilir."),
  pratik(
    "Fluktuasyon veren intraoral apseyi acilde küçük bir insizyonla drene edebilirsin.",
    "Diş ağrısı için tekrar tekrar gelen hastaya opioid yerine diş hekimine erişim planı ver."),
  vakalar(
    vaka("Kurgu vaka", "35 yaşında, 3 gündür alt azı diş ağrısı ve yanakta şişlik, ateş 38,3 °C, ağız açıklığı normal, ağız tabanı yumuşak.",
         "Yaklaşım?",
         "Sistemik bulgulu odontojenik enfeksiyon: amoksisilin 500 mg günde 3 kez (veya ağır ise IV), ibuprofen + parasetamol, 24 saat içinde diş hekimi; trismus veya ağız tabanı şişliği gelişirse BT.")),
 ],
 [ADA_AB, UTD("Complications, diagnosis, and treatment of odontogenic infections", "dental abscess antibiotics")])

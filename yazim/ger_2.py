from yazim import *
from kaynakca import UTD
from kaynakca_ger import *

CH = "geriatri-ve-ozel-gruplar"

# ---------------------------------------------------------------- Palyatif
konu("palyatif-bakim-ve-son-donem", "Palyatif bakım ve son dönem", CH, "Derlemeler",
 ["Palyatif bakım tedaviyi bırakmak değil, belirtileri kontrol edip hastanın hedeflerine uygun bakım vermektir.",
  "Hedef görüşmesi: hasta ne biliyor, ne istiyor, neden korkuyor? Tıbbi gerçekleri sade dille anlat; ortak karar ver.",
  "Dispne: opioid (morfin) dispneyi güvenle azaltır; fan, pozisyon, hipoksemide O₂.",
  "Son saatler: hırıltılı solunum (ölüm hırıltısı) için pozisyon ve antikolinerjik; terminal ajitasyonda midazolam.",
  "Yasal çerçeve ve 'canlandırma yapılmasın' kararları ülkeye göre değişir; kurum politikası ve aile ile birlikte belgelenmiş karar [T]."],
 [
  B("ilac", "Belirti kontrolü (opioid naif erişkin)", 3,
    tb(["Belirti", "İlaç ve doz"],
       ["Ağrı / dispne", "Morfin 2,5-5 mg oral veya 1-2,5 mg SC/IV, gerekirse 1-2 saatte bir"],
       ["Bulantı", "Haloperidol 0,5-1 mg SC/oral veya metoklopramid 10 mg"],
       ["Terminal ajitasyon", "Midazolam 2,5-5 mg SC, gerekirse tekrar"],
       ["Ölüm hırıltısı", "Butilskopolamin 20 mg SC veya glikopirolat 0,2 mg SC; pozisyon"],
       ["Anksiyete", "Lorazepam 0,5-1 mg dil altı"],
       refs=["palyatif"]),
    li("Opioid kullanan hastada ani doz için günlük toplam dozun yaklaşık 1/6'sı kullanılır.",
       "Opioidlerle birlikte laksatif başla.",
       "Son dönemde oral alım azalması normaldir; agresif IV sıvı ödem ve sekresyonları artırabilir.",
       refs=["palyatif"])),
  enteresan(
    "Modern palyatif bakım hareketini 1967'de Londra'da St Christopher's Hospice'i kuran hemşire, sosyal hizmet uzmanı ve hekim Cicely Saunders başlattı; 'toplam ağrı' kavramıyla fiziksel, ruhsal, sosyal ve manevi acıyı birlikte ele aldı."),
  hatirlatma(
    "Hedefleri sor.",
    "Morfin dispneyi azaltır.",
    "Hırıltıya antikolinerjik.",
    "Kararları belgele."),
  sinav(
    "Uygun dozda opioid son dönem hastada yaşamı kısaltmaz.",
    "Çift etki ilkesi: amaç belirti kontrolüyse öngörülen yan etki etik olarak kabul edilebilir."),
  pratik(
    "Aileye sessiz, özel bir alan sağla; ölüm hırıltısının hastaya acı vermediğini açıkla.",
    "Hastanın evde bakım ekibine veya palyatif servise erken ulaş."),
  vakalar(
    vaka("Kurgu vaka", "Metastatik akciğer kanserli 74 yaşında erkek, artan nefes darlığı; hasta ve ailesi entübasyon istemediğini belirtiyor, opioid kullanmıyor.",
         "Yaklaşım?",
         "Hedeflere uygun bakım: oturur pozisyon, fan, hipoksemide O₂, morfin 1-2 mg SC/IV, anksiyete için lorazepam; kararları kayda geçir, palyatif ekip.")),
 ],
 [PALYATIF, UTD("Palliative care: Overview of symptoms in advanced illness", "palliative care emergency department dyspnea")])

# ---------------------------------------------------------------- Böbrek nakilli
konu("bobrek-nakilli-hasta", "Böbrek nakilli hasta", CH, "KDIGO 2009 + derlemeler",
 ["Ateş, kreatinin yükselmesi veya greft bölgesinde ağrı: rejeksiyon, enfeksiyon, obstrüksiyon veya ilaç toksisitesi; nakil merkezine erken haber.",
  "Bağışıklık baskılayıcı ilaçları kesme; IV gerekiyorsa nakil ekibiyle planla.",
  "Takrolimus ve siklosporin ile güçlü etkileşimler: makrolidler, azoller, diltiazem/verapamil düzeyi artırır; rifampisin, karbamazepin, fenitoin azaltır.",
  "Fırsatçı enfeksiyonlar: CMV, PJP, BK virüsü, listeria, tüberküloz; ateş bulgusu baskılanmış olabilir.",
  "Kronik steroid kullanan hastada stres dozu (hidrokortizon 100 mg IV) düşün; NSAİİ ve nefrotoksik ilaçlardan kaçın."],
 [
  B("yaklasim", "Yaklaşım", 3,
    tb(["Durum", "Tetkik ve adım"],
       ["Kreatinin yüksek", "Greft Doppler USG, idrar, ilaç düzeyi (takrolimus), hacim durumu"],
       ["Ateş", "Kültürler, akciğer grafisi, CMV PCR; düşük eşikle geniş spektrum antibiyotik"],
       ["İshal", "C. difficile, CMV kolit; mikofenolat yan etkisi"],
       ["Görüntüleme", "Greft sağ veya sol iliak fossada; kontrast kararını nefrolojiyle ver"],
       refs=["kdigotx09", "nakil"]),
    li("Antibiyotik seçerken etkileşim: klaritromisin ve eritromisin yerine azitromisin (daha az etkileşim) tercih edilebilir; florokinolonlar ve beta-laktamlar genellikle güvenli.",
       "Hiperkalemi ve hipomagnezemi kalsinörin inhibitörleriyle sık.",
       refs=["nakil"])),
  enteresan(
    "İlk başarılı böbrek nakli 1954'te Boston'da tek yumurta ikizleri arasında yapıldı; bağışıklık baskılayıcı ilaçlar olmadan uyumlu olabilmesinin nedeni ikizlerin genetik olarak aynı olmasıydı."),
  hatirlatma(
    "Nakil merkezini ara.",
    "İmmünsüpresanı kesme.",
    "Takrolimus etkileşimleri.",
    "Ateş: geniş spektrum."),
  sinav(
    "Akut rejeksiyon en sık ilk 6 ayda görülür.",
    "PJP profilaksisi (TMP-SMX) nakil sonrası ilk aylarda rutindir."),
  pratik(
    "Yeni ilaç başlamadan önce eczacı veya nakil ekibiyle etkileşimi kontrol et.",
    "Greft üzerinden kan alma ve damar yolu açma (fistül kolunda) yapma."),
  vakalar(
    vaka("Kurgu vaka", "2 yıl önce böbrek nakli olan, takrolimus kullanan hasta; sinüzit için klaritromisin başlanmış, şimdi tremor ve kreatinin 1,2'den 2,4'e yükselmiş.",
         "Yaklaşım?",
         "Takrolimus toksisitesi (klaritromisin etkileşimi): klaritromisini kes, takrolimus düzeyi, sıvı, K ve Mg, greft Doppler; nakil ekibi ile doz ayarı.")),
 ],
 [KDIGO_TX, NAKIL, UTD("Kidney transplantation in adults: Overview of care of the adult kidney transplant recipient", "kidney transplant recipient emergency")])

# ---------------------------------------------------------------- LVAD
konu("lvad-hastasi", "LVAD hastası", CH, "AHA 2017 + Long 2019",
 ["Sürekli akımlı LVAD'de nabız genellikle alınamaz; KB Doppler ile ölçülür (ilk duyulan ses ≈ ortalama arter basıncı), hedef OAB 70-90 mmHg [T].",
  "Önce cihazı dinle (uğultu) ve kontrolörün alarmlarına bak; hastanın VAD koordinatörünü ve bakım verenini ara (kart ve çanta yanındadır).",
  "Yanıtsız hastada: cihaz çalışmıyorsa veya OAB < 50 mmHg ve ETCO₂ < 20 mmHg ise göğüs basısı yap (AHA 2017).",
  "Sık sorunlar: GİS kanama (AVM, antikoagülasyon), pompa trombozu (hemoliz, LDH yüksek, güç artışı), driveline enfeksiyonu, aritmi, inme, emme olayı (hipovolemi).",
  "VT/VF çoğu zaman tolere edilebilir; hemodinamiye göre kardiyoversiyon veya defibrilasyon (pedler pompadan uzak) güvenlidir."],
 [
  B("sorun", "Sorunlar", 3,
    tb(["Durum", "İpucu", "Yaklaşım"],
       ["Emme olayı (suction)", "Düşük akım alarmı, hipotansiyon, hipovolemi, aritmi", "Sıvı bolusu, hızı düşürme (koordinatör)"],
       ["Pompa trombozu", "Güç artışı, koyu idrar, LDH > 2,5 kat", "Heparin, VAD merkezi"],
       ["GİS kanama", "Melena, anemi", "Transfüzyon, antikoagülasyonun koordinatörle ayarı, endoskopi"],
       ["Driveline enfeksiyonu", "Çıkış yerinde akıntı, ateş", "Kültür, antibiyotik (stafilokok, psödomonas)"],
       ["Sağ kalp yetmezliği", "JVD, ödem, düşük akım", "İnotrop, VAD merkezi"],
       ["İnme", "Fokal bulgu", "BT; tromboliz genellikle kontrendike (antikoagülasyon), trombektomi düşünülebilir"],
       refs=["lvadaha17", "lvadrev"]),
    li("SpO₂ ve nabız oksimetre nabız olmadığından ölçülemeyebilir; arter kan gazı veya serebral oksimetri.",
       "Driveline kablosunu ve bataryayı asla ayırma; MR çekilmez.",
       refs=["lvadrev"])),
  enteresan(
    "Sürekli akımlı LVAD'li bir kişinin nabzı alınamaz ve 'kalp sesi' yerine sürekli bir uğultu duyulur; sağlıklı göründükleri halde klasik ölçümlerle 'nabızsız' olabilirler."),
  hatirlatma(
    "Doppler ile OAB.",
    "Cihazı dinle, koordinatörü ara.",
    "OAB < 50 + ETCO₂ < 20: CPR.",
    "Kablo ve bataryaya dokunma."),
  sinav(
    "LVAD hastalarında edinilmiş von Willebrand sendromu GİS kanamaya katkıda bulunur.",
    "Pompa trombozunun en iyi göstergelerinden biri LDH yüksekliğidir."),
  pratik(
    "Hastanın yanındaki yedek batarya ve kontrolörü acile getirtin.",
    "Defibrilasyon pedlerini pompadan uzak (ön-arka) yerleştir."),
  vakalar(
    vaka("Kurgu vaka", "LVAD'li 58 yaşında erkek, baş dönmesi ve melena; Doppler OAB 58 mmHg, kontrolörde düşük akım alarmı, Hb 6,8.",
         "Yaklaşım?",
         "GİS kanama + emme olayı: eritrosit transfüzyonu, sıvı, VAD koordinatörü ile antikoagülasyon kararı, gastroenteroloji (endoskopi).")),
 ],
 [LVAD, LVAD_REV, UTD("Management of long-term mechanical circulatory support during acute illness", "LVAD emergency")])

# ---------------------------------------------------------------- Obez hasta
konu("obez-hasta", "Obez hasta", CH, "Janmahasatian 2005 + SOBA/AAGBI 2015",
 ["Obez hastada havayolu: güç maske ventilasyonu ve hızlı desatürasyon; rampa pozisyonu (kulak tragusu-sternum hizası), baş yukarı, NIV/HFNC ile preoksijenasyon.",
  "İlaç dozu: lipofilik ve hidrofilik ilaçlar farklı ağırlık ölçütleri gerektirir (gerçek, ideal, yağsız veya düzeltilmiş ağırlık).",
  "Fizik muayene ve görüntüleme sınırlı; masa ve cihaz kilo sınırlarını kontrol et.",
  "Obezite hipoventilasyon sendromunda hiperkapni; yüksek O₂ hiperkapniyi artırabilir, hedef SpO₂ %88-92.",
  "Basınç yarası, DVT, kompartman ve rabdomiyoliz riski; uygun boy KB manşonu (yanlış yüksek ölçüm)."],
 [
  B("kilo", "Ağırlık hesapları", 3,
    formul("obez", "İdeal, yağsız ve düzeltilmiş ağırlık",
           [gir("boy", "Boy", "cm", 170, 140, 210, 1), gir("kg", "Gerçek ağırlık", "kg", 130, 40, 300, 1), gir("cins", "Cinsiyet (1 erkek, 2 kadın)", "", 1, 1, 2, 1)],
           [cik("VKİ", "kg / pow(boy/100, 2)", "kg/m²", 1),
            cik("İdeal ağırlık (Devine)", "(cins == 1 ? 50 : 45.5) + 0.91*(boy - 152.4)", "kg", 0),
            cik("Yağsız ağırlık (Janmahasatian)", "cins == 1 ? 9270*kg / (6680 + 216*kg/pow(boy/100, 2)) : 9270*kg / (8780 + 244*kg/pow(boy/100, 2))", "kg", 0),
            cik("Düzeltilmiş ağırlık", "((cins == 1 ? 50 : 45.5) + 0.91*(boy - 152.4)) + 0.4*(kg - ((cins == 1 ? 50 : 45.5) + 0.91*(boy - 152.4)))", "kg", 0)],
           note="Düzeltilmiş ağırlık = ideal + 0,4 × (gerçek − ideal)."),
    tb(["İlaç", "Ağırlık ölçütü"],
       ["Süksinilkolin", "Gerçek ağırlık"],
       ["Roküronyum", "İdeal (veya yağsız) ağırlık"],
       ["Propofol (indüksiyon), etomidat, ketamin", "Yağsız ağırlık"],
       ["Fentanil, morfin", "Yağsız ağırlık; titre et"],
       ["Heparin yükleme", "Gerçek ağırlık (protokol üst sınırıyla)"],
       ["Enoksaparin tedavi", "Gerçek ağırlık; anti-Xa izlemi düşün"],
       ["Vankomisin yükleme", "Gerçek ağırlık (en çok 3 g)"],
       ["Aminoglikozid", "Düzeltilmiş ağırlık"],
       refs=["obezdoz", "obezaw"])),
  enteresan(
    "Yağsız ağırlık gerçek ağırlıkla doğrusal artmaz; çok obez bir kişide gerçek ağırlık iki katına çıksa bile yağsız ağırlık yalnızca biraz artar. Bu yüzden indüksiyon ilaçlarını gerçek ağırlığa göre vermek ciddi hipotansiyon yapabilir."),
  hatirlatma(
    "Rampa pozisyonu.",
    "NIV ile preoksijenasyon.",
    "Doğru ağırlık ölçütü.",
    "Uygun KB manşonu."),
  sinav(
    "Obez hastada fonksiyonel rezidüel kapasite azalır, desatürasyon hızlanır.",
    "Süksinilkolin gerçek ağırlıkla dozlanır (psödokolinesteraz artışı)."),
  pratik(
    "Entübasyon öncesi rampa için battaniye veya özel yastık kullan; kulak memesi sternumla aynı hizada olsun.",
    "Krikotiroid membranı entübasyon öncesi USG ile işaretle."),
  vakalar(
    vaka("Kurgu vaka", "170 cm, 130 kg erkek, RSI gerekecek.",
         "Ağırlıklar ve dozlar?",
         "İdeal ≈ 66 kg, yağsız ≈ 73 kg. Ketamin 1 mg/kg yağsıza göre ≈ 73 mg, roküronyum 1,2 mg/kg ideale göre ≈ 80 mg (veya süksinilkolin 1,5 mg/kg gerçek ağırlıkla ≈ 195 mg); rampa ve NIV ile preoksijenasyon.")),
 ],
 [OBEZ, OBEZ_AW, UTD("Emergency airway management in the morbidly obese patient", "obese patient drug dosing")])

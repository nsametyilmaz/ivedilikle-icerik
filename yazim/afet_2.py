from yazim import *
from kaynakca import UTD
from kaynakca_afet import *

CH = "hastane-oncesi-afet-yonetim"

# ---------------------------------------------------------------- Adli rapor
konu("adli-rapor-ve-olgular", "Adli rapor ve olgular", CH, "ATK Yaralama Suçları Rehberi 2019",
 ["Adli olgu: travma, zehirlenme, cinsel saldırı, istismar, intihar girişimi, şüpheli ölüm, iş kazası, trafik kazası gibi suç şüphesi olan durumlar; sağlık çalışanı bildirmekle yükümlüdür (TCK 280).",
  "Adli rapor muayene bulgularını tarafsız, ayrıntılı ve tıbbi terimlerle anlatır: yaranın yeri, boyutu, şekli, rengi, kenarları.",
  "Kesin rapor için ATK rehberindeki başlıklar: yaşamsal tehlike, basit tıbbi müdahale ile giderilebilirlik (BTM), kemik kırığının hayati fonksiyona etkisi, duyu veya organ işlevinde zayıflama, yüzde sabit iz.",
  "Kesin rapor için tetkik ve konsültasyon sonuçları gerekiyorsa geçici rapor düzenlenir, kesin rapor sonra verilir.",
  "Delil zinciri: giysiler kâğıt torbada, örnekler etiketli ve mühürlü, teslim alan-teslim eden kaydı."],
 [
  B("rapor", "Raporda kullanılan kavramlar", 3,
    tb(["Kavram", "Açıklama"],
       ["Basit tıbbi müdahale (BTM)", "Yaralanmanın, ayaktan pansuman, sütür, ağrı kesici gibi basit müdahaleyle giderilebilmesi; yatış, cerrahi, kırık genellikle 'giderilemez'"],
       ["Yaşamsal tehlike", "Somut olarak yaşamı tehdit eden durum (şok, masif kanama, kafa içi kanama, pnömotoraks vb.)"],
       ["Kemik kırığı derecesi", "Kırığın hayat fonksiyonlarına etkisi (1-6 arası) adli tıp uzmanınca belirlenir"],
       ["Yüzde sabit iz", "İyileşme sonrası değerlendirilir (genellikle 6 ay)"],
       refs=["atkrehber"]),
    li("'Darp' veya 'saldırı' gibi hukuki ifadeler yerine gözlemi yaz: 'sol periorbital 3 × 2 cm mor-kırmızı ekimoz'.",
       "Hastanın ifadesini tırnak içinde, kendi sözleriyle kaydet.",
       "Fotoğraf çekiminde hastanın onamını al; cetvel kullan.",
       refs=["atkrehber"])),
  enteresan(
    "Ekimozun rengine bakarak yaşını kesin belirlemek mümkün değildir; renk değişimi kişiye, derinliğe ve bölgeye göre çok farklıdır. Bu yüzden raporda 'yeni' veya 'eski' yerine renk tarif edilmelidir."),
  hatirlatma(
    "Bildirim yükümlülüğü.",
    "Gözlemi yaz, yorumu değil.",
    "BTM ve yaşamsal tehlike.",
    "Delil zinciri."),
  sinav(
    "TCK 280: sağlık mesleği mensubunun suçu bildirmemesi suçtur.",
    "Kesin raporun süreleri ve kırık dereceleri ATK rehberine göre belirlenir."),
  pratik(
    "Adli olguyu triyajda işaretle; giysileri ve örnekleri baştan doğru sakla.",
    "Raporu hasta taburcu olmadan tamamla; sonradan hatırlamak zordur."),
  vakalar(
    vaka("Kurgu vaka", "Kavga sonrası gelen hasta; sol kaşta 2 cm kesi (sütür gerekli), burunda deformite ve grafide nazal kırık.",
         "Rapor?",
         "Bulguları ölçüleriyle tarif et; nazal kırık nedeniyle 'basit tıbbi müdahale ile giderilemez'; yaşamsal tehlike yok; kemik kırığı derecesi için adli tıp değerlendirmesi; KBB kontrolü sonrası kesin rapor.")),
 ],
 [ATK_RAPOR, UTD("Forensic aspects of emergency medicine / injury documentation", "forensic documentation emergency")])

# ---------------------------------------------------------------- Onam
konu("aydinlatilmis-onam-ve-tibbi-hukuk", "Aydınlatılmış onam ve tıbbi hukuk", CH, "Hasta Hakları Yönetmeliği + etik ilkeler",
 ["Aydınlatılmış onam: tanı, önerilen girişim, yarar, risk, alternatifler ve hiçbir şey yapmamanın sonuçları hastanın anlayacağı dilde anlatılır.",
  "Karar verme kapasitesi: bilgiyi anlama, kendi durumuna uygulama, mantık yürütme, seçimini ifade etme. Kapasite karar ve zamana özeldir.",
  "Acil durumda (hayati tehlike, gecikmenin zarar vereceği durum) ve hasta onam veremiyorsa, onam beklenmeden gerekli tıbbi müdahale yapılabilir [T].",
  "18 yaş altında onamı veli veya vasi verir; acil durumda müdahale geciktirilmez.",
  "Kapasitesi olan hasta tedaviyi reddedebilir: riskleri anlat, alternatif öner, 'tıbbi tavsiyeye rağmen ayrılma' kaydını ayrıntılı tut, kapıyı açık bırak."],
 [
  B("kapasite", "Kapasite değerlendirmesi", 3,
    tb(["Ölçüt", "Soru örneği"],
       ["Anlama", "Size durumunuz ve önerilen tedavi hakkında ne söyledim?"],
       ["Durumuna uygulama", "Bu bilgilerin size ne anlama geldiğini düşünüyorsunuz?"],
       ["Mantık yürütme", "Neden bu seçeneği tercih ediyorsunuz?"],
       ["Seçimi ifade", "Ne yapmak istiyorsunuz?"],
       refs=["trhasta"]),
    li("Zehirlenme, deliryum, ağır ağrı veya hipoksi kapasiteyi geçici bozabilir; tekrar değerlendir.",
       "Tedaviyi reddeden hastanın kararını, verilen bilgiyi ve tanıkları kayda geçir.",
       refs=["trhasta"])),
  enteresan(
    "Aydınlatılmış onam kavramı, 2. Dünya Savaşı'ndaki insan deneylerinin ardından 1947 Nürnberg Kodu ile tıp etiğinin temel taşı oldu."),
  hatirlatma(
    "Anlaşılır dil.",
    "Kapasite: 4 ölçüt.",
    "Acil durumda müdahale.",
    "Reddi belgele."),
  sinav(
    "Kapasite tıbbi bir değerlendirmedir; ehliyet (yetkinlik) hukuki bir kavramdır.",
    "Kapasite karar-özeldir: basit kararlar için var, karmaşık kararlar için olmayabilir."),
  pratik(
    "Onam formunu imzalatmak tek başına yeterli değildir; görüşmenin içeriğini dosyaya yaz.",
    "Tedaviyi reddeden hastaya fikrini değiştirirse her zaman dönebileceğini söyle."),
  vakalar(
    vaka("Kurgu vaka", "Göğüs ağrısı ve ST yükselmesi olan 55 yaşında hasta, bilinci açık ve oryante; anjiyografiyi reddediyor.",
         "Yaklaşım?",
         "Kapasiteyi değerlendir (4 ölçüt); riskleri (ölüm dahil) anlaşılır dille anlat, ailesiyle konuşmayı öner, alternatif (ilaç tedavisi) sun; kararını, verilen bilgileri ve tanıkları ayrıntılı kaydet.")),
 ],
 [TR_HASTA, UTD("Informed procedural consent / assessment of decision-making capacity", "decision making capacity emergency")])

# ---------------------------------------------------------------- Ölüm belgesi ve beyin ölümü
konu("olum-belgesi-ve-beyin-olumu", "Ölüm belgesi ve beyin ölümü", CH, "AAN 2023 + Sağlık Bakanlığı mevzuatı",
 ["Doğal ölümde ölüm belgesi hekim tarafından Ölüm Bildirim Sistemi (ÖBS) üzerinden düzenlenir; ölüm nedeni zinciri (doğrudan, ara, altta yatan) doğru sırayla yazılır.",
  "Adli şüphe olan ölümlerde (travma, zehirlenme, şüpheli, ani beklenmedik ölüm, hastaneye gelişte ölü) ölüm belgesi düzenlenmez; savcılığa bildirilir [T].",
  "Ölüm nedeni olarak 'kardiyak arrest' veya 'solunum durması' yazılmaz (ölüm şekli, neden değil).",
  "Beyin ölümü: bilinen ve geri dönüşümsüz neden + koma + beyin sapı reflekslerinin yokluğu + apne testi; taklitçiler (hipotermi, ilaç, metabolik) dışlanmalı.",
  "Türkiye'de beyin ölümü tanısı mevzuatta tanımlı uzmanlardan oluşan kurul tarafından konur; donör kazanımı için organ nakli koordinatörüne erken bildirim [T]."],
 [
  B("bo", "Beyin ölümü değerlendirmesi", 3,
    tb(["Adım", "Ayrıntı"],
       ["Ön koşullar", "Nedeni bilinen ağır beyin hasarı; ısı > 36 °C; sistolik KB ≥ 100 mmHg; sedatif/kas gevşetici etkisi yok; ağır metabolik bozukluk yok"],
       ["Koma", "Ağrılı uyarana serebral yanıt yok"],
       ["Beyin sapı refleksleri", "Pupil, kornea, okülosefalik, okülovestibüler, öksürük ve öğürme refleksleri yok"],
       ["Apne testi", "PaCO₂ ≥ 60 mmHg ve bazalin ≥ 20 mmHg üstünde iken solunum çabası yok"],
       ["Yardımcı testler", "Apne testi yapılamıyorsa veya mevzuat gerektiriyorsa (BTA, sintigrafi, EEG, TKD)"],
       refs=["aanbd23", "trorgan"]),
    li("Ölüm nedeni zinciri örneği: (a) Beyin herniasyonu, (b) Akut subdural hematom, (c) Düşme (adli olgu ise belge savcılıkça).",
       refs=["trorgan"])),
  enteresan(
    "Beyin ölümü kavramı 1968'de Harvard Tıp Fakültesi komitesinin 'geri dönüşümsüz koma' tanımıyla ortaya çıktı; organ naklinin gelişimiyle tıbbi ve hukuki bir zorunluluk haline geldi."),
  hatirlatma(
    "ÖBS'de neden zinciri.",
    "Adli şüphede belge yok.",
    "'Kardiyak arrest' neden değil.",
    "Beyin ölümünde taklitçileri dışla."),
  sinav(
    "Spinal refleksler (Lazarus işareti) beyin ölümüyle uyumludur.",
    "Hipotermi ve sedatif etkisi beyin ölümü değerlendirmesini geçersiz kılar."),
  pratik(
    "Aileye ölüm haberini sessiz bir odada, açık ve net 'öldü' kelimesiyle ver; örtmeceden kaçın.",
    "Ölüm belgesini düzenlemeden önce adli olgu olup olmadığına karar ver."),
  vakalar(
    vaka("Kurgu vaka", "Evde ölü bulunan 80 yaşında, bilinen metastatik kanser hastası; travma bulgusu yok, ailesi ve aile hekimi kayıtları mevcut.",
         "Belge?",
         "Doğal ölüm ve adli şüphe yoksa ÖBS'den ölüm belgesi: (a) doğrudan neden olarak klinik tablo (ör. kanser kaşeksisi veya pnömoni; 'kardiyak arrest' değil), (c) altta yatan metastatik kanser; şüphe varsa savcılığa bildirim.")),
 ],
 [AAN_BO, TR_ORGAN, UTD("Diagnosis of brain death in adults", "brain death determination")])

# ---------------------------------------------------------------- Kalabalık
konu("acil-serviste-kalabalik", "Acil serviste kalabalık", CH, "Morley 2018 sistematik derlemesi",
 ["Kalabalık 'girdi-işlem-çıktı' modeliyle açıklanır; en büyük neden çıktıdır: yatış kararı verilen hastaların acilde beklemesi (boarding).",
  "Kalabalık ölüm, tedavi gecikmesi (antibiyotik, analjezi), hata ve personel tükenmişliğini artırır.",
  "Etkili çözümler: hastane genelinde tam kapasite protokolü, erken taburculuk ve yatak yönetimi, hızlı yol (fast track), triyajda hekim, ayrılmış akış (split flow).",
  "Acilde bekleyen yatışlı hastanın bakımı da acil ekibinin sorumluluğundadır; yeniden değerlendirme ve tedavi aksamamalı.",
  "Ölçütler: kapıdan hekime süre, kalış süresi, haber verilmeden ayrılma oranı, boarding süresi."],
 [
  B("model", "Girdi-işlem-çıktı", 2,
    tb(["Bileşen", "Örnek", "Çözüm"],
       ["Girdi", "Acil olmayan başvurular, salgınlar, birinci basamağa erişim", "Yönlendirme, birinci basamak güçlendirme"],
       ["İşlem", "Laboratuvar ve görüntüleme gecikmesi, konsültasyon", "Hızlı yol, triyajda istem, konsültasyon süre standardı"],
       ["Çıktı", "Yatak yokluğu, boarding", "Tam kapasite protokolü, taburculuk saatleri, transfer"],
       refs=["kalabalik"])),
  enteresan(
    "Kalabalığı en çok azaltan müdahale acil servis içinde değil, hastanenin geri kalanındadır: yatışlı hastaları koridorlara (servislere) dağıtan 'tam kapasite protokolü', acil kalabalığını servislere paylaştırarak riski azaltır."),
  hatirlatma(
    "Asıl sorun çıktı.",
    "Kalabalık öldürür.",
    "Hastane geneli çözüm.",
    "Bekleyen hastayı tekrar değerlendir."),
  sinav(
    "Boarding: yatış kararı verildikten sonra acilde bekleme.",
    "Haber vermeden ayrılma oranı kalabalığın bir göstergesidir."),
  pratik(
    "Vardiya başında bekleyen yatışlı hastaları listele ve sorumlularını belirle.",
    "Kalabalıkta bile triyajda bekleyenleri belirli aralıklarla yeniden değerlendir."),
  vakalar(
    vaka("Kurgu vaka", "Kış gecesi, acilde 25 yatışlı hasta yatak bekliyor; triyajda bekleme 3 saate çıkmış.",
         "Yönetimsel adımlar?",
         "Nöbetçi idareciye bildir, tam kapasite protokolünü başlat, hızlı yol ve triyajda hekim, servislerden taburculukları hızlandır, bekleyen hastaların yeniden değerlendirmesini planla.")),
 ],
 [KALABALIK, UTD("Emergency department crowding: Causes, consequences, and solutions", "emergency department crowding boarding")])

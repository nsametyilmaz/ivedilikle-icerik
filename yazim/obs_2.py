from yazim import *
from kaynakca import UTD
from kaynakca_obs import *

CH = "obstetri-ve-jinekoloji"

# ---------------------------------------------------------------- Postpartum kanama
konu("postpartum-kanama", "Postpartum kanama", CH, "WHO 2023 + RCOG GTG 52 + WOMAN",
 ["Postpartum kanama (PPK): doğumdan sonra ≥ 500 mL kan kaybı veya hemodinamiyi bozan kanama; ≥ 1000 mL majör.",
  "Nedenler 4T: Tonus (atoni, %70), Travma (yırtık, uterus inversiyonu), Tissue/doku (plasenta kalıntısı), Trombin (koagülopati).",
  "WHO 2023 paketi (bundle): uterus masajı, oksitosin, traneksamik asit, IV sıvı, muayene ve eskalasyon, aynı anda başlatılır.",
  "Traneksamik asit 1 g IV 10 dakikada, doğumdan sonra ilk 3 saat içinde; kanama sürerse 30 dk sonra 1 g daha.",
  "Kan kaybı hep olduğundan az tahmin edilir; şok indeksi (nabız/sistolik KB) ≥ 1 alarmdır."],
 [
  B("ilac", "Uterotonikler", 3,
    tb(["İlaç", "Doz", "Kontrendikasyon"],
       ["Oksitosin", "10 U IM veya 5 U yavaş IV, ardından 40 U/500 mL infüzyon", ""],
       ["Ergometrin (metilergonovin)", "0,2 mg IM (2-4 saatte tekrar)", "Hipertansiyon, preeklampsi"],
       ["Karboprost (15-metil PGF2α)", "0,25 mg IM, 15 dk'da tekrar (en çok 8 doz)", "Astım"],
       ["Misoprostol", "800 µg dil altı", "Ateş, titreme"],
       ["Traneksamik asit", "1 g IV 10 dk, gerekirse 30 dk sonra 1 g", "İlk 3 saatte ver"],
       refs=["whopph23", "rcogpph", "woman"]),
    formul("si", "Şok indeksi",
           [gir("hr", "Nabız", "/dk", 115, 30, 250, 1), gir("sbp", "Sistolik KB", "mmHg", 95, 40, 250, 1)],
           [cik("Şok indeksi", "hr/sbp", "", 2)],
           note="Postpartum dönemde şok indeksi ≥ 0,9-1,0 masif transfüzyon ve yoğun bakım ihtiyacıyla ilişkilidir [T]."),
    li("Atonide bimanuel uterus basısı; balon tamponad (Bakri); dirençli kanamada cerrahi (B-Lynch, arter ligasyonu, histerektomi) veya embolizasyon.",
       "Fibrinojen < 2 g/L ise fibrinojen konsantresi veya kriyopresipitat.",
       "Uterus inversiyonu: plasentayı ayırmadan elle geri itme, uterotonikleri kes.",
       refs=["rcogpph"])),
  enteresan(
    "WOMAN çalışmasında 20.000'den fazla kadında ilk 3 saatte verilen traneksamik asit kanamaya bağlı ölümü yaklaşık üçte bir azalttı; ancak her saatlik gecikme yararı belirgin azaltıyordu."),
  hatirlatma(
    "4T: tonus, travma, doku, trombin.",
    "Masaj + oksitosin + TXA.",
    "Şok indeksi ≥ 1.",
    "Fibrinojen > 2 g/L."),
  sinav(
    "En sık PPK nedeni uterus atonisidir.",
    "Ergometrin hipertansif hastada kontrendikedir; karboprost astımda.",
    "Sheehan sendromu: postpartum kanamaya bağlı hipofiz nekrozu."),
  pratik(
    "Doğum sonrası uterusun sert ve göbek altında olup olmadığını elle kontrol et.",
    "Kan kaybını ped tartarak ölç (1 g ≈ 1 mL)."),
  vakalar(
    vaka("Kurgu vaka", "Acilde doğum yapan kadın, 20 dk sonra yoğun kanama; uterus yumuşak ve göbek üstünde, nabız 120, KB 90/55.",
         "Yaklaşım?",
         "Atoni: uterus masajı, oksitosin 5 U IV + infüzyon, TXA 1 g IV, iki geniş damar yolu, kan ürünü ve kadın doğum; yanıtsızsa ergometrin (hipertansiyon yoksa), misoprostol, bimanuel bası ve balon tamponad.")),
 ],
 [WHO_PPH, RCOG_PPH, WOMAN, UTD("Postpartum hemorrhage: Medical and minimally invasive management", "postpartum hemorrhage")])

# ---------------------------------------------------------------- Plasenta dekolmanı ve previa
konu("plasenta-dekolmani-ve-previa", "Plasenta dekolmanı ve previa", CH, "RCOG GTG 63",
 ["20. haftadan sonra vajinal kanamada plasenta yeri bilinmiyorsa dijital vajinal muayene yapma (previa kanamayı artırır).",
  "Plasenta dekolmanı: ağrılı kanama, sert ve hassas uterus, fetal distres; kanama görünmeyebilir (gizli).",
  "Plasenta previa: ağrısız, parlak kırmızı kanama; tanı USG ile.",
  "Travma sonrası gebede (≥ 20 hafta) en az 4-6 saat kardiyotokografi (CTG) izlemi; dekolman gecikmeli olabilir.",
  "Rh negatif gebeye anti-D; Kleihauer testi fetomaternal kanamanın miktarını gösterir."],
 [
  B("ayrim", "Ayırıcı tanı", 3,
    tb(["Özellik", "Dekolman", "Previa"],
       ["Ağrı", "Var", "Yok"],
       ["Uterus", "Sert, hassas, kasılmalı", "Yumuşak"],
       ["Kanama", "Koyu, görünenden fazla olabilir", "Parlak kırmızı, tekrarlayan"],
       ["Fetal durum", "Sık bozulur", "Genellikle iyi"],
       ["Risk", "Hipertansiyon, kokain, travma, sigara", "Geçirilmiş sezaryen, çoğul gebelik, ileri yaş"],
       ["Tanı", "Klinik (USG duyarlılığı düşük)", "USG"],
       refs=["rcogaph"]),
    li("Ağır dekolmanda DİK sık; fibrinojen < 2 g/L kötü işaret.",
       "Vasa previa: zarların yırtılmasıyla ani fetal kanama ve bradikardi.",
       refs=["rcogaph"])),
  enteresan(
    "Dekolmanda kan uterus kasının içine sızarsa uterus mor-mavi renk alır; buna Couvelaire uterusu denir ve sezaryen sırasında görülür."),
  hatirlatma(
    "Parmakla muayene yok.",
    "Ağrılı = dekolman, ağrısız = previa.",
    "Travmada 4-6 saat CTG.",
    "Anti-D."),
  sinav(
    "Plasenta dekolmanı travma sonrası en sık fetal ölüm nedenidir.",
    "Plasenta akreta spektrumu: previa + geçirilmiş sezaryen ile risk belirgin artar."),
  pratik(
    "Üçüncü trimester kanamada hastayı sol yan yatır, iki damar yolu, kan grubu, koagülasyon ve fibrinojen iste, kadın doğumu hemen çağır.",
    "Hafif travmalı gebeyi bile CTG olmadan taburcu etme."),
  vakalar(
    vaka("Kurgu vaka", "34 haftalık gebe, trafik kazası sonrası karın ağrısı ve az vajinal kanama; uterus sert ve hassas, fetal kalp hızı 100/dk.",
         "Yaklaşım?",
         "Plasenta dekolmanı şüphesi + fetal distres: sol yan pozisyon, O₂, iki damar yolu, kan ürünü hazırlığı, koagülasyon ve fibrinojen, Rh negatifse anti-D, acil kadın doğum (sezaryen).")),
 ],
 [RCOG_APH, UTD("Acute placental abruption: Pathophysiology, clinical features, diagnosis, and consequences", "placental abruption")])

# ---------------------------------------------------------------- Gebelikte tromboemboli
konu("gebelikte-tromboemboli", "Gebelikte tromboemboli", CH, "RCOG GTG 37b + Artemis (YEARS) çalışması",
 ["Gebelik ve postpartum dönem VTE riskini 4-6 kat artırır; en yüksek risk postpartum ilk 6 hafta.",
  "Gebelikte D-dimer fizyolojik olarak yükselir; gebeliğe uyarlanmış YEARS algoritması görüntülemeyi güvenle azaltır.",
  "Bacak bulgusu varsa önce bacak dopplerı; DVT varsa PE tedavisi başlanır, BTPA gerekmeyebilir.",
  "Görüntüleme: akciğer grafisi normalse V/Q veya BTPA; her ikisinin fetal radyasyonu düşüktür.",
  "Tedavi: DMAH (enoksaparin 1 mg/kg 12 saatte bir); varfarin ve DOAK kontrendike. Masif PE'de tromboliz gebelikte de uygulanabilir."],
 [
  B("years", "Gebeliğe uyarlanmış YEARS", 3,
    tb(["YEARS maddesi (DVT bulgusu, hemoptizi, en olası tanı PE)", "D-dimer eşiği", "Karar"],
       ["Hiçbiri yok", "< 1000 ng/mL", "PE dışlandı"],
       ["Hiçbiri yok", "≥ 1000 ng/mL", "BTPA"],
       ["≥ 1 madde", "< 500 ng/mL", "PE dışlandı"],
       ["≥ 1 madde", "≥ 500 ng/mL", "BTPA"],
       refs=["artemis"]),
    li("DVT bulgusu varsa önce kompresyon USG; DVT varsa tedavi, BTPA'ya gerek yok.",
       "Enoksaparin dozunu gebelik başındaki değil güncel ağırlığa göre hesapla.",
       refs=["rcogvte", "artemis"])),
  enteresan(
    "Gebelikte DVT'nin yaklaşık %80-90'ı sol bacakta görülür; sağ ortak iliak arter sol iliak veni sıkıştırır (May-Thurner benzeri anatomi) ve gebe uterus bunu artırır."),
  hatirlatma(
    "Gebelikte YEARS.",
    "Önce bacak dopplerı.",
    "DMAH, varfarin yok.",
    "Postpartum en riskli dönem."),
  sinav(
    "Varfarin teratojendir (embriyopati); DMAH plasentayı geçmez.",
    "Gebede BTPA'nın meme dokusuna radyasyonu V/Q'dan fazladır; fetal doz ikisinde de düşük."),
  pratik(
    "Gebede nefes darlığını 'gebeliğe bağlı' deyip geçme; taşikardi ve hipoksiyi araştır.",
    "Görüntülemeyi radyasyon korkusuyla erteleme; tanısız PE çok daha tehlikelidir."),
  vakalar(
    vaka("Kurgu vaka", "28 haftalık gebe, 2 gündür dispne, nabız 108, SpO₂ %95; bacak bulgusu yok, hemoptizi yok, PE en olası tanı değil; D-dimer 820 ng/mL.",
         "Görüntüleme gerekli mi?",
         "Gebeliğe uyarlanmış YEARS: madde yok ve D-dimer < 1000: PE dışlandı; başka nedeni araştır.")),
 ],
 [ARTEMIS, RCOG_VTE, UTD("Deep vein thrombosis in pregnancy: Epidemiology, pathogenesis, and diagnosis", "pulmonary embolism pregnancy")])

# ---------------------------------------------------------------- Over torsiyonu
konu("over-torsiyonu", "Over torsiyonu", CH, "ACOG 2019",
 ["Ani, tek taraflı, şiddetli pelvik ağrı + bulantı-kusma: over (adneks) torsiyonu düşün.",
  "Over kisti veya kitlesi (> 5 cm) riski artırır; gebelik ve IVF (over hiperstimülasyonu) de risk faktörüdür.",
  "Doppler USG'de akım olması torsiyonu dışlamaz; klinik şüphe yüksekse laparoskopi.",
  "Tedavi: laparoskopik detorsiyon; over koyu görünse bile çoğu zaman korunabilir.",
  "Çocuk ve ergenlerde de görülür; kız çocukta karın ağrısında akılda tut."],
 [
  B("tani", "Tanı ipuçları", 2,
    tb(["Bulgu", "Değer"],
       ["Büyümüş, ödemli over (karşıya göre büyük)", "En sık USG bulgusu"],
       ["Periferik foliküller (inci dizisi)", "Destekleyici"],
       ["Girdap (whirlpool) işareti", "Pedikül dönmesi, özgül"],
       ["Doppler akım yokluğu", "Özgül ama duyarsız (akım varken de torsiyon olabilir)"],
       refs=["acogtors"])),
  enteresan(
    "Over çift kanlanmaya sahiptir (over arteri ve uterin arter dalları); bu yüzden torsiyonda Doppler'de akım hâlâ görülebilir ve bu, tanıda en sık yanılgılardan biridir."),
  hatirlatma(
    "Ani tek taraflı ağrı + kusma.",
    "Doppler normal olabilir.",
    "Laparoskopi.",
    "Overi korumaya çalış."),
  sinav(
    "Over torsiyonu sağ tarafta daha sıktır (sigmoid sol tarafta yer kaplar).",
    "Detorsiyon sonrası ooforektomi rutin değildir."),
  pratik(
    "Ağrı dalgalanıyorsa (aralıklı torsiyon) tanıdan vazgeçme.",
    "Gebe, kist öyküsü veya IVF tedavisi soruştur."),
  vakalar(
    vaka("Kurgu vaka", "24 yaşında kadın, 3 saattir ani sağ alt kadran ağrısı, kusma; gebelik testi negatif, USG'de 7 cm sağ over kisti, Doppler akım var.",
         "Yaklaşım?",
         "Torsiyon dışlanmadı: analjezi, kadın doğum, tanısal laparoskopi ve detorsiyon.")),
 ],
 [ACOG_TORS, UTD("Ovarian and fallopian tube torsion", "adnexal torsion")])

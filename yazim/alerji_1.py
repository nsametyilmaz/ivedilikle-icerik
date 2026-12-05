from yazim import *
from kaynakca import UTD
from kaynakca_kbb import EAACI_URT, AAAAI_ILAC, PENFAST, ACR_KONTRAST, WAO_HAE

CH = "alerji-ve-immunoloji"

# ---------------------------------------------------------------- Ürtiker
konu("urtiker-ve-anjiyoodem", "Ürtiker ve anjiyoödem", CH, "EAACI/GA²LEN 2022",
 ["Ürtiker: kaşıntılı, kabarık, 24 saatten kısa sürede iz bırakmadan kaybolan lezyonlar; anjiyoödem daha derin şişlik.",
  "Önce anafilaksiyi dışla: solunum, dolaşım, GİS tutulumu veya hipotansiyon varsa adrenalin IM.",
  "Akut ürtikerin çoğu viral enfeksiyon, ilaç veya besin ile tetiklenir; çoğu zaman neden bulunamaz.",
  "Tedavi: ikinci kuşak antihistaminik (setirizin, desloratadin, feksofenadin); yanıtsızsa doz 4 katına kadar artırılabilir.",
  "Kısa süreli oral steroid (3-7 gün) şiddetli akut ürtikerde düşünülebilir; birinci kuşak antihistaminikler (sedasyon) tercih edilmez."],
 [
  B("tedavi", "Tedavi", 2,
    tb(["Durum", "Yaklaşım"],
       ["Akut ürtiker", "İkinci kuşak antihistaminik, tetikleyiciden kaçınma"],
       ["Şiddetli akut ürtiker", "+ prednizolon 20-40 mg/gün 3-7 gün"],
       ["Ürtiker + anjiyoödem", "Aynı; havayolunu değerlendir"],
       ["Ürtikersiz anjiyoödem", "Bradikinin aracılı olabilir (bkz. Anjiyoödem konusu)"],
       ["Kronik ürtiker (> 6 hafta)", "Poliklinik; yüksek doz antihistaminik, omalizumab"],
       refs=["eaaciurt22"]),
    li("Lezyonlar 24 saatten uzun sürüyor, ağrılı veya iz bırakıyorsa ürtikeryal vaskülit düşün.",
       refs=["eaaciurt22"])),
  enteresan(
    "Dermografizm (deriye çizilen çizginin kabarması) toplumun yaklaşık %2-5'inde vardır; deri üzerine kelime yazılarak 'deri sanatı' bile yapılabilir."),
  hatirlatma(
    "Anafilaksiyi dışla.",
    "İkinci kuşak antihistaminik.",
    "4 kata kadar doz.",
    "Kısa steroid."),
  sinav(
    "Akut ürtiker < 6 hafta, kronik ≥ 6 hafta.",
    "Çocukta akut ürtikerin en sık nedeni viral enfeksiyondur."),
  pratik(
    "Hastaya ilaç ve besin günlüğü tutmasını öner.",
    "NSAİİ ürtikeri kötüleştirebilir; analjezide parasetamol öner."),
  vakalar(
    vaka("Kurgu vaka", "25 yaşında kadın, 1 gündür yaygın kaşıntılı kabarıklıklar; ses, solunum ve KB normal, dudakta hafif şişlik.",
         "Tedavi?",
         "Akut ürtiker + hafif anjiyoödem: setirizin 10 mg (gerekirse günde 2-4 kez), kısa prednizolon düşünülebilir; anafilaksi belirtilerini ve adrenalin oto-enjektör gereksinimini değerlendir.")),
 ],
 [EAACI_URT, WAO_HAE, UTD("New-onset urticaria", "acute urticaria treatment")])

# ---------------------------------------------------------------- İlaç alerjisi
konu("ilac-alerjisi", "İlaç alerjisi", CH, "AAAAI/ACAAI 2022 + PEN-FAST",
 ["'Penisilin alerjisi' etiketi olanların %90'ından fazlası aslında alerjik değildir; gereksiz geniş spektrum antibiyotik direnç ve maliyet getirir.",
  "Öyküyü ayrıntılı al: ne zaman, ne reaksiyonu (ürtiker, anafilaksi, SJS), tedavi gerekti mi?",
  "Penisilin alerjisinde sefalosporinlerle çapraz reaksiyon düşüktür (yaklaşık %1-2); benzer yan zinciri olmayan sefalosporinler (ör. sefazolin, seftriakson) genellikle güvenle verilebilir.",
  "Ağır gecikmiş reaksiyon (SJS/TEN, DRESS) öyküsünde aynı sınıf ilaçlardan kaçın.",
  "Reaksiyonu tıbbi kayda ayrıntılı yaz (ilaç, reaksiyon, tarih)."],
 [
  B("penfast", "PEN-FAST skoru", 3,
    skor("penfast", "PEN-FAST",
         [("Reaksiyon 5 yıl içinde (F)", 2), ("Anafilaksi/anjiyoödem veya ağır deri reaksiyonu (A/S)", 2), ("Reaksiyon tedavi gerektirdi (T)", 1)],
         [(0, 0, "Çok düşük risk (< %1)", "low", None), (1, 2, "Düşük risk (≈ %5): doğrudan oral provokasyon düşünülebilir", "low", None),
          (3, 3, "Orta risk (≈ %20)", "mid", None), (4, 5, "Yüksek risk (≈ %50): alerji uzmanı", "high", None)],
         note="Hasta penisilin alerjisi bildiriyorsa uygulanır. < 3 düşük risk."),
    tb(["Reaksiyon", "Tip", "Not"],
       ["Ürtiker, anjiyoödem, anafilaksi", "Hemen (IgE)", "1 saat içinde; provokasyon dikkatle"],
       ["Makülopapüler döküntü", "Gecikmiş (T hücre)", "Günler sonra; çoğu hafif"],
       ["SJS/TEN, DRESS, AGEP", "Ağır gecikmiş", "İlaç ve sınıfı bir daha verilmez"],
       refs=["aaaaidrug22", "penfast"])),
  enteresan(
    "Amoksisilin alan Epstein-Barr virüs (mononükleoz) hastalarının çoğunda döküntü çıkar; bu gerçek bir penisilin alerjisi değildir ama yıllarca yanlış 'alerji' etiketi olarak kalabilir."),
  hatirlatma(
    "Çoğu etiket yanlış.",
    "Sefalosporin çoğu zaman güvenli.",
    "Ağır deri reaksiyonu: sınıftan kaçın.",
    "Kaydı ayrıntılı yaz."),
  sinav(
    "Penisilin ile karbapenem arasındaki çapraz reaksiyon %1'in altındadır.",
    "Sefalosporin çapraz reaksiyonu yan zincir benzerliğine bağlıdır (ör. amoksisilin-sefaleksin)."),
  pratik(
    "Sepsiste 'penisilin alerjisi' nedeniyle ilk dozu geciktirme; uygun bir beta-laktamı seç.",
    "Hastaya reaksiyonun ne olduğunu sor; 'mide bulantısı' alerji değildir."),
  vakalar(
    vaka("Kurgu vaka", "Çocukken penisilin sonrası 'döküntü' öyküsü olan 45 yaşında hasta, selülit; tedavi gerekmemiş, başka reaksiyon yok.",
         "Yaklaşım?",
         "PEN-FAST 0 (çok düşük risk): sefaleksin veya sefazolin güvenle verilebilir; alerji etiketini kaldırmak için doğrudan oral amoksisilin provokasyonu düşünülebilir.")),
 ],
 [AAAAI_ILAC, PENFAST, UTD("Penicillin allergy: Immediate reactions", "penicillin allergy evaluation")])

# ---------------------------------------------------------------- Kontrast reaksiyonu
konu("kontrast-reaksiyonu", "Kontrast reaksiyonu", CH, "ACR Kontrast Madde Kılavuzu 2024",
 ["İyotlu kontrast reaksiyonları çoğunlukla hafif (ürtiker, kaşıntı, bulantı); ağır reaksiyon nadirdir (≈ %0,04).",
  "Ağır reaksiyon (bronkospazm, larenks ödemi, hipotansiyon): anafilaksi gibi tedavi et, adrenalin IM 0,5 mg.",
  "Vazovagal reaksiyon: hipotansiyon + bradikardi; bacak yükseltme, IV sıvı, atropin 0,6-1 mg.",
  "Deniz ürünü alerjisi kontrast alerjisi riskini anlamlı artırmaz; premedikasyon gerekmez.",
  "Önceki orta-ağır reaksiyonda alternatif tetkik veya farklı kontrast + premedikasyon (prednizolon 50 mg 13, 7 ve 1 saat önce + difenhidramin 50 mg 1 saat önce); acilde hızlı IV rejim."],
 [
  B("tedavi", "Reaksiyona göre tedavi", 3,
    tb(["Reaksiyon", "Tedavi"],
       ["Hafif ürtiker", "Gözlem, gerekirse antihistaminik"],
       ["Yaygın ürtiker", "Antihistaminik; ilerlerse adrenalin IM"],
       ["Bronkospazm", "O₂, salbutamol; ağırsa adrenalin IM"],
       ["Larenks ödemi", "Adrenalin IM, O₂, havayolu"],
       ["Hipotansiyon + taşikardi (anafilaksi)", "Adrenalin IM, bacak yükseltme, SF 1-2 L"],
       ["Hipotansiyon + bradikardi (vazovagal)", "Bacak yükseltme, SF, atropin"],
       ["Hipertansif kriz", "Nitrogliserin, labetalol; feokromositoma düşün"],
       refs=["acrcm"]),
    li("Acil hızlı premedikasyon (ACR): metilprednizolon 40 mg veya hidrokortizon 200 mg IV 4 saatte bir kontrasta kadar + difenhidramin 50 mg IV 1 saat önce; 4-5 saatten kısa steroid etkisi kanıtlanmamıştır.",
       "Premedikasyon reaksiyonu tamamen önlemez (atılım reaksiyonu).",
       refs=["acrcm"])),
  enteresan(
    "Kontrast sonrası akut böbrek hasarı (kontrast nefropatisi) korkusu uzun yıllar abartıldı; güncel büyük gözlemsel çalışmalar IV kontrastın böbrek fonksiyonu normal hastada AKI riskini anlamlı artırmadığını gösteriyor."),
  hatirlatma(
    "Ağır: adrenalin IM.",
    "Vazovagal: atropin.",
    "Deniz ürünü önemli değil.",
    "Premedikasyon her şeyi önlemez."),
  sinav(
    "Kontrast reaksiyonları alerjik benzeri (anafilaktoid) ve fizyolojik (bulantı, sıcaklık hissi, vazovagal) olarak ayrılır.",
    "Gadolinyum reaksiyonları iyotlu kontrasttan daha nadirdir."),
  pratik(
    "Kontrastlı tetkik yapılan yerde adrenalin, oksijen ve havayolu malzemesi hazır olmalı.",
    "Reaksiyonu ve kullanılan kontrastın adını hasta kaydına yaz."),
  vakalar(
    vaka("Kurgu vaka", "BT için kontrast verilen hasta 2 dakika sonra hırıltı, yaygın ürtiker ve KB 80/50.",
         "Tedavi?",
         "Ağır kontrast reaksiyonu (anafilaksi): adrenalin 0,5 mg IM, O₂, bacak yükseltme, SF 1-2 L bolus, salbutamol; yanıtsızsa adrenalin infüzyonu.")),
 ],
 [ACR_KONTRAST, UTD("Immediate hypersensitivity reactions to radiocontrast media", "contrast reaction treatment")])

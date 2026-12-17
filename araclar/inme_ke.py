# Akut iskemik inmede IV tromboliz (tPA: alteplaz, tenekteplaz) endikasyon ve kontrendikasyonları.
# İnme konusu (yazim/noro_inme.py) ve ilaç kartları (yazim/ilac_trombolitik.py) aynı tabloyu kullanır.
# Dayanak: AHA/ASA 2026 kılavuzu ve UpToDate "Approach to reperfusion therapy" Tablo 1 (Kasım 2026);
# metin kendi Türkçe özetimizdir.
from yazim import *

R = ("ais26", "utdrep")

ENDIKASYON = tb(
    ["tPA endikasyonu (iki koşul birlikte)", "Açıklama"],
    ["Engelleyici nörolojik defisit yapan iskemik inme", "NIHSS puanından bağımsız. Muayene sırasında düzelme olsa da defisit engelleyici kaldıkça tedavi edilir."],
    ["Başlangıçtan bu yana < 4,5 saat", "Başlangıç bilinmiyorsa hastanın en son normal (veya bazal durumunda) görüldüğü saat (SGS) esas alınır."],
    refs=R)

ENGELLEYICI = tanim("Engelleyici defisit nedir?", items=[
    "Tam hemianopsi: NIHSS 3. madde ≥ 2.",
    "Ağır afazi: NIHSS 9. madde ≥ 2.",
    "Birden fazla duyuda ağır ihmal veya söndürme: NIHSS 11. madde ≥ 2.",
    "Yerçekimine karşı sürekli çabayı kısıtlayan herhangi bir güçsüzlük: NIHSS 5 veya 6. madde ≥ 2.",
    "Toplam NIHSS > 5 yapan her defisit.",
    "Hasta, ailesi veya hekimin engelleyici saydığı her kalıcı defisit: yürüme ataksisi, disfaji, diplopi gibi NIHSS'in yakalamadığı bulgular; piyanistte ince motor kayıp, spikerde dizartri."],
    tone="turuncu", tag="NIHSS 0-5 olsa da", refs=R)

KESIN = tb(
    ["tPA kesin (mutlak) kontrendikasyonları", "Ayrıntı"],
    ["**Öykü**", ""],
    ["Orta-ağır travmatik beyin hasarı", "Son 14 gün içinde"],
    ["Beyin veya omurilik cerrahisi (intrakraniyal, intraspinal)", "Son 14 gün içinde"],
    ["Omurilik yaralanması", "Son 3 ay içinde"],
    ["İntraaksiyel intrakraniyal tümör", "Beyin parankiminden köken alan (glioma, metastaz). Ekstraaksiyel tümör (menenjiyom) kontrendikasyon değildir"],
    ["**Klinik**", ""],
    ["Düşürülemeyen kan basıncı", "Sistolik ≥ 185 veya diyastolik ≥ 110 mmHg (IV tedaviyle altına inerse verilebilir)"],
    ["Aktif iç kanama", "GİS, GÜS, retroperitoneal vb."],
    ["İnfektif endokardit düşündüren tablo", "Ateş, üfürüm, embolik bulgular. Bu hastaya trombektomi yine yapılabilir"],
    ["Bilinen veya şüpheli arkus aorta diseksiyonu", "Göğüs-sırt ağrısı, nabız veya tansiyon farkı, geniş mediasten"],
    ["Beyin MR'ında ARIA", "Amiloid ilişkili görüntüleme anormalliği (lekanemab, donanemab, aducanumab kullanan Alzheimer hastası)"],
    ["Ağır koagülopati", "Aşağıdaki hematolojik eşikler dahil"],
    ["**Hematolojik**", ""],
    ["Trombosit < 100.000/mm³", "Trombositopeni şüphesi yoksa sonucu bekleme; çıkarsa infüzyonu durdur"],
    ["Antikoagülan kullanırken INR > 1,7, PT > 15 sn veya aPTT > 40 sn", "Antikoagülan kullanan veya kullanıp kullanmadığı bilinmeyen hastada sonuç beklenir"],
    ["**Beyin BT**", ""],
    ["Kanama", "İntraserebral kanama veya subaraknoid kanama"],
    ["Geri dönüşsüz hasarı gösteren geniş, belirgin hipodansite", "Silik erken iskemik değişiklikler (hafif hipodansite, gri-beyaz cevher ayrımı kaybı, hiperdens arter) kontrendikasyon değildir"],
    refs=R)

GORECELI = tb(
    ["tPA göreceli kontrendikasyonları", "Not"],
    ["Serum glukozu < 50 mg/dL", "Düzeltilir; defisit sürüyorsa tromboliz verilebilir"],
    ["İnme öncesi engellilik (demans dahil)", "Ortak karar; gözlemsel veriler yarar görülebileceğini gösteriyor"],
    ["DOAK kullanımı", "Son doz > 48 saat önce (böbrek işlevi normal) veya ilaca özgü test (anti-Xa, trombin zamanı, ekarin) normalse büyük olasılıkla güvenli"],
    ["Son 3 ayda iskemik inme", ""],
    ["Geçirilmiş intraserebral kanama", "Eski listelerde kesindi; 2026 listesinde göreceli"],
    ["Kafa dışı majör travma", "14 gün ile 3 ay arasında"],
    ["Kafa dışı majör cerrahi", "Son 10 gün içinde"],
    ["GİS veya GÜS kanaması", "Son 21 gün içinde"],
    ["İntrakraniyal arter diseksiyonu", "Servikal (kafa dışı) diseksiyon ise yarar genelde ağır basar"],
    ["Tedavi edilmemiş intrakraniyal vasküler malformasyon", "AVM, kavernom"],
    ["Son 3 ayda STEMI", "Yakın MI sonrası trombolizde perikardiyal kanama ve tamponad bildirildi"],
    ["Akut perikardit", ""],
    ["Sol atriyum veya sol ventrikül trombüsü", ""],
    ["Aktif sistemik malignite", ""],
    ["Gebelik ve lohusalık", "Orta-ağır inmede beklenen yarar uterus kanaması riskinden büyükse verilebilir"],
    ["Dural ponksiyon (LP, spinal anestezi)", "Son 7 gün içinde"],
    ["Bası yapılamayan yerden arter ponksiyonu", "Son 7 gün içinde"],
    ["Orta-ağır travmatik beyin hasarı", "14 gün ile 3 ay arasında"],
    ["Beyin veya omurilik cerrahisi", "14 gün ile 3 ay arasında"],
    refs=R)

YARAR = tb(
    ["Yararın genelde riske ağır bastığı durumlar (KE değil)", ""],
    ["Kafa dışı servikal arter diseksiyonu", ""],
    ["Ekstraaksiyel intrakraniyal tümör", "Ör. menenjiyom"],
    ["Anjiyografi sırasında gelişen inme", ""],
    ["Rüptüre olmamış intrakraniyal anevrizma", ""],
    ["Uzak geçmişte GİS veya GÜS kanaması", ""],
    ["Uzak geçmişte miyokard enfarktüsü", ""],
    ["İnme mi taklitçi mi emin olamamak", "Taklitçilerde tromboliz sonrası kanama yaklaşık %1"],
    ["Madde kullanımıyla ilişkili inme", "Kokain, amfetamin"],
    ["Moyamoya hastalığında inme", ""],
    ["Bilinen orak hücre hastalığında inme", ""],
    refs=R)

KURAL = li(
    "Göreceli kontrendikasyon 'verme' demek değildir: yarar ve risk tartılarak bir veya daha fazla göreceli kontrendikasyona rağmen tromboliz verilebilir.",
    "Tromboliz öncesi zorunlu tek kan testi glukozdur. Trombosit, INR, aPTT sonuçları yalnız şu üç durumda beklenir: kanama bozukluğu veya trombositopeni şüphesi, antikoagülan kullanımı (heparin, varfarin, DOAK), antikoagülan kullanımının bilinmemesi.",
    "Sonuç beklenmeden başlanan hastada trombosit < 100.000, INR > 1,7, PT > 15 sn veya aPTT > 40 sn çıkarsa infüzyon durdurulur.",
    "Hızlı tarama: 'Ağızdan antikoagülan alıyor mu? Heparin veya DMAH alıyor mu? Hemodiyaliz hastası mı?' Üçüne de 'hayır' cevabı (DOAK öncesi bir çalışmada) normal PT ve aPTT'yi %100 duyarlılıkla öngördü.",
    "Terapötik dozda DMAH son 24 saatte yapıldıysa tromboliz önerilmez. Tromboliz öncesi antiagregan (tekli veya ikili) kullanımı kontrendikasyon değildir.",
    "Hızla düzelen belirtiler yalnız kalan defisit engelleyici olmaktan çıktıysa tedaviyi engeller. Düzelmeyi izlemek için tedaviyi geciktirme.",
    refs=R)

DEGISEN = tb(
    ["Eski listelerde dışlama nedeniydi", "Bugün"],
    ["Yaş > 80", "Kontrendikasyon değil; yarar genç hastalarla benzer"],
    ["NIHSS > 25", "Kontrendikasyon değil; kanama riski artar ama yarar korunur"],
    ["3-4,5 saatte: diyabet + eski inme, oral antikoagülan (INR ≤ 1,7)", "ECASS-3'ün dışlama kriterleriydi; artık dışlanmıyor"],
    ["İnme başlangıcında nöbet", "Defisitin inmeye bağlı olduğu düşünülüyorsa (ör. BT anjiyoda tıkanıklık) verilebilir"],
    ["Mikrokanama (MR'da SWI/GRE)", "MR'a bakmak için tromboliz geciktirilmez; > 10 mikrokanamada risk artabilir"],
    ["Hemodiyaliz hastası", "aPTT normalse verilebilir"],
    ["Hafif ama engelleyici inme (NIHSS 0-5)", "Tromboliz adayı. Engelleyici olmayan hafif inmede ise tromboliz yerine ikili antiagregan"],
    refs=("ais26", "utdrep", "utdivt"))

KONTROL = skor("tpa-ke-kontrol", "tPA kontrendikasyon kontrol listesi (inme)", [
    ("KESİN · Kafa BT'de kanama", 100),
    ("KESİN · BT'de geniş, belirgin hipodansite (geri dönüşsüz hasar)", 100),
    ("KESİN · Düşürülemeyen KB ≥ 185/110 mmHg", 100),
    ("KESİN · Aktif iç kanama", 100),
    ("KESİN · İnfektif endokardit şüphesi", 100),
    ("KESİN · Arkus aorta diseksiyonu şüphesi", 100),
    ("KESİN · Son 14 günde orta-ağır kafa travması veya beyin/omurilik cerrahisi", 100),
    ("KESİN · Son 3 ayda omurilik yaralanması", 100),
    ("KESİN · İntraaksiyel beyin tümörü", 100),
    ("KESİN · MR'da ARIA (anti-amiloid tedavi)", 100),
    ("KESİN · Trombosit < 100.000 veya antikoagülanla INR > 1,7 / PT > 15 sn / aPTT > 40 sn", 100),
    ("Göreceli · Glukoz < 50 mg/dL (düzeltilince yeniden bak)", 1),
    ("Göreceli · Son 48 saatte DOAK (test normal değil)", 1),
    ("Göreceli · Son 3 ayda iskemik inme", 1),
    ("Göreceli · Geçirilmiş intraserebral kanama", 1),
    ("Göreceli · 14 gün-3 ay arası orta-ağır kafa travması veya nöroşirürji", 1),
    ("Göreceli · Kafa dışı majör travma (14 gün-3 ay) veya cerrahi (son 10 gün)", 1),
    ("Göreceli · Son 21 günde GİS veya GÜS kanaması", 1),
    ("Göreceli · Son 7 günde LP/dural ponksiyon veya bası yapılamayan arter ponksiyonu", 1),
    ("Göreceli · İntrakraniyal arter diseksiyonu veya tedavisiz vasküler malformasyon", 1),
    ("Göreceli · Son 3 ayda STEMI, akut perikardit, sol kalp trombüsü", 1),
    ("Göreceli · Aktif sistemik malignite", 1),
    ("Göreceli · Gebelik veya lohusalık", 1),
    ("Göreceli · İnme öncesi belirgin engellilik", 1),
   ], [(0, 0, "İşaretli kontrendikasyon yok: diğer koşullar uygunsa tromboliz ver", "low", "Engelleyici defisit + < 4,5 saat + glukoz kontrol edildi + KB < 185/110."),
       (1, 99, "Yalnız göreceli kontrendikasyon: yarar-risk tart", "mid", "Bir veya daha fazla göreceli kontrendikasyona rağmen verilebilir; inmenin ağırlığını ve trombektomi seçeneğini hesaba kat."),
       (100, None, "En az bir KESİN kontrendikasyon: IV tromboliz verme", "high", "Büyük damar tıkanıklığı varsa trombektomi yine seçenek olabilir.")],
   note="Puanın kendisi anlamsız: kesin = 100, göreceli = 1. Sonuç satırına bak. Liste AHA/ASA 2026 temelli özettir; tam ayrıntı için üstteki tablolar.")


def ke_bolumu(key="tpa-kontrendikasyon", minutes=5):
    """İnme trombolizinin endikasyon ve kontrendikasyonları: aynı bölüm inme konusunda ve ilaç kartlarında."""
    return B(key, "tPA kontrendikasyonları (inmede tromboliz: kesin ve göreceli)", minutes,
             anamesaj("Trombolitik kontrendikasyonları (tromboliz kontrendikasyonları, tPA veya rt-PA kontrendikasyonları; alteplaz ve tenekteplaz için aynı) kesin ve göreceli olarak ikiye ayrılır. Kesin kontrendikasyonda tromboliz verilmez; göreceli kontrendikasyonda yarar ve risk tartılarak verilebilir. Tromboliz öncesi zorunlu tek kan testi glukozdur.",
                      refs=R),
             ENDIKASYON, ENGELLEYICI,
             KESIN, GORECELI, YARAR, KONTROL,
             alt("Laboratuvar beklenir mi? Uygulama kuralları", KURAL),
             alt("Eski listelerden bugüne değişenler", DEGISEN))

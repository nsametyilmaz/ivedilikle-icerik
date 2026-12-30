# TÜKMOS Acil Tıp Uzmanlık Eğitimi Çekirdek Müfredatı v2.4: girişimsel yetkinlikler tablosu.
# Samet isteği (11 Ara 2026): yalnız tablo olarak aktar; teorik konular yok. Zorunlu kutular yok (serbest=True).
from yazim import *

CH = "analjezi-sedasyon-girisimler"
# v2.4 PDF'in herkese açık resmi adresi bulunamadı; Samet'in gönderdiği kopya depoda (13 Ara 2026).
# Eski v2.3 resmi adresi: https://shgmtescil.saglik.gov.tr/Eklenti/29636/0/aciltipmufredatv23pdf.pdf
URL = "https://raw.githubusercontent.com/nsametyilmaz/ivedilikle-icerik/main/content/belgeler/tukmos-acil-tip-mufredat-v2.4.pdf"
TUKMOS = K("tukmos24", "Acil Tıp Uzmanlık Eğitimi Çekirdek Müfredatı v2.4 (3.7.2 Girişimsel yetkinlikler, s. 13-16; 6 Rotasyon hedefleri, s. 21-26)",
           "TUKMOS (T.C. Sağlık Bakanlığı Tıpta Uzmanlık Kurulu)", "11.09.2019'dan itibaren geçerli", 2019,
           "guideline", "free-copyright", URL)

H = ["İşlem", "Düzey"]


TUM = []  # (grup, işlem, düzey, kıdem): düzeye göre liste bu tablodan üretilir


def grup(baslik, *satirlar):
    for ad, d in satirlar:
        TUM.append((baslik, ad, d[2], d[-1]))
    return alt(baslik, tb(H, *satirlar, refs=["tukmos24"]), sub="%d işlem" % len(satirlar))


ANLAM = {1: "bilir, açıklar", 2: "gözetimle yapar", 3: "tipik olguda yapar", 4: "her olguda yapar"}


def rotasyon(baslik, sure, *satirlar):
    return alt(baslik, tb(H, *[[ad, "**%d** · %s" % (d, ANLAM[d])] for ad, d in satirlar], refs=["tukmos24"]),
               sub="%s · %d hedef" % (sure, len(satirlar)))


def duzey_listesi(d):
    gr = {}
    for g, ad, dz, k in TUM:
        if int(dz) == d:
            gr.setdefault(g, []).append(ad)
    n = sum(map(len, gr.values()))
    return alt("Düzey %d: %s" % (d, ANLAM[d]), tb(["Alan", "İşlemler"], *[[g, "; ".join(v)] for g, v in gr.items()], refs=["tukmos24"]),
               sub="%d işlem" % n)


konu("tukmos-girisimsel-yeterlilikler", "TÜKMOS girişimsel yeterlilikler", CH,
     "TUKMOS Acil Tıp Çekirdek Müfredatı v2.4 (2019)",
     ["Acil tıp uzmanlık öğrencisinin hangi girişimi hangi düzeyde yapabilmesi gerektiği (TUKMOS çekirdek müfredatı, girişimsel yetkinlikler tablosu).",
      "Düzey 1: bilir ve açıklar; 2: acil durumda kılavuz eşliğinde ya da gözetimle yapar; 3: karmaşık olmayan tipik olguda yapar; 4: her olguda yapar.",
      "Üç tablo var: 21 alanda 79 girişim, aynı girişimlerin düzeye göre listesi ve rotasyonlarda beklenen girişimsel hedefler.",
      "Rotasyon hedefi, uzmanlık sonunda beklenen düzeyden düşük olabilir: ör. lomber ponksiyon nöroloji rotasyonunda 1, uzmanlıkta 3.",
      "Tablolar müfredattan aktarıldı; teorik konular bu sayfada yok."],
     [
      B("duzeyler", "Düzey tanımları", 1,
        tb(["Düzey", "Tanım"],
           ["**1**", "Girişimin nasıl yapıldığı konusunda bilgi sahibi olma ve bu konuda gerektiğinde açıklama yapabilme."],
           ["**2**", "Acil bir durumda, kılavuz veya yönerge eşliğinde veya gözetim ve denetim altında bu girişimi yapabilme."],
           ["**3**", "Karmaşık olmayan, sık görülen tipik olgularda girişimi uygulayabilme."],
           ["**4**", "Karmaşık olsun veya olmasın her tür olguda girişimi uygulayabilme."],
           refs=["tukmos24"]),
        p("Kaynak: TUKMOS Acil Tıp Uzmanlık Eğitimi Çekirdek Müfredatı v2.4 (11.09.2019'dan itibaren geçerli), girişimsel yetkinlikler tablosu. "
          "Her satırda düzeyin yanında belgedeki **kıdem** (1 veya 2) de yazıyor: yetkinliğin müfredatta hangi kıdem grubunda yer aldığını gösterir. Belgeye göre nöbette ve ayaktan hastada sık gereken yetkinlikler 1. kıdemde sınıflanır. "
          "Asıl belgede her satırda öğrenme yöntemi (YE: yapılandırılmış eğitim, UE: uygulamalı eğitim, BE: bağımsız öğrenme) de yazar; tüm girişimlerde üçü birden geçiyor.",
          "tukmos24")),
      B("tablo", "Girişimsel yetkinlikler", 4,
        grup("Kardiyopulmoner resüsitasyon",
             ["Yetişkin ve çocuklarda kardiyopulmoner resüsitasyon (KPR)", "**4** · her olguda yapar · kıdem 1"]),
        grup("Acil hava yolu",
             ["Temel ve ileri hava yolu yönetimi", "**4** · her olguda yapar · kıdem 1"],
             ["Alternatif hava yolu yönetimi", "**3** · tipik olguda yapar · kıdem 1"],
             ["Zor hava yolu yönetimi", "**2** · gözetimle yapar · kıdem 1"]),
        grup("Kritik hasta yönetimi",
             ["Kritik hasta monitörizasyonu", "**4** · her olguda yapar · kıdem 1"],
             ["Hızlı ardışık entübasyon", "**4** · her olguda yapar · kıdem 1"],
             ["Girişimsel sedasyon ve analjezi", "**4** · her olguda yapar · kıdem 1"],
             ["İnvaziv ve non-invaziv mekanik ventilasyon", "**3** · tipik olguda yapar · kıdem 1"],
             ["Rejyonal anestezi teknikleri", "**1** · bilir, açıklar · kıdem 1"],
             ["Lokal, topikal anestezi", "**4** · her olguda yapar · kıdem 1"],
             ["EKG değerlendirme", "**4** · her olguda yapar · kıdem 1"]),
        grup("Solunum ve ventilasyonun değerlendirilmesi",
             ["Oksijen tedavisi", "**4** · her olguda yapar · kıdem 1"],
             ["Kan gazı analizi, pulse oksimetre ve kapnografi kullanımı", "**4** · her olguda yapar · kıdem 1"],
             ["Torasentez", "**3** · tipik olguda yapar · kıdem 1"],
             ["Göğüs tüpü uygulama, sualtı drenaj takibi", "**3** · tipik olguda yapar · kıdem 1"],
             ["Weaning", "**1** · bilir, açıklar · kıdem 2"]),
        grup("Dolaşım",
             ["Defibrilasyon, kardiyoversiyon", "**4** · her olguda yapar · kıdem 1"],
             ["Transkutanöz pacing", "**2** · gözetimle yapar · kıdem 1"],
             ["Acil perikardiyosentez", "**1** · bilir, açıklar · kıdem 2"],
             ["İnvaziv hemodinamik monitörizasyon", "**1** · bilir, açıklar · kıdem 1"]),
        grup("Vasküler yol",
             ["Santral venöz kateterizasyon", "**3** · tipik olguda yapar · kıdem 1"],
             ["İntraosseöz yol uygulama", "**2** · gözetimle yapar · kıdem 1"]),
        grup("KBB girişimleri",
             ["Nazal tampon uygulaması", "**3** · tipik olguda yapar · kıdem 1"],
             ["Yabancı cisim çıkarılması", "**3** · tipik olguda yapar · kıdem 2"],
             ["Krikotirotomi yapılması", "**1** · bilir, açıklar · kıdem 2"],
             ["Trakeostomi yapılması", "**1** · bilir, açıklar · kıdem 2"]),
        grup("Gastrointestinal girişimler",
             ["Nazogastrik sonda yerleştirme", "**4** · her olguda yapar · kıdem 1"],
             ["Herni redüksiyonu", "**2** · gözetimle yapar · kıdem 2"],
             ["Gastrik lavaj", "**4** · her olguda yapar · kıdem 1"],
             ["Abdominal parasentez", "**4** · her olguda yapar · kıdem 1"],
             ["Özofagus varisinde balon tamponad", "**1** · bilir, açıklar · kıdem 2"],
             ["Yabancı cisim çıkarılması", "**2** · gözetimle yapar · kıdem 2"]),
        grup("Genitoüriner girişimler",
             ["Mesane kateterizasyonu", "**3** · tipik olguda yapar · kıdem 1"],
             ["Suprapubik sistostomi", "**1** · bilir, açıklar · kıdem 2"],
             ["Testiküler torsiyon redüksiyonu", "**1** · bilir, açıklar · kıdem 2"],
             ["Yabancı cisim çıkarılması", "**1** · bilir, açıklar · kıdem 2"]),
        grup("Hijyenik girişim ve beceriler",
             ["Kimyasal, biyolojik, radyolojik ve nükleer dekontaminasyon", "**1** · bilir, açıklar · kıdem 2"]),
        grup("Kas-iskelet sistemi girişimleri",
             ["Eklem aspirasyonu", "**2** · gözetimle yapar · kıdem 2"],
             ["Fraktür immobilizasyonu", "**3** · tipik olguda yapar · kıdem 1"],
             ["Eklem dislokasyon redüksiyonu", "**3** · tipik olguda yapar · kıdem 1"],
             ["Omurga tahtası ve spinal immobilizasyon", "**4** · her olguda yapar · kıdem 1"],
             ["Splint uygulama (alçı, flaster, bandaj)", "**3** · tipik olguda yapar · kıdem 1"],
             ["Kompartman sendromu yönetimi", "**1** · bilir, açıklar · kıdem 2"],
             ["Fasiotomi", "**1** · bilir, açıklar · kıdem 2"],
             ["Eskarotomi", "**1** · bilir, açıklar · kıdem 2"]),
        grup("Nörolojik girişim ve beceriler",
             ["Lomber ponksiyon", "**3** · tipik olguda yapar · kıdem 1"]),
        grup("Obstetrik ve jinekolojik girişimler ve beceriler",
             ["Acil doğum", "**1** · bilir, açıklar · kıdem 2"],
             ["Perimortem sezaryen", "**1** · bilir, açıklar · kıdem 2"],
             ["Spekulumla vajinal muayene", "**1** · bilir, açıklar · kıdem 2"],
             ["Cinsel istismar olgusunun değerlendirilmesi", "**1** · bilir, açıklar · kıdem 2"]),
        grup("Oftalmik girişim ve beceriler",
             ["Yabancı cisim çıkarılması", "**1** · bilir, açıklar · kıdem 2"],
             ["Slit lamp", "**1** · bilir, açıklar · kıdem 2"],
             ["Lateral kantotomi", "**1** · bilir, açıklar · kıdem 2"],
             ["Göz içi basınç ölçümü", "**1** · bilir, açıklar · kıdem 2"]),
        grup("Ateş kontrol girişimleri",
             ["Isıtma ve soğutma tekniklerini uygulama", "**1** · bilir, açıklar · kıdem 2"],
             ["Alternatif ölçüm yöntemleri", "**1** · bilir, açıklar · kıdem 2"]),
        grup("Kritik hastanın transportu becerileri",
             ["Telekomünikasyon ve telemedisin uygulamaları", "**1** · bilir, açıklar · kıdem 2"],
             ["Hastane öncesi ve hastane içi hasta transportu", "**1** · bilir, açıklar · kıdem 1"]),
        grup("Yara bakımı",
             ["Apse insizyon ve drenajı", "**3** · tipik olguda yapar · kıdem 1"],
             ["Yumuşak doku yaralanmaları ve laserasyonların tedavisi", "**3** · tipik olguda yapar · kıdem 1"],
             ["Yara irrigasyonu ve yara bakımı", "**3** · tipik olguda yapar · kıdem 1"],
             ["Yara kapatma teknikleri (sütür, stapler, doku yapıştırıcısı)", "**3** · tipik olguda yapar · kıdem 1"],
             ["Yabancı cisim çıkarılması", "**2** · gözetimle yapar · kıdem 1"]),
        grup("Adli durumlar",
             ["Uygun adli bildirimleri yapma", "**3** · tipik olguda yapar · kıdem 1"],
             ["Adli kayıtların yazılması ve korunması", "**4** · her olguda yapar · kıdem 1"],
             ["Uygun örnek alma", "**1** · bilir, açıklar · kıdem 1"]),
        grup("Acilde görüntüleme yöntemleri",
             ["Yatak başı acil USG kullanımı", "**3** · tipik olguda yapar · kıdem 1"],
             ["Tomografi yorumlama", "**2** · gözetimle yapar · kıdem 1"],
             ["MR yorumlama", "**2** · gözetimle yapar · kıdem 1"],
             ["Direkt grafi yorumlama", "**3** · tipik olguda yapar · kıdem 1"],
             ["Retrograd sistoüretrogram", "**1** · bilir, açıklar · kıdem 2"],
             ["Yatak başı ekokardiyografi değerlendirme", "**2** · gözetimle yapar · kıdem 1"]),
        grup("Afet tıbbı",
             ["Afete hazırlık", "**1** · bilir, açıklar · kıdem 1"],
             ["Hastane afet planı düzenlemesi", "**1** · bilir, açıklar · kıdem 1"],
             ["Kitlesel yaralanmalı olay yönetimi", "**2** · gözetimle yapar · kıdem 1"]),
        grup("Akademik beceriler",
             ["Bilimsel sunum hazırlama", "**4** · her olguda yapar · kıdem 1"],
             ["Sözlü bildiri hazırlama", "**3** · tipik olguda yapar · kıdem 1"],
             ["Bilimsel makale hazırlama", "**2** · gözetimle yapar · kıdem 1"],
             ["Bilimsel çalışma planlama ve uygulama", "**2** · gözetimle yapar · kıdem 1"])),
      B("duzeye-gore", "Düzeye göre liste", 2,
        p("Önceki sayfadaki tablonun aynı 79 işlemi, bu kez beklenen düzeye göre gruplandı. En üstte bağımsız yapman beklenenler var.", "tukmos24"),
        duzey_listesi(4), duzey_listesi(3), duzey_listesi(2), duzey_listesi(1)),
      B("rotasyonlar", "Rotasyon hedefleri", 3,
        p("Müfredatın her rotasyon için yazdığı **girişimsel yetkinlik hedefleri** (s. 21-26). Belge bu başlığa bazı hasta yönetimi hedeflerini de koyuyor; olduğu gibi aktarıldı. Bu tablolarda kıdem yazmıyor.", "tukmos24"),
        rotasyon("Anesteziyoloji ve reanimasyon", "1 ay",
             ["Rejyonel anestezi ve periferik sinir blokları", 1], ["Uygun balon-valf-maske kullanımı", 2],
             ["Endotrakeal ve nazotrakeal entübasyon", 2], ["Zor hava yolu yönetimi", 1],
             ["Ameliyathane dışı anestezi ve bilinçli sedasyon uygulamaları", 2], ["Supraglottik hava yolu açma", 2],
             ["Cerrahi hava yolu açma", 1], ["Santral damar yolu açma ve kateterizasyon", 2], ["İntraarteriyel yol açma", 1]),
        rotasyon("Genel cerrahi", "1 ay",
             ["Apse drenajı", 2], ["Tromboze hemoroid tedavisi", 1], ["Uygun yara kapatma yöntemleri", 2], ["Yara bakımı", 2],
             ["Cerrahi hastalarında sıvı resüsitasyonu", 2]),
        rotasyon("İç hastalıkları", "1 ay",
             ["Uygun sıvı elektrolit tedavisi", 2], ["Yoğun bakıma yatış endikasyonu koyma", 2], ["Diyabetik ketoasidoz yönetimi", 2],
             ["ABY yönetimi", 2], ["GİS kanamalı hasta", 1], ["Hepatik yetmezlik yönetimi", 1]),
        rotasyon("Kardiyoloji", "1 ay",
             ["İleri monitörizasyon tekniklerinin uygulanması", 1], ["Disritmi yönetimi", 2],
             ["İskemik kalp hastalığı olan hastaların yönetimi", 2], ["Kalp yetmezliği olan hastaların yönetimi", 2],
             ["Geçici transvenöz pacemaker uygulaması", 1], ["Acil transtorasik ekokardiyografik değerlendirme", 2]),
        rotasyon("Çocuk sağlığı ve hastalıkları", "2 ay (1 ayı çocuk acilde önerilir)",
             ["Pediyatrik damar yolu açma", 2], ["Suprapubik mesane aspirasyonu", 1], ["Pediyatrik lomber ponksiyon", 1],
             ["Pediyatrik EKG yorumlaması", 2], ["Pediyatrik grafilerin yorumlanması", 2], ["Yenidoğan ve/veya çocuk resüsitasyonu", 2],
             ["Çocuk hastalarda ateş ayırıcı tanısını yapabilme", 2], ["Çocuklarda sıvı ve elektrolit tedavisi", 2],
             ["Sarılığı olan çocuklarda ayırıcı tanı ve yaklaşım", 1]),
        rotasyon("Kadın hastalıkları ve doğum", "1 ay",
             ["Düşük riskli gebelik ve doğum eyleminin yönetimi", 2], ["Komplike gebelik ve doğum eyleminin yönetimi", 1],
             ["Genital sistem travması geçiren gebe ve gebe olmayan hastaların değerlendirilmesi", 1],
             ["Genital ve pelvik enfeksiyöz hastalıkların yönetimi", 2], ["Cinsel tacize uğramış hastaları değerlendirme", 1],
             ["Vajinal kanaması olan gebe hastaların yönetimi", 2], ["Vajinal kanaması olan gebe olmayan hastaların yönetimi", 2]),
        rotasyon("Nöroloji", "1 ay, göğüs hastalıklarıyla seçmeli",
             ["İnme hastalarının yönetimi", 2], ["Santral sinir sistemi enfeksiyonu olan hastaların yönetimi", 1],
             ["Epileptik hastanın yönetimi", 2], ["Beyin tomografisinin değerlendirilmesi", 2],
             ["Beyin MR görüntülemesinin değerlendirilmesi", 2], ["Lomber ponksiyon", 1]),
        rotasyon("Göğüs hastalıkları", "1 ay, nörolojiyle seçmeli",
             ["Pulmoner emboli yönetimi", 2], ["Pnömoni hastalarının yönetimi", 2], ["Tüberküloz hastalarının yönetimi", 1],
             ["KOAH ve astım hastalarının yönetimi", 2], ["SFT değerlendirmesi", 1]),
        rotasyon("Ortopedi ve travmatoloji", "1 ay, radyolojiyle seçmeli",
             ["Ortopedik radyolojik değerlendirme", 2], ["Ekstremite stabilizasyon yöntemleri (atel, alçı dahil)", 2],
             ["Ekstansör tendon onarımı", 1], ["Kapalı kırık redüksiyonu", 1]),
        rotasyon("Radyoloji", "1 ay, ortopediyle seçmeli",
             ["Direkt grafi değerlendirme", 2], ["Bilgisayarlı tomografi değerlendirme", 2], ["MR değerlendirme", 1], ["USG değerlendirme", 1])),
     ],
     [TUKMOS],
     notu="Müfredat v2.4 ile yeniden karşılaştırıldı; düzeye göre liste ve 10 rotasyonun girişimsel hedefleri eklendi.",
     reviewNote="Kaynaktan olduğu gibi aktarıldı: TUKMOS Acil Tıp Çekirdek Müfredatı v2.4. Kesin düzey için asıl belgeye bak.",
     serbest=True)

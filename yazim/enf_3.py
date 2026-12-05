from yazim import *
from kaynakca import UTD
from kaynakca_enf import *

CH = "enfeksiyon"

# ---------------------------------------------------------------- Seyahat dönüşü ateş
konu("seyahat-donusu-ates", "Seyahat dönüşü ateş", CH, "CDC Yellow Book 2026",
 ["İlk soru: sıtma olabilir mi? Endemik bölgeden dönen her ateşli hastada sıtma dışlanana kadar test et.",
  "Öykü: nereye, ne zaman (kuluçka), ne yaptı (tatlı su, hayvan, böcek ısırığı, cinsel temas, çiğ gıda), aşı ve profilaksi.",
  "Viral hemorajik ateş riski (Ebola, Marburg, Lassa; son 21 gün içinde temas): hemen izolasyon ve halk sağlığına bildirim.",
  "Sık nedenler: sıtma, dang, tifo, riketsiyoz, chikungunya, influenza ve COVID-19, seyahatçi ishali.",
  "Dang şüphesinde NSAİİ ve aspirin verme (kanama riski)."],
 [
  B("tablo", "Bölgeye ve kuluçkaya göre", 3,
    tb(["Bölge", "Öncelikli düşün"],
       ["Sahra altı Afrika", "Sıtma (falciparum), riketsiyoz (Afrika kene ısırığı ateşi), şistozomiyaz (Katayama), tifo"],
       ["Güney ve Güneydoğu Asya", "Dang, tifo/paratifo, sıtma, chikungunya, leptospiroz, Japon ensefaliti"],
       ["Latin Amerika", "Dang, chikungunya, Zika, sıtma, leptospiroz"],
       ["Orta Doğu ve Arap Yarımadası", "Bruselloz, MERS (deve teması, hacı-umre), tifo"],
       refs=["yellow26"]),
    tb(["Kuluçka", "Örnek"],
       ["< 10 gün", "Dang, chikungunya, influenza, riketsiyoz, VHF (2-21 gün)"],
       ["10-21 gün", "Sıtma (falciparum), tifo, leptospiroz"],
       ["> 21 gün", "Sıtma (vivax/ovale), tüberküloz, hepatit, amip apsesi, bruselloz"],
       refs=["yellow26"])),
  B("dang", "Dang ve tifo (özet)", 2,
    li("Dang uyarı belirtileri: karın ağrısı, sürekli kusma, sıvı birikimi, mukozal kanama, letarji, karaciğer büyümesi, hematokrit artışı ile trombosit düşüşü; ateş düşerken kritik faz.",
       "Dang tedavisi destekleyici: parasetamol, sıvı (plazma kaçağına göre dikkatli), NSAİİ yok.",
       "Tifo: kademeli artan ateş, karın ağrısı, göreceli bradikardi, gül lekeleri; kan kültürü; seftriakson veya azitromisin (kinolon direnci yaygın).",
       refs=["yellow26"])),
  enteresan(
    "Dang dört serotipe sahiptir; bir serotiple enfekte olan kişi farklı bir serotiple yeniden enfekte olursa antikor bağımlı güçlenme nedeniyle ağır dang riski artar."),
  hatirlatma(
    "Önce sıtma.",
    "Kuluçkaya göre düşün.",
    "VHF riskinde izolasyon.",
    "Dangda NSAİİ yok."),
  sinav(
    "Eozinofili + seyahat: helmint (şistozomiyaz, strongiloidiaz).",
    "MERS: Arap Yarımadası, deve teması, ağır pnömoni.",
    "Göreceli bradikardi (Faget bulgusu): tifo, legionella, sarı humma."),
  pratik(
    "Hacı ve umreden dönen hastalarda solunum yolu enfeksiyonu salgınlarını (influenza, meningokok, MERS) düşün ve maske kullan.",
    "Seyahat öncesi alınan sıtma profilaksisi sıtmayı tamamen dışlamaz."),
  vakalar(
    vaka("Kurgu vaka", "Tayland'dan 5 gün önce dönen 28 yaşında kadın, ateş, retroorbital ağrı, döküntü, trombosit 85.000. Sıtma testleri negatif.",
         "Tanı ve tedavi?",
         "Dang olası (NS1 antijeni veya PCR). Parasetamol, oral sıvı, NSAİİ yok; uyarı belirtileri ve trombosit-hematokrit izlemi; uyarı belirtisi varsa yatış.")),
 ],
 [YELLOW, UTD("Fever in the returning traveler", "fever returning traveler")])

# ---------------------------------------------------------------- KKKA ve zoonozlar
konu("kkka-ve-zoonozlar", "KKKA ve zoonozlar", CH, "Sağlık Bakanlığı rehberleri + WHO",
 ["KKKA: Türkiye'de endemik (özellikle İç ve Doğu Karadeniz, İç Anadolu; Nisan-Eylül); kene ısırığı veya hasta hayvan ve insan kanı-vücut sıvısıyla temas.",
  "Ateş, kas ağrısı, baş ağrısı, bulantı; ardından kanama. Trombositopeni, lökopeni, AST/ALT, CK ve LDH yüksekliği, uzamış PT/aPTT tipiktir.",
  "Şüphede: standart, temas ve damlacık önlemleri; kan örneği PCR için; İl Sağlık Müdürlüğü'ne bildirim.",
  "Tedavi destekleyici (trombosit, TDP, sıvı); ribavirinin yararı kesin değil [T].",
  "Keneyi ince uçlu pensle deriye yakın tutup düz çekerek çıkar; yakma, yağ veya ezme yok."],
 [
  B("kkka", "KKKA", 3,
    li("Kuluçka: kene ısırığından sonra 1-3 gün (en çok 9), kan veya doku temasından sonra 5-6 gün (en çok 13).",
       "Ağır hastalık göstergeleri: trombosit < 20.000, aPTT > 60 sn, AST > 700, ALT > 900 U/L, bilinç bozukluğu, ekimoz ve masif kanama [T].",
       "Sağlık çalışanı teması (iğne batması, mukoza): iş sağlığı ve enfeksiyon hastalıkları ile ribavirin profilaksisi tartışılır [T].",
       "Kene ısırığı sonrası belirtisiz kişi: 10 gün ateş ve halsizlik açısından izlem; rutin tetkik ve profilaksi gerekmez.",
       refs=["tczoo", "whocchf"])),
  B("zoonoz", "Diğer zoonozlar", 3,
    tb(["Hastalık", "Bulaş", "İpucu", "Tedavi (erişkin)"],
       ["Bruselloz", "Pastörize edilmemiş süt ürünleri, hayvan teması", "Dalgalı ateş, terleme, eklem ağrısı, sakroileit, hepatosplenomegali", "Doksisiklin 6 hafta + rifampisin 6 hafta veya gentamisin 7 gün"],
       ["Tularemi", "Kontamine su (Türkiye'de sık), kemirgen", "Orofaringeal form: farenjit + boyunda süpüre lenfadenopati", "Gentamisin veya streptomisin; hafifte siprofloksasin veya doksisiklin"],
       ["Şarbon (deri)", "Hasta hayvan, deri ve et", "Ağrısız siyah eskar, çevresinde belirgin ödem", "Siprofloksasin veya doksisiklin 7-10 gün; bildirim"],
       ["Leptospiroz", "Sıçan idrarıyla kontamine su", "Konjonktival kızarıklık, baldır ağrısı, sarılık, AKI (Weil)", "Doksisiklin; ağırda penisilin veya seftriakson"],
       ["Q ateşi", "Doğum yapan hayvan, aerosol", "Pnömoni, hepatit, endokardit", "Doksisiklin"],
       refs=["tczoo"])),
  enteresan(
    "KKKA Türkiye'de ilk kez 2002'de Tokat ve çevresinde tanımlandı; o tarihten bu yana binlerce vaka bildirildi ve Türkiye dünyada en çok vaka görülen ülkelerden biri oldu."),
  hatirlatma(
    "Kene + ateş + trombositopeni = KKKA düşün.",
    "İzolasyon ve bildirim.",
    "Keneyi pensle düz çek.",
    "Bruselloz: doksisiklin + rifampisin."),
  sinav(
    "KKKA etkeni Nairovirus; vektör Hyalomma keneleri.",
    "Tularemi Türkiye'de çoğunlukla su kaynaklı salgınlarla ve orofaringeal formda görülür.",
    "Şarbon deri lezyonu ağrısızdır."),
  pratik(
    "Yaz aylarında çiftçi, hayvancı veya piknik yapan ateşli hastada kene ısırığını sor ve tüm vücudu muayene et.",
    "KKKA şüpheli hastanın kanını alırken eldiven, önlük, göz koruması ve N95 maske (aerosol oluşturan işlemlerde) kullan."),
  vakalar(
    vaka("Kurgu vaka", "Haziranda Tokat'tan gelen 55 yaşında çiftçi, 3 gün önce kene ısırığı, ateş, kas ağrısı, diş eti kanaması; trombosit 28.000, AST 640, CK 1800.",
         "Yaklaşım?",
         "KKKA şüphesi: izolasyon (temas ve damlacık), PCR için örnek, bildirim, trombosit ve TDP desteği, sıvı, yakın izlem; enfeksiyon hastalıkları ile ribavirin tartışılır.")),
 ],
 [TC_ZOO, WHO_CCHF, UTD("Crimean-Congo hemorrhagic fever", "Crimean-Congo hemorrhagic fever")])

# ---------------------------------------------------------------- Viral solunum enfeksiyonları
konu("solunum-yolu-viral-enfeksiyonlari", "Solunum yolu viral enfeksiyonları", CH, "IDSA influenza (2019) ve COVID-19 kılavuzları",
 ["İnfluenza: yatan, ağır veya yüksek riskli hastada semptom süresine bakmadan oseltamivir 75 mg 2x1, 5 gün.",
  "COVID-19: oksijen gerektiren yatan hastada deksametazon 6 mg/gün 10 gün; yüksek riskli ayaktan hastada ilk 5 günde nirmatrelvir/ritonavir (ilaç etkileşimlerine dikkat) veya remdesivir 3 gün.",
  "RSV: yaşlı ve kalp-akciğer hastalarında ağır olabilir; tedavi destekleyici, yaşlılara aşı önerilir.",
  "Test sonucu tedaviyi değiştirecekse yap (yatış, yüksek risk, enfeksiyon kontrolü).",
  "Bakteriyel süperenfeksiyonu (özellikle influenza sonrası S. aureus pnömonisi) düşün."],
 [
  B("tablo", "Tedavi özeti", 3,
    tb(["Hastalık", "Kim", "Tedavi"],
       ["İnfluenza", "Yatan, ağır, yüksek risk (≥ 65 yaş, gebe, kronik hastalık, < 2 yaş, immünsüpresyon)", "Oseltamivir 75 mg 2x1, 5 gün (böbrek yetmezliğinde azalt); çocukta kiloya göre; alternatif baloksavir tek doz (gebe ve ağır hastada değil)"],
       ["COVID-19, ayaktan yüksek risk", "İlk 5 gün", "Nirmatrelvir/ritonavir 5 gün (etkileşim kontrolü) veya remdesivir 3 gün IV"],
       ["COVID-19, oksijen gerektiren", "Yatan", "Deksametazon 6 mg 10 gün + remdesivir; ağır inflamasyonda tosilizumab veya barisitinib"],
       ["RSV", "Yaşlı, kronik hastalık", "Destek; antiviral rutin değil"],
       refs=["idsaflu19", "idsacovid"]),
    li("Oksijen ihtiyacı olmayan COVID-19'da deksametazon zarar verebilir.",
       "Nirmatrelvir/ritonavir: statin, antiaritmik, DOAK, kalsinörin inhibitörü, bazı antipsikotiklerle ciddi etkileşim; Liverpool COVID etkileşim veri tabanına bak.",
       "Maske ve izolasyon: sağlık çalışanları için cerrahi maske, aerosol oluşturan işlemlerde N95/FFP2.",
       refs=["idsaflu19", "idsacovid"])),
  enteresan(
    "1918 influenza pandemisinde ölümlerin büyük kısmı virüsün kendisinden değil, onu izleyen bakteriyel pnömonilerden kaynaklandı; antibiyotik öncesi dönemdi."),
  hatirlatma(
    "Yatan influenza: oseltamivir, süreden bağımsız.",
    "COVID + oksijen: deksametazon.",
    "Nirmatrelvir: etkileşim kontrolü.",
    "Süperenfeksiyonu düşün."),
  sinav(
    "Oseltamivir nöraminidaz inhibitörüdür; baloksavir endonükleaz inhibitörüdür.",
    "RECOVERY çalışması: oksijen alan COVID-19 hastasında deksametazon mortaliteyi azalttı."),
  pratik(
    "Grip mevsiminde yaşlı ve kronik hastada test sonucunu beklemeden oseltamivir başlat.",
    "Ritonavir içeren ilacı reçete ederken hastanın tüm ilaç listesini al."),
  vakalar(
    vaka("Kurgu vaka", "78 yaşında KOAH'lı, 4 gündür ateş, öksürük; influenza A pozitif, SpO2 %91, grafide yeni infiltrat.",
         "Tedavi?",
         "Oseltamivir 75 mg 2x1 (süreye bakmadan), bakteriyel süperenfeksiyon için seftriakson ± S. aureus kapsamı (ağırsa), KOAH alevlenme tedavisi, damlacık izolasyonu.")),
 ],
 [IDSA_FLU, IDSA_COVID, UTD("Seasonal influenza in nonpregnant adults: Treatment", "influenza treatment adults")])

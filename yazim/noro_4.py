from yazim import *
from kaynakca import UTD
from kaynakca_noro import *

CH = "noroloji"

# ---------------------------------------------------------------- Serebral venöz tromboz
konu("serebral-venoz-tromboz", "Serebral venöz tromboz", CH, "AHA 2024 bilimsel bildiri + ESO 2017",
 ["Genç hasta, özellikle kadın: baş ağrısı (en sık, giderek artan veya gök gürültüsü), papilödem, nöbet, fokal defisit, bilinç değişikliği.",
  "Risk: oral kontraseptif, gebelik ve lohusalık, trombofili, enfeksiyon (otit, sinüzit), malignite, dehidratasyon.",
  "Kontrastsız BT çoğu zaman normaldir; tanı BT venografi veya MR venografi ile.",
  "D-dimer normal olsa da dışlanamaz (özellikle izole baş ağrısı ve uzun süreli belirtilerde).",
  "Tedavi: kanamalı enfarkt olsa bile antikoagülasyon (önce DMAH veya UFH, sonra varfarin veya dabigatran)."],
 [
  B("tani", "Tanı", 3,
    li("Belirtiler: baş ağrısı (%90), nöbet (%40), fokal defisit, papilödem ve görme bulanıklığı, bilinç değişikliği.",
       "Kontrastsız BT: hiperdens sinüs (kord işareti), venöz enfarkt (arteriyel dağılıma uymayan, sıklıkla kanamalı), parasagital veya bilateral lezyonlar.",
       "BT venografi veya MR + MR venografi tanı koydurur; kontrastlı BT'de 'boş delta' işareti.",
       "Trombofili ve neden araştırması tedavi başladıktan sonra.",
       refs=["cvt24", "esocvt"])),
  B("tedavi", "Tedavi", 2,
    li("DMAH (UFH'ye tercih) veya UFH ile hemen antikoagülasyon; intrakraniyal kanama kontrendikasyon değildir.",
       "Akut dönemden sonra 3-12 ay oral antikoagülan; dabigatran varfarine alternatif (RE-SPECT CVT).",
       "Nöbet: tedavi et; nöbet olmayan hastada profilaksi rutin değil.",
       "Kötüleşen hastada (antikoagülana rağmen) endovasküler tedavi; herniasyon riskinde dekompresif kraniektomi.",
       "Steroid önerilmez (malignite veya inflamatuvar neden yoksa).",
       refs=["cvt24", "esocvt"])),
  enteresan(
    "Serebral venöz trombozda venöz enfarkt içindeki kanama antikoagülasyonla genellikle kötüleşmez; çünkü asıl sorun venöz çıkışın tıkanmasıdır ve antikoagülasyon pıhtının büyümesini durdurur."),
  hatirlatma(
    "Genç kadın + baş ağrısı + nöbet veya papilödem.",
    "BT çoğu zaman normal: venografi.",
    "Kanama olsa da antikoagülasyon."),
  sinav(
    "En sık tutulan sinüsler: superior sagital ve transvers sinüs.",
    "Boş delta işareti: kontrastlı BT'de superior sagital sinüste dolum defekti.",
    "Gebelik ve lohusalık (özellikle 3. trimester ve doğum sonrası ilk haftalar) önemli risk dönemidir."),
  pratik(
    "Lohusada yeni baş ağrısını 'epidural sonrası baş ağrısı' saymadan önce pozisyonel olup olmadığını ve nörolojik bulguları sor; SVT ve preeklampsiyi düşün.",
    "Kontraseptif kullanan, giderek artan baş ağrılı ve papilödemli hastada BT venografi iste."),
  vakalar(
    vaka("Kurgu vaka", "29 yaşında kadın, oral kontraseptif kullanıyor, 5 gündür artan baş ağrısı, bugün jeneralize nöbet. BT'de sol parietal küçük kanamalı lezyon.",
         "Tanı ve tedavi?",
         "Venöz enfarkt şüphesi: BT veya MR venografi (sagital-transvers sinüs trombozu). Kanamaya rağmen DMAH, nöbet tedavisi, kontraseptifi kes, nöroloji.")),
 ],
 [CVT24, ESO_CVT, UTD("Cerebral venous thrombosis: Treatment and prognosis", "cerebral venous thrombosis treatment")])

# ---------------------------------------------------------------- Menenjit ve ensefalit
konu("menenjit-ve-ensefalit", "Menenjit ve ensefalit", CH, "ESCMID 2016 bakteriyel menenjit + İngiliz ensefalit kılavuzu",
 ["Ateş, ense sertliği ve bilinç değişikliği üçlüsü hastaların azında birlikte görülür; baş ağrısı en sık belirtidir.",
  "Antibiyotiği geciktirme: kan kültürü al, BT veya LP için bekleme gerekiyorsa önce antibiyotik ve deksametazon.",
  "Ampirik: seftriakson 2 g IV 12 saatte bir ± vankomisin (dirençli pnömokok riski) + ampisilin 2 g IV 4 saatte bir (> 50 yaş, immünsüpresyon, gebelik, alkolizm: Listeria).",
  "Deksametazon 10 mg IV 6 saatte bir, 4 gün; ilk antibiyotikten hemen önce veya birlikte.",
  "Ensefalit (davranış değişikliği, nöbet, fokal bulgu) şüphesinde asiklovir 10 mg/kg IV 8 saatte bir."],
 [
  B("tani", "Tanı", 4,
    li("LP öncesi BT gerektirenler (ESCMID): fokal nörolojik bulgu (kraniyal sinir felçleri hariç), yeni nöbet, GKS < 10, ağır immünsüpresyon. Bunlar yoksa BT beklemeden LP.",
       "Kan kültürü (2 set), laktat, CRP, prokalsitonin; döküntü varsa meningokoksemi.",
       "Antibiyotik LP öncesi verilse bile BOS kültürü 2-4 saat, PCR ve hücre sayımı daha uzun süre bilgi verir.",
       refs=["escmidmen"]),
    tb(["BOS", "Bakteriyel", "Viral", "Tüberküloz / mantar"],
       ["Açılış basıncı", "Yüksek", "Normal veya hafif yüksek", "Yüksek"],
       ["Hücre", "Yüzlerce-binlerce, nötrofil", "< 500-1000, lenfosit", "Yüzlerce, lenfosit"],
       ["Protein", "Yüksek (> 1 g/L)", "Normal veya hafif yüksek", "Yüksek"],
       ["Glukoz (BOS/serum)", "< 0,4", "Normal (> 0,6)", "Düşük"],
       ["Laktat", "> 3,5 mmol/L", "Normal", "Yüksek olabilir"],
       refs=["escmidmen"])),
  B("tedavi", "Ampirik tedavi", 3,
    tb(["Hasta", "Ampirik tedavi"],
       ["Erişkin < 50 yaş, immünkompetan", "Seftriakson 2 g 12 saatte bir (+ vankomisin 15-20 mg/kg, dirençli pnömokok bölgelerinde)"],
       ["> 50 yaş, immünsüpresyon, gebelik, alkolizm", "Yukarıdakine ek ampisilin 2 g 4 saatte bir"],
       ["Nozokomiyal, şant, kafa travması/cerrahi sonrası", "Vankomisin + meropenem 2 g 8 saatte bir (veya sefepim, seftazidim)"],
       ["Beta-laktam anafilaksisi", "Vankomisin + moksifloksasin; Listeria için TMP-SMX [T]"],
       ["Ensefalit şüphesi", "Ek olarak asiklovir 10 mg/kg 8 saatte bir"],
       refs=["escmidmen", "ensef12"]),
    li("Deksametazon pnömokok menenjitinde mortaliteyi azaltır; Listeria kesinleşirse kesilebilir.",
       "Meningokok temaslılarına profilaksi: siprofloksasin 500 mg PO tek doz (erişkin) veya seftriakson 250 mg IM (gebelik ve çocuk: 125 mg < 15 yaş) veya rifampisin; acilde damlacık izolasyonu ve halk sağlığına bildirim.",
       "HSV ensefaliti: MR temporal lob, BOS HSV PCR (ilk 72 saatte negatif olabilir; şüphe sürerse tekrarla), EEG.",
       refs=["escmidmen", "ensef12"])),
  enteresan(
    "Kernig ve Brudzinski bulgularının duyarlılığı çok düşüktür (%5-10); negatif olmaları menenjiti dışlamaz.",
    "'Jolt accentuation' (başı saniyede 2-3 kez yatay sallayınca ağrının artması) bir zamanlar çok duyarlı kabul edildi, sonraki çalışmalar bu duyarlılığı doğrulamadı."),
  hatirlatma(
    "Antibiyotiği geciktirme.",
    "Seftriakson 2 g x 2 + vankomisin ± ampisilin.",
    "Deksametazon antibiyotikle birlikte.",
    "Ensefalitte asiklovir.",
    "Temaslılara profilaksi."),
  sinav(
    "Listeria sefalosporinlere doğal dirençlidir; ampisilin gerekir.",
    "Pnömokok menenjitinde deksametazon işitme kaybını ve mortaliteyi azaltır.",
    "HSV ensefaliti en sık temporal lobu tutar.",
    "Waterhouse-Friderichsen: meningokoksemide adrenal kanama."),
  pratik(
    "Peteşiyal döküntülü ateşli hastada antibiyotiği triyajda başlat; dakikalar önemli.",
    "BT için hasta götürülmeden önce kan kültürü al ve ilk dozları ver."),
  vakalar(
    vaka("Kurgu vaka", "72 yaşında, ateş, konfüzyon, ense sertliği; GKS 12, fokal bulgu yok.",
         "Ampirik tedavi?",
         "Kan kültürü sonrası deksametazon 10 mg + seftriakson 2 g + vankomisin + ampisilin 2 g IV (yaş > 50: Listeria); fokal bulgu yok ve GKS ≥ 10: BT beklemeden LP.")),
 ],
 [ESCMID_MEN, ENSEF, UTD("Initial therapy and prognosis of community-acquired bacterial meningitis in adults", "bacterial meningitis adults initial therapy")])

# ---------------------------------------------------------------- Bell paralizisi
konu("bell-paralizisi", "Bell paralizisi", CH, "AAO-HNS 2013 Bell paralizisi kılavuzu",
 ["Akut (72 saat içinde gelişen), tek taraflı, periferik tip yüz felci; alın kası da tutulur.",
  "Alnın korunması (kaşlarını kaldırabiliyor) santral (inme) yüz felcini düşündürür.",
  "İlk 72 saatte oral steroid: prednizolon 50 mg/gün 10 gün veya 60 mg/gün 5 gün, sonra 5 günde azaltarak.",
  "Antiviral tek başına verilmez; steroide eklenmesi seçenek olabilir (ağır felçte).",
  "Göz koruması: suni gözyaşı, gece merhem ve göz kapatma (kornea hasarı)."],
 [
  B("tani", "Tanı ve ayırıcı tanı", 3,
    tb(["Bulgu", "Düşün"],
       ["Alın korunmuş, kol-bacak güçsüzlüğü veya konuşma bozukluğu", "İnme"],
       ["Kulakta veziküller, şiddetli kulak ağrısı", "Ramsay Hunt sendromu (VZV): antiviral + steroid"],
       ["Kene ısırığı, eritema migrans, iki taraflı tutulum", "Lyme hastalığı"],
       ["Yavaş ilerleyen, tekrarlayan, diğer kraniyal sinir tutulumu", "Tümör (parotis, serebellopontin köşe)"],
       ["İki taraflı", "GBS, sarkoidoz, Lyme"],
       ["Otitis media, kolesteatom", "Otojenik fasiyal paralizi"],
       refs=["bell13"]),
    p("Bell paralizisinde rutin laboratuvar ve görüntüleme gerekmez. Üç ay içinde düzelme yoksa veya atipik özellikler varsa görüntüleme yapılır.", "bell13")),
  B("tedavi", "Tedavi", 2,
    li("Prednizolon 50 mg/gün 10 gün veya 60 mg/gün 5 gün + 5 günde azaltma (ilk 72 saatte başlanırsa yararlı).",
       "Ağır veya tam felçte steroide ek valasiklovir 1 g 3x1 (7 gün) seçenek olarak eklenebilir.",
       "Göz: gündüz suni gözyaşı, gece merhem ve bantla göz kapatma; göz ağrısı veya kızarıklıkta göz konsültasyonu.",
       "Hastaların büyük çoğunluğu 3 ay içinde iyileşir; 3 ayda düzelmeyen hastayı yönlendir.",
       refs=["bell13"])),
  enteresan(
    "Bell paralizili hastaların yaklaşık %70'i tedavisiz de tamamen iyileşir; steroid bu oranı %80-85'e çıkarır."),
  hatirlatma(
    "Alın tutulmuşsa periferik.",
    "İlk 72 saatte prednizolon.",
    "Antiviral tek başına yok.",
    "Gözü koru."),
  sinav(
    "Santral yüz felcinde alın korunur, çünkü alın kaslarının iki taraflı kortikal innervasyonu vardır.",
    "Ramsay Hunt: VZV, kulak veziküller, işitme kaybı ve vertigo eşlik edebilir.",
    "Gebelikte Bell paralizisi daha sıktır (özellikle 3. trimester)."),
  pratik(
    "Hastadan kaşını kaldırmasını, gözünü sıkıca kapatmasını ve dişlerini göstermesini iste; alın ve göz kapanmasını mutlaka belgele.",
    "Diyabetik hastaya steroid verirken glukoz izlemi ve plan yap."),
  vakalar(
    vaka("Kurgu vaka", "35 yaşında, sabah uyanınca sağ yüzünde düşüklük, alnını kırıştıramıyor, sağ gözü tam kapanmıyor. Başka bulgu yok.",
         "Tedavi?",
         "Bell paralizisi: prednizolon 60 mg/gün 5 gün + azaltma (veya 50 mg 10 gün), suni gözyaşı ve gece göz kapatma; 3 ayda düzelmezse yönlendir.")),
 ],
 [BELL, UTD("Bell's palsy: Treatment and prognosis in adults", "Bell's palsy treatment adults")])

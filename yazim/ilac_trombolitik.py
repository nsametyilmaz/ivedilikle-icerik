from yazim import *
from kaynakca_kardiyo import ESC_ACS
from kaynakca_pocus import ESC_PE19
from kaynakca_noro import AIS26
from kaynakca_ilac import DM, TITCK
from kaynakca_toks import ARA
import inme_ke

# Alteplaz ve tenekteplaz ayrı ilaç kartları (17 Ara 2026, Samet istedi).
# Temel: UpToDate (Lexicomp) alteplaz ve tenekteplaz ilaç bilgisi (yalnız bağlantı; kendi özetimiz),
# DailyMed prospektüsleri, AHA/ASA 2026, ESC 2023 AKS, ESC 2019 PE.
# İnme kontrendikasyon tablosu araclar/inme_ke.py'den gelir (inme konusuyla aynı).

CH = "ilac-kardiyovaskuler"


def _utd(id, baslik):
    from urllib.parse import quote
    return K(id, "UpToDate: " + baslik, "UpToDate (Lexicomp)", "", 2026, "reference", "paid",
             "https://www.uptodate.com/contents/search?search=" + quote(baslik))


UTD_ALT = _utd("utdalt", "Alteplase: Drug information")
UTD_TNK = _utd("utdtnk", "Tenecteplase: Drug information")
UTD_REP = _utd("utdrep", "Approach to reperfusion therapy for acute ischemic stroke")
UTD_IVT = _utd("utdivt", "Intravenous thrombolytic therapy for acute ischemic stroke: Therapeutic use")
STREAM2 = ARA("stream2", "Pharmaco-invasive strategy with half-dose tenecteplase in patients aged 75 years or older with STEMI (STREAM-2)", "Van de Werf F, et al.",
              "Eur Heart J. 2023;44(38):3807-3818", 2023, "rct", "paid", "STREAM-2 half-dose tenecteplase 75 years STEMI pharmaco-invasive")

STEMI_KE = tb(
    ["STEMI'de fibrinoliz", "Kontrendikasyon"],
    ["**Kesin**", ""],
    ["Geçirilmiş intrakraniyal kanama veya nedeni bilinmeyen inme", "Her zaman"],
    ["İskemik inme", "Son 3 ay (inmenin ilk 4,5 saati hariç)"],
    ["SSS hasarı, tümörü veya AV malformasyonu, anevrizma", ""],
    ["Kafa veya yüzde ciddi kapalı travma, intrakraniyal-intraspinal cerrahi", "Son 2-3 ay (kırık veya beyin hasarıyla)"],
    ["Aktif kanama (adet hariç), bilinen kanama bozukluğu", ""],
    ["Şüpheli aort diseksiyonu", ""],
    ["Son 24 saatte bası yapılamayan ponksiyon", "Karaciğer biyopsisi, LP"],
    ["Acil tedaviye yanıtsız ağır hipertansiyon", ""],
    ["**Göreceli**", ""],
    ["Son 6 ayda TİA; 3 aydan eski iskemik inme; demans", ""],
    ["Oral antikoagülan kullanımı", ""],
    ["Gebelik veya doğum sonrası ilk hafta", ""],
    ["Başvuruda sistolik > 180 veya diyastolik > 110 mmHg; kronik kötü kontrollü hipertansiyon", ""],
    ["İleri karaciğer hastalığı, infektif endokardit, aktif peptik ülser", ""],
    ["Travmatik veya uzamış (> 10 dakika) KPR", ""],
    ["Son 3 haftada majör cerrahi; son 2-4 haftada iç kanama", ""],
    refs=["esc23acs", "utdalt", "utdtnk"])

PE_KE = tb(
    ["Pulmoner emboli", "Kontrendikasyon"],
    ["**Kesin**", ""],
    ["Geçirilmiş hemorajik inme veya nedeni bilinmeyen inme", ""],
    ["Son 6 ayda iskemik inme", ""],
    ["SSS tümörü, yapısal intrakraniyal hastalık", ""],
    ["Son 3 haftada majör travma, cerrahi, kafa travması", ""],
    ["Kanama diatezi, aktif kanama", ""],
    ["**Göreceli**", ""],
    ["Son 6 ayda TİA, oral antikoagülan, gebelik veya doğum sonrası ilk hafta", ""],
    ["Bası yapılamayan ponksiyon, travmatik resüsitasyon", ""],
    ["Dirençli hipertansiyon (sistolik > 180)", ""],
    ["İleri karaciğer hastalığı, infektif endokardit, aktif peptik ülser", ""],
    ["> 75 yaş, düşük ağırlık (< 60 kg), kadın cinsiyet, diyabetik retinopati, son 10 günde LP", "Kanama riskini artırır"],
    refs=["escpe19", "utdalt", "utdtnk"])


def stemi_pe_bolumu():
    return B("ke-diger", "Kontrendikasyonlar: STEMI ve pulmoner emboli", 2,
             p("Hayatı tehdit eden yüksek riskli (masif) PE'de kesin kontrendikasyonların çoğu göreceli hâle gelir: tromboliz yapılmazsa ölüm riski yüksektir. Kontrendikasyon varsa kateter yönelimli tedavi veya cerrahi embolektomi düşünülür.", "escpe19"),
             STEMI_KE, PE_KE)


ETK = [("Antikoagülanlar (heparin, DMAH, DOAK, varfarin)", "Kanama: birlikte kullanma (X). İnmede 24 saat verilmez; PE'de alteplaz infüzyonu sırasında heparin durdurulur, aPTT 2 katın altına inince başlanır"),
       ("Antiagreganlar (aspirin, klopidogrel, GP IIb/IIIa)", "Kanama riski artar (C). İnmede trombolizden sonra 24 saat verilmez; tromboliz öncesi kullanım engel değil"),
       ("ACE inhibitörleri", "Orolingual anjiyoödem riski artar"),
       ("Traneksamik asit, aminokaproik asit", "Karşılıklı etki azalır (X); kanama tedavisinde bilerek kullanılır"),
       ("Asundeksian (FXIa inhibitörü)", "Trombolizden sonra en az 24 saat verilmez"),
       ("Lekanemab, donanemab, aducanumab", "Beyin kanaması riski; ARIA inmeyi taklit eder ve trombolizin kesin kontrendikasyonudur"),
       ("Defibrotid", "Kanama: birlikte kullanma (X)"),
       ("Kaplasizumab, bitkisel antikoagülanlar (ginkgo vb.)", "Kanama riski")]

# ================================================================ ALTEPLAZ
ilac("ilac-alteplaz-tenekteplaz", "Alteplaz (tPA, rt-PA, Actilyse)", CH, "AHA/ASA 2026 inme + ESC 2023 AKS + ESC 2019 PE + prospektüs",
 ["Rekombinant doku plazminojen aktivatörü (tPA): trombüsteki fibrine bağlanır, plazminojeni plazmine çevirir. Yarılanma ömrü yaklaşık 5 dakika; bu yüzden bolus + infüzyon.",
  "İskemik inme (< 4,5 saat): 0,9 mg/kg (en çok 90 mg); %10'u 1 dakikada bolus, kalanı 60 dakikada.",
  "STEMI (PKG 120 dakikada yapılamıyorsa): hızlandırılmış rejim 15 mg bolus + 0,75 mg/kg 30 dakikada (en çok 50) + 0,5 mg/kg 60 dakikada (en çok 35); toplam en çok 100 mg.",
  "Yüksek riskli PE: 100 mg 2 saatte. PE'ye bağlı arrestte 50 mg bolus, 15 dakikada ROSC yoksa tekrar.",
  "tPA kontrendikasyonları endikasyona göre değişir: inme tablosu kesin ve göreceli olarak aşağıda; STEMI ve PE ayrı tabloda.",
  "Tenekteplaz ayrı kartta (Tenekteplaz)."],
 [AIS26, UTD_ALT, UTD_TNK, UTD_REP, UTD_IVT, ESC_ACS, ESC_PE19, DM("Alteplase"), TITCK],
 [("**Akut iskemik inme**", "0,9 mg/kg (en çok 90 mg): %10 IV bolus 1 dakikada, %90 infüzyon 60 dakikada. ≥ 100 kg: 9 mg bolus + 81 mg. Prospektüs < 3 saat; 3-4,5 saat kılavuz önerisi", "< 18 yaşta veri yok; ≥ 13 yaşta pediatrik inme merkezinde"),
  ("**STEMI** (fibrinolitik strateji)", "> 67 kg: 15 mg bolus (1-2 dk) + 50 mg 30 dakikada + 35 mg 60 dakikada. ≤ 67 kg: 15 mg + 0,75 mg/kg 30 dakikada (en çok 50) + 0,5 mg/kg 60 dakikada (en çok 35). Toplam ≤ 100 mg. Aspirin + klopidogrel + antikoagülanla", "-"),
  ("**Yüksek riskli (masif) PE**", "100 mg 2 saatte (hızlandırılmış: 0,6 mg/kg 15 dakikada, en çok 50 mg). Heparin aPTT 2 katın altına inince başlanır", "Uzman (0,1-0,6 mg/kg/saat, 6 saat)"),
  ("**Orta-yüksek riskli PE, kötüleşen**", "Antikoagülana rağmen bozulan, kanama riski düşük hastada 100 mg 2 saatte; kateter yönelimli: 0,5-2 mg/saat, toplam 4-24 mg (endikasyon dışı)", "-"),
  ("**PE'ye bağlı kardiyak arrest**", "50 mg IV/İO 2 dakikada bolus, KPR'yi sürdür; 15 dakikada ROSC yoksa 50 mg tekrar. Arrest yakınında: 50 mg bolus + 50 mg 2 saatte (endikasyon dışı)", "-"),
  ("**Santral kateter tıkanması** (Cathflo)", "≥ 30 kg: 2 mg/2 mL lümene; 30 dakika-2 saat beklet, açılmazsa ikinci doz. Hasta damarına verilmez, geri çekilir", "< 30 kg: 1 mg/mL, lümen hacminin %110'u (en çok 2 mg/2 mL)"),
  ("**Diyaliz kateteri tıkanması**", "Lümen başına 1-2 mg + lümen hacmine kadar SF; 30 dakika-2 saat veya sonraki seansa kadar (endikasyon dışı)", "-"),
  ("**Komplike parapnömonik efüzyon, ampiyem**", "İntraplevral 10 mg günde 2 kez, 3 gün; dornaz alfa ile birlikte (MIST-2) (endikasyon dışı)", "-"),
  ("**Ağır donukluk (evre 3-4)**", "Isıtmadan sonraki 24 saatte (tercihen 12): 0,15 mg/kg 15 dakikada bolus + 0,15 mg/kg/saat 6 saate kadar (en çok 100 mg); deneyimli merkezle (endikasyon dışı)", "-"),
  ("**Protez kapak trombozu**", "Yavaş, düşük doz: 1 mg/saat 25 saat (25 mg); gerekirse 8 kereye kadar tekrar, arada heparin (endikasyon dışı)", "-"),
  ("**Akut periferik arter tıkanması**", "Kateterle intraarteriyel 4-10 mg bolus + 0,25-2 mg/saat (endikasyon dışı, girişimsel merkez)", "-")],
 refs=["utdalt", "ais26", "esc23acs", "escpe19"],
 hesap=[formul("tpa-inme", "İnmede alteplaz", [gir("kg", "Ağırlık", "kg", 75, 30, 200, 1)],
               [cik("Toplam doz (0,9 mg/kg, en çok 90)", "min(0.9*kg, 90)", "mg", 1), cik("Bolus (%10, 1 dakikada)", "min(0.9*kg, 90)*0.1", "mg", 1),
                cik("İnfüzyon (%90, 60 dakikada)", "min(0.9*kg, 90)*0.9", "mg", 1), cik("İnfüzyon hızı (1 mg/mL)", "min(0.9*kg, 90)*0.9", "mL/saat", 1)],
               note="Hesaplanan dozun dışındaki fazlayı flakondan çekip at. 50 mg flakon 50 mL suyla 1 mg/mL olur; çalkalama, hafifçe çevir."),
        formul("tpa-stemi", "STEMI'de alteplaz (hızlandırılmış rejim)", [gir("kg", "Ağırlık", "kg", 75, 30, 200, 1)],
               [cik("Bolus (1-2 dakika)", "15", "mg", 0), cik("30 dakikada", "min(0.75*kg, 50)", "mg", 1),
                cik("Sonraki 60 dakikada", "min(0.5*kg, 35)", "mg", 1), cik("Toplam", "15 + min(0.75*kg, 50) + min(0.5*kg, 35)", "mg", 1)],
               note="> 67 kg'da 15 + 50 + 35 = 100 mg.")],
 fk=[("Etki", "Fibrine bağlanır; plazminojeni plazmine çevirir"), ("Yarılanma ömrü", "Başlangıç yaklaşık 5 dakika; infüzyon bitince 10 dakikada %80'i temizlenir, fibrinolitik etki 1 saate kadar sürer"),
     ("Atılım", "Karaciğer; böbrek yetmezliğinde ve diyalizde doz değişmez"), ("Flakon", "Actilyse 50 mg toz + 50 mL çözücü = 1 mg/mL")],
 ek=[inme_ke.ke_bolumu("inme-ke", 5), stemi_pe_bolumu(),
     B("izlem", "İzlem (inme)", 1,
       li("Başlangıçta: nörolojik muayene, kontrastsız BT, KB, glukoz (tam kan, INR, aPTT yalnız gerektiğinde beklenir).",
          "KB ve nörolojik muayene: ilk 2 saat 15 dakikada bir, sonraki 6 saat 30 dakikada bir, sonra 24. saate kadar saatte bir. KB ≤ 180/105.",
          "Şiddetli baş ağrısı, ani KB artışı, bulantı-kusma veya kötüleşme: infüzyonu durdur, acil BT.",
          "24. saatte kontrol BT/MR; kanama yoksa antiagregan veya antikoagülan başlanır.",
          refs=["utdalt", "utdivt"]))],
 kontr=["Alteplaza veya bileşenlerine aşırı duyarlılık.",
        "Endikasyona özgü kontrendikasyonlar yukarıdaki tablolarda (inme: kesin ve göreceli; STEMI; PE).",
        "Kas içi enjeksiyon yapma; juguler ve subklavyen ven ponksiyonundan kaçın; arter ponksiyonu gerekirse bası yapılabilen üst ekstremite.",
        "İleri yaş (> 75), sol kalp trombüsü olasılığı yüksek hasta (mitral darlık, AF): tromboemboli riski."],
 yan=["Kanama: inmede ilk 36 saatte semptomatik intrakraniyal kanama yaklaşık %6, MI'da < %1; GİS %5, GÜS %4, ekimoz, diş eti, burun, retroperitoneal.",
      "Orolingual anjiyoödem (%1-8): infüzyon sırasında ve 2 saat sonrasına kadar; ACE inhibitörü, kadın cinsiyet, frontal-insular iskemi risk. Tedavi: infüzyonu durdur, ikatibant 30 mg SC; ürtikerde metilprednizolon + antihistaminik; gerekirse adrenalin.",
      "Anafilaksi (nadir), kolesterol embolisi, reperfüzyon aritmileri, MI sonrası perikardiyal kanama ve tamponad, beyin ödemi, nöbet."],
 etk=ETK,
 ent=["Alteplazın yarılanma ömrü yaklaşık 5 dakika olduğu için inmede bolusun ardından infüzyon bir an bile unutulmamalı; tenekteplazda bu sorun yok.",
      "Japonya'da inme dozu 0,6 mg/kg'dır; uluslararası ENCHANTED çalışması bunun 0,9 mg/kg kadar etkili olduğunu gösteremedi.",
      "Alteplaz 150 mg ve üzeri dozlarda intrakraniyal kanama belirgin artar; inmede 90 mg, MI ve PE'de 100 mg asla aşılmaz."],
 hat=["İnme: 0,9 mg/kg, en çok 90, %10 bolus.", "STEMI: 15 + 50 + 35.", "Masif PE: 100 mg 2 saat; arrest 50 mg bolus.", "Kateter: 2 mg/2 mL, geri çek.", "İnme sonrası 24 saat antitrombotik yok."],
 sin=["İnmede tromboliz öncesi zorunlu tek test glukozdur.",
      "Trombolize bağlı kanamada kriyopresipitat 10 ünite (fibrinojen ≥ 150 mg/dL) + traneksamik asit.",
      "Alteplaz ve ACE inhibitörü birlikteliği orolingual anjiyoödem riskini artırır.",
      "İnmede alteplaz bolusu %10, 1 dakikada; STEMI'de 15 mg sabit bolus."],
 pra=["İnme ve STEMI dozları çok farklı: hazırladığın flakonun etiketine endikasyonu yaz.",
      "İnme dozunda fazla ilacı önceden çekip at, pompa hatasında fazla doz gitmesin.",
      "Alteplaz için ayrı damar yolu; ikinci bir geniş damar yolu daha aç."],
 vk=("Kurgu vaka", "62 yaşında, 70 kg, masif PE, KB 75/40, noradrenalin başlandı; son 3 haftada cerrahi yok.", "Tromboliz dozu ve heparin?",
     "Alteplaz 100 mg 2 saatte (hızlandırılmış seçenek: 0,6 mg/kg = 42 mg 15 dakikada). Heparini infüzyon sırasında durdur, aPTT normalin 2 katının altına inince yeniden başla."),
 notu="Alteplaz ayrı karta ayrıldı (tenekteplaz kendi kartında). Tüm endikasyonlar, inmede kesin/göreceli kontrendikasyon tablosu ve kontrol listesi, STEMI ve PE kontrendikasyonları, izlem, yan etkiler ve etkileşimler eklendi.")

# ================================================================ TENEKTEPLAZ
ilac("ilac-tenekteplaz", "Tenekteplaz (TNK-tPA, Metalyse)", CH, "AHA/ASA 2026 inme + ESC 2023 AKS + prospektüs",
 ["Alteplazın üç amino asit değiştirilmiş hâli: daha fibrine özgü, daha uzun etkili; tek IV bolus (5 saniye).",
  "İskemik inme (< 4,5 saat): 0,25 mg/kg, en çok 25 mg, tek bolus. Alteplaza en az eşdeğer; kapıdan iğneye süreyi kısaltır.",
  "STEMI: kiloya göre 30-50 mg tek bolus; ≥ 75 yaşta yarım doz. İnme dozunun yaklaşık iki katı: karıştırma.",
  "tPA kontrendikasyonları alteplazla aynıdır: inme tablosu kesin ve göreceli olarak aşağıda.",
  "0,4 mg/kg inme dozu kullanılmaz (NOR-TEST 2'de kanama ve ölüm arttı)."],
 [AIS26, UTD_TNK, UTD_ALT, UTD_REP, UTD_IVT, ESC_ACS, ESC_PE19, STREAM2, DM("Tenecteplase"), TITCK],
 [("**Akut iskemik inme**", "0,25 mg/kg (en çok 25 mg) tek IV bolus, 5 saniyede, ardından SF ile yıkama. Prospektüs bantları: < 60 kg 15 mg (3 mL); 60-69 kg 17,5 mg; 70-79 kg 20 mg; 80-89 kg 22,5 mg; ≥ 90 kg 25 mg (5 mg/mL)", "Veri yok"),
  ("**İnme, BDT, 4,5-24 saat, trombektomi yapılamıyor**", "0,25 mg/kg (en çok 25 mg); perfüzyon veya DWI-FLAIR uyumsuzluğuyla seçilmiş hastada seçenek", "-"),
  ("**STEMI** (fibrinolitik strateji)", "< 60 kg 30 mg; 60-69 kg 35 mg; 70-79 kg 40 mg; 80-89 kg 45 mg; ≥ 90 kg 50 mg; tek bolus. ≥ 75 yaş: yarım doz. Aspirin + klopidogrel + antikoagülanla", "-"),
  ("**Yüksek riskli PE**", "STEMI ile aynı kilo bantları, 5-10 saniyede bolus (endikasyon dışı); ardından heparin", "-"),
  ("**PE'ye bağlı kardiyak arrest**", "STEMI kilo bantlarıyla tek bolus + terapötik antikoagülan (endikasyon dışı)", "-")],
 refs=["utdtnk", "ais26", "esc23acs"],
 hesap=[formul("tnk-inme", "İnmede tenekteplaz", [gir("kg", "Ağırlık", "kg", 75, 30, 200, 1)],
               [cik("Doz (0,25 mg/kg, en çok 25)", "min(0.25*kg, 25)", "mg", 1), cik("Hacim (5 mg/mL)", "min(0.25*kg, 25)/5", "mL", 1),
                cik("Prospektüs bandı", "kg < 60 ? 15 : (kg < 70 ? 17.5 : (kg < 80 ? 20 : (kg < 90 ? 22.5 : 25)))", "mg", 1)],
               note="Metalyse 50 mg (10.000 Ü) flakon 10 mL suyla 5 mg/mL olur. İnmede gereken hacmi çek, kalanını hastaya vermeden at. < 50 kg ve tartılmış ağırlıkta 1 kg'lık hassas doz kullanılabilir; ağırlığı tartmak için tedaviyi geciktirme."),
        formul("tnk-stemi", "STEMI'de tenekteplaz", [gir("kg", "Ağırlık", "kg", 75, 30, 200, 1), gir("yas", "Yaş", "yıl", 60, 18, 110, 1)],
               [cik("Doz", "(kg < 60 ? 30 : (kg < 70 ? 35 : (kg < 80 ? 40 : (kg < 90 ? 45 : 50)))) * (yas >= 75 ? 0.5 : 1)", "mg", 1),
                cik("Hacim (5 mg/mL)", "(kg < 60 ? 30 : (kg < 70 ? 35 : (kg < 80 ? 40 : (kg < 90 ? 45 : 50)))) * (yas >= 75 ? 0.5 : 1) / 5", "mL", 1)],
               note="≥ 75 yaşta yarım doz STREAM-2 çalışmasına dayanır.")],
 fk=[("Etki", "Alteplaza göre daha fibrine özgü, PAI-1'e dirençli"), ("Yarılanma ömrü", "Başlangıç 20-24 dakika, son yaklaşık 90-130 dakika: tek bolus yeter"),
     ("Atılım", "Karaciğer; böbrek yetmezliğinde doz değişmez; obezitede ayarlama yok"), ("Flakon", "Metalyse 50 mg (10.000 Ü) + 10 mL = 5 mg/mL")],
 ek=[inme_ke.ke_bolumu("inme-ke", 5), stemi_pe_bolumu(),
     B("kanit", "Kanıt: tenekteplaz alteplaza karşı", 1,
       li("11 RCT'lik 2024 meta-analizi (inme, 4,5 saat): mükemmel sonuç %53,2 ve %50,4 (RR 1,05), semptomatik kanama %2,2 ve %2,0, ölüm benzer.",
          "BDT'li hastada trombektomi öncesi reperfüzyon tenekteplazla daha sık; trombektomi öncesi tenekteplaz (BRIDGE-TNK) işlevsel bağımsızlığı artırdı.",
          "FDA inme onayı Şubat 2025; AHA/ASA 2026 alteplaz veya tenekteplaz önerir, tenekteplazın pratik üstünlüklerini vurgular.",
          refs=["utdrep", "ais26"]))],
 kontr=["Tenekteplaza veya bileşenlerine aşırı duyarlılık.",
        "Endikasyona özgü kontrendikasyonlar yukarıdaki tablolarda (inme: kesin ve göreceli; STEMI; PE).",
        "Kanama riskini artıran durumlar (tüm endikasyonlar): yakın majör cerrahi veya doğum, organ biyopsisi, sistolik > 175 mmHg, akut perikardit, subakut endokardit, ağır karaciğer hastalığı, gebelik, diyabetik hemorajik retinopati, ileri yaş.",
        "Kas içi enjeksiyon yapma; arter ponksiyonu gerekirse bası yapılabilen yer, en az 30 dakika bası."],
 yan=["Kanama: inmede semptomatik intrakraniyal kanama yaklaşık %2-3; transfüzyon gerektiren majör kanama yaklaşık %1.",
      "Anjiyoödem yaklaşık %1 (ACE inhibitörü kullananlarda daha sık), anafilaksi nadir.",
      "Koroner reperfüzyonda aritmiler (sinüs bradikardisi, hızlanmış idiyoventriküler ritim, VT); kolesterol embolisi."],
 etk=ETK,
 ent=["Tenekteplaz tek bolus olduğu için infüzyon pompası ve ikinci hat gerekmez; hastayı trombektomi merkezine sevk ederken 'infüzyon bitti mi' sorusu ortadan kalkar.",
      "İnme dozu (en çok 25 mg) STEMI dozunun (en çok 50 mg) yarısıdır; 50 mg flakondan inmede en fazla 5 mL çekilir.",
      "ASSENT-2'de MI'da intrakraniyal kanama < 65 yaşta %0,4, ≥ 75 yaşta %1,7: yaşlıda yarım doz bu yüzden."],
 hat=["İnme: 0,25 mg/kg, en çok 25 mg, 5 sn bolus.", "STEMI: 30-50 mg kilo bandı, ≥ 75 yaşta yarım.", "0,4 mg/kg inmede kullanılmaz.", "Kontrendikasyonlar alteplazla aynı."],
 sin=["Tenekteplazın inme dozu: 0,25 mg/kg, en çok 25 mg.",
      "STEMI'de ≥ 75 yaşta yarım doz tenekteplaz (STREAM-2).",
      "Tenekteplaz alteplaza göre daha fibrine özgü ve daha uzun yarılanma ömürlü: tek bolus."],
 pra=["Flakona 'İNME 0,25 mg/kg' veya 'STEMI' diye yaz; iki doz arasındaki fark ölümcül olabilir.",
      "İnmede hesaplanan hacmi enjektöre çektikten sonra flakonu hemen at.",
      "Bolustan sonra damar yolunu SF ile yıka; dekstrozlu hatla karıştırma (çöker)."],
 vk=("Kurgu vaka", "80 yaşında, 70 kg, anterior STEMI; en yakın PKG merkezine sevk 3 saat.", "Tromboliz dozu?",
     "Tenekteplaz 70-79 kg için 40 mg; ≥ 75 yaş olduğu için yarım doz = 20 mg tek bolus. Klopidogrel 75 mg (yüklemesiz), aspirin, enoksaparin (bolussuz, 0,75 mg/kg SC); farmako-invaziv strateji için sevk."),
 notu="Tenekteplaz kendi kartına ayrıldı: inmede doz bantları ve hesaplayıcı, kesin/göreceli kontrendikasyon tablosu ve kontrol listesi, STEMI ve PE kontrendikasyonları, kanıt, yan etkiler ve etkileşimler.")

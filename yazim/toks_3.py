from yazim import *
from kaynakca import UTD
from kaynakca_toks import *

CH = "toksikoloji"

# ---------------------------------------------------------------- Karbon monoksit
konu("karbon-monoksit", "Karbon monoksit zehirlenmesi", CH, "ACEP klinik politika 2017",
 ["Kış aylarında soba, şofben ve jeneratör kaynaklı; aynı evden birden fazla kişide baş ağrısı, bulantı, baş dönmesi tipik.",
  "Nabız oksimetresi yanıltıcıdır (normal görünür); COHb'yi kan gazında CO-oksimetri ile ölç. Noninvaziv CO ölçümü tanı için kullanılmaz.",
  "Tedavi: hemen %100 oksijen (rezervuarlı maske 15 L/dk); COHb yarılanma süresini yaklaşık 5 saatten 1 saate düşürür.",
  "Hiperbarik oksijen (HBO) ağır olguda düşünülür: bilinç kaybı, nörolojik bulgu, kardiyak iskemi, ağır asidoz, yüksek COHb, gebelik.",
  "Orta-ağır zehirlenmede EKG ve troponin: miyokard hasarı kötü prognozla ilişkili."],
 [
  B("tani", "Tanı", 2,
    tb(["Bulgu", "Not"],
       ["Hafif", "Baş ağrısı, bulantı, baş dönmesi, halsizlik ('grip benzeri', ev halkında benzer şikâyet)"],
       ["Orta-ağır", "Konfüzyon, senkop, nöbet, koma, göğüs ağrısı, aritmi, laktik asidoz"],
       ["Geç", "Gecikmiş nöropsikiyatrik sekel: 2-40 gün sonra bilişsel bozukluk, kişilik değişikliği, parkinsonizm"],
       ["COHb", "Sigara içmeyende normal < %3, içende %10'a kadar. COHb düzeyi ağırlık ve prognozla iyi korele değildir"],
       refs=["acepco", "litfltox"]),
    uyari("Yangından kurtarılan hastada CO ile birlikte siyanür zehirlenmesini düşün: laktat > 8 mmol/L, açıklanamayan şok veya asidoz.", refs=["litfltox"])),
  B("tedavi", "Tedavi", 3,
    akis("Karbon monoksit zehirlenmesi",
         bas("Kaynaktan uzaklaştır, %100 oksijen (rezervuarlı maske veya entübe ise FiO2 1,0)"),
         adim("Kan gazı (COHb, laktat), EKG, troponin; gebelik testi"),
         karar("Ağır zehirlenme? (bilinç kaybı, nörolojik bulgu, kardiyak iskemi, ağır asidoz, COHb > %25, gebelikte > %15)",
               "HBO merkezine danış (UZEM 114 veya en yakın merkez); transfer güvenliyse HBO",
               "Normobarik %100 oksijen en az 6 saat veya belirtiler geçip COHb < %3 olana kadar"),
         son("Taburculukta geç nörolojik sekel için bilgilendir ve kaynak (soba, baca) güvenliğini sağla"),
         refs=["acepco", "litfltox"]),
    p("ACEP politikasına göre HBO'nun uzun dönem nörobilişsel sonuçlar açısından normobarik oksijene üstünlüğü kesin değildir; HBO veya yüksek akışlı normobarik oksijen kullanılmalıdır (Düzey B). HBO endikasyon ölçütleri merkezler arasında değişir [T].", "acepco")),
  enteresan(
    "Karbon monoksitin hemoglobine afinitesi oksijenden yaklaşık 200-250 kat fazladır; ayrıca oksijen-hemoglobin disosiasyon eğrisini sola kaydırır ve mitokondride sitokrom oksidazı inhibe eder.",
    "Kiraz kırmızısı cilt ders kitaplarında yer alır ama yaşayan hastalarda nadiren görülür; daha çok postmortem bulgudur.",
    "Fetal hemoglobin CO'ya daha yüksek afiniteyle bağlanır; anne iyi görünse bile fetüs ağır etkilenebilir."),
  hatirlatma(
    "SpO2 yanıltır, CO-oksimetri.",
    "%100 oksijen hemen.",
    "Ağırsa HBO danış.",
    "Yangında siyanürü unutma."),
  sinav(
    "COHb yarılanma süresi: oda havasında 4-6 saat, %100 oksijende 60-90 dakika, HBO'da yaklaşık 20-30 dakika.",
    "Beyin görüntülemesinde bilateral globus pallidus lezyonu tipiktir.",
    "Gecikmiş nöropsikiyatrik sekel günler-haftalar sonra ortaya çıkabilir."),
  pratik(
    "Kışın aynı aileden birkaç kişi 'gıda zehirlenmesi' veya 'grip' ile gelirse CO düşün; venöz kan gazı COHb için yeterlidir.",
    "Hastayı evine göndermeden önce kaynağın kontrol edildiğinden emin ol; aynı ortama dönen hasta yeniden zehirlenir."),
  vakalar(
    vaka("Kurgu vaka", "Aynı evden 3 kişi; sobayla ısınıyorlar. Anne (gebe, 24 hafta) baş ağrısı ve bulantı, COHb %18. Baba kısa süre bilinç kaybı geçirmiş, COHb %22.",
         "HBO kime?",
         "Baba (bilinç kaybı) ve gebe anne (COHb > %15) için HBO merkezine danış. Hepsine %100 oksijen, EKG ve troponin; obstetrik değerlendirme.")),
 ],
 [ACEP_CO, LITFL, UTD("Carbon monoxide poisoning", "carbon monoxide poisoning")])

# ---------------------------------------------------------------- Siyanür
konu("siyanur", "Siyanür zehirlenmesi", CH, "LITFL + derlemeler",
 ["Kaynaklar: kapalı alan yangını (plastik, yün), endüstri (galvanizleme, kuyumculuk), nitroprusid, bazı çekirdekler (amigdalin).",
  "Hücresel solunumu durdurur: hızlı bilinç kaybı, nöbet, şok, ağır laktik asidoz; venöz kan 'arterleşir' (venöz O2 yüksek).",
  "Yangında laktat > 8 mmol/L siyanür zehirlenmesini kuvvetle düşündürür.",
  "Antidot: hidroksokobalamin 5 g IV 15 dakikada (çocukta 70 mg/kg), gerekirse 5 g daha.",
  "Duman inhalasyonunda nitritlerden kaçın: methemoglobin + karboksihemoglobin oksijen taşınmasını daha da bozar."],
 [
  B("tedavi", "Tedavi", 3,
    tb(["Antidot", "Doz", "Not"],
       ["Hidroksokobalamin (tercih)", "5 g IV 15 dakikada; çocukta 70 mg/kg; ikinci doz 5 g", "Siyanürü bağlayıp siyanokobalamin yapar. Cilt ve idrar kırmızı; kolorimetrik testleri ve hemodiyaliz cihazı kan kaçağı alarmını bozar"],
       ["Sodyum tiyosülfat", "12,5 g IV (çocukta 0,5 g/kg) [T]", "Etkisi yavaş; hidroksokobalaminle birlikte verilebilir (ayrı yoldan)"],
       ["Sodyum nitrit", "300 mg IV [T]", "Methemoglobin oluşturur; duman inhalasyonunda ve CO zehirlenmesinde kaçın"],
       refs=["litfltox"]),
    li("Destek: %100 oksijen, havayolu, vazopressör, nöbet için benzodiazepin, asidoz için bikarbonat.",
       "Kurtarıcılar kendilerini korumalı; ağızdan ağıza solunum yapılmamalı.",
       "Ölçüm geç çıkar; tedavi klinik tanıyla başlanır.",
       refs=["litfltox"])),
  enteresan(
    "Acı badem kokusunu insanların yaklaşık %20-40'ı genetik olarak alamaz; bu yüzden koku tanıda güvenilir değildir.",
    "Kayısı ve acı badem çekirdeklerindeki amigdalin bağırsakta siyanüre dönüşür; 'alternatif kanser tedavisi' olarak satılan laetril zehirlenmelere yol açmıştır."),
  hatirlatma(
    "Yangın + şok + laktat > 8 = siyanür.",
    "Hidroksokobalamin 5 g.",
    "Duman inhalasyonunda nitrit yok."),
  sinav(
    "Siyanür sitokrom c oksidazı (kompleks IV) inhibe eder.",
    "Venöz kan gazında yüksek PO2 (arteriyovenöz O2 farkı azalmış) siyanürü düşündürür.",
    "Uzun süreli nitroprusid infüzyonu siyanür birikimine yol açabilir."),
  pratik(
    "Hidroksokobalamin verilecekse öncesinde kan örneklerini al (laktat, COHb, karaciğer testleri); sonradan ölçümler bozulur.",
    "Kapalı alan yangınından çıkarılan, bilinci bozuk ve hipotansif hastada beklemeden hidroksokobalamin ver."),
  vakalar(
    vaka("Kurgu vaka", "Ev yangınından çıkarılan 40 yaşında kadın. GKS 7, KB 75/40, laktat 12 mmol/L, COHb %14.",
         "Tedavi?",
         "Entübasyon, FiO2 1,0, hidroksokobalamin 5 g IV (öncesinde kan örnekleri), vazopressör; CO için HBO danışması stabilizasyondan sonra.")),
 ],
 [LITFL, UTD("Cyanide poisoning", "cyanide poisoning")])

# ---------------------------------------------------------------- Organofosfat
konu("organofosfat", "Organofosfat ve karbamat zehirlenmesi", CH, "Eddleston, Lancet 2008",
 ["Tarım ilaçları; kolinesteraz inhibisyonu ile muskarinik, nikotinik ve santral bulgular.",
  "Ölüm nedeni solunum yetmezliği: bronkore, bronkospazm, solunum kas güçsüzlüğü, santral depresyon.",
  "Atropin: 1-3 mg IV, yanıt yoksa 5 dakikada bir dozu iki katına çıkar; hedef kuru göğüs, nabız > 80, sistolik > 80 mmHg.",
  "Pralidoksim (oksim) erken verilir; etkisi tartışmalı ama özellikle dimetil olmayan bileşiklerde denenir.",
  "Personeli koru: giysileri çıkar, cildi yıka; süksinilkolinden kaçın."],
 [
  B("klinik", "Klinik", 3,
    tb(["Reseptör", "Bulgular"],
       ["Muskarinik", "Bradikardi, miyozis, salivasyon, lakrimasyon, terleme, ishal, kusma, idrar kaçırma, bronkore, bronkospazm"],
       ["Nikotinik", "Fasikülasyon, kas güçsüzlüğü, paralizi; taşikardi ve hipertansiyon olabilir"],
       ["Santral", "Konfüzyon, koma, nöbet, solunum depresyonu"],
       refs=["opeddleston"]),
    li("Ara sendrom: 24-96 saat sonra proksimal kas, boyun fleksörü ve kranyal sinir güçsüzlüğü, solunum yetmezliği; kolinerjik bulgular düzelmiş olabilir.",
       "Gecikmiş nöropati: 1-3 hafta sonra distal motor nöropati.",
       "Eritrosit asetilkolinesteraz düzeyi tanıyı destekler; tedavi klinik tanıyla başlar.",
       refs=["opeddleston"])),
  B("tedavi", "Tedavi", 4,
    akis("Organofosfat zehirlenmesi",
         bas("Dekontaminasyon (personel korunarak), havayolu, oksijen"),
         adim("Atropin 1-3 mg IV hızlı bolus"),
         karar("5 dakika sonra atropinizasyon hedeflerine ulaşıldı mı? (göğüs temiz, nabız > 80, sistolik > 80, koltuk altı kuru, pupil iğne başı değil)",
               "İnfüzyon: toplam yükleme dozunun %10-20'si saatte",
               "Dozu iki katına çıkararak tekrarla (2, 4, 8, 16 mg...)"),
         adim("Pralidoksim: 30 mg/kg IV 20 dakikada, sonra 8 mg/kg/saat infüzyon (WHO) [T]"),
         adim("Nöbet ve ajitasyon: benzodiazepin"),
         son("Yoğun bakım; ara sendrom için solunum gücünü (boyun fleksiyonu, vital kapasite) izle"),
         refs=["opeddleston"]),
    ornek("Atropin titrasyonu",
          ["0. dk: atropin 2 mg IV",
           "5. dk: göğüste raller sürüyor, nabız 52/dk: 4 mg",
           "10. dk: raller azaldı, nabız 70/dk: 8 mg",
           "15. dk: göğüs temiz, nabız 96/dk, sistolik 105 mmHg: hedefe ulaşıldı (toplam 14 mg)"],
          "İnfüzyon: toplam 14 mg'ın %10-20'si = 1,4-2,8 mg/saat. Atropin toksisitesi (deliryum, hipertermi, ileus) gelişirse infüzyonu durdur, düzelince %20 azaltarak yeniden başla.",
          title="Örnek: atropinizasyon"),
    uyari("Süksinilkolin kolinesteraz inhibisyonu nedeniyle uzun süre etki eder; entübasyonda rokuronyum tercih et (genellikle daha yüksek doz gerekir).", refs=["opeddleston"])),
  enteresan(
    "Organofosfat zehirlenmesinde gereken atropin dozu yüzlerce miligrama çıkabilir; hastanede atropin stoğunun erken tükenmesi sık yaşanan bir sorundur.",
    "Taşikardi atropini kesme nedeni değildir: hipoksi, hipovolemi, pnömoni veya nikotinik etki taşikardiye yol açabilir; asıl hedef göğsün temizlenmesidir."),
  hatirlatma(
    "Atropin: doz iki katına, 5 dakikada bir.",
    "Hedef: kuru göğüs.",
    "Erken pralidoksim.",
    "Süksinilkolin yok.",
    "Ara sendromu izle."),
  sinav(
    "Karbamatlarda kolinesteraz inhibisyonu geri dönüşlüdür ve 'yaşlanma' olmaz; santral etkileri daha azdır.",
    "Ara sendromun mekanizması nöromüsküler kavşakta süren nikotinik disfonksiyondur.",
    "Miyozis olmaması organofosfatı dışlamaz (nikotinik etki midriyazis yapabilir)."),
  pratik(
    "Hastanın giysilerini çıkarıp kapalı torbaya koy; personel eldiven ve önlük kullansın.",
    "Atropin için büyük flakon veya hazır karışım iste, eczaneyi erken uyar."),
  vakalar(
    vaka("Kurgu vaka", "45 yaşında çiftçi, 1 saat önce tarım ilacı içmiş. Ağzından köpük geliyor, terli, miyozis, nabız 44/dk, akciğerlerde yaygın raller, SpO2 %84.",
         "Tedavi?",
         "Dekontaminasyon, oksijen, atropin 2 mg IV ve 5 dakikada bir iki katına çıkararak kuru göğüs hedefine kadar; pralidoksim; gerekirse rokuronyumla entübasyon; yoğun bakım.")),
 ],
 [OP, LITFL, UTD("Organophosphate and carbamate poisoning", "organophosphate carbamate poisoning")])

# ---------------------------------------------------------------- Demir
konu("demir", "Demir zehirlenmesi", CH, "LITFL + derlemeler",
 ["Toksisite elemental demire göre hesaplanır: < 20 mg/kg genellikle belirtisiz, 20-60 mg/kg GİS belirtileri, > 60 mg/kg sistemik toksisite.",
  "Kusma, ishal ve GİS kanaması ilk 6 saatte; olmaması ciddi zehirlenmeyi büyük ölçüde dışlar.",
  "4-6. saat serum demir düzeyi > 500 µg/dL ağır zehirlenme göstergesi.",
  "Aktif kömür bağlamaz; grafide tablet görülüyorsa tüm barsak irigasyonu.",
  "Desferrioksamin: şok, asidoz, bilinç bozukluğu veya düzey > 500 µg/dL; 15 mg/kg/saat IV."],
 [
  B("hesap", "Doz hesabı", 2,
    formul("demirdoz", "Elemental demir dozu",
           [gir("mg", "Alınan demir tuzu (toplam)", "mg", 3000, 0, 100000, 50),
            gir("oran", "Elemental demir oranı (sülfat %20, fumarat %33, glukonat %12)", "%", 20, 1, 100, 1),
            gir("kg", "Vücut ağırlığı", "kg", 20, 2, 200, 1)],
           [cik("Elemental demir", "mg*oran/100", "mg", 0),
            cik("Doz", "mg*oran/100/kg", "mg/kg", 0)],
           note="< 20 mg/kg düşük risk; 20-60 mg/kg GİS belirtileri; > 60 mg/kg sistemik toksisite. Kutudaki 'elemental demir' değerini doğrudan kullanabilirsen oranı %100 yap.")),
  B("klinik", "Evreler ve tedavi", 3,
    tb(["Evre", "Zaman", "Bulgular"],
       ["1. GİS", "0-6 saat", "Kusma, ishal, hematemez, karın ağrısı"],
       ["2. Latent", "6-24 saat", "Görece düzelme (yanıltıcı)"],
       ["3. Şok, asidoz", "6-72 saat", "Hipovolemi, metabolik asidoz, koagülopati"],
       ["4. Karaciğer", "12-96 saat", "Hepatik nekroz"],
       ["5. Darlık", "2-8 hafta", "Gastrik çıkış obstrüksiyonu"],
       refs=["litfltox"]),
    tb(["Tedavi", "Ayrıntı"],
       ["Sıvı", "Agresif kristaloid"],
       ["Tüm barsak irigasyonu", "Grafide radyoopak tablet varsa"],
       ["Desferrioksamin", "15 mg/kg/saat IV (hipotansiyonda yavaşlat); genellikle en çok 24 saat (uzun kullanımda ARDS riski); idrar 'pembe şarap' rengi"],
       ["Hedef", "Klinik düzelme, asidozun düzelmesi, idrar renginin normalleşmesi"],
       refs=["litfltox"])),
  enteresan(
    "Demir tabletleri radyoopaktır ve karın grafisinde görülebilir; ancak çiğneme tabletleri ve sıvı formlar görülmez.",
    "Çocukluk çağı ölümcül zehirlenmelerinin bir dönem en sık nedenlerinden biri, annenin gebelikte kullandığı demir tabletleriydi."),
  hatirlatma(
    "Elemental demirle hesapla.",
    "> 60 mg/kg sistemik.",
    "Kömür bağlamaz.",
    "Desferrioksamin 15 mg/kg/saat."),
  sinav(
    "Demir zehirlenmesinde latent faz yanıltıcıdır.",
    "Desferrioksamin ferrioksamin oluşturur; idrar pembe-kırmızı renk alır.",
    "Desferrioksamin Yersinia enterocolitica enfeksiyonu riskini artırır."),
  pratik(
    "6 saat izlemde kusma ve ishal olmayan çocukta ciddi demir zehirlenmesi olası değildir.",
    "Serum demir düzeyini 4-6. saatte al; yavaş salınımlıda tekrarla."),
  vakalar(
    vaka("Kurgu vaka", "3 yaşında, 14 kg çocuk, annesinin 20 tablet ferröz sülfat (325 mg) tabletini yutmuş. 2 kez kusmuş.",
         "Risk?",
         "6500 mg x %20 = 1300 mg elemental demir = 93 mg/kg: sistemik toksisite riski. Sıvı, karın grafisi (tablet varsa tüm barsak irigasyonu), 4-6. saat demir düzeyi, kan gazı; şok veya asidozda desferrioksamin.")),
 ],
 [LITFL, UTD("Acute iron poisoning", "acute iron poisoning")])

# ---------------------------------------------------------------- Sülfonilüre
konu("sulfonilure", "Sülfonilüre zehirlenmesi", CH, "LITFL + derlemeler",
 ["Hipoglisemi saatler sonra (16-24 saate kadar) başlayabilir ve uzun sürer.",
  "Çocukta tek tablet bile ciddi hipoglisemi yapabilir: 24 saat izlem.",
  "Tedavi: dekstroz + beslenme; tekrarlayan hipoglisemide oktreotid.",
  "Oktreotid 50 µg SC veya IV, 6 saatte bir (çocukta 1-1,5 µg/kg).",
  "Profilaktik dekstroz infüzyonu hipoglisemiyi geciktirip izlem süresini uzatabilir; belirti olmadıkça rutin başlama."],
 [
  B("tedavi", "Tedavi", 3,
    akis("Sülfonilüre zehirlenmesi",
         bas("Kapiller glukoz saatlik"),
         karar("Hipoglisemi var mı?", "Dekstroz %50 50 mL (veya %10 250 mL) IV, beslenme", "Saatlik glukoz izlemi, beslenme"),
         karar("Hipoglisemi tekrarlıyor mu?", "Oktreotid 50 µg SC/IV 6 saatte bir; dekstroz infüzyonu", "İzlem"),
         son("Oktreotid kesildikten 12-24 saat sonra hipoglisemi yoksa taburcu"),
         refs=["litfltox"]),
    li("Glibenklamid (gliburid) ve klorpropamid uzun etkilidir; gliklazid MR ve glimepirid de uzun süreli hipoglisemi yapabilir.",
       "Oktreotid pankreastan insülin salınımını baskılar; glukagon ise insülin salınımını artırabileceği için rutin önerilmez.",
       refs=["litfltox"])),
  enteresan(
    "Sülfonilüre zehirlenmesinde verilen her glukoz bolusu insülin salınımını yeniden uyarır; bu nedenle oktreotid 'rebound' hipoglisemi döngüsünü kırar.",
    "Diyabeti olmayan bir kişide açıklanamayan tekrarlayan hipoglisemide gizli sülfonilüre kullanımı (yanlışlıkla veya kasıtlı) ayırıcı tanıdadır."),
  hatirlatma(
    "Gecikmiş ve uzun hipoglisemi.",
    "Çocukta 1 tablet = 24 saat izlem.",
    "Oktreotid 50 µg 6 saatte bir."),
  sinav(
    "Hipoglisemide yüksek C-peptid + düşük glukoz: endojen insülin (sülfonilüre veya insülinoma).",
    "Metformin tek başına hipoglisemi yapmaz; asıl tehlike laktik asidozdur."),
  pratik(
    "Taburculuktan önce hastanın birkaç saat oktreotidsiz ve dekstrozsuz normoglisemik kaldığından emin ol.",
    "Yaşlı ve böbrek yetmezlikli diyabetlide terapötik dozda bile uzun hipoglisemi olur: yatırarak izle."),
  vakalar(
    vaka("Kurgu vaka", "2 yaşında çocuk, büyükannesinin glibenklamid tabletinden 1 tane yutmuş olabilir. Şu an iyi, glukoz 85 mg/dL.",
         "Yaklaşım?",
         "Hastaneye yatır, en az 24 saat saatlik glukoz izlemi ve beslenme; hipoglisemi olursa dekstroz ve oktreotid (1-1,5 µg/kg).")),
 ],
 [LITFL, UTD("Sulfonylurea agent poisoning", "sulfonylurea poisoning")])

# ---------------------------------------------------------------- Kostik
konu("kostik-madde", "Kostik madde yutulması", CH, "LITFL + derlemeler",
 ["Alkaliler (lavabo açıcı, sodyum hidroksit) likefaksiyon nekrozuyla derin özofagus hasarı; asitler (kireç çözücü, tuz ruhu) koagülasyon nekrozu, mide hasarı.",
  "Kusturma, nötralizasyon, aktif kömür ve körlemesine nazogastrik sonda yok.",
  "Havayolu: stridor, ses değişikliği, salya = erken ve deneyimli entübasyon (mümkünse fiberoptik).",
  "Kasıtlı alım veya belirtili hastada ilk 12-24 saatte endoskopi (veya kontrastlı BT); perforasyon bulgusunda cerrahi.",
  "Çamaşır suyu (ev tipi hipoklorit) çoğunlukla hafif hasar yapar."],
 [
  B("yaklasim", "Yaklaşım", 3,
    tb(["Bulgu", "Anlamı"],
       ["Stridor, ses kısıklığı, salya", "Havayolu ve larinks hasarı; erken entübasyon"],
       ["Yutma güçlüğü, odinofaji", "Özofagus hasarı"],
       ["Göğüs ağrısı, cilt altı amfizem, ateş, şok", "Özofagus perforasyonu, mediastinit"],
       ["Karın ağrısı, peritonit", "Mide perforasyonu"],
       ["Ağızda yanık yokluğu", "Özofagus hasarını dışlamaz"],
       refs=["litfltox"]),
    tb(["Zargar endoskopik derecelendirme", "Anlamı"],
       ["0", "Normal"],
       ["1", "Mukozal ödem, hiperemi"],
       ["2a", "Yüzeyel ülser, eksüda, frajilite"],
       ["2b", "2a + derin veya çevresel ülser"],
       ["3a", "Fokal nekroz"],
       ["3b", "Yaygın nekroz (darlık ve perforasyon riski yüksek)"],
       refs=["litfltox"]),
    li("Kazara az miktarda alım, belirti yok, ağrısız yutabiliyor (özellikle çocuk): gözlem ve oral deneme yeterli olabilir.",
       "Kasıtlı alım veya belirtili hasta: endoskopi (ilk 12-24 saat; 48-72 saatten sonra perforasyon riski artar) veya kontrastlı BT.",
       "Steroidlerin darlığı önlemedeki etkisi kanıtlanmamıştır; rutin önerilmez.",
       "Proton pompa inhibitörü ve analjezi; ağır hasarda besleme ve cerrahi değerlendirme.",
       refs=["litfltox"])),
  enteresan(
    "Alkalilerin tadı ve kokusu genellikle belirgin olmadığı için daha fazla miktar yutulur; asitler ise ağızda hemen yanma yaptığı için daha az yutulur.",
    "Düğme pil yutulması kostik hasar gibi davranır: özofagusta takılan pil 2 saat içinde ciddi yanık yapabilir, acil endoskopik çıkarma gerekir."),
  hatirlatma(
    "Kusturma, nötralize etme, kömür yok.",
    "Stridor = erken entübasyon.",
    "Belirtiliyse 12-24 saatte endoskopi.",
    "Ağız normal olabilir."),
  sinav(
    "Alkaliler likefaksiyon nekrozu, asitler koagülasyon nekrozu yapar.",
    "Kostik hasarın geç komplikasyonları: özofagus darlığı ve uzun dönemde skuamöz hücreli karsinom riski."),
  pratik(
    "Ürünün kutusunu iste; pH ve içerik bilgisi ağırlığı tahmin ettirir.",
    "Hastanın cildi ve gözü de etkilendiyse bol suyla yıka."),
  vakalar(
    vaka("Kurgu vaka", "30 yaşında kadın, intihar amacıyla lavabo açıcı içmiş. Salya akıyor, ses kısık, inspiratuvar stridor başlıyor.",
         "Öncelik?",
         "Havayolu: deneyimli ekip, mümkünse fiberoptik entübasyon, cerrahi havayolu hazır. Kusturma ve nötralizasyon yok. Stabilizasyon sonrası kontrastlı BT veya endoskopi, cerrahi konsültasyon.")),
 ],
 [LITFL, UTD("Caustic esophageal injury in adults", "caustic esophageal injury")])

# ---------------------------------------------------------------- Mantar
konu("mantar-zehirlenmesi", "Mantar zehirlenmesi", CH, "LITFL + derlemeler",
 ["En önemli soru belirtilerin başlama zamanı: < 6 saat genellikle iyi seyirli, ≥ 6 saat (özellikle 6-24 saat) amatoksin (Amanita phalloides) olasılığı.",
  "Amatoksin: geç başlayan ağır ishal ve kusma, ardından yanıltıcı düzelme, 2-4. günde karaciğer yetmezliği.",
  "Tedavi: agresif sıvı, tekrarlayan doz aktif kömür, silibinin, N-asetilsistein; erken nakil merkezi.",
  "Türkiye'de ilkbahar ve sonbaharda, özellikle Karadeniz ve Marmara'da toplu zehirlenmeler sık; UZEM 114'ü ara.",
  "Aynı yemeği yiyen herkesi çağır ve değerlendir."],
 [
  B("siniflama", "Belirti zamanına göre", 3,
    tb(["Başlangıç", "Mantar / toksin", "Klinik"],
       ["< 6 saat", "Çoğu yabani mantar (GİS irritanları)", "Kusma, ishal; destek tedavisi"],
       ["< 6 saat", "Muskarin (Inocybe, Clitocybe)", "Kolinerjik bulgular; atropin"],
       ["< 6 saat", "İbotenik asit, muskimol (Amanita muscaria, pantherina)", "Ajitasyon, halüsinasyon, sedasyon; destek"],
       ["6-24 saat", "Amatoksin (Amanita phalloides, Lepiota, Galerina)", "Ağır ishal, sonra karaciğer yetmezliği"],
       ["6-24 saat", "Giromitrin (Gyromitra)", "Nöbet; piridoksin"],
       ["Günler-haftalar", "Orellanin (Cortinarius)", "Akut böbrek hasarı"],
       refs=["litfltox"])),
  B("amanita", "Amatoksin tedavisi", 3,
    tb(["Tedavi", "Ayrıntı"],
       ["Sıvı ve elektrolit", "Agresif; ishal ile büyük kayıp"],
       ["Aktif kömür", "Tekrarlayan doz (enterohepatik dolaşım)"],
       ["Silibinin", "5 mg/kg IV 1 saatte, sonra 20 mg/kg/gün sürekli infüzyon [T]"],
       ["N-asetilsistein", "Parasetamol rejimine benzer şekilde [T]"],
       ["Penisilin G", "Silibinin yoksa yüksek doz; kanıtı zayıf [T]"],
       ["İzlem", "AST/ALT, INR, glukoz, böbrek; nakil merkeziyle erken iletişim (INR yükselişi, ensefalopati)"],
       refs=["litfltox"]),
    uyari("Belirtiler 6 saatten sonra başlamışsa veya hasta karışık mantar yemişse amatoksin varsay ve hastayı yatırarak izle. İlk gün normal karaciğer testleri güven vermez.", refs=["litfltox"])),
  enteresan(
    "Bir adet Amanita phalloides mantarı (yaklaşık 50 g) bir erişkini öldürmeye yetecek kadar amatoksin içerir; pişirme, kurutma ve dondurma toksini yok etmez.",
    "Türkiye'de halk arasında 'köygöçüren' olarak bilinen Amanita phalloides, yenebilir türlerle kolayca karıştırılabilir."),
  hatirlatma(
    "≥ 6 saat = amatoksin düşün.",
    "Yanıltıcı düzelme fazı.",
    "Kömür, silibinin, NAC.",
    "Nakil merkezi erken."),
  sinav(
    "Amatoksin RNA polimeraz II'yi inhibe eder.",
    "Giromitrin piridoksin eksikliği yoluyla nöbet yapar.",
    "Muskarinik mantar zehirlenmesinde atropin kullanılır."),
  pratik(
    "Hastadan kalan mantarın veya fotoğrafının saklanmasını iste; mikoloji değerlendirmesi için UZEM'e danış.",
    "Ertesi gün ishalle başvuran ve 'mantar yedim' diyen hastayı gastroenterit diye taburcu etme."),
  vakalar(
    vaka("Kurgu vaka", "Aile (4 kişi) dün öğlen ormandan topladıkları mantarı yemiş. Gece yarısı başlayan şiddetli sulu ishal ve kusma. AST/ALT normal.",
         "Yaklaşım?",
         "Belirtiler yaklaşık 12 saat sonra başlamış: amatoksin olasılığı. Hepsini yatır, sıvı, tekrarlayan doz aktif kömür, silibinin ve NAC, günlük AST/ALT ve INR, UZEM ve nakil merkeziyle iletişim.")),
 ],
 [LITFL, UZEM, UTD("Amatoxin-containing mushroom poisoning (including Amanita phalloides)", "amatoxin mushroom poisoning")])

# ---------------------------------------------------------------- Deli bal
konu("deli-bal", "Deli bal (grayanotoksin) zehirlenmesi", CH, "Grayanotoksin derlemesi (Cardiovasc Toxicol 2012)",
 ["Doğu Karadeniz'de Rhododendron (orman gülü) çiçeklerinden yapılan baldaki grayanotoksin.",
  "Belirtiler 30 dakika ile birkaç saat içinde: baş dönmesi, bulantı-kusma, terleme, bulanık görme, senkop.",
  "Bradikardi, hipotansiyon ve AV blok tipiktir.",
  "Tedavi: sıvı ve atropin 0,5-1 mg IV (tekrarlanabilir); nadiren geçici pacing.",
  "Genellikle 24 saat içinde tamamen düzelir; ölüm çok nadirdir."],
 [
  B("klinik", "Klinik ve tedavi", 3,
    p("Grayanotoksinler hücre zarındaki sodyum kanallarını açık tutarak vagal tonusu artırır; bunun sonucu bradikardi ve hipotansiyondur. Hasta çoğunlukla orta yaşlı bir erkektir ve balı cinsel güç artırıcı, hipertansiyon veya mide rahatsızlığı için 'ilaç' olarak almıştır.", "delibal"),
    tb(["Bulgu", "Tedavi"],
       ["Sinüs bradikardisi, AV blok", "Atropin 0,5-1 mg IV, 3-5 dakikada bir tekrarlanabilir"],
       ["Hipotansiyon", "İzotonik sıvı; yanıtsızsa vazopressör"],
       ["Dirençli bradikardi", "Geçici pacing (nadir)"],
       ["Kusma", "Antiemetik"],
       ["İzlem", "Monitörde, vital bulgular normalleşene kadar (genellikle 12-24 saat)"],
       refs=["delibal"])),
  enteresan(
    "M.Ö. 401'de Ksenophon'un ordusunun Karadeniz kıyısında yediği baldan zehirlendiği anlatılır; 'deli bal' tarihte kaydı tutulan en eski gıda zehirlenmesi örneklerindendir.",
    "Deli bal az miktarda (bir-iki çay kaşığı) bile belirti yapabilir; toksin miktarı balın kaynağına ve mevsimine göre çok değişir."),
  hatirlatma(
    "Karadeniz + bal + bradikardi.",
    "Atropin ve sıvı.",
    "24 saatte düzelir."),
  sinav(
    "Grayanotoksin voltaja duyarlı sodyum kanallarının inaktivasyonunu engeller.",
    "Tipik EKG: sinüs bradikardisi, AV blok (tam bloka kadar); ST değişiklikleri olabilir."),
  pratik(
    "Karadeniz bölgesinde açıklanamayan bradikardi ve senkopla gelen hastaya 'bal yedin mi?' diye sor.",
    "Hastaya ve ailesine balın satış kaynağını sor ve sağlık otoritesine bildir."),
  vakalar(
    vaka("Kurgu vaka", "52 yaşında erkek, kahvaltıda 'şifalı' bal yedikten 1 saat sonra baş dönmesi ve bayılma. Nabız 36/dk, KB 70/40, EKG'de sinüs bradikardisi.",
         "Tedavi?",
         "Deli bal zehirlenmesi. Atropin 0,5-1 mg IV, izotonik sıvı, monitörde izlem; genellikle saatler içinde düzelir.")),
 ],
 [DELIBAL, LITFL, UTD("Plant poisoning: Cardiac glycosides and other cardiotoxic plants", "grayanotoxin mad honey poisoning")])

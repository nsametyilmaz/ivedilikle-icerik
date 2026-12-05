from yazim import *
from kaynakca import UTD
from kaynakca_ger import *

CH = "geriatri-ve-ozel-gruplar"

# ---------------------------------------------------------------- Düşen yaşlı
konu("dusen-yasli", "Düşen yaşlı", CH, "Dünya Düşme Rehberi 2022",
 ["Yaşlıda düşme bir tanı değil belirtidir: neden (senkop, aritmi, inme, enfeksiyon, ilaç, hipoglisemi, ortostatik hipotansiyon) ve sonuç (yaralanma) ayrı ayrı araştırılır.",
  "Antikoagülan kullanan yaşlıda düşük enerjili kafa travmasında BT eşiği düşük tutulur.",
  "Uzun süre yerde kalma: rabdomiyoliz, basınç yarası, hipotermi, dehidratasyon, aspirasyon pnömonisi.",
  "Ayağa kalkma ve yürüme testi (Timed Up and Go > 12-15 sn) yüksek düşme riskini gösterir.",
  "Taburculukta düşmeyi artıran ilaçları (benzodiazepin, antipsikotik, antihipertansif, antikolinerjik) gözden geçir, ev güvenliği ve fizyoterapi öner."],
 [
  B("neden", "Değerlendirme", 3,
    tb(["Alan", "Kontrol"],
       ["Olayın kendisi", "Tanıklı mı, bilinç kaybı, prodrom, ne kadar yerde kaldı?"],
       ["Kardiyovasküler", "EKG, ortostatik KB, üfürüm (aort darlığı)"],
       ["Nörolojik", "Fokal bulgu, yürüyüş, kognisyon, deliryum (4AT)"],
       ["İlaçlar", "Yeni başlanan veya doz artırılan, alkol"],
       ["Laboratuvar", "Glukoz, elektrolit (Na), hemogram, CK (uzun yatış), böbrek"],
       ["Yaralanma", "Kalça, el bileği, kafa, servikal omurga, kotlar"],
       refs=["worldfalls22", "geda14"]),
    li("Yaşlıda servikal omurga yaralanması düşük enerjili düşmelerde de olur (özellikle C1-C2); Kanada servikal kuralı 65 yaş üstünü yüksek risk sayar.",
       refs=["worldfalls22"])),
  enteresan(
    "65 yaş üstündeki her üç kişiden biri yılda en az bir kez düşer; düşenlerin çoğu düşme korkusu nedeniyle aktivitesini kısıtlar, bu da kas kaybını ve yeni düşmeleri artıran bir kısır döngü yaratır."),
  hatirlatma(
    "Düşme bir belirtidir.",
    "Neden + yaralanma.",
    "Yerde kalma süresi.",
    "İlaçları gözden geçir."),
  sinav(
    "Ortostatik hipotansiyon: ayağa kalkınca 3 dk içinde sistolikte ≥ 20 veya diyastolikte ≥ 10 mmHg düşüş.",
    "Yaşlıda kot kırığı sayısı arttıkça pnömoni ve ölüm riski artar."),
  pratik(
    "Taburcu etmeden önce hastayı yürüt: yürüyemeyen yaşlıyı eve gönderme.",
    "Yalnız yaşıyorsa sosyal destek ve acil çağrı cihazı konuş."),
  vakalar(
    vaka("Kurgu vaka", "82 yaşında, yeni başlanan doksazosin ile tuvalete kalkarken düşmüş; 6 saat yerde kalmış, kafa travması yok, KB yatarken 140/80, ayakta 105/65.",
         "Yaklaşım?",
         "Ortostatik hipotansiyon (ilaç): doksazosini kes veya değiştir; CK, böbrek, elektrolit (uzun yatış), basınç alanları, yaralanma taraması; yürüme değerlendirmesi ve ev desteği.")),
 ],
 [DUSME, GEDA, UTD("Falls in older persons: Risk factors and patient evaluation", "falls elderly emergency")])

# ---------------------------------------------------------------- Geriatrik deliryum
konu("geriatrik-deliryum", "Geriatrik deliryum", CH, "NICE CG103 + 4AT",
 ["Yaşlı acil hastalarının yaklaşık %10'unda deliryum vardır ve çoğu gözden kaçar; özellikle hipoaktif tip.",
  "4AT 2 dakikada yapılan, eğitim gerektirmeyen geçerli bir tarama aracıdır.",
  "Deliryum bir tıbbi acildir: enfeksiyon, ilaç, metabolik bozukluk, idrar retansiyonu, kabızlık, ağrı, hipoksi, inme gibi nedenleri ara.",
  "İlaç dışı önlemler önce: gözlük ve işitme cihazı, oryantasyon, aile varlığı, uyku düzeni, hidrasyon, mobilizasyon.",
  "Antipsikotik yalnız kendine veya başkasına zarar riski veya ağır sıkıntıda, düşük doz ve kısa süre (haloperidol 0,5 mg); benzodiazepin yalnız alkol/benzodiazepin yoksunluğunda."],
 [
  B("4at", "4AT", 3,
    formul("4at", "4AT deliryum taraması",
           [gir("uyan", "Uyanıklık (0 normal, 4 belirgin anormal: uykulu veya ajite)", "", 0, 0, 4, 4),
            gir("amt", "AMT4: yaş, doğum tarihi, yer, yıl (0 hatasız, 1 bir hata, 2 iki veya daha fazla hata)", "", 1, 0, 2, 1),
            gir("dikkat", "Dikkat: ayları geriye sayma (0 ≥ 7 ay doğru, 1 başlar ama < 7, 2 yapamaz)", "", 1, 0, 2, 1),
            gir("akut", "Akut değişiklik veya dalgalanma (0 yok, 4 var)", "", 4, 0, 4, 4)],
           [cik("4AT", "uyan + amt + dikkat + akut", "puan", 0)],
           note="≥ 4: olası deliryum ± kognitif bozukluk; 1-3: olası kognitif bozukluk; 0: deliryum ve ağır kognitif bozukluk olası değil."),
    tb(["Neden (DELIRIUM)", "Örnek"],
       ["İlaçlar", "Antikolinerjik, benzodiazepin, opioid, steroid"],
       ["Elektrolit, endokrin", "Hiponatremi, hipoglisemi, hiperkalsemi"],
       ["Düşük oksijen / perfüzyon", "Pnömoni, KY, AKS"],
       ["Enfeksiyon", "İdrar, akciğer, deri"],
       ["Retansiyon", "İdrar, gaita"],
       ["İntrakranial", "İnme, subdural hematom"],
       ["Ağrı, uykusuzluk, çevre değişikliği", ""],
       refs=["nicecg103", "4at"])),
  enteresan(
    "Acilde deliryum gelişen yaşlıların 6 aylık ölüm riski deliryumu olmayanların yaklaşık iki katıdır; deliryum, yaşlı beynin 'troponini' gibi kabul edilebilir."),
  hatirlatma(
    "Her yaşlıya 4AT.",
    "Hipoaktif tipi kaçırma.",
    "Nedeni bul.",
    "Önce ilaç dışı önlem."),
  sinav(
    "Deliryumun ana özellikleri: akut başlangıç, dalgalanma, dikkat bozukluğu.",
    "Demans hastalarında deliryum riski yüksektir; ikisi birlikte olabilir."),
  pratik(
    "Yakınından 'bazal' durumunu öğren: her zaman böyle mi?",
    "Acil sedyesinde uzun bekleyen yaşlıyı sık değerlendir; bekleme süresi deliryumu artırır."),
  vakalar(
    vaka("Kurgu vaka", "86 yaşında kadın, kızına göre 2 gündür 'farklı', uykulu; uyandırılınca cevap veriyor ama yaşını ve yılı bilmiyor, ayları geriye sayamıyor.",
         "4AT ve yaklaşım?",
         "4AT = 4 (uyanıklık) + 2 + 2 + 4 = 12: deliryum. Neden araştırması (idrar, akciğer, glukoz, Na, ilaçlar, retansiyon), ilaç dışı önlemler, yatış.")),
 ],
 [NICE_DEL, FAT4, UTD("Diagnosis of delirium and confusional states", "delirium older adults emergency")])

# ---------------------------------------------------------------- Polifarmasi
konu("polifarmasi", "Polifarmasi", CH, "AGS Beers 2023 + STOPP/START v3",
 ["Yaşlılarda acil başvuruların önemli bir kısmı ilaç yan etkisine bağlıdır: en sık antikoagülanlar, antidiyabetikler (insülin, sülfonilüre), opioidler, antiagregan.",
  "Her yaşlıda ilaç listesi: reçeteli, reçetesiz, bitkisel; son değişiklikler.",
  "Beers ve STOPP ölçütleri potansiyel uygunsuz ilaçları tanımlar.",
  "Acilde yeni ilaç başlarken etkileşim, böbrek fonksiyonu (kreatinin klirensi) ve düşme riskini düşün.",
  "'Önce zarar verme': kaçınılması gereken ilaçları başlatma, mümkünse kes veya aile hekimine bildir."],
 [
  B("beers", "Yaşlıda kaçınılacak sık acil ilaçlar", 3,
    tb(["İlaç", "Sorun", "Alternatif"],
       ["Birinci kuşak antihistaminik (difenhidramin, hidroksizin)", "Antikolinerjik, deliryum, düşme", "İkinci kuşak antihistaminik"],
       ["Benzodiazepin, Z ilaçları", "Deliryum, düşme, kırık", "Uyku hijyeni; gerekirse düşük doz melatonin"],
       ["Kas gevşetici (siklobenzaprin, metokarbamol)", "Sedasyon, antikolinerjik", "Parasetamol, topikal NSAİİ"],
       ["NSAİİ (uzun süreli)", "GİS kanama, AKI, KY", "Parasetamol, topikal"],
       ["Meperidin (petidin)", "Nörotoksik metabolit", "Diğer opioidler düşük doz"],
       ["Sülfonilüre (glibenklamid)", "Uzun hipoglisemi", "DPP-4i, insülin dikkatle"],
       ["Metoklopramid", "Ekstrapiramidal", "Ondansetron (QT)"],
       ["Nitrofurantoin (KrKl < 30)", "Etkisiz, toksik", "Başka antibiyotik"],
       refs=["beers23", "stopp3"]),
    li("Kreatinin klirensini Cockcroft-Gault ile hesapla; serum kreatinin normal görünse bile yaşlıda klirens düşük olabilir.",
       refs=["beers23"])),
  enteresan(
    "Beers ölçütlerini 1991'de geriatrist Mark Beers huzurevi sakinleri için hazırladı; bugün dünya çapında en çok kullanılan uygunsuz ilaç listesidir ve her 3-4 yılda bir güncellenir."),
  hatirlatma(
    "İlaç listesi.",
    "Beers ve STOPP.",
    "KrKl hesapla.",
    "Antikolinerjikten kaçın."),
  sinav(
    "Yaşlıda ilaç ilişkili acil başvuruların en sık nedeni varfarin, insülin ve oral antidiyabetiklerdir.",
    "'Reçete kaskadı': yan etkiyi yeni bir ilaçla tedavi etmek."),
  pratik(
    "Hastadan ilaç kutularını getirmesini iste; listeler çoğu zaman eksiktir.",
    "Taburcu reçetesinde yeni ilacın neden başlandığını ve ne kadar süreceğini yaz."),
  vakalar(
    vaka("Kurgu vaka", "80 yaşında erkek, kaşıntı için hidroksizin başlanmış; 2 gün sonra konfüzyon ve idrar retansiyonu.",
         "Yaklaşım?",
         "Antikolinerjik yan etki (Beers): hidroksizini kes, mesane kateteri, deliryum değerlendirmesi; kaşıntı için ikinci kuşak antihistaminik veya nemlendirici.")),
 ],
 [BEERS, STOPP, UTD("Drug prescribing for older adults", "Beers criteria emergency")])

# ---------------------------------------------------------------- Kırılganlık
konu("kirilganlik", "Kırılganlık", CH, "Klinik Kırılganlık Ölçeği (Rockwood)",
 ["Kırılganlık (frailty), yaştan bağımsız olarak fizyolojik rezervin azalmasıdır; küçük bir stres (enfeksiyon, ilaç) büyük işlev kaybına yol açar.",
  "Klinik Kırılganlık Ölçeği (KKÖ) hastanın 2 hafta önceki durumuna göre 1-9 arasında puanlanır; acilde hızlı ve geçerlidir.",
  "KKÖ ≥ 5 kırılgan: daha yüksek ölüm, yatış ve komplikasyon riski; tedavi hedefleri hasta ve ailesiyle konuşulmalı.",
  "Kırılganlık tek başına yoğun bakım veya tedaviyi reddetme nedeni değildir; ortak karar vermenin bir parçasıdır.",
  "Kırılgan hastada travma ve sepsis bulguları silik olabilir."],
 [
  B("kko", "Klinik Kırılganlık Ölçeği", 3,
    tb(["Puan", "Tanım"],
       ["1", "Çok iyi: güçlü, aktif"],
       ["2", "İyi: hastalık yok, ara sıra aktif"],
       ["3", "İdare ediyor: tıbbi sorunları kontrol altında, düzenli yürüyüş dışında aktif değil"],
       ["4", "Çok hafif kırılgan: bağımsız ama belirtiler aktiviteyi sınırlıyor, 'yavaşlamış'"],
       ["5", "Hafif kırılgan: alışveriş, ulaşım, ev işlerinde yardım gerekir"],
       ["6", "Orta kırılgan: dış aktivitelerde ve ev içinde yardım, banyoda yardım"],
       ["7", "Ağır kırılgan: kişisel bakımda tamamen bağımlı (fiziksel veya kognitif), ama stabil"],
       ["8", "Çok ağır kırılgan: tamamen bağımlı, yaşamının sonuna yaklaşıyor"],
       ["9", "Terminal: beklenen yaşam < 6 ay"],
       refs=["cfs"])),
  enteresan(
    "KKÖ COVID-19 salgınında yoğun bakım kararlarında yaygın kullanıldı; ancak yazarları, ölçeğin tek başına kaynak ayırma aracı olarak değil, bütüncül değerlendirmenin parçası olarak kullanılması gerektiğini vurguladı."),
  hatirlatma(
    "2 hafta önceki duruma göre puanla.",
    "≥ 5 kırılgan.",
    "Hedefleri konuş.",
    "Bulgular silik olabilir."),
  sinav(
    "KKÖ 65 yaş altında ve stabil engellilerde (ör. serebral palsi) geçerli değildir.",
    "Kırılgan yaşlıda ateş olmadan sepsis görülebilir."),
  pratik(
    "Yakınına 'iki hafta önce neler yapabiliyordu?' diye sor.",
    "Kırılgan hastada taburculuk öncesi evde destek, düşme riski ve ilaç yönetimini planla."),
  vakalar(
    vaka("Kurgu vaka", "84 yaşında kadın, pnömoni; 2 hafta önce evde yürüteçle dolaşıyor, banyo ve giyinmede kızının yardımına ihtiyaç duyuyormuş.",
         "KKÖ?",
         "KKÖ 6 (orta kırılgan): yatış, deliryum önlemleri, tedavi hedeflerini hasta ve ailesiyle konuş; yoğun bakım kararında bütüncül değerlendirme.")),
 ],
 [CFS, GEDA, UTD("Frailty", "clinical frailty scale emergency")])

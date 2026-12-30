# Akut koroner sendrom kaynakları (Aralık 2026 revizyonu).
from urllib.parse import quote
from yazim import K


def UT(id, baslik, arama):
    """Birden çok UpToDate bağlantısı olan konular için ayrı kimlikli bağlantı."""
    return K(id, "UpToDate: " + baslik, "UpToDate", "", 2026, "reference", "paid",
             "https://www.uptodate.com/contents/search?search=" + quote(arama))


U_CP = UT("utdcp", "Evaluation of the adult with chest pain in the emergency department", "adult chest pain emergency department")
U_ED = UT("utded", "Initial evaluation and management of suspected acute coronary syndrome in the emergency department", "suspected acute coronary syndrome emergency department")
U_STEMI = UT("utdstemi", "Overview of the acute management of ST-elevation myocardial infarction", "ST elevation myocardial infarction acute management")
U_REP = UT("utdreperf", "Acute STEMI: Selecting a reperfusion strategy", "STEMI selecting a reperfusion strategy")
U_LIT = UT("utdlitik", "Acute STEMI: The use of fibrinolytic therapy", "STEMI fibrinolytic therapy")
U_PRE = UT("utdpre", "Prehospital fibrinolysis for STEMI", "prehospital fibrinolysis STEMI")
U_FAIL = UT("utdfail", "Management of failed fibrinolysis or threatened reocclusion in acute STEMI", "failed fibrinolysis reocclusion STEMI")
U_AC = UT("utdac", "Anticoagulant therapy in acute STEMI", "anticoagulant therapy STEMI")
U_AP = UT("utdap", "Antiplatelet agents in acute STEMI", "antiplatelet agents STEMI")
U_EKG = UT("utdekg", "Electrocardiogram in the diagnosis of myocardial ischemia and infarction", "electrocardiogram myocardial ischemia infarction")
U_MI = UT("utdmi", "Diagnosis of acute myocardial infarction", "diagnosis of acute myocardial infarction")
U_TROP = UT("utdtrop", "Troponin testing: Clinical use", "troponin testing clinical use")
U_NSTE = UT("utdnste", "Overview of the acute management of non-ST-elevation acute coronary syndromes", "non-ST elevation acute coronary syndrome acute management")

UDMI5 = K("udmi5", "Fifth Universal Definition of Myocardial Infarction (2026)", "Mills NL, Newby LK, Zaman S, et al.",
          "Glob Heart. 2026;21(1):64 (Eur Heart J, Circulation ve JACC'de eş zamanlı)", 2026, "consensus", "free-copyright", "https://doi.org/10.5334/gh.1578")
HEPSTEMI = K("hepstemi", "HEPARIN-STEMI: ilk tıbbi temasta UFH", "Fister M, et al.", "Circulation. 2026;153(20):1526-1534", 2026, "rct", "paid",
             "https://doi.org/10.1161/CIRCULATIONAHA.126.079839")
UFHMETA = K("ufhmeta", "STEMI'de hastane öncesi UFH: meta-analiz", "Wu YJ, et al.", "Eur J Emerg Med. 2027;34(1):21-31", 2027, "meta-analysis", "free-copyright",
            "https://doi.org/10.1097/MEJ.0000000000001371")
NITRAT = K("nitratrv", "Sağ ventrikül MI'da nitratlar: sistematik derleme ve meta-analiz", "Wilkinson-Stokes M, et al.", "Emerg Med J. 2023;40(2):108-113", 2023,
           "meta-analysis", "paid", "https://doi.org/10.1136/emermed-2021-212294")
OMIREV = K("omirev", "Akut koroner tıkanmanın EKG bulguları: derleme", "Ricci F, et al.", "Ann Emerg Med. 2025;85(4):330-340", 2025, "review", "paid",
           "https://doi.org/10.1016/j.annemergmed.2024.11.019")
DETO2X = K("deto2x", "Oxygen Therapy in Suspected Acute Myocardial Infarction (DETO2X-AMI)", "Hofmann R, et al.", "N Engl J Med. 2017;377:1240-1249", 2017, "rct", "paid",
           "https://pubmed.ncbi.nlm.nih.gov/28844200/")
GLICK = K("glick12", "Development and validation of a prioritization rule for obtaining an immediate 12-lead electrocardiogram in the ED", "Glickman SW, et al.",
          "Am Heart J. 2012;163:372", 2012, "study", "paid", "https://pubmed.ncbi.nlm.nih.gov/22424007/")
CANTO = K("canto00", "MI presenting without chest pain: prevalence, clinical characteristics and mortality", "Canto JG, et al.", "JAMA. 2000;283:3223", 2000, "study", "paid",
          "https://pubmed.ncbi.nlm.nih.gov/10866870/")
FANAROFF = K("fanaroff", "Does This Patient With Chest Pain Have Acute Coronary Syndrome?", "Fanaroff AC, et al.", "JAMA. 2015;314:1955", 2015, "review", "paid",
             "https://pubmed.ncbi.nlm.nih.gov/26547467/")
STREAM2 = K("stream2", "STREAM-2: Half-dose tenecteplase or primary PCI in older patients with STEMI", "Van de Werf F, et al.", "Circulation. 2023;148(9):753-764", 2023,
            "rct", "paid", "https://pubmed.ncbi.nlm.nih.gov/37439219/")
V_DEWINTER = K("vdewinter", "de Winter paterni ve diyagonal dal tıkanması (olgu)", "Ni, et al.", "BMC Cardiovasc Disord. 2024;24:524", 2024, "case", "open-commercial",
               "https://doi.org/10.1186/s12872-024-04208-z")
V_RV = K("vrv", "A Right Turn in Diagnosis: TAPSE in Isolated Right Ventricular MI (olgu)", "Dinesh, et al.", "POCUS J. 2025;10(1):68-71", 2025, "case", "open-commercial",
         "https://doi.org/10.24908/pocusj.v10i01.18433")
V_NORMAL = K("vnormal", "Normal EKG ve troponine rağmen LAD tıkanması (olgu)", "Miyamoto, et al.", "Am J Case Rep. 2022;23:e936891", 2022, "case", "open-nc",
             "https://doi.org/10.12659/AJCR.936891")
V_DISEKSIYON = K("vdisek", "STEMI ile gelen aort diseksiyonu (olgu)", "Cataldo, et al.", "Rev Med Chil. 2023;151(9):1250-1254", 2023, "case", "free-copyright",
                 "https://doi.org/10.4067/s0034-98872023000901250")

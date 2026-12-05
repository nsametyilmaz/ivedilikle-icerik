# Toksikoloji kaynakları.
from yazim import K


def ARA(id, baslik, yazar, dergi, yil, tur, lisans, arama):
    """PMID'si doğrulanamayan kaynak: PubMed aramasına bağlanır."""
    return K(id, baslik, yazar, dergi, yil, tur, lisans, "https://pubmed.ncbi.nlm.nih.gov/?term=" + arama.replace(" ", "+"))


LITFL = K("litfltox", "LITFL Toxicology Library", "Life in the Fast Lane", "litfl.com", 2025, "reference", "open-nc",
          "https://litfl.com/tox-library/")
UZEM = K("uzem", "Ulusal Zehir Danışma Merkezi (UZEM), 114", "T.C. Sağlık Bakanlığı", "", 2025, "reference", "free-copyright",
         "https://hsgm.saglik.gov.tr/")
APAP23 = K("apap23", "Management of acetaminophen poisoning in the US and Canada: a consensus statement", "Dart RC, et al.",
           "JAMA Netw Open. 2023;6(8):e2327739", 2023, "consensus", "open-commercial", "https://pubmed.ncbi.nlm.nih.gov/37552484/")
SNAP = K("snaprcem", "Use of the SNAP regimen for the treatment of paracetamol toxicity in adults and children", "Royal College of Emergency Medicine",
         "RCEM, 2023", 2023, "guideline", "free-copyright",
         "https://rcem.ac.uk/wp-content/uploads/2023/05/Use-of-the-SNAP-Regimen-for-the-Treatment-of-Paracetamol-Toxicity-in-adults-and-children.pdf")
EX_SAL = K("extripsal", "Extracorporeal treatment for salicylate poisoning: systematic review and recommendations from the EXTRIP workgroup", "Juurlink DN, et al.",
           "Ann Emerg Med. 2015;66(2):165-181", 2015, "guideline", "paid", "https://pubmed.ncbi.nlm.nih.gov/25986310/")
EX_LI = K("extripli", "Extracorporeal treatment for lithium poisoning: systematic review and recommendations from the EXTRIP workgroup", "Decker BS, et al.",
          "Clin J Am Soc Nephrol. 2015;10(5):875-887", 2015, "guideline", "open-nc", "https://pubmed.ncbi.nlm.nih.gov/25583292/")
EX_MET = K("extripmet", "Recommendations for the role of extracorporeal treatments in the management of acute methanol poisoning (EXTRIP)", "Roberts DM, et al.",
           "Crit Care Med. 2015;43(2):461-472", 2015, "guideline", "paid", "https://pubmed.ncbi.nlm.nih.gov/25493973/")
EX_EG = K("extripeg", "Extracorporeal treatment for ethylene glycol poisoning: systematic review and recommendations from the EXTRIP workgroup", "Ghannoum M, et al.",
          "Crit Care. 2023;27(1):56", 2023, "guideline", "open-commercial", "https://pubmed.ncbi.nlm.nih.gov/36765419/")
CCB = K("ccb17", "Experts consensus recommendations for the management of calcium channel blocker poisoning in adults", "St-Onge M, et al.",
        "Crit Care Med. 2017;45(3):e306-e315", 2017, "consensus", "open-nc", "https://pubmed.ncbi.nlm.nih.gov/27749343/")
LIPID = K("ile16", "Evidence-based recommendations on the use of intravenous lipid emulsion therapy in poisoning", "Gosselin S, et al.",
          "Clin Toxicol. 2016;54(10):899-923", 2016, "guideline", "paid", "https://doi.org/10.1080/15563650.2016.1214275")
LAST = ARA("asralast", "The third American Society of Regional Anesthesia and Pain Medicine practice advisory on local anesthetic systemic toxicity: executive summary 2017/2020",
           "Neal JM, et al.", "Reg Anesth Pain Med", 2018, "guideline", "paid", "Neal local anesthetic systemic toxicity practice advisory")
OP = K("opeddleston", "Management of acute organophosphorus pesticide poisoning", "Eddleston M, et al.",
       "Lancet. 2008;371(9612):597-607", 2008, "review", "open-commercial", "https://pubmed.ncbi.nlm.nih.gov/17706760/")
ACEP_CO = K("acepco", "Clinical policy: critical issues in the evaluation and management of adult patients presenting to the emergency department with acute carbon monoxide poisoning",
            "ACEP Clinical Policies Subcommittee", "Ann Emerg Med. 2017;69(1):98-107", 2017, "guideline", "free-copyright",
            "https://acep.org/patient-care/clinical-policies/carbon-monoxide-poisoning")
HUNTER = K("hunter", "The Hunter Serotonin Toxicity Criteria: simple and accurate diagnostic decision rules for serotonin toxicity", "Dunkley EJ, et al.",
           "QJM. 2003;96(9):635-642", 2003, "cohort", "paid", "https://pubmed.ncbi.nlm.nih.gov/12925718/")
DELIBAL = K("delibal", "Grayanotoxin poisoning: 'mad honey disease' and beyond", "Jansen SA, et al.",
            "Cardiovasc Toxicol. 2012;12(3):208-215", 2012, "review", "open-commercial", "https://pubmed.ncbi.nlm.nih.gov/22528814/")
ASAM = K("asamaw", "The ASAM clinical practice guideline on alcohol withdrawal management", "American Society of Addiction Medicine",
         "J Addict Med. 2020;14(3S Suppl 1):1-72", 2020, "guideline", "free-copyright", "https://pubmed.ncbi.nlm.nih.gov/32511109/")
DIGIFAB = K("digifab", "Digoxin-specific antibody fragments in the treatment of digoxin toxicity", "Chan BS, Buckley NA.",
            "Clin Toxicol. 2014;52(8):824-836", 2014, "review", "paid", "https://pubmed.ncbi.nlm.nih.gov/25089630/")
KOMUR = ARA("komur05", "Position paper: single-dose activated charcoal (AACT/EAPCCT)", "Chyka PA, et al.",
            "Clin Toxicol. 2005;43(2):61-87", 2005, "consensus", "paid", "Chyka position paper single-dose activated charcoal 2005")
WHO_SNAKE = K("whosnake", "Guidelines for the management of snakebites, 2nd edition", "World Health Organization, Regional Office for South-East Asia",
              "WHO, 2016", 2016, "guideline", "free-copyright", "https://www.who.int/publications/i/item/9789290225300")
COKAIN = ARA("ahacocaine", "Management of cocaine-associated chest pain and myocardial infarction: AHA scientific statement", "McCord J, et al.",
             "Circulation. 2008;117(14):1897-1907", 2008, "statement", "free-copyright", "McCord cocaine-associated chest pain scientific statement 2008")

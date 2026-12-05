from yazim import K
from kaynakca_toks import ARA

ERC_PLS = K("erc25pls", "European Resuscitation Council Guidelines 2025: Paediatric Life Support", "European Resuscitation Council", "Resuscitation 2025", 2025,
            "guideline", "free-copyright", "https://cprguidelines.eu/")
AAP_ATES = ARA("aapfebinf21", "Evaluation and management of well-appearing febrile infants 8 to 60 days old (AAP clinical practice guideline)", "Pantell RH, et al.",
               "Pediatrics. 2021;148(2):e2021052228", 2021, "guideline", "free-copyright", "Pantell well-appearing febrile infants 8 to 60 days AAP 2021")
PECARN_ATES = ARA("pecarnfi", "A clinical prediction rule to identify febrile infants 60 days and younger at low risk for serious bacterial infections (PECARN)", "Kuppermann N, et al.",
                  "JAMA Pediatr. 2019;173(4):342-351", 2019, "cohort", "paid", "Kuppermann PECARN febrile infants 60 days low risk JAMA Pediatr 2019")
NICE_ATES = K("niceng143", "Fever in under 5s: assessment and initial management (NG143)", "NICE", "2019, güncelleme 2021", 2021, "guideline", "free-copyright",
              "https://www.nice.org.uk/guidance/ng143")
AAP_BRONS = ARA("aapbronch14", "Clinical practice guideline: the diagnosis, management, and prevention of bronchiolitis", "Ralston SL, et al.", "Pediatrics. 2014;134(5):e1474-e1502", 2014,
                "guideline", "free-copyright", "Ralston bronchiolitis clinical practice guideline Pediatrics 2014")
NICE_BRONS = K("niceng9", "Bronchiolitis in children: diagnosis and management (NG9)", "NICE", "2015, güncelleme 2021", 2021, "guideline", "free-copyright",
               "https://www.nice.org.uk/guidance/ng9")
KRUP_COCH = ARA("krupcoch", "Glucocorticoids for croup in children", "Gates A, et al.", "Cochrane Database Syst Rev. 2018;8:CD001955", 2018,
                "meta-analysis", "paid", "Gates glucocorticoids for croup in children Cochrane 2018")
WESTLEY = ARA("westley", "Nebulized racemic epinephrine by IPPB for the treatment of croup (Westley skoru)", "Westley CR, Cotton EK, Brooks JG.", "Am J Dis Child. 1978;132(5):484-487", 1978,
              "study", "paid", "Westley Cotton Brooks nebulized racemic epinephrine croup 1978")
GINA = K("gina25", "Global Strategy for Asthma Management and Prevention (2025 update)", "Global Initiative for Asthma", "ginasthma.org", 2025, "guideline", "free-copyright",
         "https://ginasthma.org/reports/")
PRAM = ARA("pram", "The Pediatric Respiratory Assessment Measure: a valid clinical score for assessing acute asthma severity from toddlers to teenagers", "Ducharme FM, et al.",
           "J Pediatr. 2008;152(4):476-480", 2008, "study", "paid", "Ducharme Pediatric Respiratory Assessment Measure PRAM 2008")
IDSA_PNO = ARA("pidspneu11", "The management of community-acquired pneumonia in infants and children older than 3 months of age: PIDS and IDSA guidelines", "Bradley JS, et al.",
               "Clin Infect Dis. 2011;53(7):e25-e76", 2011, "guideline", "paid", "Bradley management community-acquired pneumonia infants children PIDS IDSA 2011")
SAFER = ARA("safer", "Effectiveness of 5 vs 10 days of antibiotics for community-acquired pneumonia in children (SAFER) / CAP-IT", "Pernica JM, et al. / Bielicki JA, et al.",
            "JAMA Pediatr. 2021 / JAMA. 2021", 2021, "study", "paid", "SAFER CAP-IT short course amoxicillin children pneumonia 2021")
ESPGHAN = ARA("espghan14", "ESPGHAN/ESPID evidence-based guidelines for the management of acute gastroenteritis in children in Europe: update 2014", "Guarino A, et al.",
              "J Pediatr Gastroenterol Nutr. 2014;59(1):132-152", 2014, "guideline", "paid", "Guarino ESPGHAN ESPID acute gastroenteritis children Europe 2014")
CDS = ARA("cds", "Validation of the Clinical Dehydration Scale for children with acute gastroenteritis", "Friedman JN, et al. / Goldman RD, et al.", "J Pediatr. 2004 / Pediatrics. 2008", 2008,
          "study", "paid", "Goldman validation clinical dehydration scale children gastroenteritis")
AAP_FK = ARA("aapfs11", "Febrile seizures: guideline for the neurodiagnostic evaluation of the child with a simple febrile seizure", "American Academy of Pediatrics", "Pediatrics. 2011;127(2):389-394", 2011,
             "guideline", "free-copyright", "neurodiagnostic evaluation child simple febrile seizure Pediatrics 2011")
INVAJ = ARA("invaj", "Intussusception: an update / pediatric intussusception review", "Applegate KE, et al. / Marsicovetere P, et al.", "Pediatr Radiol 2009 / J Pediatr Health Care 2017", 2017,
            "review", "paid", "pediatric intussusception diagnosis management review")
PILOR = ARA("pilor", "Infantile hypertrophic pyloric stenosis: review", "Jobson M, Hall NJ.", "Arch Dis Child Educ Pract Ed. 2016 / Pediatrics in Review", 2016,
            "review", "paid", "infantile hypertrophic pyloric stenosis review")
ISPAD = ARA("ispad22", "ISPAD Clinical Practice Consensus Guidelines 2022: Diabetic ketoacidosis and hyperglycemic hyperosmolar state", "Glaser N, et al.",
            "Pediatr Diabetes. 2022;23(7):835-856", 2022, "guideline", "paid", "Glaser ISPAD 2022 diabetic ketoacidosis hyperglycemic hyperosmolar state")
FLUID = ARA("pecarnfluid", "Clinical trial of fluid infusion rates for pediatric diabetic ketoacidosis (PECARN FLUID)", "Kuppermann N, et al.", "N Engl J Med. 2018;378(24):2275-2287", 2018,
            "study", "paid", "Kuppermann fluid infusion rates pediatric diabetic ketoacidosis NEJM 2018")
TEN4 = ARA("ten4", "Validation of a clinical decision rule to predict abuse in young children based on bruising characteristics (TEN-4-FACESp)", "Pierce MC, et al.",
           "JAMA Netw Open. 2021;4(4):e215832", 2021, "cohort", "open-commercial", "Pierce TEN-4-FACESp bruising clinical decision rule abuse JAMA Netw Open 2021")
NICE_ISTISMAR = K("nicecg89", "Child maltreatment: when to suspect maltreatment in under 18s (CG89)", "NICE", "2009, güncelleme 2017", 2017, "guideline", "free-copyright",
                  "https://www.nice.org.uk/guidance/cg89")
AHA_KAWA = ARA("ahakawa17", "Diagnosis, treatment, and long-term management of Kawasaki disease: AHA scientific statement", "McCrindle BW, et al.", "Circulation. 2017;135(17):e927-e999", 2017,
               "guideline", "free-copyright", "McCrindle diagnosis treatment long-term management Kawasaki disease 2017")
ACR_MISC = ARA("acrmisc", "ACR clinical guidance for MIS-C associated with SARS-CoV-2 (version 3)", "Henderson LA, et al.", "Arthritis Rheumatol. 2022;74(4):e1-e20", 2022,
               "guideline", "paid", "Henderson American College of Rheumatology clinical guidance MIS-C version 3")
AAP_SED = ARA("aapsed19", "Guidelines for monitoring and management of pediatric patients before, during, and after sedation: update 2019", "Coté CJ, Wilson S; AAP, AAPD",
              "Pediatrics. 2019;143(6):e20191000", 2019, "guideline", "free-copyright", "Cote Wilson guidelines monitoring management pediatric sedation 2019")
ACEP_SED = ARA("acepsed14", "Clinical policy: procedural sedation and analgesia in the emergency department", "Godwin SA, et al. (ACEP)", "Ann Emerg Med. 2014;63(2):247-258", 2014,
               "guideline", "paid", "Godwin ACEP clinical policy procedural sedation analgesia emergency department 2014")
NASPGHAN_YC = ARA("naspghanfb", "Management of ingested foreign bodies in children: NASPGHAN Endoscopy Committee clinical report", "Kramer RE, et al.",
                  "J Pediatr Gastroenterol Nutr. 2015;60(4):562-574", 2015, "guideline", "paid", "Kramer management ingested foreign bodies children NASPGHAN 2015")
NCPC_PIL = K("ncpcbattery", "Button Battery Ingestion Triage and Treatment Guideline", "National Capital Poison Center (Poison Control)", "poison.org", 2024,
             "guideline", "free-copyright", "https://www.poison.org/battery/guideline")
AAP_BILI = ARA("aapbili22", "Clinical practice guideline revision: management of hyperbilirubinemia in the newborn infant 35 or more weeks of gestation", "Kemper AR, et al.",
               "Pediatrics. 2022;150(3):e2022058859", 2022, "guideline", "free-copyright", "Kemper hyperbilirubinemia newborn 35 weeks guideline 2022")
MISFITS = ARA("misfits", "The critically ill infant: THE MISFITS mnemonic (derleme)", "Brousseau T, Sharieff GQ.", "Pediatr Emerg Care. 2006 / Emerg Med Clin North Am", 2006,
              "review", "paid", "Brousseau Sharieff newborn emergencies first 30 days")
APLS = K("apls", "Advanced Paediatric Life Support (APLS) ağırlık tahmini formülleri", "Advanced Life Support Group", "7. baskı, 2023", 2023, "textbook", "paid",
         "https://www.alsg.org/")

from yazim import K
from kaynakca_toks import ARA

ACEP_OPI = ARA("acepopi20", "Clinical policy: critical issues related to opioids in adult patients presenting to the emergency department", "Hatten BW, et al. (ACEP)",
               "Ann Emerg Med. 2020;76(3):e13-e39", 2020, "guideline", "paid", "Hatten ACEP clinical policy opioids adult emergency department 2020")
CHANG = ARA("chang17", "Effect of a single dose of oral opioid and nonopioid analgesics on acute extremity pain in the emergency department: RCT", "Chang AK, et al.",
            "JAMA. 2017;318(17):1661-1667", 2017, "study", "paid", "Chang single dose oral opioid nonopioid analgesics acute extremity pain JAMA 2017")
KETAMIN_AN = ARA("ketan", "Consensus guidelines on the use of intravenous ketamine infusions for acute pain management (ASRA, AAPM, ASA)", "Schwenk ES, et al.",
                 "Reg Anesth Pain Med. 2018;43(5):456-466", 2018, "guideline", "paid", "Schwenk consensus guidelines intravenous ketamine infusions acute pain management")
KETAMIN_SED = ARA("ketsed", "Clinical practice guideline for emergency department ketamine dissociative sedation: 2011 update", "Green SM, et al.", "Ann Emerg Med. 2011;57(5):449-461", 2011,
                  "guideline", "paid", "Green clinical practice guideline emergency department ketamine dissociative sedation 2011 update")
ICAPS = ARA("icaps20", "Unscheduled procedural sedation: a multidisciplinary consensus practice guideline (fasting)", "Green SM, et al.", "Ann Emerg Med. 2019;73(5):e51-e65", 2019,
            "guideline", "paid", "Green unscheduled procedural sedation multidisciplinary consensus practice guideline 2019")
SERRATUS = ARA("serratus", "Serratus anterior plane block for rib fractures: systematic review", "Partyka C, et al. / Lin J, et al.", "Emerg Med Australas 2021 / derleme", 2021,
               "meta-analysis", "paid", "serratus anterior plane block rib fractures emergency department systematic review")
LAST = ARA("last20", "The Third American Society of Regional Anesthesia and Pain Medicine Practice Advisory on Local Anesthetic Systemic Toxicity", "Neal JM, et al.",
           "Reg Anesth Pain Med. 2018;43(2):113-123", 2018, "guideline", "paid", "Neal third ASRA practice advisory local anesthetic systemic toxicity")
USG_CVC = ARA("usgcvc", "Ultrasound guidance versus anatomical landmarks for internal jugular vein catheterization", "Brass P, et al.", "Cochrane Database Syst Rev. 2015;1:CD006962", 2015,
              "meta-analysis", "paid", "Brass ultrasound guidance versus anatomical landmarks internal jugular vein catheterization Cochrane")
SITES3 = ARA("3sites", "Intravascular complications of central venous catheterization by insertion site (3SITES)", "Parienti JJ, et al.", "N Engl J Med. 2015;373(13):1220-1229", 2015,
             "study", "paid", "Parienti intravascular complications central venous catheterization insertion site NEJM 2015")
ARTER = ARA("arter", "Arterial catheterization: review / radial artery cannulation", "Scheer B, Perel A, Pfeiffer UJ.", "Crit Care. 2002;6(3):199-204", 2002,
            "review", "open-commercial", "Scheer Perel Pfeiffer arterial catheters complications Crit Care 2002")
IO = ARA("io", "Intraosseous vascular access in adults: review / ERC", "Petitpas F, et al.", "Crit Care. 2016;20:102", 2016,
         "review", "open-commercial", "Petitpas use of intra-osseous access in adults systematic review Crit Care 2016")
BTS_PL = ARA("btspl23", "British Thoracic Society Guideline for pleural disease", "Roberts ME, et al.", "Thorax. 2023;78(Suppl 3):s1-s42", 2023,
             "guideline", "paid", "Roberts British Thoracic Society guideline pleural disease 2023")
ESC_PER = ARA("escperi", "ESC Guidelines for the management of myocarditis and pericarditis", "European Society of Cardiology", "Eur Heart J. 2025", 2025,
              "guideline", "free-copyright", "2025 ESC guidelines management myocarditis pericarditis")
LP_IGNE = ARA("lpigne", "Atraumatic versus conventional lumbar puncture needles: systematic review and meta-analysis", "Nath S, et al.", "Lancet. 2018;391(10126):1197-1204", 2018,
              "meta-analysis", "paid", "Nath atraumatic versus conventional lumbar puncture needles Lancet 2018")
HASBUN = ARA("hasbun", "Computed tomography of the head before lumbar puncture in adults with suspected meningitis", "Hasbun R, et al.", "N Engl J Med. 2001;345(24):1727-1733", 2001,
             "cohort", "paid", "Hasbun computed tomography head before lumbar puncture meningitis NEJM 2001")
AASLD_ASIT = ARA("aaslda21", "Diagnosis, evaluation, and management of ascites, spontaneous bacterial peritonitis and hepatorenal syndrome: 2021 AASLD practice guidance", "Biggins SW, et al.",
                 "Hepatology. 2021;74(2):1014-1048", 2021, "guideline", "paid", "Biggins 2021 AASLD practice guidance ascites spontaneous bacterial peritonitis hepatorenal")
LIGHT = ARA("light", "Pleural effusions: the diagnostic separation of transudates and exudates", "Light RW, et al.", "Ann Intern Med. 1972;77(4):507-513", 1972,
            "study", "paid", "Light pleural effusions diagnostic separation transudates exudates 1972")
AHA_ACLS = K("aha25als2", "Part 9: Adult Advanced Life Support (kardiyoversiyon ve pacing). 2025 AHA Guidelines", "American Heart Association", "Circulation 2025", 2025,
             "guideline", "free-copyright", "https://cpr.heart.org/en/resuscitation-science/cpr-and-ecc-guidelines")
ESC_AF = ARA("escaf24", "2024 ESC Guidelines for the management of atrial fibrillation", "Van Gelder IC, et al.", "Eur Heart J. 2024;45(36):3314-3414", 2024,
             "guideline", "free-copyright", "Van Gelder 2024 ESC guidelines management atrial fibrillation")
ARTRO = ARA("artro", "Arthrocentesis and synovial fluid analysis (review)", "Courtney P, Doherty M. / Horowitz DL, et al.", "Best Pract Res Clin Rheumatol 2013 / Am Fam Physician 2011", 2011,
            "review", "free-copyright", "Horowitz evaluation acute monoarthritis synovial fluid Am Fam Physician 2011")

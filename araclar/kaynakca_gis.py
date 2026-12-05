from yazim import K
from kaynakca_toks import ARA

ACG_UGIB = ARA("acgugib21", "ACG clinical guideline: upper gastrointestinal and ulcer bleeding", "Laine L, et al.", "Am J Gastroenterol. 2021;116(5):899-917", 2021,
               "guideline", "paid", "Laine ACG clinical guideline upper gastrointestinal and ulcer bleeding 2021")
ESGE_UGIB = ARA("esgeugib21", "Endoscopic diagnosis and management of nonvariceal upper gastrointestinal hemorrhage (NVUGIH): ESGE Guideline - Update 2021", "Gralnek IM, et al.",
                "Endoscopy. 2021;53(3):300-332", 2021, "guideline", "open-nc", "Gralnek ESGE guideline nonvariceal upper gastrointestinal hemorrhage update 2021")
GBS_SKOR = ARA("gbsskor", "A risk score to predict need for treatment for upper-gastrointestinal haemorrhage (Glasgow-Blatchford)", "Blatchford O, et al.",
               "Lancet. 2000;356(9238):1318-1321", 2000, "cohort", "paid", "Blatchford risk score predict need for treatment upper gastrointestinal haemorrhage 2000")
ACG_LGIB = ARA("acglgib23", "ACG clinical guideline: management of acute lower gastrointestinal bleeding", "Sengupta N, et al.", "Am J Gastroenterol. 2023;118(2):208-231", 2023,
               "guideline", "paid", "Sengupta ACG clinical guideline acute lower gastrointestinal bleeding 2023")
OAKLAND = ARA("oakland", "Derivation and validation of a novel risk score for safe discharge after acute lower gastrointestinal bleeding (Oakland score)", "Oakland K, et al.",
              "Lancet Gastroenterol Hepatol. 2017;2(9):635-643", 2017, "cohort", "paid", "Oakland risk score safe discharge acute lower gastrointestinal bleeding 2017")
ATLANTA = ARA("atlanta12", "Classification of acute pancreatitis 2012: revision of the Atlanta classification and definitions by international consensus", "Banks PA, et al.",
              "Gut. 2013;62(1):102-111", 2013, "guideline", "open-nc", "Banks classification acute pancreatitis 2012 revision Atlanta classification")
ACG_AP = ARA("acgap24", "American College of Gastroenterology guidelines: management of acute pancreatitis", "Tenner S, et al.", "Am J Gastroenterol. 2024;119(3):419-437", 2024,
             "guideline", "paid", "Tenner American College of Gastroenterology guidelines management acute pancreatitis 2024")
WATERFALL = ARA("waterfall", "Aggressive or moderate fluid resuscitation in acute pancreatitis (WATERFALL)", "de-Madaria E, et al.", "N Engl J Med. 2022;387(11):989-1000", 2022,
                "rct", "paid", "de-Madaria aggressive moderate fluid resuscitation acute pancreatitis WATERFALL")
TG18 = ARA("tg18", "Tokyo Guidelines 2018: diagnostic criteria and severity grading of acute cholecystitis and acute cholangitis", "Yokoe M, Kiriyama S, et al.",
           "J Hepatobiliary Pancreat Sci. 2018;25(1):41-54", 2018, "guideline", "open-nc", "Tokyo Guidelines 2018 diagnostic criteria severity grading acute cholecystitis cholangitis")
WSES_APP = ARA("wsesapp20", "Diagnosis and treatment of acute appendicitis: 2020 update of the WSES Jerusalem guidelines", "Di Saverio S, et al.", "World J Emerg Surg. 2020;15:27", 2020,
               "guideline", "open-commercial", "Di Saverio diagnosis treatment acute appendicitis 2020 update WSES Jerusalem guidelines")
CODA = ARA("coda", "A randomized trial comparing antibiotics with appendectomy for appendicitis (CODA)", "CODA Collaborative", "N Engl J Med. 2020;383(20):1907-1919", 2020,
           "rct", "paid", "CODA randomized trial comparing antibiotics appendectomy appendicitis 2020")
WSES_SBO = ARA("wsessbo17", "Bologna guidelines for diagnosis and management of adhesive small bowel obstruction (ASBO): 2017 update", "ten Broek RPG, et al.", "World J Emerg Surg. 2018;13:24", 2018,
               "guideline", "open-commercial", "ten Broek Bologna guidelines adhesive small bowel obstruction 2017 update")
WSES_VOL = ARA("volvulus", "Colonic volvulus: ASCRS clinical practice guidelines for the management of colonic volvulus and acute colonic pseudo-obstruction", "Alavi K, et al.",
               "Dis Colon Rectum. 2021;64(9):1046-1057", 2021, "guideline", "paid", "ASCRS clinical practice guidelines colonic volvulus acute colonic pseudo-obstruction 2021")
WSES_AMI = ARA("wsesami22", "Acute mesenteric ischemia: updated guidelines of the World Society of Emergency Surgery", "Bala M, et al.", "World J Emerg Surg. 2022;17:54", 2022,
               "guideline", "open-commercial", "Bala acute mesenteric ischemia updated guidelines World Society of Emergency Surgery 2022")
WSES_DIV = ARA("wsesdiv20", "2020 update of the WSES guidelines for the management of acute colonic diverticulitis in the emergency setting", "Sartelli M, et al.", "World J Emerg Surg. 2020;15:32", 2020,
               "guideline", "open-commercial", "Sartelli 2020 update WSES guidelines acute colonic diverticulitis emergency setting")
AGA_DIV = ARA("agadiv21", "AGA clinical practice update on medical management of colonic diverticulitis", "Peery AF, et al.", "Gastroenterology. 2021;160(3):906-911", 2021,
              "guideline", "paid", "Peery AGA clinical practice update medical management colonic diverticulitis 2021")
WSES_PUD = ARA("wsespud20", "Perforated and bleeding peptic ulcer: WSES guidelines", "Tarasconi A, et al.", "World J Emerg Surg. 2020;15:3", 2020,
               "guideline", "open-commercial", "Tarasconi perforated bleeding peptic ulcer WSES guidelines 2020")
WSES_HER = ARA("wseshernia17", "2017 update of the WSES guidelines for emergency repair of complicated abdominal wall hernias", "Birindelli A, et al.", "World J Emerg Surg. 2017;12:37", 2017,
               "guideline", "open-commercial", "Birindelli 2017 update WSES guidelines emergency repair complicated abdominal wall hernias")
EASL_ALF = ARA("easlalf17", "EASL Clinical Practical Guidelines on the management of acute (fulminant) liver failure", "European Association for the Study of the Liver",
               "J Hepatol. 2017;66(5):1047-1081", 2017, "guideline", "open-nc", "EASL clinical practical guidelines management acute fulminant liver failure 2017")
EASL_DC = ARA("easldc18", "EASL Clinical Practice Guidelines for the management of patients with decompensated cirrhosis", "European Association for the Study of the Liver",
              "J Hepatol. 2018;69(2):406-460", 2018, "guideline", "open-nc", "EASL clinical practice guidelines decompensated cirrhosis 2018")
AASLD_HE = ARA("aasldhe14", "Hepatic encephalopathy in chronic liver disease: 2014 practice guideline by AASLD and EASL", "Vilstrup H, et al.", "Hepatology. 2014;60(2):715-735", 2014,
               "guideline", "paid", "Vilstrup hepatic encephalopathy chronic liver disease 2014 practice guideline AASLD EASL")
BAVENO = ARA("baveno7", "Baveno VII: renewing consensus in portal hypertension", "de Franchis R, et al.", "J Hepatol. 2022;76(4):959-974", 2022,
             "guideline", "open-nc", "de Franchis Baveno VII renewing consensus portal hypertension")
ESPGHAN = ARA("espghan14", "European Society for Pediatric Gastroenterology, Hepatology, and Nutrition/European Society for Pediatric Infectious Diseases evidence-based guidelines for the management of acute gastroenteritis in children in Europe: update 2014",
              "Guarino A, et al.", "J Pediatr Gastroenterol Nutr. 2014;59(1):132-152", 2014, "guideline", "paid", "Guarino ESPGHAN ESPID guidelines acute gastroenteritis children Europe update 2014")
IDSA_DIA = ARA("idsadia17", "2017 IDSA clinical practice guidelines for the diagnosis and management of infectious diarrhea", "Shane AL, et al.", "Clin Infect Dis. 2017;65(12):e45-e80", 2017,
               "guideline", "free-copyright", "Shane 2017 IDSA clinical practice guidelines infectious diarrhea")
ESGE_FB = ARA("esgefb16", "Removal of foreign bodies in the upper gastrointestinal tract in adults: ESGE clinical guideline", "Birk M, et al.", "Endoscopy. 2016;48(5):489-496", 2016,
              "guideline", "open-nc", "Birk removal foreign bodies upper gastrointestinal tract adults ESGE clinical guideline")
NCPC_BB = K("ncpcbb", "Button Battery Ingestion Triage and Treatment Guideline", "National Capital Poison Center (Poison Control)", "poison.org", 2024, "guideline", "free-copyright",
            "https://www.poison.org/battery/guideline")
ASCRS_HEM = ARA("ascrshem18", "The American Society of Colon and Rectal Surgeons clinical practice guidelines for the management of hemorrhoids", "Davis BR, et al.",
                "Dis Colon Rectum. 2018;61(3):284-292", 2018, "guideline", "paid", "Davis ASCRS clinical practice guidelines management hemorrhoids 2018")
ASCRS_ABS = ARA("ascrsabs22", "The American Society of Colon and Rectal Surgeons clinical practice guidelines for the management of anorectal abscess, fistula-in-ano, and rectovaginal fistula",
                "Gaertner WB, et al.", "Dis Colon Rectum. 2022;65(8):964-985", 2022, "guideline", "paid", "Gaertner ASCRS clinical practice guidelines anorectal abscess fistula-in-ano 2022")
ALVARADO = ARA("alvarado", "A practical score for the early diagnosis of acute appendicitis", "Alvarado A.", "Ann Emerg Med. 1986;15(5):557-564", 1986,
               "cohort", "paid", "Alvarado practical score early diagnosis acute appendicitis 1986")
ACEP_AP = ARA("afpabd", "Evaluation of acute abdominal pain in adults", "Cartwright SL, Knudson MP.", "Am Fam Physician. 2008;77(7):971-978", 2008,
              "review", "free-copyright", "Cartwright Knudson evaluation of acute abdominal pain in adults American Family Physician")

from yazim import K
from kaynakca_toks import ARA

ACEP_US = ARA("acepus23", "Ultrasound guidelines: emergency, point-of-care, and clinical ultrasound guidelines in medicine (ACEP policy)", "American College of Emergency Physicians",
              "Ann Emerg Med. 2023;82(3):e115-e155", 2023, "guideline", "paid", "ACEP ultrasound guidelines emergency point-of-care clinical ultrasound 2023")
FAST_COCH = ARA("fastcoch", "Point-of-care ultrasonography for diagnosing thoracoabdominal injuries in patients with blunt trauma", "Stengel D, et al.", "Cochrane Database Syst Rev. 2018;12:CD012669", 2018,
                "meta-analysis", "paid", "Stengel point-of-care ultrasonography thoracoabdominal injuries blunt trauma Cochrane 2018")
RUSH = ARA("rush", "The RUSH exam: Rapid Ultrasound in SHock in the evaluation of the critically ill", "Perera P, et al.", "Emerg Med Clin North Am. 2010;28(1):29-56", 2010,
           "review", "paid", "Perera RUSH exam rapid ultrasound in shock 2010")
BLUE = ARA("blue", "Relevance of lung ultrasound in the diagnosis of acute respiratory failure: the BLUE protocol", "Lichtenstein DA, Mezière GA.", "Chest. 2008;134(1):117-125", 2008,
           "study", "paid", "Lichtenstein Meziere relevance lung ultrasound acute respiratory failure BLUE protocol")
LUS_KONS = ARA("luskons", "International evidence-based recommendations for point-of-care lung ultrasound", "Volpicelli G, et al.", "Intensive Care Med. 2012;38(4):577-591", 2012,
               "guideline", "paid", "Volpicelli international evidence-based recommendations point-of-care lung ultrasound")
FOCUS = ARA("focus", "International evidence-based recommendations for focused cardiac ultrasound", "Via G, et al.", "J Am Soc Echocardiogr. 2014;27(7):683.e1-683.e33", 2014,
            "guideline", "paid", "Via international evidence-based recommendations focused cardiac ultrasound 2014")
DVT_MA = ARA("dvtma", "Diagnostic accuracy of emergency physician-performed point-of-care ultrasonography for DVT: meta-analysis", "Lee JH, et al.", "Am J Emerg Med. 2019;37(1):136-144", 2019,
             "meta-analysis", "paid", "point-of-care ultrasound deep vein thrombosis emergency physician meta-analysis 2019")
AAA_MA = ARA("aaama", "Systematic review: emergency department bedside ultrasonography for diagnosing suspected abdominal aortic aneurysm", "Rubano E, et al.", "Acad Emerg Med. 2013;20(2):128-138", 2013,
             "meta-analysis", "paid", "Rubano systematic review emergency department bedside ultrasonography abdominal aortic aneurysm")
GOZ_US = ARA("gozus", "Point-of-care ocular ultrasound for retinal detachment, vitreous hemorrhage and detachment: systematic review", "Lahham S, et al. / Propst SL, et al.", "West J Emerg Med 2019 / Acad Emerg Med 2020", 2020,
             "meta-analysis", "open-commercial", "ocular point-of-care ultrasound retinal detachment systematic review emergency")
PIV_US = ARA("pivus", "Ultrasound-guided versus traditional peripheral intravenous access: systematic review and meta-analysis", "van Loon FHJ, et al. / Egan G, et al.", "Br J Anaesth 2018 / Emerg Med J 2013", 2018,
             "meta-analysis", "paid", "ultrasound guided peripheral intravenous access difficult meta-analysis")
OMI = ARA("omi", "Occlusion myocardial infarction (OMI) paradigm / ECG manifesto", "Aslanger EK, Meyers HP, Smith SW.", "Turk Kardiyol Dern Ars 2021 / derleme", 2021,
          "review", "open-commercial", "Aslanger Meyers Smith STEMI OMI paradigm")
SGARBOSSA = ARA("smithsgar", "Diagnosis of occlusion myocardial infarction in patients with LBBB and paced rhythms: validation of the Smith-modified Sgarbossa criteria", "Meyers HP, et al.",
                "Ann Emerg Med. 2015;66(5):490-500", 2015, "study", "paid", "Meyers validation Smith-modified Sgarbossa criteria left bundle branch block")
RADYO = ARA("radyo", "Systematic approach to chest radiograph and head CT interpretation for emergency physicians (derlemeler)", "Perron AD, et al. / Mattu A.", "Am J Emerg Med / Emerg Med Clin North Am", 2017,
            "review", "paid", "emergency physician interpretation head CT chest radiograph systematic approach")
ACR_NKF = ARA("acrnkf20", "Use of intravenous iodinated contrast media in patients with kidney disease: consensus statements from the ACR and NKF", "Davenport MS, et al.", "Radiology. 2020;294(3):660-668", 2020,
              "guideline", "open-commercial", "Davenport intravenous iodinated contrast media kidney disease consensus ACR NKF 2020")
CKDEPI = ARA("ckdepi21", "New creatinine- and cystatin C-based equations to estimate GFR without race (CKD-EPI 2021)", "Inker LA, et al.", "N Engl J Med. 2021;385(19):1737-1749", 2021,
             "study", "paid", "Inker new creatinine cystatin C equations estimate GFR without race 2021")

LUS_VERI = K("lusveri", "Accelerating detection of lung pathologies with explainable ultrasound image analysis (açık COVID-19 akciğer USG veri seti; Northumbria görüntüleri CC BY-NC 4.0)",
             "Born J, et al.", "Appl Sci. 2021;11(2):672", 2021, "dataset", "open-nc", "https://github.com/jannisborn/covid19_ultrasound/tree/master/data")

# ---------------------------------------------------------------- ek POCUS uygulamaları (Aralık 2026)
SAFRA_US = ARA("safraus", "Diagnostic accuracy of emergency physician-performed bedside ultrasound for cholelithiasis: systematic review and meta-analysis", "Ross M, et al.", "Acad Emerg Med. 2011;18(3):227-235", 2011,
               "meta-analysis", "paid", "Ross emergency physician bedside ultrasound cholelithiasis meta-analysis 2011")
TOKYO18 = ARA("tokyo18", "Tokyo Guidelines 2018: diagnostic criteria and severity grading of acute cholecystitis", "Yokoe M, et al.", "J Hepatobiliary Pancreat Sci. 2018;25(1):41-54", 2018,
              "guideline", "paid", "Tokyo Guidelines 2018 diagnostic criteria severity grading acute cholecystitis Yokoe")
BOBREK_MA = ARA("bobrekma", "Diagnostic accuracy of point-of-care ultrasound for hydronephrosis in nephrolithiasis: systematic review and meta-analysis", "Wong C, et al.", "Acad Emerg Med. 2018;25(6):684-698", 2018,
                "meta-analysis", "paid", "Wong point-of-care ultrasound hydronephrosis nephrolithiasis meta-analysis 2018")
STONE_NEJM = ARA("stonenejm", "Ultrasonography versus computed tomography for suspected nephrolithiasis", "Smith-Bindman R, et al.", "N Engl J Med. 2014;371(12):1100-1110", 2014,
                 "study", "paid", "Smith-Bindman ultrasonography versus computed tomography suspected nephrolithiasis")
EKTOPIK_US = ARA("ektopikus", "Emergency physician ultrasonography for evaluating patients at risk for ectopic pregnancy: a meta-analysis", "Stein JC, et al.", "Ann Emerg Med. 2010;56(6):674-683", 2010,
                 "meta-analysis", "paid", "Stein emergency physician ultrasonography ectopic pregnancy meta-analysis 2010")
ACOG_EKT = ARA("acog193", "ACOG Practice Bulletin No. 193: Tubal ectopic pregnancy", "American College of Obstetricians and Gynecologists", "Obstet Gynecol. 2018;131(3):e91-e103", 2018,
               "guideline", "free-copyright", "ACOG practice bulletin 193 tubal ectopic pregnancy")
APSE_MA = ARA("apsema", "Ultrasound for the diagnosis of skin and soft tissue abscess: systematic review and meta-analysis", "Subramaniam S, et al.", "Acad Emerg Med. 2016;23(11):1298-1306", 2016,
              "meta-analysis", "paid", "Subramaniam point-of-care ultrasound skin soft tissue abscess meta-analysis 2016")
KIRIK_US = ARA("kirikus", "Ultrasound assessment of suspected paediatric distal forearm fractures: systematic review and meta-analysis", "Douma-den Hamer D, et al.", "PLoS One. 2016;11(5):e0155659", 2016,
               "meta-analysis", "open-commercial", "Douma-den Hamer ultrasound paediatric distal forearm fractures meta-analysis")

# Kalp yetmezliği kaynakları (31 Aralık 2026 revizyonu).
from yazim import K
from kaynakca_aks import UT

U_ADHF = UT("utdadhf", "Heart failure: Management of acute decompensation and volume overload", "acute decompensated heart failure management volume overload")
U_DX = UT("utddx", "Heart failure: Clinical manifestations and diagnosis in adults", "heart failure clinical manifestations diagnosis adults")
U_HFPEF = UT("utdhfpef", "Heart failure with preserved ejection fraction: Clinical manifestations and diagnosis", "heart failure preserved ejection fraction diagnosis")
U_RHFDX = UT("utdrhfdx", "Right heart failure: Clinical manifestations and diagnosis", "right heart failure clinical manifestations diagnosis")
U_RHFMX = UT("utdrhfmx", "Right heart failure: Causes and management", "right heart failure causes management")
U_HIGH = UT("utdhigh", "Clinical manifestations, diagnosis, and management of high-output heart failure", "high-output heart failure")
U_AF = UT("utdafhf", "Atrial fibrillation and heart failure: Management", "atrial fibrillation heart failure management")
U_INO = UT("utdino", "Inotropic agents in heart failure with reduced ejection fraction", "inotropic agents heart failure")
U_DIAL = UT("utddial", "Management of heart failure in patients on dialysis", "heart failure dialysis management")
U_REFR = UT("utdrefr", "Management of refractory heart failure with reduced ejection fraction", "refractory heart failure management")
U_ADV = UT("utdadv", "Clinical manifestations and diagnosis of advanced heart failure", "advanced heart failure diagnosis")

EHJ_ED = K("ehj26ed", "Acute heart failure in emergency settings: ACVC, HFA ve EUSEM klinik uzlaşısı", "Price S, Peacock WF, et al.", "Eur Heart J. 2026 (doi:10.1093/eurheartj/ehag744)", 2026,
           "consensus", "free-copyright", "https://doi.org/10.1093/eurheartj/ehag744")
ADVOR = K("advor", "Acetazolamide in acute decompensated heart failure with volume overload (ADVOR)", "Mullens W, et al.", "N Engl J Med. 2022;387:1185-1195", 2022, "rct", "paid", "https://pubmed.ncbi.nlm.nih.gov/36027559/")
DOSE = K("dose", "Diuretic strategies in patients with acute decompensated heart failure (DOSE)", "Felker GM, et al.", "N Engl J Med. 2011;364:797-805", 2011, "rct", "paid", "https://pubmed.ncbi.nlm.nih.gov/21366472/")
STRONG = K("stronghf", "STRONG-HF: taburculuk çevresinde hızlı ilaç titrasyonu", "Mebazaa A, et al.", "Lancet. 2022;400:1938-1952", 2022, "rct", "paid", "https://pubmed.ncbi.nlm.nih.gov/36356631/")
NIVC = K("nivcoch", "Non-invasive positive pressure ventilation for cardiogenic pulmonary oedema (Cochrane)", "Berbenetz N, et al.", "Cochrane Database Syst Rev. 2019;4:CD005351", 2019, "meta-analysis", "free-copyright",
         "https://doi.org/10.1002/14651858.CD005351.pub4")
GALACTIC = K("galactic", "Comprehensive vasodilation vs usual care in acute heart failure (GALACTIC)", "Kozhuharov N, et al.", "JAMA. 2019;322(23):2292-2302", 2019, "rct", "free-copyright", "https://doi.org/10.1001/jama.2019.18598")
MIMO = K("mimo", "Midazolam versus morphine in acute cardiogenic pulmonary oedema (MIMO)", "Domínguez-Rodríguez A, et al.", "Eur J Heart Fail. 2022;24(10):1953-1962", 2022, "rct", "paid", "https://doi.org/10.1002/ejhf.2602")
COACH = K("coach", "Trial of an Intervention to Improve Acute Heart Failure Outcomes (COACH)", "Lee DS, et al.", "N Engl J Med. 2023;388(1):22-32", 2023, "rct", "paid", "https://doi.org/10.1056/NEJMoa2211680")
HR6 = K("heartrisk6", "The HEARTRISK6 Scale", "Stiell IG, et al.", "JACC Adv. 2024;3(7):100988", 2024, "study", "open-nc", "https://doi.org/10.1016/j.jacadv.2024.100988")
MAW = K("maw19", "Akut KY'de akciğer ultrasonu ve grafi: meta-analiz", "Maw AM, et al.", "JAMA Netw Open. 2019;2(3):e190703", 2019, "meta-analysis", "open-commercial", "https://doi.org/10.1001/jamanetworkopen.2019.0703")
MATHEW = K("mathew21", "High-dose nitroglycerin bolus for SCAPE: pilot study", "Mathew R, et al.", "J Emerg Med. 2021;61(3):271-277", 2021, "study", "paid", "https://doi.org/10.1016/j.jemermed.2021.05.011")
SIDD = K("siddiqua24", "SCAPE'de yüksek ve düşük doz IV nitrogliserin: randomize çalışma", "Siddiqua N, et al.", "Emerg Med J. 2024;41(2):96-102", 2024, "rct", "paid", "https://doi.org/10.1136/emermed-2023-213285")
SCMETA = K("scapemeta", "SCAPE'de düşük ve yüksek doz nitrogliserin: meta-analiz", "Pramudyo M, et al.", "BMJ Open. 2025;15(6):e099142", 2025, "meta-analysis", "open-nc", "https://doi.org/10.1136/bmjopen-2025-099142")
SCREV = K("scaperev", "Emergency medicine updates: Sympathetic crashing acute pulmonary edema", "Long B, et al.", "Am J Emerg Med. 2025;90:35-40", 2025, "review", "paid", "https://doi.org/10.1016/j.ajem.2024.12.061")
HIDOSE = K("hidose", "HI-DOSE SCAPE: yüksek doz nitrogliserin infüzyonu", "Houseman BS, et al.", "Am J Emerg Med. 2023;63:74-78", 2023, "study", "paid", "https://doi.org/10.1016/j.ajem.2022.10.018")
RV26 = K("rv26", "Physiology-guided management of acute right ventricular failure and pulmonary hypertension", "Eraky AM, et al.", "Med Sci (Basel). 2026;14(6)", 2026, "review", "open-commercial", "https://doi.org/10.3390/medsci14060694")
V_SCAPE = K("vscape", "SCAPE tedavi protokolü: olgu serisi", "Verma A, et al.", "Perm J. 2024;28(2):116-120", 2024, "case", "open-nc", "https://doi.org/10.7812/TPP/23.149")
V_KONTRAST = K("vkontrast", "Kontrast madde sonrası SCAPE (olgu)", "Adams CP, Wade CI", "Clin Pract Cases Emerg Med. 2025;9(3):282-284", 2025, "case", "open-commercial", "https://doi.org/10.5811/cpcem.38444")
V_BERI = K("vberi", "Shoshin beriberi (olgu)", "Murase C, et al.", "J Cardiol Cases. 2023;27(3):128-131", 2023, "case", "free-copyright", "https://doi.org/10.1016/j.jccase.2022.11.007")
V_PICK = K("vpick", "Tek böbrekli hastada Pickering sendromu (olgu)", "Malas A, et al.", "Radiol Case Rep. 2023;18(8):2618-2620", 2023, "case", "open-nc", "https://doi.org/10.1016/j.radcr.2023.04.063")

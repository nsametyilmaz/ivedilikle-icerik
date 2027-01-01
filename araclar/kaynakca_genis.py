# Geniş QRS'li taşikardi kaynakları (2 Ocak 2027 revizyonu).
from yazim import K
from kaynakca_aks import UT

AHA_VA = K("aha17va", "2017 AHA/ACC/HRS Guideline for Management of Patients With Ventricular Arrhythmias and the Prevention of Sudden Cardiac Death", "Al-Khatib SM, et al.", "Circulation. 2018;138:e272-e391", 2017,
           "guideline", "free-copyright", "https://doi.org/10.1161/CIR.0000000000000549")
EHRA_ES = K("ehra24es", "Management of patients with an electrical storm or clustered ventricular arrhythmias: EHRA clinical consensus statement", "EHRA", "Europace. 2024;26:euae049", 2024,
            "statement", "free-copyright", "https://doi.org/10.1093/europace/euae049")
U_WCTM = UT("utdgqy", "Wide QRS complex tachycardias: Approach to management", "wide QRS complex tachycardias approach to management")
U_WCTD = UT("utdgqt", "Wide QRS complex tachycardias: Clinical manifestations, evaluation, and diagnosis", "wide QRS complex tachycardias clinical manifestations diagnosis")
U_SMVT = UT("utdsmvt", "Sustained monomorphic ventricular tachycardia in patients with structural heart disease", "sustained monomorphic ventricular tachycardia structural heart disease")
U_MIVA = UT("utdmiva", "Ventricular arrhythmias during acute myocardial infarction", "ventricular arrhythmias during acute myocardial infarction")
U_NSVT = UT("utdnsvt", "Nonsustained ventricular tachycardia: Clinical manifestations, evaluation, and management", "nonsustained ventricular tachycardia")
U_BBR = UT("utdbbr", "Bundle branch reentrant ventricular tachycardia", "bundle branch reentrant ventricular tachycardia")
U_AMIO = UT("utdamio", "Amiodarone: Clinical uses, administration, and adverse effects", "amiodarone clinical uses administration")

PROCAMIO = K("procamio", "Randomized comparison of intravenous procainamide vs. intravenous amiodarone for tolerated wide QRS tachycardia (PROCAMIO)", "Ortiz M, et al.", "Eur Heart J. 2017;38:1329-1335", 2017, "rct", "free-copyright", "https://doi.org/10.1093/eurheartj/ehw230")
BASEL = K("basel22", "Simplified integrated clinical and electrocardiographic algorithm for wide QRS complex tachycardia: the Basel algorithm", "Moccetti F, et al.", "JACC Clin Electrophysiol. 2022;8:831-839", 2022, "cohort", "paid", "https://doi.org/10.1016/j.jacep.2022.03.017")
AVR = K("vereckei08", "New algorithm using only lead aVR for differential diagnosis of wide QRS complex tachycardia", "Vereckei A, et al.", "Heart Rhythm. 2008;5:89-98", 2008, "cohort", "paid", "https://doi.org/10.1016/j.hrthm.2007.09.020")
CHOW = K("aiwct24", "Yapay zekâ ile geniş QRS'li taşikardi ayrımı", "Chow, et al.", "Can J Cardiol. 2024", 2024, "cohort", "paid", "https://doi.org/10.1016/j.cjca.2024.03.027")
VANISH2 = K("vanish2", "Catheter ablation or antiarrhythmic drugs for ventricular tachycardia (VANISH2)", "Sapp JL, et al.", "N Engl J Med. 2025;392:737-747", 2025, "rct", "paid", "https://doi.org/10.1056/NEJMoa2409501")
CHATZ = K("propmeto18", "Propranolol versus metoprolol for treatment of electrical storm in patients with ICD", "Chatzidou S, et al.", "J Am Coll Cardiol. 2018;71:1897-1906", 2018, "rct", "free-copyright", "https://doi.org/10.1016/j.jacc.2018.02.056")
STAR = K("star24", "Electrical storm treatment by percutaneous stellate ganglion block: the STAR study", "Savastano S, et al.", "Eur Heart J. 2024;45:823-833", 2024, "cohort", "free-copyright", "https://doi.org/10.1093/eurheartj/ehae021")
V_FASC = K("vfasc26", "Idiopathic left anterior fascicular ventricular tachycardia in the emergency department (olgu)", "West J Emerg Med", "West J Emerg Med. 2026", 2026, "case", "open-commercial", "https://doi.org/10.5811/westjem.65063")
V_BERB = K("vberb26", "Berberine poisoning with polymorphic ventricular tachycardia (olgu)", "Clin Pract Cases Emerg Med", "Clin Pract Cases Emerg Med. 2026", 2026, "case", "open-commercial", "https://doi.org/10.5811/cpcem.56949")
V_FLEK = K("vflekwct26", "Device interrogation unmasking flecainide-induced wide complex tachycardia (olgu)", "JACC Case Reports", "JACC Case Rep. 2026", 2026, "case", "open-nc", "https://doi.org/10.1016/j.jaccas.2026.108865")
V_STORM = K("vstorm26", "Refractory ventricular tachycardia storm with 42 ICD shocks in 24 h (olgu)", "Medicine International", "Med Int. 2026", 2026, "case", "open-nc", "https://doi.org/10.3892/mi.2026.306")

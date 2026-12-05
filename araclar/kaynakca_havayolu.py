from yazim import K
from kaynakca_toks import ARA

ASA22 = ARA("asa22", "2022 American Society of Anesthesiologists practice guidelines for management of the difficult airway", "Apfelbaum JL, et al.",
            "Anesthesiology. 2022;136(1):31-81", 2022, "guideline", "paid", "Apfelbaum 2022 American Society of Anesthesiologists practice guidelines difficult airway")
DAS_ICU = ARA("dasicu18", "Guidelines for the management of tracheal intubation in critically ill adults (DAS/ICS/FICM/RCoA)", "Higgs A, et al.",
              "Br J Anaesth. 2018;120(2):323-352", 2018, "guideline", "open-nc", "Higgs guidelines management tracheal intubation critically ill adults 2018")
DAS_ATI = ARA("dasati20", "Difficult Airway Society guidelines for awake tracheal intubation (ATI) in adults", "Ahmad I, et al.",
              "Anaesthesia. 2020;75(4):509-528", 2020, "guideline", "open-nc", "Ahmad Difficult Airway Society guidelines awake tracheal intubation adults 2020")
DEVICE = ARA("device", "Video versus direct laryngoscopy for tracheal intubation of critically ill adults (DEVICE)", "Prekker ME, et al.",
             "N Engl J Med. 2023;389(5):418-429", 2023, "rct", "paid", "Prekker video versus direct laryngoscopy tracheal intubation critically ill adults DEVICE")
PREOXI = ARA("preoxi", "Noninvasive ventilation for preoxygenation during emergency intubation (PREOXI)", "Gibbs KW, et al.",
             "N Engl J Med. 2024;390(23):2165-2177", 2024, "rct", "paid", "Gibbs noninvasive ventilation preoxygenation emergency intubation PREOXI")
PREVENT = ARA("prevent", "Bag-mask ventilation during tracheal intubation of critically ill adults (PreVent)", "Casey JD, et al.",
              "N Engl J Med. 2019;380(9):811-821", 2019, "rct", "paid", "Casey bag-mask ventilation during tracheal intubation critically ill adults PreVent")
RSITRIAL = ARA("rsitrial", "Ketamine or etomidate for tracheal intubation of critically ill adults (RSI trial)", "Casey JD, et al.",
               "N Engl J Med. 2025", 2025, "rct", "paid", "Casey ketamine or etomidate tracheal intubation critically ill adults NEJM 2025")
MOSIER = ARA("mosier15", "The physiologically difficult airway", "Mosier JM, et al.", "West J Emerg Med. 2015;16(7):1109-1117", 2015,
             "review", "open-commercial", "Mosier physiologically difficult airway West J Emerg Med 2015")
HEAVEN = ARA("heaven", "The HEAVEN criteria predict laryngoscopic difficulty in emergency airway management", "Nausheen F, et al.",
             "West J Emerg Med. 2019", 2019, "cohort", "open-commercial", "HEAVEN criteria laryngoscopic difficulty emergency airway management")
LITFL_AW = K("litflaw", "LITFL Critical Care Compendium: Airway", "Life in the Fast Lane", "litfl.com", 2025, "reference", "open-nc", "https://litfl.com/?s=airway")

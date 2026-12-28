from yazim import K
from kaynakca_toks import ARA

ACC_BLEED = ARA("accbleed20", "2020 ACC expert consensus decision pathway on management of bleeding in patients on oral anticoagulants", "Tomaselli GF, et al.",
                "J Am Coll Cardiol. 2020;76(5):594-622", 2020, "guideline", "free-copyright", "Tomaselli 2020 ACC expert consensus decision pathway bleeding oral anticoagulants")
AABB23 = ARA("aabb23", "Red blood cell transfusion: 2023 AABB international guidelines", "Carson JL, et al.", "JAMA. 2023;330(19):1892-1902", 2023,
             "guideline", "paid", "Carson red blood cell transfusion 2023 AABB international guidelines")
TRANSREAK = ARA("transreak", "Transfusion reactions: prevention, diagnosis, and treatment", "Delaney M, et al.", "Lancet. 2016;388(10061):2825-2836", 2016,
                "review", "paid", "Delaney transfusion reactions prevention diagnosis treatment Lancet 2016")
NHLBI_SCD = ARA("nhlbiscd14", "Management of sickle cell disease: summary of the 2014 evidence-based report by expert panel members", "Yawn BP, et al.",
                "JAMA. 2014;312(10):1033-1048", 2014, "guideline", "paid", "Yawn management sickle cell disease 2014 expert panel JAMA")
ASH_SCDPAIN = ARA("ashscd20", "American Society of Hematology 2020 guidelines for sickle cell disease: management of acute and chronic pain", "Brandow AM, et al.",
                  "Blood Adv. 2020;4(12):2656-2701", 2020, "guideline", "open-commercial", "Brandow ASH 2020 guidelines sickle cell disease acute chronic pain")
ISTH_TTP = ARA("isthttp20", "ISTH guideline for the treatment of thrombotic thrombocytopenic purpura", "Zheng XL, et al.", "J Thromb Haemost. 2020;18(10):2496-2502", 2020,
               "guideline", "open-nc", "Zheng ISTH guideline treatment thrombotic thrombocytopenic purpura 2020")
PLASMIC = ARA("plasmic", "Derivation and external validation of the PLASMIC score for rapid assessment of adults with thrombotic microangiopathies", "Bendapudi PK, et al.",
              "Lancet Haematol. 2017;4(4):e157-e164", 2017, "cohort", "paid", "Bendapudi PLASMIC score thrombotic microangiopathies 2017")
ISTH_DIC = ARA("isthdic", "Towards definition, clinical and laboratory criteria, and a scoring system for disseminated intravascular coagulation (ISTH)", "Taylor FB Jr, et al.",
               "Thromb Haemost. 2001;86(5):1327-1330", 2001, "guideline", "paid", "Taylor towards definition scoring system disseminated intravascular coagulation ISTH 2001")
ASH_ITP = ARA("ashitp19", "American Society of Hematology 2019 guidelines for immune thrombocytopenia", "Neunert C, et al.", "Blood Adv. 2019;3(23):3829-3866", 2019,
              "guideline", "open-commercial", "Neunert American Society of Hematology 2019 guidelines immune thrombocytopenia")
ASH_HIT = ARA("ashhit18", "American Society of Hematology 2018 guidelines for management of venous thromboembolism: heparin-induced thrombocytopenia", "Cuker A, et al.",
              "Blood Adv. 2018;2(22):3360-3392", 2018, "guideline", "open-commercial", "Cuker ASH 2018 guidelines heparin-induced thrombocytopenia")
WFH = ARA("wfh20", "WFH guidelines for the management of hemophilia, 3rd edition", "Srivastava A, et al.", "Haemophilia. 2020;26 Suppl 6:1-158", 2020,
          "guideline", "open-nc", "Srivastava WFH guidelines management hemophilia 3rd edition 2020")
TLS = ARA("tlsnejm", "The tumor lysis syndrome", "Howard SC, Jones DP, Pui CH.", "N Engl J Med. 2011;364(19):1844-1854", 2011, "review", "paid", "Howard Jones Pui tumor lysis syndrome NEJM 2011")
HIPERVIS = ARA("hipervis", "Hyperviscosity syndrome (derleme)", "Gertz MA.", "Blood (Hematology Am Soc Hematol Educ Program). 2018", 2018,
               "review", "paid", "Gertz acute hyperviscosity syndromes and management")
VKS = ARA("svcnejm", "Superior vena cava syndrome with malignant causes", "Wilson LD, Detterbeck FC, Yahalom J.", "N Engl J Med. 2007;356(18):1862-1869", 2007,
          "review", "paid", "Wilson superior vena cava syndrome malignant causes NEJM 2007")
ASCO_IRAE = ARA("ascoirae21", "Management of immune-related adverse events in patients treated with immune checkpoint inhibitor therapy: ASCO guideline update", "Schneider BJ, et al.",
                "J Clin Oncol. 2021;39(36):4073-4126", 2021, "guideline", "free-copyright", "Schneider management immune-related adverse events immune checkpoint inhibitor ASCO guideline update 2021")
ES_CA = ARA("escahm23", "Treatment of hypercalcemia of malignancy in adults: an Endocrine Society clinical practice guideline", "El-Hajj Fuleihan G, et al.",
            "J Clin Endocrinol Metab. 2023;108(3):507-528", 2023, "guideline", "free-copyright", "El-Hajj Fuleihan treatment hypercalcemia malignancy Endocrine Society 2023")
HIT4T = ARA("4t", "Evaluation of pretest clinical score (4 T's) for the diagnosis of heparin-induced thrombocytopenia", "Lo GK, et al.", "J Thromb Haemost. 2006;4(4):759-765", 2006,
            "cohort", "paid", "Lo evaluation pretest clinical score 4 T's heparin-induced thrombocytopenia 2006")

# Antikoagülana bağlı kanama (28 Ara 2026)
CHEST26_OAK = K("chest26oak", "Management of serious/life-threatening bleeding and urgent surgery in patients taking oral anticoagulant therapy: CHEST clinical practice guideline (yalnız özet okundu)", "Douketis JD, et al.",
                "Chest. 2026 (çevrimiçi 22 Aralık)", 2026, "guideline", "paid", "https://doi.org/10.1016/j.chest.2026.11.048")
ANDEKS_CEKILDI = K("andeks25", "AstraZeneca withdraws factor Xa reversal agent from U.S. market (FDA güvenlik bildirimi özeti)", "AABB",
                   "AABB News, 23 Aralık 2025", 2025, "reference", "free-copyright",
                   "https://www.aabb.org/news-resources/news/article/2025/12/23/astrazeneca-withdraws-factor-xa-reversal-agent-from-u.s.-market")
ONDEXXYA_EMA = K("emaondexxya", "Ondexxya (andexanet alfa) EPAR", "European Medicines Agency", "EMA", 2025, "reference", "free-copyright",
                 "https://www.ema.europa.eu/en/medicines/human/EPAR/ondexxya")
TLS_PMC = K("tlsnejm", "The tumor lysis syndrome", "Howard SC, Jones DP, Pui CH.", "N Engl J Med. 2011;364(19):1844-1854", 2011, "review", "free-copyright",
            "https://pmc.ncbi.nlm.nih.gov/articles/PMC3437249/")
TLS_RISK = K("tlscairo10", "Recommendations for the evaluation of risk and prophylaxis of tumour lysis syndrome (TLS) in adults and children with malignant diseases: an expert TLS panel consensus",
             "Cairo MS, et al.", "Br J Haematol. 2010;149(4):578-586", 2010, "guideline", "paid", "https://pubmed.ncbi.nlm.nih.gov/20331465/")
TLS_BCSH = K("tlsbcsh15", "Guidelines for the management of tumour lysis syndrome in adults and children with haematological malignancies (BCSH)", "Jones GL, et al.",
             "Br J Haematol. 2015;169(5):661-671", 2015, "guideline", "free-copyright", "https://pubmed.ncbi.nlm.nih.gov/25876990/")
TLS_RAS = K("tlsbmj26", "Early treatment with rasburicase and risk of kidney replacement therapy and death in adults with tumour lysis syndrome: emulated target trial", "Shenoy T, et al.", "BMJ. 2026;394:e100040", 2026,
            "cohort", "free-copyright", "https://doi.org/10.1136/bmj-2026-100040")
RASB_KUB = K("rasbkub", "Elitek (rasburicase) prescribing information", "FDA etiketi", "ABD ürün bilgisi", 2019, "reference", "free-copyright",
             "https://dailymed.nlm.nih.gov/dailymed/search.cfm?query=rasburicase")
VKS_YU = K("svcyu08", "Superior vena cava syndrome: a proposed classification system and algorithm for management", "Yu JB, Wilson LD, Detterbeck FC.",
           "J Thorac Oncol. 2008;3(8):811-814", 2008, "review", "free-copyright", "https://doi.org/10.1097/JTO.0b013e3181804791")
VKS_STRAKA = K("svcstraka16", "Review of evolving etiologies, implications and treatment strategies for the superior vena cava syndrome", "Straka C, et al.",
               "SpringerPlus. 2016;5:229", 2016, "review", "open-commercial", "https://doi.org/10.1186/s40064-016-1900-7")
VKS_STENT = K("svcaung22", "Endovascular stenting in superior vena cava syndrome: a systematic review and meta-analysis", "Aung EY, et al.",
              "Cardiovasc Intervent Radiol. 2022;45(9):1236-1254", 2022, "meta-analysis", "open-commercial", "https://doi.org/10.1007/s00270-022-03178-z")
HCM_MIR = K("hcm15", "Hypercalcemia of malignancy: an update on pathogenesis and management", "Mirrakhimov AE.", "N Am J Med Sci. 2015;7(11):483-493", 2015,
            "review", "open-nc", "https://doi.org/10.4103/1947-2714.170600")
BSH_REAK = K("bshreak23", "Guideline on the investigation and management of acute transfusion reactions (BSH)", "Soutar R, et al.", "Br J Haematol. 2023;201(5):832-844", 2023,
             "guideline", "free-copyright", "https://doi.org/10.1111/bjh.18789")
TRALI19 = K("trali19", "A consensus redefinition of transfusion-related acute lung injury", "Vlaar APJ, et al.", "Transfusion. 2019;59(7):2465-2476", 2019,
            "consensus", "open-nc", "https://doi.org/10.1111/trf.15311")
TACO19 = K("taco19", "Revised international surveillance case definition of transfusion-associated circulatory overload", "Wiersum-Osselton JC, et al.",
           "Lancet Haematol. 2019;6(7):e350-e358", 2019, "consensus", "paid", "https://pubmed.ncbi.nlm.nih.gov/31080132/")
ISTH_DIC25 = K("isthdic25", "Updated definition and scoring of disseminated intravascular coagulation in 2025: communication from the ISTH SSC Subcommittee on DIC", "Iba T, et al.",
               "J Thromb Haemost. 2025;23(7):2356-2362", 2025, "consensus", "paid", "https://doi.org/10.1016/j.jtha.2025.03.038")
ISTH_TTP25 = K("isthttp25", "2025 focused update of the 2020 ISTH guidelines for management of thrombotic thrombocytopenic purpura", "Zheng XL, et al.",
               "J Thromb Haemost. 2025;23(11):3711-3732", 2025, "guideline", "free-copyright", "https://doi.org/10.1016/j.jtha.2025.06.002")

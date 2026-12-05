from yazim import K
from kaynakca_toks import ARA

ACOG_EKT = ARA("acogekt18", "ACOG Practice Bulletin No. 193: Tubal ectopic pregnancy", "American College of Obstetricians and Gynecologists", "Obstet Gynecol. 2018;131(3):e91-e103", 2018,
               "guideline", "paid", "ACOG Practice Bulletin 193 tubal ectopic pregnancy")
NICE_EKT = K("niceng126", "Ectopic pregnancy and miscarriage: diagnosis and initial management (NG126)", "NICE", "2019, güncelleme 2023", 2023, "guideline", "free-copyright",
             "https://www.nice.org.uk/guidance/ng126")
ISSHP = ARA("isshp21", "The 2021 International Society for the Study of Hypertension in Pregnancy classification, diagnosis & management recommendations", "Magee LA, et al.",
            "Pregnancy Hypertens. 2022;27:148-169", 2022, "guideline", "paid", "Magee 2021 ISSHP classification diagnosis management hypertension pregnancy")
ACOG_HT = ARA("acoght20", "ACOG Practice Bulletin No. 222: Gestational hypertension and preeclampsia", "American College of Obstetricians and Gynecologists", "Obstet Gynecol. 2020;135(6):e237-e260", 2020,
              "guideline", "paid", "ACOG Practice Bulletin 222 gestational hypertension preeclampsia")
MAGPIE = ARA("magpie", "Do women with pre-eclampsia, and their babies, benefit from magnesium sulphate? The Magpie Trial", "Magpie Trial Collaborative Group", "Lancet. 2002;359(9321):1877-1890", 2002,
             "study", "paid", "Magpie Trial magnesium sulphate pre-eclampsia Lancet 2002")
HELLP_REV = ARA("hellprev", "The HELLP syndrome: clinical issues and management (review)", "Haram K, Svendsen E, Abildgaard U.", "BMC Pregnancy Childbirth. 2009;9:8", 2009,
                "review", "open-commercial", "Haram Svendsen Abildgaard HELLP syndrome clinical issues management")
WHO_PPH = K("whopph23", "WHO recommendations on the assessment of postpartum blood loss and use of a treatment bundle for postpartum haemorrhage", "World Health Organization",
            "Geneva 2023", 2023, "guideline", "open-nc", "https://www.who.int/publications/i/item/9789240085398")
RCOG_PPH = ARA("rcogpph", "Prevention and management of postpartum haemorrhage (Green-top Guideline No. 52)", "Mavrides E, et al. (RCOG)", "BJOG. 2017;124(5):e106-e149", 2016,
               "guideline", "paid", "Prevention management postpartum haemorrhage Green-top 52 BJOG 2016")
WOMAN = ARA("woman", "Effect of early tranexamic acid administration on mortality, hysterectomy, and other morbidities in women with post-partum haemorrhage (WOMAN)", "WOMAN Trial Collaborators",
            "Lancet. 2017;389(10084):2105-2116", 2017, "study", "open-commercial", "WOMAN trial tranexamic acid post-partum haemorrhage Lancet 2017")
RCOG_APH = ARA("rcogaph", "Antepartum haemorrhage (Green-top Guideline No. 63)", "Royal College of Obstetricians and Gynaecologists", "RCOG 2011", 2011,
               "guideline", "free-copyright", "RCOG antepartum haemorrhage Green-top guideline 63")
ERC_NLS = K("erc25nls", "European Resuscitation Council Guidelines 2025: Newborn Life Support", "European Resuscitation Council", "Resuscitation 2025", 2025,
            "guideline", "free-copyright", "https://cprguidelines.eu/")
NICE_DOGUM = K("niceng235", "Intrapartum care (NG235)", "NICE", "2023", 2023, "guideline", "free-copyright", "https://www.nice.org.uk/guidance/ng235")
ARTEMIS = ARA("artemis", "Pregnancy-adapted YEARS algorithm for diagnosis of suspected pulmonary embolism (Artemis)", "van der Pol LM, et al.", "N Engl J Med. 2019;380(12):1139-1149", 2019,
              "study", "paid", "van der Pol pregnancy-adapted YEARS algorithm pulmonary embolism NEJM 2019")
RCOG_VTE = ARA("rcogvte", "Thromboembolic disease in pregnancy and the puerperium: acute management (Green-top Guideline No. 37b)", "Royal College of Obstetricians and Gynaecologists",
               "RCOG 2015", 2015, "guideline", "free-copyright", "RCOG thromboembolic disease pregnancy acute management Green-top 37b")
ACOG_TORS = ARA("acogtors", "ACOG Committee Opinion No. 783: Adnexal torsion in adolescents", "American College of Obstetricians and Gynecologists", "Obstet Gynecol. 2019;134(2):e56-e63", 2019,
                "guideline", "paid", "ACOG Committee Opinion 783 adnexal torsion adolescents")
CDC_STI = K("cdcsti21", "Sexually Transmitted Infections Treatment Guidelines, 2021 (PID)", "Centers for Disease Control and Prevention", "MMWR Recomm Rep 2021;70(4)", 2021,
            "guideline", "open-commercial", "https://www.cdc.gov/std/treatment-guidelines/pid.htm")
FIGO_AUB = ARA("figoaub", "The two FIGO systems for normal and abnormal uterine bleeding symptoms and classification of causes (PALM-COEIN)", "Munro MG, et al.",
               "Int J Gynaecol Obstet. 2018;143(3):393-408", 2018, "guideline", "paid", "Munro FIGO systems abnormal uterine bleeding PALM-COEIN 2018")
ACOG_AUB = ARA("acogaub13", "ACOG Committee Opinion No. 557: Management of acute abnormal uterine bleeding in nonpregnant reproductive-aged women", "American College of Obstetricians and Gynecologists",
               "Obstet Gynecol. 2013;121(4):891-896", 2013, "guideline", "paid", "ACOG Committee Opinion 557 acute abnormal uterine bleeding")
WHO_CS = K("whosv13", "Responding to intimate partner violence and sexual violence against women: WHO clinical and policy guidelines", "World Health Organization", "Geneva 2013", 2013,
           "guideline", "open-nc", "https://www.who.int/publications/i/item/9789241548595")
CDC_PEP = K("cdcpep25", "Antiretroviral postexposure prophylaxis after sexual, injection drug use, or other nonoccupational exposure to HIV: CDC recommendations (2025)", "CDC",
            "MMWR 2025", 2025, "guideline", "open-commercial", "https://www.cdc.gov/hivnexus/hcp/pep/index.html")
FSRH_EC = K("fsrhec", "FSRH Guideline: Emergency Contraception", "Faculty of Sexual and Reproductive Healthcare", "2017, güncelleme 2023", 2023,
            "guideline", "free-copyright", "https://www.fsrh.org/standards-and-guidance/")
ACOG_GORUNTU = ARA("acogimg", "ACOG Committee Opinion No. 723: Guidelines for diagnostic imaging during pregnancy and lactation", "American College of Obstetricians and Gynecologists",
                   "Obstet Gynecol. 2017;130(4):e210-e216", 2017, "guideline", "paid", "ACOG Committee Opinion 723 diagnostic imaging during pregnancy lactation")
LACTMED = K("lactmed", "Drugs and Lactation Database (LactMed)", "NIH National Library of Medicine", "NCBI Bookshelf", 2025, "reference", "open-commercial",
            "https://www.ncbi.nlm.nih.gov/books/NBK501922/")

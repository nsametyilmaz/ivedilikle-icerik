from yazim import K
from kaynakca_toks import ARA

IDSA_SSTI = ARA("idsassti14", "Practice guidelines for the diagnosis and management of skin and soft tissue infections: 2014 update by the IDSA", "Stevens DL, et al.",
                "Clin Infect Dis. 2014;59(2):e10-e52", 2014, "guideline", "free-copyright", "Stevens practice guidelines skin soft tissue infections 2014 update IDSA")
WSES_SSTI = ARA("wsesssti22", "WSES/GAIS/WSIS/SIS-E/AAST global clinical pathways for patients with skin and soft tissue infections", "Sartelli M, et al.",
                "World J Emerg Surg. 2022;17:3", 2022, "guideline", "open-commercial", "Sartelli global clinical pathways skin soft tissue infections WSES 2022")
KOCHER = ARA("kocher", "Differentiating between septic arthritis and transient synovitis of the hip in children (Kocher kriterleri)", "Kocher MS, et al.",
             "J Bone Joint Surg Am. 1999;81(12):1662-1670", 1999, "cohort", "paid", "Kocher differentiating septic arthritis transient synovitis hip children 1999")
SEPTIK = ARA("septikart", "Septic arthritis of native joints", "Ross JJ.", "Infect Dis Clin North Am. 2017;31(2):203-218", 2017,
             "review", "paid", "Ross septic arthritis of native joints Infect Dis Clin North Am 2017")
IWGDF = ARA("iwgdf23", "IWGDF/IDSA guidelines on the diagnosis and treatment of diabetes-related foot infections (IWGDF/IDSA 2023)", "Senneville É, et al.",
            "Clin Infect Dis. 2023", 2023, "guideline", "free-copyright", "Senneville IWGDF IDSA guidelines diabetes-related foot infections 2023")
IDSA_VO = ARA("idsavo15", "2015 IDSA clinical practice guidelines for the diagnosis and treatment of native vertebral osteomyelitis in adults", "Berbari EF, et al.",
              "Clin Infect Dis. 2015;61(6):e26-e46", 2015, "guideline", "free-copyright", "Berbari 2015 IDSA native vertebral osteomyelitis adults")
DHHS_OI = K("dhhsoi", "Guidelines for the Prevention and Treatment of Opportunistic Infections in Adults and Adolescents With HIV", "NIH/CDC/HIVMA-IDSA",
            "clinicalinfo.hiv.gov", 2025, "guideline", "open-commercial", "https://clinicalinfo.hiv.gov/en/guidelines/hiv-clinical-guidelines-adult-and-adolescent-opportunistic-infections")
WHO_MAL = K("whomal", "WHO guidelines for malaria", "World Health Organization", "WHO, 2025", 2025, "guideline", "open-nc", "https://www.who.int/publications/i/item/guidelines-for-malaria")
CDC_OPEP = ARA("cdcopep", "Updated US Public Health Service guidelines for the management of occupational exposures to HIV and recommendations for postexposure prophylaxis",
               "Kuhar DT, et al.", "Infect Control Hosp Epidemiol. 2013;34(9):875-892", 2013, "guideline", "free-copyright", "Kuhar updated US Public Health Service guidelines occupational exposures HIV postexposure prophylaxis")
CDC_NPEP = ARA("cdcnpep25", "Antiretroviral postexposure prophylaxis after sexual, injection drug use, or other nonoccupational exposure to HIV: CDC recommendations, United States, 2025",
               "Tanner MR, et al.", "MMWR Recomm Rep. 2025", 2025, "guideline", "open-commercial", "CDC 2025 nonoccupational postexposure prophylaxis HIV recommendations MMWR")
CDC_HBV = ARA("cdchbv13", "CDC guidance for evaluating health-care personnel for hepatitis B virus protection and for administering postexposure management", "Schillie S, et al.",
              "MMWR Recomm Rep. 2013;62(RR-10):1-19", 2013, "guideline", "open-commercial", "Schillie CDC guidance health-care personnel hepatitis B postexposure management 2013")
YELLOW = K("yellow26", "CDC Yellow Book: Health Information for International Travel", "Centers for Disease Control and Prevention", "CDC, 2026", 2026,
           "reference", "open-commercial", "https://www.cdc.gov/yellow-book/")
WHO_CCHF = K("whocchf", "Crimean-Congo haemorrhagic fever: fact sheet", "World Health Organization", "WHO", 2023, "reference", "open-nc",
             "https://www.who.int/news-room/fact-sheets/detail/crimean-congo-haemorrhagic-fever")
TC_ZOO = K("tczoo", "Zoonotik ve vektörel hastalıklar (KKKA, bruselloz, tularemi, şarbon, kuduz) rehberleri", "T.C. Sağlık Bakanlığı Halk Sağlığı Genel Müdürlüğü",
           "hsgm.saglik.gov.tr", 2024, "guideline", "free-copyright", "https://hsgm.saglik.gov.tr/")
IDSA_FLU = ARA("idsaflu19", "Clinical practice guidelines by the IDSA: 2018 update on diagnosis, treatment, chemoprophylaxis, and institutional outbreak management of seasonal influenza",
               "Uyeki TM, et al.", "Clin Infect Dis. 2019;68(6):e1-e47", 2019, "guideline", "free-copyright", "Uyeki IDSA 2018 update seasonal influenza guideline")
IDSA_COVID = K("idsacovid", "IDSA Guidelines on the Treatment and Management of Patients with COVID-19", "Infectious Diseases Society of America", "IDSA", 2025,
               "guideline", "free-copyright", "https://www.idsociety.org/practice-guideline/covid-19-guideline-treatment-and-management/")
KUDUZ = K("tckuduz", "Kuduz Profilaksi Rehberi", "T.C. Sağlık Bakanlığı Halk Sağlığı Genel Müdürlüğü", "Ankara, 2019", 2019, "guideline", "free-copyright",
          "https://hsgm.saglik.gov.tr/depo/Yayinlarimiz/Rehberler/Kuduz_Profilaksi_Rehberi.pdf")
TETANOZ = K("cdctet", "Tetanus: clinical care and wound management (prophylaxis)", "Centers for Disease Control and Prevention", "CDC", 2024, "guideline", "open-commercial",
            "https://www.cdc.gov/tetanus/hcp/clinical-care/index.html")

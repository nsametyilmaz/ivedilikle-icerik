# Birden çok konuda kullanılan kaynaklar.
from yazim import K

AHA_BLS = K("aha25bls", "Part 7: Adult Basic Life Support. 2025 AHA Guidelines for CPR and ECC", "American Heart Association",
            "Circulation. 2025", 2025, "guideline", "free-copyright",
            "https://cpr.heart.org/en/resuscitation-science/cpr-and-ecc-guidelines/adult-basic-life-support")
AHA_ALS = K("aha25als", "Part 9: Adult Advanced Life Support. 2025 AHA Guidelines for CPR and ECC", "American Heart Association",
            "Circulation. 2025", 2025, "guideline", "free-copyright",
            "https://cpr.heart.org/en/resuscitation-science/cpr-and-ecc-guidelines/adult-advanced-life-support")
AHA_SC = K("aha25sc", "Part 10: Adult and Pediatric Special Circumstances of Resuscitation. 2025 AHA Guidelines", "American Heart Association",
           "Circulation. 2025", 2025, "guideline", "free-copyright",
           "https://cpr.heart.org/en/resuscitation-science/cpr-and-ecc-guidelines/adult-and-pediatric-special-circumstances-of-resuscitation")
AHA_PCAC = K("aha25pcac", "Part 11: Post-Cardiac Arrest Care. 2025 AHA Guidelines for CPR and ECC", "American Heart Association",
             "Circulation. 2025", 2025, "guideline", "free-copyright",
             "https://cpr.heart.org/en/resuscitation-science/cpr-and-ecc-guidelines/post-cardiac-arrest-care")
AHA_EXEC = K("aha25exec", "Executive Summary. 2025 AHA Guidelines for CPR and ECC", "American Heart Association",
             "Circulation. 2025", 2025, "guideline", "free-copyright",
             "https://cpr.heart.org/en/resuscitation-science/cpr-and-ecc-guidelines/executive-summary")
ERC_ALS = K("erc25als", "European Resuscitation Council Guidelines 2025: Adult Advanced Life Support", "European Resuscitation Council",
            "Resuscitation. 2025", 2025, "guideline", "free-copyright", "https://pubmed.ncbi.nlm.nih.gov/41117572/")
ERC_EXEC = K("erc25exec", "European Resuscitation Council Guidelines 2025: Executive Summary", "European Resuscitation Council",
             "Resuscitation. 2025", 2025, "guideline", "free-copyright", "https://pubmed.ncbi.nlm.nih.gov/41117573/")
ERC_PRC = K("erc25prc", "ERC and ESICM Guidelines 2025: Post-resuscitation care", "European Resuscitation Council, ESICM",
            "Resuscitation. 2025", 2025, "guideline", "free-copyright", "https://pubmed.ncbi.nlm.nih.gov/41123621/")
RCUK_ALS = K("rcuk25als", "Adult advanced life support guidelines 2025 (ERC 2025 uyarlaması)", "Resuscitation Council UK",
             "2025", 2025, "guideline", "free-copyright",
             "https://www.resus.org.uk/library/2025-resuscitation-guidelines/adult-advanced-life-support-guidelines")
RCUK_PRC = K("rcuk25prc", "Post-resuscitation care guidelines 2025", "Resuscitation Council UK",
             "2025", 2025, "guideline", "free-copyright", "https://www.resus.org.uk/node/36441")
ERC_SC = K("erc25sc", "ERC Guidelines 2025: Special Circumstances in Resuscitation", "European Resuscitation Council",
           "Resuscitation. 2025", 2025, "guideline", "free-copyright", "https://www.erc.edu/science-research/")


def UTD(baslik, arama):
    """UpToDate yalnız bağlantı; konu adresi değişebildiği için arama adresi verilir."""
    from urllib.parse import quote
    return K("utd", "UpToDate: " + baslik, "UpToDate", "", 2026, "reference", "paid",
             "https://www.uptodate.com/contents/search?search=" + quote(arama))

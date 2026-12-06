from yazim import K
from kaynakca_toks import ARA

ACR_AC = K("acrac", "ACR Appropriateness Criteria", "American College of Radiology", "acsearch.acr.org", 2025, "guideline", "free-copyright",
           "https://www.acr.org/Clinical-Resources/Clinical-Tools-and-Reference/Appropriateness-Criteria")
RADIOPAEDIA = K("radiopaedia", "Radiopaedia.org (vaka ve makale arşivi)", "Radiopaedia topluluğu", "radiopaedia.org", 2025, "reference", "open-nc",
                "https://radiopaedia.org/")
SLICER = K("slicerdata", "3D Slicer örnek verileri (CTBrain, CTChest, CTACardio)", "Slicer topluluğu", "slicer.org", 2024, "dataset", "open-commercial",
           "https://slicer.readthedocs.io/en/latest/user_guide/modules/sampledata.html")
TOTSEG = K("totalseg", "TotalSegmentator: robust segmentation of 104 anatomic structures in CT images (örnek BT, Apache-2.0)", "Wasserthal J, et al.",
           "Radiol Artif Intell. 2023;5(5):e230024", 2023, "dataset", "open-commercial", "https://github.com/wasserth/TotalSegmentator")
BAE = ARA("bae10", "Intravenous contrast medium administration and scan timing at CT: considerations and approaches", "Bae KT.",
          "Radiology. 2010;256(1):32-61", 2010, "review", "paid", "Bae intravenous contrast medium administration scan timing CT considerations approaches")
ASPECTS = ARA("aspects00", "Validity and reliability of a quantitative computed tomography score in predicting outcome of hyperacute stroke before thrombolytic therapy (ASPECTS)",
              "Barber PA, Demchuk AM, Zhang J, Buchan AM.", "Lancet. 2000;355(9216):1670-1674", 2000, "study", "paid",
              "Barber Demchuk validity reliability quantitative computed tomography score hyperacute stroke ASPECTS")
FLEISCHNER = ARA("fleischner08", "Fleischner Society: glossary of terms for thoracic imaging", "Hansell DM, et al.", "Radiology. 2008;246(3):697-722", 2008,
                 "guideline", "paid", "Hansell Fleischner Society glossary of terms for thoracic imaging")
WITTRAM = ARA("wittram04", "CT angiography of pulmonary embolism: diagnostic criteria and causes of misdiagnosis", "Wittram C, et al.",
              "Radiographics. 2004;24(5):1219-1238", 2004, "review", "paid", "Wittram CT angiography pulmonary embolism diagnostic criteria causes of misdiagnosis")
ACC_AORT = ARA("accaort22", "2022 ACC/AHA Guideline for the diagnosis and management of aortic disease", "Isselbacher EM, et al.",
               "Circulation. 2022;146(24):e334-e482", 2022, "guideline", "free-copyright", "Isselbacher 2022 ACC AHA guideline diagnosis management aortic disease")
TUMVUCUT = ARA("react2", "Immediate total-body CT scanning versus conventional imaging and selective CT scanning in patients with severe trauma (REACT-2)",
               "Sierink JC, et al.", "Lancet. 2016;388(10045):673-683", 2016, "rct", "paid", "Sierink REACT-2 immediate total-body CT severe trauma randomised")
AAST = ARA("aast18", "Kidney, liver and spleen injury scaling: 2018 revision (AAST Organ Injury Scale)", "Kozar RA, et al.",
           "J Trauma Acute Care Surg. 2018;85(6):1119-1122", 2018, "guideline", "paid", "Kozar organ injury scaling 2018 update spleen liver kidney AAST")
DEMCHUK = ARA("spotsign", "Prediction of haematoma growth and outcome in patients with intracerebral haemorrhage using the CT-angiography spot sign (PREDICT)",
              "Demchuk AM, et al.", "Lancet Neurol. 2012;11(4):307-314", 2012, "cohort", "paid", "Demchuk PREDICT CT angiography spot sign haematoma growth")
MENON = ARA("mcta15", "Multiphase CT angiography: a new tool for the imaging triage of patients with acute ischemic stroke", "Menon BK, et al.",
            "Radiology. 2015;275(2):510-520", 2015, "study", "paid", "Menon multiphase CT angiography imaging triage acute ischemic stroke")

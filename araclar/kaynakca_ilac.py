# İlaç kaynakları ve ilaç kartı hesaplayıcıları.
from yazim import K, gir, cik, formul


def DM(ad, id=None):
    """DailyMed (ABD prospektüsleri, kamu malı)."""
    return K(id or "dm-" + ad.lower().replace(" ", "-"), ad + " - prospektüs (DailyMed)", "U.S. National Library of Medicine",
             "DailyMed", 2025, "reference", "open-commercial",
             "https://dailymed.nlm.nih.gov/dailymed/search.cfm?query=" + ad.replace(" ", "+"))


TITCK = K("titck", "KÜB/KT (Kısa Ürün Bilgisi ve Kullanma Talimatı) arama", "Türkiye İlaç ve Tıbbi Cihaz Kurumu",
          "TİTCK", 2025, "reference", "free-copyright", "https://www.titck.gov.tr/kubkt")


def infuzyon(id, title, mg=4, ml=250, doz=0.1, kg=70, dmin=0.01, dmax=2, dstep=0.01, birim="mcg/kg/dk", not_=None):
    """mcg/kg/dk dozdan mL/saat hızı."""
    return formul(id, title,
                  [gir("kg", "Ağırlık", "kg", kg, 1, 250, 1), gir("doz", "Doz", birim, doz, dmin, dmax, dstep),
                   gir("mg", "İlaç miktarı", "mg", mg, 0.5, 2000, 0.5), gir("ml", "Toplam hacim", "mL", ml, 10, 1000, 10)],
                  [cik("Konsantrasyon", "mg*1000/ml", "mcg/mL", 1),
                   cik("Hız", "doz*kg*60/(mg*1000/ml)", "mL/saat", 1)],
                  note=not_)


def kgdoz(id, title, mgkg, ust=None, kg=20, birim="mg", konsantrasyon=None, kons_birim="mg/mL", not_=None, dec=1):
    """Kiloya göre tek doz (üst sınırlı), isteğe bağlı hacim."""
    e = "%s*kg" % mgkg if ust is None else "min(%s*kg, %s)" % (mgkg, ust)
    out = [cik("Doz", e, birim, dec)]
    if konsantrasyon:
        out.append(cik("Hacim (%s %s)" % (str(konsantrasyon).replace(".", ","), kons_birim), "(%s)/%s" % (e, konsantrasyon), "mL", 1))
    return formul(id, title, [gir("kg", "Ağırlık", "kg", kg, 1, 150, 1)], out, note=not_)

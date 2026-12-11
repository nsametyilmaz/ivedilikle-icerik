# İçerik yazım yardımcıları. yazim/<bolum>.py dosyaları bu fonksiyonlarla konu tanımlar,
# araclar/derle.py hepsini content/topics/<id>.json dosyalarına çevirir.
TOPICS = []
NOT_TASLAK = "Taslak: Claude yazdı, uzman kontrolü bekliyor. Dozları kullanmadan önce kaynakla karşılaştır."


def konu(id, title, chapter, ana, ozet, bolumler, kaynaklar, notu="İlk sürüm (taslak).",
         kind="topic", status="draft", reviewNote=NOT_TASLAK, baslik=None, serbest=False):
    t = {"id": id, "title": title}
    if kind != "topic":
        t["kind"] = kind
    t.update({"chapter": chapter, "status": status, "reviewNote": reviewNote, "mainGuideline": ana,
              "summary": list(ozet), "sections": [s for s in bolumler if s], "sources": list(kaynaklar)})
    TOPICS.append({"topic": t, "note": notu, "title": baslik, "serbest": serbest})
    return t


def B(key, title, minutes, *blocks):
    return {"key": key, "title": title, "minutes": minutes, "blocks": [b for b in blocks if b]}


def _r(b, refs):
    if refs:
        b["refs"] = list(refs)
    return b


def p(text, *refs):
    return _r({"type": "p", "text": text}, refs)


def li(*items, refs=(), ordered=False):
    b = {"type": "list", "items": list(items)}
    if ordered:
        b["ordered"] = True
    return _r(b, refs)


def ol(*items, refs=()):
    return li(*items, refs=refs, ordered=True)


def tb(headers, *rows, refs=()):
    return _r({"type": "table", "headers": list(headers), "rows": [list(r) for r in rows]}, refs)


def kutu(kind, text=None, items=None, title=None, refs=()):
    b = {"type": "callout", "kind": kind}
    if title:
        b["title"] = title
    if text:
        b["text"] = text
    if items:
        b["items"] = list(items)
    return _r(b, refs)


def uyari(text, refs=()):
    return kutu("warning", text, refs=refs)


# akış şeması
def akis(title, *steps, refs=()):
    return _r({"type": "flow", "title": title, "steps": list(steps)}, refs)


def bas(t): return {"kind": "start", "text": t}
def adim(t): return {"kind": "step", "text": t}
def son(t): return {"kind": "end", "text": t}
def karar(t, evet, hayir): return {"kind": "decision", "text": t, "yes": evet, "no": hayir}


# hesaplayıcılar
def gir(id, label, unit, default, min=0, max=999, step=1):
    return {"id": id, "label": label, "unit": unit, "default": default, "min": min, "max": max, "step": step}


def cik(label, expr, unit, decimals=1):
    return {"label": label, "expr": expr, "unit": unit, "decimals": decimals}


def formul(id, title, inputs, outputs, note=None):
    b = {"type": "calc", "id": id, "title": title, "mode": "formula", "inputs": inputs, "outputs": outputs}
    if note:
        b["note"] = note
    return b


def skor(id, title, items, bands, note=None):
    """items: [(etiket, puan)], bands: [(min, max, etiket, seviye, not)] (None = sınırsız)."""
    bs = []
    for mn, mx, lab, lv, nt in bands:
        x = {}
        if mn is not None: x["min"] = mn
        if mx is not None: x["max"] = mx
        x["label"] = lab
        if lv: x["level"] = lv
        if nt: x["note"] = nt
        bs.append(x)
    b = {"type": "calc", "id": id, "title": title, "mode": "sum",
         "items": [{"label": a, "points": pt} for a, pt in items], "bands": bs}
    if note:
        b["note"] = note
    return b


def ornek(text, steps, result, title="Örnek hesaplama"):
    assert not isinstance(steps, str) and isinstance(result, str), ("ornek(): steps liste, result metin olmalı", text)
    return {"type": "example", "title": title, "text": text, "steps": list(steps), "result": result}


def vaka(title, text, soru, cevap):
    return {"type": "case", "title": title, "text": text, "question": soru, "answer": cevap}


def degisim(date, eski, yeni, refs=()):
    return _r({"type": "change", "date": date, "old": eski, "new": yeni}, refs)


OZGUN = "Özgün şema: İvedilikle"


def gorsel(src, caption, title=None, credit=OZGUN):
    b = {"type": "image", "src": src}
    if title:
        b["title"] = title
    b["caption"] = caption
    if credit:
        b["credit"] = credit
    return b


# zorunlu kutu bölümleri
def enteresan(*items):
    return B("enteresan", "Bu bilgi enteresan", 1, *[kutu("interesting", x) for x in items])


def hatirlatma(*items):
    return B("hatirlatma", "Hatırlatmalar", 1, kutu("reminder", items=items))


def sinav(*items):
    return B("sinav", "Sınavda çıkar", 2, kutu("exam", items=items))


def pratik(*items):
    return B("pratik", "Pratikte işine yarar", 2, kutu("practice", items=items))


def vakalar(*cases):
    return B("vaka", "Kısa vaka", 2, *cases)


def degisiklik(*changes):
    return B("degisiklik", "Ne değişti", 1, *changes)


def K(id, title, authors, journal, year, type, license, url):
    return {"id": id, "title": title, "authors": authors, "journal": journal, "year": year,
            "type": type, "license": license, "url": url}


NOT_ILAC = "Taslak: Claude yazdı, uzman kontrolü bekliyor. Dozları kurum protokolü ve prospektüsle karşılaştır."


def ilac(id, title, chapter, ana, ozet, kaynaklar, dozlar, refs=(), hesap=(), fk=(), hazirlama=(),
         kontr=(), yan=(), etk=(), ent=(), hat=(), sin=(), pra=(), vk=None, ek=(), notu="İlk sürüm (taslak)."):
    """İlaç kartı. dozlar: [(endikasyon, erişkin, çocuk)], fk: [(özellik, değer)], etk: [(ilaç, sonuç)],
    vk: (başlık, metin, soru, cevap)."""
    bol = [B("endikasyon", "Endikasyon ve dozlar", 3,
             tb(["Endikasyon", "Erişkin", "Çocuk"], *[list(r) for r in dozlar], refs=refs), *hesap)]
    if fk:
        bol.append(B("farmakoloji", "Etki ve farmakoloji", 1, tb(["Özellik", "Değer"], *[list(r) for r in fk], refs=refs)))
    bol.extend(ek)
    if hazirlama:
        bol.append(B("hazirlama", "Hazırlama", 2, *hazirlama))
    if kontr:
        bol.append(B("kontrendikasyon", "Kontrendikasyonlar ve dikkat", 1, li(*kontr, refs=refs)))
    if yan:
        bol.append(B("yanetki", "Yan etkiler", 1, li(*yan, refs=refs)))
    if etk:
        bol.append(B("etkilesim", "Etkileşimler", 1, tb(["İlaç", "Sonuç"], *[list(r) for r in etk], refs=refs)))
    bol += [enteresan(*ent), hatirlatma(*hat), sinav(*sin), pratik(*pra)]
    if vk:
        bol.append(vakalar(vaka(*vk)))
    return konu(id, title, chapter, ana, ozet, bol, kaynaklar, notu=notu, kind="drug", reviewNote=NOT_ILAC)


# ---------------------------------------------------------------- açılır alt başlıklar (uygulama 1.5.0+)
def alt(title, *blocks, sub=None):
    """Aynı sayfada dokununca açılan numaralı alt başlık."""
    b = {"type": "fold", "title": title, "blocks": [x for x in blocks if x],
         "text": "Bu alt başlığı görmek için uygulamayı 1.5.0 sürümüne güncelle."}
    if sub:
        b["sub"] = sub
    return b


def yaniltir(*items, refs=()):
    return kutu("pitfall", items=items, title="⚠️ Yanıltır", refs=refs)


def yanitlar(*items, refs=()):
    return kutu("pearl", items=items, title="✅ Yanıtlar", refs=refs)


def ozet_bolumu(sec):
    """Bölümü ayrı sayfa yerine Özet sayfasında göster."""
    sec["ozet"] = True
    return sec


# ---------------------------------------------------------------- uygulama 1.7.0+
def tanim(title, text=None, items=None, tone="mavi", tag=None, refs=()):
    """Renkli tanım kutusu. tone: kirmizi | turuncu | sari | yesil | mavi | mor"""
    b = kutu("def", text, items, title, refs)
    b["tone"] = tone
    if tag:
        b["tag"] = tag
    return b


def anamesaj(text=None, items=None, title="Ana mesaj", refs=()):
    """Vurgulu, büyük yazılı ana mesaj kutusu."""
    return kutu("key", text, items, title, refs)


def secmeli(id, title, groups, bands, note=None):
    """Her maddede tek seçenek seçilen skor (NIHSS, SOFA, NEWS2...).
    groups: [(madde, [(seçenek, puan), ...])], bands: skor() ile aynı."""
    b = skor(id, title, [], bands, note)
    del b["items"]
    b["mode"] = "pick"
    b["groups"] = [{"label": g, "options": [{"label": o, "points": pt} for o, pt in opts]} for g, opts in groups]
    return b

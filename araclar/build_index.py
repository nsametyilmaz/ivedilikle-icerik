# Konu listesini (Claude Doc'tan alınan metin) index.json iskeletine çevirir.
import json, re, sys, os
src, out = sys.argv[1], sys.argv[2]
lines = [l.strip() for l in open(src, encoding='utf-8')]
TR = str.maketrans('çğıöşüÇĞİÖŞÜâî', 'cgiosuCGIOSUai')
def slug(s):
    s = s.translate(TR).lower()
    s = re.sub(r'[^a-z0-9]+', '-', s).strip('-')
    return s[:60]
def split_topics(s):
    parts, depth, cur = [], 0, ''
    for ch in s:
        if ch == '(': depth += 1
        if ch == ')': depth -= 1
        if ch == ',' and depth == 0:
            parts.append(cur.strip()); cur = ''
        else: cur += ch
    if cur.strip(): parts.append(cur.strip())
    return parts
chapters, topics, seen = [], [], set()
i = 0
while i < len(lines):
    m = re.match(r'^(\d+)\. (.+)$', lines[i])
    if m and i + 2 < len(lines):
        num, name = int(m.group(1)), m.group(2)
        tl = lines[i+1].lstrip('| ').strip()
        srcs = lines[i+2].lstrip('| ').strip().replace('&amp;', '&')
        cid = slug(name)
        chapters.append({"id": cid, "no": num, "title": name, "mainSources": srcs})
        for t in split_topics(tl.replace('&amp;', '&')):
            t = t[0].upper() + t[1:]
            tid = slug(t)
            if tid in seen: tid = f"{tid}-{cid}"[:70]
            seen.add(tid)
            topics.append({"id": tid, "title": t, "chapter": cid, "status": "planned"})
        i += 3
    else:
        i += 1
idx = {"schema": 1, "contentVersion": 1, "updatedAt": "2026-12-05", "chapters": chapters, "topics": topics, "changelog": []}
json.dump(idx, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(chapters), 'bölüm', len(topics), 'konu')

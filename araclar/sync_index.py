# topics/*.json dosyalarındaki sürüm/tarih bilgisini index.json'a işler.
import json, sys, os, glob
root = sys.argv[1]
ip = os.path.join(root, 'index.json')
idx = json.load(open(ip, encoding='utf-8'))
byid = {t['id']: t for t in idx['topics']}
for f in sorted(glob.glob(os.path.join(root, 'topics', '*.json'))):
    t = json.load(open(f, encoding='utf-8'))
    e = byid.get(t['id'])
    if e is None:
        e = {"id": t['id'], "title": t['title'], "chapter": t['chapter']}; idx['topics'].append(e); byid[t['id']] = e
    e.update({"title": t['title'], "chapter": t['chapter'], "status": t.get('status', 'draft'),
              "version": t['version'], "updatedAt": t['updatedAt'],
              "minutes": sum(s.get('minutes', 1) for s in t['sections']),
              "summary": t["summary"][0] if t.get("summary") else "", "kind": t.get("kind", "topic")})
json.dump(idx, open(ip, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', sum(1 for t in idx['topics'] if t['status'] != 'planned'), 'yazılı konu')

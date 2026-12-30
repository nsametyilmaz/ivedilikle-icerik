# yazim/*.py dosyalarındaki konuları content/topics/<id>.json olarak yazar.
# Değişen konunun version değerini artırır, index.json'u günceller ve changelog'a kayıt ekler.
# Kullanım: python3 araclar/derle.py [yazim/dosya.py ...]   (tarih: bugün)
import json, os, sys, glob, datetime, runpy
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'araclar'))
import yazim

today = datetime.date.today().isoformat()
files = sys.argv[1:] or sorted(f for f in glob.glob(os.path.join(ROOT, 'yazim', '*.py')) if not os.path.basename(f).startswith('_'))
for f in files:
    runpy.run_path(f, run_name='yazim_dosyasi')

ip = os.path.join(ROOT, 'content', 'index.json')
idx = json.load(open(ip, encoding='utf-8'))
byid = {t['id']: t for t in idx['topics']}
chapters = {c['id'] for c in idx['chapters']}
known = {c['id'] for c in idx['changelog']}
newlog, changed = [], 0
for e in yazim.TOPICS:
    t = e['topic']
    assert t['chapter'] in chapters, (t['id'], t['chapter'])
    srcids = {s['id'] for s in t['sources']}
    for s in t['sections']:
        def bloklar(bl):
            for b in bl:
                yield b
                yield from bloklar(b.get('blocks', []))
        for b in bloklar(s['blocks']):
            for r in b.get('refs', []):
                assert r in srcids, (t['id'], r)
    for k in () if e.get('serbest') else ('enteresan', 'hatirlatma', 'sinav', 'pratik'):
        assert any(s['key'] == k for s in t['sections']), (t['id'], 'eksik bölüm', k)
    path = os.path.join(ROOT, 'content', 'topics', t['id'] + '.json')
    old = json.load(open(path, encoding='utf-8')) if os.path.exists(path) else None
    body = {k: v for k, v in t.items()}
    if old:
        cmp_old = {k: v for k, v in old.items() if k not in ('version', 'updatedAt')}
        if cmp_old == body:
            continue
        ver = old.get('version', 1) + 1
    else:
        ver = 1
    out = {'id': t['id'], 'title': t['title']}
    if 'kind' in t: out['kind'] = t['kind']
    out.update({'chapter': t['chapter'], 'version': ver, 'updatedAt': today})
    out.update({k: v for k, v in t.items() if k not in ('id', 'title', 'kind', 'chapter')})
    json.dump(out, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    changed += 1
    title = e['title'] or (t['title'] + (' eklendi' if ver == 1 else ' güncellendi'))
    cid = f"{today}-{t['id']}-v{ver}"
    if cid not in known:
        newlog.append({'id': cid, 'date': today, 'topicId': t['id'], 'title': title, 'note': e['note']})
    print(('YENİ ' if ver == 1 else 'GÜNCEL ') + t['id'], 'v%d' % ver)

# Onaylı konular (araclar/onayli.txt): uygulamada yeşil tik
onayli = {s.strip() for s in open(os.path.join(ROOT, 'araclar', 'onayli.txt'), encoding='utf-8') if s.strip() and not s.startswith('#')}

# index.json'u konulardan yeniden üret
for f in sorted(glob.glob(os.path.join(ROOT, 'content', 'topics', '*.json'))):
    t = json.load(open(f, encoding='utf-8'))
    e = byid.get(t['id'])
    if e is None:
        e = {'id': t['id'], 'title': t['title'], 'chapter': t['chapter']}
        idx['topics'].append(e); byid[t['id']] = e
    e.update({'title': t['title'], 'chapter': t['chapter'], 'status': t.get('status', 'draft'),
              'version': t['version'], 'updatedAt': t['updatedAt'],
              'minutes': sum(s.get('minutes', 1) for s in t['sections']),
              'summary': t['summary'][0] if t.get('summary') else '', 'kind': t.get('kind', 'topic')})
assert onayli <= set(byid), ('onayli.txt: bilinmeyen konu', onayli - set(byid))
for t in idx['topics']:
    if t['id'] in onayli: t['onayli'] = True
    else: t.pop('onayli', None)
if changed:
    idx['changelog'] = newlog[::-1] + idx['changelog']
    idx['contentVersion'] = idx.get('contentVersion', 1) + 1
    idx['updatedAt'] = today
json.dump(idx, open(ip, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(changed, 'konu değişti;', sum(1 for t in idx['topics'] if t.get('status') != 'planned'), 'yazılı konu')

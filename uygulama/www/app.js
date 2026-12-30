/* İvedilikle arayüzü. İçerik Android köprüsünden (window.Android) okunur; tarayıcıda test için ../content'ten okur. */
(function () {
'use strict';
// 1.8.0 logo: entübasyon tüpünden İ + Urbanist 600 "vedilikle" (araclar/logo/ üretir)
const LOGOTYPE = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="-30 -4 975 206" class="ltype" role="img" aria-label="İvedilikle"><g transform="translate(16,196) scale(1.0) translate(0,-196)"><g transform="translate(0,196) skewX(-10) translate(0,-196)"><g stroke="currentColor" stroke-linecap="round" fill="none"><path d="M-22,92 H0" stroke-width="7"/><path d="M-36,116 H-4" stroke-width="7"/><path d="M-22,140 H-2" stroke-width="7"/></g><path d="M11.3,120.6 L10.3,121.6 L9.5,122.6 L8.7,123.7 L8.0,124.7 L7.3,125.7 L6.7,126.7 L6.2,127.8 L5.6,128.8 L5.1,129.8 L4.7,130.8 L4.3,131.9 L3.9,132.9 L3.5,133.9 L3.2,134.9 L2.9,136.0 L2.7,137.0 L2.4,138.0 L2.2,139.0 L2.1,140.0 L2.0,141.1 L1.9,142.1 L1.8,143.1 L1.8,144.1 L1.9,145.1 L1.9,146.0 L2.0,147.0 L2.1,148.0 L2.3,149.0 L2.4,149.9 L2.6,150.9 L2.9,151.8 L3.2,152.7 L3.5,153.7 L3.8,154.6 L4.2,155.5 L4.6,156.4 L5.0,157.3 L5.5,158.1 L5.9,159.0 L6.4,159.8 L7.0,160.7 L7.5,161.5 L8.1,162.3 L8.7,163.1 L9.4,163.9 L10.0,164.7 L10.7,165.4 L11.4,166.2 L12.2,166.9 L12.9,167.6 L13.7,168.3 L14.5,169.0 L15.3,169.7 L16.2,170.3 L17.1,170.9 L18.0,171.6 L18.9,172.1 L19.9,172.7 L20.9,173.2 L22.1,173.7 L51.2,162.0 L51.8,161.0 L52.3,160.2 L52.7,159.3 L53.1,158.5 L53.5,157.7 L53.9,156.9 L54.2,156.1 L54.6,155.3 L54.9,154.5 L55.2,153.8 L55.5,153.0 L55.7,152.3 L56.0,151.6 L56.2,150.8 L56.4,150.1 L56.6,149.4 L56.8,148.7 L57.0,148.0 L57.1,147.3 L57.3,146.6 L57.4,146.0 L57.5,145.3 L57.6,144.6 L57.6,144.0 L57.7,143.3 L57.7,142.6 L57.7,142.0 L57.6,141.3 L57.6,140.7 L57.5,140.0 L57.4,139.4 L57.3,138.7 L57.2,138.1 L57.0,137.4 L56.8,136.8 L56.6,136.1 L56.3,135.5 L56.1,134.8 L55.8,134.2 L55.4,133.5 L55.1,132.9 L54.7,132.2 L54.3,131.6 L53.9,130.9 L53.5,130.2 L53.0,129.5 L52.5,128.9 L52.0,128.2 L51.4,127.5 L50.8,126.8 L50.2,126.1 L49.6,125.4 L48.9,124.6 L48.2,123.9 L47.5,123.2 L46.7,122.4 L45.9,121.7 L45.1,120.9 L44.1,120.1 L43.1,119.3 Z" fill="#E10600" fill-opacity=".30" stroke="#E10600" stroke-width="2.4"/><path d="M17.2,59.3 L17.0,60.4 L16.8,61.6 L16.6,62.7 L16.4,63.8 L16.2,65.0 L16.0,66.1 L15.8,67.2 L15.7,68.3 L15.5,69.4 L15.3,70.6 L15.2,71.7 L15.0,72.8 L14.8,73.9 L14.7,75.0 L14.5,76.1 L14.4,77.2 L14.3,78.3 L14.1,79.4 L14.0,80.5 L13.9,81.6 L13.7,82.6 L13.6,83.7 L13.5,84.8 L13.4,85.9 L13.3,86.9 L13.2,88.0 L13.1,89.1 L13.0,90.1 L12.9,91.2 L12.8,92.2 L12.7,93.3 L12.7,94.3 L12.6,95.4 L12.5,96.4 L12.5,97.5 L12.4,98.5 L12.4,99.5 L12.3,100.6 L12.3,101.6 L12.2,102.6 L12.2,103.6 L12.1,104.7 L12.1,105.7 L12.1,106.7 L12.1,107.7 L12.1,108.7 L12.0,109.7 L12.0,110.7 L12.0,111.7 L12.0,112.7 L12.0,113.7 L12.0,114.7 L12.1,115.7 L12.1,116.7 L12.1,117.6 L12.1,118.6 L12.2,119.6 L12.2,120.6 L12.2,121.5 L12.3,122.5 L12.3,123.5 L12.4,124.4 L12.4,125.4 L12.5,126.3 L12.6,127.3 L12.6,128.2 L12.7,129.2 L12.8,130.1 L12.9,131.1 L13.0,132.0 L13.1,132.9 L13.2,133.9 L13.3,134.8 L13.4,135.7 L13.5,136.6 L13.6,137.6 L13.7,138.5 L13.9,139.4 L14.0,140.3 L14.1,141.2 L14.3,142.1 L14.4,143.0 L14.6,143.9 L14.7,144.8 L14.9,145.7 L15.0,146.6 L15.2,147.5 L15.4,148.4 L15.5,149.2 L15.7,150.1 L15.9,151.0 L16.1,151.9 L16.3,152.7 L16.5,153.6 L16.7,154.4 L16.9,155.3 L17.1,156.2 L17.3,157.0 L17.6,157.9 L17.8,158.7 L18.0,159.6 L18.3,160.4 L18.5,161.2 L18.8,162.1 L19.0,162.9 L19.3,163.7 L19.5,164.6 L19.8,165.4 L20.1,166.2 L20.3,167.0 L20.6,167.8 L20.9,168.6 L21.2,169.4 L21.5,170.2 L21.8,171.0 L22.1,171.8 L22.4,172.6 L22.7,173.4 L23.0,174.2 L23.4,175.0 L23.7,175.8 L24.0,176.5 L24.4,177.3 L24.7,178.1 L63.6,184.5 L63.2,184.0 L62.8,183.5 L62.4,183.1 L62.1,182.6 L61.7,182.1 L61.4,181.6 L61.0,181.1 L60.6,180.7 L60.3,180.2 L59.9,179.7 L59.6,179.2 L59.3,178.7 L58.9,178.2 L58.6,177.7 L58.3,177.2 L57.9,176.7 L57.6,176.1 L57.3,175.6 L57.0,175.1 L56.7,174.6 L56.3,174.1 L56.0,173.5 L55.7,173.0 L55.4,172.5 L55.1,171.9 L54.8,171.4 L54.5,170.8 L54.3,170.3 L54.0,169.7 L53.7,169.2 L53.4,168.6 L53.1,168.1 L52.9,167.5 L52.6,166.9 L52.3,166.3 L52.1,165.8 L51.8,165.2 L51.5,164.6 L51.3,164.0 L51.0,163.4 L50.8,162.8 L50.6,162.2 L50.3,161.6 L50.1,161.0 L49.8,160.4 L49.6,159.8 L49.4,159.2 L49.2,158.6 L48.9,157.9 L48.7,157.3 L48.5,156.7 L48.3,156.0 L48.1,155.4 L47.9,154.8 L47.7,154.1 L47.5,153.5 L47.3,152.8 L47.1,152.1 L46.9,151.5 L46.7,150.8 L46.6,150.2 L46.4,149.5 L46.2,148.8 L46.0,148.1 L45.9,147.4 L45.7,146.7 L45.5,146.1 L45.4,145.4 L45.2,144.7 L45.1,144.0 L44.9,143.3 L44.8,142.5 L44.7,141.8 L44.5,141.1 L44.4,140.4 L44.3,139.7 L44.1,138.9 L44.0,138.2 L43.9,137.5 L43.8,136.7 L43.7,136.0 L43.6,135.2 L43.5,134.5 L43.4,133.7 L43.3,132.9 L43.2,132.2 L43.1,131.4 L43.0,130.6 L42.9,129.8 L42.8,129.1 L42.8,128.3 L42.7,127.5 L42.6,126.7 L42.6,125.9 L42.5,125.1 L42.4,124.3 L42.4,123.5 L42.3,122.7 L42.3,121.9 L42.2,121.0 L42.2,120.2 L42.2,119.4 L42.1,118.5 L42.1,117.7 L42.1,116.9 L42.1,116.0 L42.1,115.2 L42.0,114.3 L42.0,113.5 L42.0,112.6 L42.0,111.7 L42.0,110.9 L42.0,110.0 L42.1,109.1 L42.1,108.2 L42.1,107.4 L42.1,106.5 L42.1,105.6 L42.2,104.7 L42.2,103.8 L42.2,102.9 L42.3,102.0 L42.3,101.1 L42.4,100.2 L42.4,99.2 L42.5,98.3 L42.5,97.4 L42.6,96.5 L42.7,95.5 L42.7,94.6 L42.8,93.6 L42.9,92.7 L43.0,91.7 L43.1,90.8 L43.2,89.8 L43.2,88.9 L43.3,87.9 L43.5,86.9 L43.6,86.0 L43.7,85.0 L43.8,84.0 L43.9,83.0 L44.0,82.0 L44.2,81.0 L44.3,80.0 L44.4,79.0 L44.6,78.0 L44.7,77.0 L44.8,76.0 L45.0,75.0 L45.1,74.0 L45.3,73.0 L45.5,71.9 L45.6,70.9 L45.8,69.9 L46.0,68.8 L46.2,67.8 L46.3,66.7 L46.5,65.7 L46.7,64.6 Z" fill="#E10600"/><path d="M13.7,82.6 L25.7,84.0" stroke="#fff" stroke-width="2.2"/><path d="M12.7,93.3 L24.7,94.2" stroke="#fff" stroke-width="2.2"/><path d="M12.2,103.6 L24.2,104.1" stroke="#fff" stroke-width="2.2"/><path d="M12.0,114.7 L24.0,114.5" stroke="#fff" stroke-width="2.2"/><path d="M12.4,125.4 L31.6,124.2" stroke="#fff" stroke-width="2.2"/><ellipse cx="44.0" cy="187.3" rx="4.2" ry="2.6" transform="rotate(56.7 44.0 187.3)" fill="#fff"/><path d="M17,30 H47 V50 H17 Z" fill="#E10600"/><path d="M20,56 H44 L43.5,66 H20.5 Z" fill="#E10600"/><rect x="11" y="49" width="42" height="8" rx="4" fill="#E10600"/><path d="M40,90 C58,88 62,72 60,52 C59,34 53,22 44,19" fill="none" stroke="#E10600" stroke-width="2.6" stroke-linecap="round"/><g transform="rotate(-55 32 10)"><ellipse cx="32" cy="10" rx="10" ry="13" fill="currentColor"/><rect x="29" y="22" width="6" height="6" rx="1" fill="currentColor"/></g></g></g><g transform="translate(0,196) skewX(-10) translate(0,-196)"><text x="68" y="196" font-family="Urbanist" font-weight="600" font-size="233.1" letter-spacing="-1" fill="currentColor">vedilikle</text></g></svg>';

// ---------- köprü ----------
const A = window.Android || (function () {
  const ls = window.localStorage;
  const get = (p) => { const x = new XMLHttpRequest(); x.open('GET', (window.CONTENT_ROOT || '../content/') + p, false); x.send(); return x.status === 200 || x.status === 0 ? x.responseText : null; };
  return {
    read: get, prefGet: (k, d) => ls.getItem('js_' + k) ?? d, prefSet: (k, v) => ls.setItem('js_' + k, v),
    unread: () => ls.getItem('unread') || '[]', setUnread: (j) => ls.setItem('unread', j),
    baseUrl: () => '', baseUrlOverride: () => '', defaultBaseUrl: () => '', setBaseUrl: () => {},
    lastSync: () => 0, lastSyncError: () => '', notifications: () => true, setNotifications: () => {},
    imageUrl: (s) => (window.CONTENT_ROOT || '../content/') + s, version: () => 'web', openUrl: (u) => window.open(u),
    setBars: () => {}, sync: () => setTimeout(() => App.onSync({ ok: false, error: 'Tarayıcı önizlemesi', updated: [], changes: [] }), 300),
  };
})();

// ---------- yardımcılar ----------
const $ = (s, r = document) => r.querySelector(s);
const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const FOLD = { 'ı': 'i', 'I': 'i', 'İ': 'i', 'î': 'i', 'Î': 'i', 'ş': 's', 'Ş': 's', 'ğ': 'g', 'Ğ': 'g', 'ü': 'u', 'Ü': 'u', 'û': 'u', 'ö': 'o', 'Ö': 'o', 'ç': 'c', 'Ç': 'c', 'â': 'a', 'Â': 'a' };
/** Türkçe karakter ve büyük/küçük harf duyarsız; her karakter tek karaktere eşlenir, konumlar korunur. */
function fold(s) { let o = ''; for (const c of String(s)) { const f = FOLD[c]; o += f !== undefined ? f : (c.toLowerCase().length === 1 ? c.toLowerCase() : c); } return o; }

/** Aranan ifade ve tek tek kelimeleri (en az 2 harf). */
const terms = (n) => { const w = n.split(/\s+/).filter((x) => x.length > 1); return w.length > 1 ? [n].concat(w) : [n]; };

/** Düz metni (** kalın ve aranan kelime vurgusuyla) güvenli HTML'e çevirir. */
function rich(text, hl) {
  hl = hl === undefined ? S.highlight : hl;
  const parts = String(text ?? '').split('**');
  let out = '';
  parts.forEach((p, i) => {
    let h = '';
    if (hl) {
      const f = fold(p), T = terms(hl); let pos = 0;
      for (;;) {
        let at = -1, len = 0; // en erken, eşitse en uzun eşleşme (önce tam ifade)
        for (const w of T) { const k = f.indexOf(w, pos); if (k >= 0 && (at < 0 || k < at || (k === at && w.length > len))) { at = k; len = w.length; } }
        if (at < 0) break;
        h += esc(p.slice(pos, at)) + '<mark>' + esc(p.slice(at, at + len)) + '</mark>'; pos = at + len;
      }
      h += esc(p.slice(pos));
    } else h = esc(p);
    out += i % 2 ? '<b>' + h + '</b>' : h;
  });
  return out;
}
const num = (v, d) => (isFinite(v) ? v.toLocaleString('tr-TR', { minimumFractionDigits: d, maximumFractionDigits: d }) : '–');
const parseNum = (s) => { const v = parseFloat(String(s).replace(',', '.')); return isNaN(v) ? NaN : v; };
const pref = (k, d) => { try { const v = A.prefGet(k, null); return v == null ? d : JSON.parse(v); } catch (e) { return d; } };
const setPref = (k, v) => A.prefSet(k, JSON.stringify(v));

const IC = {
  home: '<path d="M4 11l8-7 8 7v9h-5v-6H9v6H4z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
  book: '<path d="M4 5.5C6.5 4 9.5 4 12 6c2.5-2 5.5-2 8-.5V19c-2.5-1.5-5.5-1.5-8 .5-2.5-2-5.5-2-8-.5z M12 6v13.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
  pill: '<rect x="3.5" y="8.5" width="17" height="7" rx="3.5" transform="rotate(-40 12 12)" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M9.3 8.8l5.4 6.4" stroke="currentColor" stroke-width="1.8"/>',
  calc: '<rect x="5" y="3" width="14" height="18" rx="2.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M8 7h8M8.5 12h1M11.5 12h1M14.5 12h1M8.5 15.5h1M11.5 15.5h1M14.5 15.5h1" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
  bell: '<path d="M6 16V11a6 6 0 0112 0v5l1.5 2h-15z M10 20.5a2 2 0 004 0" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
  search: '<circle cx="11" cy="11" r="6.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M16 16l4.5 4.5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
  gear: '<circle cx="12" cy="12" r="3" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M12 2.8v2.4M12 18.8v2.4M2.8 12h2.4M18.8 12h2.4M5.5 5.5l1.7 1.7M16.8 16.8l1.7 1.7M5.5 18.5l1.7-1.7M16.8 7.2l1.7-1.7" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
  back: '<path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>',
  close: '<path d="M6 6l12 12M18 6L6 18" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
  chev: '<path d="M9 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>',
  minus: '<text x="12" y="17" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">A−</text>',
  plus: '<text x="12" y="17" text-anchor="middle" font-size="15" font-weight="700" fill="currentColor">A+</text>',
};
IC.image = '<rect x="3.5" y="4.5" width="17" height="15" rx="2.5" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="9" cy="9.5" r="1.7" fill="currentColor"/><path d="M4 17l5-4.5 4 3.5 3-2.5 4 3.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>';
IC.arrest = '<path d="M12 20.5S3 15 3 8.8C3 5.9 5.3 3.8 7.8 3.8c1.8 0 3.3 1 4.2 2.4.9-1.4 2.4-2.4 4.2-2.4C18.7 3.8 21 5.9 21 8.8 21 15 12 20.5 12 20.5z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/><path d="M4.5 12h4l1.5-3 2.5 6 1.5-3h5.5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>';
IC.done = '<circle cx="12" cy="12" r="8.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M8 12.3l2.8 2.8L16 9.6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>';
IC.queue = '<path d="M10 6h10M10 12h10M10 18h10" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><path d="M4 5l1.5-1V8M4 11.2c1.8-1.2 2.6.4 1.4 1.4L4 14h2.4M4 16.4c2.4-.6 2.6 1.6 1 1.7 1.8.1 1.6 2.4-1 1.8" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>';
IC.listadd = '<path d="M4 6h12M4 11h12M4 16h6M17 14v7M13.5 17.5h7" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>';
IC.listin = '<path d="M4 6h12M4 11h12M4 16h6M13.5 17.5l2.6 2.6 4.6-5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>';
IC.up = '<path d="M6 15l6-6 6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>';
IC.down = '<path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>';
const icon = (n) => '<svg viewBox="0 0 24 24">' + IC[n] + '</svg>';

// ---------- durum ----------
const S = {
  index: null, topics: {}, stack: [{ v: 'home' }], unread: new Set(), highlight: '',
  query: '', searchIdx: null, syncing: false, syncMsg: '',
  theme: pref('theme', 'sepya'), scale: pref('scale', 1), openFolds: new Set(),
};

function loadIndex() {
  _calcCount = null;
  S.index = JSON.parse(A.read('index.json'));
  S.topics = {}; S.searchIdx = null; S.allImgs = null; S.changes = null;
  try { S.unread = new Set(JSON.parse(A.unread())); } catch (e) { S.unread = new Set(); }
}
function meta(id) { return S.index.topics.find((t) => t.id === id); }
function chapter(id) { return S.index.chapters.find((c) => c.id === id); }
const ready = (m) => m && m.status !== 'planned';
function topic(id) {
  if (!(id in S.topics)) { try { S.topics[id] = JSON.parse(A.read('topics/' + id + '.json')); } catch (e) { S.topics[id] = null; } }
  return S.topics[id];
}
function pagesOf(t) { return [{ key: 'ozet', title: 'Özet' }].concat(t.sections.map((s, si) => ({ key: s.key, title: s.title, minutes: s.minutes, si, oz: s.ozet })).filter((x) => !x.oz)).concat([{ key: 'kaynaklar', title: 'Kaynaklar' }]); }
// Özet sayfasında gösterilen bölümler (section.ozet) ve açılır alt başlıklar (fold) için blok numaraları:
// normal sayfa: bi · özet bölümü: 1000*(si+1)+bi · alt başlık içi: 1e6 + üst*100 + j
function pageOf(t, si) { if (t.sections[si] && t.sections[si].ozet) return 0; const p = pagesOf(t).findIndex((x) => x.si === si); return p < 0 ? 0 : p; }
function topId(t, si, bi) { return t.sections[si] && t.sections[si].ozet ? 1000 * (si + 1) + bi : bi; }
const subId = (parent, j) => 1e6 + parent * 100 + j;
function blockAt(t, page, id) {
  id = +id; if (!t || isNaN(id) || id < 0) return null;
  if (id >= 1e6) { const par = blockAt(t, page, Math.floor((id - 1e6) / 100)); return par && par.blocks ? par.blocks[(id - 1e6) % 100] : null; }
  if (id >= 1000) { const s = t.sections[Math.floor(id / 1000) - 1]; return s ? s.blocks[id % 1000] : null; }
  const pg = pagesOf(t)[+page]; const s = pg && t.sections[pg.si]; return s ? s.blocks[id] : null;
}
// Bir sayfadaki bütün bloklar (alt başlık içleri dahil): fn(b, id, sec)
function eachBlock(t, fn) {
  // İç içe alt başlıklar (alt başlık içinde alt başlık) dahil her derinlik
  const walk = (b, id, sec, si, par) => { fn(b, id, sec, si, par); if (b.type === 'fold') (b.blocks || []).forEach((c, j) => walk(c, subId(id, j), sec, si, b)); };
  t.sections.forEach((sec, si) => sec.blocks.forEach((b, bi) => walk(b, topId(t, si, bi), sec, si, null)));
}
// Okuma kayıtları. OKU öneki bir "okuma turu"dur: önek değişince eski kayıtlar bir daha okunmaz, yani her şey okunmamış olur.
// 1.10.0'da istek üzerine baştan başlandı (eski kayıtlar öneksizdi). Önek sabit kaldıkça yeni kayıtlar silinmez.
const OKU = 'o1_';
function readSet(id) { return new Set(pref(OKU + 'read_' + id, [])); }
function markRead(id, key) { const s = readSet(id); s.add(key); setPref(OKU + 'read_' + id, [...s]); }
// Bitirilen konular {id: 'YYYY-AA-GG'} ve okuma sırası [id] (en fazla 10)
const QMAX = 10;
const finished = () => pref(OKU + 'okunan', {});
const isDone = (id) => !!finished()[id];
const queue = () => pref(OKU + 'sira', []).filter((id) => ready(meta(id)));
const setQueue = (q) => setPref(OKU + 'sira', q);
const localDate = () => { const d = new Date(), z = (n) => String(n).padStart(2, '0'); return d.getFullYear() + '-' + z(d.getMonth() + 1) + '-' + z(d.getDate()); };
const trDate = (s) => new Date(s + 'T12:00:00').toLocaleDateString('tr-TR', { day: 'numeric', month: 'long', year: 'numeric' });
function finish(id) {
  const q = queue(), inQ = q.includes(id), f = finished();
  f[id] = localDate(); setPref(OKU + 'okunan', f);
  if (inQ) setQueue(q.filter((x) => x !== id));
  toast(inQ ? 'Bitti. Okuma Sırası’ndan çıktı, Okunan Başlıklar’a eklendi.' : 'Bitti. Okunan Başlıklar’a eklendi.');
}
function unfinish(id) { const f = finished(); delete f[id]; setPref(OKU + 'okunan', f); restart(id); }
function restart(id) { setPref(OKU + 'read_' + id, []); setPref(OKU + 'sec_' + id, 0); setPref(OKU + 'scr_' + id + '_0', 0); }
function toggleQueue(id) {
  const q = queue();
  if (q.includes(id)) { setQueue(q.filter((x) => x !== id)); return toast('Okuma Sırası’ndan çıkarıldı.'); }
  if (q.length >= QMAX) return toast('Okuma Sırası dolu (' + QMAX + ' konu). Önce birini bitir ya da çıkar.');
  if (isDone(id)) restart(id); // yeniden okunacak: bölüm işaretleri baştan başlar
  setQueue(q.concat(id)); toast('Okuma Sırası’na eklendi (' + (q.length + 1) + '/' + QMAX + ').');
}
let toastT;
function toast(msg) {
  let el = $('#toast'); if (!el) { el = document.createElement('div'); el.id = 'toast'; el.setAttribute('role', 'status'); document.body.appendChild(el); }
  el.textContent = msg; el.classList.add('on'); clearTimeout(toastT); toastT = setTimeout(() => el.classList.remove('on'), 2600);
}
// Yeşil onay tiki: gönderilen PDF kaynağına göre revize edilen konular (index.json "onayli")
const tick = (m) => (m && m.onayli ? ' <span class="onay" role="img" aria-label="Onaylandı"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="10" fill="currentColor"/><path d="M7.5 12.4l3 3 6-6.4" fill="none" stroke="var(--surface)" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></span>' : '');
function clearUnread(id) { if (S.unread.delete(id)) A.setUnread(JSON.stringify([...S.unread])); }

function applyTheme() {
  const dark = S.theme === 'gece' || (S.theme === 'sistem' && matchMedia('(prefers-color-scheme: dark)').matches);
  document.body.classList.toggle('gece', dark);
  document.documentElement.style.setProperty('--scale', S.scale);
  A.setBars(dark ? '#16181B' : '#F6F2E9', dark);
}

// ---------- gezinme ----------
const cur = () => S.stack[S.stack.length - 1];
function go(view) { saveScroll(); S.stack.push(view); render(true); }
function tab(v) { saveScroll(); if (v !== 'updates') S.seenNew = null; S.stack = v === 'updates' ? [{ v: 'home' }, { v: 'updates' }] : [{ v }]; render(true); }
function back() { if (S.stack.length <= 1) return false; saveScroll(); S.stack.pop(); render(false); return true; }
function openTopic(id, page, block, q) {
  clearUnread(id);
  go({ v: 'reader', id, page: page ?? -1, block: block ?? -1, q: q || '' });
}
function saveScroll() {
  const c = cur(); if (!c) return;
  c.scroll = window.scrollY;
  if (c.v === 'reader' && c.curPage != null) setPref(OKU + 'scr_' + c.id + '_' + c.curPage, window.scrollY);
}

// ---------- uygulama güncellemesi ----------
function appUpdate() { try { const j = A.appUpdate ? A.appUpdate() : ''; return j ? JSON.parse(j) : null; } catch (e) { return null; } }
function updateBanner() {
  const u = appUpdate(); if (!u) return '';
  const st = S.upd || {};
  const busy = st.state === 'downloading' || st.state === 'installing';
  return '<div class="card" id="updbanner" style="border-color:var(--primary)"><div class="label">Yeni sürüm</div>' +
    '<div style="font-weight:600;margin-top:2px">İvedilikle ' + esc(u.versionName) + ' hazır</div>' +
    (u.notes ? '<div class="small">' + esc(u.notes) + '</div>' : '') +
    (st.state === 'downloading' ? '<div class="progress"><div style="width:' + Math.max(3, st.pct) + '%"></div></div>' : '') +
    (st.msg ? '<div class="small ' + (st.state === 'error' ? '' : 'muted') + '" style="margin:6px 0' + (st.state === 'error' ? ';color:var(--high)' : '') + '">' + esc(st.msg) + (st.state === 'downloading' && st.pct >= 0 ? ' %' + st.pct : '') + '</div>' : '') +
    '<button class="btn full" data-act="update" style="margin-top:8px" ' + (busy ? 'disabled' : '') + '>' + (busy ? 'Lütfen bekle…' : 'Güncelle') + '</button></div>';
}
function refreshBanner() { const el = $('#updbanner'); if (el) el.outerHTML = updateBanner(); }

// ---------- ekranlar ----------
function header(title, sub) {
  return '<div class="top"><h1>' + title + (sub ? '<span class="sub">' + esc(sub) + '</span>' : '') + '</h1>' +
    '<button class="icon" data-act="search" aria-label="Ara">' + icon('search') + '</button>' +
    '<button class="icon bell" data-act="updates" aria-label="Bildirimler">' + icon('bell') + (S.unread.size ? '<span class="badge">' + S.unread.size + '</span>' : '') + '</button>' +
    '<button class="icon" data-act="settings" aria-label="Ayarlar">' + icon('gear') + '</button></div>';
}
function bar(title, extra) {
  return '<div class="bar"><button class="icon" data-act="back" aria-label="Geri">' + icon('back') + '</button><div class="title">' + esc(title) + '</div>' + (extra || '') + '</div>';
}
function topicRow(m) {
  const r = ready(m);
  const rd = r ? readSet(m.id).size : 0;
  const info = r ? (m.minutes || 0) + ' dk' + (isDone(m.id) ? ' · okundu' : rd ? ' · ' + rd + ' bölüm okundu' : '') + (m.status === 'draft' && !m.onayli ? ' · taslak' : '') : '';
  return '<div class="row ' + (r ? '' : 'off') + '" ' + (r ? 'data-open="' + esc(m.id) + '"' : '') + '>' +
    '<span class="dot ' + (S.unread.has(m.id) ? '' : 'no') + '"></span>' +
    '<div class="grow"><div>' + esc(m.title) + tick(m) + '</div>' + (info ? '<div class="small muted">' + info + '</div>' : '') + '</div>' +
    (r ? '<span class="chev">' + icon('chev') + '</span>' : '<span class="small muted">yakında</span>') + '</div>';
}

function homeHeader() {
  return '<div class="top mast"><h1 class="brand">' + LOGOTYPE + '</h1><span class="nsy" aria-hidden="true">NSY</span>' +
    '<button class="icon bell" data-act="updates" aria-label="Bildirimler">' + icon('bell') + (S.unread.size ? '<span class="badge">' + S.unread.size + '</span>' : '') + '</button>' +
    '<button class="icon" data-act="settings" aria-label="Ayarlar">' + icon('gear') + '</button></div>';
}
// Günün seçkisi: tarih + "başka" sayacıyla konu ve kutu seçer (her gün değişir, aynı gün sabit kalır)
const dayNo = () => { const d = new Date(); return Math.floor((d.getTime() - d.getTimezoneOffset() * 6e4) / 864e5); };
function dailyPick(kind) {
  const off = pref('off_' + kind, 0), ms = S.index.topics.filter((m) => (m.kind || 'topic') === 'topic' && ready(m));
  if (!ms.length) return null;
  let seed = (dayNo() * 7919 + off * 104729 + (kind === 'exam' ? 0 : 31337)) >>> 0;
  for (let k = 0; k < 25; k++) {
    const m = ms[(seed + k * 7741) % ms.length], t = topic(m.id); if (!t) continue;
    const items = [];
    eachBlock(t, (b, id, sec, si) => {
      if (b.type === 'callout' && b.kind === kind) (b.items && b.items.length ? b.items : [b.text]).forEach((x) => { if (x) items.push({ x, page: pageOf(t, si), bi: id }); });
    });
    if (items.length) { const it = items[(seed >>> 3) % items.length]; return { m, text: it.x, page: it.page, bi: it.bi }; }
  }
  return null;
}
function examCard() {
  const p = dailyPick('exam'); if (!p) return '';
  const plain = p.text.replace(/\*\*/g, ''), ci = plain.indexOf(': ');
  const cloze = ci > 2 && ci < 70;
  const q = cloze ? plain.slice(0, ci) + ' nedir?' : 'Bu konuda sınavda en çok sorulan nokta ne? Önce düşün, sonra aç.';
  const a = cloze ? plain.slice(ci + 2) : plain;
  return '<div class="sech"><span>Sınavda çıkar</span><i></i><button class="btn ghost" data-act="more" data-k="exam">Başka ↻</button></div>' +
    '<div class="card hq"><div class="small muted">Günün sorusu · ' + esc(p.m.title) + '</div><div class="qq">' + rich(q, '') + '</div>' +
    '<button class="btn tonal full" data-reveal>Cevabı göster</button><div class="qa" style="display:none"><div>' + rich(cloze ? a : p.text, '') + '</div>' +
    '<button class="btn ghost" data-goto="' + esc(p.m.id) + '" data-page="' + p.page + '" data-block="' + p.bi + '">Konuda aç ›</button></div></div>';
}
// Konulardaki "Ne değişti" kutuları: tüm konulardan derlenir, ana sayfada her gün biri (Başka ↻ ile sıradaki)
function allChanges() {
  if (S.changes) return S.changes;
  const out = [];
  S.index.topics.forEach((m) => {
    if (!ready(m)) return; const t = topic(m.id); if (!t) return;
    eachBlock(t, (b, id, sec, si) => { if (b.type === 'change') out.push({ b, m, page: pageOf(t, si), bi: id }); });
  });
  out.sort((x, y) => String(y.b.date || '').localeCompare(String(x.b.date || '')));
  return (S.changes = out);
}
function changeCard() {
  const L = S.changes || []; if (!L.length) return '';
  const p = L[((dayNo() % L.length) + pref('off_change', 0)) % L.length], b = p.b;
  return '<div class="sech"><span>Ne değişti</span><i></i><button class="btn ghost" data-act="more" data-k="change">Başka ↻</button></div>' +
    '<div class="card tap hchg" data-goto="' + esc(p.m.id) + '" data-page="' + p.page + '" data-block="' + p.bi + '">' +
    '<div class="small muted">' + esc(p.m.title) + (b.date ? ' · ' + esc(b.date) : '') + '</div>' +
    '<div class="chg"><div class="old"><div class="k">Eski</div>' + rich(b.old, '') + '</div><div class="nw"><div class="k">Yeni</div>' + rich(b.new, '') + '</div></div>' +
    '<div class="small" style="color:var(--primary);font-weight:600">Konuda aç ›</div></div>';
}
function interestingCard() {
  const p = dailyPick('interesting'); if (!p) return '';
  return '<div class="sech"><span>Bu bilgi enteresan</span><i></i><button class="btn ghost" data-act="more" data-k="interesting">Başka ↻</button></div>' +
    '<div class="card hi tap" data-goto="' + esc(p.m.id) + '" data-page="' + p.page + '" data-block="' + p.bi + '"><div class="hiq">' + rich(p.text, '') + '</div>' +
    '<div class="small" style="color:var(--primary);margin-top:8px;font-weight:600">' + esc(p.m.title) + ' ›</div></div>';
}
function taptazeStrip() {
  const t = taptaze(), items = tzSorted(t).slice(0, 8);
  if (!items.length) return '';
  const today = new Date().toISOString().slice(0, 10);
  return '<div class="sech"><span>Taptaze</span><i></i><button class="btn ghost" data-act="taptaze">Tümü ›</button></div><div class="strip">' +
    items.map((it, k) => '<div class="scard" data-act="taptaze">' +
      '<div class="small muted">' + (it.date > today ? '<b class="soon">YAKINDA</b> ' : k < 3 ? '<b class="fresh">YENİ</b> ' : '') + esc(it.date) + ' · ' + esc(it.source || '') + '</div>' +
      '<div class="st">' + esc(it.title) + '</div>' + (it.summary ? '<div class="small ss">' + rich(it.summary, '') + '</div>' : '') + '</div>').join('') + '</div>';
}
// Ana sayfa "Galeriden" şeridi: her gün değişen 8 görsel, dokununca tam ekran (oradan konuya geçilir)
function galleryStrip() {
  const imgs = S.allImgs || []; if (!imgs.length) return '';
  G = []; // ana sayfada büyütülen tek grup bu şerit
  const day = dayNo(), pick = [];
  for (let k = 0; k < 8 && k < imgs.length; k++) pick.push(imgs[(day * 61 + k * 97) % imgs.length]);
  return '<div class="sech"><span>Galeriden</span><i></i><button class="btn ghost" data-act="galeri">Tümü ›</button></div><div class="strip gst">' +
    pick.map((x) => { const n = G.length; G.push({ b: x.b, go: { id: x.m.id, page: x.page, block: x.bi }, topic: x.m.title });
      return '<div class="gth" data-zoom="' + n + '"><img loading="lazy" src="' + esc(imgSrc(x.b)) + '" alt=""><div>' + esc(x.b.title || x.m.title) + '</div></div>'; }).join('') + '</div>';
}
function vHome() {
  const idx = S.index;
  let h = homeHeader();
  h += '<div class="searchbox" data-act="search">' + icon('search') + '<span>Konu, ilaç, bulgu, görsel ara</span></div>';
  h += updateBanner();
  const cnt = (k) => idx.topics.filter((t) => (t.kind || 'topic') === k && ready(t)).length;
  h += '<div class="tiles">' +
    '<button class="tile" data-tab="topics"><span class="ti">' + icon('book') + '</span><b>Konular</b><span>' + cnt('topic') + '</span></button>' +
    '<button class="tile" data-tab="drugs"><span class="ti">' + icon('pill') + '</span><b>İlaçlar</b><span>' + cnt('drug') + '</span></button>' +
    '<button class="tile" data-tab="calcs"><span class="ti">' + icon('calc') + '</span><b>Hesapla</b><span>' + calcCount() + '</span></button>' +
    '<button class="tile" data-act="galeri"><span class="ti">' + icon('image') + '</span><b>Galeri</b><span id="imgcnt">' + (S.allImgs ? S.allImgs.length : 'görseller') + '</span></button></div>';
  const lastId = pref(OKU + 'lastTopic', null), lm = lastId && meta(lastId);
  if (ready(lm) && (!isDone(lastId) || queue().includes(lastId))) {
    const t = topic(lastId);
    if (t) {
      const pages = pagesOf(t), p = Math.min(pref(OKU + 'sec_' + lastId, 0), pages.length - 1), rd = readSet(lastId).size;
      h += '<div class="card tap cont" data-open="' + esc(lastId) + '"><div class="grow"><div class="label">Kaldığın yerden devam et</div>' +
        '<div class="ct">' + esc(lm.title) + '</div>' +
        '<div class="small muted">Bölüm ' + (p + 1) + '/' + pages.length + ': ' + esc(pages[p].title) + '</div>' +
        '<div class="progress"><div style="width:' + Math.round(100 * Math.min(1, rd / pages.length)) + '%"></div></div></div>' +
        '<span class="go">' + icon('chev') + '</span></div>';
    }
  }
  h += taptazeStrip();
  h += '<div id="chgbox">' + (S.changes ? changeCard() : '') + '</div>';
  h += interestingCard();
  h += '<div id="galbox">' + galleryStrip() + '</div>';
  const q = queue(), dn = Object.keys(finished()).filter((id) => ready(meta(id))).length;
  h += '<div class="sech"><span>Okumalarım</span><i></i></div>' +
    homeRow('okunan', 'done', 'Okunan Başlıklar', dn ? dn + ' başlık bitirdin' : 'Bitirdiğin konular burada toplanır', dn) +
    homeRow('sira', 'queue', 'Okuma Sırası', q.length ? 'Sıradaki: ' + meta(q[0]).title : 'Okumak istediğin konuları sırala', q.length + '/' + QMAX);
  h += '<p class="small muted" style="padding:20px">Kişisel çalışma notlarıdır, klinik karar desteği değildir. Uygulamadan önce orijinal kılavuzu kontrol et.</p>';
  return h;
}

function homeRow(act, ic, title, sub, cnt) {
  return '<div class="card tap hrow" data-act="' + act + '"><span class="ti">' + icon(ic) + '</span><div class="grow"><b>' + title + '</b><div class="small muted ell">' + esc(sub) + '</div></div><span class="cnt">' + cnt + '</span><span class="chev">' + icon('chev') + '</span></div>';
}
const chaptersSorted = () => S.index.chapters.slice().sort((a, b) => ((a.kind === 'drug') - (b.kind === 'drug')) || a.no - b.no);
function vFinished() {
  const f = finished(), all = S.index.topics.filter((m) => ready(m) && f[m.id]);
  let h = bar('Okunan Başlıklar');
  if (!all.length) return h + '<div class="empty">Henüz bitirdiğin bir konu yok.<br>Bir konunun bütün bölümlerini okuyunca ya da son sayfada <b>Bitir ✓</b> düğmesine basınca konu buraya eklenir.</div>';
  h += '<div class="small muted" style="padding:0 20px 4px">' + all.length + ' başlık</div>';
  chaptersSorted().forEach((ch) => {
    const ts = all.filter((m) => m.chapter === ch.id); if (!ts.length) return;
    h += '<div class="card rgrp"><div class="rgh"><b>' + (ch.kind === 'drug' ? 'İlaçlar: ' : ch.no + '. ') + esc(ch.title) + '</b><span class="small muted">' + ts.length + '</span></div>' +
      ts.map((m) => '<div class="row" data-open="' + esc(m.id) + '"><div class="grow"><div>' + esc(m.title) + tick(m) + '</div><div class="small muted">' + esc(trDate(f[m.id])) + '</div></div><span class="chev">' + icon('chev') + '</span></div>').join('') + '</div>';
  });
  return h;
}
function vQueue() {
  const q = queue();
  let h = bar('Okuma Sırası', '<span class="small muted" style="padding-right:16px">' + q.length + '/' + QMAX + '</span>');
  if (!q.length) h += '<div class="empty">Okuma sıran boş.<br>En fazla ' + QMAX + ' konu ekleyebilirsin. Bitirdiğin konu buradan kendiliğinden çıkar.</div>';
  else h += '<div class="card qlist">' + q.map((id, i) => {
    const m = meta(id), rd = readSet(id).size;
    return '<div class="qrow"><div class="qmain" data-open="' + esc(id) + '"><span class="qno">' + (i + 1) + '</span><div class="grow"><div>' + esc(m.title) + tick(m) + '</div><div class="small muted">' + (m.minutes || 0) + ' dk' + (rd ? ' · ' + rd + ' bölüm okundu' : '') + '</div></div></div>' +
      '<div class="qbtn"><button class="icon" data-qmove="-1" data-id="' + esc(id) + '" aria-label="Yukarı taşı" ' + (i ? '' : 'disabled') + '>' + icon('up') + '</button>' +
      '<button class="icon" data-qmove="1" data-id="' + esc(id) + '" aria-label="Aşağı taşı" ' + (i < q.length - 1 ? '' : 'disabled') + '>' + icon('down') + '</button>' +
      '<button class="icon" data-qtoggle="' + esc(id) + '" aria-label="Sıradan çıkar">' + icon('close') + '</button></div></div>';
  }).join('') + '</div>';
  h += '<div style="margin:12px 16px"><button class="btn full" data-act="siraekle" ' + (q.length >= QMAX ? 'disabled' : '') + '>' + (q.length >= QMAX ? 'Sıra dolu' : '+ Konu ekle') + '</button></div>';
  return h;
}
function vQueueAdd() {
  return bar('Konu ekle', '<span class="small muted" id="qcnt" style="padding-right:16px"></span>') +
    '<div class="searchbox">' + icon('search') + '<input id="qa" type="text" enterkeyhint="search" autocomplete="off" placeholder="Konu ya da ilaç adı…" value="' + esc(cur().q || '') + '"></div><div id="qres"></div>';
}
function renderQueueAdd() {
  const c = cur(), n = fold((c.q || '').trim()), q = queue(), full = q.length >= QMAX;
  $('#qcnt').textContent = q.length + '/' + QMAX;
  const row = (m) => { const on = q.includes(m.id); return '<div class="row' + (on || !full ? '' : ' off') + '" data-qtoggle="' + esc(m.id) + '"><div class="grow"><div>' + esc(m.title) + tick(m) + '</div><div class="small muted">' + (m.minutes || 0) + ' dk' + (isDone(m.id) ? ' · okundu' : '') + '</div></div><span class="qadd' + (on ? ' on' : '') + '">' + (on ? 'Sırada ✓' : '+ Ekle') + '</span></div>'; };
  let h = '';
  chaptersSorted().forEach((ch) => {
    const ts = S.index.topics.filter((m) => m.chapter === ch.id && ready(m) && (!n || fold(m.title).includes(n))); if (!ts.length) return;
    const open = n || c.open === ch.id;
    h += '<div class="card rgrp"><div class="rgh"' + (n ? '' : ' data-chapter="' + esc(ch.id) + '"') + '><b>' + (ch.kind === 'drug' ? 'İlaçlar: ' : ch.no + '. ') + esc(ch.title) + '</b><span class="small muted">' + ts.length + '</span>' +
      (n ? '' : '<span class="chev" style="transform:rotate(' + (open ? 270 : 90) + 'deg)">' + icon('chev') + '</span>') + '</div>' + (open ? ts.map(row).join('') : '') + '</div>';
  });
  $('#qres').innerHTML = (full ? '<div class="small muted" style="padding:4px 24px">Sıra dolu. Yeni konu eklemek için önce birini bitir ya da çıkar.</div>' : '') + (h || '<div class="empty">Bu adla konu yok.</div>');
}

function vChapters(kind) {
  const idx = S.index, c = cur();
  const chs = idx.chapters.filter((x) => (x.kind || 'topic') === kind).sort((a, b) => a.no - b.no);
  const all = idx.topics.filter((t) => (t.kind || 'topic') === kind);
  let h = header(kind === 'drug' ? 'İlaçlar' : 'Konular', all.length + (kind === 'drug' ? ' ilaçtan ' : ' konudan ') + all.filter(ready).length + ' tanesi hazır');
  chs.forEach((ch) => {
    const ts = idx.topics.filter((t) => t.chapter === ch.id), r = ts.filter(ready).length, open = c.open === ch.id;
    h += '<div class="card tap" data-chapter="' + esc(ch.id) + '"><div style="display:flex;align-items:center;gap:8px"><div style="flex:1;min-width:0">' +
      '<div style="font-weight:600">' + (kind === 'topic' ? ch.no + '. ' : '') + esc(ch.title) + '</div>' +
      '<div class="small muted" style="white-space:nowrap;overflow:hidden;text-overflow:ellipsis">' + r + '/' + ts.length + ' hazır' + (ch.mainSources ? ' · ' + esc(ch.mainSources) : '') + '</div></div>' +
      '<span class="chev" style="transform:rotate(' + (open ? 270 : 90) + 'deg)">' + icon('chev') + '</span></div>' +
      (open ? '<div style="margin:8px -8px 0;border-top:1px solid var(--line);padding-top:4px">' + ts.sort((a, b) => ready(b) - ready(a)).map(topicRow).join('') + '</div>' : '') + '</div>';
  });
  return h;
}

function vDrugs() {
  const all = S.index.topics.filter((t) => t.kind === 'drug').slice().sort((a, b) => a.title.localeCompare(b.title, 'tr', { sensitivity: 'base' }));
  let h = header('İlaçlar', all.length + ' ilaç · A-Z'), last = '';
  h += '<div class="card dict">';
  all.forEach((m) => {
    const L = m.title.charAt(0).toLocaleUpperCase('tr');
    if (L !== last) { h += '<div class="letter">' + esc(L) + '</div>'; last = L; }
    h += topicRow(m);
  });
  return h + '</div>';
}

function allCalcs() {
  const out = [];
  S.index.topics.filter(ready).forEach((m) => {
    const t = topic(m.id); if (!t) return;
    eachBlock(t, (b, id, s, si) => { if (b.type === 'calc') out.push({ m, b, key: m.id + ':' + pageOf(t, si) + ':' + id, page: pageOf(t, si), block: id }); });
  });
  return out;
}
function vCalcs() {
  const c = cur(), calcs = allCalcs();
  let h = header('Hesaplayıcılar', calcs.length + ' skor ve doz hesaplayıcı');
  calcs.forEach((x) => {
    if (c.open === x.key) {
      h += '<div style="margin:8px 16px">' + blockHtml(x.b, null, x.key) + '<div style="display:flex"><button class="btn ghost" data-goto="' + esc(x.m.id) + '" data-page="' + x.page + '" data-block="' + x.block + '">' + esc(x.m.title) + ' sayfasına git</button><span style="flex:1"></span><button class="btn ghost" data-calcopen="">Kapat</button></div></div>';
    } else h += '<div class="card tap" data-calcopen="' + esc(x.key) + '"><div style="font-weight:600">🧮 ' + esc(x.b.title) + '</div><div class="small muted">' + esc(x.m.title) + '</div></div>';
  });
  return h;
}

let _calcCount = null;
function calcCount() { if (_calcCount == null) _calcCount = allCalcs().length; return _calcCount; }
const tzKey = (it) => { const today = new Date().toISOString().slice(0, 10); return it.date > today ? '0000' + it.date : it.date; };
function tzSorted(t) { return (t.items || []).slice().sort((a, b) => (tzKey(a) < tzKey(b) ? 1 : -1)); }
function taptaze() { try { return JSON.parse(A.read('taptaze.json') || '{"items":[]}'); } catch (e) { return { items: [] }; } }
function tzItem(it) {
  const tps = (it.topicIds || []).map(meta).filter(ready);
  return '<div class="tz"><div class="small muted">' + esc(it.date) + ' · ' + esc(it.source || '') + (it.kind === 'textbook' ? ' · textbook' : '') + '</div>' +
    '<div style="font-weight:600">' + esc(it.title) + '</div>' + (it.summary ? '<div class="small">' + rich(it.summary, '') + '</div>' : '') +
    '<div class="tzl">' + (it.url ? '<button class="btn ghost" data-url="' + esc(it.url) + '">Kaynağı aç</button>' : '') +
    tps.map((m) => '<button class="btn ghost" data-open="' + esc(m.id) + '">' + esc(m.title) + ' ›</button>').join('') + '</div></div>';
}
function taptazeCard(n) {
  const t = taptaze(), items = tzSorted(t);
  if (!items.length) return '';
  return '<div class="card tzc"><div style="display:flex;align-items:center"><div style="flex:1"><div class="label">🌱 Taptaze</div><div class="small muted">Yeni kılavuz ve textbook baskıları · ' + esc(t.updatedAt || '') + '</div></div>' +
    (items.length > n ? '<button class="btn ghost" data-act="taptaze">Tümü ›</button>' : '') + '</div>' + items.slice(0, n).map(tzItem).join('') + '</div>';
}
function vTaptaze() {
  const t = taptaze(), items = tzSorted(t);
  return bar('Taptaze') + '<div class="small muted" style="padding:0 20px 8px">Haftalık taranan yeni kılavuz ve textbook baskıları. Son tarama: ' + esc(t.updatedAt || '-') + '</div>' +
    '<div class="card tzc">' + items.map(tzItem).join('') + '</div>';
}

function syncText() {
  const t = A.lastSync(), e = A.lastSyncError();
  let s = t ? 'Son kontrol: ' + new Date(t).toLocaleString('tr-TR', { day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit' }) : 'Henüz sunucuyla eşitlenmedi';
  return e ? s + ' · ' + e : s;
}
function vUpdates() {
  // Sekmeye girmek tüm yenilikleri okundu sayar; bu ziyarette "YENİ" etiketleri yine görünür.
  if (S.unread.size) { S.seenNew = new Set(S.unread); S.unread = new Set(); A.setUnread('[]'); }
  const fresh = S.seenNew || new Set();
  let h = bar('Bildirimler') + '<div class="small muted" style="padding:0 20px 6px">' + esc(syncText()) + '</div>' + updateBanner();
  h += '<div style="display:flex;align-items:center;gap:12px;margin:4px 16px 8px"><button class="btn tonal" data-act="sync" ' + (S.syncing ? 'disabled' : '') + '>' + (S.syncing ? 'Kontrol ediliyor…' : 'Şimdi kontrol et') + '</button><span class="small">' + esc(S.syncMsg) + '</span></div>';
  const cleared = new Set(pref('clearedLog', []));
  const list = S.index.changelog.filter((c) => !cleared.has(c.id)).sort((a, b) => (a.date < b.date ? 1 : -1));
  if (list.length) h += '<div style="margin:0 16px 8px"><button class="btn ghost" data-act="clearlog">🧹 Bildirimleri temizle (' + list.length + ')</button></div>';
  if (!list.length) h += '<div class="empty">' + (cleared.size ? 'Bildirimler temizlendi. Yeni güncellemeler burada görünecek.' : 'Henüz güncelleme yok.') + '</div>';
  list.forEach((c) => {
    h += '<div class="card ' + (ready(meta(c.topicId)) ? 'tap" data-open="' + esc(c.topicId) : '') + '">' + (fresh.has(c.topicId) ? '<span class="pill new">YENİ</span> ' : '') +
      '<span class="small muted">' + esc(c.date) + '</span><div style="font-weight:600">' + esc(c.title) + '</div><div class="small">' + esc(c.note) + '</div></div>';
  });
  return h;
}

function vSettings() {
  let h = bar('Ayarlar') + updateBanner();
  h += '<div class="card"><div style="font-weight:600">Görünüm</div><div class="seg">' +
    [['sepya', 'Sepya'], ['gece', 'Gece'], ['sistem', 'Sistem']].map(([k, l]) => '<button data-theme="' + k + '" class="' + (S.theme === k ? 'on' : '') + '">' + l + '</button>').join('') +
    '</div><div class="small">Yazı boyutu: %' + Math.round(S.scale * 100) + '</div><input type="range" min="0.85" max="1.4" step="0.05" value="' + S.scale + '" data-scale></div>';
  h += '<div class="card"><label class="switch"><div style="flex:1"><div style="font-weight:600">Güncelleme bildirimleri</div><div class="small muted">Yeni veya güncellenen sayfa olduğunda haber ver</div></div><input type="checkbox" data-notif ' + (A.notifications() ? 'checked' : '') + '></label></div>';
  const def = A.defaultBaseUrl();
  h += '<div class="card"><div style="font-weight:600">İçerik sunucusu</div><div class="small muted">' + (def ? 'Varsayılan: ' + esc(def) : 'Varsayılan adres henüz yok.') + ' Boş bırakılırsa varsayılan kullanılır.</div>' +
    '<input class="field" data-url placeholder="https://…/content" value="' + esc(A.baseUrlOverride()) + '"><button class="btn" data-act="saveurl">Kaydet ve kontrol et</button>' +
    '<div class="small muted" style="margin-top:8px">' + esc(syncText()) + (S.syncMsg ? '<br>' + esc(S.syncMsg) : '') + '</div></div>';
  h += '<div class="card"><div style="font-weight:600">Hakkında</div><div class="small">İvedilikle ' + esc(A.version()) + ' · içerik ' + esc(S.index.updatedAt) + ' (v' + S.index.contentVersion + ')</div>' +
    '<p class="small muted">Özetler kılavuz, textbook ve meta-analizlerden kendi cümlelerimizle hazırlanmıştır. Ücretli kaynaklar (UpToDate vb.) yalnızca bağlantı olarak yer alır ve kendi hesabınla açılır. Uygulama şifre saklamaz.</p></div>';
  return h;
}

// ---------- arama ----------
function galleryRow(chId) {
  const n = chapterImages(chId).length; if (!n) return '';
  return '<div class="row" data-gallery="' + esc(chId) + '"><span class="gic">🖼</span><div class="grow"><div style="font-weight:600">Görsel galeri</div><div class="small muted">' + n + ' görsel: prob yerleşimi, normal ve patolojik görüntüler</div></div><span class="chev">' + icon('chev') + '</span></div>';
}
const SKIP = new Set(['credit', 'type', 'kind', 'id', 'refs', 'expr', 'level', 'mode', 'src', 'points', 'min', 'max', 'step', 'default', 'decimals', 'ordered', 'minutes']);
function flat(o) {
  if (Array.isArray(o)) return o.map(flat).join(' ');
  if (o && typeof o === 'object') return Object.keys(o).filter((k) => !SKIP.has(k)).map((k) => flat(o[k])).join(' ');
  return typeof o === 'string' ? o.replace(/\*\*/g, '') : '';
}
const BLOCK_LABEL = { image: 'Görsel', case: 'Vaka', calc: 'Hesaplayıcı', example: 'Örnek hesaplama', flow: 'Akış şeması', table: 'Tablo', change: 'Ne değişti' };
const BOX_LABEL = { interesting: 'Bu bilgi enteresan', reminder: 'Hatırlatma', exam: 'Sınavda çıkar', practice: 'Pratikte işine yarar', warning: 'Dikkat', pitfall: 'Yanıltır', pearl: 'Yanıtlar', def: 'Tanım', key: 'Ana mesaj' };
function buildSearch() {
  const E = [];
  const add = (m, page, pageTitle, block, label, text, isTitle, calc) => E.push({ m, page, pageTitle, block, label, text, f: fold(text), isTitle, calc });
  S.index.topics.forEach((m) => {
    add(m, 0, '', -1, (chapter(m.chapter) || {}).title || '', m.title, true);
    if (!ready(m)) return;
    const t = topic(m.id); if (!t) return;
    (t.summary || []).forEach((s) => add(m, 0, 'Özet', -1, '', s));
    t.sections.forEach((sec, si) => { if (!sec.ozet) add(m, pageOf(t, si), sec.title, -1, '', sec.title); });
    eachBlock(t, (b, id, sec, si, par) => {
      const pg = pageOf(t, si), where = par ? par.title : sec.title;
      if (b.type === 'fold') return add(m, pg, sec.title, id, 'Alt başlık', b.title || '');
      const tx = flat(b).trim(); if (tx) add(m, pg, where, id, b.type === 'callout' ? BOX_LABEL[b.kind] || b.title || '' : BLOCK_LABEL[b.type] || '', tx, false, b.type === 'calc' ? { key: m.id + ':' + pg + ':' + id, title: b.title || 'Hesaplayıcı' } : null);
    });
    (t.sources || []).forEach((s, i) => add(m, pagesOf(t).length - 1, 'Kaynaklar', i, 'Kaynak', [s.title, s.authors, s.journal].join(' ')));
  });
  S.searchIdx = E;
}
function search(q) {
  const n = fold(q.trim()); if (n.length < 2) return [];
  if (!S.searchIdx) buildSearch();
  const hits = [], W = terms(n).slice(1), tf = {};
  for (const e of S.searchIdx) {
    // Önce tam ifade; yoksa kelimelerin hepsi (sıra fark etmez) bu metinde ya da konunun adında geçmeli
    let at = e.f.indexOf(n); const exact = at >= 0;
    if (!exact) {
      if (!W.length) continue;
      const title = tf[e.m.id] ?? (tf[e.m.id] = fold(e.m.title)), pos = W.map((w) => e.f.indexOf(w));
      if (!pos.some((k) => k >= 0) || !W.every((w, i) => pos[i] >= 0 || title.includes(w))) continue;
      at = Math.min(...pos.filter((k) => k >= 0));
    }
    let score = (exact && W.length ? 200 : 0) + (e.isTitle ? 100 : 0) + (at === 0 || !/[a-z0-9]/.test(e.f[at - 1]) ? 10 : 0) + (ready(e.m) ? 5 : 0);
    let st = Math.max(0, at - 40); if (st > 0) { const sp = e.text.lastIndexOf(' ', st); st = sp < 0 ? st : sp + 1; }
    const en = Math.min(e.text.length, at + n.length + 90);
    hits.push({ e, score, snip: (st > 0 ? '…' : '') + e.text.slice(st, en) + (en < e.text.length ? '…' : '') });
  }
  return hits.sort((a, b) => b.score - a.score).slice(0, 600);
}
function vSearch() {
  let h = bar('Ara');
  h += '<div class="searchbox">' + icon('search') + '<input id="q" type="text" enterkeyhint="search" autocomplete="off" placeholder="Hastalık, ilaç, bulgu, skor…" value="' + esc(S.query) + '">' +
    '<button class="icon" data-act="clearq" style="width:36px;height:36px' + (S.query ? '' : ';display:none') + '">' + icon('close') + '</button></div><div id="results"></div>';
  return h;
}
function hitHtml({ e, snip }, n) {
  const r = ready(e.m);
  if (e.calc) {
    return '<div class="hit" data-calcview="' + esc(e.calc.key) + '"><div class="ht">🧮 <span style="flex:1">' + rich(e.calc.title, n) + '</span></div>' +
      '<div class="where">' + esc(e.m.title) + ' › ' + esc(e.pageTitle) + '</div><div class="snip">' + rich(snip, n) + '</div></div>';
  }
  const where = [e.pageTitle, e.label].filter(Boolean).join(' › ');
  return '<div class="hit ' + (r ? '' : 'off') + '" ' + (r ? 'data-goto="' + esc(e.m.id) + '" data-page="' + e.page + '" data-block="' + e.block + '" data-q="' + esc(n) + '"' : '') + '>' +
    '<div class="ht">' + (e.m.kind === 'drug' ? '💊' : '📖') + ' <span style="flex:1">' + rich(e.m.title, n) + tick(e.m) + '</span>' + (r ? '' : '<span class="small muted">yakında</span>') + '</div>' +
    (e.isTitle ? '<div class="small muted">' + esc(e.label) + '</div>' : '<div class="where">' + esc(where) + '</div><div class="snip">' + rich(snip, n) + '</div>') + '</div>';
}
function renderResults() {
  const box = $('#results'); if (!box) return;
  const q = S.query, n = fold(q.trim()), hits = search(q);
  S.collapsed = S.collapsed || {};
  const groups = [
    ['topic', '📖 Konular', hits.filter((x) => !x.e.calc && (x.e.m.kind || 'topic') === 'topic')],
    ['drug', '💊 İlaçlar', hits.filter((x) => !x.e.calc && x.e.m.kind === 'drug')],
    ['calc', '🧮 Hesaplayıcılar', hits.filter((x) => x.e.calc)],
  ];
  let h = '<div class="small muted" style="padding:6px 24px">' + (n.length < 2 ? 'En az 2 harf yaz. Türkçe karakter fark etmez (ı/i, ş/s, ç/c…).' : hits.length ? hits.length + ' yerde geçiyor' : 'Sonuç yok') + '</div>';
  if (n.length >= 2 && hits.length) h += '<div class="chips" style="position:static;padding-top:0">' + groups.map(([k, label, list]) =>
    '<button class="chip" data-jump="' + k + '"' + (list.length ? '' : ' disabled style="opacity:.5"') + '>' + label + ' ' + list.length + '</button>').join('') + '</div>';
  if (n.length >= 2 && hits.length) groups.forEach(([k, label, list]) => {
    const pages = new Set(list.map((x) => x.e.m.id)).size;
    const closed = !!S.collapsed[k] || !list.length;
    h += '<div class="grp" data-grp="' + k + '"><span style="flex:1">' + label + '</span><span class="cnt">' + list.length +
      (k !== 'calc' && list.length ? ' · ' + pages + ' sayfa' : '') + '</span><span class="chev" style="transform:rotate(' + (closed ? 90 : 270) + 'deg)">' + icon('chev') + '</span></div>';
    if (!closed) h += list.map((x) => hitHtml(x, n)).join('');
  });
  box.innerHTML = h;
  const cb = $('[data-act=clearq]'); if (cb) cb.style.display = q ? '' : 'none';
}

function vCalcOne(c) {
  const b = findCalc(c.key), m = meta(c.key.split(':')[0]);
  if (!b) return bar('Hesaplayıcı') + '<div class="empty">Bulunamadı.</div>';
  const [id, page, bi] = c.key.split(':');
  return bar(b.title || 'Hesaplayıcı') + '<div style="margin:8px 16px">' + blockHtml(b, topic(id), c.key) + '</div>' +
    '<div style="margin:0 8px"><button class="btn ghost" data-goto="' + esc(id) + '" data-page="' + page + '" data-block="' + bi + '">' + esc(m ? m.title : '') + ' sayfasına git ›</button></div>';
}

// ---------- okuyucu ----------
function vReader(c) {
  const t = topic(c.id);
  if (!t) return bar('Bulunamadı') + '<div class="empty">Bu sayfa henüz yok.</div>';
  const pages = pagesOf(t);
  if (c.curPage == null) c.curPage = Math.min(pages.length - 1, Math.max(0, c.page >= 0 ? c.page : pref(OKU + 'sec_' + c.id, 0)));
  const p = c.curPage, pg = pages[p];
  setPref(OKU + 'sec_' + c.id, p); setPref(OKU + 'lastTopic', c.id);
  S.highlight = c.q || '';
  const rd = readSet(c.id);
  const mt = meta(c.id), inQ = queue().includes(c.id);
  let h = bar(t.title, tick(mt) + '<button class="icon' + (inQ ? ' qin' : '') + '" data-qtoggle="' + esc(c.id) + '" aria-label="' + (inQ ? 'Okuma listesinden çıkar' : 'Okuma listesine ekle') + '">' + icon(inQ ? 'listin' : 'listadd') + '</button><button class="icon" data-act="smaller" aria-label="Küçült">' + icon('minus') + '</button><button class="icon" data-act="bigger" aria-label="Büyüt">' + icon('plus') + '</button>');
  h += '<div class="chips" id="chips">' + pages.map((x, i) => '<button class="chip ' + (i === p ? 'on' : '') + '" data-page="' + i + '">' + (rd.has(x.key) && i !== p ? '✓ ' : '') + esc(x.title) + '</button>').join('') + '</div>';
  h += '<div class="page"><div><h2>' + esc(pg.title) + '</h2>' + (pg.minutes ? '<div class="small muted">≈ ' + pg.minutes + ' dk okuma</div>' : '') + '</div>';
  if (pg.key === 'ozet') {
    h += '<button class="btn tonal full" data-qtoggle="' + esc(c.id) + '">' + (inQ ? '✓ Okuma listesinde (çıkar)' : '+ Okuma listesine ekle') + '</button>';
    if (isDone(c.id)) h += '<div class="okd"><span>✓ Bu konuyu bitirdin: ' + esc(trDate(finished()[c.id])) + '</span><button class="btn ghost" data-act="okunmadi">Okunmadı yap</button></div>';
    if (mt && mt.onayli) h += '<div class="onayli">' + tick(mt) + '<span><b>Onaylandı.</b> Gönderilen kaynağa göre revize edildi. Dozları kullanmadan önce yine de kaynakla karşılaştır.</span></div>';
    else if (t.status === 'draft' && t.reviewNote) h += '<div class="draft">✎ ' + esc(t.reviewNote) + '</div>';
    h += '<div class="small muted">Son güncelleme: ' + esc(t.updatedAt) + ' · sürüm ' + t.version + (t.mainGuideline ? '<br>Dayanak: ' + esc(t.mainGuideline) : '') + '</div>';
    h += '<ul class="b">' + t.summary.map((s) => '<li>' + rich(s) + '</li>').join('') + '</ul>';
    t.sections.forEach((s, si) => { if (s.ozet) h += '<h3 class="ozh">' + esc(s.title) + '</h3>' + blocksHtml(s.blocks, t, c, 0, (i) => 1000 * (si + 1) + i); });
    h += '<div class="toc"><div style="font-weight:600">Bu sayfada</div>' + pages.slice(1, -1).map((s, i) => '<div class="row" data-page="' + (i + 1) + '"><div class="grow">' + (rd.has(s.key) ? '✓ ' : '') + esc(s.title) + '</div><span class="small muted">' + s.minutes + ' dk</span></div>').join('') + '</div>';
  } else if (pg.key === 'kaynaklar') {
    t.sources.forEach((s, i) => { h += '<div data-b="' + i + '">' + sourceHtml(s) + '</div>'; });
    h += '<p class="small muted">Kişisel çalışma notlarıdır, klinik karar desteği değildir. Uygulamadan önce orijinal kılavuzu kontrol et.</p>';
  } else {
    h += blocksHtml(t.sections[pg.si].blocks, t, c, p, (i) => i);
  }
  h += '</div>';
  h += '<div class="navbar"><button class="btn tonal" data-act="prev" ' + (p === 0 ? 'disabled' : '') + '>‹ Önceki</button><span class="count">' + (p + 1) + '/' + pages.length + '</span><button class="btn" data-act="next">' + (p < pages.length - 1 ? 'Sonraki ›' : 'Bitir ✓') + '</button></div>';
  return h;
}
// Blok listesi: ardışık görseller galeri, ardışık alt başlıklar numaralı açılır liste olur.
function blocksHtml(bl, t, c, p, idOf) {
  let h = '', no = 0;
  for (let i = 0; i < bl.length; i++) {
    const b = bl[i], id = idOf(i);
    if (b.type === 'image') {
      let j = i; while (j < bl.length && bl[j].type === 'image') j++;
      h += galleryHtml(bl.slice(i, j).map((x, k) => ({ b: x, bi: idOf(i + k) })));
      i = j - 1; no = 0; continue;
    }
    if (b.type === 'fold') {
      no++;
      const fk = c.id + ':' + id, open = S.openFolds.has(fk);
      h += '<details class="fold" data-b="' + id + '" data-fold="' + esc(fk) + '"' + (open ? ' open' : '') + '><summary><span class="fno">' + no + '</span><span class="fti">' + rich(b.title) +
        (b.sub ? '<span class="fsub">' + rich(b.sub) + '</span>' : '') + '</span><span class="fch">' + icon('chev') + '</span></summary><div class="fbody">' +
        blocksHtml(b.blocks || [], t, c, p, (j) => subId(id, j)) + '</div></details>';
      continue;
    }
    no = 0;
    h += '<div data-b="' + id + '">' + blockHtml(b, t, c.id + ':' + p + ':' + id) + '</div>';
  }
  return h;
}
function setPage(n) {
  const c = cur(); saveScroll();
  c.curPage = n; c.jump = null; c.scroll = pref(OKU + 'scr_' + c.id + '_' + n, 0);
  render(false);
}

function refs(b, t) {
  if (!b.refs || !t) return '';
  const names = b.refs.map((r) => { const s = (t.sources || []).find((x) => x.id === r); if (!s) return null; const a = (s.authors || '').split(',')[0].replace(/ et al\.?/, '').trim(); return a && s.year ? a + ' ' + s.year : s.title.slice(0, 30); }).filter(Boolean);
  return names.length ? '<div class="refs">Kaynak: ' + esc(names.join(', ')) + '</div>' : '';
}
function list(items, ordered) { const tg = ordered ? 'ol' : 'ul'; return '<' + tg + ' class="b">' + (typeof items === 'string' ? [items] : items || []).map((x) => '<li>' + rich(x) + '</li>').join('') + '</' + tg + '>'; }

function blockHtml(b, t, key) {
  switch (b.type) {
    case 'p': return '<p>' + rich(b.text) + '</p>' + refs(b, t);
    case 'list': return list(b.items, b.ordered) + refs(b, t);
    case 'table': {
      const hd = b.headers || [], rows = b.rows || [];
      let h = '<div class="tbl">';
      if (hd.length <= 2) {
        h += '<div class="tr th">' + hd.map((x, i) => '<div class="c' + Math.min(i, 1) + '" style="font-weight:600">' + esc(x) + '</div>').join('') + '</div>';
        rows.forEach((r) => { h += '<div class="tr">' + r.map((x, i) => '<div class="c' + Math.min(i, 1) + '">' + rich(x) + '</div>').join('') + '</div>'; });
      } else rows.forEach((r) => { h += '<div class="stack"><div class="t">' + rich(r[0]) + '</div>' + r.slice(1).map((x, i) => '<div><span class="k">' + esc(hd[i + 1] || '') + ': </span>' + rich(x) + '</div>').join('') + '</div>'; });
      return h + '</div>' + refs(b, t);
    }
    case 'callout': {
      const lab = { interesting: '💡 Bu bilgi enteresan', reminder: '📌 Hatırlatma', exam: '🎯 Sınavda çıkar', practice: '🩺 Pratikte işine yarar', warning: '⚠️ Dikkat', pitfall: '⚠️ Yanıltır', pearl: '✅ Yanıtlar' }[b.kind] || '';
      const tone = { kirmizi: '#E8112D', turuncu: '#E8772E', sari: '#C9A227', yesil: '#3E9B5F', mavi: '#2F7FB8', mor: '#7A5BB5' }[b.tone] || '';
      return '<div class="box ' + esc(b.kind || 'warning') + '"' + (tone ? ' style="--tone:' + tone + '"' : '') + '>' + (b.tag ? '<div class="tag">' + esc(b.tag) + '</div>' : '') + '<div class="bt">' + esc(b.title || lab) + '</div>' + (b.text ? '<div>' + rich(b.text) + '</div>' : '') + (b.items ? list(b.items) : '') + '</div>' + refs(b, t);
    }
    case 'flow': {
      let h = '<div class="flow"><div class="ft">🧭 ' + esc(b.title || 'Akış') + '</div>';
      (b.steps || []).forEach((s, i) => {
        if (i) h += '<div class="arrow">↓</div>';
        h += '<div class="st ' + esc(s.kind || 'step') + '">' + (s.kind === 'decision' ? '◆ ' : '') + rich(s.text) +
          (s.kind === 'decision' ? '<div class="br"><div><span class="yes">Evet</span><br>' + rich(s.yes) + '</div><div><span class="no">Hayır</span><br>' + rich(s.no) + '</div></div>' : '') + '</div>';
      });
      return h + '</div>' + refs(b, t);
    }
    case 'calc': return calcHtml(b, key);
    case 'example':
      return '<div class="ex"><div class="et">✏️ ' + esc(b.title || 'Örnek hesaplama') + '</div>' + (b.text ? '<p>' + rich(b.text) + '</p>' : '') + list(b.steps, true) + (b.result ? '<div class="result"><b>Sonuç:</b> ' + rich(b.result) + '</div>' : '') + '</div>';
    case 'case': {
      const open = S.highlight && terms(S.highlight).some((w) => fold(b.answer || '').includes(w));
      return '<div class="case"><div class="et">🚑 ' + esc(b.title || 'Vaka') + '</div><p>' + rich(b.text) + '</p><p class="q"><b>Soru:</b> ' + rich(b.question) + '</p>' +
        '<button class="btn tonal full" data-reveal ' + (open ? 'style="display:none"' : '') + '>Cevabı göster</button><div class="ans" ' + (open ? '' : 'style="display:none"') + '>' + rich(b.answer) + '</div></div>';
    }
    case 'change':
      return '<div class="chg"><div class="small muted">' + esc(b.date) + '</div><div class="old"><div class="k">Eski</div>' + rich(b.old) + '</div><div class="nw"><div class="k">Yeni</div>' + rich(b.new) + '</div>' + refs(b, t) + '</div>';
    case 'image': return galleryHtml([{ b, bi: -1 }]);
    default: return b.text ? '<p>' + rich(b.text) + '</p>' : '';
  }
}

// ---------- görsel galeri ve büyütme ----------
const imgSrc = (b) => (/^https?:/.test(b.src) ? b.src : A.imageUrl(b.src));
let G = [];  // ekrandaki görsellerin listesi (büyütme ekranı bunlar arasında kaydırır)
function capHtml(b, hl) {
  return (b.title ? '<div class="gt">' + rich(b.title, hl) + '</div>' : '') + (b.caption ? '<div class="gc">' + rich(b.caption, hl) + '</div>' : '') +
    (b.credit ? '<div class="gcr">' + esc(b.credit) + '</div>' : '');
}
function galleryHtml(items) {
  const one = items.length === 1;
  let h = '<div class="gal' + (one ? ' one' : '') + '"><div class="gtrack">';
  items.forEach(({ b, bi }, k) => {
    const n = G.length; G.push({ b });
    h += '<figure class="gslide"' + (bi >= 0 ? ' data-b="' + bi + '"' : '') + '><div class="gimg" data-zoom="' + n + '"><img loading="lazy" src="' + esc(imgSrc(b)) + '" alt="' + esc(b.title || b.caption || '') + '">' +
      '<span class="gzoom">⤢</span></div><figcaption>' + (one ? '' : '<span class="gnum">' + (k + 1) + '/' + items.length + '</span>') + capHtml(b) + '</figcaption></figure>';
  });
  h += '</div>' + (one ? '' : '<div class="gdots">' + items.map((x, k) => '<i class="' + (k ? '' : 'on') + '"></i>').join('') + '</div>') + '</div>';
  return h;
}
function galleryDots(track) {
  const gal = track.parentElement, dots = gal.querySelectorAll('.gdots i'); if (!dots.length) return;
  const w = track.firstElementChild ? track.firstElementChild.getBoundingClientRect().width : 1;
  const k = Math.round(track.scrollLeft / (w + 10));
  dots.forEach((d, i) => d.classList.toggle('on', i === k));
}
document.addEventListener('scroll', (ev) => { const t = ev.target; if (t.classList && t.classList.contains('gtrack')) galleryDots(t); }, true);

// Bölüm galerisi: bir bölümdeki bütün konuların görselleri
function chapterImages(chId) {
  const out = [];
  S.index.topics.filter((m) => m.chapter === chId && ready(m)).forEach((m) => {
    const t = topic(m.id); if (!t) return;
    eachBlock(t, (b, id, sec, si) => { if (b.type === 'image') out.push({ b, m, page: pageOf(t, si), bi: id }); });
  });
  return out;
}
function allImages() {
  if (S.allImgs) return S.allImgs;
  const out = [];
  S.index.chapters.slice().sort((a, b) => ((a.kind === 'drug') - (b.kind === 'drug')) || a.no - b.no).forEach((ch) => {
    chapterImages(ch.id).forEach((x) => { x.ch = ch.title; x.f = fold([x.b.title, x.b.caption, x.m.title, ch.title].join(' ').replace(/\*\*/g, '')); out.push(x); });
  });
  return (S.allImgs = out);
}
function vGalleryAll() {
  return (S.stack.length > 1 ? bar('Galeri') : header('Galeri')) + '<div class="searchbox">' + icon('search') + '<input id="gq" type="text" enterkeyhint="search" autocomplete="off" placeholder="Görsellerde ara: EF, B çizgisi, FAST…" value="' + esc(S.gq || '') + '">' +
    '<button class="icon" data-act="cleargq" style="width:36px;height:36px' + (S.gq ? '' : ';display:none') + '">' + icon('close') + '</button></div><div id="gres"></div>';
}
function renderGallery() {
  const q = (S.gq || '').trim(), terms = fold(q).split(/\s+/).filter(Boolean);
  // Kısa terimler (EF, KY, B) önce tam kelime aranır; sonuç yoksa kelime başı eşleşmesine düşülür.
  const rx = (whole) => terms.map((w) => new RegExp('(^|[^a-z0-9])' + w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + (whole && w.length <= 3 ? '([^a-z0-9]|$)' : '')));
  const pick = (res) => allImages().filter((x) => res.every((r) => r.test(x.f)));
  let list = pick(rx(true)); if (!list.length && terms.length) list = pick(rx(false));
  const cb = $('[data-act=cleargq]'); if (cb) cb.style.display = q ? '' : 'none';
  G = [];
  let h = '<div class="small muted" style="margin:2px 20px 6px">' + (q ? list.length + ' görsel bulundu' : list.length + ' görsel · dokun, büyüt, kaydır, konuya geç') + '</div>';
  let last = null;
  list.forEach((x) => {
    const grp = q ? '' : x.ch;
    if (last === null || grp !== last) { if (last !== null) h += '</div>'; h += (grp ? '<div class="h2">' + esc(grp) + '</div>' : '') + '<div class="ggrid">'; last = grp; }
    const n = G.length; G.push({ b: x.b, go: { id: x.m.id, page: x.page, block: x.bi }, topic: x.m.title });
    h += '<div class="gcell" data-zoom="' + n + '"><img loading="lazy" src="' + esc(imgSrc(x.b)) + '" alt=""><div>' + rich(x.b.title || x.b.caption || '', terms[0] || '') + '<span class="gtp">' + esc(x.m.title) + '</span></div></div>';
  });
  if (last !== null) h += '</div>';
  if (!list.length) h += '<div class="empty">' + (q ? '"' + esc(q) + '" ile eşleşen görsel yok.' : 'Henüz görsel yok.') + '</div>';
  $('#gres').innerHTML = h;
}
function vGallery(c) {
  if (!c.ch) return vGalleryAll();
  const ch = chapter(c.ch), list = chapterImages(c.ch);
  let h = bar((ch ? ch.title : '') + ': görseller');
  G = [];
  let last = null;
  h += '<div class="small muted" style="margin:0 20px 6px">' + list.length + ' görsel · dokun, büyüt, kaydır</div>';
  list.forEach((x) => {
    if (x.m.id !== last) { if (last) h += '</div>'; h += '<div class="h2">' + esc(x.m.title) + '</div><div class="ggrid">'; last = x.m.id; }
    const n = G.length; G.push({ b: x.b, go: { id: x.m.id, page: x.page, block: x.bi }, topic: x.m.title });
    h += '<div class="gcell" data-zoom="' + n + '"><img loading="lazy" src="' + esc(imgSrc(x.b)) + '" alt=""><div>' + esc(x.b.title || x.b.caption || '') + '</div></div>';
  });
  if (last) h += '</div>';
  if (!list.length) h += '<div class="empty">Bu bölümde henüz görsel yok.</div>';
  return h;
}

// Tam ekran büyütme: yatay kaydırma + iki parmakla / çift dokunuşla yakınlaştırma
const LB = { open: false, i: 0, z: 1, x: 0, y: 0 };
function lbOpen(i) {
  let el = $('#lb');
  if (!el) { el = document.createElement('div'); el.id = 'lb'; document.body.appendChild(el); }
  el.innerHTML = '<div class="lbtrack">' + G.map((g, k) => '<div class="lbs"><img src="' + esc(imgSrc(g.b)) + '" alt="" draggable="false"></div>').join('') + '</div>' +
    '<button class="icon lbx" data-lb="close" aria-label="Kapat">' + icon('close') + '</button><div class="lbbar"></div>';
  el.style.display = 'block'; document.body.classList.add('lbon');
  LB.open = true; LB.i = i; lbReset();
  const tr = $('.lbtrack', el);
  tr.scrollLeft = i * tr.clientWidth;
  lbBar();
  tr.addEventListener('scroll', () => { const k = Math.round(tr.scrollLeft / tr.clientWidth); if (k !== LB.i) { lbReset(); LB.i = k; lbBar(); } }, { passive: true });
  A.setBars && A.setBars('#000000', true);
}
function lbClose() { const el = $('#lb'); if (el) { el.style.display = 'none'; el.innerHTML = ''; } document.body.classList.remove('lbon'); LB.open = false; applyTheme(); }
function lbBar() {
  const g = G[LB.i]; if (!g) return;
  $('#lb .lbbar').innerHTML = '<div class="lbn">' + (LB.i + 1) + ' / ' + G.length + (g.topic ? ' · ' + esc(g.topic) : '') + '</div>' + capHtml(g.b, '') +
    (g.go ? '<button class="btn tonal" data-lbgo="' + LB.i + '" style="margin-top:8px">Konuda aç ›</button>' : '');
}
function lbImg() { const s = document.querySelectorAll('#lb .lbs img')[LB.i]; return s; }
function lbApply() {
  const im = lbImg(); if (!im) return;
  im.style.transform = 'translate(' + LB.x + 'px,' + LB.y + 'px) scale(' + LB.z + ')';
  $('#lb .lbtrack').style.overflowX = LB.z > 1.01 ? 'hidden' : 'auto';
  $('#lb').classList.toggle('zoomed', LB.z > 1.01);
}
function lbReset() { const im = lbImg(); LB.z = 1; LB.x = 0; LB.y = 0; if (im) lbApply(); document.querySelectorAll('#lb .lbs img').forEach((x) => { x.style.transform = ''; }); }
function lbClamp() {
  const im = lbImg(); if (!im) return;
  const w = im.clientWidth, h = im.clientHeight, mx = Math.max(0, (w * LB.z - w) / 2), my = Math.max(0, (h * LB.z - h) / 2);
  LB.x = Math.max(-mx, Math.min(mx, LB.x)); LB.y = Math.max(-my, Math.min(my, LB.y));
}
(function () {
  let t0 = null, lastTap = 0;
  const dist = (a, b) => Math.hypot(a.clientX - b.clientX, a.clientY - b.clientY);
  document.addEventListener('touchstart', (e) => {
    if (!LB.open || !e.target.closest('#lb .lbs')) return;
    if (e.touches.length === 2) { t0 = { d: dist(e.touches[0], e.touches[1]), z: LB.z, x: LB.x, y: LB.y, mx: (e.touches[0].clientX + e.touches[1].clientX) / 2, my: (e.touches[0].clientY + e.touches[1].clientY) / 2 }; e.preventDefault(); }
    else if (e.touches.length === 1) {
      const now = Date.now(), p = e.touches[0];
      if (now - lastTap < 300) {  // çift dokunuş
        const im = lbImg(), r = im.getBoundingClientRect();
        if (LB.z > 1.01) { LB.z = 1; LB.x = 0; LB.y = 0; }
        else { LB.z = 2.5; LB.x = (r.left + r.width / 2 - p.clientX) * 1.5; LB.y = (r.top + r.height / 2 - p.clientY) * 1.5; lbClamp(); }
        lbApply(); e.preventDefault(); lastTap = 0; return;
      }
      lastTap = now;
      if (LB.z > 1.01) t0 = { pan: true, sx: p.clientX, sy: p.clientY, x: LB.x, y: LB.y };
    }
  }, { passive: false });
  document.addEventListener('touchmove', (e) => {
    if (!LB.open || !t0) return;
    if (t0.pan && e.touches.length === 1) { LB.x = t0.x + e.touches[0].clientX - t0.sx; LB.y = t0.y + e.touches[0].clientY - t0.sy; lbClamp(); lbApply(); e.preventDefault(); return; }
    if (e.touches.length === 2 && t0.d) {
      const z = Math.max(1, Math.min(5, t0.z * dist(e.touches[0], e.touches[1]) / t0.d));
      const mx = (e.touches[0].clientX + e.touches[1].clientX) / 2, my = (e.touches[0].clientY + e.touches[1].clientY) / 2;
      LB.x = t0.x * z / t0.z + (mx - t0.mx); LB.y = t0.y * z / t0.z + (my - t0.my); LB.z = z;
      lbClamp(); lbApply(); e.preventDefault();
    }
  }, { passive: false });
  document.addEventListener('touchend', (e) => { if (!LB.open) return; if (e.touches.length === 0) { t0 = null; if (LB.z <= 1.01) { LB.z = 1; LB.x = 0; LB.y = 0; lbApply(); } } }, { passive: true });
})();

function sourceHtml(s) {
  const lic = { 'open-commercial': ['open', 'Açık lisans (CC BY)'], 'open-nc': ['open', 'Açık, ticari olmayan'], 'free-copyright': ['free', 'Ücretsiz okunur, telifli'], paid: ['paid', 'Ücretli / abonelik'] }[s.license] || ['free', s.license || ''];
  return '<div class="card src" style="margin:0"><div style="font-weight:600">' + rich(s.title) + '</div>' +
    (s.authors ? '<div class="small muted">' + rich(s.authors) + '</div>' : '') + (s.journal ? '<div class="small muted">' + rich(s.journal) + '</div>' : '') +
    '<div style="display:flex;align-items:center;gap:8px;margin-top:10px"><span class="lic ' + lic[0] + '">' + esc(lic[1]) + '</span><span style="flex:1"></span>' +
    (s.url ? '<button class="btn" data-url="' + esc(s.url) + '">Orijinali aç</button>' : '') + '</div></div>';
}

// ---------- hesaplayıcılar ----------
/** Güvenli formül değerlendirici: sayılar, değişkenler, + - * / ( ), karşılaştırma, ?: ve min/max/round/abs/sqrt/pow. */
function evalExpr(src, vars) {
  let i = 0;
  const sk = () => { while (i < src.length && /\s/.test(src[i])) i++; };
  const eat = (t) => { sk(); if (src.startsWith(t, i)) { i += t.length; return true; } return false; };
  const tern = () => { const c = cmp(); if (eat('?')) { const a = tern(); if (!eat(':')) throw 0; const b = tern(); return c ? a : b; } return c; };
  const cmp = () => { let l = add(); for (;;) { if (eat('<=')) l = +(l <= add()); else if (eat('>=')) l = +(l >= add()); else if (eat('<')) l = +(l < add()); else if (eat('>')) l = +(l > add()); else if (eat('==')) l = +(l == add()); else return l; } };
  const add = () => { let l = mul(); for (;;) { if (eat('+')) l += mul(); else if (eat('-')) l -= mul(); else return l; } };
  const mul = () => { let l = un(); for (;;) { if (eat('*')) l *= un(); else if (eat('/')) l /= un(); else return l; } };
  const un = () => (eat('-') ? -un() : prim());
  const F = { min: Math.min, max: Math.max, round: Math.round, abs: Math.abs, sqrt: Math.sqrt, pow: Math.pow };
  const prim = () => {
    sk();
    if (eat('(')) { const v = tern(); if (!eat(')')) throw 0; return v; }
    const m = /^[0-9.]+/.exec(src.slice(i)); if (m) { i += m[0].length; return parseFloat(m[0]); }
    const id = /^[A-Za-z_][A-Za-z0-9_]*/.exec(src.slice(i)); if (!id) throw 0; i += id[0].length;
    if (eat('(')) { const args = []; if (!eat(')')) { do args.push(tern()); while (eat(',')); if (!eat(')')) throw 0; } if (!F[id[0]]) throw 0; return F[id[0]](...args); }
    if (!(id[0] in vars)) throw 0; return vars[id[0]];
  };
  const v = tern(); sk(); if (i < src.length) throw 0; return v;
}
const calcState = {};
function calcHtml(b, key) {
  let h = '<div class="calc" data-calc="' + esc(key) + '"><div class="ct">🧮 ' + esc(b.title) + '</div>';
  if (b.mode === 'formula') {
    const st = calcState[key] || (calcState[key] = Object.fromEntries((b.inputs || []).map((x) => [x.id, String(x.default ?? 0).replace('.', ',')])));
    (b.inputs || []).forEach((x) => {
      h += '<div class="inp"><div class="nm">' + esc(x.label) + '<span class="u">' + esc(x.unit || '') + '</span></div><button data-step="-1" data-in="' + esc(x.id) + '">−</button>' +
        '<input inputmode="decimal" data-in="' + esc(x.id) + '" value="' + esc(st[x.id]) + '"><button data-step="1" data-in="' + esc(x.id) + '">+</button></div>';
    });
    h += '<div class="res" data-out></div>';
  } else if (b.mode === 'pick') {
    const st = calcState[key] || (calcState[key] = {});
    (b.groups || []).forEach((g, gi) => {
      h += '<div class="pgrp"><div class="gl">' + rich(g.label) + '</div>' + (g.options || []).map((o, oi) =>
        '<button class="opt ' + (st[gi] === oi ? 'on' : '') + '" data-pick="' + gi + ':' + oi + '"><span>' + rich(o.label) + '</span><span class="pt">' + num(o.points, o.points % 1 ? 1 : 0) + '</span></button>').join('') + '</div>';
    });
    h += '<div class="res" data-out></div>';
  } else {
    const st = calcState[key] || (calcState[key] = {});
    (b.items || []).forEach((x, i) => {
      h += '<label class="it ' + (st[i] ? 'on' : '') + '"><input type="checkbox" data-item="' + i + '" ' + (st[i] ? 'checked' : '') + '><span>' + rich(x.label) + '</span><span class="pt">+' + num(x.points ?? 1, (x.points ?? 1) % 1 ? 1 : 0) + '</span></label>';
    });
    h += '<div class="res" data-out></div>';
  }
  if (b.note) h += '<div class="note">' + rich(b.note) + '</div>';
  return h + '</div>';
}
function findCalc(key) {
  const [id, p, bi] = key.split(':'); return blockAt(topic(id), +p, +bi);
}
function updateCalc(el) {
  const key = el.dataset.calc, b = findCalc(key); if (!b) return;
  const out = $('[data-out]', el), st = calcState[key];
  if (b.mode === 'formula') {
    const vars = {}; (b.inputs || []).forEach((x) => { vars[x.id] = parseNum(st[x.id]); });
    out.innerHTML = (b.outputs || []).map((o) => { let v; try { v = evalExpr(o.expr, vars); } catch (e) { v = NaN; } return '<div class="out"><span class="nm">' + esc(o.label) + '</span><span class="v">' + num(v, o.decimals ?? 1) + '</span><span>' + esc(o.unit || '') + '</span></div>'; }).join('');
  } else if (b.mode === 'pick') {
    const gs = b.groups || []; let tot = 0, n = 0;
    gs.forEach((g, gi) => { if (st[gi] !== undefined) { tot += g.options[st[gi]].points; n++; } });
    const band = n ? (b.bands || []).find((x) => tot >= (x.min ?? -Infinity) && tot <= (x.max ?? Infinity)) : null;
    out.innerHTML = '<div style="display:flex;align-items:center"><span class="big" style="flex:1">Toplam: ' + num(tot, tot % 1 ? 1 : 0) + '</span><button class="btn ghost" data-reset>Sıfırla</button></div>' +
      '<div class="small muted">' + n + '/' + gs.length + ' madde seçildi' + (n < gs.length ? ' · seçilmeyen 0 sayılır' : '') + '</div>' +
      (band ? '<div class="lv-' + esc(band.level || '') + '">' + esc(band.label) + '</div>' + (band.note ? '<div class="small">' + esc(band.note) + '</div>' : '') : '');
  } else {
    const items = b.items || []; let tot = 0; items.forEach((x, i) => { if (st[i]) tot += x.points ?? 1; });
    const band = (b.bands || []).find((x) => tot >= (x.min ?? -Infinity) && tot <= (x.max ?? Infinity));
    out.innerHTML = '<div style="display:flex;align-items:center"><span class="big" style="flex:1">Toplam: ' + num(tot, tot % 1 ? 1 : 0) + '</span><button class="btn ghost" data-reset>Sıfırla</button></div>' +
      (band ? '<div class="lv-' + esc(band.level || '') + '">' + esc(band.label) + '</div>' + (band.note ? '<div class="small">' + esc(band.note) + '</div>' : '') : '');
  }
}

// ---------- çizim ----------
function render(fresh) {
  const c = cur();
  document.body.classList.toggle('reader', c.v === 'reader');
  if (c.v !== 'reader') S.highlight = '';
  G = [];
  const html = { gallery: () => vGallery(c), home: vHome, topics: () => vChapters('topic'), drugs: vDrugs, calcs: vCalcs, updates: vUpdates, search: vSearch, okunan: vFinished, sira: vQueue, siraekle: vQueueAdd, settings: vSettings, calc: () => vCalcOne(c), taptaze: vTaptaze, reader: () => vReader(c) }[c.v]();
  $('#app').innerHTML = html;
  renderTabs();
  document.querySelectorAll('[data-calc]').forEach(updateCalc);
  if (c.v === 'gallery' && !c.ch) {
    renderGallery();
    const q = $('#gq');
    q.addEventListener('input', () => { S.gq = q.value; renderGallery(); });
  }
  if (c.v === 'home' && !S.changes) setTimeout(() => { allChanges(); const el = $('#chgbox'); if (el) el.innerHTML = changeCard(); }, 250);
  if (c.v === 'home' && !S.allImgs) setTimeout(() => { const n = allImages().length, el = $('#imgcnt'); if (el) el.textContent = n; const gb = $('#galbox'); if (gb) gb.innerHTML = galleryStrip(); }, 400);
  if (c.v === 'siraekle') {
    renderQueueAdd();
    const q = $('#qa'); q.addEventListener('input', () => { c.q = q.value; renderQueueAdd(); });
  }
  if (c.v === 'search') {
    renderResults();
    const q = $('#q'); if (fresh) setTimeout(() => q.focus(), 50);
    q.addEventListener('input', () => { S.query = q.value; renderResults(); });
  }
  if (c.v === 'reader') {
    const chips = $('#chips .chip.on'); if (chips) chips.scrollIntoView({ inline: 'center', block: 'nearest' });
    if (c.jump !== null && c.block >= 0 && c.page === c.curPage) {
      const el = document.querySelector('[data-b="' + c.block + '"]');
      c.jump = null;
      if (el) { let d = el.closest('details.fold'); while (d) { d.open = true; S.openFolds.add(d.dataset.fold); d = d.parentElement.closest('details.fold'); } }
      if (el && el.classList.contains('gslide')) { const tr = el.parentElement; tr.scrollLeft = el.offsetLeft - tr.offsetLeft; }
      if (el) { requestAnimationFrame(() => { window.scrollTo(0, el.getBoundingClientRect().top + window.scrollY - 120); }); return; }
    }
    if (fresh && c.page >= 0) { window.scrollTo(0, 0); return; }
    if (fresh) { window.scrollTo(0, pref(OKU + 'scr_' + c.id + '_' + c.curPage, 0)); return; }
  }
  window.scrollTo(0, fresh ? 0 : c.scroll || 0);
}
function renderTabs() {
  const root = S.stack[0].v;
  // Arrest koçu taslağı: ortada büyük yuvarlak Arrest butonu; Galeri ana sayfadaki kutudan açılır
  const T = [['home', 'Ana sayfa', 'home'], ['topics', 'Konular', 'book'], null, ['drugs', 'İlaçlar', 'pill'], ['calcs', 'Hesapla', 'calc']];
  $('#tabs').innerHTML = T.map((x) => x ? '<button data-tab="' + x[0] + '" class="' + (root === x[0] ? 'on' : '') + '"><span class="ic">' + icon(x[2]) + '</span>' + x[1] + '</button>'
    : '<button data-act="arrest" class="arrest-tab' + (window.Arrest && Arrest.live() ? ' live' : '') + '" aria-label="Arrest"><span class="ic">' + icon('arrest') + '</span>ARREST</button>').join('');
  const bl = $('.bell'); if (bl) { const n = S.unread.size, bd = bl.querySelector('.badge'); if (n && !bd) bl.insertAdjacentHTML('beforeend', '<span class="badge">' + n + '</span>'); else if (bd) { if (n) bd.textContent = n; else bd.remove(); } }
}

// ---------- olaylar ----------
document.addEventListener('click', (ev) => {
  const z = ev.target.closest('[data-zoom],[data-lb],[data-lbgo],[data-gallery]');
  if (z) {
    if (z.dataset.lb === 'close') return lbClose();
    if (z.dataset.lbgo !== undefined) { const g = G[+z.dataset.lbgo]; lbClose(); return openTopic(g.go.id, g.go.page, g.go.block); }
    if (z.dataset.gallery) return go({ v: 'gallery', ch: z.dataset.gallery });
    return lbOpen(+z.dataset.zoom);
  }
  if (LB.open) return;
  const el = ev.target.closest('[data-qmove],[data-qtoggle],[data-pick],[data-jump],[data-grp],[data-calcview],[data-act],[data-open],[data-goto],[data-tab],[data-chapter],[data-page],[data-url],[data-theme],[data-calcopen],[data-step],[data-reset],[data-reveal]');
  if (!el) return;
  const d = el.dataset, c = cur();
  if (d.tab) return tab(d.tab);
  if (d.qmove) {
    const q = queue(), i = q.indexOf(d.id), j = i + +d.qmove; if (i < 0 || j < 0 || j >= q.length) return;
    [q[i], q[j]] = [q[j], q[i]]; setQueue(q); saveScroll(); return render(false);
  }
  if (d.qtoggle) { toggleQueue(d.qtoggle); if (c.v === 'siraekle') return renderQueueAdd(); saveScroll(); return render(false); }
  if (d.pick) {
    const calc = el.closest('[data-calc]'), st = calcState[calc.dataset.calc], [gi, oi] = d.pick.split(':').map(Number);
    if (st[gi] === oi) delete st[gi]; else st[gi] = oi;
    el.parentElement.querySelectorAll('.opt').forEach((x, i) => x.classList.toggle('on', st[gi] === i));
    return updateCalc(calc);
  }
  if (d.grp) { S.collapsed = S.collapsed || {}; S.collapsed[d.grp] = !S.collapsed[d.grp]; return renderResults(); }
  if (d.calcview) return go({ v: 'calc', key: d.calcview });
  if (d.jump) { S.collapsed[d.jump] = false; renderResults(); const g = document.querySelector('[data-grp="' + d.jump + '"]'); if (g) window.scrollTo(0, g.getBoundingClientRect().top + window.scrollY - 70); return; }
  if (d.url) { ev.stopPropagation(); return A.openUrl(d.url); }
  if (d.open) return openTopic(d.open);
  if (d.goto) return openTopic(d.goto, +d.page, +d.block, d.q || '');
  if ('reveal' in d) { el.style.display = 'none'; el.nextElementSibling.style.display = ''; return; }
  if (d.step) {
    const calc = el.closest('[data-calc]'), b = findCalc(calc.dataset.calc), inp = (b.inputs || []).find((x) => x.id === d.in);
    const st = calcState[calc.dataset.calc];
    let v = parseNum(st[d.in]); if (isNaN(v)) v = inp.default || 0;
    v = Math.min(inp.max ?? 1e9, Math.max(inp.min ?? 0, Math.round((v + (+d.step) * (inp.step || 1)) * 1000) / 1000));
    st[d.in] = String(v).replace('.', ','); $('input[data-in="' + d.in + '"]', calc).value = st[d.in];
    return updateCalc(calc);
  }
  if ('reset' in d) { const calc = el.closest('[data-calc]'); calcState[calc.dataset.calc] = {}; calc.querySelectorAll('input[type=checkbox]').forEach((x) => { x.checked = false; x.parentElement.classList.remove('on'); }); calc.querySelectorAll('.opt.on').forEach((x) => x.classList.remove('on')); return updateCalc(calc); }
  if ('calcopen' in d) { c.open = d.calcopen; return render(false); }
  if (d.chapter) { c.scroll = window.scrollY; c.open = c.open === d.chapter ? '' : d.chapter; if (c.v === 'siraekle') return renderQueueAdd(); return render(false); }
  if (d.theme) { S.theme = d.theme; setPref('theme', S.theme); applyTheme(); return render(false); }
  if (d.page !== undefined && c.v === 'reader') return setPage(+d.page);
  switch (d.act) {
    case 'search': return go({ v: 'search' });
    case 'settings': return go({ v: 'settings' });
    case 'taptaze': return go({ v: 'taptaze' });
    case 'galeri': return go({ v: 'gallery' });
    case 'arrest': return window.Arrest && Arrest.open();
    case 'updates': return go({ v: 'updates' });
    case 'okunan': case 'sira': case 'siraekle': return go({ v: d.act });
    case 'okunmadi': unfinish(c.id); toast('Okunmadı olarak işaretlendi.'); saveScroll(); return render(false);
    case 'more': setPref('off_' + d.k, pref('off_' + d.k, 0) + 1); return render(false);
    case 'cleargq': S.gq = ''; $('#gq').value = ''; return renderGallery();
    case 'back': return back();
    case 'clearq': S.query = ''; $('#q').value = ''; $('#q').focus(); return renderResults();
    case 'sync': return doSync();
    case 'clearlog': setPref('clearedLog', S.index.changelog.map((x) => x.id)); S.unread = new Set(); S.seenNew = null; A.setUnread('[]'); if (A.clearNotifications) A.clearNotifications(); return render(true);
    case 'update': S.upd = { state: 'downloading', pct: 0, msg: 'İndirme başlıyor' }; refreshBanner(); return A.installUpdate();
    case 'saveurl': A.setBaseUrl($('[data-url]') ? $('input[data-url]').value : ''); return doSync();
    case 'smaller': S.scale = Math.max(0.85, +(S.scale - 0.1).toFixed(2)); setPref('scale', S.scale); return applyTheme();
    case 'bigger': S.scale = Math.min(1.4, +(S.scale + 0.1).toFixed(2)); setPref('scale', S.scale); return applyTheme();
    case 'prev': return setPage(c.curPage - 1);
    case 'next': {
      const t = topic(c.id), pages = pagesOf(t);
      markRead(c.id, pages[c.curPage].key);
      const last = c.curPage >= pages.length - 1, rs = readSet(c.id);
      // Bütün bölümler okununca ya da son sayfada "Bitir" denince konu biter (Kaynaklar sayfası şart değil)
      if (last || ((!isDone(c.id) || queue().includes(c.id)) && pages.every((x) => x.key === 'kaynaklar' || rs.has(x.key)))) finish(c.id);
      if (!last) return setPage(c.curPage + 1);
      const bitti = c.id; back(); setPref(OKU + 'sec_' + bitti, 0); setPref(OKU + 'scr_' + bitti + '_0', 0); // yeniden açılınca baştan
      return;
    }
  }
});
document.addEventListener('toggle', (ev) => {
  const d = ev.target; if (!d.dataset || !d.dataset.fold) return;
  if (d.open) S.openFolds.add(d.dataset.fold); else S.openFolds.delete(d.dataset.fold);
}, true);
document.addEventListener('change', (ev) => {
  const el = ev.target;
  if (el.dataset.item !== undefined) {
    const calc = el.closest('[data-calc]'); calcState[calc.dataset.calc][el.dataset.item] = el.checked;
    el.parentElement.classList.toggle('on', el.checked); return updateCalc(calc);
  }
  if ('notif' in el.dataset) return A.setNotifications(el.checked);
});
document.addEventListener('input', (ev) => {
  const el = ev.target;
  if (el.dataset.in && el.tagName === 'INPUT') { const calc = el.closest('[data-calc]'); calcState[calc.dataset.calc][el.dataset.in] = el.value; return updateCalc(calc); }
  if ('scale' in el.dataset) { S.scale = +el.value; setPref('scale', S.scale); applyTheme(); const lab = el.previousElementSibling; if (lab) lab.textContent = 'Yazı boyutu: %' + Math.round(S.scale * 100); }
});
let scrollT;
window.addEventListener('scroll', () => { clearTimeout(scrollT); scrollT = setTimeout(saveScroll, 300); }, { passive: true });

function doSync() {
  if (S.syncing) return;
  S.syncing = true; S.syncMsg = '';
  if (['updates', 'settings'].includes(cur().v)) render(false);
  A.sync();
}

// ---------- dışa açık ----------
window.App = {
  applyTheme,
  back() { if (window.Arrest && Arrest.isOpen()) return Arrest.back(); if (LB.open) { lbClose(); return true; } return back(); },
  tab,
  openFromNotification(id) { loadIndex(); S.stack = [{ v: 'home' }]; openTopic(id); },
  onUpdateProgress(state, pct, msg) { S.upd = { state, pct, msg }; refreshBanner(); },
  onResume() {
    const ue = A.updateError ? A.updateError() : ''; if (ue) S.upd = { state: 'error', pct: 0, msg: ue };
    if (S.upd && S.upd.state === 'permission') S.upd = null; const before = S.index.updatedAt; loadIndex(); if (cur().v !== 'reader' || S.index.updatedAt !== before) render(false); else renderTabs(); },
  onSync(r) {
    S.syncing = false;
    S.syncMsg = r.ok ? (r.changes.length || r.updated.length ? r.changes.length + ' yenilik indirildi' : 'Her şey güncel') : (r.error || 'Bağlantı kurulamadı');
    if (r.ok) loadIndex();
    if (cur().v !== 'reader') render(false); else renderTabs();
  },
};

loadIndex();
applyTheme();
render(true);
doSync();
})();

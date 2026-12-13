/* İvedilikle · Arrest koçu (taslak). Alt menünün ortasındaki Arrest butonu açar.
   Durum her değişiklikte saklanır: uygulama kapansa da arrest kaldığı yerden sürer. */
(function () {
'use strict';
const A = window.Android || null;
const store = {
  get(k) { try { const v = A ? A.prefGet(k, null) : localStorage.getItem('js_' + k); return v == null ? null : JSON.parse(v); } catch (e) { return null; } },
  set(k, v) { const s = JSON.stringify(v); if (A) A.prefSet(k, s); else localStorage.setItem('js_' + k, s); },
};
const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const $ = (s, r = document) => r.querySelector(s);

const CYCLE = 120000, PRE = 15000, ADR_EVERY = 240000;
const H5 = [
  ['hipoksi', 'Hipoksi', 'Oksijen, havayolu, tüp yeri, EtCO₂'],
  ['hipovolemi', 'Hipovolemi', 'Kanama, sıvı/kan, POCUS'],
  ['asidoz', 'Hidrojen iyonu (asidoz)', 'Kan gazı, ventilasyon, bikarbonat?'],
  ['kalemi', 'Hipo/Hiperkalemi', 'K⁺, glukoz, Mg²⁺; kalsiyum, insülin'],
  ['hipotermi', 'Hipotermi', 'Ölç, ısıt; ECPR merkezi'],
];
const T5 = [
  ['tansiyon', 'Tansiyon pnömotoraks', 'Dekompresyon, torakostomi'],
  ['tamponad', 'Tamponad (kardiyak)', 'POCUS, perikardiyosentez'],
  ['toksin', 'Toksinler', 'Öykü, antidot, uzun KPR'],
  ['te', 'Tromboz (pulmoner)', 'POCUS sağ ventrikül, tromboliz'],
  ['koroner', 'Tromboz (koroner)', 'EKG, PKG, mekanik KPR'],
];
const RHY = [['vf', 'VF / nVT', 1], ['pea', 'PEA', 0], ['asistoli', 'Asistoli', 0]];
const ACTS = [['iv', 'İV / İO yol'], ['havayolu', 'İleri havayolu'], ['etco2', 'EtCO₂ takıldı'], ['mekanik', 'Mekanik KPR'], ['pocus', 'POCUS bakıldı']];
const AA = { amio: { name: 'Amiodaron', d1: '300 mg', d2: '150 mg', mg: [300, 150] }, lido: { name: 'Lidokain', d1: '1 mg/kg', d2: '0,5 mg/kg', mg: null } };

let st = store.get('arrest');            // sürmekte olan arrest
let view = st && st.on ? 'run' : null;   // null | 'run' | 'report'
let modal = null, toast = null, toastT = 0, timer = 0, ac = null, lastAlarm = { pre: -1, due: -1 }, report = null;

function now() { return Date.now(); }
function fmt(ms) { ms = Math.max(0, ms); const s = Math.floor(ms / 1000), h = Math.floor(s / 3600), m = Math.floor(s / 60) % 60, x = s % 60; return (h ? h + ':' + String(m).padStart(2, '0') : String(m).padStart(2, '0')) + ':' + String(x).padStart(2, '0'); }
const at = (t) => fmt(t - st.t0);
const clock = (t) => new Date(t).toLocaleTimeString('tr-TR', { hour: '2-digit', minute: '2-digit' });
function save() { store.set('arrest', st); }
function log(txt, t) { st.ev.push({ t: t || now(), txt }); }

// ---------- ses ve titreşim ----------
function beep(n, freq) {
  try {
    ac = ac || new (window.AudioContext || window.webkitAudioContext)();
    for (let i = 0; i < n; i++) {
      const o = ac.createOscillator(), g = ac.createGain(), t = ac.currentTime + i * 0.28;
      o.frequency.value = freq || 880; o.type = 'square'; g.gain.setValueAtTime(0.0001, t);
      g.gain.exponentialRampToValueAtTime(0.25, t + 0.02); g.gain.exponentialRampToValueAtTime(0.0001, t + 0.2);
      o.connect(g); g.connect(ac.destination); o.start(t); o.stop(t + 0.22);
    }
  } catch (e) { /* ses yoksa sessiz geç */ }
}
function buzz(ms) { try { if (A && A.vibrate) A.vibrate(ms); else if (navigator.vibrate) navigator.vibrate(ms); } catch (e) { } }
function awake(on) { try { if (A && A.keepAwake) A.keepAwake(on); } catch (e) { } }

// ---------- akış ----------
function start() {
  const t = now();
  st = { on: true, t0: t, cyc0: t, round: 1, shocks: [], adr: [], aa: [], aaDrug: 'amio', auto: false, autoT: 0, h: {}, acts: {}, rhythm: [], ev: [], rosc: false, roscs: [] };
  log('Arrest başlatıldı · KPR başladı', t);
  lastAlarm = { pre: -1, due: -1 };
  save(); view = 'run'; modal = null; awake(true); beep(1, 660); paint(true);
}
function pulse(has) {
  const t = now();
  if (has) {
    st.rosc = true; st.roscs.push(t); log('Tur ' + st.round + ' sonu · NABIZ VAR → ROSC', t);
    flash('ROSC · ROSC sonrası bakım listesi aşağıda');
  } else {
    log('Tur ' + st.round + ' sonu · nabız yok → Tur ' + (st.round + 1), t);
    st.round++; st.cyc0 = t; flash('Tur ' + st.round + ' başladı · KPR devam');
  }
  save(); paint();
}
function rearrest() { const t = now(); st.rosc = false; st.round++; st.cyc0 = t; log('Arrest tekrarladı · Tur ' + st.round, t); save(); beep(2, 660); paint(); }
function count(kind, d) {
  const arr = st[kind], t = now();
  if (d > 0) {
    arr.push(t);
    if (kind === 'shocks') log(arr.length + '. şok');
    if (kind === 'adr') log(arr.length + '. adrenalin 1 mg');
    if (kind === 'aa') log(arr.length + '. ' + AA[st.aaDrug].name.toLowerCase() + ' ' + (arr.length === 1 ? AA[st.aaDrug].d1 : AA[st.aaDrug].d2));
    if (kind === 'shocks') autoAA();
  } else if (arr.length) {
    arr.pop(); log('Düzeltme: ' + { shocks: 'şok', adr: 'adrenalin', aa: AA[st.aaDrug].name.toLowerCase() }[kind] + ' sayısı ' + arr.length);
  }
  save(); paint();
}
function autoAA() {
  if (!st.auto) return;
  const n = st.shocks.length;
  if ((n === 3 && st.aa.length < 1) || (n === 5 && st.aa.length < 2)) {
    st.aa.push(now()); const dz = st.aa.length === 1 ? AA[st.aaDrug].d1 : AA[st.aaDrug].d2;
    log(st.aa.length + '. ' + AA[st.aaDrug].name.toLowerCase() + ' ' + dz + ' (otomatik, ' + n + '. şok sonrası)');
    flash(AA[st.aaDrug].name + ' ' + dz + ' zamanı · sayaç arttı', 'aa'); beep(2, 740); buzz(400);
  }
}
function nextAdr() { if (!st.adr.length) return null; return st.adr[st.adr.length - 1] + ADR_EVERY; }
function tickAuto() {
  if (!st.auto || st.rosc || !st.adr.length) return;
  const nx = nextAdr();
  if (now() >= nx) {
    st.adr.push(nx); log(st.adr.length + '. adrenalin 1 mg (otomatik, 4 dk)', nx);
    flash('Adrenalin 1 mg zamanı · sayaç arttı', 'adr'); beep(2, 740); buzz(400); save(); paint();
  }
}
function finish(outcome) {
  const t = now();
  log('Resüsitasyon sonlandırıldı · ' + outcome, t);
  st.on = false; st.end = t; st.outcome = outcome; save();
  const hist = store.get('arrestLog') || []; hist.unshift(st); store.set('arrestLog', hist.slice(0, 10));
  report = st; store.set('arrest', null); st = null; view = 'report'; modal = null; awake(false); paint(true);
}
function flash(msg, undo) { toast = { msg, undo }; toastT = now() + 6000; }

// ---------- çizim ----------
const host = () => { let h = $('#arrest'); if (!h) { h = document.createElement('div'); h.id = 'arrest'; document.body.appendChild(h); } return h; };
function paint(top) {
  const h = host(), keep = h.scrollTop;
  document.body.classList.toggle('arrest-on', !!view || !!modal);
  const tb = document.querySelector('.arrest-tab'); if (tb) tb.classList.toggle('live', !!(st && st.on));
  if (!view) { h.innerHTML = modal ? modalHtml() : ''; h.className = modal ? 'shown only-modal' : ''; return; }
  h.className = 'shown';
  h.innerHTML = (view === 'run' ? runHtml() : reportHtml()) + (modal ? modalHtml() : '') + '<div id="ar-toast"></div>';
  h.scrollTop = top ? 0 : keep;
  tick();
}
function counter(kind, label, sub) {
  const n = st[kind].length;
  return '<div class="ar-cnt" data-k="' + kind + '"><div class="ar-cl">' + label + '</div><div class="ar-cn">' + n + '</div>' +
    '<div class="ar-cs" data-sub="' + kind + '">' + (sub || '&nbsp;') + '</div>' +
    '<div class="ar-pm"><button data-ar="minus" data-k="' + kind + '" aria-label="azalt">−</button><button data-ar="plus" data-k="' + kind + '" class="plus" aria-label="artır">+</button></div></div>';
}
function runHtml() {
  const aa = AA[st.aaDrug];
  const head = '<div class="ar-head">' +
    '<div class="ar-b1"><div class="ar-time"><span class="ar-lbl">SÜRE</span><span id="ar-t">00:00</span></div>' +
    '<div class="ar-round"><b>Tur ' + st.round + '</b><span id="ar-cyc"></span></div>' +
    '<button class="ar-end" data-ar="endask">Sonlandır</button></div>' +
    '<div class="ar-b2">' + counter('shocks', 'Şok', 'hep manuel') + counter('adr', 'Adrenalin', '') +
    counter('aa', '<span data-ar="aadrug" class="ar-sw">' + aa.name + ' ⇄</span>', '') +
    '<button class="ar-auto ' + (st.auto ? 'on' : '') + '" data-ar="auto"><span class="ar-tg"></span><span>Otomatik artır<small>Adrenalin 4 dk&#39;da bir · ' + aa.name + ' 3. ve 5. şoktan sonra</small></span></button></div>' +
    '<div class="ar-b3" id="ar-b3"><span class="ar-plbl" id="ar-plbl">Nabız</span>' +
    (st.rosc ? '<span class="ar-rosc">ROSC · ' + at(st.roscs[st.roscs.length - 1]) + '</span><button class="ar-re" data-ar="rearrest">Arrest tekrarladı</button>'
      : '<button class="ar-p var" data-ar="pulse" data-v="1">VAR</button><button class="ar-p yok" data-ar="pulse" data-v="0">YOK</button>') + '</div>' +
    '</div>';
  const lastR = st.rhythm.length ? st.rhythm[st.rhythm.length - 1] : null;
  let body = '<div class="ar-body">';
  if (st.rosc) body += '<section class="ar-card ar-post"><h3>ROSC sonrası ilk dakikalar</h3><ul>' +
    ['SpO₂ %94–98, EtCO₂ 35–45 mmHg', 'Sistolik KB > 100 mmHg, OAB > 65 mmHg', '12 derivasyonlu EKG · STEMI → PKG', 'Glukoz, kan gazı, K⁺', 'Sıcaklık takibi · ateşi önle (≥ 72 sa)', 'Nedeni ara: 5H 5T aşağıda']
      .map((x) => '<li>' + x + '</li>').join('') + '</ul></section>';
  body += '<section class="ar-card"><h3>Ritim <small>' + (lastR ? 'son: ' + esc(lastR.txt) + ' · ' + at(lastR.t) : 'kontrolde işaretle') + '</small></h3><div class="ar-chips">' +
    RHY.map(([k, l, sh]) => '<button data-ar="rhy" data-v="' + k + '" class="' + (sh ? 'sh ' : '') + (lastR && lastR.k === k ? 'on' : '') + '">' + l + '</button>').join('') + '</div>' +
    '<p class="ar-hint">' + (lastR ? (lastR.sh ? 'Şoklanabilir: şok → hemen KPR 2 dk. Adrenalin ve ' + aa.name.toLowerCase() + ' 3. şoktan sonra.' : 'Şoklanamaz: adrenalin hemen, sonra 3–5 dk&#39;da bir. Nedenleri ara.') : 'Her ritim kontrolünde dokun; döküme saatiyle yazılır.') + '</p></section>';
  const row = ([k, l, hint]) => { const v = st.h[k]; return '<div class="ar-h"><div><b>' + l + '</b><span>' + hint + '</span></div><div class="ar-seg">' +
    '<button data-ar="h" data-k="' + k + '" data-v="var" class="' + (v === 'var' ? 'on var' : '') + '">Var</button>' +
    '<button data-ar="h" data-k="' + k + '" data-v="yok" class="' + (v === 'yok' ? 'on yok' : '') + '">Yok</button></div></div>'; };
  const marked = Object.keys(st.h).length;
  body += '<section class="ar-card"><h3>5H 5T <small>' + marked + '/10 değerlendirildi</small></h3><div class="ar-sub">5H</div>' + H5.map(row).join('') +
    '<div class="ar-sub">5T</div>' + T5.map(row).join('') + '</section>';
  body += '<section class="ar-card"><h3>Girişimler <small>dokun, saatiyle kaydedilir</small></h3><div class="ar-chips">' +
    ACTS.map(([k, l]) => '<button data-ar="act" data-k="' + k + '" class="' + (st.acts[k] ? 'on' : '') + '">' + l + (st.acts[k] ? ' · ' + at(st.acts[k]) : '') + '</button>').join('') + '</div></section>';
  body += '<section class="ar-card"><h3>Olay kaydı</h3><ol class="ar-log">' + st.ev.slice().reverse().map((e) => '<li><time>' + at(e.t) + '</time>' + esc(e.txt) + '</li>').join('') + '</ol></section>';
  body += '<p class="ar-foot">Taslak · ERC 2025 ve AHA 2025 İKYD akışına göre. Sayaç hatırlatır, karar ekibindir.</p></div>';
  return head + body;
}
function summary(r) {
  const dur = fmt(r.end - r.t0), aa = AA[r.aaDrug];
  const aaMg = r.aaDrug === 'amio' ? r.aa.reduce((s, _, i) => s + (i === 0 ? 300 : 150), 0) + ' mg' : r.aa.length + ' doz';
  const hv = (v) => [...H5, ...T5].filter(([k]) => r.h[k] === v).map(([, l]) => l);
  return {
    dur, aaMg, aa,
    yes: hv('var'), no: hv('yok'), unk: [...H5, ...T5].filter(([k]) => !r.h[k]).map(([, l]) => l),
    rh: r.rhythm.map((x) => x.txt + ' (' + fmt(x.t - r.t0) + ')'),
    acts: ACTS.filter(([k]) => r.acts[k]).map(([k, l]) => l + ' (' + fmt(r.acts[k] - r.t0) + ')'),
  };
}
function reportText(r) {
  const s = summary(r), d = new Date(r.t0).toLocaleDateString('tr-TR');
  return ['RESÜSİTASYON DÖKÜMÜ · ' + d,
    'Başlangıç ' + clock(r.t0) + ' · Bitiş ' + clock(r.end) + ' · Süre ' + s.dur,
    'Sonuç: ' + r.outcome, 'Tur: ' + r.round + ' · Şok: ' + r.shocks.length,
    'Adrenalin: ' + r.adr.length + ' × 1 mg', s.aa.name + ': ' + r.aa.length + ' doz (' + s.aaMg + ')',
    r.roscs.length ? 'ROSC: ' + r.roscs.map((t) => fmt(t - r.t0)).join(', ') : 'ROSC: yok',
    'Ritimler: ' + (s.rh.join(', ') || '–'), 'Girişimler: ' + (s.acts.join(', ') || '–'),
    '5H 5T var: ' + (s.yes.join(', ') || '–'), '5H 5T yok: ' + (s.no.join(', ') || '–'),
    '', 'OLAY KAYDI', ...r.ev.map((e) => fmt(e.t - r.t0) + '  ' + e.txt)].join('\n');
}
function reportHtml() {
  const r = report, s = summary(r);
  const tile = (n, l) => '<div class="ar-tile"><b>' + n + '</b><span>' + l + '</span></div>';
  return '<div class="ar-rep"><div class="ar-rhead"><button data-ar="close" class="ar-x" aria-label="kapat">✕</button><div><h2>Resüsitasyon dökümü</h2><span>' +
    new Date(r.t0).toLocaleDateString('tr-TR', { day: 'numeric', month: 'long', year: 'numeric' }) + ' · ' + clock(r.t0) + '–' + clock(r.end) + '</span></div></div>' +
    '<div class="ar-out ' + (/ROSC/.test(r.outcome) ? 'ok' : '') + '">' + esc(r.outcome) + '</div>' +
    '<div class="ar-tiles">' + tile(s.dur, 'süre') + tile(r.round, 'tur') + tile(r.shocks.length, 'şok') + tile(r.adr.length + ' mg', 'adrenalin') +
    tile(s.aaMg, s.aa.name.toLowerCase()) + tile(r.roscs.length, 'ROSC') + '</div>' +
    '<section class="ar-card"><h3>Ritimler</h3><p>' + (esc(s.rh.join(' → ')) || '–') + '</p></section>' +
    '<section class="ar-card"><h3>5H 5T</h3><p><b class="v">Var:</b> ' + (esc(s.yes.join(', ')) || '–') + '</p><p><b>Yok:</b> ' + (esc(s.no.join(', ')) || '–') +
    '</p>' + (s.unk.length ? '<p class="mut">Değerlendirilmedi: ' + esc(s.unk.join(', ')) + '</p>' : '') + '</section>' +
    '<section class="ar-card"><h3>Girişimler</h3><p>' + (esc(s.acts.join(', ')) || '–') + '</p></section>' +
    '<section class="ar-card"><h3>Olay kaydı</h3><ol class="ar-log">' + r.ev.map((e) => '<li><time>' + fmt(e.t - r.t0) + '</time>' + esc(e.txt) + '</li>').join('') + '</ol></section>' +
    '<div class="ar-actions"><button data-ar="copy" class="ar-btn">Metni kopyala</button><button data-ar="close" class="ar-btn ghost">Kapat</button></div></div>';
}
function modalHtml() {
  if (modal === 'start') {
    const last = (store.get('arrestLog') || [])[0];
    return '<div class="ar-modal"><div class="ar-mi"><div class="ar-heart">' + HEART + '</div><h2>Arrest başlatılsın mı?</h2>' +
      '<p>Kronometre hemen başlar. Her 2 dakikada ritim ve nabız kontrolü için uyarır, ekran açık kalır.</p>' +
      '<button class="ar-go" data-ar="start">BAŞLAT</button><button class="ar-btn ghost" data-ar="cancel">Vazgeç</button>' +
      (last ? '<button class="ar-link" data-ar="lastrep">Son döküm: ' + new Date(last.t0).toLocaleDateString('tr-TR') + ' ' + clock(last.t0) + '</button>' : '') + '</div></div>';
  }
  if (modal === 'end') {
    return '<div class="ar-modal"><div class="ar-mi"><h2>Resüsitasyon sonlandırılsın mı?</h2><p>Süre, şok, ilaç ve 5H 5T ile döküm hazırlanır.</p>' +
      '<button class="ar-btn ok" data-ar="end" data-v="ROSC ile sonlandı">ROSC ile</button>' +
      '<button class="ar-btn" data-ar="end" data-v="Eksitus">Eksitus</button>' +
      '<button class="ar-btn" data-ar="end" data-v="Devredildi (ECPR / transfer)">Devredildi (ECPR / transfer)</button>' +
      '<button class="ar-btn ghost" data-ar="cancel">Vazgeç, devam et</button></div></div>';
  }
  return '';
}
const HEART = '<svg viewBox="0 0 48 48"><path d="M24 41S6 30 6 17.5C6 11.7 10.5 7.5 15.6 7.5c3.6 0 6.6 2 8.4 4.9 1.8-2.9 4.8-4.9 8.4-4.9C37.5 7.5 42 11.7 42 17.5 42 30 24 41 24 41z" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linejoin="round"/><path d="M9 24h9l3-6 5 12 3-6h10" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>';

// her çeyrek saniye: yalnız metinler ve uyarı sınıfları
function tick() {
  const tt = $('#ar-toast');
  if (tt) { if (toast && now() < toastT) { tt.className = 'shown'; tt.innerHTML = esc(toast.msg) + (toast.undo ? '<button data-ar="undo" data-k="' + toast.undo + '">Geri al</button>' : ''); } else { tt.className = ''; toast = null; } }
  if (view !== 'run' || !st) return;
  tickAuto();
  const t = now(), c = t - st.cyc0, el = $('#ar-t'); if (!el) return;
  el.textContent = fmt(t - st.t0);
  const cy = $('#ar-cyc'), b3 = $('#ar-b3'), lbl = $('#ar-plbl'), head = $('.ar-head');
  const due = !st.rosc && c >= CYCLE, pre = !st.rosc && !due && c >= CYCLE - PRE;
  if (cy) cy.textContent = st.rosc ? 'ROSC' : due ? 'gecikme +' + fmt(c - CYCLE) : 'kontrole ' + fmt(CYCLE - c);
  head.classList.toggle('pre', pre); head.classList.toggle('due', due);
  b3.classList.toggle('due', due);
  document.querySelectorAll('.ar-p').forEach((b) => { b.disabled = !due; });
  if (lbl) lbl.innerHTML = st.rosc ? 'Nabız' : due ? 'RİTİM ve NABIZ KONTROLÜ<small>Tur ' + st.round + ' bitti · seç</small>' : pre ? 'Şarj et, hazırlan<small>' + fmt(CYCLE - c) + ' sonra kontrol</small>' : 'Nabız<small>' + fmt(CYCLE - c) + ' sonra açılır</small>';
  // adrenalin alt satırı
  const sa = $('[data-sub="adr"]');
  if (sa) { const nx = nextAdr(); sa.textContent = st.rosc && st.adr.length ? 'ROSC · durdu' : !st.adr.length ? 'ilk dozu + ile gir' : (st.auto ? 'sonraki ' : 'son dozdan ') + (st.auto ? fmt(nx - t) : fmt(t - st.adr[st.adr.length - 1])); sa.classList.toggle('hot', st.auto ? nx - t < 30000 : t - st.adr[st.adr.length - 1] >= 180000); }
  const sb = $('[data-sub="aa"]'); if (sb) { const n = st.aa.length, aa = AA[st.aaDrug]; sb.textContent = n === 0 ? '1. doz ' + aa.d1 : n === 1 ? '2. doz ' + aa.d2 : 'en çok 2 doz'; }
  // sesli/titreşimli uyarılar: her tur bir kez
  if (pre && lastAlarm.pre !== st.round) { lastAlarm.pre = st.round; beep(1, 660); buzz(150); }
  if (due && lastAlarm.due !== st.round) { lastAlarm.due = st.round; beep(3, 988); buzz(800); }
}

// ---------- olaylar ----------
document.addEventListener('click', (ev) => {
  const b = ev.target.closest('[data-ar]'); if (!b || !$('#arrest') || !$('#arrest').contains(b)) return;
  ev.stopPropagation();
  const d = b.dataset;
  switch (d.ar) {
    case 'start': return start();
    case 'cancel': modal = null; return paint();
    case 'lastrep': report = (store.get('arrestLog') || [])[0]; modal = null; view = 'report'; return paint(true);
    case 'endask': modal = 'end'; return paint();
    case 'end': return finish(d.v);
    case 'close': view = null; report = null; return paint();
    case 'plus': return count(d.k, 1);
    case 'minus': return count(d.k, -1);
    case 'undo': toast = null; return count(d.k, -1);
    case 'auto': st.auto = !st.auto; log('Otomatik artırma ' + (st.auto ? 'açıldı' : 'kapatıldı')); save(); return paint();
    case 'aadrug': if (st.aa.length) { flash('Doz verildikten sonra ilaç değiştirilemez'); return paint(); } st.aaDrug = st.aaDrug === 'amio' ? 'lido' : 'amio'; save(); return paint();
    case 'pulse': if (b.disabled) return; return pulse(d.v === '1');
    case 'rearrest': return rearrest();
    case 'rhy': { const r = RHY.find((x) => x[0] === d.v); st.rhythm.push({ k: r[0], txt: r[1], sh: r[2], t: now() }); log('Ritim: ' + r[1]); save(); return paint(); }
    case 'h': { const cur = st.h[d.k]; if (cur === d.v) delete st.h[d.k]; else st.h[d.k] = d.v; const nm = [...H5, ...T5].find((x) => x[0] === d.k)[1];
      if (st.h[d.k]) log(nm + ': ' + st.h[d.k]); save(); return paint(); }
    case 'act': { if (st.acts[d.k]) return; st.acts[d.k] = now(); log(ACTS.find((x) => x[0] === d.k)[1]); save(); return paint(); }
    case 'copy': { const txt = reportText(report); try { navigator.clipboard.writeText(txt); } catch (e) { } flash('Döküm panoya kopyalandı'); return paint(); }
  }
}, true);

window.Arrest = {
  open() { if (st && st.on) { view = 'run'; return paint(); } modal = 'start'; paint(); },
  live() { return !!(st && st.on); },
  isOpen() { return !!view || !!modal; },
  back() {
    if (modal) { modal = null; paint(); return true; }
    if (view === 'report') { view = null; report = null; paint(); return true; }
    if (view === 'run') { flash('Arrest sürüyor · bitirmek için Sonlandır'); paint(); return true; }
    return false;
  },
  _debug: { get st() { return st; } },
};
timer = setInterval(tick, 250);
if (view === 'run') { awake(true); setTimeout(() => paint(true), 0); }
})();

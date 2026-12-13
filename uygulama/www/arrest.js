/* İvedilikle · Arrest koçu (taslak 2). Alt menünün ortasındaki Arrest butonu açar.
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

const MAXLOG = 20; // geçmişte tutulan arrest sayısı; 21. gelince en eskisi silinir
const CYCLE = 120000, PRE = 15000, ADR_EVERY = 240000, BPM = 110, COACH_AT = 25000;
const H5 = [['hipoksi', 'Hipoksi'], ['hipovolemi', 'Hipovolemi'], ['asidoz', 'Hidrojen iyonu (asidoz)'], ['kalemi', 'Hipo/Hiperkalemi'], ['hipotermi', 'Hipotermi']];
const T5 = [['tansiyon', 'Tansiyon pnömotoraks'], ['tamponad', 'Tamponad'], ['toksin', 'Toksinler'], ['te', 'Tromboz (pulmoner)'], ['koroner', 'Tromboz (koroner)']];
const HT = [...H5, ...T5];
// POCUS: [anahtar, grup, ad, "var" olunca işaretlenen 5H 5T maddesi, "yok" da aktarılsın mı]
const PO = [
  ['aktivite', 'Kalp', 'Kardiyak aktivite', null, false],
  ['tamponad', 'Kalp', 'Tamponad (perikardiyal sıvı)', 'tamponad', true],
  ['sagv', 'Kalp', 'Sağ ventrikül genişlemesi', 'te', false],
  ['ptx', 'Akciğer', 'Pnömotoraks (kayma yok)', 'tansiyon', true],
  ['morrison', 'E-FAST karın', 'Morrison poşunda sıvı', 'hipovolemi', false],
  ['splenorenal', 'E-FAST karın', 'Dalak çevresinde sıvı', 'hipovolemi', false],
  ['pelvis', 'E-FAST karın', 'Pelviste sıvı', 'hipovolemi', false],
  ['aort', 'Aort', 'Abdominal aort anevrizması', 'hipovolemi', false],
];
// Koç soruları: sırayla, cevaplanmayanı sorar. h: ile başlayanlar 5H 5T maddesine yazar.
const COACH = [
  ['h:hipoksi', 'Hipoksi var mı?', 'Havayolu, tüp yeri, %100 oksijen, EtCO₂'],
  ['h:hipovolemi', 'Hipovolemi var mı?', 'Kanama, travma, GİS, E-FAST sıvı, AAA'],
  ['h:asidoz', 'Ağır asidoz var mı?', 'Kan gazı: pH, laktat'],
  ['h:kalemi', 'Potasyuma baktın mı?', 'Kan gazı: K⁺, glukoz'],
  ['h:hipotermi', 'Hipotermi var mı?', 'Vücut sıcaklığını ölç'],
  ['h:tansiyon', 'Pnömotoraksa baktın mı?', 'Akciğer kayması, tek taraflı solunum sesi, trakea'],
  ['h:tamponad', 'Tamponada baktın mı?', 'Kardiyak POCUS: perikardiyal sıvı'],
  ['h:toksin', 'Zehirlenme olabilir mi?', 'Öykü, ilaç kutuları, antidot'],
  ['h:te', 'Pulmoner emboli olabilir mi?', 'Sağ ventrikül geniş mi, DVT bulgusu?'],
  ['h:koroner', 'Koroner tromboz olabilir mi?', 'Arrest öncesi göğüs ağrısı, EKG'],
];
// POCUS koç kartları: PO anahtarlarıyla aynı
const COACH_PO = [
  ['p:aktivite', 'Kardiyak aktivite var mı?', 'Subksifoid ya da parasternal, nabız kontrolünde en çok 10 sn'],
  ['p:tamponad', 'Perikardiyal sıvı ya da tamponad var mı?', 'Sağ ventrikül diyastolik kollapsı?'],
  ['p:sagv', 'Sağ ventrikül geniş mi?', 'Sağ ventrikül sol ventrikülden büyükse pulmoner emboli?'],
  ['p:ptx', 'Pnömotoraks var mı?', 'Akciğer kayması yok, M-modda barkod'],
  ['p:morrison', 'Morrison poşunda sıvı var mı?', 'Sağ üst kadran'],
  ['p:splenorenal', 'Dalak çevresinde sıvı var mı?', 'Sol üst kadran'],
  ['p:pelvis', 'Pelviste sıvı var mı?', 'Mesane arkası'],
  ['p:aort', 'Abdominal aort anevrizması var mı?', 'Çap 3 cm ve üstü'],
];
// arrest ritimleri (3. alan: şoklanabilir mi) ve nabızlı ritimler (3. alan: -1)
const RHY = [['vf', 'VF', 1], ['nvt', 'Nabızsız VT', 1], ['pea', 'PEA', 0], ['asistoli', 'Asistoli', 0]];
const RHY_P = [['sinus', 'Sinüs ritmi', -1], ['nodal', 'Nodal ritim', -1], ['vt', 'Nabızlı VT', -1], ['af', 'AF / flatter', -1], ['bradi', 'Bradikardi / AV blok', -1], ['svt', 'SVT', -1]];
const RHY_ALL = [...RHY, ...RHY_P];
const RHY_NOTE = { 1: 'Şoklanabilir: şok, hemen KPR. Adrenalin ve amiodaron 3. şoktan sonra.', 0: 'Şoklanamaz: adrenalin hemen, sonra 3–5 dakikada bir.',
  vt: 'Nabızlı VT: stabil değilse senkronize kardiyoversiyon.', bradi: 'Bradikardi: atropin, adrenalin infüzyonu ya da pacing.' };
const ACTS = [['iv', 'İV / İO yol'], ['havayolu', 'İleri havayolu'], ['etco2', 'EtCO₂ takıldı'], ['mekanik', 'Mekanik KPR']];
const AA = { amio: { name: 'Amiodaron', d1: '300 mg', d2: '150 mg', say: ['Amiodaron üç yüz miligram', 'Amiodaron yüz elli miligram'] }, lido: { name: 'Lidokain', d1: '1 mg/kg', d2: '0,5 mg/kg', say: ['Lidokain bir miligram kilogram', 'Lidokain yarım miligram kilogram'] } };

let st = store.get('arrest');
let view = st && st.on ? 'run' : null;   // null | 'run' | 'report'
let fromHist = false, modal = null, toast = null, toastT = 0, ac = null, report = null, edit = 0;
let alarm = { pre: -1, due: -1, coach: -1 };

const now = () => Date.now();
function fmt(ms) { const neg = ms < 0; ms = Math.abs(ms); const s = Math.floor(ms / 1000), h = Math.floor(s / 3600), m = Math.floor(s / 60) % 60, x = s % 60; return (neg ? '−' : '') + (h ? h + ':' + String(m).padStart(2, '0') : String(m).padStart(2, '0')) + ':' + String(x).padStart(2, '0'); }
const at = (t, r) => fmt(t - (r || st).t0);
const clock = (t) => new Date(t).toLocaleTimeString('tr-TR', { hour: '2-digit', minute: '2-digit' });
const save = () => store.set('arrest', st);
const log = (txt, t) => st.ev.push({ t: t || now(), txt });
const htName = (k) => (HT.find((x) => x[0] === k) || [, k])[1];

// ---------- ses, konuşma, titreşim, metronom ----------
function audio() { try { ac = ac || new (window.AudioContext || window.webkitAudioContext)(); if (ac.state === 'suspended') ac.resume(); } catch (e) { ac = null; } return ac; }
function tone(t, freq, len, vol, type) {
  const o = ac.createOscillator(), g = ac.createGain(); o.type = type || 'square'; o.frequency.value = freq;
  g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(vol, t + 0.005); g.gain.exponentialRampToValueAtTime(0.0001, t + len);
  o.connect(g); g.connect(ac.destination); o.start(t); o.stop(t + len + 0.02);
}
function beep(n, freq) { if (!audio()) return; for (let i = 0; i < n; i++) tone(ac.currentTime + i * 0.28, freq || 880, 0.2, 0.25); }
function buzz(ms) { try { if (A && A.vibrate) A.vibrate(ms); else if (navigator.vibrate) navigator.vibrate(ms); } catch (e) { } }
function awake(on) { try { if (A && A.keepAwake) A.keepAwake(on); } catch (e) { } }
function say(text) {
  if (!st || !st.voice) return;
  try {
    if (A && A.speak) return A.speak(text);
    if (window.speechSynthesis) { speechSynthesis.cancel(); const u = new SpeechSynthesisUtterance(text); u.lang = 'tr-TR'; speechSynthesis.speak(u); }
  } catch (e) { }
}
let metroT = 0, nextBeat = 0;
function metro(on) {
  clearInterval(metroT); metroT = 0;
  if (!on || !audio()) return;
  nextBeat = ac.currentTime + 0.05;
  metroT = setInterval(() => { while (nextBeat < ac.currentTime + 0.12) { tone(nextBeat, 1600, 0.035, 0.35, 'triangle'); nextBeat += 60 / BPM; } }, 25);
}

// ---------- akış ----------
function start() {
  const t = now();
  st = { on: true, t0: t, cyc0: t, round: 1, shocks: [], adr: [], aa: [], aaDrug: 'amio', auto: false, metro: false, voice: false,
    h: {}, po: {}, chk: {}, skip: [], acts: {}, rhythm: [], ev: [], rosc: false, roscs: [], ph: [{ k: 'arrest', t }] };
  log('Arrest koçu başlatıldı · KPR', t);
  alarm = { pre: -1, due: -1, coach: -1 };
  save(); view = 'run'; modal = 'rhy'; awake(true); audio(); beep(1, 660); paint(true);
}
function newRound(t) { st.round++; st.cyc0 = t; st.skip = []; }
function pulse(has) {
  const t = now();
  if (has) {
    log('Tur ' + st.round + ' sonu · nabız var', t); return rosc();
  } else {
    log('Tur ' + st.round + ' sonu · nabız yok → Tur ' + (st.round + 1), t);
    newRound(t); flash('Tur ' + st.round + ' · KPR devam'); say('Tur ' + st.round + '. Kompresyona devam.'); modal = 'rhy';
  }
  save(); paint(true);
}
function rosc() {
  const t = now(), a = phaseTimes(st, t);
  st.rosc = true; st.roscs.push(t); st.ph.push({ k: 'rosc', t });
  log('ROSC · arrest süresi ' + fmt(a.arrest), t);
  flash('ROSC kaydedildi · süre devam ediyor'); beep(1, 520); say('ROSC.'); modal = 'rhy'; save(); paint(true);
}
function phaseTimes(r, end) {
  const out = { arrest: 0, rosc: 0 }, ph = r.ph || [{ k: 'arrest', t: r.t0 }];
  ph.forEach((p, i) => { out[p.k] += (i + 1 < ph.length ? ph[i + 1].t : end) - p.t; });
  return out;
}
function rearrest() { const t = now(); st.rosc = false; st.ph.push({ k: 'arrest', t }); newRound(t); log('Yeniden arrest · Tur ' + st.round, t); modal = 'rhy'; save(); beep(2, 660); say('Arrest tekrarladı. Tur ' + st.round + '.'); paint(true); }
function count(kind, d) {
  const arr = st[kind], aa = AA[st.aaDrug];
  if (d > 0) {
    arr.push(now());
    if (kind === 'shocks') { log(arr.length + '. şok'); autoAA(); }
    if (kind === 'adr') log(arr.length + '. adrenalin 1 mg');
    if (kind === 'aa') log(arr.length + '. ' + aa.name.toLowerCase() + ' ' + (arr.length === 1 ? aa.d1 : aa.d2));
  } else if (arr.length) {
    arr.pop(); log('Düzeltme: ' + { shocks: 'şok', adr: 'adrenalin', aa: aa.name.toLowerCase() }[kind] + ' sayısı ' + arr.length);
  }
  save(); paint();
}
function autoAA() {
  if (!st.auto) return;
  const n = st.shocks.length, aa = AA[st.aaDrug];
  if ((n === 3 && st.aa.length < 1) || (n === 5 && st.aa.length < 2)) {
    st.aa.push(now()); const i = st.aa.length - 1;
    log(st.aa.length + '. ' + aa.name.toLowerCase() + ' ' + (i ? aa.d2 : aa.d1) + ' (otomatik, ' + n + '. şok sonrası)');
    flash(aa.name + ' ' + (i ? aa.d2 : aa.d1) + ' zamanı', 'aa'); beep(2, 740); buzz(400); say(aa.say[i]);
  }
}
const nextAdr = () => (st.adr.length ? st.adr[st.adr.length - 1] + ADR_EVERY : null);
function tickAuto() {
  if (!st.auto || st.rosc || !st.adr.length) return;
  const nx = nextAdr();
  if (now() >= nx) {
    const ta = Math.max(nx, st.ph[st.ph.length - 1].t); st.adr.push(ta); log(st.adr.length + '. adrenalin 1 mg (otomatik, 4 dk)', ta);
    flash('Adrenalin 1 mg zamanı', 'adr'); beep(2, 740); buzz(400); say('Adrenalin bir miligram.'); save(); paint();
  }
}
function answer(k, v) {
  if (k.startsWith('h:')) { setH(k.slice(2), v); return; }
  if (k.startsWith('p:')) { if (st.po[k.slice(2)] !== v) setPo(k.slice(2), v); return; }
  if (v === 'skip') { st.skip.push(k); log(COACH.find((x) => x[0] === k)[1] + ' → henüz değil'); return; }
  st.chk[k] = v;
  if (k === 'havayolu') { log('Havayolu kontrolü: ' + (v === 'ok' ? 'tamam' : 'SORUN VAR')); if (v === 'sorun') setH('hipoksi', 'var'); }
  if (k === 'damar') { log('Damar yolu açıldı'); if (!st.acts.iv) st.acts.iv = now(); }
}
function setH(k, v, src) { if (st.h[k] === v) return; if (v) st.h[k] = v; else delete st.h[k]; if (v) log(htName(k) + ': ' + v + (src ? ' (' + src + ')' : '')); }
function setPo(k, v) {
  const p = PO.find((x) => x[0] === k);
  if (st.po[k] === v) { delete st.po[k]; return; }
  st.po[k] = v; log('POCUS · ' + p[2] + ': ' + { var: 'var', yok: 'yok', yd: 'değerlendirilmedi' }[v]);
  if (p[3] && v === 'var') setH(p[3], 'var', 'POCUS');
  if (p[3] && p[4] && v === 'yok' && !st.h[p[3]]) setH(p[3], 'yok', 'POCUS');
}
function coachNext(tab) {
  const list = tab === 'po' ? COACH_PO : COACH;
  const open = list.filter(([k]) => (k.startsWith('h:') ? !st.h[k.slice(2)] : k.startsWith('p:') ? !st.po[k.slice(2)] : !st.chk[k]));
  return { q: open.find(([k]) => !st.skip.includes(k)), left: open.length, n: list.length };
}
function finish(outcome) {
  const t = now();
  log('Resüsitasyon sonlandırıldı · ' + outcome, t);
  st.on = false; st.end = t; st.outcome = outcome; save();
  const hist = store.get('arrestLog') || []; hist.unshift(st); store.set('arrestLog', hist.slice(0, MAXLOG));
  report = st; fromHist = false; store.set('arrest', null); st = null; view = 'report'; modal = null; metro(false); awake(false); paint(true);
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
  h.innerHTML = (view === 'run' ? runHtml() : view === 'history' ? histHtml() : reportHtml()) + (modal ? modalHtml() : '') + '<div id="ar-toast"></div>';
  h.scrollTop = top ? 0 : keep;
  tick();
}
function counter(kind, label) {
  return '<div class="ar-cnt"><div class="ar-cl">' + label + '</div><div class="ar-cn">' + st[kind].length + '</div>' +
    '<div class="ar-cs" data-sub="' + kind + '"></div>' +
    '<div class="ar-pm"><button data-ar="minus" data-k="' + kind + '" aria-label="azalt">−</button><button data-ar="plus" data-k="' + kind + '" class="plus" aria-label="artır">+</button></div></div>';
}
const toggle = (k, l) => '<button class="ar-tgl ' + (st[k] ? 'on' : '') + '" data-ar="toggle" data-k="' + k + '"><span class="ar-dot"></span>' + l + '</button>';
const seg = (act, k, v, opts) => '<div class="ar-seg">' + opts.map(([l, val, cls]) => '<button data-ar="' + act + '" data-k="' + k + '" data-v="' + val + '" class="' + cls + (v === val ? ' on' : '') + '">' + l + '</button>').join('') + '</div>';
function runHtml() {
  const aa = AA[st.aaDrug];
  const head = '<div class="ar-head">' +
    '<div class="ar-b1 ' + (st.rosc ? 'rosc' : '') + '"><button class="ar-time" data-ar="editt"><span class="ar-lbl">' + (st.rosc ? 'ROSC · ' : '') + 'SÜRE ✎</span><span id="ar-t">00:00</span><span class="ar-split" id="ar-split"></span></button>' +
    '<div class="ar-b1btn">' + (st.rosc ? '<button class="ar-sw2 arr" data-ar="rearrest">ARREST</button>' : '<button class="ar-sw2" data-ar="rosc">ROSC</button>') +
    '<button class="ar-end" data-ar="endask">Sonlandır</button></div></div>' +
    '<div class="ar-b2"><div class="ar-cnts">' + counter('shocks', 'Şok') + counter('adr', 'Adrenalin') + counter('aa', '<span data-ar="aadrug" class="ar-sw">' + aa.name + '</span>') + '</div>' +
    '<div class="ar-tgls">' + toggle('auto', 'Oto. artır') + toggle('metro', 'Metronom') + toggle('voice', 'Sesli') + '</div></div>' +
    '<div class="ar-b3" id="ar-b3"><span class="ar-plbl" id="ar-plbl">Nabız</span>' +
    (st.rosc ? '<span class="ar-rosc" id="ar-rosct"></span>'
      : '<button class="ar-p var" data-ar="pulse" data-v="1">VAR</button><button class="ar-p yok" data-ar="pulse" data-v="0">YOK</button>') + '</div></div>';

  let b = '<div class="ar-body">';
  if (st.rosc) b += '<section class="ar-card ar-post"><h3>ROSC sonrası</h3><ul>' +
    ['SpO₂ %94–98', 'EtCO₂ 35–45 mmHg', 'Sistolik KB > 100, OAB > 65', '12 derivasyonlu EKG', 'Glukoz, kan gazı, K⁺', 'Ateşi önle', 'Nedeni ara: 5H 5T']
      .map((x) => '<li>' + x + '</li>').join('') + '</ul></section>';
  // koç: iki sekme (5H 5T · POCUS)
  const tab = st.ctab || 'h', cn = coachNext(tab), ch = coachNext('h'), cp = coachNext('po');
  const tabs = '<div class="ar-ctabs">' + [['h', '5H 5T', ch], ['po', 'POCUS', cp]].map(([v, l, x]) => '<button data-ar="ctab" data-v="' + v + '" class="' + (tab === v ? 'on' : '') + '">' + l + ' <span>' + (x.n - x.left) + '/' + x.n + '</span></button>').join('') + '</div>';
  if (cn.q) {
    const [k, q, sub, opts] = cn.q, po = k.startsWith('p:');
    const bt = opts || (po ? [['Var', 'var', 'r'], ['Yok', 'yok', 'g'], ['Değerlendirilmedi', 'yd', 'n']] : [['Var', 'var', 'r'], ['Yok', 'yok', 'g']]);
    b += '<section class="ar-coach" id="ar-coach"><div class="ar-ck">KOÇ SORUYOR</div>' + tabs +
      '<div class="ar-cq">' + esc(q) + '</div><div class="ar-csub">' + esc(sub) + '</div><div class="ar-cbtn' + (po ? ' po' : '') + '">' +
      bt.map(([l, v, c]) => '<button data-ar="coach" data-k="' + k + '" data-v="' + v + '" class="' + c + '">' + l + '</button>').join('') +
      (!opts ? '<button data-ar="coach" data-k="' + k + '" data-v="later" class="later">Sonra sor</button>' : '') + '</div></section>';
  } else b += '<section class="ar-coach done" id="ar-coach"><div class="ar-ck">KOÇ SORUYOR</div>' + tabs + '<div class="ar-cq">' +
    (cn.left ? 'Bu tur için soru kalmadı</div><div class="ar-csub">Ertelenen ' + cn.left + ' soru yeni turda tekrar gelecek.</div>' : '✓ ' + (tab === 'po' ? 'POCUS' : '5H 5T') + ' tamam</div>') + '</section>';
  // 5H 5T
  const marked = Object.keys(st.h).length, varH = HT.filter(([k]) => st.h[k] === 'var').map(([, l]) => l);
  const row = ([k, l]) => '<div class="ar-h ' + (st.h[k] || '') + '"><b>' + l + '</b>' + seg('h', k, st.h[k], [['Var', 'var', 'var'], ['Yok', 'yok', 'yok']]) + '</div>';
  b += '<section class="ar-card" id="ar-5h5t"><h3>5H 5T <span class="ar-badge">' + marked + ' / 10</span></h3>' +
    (varH.length ? '<div class="ar-alert">Var: ' + esc(varH.join(', ')) + '</div>' : '') +
    '<div class="ar-sub">5H</div>' + H5.map(row).join('') + '<div class="ar-sub">5T</div>' + T5.map(row).join('') + '</section>';
  // POCUS
  let g0 = '';
  b += '<section class="ar-card" id="ar-pocus"><h3>POCUS <span class="ar-badge">' + Object.keys(st.po).length + ' / ' + PO.length + '</span></h3>' +
    PO.map(([k, g, l]) => { const hd = g !== g0 ? '<div class="ar-sub">' + g + '</div>' : ''; g0 = g;
      return hd + '<div class="ar-po"><b>' + l + '</b>' + seg('po', k, st.po[k], [['Var', 'var', 'var'], ['Yok', 'yok', 'yok'], ['Değerlendirilmedi', 'yd', 'yd']]) + '</div>'; }).join('') +
    '<p class="ar-note">Tamponad, pnömotoraks ve sıvı "var" işaretlenince 5H 5T\'ye de yazılır.</p></section>';
  // ritim
  const lastR = st.rhythm.length ? st.rhythm[st.rhythm.length - 1] : null, note = lastR && (RHY_NOTE[lastR.k] || RHY_NOTE[lastR.sh]);
  b += '<section class="ar-card"><h3>' + (st.rosc ? 'Nabızlı ritim' : 'Ritim') + (lastR ? ' <span class="ar-badge">' + esc(lastR.txt) + ' · ' + at(lastR.t) + '</span>' : '') + '</h3><div class="ar-chips">' +
    (st.rosc ? RHY_P : RHY).map(([k, l]) => '<button data-ar="rhy" data-v="' + k + '" class="' + (lastR && lastR.k === k ? 'on' : '') + '">' + l + '</button>').join('') + '</div>' +
    (note ? '<p class="ar-note">' + note.replace('amiodaron', aa.name.toLowerCase()) + '</p>' : '') + '</section>';
  // girişimler
  b += '<section class="ar-card"><h3>Girişimler</h3><div class="ar-chips">' +
    ACTS.map(([k, l]) => '<button data-ar="act" data-k="' + k + '" class="' + (st.acts[k] ? 'on' : '') + '">' + l + (st.acts[k] ? ' · ' + at(st.acts[k]) : '') + '</button>').join('') + '</div></section>';
  b += '<section class="ar-card"><h3>Olay kaydı</h3><ol class="ar-log">' + st.ev.slice().reverse().map((e) => '<li><time>' + at(e.t) + '</time><span>' + esc(e.txt) + '</span></li>').join('') + '</ol></section>';
  b += '<p class="ar-foot">ERC 2025 ve AHA 2025 akışına göre. Uygulama hatırlatır, karar ekibindir.</p></div>';
  return head + b;
}
function summary(r) {
  const aa = AA[r.aaDrug];
  const aaMg = r.aaDrug === 'amio' ? r.aa.reduce((s, _, i) => s + (i === 0 ? 300 : 150), 0) + ' mg' : r.aa.length + ' doz';
  const hv = (v) => HT.filter(([k]) => r.h[k] === v).map(([, l]) => l);
  const pv = (v) => PO.filter(([k]) => r.po[k] === v).map(([, , l]) => l);
  return {
    pt: phaseTimes(r, r.end), phs: (r.ph || []).map((p, i, a) => (p.k === 'rosc' ? 'ROSC' : 'Arrest') + ' ' + fmt(p.t - r.t0) + '–' + fmt((i + 1 < a.length ? a[i + 1].t : r.end) - r.t0)),
    dur: fmt(r.end - r.t0), aaMg, aa, yes: hv('var'), no: hv('yok'), unk: HT.filter(([k]) => !r.h[k]).map(([, l]) => l),
    pvar: pv('var'), pyok: pv('yok'), pyd: PO.filter(([k]) => !r.po[k] || r.po[k] === 'yd').map(([, , l]) => l),
    rh: r.rhythm.map((x) => x.txt + ' (' + fmt(x.t - r.t0) + ')'),
    acts: ACTS.filter(([k]) => r.acts[k]).map(([k, l]) => l + ' (' + fmt(r.acts[k] - r.t0) + ')'),
  };
}
function reportText(r) {
  const s = summary(r);
  return ['RESÜSİTASYON DÖKÜMÜ · ' + new Date(r.t0).toLocaleDateString('tr-TR'),
    'Başlangıç ' + clock(r.t0) + ' · Bitiş ' + clock(r.end) + ' · Süre ' + s.dur, 'Sonuç: ' + r.outcome,
    'Arrest süresi: ' + fmt(s.pt.arrest) + ' · ROSC süresi: ' + fmt(s.pt.rosc), 'Akış: ' + s.phs.join(', '),
    'Tur: ' + r.round + ' · Şok: ' + r.shocks.length, 'Adrenalin: ' + r.adr.length + ' × 1 mg', s.aa.name + ': ' + r.aa.length + ' doz (' + s.aaMg + ')',
    'ROSC: ' + (r.roscs.length ? r.roscs.map((t) => fmt(t - r.t0)).join(', ') : 'yok'),
    'Ritimler: ' + (s.rh.join(', ') || '–'), 'Girişimler: ' + (s.acts.join(', ') || '–'),
    '5H 5T var: ' + (s.yes.join(', ') || '–'), '5H 5T yok: ' + (s.no.join(', ') || '–'), '5H 5T değerlendirilmedi: ' + (s.unk.join(', ') || '–'),
    'POCUS var: ' + (s.pvar.join(', ') || '–'), 'POCUS yok: ' + (s.pyok.join(', ') || '–'), 'POCUS değerlendirilmedi: ' + (s.pyd.join(', ') || '–'),
    '', 'OLAY KAYDI', ...r.ev.map((e) => fmt(e.t - r.t0) + '  ' + e.txt), '', 'İvedilikle · Arrest koçu'].join('\n');
}
function reportHtml() {
  const r = report, s = summary(r);
  const tile = (n, l, c) => '<div class="ar-tile ' + (c || '') + '"><b>' + n + '</b><span>' + l + '</span></div>';
  const line = (l, v, cls) => '<div class="ar-rl ' + (cls || '') + '"><span>' + l + '</span><b>' + (esc(v) || '–') + '</b></div>';
  return '<div class="ar-rep"><div class="ar-rhead"><button data-ar="close" class="ar-x" aria-label="kapat">✕</button><div><h2>Resüsitasyon dökümü</h2><span>' +
    new Date(r.t0).toLocaleDateString('tr-TR', { day: 'numeric', month: 'long', year: 'numeric' }) + ' · ' + clock(r.t0) + '–' + clock(r.end) + '</span></div></div>' +
    '<div class="ar-out ' + (/Post|ROSC/.test(r.outcome) ? 'ok' : '') + '">' + esc(r.outcome) + '</div>' +
    '<div class="ar-tiles">' + tile(s.dur, 'toplam') + tile(fmt(s.pt.arrest), 'arrest') + tile(fmt(s.pt.rosc), 'ROSC', 'g') +
    tile(r.shocks.length, 'şok') + tile(r.adr.length + ' mg', 'adrenalin') + tile(s.aaMg, s.aa.name.toLowerCase()) + '</div>' +
    '<section class="ar-card"><h3>Akış <span class="ar-badge">' + r.round + ' tur</span></h3>' + (r.ph || []).map((p, i, a) => '<div class="ar-phase ' + p.k + '"><b>' + (p.k === 'rosc' ? 'ROSC' : 'Arrest') + '</b><span>' +
      fmt(p.t - r.t0) + ' – ' + fmt((i + 1 < a.length ? a[i + 1].t : r.end) - r.t0) + '</span><em>' + fmt((i + 1 < a.length ? a[i + 1].t : r.end) - p.t) + '</em></div>').join('') + '</section>' +
    '<div class="ar-actions"><button data-ar="share" class="ar-btn red">Paylaş</button><button data-ar="copy" class="ar-btn">Kopyala</button></div>' +
    '<section class="ar-card"><h3>5H 5T</h3>' + line('Var', s.yes.join(', '), 'v') + line('Yok', s.no.join(', ')) + line('Değerlendirilmedi', s.unk.join(', '), 'm') + '</section>' +
    '<section class="ar-card"><h3>POCUS</h3>' + line('Var', s.pvar.join(', '), 'v') + line('Yok', s.pyok.join(', ')) + line('Değerlendirilmedi', s.pyd.join(', '), 'm') + '</section>' +
    '<section class="ar-card"><h3>Ritim ve girişimler</h3>' + line('Ritimler', s.rh.join(' → ')) + line('Girişimler', s.acts.join(', ')) + '</section>' +
    '<section class="ar-card"><h3>Olay kaydı</h3><ol class="ar-log">' + r.ev.map((e) => '<li><time>' + fmt(e.t - r.t0) + '</time><span>' + esc(e.txt) + '</span></li>').join('') + '</ol></section>' +
    '<div class="ar-actions"><button data-ar="delask" class="ar-btn ghost">Kaydı sil</button><button data-ar="close" class="ar-btn">Kapat</button></div>' +
    '<p class="ar-foot">Bu döküm yalnız bu telefonda saklanır. Son ' + MAXLOG + ' arrest tutulur, yenisi gelince en eskisi silinir.</p></div>';
}
function histHtml() {
  const h = store.get('arrestLog') || [];
  return '<div class="ar-rep"><div class="ar-rhead"><button data-ar="close" class="ar-x" aria-label="kapat">✕</button><div><h2>Geçmiş arrestler</h2><span>' + h.length + ' / ' + MAXLOG + ' kayıt · yalnız bu telefonda</span></div></div>' +
    h.map((r) => { const pt = phaseTimes(r, r.end); return '<button class="ar-hrow" data-ar="openrep" data-v="' + r.t0 + '"><span class="d">' +
      new Date(r.t0).toLocaleDateString('tr-TR', { day: 'numeric', month: 'short' }) + '<b>' + clock(r.t0) + '</b></span><span class="m"><b class="' + (/Post|ROSC/.test(r.outcome) ? 'ok' : '') + '">' + esc(r.outcome) + '</b>' +
      fmt(r.end - r.t0) + ' · ' + r.shocks.length + ' şok · ' + r.adr.length + ' mg adr.' + (r.roscs.length ? ' · ROSC ' + fmt(pt.rosc) : '') + '</span><span class="c">›</span></button>'; }).join('') +
    '<p class="ar-foot">' + MAXLOG + ' kayıttan sonra her yeni arrestte en eski kayıt silinir.</p></div>';
}
function modalHtml() {
  if (modal === 'del') return '<div class="ar-modal"><div class="ar-mi"><h2>Bu kayıt silinsin mi?</h2><p>Geri alınamaz.</p><button class="ar-go" data-ar="del">SİL</button><button class="ar-btn" data-ar="cancel">Vazgeç</button></div></div>';
  if (modal === 'start') {
    const last = (store.get('arrestLog') || [])[0];
    return '<div class="ar-modal"><div class="ar-mi"><div class="ar-heart">' + HEART + '</div><h2>Arrest başlatılsın mı?</h2>' +
      '<p>Süre hemen başlar. Her 2 dakikada nabız kontrolü için uyarır.</p>' +
      '<button class="ar-go" data-ar="start">BAŞLAT</button><button class="ar-btn" data-ar="cancel">Vazgeç</button>' +
      (last ? '<button class="ar-link" data-ar="hist">Geçmiş arrestler (' + (store.get('arrestLog') || []).length + ')</button>' : '') + '</div></div>';
  }
  if (modal === 'end') {
    return '<div class="ar-modal"><div class="ar-mi"><h2>Resüsitasyon sonlandırılsın mı?</h2>' +
      '<button class="ar-btn green" data-ar="end" data-v="Post-arrest bakım">Post-arrest bakım</button>' +
      '<button class="ar-btn" data-ar="end" data-v="Eksitus">Eksitus</button>' +
      '<button class="ar-btn ghost" data-ar="cancel">Vazgeç, devam et</button></div></div>';
  }
  if (modal === 'rhy') {
    const list = st.rosc ? RHY_P : RHY;
    return '<div class="ar-modal"><div class="ar-mi"><h2>' + (st.rosc ? 'Nabız var · ritim ne?' : 'Ritim ne?') + '</h2>' +
      '<div class="ar-rgrid">' + list.map(([k, l, sh]) => '<button data-ar="rhy" data-v="' + k + '" class="' + (sh === 1 ? 'sh' : sh === -1 ? 'pl' : '') + '">' + l + '</button>').join('') + '</div>' +
      '<button class="ar-btn ghost" data-ar="rhyskip">Geç</button></div></div>';
  }
  if (modal === 'time') {
    return '<div class="ar-modal"><div class="ar-mi"><h2>Süreyi düzelt</h2><p>Arrest daha önce başladıysa süreyi ileri al. Sayaçlar ve tur değişmez.</p>' +
      '<div class="ar-tbig" id="ar-tedit">00:00</div><div class="ar-tgrid">' +
      [['−1 dk', -60], ['−10 sn', -10], ['+10 sn', 10], ['+1 dk', 60]].map(([l, d]) => '<button data-ar="tstep" data-v="' + d + '">' + l + '</button>').join('') +
      '</div><button class="ar-go" data-ar="tsave">KAYDET</button><button class="ar-btn" data-ar="cancel">Vazgeç</button></div></div>';
  }
  return '';
}
const HEART = '<svg viewBox="0 0 48 48"><path d="M24 41S6 30 6 17.5C6 11.7 10.5 7.5 15.6 7.5c3.6 0 6.6 2 8.4 4.9 1.8-2.9 4.8-4.9 8.4-4.9C37.5 7.5 42 11.7 42 17.5 42 30 24 41 24 41z" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linejoin="round"/><path d="M9 24h9l3-6 5 12 3-6h10" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>';

// her çeyrek saniye: yalnız metinler ve uyarı sınıfları
function tick() {
  const tt = $('#ar-toast');
  if (tt) { if (toast && now() < toastT) { tt.className = 'shown'; const m = esc(toast.msg) + (toast.undo ? '<button data-ar="undo" data-k="' + toast.undo + '">Geri al</button>' : ''); if (tt.innerHTML !== m) tt.innerHTML = m; } else { tt.className = ''; toast = null; } }
  if (view !== 'run' || !st) return;
  tickAuto();
  const t = now(), c = t - st.cyc0, el = $('#ar-t'); if (!el) return;
  el.textContent = fmt(t - st.t0);
  const te = $('#ar-tedit'); if (te) te.textContent = fmt(t - st.t0 + edit * 1000);
  const b3 = $('#ar-b3'), lbl = $('#ar-plbl'), head = $('.ar-head'), pt = phaseTimes(st, t);
  const sp = $('#ar-split'); if (sp) sp.textContent = st.roscs.length ? 'Arrest ' + fmt(pt.arrest) + ' · ROSC ' + fmt(pt.rosc) : 'Tur ' + st.round;
  const rt = $('#ar-rosct'); if (rt) rt.textContent = 'ROSC ' + fmt(t - st.ph[st.ph.length - 1].t);
  const due = !st.rosc && c >= CYCLE, pre = !st.rosc && !due && c >= CYCLE - PRE;
  head.classList.toggle('pre', pre); head.classList.toggle('due', due); b3.classList.toggle('due', due); b3.classList.toggle('pre', pre);
  document.querySelectorAll('.ar-p').forEach((x) => { x.disabled = !due; });
  if (lbl) lbl.textContent = st.rosc ? 'Nabız var' : due ? 'NABIZ KONTROLÜ' + (c - CYCLE > 5000 ? ' +' + fmt(c - CYCLE) : '') : pre ? 'Şarj et ' + fmt(CYCLE - c) : 'Tur ' + st.round + ' · ' + fmt(CYCLE - c);
  const sa = $('[data-sub="adr"]');
  if (sa) { const nx = nextAdr(); sa.textContent = !st.adr.length ? 'ilk doz: +' : st.rosc ? 'durdu' : st.auto ? 'sonraki ' + fmt(nx - t) : 'son ' + fmt(t - st.adr[st.adr.length - 1]);
    sa.classList.toggle('hot', !!st.adr.length && !st.rosc && (st.auto ? nx - t < 30000 : t - st.adr[st.adr.length - 1] >= 180000)); }
  const ss = $('[data-sub="shocks"]'); if (ss) ss.textContent = 'elle';
  const sb = $('[data-sub="aa"]'); if (sb) { const n = st.aa.length, aa = AA[st.aaDrug]; sb.textContent = n === 0 ? aa.d1 : n === 1 ? aa.d2 : 'tamam'; }
  // uyarılar: her tur bir kez
  if (pre && alarm.pre !== st.round) { alarm.pre = st.round; beep(1, 660); buzz(150); say('On beş saniye sonra nabız kontrolü. Şarj et.'); }
  if (due && alarm.due !== st.round) { alarm.due = st.round; beep(3, 988); buzz(800); say('Nabız kontrolü. Tur ' + st.round + ' bitti.'); }
  if (!st.rosc && c >= COACH_AT && c < CYCLE - PRE && alarm.coach !== st.round) {
    alarm.coach = st.round; const q = coachNext(st.ctab || 'h').q;
    if (q) { const box = $('#ar-coach'); if (box) { box.classList.remove('ping'); void box.offsetWidth; box.classList.add('ping'); } say(q[1]); }
  }
}

// ---------- olaylar ----------
document.addEventListener('click', (ev) => {
  const b = ev.target.closest('[data-ar]'); if (!b || !$('#arrest') || !$('#arrest').contains(b)) return;
  ev.stopPropagation();
  const d = b.dataset;
  switch (d.ar) {
    case 'start': return start();
    case 'cancel': modal = null; edit = 0; return paint();
    case 'hist': modal = null; view = 'history'; report = null; return paint(true);
    case 'openrep': report = (store.get('arrestLog') || []).find((x) => String(x.t0) === d.v); fromHist = true; view = 'report'; return paint(true);
    case 'delask': modal = 'del'; return paint();
    case 'del': { const h = (store.get('arrestLog') || []).filter((x) => x.t0 !== report.t0); store.set('arrestLog', h); modal = null; report = null; view = h.length ? 'history' : null; flash('Kayıt silindi'); return paint(true); }
    case 'endask': modal = 'end'; return paint();
    case 'end': return finish(d.v);
    case 'close': if (view === 'report' && fromHist) { view = 'history'; report = null; fromHist = false; return paint(true); } view = null; report = null; fromHist = false; return paint();
    case 'plus': return count(d.k, 1);
    case 'minus': return count(d.k, -1);
    case 'undo': toast = null; return count(d.k, -1);
    case 'toggle': {
      st[d.k] = !st[d.k]; const on = st[d.k];
      if (d.k === 'auto') { log('Otomatik artırma ' + (on ? 'açıldı' : 'kapatıldı')); flash(on ? 'Adrenalin 4 dk\'da bir, ' + AA[st.aaDrug].name.toLowerCase() + ' 3. ve 5. şoktan sonra artacak' : 'Otomatik artırma kapalı'); }
      if (d.k === 'metro') { metro(on); flash(on ? 'Metronom açık · dakikada ' + BPM : 'Metronom kapalı'); }
      if (d.k === 'voice') { flash(on ? 'Sesli uyarı açık' : 'Sesli uyarı kapalı'); if (on) say('Sesli uyarı açık.'); }
      save(); return paint();
    }
    case 'aadrug': if (st.aa.length) { flash('Doz verildikten sonra ilaç değiştirilemez'); return paint(); } st.aaDrug = st.aaDrug === 'amio' ? 'lido' : 'amio'; save(); return paint();
    case 'pulse': if (b.disabled) return; return pulse(d.v === '1');
    case 'rearrest': return rearrest();
    case 'rosc': return rosc();
    case 'ctab': st.ctab = d.v; save(); return paint();
    case 'coach': if (d.v === 'later') { st.skip.push(d.k); } else answer(d.k, d.v); save(); return paint();
    case 'h': setH(d.k, st.h[d.k] === d.v ? null : d.v); save(); return paint();
    case 'po': setPo(d.k, d.v); save(); return paint();
    case 'rhy': { const r = RHY_ALL.find((x) => x[0] === d.v); st.rhythm.push({ k: r[0], txt: r[1], sh: r[2], t: now() }); log('Ritim: ' + r[1]); if (modal === 'rhy') modal = null; save(); return paint(); }
    case 'rhyskip': modal = null; return paint();
    case 'act': { if (st.acts[d.k]) return; st.acts[d.k] = now(); if (d.k === 'iv') st.chk.damar = 'ok'; log(ACTS.find((x) => x[0] === d.k)[1]); save(); return paint(); }
    case 'editt': modal = 'time'; edit = 0; return paint();
    case 'tstep': edit = Math.max(-Math.floor((now() - st.t0) / 1000), edit + +d.v); return tick();
    case 'tsave': if (edit) { st.t0 -= edit * 1000; st.ph[0].t = st.t0; st.ev = st.ev.filter((e) => !e.start); log('Süre elle düzeltildi: ' + (edit > 0 ? '+' : '−') + fmt(Math.abs(edit) * 1000)); st.ev.unshift({ t: st.t0, txt: 'Arrest başlangıcı (elle düzeltildi)', start: 1 }); st.ev.sort((a, b) => a.t - b.t); } modal = null; edit = 0; save(); return paint();
    case 'share': { const txt = reportText(report);
      try { if (A && A.shareText) return A.shareText(txt); if (navigator.share) return navigator.share({ title: 'Resüsitasyon dökümü', text: txt }); } catch (e) { }
      try { navigator.clipboard.writeText(txt); } catch (e) { } flash('Döküm panoya kopyalandı'); return paint(); }
    case 'copy': { try { navigator.clipboard.writeText(reportText(report)); } catch (e) { } flash('Döküm panoya kopyalandı'); return paint(); }
  }
}, true);

window.Arrest = {
  open() { if (st && st.on) { view = 'run'; return paint(); } modal = 'start'; paint(); },
  live() { return !!(st && st.on); },
  isOpen() { return !!view || !!modal; },
  back() {
    if (modal) { modal = null; edit = 0; paint(); return true; }
    if (view === 'report' && fromHist) { view = 'history'; report = null; fromHist = false; paint(true); return true; }
    if (view === 'report' || view === 'history') { view = null; report = null; paint(); return true; }
    if (view === 'run') { flash('Arrest sürüyor · bitirmek için Sonlandır'); paint(); return true; }
    return false;
  },
};
setInterval(tick, 250);
if (view === 'run') { awake(true); setTimeout(() => { if (st.metro) metro(true); paint(true); }, 0); }
})();

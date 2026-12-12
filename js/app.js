(function () {
  'use strict';
  const D = window.SUHYUN_DATA;
  const $ = (s) => document.querySelector(s);
  const KEY = 'suhyun-dress-v1';
  const BODY_Z = 20;
  const SLOT_ORDER = ['hair', 'hat', 'eyes', 'face', 'top', 'dress', 'bottom', 'shoes', 'neck', 'back', 'hand'];
  const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;

  const itemById = Object.fromEntries(D.items.map((i) => [i.id, i]));
  const charById = Object.fromEntries(D.characters.map((c) => [c.id, c]));

  /* ---------- 상태 ---------- */
  let state = { char: D.characters[0].id, tone: D.tones[0].id, theme: D.themes[0].id, worn: {}, tints: {}, sound: true };
  let focus = null; // 색을 바꾸려고 고른 부위
  try {
    const saved = JSON.parse(localStorage.getItem(KEY) || 'null');
    if (saved) {
      if (charById[saved.char]) state.char = saved.char;
      if (D.tones.some((t) => t.id === saved.tone)) state.tone = saved.tone;
      if (D.themes.some((t) => t.id === saved.theme)) state.theme = saved.theme;
      state.sound = saved.sound !== false;
      for (const [slot, id] of Object.entries(saved.worn || {})) {
        if (itemById[id] && itemById[id].slot === slot) state.worn[slot] = id;
      }
      for (const [slot, c] of Object.entries(saved.tints || {})) {
        if (state.worn[slot] && /^#[0-9a-f]{6}$/i.test(c)) state.tints[slot] = c;
      }
    }
  } catch (e) { /* 저장된 값이 없거나 망가졌으면 처음부터 */ }
  if (!state.worn.hair) state.worn.hair = charById[state.char].defaultHair;

  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) {} };

  /* ---------- 색 바꾸기 (SVG 글자 속 '주인공 색'을 바꿔서 그려요) ---------- */
  const BUNDLE = window.SUHYUN_SVG || {}, TINTS = window.SUHYUN_TINT || {};
  const tintHex = (item) => item.tint || TINTS[item.src];
  const canTint = (item) => !!(tintHex(item) && BUNDLE[item.src]);
  const tintCache = new Map();
  function srcOf(item, which, color) {
    const path = item[which];
    if (!path) return null;
    const base = tintHex(item), svg = BUNDLE[path];
    if (!color || !base || !svg || color.toLowerCase() === base.toLowerCase()) return path;
    const key = path + '|' + color;
    let url = tintCache.get(key);
    if (!url) {
      url = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svg.replace(new RegExp(base, 'gi'), color));
      tintCache.set(key, url);
    }
    return url;
  }

  /* ---------- 소리 ---------- */
  let audio;
  function tone(freqs, dur = 0.09, type = 'sine', gain = 0.12) {
    if (!state.sound) return;
    try {
      audio = audio || new (window.AudioContext || window.webkitAudioContext)();
      freqs.forEach((f, i) => {
        const t0 = audio.currentTime + i * dur * 0.9;
        const o = audio.createOscillator(), g = audio.createGain();
        o.type = type; o.frequency.value = f;
        g.gain.setValueAtTime(gain, t0);
        g.gain.exponentialRampToValueAtTime(0.0001, t0 + dur * 1.6);
        o.connect(g).connect(audio.destination);
        o.start(t0); o.stop(t0 + dur * 1.7);
      });
    } catch (e) {}
  }
  const sfx = {
    wear: () => tone([660, 880], 0.07, 'triangle'),
    take: () => tone([440, 330], 0.06, 'triangle', 0.09),
    tada: () => tone([523, 659, 784, 1047], 0.09, 'triangle'),
    tap:  () => tone([520], 0.05, 'sine', 0.08)
  };

  /* ---------- 토스트 ---------- */
  let toastTimer;
  function toast(msg) {
    const el = $('#toast');
    el.textContent = msg; el.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => el.classList.remove('show'), 2200);
  }

  /* ---------- 캐릭터 그림 ---------- */
  const layerEls = new Map(); // key -> <img>
  function layersFor(st) {
    const list = [{ key: 'base', src: `assets/base/${st.char}-${st.tone}.svg`, z: BODY_Z }];
    for (const [slot, id] of Object.entries(st.worn)) {
      const it = itemById[id], sd = D.slots[slot];
      if (!it || !sd) continue;
      const tint = st.tints && st.tints[slot];
      list.push({ key: slot + ':front', src: srcOf(it, 'src', tint), z: sd.z });
      if (it.back) list.push({ key: slot + ':back', src: srcOf(it, 'back', tint), z: sd.backZ || 15 });
    }
    return list;
  }
  const desiredLayers = () => layersFor(state);
  function renderStage(opts = {}) {
    const box = $('#layers');
    const want = desiredLayers();
    const keep = new Set(want.map((l) => l.key));
    for (const [key, el] of layerEls) {
      if (!keep.has(key)) { el.remove(); layerEls.delete(key); }
    }
    for (const l of want) {
      let el = layerEls.get(l.key);
      if (!el) {
        el = new Image(); el.alt = ''; el.draggable = false;
        if (!opts.quiet && l.key !== 'base') el.classList.add('pop');
        box.appendChild(el);
        layerEls.set(l.key, el);
      }
      if (el.getAttribute('src') !== l.src) el.src = l.src;
      el.style.zIndex = l.z;
      el.dataset.z = l.z;
    }
    const worn = Object.values(state.worn).map((id) => itemById[id] && itemById[id].name).filter(Boolean);
    $('#stage').setAttribute('aria-label', worn.length ? '입은 것: ' + worn.join(', ') : '옷을 입지 않은 캐릭터');
  }

  /* ---------- 반짝이 ---------- */
  function sparkle(slot) {
    if (reduceMotion) return;
    const a = (D.slots[slot] && D.slots[slot].anchor) || [200, 300];
    const box = $('#sparks');
    for (let i = 0; i < 7; i++) {
      const s = document.createElement('i');
      s.className = 'spark';
      const ang = (Math.PI * 2 * i) / 7 + Math.random() * 0.6, dist = 40 + Math.random() * 40;
      s.style.left = (a[0] / 4) + '%'; s.style.top = (a[1] / 7) + '%';
      s.style.setProperty('--dx', Math.cos(ang) * dist + 'px');
      s.style.setProperty('--dy', Math.sin(ang) * dist + 'px');
      s.style.animationDelay = Math.random() * 0.08 + 's';
      box.appendChild(s);
      setTimeout(() => s.remove(), 900);
    }
  }

  /* ---------- 입히기 / 벗기기 ---------- */
  function wear(item, silent) {
    const slot = item.slot;
    if (state.worn[slot] === item.id) {
      delete state.worn[slot]; delete state.tints[slot];
      if (focus === slot) focus = null;
      if (!silent) sfx.take();
    } else {
      for (const other of D.conflicts[slot] || []) { delete state.worn[other]; delete state.tints[other]; if (focus === other) focus = null; }
      state.worn[slot] = item.id; delete state.tints[slot];
      focus = slot;
      if (!silent) { sfx.wear(); sparkle(slot); }
    }
  }
  function onItem(item) {
    wear(item);
    save(); renderStage(); markWorn();
  }

  /* ---------- 옷장 ---------- */
  function cropStyle(crop) {
    const [x, y, s] = crop;
    return `width:${(400 / s) * 100}%;left:${(-x / s) * 100}%;top:${(-y / s) * 100}%`;
  }
  function renderItems() {
    const box = $('#items');
    box.replaceChildren();
    const mine = D.items.filter((i) => i.theme === state.theme);
    for (const slot of SLOT_ORDER) {
      const list = mine.filter((i) => i.slot === slot);
      if (!list.length) continue;
      const sd = D.slots[slot];
      const h = document.createElement('div');
      h.className = 'slot-title';
      h.innerHTML = `<span aria-hidden="true">${sd.icon}</span><span>${sd.label}</span>`;
      const row = document.createElement('div');
      row.className = 'row';
      for (const it of list) {
        const b = document.createElement('button');
        b.type = 'button'; b.className = 'item'; b.dataset.id = it.id;
        b.setAttribute('aria-label', it.name);
        const crop = it.crop || sd.crop;
        const imgs = (it.back ? `<img data-r="back" src="${it.back}" alt="" style="${cropStyle(crop)}">` : '') + `<img data-r="src" src="${it.src}" alt="" style="${cropStyle(crop)}">`;
        b.innerHTML = `<span class="thumb">${imgs}</span><span class="name">${it.name}</span>`;
        b.addEventListener('click', () => onItem(it));
        row.appendChild(b);
      }
      box.append(h, row);
    }
    markWorn();
    box.scrollTop = 0;
  }
  function markWorn() {
    const wornIds = new Set(Object.values(state.worn));
    document.querySelectorAll('.item').forEach((b) => {
      const it = itemById[b.dataset.id], on = wornIds.has(it.id);
      b.setAttribute('aria-pressed', on);
      const color = on ? state.tints[it.slot] : null;
      b.querySelectorAll('img').forEach((im) => { const s = srcOf(it, im.dataset.r, color); if (im.getAttribute('src') !== s) im.src = s; });
    });
    renderPaint();
  }

  /* ---------- 색 고르기 줄 ---------- */
  function buildPaint() {
    const box = $('#paint-colors');
    for (const c of D.palette || []) {
      const b = document.createElement('button');
      b.type = 'button'; b.className = 'swatch'; b.dataset.color = c;
      b.style.background = c; b.setAttribute('aria-label', '색 ' + c);
      b.addEventListener('click', () => paintWith(c));
      box.appendChild(b);
    }
    const r = document.createElement('button');
    r.type = 'button'; r.className = 'swatch original'; r.id = 'paint-reset';
    r.textContent = '↺'; r.setAttribute('aria-label', '원래 색으로');
    r.addEventListener('click', () => paintWith(null));
    box.appendChild(r);
  }
  function paintWith(color) {
    if (!focus || !state.worn[focus]) return;
    if (color) state.tints[focus] = color; else delete state.tints[focus];
    sfx.tap(); if (color) sparkle(focus);
    save(); renderStage({ quiet: true }); markWorn();
  }
  function renderPaint() {
    const bar = $('#paint');
    const slots = SLOT_ORDER.filter((s) => state.worn[s] && canTint(itemById[state.worn[s]]));
    if (!slots.length) { bar.hidden = true; return; }
    if (!focus || !slots.includes(focus)) focus = slots[slots.length - 1];
    bar.hidden = false;
    const worn = $('#paint-worn'); worn.replaceChildren(); worn.hidden = slots.length < 2;
    for (const s of slots) {
      const it = itemById[state.worn[s]];
      const b = document.createElement('button');
      b.type = 'button'; b.className = 'pchip'; b.setAttribute('aria-label', it.name + ' 색 바꾸기');
      b.setAttribute('aria-pressed', s === focus);
      b.textContent = D.slots[s].icon;
      b.addEventListener('click', () => { focus = s; sfx.tap(); renderPaint(); });
      worn.appendChild(b);
    }
    const cur = (state.tints[focus] || '').toLowerCase();
    document.querySelectorAll('#paint-colors .swatch[data-color]').forEach((b) => b.setAttribute('aria-pressed', b.dataset.color.toLowerCase() === cur));
    $('#paint-reset').setAttribute('aria-pressed', !cur);
  }

  /* ---------- 주제 탭 ---------- */
  function renderThemes() {
    const nav = $('#themes');
    nav.replaceChildren();
    for (const t of D.themes) {
      const b = document.createElement('button');
      b.type = 'button'; b.className = 'theme'; b.id = 'theme-' + t.id;
      b.setAttribute('role', 'tab');
      b.innerHTML = `<span aria-hidden="true">${t.icon}</span><b>${t.label}</b>`;
      b.addEventListener('click', () => { sfx.tap(); setTheme(t.id); });
      nav.appendChild(b);
    }
  }
  function setTheme(id) {
    state.theme = id; save();
    $('#app').dataset.theme = id;
    $('#stage').style.backgroundImage = `url("assets/backdrops/${id}.svg")`;
    document.querySelectorAll('.theme').forEach((b) => b.setAttribute('aria-selected', b.id === 'theme-' + id));
    const nav = $('#themes'), sel = $('#theme-' + id);
    nav.scrollTo({ left: sel.offsetLeft - (nav.clientWidth - sel.offsetWidth) / 2, behavior: reduceMotion ? 'auto' : 'smooth' });
    renderItems();
  }

  /* ---------- 캐릭터 / 피부색 ---------- */
  function renderCharacterControls() {
    const cbox = $('#chars'); cbox.replaceChildren();
    for (const c of D.characters) {
      const b = document.createElement('button');
      b.type = 'button'; b.className = 'chip'; b.dataset.id = c.id;
      b.innerHTML = `<span aria-hidden="true">${c.icon}</span>${c.label}`;
      b.addEventListener('click', () => setChar(c.id));
      cbox.appendChild(b);
    }
    const tbox = $('#tones'); tbox.replaceChildren();
    for (const t of D.tones) {
      const b = document.createElement('button');
      b.type = 'button'; b.className = 'tone'; b.dataset.id = t.id;
      b.style.background = t.color; b.setAttribute('aria-label', t.label);
      b.addEventListener('click', () => { state.tone = t.id; sfx.tap(); save(); renderStage({ quiet: true }); markControls(); });
      tbox.appendChild(b);
    }
    markControls();
  }
  function markControls() {
    document.querySelectorAll('#chars .chip').forEach((b) => b.setAttribute('aria-pressed', b.dataset.id === state.char));
    document.querySelectorAll('#tones .tone').forEach((b) => b.setAttribute('aria-pressed', b.dataset.id === state.tone));
    const snd = $('#btn-sound');
    snd.setAttribute('aria-pressed', state.sound);
    snd.firstElementChild.textContent = state.sound ? '🔊' : '🔇';
  }
  function setChar(id) {
    if (id === state.char) return;
    const prevDefault = charById[state.char].defaultHair;
    state.char = id;
    if (!state.worn.hair || state.worn.hair === prevDefault) state.worn.hair = charById[id].defaultHair;
    sfx.tap(); save(); renderStage({ quiet: true }); markControls(); markWorn();
  }

  /* ---------- 놀이 버튼 ---------- */
  function randomOutfit() {
    const mine = D.items.filter((i) => i.theme === state.theme);
    const pick = (slot) => { const l = mine.filter((i) => i.slot === slot); return l[Math.floor(Math.random() * l.length)]; };
    const keepHair = state.worn.hair;
    state.worn = {}; focus = null;
    const hair = pick('hair');
    state.worn.hair = hair ? hair.id : keepHair || charById[state.char].defaultHair;
    const oneDress = pick('dress'), hasSeparates = pick('top') || pick('bottom');
    if (oneDress && (!hasSeparates || Math.random() < 0.5)) {
      wear(oneDress, true);
    } else {
      for (const s of ['top', 'bottom']) { const it = pick(s); if (it) wear(it, true); }
    }
    const chance = { hat: 0.75, eyes: 0.3, face: 0.4, shoes: 1, neck: 0.5, back: 0.5, hand: 0.7 };
    for (const [s, p] of Object.entries(chance)) {
      const it = pick(s);
      if (it && Math.random() < p) wear(it, true);
    }
    state.tints = {};
    for (const [slot, id] of Object.entries(state.worn)) {
      if (slot !== 'hair' && canTint(itemById[id]) && Math.random() < 0.35) state.tints[slot] = D.palette[Math.floor(Math.random() * D.palette.length)];
    }
    sfx.tada(); sparkle('hat'); sparkle('top'); sparkle('shoes');
    save(); renderStage(); markWorn();
  }

  /* ---------- 앨범 (저장한 코디를 책처럼 넘겨 봐요) ---------- */
  const AKEY = 'suhyun-dress-album-v1', MAX_ALBUM = 60;
  const themeById = Object.fromEntries(D.themes.map((t) => [t.id, t]));
  const validEntry = (e) => e && charById[e.char] && D.tones.some((t) => t.id === e.tone) && themeById[e.theme] && e.worn && typeof e.worn === 'object';
  let album = [];
  try {
    const a = JSON.parse(localStorage.getItem(AKEY) || '[]');
    if (Array.isArray(a)) album = a.filter(validEntry);
  } catch (e) { /* 앨범이 없으면 빈 앨범 */ }
  const storeAlbum = () => { try { localStorage.setItem(AKEY, JSON.stringify(album)); return true; } catch (e) { return false; } };

  // 같은 옷인지 비교하는 열쇠 (주제는 빼고, 몸·옷·색만)
  const sigOf = (st) => JSON.stringify([st.char, st.tone, Object.keys(st.worn).sort().map((k) => [k, st.worn[k], (st.tints && st.tints[k]) || null])]);
  const freshSig = () => sigOf({ char: state.char, tone: state.tone, worn: { hair: charById[state.char].defaultHair }, tints: {} });
  const isFresh = () => sigOf(state) === freshSig();
  const isSaved = () => album.some((e) => sigOf(e) === sigOf(state));
  const isDirty = () => !isFresh() && !isSaved();

  function updateAlbumBadge() {
    const b = $('#album-badge');
    b.hidden = !album.length; b.textContent = album.length;
  }

  /* 큰 창 열고 닫기 (맨 위 창부터 닫혀요) */
  const stack = [];
  function openLayer(sel, focusSel) {
    const el = $(sel);
    stack.push({ el, opener: document.activeElement });
    el.hidden = false;
    const f = el.querySelector(focusSel || 'button');
    if (f) f.focus();
  }
  function closeLayer(sel) {
    const i = stack.findIndex((l) => l.el === $(sel));
    if (i < 0) return;
    const [l] = stack.splice(i, 1);
    l.el.hidden = true;
    if (l.opener && l.opener.focus && document.contains(l.opener)) l.opener.focus();
  }
  const topLayer = () => stack[stack.length - 1];

  /* 물어보기 창: 누른 버튼의 value 를 돌려줘요 */
  function ask({ icon, title, text, buttons }) {
    return new Promise((resolve) => {
      $('#ask-icon').textContent = icon; $('#ask-title').textContent = title; $('#ask-text').textContent = text;
      const box = $('#ask-buttons'); box.replaceChildren();
      const done = (v) => { closeLayer('#ask'); resolve(v); };
      for (const b of buttons) {
        const el = document.createElement('button');
        el.type = 'button'; el.className = 'act wide' + (b.kind === 'primary' ? ' primary' : '');
        el.innerHTML = `<span aria-hidden="true">${b.icon}</span><b>${b.label}</b>`;
        el.addEventListener('click', () => done(b.value));
        box.appendChild(el);
      }
      $('#ask').style.setProperty('--accent', themeById[state.theme].color);
      $('#ask').dataset.cancel = buttons[buttons.length - 1].value;
      $('#ask')._done = done;
      openLayer('#ask', '.act.primary');
    });
  }

  function saveToAlbum() {
    if (isFresh()) { toast('옷을 입힌 다음에 저장해요!'); return false; }
    if (isSaved()) { toast('이미 앨범에 있어요 📖'); return true; }
    if (album.length >= MAX_ALBUM) { toast('앨범이 가득 찼어요. 앨범에서 하나를 지워주세요.'); return false; }
    const e = { id: Date.now().toString(36) + Math.random().toString(36).slice(2, 6), t: Date.now(), char: state.char, tone: state.tone, theme: state.theme, worn: { ...state.worn }, tints: { ...state.tints } };
    album.unshift(e);
    if (!storeAlbum()) { album.shift(); toast('저장하지 못했어요. 저장 공간이 부족해요.'); return false; }
    sfx.tada(); sparkle('hat'); sparkle('top'); sparkle('shoes');
    toast('앨범에 저장했어요! 📖');
    updateAlbumBadge();
    const btn = $('#btn-album'); btn.classList.remove('pulse'); void btn.offsetWidth; btn.classList.add('pulse');
    return true;
  }

  // 저장하지 않은 옷이 있으면 먼저 물어봐요
  async function guardUnsaved(next, text) {
    if (!isDirty()) return next();
    const v = await ask({
      icon: '🤔', title: '입은 옷을 저장할까요?', text,
      buttons: [
        { label: '저장하고 계속', icon: '💾', value: 'save', kind: 'primary' },
        { label: '저장 안 하고 계속', icon: '➡️', value: 'skip' },
        { label: '취소', icon: '✋', value: 'cancel' }
      ]
    });
    if (v === 'cancel') return;
    if (v === 'save' && !saveToAlbum()) return;
    next();
  }

  function newStart() {
    guardUnsaved(() => {
      state.worn = { hair: charById[state.char].defaultHair }; state.tints = {}; focus = null;
      sfx.take(); save(); renderStage({ quiet: true }); markWorn();
      toast('새로 시작해요! ✨');
    }, '새로 시작하면 지금 입은 옷이 사라져요.');
  }

  /* 작은 캐릭터 그림 (앨범 사진) */
  function buildMini(st) {
    const div = document.createElement('div');
    div.className = 'mini';
    div.style.backgroundImage = `url("assets/backdrops/${st.theme}.svg")`;
    for (const l of layersFor(st)) {
      const im = new Image();
      im.alt = ''; im.draggable = false; im.src = l.src; im.style.zIndex = l.z;
      div.appendChild(im);
    }
    return div;
  }
  const dateLabel = (t) => { const d = new Date(t); return `${d.getMonth() + 1}월 ${d.getDate()}일`; };
  /* 한 번에 보는 개수: 앨범 칸의 실제 크기에 맞춰 가로·세로 칸 수를 계산해요 (1 크게 · 2 보통 · 3 작게) */
  const AVKEY = 'suhyun-dress-albumview-v1';
  let dens = 2;
  try { const v = +localStorage.getItem(AVKEY); if (v === 1 || v === 2 || v === 3) dens = v; } catch (e) { /* 괜찮아요 */ }
  let albumN = 6;
  function albumGrid() {
    const box = $('#book-pages'), W = box.clientWidth, H = box.clientHeight;
    if (!W || !H) return { cols: 3, rows: 2, gap: 12, px: 16, py: 12 };
    const narrow = innerWidth <= 700;
    const gap = dens === 3 ? (narrow ? 6 : 10) : (narrow ? 10 : 16), px = narrow ? 10 : 20, py = narrow ? 10 : 16;
    const cap = { 1: 28, 2: 24, 3: 20 }[dens];
    const rows = Math.max(1, Math.min({ 1: 2, 2: 3, 3: 4 }[dens], Math.floor((H - 2 * py + gap) / ({ 1: 150, 2: 112, 3: 84 }[dens] + gap))));
    const cellH = (H - 2 * py - (rows - 1) * gap) / rows;
    const cardW = Math.max(40, (cellH - cap) * 4 / 7);
    const cols = Math.max(1, Math.floor((W - 2 * px + gap) / (cardW + gap)));
    return { cols, rows, gap, px, py };
  }
  const wornNames = (e) => Object.values(e.worn).map((id) => itemById[id] && itemById[id].name).filter(Boolean).join(', ');

  let pageNow = 0;
  function renderAlbum(keepPage) {
    const pages = $('#book-pages'); pages.replaceChildren();
    $('#album-count').textContent = album.length ? `${album.length}장` : '';
    $('#book-foot').hidden = !album.length;
    if (!album.length) {
      const empty = document.createElement('div');
      empty.className = 'book-empty';
      empty.innerHTML = '<div aria-hidden="true">📖</div><p>아직 저장한 옷이 없어요.</p><p>옷을 입히고 <b>💾 저장하기</b>를 눌러보세요!</p>';
      pages.appendChild(empty);
      return;
    }
    const g = albumGrid(), n = g.cols * g.rows, total = Math.ceil(album.length / n);
    albumN = n;
    $('#album').classList.remove('d1', 'd2', 'd3'); $('#album').classList.add('d' + dens);
    document.querySelectorAll('#album-dens button').forEach((b) => b.setAttribute('aria-pressed', +b.dataset.d === dens));
    for (let p = 0; p < total; p++) {
      const pg = document.createElement('section');
      pg.className = 'page';
      pg.style.gridTemplateColumns = `repeat(${g.cols}, minmax(0, 1fr))`;
      pg.style.gridTemplateRows = `repeat(${g.rows}, minmax(0, 1fr))`;
      pg.style.gap = g.gap + 'px'; pg.style.padding = `${g.py}px ${g.px}px`;
      pg.setAttribute('aria-label', `${p + 1}쪽`);
      album.slice(p * n, p * n + n).forEach((e, k) => {
        const idx = p * n + k, th = themeById[e.theme];
        const fig = document.createElement('figure');
        fig.className = 'frame'; fig.style.setProperty('--accent', th.color);
        const photo = document.createElement('button');
        photo.type = 'button'; photo.className = 'photo';
        photo.setAttribute('aria-label', `${th.label} 코디 ${dateLabel(e.t)} 크게 보기`);
        photo.appendChild(buildMini(e));
        photo.addEventListener('click', () => { sfx.tap(); openViewer(idx); });
        const cap = document.createElement('figcaption');
        cap.textContent = `${th.icon} ${dateLabel(e.t)}`;
        fig.append(photo, cap);
        pg.appendChild(fig);
      });
      pages.appendChild(pg);
    }
    const dots = $('#page-dots'); dots.replaceChildren();
    for (let p = 0; p < total; p++) dots.appendChild(document.createElement('i'));
    pageNow = Math.min(keepPage || 0, total - 1);
    pages.scrollTo({ left: pageNow * pages.clientWidth, behavior: 'auto' });
    markPage();
  }
  function markPage() {
    const pages = $('#book-pages'), total = pages.querySelectorAll('.page').length;
    if (pages.clientWidth) pageNow = Math.round(pages.scrollLeft / pages.clientWidth);
    document.querySelectorAll('#page-dots i').forEach((d, i) => d.classList.toggle('on', i === pageNow));
    $('#page-prev').disabled = pageNow <= 0;
    $('#page-next').disabled = pageNow >= total - 1;
  }
  function goPage(delta) {
    const pages = $('#book-pages');
    pages.scrollTo({ left: (pageNow + delta) * pages.clientWidth, behavior: reduceMotion ? 'auto' : 'smooth' });
    sfx.tap();
  }
  function openAlbum() {
    sfx.tap();
    $('#album').style.setProperty('--accent', themeById[state.theme].color);
    openLayer('#album', '#album-close');
    renderAlbum(0);
  }

  /* 크게 보기 */
  let viewIdx = 0;
  function renderViewer() {
    const e = album[viewIdx], th = themeById[e.theme];
    const box = $('#viewer-photo'); box.replaceChildren(buildMini(e));
    $('#viewer-cap').textContent = `${th.icon} ${th.label} · ${dateLabel(e.t)}  (${viewIdx + 1} / ${album.length})`;
    $('#viewer-photo').setAttribute('aria-label', '입은 것: ' + wornNames(e));
    $('#view-prev').disabled = viewIdx <= 0;
    $('#view-next').disabled = viewIdx >= album.length - 1;
    $('#viewer').style.setProperty('--accent', th.color);
  }
  function openViewer(i) { viewIdx = i; renderViewer(); openLayer('#viewer', '#view-load'); }
  function stepViewer(d) {
    const n = viewIdx + d;
    if (n < 0 || n >= album.length) return;
    viewIdx = n; sfx.tap(); renderViewer();
  }
  function loadEntry() {
    const e = album[viewIdx];
    guardUnsaved(() => {
      state.char = e.char; state.tone = e.tone; state.worn = {}; state.tints = {};
      for (const [slot, id] of Object.entries(e.worn)) if (itemById[id] && itemById[id].slot === slot) state.worn[slot] = id;
      for (const [slot, c] of Object.entries(e.tints || {})) if (state.worn[slot] && /^#[0-9a-f]{6}$/i.test(c)) state.tints[slot] = c;
      if (!state.worn.hair) state.worn.hair = charById[state.char].defaultHair;
      focus = null;
      closeLayer('#viewer'); closeLayer('#album');
      setTheme(e.theme); renderStage({ quiet: true }); markControls(); markWorn(); save();
      sfx.tada(); toast('앨범에서 가져왔어요! 마음껏 바꿔보세요 ✏️');
    }, '앨범에서 가져오면 지금 입은 옷이 사라져요.');
  }
  async function deleteEntry() {
    const v = await ask({
      icon: '🗑️', title: '이 사진을 지울까요?', text: '지우면 다시 돌릴 수 없어요.',
      buttons: [{ label: '지우기', icon: '🗑️', value: 'del' }, { label: '그만두기', icon: '✋', value: 'cancel', kind: 'primary' }]
    });
    if (v !== 'del') return;
    album.splice(viewIdx, 1); storeAlbum(); updateAlbumBadge(); sfx.take();
    const page = pageNow;
    if (!album.length) { closeLayer('#viewer'); renderAlbum(0); return; }
    viewIdx = Math.min(viewIdx, album.length - 1);
    renderViewer(); renderAlbum(page);
    toast('지웠어요');
  }

  function savePicture() {
    const W = 800, H = 1400;
    const cv = document.createElement('canvas'); cv.width = W; cv.height = H;
    const ctx = cv.getContext('2d');
    const accent = getComputedStyle($('#app')).getPropertyValue('--accent').trim() || '#FF7AA8';
    ctx.fillStyle = '#fff'; ctx.fillRect(0, 0, W, H);
    ctx.fillStyle = accent; ctx.globalAlpha = 0.16; ctx.fillRect(0, 0, W, H); ctx.globalAlpha = 1;
    const imgs = [...document.querySelectorAll('#layers img')].sort((a, b) => a.dataset.z - b.dataset.z);
    try {
      for (const im of imgs) ctx.drawImage(im, 0, 0, W, H);
      cv.toBlob((blob) => {
        if (!blob) return toast('저장하지 못했어요. 웹 주소로 열어서 다시 해보세요.');
        const a = document.createElement('a');
        a.href = URL.createObjectURL(blob); a.download = '수현이-코디.png';
        document.body.appendChild(a); a.click(); a.remove();
        setTimeout(() => URL.revokeObjectURL(a.href), 4000);
        sfx.tada(); toast('사진으로 저장했어요!');
      }, 'image/png');
    } catch (e) {
      toast('저장하지 못했어요. 웹 주소로 열어서 다시 해보세요.');
    }
  }

  /* ---------- 시작 ---------- */
  document.title = D.title; $('#title').textContent = D.title;
  renderThemes(); renderCharacterControls(); buildPaint();
  /* ---------- 버전 · 새로고침 ---------- */
  const VER = (window.SUHYUN_VERSION && window.SUHYUN_VERSION.version) || '?';
  $('#ver-text').textContent = 'v' + VER;
  try {
    const was = localStorage.getItem('suhyun-dress-ver');
    if (was && was !== VER) setTimeout(() => toast(`새 버전으로 바뀌었어요! ✨ v${VER}`), 600);
    localStorage.setItem('suhyun-dress-ver', VER);
  } catch (e) { /* 저장 못 해도 괜찮아요 */ }

  async function refreshApp() {
    const btn = $('#btn-refresh');
    if (btn.classList.contains('busy')) return;
    if (location.protocol === 'file:') { location.reload(); return; }
    btn.classList.add('busy'); toast('새 버전을 확인하는 중이에요…');
    try {
      const base = location.href.split('#')[0].split('?')[0];
      const bust = '?t=' + Date.now();
      const [vr] = await Promise.all([
        fetch('data/version.js' + bust, { cache: 'reload' }),
        fetch(base + bust, { cache: 'reload' }),
      ]);
      const m = /version:\s*'([\d.]+)'/.exec(await vr.text());
      if (m && m[1] === VER) { toast(`이미 최신 버전이에요 (v${VER})`); btn.classList.remove('busy'); return; }
      toast('업데이트 중이에요! 잠깐만요 ✨');
    } catch (e) {
      toast('인터넷이 연결되어 있지 않아요');
      btn.classList.remove('busy'); return;
    }
    save();
    setTimeout(() => location.reload(), 500);
  }
  $('#btn-refresh').addEventListener('click', refreshApp);

  $('#btn-random').addEventListener('click', randomOutfit);
  $('#btn-new').addEventListener('click', newStart);
  $('#btn-photo').addEventListener('click', savePicture);
  $('#btn-savealbum').addEventListener('click', saveToAlbum);
  $('#btn-album').addEventListener('click', openAlbum);
  $('#album-close').addEventListener('click', () => closeLayer('#album'));
  $('#page-prev').addEventListener('click', () => goPage(-1));
  $('#page-next').addEventListener('click', () => goPage(1));
  $('#book-pages').addEventListener('scroll', markPage, { passive: true });
  $('#view-prev').addEventListener('click', () => stepViewer(-1));
  $('#view-next').addEventListener('click', () => stepViewer(1));
  $('#view-close').addEventListener('click', () => closeLayer('#viewer'));
  $('#view-load').addEventListener('click', loadEntry);
  $('#view-del').addEventListener('click', deleteEntry);
  // 바깥(어두운 곳)을 누르면 닫혀요
  for (const id of ['#album', '#viewer']) {
    $(id).addEventListener('click', (ev) => { if (ev.target === $(id)) closeLayer(id); });
  }
  $('#ask').addEventListener('click', (ev) => { if (ev.target === $('#ask') && $('#ask')._done) $('#ask')._done($('#ask').dataset.cancel); });
  document.addEventListener('keydown', (ev) => {
    const top = topLayer();
    if (!top) return;
    if (ev.key === 'Escape') {
      if (top.el.id === 'ask') $('#ask')._done($('#ask').dataset.cancel); else closeLayer('#' + top.el.id);
    } else if (ev.key === 'ArrowLeft' || ev.key === 'ArrowRight') {
      const d = ev.key === 'ArrowLeft' ? -1 : 1;
      if (top.el.id === 'viewer') stepViewer(d); else if (top.el.id === 'album') goPage(d);
    }
  });
  const rerenderAlbum = () => { if ($('#album').hidden) return; const first = pageNow * albumN; renderAlbum(Math.floor(first / (albumN || 1))); renderAlbumKeep(first); };
  function renderAlbumKeep(first) { // 칸 수가 바뀌어도 보던 사진이 있는 쪽을 보여줘요
    const pages = $('#book-pages'), n = albumN || 1, p = Math.floor(first / n);
    pageNow = Math.min(p, Math.max(0, pages.querySelectorAll('.page').length - 1));
    pages.scrollTo({ left: pageNow * pages.clientWidth, behavior: 'auto' }); markPage();
  }
  let resizeT;
  addEventListener('resize', () => { clearTimeout(resizeT); resizeT = setTimeout(rerenderAlbum, 150); });
  document.querySelectorAll('#album-dens button').forEach((b) => b.addEventListener('click', () => {
    dens = +b.dataset.d; try { localStorage.setItem(AVKEY, String(dens)); } catch (e) { /* 괜찮아요 */ }
    sfx.tap(); rerenderAlbum();
  }));
  updateAlbumBadge();
  $('#btn-sound').addEventListener('click', () => {
    state.sound = !state.sound; save(); markControls();
    if (state.sound) sfx.tap();
  });
  /* ---------- 내 얼굴 아이콘 (사진은 이 기기의 브라우저에만 저장돼요. 서버로 보내지 않아요) ---------- */
  const FKEY = 'suhyun-dress-face-v1', FS = 280;
  const favicon = document.querySelector('link[rel="icon"]');
  const favOrig = { href: favicon && favicon.getAttribute('href'), type: favicon && favicon.getAttribute('type') };
  let face = null;
  try { face = localStorage.getItem(FKEY); } catch (e) { /* 없어도 괜찮아요 */ }
  function applyFace() {
    const b = $('#btn-me'); b.replaceChildren();
    if (face) { const i = new Image(); i.alt = ''; i.src = face; i.draggable = false; b.appendChild(i); b.classList.add('has'); }
    else { b.textContent = '🙂'; b.classList.remove('has'); }
    if (favicon) {
      favicon.setAttribute('href', face || favOrig.href);
      if (face) favicon.setAttribute('type', 'image/jpeg'); else if (favOrig.type) favicon.setAttribute('type', favOrig.type);
    }
  }

  const meCv = $('#me-canvas'), meCx = meCv.getContext('2d');
  let mePic = null, meUrl = null, meZoom = 1, meX = 0, meY = 0;
  const meBase = () => Math.max(FS / mePic.naturalWidth, FS / mePic.naturalHeight);
  function meClamp() {
    const sc = meBase() * meZoom, mx = Math.max(0, (mePic.naturalWidth * sc - FS) / 2), my = Math.max(0, (mePic.naturalHeight * sc - FS) / 2);
    meX = Math.max(-mx, Math.min(mx, meX)); meY = Math.max(-my, Math.min(my, meY));
  }
  function meDraw(ctx = meCx, k = 1) {
    ctx.fillStyle = '#fff'; ctx.fillRect(0, 0, FS * k, FS * k);
    if (!mePic) return;
    meClamp();
    const sc = meBase() * meZoom, w = mePic.naturalWidth * sc, h = mePic.naturalHeight * sc;
    ctx.drawImage(mePic, (FS / 2 - w / 2 + meX) * k, (FS / 2 - h / 2 + meY) * k, w * k, h * k);
  }
  function meState() {
    const has = !!mePic;
    $('#me-empty').hidden = has; $('#me-zoom').hidden = !has; $('#me-save').disabled = !has;
    $('#me-remove').hidden = !face;
    $('#me-pick b').textContent = has || face ? '다른 사진 고르기' : '사진 고르기';
  }
  function openMe() {
    mePic = null; meZoom = 1; meX = meY = 0; $('#me-zoom').value = 100;
    meCx.clearRect(0, 0, FS, FS); meDraw(); meState();
    $('#me').style.setProperty('--accent', themeById[state.theme].color);
    openLayer('#me', '#me-pick');
  }
  $('#btn-me').addEventListener('click', openMe);
  $('#me-close').addEventListener('click', () => closeLayer('#me'));
  $('#me-pick').addEventListener('click', () => $('#me-file').click());
  $('#me-file').addEventListener('change', (ev) => {
    const f = ev.target.files && ev.target.files[0]; ev.target.value = '';
    if (!f) return;
    if (meUrl) URL.revokeObjectURL(meUrl);
    meUrl = URL.createObjectURL(f);
    const img = new Image();
    img.onload = () => {
      mePic = img; meZoom = 1.4; meX = 0; meY = 0; $('#me-zoom').value = 140;
      meY = FS; meClamp(); // 사진 위쪽(얼굴이 있는 쪽)부터 보여줘요
      meDraw(); meState();
    };
    img.onerror = () => toast('이 사진은 열 수 없어요');
    img.src = meUrl;
  });
  $('#me-zoom').addEventListener('input', (ev) => {
    if (!mePic) return;
    const z = ev.target.value / 100, r = z / meZoom; meZoom = z; meX *= r; meY *= r; meDraw();
  });
  let meDrag = null;
  meCv.addEventListener('pointerdown', (ev) => { if (!mePic) return; meDrag = { x: ev.clientX, y: ev.clientY }; meCv.setPointerCapture(ev.pointerId); });
  meCv.addEventListener('pointermove', (ev) => {
    if (!meDrag) return;
    const k = FS / meCv.getBoundingClientRect().width;
    meX += (ev.clientX - meDrag.x) * k; meY += (ev.clientY - meDrag.y) * k; meDrag = { x: ev.clientX, y: ev.clientY }; meDraw();
  });
  const meEnd = () => { meDrag = null; };
  meCv.addEventListener('pointerup', meEnd); meCv.addEventListener('pointercancel', meEnd);
  meCv.addEventListener('wheel', (ev) => {
    if (!mePic) return; ev.preventDefault();
    const z = Math.max(1, Math.min(3.2, meZoom * (ev.deltaY < 0 ? 1.08 : 1 / 1.08))), r = z / meZoom; meZoom = z; meX *= r; meY *= r;
    $('#me-zoom').value = Math.round(z * 100); meDraw();
  }, { passive: false });
  $('#me-save').addEventListener('click', () => {
    if (!mePic) return;
    const out = document.createElement('canvas'); out.width = out.height = 256;
    meDraw(out.getContext('2d'), 256 / FS);
    const url = out.toDataURL('image/jpeg', 0.85);
    try { localStorage.setItem(FKEY, url); } catch (e) { toast('저장하지 못했어요'); return; }
    face = url; applyFace(); closeLayer('#me'); sfx.tada(); sparkle('hat');
    toast('내 얼굴 아이콘을 정했어요! 🙂');
  });
  $('#me-remove').addEventListener('click', async () => {
    const v = await ask({
      icon: '🗑️', title: '얼굴 아이콘을 지울까요?', text: '사진은 이 기기에서 지워져요.',
      buttons: [{ label: '지우기', icon: '🗑️', value: 'del' }, { label: '그만두기', icon: '✋', value: 'cancel', kind: 'primary' }]
    });
    if (v !== 'del') return;
    try { localStorage.removeItem(FKEY); } catch (e) { /* 괜찮아요 */ }
    face = null; applyFace(); closeLayer('#me'); toast('지웠어요');
  });
  applyFace();

  const navEl = $('#themes');
  const updateMore = () => navEl.classList.toggle('more', navEl.scrollLeft + navEl.clientWidth < navEl.scrollWidth - 4);
  navEl.addEventListener('scroll', updateMore, { passive: true });
  addEventListener('resize', updateMore);
  setTheme(state.theme);
  updateMore();
  renderStage({ quiet: true });
})();

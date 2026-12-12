(function () {
  'use strict';
  const D = window.SUHYUN_DATA;
  const $ = (s) => document.querySelector(s);
  const KEY = 'suhyun-dress-v1';
  const BODY_Z = 20;
  const SLOT_ORDER = ['hair', 'hat', 'top', 'dress', 'bottom', 'shoes', 'neck', 'back', 'hand'];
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
  const baseSrc = () => `assets/base/${state.char}-${state.tone}.svg`;

  const layerEls = new Map(); // key -> <img>
  function desiredLayers() {
    const list = [{ key: 'base', src: baseSrc(), z: BODY_Z }];
    for (const [slot, id] of Object.entries(state.worn)) {
      const it = itemById[id], sd = D.slots[slot];
      if (!it || !sd) continue;
      list.push({ key: slot + ':front', src: srcOf(it, 'src', state.tints[slot]), z: sd.z });
      if (it.back) list.push({ key: slot + ':back', src: srcOf(it, 'back', state.tints[slot]), z: sd.backZ || 15 });
    }
    return list;
  }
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
    const chance = { hat: 0.75, shoes: 1, neck: 0.5, back: 0.5, hand: 0.7 };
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
  function resetOutfit() {
    state.worn = { hair: charById[state.char].defaultHair }; state.tints = {}; focus = null;
    sfx.take(); save(); renderStage({ quiet: true }); markWorn();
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
  $('#btn-random').addEventListener('click', randomOutfit);
  $('#btn-reset').addEventListener('click', resetOutfit);
  $('#btn-save').addEventListener('click', savePicture);
  $('#btn-sound').addEventListener('click', () => {
    state.sound = !state.sound; save(); markControls();
    if (state.sound) sfx.tap();
  });
  const navEl = $('#themes');
  const updateMore = () => navEl.classList.toggle('more', navEl.scrollLeft + navEl.clientWidth < navEl.scrollWidth - 4);
  navEl.addEventListener('scroll', updateMore, { passive: true });
  addEventListener('resize', updateMore);
  setTheme(state.theme);
  updateMore();
  renderStage({ quiet: true });
})();

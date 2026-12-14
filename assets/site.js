{
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];

// Sticky header: transparent over the photo, solid glass once the page moves
const hdr = $('.hdr');
const onScroll = () => hdr && hdr.classList.toggle('solid', scrollY > 40);
addEventListener('scroll', onScroll, { passive: true });
onScroll();

// Mobile menu
const mb = $('.menu-btn');
if (mb) {
  const set = open => {
    hdr.classList.toggle('open', open);
    mb.setAttribute('aria-expanded', String(open));
    mb.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    document.body.style.overflow = open ? 'hidden' : '';
  };
  mb.addEventListener('click', () => set(!hdr.classList.contains('open')));
  $$('.nav a').forEach(a => a.addEventListener('click', () => set(false)));
  addEventListener('keydown', e => { if (e.key === 'Escape' && hdr.classList.contains('open')) { set(false); mb.focus(); } });
}

// Players load only when asked (privacy and speed)
const SC = (u, auto = true) => 'https://w.soundcloud.com/player/?url=' + encodeURIComponent(u) +
  '&color=%238e1b2e&auto_play=' + auto + '&hide_related=true&show_comments=false&show_user=true&show_reposts=false&show_teaser=false&visual=false';
const loadSC = (slot, url, isList) => {
  if (slot.querySelector('iframe')) return;
  const f = document.createElement('iframe');
  f.title = 'SoundCloud player';
  f.allow = 'autoplay';
  f.height = isList ? 360 : 166;
  f.src = SC(url);
  slot.append(f);
  slot.classList.add('on');
};
$$('[data-sc]').forEach(b => b.addEventListener('click', () => {
  const slot = b.dataset.target ? document.getElementById(b.dataset.target) : b.parentElement.querySelector('.embed');
  const open = b.getAttribute('aria-expanded') === 'true';
  if (b.hasAttribute('aria-expanded')) {
    if (b.dataset.target && b.closest('.cat')) b.closest('li').querySelectorAll('[aria-expanded="true"]').forEach(x => x !== b && x.setAttribute('aria-expanded', 'false'));
    b.setAttribute('aria-expanded', String(!open));
    slot.innerHTML = ''; slot.classList.remove('on', 'vid');
    if (open) return;
  }
  loadSC(slot, b.dataset.sc, b.hasAttribute('data-list'));
  if (!b.hasAttribute('aria-expanded')) b.remove();
}));
$$('[data-yt]').forEach(b => b.addEventListener('click', () => {
  const f = document.createElement('iframe');
  f.title = b.getAttribute('aria-label') || 'YouTube video';
  f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
  f.allowFullscreen = true;
  f.src = 'https://www.youtube-nocookie.com/embed/' + b.dataset.yt + '?autoplay=1&rel=0';
  b.replaceWith(f);
}));

// Decorative waveforms, drawn from each title so every piece has its own shape
$$('.wave[data-seed]').forEach((w, k) => {
  let h = 2166136261;
  for (const ch of w.dataset.seed) h = Math.imul(h ^ ch.charCodeAt(0), 16777619);
  let s = (h >>> 0) % 2147483646 + 1;
  const rnd = () => (s = s * 16807 % 2147483647) / 2147483647;
  const N = 96, W = 2.2, G = 1.1, H = 40;
  const p1 = rnd() * 6, p2 = rnd() * 6, swell = 0.35 + rnd() * 0.4;
  let bars = '';
  for (let i = 0; i < N; i++) {
    const x = i / (N - 1);
    const env = Math.sin(Math.PI * Math.min(1, x * 1.08)) ** 0.6 * (0.55 + 0.45 * Math.sin(x * 5 + p1) ** 2) + swell * Math.exp(-((x - 0.68) ** 2) / 0.02);
    const v = Math.max(0.08, Math.min(1, env * (0.55 + 0.45 * rnd()) * (0.8 + 0.2 * Math.sin(x * 23 + p2))));
    const bh = v * H;
    bars += `<rect x="${(i * (W + G)).toFixed(1)}" y="${((H - bh) / 2).toFixed(1)}" width="${W}" height="${bh.toFixed(1)}" rx="1.1"/>`;
  }
  const VW = N * (W + G) - G, id = 'wg' + k;
  w.insertAdjacentHTML('afterbegin', `<svg viewBox="0 0 ${VW.toFixed(1)} ${H}" preserveAspectRatio="none" focusable="false"><defs><linearGradient id="${id}" x1="0" x2="1"><stop offset="0" stop-color="#8e1b2e"/><stop offset=".6" stop-color="#c2405a"/><stop offset="1" stop-color="#e8a6b1"/></linearGradient></defs><g class="base">${bars}</g><g class="lit" fill="url(#${id})">${bars}</g></svg>`);
});

// Listen now: the recording plays on its own waveform.
// The SoundCloud widget loads only on the first press and stays out of sight;
// if a browser will not start it (some iPhones), the visible player appears instead.
{
  const rows = $$('.trk');
  let apiP = null, cur = null;
  const api = () => apiP || (apiP = new Promise((ok, no) => {
    const sc = document.createElement('script');
    sc.src = 'https://w.soundcloud.com/player/api.js';
    sc.onload = () => ok(window.SC); sc.onerror = no;
    document.head.append(sc);
  }));
  const mmss = ms => { const t = Math.max(0, Math.round(ms / 1000)); return Math.floor(t / 60) + ':' + String(t % 60).padStart(2, '0'); };
  const st = new Map();
  const S = r => st.get(r) || st.set(r, { w: null, dur: 0, pos: 0, seek: null, timer: 0 }).get(r);

  const paint = r => {
    const s = S(r), f = s.dur ? s.pos / s.dur : 0;
    r.style.setProperty('--p', (f * 100).toFixed(2) + '%');
    if (s.pos > 0) r.classList.add('played');
    r.querySelector('.tm b').textContent = mmss(s.pos);
    r.querySelector('.tm span').textContent = s.dur ? mmss(s.dur) : '';
    const wv = r.querySelector('.wave');
    wv.setAttribute('aria-valuenow', Math.round(f * 100));
    wv.setAttribute('aria-valuetext', mmss(s.pos) + (s.dur ? ' of ' + mmss(s.dur) : ''));
  };
  const setPlaying = (r, on) => {
    r.classList.toggle('playing', on);
    r.classList.remove('loading');
    const b = r.querySelector('.dot');
    b.setAttribute('aria-label', (on ? 'Pause ' : 'Play ') + b.dataset.label);
    if (on) clearTimeout(S(r).timer);
  };
  const fallback = r => {
    const box = r.querySelector('.embed');
    if (box.classList.contains('show')) return;
    r.classList.remove('loading');
    box.classList.add('show');
    box.insertAdjacentHTML('afterbegin', '<p class="fb">Press play in the player below.</p>');
  };
  const activate = r => {
    if (cur && cur !== r) {
      const o = S(cur); if (o.w) o.w.pause();
      setPlaying(cur, false);
    }
    rows.forEach(x => x.classList.toggle('on', x === r));
    cur = r;
    r.querySelector('.wave').tabIndex = 0;
  };
  const start = async (r, seekTo) => {
    activate(r);
    const s = S(r);
    if (seekTo != null) s.seek = seekTo;
    if (s.w) { s.w.play(); return; }
    r.classList.add('loading');
    s.timer = setTimeout(() => { if (!r.classList.contains('playing')) fallback(r); }, 6000);
    // The control script must be listening before the player starts loading,
    // or the player's "ready" signal is missed and the first press does nothing.
    let SCapi;
    try { SCapi = await api(); } catch (e) { fallback(r); return; }
    const f = document.createElement('iframe');
    f.title = 'SoundCloud player: ' + r.querySelector('.dot').dataset.label;
    f.allow = 'autoplay; encrypted-media';
    f.src = SC(r.dataset.track, true);
    r.querySelector('.embed').append(f);
    const w = SCapi.Widget(f); s.w = w;
    const E = SCapi.Widget.Events;
    let ready = false;
    const kick = () => { if (cur === r && !s.held && !r.classList.contains('playing')) w.play(); };
    w.bind(E.READY, () => {
      ready = true;
      w.getDuration(d => { s.dur = d; paint(r); });
      kick(); setTimeout(kick, 900); setTimeout(kick, 2200);
    });
    // safety net, in case the ready signal still slips past
    f.addEventListener('load', () => setTimeout(() => { if (!ready) kick(); }, 1200));
    w.bind(E.PLAY, () => {
      if (cur !== r) { w.pause(); return; }
      setPlaying(r, true);
      w.getDuration(d => { s.dur = d; paint(r); });
      if (s.seek != null && s.dur) { w.seekTo(s.seek * s.dur); s.seek = null; }
      if (r.hasAttribute('data-list')) w.getCurrentSound(snd => { if (snd) r.querySelector('.ff').textContent = snd.title; });
    });
    w.bind(E.PLAY_PROGRESS, p => {
      s.pos = p.currentPosition;
      if (s.seek != null && s.dur) { w.seekTo(s.seek * s.dur); s.seek = null; }
      paint(r);
    });
    w.bind(E.PAUSE, () => setPlaying(r, false));
    w.bind(E.FINISH, () => { if (!r.hasAttribute('data-list')) { setPlaying(r, false); s.pos = 0; paint(r); } });
  };
  const toggle = r => {
    const s = S(r);
    if (cur === r && s.w && r.classList.contains('playing')) { s.held = true; s.w.pause(); return; }
    s.held = false;
    start(r);
  };
  const frac = (wv, x) => { const b = wv.getBoundingClientRect(); return Math.min(1, Math.max(0, (x - b.left) / b.width)); };
  rows.forEach(r => {
    const wv = r.querySelector('.wave');
    r.querySelector('.dot').addEventListener('click', e => { e.stopPropagation(); toggle(r); });
    r.addEventListener('click', e => { if (!e.target.closest('.wave, .embed, a')) toggle(r); });
    wv.addEventListener('pointermove', e => wv.style.setProperty('--h', (frac(wv, e.clientX) * 100).toFixed(1) + '%'));
    wv.addEventListener('click', e => {
      const f = frac(wv, e.clientX), s = S(r);
      if (cur === r && s.w && s.dur) { s.w.seekTo(f * s.dur); s.pos = f * s.dur; paint(r); if (!r.classList.contains('playing')) s.w.play(); }
      else start(r, f);
    });
    wv.addEventListener('keydown', e => {
      const s = S(r); if (!s.w || !s.dur) return;
      const step = { ArrowRight: 5000, ArrowLeft: -5000, PageUp: 30000, PageDown: -30000 }[e.key];
      if (e.key === 'Home' || e.key === 'End' || step) {
        e.preventDefault();
        s.pos = e.key === 'Home' ? 0 : e.key === 'End' ? s.dur - 1000 : Math.min(s.dur, Math.max(0, s.pos + step));
        s.w.seekTo(s.pos); paint(r);
      }
    });
  });
}

// Catalogue filters
const chips = $$('.chip');
chips.forEach(c => c.addEventListener('click', () => {
  chips.forEach(x => x.setAttribute('aria-pressed', String(x === c)));
  const f = c.dataset.f;
  $$('.cat>li').forEach(li => { li.hidden = f !== 'all' && !!li.dataset.cat && !li.dataset.cat.split(' ').includes(f); });
  $$('[data-grp]').forEach(g => { g.hidden = f !== 'all' && g.dataset.grp !== f; });
}));

// YouTube inside a catalogue row: opens under the row, toggles like Listen
$$('[data-ytslot]').forEach(b => b.addEventListener('click', () => {
  const slot = document.getElementById(b.dataset.target);
  const open = b.getAttribute('aria-expanded') === 'true';
  slot.parentElement.querySelectorAll('[aria-expanded="true"]').forEach(x => x.setAttribute('aria-expanded', 'false'));
  slot.innerHTML = ''; slot.classList.remove('on', 'vid');
  if (open) return;
  b.setAttribute('aria-expanded', 'true');
  const f = document.createElement('iframe');
  f.title = b.getAttribute('aria-label') || 'YouTube video';
  f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
  f.allowFullscreen = true;
  const t = parseInt(b.dataset.start || '0', 10);
  f.src = 'https://www.youtube-nocookie.com/embed/' + b.dataset.ytslot + '?autoplay=1&rel=0' + (t ? '&start=' + t : '');
  slot.append(f); slot.classList.add('on', 'vid');
}));

// Other video players (Google Drive, Adobe, Facebook) open the same way
$$('[data-frame]').forEach(b => b.addEventListener('click', () => {
  const slot = document.getElementById(b.dataset.target);
  const open = b.getAttribute('aria-expanded') === 'true';
  slot.parentElement.querySelectorAll('[aria-expanded="true"]').forEach(x => x.setAttribute('aria-expanded', 'false'));
  slot.innerHTML = ''; slot.classList.remove('on', 'vid');
  if (open) return;
  b.setAttribute('aria-expanded', 'true');
  const f = document.createElement('iframe');
  f.title = b.getAttribute('aria-label') || 'Video';
  f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
  f.allowFullscreen = true;
  f.src = b.dataset.frame;
  slot.append(f); slot.classList.add('on', 'vid');
}));

// Contact form: arriving from "Request score" fills in the topic and the work
{
  const w = new URLSearchParams(location.search).get('work');
  const topic = document.getElementById('c-topic'), msg = document.getElementById('c-msg');
  if (w && topic && msg) {
    topic.value = 'Score request';
    msg.value = 'I would like to request the perusal score of ' + w.slice(0, 120) + '.\n\n';
  }
}

// Countdown to the tour premiere (local date)
$$('[data-until]').forEach(el => {
  const [y, m, d] = el.dataset.until.split('-').map(Number);
  const t = new Date(); t.setHours(0, 0, 0, 0);
  const days = Math.round((new Date(y, m - 1, d) - t) / 864e5);
  const box = el.closest('.count');
  if (days > 0) { el.textContent = days; }
  else if (box) { box.hidden = true; }
});

// Footer: next concert from today's local date; hidden once the dates have passed
$$('.nextc[data-dates]').forEach(a => {
  const t = new Date(); t.setHours(0, 0, 0, 0);
  const next = JSON.parse(a.dataset.dates).find(([d]) => { const [y, m, dd] = d.split('-').map(Number); return new Date(y, m - 1, dd) >= t; });
  if (!next) { a.hidden = true; return; }
  a.querySelector('.nc').textContent = next[1] + ': Cimarrones at ' + next[2];
});

// Lightbox
const lb = $('dialog.lb');
if (lb) {
  const shots = $$('.gal button');
  const img = $('img', lb), n = $('.n', lb);
  let i = 0;
  const show = k => {
    i = (k + shots.length) % shots.length;
    const s = $('img', shots[i]);
    img.src = s.currentSrc || s.src; img.alt = s.alt;
    n.textContent = (i + 1) + ' of ' + shots.length;
  };
  shots.forEach((b, k) => b.addEventListener('click', () => { show(k); lb.showModal(); }));
  $('.x', lb).addEventListener('click', () => lb.close());
  $('.pv', lb).addEventListener('click', () => show(i - 1));
  $('.nx', lb).addEventListener('click', () => show(i + 1));
  lb.addEventListener('keydown', e => { if (e.key === 'ArrowRight') show(i + 1); if (e.key === 'ArrowLeft') show(i - 1); });
  lb.addEventListener('click', e => { if (e.target === lb || e.target.classList.contains('stage')) lb.close(); });
}

// Contact form: sent through Netlify Forms, which forwards each message by email
const form = $('#contact-form');
if (form) {
  const status = $('#form-status');
  form.addEventListener('submit', async e => {
    e.preventDefault();
    let ok = true;
    $$('[required]', form).forEach(el => {
      const err = $('#' + el.id + '-err');
      const bad = !el.checkValidity();
      el.setAttribute('aria-invalid', String(bad));
      if (err) err.textContent = bad ? (el.type === 'email' ? 'Please enter a valid email address.' : 'Please fill in this field.') : '';
      if (bad && ok) { el.focus(); ok = false; }
    });
    if (!ok) return;
    const endpoint = form.dataset.endpoint;
    if (!endpoint) { status.textContent = 'The form is not connected to an email service yet, so nothing was sent. Please use the links on this page in the meantime.'; return; }
    status.textContent = 'Sending…';
    try {
      const r = await fetch(endpoint, { method: 'POST', body: new URLSearchParams(new FormData(form)).toString(), headers: { 'Content-Type': 'application/x-www-form-urlencoded' } });
      if (!r.ok) throw new Error(r.status);
      form.reset(); status.textContent = 'Thank you. Your message was sent.';
    } catch { status.textContent = 'The message could not be sent. Please try again later.'; }
  });
}
}

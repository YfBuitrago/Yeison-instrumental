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
    b.setAttribute('aria-expanded', String(!open));
    if (open) { slot.innerHTML = ''; slot.classList.remove('on'); return; }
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

// Catalogue filters
const chips = $$('.chip');
chips.forEach(c => c.addEventListener('click', () => {
  chips.forEach(x => x.setAttribute('aria-pressed', String(x === c)));
  const f = c.dataset.f;
  $$('.cat>li').forEach(li => { li.hidden = f !== 'all' && !(li.dataset.cat || '').split(' ').includes(f); });
}));

// Countdown to the tour premiere (local date)
$$('[data-until]').forEach(el => {
  const [y, m, d] = el.dataset.until.split('-').map(Number);
  const t = new Date(); t.setHours(0, 0, 0, 0);
  const days = Math.round((new Date(y, m - 1, d) - t) / 864e5);
  const box = el.closest('.count');
  if (days > 0) { el.textContent = days; }
  else if (box) { box.hidden = true; }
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

// Contact form: sends only when an endpoint is configured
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
      const r = await fetch(endpoint, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } });
      if (!r.ok) throw new Error(r.status);
      form.reset(); status.textContent = 'Thank you. Your message was sent.';
    } catch { status.textContent = 'The message could not be sent. Please try again later.'; }
  });
}
}

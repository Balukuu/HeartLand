/* Heartland Advocates — site behaviour. Vanilla JS, no dependencies.
   Reads window.HL (generated into assets/js/data.js by tools/build.py). */
(() => {
  'use strict';
  const HL = window.HL || { cfg: {}, areas: [], advocates: [], search: [] };
  const cfg = HL.cfg || {};
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
  const ROOT = (($('link[rel="stylesheet"]') || {}).getAttribute?.('href') || '').replace('assets/css/site.css', '');

  /* tiny DOM builder: h('a', {href}, 'text', child) — text is always set as text, never as HTML */
  const h = (tag, attrs = {}, ...kids) => {
    const el = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs || {})) {
      if (v === false || v == null) continue;
      if (k === 'class') el.className = v;
      else if (k.startsWith('on')) el.addEventListener(k.slice(2), v);
      else el.setAttribute(k, v === true ? '' : v);
    }
    kids.flat().forEach(k => k != null && k !== false && el.append(k.nodeType ? k : document.createTextNode(k)));
    return el;
  };

  /* ================================================================ motion
     CSS (site.css, "motion") hides tagged blocks; this file reveals them. Everything here is optional: with JS off,
     or prefers-reduced-motion on, content is just shown. Reveal tags are added by tools/build.py (reveal_markup). */
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const root = document.documentElement;

  /* ---- scroll reveals: blocks rise and fade in as they enter the viewport; siblings in a group follow 90ms apart,
          text blocks within a section 70ms apart. The People page grids wrap onto several rows (two per row on phones),
          so their cards are watched one by one: each row animates when you reach it, not while it is still off screen. */
  (() => {
    const targets = $$('[data-reveal], [data-reveal-stagger]');
    if (!targets.length) return;
    const STEP_TEXT = 70, STEP_ITEM = 90, MAX_TEXT_STEPS = 5;
    const show = (el, delay) => {
      if (el.classList.contains('is-in')) return;
      if (delay) el.style.setProperty('--d', delay + 'ms');
      el.classList.add('is-in');
    };
    const reveal = (el, instant) => {
      if (el.hasAttribute('data-reveal-stagger')) {
        Array.from(el.children).forEach((c, i) => show(c, instant ? 0 : i * STEP_ITEM));
      } else {
        const scope = el.closest('[data-reveal-scope], section') || document;
        const i = Math.min(Math.max($$('[data-reveal]', scope).indexOf(el), 0), MAX_TEXT_STEPS);
        show(el, instant ? 0 : i * STEP_TEXT);
      }
    };
    if (reduceMotion || !('IntersectionObserver' in window)) { targets.forEach(el => reveal(el, true)); return; }
    const BY_CARD = '.people-grid--page';
    const io = new IntersectionObserver((entries) => {
      let together = 0;                                   /* cards arriving at the same moment follow each other */
      entries.forEach(e => {
        const past = !e.isIntersecting && e.boundingClientRect.bottom < 0;   /* already scrolled past (e.g. #anchor jump) */
        if (!e.isIntersecting && !past) return;
        if (e.target.parentElement.matches(BY_CARD)) show(e.target, past ? 0 : together++ * STEP_ITEM);
        else reveal(e.target, past);
        io.unobserve(e.target);
      });
    }, { rootMargin: '0px 0px -6% 0px', threshold: 0 });
    targets.flatMap(el => el.matches(BY_CARD) ? Array.from(el.children) : [el]).forEach(el => io.observe(el));
  })();

  /* ---- images fade in once loaded (portraits) */
  (() => {
    const done = (img) => requestAnimationFrame(() => img.classList.add('is-loaded'));
    document.addEventListener('load', (e) => { if (e.target.tagName === 'IMG') done(e.target); }, true);
    document.addEventListener('error', (e) => { if (e.target.tagName === 'IMG') done(e.target); }, true);
    $$('img').forEach(img => { if (img.complete) done(img); });
  })();

  /* ---- first-visit intro (home): the <head> script sets html.intro-active; a blue square expands to fill the screen as the
          overlay fades, then the hero content rises in. Shown once per browser; add ?replay-intro to the URL to see it again. */
  (() => {
    const intro = $('[data-intro]');
    if (!intro) return;
    if (!root.classList.contains('intro-active')) { intro.remove(); return; }
    const square = $('.intro__square', intro), overlay = $('.intro__overlay', intro);
    const wait = (ms) => new Promise(r => setTimeout(r, ms));
    const bg = $('.hero__bg'), m = bg && /url\(["']?([^"')]+)/.exec(bg.style.backgroundImage);
    const preload = m ? new Promise(r => { const i = new Image(); i.onload = i.onerror = r; i.src = m[1]; setTimeout(r, 2500); }) : Promise.resolve();
    (async () => {
      await Promise.all([preload, wait(500)]);          /* hold the small square at least half a second, and until the hero photo is ready */
      square.classList.add('is-expanding'); overlay.classList.add('is-fading');
      await wait(500);
      root.classList.remove('intro-active'); root.classList.add('intro-done');   /* hero content rises in */
      intro.classList.add('is-leaving');
      await wait(450);
      try { localStorage.setItem('hl-intro', '1'); } catch (e) { /* private mode: intro just plays again next time */ }
      intro.remove();
    })();
  })();

  /* ---- page transitions: fade out on internal links (the next page fades in from CSS) */
  (() => {
    if (reduceMotion) return;
    window.addEventListener('pageshow', (e) => { if (e.persisted) root.classList.remove('is-leaving'); });
    document.addEventListener('click', (e) => {
      if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      const a = e.target.closest && e.target.closest('a[href]');
      if (!a || (a.target && a.target !== '_self') || a.hasAttribute('download')) return;
      const url = new URL(a.href, location.href);
      if (!['http:', 'https:', 'file:'].includes(url.protocol) || url.origin !== location.origin) return;
      if (url.pathname === location.pathname && url.search === location.search) return;   /* same page / #hash: let the browser handle it */
      e.preventDefault();
      root.classList.add('is-leaving');
      setTimeout(() => { location.href = url.href; }, 250);
      setTimeout(() => root.classList.remove('is-leaving'), 4000);   /* safety net if navigation gets cancelled */
    });
  })();

  /* ---------------------------------------------------------------- header: solid once scrolled (home) */
  const header = $('[data-header]');
  if (header && document.body.classList.contains('is-home')) {
    const on = () => header.classList.toggle('is-stuck', window.scrollY > 40);
    on(); window.addEventListener('scroll', on, { passive: true });
  }

  /* ---------------------------------------------------------------- dialogs */
  const lock = (v) => { document.documentElement.style.overflow = v ? 'hidden' : ''; };
  const openDialog = (d) => { if (!d || d.open) return; d.showModal(); lock(true); };
  /* the people drawer slides back out before it closes; other dialogs close at once */
  const closeDialog = (d) => {
    if (!d.open) return;
    if (d.classList.contains('bio') && !reduceMotion) {
      if (d.classList.contains('is-closing')) return;
      d.classList.add('is-closing');
      setTimeout(() => { d.classList.remove('is-closing'); d.close(); }, 300);
    } else d.close();
  };
  $$('dialog').forEach(d => {
    d.addEventListener('close', () => { if (!$$('dialog[open]').length) lock(false); });
    d.addEventListener('cancel', e => { if (d.classList.contains('bio') && !reduceMotion) { e.preventDefault(); closeDialog(d); } });   // Esc
    d.addEventListener('click', e => { if (e.target === d) closeDialog(d); });      // backdrop click
    $$('[data-close]', d).forEach(b => b.addEventListener('click', () => closeDialog(d)));
  });
  $$('[data-open-menu]').forEach(b => b.addEventListener('click', () => openDialog($('[data-menu]'))));
  $$('[data-menu] a').forEach(a => a.addEventListener('click', () => $('[data-menu]').close()));
  window.matchMedia('(min-width: 1181px)').addEventListener('change', e => { if (e.matches) $('[data-menu]')?.close(); });

  /* ---------------------------------------------------------------- people bios */
  const openBio = (slug) => {
    const d = $('#bio-' + CSS.escape(slug));
    if (!d) return;
    openDialog(d);
    history.replaceState(null, '', '#' + slug);          /* the open profile is linkable */
  };
  $$('[data-open-bio]').forEach(b => b.addEventListener('click', () => openBio(b.dataset.openBio)));
  $$('dialog.bio').forEach(d => d.addEventListener('close', () => {
    history.replaceState(null, '', location.pathname + location.search);
    $$('.bio__more.is-open', d).forEach(m => toggleMore(m, false));    /* next profile opens collapsed, from the top */
    const body = $('.bio__body', d); if (body) body.scrollTop = 0;
  }));
  /* "Show more": expands the rest of a bio with a height animation */
  const toggleMore = (more, open) => {
    more.classList.toggle('is-open', open);
    $('.bio__more-in', more).toggleAttribute('inert', !open);
    const btn = $(`[aria-controls="${more.id}"]`);
    if (btn) { btn.setAttribute('aria-expanded', String(open)); btn.textContent = open ? 'Show less' : 'Show more'; }
  };
  $$('[data-more-toggle]').forEach(btn => btn.addEventListener('click', () => {
    const more = document.getElementById(btn.getAttribute('aria-controls'));
    if (more) toggleMore(more, !more.classList.contains('is-open'));
  }));
  const fromHash = () => {
    const slug = decodeURIComponent(location.hash.slice(1));
    const d = slug && $('#bio-' + CSS.escape(slug));
    if (d) openDialog(d);   /* (URL already carries the hash) */
  };
  if ($('[data-open-bio]')) { fromHash(); window.addEventListener('hashchange', fromHash); }

  /* ---------------------------------------------------------------- search */
  const sd = $('[data-search]');
  if (sd) {
    const input = $('[data-search-input]', sd), list = $('[data-search-list]', sd);
    let sel = -1, shown = [];
    const score = (it, q) => {
      const t = it.t.toLowerCase(), all = (it.t + ' ' + it.k + ' ' + it.ty).toLowerCase();
      return t.startsWith(q) ? 3 : t.includes(q) ? 2 : all.includes(q) ? 1 : 0;
    };
    const render = () => {
      const q = input.value.trim().toLowerCase();
      shown = (q ? HL.search.map(i => [score(i, q), i]).filter(x => x[0]).sort((a, b) => b[0] - a[0]).map(x => x[1])
                 : HL.search.filter(i => i.ty === 'Practice area' || i.ty === 'Page')).slice(0, 8);
      sel = shown.length && q ? 0 : -1;
      list.replaceChildren(...(shown.length
        ? shown.map((it, i) => h('a', { href: ROOT + it.u, role: 'option', 'aria-selected': String(i === sel) }, h('span', {}, it.t), h('small', {}, it.ty)))
        : [h('p', { class: 'search__empty' }, 'No matches. Try a practice area such as “tax” or a name.')]));
    };
    const mark = () => $$('a', list).forEach((a, i) => a.setAttribute('aria-selected', String(i === sel)));
    $$('[data-open-search]').forEach(b => b.addEventListener('click', () => { openDialog(sd); input.value = ''; render(); input.focus(); }));
    input.addEventListener('input', render);
    input.addEventListener('keydown', e => {
      if (e.key === 'ArrowDown') { e.preventDefault(); sel = Math.min(shown.length - 1, sel + 1); mark(); }
      else if (e.key === 'ArrowUp') { e.preventDefault(); sel = Math.max(0, sel - 1); mark(); }
      else if (e.key === 'Enter') { const t = shown[Math.max(sel, 0)]; if (t) { e.preventDefault(); location.href = ROOT + t.u; } }
    });
    document.addEventListener('keydown', e => {
      if (e.key === '/' && !/input|textarea|select/i.test(document.activeElement.tagName) && !$$('dialog[open]').length) {
        e.preventDefault(); $('[data-open-search]')?.click();
      }
    });
  }

  /* ---------------------------------------------------------------- practice page: highlight current section */
  const subLinks = $$('.subnav a');
  if (subLinks.length && 'IntersectionObserver' in window) {
    const map = new Map(subLinks.map(a => [a.getAttribute('href').slice(1), a]));
    const io = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) { subLinks.forEach(a => a.classList.remove('is-active')); map.get(e.target.id)?.classList.add('is-active'); }
    }), { rootMargin: '-30% 0px -60% 0px' });
    map.forEach((_, id) => { const s = document.getElementById(id); if (s) io.observe(s); });
  }

  /* ---------------------------------------------------------------- generic forms (contact, newsletter) */
  const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  const note = (form, msg, kind) => { const n = $('[data-note]', form); if (n) { n.textContent = msg; n.className = 'form-note' + (kind ? ' is-' + kind : ''); } };
  const send = async (payload) => {
    const r = await fetch(cfg.endpoint, { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(payload) });
    if (!r.ok) throw new Error('HTTP ' + r.status);
  };
  const topic = new URLSearchParams(location.search).get('topic');
  if (topic && $('#c-topic')) $('#c-topic').value = topic;

  $$('form[data-form]').forEach(form => form.addEventListener('submit', async e => {
    e.preventDefault();
    const kind = form.dataset.form, data = Object.fromEntries(new FormData(form));
    const bad = $$('[required]', form).find(f => !String(f.value).trim() || (f.type === 'email' && !EMAIL.test(f.value)));
    if (bad) { note(form, bad.type === 'email' ? 'Please enter a valid email address.' : 'Please complete the required fields.', 'err'); bad.focus(); return; }
    const subject = kind === 'newsletter' ? 'Please add me to your legal updates' : (data.topic ? 'Website enquiry: ' + data.topic : 'Website enquiry');
    const lines = kind === 'newsletter' ? ['Please subscribe this address to legal updates:', data.email]
      : ['Name: ' + data.name, 'Email: ' + data.email, data.phone ? 'Phone: ' + data.phone : '', '', data.message];
    if (cfg.endpoint) {
      try { await send({ form: kind, ...data, page: location.href }); form.reset(); note(form, kind === 'newsletter' ? 'Thank you. You are subscribed.' : 'Thank you. Your message has been sent.', 'ok'); }
      catch { note(form, 'Sorry, that did not send. Please email ' + cfg.email + ' instead.', 'err'); }
    } else {
      location.href = 'mailto:' + cfg.email + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(lines.filter(x => x !== null).join('\n'));
      note(form, 'Your email app should open with this message ready to send. If it does not, write to ' + cfg.email + '.', 'ok');
    }
  }));

  /* ---------------------------------------------------------------- booking wizard */
  const form = $('[data-book]');
  if (!form) return;

  const STEPS = ['Choose an area', 'Advocate & time', 'Your details', 'Review & pay'];
  const areaBySlug = Object.fromEntries(HL.areas.map(a => [a.slug, a]));
  const advBySlug = Object.fromEntries(HL.advocates.map(a => [a.slug, a]));
  const S = { step: 1, area: null, advocate: 'any', touchedAdvocate: false, meeting: 'Video call', date: null, time: null };
  const q = new URLSearchParams(location.search);
  const feeText = cfg.fee || 'UGX [amount]';

  const sections = Object.fromEntries($$('[data-step]', form).map(s => [s.dataset.step, s]));
  const backBtn = $('[data-back]', form), nextBtn = $('[data-next]', form);
  const sum = k => $(`[data-sum="${k}"]`);
  const setSum = (k, text) => { const el = sum(k); el.textContent = text || el.dataset.empty || el.textContent; el.classList.toggle('is-empty', !text); };
  const areaName = () => S.area === 'help' ? 'Help me choose' : areaBySlug[S.area]?.name || '';
  const advName = () => S.advocate === 'any' ? 'First available' : advBySlug[S.advocate]?.name || 'First available';
  const whenText = () => S.date && S.time ? `${fmtDate(S.date)}, ${S.time}` : '';

  /* ---- dates & times (East Africa Time) */
  const eat = () => {
    const p = Object.fromEntries(new Intl.DateTimeFormat('en-GB', { timeZone: 'Africa/Kampala', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' })
      .formatToParts(new Date()).map(x => [x.type, x.value]));
    return { y: +p.year, m: +p.month, d: +p.day, mins: +p.hour * 60 + +p.minute };
  };
  const fmtDate = (iso) => new Intl.DateTimeFormat('en-GB', { weekday: 'short', day: 'numeric', month: 'short', timeZone: 'UTC' }).format(new Date(iso + 'T00:00:00Z'));
  const hm = s => { const [a, b] = s.split(':').map(Number); return a * 60 + b; };
  const pad = n => String(n).padStart(2, '0');
  const slotsFor = (iso, now) => {
    const b = cfg.booking, out = [];
    const isToday = iso === `${now.y}-${pad(now.m)}-${pad(now.d)}`;
    for (let t = hm(b.start); t <= hm(b.end); t += b.step_minutes) {
      if (isToday && t < now.mins + b.lead_hours * 60) continue;
      out.push(`${pad(Math.floor(t / 60))}:${pad(t % 60)}`);
    }
    return out;
  };
  const buildDates = () => {
    const now = eat(), b = cfg.booking, base = Date.UTC(now.y, now.m - 1, now.d), out = [];
    for (let i = 0; i <= b.horizon_days; i++) {
      const dt = new Date(base + i * 864e5), dow = dt.getUTCDay();
      if (!b.days.includes(dow)) continue;
      const iso = dt.toISOString().slice(0, 10);
      if (slotsFor(iso, now).length) out.push(iso);
    }
    return out;
  };
  const datesBox = $('[data-dates]', form), timesBox = $('[data-times]', form);
  const renderDates = () => {
    const dates = buildDates();
    datesBox.replaceChildren(...dates.map(iso => {
      const [wd, ...rest] = fmtDate(iso).split(' ');
      return h('button', { type: 'button', class: 'chip', 'aria-pressed': String(S.date === iso), 'data-iso': iso,
        onclick: () => { S.date = iso; if (!slotsFor(iso, eat()).includes(S.time)) S.time = null; renderDates(); renderTimes(); update(); } },
        wd, h('small', {}, rest.join(' ')));
    }));
  };
  const renderTimes = () => {
    timesBox.replaceChildren(...(S.date ? slotsFor(S.date, eat()) : []).map(t =>
      h('button', { type: 'button', class: 'chip', 'aria-pressed': String(S.time === t), onclick: () => { S.time = t; renderTimes(); update(); } }, t)));
    if (!S.date) timesBox.append(h('p', { class: 'tz' }, 'Choose a date first.'));
  };

  /* ---- navigation */
  const err = (k, msg) => { const el = $(`[data-err="${k}"]`, form); if (el) el.textContent = msg || ''; };
  const fieldErr = (input, msg) => {
    const f = input.closest('.field') || input.closest('.check');
    f.classList.toggle('is-invalid', !!msg);
    let e = f.querySelector('.err');
    if (msg) { if (!e) { e = h('span', { class: 'err', role: 'alert' }); f.append(e); } e.textContent = msg; } else e?.remove();
  };
  const val = n => form.elements[n]?.value?.trim() || '';

  const validate = (n) => {
    if (n === 1) { if (!S.area) { err('area', 'Please choose the area you need help with.'); return false; } err('area'); return true; }
    if (n === 2) { if (!S.date || !S.time) { err('when', 'Please choose a date and a time.'); return false; } err('when'); return true; }
    if (n === 3) {
      let first = null; const chk = (name, ok, msg) => { const el = form.elements[name]; fieldErr(el, ok ? '' : msg); if (!ok && !first) first = el; };
      chk('name', val('name').length >= 2, 'Please enter your full name.');
      chk('email', EMAIL.test(val('email')), 'Please enter a valid email address.');
      chk('phone', val('phone').replace(/\D/g, '').length >= 7, 'Please enter a phone number we can reach you on.');
      const c = form.elements.consent; fieldErr(c, c.checked ? '' : 'Please tick to continue.'); if (!c.checked && !first) first = c;
      first?.focus(); return !first;
    }
    return true;
  };

  const go = (n, focus = true) => {
    S.step = n;
    Object.entries(sections).forEach(([k, el]) => { el.hidden = String(n) !== k; });
    if (n === 'done') {                                        // confirmation screen: no stepper controls
      backBtn.hidden = true; nextBtn.hidden = true;
      $$('.stepper li', form).forEach(li => { li.classList.remove('is-now'); li.classList.add('is-done'); });
      return;
    }
    $$('.stepper li', form).forEach(li => {
      const s = +li.dataset.s; li.classList.toggle('is-now', s === n); li.classList.toggle('is-done', s < n);
      li.querySelector('button').tabIndex = s < n ? 0 : -1;
    });
    $('[data-step-n]', form).textContent = n;
    $('[data-step-name]', form).textContent = STEPS[n - 1];
    backBtn.hidden = n < 2; nextBtn.hidden = false;
    nextBtn.textContent = n === 4 ? (cfg.gateway ? 'Pay ' + feeText : 'Send booking request') : 'Continue';
    if (n === 2 && !S.touchedAdvocate) {                       // default to the lead advocate for the chosen area
      const lead = areaBySlug[S.area]?.lead;
      if (lead && advBySlug[lead]) { S.advocate = lead; form.querySelector(`input[name="advocate"][value="${lead}"]`).checked = true; }
    }
    if (n === 2) { renderDates(); renderTimes(); }
    if (n === 4) renderReview();
    update();
    if (focus) { $('h2', sections[n])?.focus({ preventScroll: true }); form.scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  };
  const next = () => { if (!validate(S.step)) return; S.step === 4 ? submit() : go(S.step + 1); };
  nextBtn.addEventListener('click', next);
  backBtn.addEventListener('click', () => go(S.step - 1));
  form.addEventListener('submit', e => { e.preventDefault(); next(); });
  $$('.stepper li button', form).forEach(b => b.addEventListener('click', () => { const s = +b.closest('li').dataset.s; if (s < S.step) go(s); }));

  /* ---- inputs */
  form.addEventListener('change', e => {
    const t = e.target;
    if (t.name === 'area') S.area = t.value;
    if (t.name === 'advocate') { S.advocate = t.value; S.touchedAdvocate = true; }
    if (t.name === 'meeting') S.meeting = t.value;
    if (t.name === 'area') err('area');
    update();
  });
  form.addEventListener('input', e => { if (e.target.closest('.field')?.classList.contains('is-invalid')) fieldErr(e.target, ''); });

  function update() {
    const set = (k, v, empty) => { const el = sum(k); el.textContent = v || empty; el.classList.toggle('is-empty', !v); };
    set('area', areaName(), 'Not chosen yet'); set('advocate', advName(), 'First available'); set('when', whenText(), 'Not chosen yet');
    sum('meeting').textContent = S.meeting;
  }

  /* ---- review & submit */
  const details = () => ({ name: val('name'), email: val('email'), phone: val('phone'), company: val('company'), note: val('note') });
  function renderReview() {
    const d = details(), dl = $('[data-review]', form);
    const row = (k, v, step) => h('div', {}, h('dt', {}, k), h('dd', {}, v), step ? h('button', { type: 'button', onclick: () => go(step) }, 'Edit') : h('span'));
    dl.replaceChildren(row('Practice area', areaName(), 1), row('Advocate', advName(), 2), row('When', whenText() + ' (EAT)', 2), row('Meeting', S.meeting, 2),
      row('Name', d.name, 3), row('Email', d.email, 3), row('Phone', d.phone, 3), d.company && row('Company', d.company, 3), d.note && row('Notes', d.note, 3),
      row('Total today', feeText));
  }
  const message = (b) => [
    `New consultation request (${b.ref})`, '',
    `Area: ${b.area}`, `Advocate: ${b.advocate}`, `When: ${b.when} (East Africa Time)`, `Meeting: ${b.meeting}`, '',
    `Name: ${b.name}`, `Email: ${b.email}`, `Phone: ${b.phone}`,
    b.company ? `Company: ${b.company}` : null, b.note ? `Notes: ${b.note}` : null,
  ].filter(x => x !== null).join('\n');

  async function submit() {
    const d = details();
    const booking = { ref: 'HA-' + Math.random().toString(36).slice(2, 8).toUpperCase(), area: areaName(), areaSlug: S.area, advocate: advName(),
      when: whenText(), date: S.date, time: S.time, meeting: S.meeting, ...d, fee: feeText, page: location.href };
    nextBtn.disabled = true; const label = nextBtn.textContent; nextBtn.textContent = 'Sending…';
    try {
      // Payment hook: when payment_gateway is set in tools/config.json, define window.HLPay.start(booking) -> Promise<{ok:boolean}> (MTN MoMo / Airtel Money / card).
      if (cfg.gateway && window.HLPay?.start) {
        const r = await window.HLPay.start({ ...booking, method: form.elements.pay?.value });
        if (!r?.ok) throw new Error('payment');
        return done(booking, 'paid');
      }
      if (cfg.endpoint) { await send({ form: 'booking', ...booking }); return done(booking, 'sent'); }
      done(booking, 'compose');
    } catch {
      nextBtn.disabled = false; nextBtn.textContent = label;
      let e = $('[data-submit-err]', form);
      if (!e) { e = h('p', { class: 'form-note is-err', 'data-submit-err': '', role: 'alert' }); sections[4].append(e); }
      e.textContent = 'Sorry, that did not go through. Please try again, or call ' + cfg.phone + '.';
    }
  }

  function done(b, mode) {
    const box = sections.done; nextBtn.disabled = false;
    const text = message(b), subject = `Consultation request ${b.ref}: ${b.area}`;
    const mailto = `mailto:${cfg.email}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(text)}`;
    const wa = cfg.whatsapp ? `https://wa.me/${cfg.whatsapp}?text=${encodeURIComponent(text)}` : null;
    const copy = h('button', { type: 'button', class: 'btn btn--outline', onclick: async e => { try { await navigator.clipboard.writeText(text); e.target.textContent = 'Copied'; } catch { e.target.textContent = 'Copy failed'; } } }, 'Copy details');
    const tick = h('div', { class: 'tick' });
    tick.innerHTML = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="m3 8.5 3.2 3.2L13 4.8" fill="none" stroke="currentColor" stroke-width="1.7"/></svg>';
    const kids = [tick];
    if (mode === 'compose') {
      kids.push(h('h2', { tabindex: '-1' }, 'One last step: send your request'),
        h('p', { class: 'sub' }, 'Your request is ready, but it has not been sent yet. Send it by email' + (wa ? ' or WhatsApp' : '') + ' and we will confirm your time.'),
        h('span', { class: 'ref' }, b.ref),
        h('div', { class: 'actions' }, h('a', { class: 'btn btn--primary', href: mailto }, 'Send by email'), wa && h('a', { class: 'btn btn--primary', href: wa, rel: 'noopener' }, 'Send on WhatsApp'), copy),
        h('p', { class: 'tz' }, `Prefer to talk? Call ${cfg.phone}.`));
    } else {
      kids.push(h('h2', { tabindex: '-1' }, mode === 'paid' ? 'Booking confirmed' : 'Request received'),
        h('p', { class: 'sub' }, `Thank you, ${b.name.split(' ')[0]}. We will confirm ${b.when} (EAT) by email${cfg.whatsapp ? ' and WhatsApp' : ''}.`),
        h('span', { class: 'ref' }, b.ref),
        h('div', { class: 'actions' }, h('a', { class: 'btn btn--primary', href: ROOT + 'index.html' }, 'Back to home')));
    }
    box.replaceChildren(...kids.filter(Boolean));
    go('done', false);
    $('h2', box).focus({ preventScroll: true }); form.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }

  /* ---- start: honour ?area= and ?advocate= */
  const a0 = q.get('area'), v0 = q.get('advocate');
  if (a0 && form.querySelector(`input[name="area"][value="${CSS.escape(a0)}"]`)) { S.area = a0; form.querySelector(`input[name="area"][value="${CSS.escape(a0)}"]`).checked = true; }
  if (v0 && advBySlug[v0]) { S.advocate = v0; S.touchedAdvocate = true; form.querySelector(`input[name="advocate"][value="${v0}"]`).checked = true; }
  go(1, false);
})();

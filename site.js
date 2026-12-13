/* j-soft.me — progressive enhancement. Strona dziala w pelni bez tego pliku. */
(function () {
  'use strict';

  document.documentElement.classList.add('js');

  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* --- Hamburger (przeniesiony z inline onclick) --- */
  var nav = document.querySelector('nav');
  var burger = document.querySelector('.hamburger');
  if (nav && burger) {
    function closeMenu() {
      nav.classList.remove('nav-open');
      burger.setAttribute('aria-expanded', 'false');
      burger.setAttribute('aria-label', 'Otwórz menu');
    }
    burger.addEventListener('click', function () {
      var open = nav.classList.toggle('nav-open');
      burger.setAttribute('aria-expanded', String(open));
      burger.setAttribute('aria-label', open ? 'Zamknij menu' : 'Otwórz menu');
    });
    nav.addEventListener('click', function (event) {
      if (event.target.closest('a')) closeMenu();
    });
    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && nav.classList.contains('nav-open')) {
        closeMenu();
        burger.focus();
      }
    });
    document.addEventListener('click', function (event) {
      if (!nav.contains(event.target)) closeMenu();
    });
    window.matchMedia('(min-width: 701px)').addEventListener('change', function (event) {
      if (event.matches) closeMenu();
    });
  }

  /* --- Nav po przewinieciu --- */
  if (nav) {
    var onScroll = function () {
      nav.classList.toggle('nav-scrolled', window.scrollY > 40);
    };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  /* --- Scroll reveal --- */
  var REVEAL_SELECTOR = '.section-header, .problem-card, .svc-card, .trust-item';
  function initReveal(extraSelector) {
    var selector = extraSelector ? REVEAL_SELECTOR + ', ' + extraSelector : REVEAL_SELECTOR;
    var targets = Array.prototype.slice.call(document.querySelectorAll(selector));
    if (reduceMotion || !('IntersectionObserver' in window) || !targets.length) return;
    var perParent = new Map();
    targets.forEach(function (el) {
      var n = perParent.get(el.parentElement) || 0;
      el.style.setProperty('--reveal-delay', (n * 60) + 'ms');
      perParent.set(el.parentElement, n + 1);
      el.classList.add('reveal');
    });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.15 });
    targets.forEach(function (el) { io.observe(el); });
  }

  /* Wartości doświadczenia pozostają stałe także podczas przewijania. */

  /* --- Interaktywna os procesu --- */
  function initProcess() {
    var grid = document.querySelector('.process-grid');
    if (!grid) return false;
    var steps = Array.prototype.slice.call(grid.querySelectorAll('.process-step'));
    if (steps.length < 2) return false;

    var track = document.createElement('div');
    track.className = 'process-track';
    var panel = document.createElement('div');
    panel.className = 'process-panel';

    var nodes = steps.map(function (step, i) {
      var btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'process-node';
      btn.innerHTML =
        '<span class="process-node-num">' + step.querySelector('.process-num').textContent + '</span>' +
        '<span class="process-node-name">' + step.querySelector('.process-name').textContent + '</span>';
      btn.setAttribute('aria-expanded', 'false');
      btn.addEventListener('click', function () { activate(i, false); });
      track.appendChild(btn);
      return btn;
    });

    track.addEventListener('keydown', function (e) {
      var current = nodes.indexOf(document.activeElement);
      if (current === -1) return;
      var next = e.key === 'ArrowRight' ? current + 1 : (e.key === 'ArrowLeft' ? current - 1 : null);
      if (next === null || !nodes[next]) return;
      e.preventDefault();
      nodes[next].focus();
      activate(next, false);
    });

    function activate(i, instant) {
      nodes.forEach(function (n, j) {
        n.classList.toggle('is-active', j === i);
        n.setAttribute('aria-expanded', String(j === i));
      });
      var desc = steps[i].querySelector('.process-desc');
      var more = steps[i].querySelector('.process-more');
      var html = '<p class="process-panel-desc">' + desc.innerHTML + '</p>' +
                 (more ? '<p class="process-panel-more">' + more.innerHTML + '</p>' : '');
      if (!instant && !reduceMotion) {
        panel.classList.remove('is-shown');
        panel.innerHTML = html;
        void panel.offsetWidth;
        panel.classList.add('is-shown');
      } else {
        panel.innerHTML = html;
        panel.classList.add('is-shown');
      }
    }

    grid.hidden = true;
    grid.parentElement.insertBefore(track, grid);
    grid.parentElement.insertBefore(panel, grid);
    activate(0, true);
    return true;
  }

  /* --- Filtr FAQ --- */
  function normalize(s) {
    return Array.prototype.map.call(s, function (c) {
      var lower = c.toLowerCase();
      if (lower === 'ł') return 'l'; /* ł nie rozkłada się w NFD */
      return lower.normalize('NFD').replace(/[\u0300-\u036f]/g, '');
    }).join('');
  }
  function escapeHtml(s) {
    return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  }

  function initFaqFilter() {
    var groupsWrap = document.querySelector('.faq-groups');
    if (!groupsWrap) return;
    var groups = Array.prototype.slice.call(groupsWrap.querySelectorAll('.faq-group'));
    var items = Array.prototype.slice.call(groupsWrap.querySelectorAll('.faq-item')).map(function (details) {
      var summary = details.querySelector('summary');
      return {
        details: details,
        summary: summary,
        originalSummary: summary.innerHTML,
        summaryText: summary.textContent,
        norm: normalize(summary.textContent + ' ' + details.querySelector('.faq-answer').textContent)
      };
    });

    var bar = document.createElement('div');
    bar.className = 'faq-search';
    bar.innerHTML =
      '<input type="search" id="faq-filter" autocomplete="off"' +
      ' placeholder="Filtruj pytania — np. KSeF, RAG, koszty…"' +
      ' aria-label="Filtruj pytania FAQ">' +
      '<p class="faq-count" aria-live="polite"></p>';
    groupsWrap.parentElement.insertBefore(bar, groupsWrap);

    var empty = document.createElement('p');
    empty.className = 'faq-empty';
    empty.hidden = true;
    empty.innerHTML = 'Nie ma takiego pytania — <a href="kontakt.html">zadaj mi je bezpośrednio</a>.';
    groupsWrap.parentElement.insertBefore(empty, groupsWrap.nextSibling);

    var input = bar.querySelector('#faq-filter');
    var count = bar.querySelector('.faq-count');
    var timer = null;
    input.addEventListener('input', function () {
      clearTimeout(timer);
      timer = setTimeout(function () { apply(input.value); }, 120);
    });

    function apply(raw) {
      var q = normalize(raw.trim());
      var visible = 0;
      items.forEach(function (item) {
        var hit = q === '' || item.norm.indexOf(q) !== -1;
        item.details.hidden = !hit;
        if (hit) visible++;
        highlight(item, q);
      });
      groups.forEach(function (group) {
        group.hidden = group.querySelectorAll('.faq-item:not([hidden])').length === 0;
      });
      if (q === '') {
        count.textContent = '';
        empty.hidden = true;
        return;
      }
      count.textContent = 'Pokazuję ' + visible + ' z ' + items.length + ' pytań';
      empty.hidden = visible !== 0;
      if (visible > 0 && visible <= 3) {
        items.forEach(function (item) {
          if (!item.details.hidden) item.details.open = true;
        });
      }
    }

    /* normalize() mapuje znak-na-znak (1:1), wiec indeksy w tekscie
       znormalizowanym odpowiadaja oryginalowi */
    function highlight(item, q) {
      if (q === '') { item.summary.innerHTML = item.originalSummary; return; }
      var idx = normalize(item.summaryText).indexOf(q);
      if (idx === -1) { item.summary.innerHTML = item.originalSummary; return; }
      var t = item.summaryText;
      /* jeden <span> jako pojedynczy element flex — summary ma display:flex
         z justify-content:space-between, wiec bez opakowania kazdy fragment
         tekstu (przed/po <mark>) staje sie osobnym elementem flex i space-between
         rozsuwa je po calej szerokosci (zle odstepy wokol podswietlenia). */
      item.summary.innerHTML =
        '<span>' + escapeHtml(t.slice(0, idx)) + '<mark>' + escapeHtml(t.slice(idx, idx + q.length)) + '</mark>' +
        escapeHtml(t.slice(idx + q.length)) + '</span>';
    }
  }

  /* === INIT === */
  var hasTimeline = initProcess();
  initReveal(hasTimeline ? '.process-track, .process-panel' : '.process-step');
  initFaqFilter();
})();

/* Liczniki działań bez identyfikatora użytkownika i bez pól formularza. */
(function () {
  'use strict';
  if (navigator.doNotTrack === '1' || navigator.globalPrivacyControl) return;
  var params = new URLSearchParams(location.search);
  var ref = document.referrer ? new URL(document.referrer).hostname : '';
  var source = params.get('utm_source');
  var channel = 'inne';
  if (source === 'youtube' || /(^|\.)youtube\.com$/.test(ref)) channel = 'youtube';
  else if (source === 'google' && params.get('utm_campaign') === 'profil_firmy') channel = 'wizytowka';
  else if (/(^|\.)google\.(com|pl)$/.test(ref)) channel = 'google';
  else if (ref === location.hostname) channel = params.get('z') || 'wewnetrzne';
  if (!['google', 'wizytowka', 'youtube', 'wewnetrzne'].includes(channel)) channel = 'inne';

  // Tylko nazwa kanału, bez kopiowania obcych parametrów ani przechowywania cookies.
  if (['google', 'wizytowka', 'youtube'].includes(channel)) {
    document.querySelectorAll('a[href^="/"]').forEach(function (a) {
      if (a.origin !== location.origin || /\.[a-z0-9]+$/i.test(a.pathname)) return;
      var url = new URL(a.href);
      url.searchParams.set('z', channel);
      a.href = url.href;
    });
  }

  function track(event, item) {
    var payload = {event: event, source: channel, page: document.querySelector('link[rel=canonical]') ? new URL(document.querySelector('link[rel=canonical]').href).pathname : 'inne', item: item || ''};
    fetch('/api/zdarzenie', {
      method: 'POST', credentials: 'omit', referrerPolicy: 'no-referrer',
      keepalive: true, body: JSON.stringify(payload)
    }).catch(function () { /* Pomiar nie blokuje kontaktu. */ });
  }
  document.addEventListener('click', function (e) {
    var target = e.target.closest('a, .video-play, #demo-run, .knowledge summary');
    if (!target) return;
    if (target.protocol === 'tel:') track('click_phone');
    else if (target.protocol === 'mailto:') track('click_email');
    else if (target.pathname && target.pathname.startsWith('/przyklady/')) track('download_example', target.pathname);
    else if (target.pathname === '/kontakt') track('contact_link');
    else if (!target.href) track('view_demo');
  }, true);

  var form = document.getElementById('contact-form');
  if (form) {
    var topic = params.get('temat') || '';
    if (!['konsultacja', 'pilotaz', 'wideo'].includes(topic) &&
        !Array.from(document.links).some(function (a) { return a.pathname === '/' + topic; })) topic = '';
    form.addEventListener('input', function () { track('contact_start', topic); }, {once: true});
    ['generate_lead', 'contact_error'].forEach(function (name) {
      form.addEventListener(name, function () { track(name, topic); });
    });
  }
})();

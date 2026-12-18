(function () {
  'use strict';

  var root = document.documentElement;
  var MOTION = root.classList.contains('motion');
  var clamp = function (n, a, b) { return Math.min(b, Math.max(a, n)); };
  var ease = function (t) { return 1 - Math.pow(1 - t, 3); };
  var easeInOut = function (t) { return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; };
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };

  /* TESTI DELLO SCRIPT, nelle due lingue della pagina */
  var EN = root.lang === 'en';
  var T = EN ? {
    menuOpen: 'Open the menu', menuClose: 'Close the menu', thousands: ',',
    months: ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'],
    days: { past: 'past', unknown: 'availability to be confirmed', busy: 'booked', free: 'available' },
    calendarError: 'Calendar unavailable right now: call or message us to find out which dates are free.'
  } : {
    menuOpen: 'Apri il menu', menuClose: 'Chiudi il menu', thousands: '.',
    months: ['Gennaio', 'Febbraio', 'Marzo', 'Aprile', 'Maggio', 'Giugno', 'Luglio', 'Agosto', 'Settembre', 'Ottobre', 'Novembre', 'Dicembre'],
    days: { past: 'passato', unknown: 'disponibilità da verificare', busy: 'occupato', free: 'libero' },
    calendarError: 'Calendario non disponibile al momento: chiamaci o scrivici per conoscere le date libere.'
  };

  /* HEADER */
  var header = $('.header');
  var toggle = $('.header__toggle');
  var menu = $('#menu-mobile');
  function setMenu(open) {
    menu.hidden = !open;
    toggle.setAttribute('aria-expanded', String(open));
    toggle.setAttribute('aria-label', open ? T.menuClose : T.menuOpen);
  }
  toggle.addEventListener('click', function () { setMenu(menu.hidden); });
  $$('a', menu).forEach(function (a) { a.addEventListener('click', function () { setMenu(false); }); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !menu.hidden) { setMenu(false); toggle.focus(); } });

  var heroStage = $('.hero__stage');
  if (heroStage && 'IntersectionObserver' in window) {
    var heroIo = new IntersectionObserver(function (entries) {
      header.classList.toggle('header--past-hero', !entries[0].isIntersecting);
    }, { rootMargin: '-' + Math.round($('.header__bar').offsetHeight + 12) + 'px 0px 0px 0px' });
    heroIo.observe(heroStage);
  } else {
    header.classList.add('header--past-hero');
  }

  /* COMPARSE */
  function onVisible(els, cb, options) {
    if (!('IntersectionObserver' in window)) { els.forEach(cb); return; }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { io.unobserve(en.target); cb(en.target); } });
    }, options || { threshold: 0.15, rootMargin: '0px 0px -8% 0px' });
    els.forEach(function (el) { io.observe(el); });
  }
  onVisible($$('.reveal'), function (el) {
    el.classList.add('is-visible');
    var d = parseFloat(getComputedStyle(el).getPropertyValue('--d')) || 0;
    setTimeout(function () { el.classList.remove('reveal', 'is-visible'); }, 1300 + d * 1000);
  });

  var titles = $$('.structure__title, .services__title, .sizes__title, .places__title, .about__title, .info__title, .availability__title, .faq__title, .footer__title');
  function splitWords(node) {
    Array.prototype.slice.call(node.childNodes).forEach(function (child) {
      if (child.nodeType === 1) {
        if (!child.classList.contains('visually-hidden')) splitWords(child);
        return;
      }
      if (child.nodeType !== 3 || !child.textContent.trim()) return;
      var frag = document.createDocumentFragment();
      child.textContent.split(/(\s+)/).forEach(function (part) {
        if (!part) return;
        if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(part)); return; }
        var outer = document.createElement('span'), inner = document.createElement('span');
        outer.className = 'tw';
        inner.className = 'tw__in';
        inner.textContent = part;
        outer.appendChild(inner);
        frag.appendChild(outer);
      });
      node.replaceChild(frag, child);
    });
  }
  function revealLines(t, base, step) {
    var words = $$('.tw', t), tops = [], last = 0;
    words.forEach(function (w) {
      var top = Math.round(w.offsetTop / 4);
      var line = tops.indexOf(top);
      if (line < 0) { tops.push(top); line = tops.length - 1; }
      w.style.setProperty('--d', (base + line * step).toFixed(2) + 's');
      last = Math.max(last, line);
    });
    t.classList.add('is-in');
    setTimeout(function () { t.classList.add('is-done'); }, 1200 + (base + last * step) * 1000);
  }
  if (MOTION) {
    titles.forEach(function (t) { splitWords(t); t.classList.add('title-lines'); });
    onVisible(titles, function (t) {
      var section = t.closest('.sizes');
      if (section) section.classList.add('is-in');
      revealLines(t, section ? 0.45 : 0, section ? 0.3 : 0.12);
    }, { threshold: 0.3 });

    /* TESTI E ELENCHI */
    var texts = $$('.text-lines');
    texts.forEach(splitWords);
    onVisible(texts, function (t) {
      var delay = parseFloat(t.getAttribute('data-delay')) || 0;
      if (!t.closest('.hero')) { revealLines(t, delay, 0.08); return; }
      (function wait() {
        if (document.documentElement.classList.contains('fonts-wait')) { setTimeout(wait, 50); return; }
        revealLines(t, delay, 0.08);
      })();
    }, { threshold: 0.3 });

    var lists = $$('.rise-list');
    lists.forEach(function (list) {
      $$(':scope > *', list).forEach(function (li) {
        var inner = document.createElement('span');
        inner.className = 'rise__in';
        while (li.firstChild) inner.appendChild(li.firstChild);
        li.appendChild(inner);
      });
      list.classList.add('is-split');
    });
    onVisible(lists, function (list) {
      var items = $$(':scope > *', list), tops = [], last = 0;
      var base = parseFloat(list.getAttribute('data-delay')) || 0;
      items.forEach(function (li, i) {
        var top = Math.round(li.offsetTop / 4);
        var row = tops.indexOf(top);
        if (row < 0) { tops.push(top); row = tops.length - 1; }
        var col = items.filter(function (x, k) { return k < i && Math.round(x.offsetTop / 4) === top; }).length;
        var d = base + row * 0.08 + col * 0.04;
        li.firstChild.style.setProperty('--d', d.toFixed(2) + 's');
        last = Math.max(last, d);
      });
      list.classList.add('is-in');
      setTimeout(function () { list.classList.add('is-done'); }, 1200 + last * 1000);
    }, { threshold: 0.2 });
  }
  /* STATS */
  onVisible($$('.stats'), function (el) {
    setTimeout(function () { el.classList.add('is-visible'); }, Math.max(0, 1200 - performance.now()));
  }, { threshold: 0.1 });

  onVisible($$('[data-count-to]'), function (el) {
    var to = parseInt(el.getAttribute('data-count-to'), 10);
    var fmt = function (n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, T.thousands); };
    if (!MOTION) { el.textContent = fmt(to); return; }
    var t0 = null;
    (function tick(now) {
      if (t0 === null) t0 = now;
      var t = clamp((now - t0) / 1400, 0, 1);
      el.textContent = fmt(Math.round(to * ease(t)));
      if (t < 1) requestAnimationFrame(tick);
    })(performance.now());
  }, { threshold: 0.6 });

  /* HERO */
  (function () {
    var box = $('.hero__dog-box');
    if (!box) return;
    var shown = false;
    function show() {
      if (shown) return;
      shown = true;
      box.style.setProperty('--dog-delay', Math.max(150, 1450 - performance.now()) + 'ms');
      box.classList.add('is-ready');
    }
    Promise.all($$('img', box).map(function (img) {
      return img.decode ? img.decode().catch(function () {}) : Promise.resolve();
    })).then(show);
    setTimeout(show, 2500);
    var actionsBox = $('.hero__actions');
    if (actionsBox) {
      actionsBox.addEventListener('focusin', function () { box.classList.add('is-happy'); });
      actionsBox.addEventListener('focusout', function () { box.classList.remove('is-happy'); });
    }
  })();

  (function () {
    var eyes = $$('.hero__eye');
    if (!MOTION || !eyes.length || !window.matchMedia('(pointer: fine)').matches) return;
    var target = { x: 0, y: 0 }, current = { x: 0, y: 0 }, running = false, mouse = null;
    function aim() {
      if (!mouse) return;
      var r = eyes[0].getBoundingClientRect(), r2 = eyes[1].getBoundingClientRect();
      var cx = (r.left + r2.right) / 2, cy = (r.top + r.bottom) / 2;
      var dx = mouse.x - cx, dy = mouse.y - cy;
      var dist = Math.hypot(dx, dy) || 1;
      var reach = r.width * 0.34 * Math.min(1, dist / 300);
      target.x = dx / dist * reach;
      target.y = dy / dist * reach;
    }
    function tick() {
      current.x += (target.x - current.x) * 0.12;
      current.y += (target.y - current.y) * 0.12;
      eyes.forEach(function (e) {
        e.style.setProperty('--lx', current.x.toFixed(2) + 'px');
        e.style.setProperty('--ly', current.y.toFixed(2) + 'px');
      });
      if (Math.abs(target.x - current.x) > 0.05 || Math.abs(target.y - current.y) > 0.05) requestAnimationFrame(tick);
      else running = false;
    }
    function start() { aim(); if (!running) { running = true; requestAnimationFrame(tick); } }
    var box = $('.hero__dog-box');
    var actions = $$('.hero__actions a');
    function near(x, y) {
      return actions.some(function (a) {
        var r = a.getBoundingClientRect();
        var dx = Math.max(r.left - x, 0, x - r.right), dy = Math.max(r.top - y, 0, y - r.bottom);
        return dx * dx + dy * dy < 80 * 80;
      });
    }
    window.addEventListener('pointermove', function (e) {
      mouse = { x: e.clientX, y: e.clientY };
      start();
      if (box) box.classList.toggle('is-happy', near(e.clientX, e.clientY));
    }, { passive: true });
    document.documentElement.addEventListener('pointerleave', function () { mouse = null; if (box) box.classList.remove('is-happy'); target.x = 0; target.y = 0; if (!running) { running = true; requestAnimationFrame(tick); } });
  })();

  /* CALENDARIO */
  (function () {
    var cal = $('.calendar');
    if (!cal) return;
    var grid = $('.calendar__grid', cal);
    var title = $('.calendar__title', cal);
    var nav = $$('.calendar__nav', cal);
    var names = T.months;
    var note = $('.calendar__note', cal);
    var now = new Date();
    var y0 = now.getFullYear(), m0 = now.getMonth(), today = now.getDate();
    var offset = 0, LAST = 12;
    var busyDays = null; // null finché il calendario non è caricato
    function pad(n) { return (n < 10 ? '0' : '') + n; }
    function render() {
      var year = y0 + Math.floor((m0 + offset) / 12);
      var month = (m0 + offset) % 12;
      var first = (new Date(year, month, 1).getDay() + 6) % 7;
      var count = new Date(year, month + 1, 0).getDate();
      var frag = document.createDocumentFragment();
      for (var i = 0; i < first; i++) {
        var e = document.createElement('span');
        e.className = 'calendar__day calendar__day--empty';
        e.setAttribute('aria-hidden', 'true');
        frag.appendChild(e);
      }
      for (var d = 1; d <= count; d++) {
        var past = offset === 0 && d < today;
        var busy = !past && busyDays !== null && busyDays[year + '-' + pad(month + 1) + '-' + pad(d)] === true;
        var state = past ? 'past' : busyDays === null ? 'unknown' : busy ? 'busy' : 'free';
        var label = T.days[state];
        var day = document.createElement('span');
        day.className = 'calendar__day calendar__day--' + state;
        day.setAttribute('aria-label', EN ? names[month] + ' ' + d + ', ' + label : d + ' ' + names[month].toLowerCase() + ', ' + label);
        day.textContent = d;
        frag.appendChild(day);
      }
      grid.textContent = '';
      grid.appendChild(frag);
      title.textContent = names[month] + ' ' + year;
      nav[0].disabled = offset === 0;
      nav[1].disabled = offset === LAST;
    }
    nav[0].addEventListener('click', function () { if (offset > 0) { offset--; render(); } });
    nav[1].addEventListener('click', function () { if (offset < LAST) { offset++; render(); } });
    render();
    fetch(cal.getAttribute('data-source'), { cache: 'no-cache' })
      .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
      .then(function (data) {
        if (!data || !Array.isArray(data.busy)) throw new Error('dati');
        busyDays = {};
        data.busy.forEach(function (k) { busyDays[k] = true; });
        render();
      })
      .catch(function () {
        if (note) note.textContent = T.calendarError;
      });
  })();

  /* SCROLL */
  var vw = window.innerWidth, vh = window.innerHeight;
  var updaters = [];
  var measurers = [];

  /* HEADER */
  updaters.push(function () { header.classList.toggle('header--scrolled', window.scrollY > 24); });

  if (MOTION) {

    /* PANNELLI */

    var pairs = $$('.panel').map(function (p) {
      var next = p.nextElementSibling;
      return next ? [p, Array.prototype.slice.call(next.children)] : null;
    }).filter(Boolean);
    updaters.push(function () {
      pairs.forEach(function (pair) {
        var b = clamp(pair[0].getBoundingClientRect().bottom, 0, vh);
        var y = '0 ' + (b * 0.35).toFixed(1) + 'px';
        pair[1].forEach(function (el) { el.style.translate = y; });
      });
    });

    /* STRUTTURA */
    (function () {
      var pin = $('.structure__pin');
      var track = $('.structure__track');
      if (!pin || !track) return;
      var cards = $$('.photo-card', track);
      var prev = $('.structure__prev', pin);
      var next = $('.structure__next', pin);
      var startX = 0, endX = 0, curX = 0;
      measurers.push(function () {
        var w = track.scrollWidth;
        var cardW = cards[0].offsetWidth;
        startX = vw * 1.02;
        endX = vw / 2 - w + cardW / 2;
        pin.style.setProperty('--track-travel', Math.round((startX - endX) * 1.1) + 'px');
      });
      updaters.push(function () {
        var r = pin.getBoundingClientRect();
        var t = clamp(-r.top / Math.max(1, r.height - vh), 0, 1);
        var x = startX + (endX - startX) * t;
        track.style.setProperty('--track-x', x.toFixed(1) + 'px');
        cards.forEach(function (c) {
          var cx = x + c.offsetLeft + c.offsetWidth / 2;
          var d = clamp((cx - vw / 2) / (vw / 2), -1.4, 1.4);
          c.style.setProperty('--card-r', (d * 7).toFixed(2) + 'deg');
          c.style.setProperty('--card-y', (d * d * 36).toFixed(1) + 'px');
        });
        curX = x;
        if (prev) prev.setAttribute('aria-disabled', target(-1) < 0 ? 'true' : 'false');
        if (next) next.setAttribute('aria-disabled', target(1) < 0 ? 'true' : 'false');
      });
      function centerX(c) { return vw / 2 - c.offsetLeft - c.offsetWidth / 2; }
      function target(dir) {
        var k = -1;
        cards.forEach(function (c, i) {
          var cx = centerX(c);
          if (dir > 0 && k < 0 && cx < curX - 2) k = i;
          if (dir < 0 && cx > curX + 2) k = i;
        });
        return k;
      }
      function go(dir) {
        var k = target(dir);
        if (k < 0) return;
        var r = pin.getBoundingClientRect();
        var t = clamp((startX - centerX(cards[k])) / Math.max(1, startX - endX), 0, 1);
        window.scrollTo({ top: r.top + window.scrollY + t * (r.height - vh), behavior: 'smooth' });
      }
      if (prev) prev.addEventListener('click', function () { go(-1); });
      if (next) next.addEventListener('click', function () { go(1); });
    })();

    /* SERVIZI */
    (function () {
      var pin = $('.services__pin');
      if (!pin) return;
      var cards = $$('.deck__card', pin);
      var counter = $('.services__current', pin);
      var prev = $('.services__prev', pin);
      var next = $('.services__next', pin);
      var n = cards.length, current = 0;
      updaters.push(function () {
        var r = pin.getBoundingClientRect();
        var p = clamp(-r.top / Math.max(1, r.height - vh), 0, 1);
        var steps = p * (n - 1) * 1.2;
        var gone = 0;
        cards.forEach(function (c, i) {
          var t = i < n - 1 ? easeInOut(clamp(steps - i, 0, 1)) : 0;
          var depth = Math.max(0, i - gone);
          var tilt = (i % 2 ? 1 : -1) * Math.min(depth, 2) * 2.5;
          c.style.setProperty('--y', (-135 * t + Math.min(depth, 3) * 3).toFixed(2) + '%');
          c.style.setProperty('--r', (tilt - 16 * t).toFixed(2) + 'deg');
          c.style.setProperty('--s', (1 - Math.min(depth, 3) * 0.04).toFixed(3));
          gone += clamp(steps - i, 0, 1) * (i < n - 1 ? 1 : 0);
        });
        current = Math.min(n - 1, Math.floor(gone + 0.5));
        if (counter) counter.textContent = '0' + (current + 1);
        if (prev) prev.setAttribute('aria-disabled', current === 0 ? 'true' : 'false');
        if (next) next.setAttribute('aria-disabled', current === n - 1 ? 'true' : 'false');
      });
      function go(k) {
        k = clamp(k, 0, n - 1);
        var r = pin.getBoundingClientRect();
        var p = k / ((n - 1) * 1.2);
        window.scrollTo({ top: r.top + window.scrollY + p * (r.height - vh), behavior: 'smooth' });
      }
      if (prev) prev.addEventListener('click', function () { if (current > 0) go(current - 1); });
      if (next) next.addEventListener('click', function () { if (current < n - 1) go(current + 1); });
    })();

    /* INTORNO A NOI */
    (function () {
      var trail = $('.trail');
      var line = $('.trail__line');
      if (!trail || !line || !line.getTotalLength) return;
      var stops = $$('.stop', trail);
      var paws = $$('.trail__paws span', trail).map(function (p) {
        return { el: p, y: parseFloat(p.style.getPropertyValue('--y')) };
      });
      var L = 0, samples = [], stopLen = [], building = false;
      function build(sync) {
        if (building) return;
        building = true;
        var total = line.getTotalLength();
        var N = 240, pts = [], maxY = -Infinity, i = 0;
        function finish() {
          stopLen = stops.map(function (s) {
            var x = +s.getAttribute('data-x'), y = +s.getAttribute('data-y'), best = 0, bestD = Infinity;
            pts.forEach(function (q, k) {
              var dd = (q.x - x) * (q.x - x) + (q.y - y) * (q.y - y);
              if (dd < bestD) { bestD = dd; best = total * k / N; }
            });
            return best;
          });
          trail.style.setProperty('--len', total.toFixed(1));
          L = total;
          request();
        }
        function step() {
          var end = sync ? N : Math.min(N, i + 3);
          for (; i <= end; i++) {
            var pt = line.getPointAtLength(total * i / N);
            pts.push(pt);
            maxY = Math.max(maxY, pt.y);
            samples.push({ len: total * i / N, y: maxY });
          }
          if (i > N) finish(); else requestAnimationFrame(step);
        }
        step();
      }
      setTimeout(function () { build(false); }, 3600);
      updaters.push(function () {
        if (!trail.offsetParent || getComputedStyle(line).display === 'none') return;
        var r = trail.getBoundingClientRect();
        if (!L) { if (r.top < vh * 2) build(false); return; }
        var targetY = (vh * 0.62 - r.top) / r.height * 2200;
        var len = 0;
        for (var k = 0; k < samples.length && samples[k].y <= targetY; k++) len = samples[k].len;
        if (targetY >= 2200) len = L;
        trail.style.setProperty('--trail-p', (len / L).toFixed(4));
        stops.forEach(function (s, j) { s.classList.toggle('is-reached', len >= stopLen[j] - 4); });
        paws.forEach(function (p) { p.el.classList.toggle('is-on', targetY >= p.y); });
      });
    })();

    /* INFO UTILI */
    (function () {
      var fan = $('.fan');
      if (!fan) return;
      var cards = $$('.fan__card', fan);
      measurers.push(function () {
        var center = fan.offsetWidth / 2;
        cards.forEach(function (c) {
          c.style.setProperty('--fan-dx', (center - (c.offsetLeft + c.offsetWidth / 2)).toFixed(1) + 'px');
        });
      });
      updaters.push(function () {
        var r = fan.getBoundingClientRect();
        var t = clamp((vh * 0.95 - r.top) / (vh * 0.6), 0, 1);
        fan.style.setProperty('--fan-p', ease(t).toFixed(4));
      });
    })();
  }

  /* INTORNO A NOI · POSIZIONE TITOLI */
  (function () {
    var names = $$('.stop__name');
    var mq = window.matchMedia('(min-width: 900px)');
    measurers.push(function () {
      names.forEach(function (n) {
        var icon = $('.stop__icon', n);
        if (!mq.matches || !icon) { n.style.removeProperty('--nx'); n.style.removeProperty('--ny'); return; }
        n.style.setProperty('--nx', -(icon.offsetLeft + icon.offsetWidth / 2).toFixed(1) + 'px');
        n.style.setProperty('--ny', -(icon.offsetTop + icon.offsetHeight / 2).toFixed(1) + 'px');
      });
    });
  })();

  /* CICLO */
  var queued = false;
  function frame() { queued = false; updaters.forEach(function (u) { u(); }); }
  function request() { if (!queued) { queued = true; requestAnimationFrame(frame); } }
  function measure() {
    vw = window.innerWidth; vh = window.innerHeight;
    measurers.forEach(function (m) { m(); });
    frame();
  }
  window.addEventListener('scroll', request, { passive: true });
  window.addEventListener('resize', measure);
  window.addEventListener('load', measure);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(measure);
  measure();
})();

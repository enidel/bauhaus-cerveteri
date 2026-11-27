/* Menu mobile: apre e chiude il pannello, si chiude con Esc o al clic su un link */
(function () {
  var toggle = document.querySelector('.menu-toggle');
  var menu = document.getElementById('menu-mobile');
  if (!toggle || !menu) return;

  function setOpen(open) {
    menu.hidden = !open;
    toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    toggle.setAttribute('aria-label', open ? 'Chiudi il menu' : 'Apri il menu');
  }

  toggle.addEventListener('click', function () { setOpen(menu.hidden); });

  Array.prototype.forEach.call(menu.querySelectorAll('.mobile-menu__link'), function (link) {
    link.addEventListener('click', function () { setOpen(false); });
  });

  document.addEventListener('keydown', function (event) {
    if (event.key === 'Escape' && !menu.hidden) { setOpen(false); toggle.focus(); }
  });
})();

/* Navbar: trasparente solo in cima alla pagina; senza bottone finché la hero è visibile
   (sotto la navbar), perché la hero ha già il suo */
(function () {
  var header = document.querySelector('.site-header');
  var hero = document.querySelector('.hero');
  if (!header) return;

  function updateAtTop() {
    header.classList.toggle('site-header--at-top', (window.scrollY || 0) <= 8);
  }
  updateAtTop();
  window.addEventListener('scroll', updateAtTop, { passive: true });

  if (!hero || !('IntersectionObserver' in window)) {
    header.classList.remove('site-header--hero-visible');
    return;
  }
  var bar = header.querySelector('.site-header__bar');
  var observer = new IntersectionObserver(function (entries) {
    header.classList.toggle('site-header--hero-visible', entries[0].isIntersecting);
  }, { rootMargin: '-' + Math.round(bar ? bar.offsetHeight : 72) + 'px 0px 0px 0px' });
  observer.observe(hero);
})();

/* Coda viva: quando il mouse si avvicina scodinzola, più forte e più veloce quanto più è vicino;
   continua finché il mouse resta vicino e si calma quando si allontana.
   Usa element.animate() perché una regola :hover in CSS sostituirebbe la lista delle animazioni
   della coda e, all'uscita del mouse, la farebbe ripartire (e sparire per un attimo). */
(function () {
  var title = document.querySelector('.hero__title');
  var tail = document.querySelector('.hero__tail');
  if (!title || !tail || !tail.animate) return;
  if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  var ease = 'ease-in-out';
  var pointer = null;     // ultima posizione del mouse
  var wag = null;
  var pending = false;

  /* vicinanza (0 = lontano, 1 = sulla coda); il raggio d'azione è proporzionale al titolo */
  function closeness() {
    if (!pointer) return 0;
    var r = tail.getBoundingClientRect();
    var radius = Math.max(180, parseFloat(window.getComputedStyle(title).fontSize) * 2.2);
    var d = Math.hypot(pointer.x - (r.left + r.width / 2), pointer.y - (r.top + r.height / 2));
    return d >= radius ? 0 : 1 - d / radius;
  }

  function wagOnce() {
    if (wag && wag.playState === 'running') return;
    var c = closeness();
    if (c <= 0) return;
    var k = 0.7 + 0.8 * c;                 // ampiezza: da 0,7× a 1,5×
    var duration = 1100 - 600 * c;         // durata: da 1100ms a 500ms
    wag = tail.animate([
      { rotate: '0deg', easing: ease },
      { rotate: (-22 * k) + 'deg', easing: ease, offset: 0.2 },
      { rotate: (12 * k) + 'deg', easing: ease, offset: 0.4 },
      { rotate: (-18 * k) + 'deg', easing: ease, offset: 0.6 },
      { rotate: (8 * k) + 'deg', easing: ease, offset: 0.8 },
      { rotate: '0deg' }
    ], { duration: duration });
    wag.onfinish = wagOnce;                // se il mouse è ancora vicino, ricomincia
  }

  document.addEventListener('pointermove', function (event) {
    if (event.pointerType && event.pointerType !== 'mouse') return;
    pointer = { x: event.clientX, y: event.clientY };
    if (pending) return;
    pending = true;
    window.requestAnimationFrame(function () { pending = false; wagOnce(); });
  }, { passive: true });

  document.documentElement.addEventListener('mouseleave', function () { pointer = null; });
})();

/* Impronte (hero e sezione taglie): ognuna compare quando entra nello schermo scrollando e scompare quando
   ne esce scrollando all'indietro. Se più impronte entrano (o escono) insieme si susseguono: in entrata
   nell'ordine del disegno ogni 100ms, in uscita in ordine inverso ogni 60ms. */
(function () {
  function revealPaws(selector, visibleClass) {
    var paws = document.querySelectorAll(selector);
    if (!paws.length) return;
    if (!('IntersectionObserver' in window)) {
      Array.prototype.forEach.call(paws, function (paw) { paw.classList.add(visibleClass); });
      return;
    }
    var order = Array.prototype.slice.call(paws);
    var observer = new IntersectionObserver(function (entries) {
      var entering = [];
      var leaving = [];
      entries.forEach(function (entry) { (entry.isIntersecting ? entering : leaving).push(entry.target); });
      entering.sort(function (a, b) { return order.indexOf(a) - order.indexOf(b); });
      leaving.sort(function (a, b) { return order.indexOf(b) - order.indexOf(a); });
      entering.forEach(function (paw, index) {
        paw.style.transitionDelay = (index * 100) + 'ms';
        paw.classList.add(visibleClass);
      });
      leaving.forEach(function (paw, index) {
        paw.style.transitionDelay = (index * 60) + 'ms';
        paw.classList.remove(visibleClass);
      });
    }, { rootMargin: '0px 0px -12% 0px' });
    order.forEach(function (paw) { observer.observe(paw); });
  }

  revealPaws('.hero__paw', 'hero__paw--visible');          // impronte della hero
  revealPaws('.sizes__paw', 'sizes__paw--visible');        // impronte in alto a destra nella sezione taglie
})();

/* Stats: la prima volta che la barra entra nello schermo si aggiunge stats--visible (la barra si allarga,
   i testi salgono a cascata, i divisori si disegnano da soli dal basso verso l'alto) e il numero "1.000"
   conta da 0. Poi resta: scrollando all'indietro non si azzera. La prima volta aspetta la fine
   dell'animazione della hero (2,6s dal caricamento). */
(function () {
  var stats = document.querySelector('.stats');
  var list = stats && stats.querySelector('.stats__list');
  if (!list) return;
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (reduce || !('IntersectionObserver' in window)) {
    stats.classList.add('stats--visible');
    return;
  }

  var counter = stats.querySelector('[data-count-to]');

  function format(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, '.'); }

  function startCount() {
    if (!counter) return;
    var target = parseInt(counter.getAttribute('data-count-to'), 10);
    var duration = 1500;
    counter.textContent = '0';
    window.setTimeout(function () {                    // parte con la prima voce (ritardo 200ms)
      var start = window.performance.now();
      (function tick(now) {
        var t = Math.min(1, (now - start) / duration);
        counter.textContent = format(Math.round(target * (1 - Math.pow(1 - t, 3))));
        if (t < 1) window.requestAnimationFrame(tick);
      })(start);
    }, 200);
  }

  function show() {
    stats.classList.add('stats--visible');
    startCount();
  }

  var observer = new IntersectionObserver(function (entries) {
    if (!entries[entries.length - 1].isIntersecting) return;
    observer.disconnect();                             // una volta sola
    window.setTimeout(show, Math.max(0, 2600 - window.performance.now()));
  }, { threshold: 0.15, rootMargin: '0px 0px -5% 0px' });   // la barra parte ritagliata al 76%: soglia sotto quel valore
  observer.observe(list);
})();

/* Struttura: la prima volta che il titolo entra nello schermo si aggiunge structure--visible (le righe del
   titolo salgono una dopo l'altra). La pila di foto ha il suo osservatore: quando entra nello schermo si
   aggiunge photo-stack--visible e le foto arrivano da destra, una dopo l'altra, ma solo a titolo quasi finito
   (--stack-base, scritto sulla sezione). Poi si aggiunge structure--finale e, da desktop, compare il paragrafo
   per ultimo. Poi tutto resta: scrollando all'indietro non si azzera. */
(function () {
  var section = document.querySelector('.structure');
  var title = section && section.querySelector('.structure__title');
  var stack = section && section.querySelector('.photo-stack');
  if (!title) return;
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (reduce || !('IntersectionObserver' in window)) {
    section.classList.add('structure--visible', 'structure--finale');
    if (stack) stack.classList.add('photo-stack--visible');
    return;
  }

  var titleRevealedAt = null;
  var TITLE_WAIT = 1000;                  // ms dall'inizio del titolo prima che parta la prima foto

  function revealTitle() {
    if (titleRevealedAt !== null) return;
    titleRevealedAt = window.performance.now();
    section.classList.add('structure--visible');
  }

  var titleObserver = new IntersectionObserver(function (entries) {
    if (!entries[entries.length - 1].isIntersecting) return;
    titleObserver.disconnect();                        // una volta sola
    revealTitle();
  }, { threshold: 0.3, rootMargin: '0px 0px -10% 0px' });
  titleObserver.observe(title);

  if (!stack) return;
  var stackObserver = new IntersectionObserver(function (entries) {
    if (!entries[entries.length - 1].isIntersecting) return;
    stackObserver.disconnect();                        // una volta sola
    revealTitle();                                     // se le foto sono visibili, il titolo lo è già (o parte ora)
    var wait = Math.max(0, TITLE_WAIT - (window.performance.now() - titleRevealedAt));
    section.style.setProperty('--stack-base', Math.round(wait) + 'ms');
    stack.classList.add('photo-stack--visible');
    section.classList.add('structure--finale');
  }, { threshold: 0.25, rootMargin: '0px 0px -10% 0px' });
  stackObserver.observe(stack);
})();

/* Struttura a scroll: con il palco fisso (structure--pinned) la sezione è alta 3,2 schermi. La posizione di
   scroll diventa --expand (0 → 1: le tre foto passano da pila a tutto schermo, in fila, mentre il testo
   sfuma) e poi lo scorrimento orizzontale tra le foto (con una pausa su ognuna). La prima foto è l'ultima del
   DOM (quella in cima alla pila): si allarga verso sinistra; le altre la seguono, nell'ordine inverso del DOM,
   e si dispongono alla sua destra, quindi arrivano da destra. Le foto si muovono da dove sono nel layout a una
   posizione calcolata (left, top, width, height, raggio), quindi scrollando all'indietro tornano
   esattamente nella pila.
   Il palco è fisso solo da 1024px e solo se titolo, lista e paragrafo stanno tutti nello schermo (altezza
   dello schermo meno il padding): altrimenti (telefoni, schermi bassi) la sezione è un layout normale, con le
   foto una sotto l'altra e la stessa entrata a carte. Senza movimento ridotto sempre layout normale. */
(function () {
  var section = document.querySelector('.structure');
  var stage = section && section.querySelector('.structure__stage');
  var stack = stage && stage.querySelector('.photo-stack');
  if (!stack) return;
  if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  var inner = stage.querySelector('.structure__inner');
  var text = stage.querySelector('.structure__text');
  var desktop = window.matchMedia ? window.matchMedia('(min-width: 1024px)') : { matches: false };
  var cards = Array.prototype.slice.call(stack.querySelectorAll('.photo-stack__photo'));
  var steps = cards.length - 1;                  // passaggi tra una foto e l'altra
  var HOLD = 30, EXPAND = 70, PAN = 120;         // quote di scroll, in svh: pausa, ingrandimento, scorrimento (somma = 220, come il CSS)
  var TAIL = 100;                                // coda in svh, come il CSS: il palco resta fisso mentre i servizi salgono
  var total = HOLD + EXPAND + PAN;
  var expandStart = HOLD / total;
  var expandEnd = (HOLD + EXPAND) / total;
  var pinned = false;
  var geo = null;
  var pending = false;
  var skipped = false;

  function clamp(n, min, max) { return Math.min(max, Math.max(min, n)); }
  function smooth(t) { return t * t * (3 - 2 * t); }
  function lerp(a, b, t) { return a + (b - a) * t; }

  function clearCards() {
    cards.forEach(function (card) {
      card.style.left = card.style.top = card.style.width = card.style.height = card.style.borderRadius = '';
    });
  }

  /* altezza disponibile nel palco (schermo meno padding) e altezza naturale del testo:
     il contenitore del testo è stirato alla riga, quindi si sommano i suoi blocchi e gli spazi */
  function availableHeight() {
    var cs = window.getComputedStyle(inner);
    return stage.clientHeight - parseFloat(cs.paddingTop) - parseFloat(cs.paddingBottom);
  }

  function textHeight() {
    var gap = parseFloat(window.getComputedStyle(text).rowGap) || 0;
    var blocks = Array.prototype.slice.call(text.children);
    return blocks.reduce(function (h, block) { return h + block.offsetHeight; }, 0) + gap * (blocks.length - 1);
  }

  /* decide se fissare il palco: prova con structure--pinned e lo toglie se il testo non sta nello schermo.
     La larghezza massima della pila (rapporto 809 : 660) si scrive prima di misurare il testo, perché
     decide la larghezza della sua colonna. */
  function decidePinned() {
    clearCards();
    section.classList.remove('structure--pinned');
    if (!desktop.matches) return false;
    section.classList.add('structure--pinned');
    stage.style.setProperty('--stack-max-width', Math.max(220, Math.floor(availableHeight() * 809 / 660)) + 'px');
    if (textHeight() > availableHeight()) {
      section.classList.remove('structure--pinned');
      return false;
    }
    return true;
  }

  /* posizioni di partenza (nel layout, senza trasformazioni) e di arrivo, nel sistema della pila */
  function measure() {
    pinned = decidePinned();
    if (!pinned) { geo = null; return; }
    var s = stack.getBoundingClientRect();
    var st = stage.getBoundingClientRect();
    geo = {
      dx: st.left - s.left,
      dy: st.top - s.top,
      w: st.width,
      h: st.height,
      cards: cards.map(function (card) {
        return {
          x: card.offsetLeft, y: card.offsetTop, w: card.offsetWidth, h: card.offsetHeight,
          r: parseFloat(window.getComputedStyle(card).borderTopLeftRadius) || 0
        };
      })
    };
  }

  function update() {
    pending = false;
    if (!pinned || !geo) return;
    var span = section.offsetHeight - stage.offsetHeight;
    if (span <= 0) return;
    var animSpan = span * total / (total + TAIL);                     // la coda non fa parte dell'animazione delle foto
    var p = clamp(-section.getBoundingClientRect().top / animSpan, 0, 1);
    var e = smooth(clamp((p - expandStart) / (expandEnd - expandStart), 0, 1));
    var u = clamp((p - expandEnd) / (1 - expandEnd), 0, 1) * steps;
    var k = Math.min(Math.floor(u), steps - 1);
    var pan = (k + smooth(clamp((u - k - 0.18) / 0.64, 0, 1))) / steps;   // pausa a inizio e fine di ogni passaggio

    stage.style.setProperty('--expand', e.toFixed(4));
    if (e <= 0) { clearCards(); return; }
    if (!skipped) { skipped = true; section.classList.add('structure--skip'); }

    cards.forEach(function (card, i) {
      var g = geo.cards[i];
      // in fila, una per schermo: la prima (ultima del DOM) a x = 0, le altre alla sua destra;
      // con pan da 0 a 1 la fila scorre verso sinistra e arrivano da destra
      var targetX = geo.dx + (steps - i) * geo.w - pan * steps * geo.w;
      card.style.left = lerp(g.x, targetX, e) + 'px';
      card.style.top = lerp(g.y, geo.dy, e) + 'px';
      card.style.width = lerp(g.w, geo.w, e) + 'px';
      card.style.height = lerp(g.h, geo.h, e) + 'px';
      card.style.borderRadius = lerp(g.r, 0, e) + 'px';
    });
  }

  function request() {
    if (pending) return;
    pending = true;
    window.requestAnimationFrame(update);
  }

  function remeasure() { measure(); request(); }

  window.addEventListener('scroll', request, { passive: true });
  window.addEventListener('resize', remeasure);
  window.addEventListener('load', remeasure);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(remeasure);
  remeasure();
})();

/* Servizi: entrano da sotto e si formano da un pallino scuro. Il cerchio (clip-path) ha il centro al bordo basso
   dello schermo, al centro in orizzontale, e il raggio cresce con lo scroll da un pallino di 14px fino a coprire
   tutto lo schermo (foto sotto compresa) quando il bordo alto della sezione è all'85% dell'altezza dello
   schermo. Finché il bordo alto è sotto la cima dello schermo lo sfondo scuro è il fondo fisso ::before
   (services--revealing), poi subentra lo sfondo della sezione (services--covered).
   Mentre il cerchio si espande i contenuti salgono da sotto in parallasse: --services-lift va da 1 (sezione
   ancora sotto lo schermo) a 0 (a posto, quando è entrata del 95%) e il CSS lo moltiplica per la profondità
   di ogni gruppo (--services-depth). Tutto dipende solo dalla posizione di scroll, quindi scrollando
   all'indietro i contenuti scendono, il cerchio si rimpicciolisce e il pallino scompare.
   Il titolo parte grande quanto quello della hero (--services-title-scale = rapporto tra i due font) e torna
   alla sua grandezza: --services-title-lift resta a 1 finché il titolo, ancora sotto la piega, non entra
   nello schermo (sezione entrata del 42%) e poi scende a 0 insieme alla parallasse.
   In più ogni elemento ha la sua entrata (comparsa + rimbalzo, separatori da sinistra a destra) quando sale
   sopra l'80% dell'altezza dello schermo: gli si aggiunge il modificatore --visible (es. services__item--visible).
   Quando la sezione torna del tutto sotto lo schermo i modificatori si tolgono e l'entrata riparte. */
(function () {
  var services = document.querySelector('.services');
  if (!services) return;
  if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  var DOT = 14;                                  // raggio iniziale, px
  var LIFT_END = 0.95;                           // i contenuti sono a posto quando la sezione è entrata del 95%
  var TITLE_SHRINK_FROM = 0.42;                  // il titolo inizia a ridursi quando la sezione è entrata del 42%
  var pending = false;
  var shown = false;
  services.classList.add('services--animated');

  /* rapporto tra il font del titolo della hero e quello del titolo dei servizi, a ogni larghezza */
  var heroTitle = document.querySelector('.hero__title');
  var servicesTitle = services.querySelector('.services__title');
  function measureTitleScale() {
    if (!heroTitle || !servicesTitle) return;
    var ratio = parseFloat(window.getComputedStyle(heroTitle).fontSize) / parseFloat(window.getComputedStyle(servicesTitle).fontSize);
    services.style.setProperty('--services-title-scale', ratio.toFixed(3));
  }

  var header = services.querySelector('.services__header');
  var revealed = Array.prototype.slice.call(services.querySelectorAll(
    '.services__eyebrow, .services__title, .services__intro, .services__item'));
  function visibleClass(el) { return el.classList[0] + '--visible'; }     // es. services__item → services__item--visible
  // la linea sotto l'intestazione sta in fondo, sotto il paragrafo: si disegna quando il paragrafo compare
  function show(el) {
    el.classList.add(visibleClass(el));
    if (el.classList.contains('services__intro') && header) header.classList.add(visibleClass(header));
  }

  if ('IntersectionObserver' in window) {
    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) show(entry.target);
      });
    }, { rootMargin: '0px 0px -20% 0px', threshold: 0.15 });
    revealed.forEach(function (el) { observer.observe(el); });
  } else {
    revealed.forEach(show);
  }

  function clamp(n, min, max) { return Math.min(max, Math.max(min, n)); }
  function smooth(t) { return t * t * (3 - 2 * t); }

  function update() {
    pending = false;
    var vh = window.innerHeight;
    var top = services.getBoundingClientRect().top;
    var q = clamp((vh - top) / (vh * 0.85), 0, 1);
    var max = Math.hypot(window.innerWidth / 2, vh) * 1.05;           // raggio che copre il punto più lontano
    var radius = q <= 0 ? 0 : DOT + (max - DOT) * smooth(q);
    services.style.setProperty('--services-reveal', radius.toFixed(1) + 'px');
    services.style.setProperty('--services-origin-y', (vh - top).toFixed(1) + 'px');
    services.classList.toggle('services--revealing', top > 1 && q > 0);   // 1px di tolleranza: a fine pagina il bordo alto
    services.classList.toggle('services--covered', top <= 1);              // può restare a una frazione di pixel sopra lo zero

    if (q > 0) {
      shown = true;
    } else if (shown && 'IntersectionObserver' in window) {                 // sezione di nuovo del tutto sotto lo schermo
      shown = false;
      revealed.forEach(function (el) { el.classList.remove(visibleClass(el)); });
      if (header) header.classList.remove(visibleClass(header));
    }

    var s = clamp((vh - top) / vh, 0, 1);                              // quanto la sezione è entrata
    services.style.setProperty('--services-lift', (1 - smooth(clamp(s / LIFT_END, 0, 1))).toFixed(4));
    services.style.setProperty('--services-title-lift',
      (1 - smooth(clamp((s - TITLE_SHRINK_FROM) / (LIFT_END - TITLE_SHRINK_FROM), 0, 1))).toFixed(4));
  }

  function request() {
    if (pending) return;
    pending = true;
    window.requestAnimationFrame(update);
  }

  /* se i servizi sono più alti dello schermo restano fermi quando il loro bordo basso arriva al bordo basso:
     top negativo = altezza dello schermo meno altezza della sezione (la sezione dopo li copre) */
  function measureStick() {
    services.style.setProperty('--services-stick-top', Math.min(0, window.innerHeight - services.offsetHeight) + 'px');
  }

  window.addEventListener('scroll', request, { passive: true });
  window.addEventListener('resize', function () { measureStick(); measureTitleScale(); request(); });
  window.addEventListener('load', measureStick);
  window.addEventListener('load', measureTitleScale);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(measureTitleScale);
  measureStick();
  measureTitleScale();
  update();
})();

/* Taglie: quando il testo è visibile al 50% le tre parole entrano una dopo l'altra (a 300, 800 e 1300ms)
   e l'illustrazione cresce a ogni parola; poi compaiono paragrafo, pulsante e nota. */
(function () {
  var sizes = document.querySelector('.sizes');
  var text = sizes && sizes.querySelector('.sizes__text');
  if (!text) return;
  var words = Array.prototype.slice.call(sizes.querySelectorAll('.sizes__word'));
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function showSize(n) {
    ['sizes--step-1', 'sizes--step-2', 'sizes--step-3'].forEach(function (c) { sizes.classList.remove(c); });
    sizes.classList.add('sizes--step-' + n);
    words.forEach(function (word, i) { word.classList.toggle('sizes__word--visible', i < n); });
  }

  function run() {
    if (reduce) { showSize(words.length); sizes.classList.add('sizes--done'); return; }
    words.forEach(function (_, k) { window.setTimeout(function () { showSize(k + 1); }, 300 + k * 500); });
    window.setTimeout(function () { sizes.classList.add('sizes--done'); }, 300 + words.length * 500 + 200);
  }

  if (!('IntersectionObserver' in window)) { run(); return; }
  var observer = new IntersectionObserver(function (entries) {
    if (!entries.some(function (entry) { return entry.isIntersecting; })) return;
    observer.disconnect();                             // una volta sola
    run();
  }, { threshold: 0.5 });
  observer.observe(text);
})();

/* Intorno a noi: quando la lista delle distanze entra nello schermo le righe salgono una dopo l'altra
   (modificatore places__list--visible). Una volta sola. */
(function () {
  var list = document.querySelector('.places__list');
  if (!list) return;
  if (!('IntersectionObserver' in window)) { list.classList.add('places__list--visible'); return; }
  var observer = new IntersectionObserver(function (entries) {
    if (!entries[0].isIntersecting) return;
    observer.disconnect();
    list.classList.add('places__list--visible');
  }, { threshold: 0.3 });
  observer.observe(list);
})();

/* Taglie: come i servizi, restano ferme mentre la sezione dopo sale a coprirle. Se sono più alte dello schermo
   si fermano quando il loro bordo basso arriva al bordo basso (top negativo, letto da --sizes-stick-top). */
(function () {
  var sizes = document.querySelector('.sizes');
  if (!sizes) return;
  function measure() {
    sizes.style.setProperty('--sizes-stick-top', Math.min(0, window.innerHeight - sizes.offsetHeight) + 'px');
  }
  window.addEventListener('resize', measure);
  window.addEventListener('load', measure);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(measure);
  measure();
})();

/* Comparsa: gli elementi con la classe reveal compaiono (reveal--visible) quando entrano nello schermo.
   Una volta sola; senza IntersectionObserver restano visibili. */
(function () {
  var items = document.querySelectorAll('.reveal');
  if (!items.length) return;
  if (!('IntersectionObserver' in window)) {
    Array.prototype.forEach.call(items, function (item) { item.classList.add('reveal--visible'); });
    return;
  }
  var observer = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (!entry.isIntersecting) return;
      observer.unobserve(entry.target);
      entry.target.classList.add('reveal--visible');
    });
  }, { threshold: 0.15, rootMargin: '0px 0px -8% 0px' });
  Array.prototype.forEach.call(items, function (item) { observer.observe(item); });
})();

/* Calendario di esempio: frecce per cambiare mese (dal mese di partenza ai 12 successivi).
   Giorni occupati di esempio: venerdì, sabato e domenica dal 6 al 28 del mese. */
(function () {
  var calendar = document.querySelector('.calendar');
  if (!calendar) return;
  var grid = calendar.querySelector('.calendar__grid');
  var title = calendar.querySelector('.calendar__title');
  var buttons = calendar.querySelectorAll('.calendar__nav');
  var prev = buttons[0];
  var next = buttons[1];
  var names = ['Gennaio', 'Febbraio', 'Marzo', 'Aprile', 'Maggio', 'Giugno', 'Luglio', 'Agosto', 'Settembre', 'Ottobre', 'Novembre', 'Dicembre'];
  var startYear = parseInt(calendar.getAttribute('data-year'), 10);
  var startMonth = parseInt(calendar.getAttribute('data-month'), 10);
  var offset = 0;
  var LAST = 12;

  function render() {
    var year = startYear + Math.floor((startMonth + offset) / 12);
    var month = (startMonth + offset) % 12;
    var first = (new Date(year, month, 1).getDay() + 6) % 7;      // 0 = lunedì
    var count = new Date(year, month + 1, 0).getDate();
    var fragment = document.createDocumentFragment();
    var i;
    for (i = 0; i < first; i++) {
      var empty = document.createElement('span');
      empty.className = 'calendar__day calendar__day--empty';
      empty.setAttribute('aria-hidden', 'true');
      fragment.appendChild(empty);
    }
    for (i = 1; i <= count; i++) {
      var weekday = (first + i - 1) % 7;
      var busy = weekday >= 4 && i >= 6 && i <= 28;
      var day = document.createElement('span');
      day.className = 'calendar__day calendar__day--' + (busy ? 'busy' : 'free');
      day.setAttribute('aria-label', i + ' ' + names[month].toLowerCase() + ', ' + (busy ? 'occupato' : 'libero'));
      day.textContent = i;
      fragment.appendChild(day);
    }
    grid.textContent = '';
    grid.appendChild(fragment);
    title.textContent = names[month] + ' ' + year;
    prev.disabled = offset === 0;
    next.disabled = offset === LAST;
  }

  prev.addEventListener('click', function () { if (offset > 0) { offset--; render(); } });
  next.addEventListener('click', function () { if (offset < LAST) { offset++; render(); } });
})();

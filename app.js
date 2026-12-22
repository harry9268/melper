/* Melper Distribuciones · interacción de la web (sin librerías) */
(function () {
  'use strict';
  var B = document.body, WA = B.dataset.wa, HOLA = 'Hola Melper';
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var norm = function (s) { return (s || '').toString().toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9.,/ ]+/g, ' ').replace(/\s+/g, ' ').trim(); };
  // "200 bar", "25 l", "15 l/min": número + unidad se busca junto
  var toks = function (q) { return norm(q).replace(/(\d[\d.,]*) (bar|l|ml|kg|w|kw|cc|mm|cm|m|hp|v|rpm|l\/min|l\/h|m2\/h|uds?)(?= |$)/g, '$1\u00a0$2').split(' ').filter(Boolean).map(function (w) { return w.replace('\u00a0', ' '); }); };
  var esc = function (s) { return (s || '').replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  var waUrl = function (msg) { return 'https://wa.me/' + WA + '?text=' + encodeURIComponent(msg); };
  var abrirWA = function (msg) { window.open(waUrl(msg), '_blank', 'noopener'); };

  /* ---------- aviso flotante ---------- */
  var toastEl = $('#toast'), toastT;
  function toast(txt, boton) {
    if (!toastEl) return;
    toastEl.innerHTML = '<span>' + esc(txt) + '</span>' + (boton ? '<button type="button">Ver pedido</button>' : '');
    toastEl.classList.add('show');
    var b = $('button', toastEl); if (b) b.onclick = abrirPedido;
    clearTimeout(toastT); toastT = setTimeout(function () { toastEl.classList.remove('show'); }, 3200);
  }

  /* ---------- menú móvil y desplegable ---------- */
  $$('[data-nav-open]').forEach(function (b) { b.addEventListener('click', function () { B.classList.add('nav-open'); }); });
  $$('[data-nav-close]').forEach(function (b) { b.addEventListener('click', function () { B.classList.remove('nav-open'); }); });
  $$('.dd>button').forEach(function (b) {
    b.addEventListener('click', function () { var o = b.parentNode.classList.toggle('open'); b.setAttribute('aria-expanded', o); });
  });
  document.addEventListener('click', function (e) { $$('.dd.open').forEach(function (d) { if (!d.contains(e.target)) d.classList.remove('open'); }); });

  /* ---------- buscador con sugerencias ---------- */
  var IDX = (window.MELPER_IDX || []).map(function (p) { return { slug: p[0], nombre: p[1], linea: p[2], cat: p[3], img: p[4], s: norm(p[1] + ' ' + p[5]) }; });
  function buscar(q) {
    var t = toks(q); if (!t.length) return [];
    var res = [];
    IDX.forEach(function (p) {
      var ok = t.every(function (w) { return p.s.indexOf(w) > -1; });
      if (!ok) return;
      var n = norm(p.nombre), sc = 0;
      t.forEach(function (w) { if (n.indexOf(w) > -1) sc += 3; if (n.indexOf(w) === 0) sc += 2; });
      res.push({ p: p, sc: sc });
    });
    res.sort(function (a, b) { return b.sc - a.sc; });
    return res.map(function (r) { return r.p; });
  }
  function marcar(txt, q) {
    var out = esc(txt);
    norm(q).split(' ').filter(function (w) { return w.length > 1; }).forEach(function (w) {
      var re = new RegExp('(' + w.replace(/[.*+?^${}()|[\]\\/]/g, '\\$&') + ')', 'ig');
      out = out.replace(re, '<mark>$1</mark>');
    });
    return out;
  }
  $$('form.search[data-suggest]').forEach(function (f) {
    var inp = $('input', f), box = document.createElement('div'), sel = -1;
    box.className = 'suggest'; box.hidden = true; box.setAttribute('role', 'listbox'); f.appendChild(box);
    function pintar() {
      var q = inp.value.trim(); sel = -1;
      if (q.length < 2) { box.hidden = true; return; }
      var r = buscar(q);
      if (!r.length) { box.innerHTML = '<div class="none">No encontramos «' + esc(q) + '». Prueba con otra palabra o <a href="#" data-wa-q>pregúntanos por WhatsApp</a>.</div>'; }
      else {
        box.innerHTML = r.slice(0, 7).map(function (p) {
          return '<a href="' + p.slug + '.html" role="option"><img src="' + p.img + '" alt="" loading="lazy"><span><strong>' + marcar(p.nombre, q) + '</strong><small>' + esc(p.linea + ' · ' + p.cat) + '</small></span></a>';
        }).join('') + '<a class="all" href="catalogo.html?q=' + encodeURIComponent(q) + '">Ver los ' + r.length + ' resultados →</a>';
      }
      box.hidden = false;
      var w = $('[data-wa-q]', box); if (w) w.onclick = function (e) { e.preventDefault(); abrirWA(HOLA + ', estoy buscando: ' + q + '. ¿Lo tenéis?'); };
    }
    inp.addEventListener('input', pintar);
    inp.addEventListener('focus', pintar);
    inp.addEventListener('keydown', function (e) {
      var items = $$('a', box); if (box.hidden || !items.length) return;
      if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
        e.preventDefault(); sel = (sel + (e.key === 'ArrowDown' ? 1 : -1) + items.length) % items.length;
        items.forEach(function (a, i) { a.classList.toggle('on', i === sel); });
      } else if (e.key === 'Enter' && sel > -1) { e.preventDefault(); location.href = items[sel].href; }
      else if (e.key === 'Escape') { box.hidden = true; }
    });
    document.addEventListener('click', function (e) { if (!f.contains(e.target)) box.hidden = true; });
    f.addEventListener('submit', function (e) {
      if (f.dataset.local !== undefined) { e.preventDefault(); return; }
      e.preventDefault(); location.href = 'catalogo.html?q=' + encodeURIComponent(inp.value.trim());
    });
  });

  /* ---------- filtros del catálogo y de las líneas ---------- */
  var grid = $('[data-filtrable]');
  if (grid) {
    var cards = $$('.pcard', grid), est = { linea: '', cat: '', sector: '', q: '' }, P = new URLSearchParams(location.search);
    ['linea', 'cat', 'sector', 'q'].forEach(function (k) { if (P.get(k)) est[k] = P.get(k); });
    var qInp = $('[data-filter-q]'); if (qInp && est.q) qInp.value = est.q;
    var cuenta = $('[data-count]'), vacio = $('[data-empty]');
    function aplicar() {
      var t = toks(est.q), n = 0;
      cards.forEach(function (c) {
        var d = c.dataset, ok = (!est.linea || d.linea === est.linea) && (!est.cat || d.cat === est.cat) &&
          (!est.sector || ('|' + d.sect + '|').indexOf('|' + est.sector + '|') > -1) &&
          t.every(function (w) { return d.s.indexOf(w) > -1; });
        c.hidden = !ok; if (ok) n++;
      });
      if (cuenta) cuenta.textContent = n + (n === 1 ? ' producto' : ' productos');
      if (vacio) vacio.hidden = n > 0;
      $$('[data-f]').forEach(function (b) { b.classList.toggle('on', (est[b.dataset.f] || '') === b.dataset.v); b.setAttribute('aria-pressed', (est[b.dataset.f] || '') === b.dataset.v); });
      // las categorías visibles dependen de la línea elegida
      $$('[data-f="cat"]').forEach(function (b) { if (b.dataset.v) b.hidden = !!est.linea && b.dataset.l !== est.linea; });
      if (grid.dataset.filtrable === 'url') {
        var u = new URLSearchParams(); Object.keys(est).forEach(function (k) { if (est[k]) u.set(k, est[k]); });
        history.replaceState(null, '', location.pathname + (u.toString() ? '?' + u : ''));
      }
    }
    $$('[data-f]').forEach(function (b) {
      b.addEventListener('click', function () {
        est[b.dataset.f] = b.dataset.v;
        if (b.dataset.f === 'linea') est.cat = '';
        aplicar();
        if (window.innerWidth < 920) { var fl = $('.filters'); if (fl) fl.classList.remove('open'); }
      });
    });
    if (qInp) qInp.addEventListener('input', function () { est.q = qInp.value; aplicar(); });
    var ft = $('.filters-toggle'); if (ft) ft.addEventListener('click', function () { $('.filters').classList.toggle('open'); });
    var orden = $('[data-sort]');
    if (orden) orden.addEventListener('change', function () {
      var v = orden.value, arr = cards.slice();
      if (v) arr.sort(function (a, b) { var x = parseFloat(a.dataset[v]) || 0, y = parseFloat(b.dataset[v]) || 0; return orden.selectedOptions[0].dataset.dir === 'desc' ? y - x : x - y; });
      else arr.sort(function (a, b) { return a.dataset.i - b.dataset.i; });
      arr.forEach(function (c) { grid.appendChild(c); });
    });
    aplicar();
  }

  /* ---------- filtro dentro de tablas largas ---------- */
  $$('[data-tfilter]').forEach(function (inp) {
    var rows = $$('tbody tr', document.getElementById(inp.dataset.tfilter));
    inp.addEventListener('input', function () {
      var t = toks(inp.value);
      rows.forEach(function (r) { var s = norm(r.textContent); r.hidden = !t.every(function (w) { return s.indexOf(w) > -1; }); });
    });
  });

  /* ---------- mi pedido (se guarda en este navegador) ---------- */
  var KEY = 'melper-pedido', KEYD = 'melper-datos';
  var leer = function (k, d) { try { return JSON.parse(localStorage.getItem(k)) || d; } catch (e) { return d; } };
  var guardar = function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { } };
  var pedido = leer(KEY, []);
  function contar() {
    var n = pedido.reduce(function (a, i) { return a + i.qty; }, 0);
    $$('.cart-count').forEach(function (c) { c.textContent = n; c.dataset.n = n; });
  }
  function anadir(it, qty) {
    qty = Math.max(1, parseInt(qty, 10) || 1);
    var id = it.slug + '|' + (it.ref || ''), ex = pedido.filter(function (x) { return x.id === id; })[0];
    if (ex) ex.qty += qty; else pedido.push({ id: id, slug: it.slug, nombre: it.nombre, ref: it.ref || '', fmt: it.fmt || '', img: it.img || '', qty: qty });
    guardar(KEY, pedido); contar(); pintarPedido();
    toast('Añadido a tu pedido: ' + it.nombre + (it.fmt && it.fmt !== 'Unidad' ? ' · ' + it.fmt : ''), true);
  }
  function linea(i) {
    var extra = [];
    if (i.fmt && i.fmt !== 'Unidad') extra.push(i.fmt);
    if (i.ref && i.ref !== i.nombre && i.nombre.indexOf(i.ref) === -1) extra.push('ref. ' + i.ref);
    return '• ' + i.qty + ' × ' + i.nombre + (extra.length ? ' — ' + extra.join(', ') : '');
  }
  var body = $('[data-cart-body]'), datos = leer(KEYD, {});
  function pintarPedido() {
    if (!body) return;
    if (!pedido.length) {
      body.innerHTML = '<div class="cart-empty"><strong>Tu pedido está vacío</strong>Añade productos desde el catálogo con el botón «Añadir» y envíanos la lista completa por WhatsApp. Te respondemos con precios y disponibilidad.</div>';
    } else {
      body.innerHTML = pedido.map(function (i, k) {
        return '<div class="citem"><img src="' + esc(i.img) + '" alt=""><div><strong>' + esc(i.nombre) + '</strong><small>' + esc([i.fmt !== 'Unidad' ? i.fmt : '', i.ref && i.nombre.indexOf(i.ref) === -1 ? 'Ref. ' + i.ref : ''].filter(Boolean).join(' · ')) +
          '</small><br><button type="button" class="rm" data-rm="' + k + '">Quitar</button></div><div class="qty"><button type="button" data-q="' + k + '" data-d="-1" aria-label="Menos">−</button><input type="number" min="1" value="' + i.qty + '" data-qi="' + k + '" aria-label="Cantidad"><button type="button" data-q="' + k + '" data-d="1" aria-label="Más">+</button></div></div>';
      }).join('');
    }
    var f = $('[data-cart-foot]'); if (f) f.hidden = !pedido.length;
  }
  if (body) {
    body.addEventListener('click', function (e) {
      var t = e.target;
      if (t.dataset.rm !== undefined) { pedido.splice(+t.dataset.rm, 1); }
      else if (t.dataset.q !== undefined) { var it = pedido[+t.dataset.q]; it.qty = Math.max(1, it.qty + (+t.dataset.d)); }
      else return;
      guardar(KEY, pedido); contar(); pintarPedido();
    });
    body.addEventListener('change', function (e) {
      if (e.target.dataset.qi === undefined) return;
      pedido[+e.target.dataset.qi].qty = Math.max(1, parseInt(e.target.value, 10) || 1); guardar(KEY, pedido); contar();
    });
  }
  var cf = $('[data-cart-form]');
  if (cf) {
    ['nombre', 'isla', 'nota'].forEach(function (k) { if (datos[k] && cf.elements[k]) cf.elements[k].value = datos[k]; });
    cf.addEventListener('input', function () { ['nombre', 'isla', 'nota'].forEach(function (k) { datos[k] = cf.elements[k].value; }); guardar(KEYD, datos); });
    cf.addEventListener('submit', function (e) {
      e.preventDefault(); if (!pedido.length) return;
      var m = HOLA + ', quiero pedir precio y disponibilidad de:\n' + pedido.map(linea).join('\n');
      if (cf.elements.nombre.value.trim()) m += '\n\nNombre / empresa: ' + cf.elements.nombre.value.trim();
      m += '\nIsla: ' + cf.elements.isla.value;
      if (cf.elements.nota.value.trim()) m += '\nComentario: ' + cf.elements.nota.value.trim();
      m += '\n\n(Pedido enviado desde la web)';
      abrirWA(m);
    });
  }
  var vaciar = $('[data-cart-clear]');
  if (vaciar) vaciar.addEventListener('click', function () { if (confirm('¿Vaciar la lista del pedido?')) { pedido = []; guardar(KEY, pedido); contar(); pintarPedido(); } });
  function abrirPedido() { B.classList.add('cart-open'); var c = $('.drawer .x'); if (c) c.focus(); }
  $$('[data-cart-open]').forEach(function (b) { b.addEventListener('click', function (e) { e.preventDefault(); abrirPedido(); }); });
  $$('[data-cart-close]').forEach(function (b) { b.addEventListener('click', function () { B.classList.remove('cart-open'); }); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') { B.classList.remove('cart-open'); B.classList.remove('nav-open'); } });

  // botones «Añadir» de tarjetas y filas de tabla
  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-add]'); if (!b) return;
    e.preventDefault();
    anadir({ slug: b.dataset.slug, nombre: b.dataset.nombre, img: b.dataset.img, ref: b.dataset.ref, fmt: b.dataset.fmt }, 1);
    b.classList.add('done'); setTimeout(function () { b.classList.remove('done'); }, 1200);
  });

  /* ---------- ficha de producto ---------- */
  var buy = $('[data-buy]');
  if (buy) {
    var opts = JSON.parse(buy.dataset.opts || '[]'), sel = $('select', buy), q = $('.qty input', buy);
    var actual = function () { var o = opts[sel ? +sel.value : 0] || ['', 'Unidad']; return { slug: buy.dataset.slug, nombre: buy.dataset.nombre, img: buy.dataset.img, ref: o[0], fmt: o[1] }; };
    $$('.qty button', buy).forEach(function (b) { b.addEventListener('click', function () { q.value = Math.max(1, (parseInt(q.value, 10) || 1) + (+b.dataset.d)); }); });
    $$('[data-buy-add]').forEach(function (b) { b.addEventListener('click', function () { anadir(actual(), q.value); }); });
    $$('[data-buy-wa]').forEach(function (b) {
      b.addEventListener('click', function () {
        var it = actual(); it.qty = Math.max(1, parseInt(q.value, 10) || 1);
        abrirWA(HOLA + ', quería precio y disponibilidad de:\n' + linea(it) + '\n\n' + location.href);
      });
    });
  }

  /* ---------- formulario de recambios ---------- */
  var rf = $('#rec-form');
  if (rf) rf.addEventListener('submit', function (e) {
    e.preventDefault();
    var f = rf.elements, m = HOLA + ', busco un recambio:\n• Pieza o referencia: ' + f.ref.value.trim();
    if (f.modelo.value.trim()) m += '\n• Máquina: ' + f.modelo.value.trim();
    m += '\n\nNombre: ' + f.nombre.value.trim() + '\nIsla: ' + f.isla.value;
    abrirWA(m);
  });

  contar(); pintarPedido();
})();

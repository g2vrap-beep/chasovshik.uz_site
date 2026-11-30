/* CHASOVSHIK.UZ — ссылки, тариф, этапы hero, калькулятор */
(function () {
  'use strict';
  var S = window.SITE, P = window.PRICES, fmt = window.fmtPrice, T = window.T;
  /* в тарифе без «сум» — валюта указана в подзаголовке */
  var short = window.fmtShort;

  /* ссылки из data.js */
  document.querySelectorAll('.js-phone').forEach(function (a) { a.href = S.phoneHref; });
  document.querySelectorAll('.js-map').forEach(function (a) { a.href = S.map; });

  /* этапы сборки в hero */
  var ol = document.querySelector('.hero-stages');
  if (ol && window.STAGES) {
    ol.innerHTML = window.STAGES.map(function (s) {
      return '<li><span class="st-part">' + s.title + '</span><span class="st-svc">' + s.service +
        '</span><span class="st-price">' + window.priceOf(s.price) + '</span></li>';
    }).join('');
  }

  /* тариф */
  var box = document.getElementById('tariff');
  if (box) {
    var groups = [];
    P.forEach(function (p) { if (groups.indexOf(p.group) < 0) groups.push(p.group); });
    box.innerHTML = groups.map(function (g) {
      var rows = P.filter(function (p) { return p.group === g; });
      var hasM = rows.some(function (r) { return r.m != null; });
      var hasQ = rows.some(function (r) { return r.q != null; });
      return '<div class="t-group"><h3>' + g + '</h3><table><thead><tr><th scope="col">' + T.th[0] + '</th>' +
        (hasQ ? '<th scope="col">' + T.th[1] + '</th>' : '') + (hasM ? '<th scope="col">' + T.th[2] + '</th>' : '') +
        '<th scope="col">' + T.th[3] + '</th></tr></thead><tbody>' +
        rows.map(function (r) {
          return '<tr><th scope="row"><span>' + r.name + '</span></th>' +
            (hasQ ? '<td data-l="' + T.th[1] + '">' + short(r.q) + '</td>' : '') +
            (hasM ? '<td data-l="' + T.th[2] + '">' + short(r.m) + '</td>' : '') +
            '<td class="w' + (r.w ? '' : ' w-empty') + '" data-l="' + T.th[3] + '">' + (r.w || '—') + '</td></tr>';
        }).join('') + '</tbody></table></div>';
    }).join('');
  }

  /* калькулятор */
  var form = document.getElementById('calcForm');
  if (!form) return;
  var chips = document.getElementById('calcChips');
  var outName = document.getElementById('calcName');
  var outPrice = document.getElementById('calcPrice');
  var outNote = document.getElementById('calcNote');
  var hint = document.getElementById('calcHint');
  var current = 'repass';

  function kind() { return form.querySelector('input[name=kind]:checked').value; }
  function draw() {
    var k = kind();
    var list = P.filter(function (p) { return p[k] != null; });
    if (!list.some(function (p) { return p.id === current; })) current = list[0].id;
    chips.innerHTML = list.map(function (p) {
      return '<label><input type="radio" name="svc" value="' + p.id + '"' + (p.id === current ? ' checked' : '') +
        '><span>' + p.name + '</span></label>';
    }).join('');
    var item = P.find(function (p) { return p.id === current; });
    outName.textContent = item.name + T.kindLabel[k];
    outPrice.textContent = fmt(item[k]);
    outNote.textContent = (item[k] === 0 ? T.noteFree : item.g0 === 'Батарейки' ? T.noteBatt : T.noteDiag) + (item.w ? T.noteW(item.w) : '');
    hint.textContent = '';
  }
  form.addEventListener('change', function (e) {
    if (e.target.name === 'svc') current = e.target.value;
    draw();
  });
  document.getElementById('calcSend').addEventListener('click', function () {
    var k = kind(), item = P.find(function (p) { return p.id === current; });
    var msg = T.calcMsg(item.name, T.kindMsg[k]);
    window.CHS.openTelegram(msg, 'calculator', item.id);
  });
  draw();

  /* ---------- предупреждение о cookie ---------- */
  (function () {
    var KEY = 'chs_cookie_ok';
    try { if (localStorage.getItem(KEY)) return; } catch (e) { return; }
    function show() {
      var box = document.createElement('div');
      box.className = 'cookie';
      box.setAttribute('role', 'region');
      box.setAttribute('aria-label', 'Cookie');
      box.innerHTML = '<p></p><button type="button" class="btn btn-small"></button>';
      box.querySelector('p').textContent = T.cookie;
      var b = box.querySelector('button');
      b.textContent = T.cookieOk;
      b.addEventListener('click', function () {
        try { localStorage.setItem(KEY, '1'); } catch (e) {}
        box.classList.remove('is-on');
        setTimeout(function () { box.remove(); }, 400);
      });
      document.body.appendChild(box);
      requestAnimationFrame(function () { box.classList.add('is-on'); });
    }
    /* показываем после загрузки и небольшой паузы, чтобы не закрывать первый экран */
    (function wait() {
      if (document.body.classList.contains('is-loading')) return setTimeout(wait, 300);
      setTimeout(show, 2500);
    })();
  })();
})();

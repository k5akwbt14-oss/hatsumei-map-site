/* Patent Compass — 外部ライブラリなし。CSPが script-src 'self' なので
   インラインではなくこのファイルに置く（site/theme.py の生成物） */
(function () {
  'use strict';

  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* --- スクロールバーぶんを引いた実幅を CSS に渡す ------------------ */
  function setVW() {
    document.documentElement.style.setProperty(
      '--vw', document.documentElement.clientWidth + 'px'
    );
  }
  setVW();
  window.addEventListener('resize', setVW);

  /* --- メガメニュー ------------------------------------------------- */
  var navLinks = Array.prototype.slice.call(
    document.querySelectorAll('.hd__nav > a[data-mega]')
  );
  var panels = {};
  navLinks.forEach(function (a) {
    var p = document.getElementById('mega-' + a.getAttribute('data-mega'));
    if (p) panels[a.getAttribute('data-mega')] = p;
  });
  var openKey = null, closeTimer = null;

  function openMega(key) {
    if (closeTimer) { clearTimeout(closeTimer); closeTimer = null; }
    if (openKey === key) return;
    closeMega(true);
    var p = panels[key];
    if (!p) return;
    p.hidden = false;
    requestAnimationFrame(function () { p.classList.add('is-open'); });
    navLinks.forEach(function (a) {
      if (a.getAttribute('data-mega') === key) {
        a.classList.add('is-open');
        a.setAttribute('aria-expanded', 'true');
      }
    });
    openKey = key;
  }
  function closeMega(now) {
    if (!openKey) return;
    var p = panels[openKey];
    var a = document.querySelector('.hd__nav > a[data-mega="' + openKey + '"]');
    if (a) { a.classList.remove('is-open'); a.setAttribute('aria-expanded', 'false'); }
    if (p) {
      p.classList.remove('is-open');
      if (now || reduce) { p.hidden = true; }
      else {
        (function (panel) {
          setTimeout(function () {
            if (!panel.classList.contains('is-open')) panel.hidden = true;
          }, 200);
        })(p);
      }
    }
    openKey = null;
  }
  function scheduleClose() {
    if (closeTimer) clearTimeout(closeTimer);
    closeTimer = setTimeout(function () { closeMega(false); }, 180);
  }

  navLinks.forEach(function (a) {
    var key = a.getAttribute('data-mega');
    a.setAttribute('aria-expanded', 'false');
    a.setAttribute('aria-controls', 'mega-' + key);
    a.addEventListener('mouseenter', function () { openMega(key); });
    a.addEventListener('focus', function () { openMega(key); });
    a.addEventListener('mouseleave', scheduleClose);
  });
  Object.keys(panels).forEach(function (key) {
    panels[key].addEventListener('mouseenter', function () { openMega(key); });
    panels[key].addEventListener('mouseleave', scheduleClose);
    panels[key].addEventListener('focusin', function () { openMega(key); });
  });
  document.addEventListener('focusin', function (e) {
    if (!openKey) return;
    var p = panels[openKey];
    var a = document.querySelector('.hd__nav > a[data-mega="' + openKey + '"]');
    if (p && !p.contains(e.target) && e.target !== a) closeMega(false);
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' || e.key === 'Esc') { closeMega(true); closeNav(); }
  });

  /* --- スマホの全画面メニュー --------------------------------------- */
  var burger = document.querySelector('.hd__burger');
  var mnav = document.querySelector('.mnav');
  function closeNav() {
    if (!burger || !mnav) return;
    burger.setAttribute('aria-expanded', 'false');
    mnav.hidden = true;
    document.body.style.overflow = '';
  }
  if (burger && mnav) {
    burger.setAttribute('aria-expanded', 'false');
    mnav.hidden = true;
    burger.addEventListener('click', function () {
      var open = burger.getAttribute('aria-expanded') === 'true';
      burger.setAttribute('aria-expanded', open ? 'false' : 'true');
      mnav.hidden = open;
      document.body.style.overflow = open ? '' : 'hidden';
    });
    Array.prototype.forEach.call(mnav.querySelectorAll('.mnav__more'), function (b) {
      var sub = document.getElementById(b.getAttribute('aria-controls'));
      if (!sub) return;
      b.setAttribute('aria-expanded', 'false');
      sub.hidden = true;
      b.addEventListener('click', function () {
        var open = b.getAttribute('aria-expanded') === 'true';
        b.setAttribute('aria-expanded', open ? 'false' : 'true');
        sub.hidden = open;
      });
    });
  }

  /* --- 一覧の絞り込み（分野）----------------------------------------
     ボタンは全分野ぶん常に出し、押された1つだけ `aria-pressed="true"`。
     JSが無い環境では行ごと出ない（CSS）ので、カードは全部見える。 */
  var filters = document.querySelector('[data-filter]');
  if (filters) {
    var cards = Array.prototype.slice.call(
      document.querySelectorAll('[data-field]'));
    var buttons = Array.prototype.slice.call(filters.querySelectorAll('button'));
    var apply = function (key) {
      cards.forEach(function (c) {
        c.hidden = !!key && c.getAttribute('data-field') !== key;
      });
      buttons.forEach(function (b) {
        b.setAttribute('aria-pressed',
                       b.getAttribute('data-key') === key ? 'true' : 'false');
      });
    };
    buttons.forEach(function (b) {
      b.addEventListener('click', function () {
        apply(b.getAttribute('data-key'));
      });
    });
    apply('');
  }

  /* --- 図の拡大 -------------------------------------------------------
     ベクタ（SVG）があればそちらを開く。**JSが無ければ何も起きない**
     ——図の下に「図の原寸(SVG)」のリンクが退路として残っている。 */
  /* ★`.fig > img` ではなく `.fig img`。図は `<picture>`（WebP＋PNGの退路）で
     包んであるので、直接の子ではなくなった（2026-09-21）。 */
  var zoomables = Array.prototype.slice.call(
    document.querySelectorAll('.fig img[data-zoom], .figpage img[data-zoom]'));
  if (zoomables.length && window.HTMLDialogElement) {
    var dlg = null, big = null, cap = null;
    var build = function () {
      dlg = document.createElement('dialog');
      dlg.className = 'figzoom';
      var bar = document.createElement('div');
      bar.className = 'zbar';
      cap = document.createElement('span');
      var close = document.createElement('button');
      close.type = 'button';
      close.textContent = '閉じる';
      close.addEventListener('click', function () { dlg.close(); });
      bar.appendChild(cap);
      bar.appendChild(close);
      big = document.createElement('img');
      big.alt = '';
      dlg.appendChild(bar);
      dlg.appendChild(big);
      dlg.addEventListener('click', function (e) {
        if (e.target === dlg) { dlg.close(); }
      });
      document.body.appendChild(dlg);
    };
    var openZoom = function (img) {
      if (!dlg) { build(); }
      big.src = img.getAttribute('data-zoom') || img.currentSrc || img.src;
      var fc = img.closest('figure');
      var t = fc && fc.querySelector('.figtitle');
      cap.textContent = t ? t.textContent : (img.getAttribute('alt') || '');
      dlg.showModal();
    };
    zoomables.forEach(function (img) {
      img.classList.add('is-zoomable');
      img.addEventListener('click', function () { openZoom(img); });
      /* 拡大できることを**文字で**出す。マウスは `cursor:zoom-in` で分かるが、
         指とキーボードには手がかりが無い。ボタンなので Tab でも押せる */
      /* ★足す先は `figcaption` ではなく操作の行（`.figtools`）。説明文の
         続きに置くと、説明の最終行の右に紛れるか、単独で1行落ちる */
      var fc = img.closest('figure');
      if (!fc) { return; }
      var bar = fc.querySelector('.figtools');
      if (!bar) {
        bar = document.createElement('p');
        bar.className = 'figtools';
        fc.appendChild(bar);
      }
      var b = document.createElement('button');
      b.type = 'button';
      b.className = 'zoombtn';
      b.textContent = '図を大きく見る';
      b.addEventListener('click', function () { openZoom(img); });
      bar.appendChild(b);
    });
  }

  /* --- 目次と広い図の重なり --------------------------------------------
     目次は左の柱（180px）に貼り付いて追従するが、図は `wide`（1120px の板）や
     `full` でその柱まで使う幅で出る。図の高さまでスクロールすると、追従している
     目次が図の上に乗る（2026-09-21 の指摘）。
     **矩形が重なっている間だけ目次を消す**（CSS の `.toc.is-off`。場所は空けた
     ままなので目次の矩形は動かない＝点滅しない）。
     ・対象は「本文の柱からはみ出して目次の柱に掛かる部品」を**実測の矩形で**選ぶ。
       いま該当するのは wide/full の図だけだが、将来ほかの部品が広がっても同じ
       扱いになる（narrow の図・表・注記の箱は柱に掛からないので対象外）
     ・1279px以下では目次は追従しない（CSSで static）。`position` を見て降りる
     ・JSが無い環境ではそもそも追従しない（`NOSCRIPT_CSS`）ので重ならない */
  Array.prototype.forEach.call(
    document.querySelectorAll('.art__body > .toc'), function (toc) {
      var art = toc.parentNode.querySelector('article');
      if (!art) { return; }
      var wide = [], sticky = false, pending = false;

      function measure() {
        sticky = window.getComputedStyle(toc).position === 'sticky';
        wide = [];
        if (!sticky) { toc.classList.remove('is-off'); return; }
        var right = toc.getBoundingClientRect().right;
        Array.prototype.forEach.call(art.children, function (el) {
          var r = el.getBoundingClientRect();
          if (r.width > 0 && r.left < right - 1) { wide.push(el); }
        });
      }

      function update() {
        pending = false;
        if (!sticky) { return; }
        var t = toc.getBoundingClientRect(), hit = false;
        for (var i = 0; i < wide.length; i++) {
          var r = wide[i].getBoundingClientRect();
          if (r.left < t.right && r.bottom > t.top - 8 && r.top < t.bottom + 8) {
            hit = true;
            break;
          }
        }
        toc.classList.toggle('is-off', hit);
      }

      function tick() {
        if (pending) { return; }
        pending = true;
        window.requestAnimationFrame(update);
      }

      measure();
      update();
      window.addEventListener('scroll', tick, { passive: true });
      window.addEventListener('resize', function () { measure(); tick(); });
      /* 図の高さは画像が載ってから決まる（`<picture>`）ので、測り直す */
      window.addEventListener('load', function () { measure(); tick(); });
    });

  /* --- スクロール出現 ----------------------------------------------- */
  var items = Array.prototype.slice.call(document.querySelectorAll('.rv'));
  if (!items.length) return;
  if (reduce || !('IntersectionObserver' in window)) {
    items.forEach(function (el) { el.classList.add('is-in'); });
    return;
  }
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); }
    });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
  items.forEach(function (el) { io.observe(el); });
})();

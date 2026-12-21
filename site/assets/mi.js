/* MI Research 共通スクリプト（mi.css と組で使う。全ページ共通）
   1) 見出し・ボタン・短いラベルだけを文節に近い単位で折り返す（本文の段落は対象外）。
      「ひらがな（または句読点）の直後に漢字・カタカナ・英数字が来る位置」に <wbr> を入れ、
      .ph（word-break:keep-all）を付ける。
   2) スマホ幅のメニュー開閉。
   JS が無くても内容は読める（メニューは開いた状態で並ぶ）。 */
(function () {
  var HIRA = /[ぁ-ゟ]/;
  var AFTER = /[、。，．・」』）！？!?)]/;
  var START = /[一-鿿々ァ-ヺｦ-ﾝA-Za-z0-9０-９「『（(]/;
  var KAN = /[一-鿿]/;
  var SKIP = { SCRIPT: 1, STYLE: 1, TEXTAREA: 1, INPUT: 1, SELECT: 1, OPTION: 1, CODE: 1, PRE: 1, svg: 1, SVG: 1 };
  var KEEP = ['組み立', '立ち上', '聞き出', '読み込', '取り組', '絞り込', '落とし込', '作り上', '押し付', '裏付', '見極', '書き出', '洗い出', '打ち合', '問い合', '申し込', '見通', '貼り合', '焼き付', '切り替', '売り先', '見逃', '手がかり'];
  function inside(t, i) {
    for (var k = 0; k < KEEP.length; k++) {
      var w = KEEP[k], from = Math.max(0, i - w.length + 1), j = t.indexOf(w, from);
      if (j > -1 && j < i && j + w.length > i) return true;
    }
    return false;
  }
  function split(t) {
    var out = [], s = 0;
    for (var i = 1; i < t.length; i++) {
      var p = t.charAt(i - 1), c = t.charAt(i), nx = t.charAt(i + 1);
      if (inside(t, i)) continue;
      if ((p === 'ご' || p === 'お') && KAN.test(c)) continue;
      if ((c === 'ご' || c === 'お') && KAN.test(nx) && HIRA.test(p)) { out.push(t.slice(s, i)); s = i; continue; }
      if ((HIRA.test(p) || AFTER.test(p)) && (START.test(c) || AFTER.test(p) && !AFTER.test(c) && c !== ' ')) {
        out.push(t.slice(s, i)); s = i;
      }
    }
    out.push(t.slice(s));
    return out;
  }
  function walk(el) {
    for (var n = el.firstChild; n; n = n.nextSibling) {
      if (n.nodeType === 1) { if (!SKIP[n.nodeName] && !(n.classList && n.classList.contains('nw'))) walk(n); }
      else if (n.nodeType === 3 && /[぀-ヿ一-鿿]/.test(n.nodeValue)) {
        var parts = split(n.nodeValue);
        if (parts.length < 2) continue;
        var f = document.createDocumentFragment();
        for (var k = 0; k < parts.length; k++) {
          if (k) f.appendChild(document.createElement('wbr'));
          f.appendChild(document.createTextNode(parts[k]));
        }
        var last = f.lastChild;
        el.replaceChild(f, n);
        n = last;
      }
    }
  }
  /* 文節で折る対象（見出し・ボタン・短いラベル・引用） */
  var TARGET = 'h1,h2,h3,.eyebrow,.tag,.btn,.checks li,.fact .k,.fact .n,.trio .t,.worries li,.solve .big,.solve .big2,.step .res,.out .ttl,.out .ol,.cands b,.cands .chk,.docs dt,.bars .lb,.fun .lab,.fun .dn,.pg-list .c,.quote .qt,.flow b,summary,.cta-band .t,.doc figcaption .ttl,.case-note b,.form label,.form legend,.gnav a,.pull,.motto .qt,.tl b,.vals dt,.kw li,.tags li,.qa dt,.prof-h,.newcomer .nk,.gf-t';
  function run() {
    var els = document.querySelectorAll(TARGET);
    for (var i = 0; i < els.length; i++) { walk(els[i]); els[i].classList.add('ph'); }
    /* 冒頭のリード文は、行が長いPC幅だけ文節で折る */
    var leads = document.querySelectorAll('.hero .lead');
    for (var j = 0; j < leads.length; j++) { walk(leads[j]); leads[j].classList.add('ph-pc'); }
    menu();
  }
  function menu() {
    var b = document.querySelector('.menu-btn'), h = document.querySelector('.site-header');
    if (!b || !h) return;
    function set(open) { h.classList.toggle('open', open); b.setAttribute('aria-expanded', open ? 'true' : 'false'); }
    b.addEventListener('click', function () { set(!h.classList.contains('open')); });
    var links = document.querySelectorAll('#gnav a');
    for (var i = 0; i < links.length; i++) links[i].addEventListener('click', function () { set(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && h.classList.contains('open')) { set(false); b.focus(); } });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', run); else run();
})();

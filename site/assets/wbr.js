/* 日本語の本文を文節に近い単位で折り返すための小さなスクリプト。
   「ひらがな（または句読点）の直後に漢字・カタカナ・英数字が来る位置」に <wbr> を入れ、
   html に .wbr を付けて word-break:keep-all を有効にする。
   word-break:auto-phrase に対応しないブラウザ（Safari・Firefox など）でも語の途中で折れにくくなる。 */
(function () {
  var HIRA = /[ぁ-ゟ]/;
  var AFTER = /[、。，．・」』）！？!?)]/;
  var START = /[一-鿿々ァ-ヺｦ-ﾝA-Za-z0-9０-９「『（(]/;
  var SKIP = { SCRIPT: 1, STYLE: 1, TEXTAREA: 1, INPUT: 1, SELECT: 1, OPTION: 1, CODE: 1, PRE: 1, svg: 1, SVG: 1 };
  /* 送りがなをはさむ複合語は途中で切らない */
  var KEEP = ['組み立', '立ち上', '聞き出', '読み込', '取り組', '絞り込', '落とし込', '作り上', '押し付', '裏付', '見極', '書き出', '洗い出', '打ち合', '問い合', '申し込', '見通'];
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
      var KAN = /[\u4E00-\u9FFF]/;
      if (inside(t, i)) continue;
      if ((p === 'ご' || p === 'お') && KAN.test(c)) continue;            /* ご提案・お手伝い は切らない */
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
  function run() { walk(document.body); document.documentElement.classList.add('wbr'); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', run); else run();
})();

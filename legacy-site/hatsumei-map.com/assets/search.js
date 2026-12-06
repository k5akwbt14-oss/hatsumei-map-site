/* Patent Compass — 記事内検索。配信はこのファイルと assets/search-index.json だけで、
   検索はぜんぶブラウザの中で完結する（サーバも外部CDNも呼ばない。
   CSP: script-src 'self' / connect-src 'self' のまま動く）。

   組み込み方は patentpipe/site/search.py の docstring。
   JSが切られた環境では何も出ない（検索は加点機能。閲覧は妨げない）。 */
(function () {
  "use strict";
  var INDEX_V = "e8c921d4";   // 索引の版。ビルドが埋める
  var LIMIT = 10;                // 出す件数
  var MIN_QUERY = 2;             // 1字（「特」など）はほぼ全文書に当たるので引かない

  /* 正規化: NFKC（全角英数→半角・㈱→(株) など）＋小文字化。
     索引側とクエリ側の両方に同じ処理を掛けるので、ここを変えるときは
     「両側が同時に変わる」ことだけ守れば索引の再生成は要らない。 */
  function norm(s) {
    return s.normalize("NFKC").toLowerCase();
  }

  var docs = null;      // 索引の文書列（setIndex 後に有効）
  var prepped = null;   // 正規化済みの各欄

  function setIndex(data) {
    docs = (data && data.docs) || [];
    prepped = docs.map(function (d) {
      return { title: norm(d.title || ""), kicker: norm(d.kicker || ""),
               lead: norm(d.lead || ""), text: norm(d.text || "") };
    });
  }

  /* 空白区切りをAND条件にする。「日東 偏光」は両方が同じ文書に
     現れるものだけ。日本語は語境界が無いので、1語のクエリは
     そのまま部分文字列として引く（分かち書き不要）。 */
  function terms(query) {
    return norm(query).split(/\s+/).filter(function (t) { return t.length > 0; });
  }

  function search(query, limit) {
    if (!docs) return null;
    var ts = terms(query);
    if (!ts.length || ts.join("").length < MIN_QUERY) return [];
    var hits = [];
    for (var i = 0; i < docs.length; i++) {
      var p = prepped[i];
      var score = 0, ok = true, firstPos = -1, firstTerm = "";
      for (var j = 0; j < ts.length; j++) {
        var t = ts[j];
        var inTitle = p.title.indexOf(t) >= 0;
        var inKicker = p.kicker.indexOf(t) >= 0;
        var inLead = p.lead.indexOf(t) >= 0;
        var pos = p.text.indexOf(t);
        if (!inTitle && !inKicker && !inLead && pos < 0) { ok = false; break; }
        /* 題に出る語は本文に埋まっている語より強い。数字は実測で調整した
           （「特許」のようにほぼ全文書へ出る語で、題に持つ文書が
           本文の回数だけで負けない比率にしてある）。 */
        if (inTitle) score += 50;
        if (inKicker) score += 20;
        if (inLead) score += 12;
        if (pos >= 0) {
          // 本文の出現回数。10回で頭打ち（長い文書が回数だけで勝たないように）
          var n = 0, k = pos;
          while (k >= 0 && n < 10) { n++; k = p.text.indexOf(t, k + t.length); }
          score += n;
          if (firstPos < 0) { firstPos = pos; firstTerm = t; }
        }
      }
      if (ok) hits.push({ i: i, score: score, pos: firstPos, term: firstTerm });
    }
    hits.sort(function (a, b) {
      if (b.score !== a.score) return b.score - a.score;
      // 同点は新しい方を上に
      return (docs[b.i].date || "").localeCompare(docs[a.i].date || "");
    });
    return hits.slice(0, limit || LIMIT).map(function (h) {
      var d = docs[h.i];
      var snip = null;
      if (h.pos >= 0) {
        /* スニペットは正規化済みテキストから切る（一致位置と同じ座標系。
           NFKCで長さが変わる文字は稀で、表示上の差は全角英数が半角になる程度）。 */
        var t = prepped[h.i].text;
        var s0 = Math.max(0, h.pos - 28);
        var s1 = Math.min(t.length, h.pos + h.term.length + 44);
        snip = { before: (s0 > 0 ? "…" : "") + t.slice(s0, h.pos),
                 match: t.slice(h.pos, h.pos + h.term.length),
                 after: t.slice(h.pos + h.term.length, s1) + (s1 < t.length ? "…" : "") };
      }
      return { url: d.url, title: d.title, cat: d.cat, date: d.date,
               score: h.score, snippet: snip };
    });
  }

  var loading = null;
  function load(root) {
    if (docs) { return Promise.resolve(); }
    if (!loading) {
      loading = fetch(root + "assets/search-index.json?v=" + INDEX_V)
        .then(function (r) {
          if (!r.ok) { throw new Error("search index " + r.status); }
          return r.json();
        })
        .then(setIndex);
    }
    return loading;
  }

  /* ビルド時の実測テスト（Node）からも同じ実装を呼べるように公開する。
     検索の質の検証は**この実装そのもの**に対して行う（写しを作らない）。 */
  var api = { norm: norm, setIndex: setIndex, search: search };
  if (typeof window !== "undefined") { window.PatentCompassSearch = api; }
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
  if (typeof document === "undefined") { return; }

  // 自分の <script src> からサイトルートを割り出す（ページの深さに依存しない）
  var script = document.currentScript;
  var root = (script && script.src)
    ? script.src.replace(/assets\/search\.js.*$/, "") : "";

  function bind(box) {
    var input = document.createElement("input");
    input.type = "search";
    input.placeholder = "会社名・技術の言葉で探す";
    input.setAttribute("aria-label", "サイト内を検索");
    var out = document.createElement("ol");
    out.className = "search-results";
    box.appendChild(input);
    box.appendChild(out);

    /* 結果はぜんぶ textContent / createElement で組む（innerHTML を使わない。
       クエリは読者の入力なので、文字列連結でDOMに入れない）。 */
    var render = function (rows, q) {
      while (out.firstChild) { out.removeChild(out.firstChild); }
      if (!rows) { return; }
      if (!rows.length) {
        if (q) {
          var li0 = document.createElement("li");
          li0.className = "none";
          li0.textContent = "「" + q + "」に当たるページはありません";
          out.appendChild(li0);
        }
        return;
      }
      rows.forEach(function (r) {
        var li = document.createElement("li");
        var a = document.createElement("a");
        a.href = root + r.url;
        var t = document.createElement("span");
        t.className = "t";
        t.textContent = r.title;
        a.appendChild(t);
        if (r.snippet) {
          var s = document.createElement("span");
          s.className = "s";
          s.appendChild(document.createTextNode(r.snippet.before));
          var m = document.createElement("mark");
          m.textContent = r.snippet.match;
          s.appendChild(m);
          s.appendChild(document.createTextNode(r.snippet.after));
          a.appendChild(s);
        }
        li.appendChild(a);
        out.appendChild(li);
      });
    };

    var timer = null;
    var run = function () {
      var q = input.value.trim();
      if (q.length < MIN_QUERY) { render([], ""); return; }
      load(root)
        .then(function () { render(search(q), q); })
        .catch(function () { render([], ""); });
    };
    // 索引はフォーカスした時点で先読みする（開くまで1バイトも配らない）
    input.addEventListener("focus", function () { load(root).catch(function () {}); });
    input.addEventListener("input", function () {
      if (timer) { clearTimeout(timer); }
      timer = setTimeout(run, 120);
    });
    input.addEventListener("keydown", function (e) {
      // CSP が form-action 'none' なので submit はそもそも組んでいない
      if (e.key === "Enter") { e.preventDefault(); run(); }
    });
  }

  var box = document.querySelector("[data-site-search]");
  if (box) { bind(box); }

  /* ---- 検索の開け閉め（ヘッダーの虫めがね → 器）----------------------
     器（.searchbox）は `hidden` で置かれていて、ここで初めて開く。
     つまり**JSが動かない環境では検索窓が現れない**——虫めがねは素の
     <a href="…articles/"> なので、押すと全記事の一覧へ行く。
     「押せるのに何も起きない」を作らないための組み方（版面側は
     build.py の _searchbox_html / _tabbar_html にコメントがある）。 */
  var panel = document.getElementById("site-search");
  var openers = document.querySelectorAll("[data-search-open]");
  if (panel && box && openers.length) {
    var lastFocus = null;
    var isOpen = function () { return !panel.hasAttribute("hidden"); };
    var setExpanded = function (v) {
      Array.prototype.forEach.call(openers, function (o) {
        o.setAttribute("aria-expanded", v ? "true" : "false");
      });
    };
    var open = function () {
      lastFocus = document.activeElement;
      panel.removeAttribute("hidden");
      setExpanded(true);
      var input = box.querySelector("input");
      if (input) { input.focus(); input.select(); }
    };
    var close = function () {
      if (!isOpen()) { return; }
      panel.setAttribute("hidden", "");
      setExpanded(false);
      // 開く前にいた場所へフォーカスを戻す（キーボードで辿れなくなるのを防ぐ）
      if (lastFocus && lastFocus.focus) { lastFocus.focus(); }
    };
    Array.prototype.forEach.call(openers, function (o) {
      o.addEventListener("click", function (e) {
        e.preventDefault();          // 素のリンク（/articles/）は JS 無しの受け皿
        if (isOpen()) { close(); } else { open(); }
      });
    });
    Array.prototype.forEach.call(
      document.querySelectorAll("[data-search-close]"), function (c) {
        c.addEventListener("click", close);
      });
    // 器の外（覆い）を押したら閉じる。中（.searchpanel）は素通し
    panel.addEventListener("click", function (e) {
      if (e.target === panel) { close(); }
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && isOpen()) { close(); }
    });
  }
})();

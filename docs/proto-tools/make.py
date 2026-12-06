import os
SITE=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','site')
css=open(os.path.join(os.path.dirname(__file__),'..','..','site','proto','proto.css')).read()
# proto.css は site/proto/proto.css を直接編集する
P={
'a':dict(name='案A 白×淡い青緑、主色は青緑',ref='SmartHR（smarthr.jp）・ミラサポplus（mirasapo-plus.go.jp）',
  v={'bg':'#ffffff','bg2':'#f2f7f6','line':'#d9e6e4','ink':'#23221f','sub':'#4f4f4f','pri':'#0f7f85','pri-ink':'#0b6b70','tint':'#e4f2f1','hl':'#cfe9e6','hl-ink':'#0b6b70','badge':'#e4f2f1','badge-ink':'#0b6b70','logo2':'#0f7f85'}),
'b':dict(name='案B 白×淡いグレー、主色は明るい青、黄色を強調に少しだけ',ref='カオナビ（kaonavi.jp）',
  v={'bg':'#ffffff','bg2':'#f5f7fb','line':'#dfe5ef','ink':'#202226','sub':'#4a4a4a','pri':'#2563c9','pri-ink':'#2158b8','tint':'#eaf1fd','hl':'#ffe066','hl-ink':'#202226','badge':'#ffe066','badge-ink':'#202226','logo2':'#2563c9'}),
'c':dict(name='案C 白×生成り、主色は深い緑',ref='FOC 財務コンサルティング（noc-net.co.jp、生成りの地色）・アスタミューゼ（astamuse.co.jp、白基調で色を絞る）',
  v={'bg':'#ffffff','bg2':'#f8f5ee','line':'#e6dfcf','ink':'#2b2b2b','sub':'#555555','pri':'#2e7d5b','pri-ink':'#276b4e','tint':'#e8f2ec','hl':'#e9dfc6','hl-ink':'#2b2b2b','badge':'#e8f2ec','badge-ink':'#276b4e','logo2':'#2e7d5b'}),
}
bars=[('電池の外装材',125),('包装袋・パウチ',124),('シール剤・塗料',81),('医薬品のPTP包装',74),('食品容器の蓋材',66)]
def page(k,p):
    v=p['v']; vars=';'.join(f'--{a}:{b}' for a,b in v.items() if a!='logo2')
    mx=max(b for _,b in bars)
    barhtml=''.join(f'<li><span>{n}</span><span class="bar" style="width:{b/mx*100:.0f}%"></span><span class="num">{b}</span></li>' for n,b in bars)
    other=' '.join(f'<a href="../{o}/">{P[o]["name"].split(" ")[0]}</a>' for o in P if o!=k)
    return f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>配色{p["name"].split(" ")[0]}｜KF Research（確認用）</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../proto.css">
<style>:root{{{vars}}}</style>
<script src="/assets/site.js" defer></script>
</head>
<body>
<header>
  <div class="wrap hd">
    <a class="logo" href="#top" aria-label="KF Research トップへ">
      <svg width="28" height="28" viewBox="0 0 30 30" aria-hidden="true"><rect x="2" y="8" width="14" height="14" rx="2" fill="none" stroke="{v['ink']}" stroke-width="2.5"/><rect x="12" y="4" width="14" height="14" rx="2" fill="none" stroke="{v['logo2']}" stroke-width="2.2" stroke-dasharray="6 2 1.5 2"/></svg>
      <span>KF Research</span>
    </a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="gnav"><span class="bars" aria-hidden="true"></span><span class="mt">メニュー</span></button>
    <nav id="gnav" aria-label="ページ内">
      <a href="#service">できること</a>
      <a href="#service">強み</a>
      <a href="#service">モデルケース</a>
      <a href="#service">運営者について</a>
      <a href="#service">よくある質問</a>
    </nav>
    <a class="btn" href="#contact">無料相談</a>
  </div>
</header>
<main id="top">
<section class="hero">
  <div class="wrap">
    <div class="hero-grid">
      <div>
        <p class="tag">加工メーカー向け｜新製品開発の支援</p>
        <h1>加工メーカーの<em>「次に作るもの」</em>を、特許と開発経験から一緒に見つけます</h1>
        <p class="lead">図面どおりに作る仕事の先へ。御社の加工技術が活きる新しい製品・用途を、他社特許に書かれた課題と製造方法を手がかりに探し、製品化まで伴走します。</p>
        <div class="ctas">
          <a class="btn" href="#contact">無料で相談する</a>
          <a class="btn sub" href="/files/kf-research-sample.pdf" target="_blank" rel="noopener">資料の見本を見る（PDF）</a>
        </div>
        <ul class="checks">
          <li>相談は無料</li>
          <li>技術の詳細はNDA締結後に伺います</li>
          <li>関東圏は訪問、オンラインは全国対応</li>
        </ul>
      </div>
      <figure class="doc">
        <div class="pages">
          <img class="p2" src="../img/sample-p2.jpg" width="1404" height="992" alt="資料の見本 2ページ目：A社の得意技術を「刷る・焼く・塗る・貼る・守る」に整理した表">
          <img class="p3" src="../img/sample-p3.jpg" width="1404" height="992" alt="資料の見本 3ページ目：登録特許2,326件から689件、9案へ絞り込んだ図と、用途別の件数グラフ">
        </div>
        <figcaption><span><span class="badge">モデルケース</span> <b>実際にお渡しする資料の体裁</b><span class="nw">（A4・全4ページ）</span></span><a href="/files/kf-research-sample.pdf" target="_blank" rel="noopener">PDFで全ページを見る</a></figcaption>
      </figure>
    </div>
    <div class="facts">
      <div class="fact"><p class="k">分析に使える日本の特許</p><p class="v">約2,047<small>万件</small></p><p class="n">自作の分析基盤で、全件を対象に調べます</p></div>
      <div class="fact"><p class="k">モデルケースでの絞り込み</p><p class="v">2,326<small>件</small><span class="ar">→</span>689<small>件</small><span class="ar">→</span>9<small>案</small></p><p class="n">関連特許から、A社の設備で作れる製品案まで</p></div>
      <div class="fact"><p class="k">最初のご相談</p><p class="v">無料</p><p class="n">何を作るか決まっていない段階でも構いません</p></div>
    </div>
  </div>
</section>

<section class="sec" id="service">
  <div class="wrap">
    <p class="eyebrow">できること</p>
    <h2><span class="nw">段階ごとに、</span><span class="nw">形に残るものを</span><span class="nw">お渡しします</span></h2>
    <p class="intro">必要な段階だけのご依頼もできます。どこから始めるかは、無料相談で一緒に決めます。</p>
    <ol class="steps">
      <li class="step">
        <p class="no">STEP 1</p>
        <h3>自社技術の棚卸し</h3>
        <p class="d">加工方法、設備、扱える材料、精度など、強みになっている工夫を聞き取り、工程ごとに整理します。</p>
        <div class="out"><p class="ol">お渡しするもの <span class="badge">モデルケースの例</span></p>
          <div class="box"><p class="ttl">技術の棚卸し表</p>
            <table class="mini-t"><tbody>
              <tr><th>刷る</th><td>アルミ箔の表と裏の柄を、高い精度で合わせて印刷</td></tr>
              <tr><th>塗る</th><td>コーティング・ドライラミネートの専用機</td></tr>
              <tr><th>守る</th><td>全数のインライン検査、クリーンルーム</td></tr>
            </tbody></table>
          </div></div>
      </li>
      <li class="step">
        <p class="no">STEP 2</p>
        <h3>特許から用途を探す</h3>
        <p class="d">他社特許を全件から集め、御社の設備で作れるものに絞り込み、どの用途で開発が活発かを件数で示します。</p>
        <div class="out"><p class="ol">お渡しするもの <span class="badge">モデルケースの例</span></p>
          <div class="box"><p class="ttl">用途別の特許件数（689件のうち上位5用途）</p>
            <ul class="bars">{barhtml}</ul>
            <p class="src">日本の登録特許を集計。件数は開発の活発さの目安で、市場の大きさではありません。</p>
          </div></div>
      </li>
      <li class="step">
        <p class="no">STEP 3</p>
        <h3>製品案と、確かめる点の提案</h3>
        <p class="d">他社特許の実施例から製造条件を集め、公知の理論式で効く因子を見極めて、御社のラインで作れる製品案と試作条件にまとめます。</p>
        <div class="out"><p class="ol">お渡しするもの <span class="badge">モデルケースの例</span></p>
          <div class="box"><p class="ttl">製品候補と、確かめるべき点</p>
            <ul class="cands">
              <li><b>遮熱シートの表面材</b>アルミの反射性とラミネート技術を活かす</li>
              <li><b>カーボンコート集電箔</b>金属箔への塗工と高速焼付けを活かす</li>
              <li><b>食品蓋材の機能塗工</b>ヒートシール剤の塗工経験を活かす</li>
            </ul>
          </div></div>
      </li>
      <li class="step">
        <p class="no">STEP 4</p>
        <h3>製品化・量産への伴走</h3>
        <p class="d">試作は御社の設備で行います。評価から量産に向けた文書づくりまで、一緒に進めます。</p>
        <div class="out"><p class="ol">お渡しするもの</p>
          <div class="box"><p class="ttl">量産に向けた文書</p>
            <ul class="docs"><li>試作条件と評価の計画</li><li>作業指示書</li><li>工程FMEA</li></ul>
          </div></div>
      </li>
    </ol>
    <div class="cta-row" id="contact">
      <p>どこから始めるかも、無料相談で一緒に決めます<small>関東圏は訪問、オンラインは全国対応です。</small></p>
      <a class="btn" href="#contact">無料で相談する</a>
    </div>
  </div>
</section>
</main>
<p class="proto-note">配色の比較用ページ（{p["name"]}）。手本: {p["ref"]}。ほかの案: {other}</p>
</body>
</html>
'''
for k,p in P.items():
    os.makedirs(f'{SITE}/proto/{k}',exist_ok=True)
    open(f'{SITE}/proto/{k}/index.html','w').write(page(k,p))
print('done')

import os
SITE=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','site')
# proto.css は site/proto/proto.css を直接編集する
SITE_NAME='MI Research'
PDF='/files/mi-research-sample.pdf'
# 色の役割
#  bg 地 / bg2 ヒーローの地・箱の地 / sec2 「できること」の区画の地 / stage 資料の台（文字は載せない）
#  line 枠線 / ink 本文 / sub 補助の文字 / h2 区画の見出し / pri ボタン（白文字） / pri-ink 主色の文字
#  tint 淡い面（表の見出し・最後の相談の帯） / hl 見出しの強調の下線 / badge バッジ
P={
'a':dict(name='案A 白×淡い青緑、資料の台は青緑',ref='SmartHR（smarthr.jp）・ミラサポplus（mirasapo-plus.go.jp）',
  v={'bg':'#ffffff','bg2':'#f2f7f6','sec2':'#ffffff','stage':'#12abb1','line':'#c9dbd8','ink':'#23221f','sub':'#4f4f4f','h2':'#23221f','pri':'#0f7f85','pri-ink':'#0b6b70','tint':'#e4f2f1','hl':'#cfe9e6','hl-ink':'#23221f','badge':'#e4f2f1','badge-ink':'#0b6b70','logo2':'#0f7f85'}),
'b':dict(name='案B 白×淡いグレー、主色は青、資料の台は黄',ref='カオナビ（kaonavi.jp）',
  v={'bg':'#ffffff','bg2':'#f5f7fb','sec2':'#ffffff','stage':'#ffdb22','line':'#cdd7e5','ink':'#202226','sub':'#4a4a4a','h2':'#202226','pri':'#2563c9','pri-ink':'#2158b8','tint':'#eaf1fd','hl':'#ffe066','hl-ink':'#202226','badge':'#ffe066','badge-ink':'#202226','logo2':'#2563c9'}),
'c':dict(name='案C 白×生成り、主色は深い緑（色を最も絞った案）',ref='アスタミューゼ（astamuse.co.jp、白基調で色を絞る）。生成りの地色は FOC（noc-net.co.jp）から。緑はどの手本にもない色',
  v={'bg':'#ffffff','bg2':'#f8f5ee','sec2':'#ffffff','stage':'#4f9a78','line':'#dcd2bd','ink':'#2b2b2b','sub':'#555555','h2':'#2b2b2b','pri':'#2e7d5b','pri-ink':'#276b4e','tint':'#e8f2ec','hl':'#e9dfc6','hl-ink':'#2b2b2b','badge':'#e8f2ec','badge-ink':'#276b4e','logo2':'#2e7d5b'}),
'd':dict(name='案D 白×空色×生成り、主色は青',ref='FOC 財務コンサルティング（noc-net.co.jp/account/zaimu/）',
  v={'bg':'#ffffff','bg2':'#f2f5f8','sec2':'#f6f1e6','stage':'#489fd5','line':'#d3dce6','ink':'#222222','sub':'#4f4f4f','h2':'#0f4c81','pri':'#1d6fb8','pri-ink':'#1866a8','tint':'#e5f1fa','hl':'#cfe6f7','hl-ink':'#222222','badge':'#e5f1fa','badge-ink':'#1866a8','logo2':'#1d6fb8'}),
}
bars=[('電池外装材',125),('包装袋・パウチ',124),('ヒートシール剤・塗料等',81),('医薬品PTP・ブリスター',74),('食品容器の蓋材',66)]

# ロゴのマーク（review-colors/logo/logo-a-mark.svg・logo-b-mark.svg の中身を一字も変えずに写したもの）
MARK_A_INNER='<path fill="#1a1c21" fill-rule="evenodd" d="M0 28H90V118H0Z M11 39V107H79V39Z"/><path class="accent" fill="#e4351e" d="M51 0H123V72H97V61H112V11H62V21H51Z"/>'
MARK_B_INNER='<polygon fill="#1a1c21" points="0,0 70,52.5 70,88.5 26,55.5 26,92.5 0,112"/><polygon fill="#1a1c21" points="102,0 56,34.5 76,49.5 76,92.5 102,112"/><rect fill="#1a1c21" x="122" y="0" width="26" height="112"/>'
LOGO=('<svg class="mk mk-a" viewBox="0 0 123 118" width="29" height="28" aria-hidden="true" focusable="false">'+MARK_A_INNER+'</svg>'
      '<svg class="mk mk-b" viewBox="0 0 148 112" width="37" height="28" aria-hidden="true" focusable="false">'+MARK_B_INNER+'</svg>')
# 確認用: URL の ?logo=a2（Aのアクセントを主色に）/ ?logo=b（ロゴB）。既定はロゴA（赤）
LOGO_SWITCH_HEAD='<script>(function(){var m=(location.search.match(/[?&]logo=(a2|b)(?:&|$)/)||[])[1]||"a";document.documentElement.setAttribute("data-logo",m);})();</script>'
LOGO_SWITCH_FOOT='<script>(function(){var m=document.documentElement.getAttribute("data-logo");if(m==="a")return;var q="?logo="+m;var l=document.querySelectorAll(".proto-note a.case");for(var i=0;i<l.length;i++)l[i].setAttribute("href",l[i].getAttribute("href")+q);})();</script>'

def page(k,p):
    v=p['v']; vars=';'.join(f'--{a}:{b}' for a,b in v.items() if a!='logo2')
    mx=max(b for _,b in bars)
    barhtml=''.join(f'<li><span>{n}</span><span class="bar" style="width:{b/mx*100:.0f}%"></span><span class="num">{b}</span></li>' for n,b in bars)
    other=' '.join(f'<a class="case" href="../{o}/">{P[o]["name"].split(" ")[0]}</a>' for o in P if o!=k)
    logos='<a href="./">ロゴA（赤）</a> <a href="./?logo=a2">ロゴA（主色）</a> <a href="./?logo=b">ロゴB</a>'
    return f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>配色{p["name"].split(" ")[0]}｜{SITE_NAME}（確認用）</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;700&display=swap" rel="stylesheet">
<link href="https://fonts.googleapis.com/css2?family=Figtree:wght@700&text=MI%20Research&display=swap" rel="stylesheet">
{LOGO_SWITCH_HEAD}
<link rel="stylesheet" href="../proto.css">
<style>:root{{{vars}}}</style>
<script src="/assets/site.js" defer></script>
</head>
<body>
<header>
  <div class="wrap hd">
    <a class="logo" href="#top" aria-label="{SITE_NAME} トップへ">
      {LOGO}<span class="lt">{SITE_NAME}</span>
    </a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="gnav"><span class="bars" aria-hidden="true"></span><span class="mt">メニュー</span></button>
    <nav id="gnav" aria-label="ページ内">
      <a href="#service">できること</a>
      <a href="#service">強み</a>
      <a href="#service">モデルケース</a>
      <a href="#service">運営者について</a>
      <a href="#service">よくある質問</a>
    </nav>
    <a class="btn" href="#contact"><span class="bl">無料で相談する</span><span class="bs">無料相談</span></a>
  </div>
</header>
<main id="top">
<section class="hero">
  <div class="wrap">
    <div class="hero-grid">
      <div class="hero-head">
        <p class="tag">加工メーカー向け｜新製品開発の支援</p>
        <h1>加工メーカーの<em>「次に作るもの」</em>を、特許と開発経験から一緒に見つけます</h1>
      </div>
      <figure class="doc">
        <a class="pages" href="{PDF}" target="_blank" rel="noopener" aria-label="資料の見本（PDF・全4ページ）を開く">
          <img class="p3" src="../img/sample-p3.jpg" width="1404" height="992" alt="" loading="lazy" decoding="async">
          <img class="p1" src="../img/sample-p1.jpg" width="1404" height="992" fetchpriority="high" alt="資料の見本 1ページ目：アルミ箔を加工する中小メーカーの「次に作るもの」を特許から探す、という見本の冒頭と、STEPごとの進め方">
        </a>
        <figcaption><span><span class="badge">モデルケース（想定例）</span> <b>実際にお渡しする資料の体裁</b><span class="nw">（A4・全4ページ）</span></span><span class="fnote">A社は実在の企業ではありません。進め方を示すための想定例で、特許の件数は実際の日本の登録特許を集計したものです。</span></figcaption>
      </figure>
      <div class="hero-body">
        <p class="lead">図面どおりに作る仕事の先へ。御社の加工技術が活きる新しい製品・用途を、他社特許に書かれた課題と製造方法を手がかりに探し、製品化まで伴走します。</p>
        <div class="ctas">
          <a class="btn" href="#contact">無料で相談する</a>
          <a class="btn sub" href="{PDF}" target="_blank" rel="noopener">資料の見本を見る（PDF）</a>
        </div>
        <ul class="checks">
          <li>相談は無料</li>
          <li>技術の詳細は秘密保持契約（NDA）の締結後に伺います</li>
          <li>関東圏は訪問、オンラインは全国対応</li>
        </ul>
      </div>
    </div>
    <div class="facts">
      <div class="fact"><p class="k">分析に使える日本の特許</p><p class="v">約2,047<small>万件</small></p><p class="n">自作の分析基盤で、全件を対象に調べます</p></div>
      <div class="fact"><p class="k">モデルケース（想定例）での絞り込み</p><p class="v">2,326<small>件</small><span class="ar">→</span>689<small>件</small><span class="ar">→</span>9<small>案</small></p><p class="n">アルミ箔×グラビアの登録特許2,326件から、A社の設備だけで作れる689件、製品案9案へ</p></div>
      <div class="fact"><p class="k">運営者の開発経験</p>
        <ul class="trio">
          <li><span class="v">3<small>件</small></span><span class="t">特許の出願</span></li>
          <li><span class="v">4<small>つ</small></span><span class="t">開発に関わった製品</span></li>
          <li><span class="v">2<small>件</small></span><span class="t"><span class="nw">プロジェクト</span><span class="nw">リーダーとして</span><span class="nw">進めた開発</span></span></li>
        </ul></div>
    </div>
  </div>
</section>

<section class="sec" id="service">
  <div class="wrap">
    <p class="eyebrow">できること</p>
    <h2><span class="nw">段階ごとに、</span><span class="nw">形に残るものを</span><span class="nw">お渡しします</span></h2>
    <p class="intro">必要な段階だけのご依頼もできます。</p>
    <ol class="steps">
      <li class="step">
        <p class="no">STEP 1</p>
        <h3>自社技術の棚卸し</h3>
        <p class="d">加工方法、設備、扱える材料、精度など、強みになっている工夫を聞き取り、工程ごとに整理します。</p>
        <div class="out"><p class="ol">お渡しするもの <span class="badge">想定例（A社）</span></p>
          <div class="box"><p class="ttl">技術の棚卸し表</p>
            <table class="mini-t"><tbody>
              <tr><th>刷る</th><td>アルミ箔の表と裏の柄を、高い精度で合わせて印刷</td></tr>
              <tr><th>塗る</th><td>印刷・塗工・貼り合わせを1台で行える兼用機</td></tr>
              <tr><th>守る</th><td>全数のインライン検査、クリーンルーム</td></tr>
            </tbody></table>
          </div></div>
      </li>
      <li class="step">
        <p class="no">STEP 2</p>
        <h3>特許から用途を探す</h3>
        <p class="d">他社特許を全件から集め、御社の設備で作れるものに絞り込み、どの用途で開発が活発かを件数で示します。</p>
        <div class="out"><p class="ol">お渡しするもの <span class="badge">想定例（A社）</span></p>
          <div class="box"><p class="ttl">用途別の特許件数（A社の設備で作れる689件のうち、上位5用途）</p>
            <ul class="bars">{barhtml}</ul>
            <p class="src">日本の登録特許を集計。件数は開発の活発さの目安で、市場の大きさではありません。</p>
          </div></div>
      </li>
      <li class="step">
        <p class="no">STEP 3</p>
        <h3>製品案と、確かめる点の提案</h3>
        <p class="d">他社特許の実施例から製造条件を集め、公知の理論式で効く因子を見極めて、御社のラインで作れる製品案と試作条件にまとめます。</p>
        <div class="out"><p class="ol">お渡しするもの <span class="badge">想定例（A社）</span></p>
          <div class="box"><p class="ttl">製品候補（9案のうち3つ）</p>
            <ul class="cands">
              <li><b>遮熱シートの表面材</b>アルミの反射性とラミネート技術を活かす<span class="chk">確かめる点：求められる耐候性、施工現場での扱いやすさ、既存品の単価</span></li>
              <li><b>カーボンコート集電箔</b>金属箔への塗工と高温焼付を活かす<span class="chk">確かめる点：塗工の厚みの精度、異物の管理水準、電池メーカーの調達条件</span></li>
              <li><b>食品蓋材の機能塗工</b>ヒートシール剤の塗工経験を活かす<span class="chk">確かめる点：衛生区分（既存ラインと併用できるか）、売り先の調達状況と単価</span></li>
            </ul>
          </div></div>
      </li>
      <li class="step">
        <p class="no">STEP 4</p>
        <h3>製品化・量産への伴走</h3>
        <p class="d">試作は御社の設備で行います。評価から量産に向けた文書づくりまで、一緒に進めます。</p>
        <div class="out"><p class="ol">お渡しするもの</p>
          <div class="box"><p class="ttl">量産に向けた文書</p>
            <ul class="docs"><li>作業指示書</li><li>工程FMEA</li><li>コントロールプラン</li></ul>
          </div></div>
      </li>
    </ol>
    <div class="cta-row" id="contact">
      <p>どこから始めるかも、無料相談で一緒に決めます<small>関東圏は訪問、その他の地域への訪問はご相談、オンラインは全国対応です。</small></p>
      <a class="btn" href="#contact">無料で相談する</a>
    </div>
  </div>
</section>
</main>
<p class="proto-note">配色の比較用ページ（{p["name"]}）。手本: {p["ref"]}。ほかの案: {other}。ロゴの切り替え: {logos}</p>
{LOGO_SWITCH_FOOT}
</body>
</html>
'''
for k,p in P.items():
    os.makedirs(f'{SITE}/proto/{k}',exist_ok=True)
    open(f'{SITE}/proto/{k}/index.html','w',encoding='utf-8',newline='\n').write(page(k,p))
print('done')

cats=[("電池外装材",125),("包装袋・パウチ",124),("ヒートシール剤・塗料等",81),("医薬品PTP・ブリスター",74),("食品容器の蓋材",66),("電池の集電体・電極",49),("樹脂・フィルム・積層体",37),("印刷インキ・印刷物",26),("電池（全般・その他）",16),("キャパシタの電極箔",14),("ラミネートチューブ",14),("印刷配線板（周辺）",12),("装飾・ラベル・転写箔",11),("アルミ箔の製造・表面処理",7),("建材・断熱材",6)]
battery={"電池外装材","電池の集電体・電極","電池（全般・その他）","キャパシタの電極箔"}
W=520; L=190; rowh=22; mx=125; bw=W-L-50
svg=[f'<svg viewBox="0 0 {W} {len(cats)*rowh+28}" width="100%" role="img" aria-label="用途別の件数">']
for t in (0,25,50,75,100,125):
    x=L+bw*t/mx
    svg.append(f'<line x1="{x:.1f}" y1="0" x2="{x:.1f}" y2="{len(cats)*rowh}" stroke="#e1e5e8"/><text x="{x:.1f}" y="{len(cats)*rowh+16}" font-size="10" text-anchor="middle" fill="#6b737a">{t}</text>')
for i,(n,v) in enumerate(cats):
    y=i*rowh
    col="#d8261c" if n in battery else "#8a949c"
    svg.append(f'<text x="{L-8}" y="{y+15}" font-size="11" text-anchor="end" fill="#15181b">{n}</text><rect x="{L}" y="{y+5}" width="{bw*v/mx:.1f}" height="13" fill="{col}"/><text x="{L+bw*v/mx+5:.1f}" y="{y+15}" font-size="11" fill="#15181b">{v}</text>')
svg.append('</svg>')
chart="".join(svg)
html=f'''<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><title>支援の見本｜KF Research</title>
<style>
@page{{size:A4 landscape;margin:0}}
*{{box-sizing:border-box}}
body{{margin:0;font-family:"IPAGothic","IPAPGothic",sans-serif;color:#15181b;font-size:14px;line-height:1.7}}
.pg{{width:297mm;height:210mm;padding:14mm 16mm 12mm;position:relative;page-break-after:always;overflow:hidden}}
.pg:last-child{{page-break-after:auto}}
.hd{{display:flex;justify-content:space-between;align-items:baseline;border-bottom:1.5px solid #15181b;padding-bottom:6px;margin-bottom:12px}}
.hd .s{{font-size:11px;color:#6b737a}}
.hd .s b{{color:#d8261c}}
h1{{font-size:36px;line-height:1.35;margin:0}}
h2{{font-size:20px;margin:0}}
h3{{font-size:14px;margin:0 0 6px}}
.msg{{background:#15181b;color:#fff;padding:9px 14px;font-weight:bold;font-size:14px;margin-bottom:12px}}
.msg em{{font-style:normal;box-shadow:inset 0 -.35em 0 #d8261c}}
.ft{{position:absolute;left:16mm;right:16mm;bottom:8mm;display:flex;justify-content:space-between;font-size:9.5px;color:#6b737a;border-top:1px solid #c3cad0;padding-top:4px}}
.note{{font-size:10.5px;color:#4b535b}}
.grid2{{display:grid;grid-template-columns:1fr 1fr;gap:16px}}
.box{{border:1px solid #c3cad0;padding:10px 12px}}
table{{border-collapse:collapse;width:100%;font-size:13.5px}}
th,td{{border:1px solid #c3cad0;padding:10px 10px;text-align:left;vertical-align:top}}
th{{background:#eef1f3;font-weight:bold}}
.steps{{display:grid;grid-template-columns:repeat(5,1fr);gap:0;margin-top:14px;border-top:1.5px solid #15181b}}
.steps div{{padding:10px 10px 8px;border-right:1px solid #c3cad0}}
.steps div:last-child{{border-right:0}}
.steps .n{{color:#d8261c;font-weight:bold;font-size:12px}}
.steps .on{{background:#fbebeb}}
.tag{{display:inline-block;font-size:10px;border:1px solid #d8261c;color:#d8261c;padding:0 5px;margin-left:4px}}
.funnel div{{margin:0 auto 6px;color:#fff;padding:8px 12px;text-align:center}}
.funnel .k{{font-size:22px;font-weight:bold;display:block;line-height:1.2}}
.funnel small{{display:block;font-size:10.5px;opacity:.9}}
.arr{{text-align:center;color:#6b737a;font-size:11px;margin:-2px 0 6px}}
ul{{margin:4px 0 0;padding-left:1.2em}}
li+li{{margin-top:3px}}
.cand{{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}}
.cand .box h3{{color:#d8261c}}
</style></head><body>

<section class="pg">
  <div class="hd"><span><b>KF Research</b>　支援の見本</span><span class="s">想定例<b>（架空の依頼主）</b></span></div>
  <p class="note" style="margin:0 0 6px">支援の見本</p>
  <h1>アルミ箔を加工する中小メーカーの<br>「次に作るもの」を、特許から探す</h1>
  <p style="margin-top:12px;max-width:62em">印刷・塗工・ラミネートの設備と技術を持ちながら、自社製品を持たない加工メーカーを想定し、どのように新製品の候補を探すかを示した見本です。この資料では、入口となる STEP1〜2 の進め方を具体的に紹介します。</p>
  <div class="steps">
    <div class="on"><span class="n">STEP 1</span><h3>技術の棚卸し</h3>会社案内やヒアリングから、設備と得意な技術を整理します。<span class="tag">2ページ</span></div>
    <div class="on"><span class="n">STEP 2</span><h3>参入先・製品の選定</h3>自社技術と相性のよい用途を、特許データから探します。<span class="tag">3〜4ページ</span></div>
    <div><span class="n">STEP 3</span><h3>製法の絞り込み</h3>他社特許の実施例から、製造条件の分布を集めます。</div>
    <div><span class="n">STEP 4</span><h3>効く因子の特定</h3>公知の理論式でシミュレーションし、試作条件を提案します。試作は貴社の設備で行います。</div>
    <div><span class="n">STEP 5</span><h3>量産準備</h3>作業指示書・工程FMEA・コントロールプランで工程を文書にします。</div>
  </div>
  <div class="box" style="margin-top:14px;display:grid;grid-template-columns:auto 1fr;gap:4px 16px">
    <b>役割分担</b><span>こちら：分析・提案・文書化　／　貴社：試作・判断・設備の運転</span>
    <b>進め方</b><span>無料相談 → 小さな調査 → ステップごとのご依頼（必要な段階だけでも可）</span>
  </div>
  <p class="note" style="margin-top:10px">※ 依頼主の「A社」は、公開情報をもとに、実在の企業が特定されないよう内容を改変した想定例です。特許の件数は、実際の日本の登録特許を集計したものです。</p>
  <div class="ft"><span>KF Research｜加工メーカーの新製品開発支援</span><span>1 / 4</span></div>
</section>

<section class="pg">
  <div class="hd"><span><b>STEP 1</b>　技術の棚卸し</span><span class="s">想定例：A社</span></div>
  <div class="msg">公開情報とヒアリングから、A社の得意技術を<em>「刷る・焼く・塗る・貼る・守る」</em>に整理する</div>
  <div style="display:grid;grid-template-columns:1.7fr 1fr;gap:16px">
    <div>
      <table>
        <thead><tr><th style="width:24%">技術</th><th>できること</th><th style="width:28%">裏付けの設備</th></tr></thead>
        <tbody>
          <tr><th>金属箔への印刷<br>（刷る・焼く）</th><td>アルミ箔の表と裏の柄を高い精度で合わせて両面に印刷し、高温で焼き付ける</td><td>金属箔用の印刷機、高温の焼付乾燥機</td></tr>
          <tr><th>フィルムへの印刷<br>（刷る）</th><td>樹脂フィルムへの多色グラビア印刷（食品包材など）</td><td>多色グラビア印刷機</td></tr>
          <tr><th>コーティング・ラミネート<br>（塗る・貼る）</th><td>印刷・塗工・貼り合わせを1台で行える。アルミ箔にも対応。ヒートシール剤の塗工</td><td>印刷・コーター・ドライラミネートの兼用機</td></tr>
          <tr><th>品質・衛生管理<br>（守る）</th><td>全数のインライン検査と異物対策で、包材の品質を保証</td><td>欠点検査機、クリーンルーム</td></tr>
        </tbody>
      </table>
      <p class="note" style="margin-top:6px">出典：A社のモデルとした企業の会社案内・採用情報などの公開情報（筆者整理。特定を避けるため一部を改変）</p>
    </div>
    <div style="display:grid;gap:12px;align-content:start">
      <div class="box" style="border:1.5px solid #d8261c">
        <h3>強みの仮説</h3>
        金属箔の上に機能層をつくり、高温で焼き付ける技術。ラミネートと組み合わせれば、用途をさらに広げられる。
      </div>
      <div class="box">
        <h3>ヒアリングで確認すること</h3>
        <ul>
          <li>加工できる幅、扱える箔の厚み・フィルムの種類</li>
          <li>乾燥炉の温度とライン速度</li>
          <li>クリーン区分と、品目を切り替えるときの制約</li>
          <li>販路と、取引先との役割分担</li>
        </ul>
      </div>
    </div>
  </div>
  <div class="ft"><span>KF Research｜支援の見本</span><span>2 / 4</span></div>
</section>

<section class="pg">
  <div class="hd"><span><b>STEP 2</b>　参入先・製品の選定</span><span class="s">想定例：A社</span></div>
  <div class="msg">A社の技術と相性のよい特許を全件から集め、<em>A社の設備だけで作れるもの</em>に絞り込む</div>
  <div style="display:grid;grid-template-columns:1fr 1.45fr;gap:18px">
    <div class="funnel">
      <div style="width:100%;background:#4b535b"><span class="k">2,326件</span>アルミ箔×グラビアの登録特許<small>登録公報の本文を全件読み、アルミ箔とグラビアが近くに出てくる特許を抽出</small></div>
      <p class="arr">▼</p>
      <div style="width:82%;background:#6b2a26"><span class="k">689件</span>A社の設備だけで納品できる<small>1件ずつ一次判定。押出ラミネート・蒸着・エッチングなどが必要な用途は除外</small></div>
      <p class="arr">▼</p>
      <div style="width:62%;background:#d8261c"><span class="k">9案</span>A社の工程で完結する製品案<small>ここから具体的な製品の形に落とし込む</small></div>
    </div>
    <div>
      <h3>A社の設備で作れる689件の用途別内訳（上位15分野、件数）</h3>
      {chart}
      <p class="note" style="margin-top:4px"><b style="color:#d8261c">■</b> 電池関連（外装材・集電体・全般・キャパシタ）は計204件で最大の塊。次いで包装（パウチ・蓋材・PTP）。件数は開発の活発さの目安で、市場の大きさを表すものではありません。</p>
    </div>
  </div>
  <div class="ft"><span>KF Research｜支援の見本</span><span>3 / 4</span></div>
</section>

<section class="pg">
  <div class="hd"><span><b>STEP 2</b>　候補のお返しの仕方</span><span class="s">想定例：A社</span></div>
  <div class="msg">候補は1つに決めつけず、<em>確かめるべき点とセット</em>でお返しし、貴社の事情を加味して一緒に選ぶ</div>
  <div class="cand">
    <div class="box"><h3>候補例 1：遮熱シートの表面材</h3>建材分野。アルミ箔の反射性と、ラミネートの技術を生かせる。<p class="note" style="margin-top:6px">確かめる点：求められる耐候性、施工現場での扱いやすさ、既存品の単価</p></div>
    <div class="box"><h3>候補例 2：カーボンコート集電箔</h3>電池分野。金属箔への塗工と高温焼付の技術を生かせる。<p class="note" style="margin-top:6px">確かめる点：塗工の厚みの精度、異物の管理水準、電池メーカーの調達条件</p></div>
    <div class="box"><h3>候補例 3：食品蓋材の機能塗工</h3>包装分野。ヒートシール剤の塗工の経験をそのまま広げられる。<p class="note" style="margin-top:6px">確かめる点：衛生区分（既存ラインと併用できるか）、売り先の調達状況と単価</p></div>
  </div>
  <div class="grid2" style="margin-top:16px">
    <div class="box">
      <h3>共通して確認すること</h3>
      <ul>
        <li>加工幅・箔の厚みが、候補製品の規格に合うか</li>
        <li>衛生区分や品目切替の制約で、既存ラインと併用できるか</li>
        <li>売り先がどこから、いくらで調達しているか</li>
      </ul>
    </div>
    <div class="box">
      <h3>このあとの進め方</h3>
      <ul>
        <li>STEP 3：選んだ候補について、他社特許の実施例から製造条件を集める</li>
        <li>STEP 4：理論式で効く因子を見極め、貴社の設備での試作条件を提案する</li>
        <li>STEP 5：量産に向けて、作業指示書・工程FMEAなどを整える</li>
      </ul>
    </div>
  </div>
  <div class="box" style="margin-top:16px;border:1.5px solid #15181b;display:flex;justify-content:space-between;align-items:center">
    <span><b>まずは無料相談から。</b>関東圏は訪問、オンラインは全国対応です。</span>
    <span>https://hatsumei-map.com　／　ip.dev-compass@outlook.com</span>
  </div>
  <div class="ft"><span>KF Research｜支援の見本</span><span>4 / 4</span></div>
</section>
</body></html>'''
open('sample.html','w',encoding='utf-8').write(html)

# hatsumei-map-site

hatsumei-map.com のサイト一式です。

- `site/` 新サイト(加工メーカー向け新製品開発支援の窓口)。ビルド不要の静的ファイルで、このフォルダの中身をそのまま公開します。
- `legacy-site/` 2026-12-06 時点の旧サイト(Patent Compass)のバックアップ。復元方法は `legacy-site/README.md` を参照。

## 新サイトの構成

| ファイル | 内容 |
| --- | --- |
| `site/index.html` | トップ(1枚で完結。無料相談フォームを含む) |
| `site/privacy/index.html` | プライバシーポリシー |
| `site/404.html` | ページが見つからないとき |
| `site/about/index.html` | 運営者について |
| `site/assets/site.css` | 共通のスタイル(単一のライトテーマ。色・改行ルールの説明は冒頭コメント) |
| `site/assets/icons.svg` | 共通のアイコン(`<use href="assets/icons.svg#名前">` で参照) |
| `site/_redirects` | 旧サイトのURLを新サイトへ転送(Cloudflare Pages 用) |

## 問い合わせフォーム

`site/index.html` の末尾にある `FORM_ENDPOINT` が空のときは、送信ボタンでメールソフトが開き ip.dev-compass@outlook.com 宛の下書きができます。
Formspree などのフォームサービスの送信先URLを `FORM_ENDPOINT` に入れると、そのサービス経由でメールが届くようになります。

## 公開

Cloudflare Pages で、ビルドコマンドなし・出力フォルダ `site` として公開する想定です。

Cloudflare Pages のプロジェクト名は `hatsumei-map-site`(本番ブランチ `main`、ビルドコマンドなし、出力ディレクトリ `site`)。
旧サイトは Pages プロジェクト `hatsumei-map`(直接アップロード)に残しています。

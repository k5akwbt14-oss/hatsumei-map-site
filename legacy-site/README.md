# hatsumei-map.com バックアップ(legacy-site)

公開中の https://hatsumei-map.com/ を、作り直しの前に丸ごと保存したものです。

- 取得日時: 2026-12-06(UTC、日本時間では同日夜)
- 取得方法: Python(標準ライブラリの urllib)で https://hatsumei-map.com/ から同一ドメインのリンクを再帰的にたどって取得。
  HTML の href/src/srcset/style 内の url()、CSS 内の url()/@import、sitemap.xml の <loc> をたどった。
  リクエスト間に 0.5 秒の待ちを入れた。`/cdn-cgi/` 配下は除外。リンクの書き換えはしていない(HTML は取得したまま)。
  (この PC に wget が無かったため、wget --mirror と同等の処理を Python で行った)
- 中身: 273 ファイル、約 22.9 MB
  - HTML 32 件(トップ・一覧・記事・ガイド・データ・サービス・about・contact・policy・citation・privacy・404.html)
  - 画像・CSS・JS・フォント・PDF・CSV など 241 件
  - robots.txt, sitemap.xml
- 取得ログ: `_crawl_log.json`(取得した URL・サイズ・Content-Type、失敗した URL)

## ファイル名について

サイトはアセットを `site.css?v=019a9c53` のようにキャッシュ対策のクエリ付きで参照しています。
保存時はクエリを外し、元のファイル名(`site.css`)で置いています。サーバーはクエリを無視して同じファイルを返すので、そのまま配信すれば元どおり動きます。

## 取得できなかったもの

- `/favicon.ico`, `/_headers`, `/_redirects` — 存在確認のため要求したが 404(公開サイト上に存在しない)
- ホスティング側の設定(Cloudflare のリダイレクト・ヘッダー設定、フォーム送信先の設定など)はサイトから取得できないため含まれていない。

## 復元方法

`hatsumei-map.com/` フォルダの中身を、静的ファイルとしてそのままドキュメントルートに置いて配信すれば元のサイトに戻ります
(例: Cloudflare Pages の出力ディレクトリに指定する)。ビルドは不要です。

ローカルで確認する場合:

    cd legacy-site/hatsumei-map.com
    python -m http.server 8000
    # http://localhost:8000/ を開く

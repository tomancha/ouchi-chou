# ロコのおうち帳（ouchi-chou）専用の決まり

iPhone で使う、冷蔵庫・冷凍庫・常温・日用品の在庫と買い物リストのツール。
アプリ風のページ（PWA）を GitHub Pages に置き、「ホーム画面に追加」で使う。

直す・足すときは、スキル「ツール」を読む（会話の進め方・名前・確認・バージョンの決まりがある）。

## このツールで決まっていること
- サイドバーのグループ：「🧰 ロコのおうち帳」
- モック：Artifact「ロコのおうち帳 モック」（https://claude.ai/artifact/TjQUEdTeGnkBfUV4K8M7aE）を更新する
- 通知はページからは出さない。iPhone のリマインダー（平日 18:15「🛒 帰りに買う物をチェック」）を使う

## 守ること
- データは iPhone の中（localStorage）だけに置く。外に送る仕組みを足さない
- ページは公開になるので、最初に入れておく品目に、個人的なことを書かない
- ライブラリは使わない（HTML/CSS/JavaScript だけ）

## 直したとき
- VERSION・CHANGELOG.md・Git の記録に加えて、sw.js の `CACHE` の番号も同じバージョンにする
  （変えないと、iPhone に古いページが残る）
- 品目のデータの形を変えるときは、控え（JSON）を古い形でも戻せるようにする

## 動かし方・確かめ方
- PC で確かめるとき：このフォルダで `py -3 -m http.server 5170 --bind 127.0.0.1` を動かし、http://localhost:5170 を開く
- 本番：https://tomancha.github.io/ouchi-chou/（置き場所：https://github.com/tomancha/ouchi-chou）

## 主なファイル
- index.html：ページ全部（画面・計算・保存）
- manifest.webmanifest：ホーム画面の名前とアイコン
- sw.js：電波がなくても開けるようにする仕組み
- icons/：アイコン（make_icons.py で作る）

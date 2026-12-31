# 勤怠管理システム比較サイト(資金0円セットアップ)

## 仕組み
1. 記事は `content/*.md` に書く(`_template.md` をコピー)。
2. AIが下書き → あなたが事実確認して `status: approved` に変更(これが唯一の承認作業)。
3. `main` にpushすると GitHub Actions が `build.py` を実行。品質ゲートに落ちた記事があるとデプロイされない。
4. GitHub Pages に自動公開される(無料)。

## 品質ゲート(build.py)
本文1500字以上 / 外部リンクあり / 確認日あり / TODOや【要確認】が残っていない / 必須項目あり。
PR表記は全ページに自動挿入される(ステマ規制対策)。

## 初期設定(約15分)
1. GitHubで新規リポジトリ作成(無料)→ このフォルダをpush
2. Settings → Pages → Source を「GitHub Actions」に
3. (任意)Settings → Variables に `SITE_URL`(例 https://ユーザー名.github.io/リポジトリ名)と `SITE_NAME`
4. 記事を10本ほど approved にして公開 → ASPに提携申請(A8.net / もしも / afb / バリューコマース 等)
5. Google Search Console に登録(無料)して sitemap.xml を送信

## ローカル確認
pip install markdown && python build.py → docs/index.html を開く

## AI生成と費用
APIは有料なので、下書きはチャット上で生成して content/ に貼る運用なら0円。
定期の完全自動生成にするには、API費用(月数百〜数千円)が必要。

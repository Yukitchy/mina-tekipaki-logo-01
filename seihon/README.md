# tekipaki ロゴ 正本（アイコン=2026-12-04 案3「ハンコで片づける」／ワードマーク=2026-12-04 タイプロゴ案1）

サービス名の表記は英語「tekipaki」が正。カナ「てきぱき」は使わない（2026-12-04 ユウキ明示）。
ボード https://yukitchy.github.io/mina-tekipaki-logo-01/3/ の案3の候補ファイルそのものから作った正本。形には手を入れていない。作り直し禁止。
透過が正（2026-12-04 ユウキ「ロゴはいつも透過」）。縁から繋がった外側の白地だけを抜き、顔・カードの内側の白は残してある（`python3 tools/seihon.py 3 tekipaki`）。

| ファイル | 中身 | 元 |
|---|---|---|
| tekipaki-lockup-en.png | 公式ロックアップ＝アイコン案3＋ワードマーク案1（横組み・透過） | mina-tekipaki-typelogo-01 out/1-lockup.png |
| tekipaki-wordmark.png | ワードマーク単体（透過） | mina-tekipaki-typelogo-01 out/1-word.png（ボード https://yukitchy.github.io/mina-tekipaki-typelogo-01/ 案1） |
| old-tekipaki-lockup-kana.png | 旧版・カナ表記ロックアップ。正本から外した。使わない | out/3-lockup.png |
| tekipaki-icon.png | ロゴアート単体 512px（透過） | out/3-icon.png |
| tekipaki-16/32/180.png | ファビコン・ホーム画面アイコン（透過） | out/3-16/32/180.png |
| tekipaki-og.jpg | OGP 1200×630（白地のまま・バイト一致） | out/3-og.jpg |
| tekipaki-original.png | ChatGPT生成の原画（全体） | gen/3.png |

一致確認: `shasum -a 256 -c SHA256SUMS`
本番（タスクコックピット）へは、ここから同じファイルをコピーして使う。

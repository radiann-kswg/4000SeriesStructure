# 概要の図

リポジトリの歩き方と、回路図の読み方を人が読み取るための図です。Claude Design のキャンバス「リポジトリ README 図解」の頁「4000SeriesStructure」で作図し、PNG に書き出しました。

- 回路の図ではありません。回路の図は `families/` と `patterns/` の `svg/` にあり、`scripts/gen_sch.py` の図定義から生成します。ここの図は `gen_sch.py` / `export_svg.py` / `verify_logic.py` の対象外です。
- 正本ではありません。内容の正本は下の表の「対応する箇所」です。食い違ったら正本を正とし、図を直します。
- 図を直すときは、キャンバスのアートボードを直してから書き出し直します。この PNG を画像編集で直しません。
- 件数（型番の数、図の数など）は図に入れていません。増えるたびに図が古くなるためです。

| ファイル | アートボード | 内容 | 対応する箇所 |
|---|---|---|---|
| `repo_map.png` | StructMap | `parts/` が型番から `patterns/`（ゲートレベル）と `families/`（トランジスタレベル）へ案内する。トランスミッションゲートは 3 頁の順に読む。ピン配置などは 4000SeriesCollection | `README.md` 冒頭、`docs/DECISIONS.md` S2・S4・S9 |
| `buffered_vs_unbuffered.png` | StructStages | 4000B は反転・演算・反転の 3 段、4000UB と 74HC は 1 段。入力保護は段に数えない | `families/cmos_4000b/README.md`、`families/cmos_4000ub/README.md` |
| `reading_guide.png` | StructReading | 回路図の記号と約束（P/N の MOSFET、直列と並列、VDD/VSS、同じ名前のラベル、上線、ダイオードと抵抗、トランスミッションゲートの制御端の丸、読む順番） | `families/` と `patterns/` の各 README |

書き出し: 2026-12-12。

## 図の約束

- 図は基板の見た目にそろえています。緑の地が基板、白い字と線がシルク、四隅の金の輪が取付穴です。7400SeriesStructures・4000SeriesCollection の図と同じ約束です。
- 金の線は信号、水色の線は制御です。色が見えなくても読めるよう、名前・ラベル・矢印でも同じことを示します。
- 太い枠の箱は入口や主役、細い枠の箱は読み物、破線の枠は「ここでは扱わない」範囲です。
- 文字は図の幅 1128 px に対して 12 px 以上で、ドットをくずさないよう 12 px の倍数にそろえ、2 倍の解像度で書き出します。
- 書体は患者長ひっく（hicc）さんのドット文字で、本文がマルミーニャ（x12y12pxMaruMinya）、型番・信号名・ファイル名がでんきチップ（x8y12pxDenkiChip）です。どちらも SIL OFL 1.1。フォントのファイルはこのリポジトリに入れず、画像に描くだけです（7400SeriesCollection の `third_party/fonts/` を使いました）。

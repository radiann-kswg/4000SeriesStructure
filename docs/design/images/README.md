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

## 型番の構造図（`parts/`）

`parts/<型番>.md` の冒頭の説明の直後に置く、機能モデルの図です。Claude Design のキャンバス「4000SeriesStructure README 図解」の頁「4000SeriesStructure：型番の構造図」で作図し、PNG に書き出しました（2026-12-15）。上の概要の図と同じく、回路の図でも正本でもありません。

- 記号は機能を表し、チップ内の配置や配線の図ではありません。中央の枠を破線にして、そのことを図の中にも書いています。
- 端子番号と値は、各 md の図の下に書いた資料の頁を目視して確かめたものだけを入れています。
- 幅は 720 px（書き出しは 2 倍の 1440 px）、主な文字は 24 px です。狭い画面で縮めても読めるよう、概要の図（1128 px）より幅を狭くしています。
- 白い線は信号、太い金の線は図の主役のデータの経路、水色の破線は制御です。破線の箱は IC の外に付ける部品です。開放（高インピーダンス）は Z、負論理は丸印と上線で示します。
- 2 品種以上で共有する図は、最初の型番のフォルダに置きます。

| ファイル | アートボード | 載せている md |
|---|---|---|
| `parts/4046/pll_loop.png` | Fig4046Loop | `4046.md` |
| `parts/4093/schmitt_threshold.png` | FigSchmitt | `4093.md`・`40106.md` |
| `parts/40181/alu_carry.png` | FigALU40181 | `40181.md`・`40182.md` |
| `parts/40104/shift_fifo.png` | FigShiftFifo | `40104.md`・`40105.md` |
| `parts/4020/divider_chain.png` | Fig4020Div | `4020.md`・`4060.md`・`4521.md` |
| `parts/4538/retrigger.png` | Fig4538Retrig | `4538.md` |
| `parts/40102/bcd_binary.png` | Fig40102Bcd | `40102.md`・`40103.md` |
| `parts/4097/dual_select.png` | Fig4097Dual | `4052.md`・`4053.md`・`4097.md` |
| `parts/4013/latch_edge.png` | Fig4013Latch | `4013.md`・`4027.md`・`4042.md` |

## 端子図（`parts/<型番>/pins.png`）

`parts/<型番>.md` の冒頭（説明の段落があればその直後）に置く、DIP（一部 QUIP）の上面から見た端子配置と配線例の図です。端子のデータは 4000SeriesCollection の `docs/design/pinouts.json` から取り、Claude Design のキャンバス「4000SeriesCollection README 図解」の頁「4000SeriesCollection：端子図」の型で全型番を生成しました（2026-12-15）。全型番のアートボードは、型番順の頁に分けてキャンバス「4000SeriesCollection 端子図」（https://claude.ai/artifact/9Fm4vy9xnJGSaT67G2y98b）に置いています。同じ PNG を 4000SeriesCollection の使用例の `pinout.png` にも使います。

- 図の下の 1 行に、実型番・外形・資料・PDF の頁・読み取り信頼度を書いています。資料の版や頁は `pinouts.json` の記載に従います。
- 入力は白の矢印、出力は外向きの矢印、入出力は両向き、制御（クロック・許可・選択・クリアなど）は水色の破線、電源と GND は丸止め、NC は破線です。負論理は上線で示します。オープンコレクタ（CMOS ではオープンドレイン）の出力には OC（OD）と書きます。
- 金の線と英字の印は、4000SeriesCollection の使用例の配線で使う端子です。同じ英字の端子どうしをつなぐ指示ではありません。
- 制御端子の色分けは、端子名からの自動判定に、一部の型番だけ手で調整した結果を重ねたものです。端子の機能の正本は各資料です。
- 書体は、配線例・注意書き・電源の行でも、型番・信号名・論理レベル（H・L）・NC をでんきチップ、それ以外の文と単位付きの値をマルミーニャにそろえています。
- 図を直すときは `pinouts.json` かキャンバスの型を直してから生成し直します。PNG を画像編集で直しません。書き出しは 2 倍（幅 2256 px）で、64 色に減色しています。

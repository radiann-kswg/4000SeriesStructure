# patterns — 構造の型（ゲートレベル）

番号は [4000SeriesCollection](https://github.com/radiann-kswg/4000SeriesCollection) のマスターの Category と共通。どのページも教科書的な一般論で、特定の型番の内部回路そのものではない。型番ごとの事情は [`../parts/`](../parts/README.md) に書く。

| 分類 | 図 | 何を見るか |
|---|---|---|
| 05 | [D ラッチ](05_flipflops_latches/README.md) | 入力を取り込む経路と値を保持する帰還経路 |
| 07 | [双方向セレクタ](07_data_selectors_mux_demux/README.md) | 共通端子から逆向きにも通る2経路 |

74 系と共通の構造の型（ラッチ、デコーダ、カウンタなど）は [7400SeriesStructures の patterns](https://github.com/radiann-kswg/7400SeriesStructures/tree/main/patterns) にあるので、ここには 4000 シリーズに固有のもの（トランスミッションゲートで組むラッチやマルチプレクサなど）から足す。

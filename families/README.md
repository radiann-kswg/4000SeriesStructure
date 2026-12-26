# families — ロジックファミリ別の物理構造

| ディレクトリ | ファミリ | 状態 |
|---|---|---|
| `cmos_4000b/` | 4000B（バッファ付き） | [CD4011B の NAND・CD4001B の NOR・入力保護](cmos_4000b/README.md)、[CD4066B のトランスミッションゲート](cmos_4000b/transmission_gate.md) |
| `cmos_4000ub/` | 4000UB（アンバッファ） | [CD4069UB の入力保護と1段の反転回路](cmos_4000ub/README.md) |

各ディレクトリは `README.md`（解説と出典）、`*.kicad_sch`（図の正本）、`svg/`（書き出し）で構成する。

74HC・74HCT・74HCU など 74 系ファミリの物理構造は [7400SeriesStructure の families](https://github.com/radiann-kswg/7400SeriesStructure/tree/main/families) にある。

## R48 で参照できる図

[図の索引（JSON）](r48.json) は、型番の等価モデルから独立して、代表回路 5 図と構造の型 2 図を引くために使う。素子層は表示専用。ここで検査しているのは素子の接続とゲート層での動作まで。

| ファミリと機能 | 参照できる図 | 表示の範囲 |
|---|---|---|
| 4000B の 2 入力 NAND・NOR | [CD4011B](cmos_4000b/svg/nand_gate.svg)・[CD4001B](cmos_4000b/svg/nor_gate.svg) | それぞれ 1 回路分。内部の反転段を単独の NOT 図として数えない |
| 4000B の入力・スイッチ | [入力保護](cmos_4000b/svg/input_protection.svg)・[CD4066B](cmos_4000b/transmission_gate.md) | 入力保護は部分図。TG は双方向スイッチで、一方向の TRI には適用できない |
| 4000UB の NOT | [CD4069UB](cmos_4000ub/svg/inverter.svg) | 入力保護と反転 1 段が同じ図にある。4000B の NOT には代用しない |
| 構造の型（一般論） | [D ラッチ](../patterns/05_flipflops_latches/README.md)・[双方向セレクタ](../patterns/07_data_selectors_mux_demux/README.md) | 前者は TG 2 個と反転 2 段。後者は TG 2 個で共通端子からも駆動できる。74 系の MUX 演算子に置き換えない |

### 索引の読み方

1. `families` 内のファミリを選び、`gates` の機能と入力数 `inputs` を照合する。`example` は図の代表型番。例えば `cmos_4000b.gates.NOR` は 2 入力だけに対応する。該当する図がなければ「図なし」とし、別のファミリの図で代用しない。3 入力以上のゲートには「2 入力の例」と書いて見せ、内部信号は重ねない。両ファミリとも独立の OC・3 ステート出力段・シュミット入力の図は未収録。
2. `switches` と `inputProtection` は個別に参照する。`patterns` の `components` は図中の記号の数で、どのファミリを選ぶかは指定しない。`TG` は H で導通、`TG_N` は L で導通する。`figure` と `inputProtection` はリポジトリ直下からのパス。表示用 SVG は同じディレクトリの `svg/<拡張子を除いたファイル名>.svg` にある。
3. `virtualCatalog: null` は、このリポジトリに型番別の実行用カタログがないことを表す（[S8](../docs/DECISIONS.md)）。[接続の定義](../scripts/figures_cmos.py)・[動作試験](../scripts/figures_gates.py)・[セレクタの実験](../experiments/simten/selector.mts)から仮想 IC の演算子数は算出しない。カタログの新設は保留のまま、4000 系の型番にはこの索引の図を出す（2026-12-26 決定。[7400 側の表示の決まり](https://github.com/radiann-kswg/7400SeriesStructure/blob/main/docs/R48.md#表示の決まり2026-12-26-決定)）。

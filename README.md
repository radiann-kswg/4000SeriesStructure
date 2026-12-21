<a href="https://github.com/radiann-kswg/LustrousTechnica_Instrument"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/brand/LustrousTechnica-Instrument-light.svg"><img src="docs/brand/LustrousTechnica-Instrument.svg" alt="LustrousTechnica Instrument" width="64" align="right"></picture></a>

# 4000SeriesStructure — 4000 シリーズ IC の回路構造

**CMOS 4000 シリーズ（4000B / 4000UB）の汎用ロジック IC が、中でどう組まれているかを読むための資料です。型番から入って、ゲートの組み方（`patterns/`）とトランジスタの組み方（`families/`）の 2 つの深さへたどれます。**

ゲートとトランジスタの回路図は、一次資料を目視して KiCad で描き直し、接続をスクリプトで照合しています。構成と規則は、74 系を扱う [7400SeriesStructure](https://github.com/radiann-kswg/7400SeriesStructure) にそろえています。

![型番から parts/ に入り、ゲートレベルの patterns/ とトランジスタレベルの families/ へ分かれる。トランスミッションゲートは実物の構造、2 経路の選択、ラッチの順に 3 頁で読む](docs/design/images/repo_map.png)

型番は数字だけで引けます。たとえば CD4011BE の構造は [4011](parts/4011.md)、ピン配置の確認先は [Collection の 4011](https://github.com/radiann-kswg/4000SeriesCollection/blob/main/usage/parts/4011/4011.md) です。

## 何がわかるか

| 知りたいこと | 見る頁 |
| --- | --- |
| 2 入力 NAND（CD4011B）・NOR（CD4001B）の中身 | [`families/cmos_4000b/`](families/cmos_4000b/README.md) |
| すべての入力に付く保護回路 | [`families/cmos_4000b/` の入力保護](families/cmos_4000b/README.md#入力保護) |
| 1 段だけで反転するインバータ（CD4069UB） | [`families/cmos_4000ub/`](families/cmos_4000ub/README.md) |
| アナログスイッチ（CD4066B）の信号経路 | [`families/cmos_4000b/transmission_gate.md`](families/cmos_4000b/transmission_gate.md) |
| トランスミッションゲートで組むセレクタとラッチ | [`patterns/`](patterns/README.md) |
| 手元の型番から | [`parts/`](parts/README.md) |

[型番索引](parts/README.md) から 139 型番の DIP 上面図と配線例を開けます。[4057](parts/4057.md) では演算から読出しへの切替、[4061](parts/4061.md) では番地の変更前後のチップ選択を追えます。真理値表や電気特性は各図の出典と [4000SeriesCollection](https://github.com/radiann-kswg/4000SeriesCollection) の照合記録を参照してください。

## 4000B と 4000UB の違い

![4000B の CD4011B は入力の反転・NOR の形の中段・出力の反転の 3 段、4000UB の CD4069UB と 74HC00 は 1 段。入力保護は段に数えない](docs/design/images/buffered_vs_unbuffered.png)

4000B のゲートは、論理としては 1 回の演算でも中で 3 段を通ります。出力を駆動するのはいつも最後の 1 対なので、入力の組み合わせで出力の強さの形が変わりません。末尾が UB の品種は 1 段だけで、増幅率が低いぶん、帰還をかけるアナログ的な使い方に向きます。

## まず読む

![回路図の記号 9 つ: P チャネルと N チャネルの MOSFET、直列と並列、VDD と VSS、同じ名前のラベル、上線つきの名前、ダイオードと抵抗、トランスミッションゲート、読む順番](docs/design/images/reading_guide.png)

1. 上の図で記号の読み方を押さえます。
2. [`parts/4011.md`](parts/4011.md) を開き、型番から構造の頁へのたどり方を見ます。
3. [`families/cmos_4000b/`](families/cmos_4000b/README.md) の NAND を「左から読む」の順に追い、真理値表と見比べます。
4. [`families/cmos_4000ub/`](families/cmos_4000ub/README.md) のインバータと段の数を比べます。

## いまの状態

2026-12-15 時点で、`families/` に 4000B の 4 図（NAND・NOR・入力保護・トランスミッションゲート）と 4000UB の 1 図、`patterns/` に 2 図（セレクタ・D ラッチ）があり、すべて `scripts/verify_logic.py` の照合を通っています。[型番別の補足](parts/README.md) は全140型番から、照合した品種のデータシートと使用例に進めます。例として [4051](parts/4051.md)・[4052](parts/4052.md)・[4053](parts/4053.md) では、共通の選択線と独立に動く選択線の違いを比べられます。決定事項と進み具合は [`docs/DECISIONS.md`](docs/DECISIONS.md) にあります。

<details>
<summary>構成</summary>

| ディレクトリ | 中身 |
| --- | --- |
| `families/` | ファミリ別の物理構造（トランジスタレベル）。`README.md`・`*.kicad_sch`・`svg/` |
| `patterns/` | 構造の型（ゲートレベル、一般論）。番号は Collection のマスターの分類と共通 |
| `parts/` | 型番別の補足。型番の書き方は Collection と同じ `4011`・`4511` |
| `scripts/`・`lib/` | 図の生成と照合（7400SeriesStructure から写したもの） |
| `docs/design/images/` | この README の概要の図（回路の図ではない）。[約束](docs/design/images/README.md) |

</details>

<details>
<summary>図の再生成と照合</summary>

KiCAD 10 の `kicad-cli` が要ります。リポジトリ直下で次の順に実行し、`verify_logic.py` が 0 failure になることを確かめます。

```
python scripts/gen_sch.py
python scripts/export_svg.py
python scripts/verify_logic.py
```

`verify_logic.py` は、図のネットの分かれ方を図定義の照合表と比べ、ゲートレベルの図は真理値表や状態の遷移を模擬し、ERC も通します。詳しい規則は [`AGENTS.md`](AGENTS.md) にあります。

</details>

<details>
<summary>74 系・4000SeriesCollection との関係</summary>

- 74HC4049 のような「4000 由来の 74 系」（`74x40nn`）のファミリ構造（74HC など）は 7400SeriesStructure にあります。ここでは扱いません。
- 4000B の実品（CD4xxxB・HEF4xxxB・MC14xxxB・TC4xxxB など）の構造がこのリポジトリの対象です。
- 4000SeriesCollection はこのリポジトリをサブモジュールとして持ちます。このリポジトリからは Collection を URL で参照します（[`docs/DECISIONS.md`](docs/DECISIONS.md) S4・S9）。

</details>

## ライセンス

- 本体: [MIT License](LICENSE)
- `SOUL.md`（会話用のキャラクター設定）: CC BY-NC 4.0。条件は [`ROLEPLAY-LICENSE.md`](ROLEPLAY-LICENSE.md)
- 概要の図の書体（マルミーニャ・でんきチップ）: SIL OFL 1.1。画像に描いただけで、フォントのファイルは含みません

ラストラステクニカ・インストゥルメントのロゴ（[`docs/brand/`](docs/brand/README.md)）はこのリポジトリの MIT License の対象に含まず、[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.ja) で提供します。

# families — ロジックファミリ別の物理構造

| ディレクトリ | ファミリ | 状態 |
|---|---|---|
| `cmos_4000b/` | 4000B（バッファ付き） | [CD4011B の NAND・CD4001B の NOR・入力保護](cmos_4000b/README.md)、[CD4066B のトランスミッションゲート](cmos_4000b/transmission_gate.md) |
| `cmos_4000ub/` | 4000UB（アンバッファ） | [CD4069UB の入力保護と1段の反転回路](cmos_4000ub/README.md) |

各ディレクトリは `README.md`（解説と出典）、`*.kicad_sch`（図の正本）、`svg/`（書き出し）で構成する。

74HC・74HCT・74HCU など 74 系ファミリの物理構造は [7400SeriesStructures の families](https://github.com/radiann-kswg/7400SeriesStructures/tree/main/families) にある。

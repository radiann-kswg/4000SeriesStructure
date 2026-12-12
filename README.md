# 4000SeriesStructure — 4000 シリーズ IC の回路構造

**CMOS 4000 シリーズ（4000B / 4000UB）汎用ロジック IC の中身の構造を、ゲートレベルとトランジスタレベルの 2 つの深さで読むための資料です。**

「この機能はゲートでどう組まれているか」（構造の型）と「このゲートはトランジスタでどう組まれているか」（物理構造）を、KiCAD で描き直した図と短い解説で押さえます。構成と規則は、74 系を扱う [7400SeriesStructures](https://github.com/radiann-kswg/7400SeriesStructures) にそろえています。

型番の一覧・機能・資料の出典は [4000SeriesCollection](https://github.com/radiann-kswg/4000SeriesCollection) を参照してください。

## いまの状態

骨組みだけです（2026-12-12）。図と解説はまだありません。最初に扱う範囲と進み具合は [`docs/DECISIONS.md`](docs/DECISIONS.md) に書いています。

## まず読む

| 読み始めるところ | 入口 |
| --- | --- |
| 型番から | [`parts/README.md`](parts/README.md) |
| 機能（構造の型）から | [`patterns/README.md`](patterns/README.md) |
| ファミリ（物理構造）から | [`families/README.md`](families/README.md) |
| 決定事項と進み具合 | [`docs/DECISIONS.md`](docs/DECISIONS.md) |
| 作業の規則 | [`AGENTS.md`](AGENTS.md) |

## 74 系との関係

- 74HC4049 のような「4000 由来の 74 系」（`74x40nn`）のファミリ構造（74HC など）は 7400SeriesStructures にあります。ここでは扱いません。
- 4000B の実品（CD4xxxB・HEF4xxxB・MC14xxxB・TC4xxxB など）の構造がこのリポジトリの対象です。

## ライセンス

- 本体: [MIT License](LICENSE)
- `SOUL.md`（会話用のキャラクター設定）: CC BY-NC 4.0。条件は [`ROLEPLAY-LICENSE.md`](ROLEPLAY-LICENSE.md)

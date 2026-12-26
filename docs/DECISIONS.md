# 決定事項

7400SeriesStructure の `docs/DECISIONS.md`（D1〜D16）を土台にし、このリポジトリで決めたことを書く。変更するときはここを更新する。

| # | 決定 |
|---|---|
| S1 | 4000 シリーズの内部回路構造は、7400SeriesStructure に足さず別リポジトリ `4000SeriesStructure` にする（2026-12-12 所有者の決定。GitHub のリポジトリは所有者が作成、public） |
| S2 | 構成・規則・ライセンス・`.gitignore` は 7400SeriesStructure と同じにする。粒度は `families/`（トランジスタレベル）＋ `patterns/`（ゲートレベル）＋ `parts/`（型番別の補足）。言語は日本語、本体は MIT、`SOUL.md` は CC BY-NC 4.0 |
| S3 | ファミリは `cmos_4000b`（バッファ付き）と `cmos_4000ub`（アンバッファ）。74HC など 74 系ファミリの構造は 7400SeriesStructure にあるので写さない |
| S4 | このリポジトリは 4000SeriesCollection をサブモジュールにせず、URL で参照する。逆向きは S9。汎用型番は Collection と共通の4桁または5桁の数字列（4011・4511・40103 など）、`patterns/` の番号は Collection のマスターの Category と共通 |
| S5 | 図は 7400SeriesStructure と同じ方式（`scripts/gen_sch.py` の図定義から `.kicad_sch` を生成、SVG を書き出してコミット、`scripts/verify_logic.py` で照合）。生成器は 7400SeriesStructure から写して使う（サブモジュールで共有しない） |
| S6 | 出典は二段構え（`families` は一次資料の DocID / Rev / 頁を併記して描き直す、`patterns` は一般論と明記）。図表・文章は転載しない |
| S7 | Collection の `getstarting/`（私物の台帳）は参照しない |
| S8 | 仮想 IC（Unity / .NET / JavaScript）は当面入れない。入れるときはここに決定を足す |
| S9 | 4000SeriesCollection はこのリポジトリをサブモジュールとして持つ（2026-12-12 所有者の指示。7400SeriesCollection が 7400SeriesStructure を `structures/` に持つのと同じ形）。片方向で、このリポジトリは Collection を持たない（入れ子の重複を避ける）。導入は Collection 側の作業。サブモジュールが指せるよう、main は push 済みの状態を保つ |

## 最初に扱う範囲

- `families/cmos_4000b/`: 2 入力 NAND（CD4011B）と 2 入力 NOR（CD4001B）の 1 ゲート分、入力保護回路
- `families/cmos_4000ub/`: アンバッファインバータ（CD4069UB）
- `families/cmos_4000b/`: トランスミッションゲート（CD4066B）
- `parts/`: 上の 4 型番（`4011`・`4001`・`4069`・`4066`）

どの図も、一次資料の該当頁を目視してから描く。読み取れない事項は断定しない。

## 進み具合

- 2026-12-12: 骨組み（規則・ライセンス・目次）を置いた。
- 2026-12-12: 7400SeriesStructure から生成器（`gen_sch.py`・`gen_lib.py`・`export_svg.py`・`verify_logic.py`）と `lib/structures.kicad_sym` を写した。図の定義は空（`figures_cmos.py` は CMOS の補助関数だけ、`figures_gates.py` は `comb()` だけ）。`gen_lib.py` で再生成した記号は写し元と generator の名前以外一致。図 0 枚で `verify_logic.py` が 0 failure。試しの図（CMOS インバータ 1 段と NAND 1 個、コミットしない）でネットの照合・ERC・真理値表の模擬が通ることを確かめた。図と `docs/design/images/` はまだ無い。
- 2026-12-12: `families/cmos_4000b/` に 2 入力 NAND（CD4011B）・2 入力 NOR（CD4001B）・入力保護の図と README、`parts/` に 4001・4011・4069 を足した（Claude）。どれも TI の原図を目視して描き直し、ネットの照合と ERC が通る。トランジスタレベルの図の真理値表は手で求めたもので、模擬はしていない。
- 2026-12-12: Codex 作成の CD4066B・CD4069UB の図、TG で組むセレクタと D ラッチ、`parts/` の分類 08〜99 を足した（`1e4aa93`、Claude がまとめてコミット）。全 7 図で `verify_logic.py` が 0 failure、相対リンクの切れ 0。
- 2026-12-12: README を初見向けに組み直し、概要の図 3 枚（`docs/design/images/` の `repo_map.png`・`buffered_vs_unbuffered.png`・`reading_guide.png`、基板の見た目）を足した（Claude。キャンバス「リポジトリ README 図解」の頁「4000SeriesStructure」）。
- 2026-12-12　Collection と同時に汎用型番を数字だけの文字列に統一した。例えば CD4011BE は `parts/4011.md` から Collection の `usage/parts/4011/4011.md` へたどれる。55 件のファイル名、目次、相互リンクを更新した。実型番と 74 系の番号は維持した。
- 2026-12-15　IC 図鑑で使用例と構造を対照できるよう、[型番別の補足](../parts/README.md) に85件を追加。既存の55件と合わせ、全140件で Collection の公開マスター、実型番、外形、資料番号、版、PDF の該当頁、照合記録を結び付けた。[4051](../parts/4051.md) の選択表と信号経路、[40181](../parts/40181.md) の正負論理別の表など、図の内容が分かるリンクを付けた。リンクの頁は PDF の先頭を1として数える。照合日は機能確認時の記録で、2026-12-15 に Collection で追加確認した表の範囲は各使用例を参照。
- 検証は両系列の独立した作業コピーを用いた。全140件で参照先の実在と、Collection の資料記録にある SHA-256、資料番号、PDF 頁の範囲を照合した。既存の回路図7枚は変更せず、`python scripts/verify_logic.py` で論理33ケース、5図の接続、全7図の ERC が合格した。
- 2026-12-26　R48 の表示の決まり（所有者と Muse の二者 DR）: 4000 系の型番には [`families/r48.json`](../families/r48.json) の図を出す。仮想 IC カタログの新設は S8 のまま保留。図の無いファミリは代用せず「図なし」、3 入力以上は「2 入力の例」と書いて信号を重ねない。

## 残課題

- 記事に記載した信号の流れは各資料から確認できる機能の説明。未掲載のトランジスタ回路や物理配線、実機の動作は未確認。
- 図鑑の構造リンクへの反映には、構造資料の公開後に Collection の参照版を進め、図鑑の生成結果を確認する必要がある。

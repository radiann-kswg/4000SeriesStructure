# CD4066B｜信号経路とウェルの切り替え

4回路のうち1回路を取り出した。右側の A と B を結ぶ2本が信号経路で、左下の回路は N1 のウェル電位を決める。同じ名前のラベルは接続されている。

![AとBをつなぐP1・N1の並列経路と、ウェルをAまたはVSSへ切り替える補助回路](svg/transmission_gate.svg)

[KiCad 回路図](transmission_gate.kicad_sch) · [40x66](../../parts/40x66.md) · [2経路の選択に使う例](../../patterns/07_data_selectors_mux_demux/README.md)

## 信号の通り道を追う

U1 で制御 C の反転信号 C_N を作り、U2 で同相の C_P に戻す。P1 と N1 のゲートには互いに逆の電位がかかる。P1 の基板側は VDD、N1 のウェルは WELL に独立して引き出して描いた。

| C | A と B の間 | 左下の TG1 と N2 | N1 のウェル |
|---|---|---|---|
| H | P1・N1 がともに導通 | TG1 が導通、N2 が遮断 | A に追従 |
| L | P1・N1 がともに遮断 | TG1 が遮断、N2 が導通 | VSS に固定 |

A は原図の信号入力側に対応する。導通時に N1 のウェルを信号側に追従させると、信号電位に伴うしきい値の変動を抑えられる。図ではウェル切替用の相補対を TG1 にまとめ、制御入力の保護回路を省いた。導通抵抗、漏れ、切替過渡を扱うモデルではない。

## 出典と照合

- RCA、CD4066BE（14端子プラスチックDIP）、[COS/MOS Integrated Circuits、1980-09、File 1114、印刷218頁・PDF 219頁、図1](https://bitsavers.trailing-edge.com/components/rca/_dataBooks/1980_RCA_COS_MOS_Integrated_Circuits.pdf#page=219)。索引は印刷3頁・PDF 4頁。制御の反転段とウェルの接続を拡大して確認した（読み取り信頼度 90%）。
- Texas Instruments、CD4066BE（PDIP-14）、[SCHS051J、2024-08 改訂、p.14 §7.1–7.2](https://www.ti.com/lit/gpn/cd4066b#page=14)。ウェル切替と制御極性を本文で照合した（95%）。同頁の機能図は4回路の接続を示す。素子の構成は上記 RCA 版に基づく。

いずれも 2026-12-12 参照。KiCad のネットリストでは主経路の両端・制御3本・ウェル・電源2本の計8ネットを照合する。

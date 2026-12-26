"""Transistor-level figures for families/ (CMOS 4000B / 4000UB; absolute mm coordinates).

Each function draws one figure on a gen_sch.Sch. NETS gives the intended connectivity as groups
of "ref.pin" that must share a net; scripts/verify_logic.py compares it with KiCAD's netlist.
Sources for the circuits are listed in the README of each family directory.
The helpers below are ported from 7400SeriesStructures (scripts/figures_ttl.py) on 2026-12-12.
When adding a figure, append its function, its FIGS entry and its NETS entry at the end of each list.
"""


def _R(s, ref, val, x, y):
    return s.sym("Device:R", ref, val, x, y, ref_at=(x + 1.9, y - 1.3), val_at=(x + 1.9, y + 1.3))


def _rails(s, vcc_y, gnd_y, x_end, gnd_end=None):
    """VCC and GND rails from x = 25.4 mm; gnd_end when the GND rail runs further than VCC."""
    vcc = s.sym("power:VCC", "#PWR01", "VCC", 25.4, vcc_y)
    gnd = s.sym("power:GND", "#PWR02", "GND", 25.4, gnd_y)
    s.wire(vcc["1"], (x_end, vcc_y)); s.wire(gnd["1"], (gnd_end or x_end, gnd_y))


def _inv(s, k, x, y, vcc, gnd, pval="", nval=""):
    """CMOS inverter stage k: gates joined at (x - 7.62, y), output at (x + 2.54, y)."""
    w = s.wire
    kw = dict(val_at=(x + 5.08, y - 5.08)) if pval else {}
    p = s.sym("Device:Q_PMOS", "P%d" % k, pval, x, y - 7.62, mirror="x", ref_at=(x + 5.08, y - 9.53), **kw)
    kw = dict(val_at=(x + 5.08, y + 8.89)) if nval else {}
    n = s.sym("Device:Q_NMOS", "N%d" % k, nval, x, y + 7.62, ref_at=(x + 5.08, y + 6.35), **kw)
    xi = round(x - 7.62, 2)
    w((xi, y), (xi, y - 7.62)); w((xi, y - 7.62), p["G"]); w((xi, y), (xi, y + 7.62)); w((xi, y + 7.62), n["G"])
    w(p["D"], (x + 2.54, y)); w((x + 2.54, y), n["D"])
    w(p["S"], (x + 2.54, vcc)); w(n["S"], (x + 2.54, gnd))
    return (xi, y), (round(x + 2.54, 2), y)


def _cmos_in(s, y, vcc, gnd):
    """Input A -> series resistor Rs -> clamp diodes Du / Dd; returns the protected node (45.72, y)."""
    w = s.wire
    s.label("A", 25.4, y)
    rs = s.sym("Device:R", "Rs", "", 35.56, y, rot=90, ref_at=(34.29, y - 3.81))
    w((25.4, y), rs["1"]); w(rs["2"], (45.72, y))
    du = s.sym("Device:D", "Du", "", 45.72, y - 10.16, rot=270, ref_at=(47.63, y - 11.43))
    dd = s.sym("Device:D", "Dd", "", 45.72, y + 10.16, rot=270, ref_at=(47.63, y + 8.89))
    w(du["K"], (45.72, vcc)); w(du["A"], (45.72, y)); w((45.72, y), dd["K"]); w(dd["A"], (45.72, gnd))
    return (45.72, y)


def _cmos_out(s, node, xd, vcc, gnd):
    """Output node -> parasitic drain diodes Dp / Dn at column xd -> label Y."""
    w = s.wire
    y = node[1]
    dp = s.sym("Device:D", "Dp", "", xd, y - 10.16, rot=270, ref_at=(xd + 1.91, y - 11.43))
    dn = s.sym("Device:D", "Dn", "", xd, y + 10.16, rot=270, ref_at=(xd + 1.91, y + 8.89))
    w(node, (xd, y)); w(dp["K"], (xd, vcc)); w(dp["A"], (xd, y)); w((xd, y), dn["K"]); w(dn["A"], (xd, gnd))
    w((xd, y), (xd + 10.16, y)); s.label("Y", round(xd + 10.16, 2), y, side="right")


# ------------------------------------------------------------------ cmos_4000b (Claude, 2026-12-12)
VDD, VSS, ROW = 30.48, 86.36, 58.42


def _rails_dd(s, x_end):
    """VDD and VSS rails from x = 25.4 mm (4000-series naming)."""
    vdd = s.sym("power:VDD", "#PWR01", "VDD", 25.4, VDD)
    vss = s.sym("power:VSS", "#PWR02", "VSS", 25.4, VSS)
    s.wire(vdd["1"], (x_end, VDD)); s.wire(vss["1"], (x_end, VSS))
    # The power symbols already name both nets. Use captions as in transmission_gate.
    s.text("VDD", 17.78, VDD); s.text("VSS", 17.78, VSS)


def _stub(s, pin, name, right=False):
    """Short labelled wire on a gate pin (to the left, or to the right for mirrored parts)."""
    end = (round(pin[0] + (5.08 if right else -5.08), 2), pin[1])
    s.wire(pin, end); s.label(name, end[0], end[1], side="right" if right else "left")


def _input_inverters(s):
    """Inverters 1 (A) and 2 (B) that buffer the two inputs; outputs labelled ~A / ~B."""
    for k, x, name in ((1, 38.1, "A"), (2, 71.12, "B")):
        i, o = _inv(s, k, x, ROW, VDD, VSS)
        a = (round(i[0] - 5.08, 2), ROW)
        s.wire(a, i); s.label(name, a[0], a[1])
        b = (round(o[0] + 5.08, 2), ROW)
        s.wire(o, b); s.label("~{%s}" % name, b[0], b[1], side="right")


def _output_inverter(s, x_node, x):
    """Inverter 5 driven from the core node X at (x_node, ROW); output labelled Y."""
    i, o = _inv(s, 5, x, ROW, VDD, VSS)
    s.wire((x_node, ROW), i)
    s.wire(o, (round(o[0] + 7.62, 2), ROW)); s.label("Y", round(o[0] + 7.62, 2), ROW, side="right")
    return o


def cd4011b_nand(s):
    # one gate of CD4011B: TI SCHS021D (Rev. Sept. 2003), Fig. 7 "Schematic and logic diagrams for CD4011B"
    s.autoj = True
    w = s.wire
    _input_inverters(s)
    x = 96.52; xc = x + 2.54
    p3 = s.sym("Device:Q_PMOS", "P3", "", x, 40.64, mirror="x", ref_at=(x + 5.08, 38.74))
    p4 = s.sym("Device:Q_PMOS", "P4", "", x, 53.34, mirror="x", ref_at=(x + 5.08, 51.44))
    w(p3["S"], (xc, VDD)); w(p3["D"], p4["S"])   # P4 drain sits on node X (xc, ROW)
    n3 = s.sym("Device:Q_NMOS", "N3", "", x, 71.12, ref_at=(x + 5.08, 69.22))
    n4 = s.sym("Device:Q_NMOS", "N4", "", x + 15.24, 71.12, mirror="y", ref_at=(x + 17.78, 64.77))
    w((xc, ROW), n3["D"]); w(n3["D"], n4["D"])
    w(n3["S"], (xc, VSS)); w(n4["S"], (round(x + 12.7, 2), VSS))
    _stub(s, p3["G"], "~{A}"); _stub(s, p4["G"], "~{B}"); _stub(s, n3["G"], "~{A}"); _stub(s, n4["G"], "~{B}", right=True)
    o = _output_inverter(s, xc, x + 35.56)
    _rails_dd(s, o[0])
    s.text("CD4011B, one gate (after TI SCHS021D Fig. 7): buffered NAND.\\n"
           "P1/N1, P2/N2 invert A and B. P3-P4 in series, N3||N4 in parallel:\\n"
           "a NOR of ~A and ~B, so node X = A.B. P5/N5: Y = NOT(A.B).\\n"
           "Input protection (separate figure) is omitted here.", 25.4, 104.14)


def cd4001b_nor(s):
    # one gate of CD4001B: TI SCHS015C (Rev. Aug. 2003), Fig. 5 "Schematic and logic diagrams for CD4001B"
    s.autoj = True
    w = s.wire
    _input_inverters(s)
    x = 96.52; xc = x + 2.54
    p3 = s.sym("Device:Q_PMOS", "P3", "", x, 45.72, mirror="x", ref_at=(x + 5.08, 43.82))
    p4 = s.sym("Device:Q_PMOS", "P4", "", x + 15.24, 45.72, rot=180, hide_ref=True)
    s.text("P4", x + 17.78, 40.64)   # a rotated part would print its reference upside down
    w(p3["S"], (xc, VDD)); w(p4["S"], (round(x + 12.7, 2), VDD))
    w(p3["D"], p4["D"]); w(p3["D"], (xc, ROW))
    n3 = s.sym("Device:Q_NMOS", "N3", "", x, 66.04, ref_at=(x + 5.08, 64.14))
    n4 = s.sym("Device:Q_NMOS", "N4", "", x, 78.74, ref_at=(x + 5.08, 76.84))
    w((xc, ROW), n3["D"]); w(n3["S"], n4["D"]); w(n4["S"], (xc, VSS))
    _stub(s, p3["G"], "~{A}"); _stub(s, p4["G"], "~{B}", right=True); _stub(s, n3["G"], "~{A}"); _stub(s, n4["G"], "~{B}")
    o = _output_inverter(s, xc, x + 35.56)
    _rails_dd(s, o[0])
    s.text("CD4001B, one gate (after TI SCHS015C Fig. 5): buffered NOR.\\n"
           "P1/N1, P2/N2 invert A and B. P3||P4 in parallel, N3-N4 in series:\\n"
           "a NAND of ~A and ~B, so node X = A+B. P5/N5: Y = NOT(A+B).\\n"
           "Input protection (separate figure) is omitted here.", 25.4, 104.14)


def cd4000b_input_protection(s):
    # input network drawn in TI SCHS021D Fig. 7 / SCHS015C Fig. 5 ("all inputs are protected by CMOS protection network")
    s.autoj = True
    w = s.wire
    s.label("IN", 25.4, ROW); w((25.4, ROW), (35.56, ROW))
    for x, (ku, kd) in ((35.56, ("D1", "D2")), (55.88, ("D3", "D4"))):
        du = s.sym("Device:D", ku, "", x, ROW - 10.16, rot=270, ref_at=(x + 1.91, ROW - 11.43))
        dd = s.sym("Device:D", kd, "", x, ROW + 10.16, rot=270, ref_at=(x + 1.91, ROW + 8.89))
        w(du["K"], (x, VDD)); w(du["A"], (x, ROW)); w((x, ROW), dd["K"]); w(dd["A"], (x, VSS))
    r = s.sym("Device:R", "R1", "", 45.72, ROW, rot=90, ref_at=(44.45, ROW - 3.81))
    w((35.56, ROW), r["1"]); w(r["2"], (55.88, ROW))
    i, o = _inv(s, 1, 73.66, ROW, VDD, VSS)
    w((55.88, ROW), i)
    w(o, (86.36, ROW)); s.label("to logic", 86.36, ROW, side="right")
    _rails_dd(s, 76.2)
    s.text("4000B input protection (TI SCHS021D Fig. 7, SCHS015C Fig. 5).\\n"
           "Two clamp-diode pairs to VDD/VSS with a series resistor R1\\n"
           "between them, ahead of the first inverter P1/N1. No values in\\n"
           "the source. A dashed line there joining D1 and D3 is not drawn.", 25.4, 104.14)


FIGS = [
    ("families/cmos_4000b/nand_gate.kicad_sch", 160.02, 114.3, "CD4011B NAND gate (buffered)", cd4011b_nand),
    ("families/cmos_4000b/nor_gate.kicad_sch", 160.02, 114.3, "CD4001B NOR gate (buffered)", cd4001b_nor),
    ("families/cmos_4000b/input_protection.kicad_sch", 116.84, 114.3, "4000B input protection", cd4000b_input_protection),
]

NETS = {
    "families/cmos_4000b/nand_gate.kicad_sch": [
        "P1.G N1.G", "P1.D N1.D P3.G N3.G", "P2.G N2.G", "P2.D N2.D P4.G N4.G", "P3.D P4.S",
        "P4.D N3.D N4.D P5.G N5.G", "P5.D N5.D", "P1.S P2.S P3.S P5.S", "N1.S N2.S N3.S N4.S N5.S"],
    "families/cmos_4000b/nor_gate.kicad_sch": [
        "P1.G N1.G", "P1.D N1.D P3.G N3.G", "P2.G N2.G", "P2.D N2.D P4.G N4.G", "N3.S N4.D",
        "P3.D P4.D N3.D P5.G N5.G", "P5.D N5.D", "P1.S P2.S P3.S P4.S P5.S", "N1.S N2.S N4.S N5.S"],
    "families/cmos_4000b/input_protection.kicad_sch": [
        "R1.1 D1.A D2.K", "R1.2 D3.A D4.K P1.G N1.G", "P1.D N1.D", "D1.K D3.K P1.S", "D2.A D4.A N1.S"],
}


# CD4069UB, TI SCHS054E, Fig. 10. The input clamp precedes the series resistor.
def ub_inverter(s):
    s.autoj = True
    w = s.wire
    s.text("CD4069UB    /    1 of 6     +     UNBUFFERED INVERTER", 12.7, 8.89, 1.75)
    s.text("01    INPUT PROTECTION", 12.7, 16.51)
    s.text("02    SINGLE STAGE", 67.31, 16.51)
    vdd, vss = 27.94, 68.58
    for rail, y, ref in (("VDD", vdd, "#PWR01"), ("VSS", vss, "#PWR02")):
        s.sym("power:" + rail, ref, rail, 20.32, y)
        s.text(rail, 12.7, y)
        w((20.32, y), (30.48, y), (55.88, y), (78.74, y))
    y = 48.26
    s.label("A", 15.24, y)
    r = s.sym("Device:R", "R1", "", 43.18, y, rot=90, ref_at=(41.91, 44.45))
    w((15.24, y), (30.48, y), r["1"])
    w(r["2"], (55.88, y))
    for ref, x, cy, top, bottom in (
            ("D1", 30.48, 38.1, vdd, y), ("D2", 30.48, 58.42, y, vss),
            ("D3", 55.88, 38.1, vdd, y)):
        d = s.sym("Device:D", ref, "", x, cy, rot=270, ref_at=(x + 2.54, cy - 1.27))
        w((x, top), d["K"])
        w(d["A"], (x, bottom))
    a, b = _inv(s, 1, 76.2, y, vdd, vss, "PMOS", "NMOS")
    w((55.88, y), a)
    s.tout(b, "Y", 6)
    s.text("A = 0    P1 on    Y = 1                     A = 1    N1 on    Y = 0", 12.7, 81.28)


def bilateral(s):
    # RCA File 1114 Fig. 1. The auxiliary pair is shown as one ideal TG.
    s.autoj = True
    w, p = s.wire, s.P
    s.text("CD4066B    /    1 of 4     +     BILATERAL SWITCH", *p(5, 3), 1.75)
    s.text("01    COMPLEMENTARY DRIVE", *p(5, 7))
    s.text("02    SIGNAL PATH", *p(29, 7))
    u = s.g("NOT", "U1", 10, 12)
    v = s.g("NOT", "U2", 20, 12)
    s.tin(u["I"], "C")
    w(u["O"], p(15, 12), v["I"])
    s.label("C_N", *p(15, 12))
    s.tout(v["O"], "C_P")
    pp = s.sym("structures:PASS_P", "P1", "", *p(36, 14), mirror="x", ref_at=p(38, 12))
    nn = s.sym("structures:PASS_N", "N1", "", *p(36, 26), ref_at=p(38, 28))
    for end, x, name, dx in (("L", 30, "A", -3), ("R", 42, "B", 3)):
        w(pp[end], p(x, 14), p(x, 20), p(x, 26), nn[end])
        w(p(x, 20), p(x + dx, 20))
        s.label(name, *p(x + dx, 20), side="left" if dx < 0 else "right")
    for device, terminal, name, y in ((pp, "B", "VDD", 10), (pp, "G", "C_N", 18),
                                       (nn, "G", "C_P", 22), (nn, "B", "WELL", 30)):
        w(device[terminal], p(36, y))
        s.label(name, *p(36, y), side="right")
    s.text("03    N1 WELL BIAS", *p(5, 19))
    tg = s.sym("structures:TG", "TG1", "", *p(11, 25), ref_at=p(9, 27))
    s.tin(tg["A"], "A")
    s.label("C_P", *tg["EN"], side="right")
    pull = s.sym("Device:Q_NMOS", "N2", "", *p(18, 30), ref_at=p(20, 29))
    w(tg["B"], p(19, 25), pull["D"])
    s.label("WELL", *p(19, 25), side="right")
    s.tin(pull["G"], "C_N")
    w(pull["S"], p(19, 34))
    s.label("VSS", *p(19, 34), side="right")
    s.text("C = 1    A <-> B    WELL = A", *p(29, 34))
    s.text("C = 0    open        WELL = VSS", *p(29, 36))


UB = "families/cmos_4000ub/inverter.kicad_sch"
SW = "families/cmos_4000b/transmission_gate.kicad_sch"
FIGS += [(UB, 109.22, 91.44, "CD4069UB inverter", ub_inverter),
         (SW, 132.08, 101.6, "CD4066B bilateral switch", bilateral)]
NETS[UB] = ["D1.A D2.K R1.1", "R1.2 D3.A P1.G N1.G", "D1.K D3.K P1.S",
            "D2.A N1.S", "P1.D N1.D"]
NETS[SW] = ["U1.I", "U1.O U2.I P1.G N2.G", "U2.O N1.G TG1.EN",
            "P1.L N1.L TG1.A", "P1.R N1.R", "N1.B TG1.B N2.D", "N2.S", "P1.B"]

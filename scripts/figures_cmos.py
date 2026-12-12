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


FIGS = [
]

NETS = {
}

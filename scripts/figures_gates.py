"""Gate-level figures for patterns/ (unit grid: s.P(ux, uy) -> mm, 1 unit = 2.54 mm).

Each function draws one figure on a gen_sch.Sch. SPECS gives the intended behaviour of each
figure; scripts/verify_logic.py simulates KiCAD's netlist of the generated file against it.
These are textbook structures, not copies of any datasheet logic diagram.
Ported from 7400SeriesStructures (scripts/figures_gates.py) on 2026-12-12 without its figures.
When adding a figure, append its function, its FIGS entry and its SPECS entry at the end of each list.
"""
import itertools

ABCD = "ABCD"


U = 2.54
FIGS = [(rel, w * U, h * U, title, fn) for rel, w, h, title, fn in [
]]


# ------------------------------------------------------------------ specs
def comb(inputs, outputs):
    """Exhaustive truth-table check. outputs: {net: fn(env) -> 0/1}."""
    def run(sim):
        for bits in itertools.product((0, 1), repeat=len(inputs)):
            env = dict(zip(inputs, bits)); sim.apply(env)
            for o, fn in outputs.items():
                assert sim.get(o) == fn(env), (env, o, sim.get(o), fn(env))
        return 2 ** len(inputs)
    return run


SPECS = {
}


MUX = "patterns/07_data_selectors_mux_demux/tg_mux.kicad_sch"
LATCH = "patterns/05_flipflops_latches/tg_latch.kicad_sch"


def switch(s, x, y, low, ref, ctl):
    p = s.P
    tg = s.sym("structures:TG_N" if low else "structures:TG", ref, "",
               *p(x, y), ref_at=p(x - 1, y + 2.5))
    s.wire(tg["EN"], p(x, y - 4))
    s.label(ctl, *p(x, y - 4), side="right")
    return tg


def tg_mux(s):
    s.autoj = True
    p = s.P
    s.text("01   /   TWO-WAY SELECTOR", *p(4, 4), 1.75)
    for y, low, ref, data in [(12, True, "TG1", "A"), (24, False, "TG2", "B")]:
        tg = switch(s, 13, y, low, ref, "S")
        s.tin(tg["A"], data, 4)
        s.wire(tg["B"], p(21, y), p(21, 18))
    s.wire(p(21, 18), p(28, 18))
    s.label("X", *p(28, 18), side="right")
    s.text("S = 0     A <-> X", *p(23, 12))
    s.text("S = 1     B <-> X", *p(23, 24))
    s.text("Bubble = active low     /     X may also drive A or B", *p(4, 31))


def tg_latch(s):
    s.autoj = True
    p = s.P
    s.text("02   /   LEVEL-SENSITIVE D LATCH", *p(4, 4), 1.75)
    sample = switch(s, 11, 13, False, "TG1", "EN")
    hold = switch(s, 25, 25, True, "TG2", "EN")
    inv1, inv2 = s.g("NOT", "U1", 22, 13), s.g("NOT", "U2", 29, 13)
    s.tin(sample["A"], "D", 3)
    s.wire(sample["B"], p(17, 13), inv1["I"])
    s.wire(inv1["O"], inv2["I"])
    s.wire(inv2["O"], p(34, 13), p(38, 13))
    s.label("Q", *p(38, 13), side="right")
    s.wire(p(34, 13), p(34, 25), hold["B"])
    s.wire(hold["A"], p(17, 25), p(17, 13))
    s.text("EN = 1    TRACK", *p(4, 22))
    s.text("EN = 0    HOLD", *p(4, 25))
    s.text("TG1 admits D. TG2 closes the feedback path.", *p(4, 31))


def check_mux(sim):
    for s, a, b in itertools.product((0, 1), repeat=3):
        sim.apply({"S": s, "A": a, "B": b})
        assert sim.get("X") == (b if s else a), (s, a, b)
    for s, x in itertools.product((0, 1), repeat=2):
        sim.apply({"S": s, "A": None, "B": None, "X": x})
        assert sim.get("AB"[s]) == x and sim.get("BA"[s]) is None, (s, x)
    return 12


def check_latch(sim):
    sim.apply({"EN": 0, "D": 0})
    assert sim.get("Q") is None, "no stored value before first write"
    for bit in (0, 1, 0, 1):
        for en, d in ((1, 1 - bit), (1, bit), (0, bit), (0, 1 - bit), (0, bit)):
            sim.apply({"EN": en, "D": d})
            expected = d if en else bit
            assert sim.get("Q") == expected, (en, d, expected)
    return 21


FIGS += [(MUX, 37 * U, 35 * U, "Transmission-gate selector", tg_mux),
         (LATCH, 43 * U, 35 * U, "Transmission-gate D latch", tg_latch)]
SPECS.update({MUX: check_mux, LATCH: check_latch})

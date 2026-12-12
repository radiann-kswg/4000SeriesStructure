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

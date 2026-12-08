"""[v2 only: the script is v2.1 since 8 Dec 2026, use finto_reaper_legame_v21.py] Simulated REAPER for testing legame_v2_regola.lua outside REAPER (real Lua 5.4, real Python, real audio).

Reuses the simulator of finto_reaper_legame.py (v1). Usage: python finto_reaper_legame_v2.py
"""
import csv, sys
from pathlib import Path
import lupa.lua54 as lupa

sys.path.insert(0, str(Path(__file__).resolve().parent))
import finto_reaper_legame as v1

SCRIPT = v1.ICST / "reaper/legame_v2_regola.lua"
PRELUDE = v1.PRELUDIO.replace("JS: Legame variabile - regola 1c (ICST 2026)", "JS: Variable link v2 - rule 1c (ICST 2026)")
LOG = v1.PROG / "legame_v2_last_run.csv"


def run(name, val, curves=None, sel=(0.0, 40.0), answers=(), quiet=False):
    lua = lupa.LuaRuntime(unpack_returned_tuples=True)
    g = lua.globals()
    g.PY_CAMPIONI, g.PY_ESEGUI = v1.campioni, v1.esegui
    g.SEL0, g.SEL1 = sel
    g.PROGETTO = str(v1.PROG)
    g.PANNELLO_VAL = lua.table_from(val)
    g.RISPOSTE = lua.table_from(list(answers))
    lua.execute(PRELUDE)
    for p, pts in (curves or {}).items():
        v1.curva(lua, "Regole", p, pts)
    lua.execute(f"debug.getinfo = function() return {{ source = '@{SCRIPT.parent}/' }} end")
    f = lua.eval("function(src) local f, e = load(src, '@legame_v2_regola.lua') if not f then error(e) end return f end")(SCRIPT.read_text())
    f()
    print(f"===== {name}")
    if not quiet:
        print("\n".join(str(v) for v in g.CONSOLE.values()))
    rows = list(csv.DictReader(LOG.read_text().splitlines()[1:])) if LOG.exists() else []
    if LOG.exists():
        LOG.unlink()
    return rows


def summary(rows, ts=(0, 10, 20, 30, 40)):
    for r in rows:
        t = float(r["time_s"])
        if abs(t - round(t)) < 1e-6 and round(t) in ts:
            print(f"  t={r['time_s']:>6}  s={r['similarity']}  Lr={r['rule_link']}  m={r['mean_rule_link']}  L={r['link']}"
                  f"  own A {r['path_A']:>7} B {r['path_B']:>7}  ->  A {r['az_A']:>7} B {r['az_B']:>7}")


if __name__ == "__main__":
    # panel values: link, measure, share, sensitivity, path_a, path_b, (hidden)
    base = [1, 0, 0, 1, -30, 30, 0, 0, 0, 0, 0]
    moving = {4: [(0, -30), (40, -150)], 5: [(0, 30), (40, 150)]}

    r1 = run("1. agreement, sensitivity 1 (must equal v1)", base, moving)
    summary(r1)
    lua_v1, reg_v1 = v1.prova("1-v1. same case with v1", [1, 0, 0, 0, -30, 30, 0, 0, 0, 0, 0], moving)
    R_v1 = list(csv.DictReader(reg_v1[1:]))
    diff = max(abs(float(a["az_A"]) - float(b["az_A"])) + abs(float(a["az_B"]) - float(b["az_B"])) for a, b in zip(r1, R_v1))
    print("  max azimuth difference v2 (k=1) vs v1:", diff, " rows", len(r1), len(R_v1))

    v = list(base); v[3] = 0
    r0 = run("2. sensitivity 0: link constant at the mean", v, moving)
    summary(r0)
    Ls = {r["link"] for r in r0}
    print("  distinct link values:", Ls)

    v = list(base); v[3] = 3
    r3 = run("3. sensitivity 3: contrast", v, moving)
    summary(r3)

    v = list(base); v[0] = 0
    rz = run("4. link 0: must coincide with own paths", v, moving, quiet=True)
    err = max(abs(float(r["az_A"]) - float(r["path_A"])) + abs(float(r["az_B"]) - float(r["path_B"])) for r in rz)
    print("  max error with link 0:", err)

    v = list(base); v[0] = -1; v[3] = 2
    rc = run("5. contradiction, sensitivity 2", v, moving, quiet=True)
    summary(rc)

    # sensitivity automated: 0 for the first half, 3 for the second
    rk = run("6. sensitivity as a curve 0 -> 3", base, {**moving, 3: [(0, 0), (19.99, 0), (20, 3), (40, 3)]}, quiet=True)
    summary(rk, ts=(0, 10, 19, 21, 30, 40))

    v = list(base); v[2] = 1
    run("7. no paths, movement only: No, then OK", v, None, answers=[7, 1])
    r = run("8. no paths, Cancel", base, None, answers=[2])
    print("  log written:", bool(r))

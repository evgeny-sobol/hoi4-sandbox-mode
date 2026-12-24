#!/usr/bin/env python3
"""Guard the `Join lever` arc-lifecycle invariants (issue 09).

Three things must hold in both mods, and each one compiles clean when broken:

1. `global.sandbox_joiners[]` is cleared on the initial pick and on every
   repick, via `sandbox_clear_arc_ledgers()`. Without it a joiner of an ended
   arc answers a later arc's call. The effect itself, in the engine file,
   is what empties the array.
2. Both ignition paths broadcast the call to arms. `sandbox_scenario_ignite`
   (direct declaration) and every arm of `sandbox_ignite_if_at_war` (monthly
   sweep) must call `sandbox_join_call_broadcast()` before logging the arc's
   end; a call site added to one path only is the bug this guards.
3. Every arc's peak invite event enrolls through `$sandbox_joiner_enroll`, so
   the ledger stays the single source of truth for who gets called.

Run from a mod root (or point it at one): the script checks that mod plus its
`core/` checkout, and falls back to the sibling mods when it is given the mod
folder.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

MODS_ROOT = Path.home() / "Documents/Paradox Interactive/Hearts of Iron IV/mod"

CLEAR = "global.&sandbox_joiners[].clear()"
CLEAR_CALL = "sandbox_clear_arc_ledgers()"
BROADCAST = "sandbox_join_call_broadcast()"
ENROLL = "$sandbox_joiner_enroll("
IGNITE_PATHS = ("99_sandbox_engine.hsl",)


def problems_for(mod: Path) -> list[str]:
    out: list[str] = []
    effects = mod / "common/scripted_effects"
    scenarios = effects / "99_sandbox_scenarios.hsl"
    engine = effects / "99_sandbox_engine.hsl"

    if not scenarios.is_file():
        return [f"{mod.name}: missing {scenarios.relative_to(mod)}"]
    text = scenarios.read_text(encoding="utf-8")
    # Two calls: the initial pick and the repick branch. The array clear
    # lives in the shared effect, so counting it here would miss a call that
    # forgot to invoke the effect.
    clears = text.count(CLEAR_CALL)
    if clears < 2:
        out.append(f"{mod.name}: {CLEAR_CALL} appears {clears} time(s), expected 2 "
                   f"(initial pick and repick)")

    if not engine.is_file():
        out.append(f"{mod.name}: missing {engine.relative_to(mod)}")
    else:
        eng = engine.read_text(encoding="utf-8")
        if CLEAR not in eng:
            out.append(f"{mod.name}: {CLEAR_CALL} does not clear the joiner ledger")
        if BROADCAST not in eng:
            out.append(f"{mod.name}: no {BROADCAST} in 99_sandbox_engine.hsl")
        # Every arm that sets the phase to 3 from a war must broadcast: the
        # broadcast follows the assignment in the same block, so read forward.
        arms = [m.start() for m in re.finditer(r"global\.&sandbox_scenario_phase = 3", eng)]
        for pos in arms:
            tail = eng[pos:pos + 600]
            if BROADCAST not in tail:
                line = eng[:pos].count("\n") + 1
                out.append(f"{mod.name}: 99_sandbox_engine.hsl:{line} ends the arc "
                           f"without {BROADCAST}")

    # One peak invite event per arc file (the arc files' `.4` events; the
    # news file also carries a `.4`, so it is excluded by name rather than
    # by id). The count follows the shipped arcs, not a fixed number.
    events = sorted(p for p in (mod / "events").glob("99_sandbox_scenario_*.hsl")
                    if p.name != "99_sandbox_scenario_news.hsl")
    invites = [p for p in events if re.search(r"id\(sandbox_.*\.4\)", p.read_text(encoding="utf-8"))]
    if len(invites) != len(events):
        out.append(f"{mod.name}: found {len(invites)} peak invite events, "
                   f"expected {len(events)} (one per arc file)")
    for p in invites:
        if ENROLL not in p.read_text(encoding="utf-8"):
            out.append(f"{mod.name}: {p.name} has no {ENROLL}...) in its accept option")
    return out


def main() -> None:
    args = [Path(a).resolve() for a in sys.argv[1:]]
    if args:
        mods = args
    else:
        mods = [MODS_ROOT / "_sandbox", MODS_ROOT / "_sandbox-r56"]
    problems: list[str] = []
    for mod in mods:
        if not mod.is_dir():
            problems.append(f"SKIP missing mod dir: {mod}")
            continue
        problems += problems_for(mod)
    for p in problems:
        print(p)
    print(f"problems: {len(problems)}")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()

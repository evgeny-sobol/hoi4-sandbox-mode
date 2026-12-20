# 51 - The pick offers arcs whose targets are already gone

Status: resolved
Type: bug
Blocked by: none

## Problem

Both mods. The generated `gen_<arc>_eligible()` checks that the aggressor
exists, is run by the AI, owns the DLC, has an open path and is not at war with
a declared target. It does not check that the targets still exist. Such an arc
is drawn, derails on the next monthly tick, and is then spent for the session.

Evidence, vanilla session of 2026-12-20:

| Picked     | Arc                       | Targets         | Gone since             | Derailed                  |
|------------|---------------------------|-----------------|------------------------|---------------------------|
| 1942-01-01 | 10 `habsburg_restoration` | AUS             | 1938-03-10             | 1942-02-01 `targets_gone` |
| 1942-02-01 | 8 `sanation_revanchism`   | LIT, LAT, EST   | 1938-07-04, 1939-06-19 | 1942-03-01 `targets_gone` |

## What to build

An arc is not eligible when the target derail of any of its variants would fire
at once: every declared target of that variant is gone, is a subject of the
aggressor, or is in the aggressor's faction. This is the same test that logs
`targets_gone` and `targets_neutralized`.

Decision: the test covers every variant, like the war test of issue 04. The
variant is rolled after the arc is drawn, so only this form guarantees that the
rolled variant is playable. One living target per variant is enough.

As for the other gates, a skipped arc is not marked derailed, so a later repick
tests it again. A pinned session is unaffected.

## Acceptance criteria

- [x] With AUS annexed, arc 10 is not drawn; with LIT, LAT and EST gone, arc 8 is not drawn.
- [x] A variant whose targets are all subjects or faction members of the aggressor also keeps the arc out.
- [x] No wired arc of either mod drops out of the pool on 1936-01-01 because of this test.
- [x] A skip is logged, and the log line tells this reason apart from a closed path.
- [x] The rule is generated from the specs in core, has a unit test, and both mods are regenerated.
- [x] `docs/gdd/Scenarios.md` lists the test with the other pool gates in both mods.
- [x] Both mods compile with zero errors and `build_scenario_catalog.py --check` is in sync.

## Answer

Changes:

- `core/common/macros.hml`: new `sandbox_count_dead_target(agg, target)` is the
  one definition of a dead target (gone, subject of the aggressor, or in its
  faction). The four `sandbox_check_targets_derail*` arms now count with it.
  Their behavior is the same: all gone logs `targets_gone`, otherwise all dead
  logs `targets_neutralized`.
- `build_scenario_catalog.py`: every `gen_<arc>_scenario_eligible()` counts the
  dead targets of each variant. If all targets of any variant are dead it logs
  `sc_skip_targets <arc>` instead of adding the arc. The test sits after the
  closed path and `skip_if` branch, so those are unchanged and an arc logs at
  most one skip line.
- Both mods regenerated; `docs/gdd/Scenarios.md` lists the gate and the new
  telemetry event.
- Unit tests run the generated gate against a fake world: one fully dead variant
  keeps the arc out, one living target per variant is enough, subjects and
  faction members count as dead, the skip line, and no second skip line behind
  `skip_if`.

Checked:

- Both mods compile with exit 0 and no errors. Every compiled gate and derail arm
  of the 40 wired arcs (81 variants) was parsed and matched to its spec: target
  scope, aggressor argument, OR inside `limit`, count per variant.
- Builder tests 105/105; `--check` in sync (19 and 23 specs); sync drift 0.
- 1936-01-01, static, from the start data (country and state history and
  `on_startup`, workshop over game files for Rt56): every target of every wired
  variant owns a state and is neither a subject nor a faction member of its
  aggressor. No arc drops out. Non-default game rules that fragment or rename a
  country at start were not counted; the gate applies to them as written.
- `.scratch/scripts/check_acceptance_static.py` fails in the working trees,
  because it runs the tools of the mod's `core/` checkout, which is still on the
  old pin. On temporary copies with the current core in `core/` it reports
  `problems: 0` for both mods. The other guards are unchanged.

Not seen in a game session: no `sc_skip_targets` line has been seen in a log and
no repick was run in the game.

Consequence of testing every variant: an arc with a one-target variant leaves the
pool as soon as that country is dead, even if its other variant is playable. Arc
10 is out once Austria is annexed; in Rt56, arc 8 is out once Lithuania is.

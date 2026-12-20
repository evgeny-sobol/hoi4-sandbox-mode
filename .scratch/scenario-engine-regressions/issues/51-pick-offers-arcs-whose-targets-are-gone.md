# 51 - The pick offers arcs whose targets are already gone

Status: ready-for-agent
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

- [ ] With AUS annexed, arc 10 is not drawn; with LIT, LAT and EST gone, arc 8 is not drawn.
- [ ] A variant whose targets are all subjects or faction members of the aggressor also keeps the arc out.
- [ ] No wired arc of either mod drops out of the pool on 1936-01-01 because of this test.
- [ ] A skip is logged, and the log line tells this reason apart from a closed path.
- [ ] The rule is generated from the specs in core, has a unit test, and both mods are regenerated.
- [ ] `docs/gdd/Scenarios.md` lists the test with the other pool gates in both mods.
- [ ] Both mods compile with zero errors and `build_scenario_catalog.py --check` is in sync.

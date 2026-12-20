# 52 - The pick offers arcs whose aggressor has capitulated

Status: ready-for-agent
Type: bug
Blocked by: none

## Problem

Both mods. The generated `gen_<arc>_eligible()` checks that the aggressor
exists, is run by the AI, has an open path, is not at war with a declared target
and still has a living target (issue 51). It does not check whether the
aggressor has capitulated. The derail does check it, right after the existence
test, so such an arc is drawn, derails on the next monthly tick with
`<tag>_capitulated`, and is then spent for the session.

Evidence, vanilla session of 2026-12-20 (run to mid-1950):

| Picked     | Arc                    | Aggressor at the pick                      | Derailed                     |
|------------|------------------------|--------------------------------------------|------------------------------|
| 1943-03-01 | 9 `balkan_dominance`   | ROM at war with GER, `sc_power div=3 fab=3` | 1943-04-01 `rom_capitulated` |

The next repick, 1943-04-01, found no eligible arc (`none_eligible`), so no arc
ran for the rest of the session.

## What to build

An arc is not eligible while its aggressor has capitulated. This is the same
test that the derail uses for `<tag>_capitulated`, so the two cannot disagree.

As for the other gates, a skipped arc is not marked derailed, so a later repick
tests it again. A pinned session is unaffected.

## Acceptance criteria

- [ ] An arc whose aggressor has capitulated is not drawn, at the initial pick or at a repick.
- [ ] The gate and the derail use one definition of a capitulated aggressor.
- [ ] A skip is logged, and the log line tells this reason apart from a closed path and from dead targets.
- [ ] No wired arc of either mod drops out of the pool on 1936-01-01 because of this test.
- [ ] Both mods regenerate in sync with their specs, the core tests pass, and both compile with zero errors.

# 70 - A side of a multi-sided civil war is rerolled while it still fights

Status: ready-for-agent
Type: bug
Blocked by: none

## Problem

`on_civil_war_end` runs `reset_honor_for_new_ruler()`: a new Honor, a new Tyranny and a new personal rival for the
winner (`docs/gdd/Honor System.md`, "Leader change"). In a civil war with more than two sides the engine fires the hook
for every side that is left, each time one side is removed. The mod then treats all of them as winners, although they
still fight each other.

Vanilla run to 1941-01-01, the Spanish Civil War (`honor_civil_war` lines):

| Date       | Removed | Rerolled                                               | War over |
|------------|---------|--------------------------------------------------------|----------|
| 1939-08-15 | D01     | D02 -68 -> -78, SPR -39.25 -> -58, D03 82.50 -> -41    | no       |
| 1939-11-30 | SPR     | D02 -77.25 -> 97, D03 -40.25 -> 11                     | no       |
| 1940-01-09 | D03     | D02 97 -> -57                                          | yes      |

Older Rt56 logs show the same (three sides rerolled on 1939-06-03, two on 1940-01-24, one on 1940-03-06).

## Decision (user, 2026-12-24)

Honor, Tyranny and the personal rival are rerolled only for a side that has no opponent left in the civil war.

## Facts

- In a two-sided war the war with the loser is already gone when the hook runs: POL (1937-05-08) and HUN / D05
  (1938-06-26) logged `cw_count 1->0` from the recount inside `on_civil_war_end`, before `cw_end`.
- `has_civil_war` alone is no test: a country keeps `civil_war_target` after the war, so it can be true at peace.
- `sandbox_in_engine_civil_war()` asks for a live enemy that is the other side, which is the question here.

## Acceptance criteria

- [ ] A side that still fights another side of the same civil war keeps its Honor, Tyranny and personal rival when a
      third side is removed.
- [ ] The last side left is rerolled once, as now. A two-sided war behaves as before, whichever side wins.
- [ ] The treaty release, the recount, the `cw_end` line and the human backing menu still run for every side.
- [ ] The GDD (Honor System, Tyranny System, both mods) and the changelog describe the rule; both mods compile; the
      static checks report no problems.
- [ ] Game run: a Spanish side is removed while others fight on, and no `honor_civil_war` line follows for them.

## Comments

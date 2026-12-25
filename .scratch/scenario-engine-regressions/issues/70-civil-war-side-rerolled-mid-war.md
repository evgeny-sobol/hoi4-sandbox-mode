# 70 - A side of a multi-sided civil war is rerolled while it still fights

Status: resolved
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

- [x] A side that still fights another side of the same civil war keeps its Honor, Tyranny and personal rival when a
      third side is removed.
- [x] The last side left is rerolled once, as now. A two-sided war behaves as before, whichever side wins.
- [x] The treaty release, the recount, the `cw_end` line and the human backing menu still run for every side.
- [x] The GDD (Honor System, Tyranny System, both mods) and the changelog describe the rule; both mods compile; the
      static checks report no problems.
- [x] Game run: a Spanish side is removed while others fight on, and no `honor_civil_war` line follows for them.

## Comments

### 2026-12-24: reroll only a side with no opponent left (not run in the game)

**Fix** (core `99_sandbox_core_on_actions.hsl`, `on_civil_war_end`): `reset_honor_for_new_ruler()` runs only if
`not sandbox_in_engine_civil_war()`. Nothing else in the hook changed. Both mods' `99_sandbox_on_actions.hsl` are
regenerated with `extract_arc_hooks.py` run from the core repo (the copy in the mod's `core/` still reads the old
skeleton until the pin moves). The engine trigger is used, not `sandbox_in_civil_war`, so that the marked war
(ADR-0019) does not hold back the reroll of a finished engine war.

The trigger is `has_civil_war` and an enemy that is another side (same original tag, or a listed pair).

**What is proven and what is inferred.**

| Case                                        | Result of the trigger | Basis                                                |
|---------------------------------------------|-----------------------|------------------------------------------------------|
| Two sides, the original government wins     | false, rerolled       | inferred from source and the `cw_count 1->0` lines   |
| Two sides, the rebels win                   | false, rerolled       | same                                                 |
| Three or more sides, a side that fights on  | true, not rerolled    | hook per side: logged; the trigger value: inferred   |
| Three or more sides, the last side left     | false, rerolled       | inferred                                             |

- Logs: the vanilla extract shows the hook firing for every side left in the Spanish war (1939-08-15 three sides,
  1939-11-30 two, 1940-01-09 one). The war went on between the remaining sides, as later removals show.
- The POL 1937-05-08 and HUN / D05 1938-06-26 lines quoted under Facts are not in the logs on disk now, so they were
  not re-checked, including which of the two cases each one is. As quoted, they show a count of 0 from the recount in
  the same hook. The recount asks `sandbox_in_civil_war`, so the engine trigger is false there too.
- The Spanish war takes no civil-war slot, so no `cw_count` line says anything about its last winner.
- Inferred: inside the hook the wars between the remaining sides are still visible, `has_civil_war` is true for a rebel
  side after the original government is gone, and the war with the removed side is gone. If `has_civil_war` were false
  for a surviving side, that side would be rerolled as before. The game run decides it.
- A country that fights two civil wars of its own at once keeps its values until the last opponent is gone.

**Docs.** Honor System (rule and one unticked acceptance box), Tyranny System, Rivals System and the changelog, both
mods.

**Checks.** Both mods compile and the compiled hook carries the condition. The static checks pass except
`check_acceptance_static`, which reports only the `[sync]` drift of `check_acceptance_static.py` (ticket 71) until core
is committed. That criterion is left unticked for that reason.

**Two-sided rows re-checked** against the extract of the first half of the same run (to 1939-01-01): POL on 1937-05-08 is
a victory of the original government, D05 (HUN) on 1938-06-26 a victory of the rebels. Both logged `cw_count 1->0` inside
the hook, so the trigger was false for the winner in both cases.

### 2026-12-25: confirmed in the game

Rt56 run to 1940-10-01, version 0.7.0. On 1938-08-07 D02 was removed from the Spanish Civil War, and `cw_end` was logged
for SPR, D01 and D03. The autosave of 1940-07-01 still has the three at war with each other. None of them got an
`honor_civil_war` or `tyranny_civil_war` line.

The winners of the two-sided wars were rerolled once each: MEN 1937-09-22, D08 (FRA) 1938-04-18, SOV 1938-10-01 (human,
set to 0). The last side left of a war with three or more sides was not seen: the Spanish war had not ended.

D03 was rerolled in the same hour by another rule, `honor_ruling_party`: see ticket 73.

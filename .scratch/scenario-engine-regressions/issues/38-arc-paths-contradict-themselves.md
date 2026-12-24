# 38 - Three arc variants have a contradictory path

Status: resolved
Type: bug
Blocked by: none

## Problem

In three variants the path is contradictory (see `CONTEXT.md`): its last focus
needs a fork that is mutually exclusive with an earlier key focus. The last
focus is the peak gate, so the peak of these variants always waits for the
fallback (`peak_at_month + 12`).

Found by static analysis of the focus trees in `_sandbox`; no game run.

| Arc                | Variant | Unreachable last focus               | Needs                                | Which excludes                          |
|--------------------|---------|--------------------------------------|--------------------------------------|-----------------------------------------|
| 13 TUR (Ottoman)   | a       | `TUR_secure_the_iraqi_oil`           | `TUR_reconfigure_our_foreign_policy` | `TUR_pivot_to_the_past`                 |
| 17 SOV (Romanov)   | a       | `SOV_restore_the_old_eastern_empire` | `SOV_dismantle_the_zemsky_sobor`     | `SOV_romanov_reconstruction`            |
| 19 ENG (communist) | b       | `ENG_crush_the_dream`                | `ENG_follow_moscow`                  | `ENG_the_british_communist_alternative` |

"Needs" is a direct or indirect prerequisite.

## Decisions

- Drop the unreachable last focus from each of the three paths.

| Arc    | New last focus                          |
|--------|-----------------------------------------|
| 13 (a) | `TUR_reclaim_macedonia`                 |
| 17 (a) | `SOV_romanov_reconstruction`            |
| 19 (b) | `ENG_the_british_communist_alternative` |

- Targets do not change. No other reachable war focus aims at them; the refused
  peak ultimatum already gives the casus belli against Iraq, Canada, the USA.
- Accepted cost: the peak may come earlier, and the aggressor no longer gets
  the dropped focus.
- The builder rejects a contradictory path in `--check`: a path where no legal
  choice of focuses contains every key focus. Prerequisites are AND across
  `prerequisite` blocks and OR inside one.

## Acceptance

- [x] The three specs drop the focus above; `notes` and header comments match.
- [x] `build_scenario_catalog.py --check` fails on a contradictory path, with a
      test.
- [x] Generated catalog, boosts, telemetry splices, focus graphs and
      `docs/gdd/` are rebuilt; the two mods compile.
- [x] `_sandbox-r56` is checked for the same three variants and for others.

## Notes

- The builder lives in `core/tools/`: change `sandbox-mod-core` first, then
  sync both mods.
- Related: ticket 37 (the pick ignores a closed path).

## Answer

- The three vanilla specs dropped their last focus, as decided.
- The builder now runs an exact search over the compiled tree (backtracking
  over the OR blocks) for every variant, in build and in `--check`.
- The new check found four contradictory arcs in `_sandbox-r56`. Only the SOV
  one is among the three above; TUR and ENG are not contradictory in Rt56.
  The user decided the other three on 2026-12-19:

| Rt56 arc | Change                                                                |
|----------|-----------------------------------------------------------------------|
| 18 GER   | drop `GER_found_the_new_german_state`, keep the interim government    |
| 19 SOV   | drop `SOV_restore_the_old_eastern_empire`, as in vanilla              |
| 20 FRA   | replace `FRA_work_with_the_cgt` with `FRA_pcf_sfio_coalition`         |
| 22 SAU   | drop `SAU_crush_the_golden_square` from variant b                     |

- Boosts follow the shorter paths, so many focuses lost their scenario boost and
  `sc_focus` line. Arc 13 variant a lost the most: the Iraqi oil focus pulled in
  the whole foreign policy branch that excludes the pivot.
- The graphs in `docs/gdd/National Focuses/` are exports of the game trees and
  do not depend on the specs, so they are unchanged.

## Verification

Static only; nothing was run in the game.

- Builder tests 91/91; `--check` in sync for both mods.
- Both mods compile with no errors. `_sandbox-r56` compiles against the Road to
  56 workshop root.
- `.scratch/scripts/check_*.py` results are the same as in ticket 37.

## Comments

2026-12-19, correction to the question about Rt56 arc 18: the flag that leads to
the new German state is also set by the Canaris route decision
`GER_sideline_goerdeler_decision`, not only by `new_ger.29` and a civil war
decision. On that route the interim government is out. See ticket 43.


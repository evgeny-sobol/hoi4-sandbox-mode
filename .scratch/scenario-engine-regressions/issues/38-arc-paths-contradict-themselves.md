# 38 - Three arc variants have a contradictory path

Status: ready-for-agent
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

- [ ] The three specs drop the focus above; `notes` and header comments match.
- [ ] `build_scenario_catalog.py --check` fails on a contradictory path, with a
      test.
- [ ] Generated catalog, boosts, telemetry splices, focus graphs and
      `docs/gdd/` are rebuilt; the two mods compile.
- [ ] `_sandbox-r56` is checked for the same three variants and for others.

## Notes

- The builder lives in `core/tools/`: change `sandbox-mod-core` first, then
  sync both mods.
- Related: ticket 37 (the pick ignores a closed path).

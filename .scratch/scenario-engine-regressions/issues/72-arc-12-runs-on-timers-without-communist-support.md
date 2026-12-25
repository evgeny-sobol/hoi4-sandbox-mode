# 72 - Arc 12 runs on timers in a USA without communist support

Status: ready-for-agent
Type: bug
Blocked by: none

## Problem

The key focus `USA_end_monarchism` of arc 12 (`communist_america`) needs `communism > 0.3`, in Rt56 and in vanilla. The
spec has no hold gate: its notes say communist support builds while the New Deal trunk runs. When support does not
build, the key focuses stay shut and the arc runs on the clock alone. The crisis fires, and the peak comes through the
fallback, so a democratic USA sends the ultimatums.

The closed-path test (ticket 37) does not see this: it reads focuses, not party support.

## Evidence

Rt56 run, 1936 to 1940-10-01, version 0.7.0:

- 1939-03-01: `sc_repick communist_america`, variant a (ENG, FRA). The USA had already taken the trunk up to
  `USA_reach_out_to_the_ware_group`, or took it without a log line: the arc has no `sc_focus` line of the USA.
- 1940-07-01: `sc_phase crises`, `sc_crisis communist_america_crisis`. The autosave of that day shows a democratic
  government, democratic 59.8%, fascism 17.2%, communism 1.5%. `USA_end_monarchism` is not completed.
- The peak is due by the fallback at arc month 44, November 1942 at the latest.

## Decision (user, 2026-12-25)

The arc clock stands still until communist support in the USA reaches the 30% that `USA_end_monarchism` asks for. If
that does not happen for a long time, the arc is parked and the director picks another one.

## Notes

- The `hold_*` set of the arc spec does this for a government (`hold_ideology`), not for party support. The builder
  (`core/tools/build_scenario_catalog.py`) needs a support variant of the hold, so the change starts in core.
- The length of the hold is not decided. The specs in use have 30 to 48 months, 30 most often: use 30 unless the user
  says otherwise.
- The spec notes and the header comment say "No hold gate"; correct them in both mods.

## Acceptance criteria

- [ ] While `communism` in the USA is not above 0.3, arc 12 does not advance its clock, and no crisis or ultimatum
      fires.
- [ ] After the hold limit the arc is parked with its own logged reason, and the repick runs as after any derail.
- [ ] Arcs with a `hold_ideology` gate and arcs without a hold behave as before.
- [ ] Both mods: spec, generated files, GDD and changelog are updated; both compile; the static checks report no
      problems.
- [ ] Game run: a USA below 30% holds the arc, and the log shows it parked or advancing after the threshold.

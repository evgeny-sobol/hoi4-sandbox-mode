# 19 - Civil-war upkeep stops when HAI is annexed (both mods)

Status: resolved
Type: bug
Blocked by: none

## Problem

The mod runs its global upkeep from one country, HAI. `on_weekly` and
`on_monthly` fire only for countries that exist, so once HAI is annexed, every
step that checks `tag(HAI)` stops for the rest of the session. The monthly
scenario tick already has a fallback chain (HAI, then GER, SOV, JAP, ITA, ENG,
USA, then the per-mod `sandbox_arc_tick_hosts()`); the civil-war steps do not.

What stops today:

- The monthly cooldown tick. A cooldown above 0 at that moment never runs out,
  so the AI starts no event/mission civil war again for the rest of the session.
  With the cooldown at 0, the same lock follows the next non-zero roll.
- The weekly recount and its `cw_pulse` line. The count stays mostly right,
  because a civil-war declaration and a civil-war end also recount.
- Civil-war backing: the weekly sweep (enrol new wars, prune ended ones) and
  the monthly equipment grant.
- The clock of a protracted civil war (ticket 18, ADR-0016). It reads
  `HAI.months_elapsed`, which stops when HAI's `on_monthly` stops, so no war
  becomes protracted any more.

Found by reading the code after ticket 18. Not seen in a session log.

Two related defects in the same chain:

- The `else` branch of the monthly chain is reached by every country that is not
  the host, so `sandbox_arc_tick_hosts()` runs in every country every month. It
  is `pass` in both mods today, so nothing happens yet.
- `docs/gdd/Scenarios.md` in `_sandbox-r56` says the Rt56 tail of the chain is
  FRA then HUN, and the core on_actions comment says the same, but
  `sandbox_arc_tick_hosts()` in `_sandbox-r56` is `pass`. The FRA and HUN
  branches were removed in `_sandbox-r56` commit `06837ed` (scenario ticket 08,
  2026-11-25), whose message does not mention them.

## What to build

The global upkeep keeps running while any country of the host chain exists.

- One shared notion of "the host": HAI while it exists, else the first existing
  country of the chain. The weekly civil-war steps (recount, backing sweep,
  `cw_pulse`) and the monthly steps (cooldown tick, backing grant, scenario
  tick) all run in the host, once per week or month.
- The per-mod tail runs only when no core host exists, and runs in one country,
  not in every country.
- Restore the Rt56 tail: FRA, then HUN, as `docs/gdd/Scenarios.md` describes
  (decided by the user on 2026-12-21). The docs stay as they are.
- The protracted-war clock reads a global month counter that the host advances
  once a month, not `HAI.months_elapsed`. In an existing save the counter must
  continue from HAI's `months_elapsed`, so the start months already stored by
  ticket 18 stay comparable.

## Acceptance criteria

- [x] With HAI annexed, the cooldown still counts down once a month, and `cw_pulse` still appears once a week, written by the next host of the chain. (not seen in game)
- [x] With HAI annexed, civil-war backing still enrols, prunes and sends equipment. (not seen in game)
- [x] With HAI annexed, a counted civil war still becomes protracted 12 host months after it was first seen. (not seen in game)
- [x] No step runs twice in one week or month, also in the month HAI disappears. (not seen in game)
- [x] While HAI exists, the log and the behaviour are unchanged: same lines, same tags, same months. (not seen in game)
- [x] A save made before this change keeps the start months it holds: no war becomes protracted early or late after loading. (not seen in game)
- [x] `sandbox_arc_tick_hosts()` runs in at most one country per month, and only when no core host exists. (not seen in game)
- [x] In `_sandbox-r56`, with no core host left, FRA hosts the upkeep, and HUN once FRA is gone too, as `docs/gdd/Scenarios.md` says. (not seen in game)
- [x] `docs/gdd/Civil Wars.md` (HAI in the backing, cooldown and log sections, and the ticket 18 implementation notes) and `docs/gdd/Scenarios.md` "Monthly host chain" describe the host in both mods; the core on_actions comment matches. (not seen in game)
- [x] Core is in sync in both mods, and both compile with zero errors.

## Answer

Implemented, not committed.

What changed:

- Core `99_sandbox_scripted_triggers.hsl`: `sandbox_is_host` is true in exactly
  one country: HAI, else the next existing one of GER, SOV, JAP, ITA, ENG, USA,
  else the mod's tail.
- Core `99_sandbox_engine.hsl`: `sandbox_host_weekly()` (recount, backing sweep,
  `cw_pulse`) and `sandbox_host_monthly()` (month counter, cooldown tick, backing
  grant, scenario tick). The on_actions skeleton calls only these two.
- `global.sandbox_host_months` is the protracted-war clock, seeded from
  `HAI.months_elapsed` when first read.
- `sandbox_arc_tick_hosts` is now a per-mod scripted trigger in
  `99_sandbox_scenario_triggers.hsl` (vanilla `always(no)`, Rt56 FRA then HUN),
  not an effect. A trigger is what lets the tail be one country for the weekly
  and the monthly steps alike. `tools/extract_arc_hooks.py` checks for it, and
  both mods' on_actions and arc hooks are regenerated.
- `docs/gdd/Civil Wars.md` and `docs/gdd/Scenarios.md` in both mods.

Running a step once across a host change: the host that ran a step is stored with
`global.num_days`. The same host always runs. A different one stays idle until
7 days (weekly) or 31 days (monthly) have passed. 31 rather than 28 so that no
calendar month holds two runs. The price: at a host change one week or month may
pass without the step, so a war can turn protracted a month later.

Old save: with HAI alive the counter equals HAI's months. With HAI already
annexed it continues from HAI's frozen value and does not count the host month
that seeds it.

Checked:

- Both mods compile with zero errors; core drifted=0; fuse guards (141 / 241
  sites); catalog `--check` (19 / 23 specs); builder tests 108/108; static
  acceptance on a temporary copy with the new core: 0 problems.
- Compiled output against the pre-change snapshot: seven files differ per mod
  (on_actions, arc hooks, engine, scenarios, scripted effects and the two trigger
  files).
- The compiled host chain was run in a day-by-day interpreter: HAI alive (same
  events as the old compiled output), each host annexed in turn, every host gone,
  an old save with a protracted entry, HAI released again, 1960 weekly and 5103
  monthly handover combinations (no step twice in a week or calendar month, never
  two months in a row without one).

Not seen in game. Assumed engine behaviour: `has_variable` on a global variable,
`tag = var:...` against an annexed country, and `global.num_days`.

How to check in game: play any country but HAI, open the console and run
`annex HAI`. `cw_pulse` lines should keep coming once a week with the tag GER
(one week may be missing), `cool=` in them should drop by 1 a month, and a
counted civil war should still log `cw_protracted` 12 months after its
`cw_count` rise. No `cw_pulse` with the tag HAI may follow.

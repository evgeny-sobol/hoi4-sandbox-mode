# 19 - Civil-war upkeep stops when HAI is annexed (both mods)

Status: ready-for-agent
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

- [ ] With HAI annexed, the cooldown still counts down once a month, and `cw_pulse` still appears once a week, written by the next host of the chain.
- [ ] With HAI annexed, civil-war backing still enrols, prunes and sends equipment.
- [ ] With HAI annexed, a counted civil war still becomes protracted 12 host months after it was first seen.
- [ ] No step runs twice in one week or month, also in the month HAI disappears.
- [ ] While HAI exists, the log and the behaviour are unchanged: same lines, same tags, same months.
- [ ] A save made before this change keeps the start months it holds: no war becomes protracted early or late after loading.
- [ ] `sandbox_arc_tick_hosts()` runs in at most one country per month, and only when no core host exists.
- [ ] In `_sandbox-r56`, with no core host left, FRA hosts the upkeep, and HUN once FRA is gone too, as `docs/gdd/Scenarios.md` says.
- [ ] `docs/gdd/Civil Wars.md` (HAI in the backing, cooldown and log sections, and the ticket 18 implementation notes) and `docs/gdd/Scenarios.md` "Monthly host chain" describe the host in both mods; the core on_actions comment matches.
- [ ] Core is in sync in both mods, and both compile with zero errors.

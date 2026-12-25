# 74 - Leaving a faction whose leader started the war costs 30 Honor

Status: ready-for-human
Type: balance
Blocked by: none

## Problem

A member that leaves a faction pays 30 Honor when the leader has any war (`FROM->has_war()`), 10 otherwise. The test does
not ask who started the war. A member that walks out because its leader attacked somebody pays as much as one that
deserts a leader under attack.

The monthly check for ignored calls draws that line already: a war the ally started costs nothing
(`docs/gdd/Honor System.md`, "Only defensive wars count").

## Evidence

Rt56 run, version 0.7.0, the Nordic Council led by DEN:

| Time             | Event                                                                      |
|------------------|----------------------------------------------------------------------------|
| 1940-04-28 22:00 | DEN declares war on SWE                                                    |
| 1940-04-29 02:00 | NOR, FIN and their subjects D10, D11 leave the faction (`booked_war`)      |
| 1940-04-29 03:00 | NOR -7.82 -> -37.82, FIN 0.35 -> -29.65; D10 and D11 skipped as subjects   |
| 1940-05-03       | DEN declares war on FIN                                                    |

**Inferred, not proven:** NOR and FIN left because they refused the call to arms. The log does not show the reason.

## Decision (user, 2026-12-25)

If the leader is only in wars it started itself, leaving costs 10, as in peace. If anybody attacked the leader and that
war goes on, it stays 30.

## Notes

- `sandbox_attackers[]` holds the countries that declared war on a country (`sandbox_remember_attack()`), and
  `has_defensive_war_with` alone also counts a joiner of the defending side. The ignored-call check uses both; use the
  same test here.
- The charge is chosen at the call and booked for the event an hour later; the choice stays at the call.
- A leader that joined somebody else's war was neither attacked nor the one who started it. The decision does not cover
  this case; keep 30 for it and say so in the GDD.

## Acceptance criteria

- [ ] Leader only in wars it started: a member that walks out is charged 10, and the log tells this case from peace.
- [x] Leader attacked by a country it still fights: 30, also when it runs a war of its own at the same time.
- [x] Every exemption in the GDD tables still wins over the charge.
- [x] GDD and changelog are updated in both mods; both compile; the static checks report no problems.
- [ ] Game run: a walk-out from an attacking leader logs the lower charge.

## Comments

### 2026-12-25: fix

At the call, `on_leave_faction` sets `probe_war`: 0 the leader is at peace, 1 at war, 2 only in wars it started. The
booking stores it in `sandbox_exit_war`; the event charges -30 for 1 and -10 for 2 (`honor_leave_faction_own_war`) and
for 0 (`honor_leave_faction_peace`). The probe writes `branch=booked_own_war` for 2.

The test (`sandbox_only_own_war`): the leader is in no defensive war, in no civil war of its own, and at least one
present enemy records it in `sandbox_attackers[]`.

- "Every enemy records the leader" was not used: a country that joins the defender has no record, so GER attacking POL
  with ENG joining would cost -30.
- A leader in its own civil war keeps -30 because the test asks `not sandbox_in_civil_war()`, which covers an engine
  civil war, the listed pairs (ADR-0018) and the war the mod marks itself (ADR-0019). The decision does not cover it.
- The test cannot tell apart: an own war plus a joined ally's attack (-10); an own target annexed while its allies fight
  on (-30); an ally's attack on a country the leader made peace with since the last weekly pass (-10).
- No localisation or tooltip states the rule, so none changed.
- `common/macros.hml` has no list of event names; the list is in the Honor GDD. `honor_party_reroll` and
  `honor_party_skip` of ticket 73 were missing from it and were added.

Proven and inferred:

| Claim                                                                            | State    | Basis                                                                       |
|----------------------------------------------------------------------------------|----------|-----------------------------------------------------------------------------|
| -10 for an own war is reached only with no defensive war, no civil war, a record | proven   | compiled `sandbox_only_own_war` of both mods                                |
| The log tells the three cases apart, at the call and at the charge               | proven   | compiled script: `booked_own_war`, `honor_leave_faction_own_war`            |
| Every exemption wins over the new charge                                         | proven   | compiled script: the branches sit after all call and settle skips           |
| A second exit in the same hour settles the first one with its own stored state   | proven   | the hook settles before it computes `probe_war` for the new exit            |
| A charge booked before this change keeps its value                               | proven   | `sandbox_exit_war` 0 and 1 mean what they did                               |
| A leader that attacked has no defensive war when the target's allies join        | inferred | engine behaviour of `has_defensive_war`; not seen in a run                  |
| A joiner of a defending side is in a defensive war                               | inferred | as the GDD section "Only defensive wars count" states                       |
| The record is on the target when a member leaves                                 | inferred | the declare hook ran for DEN on SWE 4 hours before the exits in the run log |
| Both sides of a civil war, the marked war too, keep -30                          | inferred | `sandbox_in_civil_war()` is the mod's test; no such exit in a run           |
| DEN's exits of 1940-04-29 would now cost -10                                     | inferred | only if nobody had attacked DEN then; the log does not show it              |

Checks: both mods compile. `check_if_else` and `check_rival_slot_uniqueness` report no problems.
`check_acceptance_static` reports no problems once each mod's `core` pin is on the core commit of this ticket.

Open: the first criterion (it rests on how the engine classifies the leader's war) and the game run.

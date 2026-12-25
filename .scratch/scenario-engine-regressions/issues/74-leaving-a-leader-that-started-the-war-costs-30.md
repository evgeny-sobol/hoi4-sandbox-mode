# 74 - Leaving a faction whose leader started the war costs 30 Honor

Status: ready-for-agent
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
- [ ] Leader attacked by a country it still fights: 30, also when it runs a war of its own at the same time.
- [ ] Every exemption in the GDD tables still wins over the charge.
- [ ] GDD and changelog are updated in both mods; both compile; the static checks report no problems.
- [ ] Game run: a walk-out from an attacking leader logs the lower charge.

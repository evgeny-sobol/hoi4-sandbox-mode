# 68 - An arc invites the subject of another country

Status: resolved
Type: bug
Blocked by: none

## Problem

The join scorer rejected a subject only if its overlord was the aggressor. In the Rt56 run to 1941-01-01 communist
France invited SIK, a subject of CHI, on 1940-04-01. SIK joined the war, and CHI entered it on 1940-04-14, probably
because of SIK.

## Answer

**Decision (user, 2026-12-24):** an arc does not invite a subject.

`scenario_join_scorer` in both mods gives 0 to a subject of any country. All arcs pick their joiners through it. The
dominions of ENG are subjects, so no arc invites them either. The human decision `Align with Revisionist Camp` is not
changed.

## Acceptance criteria

- [x] The scorer gives 0 to a subject of any country, in both mods.
- [x] The GDD and the changelog describe it.
- [x] Both mods compile; the static checks report no problems.
- [x] Game run: no `sc_offer invited` line names a subject.

## Comments

### 2026-12-24: game check, Rt56 run to 1940-04-01

The arc of Greater Yugoslavia invited ENG and ITA on 1940-01-01; neither was a subject. The log does not show whether a
subject would have been invited without the fix.

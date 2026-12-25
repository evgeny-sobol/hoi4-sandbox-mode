# 73 - Honor, Tyranny and the rival are rerolled without a party change

Status: ready-for-agent
Type: bug
Blocked by: none

## Problem

`on_ruling_party_change` runs `inherit_honor_on_ruling_party_change()`: Honor and Tyranny are blended with a new roll and
the personal rival is replaced. The engine seems to fire the hook also when a script sets the party that already rules,
and sometimes twice in one hour. The mod does not check whether the party changed. The GDD
(`docs/gdd/Honor System.md`, "Leader change") ties the reroll to a party change; a new leader without one only gets the
traits refreshed.

## Evidence

Rt56 run, 1936 to 1940-10-01, version 0.7.0: 101 `honor_ruling_party` lines. In 30 of them (25 countries)
`tyranny_home` is the same before and after.

| Date       | Country | Honor            | home |
|------------|---------|------------------|------|
| 1936-02-04 | POL     | 59.30 -> 32.65   | 0    |
| 1937-06-25 | VEN     | -60.75 -> -10.37 | 0    |
| 1938-05-07 | D02     | 97.60 -> 47.80   | 90   |
| 1938-08-07 | D03     | -74.25 -> 5.87   | -90  |

POL also lost its personal rival: ITA was replaced by JAP.

Eight countries were rerolled twice in the same hour: COG 1936-01-01, GXC 1936-07-09, HBC 1936-07-29, SND 1936-11-18,
XSM 1937-12-08, PAL 1938-02-27, D10 and D11 1940-04-25.

**Inferred, not proven:** that the party was the same. The log does not print the party. The home value depends on the
government, so an equal value suggests an unchanged party but does not prove it.

D03 is a side of the Spanish Civil War, rerolled in the hour D02 was removed. This is not ticket 70: no
`honor_civil_war` line was written.

## Decision (user, 2026-12-25)

Reroll only when the ruling party really changed.

## Notes

- The engine gives the hook a temp variable `old_ideology_token` (comment in the game's `00_on_actions.txt`). Compare it
  with the party that rules now. Neither the game nor Rt56 uses it in `common/on_actions`, so its form is to be verified.
- `sandbox_honor_note_government_change()` (ticket 65) runs in the same hook. Decide from its purpose whether it needs
  the same test, and record the reason.
- The hook is core code: `99_sandbox_core_on_actions.hsl`, then regenerate both mods.

## Acceptance criteria

- [ ] A hook call with an unchanged ruling party leaves Honor, Tyranny and the personal rival alone. The band traits are
      still correct for the new leader.
- [ ] A real change is rerolled once, also when the hook fires twice in the hour.
- [ ] The log tells a skipped call from a reroll and names the old and the new party.
- [ ] GDD (Honor, Tyranny, Rivals) and changelog are updated in both mods; both compile; the static checks report no
      problems.
- [ ] Game run: skipped calls appear, and no reroll line has the same old and new party.

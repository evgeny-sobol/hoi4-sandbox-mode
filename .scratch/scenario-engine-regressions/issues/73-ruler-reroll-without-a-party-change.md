# 73 - Honor, Tyranny and the rival are rerolled without a party change

Status: resolved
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

- [x] A hook call with an unchanged ruling party leaves Honor, Tyranny and the personal rival alone. The band traits are
      still correct for the new leader.
- [x] A real change is rerolled once, also when the hook fires twice in the hour.
- [x] The log tells a skipped call from a reroll and names the old and the new party.
- [x] GDD (Honor, Tyranny, Rivals) and changelog are updated in both mods; both compile; the static checks report no
      problems.
- [x] Game run: skipped calls appear, and no reroll line has the same old and new party.

## Comments

### 2026-12-25: fix

`on_ruling_party_change` now calls `sandbox_on_ruling_party_change()`. The party last seen is kept in the variable
`sandbox_ruling_party`, taken from `current_party_ideology_group`. The hook tests it with
`has_government = var:sandbox_ruling_party`, inside a `has_variable` guard and before the new party is stored, and calls
`inherit_honor_on_ruling_party_change()` only when a stored party differs and the country is initialised. Every other
call is skipped, and an initialised country gets its band traits applied again. Log lines:
`honor_party_reroll old= new=` and `honor_party_skip reason=same_party|no_record|new_country old= new=`.

Design choices:

- `old_ideology_token` is not used. The game names it in a comment of `common/on_actions` and no script of the game or
  Rt56 reads it, so its form could not be proven without a run.
- The party is stored at initialisation, at every hook call, for a civil-war winner (`reset_honor_for_new_ruler()`) and
  on every weekly pass. The weekly write gives an older save its value and bounds how stale the value can get after a
  change that brings no hook call (a tag that dies and returns, a tag taken over after a civil war).
- No stored party means no reroll: a save before its first weekly pass, a rebel tag, a coup regime or a released nation
  before initialisation. A country that is not initialised is not rerolled even with a stored party: it has no ruler to
  inherit from, and its first weekly pass rolls one.
- `sandbox_honor_note_government_change()` takes the same test, except that it still runs when no party is stored. It
  exists to excuse a subject whose government changed in the hour of its exit (ADR-0020, ticket 65, "its ruling party
  changed"). A call for the party that already rules is no change of government. With nothing to compare, a change
  cannot be ruled out, so the earlier behaviour stays.

Behaviour that follows:

- A same-party call no longer recomputes `tyranny_home`, also when the new leader has another sub-ideology.
- A skipped call writes `honor_band_*` and `tyranny_band_*` lines for the current values, as a reroll does.
- A country that is not initialised gets no rival and no traits from the hook; its first weekly pass gives both.

Proven and inferred:

| Claim                                                                    | State    | Basis                                                                                 |
|--------------------------------------------------------------------------|----------|---------------------------------------------------------------------------------------|
| The reroll is reached only with a stored, different party, once set up   | proven   | compiled script of both mods                                                          |
| The second call of an hour finds the party the first one stored          | proven   | compiled script: the variable is written before the reroll                            |
| No stored party, as in an older save, leads to a skip                    | proven   | compiled script, `has_variable` guard in an outer block                               |
| A party token can be stored in a variable and tested later               | proven   | the game does it: `has_government = var:coup_operation_party@ROOT`                    |
| `[?var.GetTokenKey]` prints the party in `log`                           | inferred | the name is in `hoi4.exe` and another workshop mod uses it; not in the game's scripts |
| The stored party survives save and load                                  | inferred | the game keeps one across the days of an operation                                    |
| The engine calls the hook before any weekly pass that follows the change | inferred | not testable without the game; otherwise that pass would hide the change              |
| Rebel tags reach the hook before they are initialised and copy no values | inferred | the run log: `t=0 home=0.0` on their calls, `honor_init` days later                   |
| The calls in the ticket's evidence were made with an unchanged party     | inferred | as before; the new skip line will show it                                             |

Checks: both mods compile. `check_if_else` and `check_rival_slot_uniqueness` report no problems.
`check_acceptance_static` reports no problems once each mod's `core` pin is on the core commit of this ticket.

Open: the log criterion (the rendering of the party names) and the game run.

### 2026-12-25: confirmed in the game

Rt56 run to 1939-10-26. The hook logged 85 calls: 38 rerolls and 47 skips (32 `same_party`, 15 `no_record`). Every
reroll names two different parties, for example `honor_party_reroll old=democratic new=communism` for PAR on
1936-02-21, and no country was rerolled twice in an hour. The party names print as written, so `[?var.GetTokenKey]`
works in `log`.

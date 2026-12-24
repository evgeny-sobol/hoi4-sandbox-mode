# 60 - A rebel victory charges the old government's partners

Status: ready-for-human
Type: bug
Blocked by: none

## Problem

When a rebel tag wins a civil war, countries that guaranteed the old government
or had a non-aggression pact with it are treated as if they had dropped the
obligation themselves.

`apply_honor_for_dropped_obligations()` (core, scripted effects) compares
`prev_guaranting[]` and `prev_na_pacts[]` with the current lists every week. The
old government is gone together with its treaties, but its entry in the stored
lists now reads as the winner. The winner exists, so the `exists()` test passes,
and no treaty with it is found.

Consequences:

- -10 Honor (`honor_withdraw_guarantee`) for a guarantor that decided nothing.
  By ADR-0020 only the country that decided pays.
- The winner is put in `dropped_guarantees[]` / `dropped_pacts[]`, so an attack
  on it within the 6-month window can cost a betrayal penalty as well.
- `cw_end` prints the winner as `other=` instead of the loser. Log only.

Evidence, Rt56 session of 2026-12-22 (run to 1940-09-23):

| Date       | Line                                                                      |
|------------|---------------------------------------------------------------------------|
| 1936-07-31 | `D08 cw_end ... other=D08` (D08 beat FRA)                                 |
| 1936-07-31 | 12 or more countries log `rivals_clear_annex other=D08` in the same hour  |
| 1936-08-02 | BEL and POL: `honor_withdraw_guarantee`, -10, `other=D08`                 |
| 1936-08-02 | SOV: `honor_pact_dropped other=D08`                                       |
| 1939-06-08 | `D09 cw_end ... other=D09` (D09 beat AFG)                                 |
| 1939-06-11 | TUR, IRQ, RAJ: `honor_pact_dropped other=D09`                             |

Established: the lines above and the code path. Two rebel victories, both show
it. When the original government wins, `other=` is right.

Inferred: that the engine rewrites stored references from the loser to the
winner. It explains every line above, including `sandbox_cw_end_loser`, which is
set while the loser still exists and reads as the winner afterwards.

Not explained: PER and D09 log `honor_pact_dropped` for each other on
1939-06-18, one weekly check later than the others. Both sides
logging it, and only then, suggests a real pact that ended during that week, so
this may have another cause.

## What to build

1. When a rebel tag wins, before the next weekly check, every country whose
   stored lists hold the winner without a real guarantee or pact behind it
   loses that entry: no charge, no entry in the dropped lists. A real treaty
   with the winner stays untouched. The winner's own stored lists get the same
   treatment.
2. Each removed entry is logged as `honor_guarantee_lapsed` /
   `honor_pact_released` with `cause=civil_war_end`, like the other lapses of
   ticket 57.
3. The log names the real loser of a war won by rebels.

Not in scope: an obligation that a country really dropped before the victory.
Its entry in the dropped lists carries over to the winner; whether it should is
the user's decision.

## Acceptance criteria

- [ ] After a rebel victory no guarantor or pact partner of the old government
      logs `honor_withdraw_guarantee` or `honor_pact_dropped` for the winner.
- [ ] The winner is not in their `dropped_guarantees[]` / `dropped_pacts[]`
      because of the victory.
- [ ] A real guarantee or pact with the winner survives, and dropping it later
      is still charged.
- [ ] A victory of the original government behaves as before.
- [ ] The log names the loser in both outcomes.
- [ ] The PER / D09 lines are explained, or recorded as unexplained.
- [ ] Both mods compile; the static checks report no problems.

## Comments

### Work (2026-12-22, not committed, not run in the game)

Built (core, synced to both mods; changes to GDD and changelog in both):

- `sandbox_release_treaties_after_rebel_victory()`, called from
  `on_civil_war_end`. It runs only when the winner is a dynamic country or its
  tag is not its original tag, so a victory of an original government runs
  nothing new.
- It reuses the ticket 57 effects. They check the current lists as well as the
  previous ones, and both are erased. A new temp `sandbox_mark_keeps_window`
  keeps them away from `dropped_*`.
- Both readings of the rewrite are covered: entries for the winner without a
  real treaty, and entries still naming the loser (the stored tag, skipped when
  it already reads as the winner).
- New line `cw_loser`, written while the loser still exists. `cw_end` is as
  before, so after a rebel victory its `other=` can still name the winner.

Established: the compiled script of both mods holds the calls and the
conditions. Not verified without the game: when the engine rewrites the
references; that `original_tag = THIS` separates a rebel tag from its
government as the comment on the civil-war count says; that no dynamic
country is left holding the old government's lists in a way not covered.

PER / D09 lines of 1939-06-18: unexplained. TUR, IRQ and RAJ logged their drop
of D09 at the first check after the victory (06-11) and PER did not, so PER's
entry was not the same kind of phantom at that check, or the pair held a real
pact that ended in the next week (inference). The log has no line that decides
it.

Known limits:

- A treaty the winner itself really dropped between the last weekly check and
  its victory is released, not charged.
- A government that is itself a dynamic country and beats new rebels also runs
  the cleanup; it can only release an entry that no treaty backs.
- An obligation really dropped before the victory keeps its window entry
  (not in scope).

### Game check (2026-12-22, Rt56 run to 1942-01-01)

D08 beat TIB on 1940-08-30:

- `D08 cw_loser ... other=TIB`, while `cw_end` reads `other=D08`.
- Ten countries log `honor_pact_released other=D08 cause=civil_war_end`; none
  logs `honor_pact_dropped` for D08 afterwards.
- The released entries read as D08, so the rewrite happens before
  `on_civil_war_end`.

Not exercised: a guarantee ended by a rebel victory (TIB had none), and a real
treaty with the winner that survives.

### Second game check (2026-12-22, Rt56 run to 1941-01-01)

Three rebel victories, all in Spain (1938-05-22, 1939-06-22, 1939-07-29). Each
has its `cw_loser` line and none is followed by a dropped pact or guarantee.
No treaty was released either, so this run adds no proof for treaties: a
guarantee ended by a rebel victory is still not seen.

### Third game check (2026-12-22, Rt56 run to 1941-01-01), reopened

D09, the rebels of the Polish civil war, outlived POL on 1940-08-26, when a peace
conference removed POL. Nothing was released:

- There is no `cw_loser` line, so `on_civil_war_end_before_annexation` did not
  run and no loser was stored. `cw_end` reads `D09 ... other=D09`.
- `on_civil_war_end` did run (`honor_civil_war` and `cw_end` for D09).
- In the same hour GER, POR, COS, JAP, MON, CUB, INS and MAN logged
  `honor_pact_dropped other=D09`. No line `cause=civil_war_end` was written.
- The save of 1941-01-01 lists no pact between any of them and D09.

Likely cause (inference): only the branch for the stored loser finds these
entries. They print as D09 but do not match D09 in the array test, and without
`cw_loser` that branch is skipped.

Effect: each of the eight holds a betrayal window of 6 months against D09, so an
attack on it would cost 50 for a pact that POL took with it. A guarantee lost
this way would be charged 10 at once. No charge happened in this run.

The five other civil war ends that logged `cw_loser` in this run (PRU, GER, SPR
three times, AUS) show no false drop.

- [ ] When the government of a civil war disappears without `cw_loser` (peace
      conference), its treaties are released as after a normal rebel victory: no
      charge, no window, a log line with the cause.
- [ ] A real treaty with the winner stays, and a real withdrawal from the winner
      is still charged.
- [ ] The normal path (`cw_loser` present) behaves as before.
- [ ] The GDD describes the case; both mods compile; the static checks report no
      problems.

### 2026-12-22: release for a government removed by a peace conference (not committed)

The cause checked against the code. `sandbox_release_treaties_after_rebel_victory()` releases entries that are equal
to the winner or to the stored loser. With no `cw_loser` the second branch is off, and the run shows that the first one
found nothing (no `cause=civil_war_end` line) while the weekly pass of the same hour entered the same entries as D09.
So the entries resolve to the winner but are not equal to it in the array test. That stays an inference, as does that
they already resolve to the winner at `on_civil_war_end` (supported by `cw_end`, whose `FROM` printed D09, and by the
earlier D08 run).

Fix: `sandbox_release_entries_reading_as_winner()`, run for every country after the existing branches, enters each
`prev_guaranting[]` / `prev_na_pacts[]` entry as a scope (`var:w = { tag = ROOT }`) and releases it under its stored
value when no real guarantee or pact with the winner exists. Same log lines (`cause=civil_war_end`), no window. The
normal path is unchanged: what the existing branches erase is no longer there to collect.

Limits: a real withdrawal from the winner made in the week before the victory is released, as before. If the entries do
not yet resolve to the winner at `on_civil_war_end`, this finds nothing.

Checks: both mods compile; `check_if_else` reports no problems; `check_acceptance_static` reports only `[sync]` drift
against the core submodule pin, expected while core is uncommitted.

Needs a game session: a peace conference that removes a government writes release lines and no `honor_pact_dropped`
for the winner; a real treaty with the winner survives.

### 2026-12-23: game check, Rt56 run to 1941-01-22

The rebels of AFG won on 1937-04-28: `cw_loser` names AFG, and TUR and IRQ logged
`honor_pact_released ... cause=civil_war_end` with no charge and no later drop. Four
victories of original governments (BOL, SPR, SOV, POL) show no false drop.

Still not seen: a government removed by a peace conference, the last fix of this
ticket.

### 2026-12-24: game check, Rt56 run to 1940-04-01

In Spain the rebels D02 beat D01 on 1939-02-25. SOV and D09 had a pact with D01 and logged `honor_pact_released ...
cause=civil_war_end` with no charge, and no `honor_pact_dropped` names D02 later. TUR and SOV won as original
governments with no false drop.

Still not seen: a government removed by a peace conference.

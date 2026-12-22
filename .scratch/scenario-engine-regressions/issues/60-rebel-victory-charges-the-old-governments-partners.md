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

# 59 - Ineligible major keeps a stale civil-war backing

Status: resolved
Type: bug
Blocked by: none

## Problem

An AI country drops a civil-war backing only while it is eligible to take one.
Both `sandbox_cw_backing_sweep()` (weekly) and
`sandbox_cw_backing_on_gov_change()` (core, scripted effects) reach
`sandbox_cw_backing_prune()` for the AI only through
`sandbox_cw_backer_eligible`: a major, no civil war of its own, stability of at
least 20%. A backer that fails one of these keeps its ledger as it is:

- its government change does not withdraw a side it no longer matches;
- the end of the war does not clear the entry or the two opinion modifiers.

If it becomes eligible again, the weekly sweep clears ended wars, but it runs
with `sandbox_cw_strict = 0`. A side the backer stopped matching in the meantime
stays backed until that war ends. A country that lost major status for good
keeps the entries.

The human path already avoids this. `sandbox_cw_human_backer` tests only "human
with a ledger", and its comment gives the reason: a country that loses major
status or enters a war of its own must still have the ledger pruned.

Evidence, Rt56 session of 2026-12-22 (run to 1940-07-01):

| Date       | Line                                                                       |
|------------|----------------------------------------------------------------------------|
| 1936-12-13 | `USA cw_support kin=SPR rival=D01`                                         |
| 1937-04-04 | `USA cw_support kin=HUN rival=D08`                                         |
| 1937-12-03 | `USA honor_ruling_party`, `tyranny_ruling_party` (home -90 to 75)          |
| 1937-12-03 | no `USA cw_withdraw`, though both wars were still running                  |
| 1938-06-15 | for comparison: `FRA cw_withdraw kin=SPR` at FRA's own government change   |

USA writes no `cw_support` or `cw_withdraw` line for the rest of the run.

Established: the code path above, and that no withdraw line was written.
Inferred: that USA failed the stability test. Stability is not logged; the
uprising chain of ticket 58 lowers it by 20 points.

### Wider scope (requested by the user on 2026-12-22)

The enrolment (`sandbox_cw_back_enrol()`) gives the kin side two opinion
modifiers (both sides), military access, `send_lend_lease_desire` and, for a
fascist or communist backer, `send_volunteers_desire`. Neither the prune nor
`Withdraw Backing` took back anything but the opinions.

## What to build

The prune must not depend on eligibility. An AI country that holds a ledger and
is not eligible runs the prune alone, in the weekly sweep and on a government
change; taking a new side keeps the full eligibility test.

To check on the way: a country annexed or in its own civil war while it holds a
ledger, and the cost of one more weekly walk over all countries (the test on a
non-empty ledger should come first).

When a backing ends, everything the enrolment gave ends with it, for every
path: the prune (strict or not; eligible, ineligible and human) and
`sandbox_cw_back_withdraw()` (wider scope, 2026-12-22).

## Acceptance criteria

- [ ] An AI backer below 20% stability that changes government withdraws every
      side it no longer matches and logs `cw_withdraw`.
- [ ] An AI backer that is no longer a major, or has a civil war of its own,
      drops a backing within a week of that war's end, both opinion modifiers
      included.
- [ ] An ineligible AI country still takes no new side.
- [x] The human path does not change.
- [x] `docs/gdd/Civil Wars.md` in both mods describes the rule.
- [x] Both mods compile with zero errors, `sync_core.py --check` reports no
      drift, and `check_acceptance_static.py` reports 0 problems.
- [ ] Every ended backing whose kin side exists cancels lend-lease; access and
      volunteers are taken back only when the backing gave them.
- [x] The prune and `Withdraw Backing` share one teardown.
- [x] The teardown does not read the backer's current government.
- [ ] Access that existed before the backing is left in place.
- [ ] A kin side that no longer exists: nothing reversed, records dropped
      (user's choice B).
- [ ] A backing with no record: opinions and lend-lease only (user's choice Y).

## Answer

Built in core, synced into both mods.

- New trigger `sandbox_cw_prune_only_backer`: `cw_back_kin[] != null`, then `not sandbox_cw_backer_eligible()`. A human is never eligible, so it covers the human backer and the ineligible AI.
- `sandbox_cw_backing_sweep()`: the second walk filters on it instead of `sandbox_cw_human_backer`. No walk is added; the two filters exclude each other, so no country is pruned twice.
- `sandbox_cw_backing_on_gov_change()`: the `elif` uses it, so an ineligible AI is pruned strictly.
- `sandbox_cw_human_backer` and the monthly grant are unchanged.

Wider scope:

- New `sandbox_cw_back_teardown()`, called by `sandbox_cw_backing_prune()` and `sandbox_cw_back_withdraw()`. Each caller still drops its own ledger entry and logs.
- The enrolment gives access only when `gives_military_access_to` is false, and records it in `cw_back_gave_access[]`; the volunteer strategy is recorded in `cw_back_gave_volunteers[]`. Records are keyed by the kin side, not by ledger index, so a ledger from an older save cannot misalign them.
- Lend-lease needs no record: every enrolment gives it, so every teardown adds -200.

### User's choices (2026-12-22)

| Question                                  | Choice                                              | Known failure case                                                                                              |
|-------------------------------------------|-----------------------------------------------------|-----------------------------------------------------------------------------------------------------------------|
| Q1: the kin side no longer exists         | B: reverse nothing, drop the records                | If the engine keeps strategies of an annexed target, +200 stays, a new backing stacks to 400, access stays      |
| Q2: a backing with no record (older save) | Y: opinions and lend-lease only; B applies if gone  | Access and volunteers linger; a new backing stacks volunteers to 400; -200 net if the engine had cleared it     |

The other options offered were A (reverse anyway) and C (keep the records and reverse when the tag exists again) for Q1, and X (opinions only) and Z (also guess volunteers and access) for Q2.

### Sources

- `give_military_access = X` gives X access to the acting country (effects documentation; the enrolment runs it in the backer's scope).
- `diplomatic_relation` with `active = no` cancels a relation (effects documentation); vanilla pairs `give_military_access = X` with `diplomatic_relation = { country = X relation = military_access }` in the same scope (`common/decisions/BEL.txt`).
- Cancelling an `add_ai_strategy` by adding the opposite value: vanilla practice (`INS_remove_hol_ally_strategy_effect`, the "cancel and then some" entries in `events/BBA_Italy.txt` and `events/WUW_Austria.txt`). That the values sum is inferred from it and from `common/ai_strategy/_documentation.md`, which states it for strategy files.
- Survival after annexation: no source found (game documentation, vanilla and Rt56 scripts, one web search; the Paradox wiki refused the fetch).

No ADR: a bug fix that is easy to reverse and takes no new design choice.

### Proof

| Criterion                        | How it was checked                                        | State                           |
|----------------------------------|-----------------------------------------------------------|---------------------------------|
| Strict withdraw below 20%        | compiled `else_if` sets strict 1 and runs the prune       | compiled script only            |
| Ended war dropped within a week  | compiled weekly walk runs the prune with strict 0         | compiled script only            |
| No new side while ineligible     | only the eligible branches call the enrolment pass        | compiled script only            |
| Human path                       | a human fails `is_ai = yes`, so the filter selects the    | established from the script     |
|                                  | same humans as `sandbox_cw_human_backer`                  |                                 |
| GDD                              | section added in both mods                                | done                            |
| Compile, sync, static acceptance | both compiles exit 0; core `--check` drifted=0;           | done                            |
|                                  | the static check reports 0 problems in both mods          |                                 |

Nothing was run in game.

| Wider criterion                   | How it was checked                                        | State                |
|-----------------------------------|-----------------------------------------------------------|----------------------|
| Lend-lease, access, volunteers    | compiled teardown: scopes are backer then kin side        | compiled script only |
| One shared teardown               | both callers call it in the compiled script               | established          |
| Current government not read       | no `has_government` in the teardown                       | established          |
| Access that existed before stays  | compiled enrolment tests `gives_military_access_to` first | compiled script only |
| Choice B                          | compiled `else` only erases the records                   | compiled script only |
| Choice Y                          | legacy backing has no records; lend-lease is unguarded    | compiled script only |

### Annexed, or in its own civil war

- Annexed: not in `every_country()`, so neither pass reaches it. The ledger is not pruned while the country does not exist; whether the engine keeps its opinion modifiers then is not checked. If the tag returns, the weekly sweep now prunes it even when it is not eligible. Not fixed: no criterion asks for it.
- Own civil war: the country that holds the ledger is now pruned weekly and on a government change. Inferred, not checked: whether the engine copies the ledger and the opinion modifiers to the breakaway tag; a breakaway with a copied ledger is pruned by the same rule.

### Known failure cases

- The failure cases of choices B and Y, in the table above.
- Access is one relation: if another source (for example `sandbox_joiner_enroll`) grants it after the backing did, the teardown cancels it too.
- `gives_military_access_to` for faction or subject access is not checked. Inferred: cancelling the direct relation does not touch access that comes from a faction or subject tie.
- If the engine copies the backer's variables to a civil-war breakaway but not its AI strategies, the breakaway's teardown leaves -200 (not checked).
- A war that ends and a new one of the same tag that starts before the next weekly sweep leaves the old entry in place (liveness is `has_civil_war()` on the side). Same for eligible backers.
- A government change with no `on_government_change` event gets no strict pass.

## Comments

### 2026-12-23: game check, Rt56 run to 1941-01-22, military access is never taken back

Withdrawal on a government change works: FRA dropped SPR (1938-11-16), SOV dropped
POL (1939-06-02) and JAP dropped POL (1940-10-03), each with `cw_withdraw` in the
hour of the change. Their stability is not in the log.

**The access stays.** In the save of 1941-01-22 all 13 accesses given by a backing
that has ended, to a side that still exists, are in place with the date of the
enrolment:

| Side with access | Backers whose access stayed | Given on   |
|------------------|-----------------------------|------------|
| SPR              | ENG, USA                    | 1936-10-25 |
| SPR              | FRA                         | 1937-07-25 |
| BOL              | ENG, USA                    | 1936-11-08 |
| D08              | GER, ITA                    | 1937-03-28 |
| D09              | GER, ITA                    | 1938-05-22 |
| SOV              | JAP                         | 1938-05-29 |
| POL              | SOV, FRA, JAP               | 1939-03-12 |

FRA backs POL again since 1940-09-30, but its first backing ended with the war on
1939-08-26, and the access was not given anew.

The teardown did run: SOV, FRA and JAP hold no record for POL in
`cw_back_gave_access[]`. So the record is erased and the relation is not.

**Likely cause: the wrong side runs the effect.** The teardown runs
`diplomatic_relation = { country = <kin side> relation = military_access active = no }`
in the scope of the backer, the country that gave the access. Vanilla ends the
access of ENG to IRQ from the scope of ENG, the country that has it, with
`country` = IRQ (`events/GOE_Iraq.txt`, `IRQ_political_events.24.b`). IRQ gave that
access with `IRQ = { give_military_access = ENG }`, which the save stores as
`first="ENG" second="IRQ"`; ours are stored the same way (`first="POL"
second="JAP"`). Other vanilla scripts (`common/decisions/FIN.txt`) run it from the
giver, so only a game run proves the direction.

Second, smaller: JAP backs nobody but still holds one record in
`cw_back_gave_access[]` (10784.12865). Which country it is and why it stayed is not
known.

To do:

- [x] The teardown takes the access back: the side that has it runs the effect.
- [x] `sandbox_joiner_enroll` and every other place in the mod that cancels a
      directed relation is checked for the same mistake.
- [x] The cause of the leftover record of JAP is found, or recorded as unknown.
- [x] Both mods compile; the static checks report no problems.
- [x] Game run: after a backing ends, its access is gone from the save.

### 2026-12-23: access is now cancelled from the kin side

`sandbox_cw_back_teardown()` runs `diplomatic_relation` in the kin side's scope with the backer as `country`; the record
is tested and erased in the backer's `cw_back_gave_access[]` from there. Access that existed before the backing has no
record and is not touched. GDD and v0.6.1 changelog of both mods updated.

- Evidence checked: the save and the diagnosis agree. Vanilla runs the cancel from the side with access in
  `GOE_Iraq.txt` (`IRQ_political_events.24.b`), `WUW_Austria.txt` and `Yugoslavia.txt`, but from the giver in
  `FIN.txt` and `TTBE_Romania.txt`, so the direction rests on the save.
- Other cancels in the mod: `sandbox_joiner_enroll` only gives access. The non-aggression pact is mutual, and
  `sandbox_submit_drop_guarantees` cancels from the guarantor, which is the side that holds a guarantee. No change.
- The leftover record of JAP (10784.12865): cause unknown. The script adds a record only together with a ledger entry
  and erases it in the teardown; no path that drops the entry without the teardown was found.
- Checked in the compiled script of both mods (scopes and `country`); both compile; `check_if_else` reports no
  problems; `check_acceptance_static` reports only `[sync]` drift against the core pin.
- Known limit, inferred: a save where the old teardown already ran keeps the access. The record is gone, and a new
  backing of the same side reads that access as someone else's.

Needs a game run: after a backing ends, its access is gone from the save.

### 2026-12-23: game check, Rt56 run to 1941-11-23, closed

The access is taken back. The save holds no access given by a backing that has ended,
though many of the sides still exist (ETH, SPR, D08, GER, USA). The nine accesses of
the backings that still run are in place. The save before the fix kept all 13.

Not seen in a game, resting on the compiled script: a backer below 20% stability or
no longer a major, access that existed before the backing, and lend-lease and
volunteers, which the check did not look at.

The leftover record is split off to ticket 66.

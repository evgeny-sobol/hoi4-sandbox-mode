# 59 - Ineligible major keeps a stale civil-war backing

Status: needs-triage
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

## What to build

The prune must not depend on eligibility. An AI country that holds a ledger and
is not eligible runs the prune alone, in the weekly sweep and on a government
change; taking a new side keeps the full eligibility test.

To check on the way: a country annexed or in its own civil war while it holds a
ledger, and the cost of one more weekly walk over all countries (the test on a
non-empty ledger should come first).

## Acceptance criteria

- [ ] An AI backer below 20% stability that changes government withdraws every
      side it no longer matches and logs `cw_withdraw`.
- [ ] An AI backer that is no longer a major, or has a civil war of its own,
      drops a backing within a week of that war's end, both opinion modifiers
      included.
- [ ] An ineligible AI country still takes no new side.
- [ ] The human path does not change.
- [ ] `docs/gdd/Civil Wars.md` in both mods describes the rule.
- [ ] Both mods compile with zero errors, `sync_core.py --check` reports no
      drift, and `check_acceptance_static.py` reports 0 problems.

## Answer

## Comments

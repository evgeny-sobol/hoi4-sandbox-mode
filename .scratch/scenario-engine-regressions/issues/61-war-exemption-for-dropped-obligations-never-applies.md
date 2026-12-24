# 61 - The war exemption for dropped obligations never applies

Status: resolved
Type: bug
Blocked by: none

## Problem

`apply_honor_for_dropped_obligations()` (core, scripted effects) must skip a
partner that is at war with us: the war ended the treaty, nobody withdrew it.
The condition is written `not ROOT->has_war_with(THIS)` and compiles to
`NOT = { ROOT = { has_war_with = THIS } }`. Inside the `ROOT` scope `THIS` is
`ROOT`, so the country is tested for a war with itself and the exemption never
applies. It stands in both loops, guarantees and pacts.

Consequences: -10 Honor (`honor_withdraw_guarantee`) for a guarantee that a war
ended, and an entry in `dropped_guarantees[]` / `dropped_pacts[]`.

Evidence, Rt56 session of 2026-12-22 (run to 1942-01-01):

| Date       | Line                                                                |
|------------|---------------------------------------------------------------------|
| 1938-07-25 | `FRA honor_scenario_exempt other=BEL`: FRA declares war on BEL      |
| 1938-07-31 | `FRA honor_withdraw_guarantee other=BEL`, -10                       |
| 1938-07-31 | `BEL honor_withdraw_guarantee other=FRA`, -10; BEL was attacked     |
| 1938-08-01 | `BEL rivals_feud_spirit_on`: BEL is still at war with a Feud rival  |

An ordinary attacker is usually hidden from this: `apply_honor_on_declare_war()`
erases the target from its lists. The defender, a scenario attacker and a
country that joins a war later are not.

Established: the compiled condition and the lines above. The meaning of `THIS`
is the usual scope rule of the game and fits the lines; it was not tested alone.

The same shape stands three times in `99_sandbox_scorer.hsl`:
`FROM->is_subject_of(THIS)`, meant to give a candidate that is our overlord a
zero score. It has the same flaw; no log line shows its effect.

## What to build

1. The exemption tests a war between the owner of the list and the partner, in
   both loops.
2. The three scorer conditions test whether we are a subject of the candidate.
3. A search of the shared core and both mods for other conditions or effects
   that change scope and then use `THIS` for the outer scope. Fix the ones that
   are plainly the same mistake; report the ones that are not plain.

## Acceptance criteria

- [x] After a war between two partners neither side logs
      `honor_withdraw_guarantee` or `honor_pact_dropped` for the other, and
      neither gets the other in its dropped lists.
- [x] A guarantee really withdrawn in peace is still charged -10.
- [x] The penalties for attacking a partner (-50, -40) are unchanged.
- [x] Our overlord gets a zero score in all three scorers.
- [x] The result of the search is recorded in this ticket.
- [x] Both mods compile; the static checks report no problems.

## Comments

### 2026-12-22: implemented (not committed)

Cause, confirmed in the compiled .txt: inside a block that changes scope, `THIS` is the new scope. A loop variable
that is the current scope also compiles to `THIS`, so `other->has_war_with(x)` and `PREV->...(THIS)` silently
compared a country with itself.

Search: compiled .txt files under common/, events/ and history/ of both mods, every `THIS` inside a ROOT, FROM,
PREV, tag, var: or similar block, plus relation triggers inside iterators.

Fixed:

| Where                                                             | Was                                   | Now                                   |
|-------------------------------------------------------------------|---------------------------------------|---------------------------------------|
| `apply_honor_for_dropped_obligations()`, both loops               | `ROOT = { has_war_with = THIS }`      | `has_war_with = ROOT`                 |
| `99_sandbox_scorer`, three scorers, overlord exclusion            | `FROM = { is_subject_of = THIS }`     | `FROM = { is_subject_of = PREV }`     |
| `99_sandbox_scorer`, both rival scorers, core claim (state scope) | `is_core_of = THIS`                   | `is_core_of = PREV.PREV`              |
| `sandbox_is_rival_candidate`                                      | `PREV = { NOT is_subject_of = THIS }` | `PREV = { NOT is_subject_of = PREV }` |

**Split off.** `apply_honor_for_unmet_obligations()` has the same mistake in both loops. Its fix switches on monthly
penalties that have never been charged, so by the user's decision it is not part of this ticket: see ticket 63.

Left alone:

- Remaining hits in sandbox scripts read as intended (the current scope itself is the value meant).
- Hits in hand-written files copied from vanilla or Rt56 were not all compared with the source; the sampled
  vanilla lines are unchanged vanilla code.
- A war that starts and ends between two weekly checks still counts as a peacetime withdrawal (not built for).

`docs/gdd/Honor System.md` needed no change: it already describes the intended behavior.
The scorer file is per-mod (excluded from the sync), so it was edited in core and in both mods.

Checks: both mods compile; `check_if_else`, `check_focus_splices`, `check_obligation_sites`,
`check_scorer_self_exclusion`, `check_rival_slot_uniqueness` report no problems. `check_acceptance_static` reports
only `[sync]` drift against the core submodule pin, expected while core is uncommitted.

Needs a game session: a war between former partners logs no `honor_withdraw_guarantee` / `honor_pact_dropped`; a
peacetime withdrawal still costs -10; subjects do not get their overlord as rival.

### 2026-12-23: closed

Checked against the three Rt56 sessions of December 2026 (1936 to 1941-01-01):

- 1940-06-15: JAP attacked its pact partner CHI and paid -50
  (`honor_war_break_pact`). Neither side logged `honor_pact_dropped` or
  `honor_withdraw_guarantee` for the other afterwards.
- No subject took its overlord as a rival.
- A guarantee lost in peace is still charged -10 (AST for PHI and INS).

Not seen in a game, resting on the compiled script: a guarantee between partners
at war, and the -40 penalty, which this ticket did not touch.

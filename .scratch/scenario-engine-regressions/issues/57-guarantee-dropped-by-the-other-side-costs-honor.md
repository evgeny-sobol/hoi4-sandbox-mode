# 57 - Guarantee dropped by the other side costs Honor

Status: needs-triage
Type: bug
Blocked by: none

## Problem

`apply_honor_for_dropped_obligations()` (core, scripted effects) compares a
country's guarantees with last week's. Every guarantee that is gone, while the
guaranteed country still exists, is not capitulated, is not its subject, is
not in its faction and is not at war with it, costs the guarantor -10
(`honor_withdraw_guarantee`) and goes into `dropped_guarantees[]`, so a war
declared on that country inside the window is charged as a betrayal too. The
comment says why: "only we can withdraw it".

Scripts can withdraw a guarantee too, and not always for the guarantor. The
Rt56 decision `AFG_rescind_the_turkish_afghan_defense_treaty`
(`common/decisions/r56_AFG.txt`, `allowed = { original_tag = AFG }`) ends
both guarantees, AFG -> TUR and TUR -> AFG, in one `remove_effect`, and gives
the other side the `betrayed_guarantee` opinion of the taker. So the country
that was betrayed pays the same -10 as the one that broke the treaty.

Evidence, Rt56 session of 2026-12-21 (run to 1941-01-13):

| Date       | Line                                                                       |
|------------|----------------------------------------------------------------------------|
| 1940-11-04 | `TUR honor_withdraw_guarantee 26.15->16.15 d=-10.00 other=AFG`             |
| 1940-11-04 | `AFG honor_withdraw_guarantee -5.45->-15.45 d=-10.00 other=TUR`            |
| 1939-08-27 | `ENG honor_withdraw_guarantee` three times: RAJ, PAK, BRM (-30 in total)   |

The ENG lines come from the Rt56 event `india.421` (`events/India.txt`,
"Indian Transition Period over, revoke guarantee?"). Its option `a` withdraws
ENG's guarantees of RAJ, PAK and BRM; option `b` keeps them. ENG picked `a`, so
there the guarantor made the choice.

## What to find out first

- Whether the engine gives a way to tell which country took the step: for
  example the `betrayed_guarantee` opinion modifier on the victim, the decision
  taken, or the order of the two drops. Give the source for each trigger used.
- Which other Rt56 and vanilla scripts end a guarantee with
  `diplomatic_relation = { relation = guarantee active = no }`, and for each
  one, whose choice it is (the guarantor's, the guaranteed country's, a third
  country's, or no one's).

## What to build

To be decided with the user once the facts are in. Points to decide:

- A guarantee ended by a script of the guaranteed country (the TUR case):
  no charge for the guarantor, and no entry in `dropped_guarantees[]`.
- A guarantee ended by a script the guarantor chose (the ENG case,
  `india.421.a`): charged as now, or not.
- A guarantee ended by a script nobody chose (if such scripts exist).

## Acceptance criteria

- [x] The facts above are established, with sources, and recorded in
      `docs/gdd/Honor System.md` (both mods if the code is shared).
- [ ] The user has picked the rule for each kind of scripted drop; the ticket
      records it.
- [ ] In the TUR case of the evidence, TUR is not charged, and AFG is charged
      -10 as before.
- [ ] A guarantee the guarantor drops in diplomacy still costs -10.
- [ ] Both mods compile with zero errors, `sync_core.py --check` reports no
      drift, and `check_acceptance_static.py` reports 0 problems.

## Answer

## Comments

### Research (2026-12-21, no code changed)

`V` is the game folder, `R` the Rt56 workshop folder `820260968`. The full list
of sites is `.scratch/scenario-engine-regressions/57-guarantee-drop-sites.md`.

**Which country took the step: the engine gives no way to read it** (established).

- The on_action documentation (`V/common/on_actions/_documentation.md`) lists no
  event for a guarantee or a diplomatic relation (`on_war_relation_added` is for
  wars). `has_guaranteed` and `is_guaranteed_by` read the state only.
  `diplomatic_relation` is documented as "yes to add relation, no to cancel
  existing one".
- The decision `AFG_rescind_the_turkish_afghan_defense_treaty` (`R/common/decisions/r56_AFG.txt`,
  `allowed = { original_tag = AFG }`) ends both guarantees in one
  `remove_effect` and sets no flag or event. The order of the two drops cannot
  tell them apart: both happen in the same effect, and the log lines come in
  country order (TUR before AFG), not in drop order.
- The only mark of the betrayed side is `betrayed_guarantee` (`V/common/opinion_modifiers/00_opinion_modifiers.txt`,
  -100, 36 months). A search of `V` and `R` (`common`, `events`, `history`)
  finds one script that adds it: that decision, in the scope of the country that
  did not take it (`if = { limit = { ROOT = { tag = AFG } } ... TUR = add_opinion_modifier betrayed_guarantee }`).
  `hoi4.exe` also contains the name, so the engine may add it elsewhere; that is
  not known.
- `has_opinion_modifier` is documented as "check if a country has the opinion
  modifier" with no target. Every use in `V` and `R` is the plain form
  `has_opinion_modifier = NAME`; the form with a `target` is not used anywhere,
  so whether it works is not established. The plain form would read the
  modifier from any country.
- The direction of the block: the scope country is the guarantor. Inferred from
  `india.421.a` (`ENG = { diplomatic_relation = { country = RAJ ... } }`, ENG
  charged with `other=RAJ`) and from the vanilla focus `BEL_repudiate_treaty_with_france`
  (`limit = { BEL = { has_guaranteed = FRA } }` before `country = FRA` in the BEL
  scope). Whether a call from the other side ends the same guarantee is not
  established: no run separates the two readings.

**Which scripts end a guarantee, and whose choice it is.** A brace-aware scan of
`V` and `R` found 240 blocks, 181 distinct active sites after merging the two
folders (11 more sit in `effect_tooltip`, which ends nothing). Only literal
`diplomatic_relation` blocks are seen.

| Who chooses                      | Sites | Examples                                                                                                                                          |
|----------------------------------|-------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| the guarantor                    |    50 | a focus of the guarantor; `india.421.a` (ENG drops RAJ, PAK, BRM)                                                                                 |
| the guaranteed country           |    21 | `BEL_repudiate_treaty_with_france`; `TUR_the_anglo_turkish_agreement`                                                                             |
| both, one drop each              |     2 | `AFG_rescind_the_turkish_afghan_defense_treaty` (the taker's own, the other side's)                                                               |
| a third country                  |    16 | Rt56 focuses of Honduras, Peru, Venezuela and Brazil end USA's guarantees                                                                         |
| no one                           |    10 | `on_capitulation` (France revokes its guarantees); Rt56 `on_government_change` and `on_startup` for TUR/AFG; the 1939.1.1 blocks of BEL, ENG, FRA |
| an event recipient, not resolved |    81 | read each event: the recipient may be the guarantor, the guaranteed or a third country                                                            |
| a variable scope, not resolved   |     1 | `bra_mercosul_expansao_focus`                                                                                                                     |

A focus is picked by the owner of its tree, a decision by the country that
takes it, an event option by the event's recipient. The 81 event sites were not
resolved one by one: the recipient is S, X or a third country and each event has
to be read. The vanilla game has no third-country focus and no
`betrayed_guarantee` use, so for the vanilla mod the TUR kind of case comes
from focuses and events (the guaranteed country's own focus ends a guarantor's
guarantee: Belgium, Czechoslovakia, Turkey, ...), and the opinion test below
would find nothing there.

**The run of 2026-12-21.** `TUR honor_withdraw_guarantee other=AFG` and `AFG
honor_withdraw_guarantee other=TUR` appear in the same hour on 1940-11-04; no
government change of TUR or AFG is logged near it (AFG changed on 1938-07-13, TUR
in 1937), so the `on_government_change` script is not the cause. That AFG took
the decision is an inference from `allowed = { original_tag = AFG }`; the log
has no line for the decision. `ENG honor_withdraw_guarantee` for RAJ, PAK, BRM
(1939-08-27) is `india.421.a`, the guarantor's own option. The log has five more
drops (SOV/SIK 1936-05-24, FRA/CZE 1939-12-03, SWI/LIE 1940-01-21, BEL/D09
1940-07-22, GER/TUR 1940-08-12); `game.log` records no event or focus for them,
so the script behind each is not established (candidates: `r56_sinkiang`,
`FRA_go_with_britain`, `liechtenstein.21`, `belgium` events, a German focus).

### Options put to the user

Point 1, the guaranteed country's own script (the TUR case).

| Option                    | Change                                                                        | Failure cases                                                                                        |
|---------------------------|-------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------|
| 1a leave as now           | none                                                                          | TUR -10 and a window entry: a war TUR later declares on AFG costs -30                                |
| 1b modifier + mutual drop | skip a guarantor that holds `betrayed_guarantee` when both guarantees dropped | exact for TUR/AFG; the other 20 guaranteed-country sites set no modifier, so both sides stay charged |
| 1c mutual drop alone      | two countries that drop each other in one week: charge neither                | AFG is not charged either (against the criterion); no help for one-way sites (TUR focuses)           |
| 1d modifier alone         | skip any drop by a guarantor that holds `betrayed_guarantee`                  | 36 months of free drops of any other guarantee after a betrayal                                      |

Point 2, a guarantee the guarantor chose in a script (the ENG case).

| Option           | Change                                                              | Failure cases                                                                                   |
|------------------|---------------------------------------------------------------------|-------------------------------------------------------------------------------------------------|
| 2a charge as now | none; the event offers option b to keep the guarantees              | -30 for the three; the AI picks `a` at ai_chance 50                                             |
| 2b not charge    | needs a signal that a script, not diplomacy, did it: none exists    | not buildable; no on_action, flag or order separates the two                                    |
| 2c list of pairs | skip named (guarantor, guaranteed) pairs such as ENG to RAJ/PAK/BRM | a human ENG that drops them in diplomacy is not charged; a list per mod to keep up with scripts |

Point 3, a drop nobody chose (10 sites) and a third country's (16 sites).

| Option                      | Change                                                                                                                                         | Failure cases                                                                                                                                                                 |
|-----------------------------|------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 3a charge as now            | none                                                                                                                                           | a capitulating FRA (if its weekly tick still runs) and TUR/AFG on a government change are charged; USA -10 per country for a Honduran focus                                   |
| 3b skip after own change    | skip when the guarantor capitulated or changed government in the last week (a one-week flag set in our hooks, like `sandbox_honor_exit_fresh`) | covers `on_capitulation` and the TUR/AFG `on_government_change`; not the 1939.1.1 history blocks or the third-country focuses; a real withdrawal timed in that week goes free |
| 3c list for third countries | skip named guarantors (USA) for named focus owners (HON, PRU, VEN, BRA)                                                                        | Rt56 only; a list to maintain; no signal in the engine                                                                                                                        |

The worker's reading, for the user to take or leave: 1b, 2a, 3b. 1b meets the
criterion exactly (TUR 0, AFG -10) and stays inert in vanilla; 2a because no
signal separates a script from diplomacy; 3b because it removes two known
sources without a list.

The options went to the user on 2026-12-21 and no pick has come yet, so nothing
is built and the worker's reading above is not a decision. The rule for each of the
three points stays open; the second acceptance criterion needs the user's pick.

### Rt56 session of 2026-12-22 (to 1940-07-01): nine more drops

Each line is `honor_withdraw_guarantee`, -10. The check is weekly, so a drop
happened in the week before its date.

| Date       | Guarantor | Guaranteed |
|------------|-----------|------------|
| 1936-06-28 | SIK       | KHM        |
| 1937-06-20 | SOV       | SIK        |
| 1938-06-26 | FRA       | ROM        |
| 1938-06-26 | POL       | ROM        |
| 1938-07-17 | FRA       | BEL        |
| 1938-12-25 | BEL       | ENG        |
| 1938-12-25 | BEL       | FRA        |
| 1939-04-09 | ENG       | CYP        |
| 1939-04-09 | FRA       | CZE        |

The log names no script for any of them. What they add to the options:

- FRA and POL lost their guarantees of ROM in the same week. That suggests one
  common cause, a script of ROM or of a third country (an inference), and none
  of the options for point 1 covers it: the log has no drop by ROM in return,
  and only the AFG decision is known to set `betrayed_guarantee`.
- FRA changed government on 1938-06-15 and was charged for ROM on 1938-06-26.
  The drop fell between 19 and 26 June, 4 to 11 days after the change, so the
  one-week flag of option 3b may miss it. FRA's drop of BEL came a month after
  the change and is outside the window.
- BEL dropped ENG and FRA in one week, which fits its own focus
  `BEL_repudiate_treaty_with_france` (an inference): the guarantor's choice, to
  be charged.
- The TUR / AFG case did not occur in this run.

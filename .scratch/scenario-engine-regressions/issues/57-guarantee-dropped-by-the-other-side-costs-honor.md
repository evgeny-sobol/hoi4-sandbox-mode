# 57 - Guarantee dropped by the other side costs Honor

Status: ready-for-human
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

The rules in the Answer and in ADR-0020, in both mods: marks in the scripts that
end a guarantee or a pact, the effects they call, the log lines, and a check
script that reports new sites.

## Acceptance criteria

- [x] The facts above are established, with sources, and recorded in
      `docs/gdd/Honor System.md` (both mods if the code is shared).
- [x] The user has picked the rule for each kind of scripted drop; the ticket
      records it.
- [ ] In the TUR case of the evidence, TUR is not charged, and AFG is charged
      -10 as before.
- [ ] A guarantee the guarantor ends in diplomacy, by its own focus or by its own
      choice in an event (`india.421.a`, `sik.2`, `sik.6.a`) still costs -10.
- [ ] A marked guarantee costs nothing, is not in `dropped_guarantees[]`, and
      writes one `honor_guarantee_lapsed` line with the cause.
- [ ] After a marked pact end, the released side can declare war without the -50
      in the same week and in the next 6 months. The side that ended the pact
      still pays it. With no mark both pay, as now.
- [ ] A mark does nothing when the obligation did not exist.
- [x] Every site in the game and in Rt56 that ends a guarantee or a pact is listed
      with its deciding country, and is marked or has a reason not to be.
- [x] The check script fails on a site that is not in its baseline.
- [x] Both mods compile with zero errors, `sync_core.py --check` reports no
      drift, and `check_acceptance_static.py` reports 0 problems.

## Answer

Decided by the user on 2026-12-22 in three rounds, recorded in ADR-0020 (both
mods). The rounds are in the Comments; where they differ, this list holds.

- Only the guarantor's own decision costs Honor (-10): in diplomacy, by its focus,
  its decision or its choice in an event. An unknown cause is charged.
- A guarantee ended by the guaranteed country, a third country, an on_action or an
  event of the guarantor with a single option lapses: no charge, no 6-month
  window. The TUR / AFG scripts on a change of government and the capitulation
  script of France belong here.
- A country pays only for its own guarantee, not for ending one given to it.
- A pact ended by one partner in a script: that partner stays bound for 6 months,
  the other is released. Ended by neither: both are released. Ended in diplomacy
  or by an unmarked script: both stay bound, as now.
- A bound country that started the chain of events counts as the one that ended
  the obligation, also when the last event has a single option or goes to a third
  country (round 4).
- Ending a pact without a war stays free.
- `honor_guarantee_lapsed` and a like line for a pact, with a zero change and the
  cause.
- All sites in both mods, and a check script with a baseline.

### Built (2026-12-22, not run in the game)

- Core: `$lapse_guarantee`, `$release_pact`, `$release_pact_of_group`
  (`common/macros.hml`) and `sandbox_lapse_guarantee()` /
  `sandbox_release_pact()`; the comment above
  `apply_honor_for_dropped_obligations()` no longer says only the guarantor can
  withdraw.
- `.include` marks: 55 blocks in the vanilla mod, 117 in the Rt56 mod, in
  focuses, events, decisions, ideas and on_actions. HSL could overlay every
  site.
- Round 4: in chains a bound country started, only the other side is released
  (`AAT_finland_continuation_war.10` / `.12`, `germany.88`,
  `wuw_GER_realpolitik.22`, `poland.4` / `.7` / `.77` / `.97` / `.99`,
  `mongol_foreign_influence.15`) and the starter's own guarantee has no mark
  (`rt56.rom_general_election.5`, `BALTIC_events.203`,
  `axis_minors_bulgaria.71`).
- `new_ger.171` and `KMT_event.20` to `KMT_event.25` sign the same pact again on
  the next line, so no pact ends there; their marks from the first build are
  removed.
- Log lines: `honor_guarantee_lapsed`, `honor_pact_released`, both with
  `cause=`. `extract_sandbox.py` keeps them (it keeps every `#sandbox` line).
- `.scratch/scripts/check_obligation_sites.py` with a baseline per mod (118 and
  222 blocks). The list of sites is `../57-guarantee-drop-sites.md`.

Checked on the compiled script only: every marked block holds the call with the
right released country, partner and cause after the game's line; new overlays add
nothing but mark lines; both mods compile; `sync_core.py --check` has no drift;
the check script passes and fails on an added site.
`check_acceptance_static.py` reports 0 problems in both mods.

The unticked criteria need a run.

Known failure cases:

- In `mongol_foreign_influence.15` an ally that joined MON is released together
  with the target: neither of that pair started the chain.
- An obligation made and ended within one week is in no snapshot: no line.
- A guarantee withdrawn in diplomacy and then "ended" by a marked script in the
  same week is released.
- The member who dissolves the Balkan Pact or Little Entente stays bound through
  a flag of 40 days; when the idea's `on_remove` runs relative to the decision is
  not established, the flag covers both orders.
- The overlays address blocks by position; a game or Rt56 update can move one
  into another block. The check script reports the move, the compile may not.
- The `BUL_defy_moscow` and `FIN_*_threat` blocks target their own scope. That
  they end nothing is an inference.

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

### Findings before the grilling session (2026-12-22)

- Every drop of the last run was matched against the `honor_ruling_party` lines.
  In 4 of 9 the **guaranteed** country had changed government 2 to 4 days before
  the check: KHM (SIK's guarantee), SIK (SOV's), ROM (FRA's and POL's). In none
  of the 9 had the guarantor done so. This is a match in time; whether a script
  or the engine ends the guarantee is not established. No script site was found
  that ends FRA's guarantee of ROM and fits that date.
- The other 5 (FRA/BEL, BEL/ENG, BEL/FRA, ENG/CYP, FRA/CZE) match no change of
  government on either side.
- The game has a trigger for the diplomatic action,
  `DIPLOMACY_REVOKE_GUARANTEE_ENABLE_TRIGGER` (`common/scripted_triggers/diplomacy_scripted_triggers.txt`,
  ROOT = the initiator). It can forbid the action, for example to the AI, but
  does not report that the action was taken. Whether the AI ever takes it is not
  known.
- An option the tables above lack: mark the drop where the script makes it. A
  focus, event or decision can be overlaid to record that this guarantee was not
  ended by its guarantor. It needs no engine signal, only a list of overlaid
  sites.

### Decisions, round 1 (user, 2026-12-22)

- Only the guarantor's own decision costs Honor, in diplomacy or in a script.
- A drop with an unknown cause is charged; only described cases are exempt.
- Exempt for a week after a change of government of the guaranteed country, and
  after a change of government or a capitulation of the guarantor. Asked again in
  round 2, see the correction.
- Glossary terms: "Withdrawn guarantee" and "Lapsed guarantee".

Correction to the findings above: the four matches with a change of government
have script sites, and two of them look like the guarantor's own choice.

- SIK/KHM: `sik.2`, both options end the guarantee and SIK is the recipient
  (option a declares war on KHM, option b backs down). SOV/SIK: `sik.6.a`, SOV
  accepts an offer. That these events ran is an inference from the pair and the
  week; the log does not name them.
- FRA/ROM and POL/ROM: `rt56.rom_general_election.5` ends every guarantee of ROM
  in an `every_country` loop when the Romanian communists take power. The first
  search missed it. This too is an inference from the pair and the date.
- So a one-week exemption would have spared SIK and SOV for their own decisions.

### Decisions, round 2 (user, 2026-12-22)

- The one-week exemption is dropped. The script that ends a guarantee without its
  guarantor's decision is marked instead, including the TUR / AFG scripts on a
  change of government and the capitulation script of France.
- Every site found is marked, in both mods, and a check script reports new sites
  after a game or Rt56 update.
- An event of the guarantor with a single option is no decision: the guarantee
  lapses.
- A lapsed guarantee opens no 6-month window.
- A country pays only for its own guarantee, not for ending the guarantee another
  country gave it.
- A lapse gets its own line, `honor_guarantee_lapsed`, with a zero change and the
  cause.
- Non-aggression pacts are part of this ticket. The rule is asked in round 3.

Facts for the pacts: scripts end a pact in 26 places (focus, event, decision and
so on) of the game and in 55 of Rt56, by a scan for literal
`diplomatic_relation` blocks outside `effect_tooltip`. The run to 1940-07-01 has
68 `honor_pact_dropped` lines and no `honor_window_hit`: nobody was charged for a
war after a dropped pact. `honor_war_break_pact` came once (CHI on HBC,
1937-01-02).

### Decisions, round 3 (user, 2026-12-22)

- A partner that ends a pact in a script stays bound; the other is released.
- A pact ended by neither partner releases both.
- Ending a pact without a war stays free, in a script as in diplomacy.
- The whole design is confirmed.

### Decision, round 4 (user, 2026-12-22)

The rule for single-option events and third countries released the country that
had started the chain: in `poland.4` / `poland.7` SOV demands land, gets a wargoal
when POL refuses, and could attack without the -50. The starter stays bound: a
pact releases only the other side, and the starter's own guarantee is withdrawn.

Four cases with an unclear starter were put to the user:

- `denmark.44`: SOV stays bound, DEN is released. SOV had a real choice, and DEN
  proposed trade, not an end of the pact.
- `germany.1002`: both are released. GER chose to honour the pact, its ally
  broke it, and `germany.14` comes to GER by itself.
- `bftb_turkey.77`: the guarantees of TUR, GER and ITA lapse. IRQ decides (option
  `77.a`, "fight"), and the TUR focus was support for IRQ.
- `rt56.balkan_pact.3`: ROM's guarantee lapses. ROM offered to strengthen the
  Balkan Pact; the neighbour had a real choice and refused.

### 2026-12-23: game check, Rt56 run to 1941-01-22

Marked drops release without a charge: AFG and TUR on the government change of AFG
(1937-03-24, guarantees and pacts both ways), and FRA for BEL on
`BEL_declaration_of_neutrality` (1940-01-15).

Still not seen: the AFG decision that ends the treaty with TUR, and a war declared
inside a betrayal window.

### 2026-12-24: game check, Rt56 run to 1941-01-01

A war inside a betrayal window was seen. JAP and CHI ended their pact on 1939-01-29 with no mark; JAP declared war on
1939-06-15 and logged `honor_window_hit` and `honor_war_break_pact_window` -50. So an unmarked end keeps the charge.

Still not seen: the AFG decision that ends the treaty with TUR, and a war by the released side after a marked pact end.

### 2026-12-24: game check, vanilla run to 1941-01-01

A guarantor's own choice in an event is still charged: GER demanded Slovenia, ENG and FRA refused to support YUG
(`events/Britain.txt`, `events/France.txt`), and both logged `honor_withdraw_guarantee` -10 for YUG on 1939-04-02. YUG
ceded the state on 1939-03-27.

Still not seen: the AFG decision that ends the treaty with TUR, and a war by the released side after a marked pact end.

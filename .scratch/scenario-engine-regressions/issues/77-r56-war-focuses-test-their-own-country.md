# 77 - 382 Rt56 war focuses test their own country and not their target

Status: ready-for-human
Type: bug
Blocked by: 76

## Problem

In `_sandbox-r56` 382 focuses in 99 tree files test the war goal gate on `$PREV` (373) or `$ROOT` (9) at the root of
`available`, for example `$PREV->can_PREV_get_wargoal_on_THIS()`. The port (commit `53b1d90`) took the `target = PREV` of
the reward for a tag. Inside the reward PREV is the target; at the root of `available` it is the country itself.

- Until ticket 76 the gate is closed for everyone below the Treacherous band. After ticket 76 it is open for everyone,
  and nothing protects an ally, a guaranteed country or a pact partner.
- The AI weights have the same error: `$ai_antagonism_modifier`, `$ai_rivalry_modifier` and `$ai_betrayal_modifier_vs`
  with `$PREV` (365) or `$ROOT` (9), and `$ai_cooperation_modifier` with `$ROOT` (15) or `$PREV` (5). Two focuses use
  `$ai_rivalry_modifier_max($PREV, ...)`. They compare the country with itself.

`_sandbox` has none of these gates.

## Evidence

- In the Rt56 saves of 1938-01-01 and 1939-10-26 no country took any of the 382, except
  `XIC_reclaim_the_lost_birthright`. XIC had been at war with MAN since 1938-10-30, which fulfils its bypass. Indirect.
- Nine of them are on arc paths: `COL_gran_colombia`, `KMT_retake_manchuria`, `ITA_all_roads_lead_to_rome`,
  `POR_avenge_the_1821_disaster`, `TUR_restore_suleinmans_heritage`, `ENG_tackle_fascism`, `USA_shatter_the_empires`,
  `YUG_claim_bulgaria`, `YUG_subjugate_albania`.

## Decision

Point every gate and every AI weight at the real target of the focus, by the patterns of `docs/gdd/National Focuses.md`
("Antagonism": one tag, several tags, owners of listed states, tag alias). Ships in v0.7.1 together with ticket 76.

Decided by the user on 2026-12-26, for the targets the documented patterns did not cover:

1. Focuses with many targets (open sets): the focus is closed when one of its current targets is a friend that the Honor
   band does not allow it to attack (the gate mirrors the reward). Where the reward itself skips friends, the gate passes
   by itself; a gate that can never fail is left out and the ticket says so.
2. AI weights of the open sets and of the focuses on owners of listed states (one state or several): war support plus
   the betrayal factor when a current target is a friend. No antagonism and no rivalry there. The user accepts that the
   AI does not compare strength or opinion for these. Fixed tags keep the full documented pattern.

## Acceptance criteria

- [x] No focus include uses `$PREV` or `$ROOT` as the target of the war goal gate or of the antagonism, rivalry,
      betrayal and cooperation weights, unless the ticket explains why it is right there.
- [x] A static check finds this error, reports no problems in both mods, and fails on the old state.
- [x] The ticket has a table of the focuses by target kind, with the count of each kind.
- [x] The nine arc path focuses are checked one by one against their arc spec: the gate tests the targets of the reward.
- [x] No new `Invalid Scope` source: a tag alias or a missing country goes through the alias-safe form.
- [x] GDD and changelog are updated where they describe this; both mods compile; the static checks report no problems.
- [ ] Game run: a gated focus names its real target in the tooltip, and an AI country takes at least one of the 382.

## Answer

Code, docs and checks are done. Open: the game run.

### Focuses by target kind

Source: `_sandbox-r56/.scratch/scripts/analyze_war_focus_targets.py` (reads the Rt56 reward, its effects and events;
about 5 s).

| Target kind       | Gates | Cooperation weights | Total | Gate now                                 | AI weights now                  |
|-------------------|-------|---------------------|-------|------------------------------------------|---------------------------------|
| open set          | 156   | 0                   | 156   | scripted trigger that mirrors the reward | war support, betrayal           |
| listed states     | 121   | 0                   | 121   | one line per state, tested in the state  | war support, betrayal           |
| several tags      | 45    | 0                   | 45    | one line per tag                         | full documented pattern         |
| one listed state  | 36    | 0                   | 36    | one line, tested in the state            | war support, betrayal           |
| one tag           | 11    | 0                   | 11    | one line                                 | full documented pattern         |
| no war goal       | 13    | 20                  | 33    | gate removed (13), see below             | cooperation on the invited tags |
| tag alias / other | 0     | 0                   | 0     | -                                        | -                               |
| total             | 382   | 20                  | 402   |                                          |                                 |

- The question to the user counted 154 open sets; the script was corrected afterwards (focus ids with a hyphen).
- The script reads `create_wargoal` and `declare_war_on`, not `add_to_war`. A separate pass over the 402 rewards found
  three `add_to_war`: `PRC_peaceful_reunification` and `DEN_Scandinavian_Plan` only bring a country into a war whose
  enemy is either not a new target or already gated; `POR_avenge_the_1821_disaster` was missing its BRA target in the
  royal wedding branch (`portugal.60` sends Portugal to war with BRA without a war goal). That branch is gated on BRA now.
- Six further focuses mixed a `$PREV`/`$ROOT` with real tags (`FRA_unify_the_metropole`,
  `FRA_help_the_spanish_republicans`, `PAL_bring_back_into_fold`, `SCO_celtic_liberation`,
  `XIC_form_the_anti_japanese_comrades_association`, `CZE_strengthen_the_little_entente`). Their self references are
  replaced or dropped. The FRA, PAL and SCO ones had no war goal gate before this ticket and still have none.

### Gates removed (13): the focus attacks nobody

| Focus                                                                         | What the reward does                           |
|-------------------------------------------------------------------------------|------------------------------------------------|
| `PRC_peaceful_reunification`                                                  | peaceful annexation                            |
| `CHI_opposition`, `CHI_sea_opposition`                                        | no war goal                                    |
| `XIC_a_new_path_for_china_r56`, `XIC_revive_the_beiyang_government`           | no war goal                                    |
| `SWE_the_new_order`                                                           | grants independence                            |
| `CONGO_colonial_ambitions`                                                    | claims only                                    |
| `EST_baltic_stronger_together`, `LAT_...`, `LIT_...`                          | war goal for the other Baltics against us only |
| `MON_reassure_the_soviets`, `MON_the_great_terror`, `PHI_war_of_independence` | no war goal                                    |

`MEN_liberate_the_tuvans` has no war goal either, but names TAN in `will_lead_to_war_with`; it keeps a gate on TAN. The
Baltic "stronger together" tooltip promises a war goal that the Rt56 reward gives to the others; that is Rt56's own.

### Cooperation weights (20)

- One invited tag: full weight (`XIC_non_agression_pact_with_the_cpc`, `FRA_compromise_with_germany`,
  `PER_compromise_with_britain` and `_dlc`, `PHI_expand_us_bases`, `PHI_united_states_asiatic_fleet`,
  `AFG_support_for_afghania`, `TUR_german_turkish_treaty_of_friendship`, `USA_destroyers_for_bases`).
- Two: `SPR_enemies_of_our_enemy` (GER, ITA). Three or more, average only: `ELS_the_caudillos_accord`,
  `GER_renegotiate_versailles`, `MON_cooperation_with_kuomintang`.
- Removed, the reward invites nobody: `EGY_the_guardian_of_africa`, `GER_safeguard_neutrality`, `SWE_defend_the_baltics`,
  `FRA_diplomatic_freedom`, `IRQ_nationalize_the_anglo_iraqi_oil_company`, `IRQ_revoke_anglo_iraq_treaty`,
  `IRQ_kurdish_revolt`.

### Nine arc path focuses

| Focus                             | Arc and variant | Spec targets      | Gate tests                                                                      | Result                                 |
|-----------------------------------|-----------------|-------------------|---------------------------------------------------------------------------------|----------------------------------------|
| `COL_gran_colombia`               | 14 a            | PAN, ECU          | PAN and ECU, each while not at war with COL and not its ally                    | matches                                |
| `KMT_retake_manchuria`            | 13 b            | MAN, PRC          | owners of region 155 and states 947 610 609 745 612 611, not faction or subject | MAN covered; PRC is not in this reward |
| `ITA_all_roads_lead_to_rome`      | 2 b             | YUG, SWI          | European neighbours, no faction, guarantee or NAP                               | matches; only a subject can close it   |
| `POR_avenge_the_1821_disaster`    | 23 a            | BRA               | controller of state 500 not allied to POR; BRA in the royal wedding branch      | matches                                |
| `TUR_restore_suleinmans_heritage` | 16 b            | GRE, YUG          | owners of the 12 reward states (YUG and ROM at start), not faction or subject   | YUG covered; GRE is not in this reward |
| `ENG_tackle_fascism`              | boost of 21 a   | GER               | every European fascist, only while neither GER nor ITA is fascist               | matches; nothing to test while GER is  |
| `USA_shatter_the_empires`         | 12              | ENG FRA / JAP GER | ENG, ITA, FRA, GER and subjects, each under its reward condition                | matches the reward; JAP is not in it   |
| `YUG_claim_bulgaria`              | 15 a, b         | BUL               | controllers of 48 801 211 212, not allies                                       | matches                                |
| `YUG_subjugate_albania`           | 15 b            | ALB               | controllers of 44 805 910, not allies                                           | matches                                |

`ENG_tackle_fascism` was in the question as a plain open set. Its reward gives war goals only in the last branch, when
neither GER nor ITA is fascist; the gate and the betrayal weight carry that condition.

### Open sets checked by hand (reward beside the generated trigger)

`ITA_all_roads_lead_to_rome`, `KMT_retake_manchuria`, `USA_shatter_the_empires`, `ENG_tackle_fascism`,
`IRQ_liberate_levant`, `PAL_restore_sicilyan_emirate`, `FRA_destroy_albion`, `HOA_secure_the_ogaden`,
`FRA_anti_communism_r56`, `CHI_the_southern_mandate`, `LUX_destroy_stalinism`, `PRU_unite_the_ecuadorian_proletariat`,
`SWE_turn_the_baltic_red`, `HOA_push_for_the_highlands`, `DEN_Scandinavian_Plan`, `ROM_the_holy_land`. All match.

No gate was left out as "can never fail": no reward of the set skips every kind of friend. ITA skips faction,
guarantee and pact but not subjects, so its gate stays.

### Technical choices

- State scope, no new owner lists: `856 = { owner = { <gate> } }`, one line per state. No weekly update is added. The
  existing owner lists are untouched (ticket 78).
- New core trigger `sandbox_can_ROOT_get_wargoal_on_THIS`, one body with `can_PREV_get_wargoal_on_THIS` (macro
  `wargoal_allowed_for`), with the ticket 76 rule that the country itself passes. The `sandbox_` prefix is needed: vanilla
  already defines `can_ROOT_get_wargoal_on_THIS` (a narrower test that its own trees use). New core trigger
  `is_betrayal_target_of_ROOT`.
- Open sets: `custom_trigger_tooltip` with `sandbox_war_target_friend_tt`, so the raw condition is not printed. The
  iterator follows the reward (`all_neighbor_country`, `all_enemy_country`, `all_other_country`).
- Mirrored conditions are scripted triggers in `_sandbox-r56/common/scripted_triggers/99_sandbox_war_targets.hsl`;
  focuses with the same limit share one. Includes keep leaf lines only (an `.include` reads `name:` as a path).
- Branch conditions of a reward are kept as guards (USA, COG, POR, RAJ, EGY, SPA game rules, SWI and others). Plain
  "country exists" guards and inner "already has the war goal" conditions are dropped. In `SWI` the alternative
  `is_subject_of = var:SWI_biggest_fascist` is dropped: the variable is set only inside the reward.
- Owners-of-listed-states focuses with a conditional fixed tag (`CHI_strike_forth`, `SCO_push_for_brittany`,
  `SOV_straits_old`, `SOV_panslavic_nationalism`, `POR_avenge_the_1821_disaster` and similar) use betrayal only.
- Cost: an open-set gate walks all countries (or neighbours) when the focus is evaluated, only for the countries whose
  tree holds it.

### Proven and inferred

| Statement                                                               | State    | How                                                                            |
|-------------------------------------------------------------------------|----------|--------------------------------------------------------------------------------|
| No include aims a gate or weight at `$PREV`/`$ROOT`                     | proven   | search: 0; static check 9                                                      |
| Compiled gates and weights carry the targets and limits of the script   | proven   | round-trip on the `.txt`: 382 gates, 326 AI blocks, 56 fixed-tag: 0 mismatches |
| Those targets are the targets of the Rt56 reward                        | partly   | derived by script; hand check of the open sets listed above and the nine       |
| `can_PREV_get_wargoal_on_THIS` behaves as before the macro              | proven   | compiled trigger structurally unchanged                                        |
| Aliases (`SPB`, `SPC`, `VIC`) are never entered unguarded               | proven   | read of the added lines; `CUG` has a fallback and always resolves              |
| In the state scope ROOT is the attacker and the tooltip names the owner | inferred | Rt56 uses `owner = { has_war_with = ROOT }` in the same place                  |
| The tooltips read well in game                                          | inferred | not seen                                                                       |
| The AI takes the focuses                                                | inferred | not run                                                                        |
| No noticeable cost                                                      | inferred | not measured                                                                   |

### Checks

| Check                                    | Result                                                                             |
|------------------------------------------|------------------------------------------------------------------------------------|
| compile `_sandbox` and `_sandbox-r56`    | clean                                                                              |
| `check_acceptance_static.py`, both mods  | `problems: 0` once each `core` pin is on the core commit of this ticket            |
| `--self-test`                            | 0 failures                                                                         |
| check 9 on the state of commit `486a841` | fails: 1618 lines in 408 focuses (402 above and the six mixed); passes on the tree |
| `check_if_else.py`, both mods            | 0 problems                                                                         |
| `check_rival_slot_uniqueness.py`         | not run: there is no `logs/sandbox_extract.txt`                                    |
| `sync_core.py --check`                   | drifted=0 in both                                                                  |

Docs: `National Focuses.md` (core, synced) and `National Focuses - RU.md` (both mods) describe the two new patterns.
Changelog of `_sandbox-r56`: the second v0.7.1 line about these gates is extended and a line about the AI added; the
first one is still true.

## Comments

> *This was generated by AI during triage.*

### 2026-12-26: review

A second script, written apart from the first, compared the compiled gates with the Rt56 rewards: 154 focuses with gates
on listed states, no state too many and no state missing. Nine more open sets, taken at random, match their rewards. The
braces of every compiled focus tree and trigger file are balanced.

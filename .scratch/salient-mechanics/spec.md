# Salient Sandbox Mechanics (Iteration 2)

Status: ready
Type: spec

## Context

The first iteration of `_sandbox` rebuilt the non-historical AI engine around
six orthogonal systems (Honor, Tyranny, Rivals, Economic posture, Civil wars,
Scenarios). In observer runs the systems steer the AI cleanly, but for a human
player they sit in the background:

1. **Zero player agency between focuses**: players have no levers to cool or
   escalate a Rivalry (leaving 1-2 partner cooperation focuses locked for ~50
   months), adjust Tyranny outside vanilla focus trees, reaffirm Honor, or
   participate in Civil-war backing.
2. **Low-amplitude band modifiers**: +/-2% to +/-5% research on Tyranny and
   license-cost discounts on Honor are statistical noise next to standard HoI4
   national spirits; `Treacherous` leaders keep near-normal diplomacy (`-20`
   opinion) and suffer little penalty on manual `Justify War Goal` actions.
3. **UI silence**: all state is tucked into the `leader_personality` trait
   tooltip, hiding numeric rivalry values, incoming rivalries targeting the
   player, embargoes, and world-crisis progression.
4. **Toothless scenario climaxes**: `Submit` on peak ultimatums costs only
   `-10%` war support (a free pass to avoid war), `Defy` lacks a wargoal in the
   GER/ITA/JAP arcs (plus swapped GER `.2`/`.3` target events and variant-blind
   `.1` crises), and `Join lever` invitees leave their old faction without ever
   being called into the ignited war while human third parties are excluded.

Goal: make Honor, Tyranny, Rivals, Civil-war backing, Economic posture and
Scenarios salient, high-stakes and interactive for the human player without
adding `interface/*.gui` files (ADR-0010) or expanding the 825-plan per-tag
footprint (ADR-0007, ADR-0011).

This document records the design agreed in the 2026-11-24 `/grill-with-docs`
session. No gameplay code is changed yet.

## Vocabulary

Resolved in `CONTEXT.md` (both `_sandbox` and `_sandbox-r56`):

- **Statecraft** - the player-only decision category that surfaces live sandbox
  state and offers paid political and diplomatic levers between focuses.
- **Appeasement** - the bloodless arc resolution when every live target of the
  active variant yields to its peak ultimatum (`sc_appeased` + `sc_end`, phase
  3, repicks on random sessions like ignition or derail).
- **Join lever** - aligns top-N AI outsiders (plus optional human statecraft
  alignment) with the aggressor at peak without a pre-war faction, then calls
  them into the war at ignition through a call-to-arms event.
- **Backer** - any major power backing the kin side of a civil war
  (automatically for AI majors, by statecraft decision for a human major).

## 1. Statecraft Dashboard and Levers (`sandbox_statecraft`)

One new decision category (`sandbox_statecraft`, visible when
`is_sandbox_mode_on()` and `is_ai = no`) acts as both status readout and active
lever panel (ADR-0010).

### Category Header (`scripted_localisation`)

Renders four live blocks for `ROOT`:

1. **Honor & Tyranny**: current value, band name, net monthly change, and component
   rates (`obligation_gain` + drift for Honor; `war_rate` + `stability_rate` +
   `tyranny_law_rate` + home drift for Tyranny).
2. **Our Rivals**: all three slots (`rivals[0]` personal, `rivals[1..2]`
   national) with numeric intensity `0..100` and band (`Cold` / `Rival` /
   `Feud`).
3. **External Threats**: countries stored in `incoming_threats[]` (rebuilt
   monthly for human countries only: any country listing the human in `rivals[]`
   at `Rival` or `Feud`, or currently embargoing the human).
4. **World Crisis**: hidden during `smolder` (phase 0); once `phase >= 1`
   (`crises` or `peak`), displays the active crisis aggressor, threatened
   targets, and current crisis stage in diegetic diplomatic terms.

### Player-Only Decisions (`is_ai = no`)

All targeted decisions bind to bounded arrays (`rivals`, `rival_candidates`,
active civil-war tags, or `global.sandbox_targets`) - never an uncached world
scan.

| Group             | Decision                      | Target / Scope               | Gate & Cooldown                                                                                          | Cost & Effect                                                                                                  |
|-------------------|-------------------------------|------------------------------|----------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------|
| Rivalry           | `Seek Detente`                | `target_array = rivals`      | `rivalry > 0`, not at war with `FROM`, not in `scenario_enemies[]`; 180d per-target CD                   | `50 PP`; `$add_rivalry(slot, -20)` (clears slot on reaching 0, unlocking cooperation focuses)                  |
| Rivalry           | `Stoke Rivalry`               | `target_array = rivals`      | `rivalry < 100`, not friend of `FROM`; 180d per-target CD                                                | `35 PP`; `$add_rivalry(slot, +20)`, `+0.02` war support                                                        |
| Rivalry           | `Declare National Rival`      | `rival_candidates`           | Free slot `1..2`, or lowest slot `1..2` has `rivalry <= 50` (not `scenario_enemies[]`, not at war)       | `75 PP`; displaces lowest `<= 50` slot (24m `former_rivals[]` CD) and sets `FROM` in `1..2` at `rivalry = 50`  |
| Rivalry (`Feud`)  | `Press Casus Belli`           | `target_array = rivals`      | Slot holding `FROM` has `rivalry >= 75`, `FROM->can_PREV_get_wargoal_on_THIS()`, not at war; 60d timer   | `75 PP`; on completion grants `$create_wargoal(FROM, topple_government)` (or `take_claimed_state` if claimed)  |
| Tyranny           | `Emergency Crackdown`         | Country                      | Not `Libertarian` (`tyranny >= -75`); 365d CD                                                            | `-0.05` stability; `+50 PP`, `$add_tyranny(+15)`                                                               |
| Tyranny           | `Constitutional Concessions`  | Country                      | Not `Despotic` (`tyranny < 75`); 365d CD                                                                 | `75 PP`; `+0.05` stability, `$add_tyranny(-15)`                                                                |
| Tyranny           | `Suppress Opposition`         | Country                      | `is_authoritarian_leader()` (`tyranny >= 25`); 365d CD                                                   | `75 PP`, `-0.05` stability; `+0.10` ruling-party popularity, `$add_tyranny(+10)` (replaces `-available:` hack) |
| Honor             | `Reaffirm Commitments`        | Country                      | At least 1 active guarantee or faction ally, `honor_justify_pulses == 0`; 730d CD                        | `100 PP`; `$add_honor(+10)`                                                                                    |
| Civil-war backing | `Back Kin Side`               | Active `has_civil_war` kin   | `is_major = yes`, `$has_stability(0.20)`, same government group, not at war with target                  | `25 PP`; adds to `cw_back_kin[]` / `cw_back_rival[]` (opinion, military access, monthly stockpile rifle aid)   |
| Civil-war backing | `Withdraw Backing`            | `target_array = cw_back_kin` | Currently backing `FROM`                                                                                 | `0 PP`; removes from `cw_back_kin[]` / `cw_back_rival[]` and strips `cw_back_*` opinion modifiers              |
| World Crisis      | `Align with Revisionist Camp` | Active crisis aggressor      | `phase` in `{1, 2}`, human is neither aggressor nor target, not enemy ideology, not aligned/guaranteeing | `50 PP`; adds `ROOT` to `global.sandbox_joiners[]`, mutual access, NAP, bilateral `scenario_ally`              |
| World Crisis      | `Guarantee Crisis Target`     | `global.sandbox_targets`     | `phase` in `{1, 2}`, human is neither aggressor nor target, not in `sandbox_joiners[]`                   | `25 PP` (discounted); `give_guarantee(FROM)` (awards standard `+15 Honor` when honored in war)                 |

**Candidate pool rule (`rival_candidates[]`)**: rebuilt monthly only for
`is_ai = no` as `(neighbors U global.majors) \ (self U allies U subjects/overlord U rivals[] U former_rivals[])`.

**Human Civil-war backing integration**: `sandbox_cw_backing_sweep()` keeps
auto-picking only for `is_ai = yes` majors, while both the weekly ended-war
prune (`sandbox_cw_backing_for_major` prune half), `sandbox_cw_backing_on_gov_change()`
and `sandbox_cw_backing_monthly()` also run for human majors whose
`cw_back_kin[].size() > 0`.

## 2. Honor Stakes: Pariahs vs Coalition Anchors

No new per-tag `ai_strategy` plans are added (ADR-0011). Instead, bilateral
Opinion on Honor traits is scaled to drive the engine's native diplomatic
acceptance, paired with country-level trait modifiers and stricter manual
justification rules.

### Band Modifiers (`99_sandbox_traits.hsl` and `99_sandbox_opinion_modifiers.hsl`)

| Band         | Threshold        | Opinion (vanilla / Rt56) | Leader trait modifiers                                                                                                                                                                                                  |
|--------------|------------------|--------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Treacherous  | `< -75`          | `-60` / `-120`           | `enemy_justify_war_goal_time -0.30`, `subjects_autonomy_gain +0.30`, `guarantee_cost +0.50`, `opinion_gain_monthly_factor -0.25`, `trade_opinion_factor -0.30`, `license_purchase_cost +0.35`                           |
| Dishonorable | `-75 <= h < -25` | `-30` / `-60`            | `enemy_justify_war_goal_time -0.15`, `subjects_autonomy_gain +0.15`, `guarantee_cost +0.25`, `opinion_gain_monthly_factor -0.10`, `trade_opinion_factor -0.10`, `license_purchase_cost +0.15`                           |
| Inglorious   | `-25 <= h < 25`  | `0` / `0`                | none                                                                                                                                                                                                                    |
| Honorable    | `25 <= h < 75`   | `+20` / `+40`            | `guarantee_cost -0.25`, `guarantee_tension -0.10`, `send_volunteers_tension -0.15`, `subjects_autonomy_gain -0.15`, `defensive_war_stability_factor +0.10`, `trade_opinion_factor +0.15`, `license_purchase_cost -0.15` |
| Righteous    | `>= 75`          | `+40` / `+80`            | `guarantee_cost -0.50`, `guarantee_tension -0.25`, `send_volunteers_tension -0.30`, `subjects_autonomy_gain -0.30`, `defensive_war_stability_factor +0.20`, `trade_opinion_factor +0.30`, `license_purchase_cost -0.35` |

### Manual Wargoal Justification on Friends

In `on_justifying_wargoal_pulse` (when `FROM` is a friend and not in
`scenario_enemies[]`):

- **Day-1 shock**: if `FROM` is not yet in `justify_shocked_friends[]`, charge
  `$add_honor(-10, honor_justify_friend_start)` immediately and append `FROM` to
  `justify_shocked_friends[]` (cleared monthly once `ROOT` is no longer
  justifying against `FROM`). Prevents "start and cancel" intimidation exploits.
- **Ongoing drip**: increase the 30-pulse penalty from `-2` to `-5`
  (`$add_honor(-5, honor_justify_friend)`).

## 3. Tyranny Trade-Offs and Law Drift

### Band Modifiers (`99_sandbox_traits.hsl`)

| Band          | Threshold        | Leader trait modifiers                                                                                                                                                                                                                                                      |
|---------------|------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Libertarian   | `< -75`          | `research_speed_factor +0.10`, `consumer_goods_factor -0.10`, `compliance_growth +0.04`, `trade_opinion_factor +0.15`, `justify_war_goal_time +0.30`, `drift_defence_factor -0.30`, `political_power_factor -0.15`, `foreign_subversive_activites +0.15`                    |
| Liberal       | `-75 <= t < -25` | `research_speed_factor +0.05`, `consumer_goods_factor -0.05`, `compliance_growth +0.02`, `trade_opinion_factor +0.05`, `justify_war_goal_time +0.15`, `drift_defence_factor -0.15`, `political_power_factor -0.05`                                                          |
| Moderate      | `-25 <= t < 25`  | none                                                                                                                                                                                                                                                                        |
| Authoritarian | `25 <= t < 75`   | `political_power_factor +0.10`, `justify_war_goal_time -0.10`, `war_stability_factor +0.10`, `drift_defence_factor +0.15`, `research_speed_factor -0.05`, `consumer_goods_factor +0.05`, `resistance_target +0.05`, `compliance_growth -0.02`, `trade_opinion_factor -0.05` |
| Despotic      | `>= 75`          | `political_power_factor +0.20`, `justify_war_goal_time -0.25`, `war_stability_factor +0.20`, `drift_defence_factor +0.35`, `research_speed_factor -0.10`, `consumer_goods_factor +0.10`, `resistance_target +0.10`, `compliance_growth -0.05`, `trade_opinion_factor -0.10` |

### Domestic Law Drift (`tyranny_law_rate`)

Computed weekly inside `update_tyranny_gain_monthly_factor()` using `has_idea`
checks (the law IDs below are identical in vanilla and Rt56, requiring zero
`common/ideas/*.include` files):

- **Economy & trade**:
  - `tot_economic_mobilisation` or `totaler_krieg_economy`: `+0.20`
  - `war_economy`: `+0.05`
  - `closed_economy` or `autarkic_economy` / `autarkic_economy_improved`: `+0.10`
  - `civilian_economy`: `-0.10`
  - `free_trade` or `uncontrolled_exports`: `-0.10`
- **Conscription**:
  - `scraping_the_barrel`: `+0.25`
  - `all_adults_serve`: `+0.15`
  - `service_by_requirement`: `+0.10`
  - `disarmed_nation` or `volunteer_only`: `-0.10`

`tyranny_gain_monthly_factor = war_rate + stability_rate + tyranny_law_rate + drift`.

### Authoritarian Gate Resolution

Instead of replacing vanilla `available` blocks via `-available:` + `+available:`
across dozens of political focuses (which duplicates upstream conditions and
breaks on patches), the deferred Authoritarian coup advantage is fulfilled by
the `Suppress Opposition` statecraft decision above (`tyranny >= 25` grants
`+10%` ruling-party popularity on demand to reach focus thresholds faster).

## 4. Rivalry (`Feud`) Teeth and Threat Notifications

### National Spirit (`sandbox_feud_war_spirit`)

Maintained on `on_declare_war`, `on_peaceconference_ended` and `on_monthly`:
active whenever `ROOT` is at war with at least one country currently in
`ROOT.rivals[]` whose slot holds `rivalry >= 75` (ADR-0011):

- `army_core_defence_factor = +0.10`
- `army_attack_factor = +0.05`
- `surrender_limit = +0.05`
- `war_support_weekly = +0.002`

### Diplomatic Alert Events (Anti-Spam Hygiene)

1. **Incoming `Feud` warning**: when an AI country's slot holding a human
   country crosses upward to `rivalry >= 75`, fire a diplomatic warning
   `country_event` on the human **only if** the AI actor is `is_major = yes`,
   `is_neighbor_of(human)`, or already in the human's own `rivals[]`, and no
   `Feud` alert has fired for this `(actor, human)` pair in the last **12
   months**. Options let the player acknowledge or mirror `+15` rivalry (or
   slot the actor via `become_event_rival` if a national slot is free).
2. **Incoming `Embargo` notice**: whenever `sandbox_economic_embargo_send()`
   targets a human country, fire a notification `country_event` on the human
   (unconditional: AI embargoes are capped at 2 per actor).

## 5. Scenarios: World Visibility, Real Ultimatums, `Appeasement` & War Joiners

ADR-0009 stays intact: a human country is never rolled as a random aggressor.

### Bug Fixes in Existing Shipped Arcs

1. **`Defy` wargoals**: add `$create_wargoal(PREV, topple_government)` (or claim
   wargoal) to the `Defy` option of every peak ultimatum in `nazi_germany`,
   `fascist_italy`, and `militarist_japan` (matching `napoleonic_france`,
   `soviet_west`, `monarchical_great_britain`).
2. **Variant-aware `crises` and `nazi_germany` target routing**:
   - Gate `sandbox_fire_nazi_germany_crises()` and `sandbox_fire_fascist_italy_crises()`
     on `global.sandbox_target_variant` so variant B (`FRA`/`ENG` for GER;
     `YUG`/`SWI` for ITA) checks and heats its actual targets instead of
     hardcoding `CZE` and `ENG`.
   - Split/remap `sandbox_nazi_germany.2` and `.3` localisation and target
     triggers so `CZE`, `POL`, `FRA` and `ENG` each see text matching their own
     capital and frontier rather than `CZE`/`FRA` reading Warsaw/Corridor text.

### World `news_event` Cadence

Strictly 2-3 world broadcasts per arc, using purely diegetic prose (naming
capitals and frontiers, never internal arc ids):

1. **Crises broadcast**: fired once when the aggressor presses claims at phase 1.
2. **Peak broadcast**: fired once when peak ultimatums go out at phase 2.
3. **Appeasement broadcast**: fired only if every live target yields at phase 2,
   announcing the territorial/diplomatic settlement. (War outbreak uses
   vanilla's own war news.)

### Meaningful `Submit` Price and `Appeasement` Outcome

- Lower base AI `Submit` weight from `30` to `15` (boosted x2 if target has
  `< 25%` of the aggressor's divisions and is not in a faction or guaranteed by
  a major).
- **Border/claim targets** (`CZE`, `POL`, `FRA` Alsace, `EST`/`LAT`/`LIT`
  annexation/puppet, `ROM` Bessarabia, `BEL`/`HOL`/`LUX`, `YUG`/`SWI`, `IRE`,
  `CHI` northern states): `Submit` transfers the disputed border states (or
  puppets micro-targets `LUX` / Baltics) and signs a non-aggression pact.
- **Great-power / overseas hegemony targets** (`ENG`, `USA`, `SOV`, `JAP`,
  `AST`, `MON`): `Submit` applies a 365-day `sandbox_appeasement_concessions`
  timed idea (`cic_to_target_factor = 0.20` to the aggressor,
  `stability_factor = -0.15`, `war_support_factor = -0.20`), drops guarantees on
  the aggressor's neighbors, and signs a non-aggression pact.
- **Tracking & `Appeasement` end state**: each target that selects `Submit`
  appends itself to `global.sandbox_submitted_targets[]`. Once every existing
  target in `global.sandbox_targets[]` has submitted (and none defied), the
  director logs `sc_appeased` + `sc_end`, fires the Appeasement `news_event`,
  sets `global.sandbox_scenario_phase = 3`, and triggers
  `sandbox_scenario_maybe_repick()` on random sessions.

### `Join lever` War Entry & `Honor` Double-Obligation Rule

- At `peak`: accepting the join invitation (`.4`) records `THIS` in
  `global.sandbox_joiners[]`, adds `scenario_ally` **bilaterally**, grants
  mutual military access and a mutual non-aggression pact, and leaves any prior
  faction Honor-free. No pre-war faction is created, preserving `is_in_faction = no`
  focuses. (`global.sandbox_joiners[]` is cleared on startup and every repick.)
- At **`Ignition`** (`sandbox_scenario_ignite()` and the monthly war sweep):
  each live country in `global.sandbox_joiners[]` not already at war with the
  aggressor or target receives a call-to-arms `country_event`:
  - **Option A - Honor the pact (`add_to_war`)**: joins the aggressor's war
    against the scenario target. If the target is currently a **friend**
    (`$is_friend_of`) of the joiner, apply the standard betrayal charge (`-50`
    for a NAP, `-40` for a guarantee; AI with `is_honored_leader()` weights
    Option A at `0` against a friend). Otherwise award `+10 Honor`
    (`honor_join_scenario_call`).
  - **Option B - Stand aside**: stay out of the war, remove `scenario_ally`,
    and pay `$add_honor(-15, honor_shirk_scenario_pact)`.

## 6. Repository Split (`external-dirs.md`)

| Layer                            | Repository          | Files                                                                                                                                                                                                      |
|----------------------------------|---------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Shared traits, spirits, effects  | `sandbox-mod-core`  | `common/country_leader/99_sandbox_traits.hsl`, `common/ideas/99_sandbox_ideas.hsl`, `common/scripted_effects/99_sandbox_scripted_effects.hsl`, `99_sandbox_engine.hsl`, `common/macros.hml`                |
| Shared Statecraft decisions & UI | `sandbox-mod-core`  | `common/decisions/categories/99_sandbox_categories.hsl`, `common/decisions/99_sandbox_statecraft.hsl`, `common/scripted_localisation/99_sandbox_scripted_localisation.hsl`, `events/99_sandbox_alerts.hsl` |
| Opinion modifier magnitudes      | `_sandbox` & `-r56` | `common/opinion_modifiers/99_sandbox_opinion_modifiers.hsl` (`-30/-60/+20/+40` vanilla; `-60/-120/+40/+80` Rt56)                                                                                           |
| Scenario catalogs, events & l10n | `_sandbox` & `-r56` | `common/scripted_effects/99_sandbox_scenarios.hsl`, `events/99_sandbox_scenario_*.hsl`, `localisation/english/99_sandbox_l_english.yml`                                                                    |
| Domain docs & ADRs               | `_sandbox` & `-r56` | `CONTEXT.md`, `docs/adr/0010-*.md`, `docs/adr/0011-*.md`, `docs/gdd/*.md`                                                                                                                                  |

## 7. Delivery Waves

1. **Wave 1 - Honor & Tyranny Stakes + Law Drift**: updated trait modifiers,
   per-mod opinion scaling, day-1 friend justification shock, `tyranny_law_rate`
   weekly calculation, census/tooltip updates.
2. **Wave 2 - Rivalry (`Feud`) Spirit & Diplomatic Alerts**:
   `sandbox_feud_war_spirit`, incoming `Feud` (12m cooldown, major/neighbor/own
   rival filter) and `Embargo` notification events.
3. **Wave 3 - `Sandbox Statecraft` Category & Player Levers**: header dashboard
   via `scripted_localisation`, `rival_candidates[]` builder, Rivalry / Tyranny
   / Honor / `Suppress Opposition` / human `Civil-war backing` / `Press Casus
   Belli` decisions.
4. **Wave 4 - Scenarios Overhaul**: GER/ITA variant fixes, `Defy` wargoals across
   all 6 arcs, real `Submit` concessions + `Appeasement` resolution, world
   `news_event` broadcasts, `sandbox_joiners[]` `Ignition` call-to-arms with
   Honor conflict handling, and Statecraft crisis intervention buttons.

## 8. Telemetry and Acceptance

New `#sandbox` tokens (under their respective system gates):

- `honor_justify_friend_start` (`d=-10.00` on day 1 of justifying on a friend),
  `honor_join_scenario_call` (`+10`), `honor_shirk_scenario_pact` (`-15`).
- `tyranny_law_rate` reported alongside `war_rate` and `stability_rate` in
  `sandbox_log_census()`.
- `rivals_feud_spirit_on` / `rivals_feud_spirit_off`, `rivals_alert_feud`,
  `ec_alert_embargo`.
- `statecraft_<decision_id>` under a `sandbox_log_statecraft` flag (or the
  target axis's own log gate).
- `sc_appeased` + `sc_end <arc>_appeased`, `sc_join_call_accept`,
  `sc_join_call_shirk`.

Acceptance highlights:

- Zero `interface/*.gui` files in both mods; `check_economic_posture.py` stays
  at 825 plans; `error.log` clean in both full-DLC and no-DLC runs.
- Human player can cool a national rival from `50` to `0` via `Seek Detente` and
  unlock a previously blocked bilateral cooperation focus.
- Democracy running `tot_economic_mobilisation` + `service_by_requirement` at
  war shows positive `tyranny_law_rate` and climbs out of `Libertarian`/`Liberal`.
- Starting and immediately cancelling `Justify War Goal` on a NAP partner costs
  `-10 Honor` once per justification cycle.
- All six scenario arcs grant a wargoal on `Defy`; when every live target of an
  arc chooses `Submit`, territories/concessions transfer and the arc closes with
  `sc_appeased` + repick rather than stalling 12 months to `peak_timeout`.
- At `Ignition`, aligned `sandbox_joiners[]` enter the war via `add_to_war` (or
  refuse at `-15 Honor` / skip betraying a guaranteed friend when Honorable).

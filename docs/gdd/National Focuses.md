
# Common blocks

## `ai_will_do`

### Basic modifiers

**Each** national focus:
```
    ai_will_do:
      +modifier:
        $ai_sandbox_modifier()
```

Each **root** in national focuses tree:
```
      +modifier:
        $root_modifier()
```

**Mutually exclusive** focuses that:
- are actually available at the same time (`N` is that concurrent count, not the size of the `mutually_exclusive` list)
- are **optional** (doctrine, MIC, "improve fighters vs bombers") rather than a political or story beat
- are not already partitioned by party-popularity weights
- are not already partitioned by Tyranny factors (a "repression vs. reform" fork)
- are not already gated by a party-popularity `available` check of `> 0.5`
- are not already gated by conflicting `has_government` checks (different ruling ideologies cannot appear at once)
- **none** of the concurrent options has `FOCUS_FILTER_POLITICAL` or `FOCUS_FILTER_POLITICAL_CHARACTER` in `search_filters` (if any sibling has either filter, drop `$crossroad_modifier` from the whole exclusive group - e.g. `GER_heed_von_neuraths_concerns` / `GER_reorganize_the_wehrmacht`)
```
      +modifier:
        $crossroad_modifier(N)
```

`$ai_sandbox_modifier()` is `factor(0)` **and** `add(40)` in the **same** `modifier` block. Do not split them across modifiers: the engine multiplies every `factor` into the final weight, so a standalone `factor(0)` leaves the focus at 0 in aiview even after a later `add(40)` fires. To gate a root on a completed political focus, put `factor(0)` + `add(N)` in one modifier with that `has_completed_focus` trigger, and a separate `factor(0)` only in the complementary `NOT` case. `$ai_sandbox_set(N)` is that same-block combination generalised to any `N` (`factor(0)`, `add(N)`, `is_sandbox_mode_on()`); it is what the political roots use, e.g. `$ai_sandbox_set(40)` plus `$ai_sandbox_set(13.33)` as two disjoint shares in `common/national_focus/germany.include`. `$basic_modifier()` is a deprecated alias of `$ai_sandbox_modifier()`.

## Advisors and slot-limited focuses

The same `ai_will_do` discipline covers advisor-like slots. Several focus families hand out one of a fixed number of advisors and vanilla would happily let the AI replace an occupant forever, so the AI is stopped at the slot count instead. The shipped case is the German inner circle: seven foci (`GER_ascension_of_todt` / `_speer` / `_goring` / `_himmler` / `_goebbels`, `GER_party_chancellor_hess` / `_bormann`) that all compete for `GER_ascended_advisor_1/2/3`. Each of the seven carries

```
      modifier:
        factor(0)
        GER_sandbox_three_inner_circle_chosen()
        is_sandbox_mode_on()
```

where the scripted trigger is `count_triggers: { amount(3) ... }` over the seven, and the `select_effect` / `completion_reward` call `$sandbox_log_ger_inner_circle_select(...)` / `_done(...)` under the `sandbox_log_national_focuses` gate. The macros count completions (`GER_sandbox_count_inner_circle_foci()`) and log `GER_inner_circle_full` at exactly 3 and `GER_inner_circle_overflow` at 4 or more, so a gate regression shows up in `game.log` as an overflow line rather than as a silent fourth advisor.

### Party-popularity modifiers

Weight a focus by `mtth:democracy_factor`, `mtth:monarchy_factor`, `mtth:communism_factor`, and/or `mtth:fascism_factor` when the AI's choice is a **political path**: the options stand for different ruling ideologies or party constituencies.

Do **not** use these factors for doctrine, MIC, or pure diplomacy forks.

If `available` already requires a party above 50% (`democratic > 0.5`, `neutrality > 0.5`, `communism > 0.5`, or `fascism > 0.5`), skip both `$crossroad_modifier` and the party-popularity factor: the game has already filtered the choice.

The same applies when exclusive options require different ruling ideologies (`has_government`): they are never concurrent, so `$crossroad_modifier` is unnecessary, and a party-popularity factor for that same ideology adds nothing.

**Unconstitutional** government-change focuses ("seize power", "ban the party", "suspend elections", coups) get `$ai_high_tyranny_tilt()` from "Domestic-politics modifiers" so despots prefer the coup and liberals wait for the ballot. The intended Authoritarian bypass of the popularity gate (`docs/gdd/Tyranny System.md`, "Gating focuses by band") is **deferred**: the popularity checks live in vanilla `available` blocks, and an include can only append conditions to an existing block, not wrap a vanilla condition in an `OR`. Do not try to emulate it with `+available:`; wait for a replace capability in the compiler.

Assign each option the parties that support it.

Scale the shares so the exclusive set sums to `N` (each option averages the weight of a singleton). Drop `$crossroad_modifier`.

**Disjoint** party sets (no party supports more than one option): sum of supporting factors, times `N`:

```
      +modifier:
        f = (mtth:democracy_factor + mtth:communism_factor) * 2
        factor(f)
        is_sandbox_mode_on()
```

```
      +modifier:
        f = (mtth:monarchy_factor + mtth:fascism_factor) * 2
        factor(f)
        is_sandbox_mode_on()
```

**Overlapping** party sets (the same party supports more than one option): supporting parties in the numerator; in the denominator count each party once per option that claims it; multiply by `N`:

```
      +modifier:
        f = (mtth:democracy_factor + mtth:communism_factor) /
          (mtth:democracy_factor + 2 * mtth:monarchy_factor + mtth:communism_factor + mtth:fascism_factor) * 3
        factor(f)
        is_sandbox_mode_on()
```

A focus that only **tilts** toward a party, without partitioning a fork, uses a boost instead of a share. Do not add `$crossroad_modifier` on the same exclusive set: `1 + factor` already sits at singleton weight or above.

```
      +modifier:
        f = 1 + mtth:communism_factor
        factor(f)
        is_sandbox_mode_on()
```

### Diplomacy modifiers

`$opinion_factor($TAG)` normalizes `opinion@$TAG` into `[-1.0, 1.0]` by dividing by `$sandbox_opinion_scale()` (`common/_sandbox_scale.hml`: 100 in vanilla, 200 in Rt56).

**Cooperation** with *single* country (for focuses leading to alliances). Rivals (`docs/gdd/Rivals System.md`) block cooperation: the `available` gate uses `$not_rival_of_PREV($TAG)` - `$is_rival_of()` (at war, or either side lists the other in `rivals[]`) wrapped in the `country_exists` guard so tag aliases are safe - and the AI weight is zeroed when the target is in our `rivals[]`. The rival opinion modifiers (-20/-10 in vanilla, -40/-20 in Rt56) already lower `$ai_cooperation_modifier`, so no extra rivalry factor is needed here.
```
    available:
      $not_rival_of_PREV($TAG)
    ai_will_do:
      +modifier:
        $ai_cooperation_modifier($TAG)
      +modifier:
        factor(0)
        $TAG in rivals[]
        is_sandbox_mode_on()
```
Use `+available:` if the vanilla focus has no `available` block.

**Cooperation** with *two* countries:
```
    available:
      $not_rival_of_PREV($TAG1)
      $not_rival_of_PREV($TAG2)
    ai_will_do:
      +modifier:
        cooperation = 1 + ($opinion_factor($TAG1) + $opinion_factor($TAG2)) / 2
        factor(cooperation)
        is_sandbox_mode_on()
      +modifier:
        factor(0)
        or:
          $TAG1 in rivals[]
          $TAG2 in rivals[]
        is_sandbox_mode_on()
```

**Cooperation** with *three or more* countries (faction-building invitations such as `USA_hemisphere_defense`, `ITA_south_american_alliances`, `GER_safeguard_the_baltic`, `SOV_our_slavic_commitments`): **no** rival gate and **no** `factor(0)`. National rivals are picked from neighbours and the same continent, so with many invitees one of them is almost always a rival and a gate would lock the focus for the player and the AI alike. Keep only the averaged cooperation factor; the rival opinion modifiers pull it down, and the rival's own AI declines the alliance (`alliance -200`).
```
    ai_will_do:
      +modifier:
        cooperation = 1 + ($opinion_factor($TAG1) + $opinion_factor($TAG2) +
          $opinion_factor($TAG3)) / 3
        factor(cooperation)
        is_sandbox_mode_on()
```

Focuses that lead to war against a **friend** (ally, guarantor, or non-aggression-pact partner; `$is_friend_of()`) are **betrayal focuses**. Never gate them with `is_honored_leader(no)` directly: it ignores the Honor tiers. Two macros in `macros.hml` carry the AI side (`docs/gdd/Honor System.md`, "AI weighting"); the factor is `clamp((25 - honor) / 125, 0, 1)`, so a Treacherous AI betrays at full weight and an Inglorious AI near 25 almost never does. Declared scenario enemies (`scenario_enemies[]`, `docs/gdd/Scenarios.md`) are exempt from both the Honor gate and the single-target betrayal factor. A focus whose targets are not friends is unaffected because the trigger fails and the modifier does not apply:

```
macro ai_betrayal_modifier():
  betrayal = clamp((25 - honor) / 125, 0, 1)
  factor(betrayal)
  is_sandbox_mode_on()

macro ai_betrayal_modifier_vs(_tag_):
  $ai_betrayal_modifier()
  country_exists(_tag_)
  _tag_->is_friend_of_PREV()
  _tag_->is_scenario_enemy_of_PREV(no)
```

The Honor penalty itself is never written in the focus block. Vanilla focuses remove pacts with their own `diplomatic_relation`, which the include cannot replace; the -50 is charged by `on_declare_war` through the weekly snapshot and the 6-month dropped-obligation window (`docs/gdd/Honor System.md`, "Honor losses"). Only sandbox-authored focuses that remove a pact use `$break_non_aggression_pact_with($TAG)`, which applies `$add_honor(-50)` directly. Wars on guaranteed countries and faction exits are likewise charged by on_actions.

**Antagonism** with *single* country (for focus leading to wars). `can_PREV_get_wargoal_on_THIS` is Honor-tiered (see `docs/gdd/Honor System.md`): a NAP requires Inglorious or worse, a guarantee Dishonorable or worse, a faction ally Treacherous; a non-friend or a declared scenario enemy is always allowed, and so is the country itself.
```
    available:
      $TAG->can_PREV_get_wargoal_on_THIS()
    ai_will_do:
      +modifier:
        $ai_war_support_modifier()
      +modifier:
        $ai_antagonism_modifier($TAG)
      +modifier:
        $ai_rivalry_modifier($TAG)
      +modifier:
        $ai_betrayal_modifier_vs($TAG)
```
Use `+available:` if the vanilla focus has no `available` block.

`$ai_antagonism_modifier($TAG)` also embeds the **Force assessment** multiplier
(ADR-0013): for AI countries (`is_ai(yes)`) when `country_exists($TAG)`, it
computes `ratio = offensive_power / max($TAG.defensive_power, 1)` and scales
`antagonism` by a smooth curve (`0.0` at `ratio <= 0.5`, linear `0.0..1.0` to
parity, linear `1.0..1.25` to `ratio >= 1.5`). Human players and non-existent
targets/aliases are unaffected.

`$ai_rivalry_modifier($TAG)` (`docs/gdd/Rivals System.md`, "National focuses") is `factor(1 + rivalry_vs / 50)`, where `rivalry_vs` is the highest `rivalry` among our slots holding `TAG` (0 for a non-rival): x1 for a stranger, x2 for a rival at 50, x3 at Feud. It sits beside, not instead of, `$ai_antagonism_modifier`: the rival opinion modifiers already raise antagonism, the rivalry factor adds the intensity that opinion cannot express.

**Antagonism** with *multiple* countries:
```
    available:
      $TAG1->can_PREV_get_wargoal_on_THIS()
      $TAG2->can_PREV_get_wargoal_on_THIS()
    ai_will_do:
      +modifier:
        $ai_war_support_modifier()
      +modifier:
        antagonism = 1 - ($opinion_factor($TAG1) + $opinion_factor($TAG2)) / 2
        $force_assessment_init()
        $force_assessment_target_into($TAG1)
        $force_assessment_target_into($TAG2)
        $force_assessment_scale(antagonism)
        factor(antagonism)
        is_sandbox_mode_on()
      +modifier:
        $ai_rivalry_modifier_max($TAG1, $TAG2)
      +modifier:
        $ai_betrayal_modifier()
        or:
          $TAG1->is_friend_of_PREV()
          $TAG2->is_friend_of_PREV()
```
Use `+available:` if the vanilla focus has no `available` block. `$ai_rivalry_modifier_max` takes the highest `rivalry` over both targets, so a focus against one rival and one stranger weighs like a focus against the rival alone. The `$force_assessment_init()` / `$force_assessment_target_into($TAG)` / `$force_assessment_scale(antagonism)` accumulator computes `effective_def = sum(all Ti.own_power) + max_i(Ti.defensive_power - Ti.own_power)` (equals `max(Ti.defensive_power) + sum(other Ti.own_power)`) in `O(1)` so shared allies or guarantors are not double-counted across targets while extra targets still contribute their own `own_power`.

**Antagonism** with *three or more* countries: the macros are fixed-arity, so spell the same modifier out with one `$rivalry_vs_into($TAG)` line per target (the macro only raises `rivalry_vs`, so the lines compose):
```
      +modifier:
        rivalry_vs = 0
        $rivalry_vs_into($TAG1)
        $rivalry_vs_into($TAG2)
        $rivalry_vs_into($TAG3)
        f = 1 + rivalry_vs / 50
        factor(f)
        is_sandbox_mode_on()
```
Every `$ai_antagonism_modifier` and every multi-target `antagonism = ...` block must have a rivalry modifier next to it, shared trees (`*_shared`, `*_joint`, `TSR_*`) included.

**Antagonism** with *owners of listed states* (the countries are not fixed tags). Weekly `update_<TAG>_national_focuses()` stores **one owner per state** (the same country may appear more than once, so the focus tooltip names every state owner). The AI factor averages unique other-country owners only. Then the focus uses those slots like `SOV_the_rightful_heir_to_the_empire` / `GER_demand_slovenia`:

```
    available:
      var:focus_targets[0]->can_PREV_get_wargoal_on_THIS()
      var:focus_targets[1]->can_PREV_get_wargoal_on_THIS()
    ai_will_do:
      +modifier:
        $ai_war_support_modifier()
      +modifier:
        factor(focus_antagonism)
        is_sandbox_mode_on()
      +modifier:
        $ai_betrayal_modifier()
        any_other_country:
          THIS in ROOT.focus_targets[]
          is_friend_of_ROOT()
```

If there is only one possible owner, a single `var:focus_targets[0]->can_PREV_get_wargoal_on_THIS()` is enough. Use `+available:` if the vanilla focus has no `available` block. State-owner focuses take rivalry into account through opinion only; a rivalry factor over dynamic targets is a follow-up (`docs/gdd/Rivals System.md`, "Out of scope").

The owner lists are built weekly, not per focus evaluation. Each `update_<TAG>_national_focuses()` in `core/common/scripted_effects/99_sandbox_<TAG>_scripted_effects.hsl` runs from `on_startup` and from the per-tag weekly hook (one `99_sandbox_<TAG>_on_actions.hsl` per tagged focus family: AFG, CHI, CHL, COG, ENG, EST, GER, HOL, HUN, JAP, NOR, POL, SOV, SPR, USA). The CHI file is the exception that proves the pattern: it registers eight `on_weekly_*` hooks (CHI, PRC, MAN, YUN, GXC, SHX, XSM, SIK) because the Chinese focus families share one updater. The updater clears the focus's `*_targets[]`, appends each listed state's owner through `$sandbox_states_<list>()`, then computes the antagonism factor over **unique other-country owners** into a single country variable (`GER_demand_slovenia_antagonism`, `GER_carve_up_czechoslovakia_antagonism`, `GER_realize_mittelafrika_antagonism`, ...) as `1 - sum_f / n`, defaulting to `1` when no other owner exists. When `n > 0`, `$sandbox_fold_dynamic_force_assessment(<var>)` computes the deduplicated Defensive coalition union across all unique non-self target owners and folds the `0.0 -> 1.0 -> 1.25` Force assessment multiplier into the stored antagonism variable for AI countries. The focus then reads that variable with a plain `factor(...)`; it never re-walks the states.

**State ids are per mod.** Rt56 replaces `history/states` and gives some vanilla ids to other land, so the updaters in core name no state: each calls `$sandbox_states_<list>()`, a macro of the mod's own `common/sandbox_state_lists.hml`, which is never synced. `_sandbox` lists vanilla ids; `_sandbox-r56` lists what the reward of the Rt56 focus takes (claims and cores without a war goal do not count). The include tests exactly one `var:<list>_targets[i]` per entry, so a list and its gate change together; the two lengths may differ between the mods. `check_acceptance_static.py` checks the ids (check 10) and the number of tests (check 11). The file must sort after `macros.hml`, whose `add_state_owner_to_targets` it calls.

**Antagonism** with *owners of listed states, tested in the state* (no owner list). A focus on listed states needs no weekly update: test the owner straight in the state scope, one line per state. Inside it `PREV` is the state, so the gate is `sandbox_can_ROOT_get_wargoal_on_THIS` (the same rule as `can_PREV_get_wargoal_on_THIS`, one body in `macros.hml`; vanilla's own `can_ROOT_get_wargoal_on_THIS` is a different, narrower test and must stay as it is). The tooltip then names the owner that blocks:
```
    available:
      856->owner->sandbox_can_ROOT_get_wargoal_on_THIS()
      857->owner->sandbox_can_ROOT_get_wargoal_on_THIS()
    ai_will_do:
      +modifier:
        $ai_war_support_modifier()
      +modifier:
        $ai_betrayal_modifier()
        or:
          856->owner->is_betrayal_target_of_ROOT()
          857->owner->is_betrayal_target_of_ROOT()
```
No antagonism and no rivalry here: for these focuses the AI does not compare strength or opinion. Use `controller` where the reward targets the controller. Where the reward skips some countries (`NOT = { is_subject_of = ROOT }` and the like), repeat that limit: a `sandbox_war_gate_*` trigger runs the gate under it and a `sandbox_war_betray_*` trigger adds it to the betrayal test. The owner lists above stay for the focuses that already use them.

**Antagonism** with an *open set* (every country that meets a limit: a continent, an ideology, neighbours, core states). The focus is closed when one of its current targets is a friend the Honor band does not allow it to attack. The gate asks the reward limit of every country:
```
# common/scripted_triggers/99_sandbox_war_targets.hsl
sandbox_war_target_<focus>:          # THIS = candidate, the reward limit
  capital_scope:
    is_on_continent(europe)
  has_government(fascism)

sandbox_war_open_<focus>:
  custom_trigger_tooltip:
    tooltip(sandbox_war_target_friend_tt)
    all_other_country:
      OR:
        can_PREV_get_wargoal_on_THIS()
        not sandbox_war_target_<focus>()

sandbox_war_friend_<focus>:
  any_other_country:
    is_betrayal_target_of_ROOT()
    sandbox_war_target_<focus>()

# the focus include
    available:
      sandbox_war_open_<focus>()
    ai_will_do:
      +modifier:
        $ai_war_support_modifier()
      +modifier:
        $ai_betrayal_modifier()
        sandbox_war_friend_<focus>()
```
- The target trigger repeats the reward limit. A branch of the reward that runs only under a condition puts the same condition before its gate (`sandbox_war_guard_*`).
- Follow the iterator: `all_neighbor_country` for `every_neighbor_country`. Nested under `ENG = {}` the gate uses `sandbox_can_ROOT_get_wargoal_on_THIS`, because `PREV` is then `ENG`.
- Keep `tooltip(...)`: without it the unmet line prints the raw condition.
- The blocks are scripted triggers because an `.include` reads a `name:` line as a path into an existing block.
- Where the reward itself skips every kind of friend (ally, guaranteed country, non-aggression pact), leave the gate out.

A focus that names fixed tags under a limit (a government, not at war) keeps the full pattern per tag, with each gate under that limit (`sandbox_war_tag_gate_*`). Never aim a gate or a weight at `$PREV` or `$ROOT` at focus level: that is the country itself, and `check_acceptance_static.py` fails on it.

**Antagonism** with a *tag alias*. Some tags used by vanilla focus trees are not countries but aliases from `common/country_tag_aliases/tag_aliases.txt` (`SPA`, `SPB`, `SPC`, `SPD`, `VIC`, `SOU`, `SOB`, `SOS`, `SOT`, `SOP`, `BUF`, `BUZ`, `FGR`, `FNO`, `MOT`, `RDS`, `RSI`, `SB1`-`SB4`). An alias resolves to a country only while its trigger holds (e.g. `SOS` is the Stalinist half of a Soviet civil war); otherwise it is `None`, and entering it as a scope (`$SOS->...`) logs `Invalid Scope` in `error.log` every time the block is evaluated. Ordinary tags are safe even when the country does not exist on the map. For aliases, never enter the scope unguarded:
```
    available:
      $can_get_wargoal_on($ALIAS)         # OR: NOT country_exists / ALIAS->can_PREV_get_wargoal_on_THIS
    ai_will_do:
      +modifier:
        $ai_betrayal_modifier_vs($ALIAS)  # already checks country_exists before the scope
      +modifier:
        $ai_betrayal_modifier()
        or:
          $TAG1->is_friend_of_PREV()
          and:
            country_exists($ALIAS)
            $ALIAS->is_friend_of_PREV()
```
Value forms (`$opinion_factor($ALIAS)`, `has_war_with = ALIAS`) do not enter the scope and need no guard. Trigger blocks evaluate in order and stop at the first failing (`and`) or passing (`or`) trigger, so `country_exists` must come **before** the scope.

### Domestic-politics modifiers (Tyranny)

Repressive and liberal focuses are tagged with `$add_tyranny(+/-X)` in `completion_reward` according to the classification in `docs/gdd/Tyranny System.md` ("Changes from national focuses"); the gates and weights below are the focus-side counterpart. The mtth factors `low_tyranny_factor`, `medium_tyranny_factor`, and `high_tyranny_factor` peak in the Libertarian / Moderate / Despotic bands and reach zero one band away.

**Gate**: purge and secret-police focuses (the `+20` class) are unavailable to Liberal-or-lower leaders (`docs/gdd/Tyranny System.md`, "Gating focuses by band"):

```
    available:
      is_liberal_leader(no)
```

The include splice appends a condition to the existing `available` block, which ANDs with whatever vanilla already required; when the vanilla focus has **no** `available` block, the splice uses `+available:` instead so the block is created rather than merged (e.g. `TUR_purge_the_kemalists`). The Authoritarian bypass for unconstitutional government-change focuses is deferred (see "Party-popularity modifiers"); such focuses get only the tilt below.

### Civil-war focuses

Alt-history branches that start a civil war are weighted separately (`docs/gdd/Civil Wars.md`). `$ai_sandbox_modifier()` still applies. On top of it:

**Ignition** (the focus whose reward, or the event it always fires, can `start_civil_war` for ROOT):
```
      +modifier:
        $ai_civil_war_ignition_modifier()   # factor 0.25 in sandbox
```

**Root** of such a branch (the first exclusive pick that commits to it): `$ai_civil_war_root_modifier()` only (same 0.25, **no** cap - otherwise one running civil war freezes every alt-history tree).

An ignition focus is **not** capped: a focus ignition is exempt from the civil-war cap and its cooldown (`docs/gdd/Civil Wars.md`, "Focus exemption"). A running focus ignition still occupies the single slot.

Events, missions, decisions, BoP ranges, and `on_action`s that call `start_civil_war` are capped (`docs/gdd/Civil Wars.md`, "Event and mission overlays"). Do not duplicate those patterns here.

Do not tag intervention / "lessons from the Spanish Civil War" focuses. Keep existing Tyranny tilts on unconstitutional ignitions; do not stack a second tyranny factor. Player `ai_will_do` is the only surface: `available` is unchanged.

**Fork** "repression vs. reform": both options are mutually exclusive *with each other* and differ in repressiveness rather than ideology (`SIA_an_absolute_monarchy` / `SIA_a_constitutional_monarchy`, `POL_codify_national_unity` / `POL_draft_a_new_constitution`). Drop `$crossroad_modifier`. Do **not** multiply by `N` the way party-popularity shares do: between -25 and 25 both outer factors are 0, so a Moderate AI would have no weight at all; the `0.5 +` inside the macros keeps the fork open (Despotic 1.5 : 0.5, Moderate 0.5 : 0.5).

```
      +modifier:
        $ai_high_tyranny_fork()
```

```
      +modifier:
        $ai_low_tyranny_fork()
```

With a third, middle-of-the-road option give it `$ai_medium_tyranny_fork()` (bare `mtth:medium_tyranny_factor`; some factor is then always non-zero, so the `0.5 +` variants are not needed and the outer options use the bare factors).

A liberal focus whose exclusive sibling is an **ideological** choice (`GER_reestablish_free_elections` vs `GER_revive_the_kaiserreich`, `PER_free_elections` vs `PER_islamic_restoration`) is not a Tyranny fork: keep the party-popularity partition and use a tilt.

**Tilt**: a single repressive focus without a fork, or an unconstitutional government-change focus:

```
      +modifier:
        $ai_high_tyranny_tilt()
```

A single liberal focus uses `$ai_low_tyranny_tilt()`. The macros are `1 + mtth:high_tyranny_factor` / `1 + mtth:low_tyranny_factor`.

Do **not** combine Tyranny factors with party-popularity factors on the same fork unless the options differ in both ideology and repressiveness; in that case multiply the two shares.

### Military-industrial complex modifiers

```
      +modifier:
        $ai_mic_modifier()
```

### Scenario modifiers (generated)

`core/tools/build_scenario_catalog.py` splices scenario focus weights and telemetry into the aggressor `.include` files from `docs/scenarios/*.toml` (`docs/gdd/Scenarios.md`). Do not edit these blocks by hand; `.scratch/scripts/check_focus_splices.py` and `check_peak_coverage.py` guard them, and `build_scenario_catalog.py <mod> --check` fails when a splice is missing or when the focus graph is stale.

- `$ai_scenario_focus_boost()` (x5 when `is_live_scenario_aggressor()`) on focuses shared across all target variants of the arc's boost closure. The closure is computed by `boost_set()`: the spec's key focuses plus their transitive prerequisite ancestors, with a mutually exclusive sibling dropped when exactly one side of the fork is a key focus.
- `$ai_scenario_focus_boost_variant(N)` when a focus belongs only to specific target variants (and to no shared focus) - `N` is the numeric variant index, matching `global.sandbox_target_variant`.
- `$ai_scenario_focus_gate_after(FOCUS_ID)` with `factor(5)` and `is_live_scenario_aggressor()` when a path entry declares `after = [...]`; one line per listed focus, so the boost waits for all of them.
- `$ai_scenario_focus_suppress()` (`factor(0)` when `is_live_scenario_aggressor()`) on focuses listed in the spec's `suppress`.
- `$sandbox_log_sc_focus(FOCUS_ID)` in `+completion_reward:` on every focus in the boost closure, gated internally on `is_scenario_actor()`.

The builder owns every form: it strips and re-inserts them on each run, so a rewire cannot ship a path with a stale or duplicated modifier.

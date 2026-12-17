# Force assessment and scenario buildup

Status: ready-for-agent
Type: spec

## Context

AI countries in sandbox mode currently pick war focuses and press wargoals
without weighing a target's full defensive coalition (allies, subjects/overlord,
and guarantors). Scenario aggressors in particular can declare suicidal wars or
fail to build up military strength before their peak rung.

This feature introduces a shared **Force assessment** model in `sandbox-mod-core`
(consumed by both `_sandbox` and `_sandbox-r56`) that feeds three AI-only
behaviours:

1. **War-focus weighting** for all AI countries.
2. **War-declaration restraint** for the live scenario **Aggressor**.
3. **Scenario buildup** for the live scenario **Aggressor** to surpass its
   strongest live target's **Defensive coalition**.

Human players are never restricted by any part of this system.

Domain vocabulary: `CONTEXT.md` (Force assessment, Offensive coalition,
Defensive coalition, Scenario buildup, Deterred).
Related ADR: `docs/adr/0013-embed-force-assessment-in-antagonism-macro.md`.

## Power model

### Country own power

Each country computes a scalar own-power score from land combat mass and
military industry:

- `own_power = num_battalions / 10 + k * num_of_military_factories`
- Default `k = 1.0` (tunable constant in core; guards against undervaluing
  low-army industrial majors such as USA/ENG in 1936, while battalions prevent
  inflation from tiny template spam).
- Minimum floor of `1.0` (or division guard) when used as a denominator so
  empty/non-existent scopes never divide by zero.

### Coalitions

- **Offensive coalition** (per country, deduplicated):
  `THIS` + faction allies + subjects + (for the live **Aggressor**) enrolled
  **Join lever** members (`global.sandbox_joiners[]`).
- **Defensive coalition** (per country, deduplicated):
  `THIS` + faction allies + subjects/overlord + guarantors (guarantors' wider
  factions are not automatically included).
- **Honor-aware overlap resolution (live Aggressor)**:
  When the live **Aggressor** evaluates a declared target (`global.sandbox_targets[]`),
  a country that sits on both sides (an ally or enrolled joiner that also
  guarantees the target) is counted on the **Defensive coalition** if
  `is_honored_leader()` holds, and on the **Offensive coalition** otherwise.
- **Generic war focuses (all other AI countries)**:
  `ai_will_do` reads precomputed `THIS.offensive_power` and
  `TAG.defensive_power` in `O(1)` (betrayal of friends is already gated/weighted
  by `$ai_betrayal_modifier_vs`).

### Update cadence

- Recompute world `own_power`, `offensive_power`, and `defensive_power`, plus
  the live **Aggressor**'s exact per-target assessments, once at `on_startup`
  and monthly on the existing `HAI` `on_monthly` host chain.

## Behaviour

### 1. War-focus weighting (all AI countries)

Let `ratio = offensive_power / defensive_power`.

| Ratio           | Weight multiplier | Behaviour                                 |
|-----------------|-------------------|-------------------------------------------|
| `<= 0.5`        | `0.0`             | Refuses suicidal war focus                |
| `0.5` to `1.0`  | Linear `0.0..1.0` | Smoothly penalized while weaker           |
| `1.0` to `1.5`  | Linear `1.0..1.25`| Mild bonus when clearly stronger          |
| `>= 1.5`        | `1.25` (cap)      | Capped bonus                              |

- Applies to **all** AI countries, including the live **Aggressor**'s
  scenario-boosted war-leaf focuses (tempering war leaves while weak so the
  aggressor takes army/industry focuses during buildup; non-war prerequisite
  focuses remain boosted).
- **Single-target war focuses** (~515 vanilla, ~1,202 Rt56): embedded directly
  inside `$ai_antagonism_modifier($TAG)` (ADR-0013).
- **Static multi-target war focuses** (~241 vanilla, ~305 Rt56): dedicated
  multi-target macro helper using
  `effective_def = sum(all Ti.own_power) + max_i(Ti.defensive_power - Ti.own_power)`
  so shared guarantors/allies are counted once (from the target with the
  largest external backing) while every listed target adds its own mass.
- **Dynamic state-owner war focuses** (40 focuses): exact deduplicated union of
  unique target owners' defensive coalitions computed in the weekly
  `update_<TAG>_national_focuses()` updaters.

### 2. Scenario buildup (live Aggressor)

- Active from `smolder` (month 0) through `peak` whenever the live
  **Aggressor**'s exact offensive power is below `1.2 * max_target_defensive_power`
  across its live declared targets.
- Implemented via generic (non-per-tag, ADR-0011) `ai_strategy` blocks gated on
  `is_live_scenario_aggressor()` and the monthly buildup flag:
  - `force_build_armies`
  - `ai_wanted_divisions_factor`
  - `added_military_to_civilian_factory_ratio`
- No changes to `joiners.n` and no new focus-tree splice categories.

### 3. War-declaration restraint and Deterred derail (live Aggressor)

- Evaluated per live declared target in `global.sandbox_targets[]`.
- Required ratio threshold:
  - `smolder` / `crises` / start of `peak`: `1.0`.
  - Over the 12-month `peak` window: decays linearly from `1.0` down to `0.75`
    so a near-parity aggressor can still gamble on war before timeout.
- While `ratio < threshold` for a target, a generated per-target `ai_strategy`
  (emitted by `core/tools/build_scenario_catalog.py` from `docs/scenarios/*.toml`)
  applies `declare_war = -2000` and `conquer = -200` (cancelling the Rivals Feud
  `conquer = 100`), while leaving `prepare_for_war = 100` intact so divisions
  still deploy to the border.
- Restraint applies across all active phases (`smolder`, `crises`, `peak`).
- **Deterred derail**: if the arc reaches `peak_timeout` (12 months at phase 2)
  and the live **Aggressor** is still restrained against **every** live declared
  target, the arc derails with reason `deterred` (`sc_derail deterred`) instead
  of generic `peak_timeout`, and repicks normally on random sessions. If at
  least one live target was unrestrained, the existing `peak_timeout` reason
  applies.

## Telemetry

- Monthly `sc_balance` line under `#sandbox` (`sandbox_log_scenarios` gate) for
  each live target of the active arc: aggressor tag, target tag, `off`, `def`,
  `ratio`, `thr`, `buildup=0/1`, `hold=0/1`.
- Transition `sc_derail deterred` when deterred at `peak_timeout`.

## Docs to update

- `CONTEXT.md` (done)
- `docs/adr/0013-embed-force-assessment-in-antagonism-macro.md` (done)
- `docs/gdd/Scenarios.md` (buildup, restraint, `deterred` derail, `sc_balance`)
- `docs/gdd/National Focuses.md` (force assessment in `$ai_antagonism_modifier`,
  multi-target helper, dynamic updater)

## Tickets

01 blocks 02, 04, and 06. 02 blocks 03. 04 blocks 05. 03, 04, 05, and 06 block 07.


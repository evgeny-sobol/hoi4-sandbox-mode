Status: ready-for-agent
Type: task
Blocked by: 08

# 12 - Add Arc 16: GER Kaiser / Monarchist Restoration

## Goal

Implement Arc 16 (`GER_kaiser_germany_scenario`) as a second arc for Germany in
`_sandbox` (vanilla), using the Gotterdammerung `_ww` monarchist branch.

## Reference pattern

Mirror `docs/scenarios/GER_nazi_germany_scenario.toml` (two-variant arc) and
verify that focus boosts/suppresses for Arc 1 and Arc 16 are scoped to their
own arc id (`sandbox_scenario == 1` vs `sandbox_scenario == 16`) so they never
collide.

## Spec details

- `id = "kaiser_germany_scenario"`, `number = 16`, `status = "ready"`,
  `aggressor = "GER"`, `key = "kaiser_germany"`
- `has_dlc`: exact Gotterdammerung DLC string (verify in vanilla
  `common/national_focus/germany.txt`)
- `targets = { a = ["BEL", "LUX", "FRA"], b = ["POL", "SOV"] }` (verify exact
  targets matching `GER_schlieffen_once_more_ww` and `GER_strike_eastward`)
- `suppress = ["GER_remilitarize_the_rhineland"]` (forces `GER_oppose_hitler_ww`)
- `gate`: `hold_ideology = "neutrality"`, `hold_max_months = 30`,
  `hold_reason = "no_regime_change"`, `civil_war_max_months = 18`
- `paths` (verify all IDs against `docs/gdd/National Focuses/germany.md`):
  - Shared: `GER_oppose_hitler_ww`, `GER_tend_to_the_future_of_germany`,
    `GER_monarchist_sentiment`, `GER_revive_the_kaiserreich_ww`,
    `GER_return_of_the_kaiser_ww`
  - Variant A tail: `GER_realpolitik`, `GER_reject_the_locarno_treaty`,
    `GER_schlieffen_once_more_ww`
  - Variant B tail: `GER_restore_the_brest_litovsk_borders`,
    `GER_subduing_the_baltic_states`, `GER_strike_eastward`
- `ladder`: `crises_at_month = 14`, `peak_at_month = 28`
- `joiners`: `select = "top_n_by_scorer"`, `n = 2`,
  `require = ["same_ideology", "same_continent"]`

## Instructions

1. Create `docs/scenarios/GER_kaiser_germany_scenario.toml`.
2. Add crisis, peak ultimatum, and join-offer events.
3. Add diegetic `crises`, `peak`, and `appeased` world news events to
   `events/99_sandbox_scenario_news.hsl` and English localisation.
4. Wire Arc 16 into all mod dispatchers and add the game-rule pin option.
5. Run `python core/tools/build_scenario_catalog.py`, verify `--check`, and
   compile HSL.

## Acceptance criteria

- `python core/tools/build_scenario_catalog.py --check` passes.
- HSL compilation succeeds with zero errors.
- Arc 1 (`GER` Nazi) and Arc 16 (`GER` Kaiser) boosts/suppresses do not
  interfere with each other.

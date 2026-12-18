Status: ready-for-agent
Type: task
Blocked by: 08

# 14 - Add Arc 18: FRA Communist World Revolution

## Goal

Implement Arc 18 (`FRA_communist_france_scenario`) as a second arc for France
in `_sandbox` (vanilla).

## Reference pattern

Mirror `docs/scenarios/FRA_napoleonic_france_scenario.toml` and verify that
Arc 5 (`FRA` Napoleonic) and Arc 18 (`FRA` Communist) boosts/suppresses are
scoped per arc id without collision.

## Spec details

- `id = "communist_france_scenario"`, `number = 18`, `status = "ready"`,
  `aggressor = "FRA"`, `key = "communist_france"`
- `has_dlc = ["La Resistance"]` (verify exact DLC string in vanilla
  `common/national_focus/france.txt`)
- `targets = { a = ["ENG", "GER"], b = ["ITA", "SPR"] }`
- `suppress = ["FRA_revive_the_national_bloc"]` (forces Popular Front trunk)
- `gate`: `hold_ideology = "communism"`, `hold_max_months = 30`,
  `hold_reason = "no_regime_change"`, `civil_war_max_months = 18`
- `paths` (verify all IDs against `docs/gdd/National Focuses/france.md`):
  - Shared: `FRA_form_the_popular_front`, `FRA_invite_communist_ministers`,
    `FRA_strengthen_the_unions`, `FRA_celebrate_the_commune`,
    `FRA_force_the_issue`, `FRA_revolution_to_the_utmost`,
    `FRA_destroy_the_counter_revolution`, `FRA_loyalty_to_the_cause`
  - Variant A tail: `FRA_carry_the_revolution_north`,
    `FRA_carry_the_revolution_east`
  - Variant B tail: `FRA_carry_the_revolution_south`,
    `FRA_carry_the_revolution_west`
- `ladder`: `crises_at_month = 14`, `peak_at_month = 28`
- `joiners`: `select = "top_n_by_scorer"`, `n = 2`,
  `require = ["same_ideology"]`

## Instructions

1. Create `docs/scenarios/FRA_communist_france_scenario.toml`.
2. Add crisis, peak ultimatum, and join-offer events.
3. Add diegetic `crises`, `peak`, and `appeased` world news events to
   `events/99_sandbox_scenario_news.hsl` and English localisation.
4. Wire Arc 18 into all mod dispatchers and add the game-rule pin option.
5. Run `python core/tools/build_scenario_catalog.py`, verify `--check`, and
   compile HSL.

## Acceptance criteria

- `python core/tools/build_scenario_catalog.py --check` passes.
- HSL compilation succeeds with zero errors.
- Arc 5 (`FRA` Napoleonic) and Arc 18 (`FRA` Communist) boosts/suppresses do
  not interfere with each other.

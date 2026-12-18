Status: ready-for-agent
Type: task
Blocked by: 01

# 05 - Add Arc 11: PER Pahlavi Imperial Expansion

## Goal

Implement Arc 11 (`PER_pahlavi_imperium_scenario`) for Persia/Iran in
`_sandbox` (vanilla).

## Reference pattern

Mirror `docs/scenarios/GER_nazi_germany_scenario.toml` (two-variant arc),
events, news broadcasts, dispatcher wiring, and localisation.

## Spec details

- `id = "pahlavi_imperium_scenario"`, `number = 11`, `status = "ready"`,
  `aggressor = "PER"`, `key = "pahlavi_imperium"`
- `has_dlc = ["Graveyard of Empires"]` (verify exact DLC string in vanilla
  `common/national_focus/iran.txt` / `persia.txt`)
- `targets = { a = ["AFG"], b = ["AFG", "IRQ"] }`
- `suppress`: rival political roots opposing `PER_the_pahlavi_imperium`
  (verify in `docs/gdd/National Focuses/persia.md`)
- `paths` (verify all IDs against `docs/gdd/National Focuses/persia.md`):
  - Shared: `PER_the_pahlavi_imperium`, `PER_legacy_of_greatness`,
    `PER_assessing_the_opposition`, `PER_imperial_expansionism`,
    `PER_tehran_moscow_pact`, `PER_demand_afghan_territory`
  - Variant A tail: `PER_war_plan_darius`, `PER_usurp_afghanistan`
  - Variant B tail: `PER_demand_iraqi_territory`, `PER_war_plan_cambyses`,
    `PER_path_through_iraq`
- `ladder`: `crises_at_month = 16`, `peak_at_month = 28`
- `joiners`: `select = "top_n_by_scorer"`, `n = 2`,
  `require = ["same_ideology"]`

## Instructions

1. Create `docs/scenarios/PER_pahlavi_imperium_scenario.toml`.
2. Add crisis, peak ultimatum, and join-offer events following repo naming
   conventions.
3. Add diegetic `crises`, `peak`, and `appeased` world news events to
   `events/99_sandbox_scenario_news.hsl` and English localisation.
4. Wire Arc 11 into all mod dispatchers and add the game-rule pin option.
5. Run `python core/tools/build_scenario_catalog.py`, verify `--check`, and
   compile HSL.

## Acceptance criteria

- `python core/tools/build_scenario_catalog.py --check` passes.
- HSL compilation succeeds with zero errors.
- Every key focus and suppressed focus exists in
  `docs/gdd/National Focuses/persia.md`.

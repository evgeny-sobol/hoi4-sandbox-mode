Status: ready-for-agent
Type: task
Blocked by: 01

# 04 - Add Arc 10: HUN Habsburg Restoration

## Goal

Implement Arc 10 (`HUN_habsburg_restoration_scenario`) for Hungary in
`_sandbox` (vanilla), reversing the earlier exclusion per ADR-0014.

## Reference pattern

Mirror `docs/scenarios/GER_nazi_germany_scenario.toml` (two-variant arc),
events, news broadcasts, dispatcher wiring, and localisation.

## Spec details

- `id = "habsburg_restoration_scenario"`, `number = 10`, `status = "ready"`,
  `aggressor = "HUN"`, `key = "habsburg_restoration"`
- `has_dlc`: none needed (Death or Dishonor is integrated into base game;
  verify in vanilla `common/national_focus/hungary.txt`)
- `targets = { a = ["AUS"], b = ["AUS", "CZE"] }` (verify if `ROM` is a better
  second target in variant B if `CZE` is too heavily guaranteed)
- `suppress = ["HUN_economic_intervention"]` (forces monarchist trunk
  `HUN_balanced_budget`)
- `paths` (verify all IDs against `docs/gdd/National Focuses/hungary.md`):
  - Shared: `HUN_balanced_budget`, `HUN_strengthen_the_monarchists`,
    `HUN_elect_a_king`, `HUN_invite_the_habsburg_prince`,
    `HUN_take_austria_by_force` (prefer rarely-bypassed tail over referendum)
- `ladder`: `crises_at_month = 10`, `peak_at_month = 20` (fast ladder so HUN
  acts before GER Anschluss consumes AUS)
- `joiners`: `select = "top_n_by_scorer"`, `n = 2`,
  `require = ["same_continent"]`

## Instructions

1. Create `docs/scenarios/HUN_habsburg_restoration_scenario.toml`.
2. Add crisis, peak ultimatum, and join-offer events following repo naming
   conventions.
3. Add diegetic `crises`, `peak`, and `appeased` world news events to
   `events/99_sandbox_scenario_news.hsl` and English localisation.
4. Wire Arc 10 into all mod dispatchers and add the game-rule pin option.
5. Run `python core/tools/build_scenario_catalog.py`, verify `--check`, and
   compile HSL.

## Acceptance criteria

- `python core/tools/build_scenario_catalog.py --check` passes.
- HSL compilation succeeds with zero errors.
- Every key focus and suppressed focus exists in
  `docs/gdd/National Focuses/hungary.md`.

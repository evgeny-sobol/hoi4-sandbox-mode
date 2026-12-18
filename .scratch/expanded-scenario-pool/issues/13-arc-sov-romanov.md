Status: ready-for-agent
Type: task
Blocked by: 08

# 13 - Add Arc 17: SOV Romanov Restoration (Tsar)

## Goal

Implement Arc 17 (`SOV_romanov_russia_scenario`) as a second arc for the Soviet
Union in `_sandbox` (vanilla), restoring the Romanov monarchy.

## Reference pattern

Mirror `docs/scenarios/SOV_soviet_west_scenario.toml` and verify that Arc 4
(`SOV` West) and Arc 17 (`SOV` Romanovs) boosts/suppresses are scoped per arc
id without collision.

## Spec details

- `id = "romanov_russia_scenario"`, `number = 17`, `status = "ready"`,
  `aggressor = "SOV"`, `key = "romanov_russia"`
- `has_dlc = ["No Step Back"]` (verify exact DLC string in vanilla
  `common/national_focus/soviet.txt`)
- `targets`: verify exact wargoal targets of
  `SOV_restore_the_old_eastern_empire` and `SOV_an_empire_in_the_pacific` in
  vanilla `soviet.txt` (e.g. `a = ["POL", "FIN"]`, `b = ["JAP", "MAN"]`)
- `suppress = ["SOV_the_path_of_marxism_leninism", "SOV_the_left_opposition", "SOV_the_right_opposition"]`
  (verify exact root IDs in `docs/gdd/National Focuses/soviet.md`)
- `gate`: `hold_ideology = "neutrality"`, `hold_max_months = 36`,
  `hold_reason = "no_regime_change"`, `civil_war_max_months = 24`
- `paths` (verify all IDs against `docs/gdd/National Focuses/soviet.md`):
  - Shared: `SOV_beaten_but_not_defeated`, `SOV_unification_of_the_exiles`,
    `SOV_the_true_tsars`, `SOV_embrace_the_black_hundreds`,
    `SOV_reconvene_the_zemsky_sobor`, `SOV_romanov_reconstruction`
  - Variant tails: `SOV_restore_the_old_eastern_empire`,
    `SOV_an_empire_in_the_pacific`
- `ladder`: `crises_at_month = 16`, `peak_at_month = 32`
- `joiners`: `select = "top_n_by_scorer"`, `n = 2`,
  `require = ["same_ideology"]`

## Instructions

1. Create `docs/scenarios/SOV_romanov_russia_scenario.toml`.
2. Add crisis, peak ultimatum, and join-offer events.
3. Add diegetic `crises`, `peak`, and `appeased` world news events to
   `events/99_sandbox_scenario_news.hsl` and English localisation.
4. Wire Arc 17 into all mod dispatchers and add the game-rule pin option.
5. Run `python core/tools/build_scenario_catalog.py`, verify `--check`, and
   compile HSL.

## Acceptance criteria

- `python core/tools/build_scenario_catalog.py --check` passes.
- HSL compilation succeeds with zero errors.
- Arc 4 (`SOV` West) and Arc 17 (`SOV` Romanovs) boosts/suppresses do not
  interfere with each other.

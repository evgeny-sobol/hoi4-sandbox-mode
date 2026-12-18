Status: ready-for-agent
Type: task
Blocked by: 01

# 02 - Add Arc 8: POL Sanation Revanchism

## Goal

Implement Arc 8 (`POL_sanation_revanchism_scenario`) for Poland in `_sandbox`
(vanilla).

## Reference pattern

Mirror the structure of `docs/scenarios/GER_nazi_germany_scenario.toml`
(two-variant arc), its events in `events/`, its `sandbox_news` broadcasts in
`events/99_sandbox_scenario_news.hsl`, its dispatcher branches, and its
localisation entries.

## Spec details

- `id = "sanation_revanchism_scenario"`, `number = 8`, `status = "ready"`,
  `aggressor = "POL"`, `key = "sanation_revanchism"`
- `has_dlc = ["Poland: United and Ready"]` (verify exact DLC string in vanilla
  `common/national_focus/poland.txt`; note NSB also unlocks Poland's tree -
  verify whether `has_dlc` needs OR support or if `Poland: United and Ready` is
  always present in base game)
- `targets = { a = ["LIT", "LAT", "EST"], b = ["CZE", "LIT"] }`
- `suppress`: rival political roots and left Sanation forks
  (`POL_organize_the_peasants_strike`, `POL_nationalist_constitution`,
  `POL_assemble_the_regency_council`, `POL_restore_the_sejm`,
  `POL_the_left_chairman`, `POL_the_sanation_left`)
- `paths` (verify all IDs against `docs/gdd/National Focuses/poland.md`):
  - Shared trunk: `POL_complete_april_constitution`, `POL_polish_militarism`,
    `POL_consolidate_sanation_government`, `POL_the_sanation_right`,
    `POL_second_man_of_the_state`, `POL_ozon`, `POL_polish_revanchism`
  - Variant A tail: `POL_lithuanian_annexation`, `POL_baltic_ultimatums`
  - Variant B tail: `POL_pan_slavic_revanchism`, `POL_annex_czech`
- `ladder`: `crises_at_month = 16`, `peak_at_month = 30`
- `joiners`: `select = "top_n_by_scorer"`, `n = 2`,
  `require = ["same_continent"]`

## Instructions

1. Create `docs/scenarios/POL_sanation_revanchism_scenario.toml`.
2. Add crisis, peak ultimatum (each defy grants `$create_wargoal(PREV, topple_government)`;
   each submit uses `$sandbox_submit_puppet` / `$sandbox_submit_state` +
   `$sandbox_mutual_nap` + `$sandbox_submit_record`), and join-offer events in
   `events/99_sandbox_pol_sanation.hsl` (or matching repo naming convention).
3. Add diegetic `crises`, `peak`, and `appeased` world news events to
   `events/99_sandbox_scenario_news.hsl` and English localisation.
4. Wire Arc 8 into the mod dispatchers (`sandbox_set_targets`,
   `sandbox_seed_actors`, `sandbox_scenario_tick`,
   `sandbox_scenario_maybe_repick`, `sandbox_log_scenario_success`,
   `sandbox_resolve_appeasement`, `sandbox_log_peak_timeout_detail`) and add
   the game-rule pin option.
5. Run `python core/tools/build_scenario_catalog.py`, verify `--check`, and
   compile HSL.

## Acceptance criteria

- `python core/tools/build_scenario_catalog.py --check` passes.
- HSL compilation succeeds with zero errors.
- Every key focus and suppressed focus exists in
  `docs/gdd/National Focuses/poland.md`.
- No internal terms ("scenario", "arc", "variant") appear in news/event text.

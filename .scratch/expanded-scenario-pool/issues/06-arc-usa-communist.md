Status: ready-for-agent
Type: task
Blocked by: 01

# 06 - Add Arc 12: USA Communist Anti-Imperialism

## Goal

Implement Arc 12 (`USA_communist_america_scenario`) for the United States in
`_sandbox` (vanilla), leaving the parked Fascist USA draft
(`USA_fascist_america_scenario.toml`) untouched.

## Reference pattern

Mirror `docs/scenarios/GER_nazi_germany_scenario.toml` (two-variant arc) and
`[gate]` `hold_*` usage in `docs/gdd/Scenarios.md`.

## Spec details

- `id = "communist_america_scenario"`, `number = 12`, `status = "ready"`,
  `aggressor = "USA"`, `key = "communist_america"`
- `has_dlc = ["Man the Guns"]` (verify exact DLC string in vanilla
  `common/national_focus/usa.txt`)
- `targets = { a = ["ENG", "FRA"], b = ["JAP", "GER"] }`
- `suppress = ["USA_reestablish_the_gold_standard"]` (forces New Deal trunk)
- `gate`: check whether `USA_end_monarchism` / `USA_shatter_the_empires`
  require `communism > 0.3` without needing a full government flip; if a flip
  is needed, configure `hold_ideology = "communism"`, `hold_max_months = 30`,
  `hold_reason = "no_regime_change"`.
- `paths` (verify all IDs against `docs/gdd/National Focuses/usa.md`):
  - Shared: `USA_continue_the_new_deal`, `USA_wpa`,
    `USA_agricultural_adjustment_act`, `USA_suspend_the_presecution`,
    `USA_reach_out_to_the_ware_group`, `USA_end_monarchism`,
    `USA_shatter_the_empires`
- `ladder`: `crises_at_month = 16`, `peak_at_month = 32`
- `joiners`: `select = "top_n_by_scorer"`, `n = 2`,
  `require = ["same_ideology"]`

## Instructions

1. Create `docs/scenarios/USA_communist_america_scenario.toml`.
2. Add crisis, peak ultimatum (power-price concessions for major targets via
   `$sandbox_submit_concessions` + `$sandbox_mutual_nap` +
   `$sandbox_submit_record`), and join-offer events.
3. Add diegetic `crises`, `peak`, and `appeased` world news events to
   `events/99_sandbox_scenario_news.hsl` and English localisation.
4. Wire Arc 12 into all mod dispatchers and add the game-rule pin option.
5. Do NOT modify or delete `docs/scenarios/USA_fascist_america_scenario.toml`.
6. Run `python core/tools/build_scenario_catalog.py`, verify `--check`, and
   compile HSL.

## Acceptance criteria

- `python core/tools/build_scenario_catalog.py --check` passes.
- HSL compilation succeeds with zero errors.
- Every key focus and suppressed focus exists in
  `docs/gdd/National Focuses/usa.md`.

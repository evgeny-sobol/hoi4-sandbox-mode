Status: ready-for-agent
Type: task
Blocked by: 08

# 15 - Add Arc 19: ENG Communist Britain

## Goal

Implement Arc 19 (`ENG_communist_britain_scenario`) as a second arc for the
United Kingdom in `_sandbox` (vanilla).

## Reference pattern

Mirror `docs/scenarios/ENG_monarchical_great_britain_scenario.toml` and verify
that Arc 6 (`ENG` Monarchical) and Arc 19 (`ENG` Communist) boosts/suppresses
are scoped per arc id without collision.

## Spec details

- `id = "communist_britain_scenario"`, `number = 19`, `status = "ready"`,
  `aggressor = "ENG"`, `key = "communist_britain"`
- `has_dlc = ["Man the Guns"]` (verify exact DLC string in vanilla
  `common/national_focus/uk.txt`)
- `targets = { a = ["GER"], b = ["USA"] }`
- `suppress = ["ENG_the_kings_party", "ENG_organize_the_blackshirts", "ENG_steady_as_she_goes"]`
  (verify exact IDs in `docs/gdd/National Focuses/uk.md`)
- `gate`: `hold_ideology = "communism"`, `hold_max_months = 30`,
  `hold_reason = "no_regime_change"`
- `paths` (verify all IDs against `docs/gdd/National Focuses/uk.md`):
  - Shared: `ENG_a_change_in_course`, `ENG_concessions_to_the_trade_unions`,
    `ENG_the_fate_of_the_royal_family`, `ENG_eliminate_the_upper_class`,
    `ENG_for_the_good_of_the_revolution`, `ENG_follow_moscow` (or
    `ENG_the_british_communist_alternative`)
  - Variant A tail: `ENG_liberate_the_home_of_marx`
  - Variant B tail: `ENG_crush_the_dream`
- `ladder`: `crises_at_month = 14`, `peak_at_month = 28`
- `joiners`: `select = "top_n_by_scorer"`, `n = 2`,
  `require = ["same_ideology"]`

## Instructions

1. Create `docs/scenarios/ENG_communist_britain_scenario.toml`.
2. Add crisis, peak ultimatum, and join-offer events.
3. Add diegetic `crises`, `peak`, and `appeased` world news events to
   `events/99_sandbox_scenario_news.hsl` and English localisation.
4. Wire Arc 19 into all mod dispatchers and add the game-rule pin option.
5. Run `python core/tools/build_scenario_catalog.py`, verify `--check`, and
   compile HSL.

## Acceptance criteria

- `python core/tools/build_scenario_catalog.py --check` passes.
- HSL compilation succeeds with zero errors.
- Arc 6 (`ENG` Monarchical) and Arc 19 (`ENG` Communist) boosts/suppresses do
  not interfere with each other.

Status: ready-for-agent
Type: task
Blocked by: 08

# 09 - Add Arc 13: TUR Ottoman Restoration

## Goal

Implement Arc 13 (`TUR_ottoman_restoration_scenario`) for Turkey in `_sandbox`
(vanilla).

## Reference pattern

Mirror `docs/scenarios/GER_nazi_germany_scenario.toml` (two-variant arc),
events, news broadcasts, dispatcher wiring, and localisation.

## Spec details

- `id = "ottoman_restoration_scenario"`, `number = 13`, `status = "ready"`,
  `aggressor = "TUR"`, `key = "ottoman_restoration"`
- `has_dlc = ["Battle for the Bosporus"]` (verify exact DLC string in vanilla
  `common/national_focus/turkey.txt`)
- `targets = { a = ["GRE", "IRQ"], b = ["GRE", "YUG"] }`
- `suppress`: Kemalist/Axis/Turanist forks that conflict with Ottoman
  restoration (verify in `docs/gdd/National Focuses/turkey.md`)
- `paths` (verify all IDs against `docs/gdd/National Focuses/turkey.md`):
  - Ottoman trunk: `TUR_purge_the_kemalists`, `TUR_pivot_to_the_past`,
    `TUR_restore_the_divan`, `TUR_return_of_the_sultan`
  - War leaves: `TUR_reclaim_macedonia` (GRE), `TUR_press_the_austro_hungarian_claim`
    (YUG) / Iraqi expansion focus
- `ladder`: `crises_at_month = 18`, `peak_at_month = 34` (deep tree)
- `joiners`: `select = "top_n_by_scorer"`, `n = 2`,
  `require = ["same_ideology"]`

## Instructions

1. Create `docs/scenarios/TUR_ottoman_restoration_scenario.toml`.
2. Add crisis, peak ultimatum, and join-offer events.
3. Add diegetic `crises`, `peak`, and `appeased` world news events to
   `events/99_sandbox_scenario_news.hsl` and English localisation.
4. Wire Arc 13 into all mod dispatchers and add the game-rule pin option.
5. Run `python core/tools/build_scenario_catalog.py`, verify `--check`, and
   compile HSL.

## Acceptance criteria

- `python core/tools/build_scenario_catalog.py --check` passes.
- HSL compilation succeeds with zero errors.
- Every key focus and suppressed focus exists in
  `docs/gdd/National Focuses/turkey.md`.

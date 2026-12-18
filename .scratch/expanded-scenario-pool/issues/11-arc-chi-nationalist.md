Status: ready-for-agent
Type: task
Blocked by: 08

# 11 - Add Arc 15: CHI Nationalist China (`_sea` / NCNS tree)

## Goal

Implement Arc 15 (`CHI_nationalist_china_scenario`) for Nationalist China in
`_sandbox` (vanilla), targeting the NCNS `_sea` focus tree.

## Reference pattern

Mirror `docs/scenarios/GER_nazi_germany_scenario.toml` (two-variant arc),
events, news broadcasts, dispatcher wiring, and localisation.

## Spec details

- `id = "nationalist_china_scenario"`, `number = 15`, `status = "ready"`,
  `aggressor = "CHI"`, `key = "nationalist_china"`
- `has_dlc`: exact DLC string required for `china_nationalist_sea.txt` (verify
  in vanilla `common/national_focus/china_nationalist_sea.txt`)
- `targets = { a = ["SIK", "XSM", "TIB"], b = ["MAN", "JAP"] }`
- `paths` (verify all IDs against the CHI `_sea` graph in
  `docs/gdd/National Focuses/`):
  - Variant A (interior): `CHI_dang_guo`, `CHI_denounce_feudalism`,
    `CHI_one_nation_undivided`, `CHI_from_many_to_one`,
    `CHI_the_sky_cannot_have_two_suns`, `CHI_preemptive_strike`
  - Variant B (Japan/Manchuria): `CHI_dang_guo`,
    `CHI_prepare_for_a_change_in_leadership`, `CHI_avoid_another_crisis`,
    `CHI_preempt_the_inevitable`
- `ladder`: `crises_at_month = 12`, `peak_at_month = 24`
- `joiners`: `select = "top_n_by_scorer"`, `n = 2`,
  `require = ["same_continent"]`

## Instructions

1. Create `docs/scenarios/CHI_nationalist_china_scenario.toml`.
2. Add crisis, peak ultimatum, and join-offer events.
3. Add diegetic `crises`, `peak`, and `appeased` world news events to
   `events/99_sandbox_scenario_news.hsl` and English localisation.
4. Wire Arc 15 into all mod dispatchers and add the game-rule pin option.
5. Run `python core/tools/build_scenario_catalog.py`, verify `--check`, and
   compile HSL.

## Acceptance criteria

- `python core/tools/build_scenario_catalog.py --check` passes.
- HSL compilation succeeds with zero errors.
- Every key focus exists in the active CHI `_sea` focus graph.

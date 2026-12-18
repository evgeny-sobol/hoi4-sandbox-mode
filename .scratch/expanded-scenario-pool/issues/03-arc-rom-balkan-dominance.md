Status: ready-for-agent
Type: task
Blocked by: 01

# 03 - Add Arc 9: ROM Balkan Dominance

## Goal

Implement Arc 9 (`ROM_balkan_dominance_scenario`) for Romania in `_sandbox`
(vanilla).

## Reference pattern

Mirror `docs/scenarios/GER_nazi_germany_scenario.toml` (two-variant arc),
events, news broadcasts, dispatcher wiring, and localisation.

## Spec details

- `id = "balkan_dominance_scenario"`, `number = 9`, `status = "ready"`,
  `aggressor = "ROM"`, `key = "balkan_dominance"`
- `has_dlc`: none needed (Death or Dishonor is integrated into base game;
  verify in vanilla `common/national_focus/romania.txt`)
- `targets = { a = ["BUL", "HUN"], b = ["BUL", "GRE", "TUR"] }`
- `suppress = ["ROM_preserve_greater_romania"]`
- `paths` (verify all IDs against `docs/gdd/National Focuses/romania.md`):
  - Shared: `ROM_balkans_dominance`, `ROM_puppet_bulgaria`
  - Variant A tail: `ROM_align_hungary`
  - Variant B tail: `ROM_secure_greece`, `ROM_secure_the_bosporus`
- `ladder`: `crises_at_month = 12`, `peak_at_month = 24`
- `joiners`: `select = "top_n_by_scorer"`, `n = 2`,
  `require = ["same_continent"]`

## Instructions

1. Create `docs/scenarios/ROM_balkan_dominance_scenario.toml`.
2. Add crisis, peak ultimatum (defy -> wargoal; submit -> border/puppet/power
   price + `$sandbox_mutual_nap` + `$sandbox_submit_record`), and join-offer
   events following repo naming conventions.
3. Add diegetic `crises`, `peak`, and `appeased` world news events to
   `events/99_sandbox_scenario_news.hsl` and English localisation.
4. Wire Arc 9 into all mod dispatchers and add the game-rule pin option.
5. Run `python core/tools/build_scenario_catalog.py`, verify `--check`, and
   compile HSL.

## Acceptance criteria

- `python core/tools/build_scenario_catalog.py --check` passes.
- HSL compilation succeeds with zero errors.
- Every key focus and suppressed focus exists in
  `docs/gdd/National Focuses/romania.md`.
- Note: Romania tag is `ROM`, never `ROU`.

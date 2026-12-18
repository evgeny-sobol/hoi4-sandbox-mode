Status: ready-for-agent
Type: task
Blocked by: 08

# 10 - Add Arc 14: BRA Estado Novo / South American Hegemony

## Goal

Implement Arc 14 (`BRA_estado_novo_scenario`) for Brazil in `_sandbox`
(vanilla).

## Reference pattern

Mirror `docs/scenarios/GER_nazi_germany_scenario.toml` (two-variant arc) and
`[gate]` `hold_*` usage in `docs/gdd/Scenarios.md`.

## Spec details

- `id = "estado_novo_scenario"`, `number = 14`, `status = "ready"`,
  `aggressor = "BRA"`, `key = "estado_novo"`
- `has_dlc = ["Trial of Allegiance"]` (verify exact DLC string in vanilla
  `common/national_focus/brazil.txt`)
- `targets = { a = ["BOL", "URG"], b = ["BOL", "CHL"] }`
- `suppress`: democratic cooperation and civil-war forks
  (`BRA_cooperation_in_the_americas`, `BRA_ban_political_parties`, plus rival
  political roots; verify in `docs/gdd/National Focuses/brazil.md`)
- `gate`: `hold_ideology = "neutrality"`, `hold_max_months = 30`,
  `hold_reason = "no_regime_change"`
- `paths` (verify all IDs against `docs/gdd/National Focuses/brazil.md`):
  - Shared: `BRA_tribunal_de_seguranca_nacional`,
    `BRA_ensure_continued_military_support`, `BRA_estado_novo`,
    `BRA_the_polaca`, `BRA_domination_of_the_americas`, `BRA_attack_bolivia`
  - Variant B tail: `BRA_attack_chile`
- `ladder`: `crises_at_month = 14`, `peak_at_month = 28`
- `joiners`: `select = "top_n_by_scorer"`, `n = 2`,
  `require = ["same_continent"]`

## Instructions

1. Create `docs/scenarios/BRA_estado_novo_scenario.toml`.
2. Add crisis, peak ultimatum, and join-offer events.
3. Add diegetic `crises`, `peak`, and `appeased` world news events to
   `events/99_sandbox_scenario_news.hsl` and English localisation.
4. Wire Arc 14 into all mod dispatchers and add the game-rule pin option.
5. Run `python core/tools/build_scenario_catalog.py`, verify `--check`, and
   compile HSL.

## Acceptance criteria

- `python core/tools/build_scenario_catalog.py --check` passes.
- HSL compilation succeeds with zero errors.
- Every key focus and suppressed focus exists in
  `docs/gdd/National Focuses/brazil.md`.

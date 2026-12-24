Status: resolved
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

## Answer

Implemented Arc 11 (`PER_pahlavi_imperium_scenario`, number 11) for
Persia/Iran in `_sandbox`, mirroring the GER/POL/ROM patterns, plus the
PER focus-graph alias in core.

DLC verification: vanilla `common/national_focus/persia.txt` gates the
tree on a single `has_dlc = "Graveyard of Empires"` (exact string
confirmed), so the spec declares `has_dlc = ["Graveyard of Empires"]`
and the generated eligible check (and the hand repick mirror) chains
`and has_dlc("Graveyard of Empires")`.

Suppress derivation (the ticket left the IDs to verification): the
graph shows `PER_the_pahlavi_imperium` mutually exclusive with the
rival root `PER_rally_the_reformers`, and `PER_legacy_of_greatness`
mutually exclusive with its sibling `PER_stand_with_giants`. Both are
suppressed - the first closes the opposing root, the second forces the
legacy fork, the SOV/POL pattern. Both exist in the graph and carry
splice anchors in `persia.include`.

Files changed:

- sandbox-mod-core (`C:\Users\evgeny\Repos\HoI4\sandbox-mod-core`):
  `tools/build_scenario_catalog.py` (+1/-0: `PER -> persia` graph alias,
  added test-first with `test_persia_graph_alias`, +8/-0) and
  `localisation/english/99_sandbox_l_english.yml` (+30/-0, edited here
  first and synced byte-identical into `_sandbox` and `_sandbox/core/`;
  core tools likewise synced under `_sandbox/core/tools/`).
- `_sandbox`:
  - new `docs/scenarios/PER_pahlavi_imperium_scenario.toml` (64 lines):
    targets a = AFG, b = AFG/IRQ, the two suppress focuses above,
    ladder 16/28 with the crises/peak func pair, joiners n=2 with
    `require = ["same_ideology"]`.
  - new `events/99_sandbox_scenario_pahlavi_imperium.hsl` (124 lines;
    repo key naming convention): crisis .1 (rivalry on AFG in every
    variant), ultimatums .2 AFG (claimed states 415/1009, guarded, with
    concession-spirit fallback) and .6 IRQ (claimed states 1011/676,
    same terms - both taken from the vanilla demand-focus rewards),
    every submit closing with `$sandbox_mutual_nap` +
    `$sandbox_submit_record` and every defy granting
    `$create_wargoal(PREV, topple_government)`; join offer .4.
  - `common/scripted_effects/99_sandbox_scenarios.hsl` (+96/-1): Arc 11
    wired into set_targets, pick (pin/eligible/roll/pick_log), log
    variant, repick (eligible incl. the DLC test, roll, logs), seed,
    tick, new `sandbox_fire_pahlavi_imperium_crises/peak` (news
    .28/.29, joiner selection), s7 telemetry, appeasement resolution
    (news .30), success logs, ignite-by-war, civil-war derail,
    peak-timeout detail and the derail dispatcher.
  - `events/99_sandbox_scenario_news.hsl` (+57): diegetic crises .28,
    peak .29 and appeased .30 broadcasts with variant-conditional descs.
  - `common/game_rules/99_sandbox_scenario_rules.hsl` (+4) pin option
    and `common/scripted_triggers/99_sandbox_scenario_triggers.hsl`
    (+2) pin trigger; `localisation/english/99_sandbox_l_english.yml`
    (+30, BOM preserved) for all new strings.
  - generated: `99_sandbox_scenarios_gen.hsl` (+146, PER functions
    only), `docs/gdd/Scenarios Catalog.md` (+45, Persia section),
    `common/national_focus/persia.include` (+59: 7 plain boosts - the
    trunk plus `PER_demand_iraqi_territory`, which variant A's
    `PER_war_plan_darius` closure also pulls in - 2 variant-a gated,
    2 variant-b gated, 2 suppress modifiers, 11 sc_focus logs), and
    `99_sandbox_scenario_restraint_gen.hsl` (+36: new AFG/IRQ restraint
    blocks).

Paths follow the established per-variant shape: each variant repeats
the shared trunk and adds its tail, so the peak gate waits for
`PER_usurp_afghanistan` (A) or `PER_path_through_iraq` (B). Every listed
focus was verified against `docs/gdd/National Focuses/persia.md`,
vanilla `persia.txt` and the mod `persia.include` anchors.

Acceptance criteria:

- `python core/tools/build_scenario_catalog.py . --check` prints
  `11 spec(s), artifacts in sync`, exit 0.
- HSL compilation exits 0: `Recursive compilation completed! Total files
  processed: 8, up to date (skipped): 342`.
- Every key and suppressed focus exists in the persia focus graph
  (validator-checked and spot-verified in vanilla and the include).
- Extra verification: core unit tests 66/66 passed; static guards
  `check_pick_gate.py`, `check_repick_gate.py`, `check_derail_arms.py`,
  `check_peak_coverage.py` and `check_focus_splices.py` all report 0
  problems/offenders; no "scenario", "arc" or "variant" wording in the
  new localisation (checked programmatically); sync check reports
  `_sandbox: drifted=0`.

Deviations and why:

- The stale-graph check compares every aggressor graph against the
  newest spec mtime, so adding the PER spec staled all graphs. A full
  swimlane re-export was compared first: all eleven aggressor graphs
  are content-identical to the committed files, so only mtimes were
  refreshed (byte-identical rewrites, git-clean).
- The Windows builder rewrote the restraint gen HSL with CRLF endings;
  its LF form was restored (the +36 content diff is the legitimate new
  AFG/IRQ restraint blocks).
- `_sandbox-r56` localisation still drifts by the one shared file (it
  lacks the POL/ROM/HUN/PER strings); left untouched for the
  coordinator, as Rt56 remains deferred.
- Updating `docs/gdd/Scenarios.md` remains ticket 07's scope. Nothing
  else is undone; no commits were made in either repo (core changes
  await the coordinator's core-first commit and pin update, then the
  `_sandbox` commit).

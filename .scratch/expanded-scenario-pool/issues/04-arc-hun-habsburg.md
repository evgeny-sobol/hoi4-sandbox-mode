Status: resolved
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

## Answer

Implemented Arc 10 (`HUN_habsburg_restoration_scenario`, number 10) for
Hungary in `_sandbox`, reversing the earlier HUN exclusion per ADR-0014
and mirroring the GER/POL/ROM patterns. No core code change was needed:
the `HUN -> hungary` graph alias already existed.

DLC verification: vanilla `common/national_focus/hungary.txt` gates the
tree on a single `has_dlc = "Death or Dishonor"`, which has been
integrated into the base game since patch 1.14.3 (same evidence as
ticket 03), so no DLC gate is declared.

Files changed:

- sandbox-mod-core (`C:\Users\evgeny\Repos\HoI4\sandbox-mod-core`):
  `localisation/english/99_sandbox_l_english.yml` (+30/-0, the HUN keys,
  edited here first and synced byte-identical into `_sandbox` and
  `_sandbox/core/`). No builder or test changes, so the core suite is
  unchanged at 65/65.
- `_sandbox`:
  - new `docs/scenarios/HUN_habsburg_restoration_scenario.toml`
    (44 lines): targets a = AUS, b = AUS/CZE (CZE kept as the second
    target; nothing in vanilla or the graph argues for ROM instead),
    `suppress = ["HUN_economic_intervention"]` (the mutually exclusive
    rival root, forcing the monarchist trunk `HUN_balanced_budget`),
    ladder 10/20 with the crises/peak func pair, joiners n=2 with
    `require = ["same_continent"]`.
  - new `events/99_sandbox_scenario_habsburg_restoration.hsl`
    (120 lines; repo key naming convention): crisis .1 (rivalry on AUS
    in every variant), ultimatum .2 AUS (puppet submit - acceptance of
    the restored crown is the demand itself) and .6 CZE (Sudeten crown
    land state transfers 69/74 with concession-spirit fallback), every
    submit closing with `$sandbox_mutual_nap` +
    `$sandbox_submit_record` and every defy granting
    `$create_wargoal(PREV, topple_government)`; join offer .4.
  - `common/scripted_effects/99_sandbox_scenarios.hsl` (+97/-1): Arc 10
    wired into set_targets, pick (pin/eligible/roll/pick_log), log
    variant, repick (eligible/roll/logs), seed, tick, new
    `sandbox_fire_habsburg_restoration_crises/peak` (news .25/.26,
    joiner selection), s7 telemetry, appeasement resolution
    (news .27), success logs, ignite-by-war, civil-war derail,
    peak-timeout detail and the derail dispatcher.
  - `events/99_sandbox_scenario_news.hsl` (+57): diegetic crises .25,
    peak .26 and appeased .27 broadcasts with variant-conditional descs.
  - `common/game_rules/99_sandbox_scenario_rules.hsl` (+4) pin option
    and `common/scripted_triggers/99_sandbox_scenario_triggers.hsl`
    (+2) pin trigger; `localisation/english/99_sandbox_l_english.yml`
    (+30, BOM preserved) for all new strings.
  - generated: `99_sandbox_scenarios_gen.hsl` (+146, HUN functions
    only), `docs/gdd/Scenarios Catalog.md` (+33, Hungary section),
    `common/national_focus/hungary.include` (+27: 5 plain path boosts,
    1 suppress on `HUN_economic_intervention`, 5 sc_focus logs), and
    `99_sandbox_scenario_restraint_gen.hsl` (+18: new AUS restraint
    block; CZE was already covered via GER).

The path is a single shared entry (GER shape) since both variants share
the trunk; the peak gate waits for `HUN_take_austria_by_force` in both
variants. Vanilla confirms the ticket's tail preference: that focus has
an empty `bypass`, while its mutually exclusive sibling
`HUN_demand_a_referendum` is bypassable. Every listed focus was verified
against `docs/gdd/National Focuses/hungary.md` (clean linear chain, no
extra closure focuses), vanilla `hungary.txt` and the mod
`hungary.include` anchors.

Acceptance criteria:

- `python core/tools/build_scenario_catalog.py . --check` prints
  `10 spec(s), artifacts in sync`, exit 0.
- HSL compilation exits 0: `Recursive compilation completed! Total files
  processed: 8, up to date (skipped): 341`.
- Every key and suppressed focus exists in the hungary focus graph
  (validator-checked and spot-verified in vanilla and the include).
- Extra verification: core unit tests 65/65 passed (unchanged suite);
  static guards `check_pick_gate.py`, `check_repick_gate.py`,
  `check_derail_arms.py`, `check_peak_coverage.py` and
  `check_focus_splices.py` all report 0 problems/offenders; no
  "scenario", "arc" or "variant" wording in the new localisation
  (checked programmatically); sync check reports `_sandbox: drifted=0`.

Deviations and why:

- The stale-graph check compares every aggressor graph against the
  newest spec mtime, so adding the HUN spec staled all graphs. A full
  swimlane re-export was compared first: all ten aggressor graphs are
  content-identical to the committed files, so only mtimes were
  refreshed (byte-identical rewrites, git-clean).
- The Windows builder rewrote the restraint gen HSL with CRLF endings;
  its LF form was restored (the +18 content diff is the legitimate new
  AUS restraint block).
- `_sandbox-r56` localisation still drifts by the one shared file (it
  lacks the POL/ROM/HUN strings); left untouched for the coordinator,
  as Rt56 remains deferred.
- Updating `docs/gdd/Scenarios.md` (removing the obsolete HUN exclusion
  note) remains ticket 07's scope. Nothing else is undone; no commits
  were made in either repo (core localisation awaits the coordinator's
  core-first commit and pin update, then the `_sandbox` commit).

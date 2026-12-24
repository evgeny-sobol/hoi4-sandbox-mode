Status: resolved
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

## Answer

Implemented Arc 15 (`CHI_nationalist_china_scenario`, number 15) for
Nationalist China in `_sandbox` on the NCNS `_sea` tree, mirroring the
GER/POL patterns, plus the CHI focus-graph alias in core.

Verification highlights:

- DLC: vanilla `common/national_focus/china_nationalist_sea.txt` gates
  the tree on the exact string `has_dlc = "No Compromise, No Surrender"`
  (line 26 of the tree header); the spec declares it and both eligible
  paths chain it.
- No gate and no suppress, per the ticket: trunk focuses carry no
  government availability block (the party-state road runs under the
  starting Kuomintang government), so no hold is declared; the ticket
  lists no suppress focuses for this arc, so none were invented (the
  builder closure drops the dang_guo mutex rivals itself).
- Paths follow the ticket lists exactly (variant A interior chain,
  variant B preparation chain sharing `CHI_dang_guo`). Graph analysis
  confirms variant A's closure pulls in the extra prerequisite focuses
  of `CHI_preemptive_strike`, which the builder boosts and logs as
  usual; peak tails are `CHI_preemptive_strike` (A) and
  `CHI_preempt_the_inevitable` (B).

Files changed:

- sandbox-mod-core (`C:\Users\evgeny\Repos\HoI4\sandbox-mod-core`):
  `tools/build_scenario_catalog.py` (+1/-0: `CHI -> china_nationalist_sea`
  alias, added test-first with `test_china_sea_graph_alias`, +8/-0) and
  `localisation/english/99_sandbox_l_english.yml` (+42/-0, edited here
  first and synced byte-identical into `_sandbox` and `_sandbox/core/`;
  core tools likewise synced under `_sandbox/core/tools/`).
- `_sandbox`:
  - new `docs/scenarios/CHI_nationalist_china_scenario.toml` (54 lines):
    targets a = SIK/XSM/TIB, b = MAN/JAP; ladder 12/24 with the
    crises/peak func pair; joiners n=2 with
    `require = ["same_continent"]`; `has_dlc = ["No Compromise, No Surrender"]`.
  - new `events/99_sandbox_scenario_nationalist_china.hsl` (209 lines;
    repo key naming convention): crisis .1 (rivalry follows the variant
    lead: SIK for A, MAN for B), ultimatums .2 SIK / .3 XSM / .5 TIB
    (puppet submits - the annex-everything warlord demands softened),
    .6 MAN (puppet submit), .7 JAP (concessions power price), every
    defy granting `$create_wargoal(PREV, topple_government)`, every
    submit closing with `$sandbox_mutual_nap` +
    `$sandbox_submit_record`; join offer .4.
  - `common/scripted_effects/99_sandbox_scenarios.hsl` (+120/-1): Arc 15
    wired into set_targets, pick (pin/eligible/roll/pick_log), log
    variant, repick (eligible incl. the DLC test, roll, logs), seed
    (stamps the default 12 civil-war cap), tick, new
    `sandbox_fire_nationalist_china_crises/peak` (news .40/.41, joiner
    selection), s7 telemetry, appeasement resolution (news .42),
    success logs, ignite-by-war, civil-war derail, peak-timeout detail
    and the derail dispatcher.
  - `events/99_sandbox_scenario_news.hsl` (+57): diegetic crises .40,
    peak .41 and appeased .42 broadcasts with variant-conditional descs.
  - `common/game_rules/99_sandbox_scenario_rules.hsl` (+4) pin option
    and `common/scripted_triggers/99_sandbox_scenario_triggers.hsl`
    (+2) pin trigger; `localisation/english/99_sandbox_l_english.yml`
    (+42, BOM preserved) for all new strings.
  - generated: `99_sandbox_scenarios_gen.hsl` (+171, CHI functions
    only), `docs/gdd/Scenarios Catalog.md` (+87, China section),
    `common/national_focus/china_nationalist_sea.include` (+130: 1 plain
    shared boost, 22 variant-a gated, 3 variant-b gated, 26 sc_focus
    logs, no suppress), and
    `99_sandbox_scenario_restraint_gen.hsl` (+72: new SIK/XSM/TIB/MAN
    restraint blocks; LF form restored after the builder rewrite).

Every listed focus was verified against
`docs/gdd/National Focuses/china_nationalist_sea.md`, vanilla
`china_nationalist_sea.txt` (availability and reward blocks) and the mod
`china_nationalist_sea.include` anchors.

Acceptance criteria:

- `python core/tools/build_scenario_catalog.py . --check` prints
  `15 spec(s), artifacts in sync`, exit 0.
- HSL compilation exits 0: `Recursive compilation completed! Total files
  processed: 8, up to date (skipped): 346`.
- Every key focus exists in the active CHI `_sea` graph
  (validator-checked and spot-verified in vanilla and the include).
- Extra verification: core unit tests 74/74 passed; static guards
  `check_pick_gate.py`, `check_repick_gate.py`, `check_derail_arms.py`,
  `check_peak_coverage.py`, `check_focus_splices.py`,
  `check_join_lever.py` and `check_peak_timeout_detail.py` all report
  0 problems/offenders; no "scenario", "arc" or "variant" wording in
  the new localisation (checked programmatically); `_sandbox` sync
  drift is 0.

Deviations and why:

- `check_acceptance_static.py` exits 1 on its sync sub-check only
  (problems: 4 = two sync labels and their file lines):
  `DIFF common/macros.hml` (ticket 08) and
  `DIFF localisation/english/99_sandbox_l_english.yml` (this ticket),
  both `_sandbox-r56`-side drift. The dispatch forbids touching
  `_sandbox-r56`, and `_sandbox` itself reports `drifted=0` against its
  core checkout, so this is the intentional Rt56 lag. All other
  acceptance sub-checks pass within the same run.
- The stale-graph check compares every aggressor graph against the
  newest spec mtime, so adding the CHI spec staled all graphs. A full
  swimlane re-export was compared first: all fourteen wired-aggressor
  graphs are content-identical to the committed files, so only mtimes
  were refreshed (byte-identical rewrites, git-clean).
- Updating `docs/gdd/Scenarios.md` for Wave 2 remains ticket 16's
  scope. Nothing else is undone; no commits were made in either repo
  (core changes await the coordinator's core-first commit and pin
  update, then the `_sandbox` commit).

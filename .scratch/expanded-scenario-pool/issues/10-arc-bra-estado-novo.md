Status: resolved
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

## Answer

Implemented Arc 14 (`BRA_estado_novo_scenario`, number 14) for Brazil in
`_sandbox`, mirroring the GER/POL patterns plus the `[gate]` hold set,
and the BRA focus-graph alias in core.

Verification highlights:

- DLC: vanilla `common/national_focus/brazil.txt` gates the tree on the
  exact string `has_dlc = "Trial of Allegiance"`; the spec declares it
  and both eligible paths (generated and hand repick) chain it.
- Hold gate: `BRA_estado_novo` completes by retiring the democratic
  leader and promoting Vargas on a despotism/neutrality party, and
  `BRA_domination_of_the_americas` is available only under fascism or
  neutrality government - so the ticket's hold (`neutrality`, 30 months,
  `no_regime_change`) is required and declared. The generated derail
  block was spot-checked (hold counter, clock freeze, park at 30).
  No `civil_war_max_months` override: the ticket declares none, and the
  only civil-war fuse nearby is in the suppressed
  `BRA_ban_political_parties` reward, which the suppress list closes.
- Suppress derivation: ticket-named `BRA_cooperation_in_the_americas`
  (mutex with `BRA_domination_of_the_americas`) and
  `BRA_ban_political_parties`. Graph analysis added one rival root,
  `BRA_prepare_for_second_intentona` (mutex with the tribunal root, not
  a path ancestor). Two other mutex rivals were deliberately NOT
  suppressed despite being rivals: `BRA_estado_moderno` is an ancestor
  of the ethical-internationalism chain and
  `BRA_end_the_state_of_emergency` is an ancestor via restoration of
  honor, so closing either could starve the domination prerequisites;
  `BRA_ban_political_parties` is safe to close because its only path
  contribution runs through the reward-army alternative, while
  restoration of honor reaches the same prerequisite block without it.
  Suppress-wins semantics were verified in the splices (all three carry
  the suppress modifier and no boost or sc_focus log).

Files changed:

- sandbox-mod-core (`C:\Users\evgeny\Repos\HoI4\sandbox-mod-core`):
  `tools/build_scenario_catalog.py` (+1/-0: `BRA -> brazil` alias, added
  test-first with `test_brazil_graph_alias`, +8/-0) and
  `localisation/english/99_sandbox_l_english.yml` (+34/-0, edited here
  first and synced byte-identical into `_sandbox` and `_sandbox/core/`;
  core tools likewise synced under `_sandbox/core/tools/`).
- `_sandbox`:
  - new `docs/scenarios/BRA_estado_novo_scenario.toml` (70 lines):
    targets a = BOL/URG, b = BOL/CHL; the three suppress focuses above;
    `[gate]` hold trio as ticketed; ladder 14/28 with the crises/peak
    func pair; joiners n=2 with `require = ["same_continent"]`.
  - new `events/99_sandbox_scenario_estado_novo.hsl` (145 lines; repo
    key naming convention): crisis .1 (rivalry on BOL in every variant),
    ultimatums .2 BOL and .3 URG (puppet submits), .6 CHL (concessions
    power price), every defy granting
    `$create_wargoal(PREV, topple_government)`, every submit closing
    with `$sandbox_mutual_nap` + `$sandbox_submit_record`; join offer .4.
  - `common/scripted_effects/99_sandbox_scenarios.hsl` (+106/-1): Arc 14
    wired into set_targets, pick (pin/eligible/roll/pick_log), log
    variant, repick (eligible incl. DLC test, roll, logs), seed (stamps
    the default 12 civil-war cap), tick, new
    `sandbox_fire_estado_novo_crises/peak` (news .37/.38, joiner
    selection), s7 telemetry, appeasement resolution (news .39),
    success logs, ignite-by-war, civil-war derail, peak-timeout detail
    and the derail dispatcher.
  - `events/99_sandbox_scenario_news.hsl` (+57): diegetic crises .37,
    peak .38 and appeased .39 broadcasts with variant-conditional descs.
  - `common/game_rules/99_sandbox_scenario_rules.hsl` (+4) pin option
    and `common/scripted_triggers/99_sandbox_scenario_triggers.hsl`
    (+2) pin trigger; `localisation/english/99_sandbox_l_english.yml`
    (+34, BOM preserved) for all new strings.
  - generated: `99_sandbox_scenarios_gen.hsl` (+169, BRA functions
    only, including the hold derail block), `docs/gdd/Scenarios
    Catalog.md` (+111, Brazil section),
    `common/national_focus/brazil.include` (+181: 33 plain boosts,
    2 variant-b gated, 3 suppress modifiers, 35 sc_focus logs),
    and `99_sandbox_scenario_restraint_gen.hsl` (+54: new BOL/URG/CHL
    restraint blocks; LF form restored after the builder rewrite).

Paths repeat the trunk per variant in prerequisite order, so the peak
gate waits for `BRA_attack_bolivia` (A) or `BRA_attack_chile` (B);
`BRA_attack_chile` requires Bolivia in the graph, so both paths carry
it. Every listed focus was verified against
`docs/gdd/National Focuses/brazil.md`, vanilla `brazil.txt` (including
availability and reward blocks) and the mod `brazil.include` anchors.

Acceptance criteria:

- `python core/tools/build_scenario_catalog.py . --check` prints
  `14 spec(s), artifacts in sync`, exit 0.
- HSL compilation exits 0: `Recursive compilation completed! Total files
  processed: 8, up to date (skipped): 345`.
- Every key and suppressed focus exists in the brazil focus graph
  (validator-checked and spot-verified in vanilla and the include).
- Extra verification: core unit tests 73/73 passed; static guards
  `check_pick_gate.py`, `check_repick_gate.py`, `check_derail_arms.py`,
  `check_peak_coverage.py`, `check_focus_splices.py`,
  `check_join_lever.py` and `check_peak_timeout_detail.py` all report
  0 problems/offenders; no "scenario", "arc" or "variant" wording in
  the new localisation (checked programmatically); `_sandbox` sync
  drift is 0.

Deviations and why:

- Suppress set adjusted from the ticket's open-ended wording by graph
  evidence (above): one rival root added
  (`BRA_prepare_for_second_intentona`), two rivals deliberately left
  unsuppressed as path ancestors (`BRA_estado_moderno`,
  `BRA_end_the_state_of_emergency`).
- `check_acceptance_static.py` exits 1 on its sync sub-check only
  (problems: 4 = two sync labels and their file lines):
  `DIFF common/macros.hml` (ticket 08) and
  `DIFF localisation/english/99_sandbox_l_english.yml` (this ticket),
  both `_sandbox-r56`-side drift. The dispatch forbids touching
  `_sandbox-r56`, and `_sandbox` itself reports `drifted=0` against its
  core checkout, so this is the intentional Rt56 lag. All other
  acceptance sub-checks pass within the same run.
- The stale-graph check compares every aggressor graph against the
  newest spec mtime, so adding the BRA spec staled all graphs. A full
  swimlane re-export was compared first: all thirteen wired-aggressor
  graphs are content-identical to the committed files, so only mtimes
  were refreshed (byte-identical rewrites, git-clean).
- Updating `docs/gdd/Scenarios.md` for Wave 2 remains ticket 16's
  scope. Nothing else is undone; no commits were made in either repo
  (core changes await the coordinator's core-first commit and pin
  update, then the `_sandbox` commit).

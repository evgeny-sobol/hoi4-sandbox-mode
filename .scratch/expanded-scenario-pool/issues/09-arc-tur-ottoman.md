Status: resolved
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

## Answer

Implemented Arc 13 (`TUR_ottoman_restoration_scenario`, number 13) for
Turkey in `_sandbox`, mirroring the GER/POL/ROM patterns, plus the TUR
focus-graph alias in core. No `[gate]` table is declared and no
`civil_war_max_months` override: verification below shows the trunk
needs neither (the sultanate flip is a focus reward, not a civil war),
so the default 12-month civil-war cap from ticket 08 applies.

Verification highlights:

- DLC: vanilla `common/national_focus/turkey.txt` line 10 gates the tree
  on the exact string `has_dlc = "Battle for the Bosporus"`; the spec
  declares it and both the generated eligible check and the hand repick
  mirror chain it.
- Flip path: `TUR_pivot_to_the_past` (available with the invited-officers
  flag, no civil war) -> `TUR_purge_the_kemalists` ->
  `TUR_restore_the_divan` -> `TUR_return_of_the_sultan`, whose reward
  promotes the sultan leader and sets the party - a government flip by
  focus completion with no `available` government block on the trunk
  focuses and no civil-war fuse in their rewards. Hence no hold gate.
- Iraqi leaf: the ticket's unnamed Iraqi focus is
  `TUR_secure_the_iraqi_oil` (annex-everything wargoal on IRQ). The
  embargo-named alternative was rejected: it sits in the rival
  foreign-policy branch and only moves opinion modifiers.
- Suppress set derived from graph mutex pairs: the two pivot-fork
  rivals `TUR_continue_to_prioritise_balkan_integrity` (Kemalist) and
  `TUR_reconfigure_our_foreign_policy` (Axis/Soviet), the Iraqi rival
  leaf `TUR_support_the_golden_square` (mutex with secure_the_iraqi_oil),
  and the Turanist culmination `TUR_turanist_ambition`. None is a path
  focus or a path ancestor (checked against builder closures); all
  exist in the graph with include anchors.

Files changed:

- sandbox-mod-core (`C:\Users\evgeny\Repos\HoI4\sandbox-mod-core`):
  `tools/build_scenario_catalog.py` (+1/-0: `TUR -> turkey` alias, added
  test-first with `test_turkey_graph_alias`, +8/-0) and
  `localisation/english/99_sandbox_l_english.yml` (+34/-0, edited here
  first and synced byte-identical into `_sandbox` and `_sandbox/core/`;
  core tools likewise synced under `_sandbox/core/tools/`).
- `_sandbox`:
  - new `docs/scenarios/TUR_ottoman_restoration_scenario.toml` (67 lines):
    targets a = GRE/IRQ, b = GRE/YUG; the four suppress focuses above;
    ladder 18/34 with the crises/peak func pair; joiners n=2 with
    `require = ["same_ideology"]`; `has_dlc = ["Battle for the Bosporus"]`.
  - new `events/99_sandbox_scenario_ottoman_restoration.hsl` (153 lines;
    repo key naming convention): crisis .1 (rivalry on GRE in every
    variant), ultimatums .2 GRE (claimed states 184/731 guarded, with
    concession fallback), .6 IRQ (Basrah 1011/Mosul 676, same terms),
    .3 YUG (concessions power price), every defy granting
    `$create_wargoal(PREV, topple_government)`, every submit closing
    with `$sandbox_mutual_nap` + `$sandbox_submit_record`; join offer .4.
  - `common/scripted_effects/99_sandbox_scenarios.hsl` (+107/-1): Arc 13
    wired into set_targets, pick (pin/eligible/roll/pick_log), log
    variant, repick (eligible incl. the DLC test, roll, logs), seed
    (stamps the default 12 civil-war cap), tick, new
    `sandbox_fire_ottoman_restoration_crises/peak` (news .34/.35, joiner
    selection), s7 telemetry, appeasement resolution (news .36),
    success logs, ignite-by-war, civil-war derail, peak-timeout detail
    and the derail dispatcher.
  - `events/99_sandbox_scenario_news.hsl` (+57): diegetic crises .34,
    peak .35 and appeased .36 broadcasts with variant-conditional descs.
  - `common/game_rules/99_sandbox_scenario_rules.hsl` (+4) pin option and
    `common/scripted_triggers/99_sandbox_scenario_triggers.hsl` (+2) pin
    trigger; `localisation/english/99_sandbox_l_english.yml` (+34, BOM
    preserved) for all new strings.
  - generated: `99_sandbox_scenarios_gen.hsl` (+159, TUR functions only),
    `docs/gdd/Scenarios Catalog.md` (+178, Turkey section),
    `common/national_focus/turkey.include` (+323: 24 plain boosts,
    38 variant-a gated, 1 variant-b gated, 4 suppress modifiers,
    63 sc_focus logs - the deep tree closure is large because
    `TUR_secure_the_iraqi_oil` sits behind the training-facility chain),
    restraint gen HSL (content unchanged: GRE/IRQ/YUG were already
    target tags; only the builder's CRLF rewrite was restored to LF).
  - `docs/gdd/National Focuses/turkey.md` (+183/-180): refreshed from a
    full swimlane re-export. Vanilla gained GOE focuses since the last
    export; the diff was verified additive in an unrelated tier
    (prerequisites, mutex pairs and both variant closures for this arc
    are identical old-vs-new) before adopting it.

Paths repeat the trunk per variant (POL/ROM shape) in prerequisite
order, so the peak gate waits for `TUR_secure_the_iraqi_oil` (A) or
`TUR_press_the_austro_hungarian_claim` (B). Every listed focus was
verified against the refreshed graph, vanilla `turkey.txt` and the mod
`turkey.include` anchors.

Acceptance criteria:

- `python core/tools/build_scenario_catalog.py . --check` prints
  `13 spec(s), artifacts in sync`, exit 0.
- HSL compilation exits 0: `Recursive compilation completed! Total files
  processed: 8, up to date (skipped): 344`.
- Every key and suppressed focus exists in the turkey focus graph
  (validator-checked and spot-verified in vanilla and the include).
- Extra verification: core unit tests 72/72 passed; static guards
  `check_pick_gate.py`, `check_repick_gate.py`, `check_derail_arms.py`,
  `check_peak_coverage.py`, `check_focus_splices.py`,
  `check_join_lever.py` and `check_peak_timeout_detail.py` all report
  0 problems/offenders; no "scenario", "arc" or "variant" wording in
  the new localisation (checked programmatically).

Deviations and why:

- `check_acceptance_static.py` exits 1 on its sync sub-check only:
  `DIFF common/macros.hml` (ticket 08, pre-existing) and
  `DIFF localisation/english/99_sandbox_l_english.yml` (this ticket),
  both `_sandbox-r56`-side drift. The dispatch forbids touching
  `_sandbox-r56`, and `_sandbox` itself reports `drifted=0` against its
  core checkout, so the failure is the intentional Rt56 lag, not
  `_sandbox` drift. All other acceptance sub-checks (ultimatum prices,
  catalog agreement, focus gate, ADR guards) pass as part of the same
  run (problems: 4 = the two sync labels and their file lines).
- The refreshed turkey focus graph is a real content change (above),
  adopted because the stale-graph checker compares mtimes and the
  export proved the committed graph behind vanilla; closure impact was
  verified nil for this arc before adopting.
- Updating `docs/gdd/Scenarios.md` for Wave 2 remains ticket 16's
  scope. Nothing else is undone; no commits were made in either repo
  (core changes await the coordinator's core-first commit and pin
  update, then the `_sandbox` commit).

Status: resolved
Type: task
Blocked by: 08

# 12 - Add Arc 16: GER Kaiser / Monarchist Restoration

## Goal

Implement Arc 16 (`GER_kaiser_germany_scenario`) as a second arc for Germany in
`_sandbox` (vanilla), using the Gotterdammerung `_ww` monarchist branch.

## Reference pattern

Mirror `docs/scenarios/GER_nazi_germany_scenario.toml` (two-variant arc) and
verify that focus boosts/suppresses for Arc 1 and Arc 16 are scoped to their
own arc id (`sandbox_scenario == 1` vs `sandbox_scenario == 16`) so they never
collide.

## Spec details

- `id = "kaiser_germany_scenario"`, `number = 16`, `status = "ready"`,
  `aggressor = "GER"`, `key = "kaiser_germany"`
- `has_dlc`: exact Gotterdammerung DLC string (verify in vanilla
  `common/national_focus/germany.txt`)
- `targets = { a = ["BEL", "LUX", "FRA"], b = ["POL", "SOV"] }` (verify exact
  targets matching `GER_schlieffen_once_more_ww` and `GER_strike_eastward`)
- `suppress = ["GER_remilitarize_the_rhineland"]` (forces `GER_oppose_hitler_ww`)
- `gate`: `hold_ideology = "neutrality"`, `hold_max_months = 30`,
  `hold_reason = "no_regime_change"`, `civil_war_max_months = 18`
- `paths` (verify all IDs against `docs/gdd/National Focuses/germany.md`):
  - Shared: `GER_oppose_hitler_ww`, `GER_tend_to_the_future_of_germany`,
    `GER_monarchist_sentiment`, `GER_revive_the_kaiserreich_ww`,
    `GER_return_of_the_kaiser_ww`
  - Variant A tail: `GER_realpolitik`, `GER_reject_the_locarno_treaty`,
    `GER_schlieffen_once_more_ww`
  - Variant B tail: `GER_restore_the_brest_litovsk_borders`,
    `GER_subduing_the_baltic_states`, `GER_strike_eastward`
- `ladder`: `crises_at_month = 14`, `peak_at_month = 28`
- `joiners`: `select = "top_n_by_scorer"`, `n = 2`,
  `require = ["same_ideology", "same_continent"]`

## Instructions

1. Create `docs/scenarios/GER_kaiser_germany_scenario.toml`.
2. Add crisis, peak ultimatum, and join-offer events.
3. Add diegetic `crises`, `peak`, and `appeased` world news events to
   `events/99_sandbox_scenario_news.hsl` and English localisation.
4. Wire Arc 16 into all mod dispatchers and add the game-rule pin option.
5. Run `python core/tools/build_scenario_catalog.py`, verify `--check`, and
   compile HSL.

## Acceptance criteria

- `python core/tools/build_scenario_catalog.py --check` passes.
- HSL compilation succeeds with zero errors.
- Arc 1 (`GER` Nazi) and Arc 16 (`GER` Kaiser) boosts/suppresses do not
  interfere with each other.

## Answer

Implemented Arc 16 (`GER_kaiser_germany_scenario`, number 16) as the
second GER arc in `_sandbox`, and - the ticket's central prerequisite -
verified and fixed boost/suppress scoping for multi-arc aggressors in
core (test-first). The pre-existing machinery was NOT scoped: runtime
macros gated only on `is_live_scenario_aggressor()` (any live arc), and
the builder merged boost plans per aggressor with suppress-wins applied
globally, which would have let Arc 16's suppress of
`GER_remilitarize_the_rhineland` (an Arc 1 key focus) close that focus
during Arc 1 and cross-boosted both paths.

Core fix (sandbox-mod-core first, synced into `_sandbox` only):

- New arc-scoped macros in `common/macros.hml` (+20):
  `ai_scenario_focus_boost_arc(N)`,
  `ai_scenario_focus_boost_variant_arc(N, variant)` and
  `ai_scenario_focus_suppress_arc(N)`, each adding
  `global.sandbox_scenario == N` to the existing live-aggressor gate.
  Completion-gated (`after`) boosts gain the same scenario line in the
  builder's after-insert for scoped arcs.
- Builder (`tools/build_scenario_catalog.py` +137/-77): boost plans are
  now per-arc entries `(arc number, variant gate, after gate)` and
  suppress plans are per-focus arc-number lists (`expected_suppress`
  return type changed accordingly; call sites updated). Aggressors with
  exactly one wired arc keep the legacy unscoped shapes byte-for-byte
  (0 sentinel - every existing include and the golden test unchanged);
  multi-arc aggressors emit scoped inserts per owning arc, and the
  suppress pop in `expected_boosts` now removes only the suppressing
  arc's own boost entries, so cross-arc boost+suppress coexistence
  (remilitarize: `boost_arc(1)` + `suppress_arc(16)`) is representable.
  Check/apply splicers, canonical regexes and shape labels handle
  multiple inserts per focus; the sc_focus completion log stays shared
  (one block per boosted focus; its line already prints the live
  `sc=` id, so per-arc filtering remains possible in analysis).
- New test `test_multi_arc_aggressor_scopes_boosts_and_suppresses`
  (written failing first): two wired GER specs (numbers 1 and 16) in
  one fixture mod with an overlapping focus, a variant-gated focus and
  a cross-arc suppress/boost conflict; asserts scoped inserts for both
  arcs, no legacy unscoped forms, coexistence on the conflicted focus,
  and `--check` idempotence. Suite total 75/75, including all
  single-arc suppress/boost regressions.

Verification highlights for the Kaiser spec itself:

- DLC: vanilla `germany.txt` tree gate is the exact string
  `has_dlc = "Gotterdammerung"`; declared and chained in both eligible
  paths.
- Gate: `GER_oppose_hitler_ww` (fascism-available root, reward fires the
  civil-war event) -> ... -> `GER_return_of_the_kaiser_ww`, which
  requires neutrality government - so the ticketed hold trio
  (neutrality/30/`no_regime_change`) plus `civil_war_max_months = 18`
  are declared; generated seed stamps 18 and the derail hold block was
  spot-checked. No shipped spec mutated Arc 1's behaviour: Arc 1's seed
  still stamps 12.
- Suppress: `GER_remilitarize_the_rhineland` is mutually exclusive with
  `GER_oppose_hitler_ww` in vanilla, forcing the monarchist root as the
  ticket intends; with scoping it no longer touches Arc 1.
- Targets match the vanilla leaves: `GER_schlieffen_once_more_ww`
  claims/wargoals BEL/LUX/FRA (variant A), `GER_strike_eastward` annexes
  SOV and the Brest-Litovsk focus grounds POL (variant B).

Files changed:

- sandbox-mod-core (`C:\Users\evgeny\Repos\HoI4\sandbox-mod-core`):
  `tools/build_scenario_catalog.py` (+137/-77),
  `tools/test_build_scenario_catalog.py` (+56/-0: the multi-arc test),
  `common/macros.hml` (+20/-0),
  `localisation/english/99_sandbox_l_english.yml` (+42/-0, edited here
  first). Builder, tests, macros and localisation synced byte-identical
  into `_sandbox` root copies and `_sandbox/core/` counterparts
  (macros copied manually to both places, deliberately not via a plain
  `sync_core.py` run, which would have written `_sandbox-r56`).
- `_sandbox`:
  - new `docs/scenarios/GER_kaiser_germany_scenario.toml` (70 lines):
    targets a = BEL/LUX/FRA, b = POL/SOV; suppress remilitarize; gate
    hold trio + `civil_war_max_months = 18`; ladder 14/28; joiners n=2
    with both `same_ideology` and `same_continent` filters.
  - new `events/99_sandbox_scenario_kaiser_germany.hsl` (212 lines;
    repo key naming convention): crisis .1 (rivalry follows the variant
    lead: BEL for A, POL for B), ultimatums .2 BEL (Ardennes state 980
    guarded transfer), .3 LUX (puppet), .5 FRA / .6 POL / .7 SOV
    (concessions power price), every defy granting
    `$create_wargoal(PREV, topple_government)`, every submit closing
    with `$sandbox_mutual_nap` + `$sandbox_submit_record`; join .4.
  - `common/scripted_effects/99_sandbox_scenarios.hsl` (+120/-1): Arc 16
    wired into set_targets, pick (pin/eligible/roll/pick_log), log
    variant, repick (eligible incl. DLC test, roll, logs), seed (stamps
    the 18 civil-war cap), tick, new
    `sandbox_fire_kaiser_germany_crises/peak` (news .43/.44, joiner
    selection), s7 telemetry, appeasement resolution (news .45),
    success logs, ignite-by-war, civil-war derail, peak-timeout detail
    and the derail dispatcher. The dispatcher branch for Arc 1 entries
    is untouched; GER now dispatches on scenario id at every site.
  - `events/99_sandbox_scenario_news.hsl` (+57): diegetic crises .43,
    peak .44 and appeased .45 broadcasts with variant-conditional descs.
  - `common/game_rules/99_sandbox_scenario_rules.hsl` (+4) pin option and
    `common/scripted_triggers/99_sandbox_scenario_triggers.hsl` (+2)
    pin trigger; `localisation/english/99_sandbox_l_english.yml` (+42,
    BOM preserved) for all new strings.
  - `common/macros.hml` (+20): the three arc-scoped macros above.
  - generated: `99_sandbox_scenarios_gen.hsl` (+181, Kaiser functions
    only), `docs/gdd/Scenarios Catalog.md` (+81, Germany now shows both
    arcs), `common/national_focus/germany.include` (+141/-14: every GER
    splice converted to arc-scoped forms - 14 `boost_arc(1)`, 6
    `boost_arc(16)`, 19 variant-arc inserts, 1 `suppress_arc(16)`,
    zero legacy unscoped forms remain; the 14 deletions are the legacy
    plain Arc 1 boosts it replaces), restraint gen HSL (content
    unchanged: BEL/LUX/FRA/POL/SOV were already target tags; only the
    builder's CRLF rewrite was restored to LF).

Paths repeat the trunk per variant in prerequisite order, so the peak
gate waits for `GER_schlieffen_once_more_ww` (A) or
`GER_strike_eastward` (B). Every listed focus was verified against
`docs/gdd/National Focuses/germany.md`, vanilla `germany.txt`
(availability and reward blocks) and the mod `germany.include` anchors.

Acceptance criteria:

- `python core/tools/build_scenario_catalog.py . --check` prints
  `16 spec(s), artifacts in sync`, exit 0. (The pre-change builder run
  on the unmodified tree also passed, proving single-arc shapes are
  byte-stable under the refactor.)
- HSL compilation exits 0: `Recursive compilation completed! Total files
  processed: 150, up to date (skipped): 205`; the compiled remilitarize
  block was spot-checked (`factor = 0` + live-aggressor +
  `check_variable = { global.sandbox_scenario = 16 }` for the suppress,
  factor 5 scoped to arc 1 for the boost).
- Arc 1/Arc 16 non-interference: scoped splices verified in the include
  (remilitarize carries `boost_arc(1)` + `suppress_arc(16)` and neither
  legacy form; oppose_hitler_ww carries only `boost_arc(16)`), covered
  by the new core unit test, and single-arc regression tests all pass.
- Extra verification: core unit tests 75/75 passed; static guards
  `check_pick_gate.py`, `check_repick_gate.py`, `check_derail_arms.py`,
  `check_peak_coverage.py`, `check_focus_splices.py`,
  `check_join_lever.py` and `check_peak_timeout_detail.py` all report
  0 problems/offenders; no "scenario", "arc" or "variant" wording in
  the new localisation (checked programmatically); `_sandbox` sync
  drift is 0.

Deviations and why:

- `check_acceptance_static.py` exits 1 on its sync sub-check only
  (problems: 4 = two sync labels and their file lines):
  `DIFF common/macros.hml` (tickets 08+12) and
  `DIFF localisation/english/99_sandbox_l_english.yml` (this ticket),
  both `_sandbox-r56`-side drift. The dispatch forbids touching
  `_sandbox-r56`, and `_sandbox` itself reports `drifted=0` against its
  core checkout, so this is the intentional Rt56 lag. All other
  acceptance sub-checks pass within the same run. Note Rt56 will need
  the arc-scoped macro forms carried into its own splices when its
  second GER arc lands there; the builder already emits them
  generically for any multi-arc aggressor.
- The stale-graph check compares every aggressor graph against the
  newest spec mtime, so adding the Kaiser spec staled all graphs. A
  full swimlane re-export was compared first: all fourteen
  wired-aggressor graphs are content-identical to the committed files,
  so only mtimes were refreshed (byte-identical rewrites, git-clean).
- Updating `docs/gdd/Scenarios.md` for Wave 2 remains ticket 16's
  scope (it should also document the arc-scoped boost forms). Nothing
  else is undone; no commits were made in either repo (core changes
  await the coordinator's core-first commit and pin update, then the
  `_sandbox` commit).

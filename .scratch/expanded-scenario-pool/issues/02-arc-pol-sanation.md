Status: resolved
Type: task
Blocked by: 01

# 02 - Add Arc 8: POL Sanation Revanchism

## Goal

Implement Arc 8 (`POL_sanation_revanchism_scenario`) for Poland in `_sandbox`
(vanilla).

## Reference pattern

Mirror the structure of `docs/scenarios/GER_nazi_germany_scenario.toml`
(two-variant arc), its events in `events/`, its `sandbox_news` broadcasts in
`events/99_sandbox_scenario_news.hsl`, its dispatcher branches, and its
localisation entries.

## Spec details

- `id = "sanation_revanchism_scenario"`, `number = 8`, `status = "ready"`,
  `aggressor = "POL"`, `key = "sanation_revanchism"`
- `has_dlc = ["Poland: United and Ready"]` (verify exact DLC string in vanilla
  `common/national_focus/poland.txt`; note NSB also unlocks Poland's tree -
  verify whether `has_dlc` needs OR support or if `Poland: United and Ready` is
  always present in base game)
- `targets = { a = ["LIT", "LAT", "EST"], b = ["CZE", "LIT"] }`
- `suppress`: rival political roots and left Sanation forks
  (`POL_organize_the_peasants_strike`, `POL_nationalist_constitution`,
  `POL_assemble_the_regency_council`, `POL_restore_the_sejm`,
  `POL_the_left_chairman`, `POL_the_sanation_left`)
- `paths` (verify all IDs against `docs/gdd/National Focuses/poland.md`):
  - Shared trunk: `POL_complete_april_constitution`, `POL_polish_militarism`,
    `POL_consolidate_sanation_government`, `POL_the_sanation_right`,
    `POL_second_man_of_the_state`, `POL_ozon`, `POL_polish_revanchism`
  - Variant A tail: `POL_lithuanian_annexation`, `POL_baltic_ultimatums`
  - Variant B tail: `POL_pan_slavic_revanchism`, `POL_annex_czech`
- `ladder`: `crises_at_month = 16`, `peak_at_month = 30`
- `joiners`: `select = "top_n_by_scorer"`, `n = 2`,
  `require = ["same_continent"]`

## Instructions

1. Create `docs/scenarios/POL_sanation_revanchism_scenario.toml`.
2. Add crisis, peak ultimatum (each defy grants `$create_wargoal(PREV, topple_government)`;
   each submit uses `$sandbox_submit_puppet` / `$sandbox_submit_state` +
   `$sandbox_mutual_nap` + `$sandbox_submit_record`), and join-offer events in
   `events/99_sandbox_pol_sanation.hsl` (or matching repo naming convention).
3. Add diegetic `crises`, `peak`, and `appeased` world news events to
   `events/99_sandbox_scenario_news.hsl` and English localisation.
4. Wire Arc 8 into the mod dispatchers (`sandbox_set_targets`,
   `sandbox_seed_actors`, `sandbox_scenario_tick`,
   `sandbox_scenario_maybe_repick`, `sandbox_log_scenario_success`,
   `sandbox_resolve_appeasement`, `sandbox_log_peak_timeout_detail`) and add
   the game-rule pin option.
5. Run `python core/tools/build_scenario_catalog.py`, verify `--check`, and
   compile HSL.

## Acceptance criteria

- `python core/tools/build_scenario_catalog.py --check` passes.
- HSL compilation succeeds with zero errors.
- Every key focus and suppressed focus exists in
  `docs/gdd/National Focuses/poland.md`.
- No internal terms ("scenario", "arc", "variant") appear in news/event text.

## Answer

Implemented Arc 8 (`POL_sanation_revanchism_scenario`, number 8) for Poland
in `_sandbox`, mirroring the GER/SOV patterns, plus the small core
extension the DLC verification showed was required.

DLC verification (the ticket's open question): vanilla
`common/national_focus/poland.txt` lines 10-13 unlock the Polish tree under
`OR { has_dlc = "Poland: United and Ready"; has_dlc = "No Step Back" }`, so
the gate is any-of, not all-of: `Poland: United and Ready` is a free pack
that an NSB owner may never have claimed, and an AND list would wrongly
exclude them (and vice versa). Ticket 01's `has_dlc` is an AND list, so
core gained the any-of counterpart `has_dlc_any` (test-first):

- `validate_spec()` accepts optional `has_dlc_any` as a list of non-empty
  strings; absence or empty means no any-of group.
- `render_pick()` chains a multi-entry group as
  `and (has_dlc("<a>") or has_dlc("<b>"))` on the eligible `if` line (a
  single entry needs no group). The compiled output was verified to emit
  a Clausewitz `OR = { has_dlc = ... }` block inside the limit.
- `graph_path_for` / `include_path_for` gained the `POL -> poland` alias
  (the builder otherwise looked for `pol.md`).

Files changed:

- sandbox-mod-core (`C:\Users\evgeny\Repos\HoI4\sandbox-mod-core`):
  `tools/build_scenario_catalog.py` (+23/-3) and
  `tools/test_build_scenario_catalog.py` (+77/-0; 7 new `has_dlc_any`
  tests plus `test_poland_graph_alias`, all written failing first).
- `_sandbox` (synced core tools byte-identical under `core/tools/`):
  - new `docs/scenarios/POL_sanation_revanchism_scenario.toml` (73 lines):
    `has_dlc_any = ["Poland: United and Ready", "No Step Back"]`,
    targets a = LIT/LAT/EST and b = CZE/LIT, the six ticket suppress
    focuses, ladder 16/30 with the crises/peak func pair, joiners n=2
    with `require = ["same_continent"]`.
  - new `events/99_sandbox_scenario_sanation_revanchism.hsl` (178 lines;
    named by the repo key convention, not the ticket's suggested name):
    crisis .1 (rivalry follows the variant lead), ultimatums .2 LIT /
    .3 LAT / .5 EST (Baltic puppet submits) and .6 CZE (Zaolzie state 72
    transfer with concession-spirit fallback; every defy grants
    `$create_wargoal(PREV, topple_government)`), join offer .4. Lithuania
    takes the same .2 note in both variants.
  - `common/scripted_effects/99_sandbox_scenarios.hsl` (+120/-1): Arc 8
    wired into set_targets, pick (pin/eligible/roll/pick_log), log
    variant, repick (eligible incl. the any-of DLC test, roll, logs),
    seed, tick, new `sandbox_fire_sanation_revanchism_crises/peak`
    (news .19/.20, joiner selection), s7 telemetry, appeasement
    resolution (news .21), success logs, ignite-by-war, civil-war derail,
    peak-timeout detail and the derail dispatcher.
  - `events/99_sandbox_scenario_news.hsl` (+57): diegetic crises .19,
    peak .20 and appeased .21 broadcasts with variant-conditional descs.
  - `common/game_rules/99_sandbox_scenario_rules.hsl` (+4) pin option and
    `common/scripted_triggers/99_sandbox_scenario_triggers.hsl` (+2) pin
    trigger; `localisation/english/99_sandbox_l_english.yml` (+38, BOM
    preserved) for all new event/news/rule strings.
  - generated: `99_sandbox_scenarios_gen.hsl` (+170, POL functions only),
    `docs/gdd/Scenarios Catalog.md` (+54, Poland section),
    `common/national_focus/poland.include` (+92: 7 plain trunk boosts,
    7 variant-a gated (A tail plus closure ancestors), 2 variant-b
    gated, 6 suppress modifiers - the suppressed `POL_the_sanation_left`
    sits in the A closure and suppress wins, per the builder rule),
    and the restraint gen HSL (content unchanged; see deviations).

Paths follow the established per-variant shape (ITA/SOV): each variant
path repeats the shared trunk and adds its tail, so the peak gate waits
for `POL_baltic_ultimatums` (A) or `POL_annex_czech` (B). Every listed
focus was verified against `docs/gdd/National Focuses/poland.md`, vanilla
`poland.txt` and the mod `poland.include` anchors.

Acceptance criteria:

- `python core/tools/build_scenario_catalog.py . --check` prints
  `8 spec(s), artifacts in sync`, exit 0.
- HSL compilation exits 0: `Recursive compilation completed! Total files
  processed: 8, up to date (skipped): 339` on the final incremental run
  (the first full run after the edits compiled all touched files,
  including the parenthesized OR gate in gen and repick).
- Every key and suppressed focus exists in the poland focus graph
  (validator-checked; also spot-verified in vanilla and the include).
- No "scenario", "arc" or "variant" wording in the new event/news
  localisation (checked programmatically over the added keys).
- Extra static guards pass: `check_pick_gate.py`, `check_repick_gate.py`,
  `check_derail_arms.py`, `check_peak_coverage.py` all report 0 problems
  for both mods; core unit tests 64/64 passed.

Deviations and why:

- Core `has_dlc_any` and the POL graph alias go beyond ticket 01's schema.
  The ticket explicitly asked to verify OR support; vanilla's OR tree
  availability made it necessary for a correct gate. ADR-0014 and the
  GDD schema text should record `has_dlc_any` with the ticket 07 GDD
  update.
- The stale-graph check compares every aggressor graph against the
  newest spec mtime, so adding the POL spec staled all graphs. A full
  swimlane re-export was compared first: all eight aggressor graphs are
  content-identical to the committed files, so only mtimes were
  refreshed (byte-identical rewrites, git-clean).
- The Windows builder rewrote the restraint gen HSL with CRLF endings;
  its original LF bytes were restored (content unchanged - every POL
  target tag was already in the restraint set via GER/SOV).
- Updating `docs/gdd/Scenarios.md` for the new arc and field remains
  ticket 07's scope. Nothing else is undone; no commits were made in
  either repo (core tools await the coordinator's core-first commit and
  pin update, then the `_sandbox` commit).

Status: resolved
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

## Answer

Implemented Arc 9 (`ROM_balkan_dominance_scenario`, number 9) for Romania
in `_sandbox`, mirroring the GER/SOV/POL patterns, plus the ROM
focus-graph alias in core.

DLC verification: vanilla `common/national_focus/romania.txt` gates the
tree on a single `has_dlc = "Death or Dishonor"` (no OR alternative), and
Death or Dishonor has been integrated into the base game since patch
1.14.3 (`docs/gdd/Economic Posture.md` DLC section: the check passes even
with every launcher-visible DLC disabled), so no `has_dlc` gate is needed,
as the ticket anticipated.

Files changed:

- sandbox-mod-core (`C:\Users\evgeny\Repos\HoI4\sandbox-mod-core`):
  `tools/build_scenario_catalog.py` (+1/-0: `ROM -> romania` graph alias,
  added test-first with `test_romania_graph_alias`, +8/-0) and
  `localisation/english/99_sandbox_l_english.yml` (+76/-0: the 38 ROM
  lines for this ticket plus the 38 POL lines from ticket 02, which had
  only been placed in `_sandbox`; copied into the authoritative core
  file and synced into `_sandbox` and `_sandbox/core/` - see deviations).
  Core tools and localisation are synced byte-identical under
  `_sandbox/core/`.
- `_sandbox`:
  - new `docs/scenarios/ROM_balkan_dominance_scenario.toml` (50 lines):
    targets a = BUL/HUN and b = BUL/GRE/TUR (tag `ROM` throughout, never
    `ROU`), `suppress = ["ROM_preserve_greater_romania"]`, ladder 12/24
    with the crises/peak func pair, joiners n=2 with
    `require = ["same_continent"]`, no DLC gate.
  - new `events/99_sandbox_scenario_balkan_dominance.hsl` (184 lines;
    repo key naming convention): crisis .1 (rivalry follows the variant
    lead: BUL for A, GRE for B), ultimatums .2 BUL and .3 HUN (puppet
    submits, matching the vanilla `ROM_puppet_bulgaria` /
    `ROM_align_hungary` focus events), .6 GRE (concessions power price:
    `$sandbox_submit_concessions` + `$sandbox_submit_drop_guarantees`),
    .5 TUR (Istanbul state 797 transfer with concession-spirit fallback),
    every submit closing with `$sandbox_mutual_nap` +
    `$sandbox_submit_record` and every defy granting
    `$create_wargoal(PREV, topple_government)`; join offer .4.
    Bulgaria takes the same .2 note in both variants.
  - `common/scripted_effects/99_sandbox_scenarios.hsl` (+120/-1): Arc 9
    wired into set_targets, pick (pin/eligible/roll/pick_log), log
    variant, repick (eligible/roll/logs), seed, tick, new
    `sandbox_fire_balkan_dominance_crises/peak` (news .22/.23, joiner
    selection), s7 telemetry, appeasement resolution (news .24),
    success logs, ignite-by-war, civil-war derail, peak-timeout detail
    and the derail dispatcher.
  - `events/99_sandbox_scenario_news.hsl` (+57): diegetic crises .22,
    peak .23 and appeased .24 broadcasts with variant-conditional descs.
  - `common/game_rules/99_sandbox_scenario_rules.hsl` (+4) pin option and
    `common/scripted_triggers/99_sandbox_scenario_triggers.hsl` (+2) pin
    trigger; `localisation/english/99_sandbox_l_english.yml` (+38, BOM
    preserved) for all new strings.
  - generated: `99_sandbox_scenarios_gen.hsl` (+170, ROM functions
    only), `docs/gdd/Scenarios Catalog.md` (+31, Romania section),
    `common/national_focus/romania.include` (+27: 2 plain trunk boosts,
    1 variant-a gated, 2 variant-b gated, 1 suppress on
    `ROM_preserve_greater_romania`, 5 sc_focus logs), and
    `99_sandbox_scenario_restraint_gen.hsl` (+72: new restraint
    blocks for BUL/GRE/HUN/TUR).

Paths follow the established per-variant shape: each variant repeats the
shared trunk (`ROM_balkans_dominance`, `ROM_puppet_bulgaria`) and adds its
tail, so the peak gate waits for `ROM_align_hungary` (A) or
`ROM_secure_the_bosporus` (B). Every listed focus was verified against
`docs/gdd/National Focuses/romania.md`, vanilla `romania.txt` and the mod
`romania.include` anchors; prerequisites form clean chains with no extra
closure focuses.

Acceptance criteria:

- `python core/tools/build_scenario_catalog.py . --check` prints
  `9 spec(s), artifacts in sync`, exit 0.
- HSL compilation exits 0: `Recursive compilation completed! Total files
  processed: 8, up to date (skipped): 340`.
- Every key and suppressed focus exists in the romania focus graph
  (validator-checked and spot-verified in vanilla and the include).
- Tag `ROM` used throughout (checked: no `ROU` in the new files).
- Extra verification: core unit tests 65/65 passed; static guards
  `check_pick_gate.py`, `check_repick_gate.py`, `check_derail_arms.py`,
  `check_peak_coverage.py` and `check_focus_splices.py` all report 0
  problems/offenders; no "scenario", "arc" or "variant" wording in the
  new localisation (checked programmatically).

Deviations and why:

- Localisation carry-over: ticket 02's POL strings sat only in the
  `_sandbox` copy of a core-owned file, leaving core drift. They were
  copied into the authoritative core file (half of the +76 core loc
  diff) and synced into `_sandbox`; `sync_core.py --check` now reports
  `_sandbox: drifted=0`. `_sandbox-r56` still drifts by that one file
  (it lacks the POL/ROM strings); it was left untouched for the
  coordinator, as Rt56 remains deferred.
- The stale-graph check compares every aggressor graph against the
  newest spec mtime, so adding the ROM spec staled all graphs. A full
  swimlane re-export was compared first: all nine aggressor graphs are
  content-identical to the committed files, so only mtimes were
  refreshed (byte-identical rewrites, git-clean).
- The Windows builder rewrote the restraint gen HSL with CRLF endings;
  its LF form was restored (the +72 content diff is the legitimate new
  restraint blocks).
- Updating `docs/gdd/Scenarios.md` for the new arc remains ticket 07's
  scope (it will also record `has_dlc` / `has_dlc_any` from tickets
  01-02). Nothing else is undone; no commits were made in either repo
  (core changes await the coordinator's core-first commit and pin
  update, then the `_sandbox` commit).

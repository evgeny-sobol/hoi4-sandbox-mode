Status: resolved
Type: task
Blocked by: 01

# 06 - Add Arc 12: USA Communist Anti-Imperialism

## Goal

Implement Arc 12 (`USA_communist_america_scenario`) for the United States in
`_sandbox` (vanilla), leaving the parked Fascist USA draft
(`USA_fascist_america_scenario.toml`) untouched.

## Reference pattern

Mirror `docs/scenarios/GER_nazi_germany_scenario.toml` (two-variant arc) and
`[gate]` `hold_*` usage in `docs/gdd/Scenarios.md`.

## Spec details

- `id = "communist_america_scenario"`, `number = 12`, `status = "ready"`,
  `aggressor = "USA"`, `key = "communist_america"`
- `has_dlc = ["Man the Guns"]` (verify exact DLC string in vanilla
  `common/national_focus/usa.txt`)
- `targets = { a = ["ENG", "FRA"], b = ["JAP", "GER"] }`
- `suppress = ["USA_reestablish_the_gold_standard"]` (forces New Deal trunk)
- `gate`: check whether `USA_end_monarchism` / `USA_shatter_the_empires`
  require `communism > 0.3` without needing a full government flip; if a flip
  is needed, configure `hold_ideology = "communism"`, `hold_max_months = 30`,
  `hold_reason = "no_regime_change"`.
- `paths` (verify all IDs against `docs/gdd/National Focuses/usa.md`):
  - Shared: `USA_continue_the_new_deal`, `USA_wpa`,
    `USA_agricultural_adjustment_act`, `USA_suspend_the_presecution`,
    `USA_reach_out_to_the_ware_group`, `USA_end_monarchism`,
    `USA_shatter_the_empires`
- `ladder`: `crises_at_month = 16`, `peak_at_month = 32`
- `joiners`: `select = "top_n_by_scorer"`, `n = 2`,
  `require = ["same_ideology"]`

## Instructions

1. Create `docs/scenarios/USA_communist_america_scenario.toml`.
2. Add crisis, peak ultimatum (power-price concessions for major targets via
   `$sandbox_submit_concessions` + `$sandbox_mutual_nap` +
   `$sandbox_submit_record`), and join-offer events.
3. Add diegetic `crises`, `peak`, and `appeased` world news events to
   `events/99_sandbox_scenario_news.hsl` and English localisation.
4. Wire Arc 12 into all mod dispatchers and add the game-rule pin option.
5. Do NOT modify or delete `docs/scenarios/USA_fascist_america_scenario.toml`.
6. Run `python core/tools/build_scenario_catalog.py`, verify `--check`, and
   compile HSL.

## Acceptance criteria

- `python core/tools/build_scenario_catalog.py --check` passes.
- HSL compilation succeeds with zero errors.
- Every key focus and suppressed focus exists in
  `docs/gdd/National Focuses/usa.md`.

## Answer

Implemented Arc 12 (`USA_communist_america_scenario`, number 12) for the
United States in `_sandbox`, leaving the parked Fascist USA draft spec
untouched (git-clean), mirroring the GER pattern and the `[gate]`
hold discussion in `docs/gdd/Scenarios.md`.

Gate verification (the ticket's open question): no hold gate is needed.
In vanilla `common/national_focus/usa.txt`, `USA_end_monarchism` is
available at `communism > 0.3` (popularity share, no government
condition), `USA_shatter_the_empires` asks only that some empire exist,
not at war and not in faction with the USA, and the trunk focuses run
under a democratic government (`USA_reach_out_to_the_ware_group` accepts
democratic or communism). A `hold_ideology = "communism"` gate would
freeze the clock waiting for a ruling flip the path never performs, so
the spec declares no `[gate]` table and says why in its notes. The
tree's DLC string is confirmed as `has_dlc = "Man the Guns"`, declared
as `has_dlc = ["Man the Guns"]` (generated eligible and the hand repick
mirror both chain it).

Files changed:

- sandbox-mod-core (`C:\Users\evgeny\Repos\HoI4\sandbox-mod-core`):
  `localisation/english/99_sandbox_l_english.yml` (+38/-0, edited here
  first and synced byte-identical into `_sandbox` and `_sandbox/core/`).
  No builder change (USA alias already existed), so the core suite is
  unchanged at 66/66.
- `_sandbox`:
  - new `docs/scenarios/USA_communist_america_scenario.toml` (49 lines):
    targets a = ENG/FRA, b = JAP/GER, `suppress =
    ["USA_reestablish_the_gold_standard"]` (mutually exclusive with
    `USA_continue_the_new_deal`, forcing the New Deal trunk), ladder
    16/32 with the crises/peak func pair, joiners n=2 with
    `require = ["same_ideology"]`, no gate table.
  - new `events/99_sandbox_scenario_communist_america.hsl` (178 lines;
    repo key naming convention): crisis .1 (rivalry follows the variant
    lead: ENG for A, JAP for B), ultimatums .2 ENG / .3 FRA / .6 JAP /
    .7 GER, all on the power-price arm
    (`$sandbox_submit_concessions` + `$sandbox_submit_drop_guarantees` +
    `$sandbox_mutual_nap` + `$sandbox_submit_record`), every defy
    granting `$create_wargoal(PREV, topple_government)`; join offer .4.
  - `common/scripted_effects/99_sandbox_scenarios.hsl` (+110/-1): Arc 12
    wired into set_targets, pick (pin/eligible/roll/pick_log), log
    variant, repick (eligible incl. the DLC test, roll, logs), seed,
    tick, new `sandbox_fire_communist_america_crises/peak` (news
    .31/.32, joiner selection), s7 telemetry, appeasement resolution
    (news .33), success logs, ignite-by-war, civil-war derail,
    peak-timeout detail and the derail dispatcher.
  - `events/99_sandbox_scenario_news.hsl` (+57): diegetic crises .31,
    peak .32 and appeased .33 broadcasts with variant-conditional descs.
  - `common/game_rules/99_sandbox_scenario_rules.hsl` (+4) pin option
    and `common/scripted_triggers/99_sandbox_scenario_triggers.hsl`
    (+2) pin trigger; `localisation/english/99_sandbox_l_english.yml`
    (+38, BOM preserved) for all new strings.
  - generated: `99_sandbox_scenarios_gen.hsl` (+158, USA communist
    functions only), `docs/gdd/Scenarios Catalog.md` (+37/-3, USA now
    shows both arcs), `common/national_focus/usa.include` (+37: 7 plain
    path boosts, 1 suppress on the gold-standard root, 7 sc_focus
    logs), and `99_sandbox_scenario_restraint_gen.hsl` (+18: new GER
    restraint block - GER was never a target before; ENG/FRA/JAP were
    already covered).

The path is a single shared entry (GER shape) since both variants share
the trunk; the peak gate waits for `USA_shatter_the_empires` in both
variants. Every listed focus was verified against
`docs/gdd/National Focuses/usa.md` (clean chain, no extra closure
focuses), vanilla `usa.txt` availability blocks and the mod
`usa.include` anchors.

Acceptance criteria:

- `python core/tools/build_scenario_catalog.py . --check` prints
  `12 spec(s), artifacts in sync`, exit 0 (12 specs = 11 wired arcs
  plus the untouched parked Fascist USA draft).
- HSL compilation exits 0: `Recursive compilation completed! Total files
  processed: 8, up to date (skipped): 343`.
- Every key and suppressed focus exists in the usa focus graph
  (validator-checked and spot-verified in vanilla and the include).
- `USA_fascist_america_scenario.toml` is untouched (git-clean) and
  `AGENTS.md` was not modified.
- Extra verification: core unit tests 66/66 passed (unchanged suite);
  static guards `check_pick_gate.py`, `check_repick_gate.py`,
  `check_derail_arms.py`, `check_peak_coverage.py` and
  `check_focus_splices.py` all report 0 problems/offenders; no
  "scenario", "arc" or "variant" wording in the new localisation
  (checked programmatically); sync check reports `_sandbox: drifted=0`.

Deviations and why:

- No `[gate]` hold table, against the ticket's conditional alternative:
  verification showed the path needs communist popularity above 0.3,
  not a communist government, so a hold gate would break the arc's
  normal running (see above).
- The stale-graph check compares every aggressor graph against the
  newest spec mtime, so adding the USA spec staled all graphs. A full
  swimlane re-export was compared first: all eleven wired-aggressor
  graphs are content-identical to the committed files, so only mtimes
  were refreshed (byte-identical rewrites, git-clean).
- The Windows builder rewrote the restraint gen HSL with CRLF endings;
  its LF form was restored (the +18 content diff is the legitimate new
  GER restraint block).
- `_sandbox-r56` localisation still drifts by the one shared file (it
  lacks the POL/ROM/HUN/PER/USA strings); left untouched for the
  coordinator, as Rt56 remains deferred.
- Updating `docs/gdd/Scenarios.md` remains ticket 07's scope. Nothing
  else is undone; no commits were made in either repo (core
  localisation awaits the coordinator's core-first commit and pin
  update, then the `_sandbox` commit).

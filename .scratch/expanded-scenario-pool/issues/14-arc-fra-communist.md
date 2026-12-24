Status: resolved
Type: task
Blocked by: 08

# 14 - Add Arc 18: FRA Communist World Revolution

## Goal

Implement Arc 18 (`FRA_communist_france_scenario`) as a second arc for France
in `_sandbox` (vanilla).

## Reference pattern

Mirror `docs/scenarios/FRA_napoleonic_france_scenario.toml` and verify that
Arc 5 (`FRA` Napoleonic) and Arc 18 (`FRA` Communist) boosts/suppresses are
scoped per arc id without collision.

## Spec details

- `id = "communist_france_scenario"`, `number = 18`, `status = "ready"`,
  `aggressor = "FRA"`, `key = "communist_france"`
- `has_dlc = ["La Resistance"]` (verify exact DLC string in vanilla
  `common/national_focus/france.txt`)
- `targets = { a = ["ENG", "GER"], b = ["ITA", "SPR"] }`
- `suppress = ["FRA_revive_the_national_bloc"]` (forces Popular Front trunk)
- `gate`: `hold_ideology = "communism"`, `hold_max_months = 30`,
  `hold_reason = "no_regime_change"`, `civil_war_max_months = 18`
- `paths` (verify all IDs against `docs/gdd/National Focuses/france.md`):
  - Shared: `FRA_form_the_popular_front`, `FRA_invite_communist_ministers`,
    `FRA_strengthen_the_unions`, `FRA_celebrate_the_commune`,
    `FRA_force_the_issue`, `FRA_revolution_to_the_utmost`,
    `FRA_destroy_the_counter_revolution`, `FRA_loyalty_to_the_cause`
  - Variant A tail: `FRA_carry_the_revolution_north`,
    `FRA_carry_the_revolution_east`
  - Variant B tail: `FRA_carry_the_revolution_south`,
    `FRA_carry_the_revolution_west`
- `ladder`: `crises_at_month = 14`, `peak_at_month = 28`
- `joiners`: `select = "top_n_by_scorer"`, `n = 2`,
  `require = ["same_ideology"]`

## Instructions

1. Create `docs/scenarios/FRA_communist_france_scenario.toml`.
2. Add crisis, peak ultimatum, and join-offer events.
3. Add diegetic `crises`, `peak`, and `appeased` world news events to
   `events/99_sandbox_scenario_news.hsl` and English localisation.
4. Wire Arc 18 into all mod dispatchers and add the game-rule pin option.
5. Run `python core/tools/build_scenario_catalog.py`, verify `--check`, and
   compile HSL.

## Acceptance criteria

- `python core/tools/build_scenario_catalog.py --check` passes.
- HSL compilation succeeds with zero errors.
- Arc 5 (`FRA` Napoleonic) and Arc 18 (`FRA` Communist) boosts/suppresses do
  not interfere with each other.

## Answer

Implemented Arc 18 (`FRA_communist_france_scenario`, number 18) as the
second FRA arc in `_sandbox`, reusing the ticket-12 arc-scoped splice
machinery (no core code change needed beyond localisation - the FRA
alias and scoped macros already exist). Arc 5/Arc 18 non-interference
was verified in the spliced include, in both directions (below).

Verification highlights:

- DLC: vanilla `france.txt` gates the Popular Front branch on the exact
  string `has_dlc = "La Resistance"` (branch trigger on
  `FRA_form_the_popular_front` and the tree DLC lines); declared and
  chained in both eligible paths.
- Gate: `FRA_force_the_issue` requires communism popularity above 0.45
  and its reward flips the ruling party to communism
  (`set_politics ruling_party = communism`), while the carry focuses
  demand the communist government downstream - so the ticketed hold
  (communism, 30 months, `no_regime_change`) plus
  `civil_war_max_months = 18` are declared; generated derail hold block
  and the seed stamp of 18 were spot-checked. Arc 5's seed still stamps
  12.
- Suppress: `FRA_revive_the_national_bloc` is mutually exclusive with
  `FRA_form_the_popular_front` in vanilla, forcing the Popular Front
  trunk as ticketed. The mirror image also holds and proves scoping:
  Arc 5 suppresses `FRA_form_the_popular_front` today, and in the
  rebuilt include that focus now carries `boost_arc(18)` beside
  `suppress_arc(5)`, while `FRA_revive_the_national_bloc` carries
  `boost_arc(5)` (Arc 5 closure ancestor) beside `suppress_arc(18)`.
- Targets match the vanilla carry focuses exactly: north ENG, east GER,
  south ITA, west SPR (each a topple-government wargoal in its reward).

Files changed:

- sandbox-mod-core (`C:\Users\evgeny\Repos\HoI4\sandbox-mod-core`):
  `localisation/english/99_sandbox_l_english.yml` (+38/-0, edited here
  first and synced byte-identical into `_sandbox` and `_sandbox/core/`).
  No builder or macro change, so the core suite is unchanged at 75/75.
- `_sandbox`:
  - new `docs/scenarios/FRA_communist_france_scenario.toml` (75 lines):
    targets a = ENG/GER, b = ITA/SPR; suppress revive-the-national-bloc;
    gate hold trio + `civil_war_max_months = 18`; ladder 14/28; joiners
    n=2 with `require = ["same_ideology"]`.
  - new `events/99_sandbox_scenario_communist_france.hsl` (178 lines;
    repo key naming convention): crisis .1 (rivalry follows the variant
    lead: ENG for A, ITA for B), ultimatums .2 ENG / .3 GER / .6 ITA
    (concessions power price), .7 SPR (puppet submit), every defy
    granting `$create_wargoal(PREV, topple_government)`, every submit
    closing with `$sandbox_mutual_nap` + `$sandbox_submit_record`;
    join .4.
  - `common/scripted_effects/99_sandbox_scenarios.hsl` (+110/-1): Arc 18
    wired into set_targets, pick (pin/eligible/roll/pick_log), log
    variant, repick (eligible incl. DLC test, roll, logs), seed (stamps
    the 18 civil-war cap), tick, new
    `sandbox_fire_communist_france_crises/peak` (news .49/.50, joiner
    selection), s7 telemetry, appeasement resolution (news .51),
    success logs, ignite-by-war, civil-war derail, peak-timeout detail
    and the derail dispatcher. Arc 5 branches are untouched; FRA now
    dispatches on scenario id at every site.
  - `events/99_sandbox_scenario_news.hsl` (+57): diegetic crises .49,
    peak .50 and appeased .51 broadcasts with variant-conditional descs.
  - `common/game_rules/99_sandbox_scenario_rules.hsl` (+4) pin option
    and `common/scripted_triggers/99_sandbox_scenario_triggers.hsl`
    (+2) pin trigger; `localisation/english/99_sandbox_l_english.yml`
    (+38, BOM preserved) for all new strings.
  - generated: `99_sandbox_scenarios_gen.hsl` (+169, communist-France
    functions only), `docs/gdd/Scenarios Catalog.md` (+52/-3, FRA now
    shows both arcs), `common/national_focus/france.include`
    (+103/-31: every FRA splice converted to arc-scoped forms -
    25 `boost_arc(5)`, 12 `boost_arc(18)`, 2 variant-arc inserts,
    6 `suppress_arc(5)`, 1 `suppress_arc(18)`, zero legacy unscoped
    forms; the 31 deletions are the legacy Arc 5 forms replaced),
    and `99_sandbox_scenario_restraint_gen.hsl` (+18: new SPR restraint
    block; ENG/GER/ITA were already covered).

Paths repeat the trunk per variant in prerequisite order, so the peak
gate waits for `FRA_carry_the_revolution_east` (A) or
`FRA_carry_the_revolution_west` (B) - note the graph chains
west -> south, so B's closure also boosts north/east as variant-gated
ancestors. Every listed focus was verified against
`docs/gdd/National Focuses/france.md`, vanilla `france.txt`
(availability and reward blocks) and the mod `france.include` anchors.

Acceptance criteria:

- `python core/tools/build_scenario_catalog.py . --check` prints
  `18 spec(s), artifacts in sync`, exit 0.
- HSL compilation exits 0: `Recursive compilation completed! Total files
  processed: 8, up to date (skipped): 349`.
- Arc 5/Arc 18 non-interference: verified in the spliced include
  (form_the_popular_front carries `boost_arc(18)` + `suppress_arc(5)`;
  revive_the_national_bloc carries `boost_arc(5)` +
  `suppress_arc(18)`; zero unscoped forms remain), covered generically
  by the ticket-12 core unit test.
- Extra verification: core unit tests 75/75 passed (unchanged suite);
  static guards `check_pick_gate.py`, `check_repick_gate.py`,
  `check_derail_arms.py`, `check_peak_coverage.py`,
  `check_focus_splices.py`, `check_join_lever.py` and
  `check_peak_timeout_detail.py` all report 0 problems/offenders; no
  "scenario", "arc" or "variant" wording in the new localisation
  (checked programmatically); `_sandbox` sync drift is 0.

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
  newest spec mtime, so adding the communist-France spec staled all
  graphs. A full swimlane re-export was compared first: all fourteen
  wired-aggressor graphs are content-identical to the committed files,
  so only mtimes were refreshed (byte-identical rewrites, git-clean).
- Updating `docs/gdd/Scenarios.md` for Wave 2 remains ticket 16's
  scope. Nothing else is undone; no commits were made in either repo
  (core localisation awaits the coordinator's core-first commit and
  pin update, then the `_sandbox` commit).

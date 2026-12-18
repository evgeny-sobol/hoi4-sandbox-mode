Status: resolved
Type: task
Blocked by: 08

# 15 - Add Arc 19: ENG Communist Britain

## Goal

Implement Arc 19 (`ENG_communist_britain_scenario`) as a second arc for the
United Kingdom in `_sandbox` (vanilla).

## Reference pattern

Mirror `docs/scenarios/ENG_monarchical_great_britain_scenario.toml` and verify
that Arc 6 (`ENG` Monarchical) and Arc 19 (`ENG` Communist) boosts/suppresses
are scoped per arc id without collision.

## Spec details

- `id = "communist_britain_scenario"`, `number = 19`, `status = "ready"`,
  `aggressor = "ENG"`, `key = "communist_britain"`
- `has_dlc = ["Man the Guns"]` (verify exact DLC string in vanilla
  `common/national_focus/uk.txt`)
- `targets = { a = ["GER"], b = ["USA"] }`
- `suppress = ["ENG_the_kings_party", "ENG_organize_the_blackshirts", "ENG_steady_as_she_goes"]`
  (verify exact IDs in `docs/gdd/National Focuses/uk.md`)
- `gate`: `hold_ideology = "communism"`, `hold_max_months = 30`,
  `hold_reason = "no_regime_change"`
- `paths` (verify all IDs against `docs/gdd/National Focuses/uk.md`):
  - Shared: `ENG_a_change_in_course`, `ENG_concessions_to_the_trade_unions`,
    `ENG_the_fate_of_the_royal_family`, `ENG_eliminate_the_upper_class`,
    `ENG_for_the_good_of_the_revolution`, `ENG_follow_moscow` (or
    `ENG_the_british_communist_alternative`)
  - Variant A tail: `ENG_liberate_the_home_of_marx`
  - Variant B tail: `ENG_crush_the_dream`
- `ladder`: `crises_at_month = 14`, `peak_at_month = 28`
- `joiners`: `select = "top_n_by_scorer"`, `n = 2`,
  `require = ["same_ideology"]`

## Instructions

1. Create `docs/scenarios/ENG_communist_britain_scenario.toml`.
2. Add crisis, peak ultimatum, and join-offer events.
3. Add diegetic `crises`, `peak`, and `appeased` world news events to
   `events/99_sandbox_scenario_news.hsl` and English localisation.
4. Wire Arc 19 into all mod dispatchers and add the game-rule pin option.
5. Run `python core/tools/build_scenario_catalog.py`, verify `--check`, and
   compile HSL.

## Acceptance criteria

- `python core/tools/build_scenario_catalog.py --check` passes.
- HSL compilation succeeds with zero errors.
- Arc 6 (`ENG` Monarchical) and Arc 19 (`ENG` Communist) boosts/suppresses do
  not interfere with each other.

## Answer

Implemented Arc 19 (`ENG_communist_britain_scenario`, number 19) as the
second ENG arc in `_sandbox`, reusing the ticket-12 arc-scoped splice
machinery (no core code change needed beyond localisation - the ENG
alias and scoped macros already exist). Arc 6/Arc 19 non-interference
was verified in the spliced include (below).

Verification highlights:

- DLC: vanilla `uk.txt` gates the Man the Guns branch on the exact
  string `has_dlc = "Man the Guns"`; declared and chained in both
  eligible paths.
- Gate: `ENG_the_fate_of_the_royal_family` and
  `ENG_eliminate_the_upper_class` require `has_government = communism`,
  so the ticketed hold (communism, 30 months, `no_regime_change`) is
  required and declared; no `civil_war_max_months` override (ticket
  declares none, default 12 stamped at seed - spot-checked). The hold
  derail block was generated and inspected.
- Trunk fork choice: the ticket lists `ENG_follow_moscow` (or
  `ENG_the_british_communist_alternative`); the spec uses the
  alternative. Vanilla evidence: follow_moscow is available only when
  a communist SOU faction leader exists at peace with ENG, a condition
  a sandbox session will normally never meet, while the alternative
  (available unless in faction with SOU) is the branch whose children
  lead to both tails' prerequisite chains. Both closures were computed
  and are otherwise identical.
- Suppress: the ticket's three roots verified in graph and include:
  `ENG_the_kings_party` and `ENG_organize_the_blackshirts` (mutex rivals
  of the concessions trunk focus) and `ENG_steady_as_she_goes` (mutex
  rival of the change-in-course root). None is a path ancestor.
- Targets match the vanilla leaves exactly: `ENG_liberate_the_home_of_marx`
  creates a puppet wargoal on GER (variant A), `ENG_crush_the_dream`
  creates a puppet wargoal on USA (variant B) - both submits therefore
  take the puppet price the focuses themselves offer.

Files changed:

- sandbox-mod-core (`C:\Users\evgeny\Repos\HoI4\sandbox-mod-core`):
  `localisation/english/99_sandbox_l_english.yml` (+30/-0, edited here
  first and synced byte-identical into `_sandbox` and `_sandbox/core/`).
  No builder or macro change, so the core suite is unchanged at 75/75.
- `_sandbox`:
  - new `docs/scenarios/ENG_communist_britain_scenario.toml` (71 lines):
    targets a = GER, b = USA; the three ticketed suppress roots; gate
    hold trio (no civil-war override); ladder 14/28; joiners n=2 with
    `require = ["same_ideology"]`.
  - new `events/99_sandbox_scenario_communist_britain.hsl` (117 lines;
    repo key naming convention): crisis .1 (rivalry follows the variant
    lead: GER for A, USA for B), ultimatums .2 GER and .6 USA (puppet
    submits), every defy granting
    `$create_wargoal(PREV, topple_government)`, every submit closing
    with `$sandbox_mutual_nap` + `$sandbox_submit_record`; join .4.
  - `common/scripted_effects/99_sandbox_scenarios.hsl` (+90/-1): Arc 19
    wired into set_targets, pick (pin/eligible/roll/pick_log), log
    variant, repick (eligible incl. DLC test, roll, logs), seed (stamps
    the default 12 civil-war cap), tick, new
    `sandbox_fire_communist_britain_crises/peak` (news .52/.53, joiner
    selection), s7 telemetry, appeasement resolution (news .54),
    success logs, ignite-by-war, civil-war derail, peak-timeout detail
    and the derail dispatcher. Arc 6 branches are untouched; ENG now
    dispatches on scenario id at every site.
  - `events/99_sandbox_scenario_news.hsl` (+57): diegetic crises .52,
    peak .53 and appeased .54 broadcasts with variant-conditional descs.
  - `common/game_rules/99_sandbox_scenario_rules.hsl` (+4) pin option
    and `common/scripted_triggers/99_sandbox_scenario_triggers.hsl`
    (+2) pin trigger; `localisation/english/99_sandbox_l_english.yml`
    (+30, BOM preserved) for all new strings.
  - generated: `99_sandbox_scenarios_gen.hsl` (+145, communist-Britain
    functions only), `docs/gdd/Scenarios Catalog.md` (+51, ENG now
    shows both arcs), `common/national_focus/uk.include` (+106/-28:
    every ENG splice converted to arc-scoped forms - 4 `boost_arc(6)`,
    6 `boost_arc(19)`, 29 variant-arc inserts, 4 `suppress_arc(6)`,
    3 `suppress_arc(19)`, zero legacy unscoped forms; the 28 deletions
    are the legacy Arc 6 forms replaced), restraint gen HSL (content
    unchanged: GER/USA were already target tags; only the builder's
    CRLF rewrite was restored to LF).

Paths repeat the trunk per variant in prerequisite order, so the peak
gate waits for `ENG_liberate_the_home_of_marx` (A) or
`ENG_crush_the_dream` (B). Every listed focus was verified against
`docs/gdd/National Focuses/uk.md`, vanilla `uk.txt` (availability and
reward blocks) and the mod `uk.include` anchors.

Acceptance criteria:

- `python core/tools/build_scenario_catalog.py . --check` prints
  `19 spec(s), artifacts in sync`, exit 0.
- HSL compilation exits 0: `Recursive compilation completed! Total files
  processed: 8, up to date (skipped): 350`.
- Arc 6/Arc 19 non-interference: verified in the spliced include
  (`ENG_concessions_to_the_trade_unions` carries `boost_arc(19)` +
  `suppress_arc(6)`; `ENG_the_kings_party` carries `boost_arc(6)` +
  `suppress_arc(19)`; both opposition roots carry both suppress arcs;
  zero unscoped forms remain), covered generically by the ticket-12
  core unit test.
- Extra verification: core unit tests 75/75 passed (unchanged suite);
  static guards `check_pick_gate.py`, `check_repick_gate.py`,
  `check_derail_arms.py`, `check_peak_coverage.py`,
  `check_focus_splices.py`, `check_join_lever.py` and
  `check_peak_timeout_detail.py` all report 0 problems/offenders; no
  "scenario", "arc" or "variant" wording in the new localisation
  (checked programmatically); `_sandbox` sync drift is 0.

Deviations and why:

- Trunk fork: `ENG_the_british_communist_alternative` chosen over
  `ENG_follow_moscow` on vanilla availability evidence (above); the
  ticket lists either. Closures for both choices were computed and are
  otherwise identical.
- `check_acceptance_static.py` exits 1 on its sync sub-check only
  (problems: 4 = two sync labels and their file lines):
  `DIFF common/macros.hml` (ticket 08) and
  `DIFF localisation/english/99_sandbox_l_english.yml` (this ticket),
  both `_sandbox-r56`-side drift. The dispatch forbids touching
  `_sandbox-r56`, and `_sandbox` itself reports `drifted=0` against its
  core checkout, so this is the intentional Rt56 lag. All other
  acceptance sub-checks pass within the same run.
- The stale-graph check compares every aggressor graph against the
  newest spec mtime, so adding the communist-Britain spec staled all
  graphs. A full swimlane re-export was compared first: all fourteen
  wired-aggressor graphs are content-identical to the committed files,
  so only mtimes were refreshed (byte-identical rewrites, git-clean).
- Updating `docs/gdd/Scenarios.md` for Wave 2 remains ticket 16's
  scope. Nothing else is undone; no commits were made in either repo
  (core localisation awaits the coordinator's core-first commit and
  pin update, then the `_sandbox` commit).

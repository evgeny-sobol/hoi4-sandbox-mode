Status: resolved
Type: task
Blocked by: 08

# 13 - Add Arc 17: SOV Romanov Restoration (Tsar)

## Goal

Implement Arc 17 (`SOV_romanov_russia_scenario`) as a second arc for the Soviet
Union in `_sandbox` (vanilla), restoring the Romanov monarchy.

## Reference pattern

Mirror `docs/scenarios/SOV_soviet_west_scenario.toml` and verify that Arc 4
(`SOV` West) and Arc 17 (`SOV` Romanovs) boosts/suppresses are scoped per arc
id without collision.

## Spec details

- `id = "romanov_russia_scenario"`, `number = 17`, `status = "ready"`,
  `aggressor = "SOV"`, `key = "romanov_russia"`
- `has_dlc = ["No Step Back"]` (verify exact DLC string in vanilla
  `common/national_focus/soviet.txt`)
- `targets`: verify exact wargoal targets of
  `SOV_restore_the_old_eastern_empire` and `SOV_an_empire_in_the_pacific` in
  vanilla `soviet.txt` (e.g. `a = ["POL", "FIN"]`, `b = ["JAP", "MAN"]`)
- `suppress = ["SOV_the_path_of_marxism_leninism", "SOV_the_left_opposition", "SOV_the_right_opposition"]`
  (verify exact root IDs in `docs/gdd/National Focuses/soviet.md`)
- `gate`: `hold_ideology = "neutrality"`, `hold_max_months = 36`,
  `hold_reason = "no_regime_change"`, `civil_war_max_months = 24`
- `paths` (verify all IDs against `docs/gdd/National Focuses/soviet.md`):
  - Shared: `SOV_beaten_but_not_defeated`, `SOV_unification_of_the_exiles`,
    `SOV_the_true_tsars`, `SOV_embrace_the_black_hundreds`,
    `SOV_reconvene_the_zemsky_sobor`, `SOV_romanov_reconstruction`
  - Variant tails: `SOV_restore_the_old_eastern_empire`,
    `SOV_an_empire_in_the_pacific`
- `ladder`: `crises_at_month = 16`, `peak_at_month = 32`
- `joiners`: `select = "top_n_by_scorer"`, `n = 2`,
  `require = ["same_ideology"]`

## Instructions

1. Create `docs/scenarios/SOV_romanov_russia_scenario.toml`.
2. Add crisis, peak ultimatum, and join-offer events.
3. Add diegetic `crises`, `peak`, and `appeased` world news events to
   `events/99_sandbox_scenario_news.hsl` and English localisation.
4. Wire Arc 17 into all mod dispatchers and add the game-rule pin option.
5. Run `python core/tools/build_scenario_catalog.py`, verify `--check`, and
   compile HSL.

## Acceptance criteria

- `python core/tools/build_scenario_catalog.py --check` passes.
- HSL compilation succeeds with zero errors.
- Arc 4 (`SOV` West) and Arc 17 (`SOV` Romanovs) boosts/suppresses do not
  interfere with each other.

## Answer

Implemented Arc 17 (`SOV_romanov_russia_scenario`, number 17) as the
second SOV arc in `_sandbox`, reusing the ticket-12 arc-scoped splice
machinery (no core code change needed beyond localisation - the SOV
alias and scoped macros already exist). Arc 4 and Arc 17 interference
was verified in the spliced include (below).

Verification highlights:

- Targets corrected from the ticket's guesses to vanilla truth:
  `SOV_restore_the_old_eastern_empire` creates take-state wargoals on
  CAN (states 471/739/740/473/864) and USA (463/386/385), so variant A
  is `a = ["CAN", "USA"]` - not POL/FIN. `SOV_an_empire_in_the_pacific`
  claims every core state of SIK/XSM/SHX/PRC/CHI/YUN/GXC/MEN/MAN with no
  direct wargoal, so variant B keeps the ticket's example
  `b = ["MAN", "JAP"]` (MAN claim-listed; JAP the Pacific adversary).
- DLC: NSB strings confirmed in vanilla `soviet.txt`
  (`has_dlc = "No Step Back"` gates the branch content); declared and
  chained in both eligible paths.
- Gate: `SOV_beaten_but_not_defeated` opens the road (root mutex with
  `SOV_the_path_of_marxism_leninism`) and the crown focuses run to a
  neutrality government only after the civil-war flip, so the ticketed
  hold (neutrality, 36 months) plus `civil_war_max_months = 24` are
  declared; generated derail hold block and the seed stamp of 24 were
  spot-checked. Arc 4's seed still stamps 12.
- Suppress: the ticket's three roots verified in graph and include:
  `SOV_the_path_of_marxism_leninism` (mutex beaten root) and both
  oppositions (also Arc 4's suppress list). With scoping, the
  oppositions now carry both `suppress_arc(4)` and `suppress_arc(17)`;
  `SOV_the_path_of_marxism_leninism` carries `boost_arc(4)` (Arc 4
  ancestor via the centre) beside `suppress_arc(17)` - the exact
  coexistence the ticket-12 machinery was built for.
- One include defect found and fixed in passing:
  `SOV_the_hands_do` (an Arc 17 closure ancestor) had no
  `$ai_sandbox_modifier()` anchor in `soviet.include`, so the builder
  refused the splice. The anchor modifier was added as its first
  ai_will_do block, matching neighbouring focuses.

Files changed:

- sandbox-mod-core (`C:\Users\evgeny\Repos\HoI4\sandbox-mod-core`):
  `localisation/english/99_sandbox_l_english.yml` (+38/-0, edited here
  first and synced byte-identical into `_sandbox` and `_sandbox/core/`).
  No builder or macro change, so the core suite is unchanged at 75/75.
- `_sandbox`:
  - new `docs/scenarios/SOV_romanov_russia_scenario.toml` (72 lines):
    targets a = CAN/USA, b = MAN/JAP; the three suppress roots above;
    gate hold trio + `civil_war_max_months = 24`; ladder 16/32; joiners
    n=2 with `require = ["same_ideology"]`.
  - new `events/99_sandbox_scenario_romanov_russia.hsl` (188 lines;
    repo key naming convention): crisis .1 (rivalry follows the variant
    lead: CAN for A, MAN for B), ultimatums .2 CAN (the five claimed
    states, guarded, concession fallback), .3 USA / .7 JAP (concessions
    power price), .6 MAN (puppet submit), every defy granting
    `$create_wargoal(PREV, topple_government)`, every submit closing
    with `$sandbox_mutual_nap` + `$sandbox_submit_record`; join .4.
  - `common/scripted_effects/99_sandbox_scenarios.hsl` (+111/-1): Arc 17
    wired into set_targets, pick (pin/eligible/roll/pick_log), log
    variant, repick (eligible incl. DLC test, roll, logs), seed (stamps
    the 24 civil-war cap), tick, new
    `sandbox_fire_romanov_russia_crises/peak` (news .46/.47, joiner
    selection), s7 telemetry, appeasement resolution (news .48),
    success logs, ignite-by-war, civil-war derail, peak-timeout detail
    and the derail dispatcher.
  - `events/99_sandbox_scenario_news.hsl` (+57): diegetic crises .46,
    peak .47 and appeased .48 broadcasts with variant-conditional descs.
  - `common/game_rules/99_sandbox_scenario_rules.hsl` (+4) pin option
    and `common/scripted_triggers/99_sandbox_scenario_triggers.hsl`
    (+2) pin trigger; `localisation/english/99_sandbox_l_english.yml`
    (+38, BOM preserved) for all new strings.
  - generated: `99_sandbox_scenarios_gen.hsl` (+169, Romanov functions
    only), `docs/gdd/Scenarios Catalog.md` (+85, SOV now shows both
    arcs), `common/national_focus/soviet.include` (+180/-27: every SOV
    splice converted to arc-scoped forms - 19 `boost_arc(4)`, 22
    `boost_arc(17)`, 13 variant-arc inserts, 2 `suppress_arc(4)`,
    3 `suppress_arc(17)`, zero legacy unscoped forms; the 27 deletions
    are the legacy Arc 4 forms replaced, plus the anchor fix),
    restraint gen HSL (content unchanged: CAN/USA/MAN/JAP were already
    target tags; only the builder's CRLF rewrite was restored to LF).

Paths repeat the trunk per variant in prerequisite order, so the peak
gate waits for `SOV_restore_the_old_eastern_empire` (A) or
`SOV_an_empire_in_the_pacific` (B). Every listed focus was verified
against `docs/gdd/National Focuses/soviet.md`, vanilla `soviet.txt`
(availability and reward blocks) and the mod `soviet.include` anchors.

Acceptance criteria:

- `python core/tools/build_scenario_catalog.py . --check` prints
  `17 spec(s), artifacts in sync`, exit 0.
- HSL compilation exits 0: `Recursive compilation completed! Total files
  processed: 8, up to date (skipped): 348`.
- Arc 4/Arc 17 non-interference: verified in the spliced include
  (path_of_marxism_leninism carries `boost_arc(4)` +
  `suppress_arc(17)`; both oppositions carry both suppress arcs;
  the_centre carries only `boost_arc(4)`; zero unscoped forms remain),
  covered generically by the ticket-12 core unit test.
- Extra verification: core unit tests 75/75 passed (unchanged suite);
  static guards `check_pick_gate.py`, `check_repick_gate.py`,
  `check_derail_arms.py`, `check_peak_coverage.py`,
  `check_focus_splices.py`, `check_join_lever.py` and
  `check_peak_timeout_detail.py` all report 0 problems/offenders; no
  "scenario", "arc" or "variant" wording in the new localisation
  (checked programmatically); `_sandbox` sync drift is 0.

Deviations and why:

- Variant A targets corrected from the ticket's guessed POL/FIN to the
  vanilla wargoal targets CAN/USA (above); variant B keeps the ticket
  example MAN/JAP with MAN claim-listed in the focus reward and JAP as
  the Pacific adversary (no direct wargoal in that reward).
- `check_acceptance_static.py` exits 1 on its sync sub-check only
  (problems: 4 = two sync labels and their file lines):
  `DIFF common/macros.hml` (ticket 08) and
  `DIFF localisation/english/99_sandbox_l_english.yml` (this ticket),
  both `_sandbox-r56`-side drift. The dispatch forbids touching
  `_sandbox-r56`, and `_sandbox` itself reports `drifted=0` against its
  core checkout, so this is the intentional Rt56 lag. All other
  acceptance sub-checks pass within the same run.
- The stale-graph check compares every aggressor graph against the
  newest spec mtime, so adding the Romanov spec staled all graphs. A
  full swimlane re-export was compared first: all fourteen
  wired-aggressor graphs are content-identical to the committed files,
  so only mtimes were refreshed (byte-identical rewrites, git-clean).
- Updating `docs/gdd/Scenarios.md` for Wave 2 remains ticket 16's
  scope. Nothing else is undone; no commits were made in either repo
  (core localisation awaits the coordinator's core-first commit and
  pin update, then the `_sandbox` commit).

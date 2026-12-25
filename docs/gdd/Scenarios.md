# Scenarios

A sandbox-only director that gives every session a crisis to live through: at
startup it picks one **arc** (a plausible 1930s conflict), rolls its target
variant, seeds the aggressor against its targets, and runs a three-rung ladder
that pushes the AI toward war. The player either gets drawn in or watches the
world burn. The system is designed to reuse the other sandbox mechanics (Honor,
Tyranny, Rivals, Civil Wars, National Focuses) rather than add new ones.

This is the vanilla mod. The Rt56 overlay (`_sandbox-r56`) shares the engine
and most documentation; this file describes what is specific to vanilla.

## Design goals

1. Make sessions alarming: an arc must, on a random draw, drive a major war.
2. Leave the player free: the director pushes AI, not the human; the player can
   join, meddle, or sit it out.
3. No new PM-level systems: reuse existing modifiers and hooks.
4. Stay legible: every mechanism logs to `game.log` under `#sandbox` for
   observer sessions.

## Selection

One arc per session, chosen at startup: pinned by a game rule or rolled at
random over the arcs whose aggressor exists, **is run by the AI**, and whose
declared DLC requirements are met (ADR-0014). Arc ids are fixed: 1 GER,
2 ITA, 3 JAP, 4 SOV, 5 FRA, 6 ENG, 8 POL, 9 ROM, 10 HUN, 11 PER, 12 USA
(communist America), 13 TUR, 14 BRA, 15 CHI, 16 GER (Kaiser),
17 SOV (Romanov), 18 FRA (communist), 19 ENG (communist). Id 7 is unused:
the fascist-USA draft has no `number`, so the builder emits no code for
it and it cannot be picked. Regional aggressors (POL, ROM, HUN, PER, TUR,
BRA, CHI) share the single random pool with the majors, and GER, SOV, FRA
and ENG each carry a second arc (16, 17, 18, 19 besides 1, 4, 5, 6):
selection stays a uniform roll over eligible arcs, not a two-stage roll
by aggressor (ADR-0014), so a multi-arc major rolls twice as often as a
single-arc aggressor.
The pick rolls the target variant evenly (`targets` keys `a`, `b`, ...; a
single-variant arc uses `a`, and the index - not the letter - is what
`sandbox_target_variant` holds) and logs `sc_pick` plus `sc_variant`.

### Pool and selection

`sandbox_pick_scenario()` (HAI scope, `on_startup`) first calls the eighteen generated `gen_<arc>_scenario_pin()` functions
(one per wired arc, ids 1-6 and 8-19), each of which asks its own `sandbox_scenario_pin_is_<arc>()` trigger (a raw `has_game_rule: { rule = sandbox_scenario option = ... }`) and sets `global.sandbox_scenario_pin = 1` on a match. Game-rule option ids are not l10n keys and need no localisation entry; the `sandbox_nazi_germany` option id is the only one with a `sandbox_` prefix, the rest are bare arc keys.

- A human aggressor is never drawn (ADR-0009). The director's levers all act on AI countries, so an arc whose aggressor the player controls would be an arc nobody drives: the ladder would issue wargoals and wait for the player to press them. `on_startup` and `sandbox_scenario_maybe_repick()` therefore call the same generated `gen_<arc>_scenario_eligible()`, which carries `country_exists` **and** `is_ai(yes)`. It also
chains the arc's DLC gate (see the schema below), so a DLC-gated arc is
silently excluded when a required DLC is absent. A pinned session is
unaffected: the pin bypasses the pool entirely (and the DLC gate with it).
- If the pin is unset (`0`), the pick is a **uniform roll over eligible arcs**, not a scan in id order: each arc appends its id to `eligible[]` when it passes that predicate, then the size is copied into a plain temp variable (`eligible_last = eligible[].size()`, `eligible_last -= 1`) and `roll = randi(0, eligible_last)`. Do not inline the size into a math block: `{ value = eligible^num subtract = 1 }` fails to parse in the engine ("Errors occurred while reading math expression defaulting to 0") and the roll silently collapses to index 0. The repick uses the same form. An empty pool sets `sandbox_scenario = 0` (no arc).
- An arc already at war is kept out of the pool (issue 04). Strict: the aggressor must not be at war with **any** declared target of **any** variant, so a half-spent arc is skipped rather than handed a war the director did not ignite. The target variant is rolled after the arc is drawn, so this is the only form the filter can take; with it, every variant of a drawable arc is unpressed by construction and the variant roll needs no war test of its own. A skipped arc is not marked derailed, so it returns to the pool on a later repick.
- An arc with a closed path is kept out of the pool. A path is closed when at least one key focus can no longer be completed because of a focus the aggressor has already taken or is taking now: a mutually exclusive focus, on the key focus itself or higher up its prerequisite tree (every `prerequisite` block must stay satisfiable; one focus inside a block is enough), or a focus that the `available` block of an uncompleted focus rules out with `NOT = { has_completed_focus }`. Flags, government and conditional parts of `available` (under `OR` or `if`) are not part of the test. The builder derives it from the compiled focus tree into `sandbox_<arc>_path_closed()` (`common/scripted_triggers/99_sandbox_scenario_path_gen.hsl`); if the path of any target variant is closed, the whole arc is not eligible. The test runs at the startup pick and at every repick. A skip logs one `sc_skip <arc>` line and stores no state, so the arc is tested again next time. A pinned session is unaffected.
- A spec may name a hand-written scripted trigger in `skip_if` for a condition the focus tree cannot show: a counter, a war or an event outcome that shuts the path for good. While it holds, the arc is skipped and logged the same way. A condition that needs its own log line goes into the spec's `[skip_reasons]` table as `label = "trigger"`: it is logged as `sc_skip_<label> <arc>` and tested after the capitulation and before everything else. A pinned session ignores both. Arc 12 uses both ("Arc 12 communist line").
- An arc whose targets are already gone is kept out of the pool. A target is **dead** when it no longer exists, is a subject of the aggressor, or is in the aggressor's faction. The arc is skipped when every target of **any** variant is dead: the target derail of that variant would fire on the next tick and spend the arc for the session. Every variant is tested because the variant is rolled after the draw; one living target per variant is enough. The derail arms and the generated gate count with the same `sandbox_count_dead_target()` (core `common/macros.hml`). The test runs at the startup pick and at every repick. A skip logs one `sc_skip_targets <arc>` line, apart from the `sc_skip <arc>` of a closed path or `skip_if`, and stores no state, so the arc is tested again next time. An arc already out for another reason logs no such line. A pinned session is unaffected.
- An arc whose aggressor has capitulated is kept out of the pool (issue 52): the capitulated derail would fire on the next tick and spend the arc for the session. The builder writes the gate and the `<agg>_capitulated` derail arm from one test (`_capitulated()` in `core/tools/build_scenario_catalog.py`, `has_capitulated()`). The test runs at the startup pick and at every repick, before the closed-path and dead-target tests, so only this reason is logged: one `sc_skip_capitulated <arc>` line. It stores no state, so the arc is tested again next time. An arc already out because of its aggressor's existence, human control, a declared war or a missing DLC logs nothing. A pinned session is unaffected.
- The war tests are chained with `and` on the `if` line. HSL compiles a body-level bare condition - including a `NOT:` sub-block - outside the `limit` block, where it gates nothing; the checks only hold when they are part of the `if` expression itself.
- A derail repicks the same way over the never-derailed arcs (`sandbox_scenario_maybe_repick()`); a derailed arc never re-enters the pool in the same session.
- Target variants are rolled evenly at pick (`randi(0, key_count - 1)` in the generated `roll_variant`) and remain fixed for the session. Every arc's roll function runs, so a repick re-rolls the variant.
- After the roll the pick clears the four counters (`arc_months`, `peak_months`, `civil_war_months`, `hold_months`), drops the support-hold latch (`hold_passed`), sets the targets, seeds the actors, logs `sc_pick` and `sc_variant`, and logs `sc_phase smolder`.

### Excluded majors

- **USA fascist draft only**: the fascist-America arc is authored as a spec
  (`draft`, no `number`) and is parked. Removing it from the code (commit
  `3a48253`) deleted its events file, its pin game-rule option and its pin
  trigger, so arc id 7 is not dispatchable, and neither the pick nor the
  repick may offer it: an id with no targets, ladder or derail would hold the
  director in `smolder` for the rest of the session. The spec stays for when
  the regime-flip design is reworked. The shipped USA arc is Arc 12 (communist America),
  and HUN ships as Arc 10, so no aggressor is excluded from the pool any
  more; a country may carry more than one arc (ADR-0014).

### Arc 12 communist line

Arc 12 (`communist_america`) waits for communist support above 30% (the hold,
"Arc schema"), and its key focuses raise none. The source is the political
advisor Earl Browder (`communism_drift = 0.1`, about 3 points a month), so the
pick gives him.

**What the pick does** (`sandbox_communist_america_seed_line()` in core; the
first pick, a repick and a pin), for an AI USA only:

- Line. Of the four flags the game rolls at the start
  (`USA_AI_RANDOM_COMMUNIST`, `USA_AI_RANDOM_DEMOCRATIC_ALTERNATE`,
  `USA_AI_DEMOCRATIC_HISTORICAL`, `USA_AI_RANDOM_FASCIST`) only the communist
  one stays. The roll is another `on_startup` effect and its place before or
  after the pick is not established, so the arc's first monthly tick sets the
  line once more.
- In sandbox mode the line selects no AI strategy plan: the mod switches the USA
  plans off. It decides which focus rewards hand out a free advisor and weighs a
  few events.
- Browder. The reward of `USA_suspend_the_presecution` gives him to an AI with
  this flag. If that focus is already done and he is not in office, the pick
  adds him itself, only into a free political advisor slot.

**What keeps the arc out of the pool** (the startup pick and a repick, never a
pin):

| Condition                                                                                 | Log line                                  |
|-------------------------------------------------------------------------------------------|-------------------------------------------|
| The USA AI game rule is set to FASCIST, DEMOCRATIC_HISTORICAL or DEMOCRATIC_ALTERNATE     | `sc_skip_usa_rule communist_america`      |
| `USA_suspend_the_presecution` done, Browder not in office, no free political advisor slot | `sc_skip_advisor_slots communist_america` |
| `USA_suspend_the_presecution` done, Browder not in office, and the way to hire him closed | `sc_skip communist_america`               |

The way to hire him is closed when `USA_neutrality_act` or
`USA_limited_intervention` is completed or in progress. The last two rows do not
apply once communism is above 0.3 or `USA_end_monarchism` is completed.
`sc_skip` also stands for a closed path, as for any arc. The COMMUNIST, DEFAULT
and RANDOM rules do not keep the arc out.

Before `USA_suspend_the_presecution` is completed the two focuses close nothing,
because its reward gives Browder anyway. Once he is in office both are
unavailable (`NOT = { has_idea_with_trait = communist_revolutionary }`), so they
are not in `suppress`.

**Pinned arc.** The pin wins over the USA AI rule: the line and Browder are
given. With no free slot nobody is dismissed and only the line is given.

**Afterwards.** Nothing is taken back when the arc is parked, ends in war or is
appeased.

**Old save.** A save where arc 12 is already running gets nothing on load: no
line and no Browder.

**Log.** An AI USA gets one `sc_usa_line` line per pick of the arc:

- `browder_given` - the pick added him;
- `browder_with_focus` - `USA_suspend_the_presecution` is not done yet;
- `browder_in_office` - he is already there;
- `browder_no_slot` - line only, no free slot;
- `browder_not_added` - the pick tried to add him and the game did not.

A human USA gets nothing and writes no line.

## Arc schema

Each arc is described by one TOML **arc spec** in `docs/scenarios/<id>.toml` or
`docs/scenarios/<aggressor>_<id>.toml` (one per arc per mod). Shared tooling
(`core/tools/build_scenario_catalog.py`) reads the specs and derives the
catalog (`docs/gdd/Scenarios Catalog.md`), the per-arc Mermaid diagrams, the
focus-boost and suppress splices, the expected telemetry labels, and the
per-arc generated HSL mechanics (`common/scripted_effects/99_sandbox_scenarios_gen.hsl`:
target seeding, seed actors, variant roll, ladder tick, s7 telemetry, derail
arms, joiner selection, and pick/pin helpers; see ADR-0003 and ADR-0005).
Scripted events and `fire_*` effects stay hand-written in the HSL catalog.

Which functions the builder actually emits per arc is what a spec's fields
turn on: `set_targets`, `seed`, `roll_variant`, `log_variant`, `pick_log`,
`pin`, `eligible`, `telemetry` and `derail` always; `tick` only when the
`[ladder]` content pair is present (an arc without `crises_func` / `peak_func`
has no generated rung branch); `sandbox_select_<id>_joiners` only when a
`[joiners]` table exists. The dispatchers in the mod catalog
(`sandbox_set_targets`, `sandbox_seed_actors`, `sandbox_scenario_tick`,
`sandbox_scenario_maybe_repick`, `sandbox_log_scenario_success`,
`sandbox_scenario_check_*`) call the generated functions by number, so a
missing `number` removes the arc from the dispatcher as well.

The catalog regenerates together with the splices; `--check` compares the
committed catalog and the `.include` splices against the specs. It also
compares each spec's mtime against its aggressor's focus-graph snapshot
(`docs/gdd/National Focuses/<stem>.md`), so running it without first
re-exporting the graphs via `.scratch/scripts/export_focus_graphs.py` fails
with `stale focus graph` rather than reading a stale prerequisite map.
Both `build` and `--check` also fail when the hand catalog offers an id
(`eligible[].add(N)`) that no spec with a `number` declares.

```toml
id = "nazi_germany_scenario" # slug; identity (matches <id>.toml or <aggressor>_<id>.toml)
number = 1                   # the director's arc id; written when the arc has code
status = "ready"             # ready (in the shipped pool) | draft (authored, not selected)
aggressor = "GER"            # a single tag
key = "nazi_germany"         # short slug for the pin trigger and pick label; optional

targets = { a = ["CZE", "POL"], b = ["FRA", "ENG"] }  # target variants, rolled evenly
suppress = ["GER_austria_first"]  # optional: focus ids the AI must not pick while the arc is live
has_dlc = ["No Step Back"]  # optional: DLCs that must ALL be owned (ADR-0014)
has_dlc_any = ["Poland: United and Ready", "No Step Back"]  # optional: at least one must be owned

[ladder]                    # months from arc start
crises_at_month = 12
peak_at_month = 24
# Content rungs (optional pair): hand-written functions the tick calls.
# Both or neither; absent means the arc has no generated tick branch yet.
crises_func = "sandbox_fire_nazi_germany_crises"
peak_func = "sandbox_fire_nazi_germany_peak"

[joiners]                   # shared scorer + optional candidate-pool filters
select = "top_n_by_scorer"
n = 2
invite_event = "sandbox_nazi_germany.4"
require = ["same_ideology", "same_continent"]  # optional subset of {"same_ideology", "same_continent"}

[gate]                      # optional; absent means no gate
# Derail pair (optional): park the arc when the aggressor is off ideology.
ideology = "fascism"
at_phase = "crises"
# Hold set, ideology form (optional, all three together): freeze the arc clock
# while the aggressor is not yet on hold_ideology, then run the ladder; if it
# never changes, park the arc after hold_max_months months with hold_reason.
hold_ideology = "neutrality"
hold_max_months = 30
hold_reason = "no_regime_change"
# Support form of the hold (instead of hold_ideology, never both; all five
# together): the clock stands still until the aggressor's support for
# hold_support (democratic, communism, fascism or neutrality) is above
# hold_support_min (0 to 1) or hold_support_focus, the focus that asks for
# that support, is completed. Once passed, the hold does not come back.
# hold_support = "communism"
# hold_support_min = 0.3
# hold_support_focus = "USA_end_monarchism"
# hold_max_months = 30
# hold_reason = "no_communist_support"
civil_war_max_months = 18  # optional: civil-war derail cap (integer >= 12, default 12)

[skip_reasons]              # optional: skips that log their own sc_skip_<label>
usa_rule = "sandbox_usa_rule_against_communism"

[grant]                     # optional: story flags the pick gives the aggressor
flags = ["TUR_ottoman_officers_invited_back"]
keep_if_started = "TUR_pivot_to_the_past"  # a focus of the aggressor's tree

# Ordered focus paths: each table runs from a branch entry to the peak gate and
# declares the variants it serves (absent means shared across all variants).
[[paths]]
focuses = ["GER_remilitarize_the_rhineland", "GER_anschluss", "GER_demand_sudetenland"]

# Optional `after`: gate this path's boost on the listed focuses being done, so
# a later stage waits for an earlier path. Shared ancestors stay ungated.
[[paths]]
after = ["GER_anschluss"]
focuses = ["GER_austria_first"]

notes = """
Free rationale prose, printed into the catalog beside the arc.
"""
```

Top-level keys come before `[table]` headers: in TOML everything after a
header belongs to that table. `id` must match the file stem (`<id>` or
`<aggressor>_<id>`); `number` is unique and must match the code dispatcher; a
`ready` arc requires a `number` (a spec without a `number` is authoring-only:
it prints in the catalog, while boosts, suppress, labels and generated HSL are
skipped). Every key focus must exist in the aggressor's focus graph. The ladder
content functions come as an optional pair (`crises_func` + `peak_func` naming
the hand-written rung functions); absent means no generated tick branch. The
optional `key` names the pin trigger suffix and pick label; absent means no
generated pick data. `joiners` requires `select = "top_n_by_scorer"`, positive
integer `n`, and non-empty `invite_event`, plus optional `require` filters
(`"same_ideology"`, `"same_continent"`). The optional top-level `has_dlc`
list of non-empty strings declares paid DLCs the arc's content requires
(ADR-0014): each entry chains as `and has_dlc("<name>")` on the generated
eligible `if` line, and absence or an empty list means no gate. The
optional `has_dlc_any` list is the any-of counterpart for trees vanilla
unlocks under alternative DLCs: at least one listed DLC must be owned,
emitted as `(has_dlc("<a>") or has_dlc("<b>"))` on the same line (a single
entry needs no group). Poland is the shipped example: its tree opens under
Poland: United and Ready OR No Step Back, so Arc 8 declares `has_dlc_any`
with both names, while single-DLC trees (Graveyard of Empires for PER, Man
the Guns for USA) use plain `has_dlc`. Every variant holds 1-4 targets (the
derail arms cover that range). Every `targets` key is covered by at least one
path; every listed `variants` entry is a `targets` key. No variant's
path may be contradictory: some legal choice of focuses must hold every key
focus of the variant at once (prerequisite blocks are all required, one focus
inside a block is enough, mutually exclusive focuses never combine), and
`--check` rejects a spec that has none. Boosts follow the live
variant: shared focuses stay boosted whenever the aggressor is live,
path-specific focuses only while their variant runs, and an entry's optional
`after` holds its boost back until every listed focus is completed (shared
ancestors of a gated path stay ungated). The peak rung waits for the AI to
complete the last focus of the live path, with a
fallback twelve months past the peak month; put rarely-bypassed focuses last,
since a bypassed tail stalls to the fallback. The optional `suppress` list
closes focuses for the AI while the aggressor is live
(`$ai_scenario_focus_suppress()`, factor 0); a suppressed id must exist in the
graph and must not be a key focus, so suppressing a fork forces the AI onto a
sibling (issue 33: the SOV purge-opposition forks, leaving `the_centre`).
When one aggressor carries more than one wired arc (GER, SOV, FRA and ENG
each carry two), the builder instead emits arc-scoped forms
(`$ai_scenario_focus_boost_arc(N)`, `$ai_scenario_focus_boost_variant_arc(N, variant)`,
a `global.sandbox_scenario == N` line on completion-gated boost blocks,
and `$ai_scenario_focus_suppress_arc(N)`) so every boost and suppress
holds only under its own arc: a focus may be boosted by one arc and
suppressed by another without either leaking across. There
is no `type`, `block` or `content_refs` field. The optional `gate` table either
holds the arc (the hold set, in one of two forms) or carries the derail pair
(`ideology`/`at_phase`). The ideology form (`hold_ideology`, `hold_max_months`,
`hold_reason`) freezes `arc_months` at zero while the aggressor is off
`hold_ideology` and parks the arc with `hold_reason` once `hold_max_months`
held months pass, so a ladder whose premise is a regime change never fires into
the old regime. The support form (`hold_support`, `hold_support_min`,
`hold_support_focus`, `hold_max_months`, `hold_reason`) is for a premise that
is popular support, not a government. It stops the arc clock while the arc is
in `smolder`, the aggressor's support is not above `hold_support_min` (the
strict comparison a focus `available` uses) and `hold_support_focus` is not
completed. The first month either condition gives way sets
`global.sandbox_scenario_hold_passed`, and the hold is over for that arc: a
later drop neither stops nor resets the clock nor parks it. `hold_max_months`
held months park the arc with `hold_reason`. An arc already past `smolder` is
never held. Support is read once a month, at the arc tick. A pinned session
goes through the same hold and, once parked, stays parked with no repick, as
under the ideology form. The builder writes the condition as the scripted
trigger `sandbox_<key>_hold_passed`, so this form needs `key`; it rejects a mix
of the two forms, an incomplete set, an unknown ideology name, a threshold
outside 0 to 1 and a focus that is not in the aggressor's graph. Either form of
the hold needs the ladder content pair (its tick is where the rungs live). The
builder validates `gate.at_phase` as a
string but does not consume it: the generated derail arm only uses the `hold_*`
keys, and the `ideology`/`at_phase` pair is implemented by the generic
`$sandbox_check_flip_gate1/2` / `$sandbox_check_flip_gate_inv` macros in
`common/macros.hml`, which no shipped arc calls. A spec that relies on the pair
is authoring-only until a mod's catalog adds that call. The optional
`gate.civil_war_max_months` (integer >= 12, default 12) raises the
civil-war derail cap for arcs whose premise includes a protracted
scripted civil war: the generated seed stamps it into
`global.sandbox_scenario_civil_war_max_months` on every pick and repick
(declared value or 12, so a repick never inherits the previous arc's
cap), and `$sandbox_check_aggressor_civil_war()` compares the
consecutive civil-war months against the stamped cap, floored at 12.
Shipped overrides: Arc 12 communist
America 18 (docs/adr/0019), Arc 16 Kaiser 18, Arc 17 Romanov 24, Arc 18 communist
France 18; every other arc keeps the standard 12.

The optional `grant` table is for a path focus that waits on story flags the
aggressor may never get on its own. The generated seed sets every one of
`flags` on the aggressor when the arc is picked (startup, repick or pin), except
those already set. If the arc derails before the aggressor has completed or
started `keep_if_started`, `gen_scenario_release_grants()` takes back the flags
the pick set; ignition and appeasement keep them. The hand-written tick must
call that function around `sandbox_scenario_check_derail()`, and the builder
rejects a spec set with a grant and no call, as well as a grant combined with a
hold gate. Arc 6 uses it to settle the abdication crisis: the marriage flag
opens `ENG_the_kings_party` and `ENG_edward_abdicating` keeps the abdication
event from firing.
Arc 13 is the only user: its grant stands in for the officers' return, which
vanilla only reaches through a Turkish civil war.

## Ladder

The rungs are arc-relative: every arc counts `sandbox_scenario_arc_months` from
its own pick (a repick resets the clock to 0), and each spec sets its own
thresholds in `[ladder]`.

| Rung    | Phase | Fires at (`crises_at_month` / `peak_at_month`)                                                                                                | Releases                           |
|---------|-------|-----------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------|
| smolder | 0     | month 0                                                                                                                                       | seed only                          |
| crises  | 1     | 12 (GER 1, ITA, JAP, ROM, CHI), 10 (ENG 6, HUN), 14 (FRA 5, BRA, GER 16, FRA 18, ENG 19), 16 (SOV 4, POL, PER, USA 12, SOV 17), 18 (TUR)      | crisis events (claims, incidents)  |
| peak    | 2     | 24 (GER 1, ITA, JAP, ROM, CHI), 20 (ENG 6, HUN), 30 (FRA 5, POL), 28 (PER, BRA, GER 16, FRA 18, ENG 19), 32 (SOV 4, USA 12, SOV 17), 34 (TUR) | ultimatums to targets, join offers |

There is no single template calendar: the values above are what the
eighteen shipped specs declare. GER 1 / ITA / JAP / ROM / CHI sit on the
original 12-and-24 template; ENG 6 and HUN run a compressed 10/20;
FRA 5 runs 14/30, POL 16/30, PER 16/28, BRA and the second GER/FRA/ENG arcs
14/28, SOV 4 / USA 12 / SOV 17 run 16/32, and TUR the deep 18/34. The cartesian calendar in
364-day months (36.1.1 / 37.1.1 / 38.1.1) is the same for a 12/24 arc.

**Peak gating.** The peak rung does not simply fire at `peak_at_month`. The
builder (`render_peak_gate()` in `core/tools/build_scenario_catalog.py`) emits
two arms per target variant, using that variant's own `peak_at_month`:

1. the AI completed the **last focus of the live path** (`path_tail()`, the focus
   last listed in the *first* `paths` entry whose `variants` names the live
   variant) - fires now;
2. the fallback: `arc_months >= peak_at_month + 12` - fires even if the tail was
   bypassed.

There is no human-aggressor arm: the pick never draws a human aggressor
(ADR-0009), so a rung for one would be unreachable.

A bypassed tail therefore stalls the arc to the fallback, which is why the
`docs/gdd/Scenarios Catalog.md` guidance is to put rarely-bypassed focuses last.
The peak counter (`sandbox_scenario_peak_months`) then runs for 12 months before
`peak_timeout` derails the arc (see "Lifecycle").

## Levers

**Rivals and antagonism**: the director seeds each aggressor-target pair as a
national rival at 65 (`$sandbox_seed_rival(PREV, 65)` inside
`sandbox_seed_from_targets()`, which also writes `scenario_enemies[]` on **both**
sides so ignition is direction-agnostic). Rivalry is then injected through the
hand-written crisis and ultimatum events: the crisis option adds `+10` to a
named target, and each defied ultimatum adds `+15` to the defying target
(`$sandbox_add_rivalry_vs`). Rivalry is the main lever; no new AI code.

**Focus weights**: `$ai_scenario_focus_boost()` (x5, live aggressor only) is
spliced onto the arc's war focuses and the transitive ancestor closure of their
prerequisites, so the AI actually walks the war branch (the s10 lesson: a boost
behind an unboosted fork is dead). `boost_set()` in the builder computes the
closure and drops a mutually exclusive sibling when exactly one side of a fork
is a key focus. Which focuses each arc boosts is drawn per arc in
`docs/gdd/Scenarios Catalog.md`. Three more forms ride beside it:
`$ai_scenario_focus_boost_variant(N)` when a focus belongs only to specific
target variants, `$ai_scenario_focus_gate_after(FOCUS_ID)` with `factor(5)` when
the spec's path entry declares `after`, and `$ai_scenario_focus_suppress()`
(factor 0) for the spec's `suppress` list, so a wrong fork cannot win the AI's
pick even before the boost applies. Every boosted focus also gets
`$sandbox_log_sc_focus(FOCUS_ID)` in its completion reward, which is the only
evidence that the AI is actually walking the path.

**Join levers**: at peak the top `n` highest-scoring outsiders
(`scenario_join_scorer`, filtered by optional `joiners.require` flags; see
ADR-0005) get a bloc invitation (`joiners.invite_event`). The scored pool is
`global.countries`; the scorer's gates (score `factor(0)`) are self, human,
civil war, at war with the aggressor, in the aggressor's own faction, a subject
of any country, the aggressor's overlord, enemy ideology with the aggressor, a declared target of the
live arc (`global.sandbox_targets[]`), and the two `require`
filters. It scores divisions, industry (`scenario_join_industry`, snapshotted by
`sandbox_snapshot_join_industry()` before the sort), and the candidate's opinion
of the aggressor in three staircases, maxima 60/60/60. Accepting the invitation
gives mutual military access and the `scenario_ally` opinion modifier
(+40 vanilla / +80 Rt56) and logs `sc_join`; a joiner leaves its old faction
first with `sandbox_honor_scenario_exit` set, so the exit is Honor-free.
No faction is formed.

**Ultimatum casus belli**: a refused peak ultimatum must give the aggressor a
wargoal (`$create_wargoal(PREV, topple_government)` from the `hsd` stdlib
macro), or ignition waits on the AI's own war decision and can miss the
`peak_timeout`. Coverage is now total: `napoleonic_france` (3 ultimatums),
`soviet_west` (3), `monarchical_great_britain` (2), `nazi_germany` (4, one per
target in both variants), `fascist_italy` (2) and `militarist_japan` (2) all
carry it on the defied option. Before issue 07 the GER/ITA/JAP arcs only added
war support and rivalry, which is the gap the acceptance runs below observed.

**Ultimatum stakes and `Appeasement`** (issue 08): `Submit` is no longer a bare
`-10%` war support, and its AI weight is `15` rather than `30`
(`$sandbox_submit_ai_chance`). The weight doubles only when defiance is
hopeless - the target fields under a quarter of the aggressor's divisions, holds
no faction of its own and has no major guarantor (`$sandbox_submit_hopeless`).
The threshold is a global (`global.sandbox_submit_cut`) stamped once per arc by
`sandbox_scenario_stamp_submit_threshold()` from the aggressor's own scope,
because an `ai_chance` modifier is a trigger body and cannot compute one; the
stamp runs at the top of each `sandbox_fire_<arc>_peak()`.

Each arc's `Submit` pays one of four prices, assembled from the
`$sandbox_submit_*` macros in core:

- **border**: the disputed states move to the aggressor
  (`$sandbox_submit_state`), each transfer guarded on `owns_state`. A target
  that lost the province to a third party keeps it, transfers nothing, and
  falls back to the concession spirit, so a `Submit` never resolves to a free
  click and no `transfer_state` ever names land the target does not hold.
- **puppet**: micro-states whose whole existence is the demand (`LUX`, the
  Baltic trio) are puppeted outright (`$sandbox_submit_puppet`). A target that
  already has an overlord takes the concession spirit instead, because
  `puppet` would quietly steal it.
- **power**: great powers and overseas targets (`ENG`, `USA`, `SOV`, `JAP`,
  `AST`, `MON`) keep their land and pay in industry and prestige
  (`$sandbox_submit_concessions`): the 365-day `sandbox_appeasement_concessions`
  spirit (`stability_factor -0.15`, `war_support_factor -0.20`), a fifth of
  the target's civilian factories (rounded) moved off-map to the aggressor,
  and every active guarantee the target holds on the aggressor's neighbours
  cancelled
  (`$sandbox_submit_drop_guarantees`).
- every arm ends with a mutual non-aggression pact (`$sandbox_mutual_nap`) and
  a `sc_submit` ledger entry (`$sandbox_submit_record`).

The industrial concession moves a fifth of the target's civilian factories,
rounded, rather than applying `cic_to_target_factor`: a `targeted_modifier` needs a literal `tag =` in the
idea definition and the aggressor is only known at runtime, which is exactly the
per-tag idea table ADR-0011 forbids.

When every live target of the active variant has yielded, the arc closes as
`Appeasement` rather than idling to `peak_timeout`. `$sandbox_targets_all_submitted`
tests the ledger against `global.sandbox_targets[]`, treating a target that no
longer exists or is already the aggressor's subject as satisfied - the same rule
the derail arm uses, so a half-annexed arc cannot disagree with itself. The check
runs from `$sandbox_submit_record`, so the arc closes in the event that produced
the last submission, and again in `sandbox_scenario_tick()` as a safety net.
`sandbox_scenario_check_appeasement()` (core) is only the gate; the per-arc body
is `sandbox_resolve_appeasement()` in each mod's catalog, beside
`sandbox_log_scenario_success()` and for the same reason (the news event id is
per-arc content). Resolution sets the phase to 3, raises
`sandbox_scenario_repick_pending`, logs `sc_appeased` + `sc_end <arc>_appeased`,
and fires that arc's settlement broadcast (`sandbox_news.13`-`.18`). `sc_success`
is deliberately not logged: an appeased arc is neither a war nor a derail.

A target's ledger entry is cleared at every pick and repick
(`global.sandbox_submitted_targets[].clear()`), so a stale entry from a previous
arc cannot make the next one look half-yielded.

**Variant-aware crises**: phase 1 is the rung that has to respect the rolled
target pair, because it is the first place the two variants diverge. Each
`crises` fire function tests its own variant's lead target (`GER` A `CZE` / B
`FRA`; `ITA` A `ENG` / B `YUG`; `JAP` A `CHI` / B `SOV`; `SOV` A `EST` / B
`POL`), and the matching crisis event's rivalry boost names that same tag. So a
variant whose own lead target is already gone raises no crisis, instead of
reading a dead variant-A tag or heating the wrong country. `napoleonic_france`
(`BEL`) and `monarchical_great_britain` (`IRE`) have one lead tag in every
variant and need no gate.

**Target routing in `nazi_germany`**: `.2` and `.3` are no longer shared by two
capitals. Each of the four targets has its own event and its own prose -
`CZE` Prague and the Sudetenland, `POL` Warsaw and the Corridor, `FRA` Paris and
Alsace, `ENG` London and a free hand on the continent - with ids `.2`/`.3` for
variant A and `.6`/`.7` for variant B. The peak dispatcher picks the pair that
matches the variant, so no target ever reads another capital's text.

**World broadcasts**: each arc fires one world `news_event` (`major = yes`) at
the `crises` rung and one at `peak`, from the same fire function that releases
the rung - so a rung that fires at all broadcasts exactly once, and the two
broadcasts sit before any resolution. The prose is diegetic: capitals, fleets
and frontiers, never the director, the arc key or the target variant
(`CONTEXT.md`: Crisis). Wording that differs by variant lives in the event's
conditional `desc: text(...) trigger:` blocks, and single-variant arcs
(`napoleonic_france`, `monarchical_great_britain`) use a plain `desc(...)`. The
events live in `events/99_sandbox_scenario_news.hsl` (`sandbox_news.1`-`.12`).

## Lifecycle

The `sandbox_scenario_phase` value is `0` smolder, `1` crises, `2` peak, `3`
ended. `sandbox_scenario_tick()` runs monthly and, unless the arc is already
parked, increments `sandbox_scenario_arc_months` and then calls two ignition and
derail checks before the per-arc tick functions.

**Ignition**: any war between declared scenario enemies, in either direction,
detected at declaration (`on_declare_war` -> `sandbox_scenario_ignite()`, which
only tests that `FROM` is in `scenario_enemies[]`) or by the monthly ongoing-war
sweep (`sandbox_scenario_check_ignite_by_war()` -> `sandbox_ignite_if_at_war()`,
which walks target slots 0-3 in the aggressor's scope). Ignition sets the phase
to 3 and logs `sc_ignite` + `sc_success` + `sc_end` with an `<arc>_war` label.
Either path ends the session's arc, so either path repicks: the sweep is caught
by the tick's own phase snapshot, and a declaration raises
`sandbox_scenario_repick_pending` for the next tick to consume.

**Derail** parks a dead arc at phase 3. `sandbox_scenario_check_derail()` first
runs `sandbox_scenario_check_civil_war_derail()` (consecutive months of
`sandbox_scenario_civil_war_months` against the arc's stamped cap - 12 by
default, the `gate.civil_war_max_months` override where declared - reason
`aggressor_civil_war`), then
`$sandbox_check_peak_timeout()` (12 consecutive months at phase 2, reason
`deterred` when `global.sandbox_scenario_all_restrained == 1` across every live
declared target, otherwise `peak_timeout`), then the per-arc generated derail arm. The generated arms cover
the aggressor no longer existing (`<agg>_gone`), the aggressor having capitulated
(`<agg>_capitulated`), and two target arms per variant:
`targets_gone` when no declared target exists, and `targets_neutralized` when
every target is gone, a subject of the aggressor, or in its faction. A spec's
`gate` table adds one more: the hold parks the arc with `hold_reason` after
`hold_max_months` held months (off the required ideology, or short of the
required support in `smolder`), and the
`ideology`/`at_phase` pair (via `$sandbox_check_flip_gate1/2` and
`$sandbox_check_flip_gate_inv`) parks it when the aggressor is on the wrong
ideology at the given phase. No shipped spec uses the flip pair today; the
generic macros are ready for it.

When the phase crosses from `< 3` to `3`, `sandbox_scenario_maybe_repick()` runs.
The gate lives in `sandbox_scenario_tick()`, which snapshots the phase before
the ignition sweep and the derail dispatcher can move it, then repicks once if
the phase came out at 3 (issue 01). The dispatcher does not repick on its own:
it only decides whether the arc dies, so an ignition and a derail reach the same
gate. An ignition from `on_declare_war` happens outside the tick and has no
snapshot to compare against, so it raises `sandbox_scenario_repick_pending`,
which the next tick consumes for the same repick.
On a random session the repick appends the arc to `global.sandbox_derailed_arcs[]`,
clears every country's `scenario_enemies[]`, and rolls a fresh arc over the
eligible, never-derailed wired ids (equal weights, like the initial pick;
ids 1-6 and 8-19 ship, 7 is the parked USA draft and is never offered).
Nothing eligible
logs `sc_repick none_eligible` plus a `sc_repick_detail` line naming the
`country_exists` flags. Pinned sessions (`sandbox_scenario_pin == 1`) go quiet:
the phase stays 3 and nothing is repicked.

Decision (2026-12-20): `none_eligible` is final for the session. A repick runs
only when an arc ends, so once the pool is empty no arc runs again, even if an
arc becomes eligible later (for example once its aggressor's war with a target
is over). A vanilla session run to mid-1950 hit `none_eligible` in April 1943
and ran no arc after it; this was reviewed and kept. Do not add a periodic retry
without revisiting this decision.

### Force assessment, buildup, and restraint

While an arc is active (`smolder` through `peak`), `sandbox_update_force_assessment()`
runs at `on_startup` and monthly on the host chain before `sandbox_scenario_tick()`.
For the live Aggressor, `sandbox_update_aggressor_force_assessment()` computes an
exact pairwise Offensive vs. Defensive coalition ratio against each live declared
target in `global.sandbox_targets[]`, resolving overlapping allies or
`global.sandbox_joiners[]` members that also guarantee or ally/subject the target
by `is_honored_leader()` (Honorable -> Defensive coalition; non-Honorable ->
Offensive coalition):

- **Scenario buildup**: generic (non-per-tag, ADR-0011) `ai_strategy`
  `sandbox_scenario_buildup` activates whenever `global.sandbox_scenario_buildup == 1`
  (`pair_off < 1.2 * pair_def` against any live target), applying
  `force_build_armies = 100`, `ai_wanted_divisions_factor = 50`, and
  `added_military_to_civilian_factory_ratio = 50`.
- **War-declaration restraint**: `core/tools/build_scenario_catalog.py` emits
  per-target `ai_strategy` blocks (`sandbox_restraint_<TAG>`) into
  `common/ai_strategy/99_sandbox_scenario_restraint_gen.hsl` for every target tag
  declared in `docs/scenarios/*.toml`. When `pair_ratio < thr` (where `thr` is
  `1.0` in `smolder`, `crises`, and `peak` month 0, decaying linearly to `0.75`
  by `peak` month 12), the target carries `sandbox_scenario_hold` and the
  strategy applies `declare_war = -2000` and `conquer = -200` (cancelling Rivals
  Feud `conquer = 100`) while leaving `prepare_for_war = 100` intact.
- **Deterred derail**: if the arc reaches `peak_timeout` while every live
  declared target is restrained (`global.sandbox_scenario_all_restrained == 1`),
  `sandbox_log_peak_timeout_actor()` logs `sc_derail deterred` and `sc_end deterred`
  instead of `peak_timeout`, and random sessions repick normally.

## Hooks and telemetry

All hooks live in the core skeleton `core/common/on_actions/99_sandbox_core_on_actions.hsl`, copied into each mod as the generated `common/on_actions/99_sandbox_on_actions.hsl`; per-arc tail hooks are generated into `common/scripted_effects/99_sandbox_arc_hooks.hsl` by `tools/extract_arc_hooks.py`.

- Tick: `on_startup` (selection, in HAI scope, **after** the country init loop so `months_elapsed` and `tyranny_home` are set before `sc_pick`) plus `on_monthly`.
- Monthly host chain: `on_weekly` and `on_monthly` run per country, so the global upkeep runs in exactly one host country (`sandbox_is_host`). HAI is primary; if HAI does not exist the chain falls through GER, SOV, JAP, ITA, ENG, USA, and finally `sandbox_arc_tick_hosts` (the per-mod trigger, never true in vanilla, FRA-then-HUN in Rt56). The host runs the weekly civil-war recount, backing sweep and `cw_pulse`; monthly it advances `global.sandbox_host_months` and runs `sandbox_civil_war_cooldown_tick()`, `sandbox_cw_backing_monthly()` and the scenario tick. After the host changes, the new one stays idle until 7 days (weekly steps) or 31 days (monthly steps) have passed since the last run, so no step runs twice; one period may pass without a run.
- Weekly: `sandbox_arc_on_weekly()` (`pass` in vanilla) for extra fuse retries.
- Reactions: `on_declare_war` (`sandbox_scenario_ignite()`), `on_wargoal_expire` (`sandbox_arc_wargoal_expire_hook()`, gated on `sandbox_scenario_phase < 3`). The scenario director has **no** `on_annex` / `on_capitulation` / `on_join_allies` / `on_join_faction` hooks: derail detection is entirely monthly (`sandbox_scenario_check_derail()`), and the join lever is tracked by the invitation event's own `sc_join` line, not by a faction hook (no faction is formed).
- Telemetry: `sc_pick`, `sc_variant`, `sc_seed`, `sc_phase`, `sc_crisis`, `sc_target`, `sc_power`, `sc_goal`, `sc_justify`, `sc_goal_end`, `sc_focus`, `sc_offer`, `sc_ignite`, `sc_success`, `sc_join`, `sc_join_call_accept`, `sc_join_call_shirk`, `sc_end`, `sc_derail`, `sc_repick`, `sc_skip`, `sc_skip_targets`, `sc_skip_capitulated`, `sc_skip_usa_rule`, `sc_skip_advisor_slots`, `sc_usa_line`, `sc_submit`, `sc_appeased`. Per-actor lines are gated on `is_scenario_actor` (aggressor or a declared target), so an unrelated country's focus does not pollute the arc.
- `peak_timeout` is the one derail reason whose line is emitted by the mod, not by the shared macro: `sandbox_check_peak_timeout()` cannot scope into the aggressor, so it calls `sandbox_log_peak_timeout_detail()`, which each mod defines (the same contract as `sandbox_log_scenario_success()`). The line carries `ai=0/1`, `alive=N` (declared targets still in the world), `wgo=N` (of those, how many the aggressor holds or is justifying a wargoal against) and the four `t0..t3` tags, so a timeout reads without the `sc_goal` history. That separates the three cases: `ai=1` a human taking its time, design-compliant; `ai=0 wgo>0` levers that produced goals nobody pressed; `ai=0 wgo=0` ultimatums that never landed. Core must NOT also emit a generic pair - that would print two lines per timeout (`.scratch/scripts/check_peak_timeout_detail.py` guards both directions).

The `#sandbox` gate is `sandbox_log_scenarios`, raised by default in `on_startup` (it is the only system whose log gate is up out of the box). `sc_crisis` and `sc_join` are emitted from the arc events in `events/`, everything else from the effect files.

Both options of a crisis event (`sandbox_<arc>.1`) write an `sc_crisis` line: `sc_crisis <arc>_crisis` when the aggressor takes the crisis and `sc_crisis <arc>_crisis_declined` when it refuses it. A log with neither line means the event did not fire (`.scratch/scripts/check_acceptance_static.py` guards both options).

### Sampling cadence

A recurring state is sampled on a schedule; a transition is logged when it
happens. The s7 diagnostic package follows this rule:

| Line          | Cadence                                                                  |
| ------------- | ------------------------------------------------------------------------ |
| `sc_power`    | monthly per live actor                                                   |
| `sc_balance`  | monthly per live declared target (off, def, ratio, thr, buildup, hold)   |
| `sc_goal`     | monthly per declared pair with a held wargoal or an active justification |
| `sc_justify`  | monthly per declared pair with an active justification                   |
| `sc_goal_end` | on wargoal expiry (transition)                                           |

`sc_justify` used to ride the daily justification pulse (one line per day per
justification); since issue 15 it is a monthly sample like the rest of s7, so
a long justification costs lines per month, not per day.

### Telemetry label convention

`sc_goal` and `sc_justify` carry one label per aggressor/target pair, always
`<aggressor>_on_<target>` in **lowercase** (`ger_on_cze`, `ita_on_eng`). Both
label sets are generated from the arc specs into `99_sandbox_scenarios_gen.hsl`
and checked by `build_scenario_catalog.py --check`, so `sc_goal` and
`sc_justify` cannot drift apart.

- `sc_goal` logs wargoals in **both** directions, so it also holds
  `<target>_on_<aggressor>` labels (`cze_on_ger`); `sc_justify` only covers the
  aggressor's justifications.
- Every target tag in a label must be a real tag the arc seeds
  (`sandbox_set_targets`). Romania is `ROM`, never `ROU`.

### Join lever

The lever sends `sc_offer` to the top-N pool candidates (`joiners.n`, default 2). Accepting is
Honor-free (`sandbox_honor_scenario_exit`), grants **mutual military
access** with the aggressor and the `scenario_ally` opinion modifier (+40
vanilla / +80 Rt56), and logs `sc_join`. **No faction is formed.** Making the
aggressor a faction leader locks it out of its own war focuses, several of which
require `is_in_faction = no` (`ITA_pact_of_steel`, `ITA_italy_first`,
`GER_integrate_czechoslovakia`, `JAP_sea_pressure_siam`); an observer session
showed Italy reaching `ITA_foreign_affairs` and then stalling for six years,
unable to open the `italian_irredentism` path to war.

The invitation event's own trigger re-checks `is_ai(yes)` and
`not is_in_faction_with(<aggressor>)`, so a candidate that joined the
aggressor's faction between the sort and the event simply gets no invitation.

**Alignment ledger** (issue 09). Accepting an invitation runs
`$sandbox_joiner_enroll(<aggressor>)` in the joiner's scope: `THIS` is appended
to `global.sandbox_joiners[]`, access is granted **both ways**, the
`scenario_ally` opinion is written **from both sides**, and the same mutual
non-aggression pact the ultimatum `Submit` price signs (`$sandbox_mutual_nap`)
is concluded. A country already in the ledger is not appended twice, so the AI
invitation and the human `Align with Revisionist Camp` lever cannot duplicate an
entry. The ledger is cleared on `on_startup`'s pick and on every repick, beside
`global.sandbox_submitted_targets[]`, so a joiner of an ended arc can never be
called into a later arc's war.

**Call to arms at `Ignition`** (issue 09). Both ignition paths -
`sandbox_scenario_ignite()` on a declaration and `sandbox_ignite_if_at_war()` on
the monthly sweep - call `sandbox_join_call_broadcast()` immediately before they
log the arc's end. The function enters the aggressor's scope from
`global.sandbox_aggressor` and sends `sandbox_join.1` to every ledger entry that
is alive, not capitulated, not already at war with the aggressor, and not
already fighting one of the declared targets (that joiner has answered on its
own). Firing the event from the joiner's own scope makes the aggressor the
delivered event's `FROM`, the same direction `sandbox_feud_alert()` uses.

Two options, and the Honor accounting is in the effects
(`sandbox_joiner_accept` / `sandbox_joiner_shirk`), not in the event:

- **Honor the alignment** joins via `add_to_war { targeted_alliance = <aggressor>
  enemy = <the declared target the aggressor is fighting> }`, so the joiner
  enters the whole war and not just that front. The charge follows the promise
  broken, hardest first: `-50` for a non-aggression pact, `-40` for a guarantee
  the joiner holds, `-50` for an alliance (`honor_join_call_break_*`). A joiner
  with no promise to the victim earns `+10` (`honor_join_scenario_call`). The
  relation tests run in the joiner's scope with the target as `PREV`, which is
  the direction that costs Honor: `has_guaranteed(PREV)` there is the promise
  the joiner gave.
- **Stand aside** strips `scenario_ally` in both directions, pays
  `-15` (`honor_shirk_scenario_pact`), and logs `sc_join_call_shirk`. The access
  and the pact signed at the peak stay: they were the price of the invitation,
  not a promise to fight.

`honor_answered_call` is stamped before the join, so the engine's own
`on_join_allies` hook does not pay a second `+10` for a war that was already
priced here - the same "once per war" ledger the guarantee path uses.

The AI weight is the spec's Honor rule: `sandbox_join_call_betrays_friend()`
is true when a declared target is an ally, a guaranteed country or a pact
partner of the joiner, and an `is_honored_leader()` joiner weights acceptance at
`factor = 0` (and standing aside at `factor = 4`) in that case. A dishonorable
leader takes the call whatever it promised, which is exactly what its `-50` /
`-40` buys.

### Human crisis intervention (issue 09)

Two `sandbox_statecraft` decisions let a human third party take a side while an
arc is at `crises` or `peak`; ADR-0009 is untouched, because the human is acting
on a crisis the director started, never being rolled as its aggressor.
`is_scenario_third_party()` gates both: sandbox on, `is_ai(no)`, phase 1-2, the
human is not `global.sandbox_targets[]` and not the driving power.

| Decision | Cost | Gate beyond the third-party one | Effect |
|---|---|---|---|
| `Align with Revisionist Camp` | 50 PP | `sandbox_crisis_align_open()` | `$sandbox_joiner_enroll(<aggressor>)` - the AI invitation's exact terms, so the same `Ignition` call to arms follows |
| `Guarantee Crisis Target` | 25 PP | `sandbox_crisis_no_guarantee_yet()` and not enrolled | `give_guarantee(FROM)` over `target_array = global.sandbox_targets` |

`Align with Revisionist Camp` is also closed to a human already at war with the
driving power, one whose government is the aggressor's enemy ideology, and one
that guarantees a threatened country - a promise to a victim and a seat in the
attacking camp cannot both be held. The guarantee test walks
`any_guaranteed_country`, bounded by the human's own promises, rather than the
world; the menu for `Guarantee Crisis Target` binds to the two declared slots and
filters out a target already guaranteed or already fought.

Both decisions write the per-arc lock-out ledger: `sandbox_crisis_arc` stores
the arc id the act belongs to and `sandbox_crisis_side` which of the two was
played (1 = align, 2 = guarantee). Aligning greys out both levers for the rest
of that arc. Guaranteeing greys out only the alignment - a promise to one victim
already rules out a seat in the attacking camp, but the second threatened
country of the same arc can still be promised protection, which is the
decision's own per-target state. `sandbox_crisis_levers_free` and
`sandbox_crisis_no_guarantee_yet` compare the stored id against
`global.sandbox_scenario`, so a repick makes both available again with no reset
sweep over the world. The variables are seeded to `0` at country init.

## Acceptance checklist

Log-first. Observer sandbox. Tick only when the grep holds.

- [ ] Startup: exactly one `sc_pick` naming one pool arc, plus one `sc_variant`.
- [ ] Ladder phases logged on schedule: `sc_phase smolder`, `crises`, `peak`.
- [ ] At peak each target logs one `sc_target` status line.
- [ ] Ignition: `sc_ignite` + `sc_success` + `sc_end` when a war fires between
  declared enemies (direct or ongoing).
- [ ] Derail: `sc_derail` + `sc_end` with a reason; random repicks.
- [ ] No `error.log` lines attributable to scenario files.
- [ ] Every defied peak ultimatum leaves the aggressor holding a wargoal
  against the defying target (`sc_goal <aggressor>_on_<target>`).
- [ ] A variant-B session in `nazi_germany` / `fascist_italy` raises its
  `crises` event even with `CZE` / `ENG` gone, and the rivalry boost lands on
  the live variant's lead target (`FRA` / `YUG`).
- [ ] Every ultimatum names its own capital and frontier (Prague/Sudetenland,
  Warsaw/Corridor, Paris/Alsace, London/free hand).
- [ ] One world news broadcast at `crises` and one at `peak`, no third before
  the arc resolves, and no internal term ("scenario", "arc", "variant") in the
  broadcast text.
- [ ] No `Submit` anywhere pays only war support: each transfers states, puppets
  the target, or applies `sandbox_appeasement_concessions` plus a pact, and a
  target whose disputed provinces are gone gets the spirit rather than nothing.
- [ ] An arc whose every live target submits within one peak closes the same
  event: `sc_appeased` + `sc_end <arc>_appeased`, `phase = 3`, one settlement
  `news_event`, and a repick on a random session - never `sc_derail` and never
  `peak_timeout`.
- [ ] An arc with one `Defy` and one `Submit` stays at `phase = 2` and the
  aggressor presses its wargoal against the defying target.
- [ ] Accepting a peak join offer creates no faction before `Ignition`, so the
  `is_in_faction = no` focuses stay open, and the joiner lands in
  `global.sandbox_joiners[]` with access and a pact on both sides.
- [ ] On `Ignition` - from a declaration and from the monthly sweep alike - every
  live ledger member gets `sandbox_join.1` and, on acceptance, is in the war via
  `add_to_war` (`sc_join_call_accept`).
- [ ] A joiner bound by a pact or a guarantee to the victim pays `-50` / `-40`
  on accepting, a joiner with no promise earns `+10`, and an Honorable or
  Righteous joiner facing a friend refuses and takes the `-15` shirk path
  (`sc_join_call_shirk`).
- [ ] A human third party sees both crisis decisions at phases 1-2 and, having
  picked one, cannot pick the other for the rest of that arc.
- [ ] A repick clears `global.sandbox_joiners[]`, so no joiner of an ended arc is
  called into a later arc's war.

Observer note (first vanilla session, `italian` / variant a / YUG+GRE): phases
ran on schedule, the chosen variant was honoured, and the join lever fired
(`sc_offer` -> `sc_join`). The arc then hung at peak for a full year with no
`sc_ignite`, `sc_success` or `sc_derail`: both ultimatums were defied and the
defy option only adds war support, so ignition depends on the AI justifying on
its own. The betrayal exemption (F1) and the `sc_justify` / `sc_goal_end` /
`sc_focus` telemetry were missing from the vanilla port and are now wired. The
resulting gap - a peak that outlives the ladder undetected - is now closed by
`$sandbox_check_peak_timeout()` (12 months at phase 2 derails with
`peak_timeout`).

Observer note (second vanilla session, `japanese` / variant a / CHI+PHI): the
new `sc_focus` telemetry showed Japan completing **zero** war focuses over four
years while the arc sat at peak. Cause: the port boosted only the war leafs and
one or two roots, so nearly every leaf sat behind an unboosted prerequisite
(the ideological fork `JAP_sea_purge_the_kodoha_faction` XOR
`JAP_revere_the_emperor_destroy_the_traitors` for Japan, the Africa path for
Italy, `reorganize_the_wehrmacht` for Germany, `the_comintern` for the USSR,
`no_further_appeasement` for Britain, `intervention_in_asia` for the USA). The
AI never commits to the gate, so the leaf is never *available* and the boost on
it does nothing. The ancestor closure is now computed by `boost_set()` in
`core/tools/build_scenario_catalog.py` and spliced by the same generator that
emits the boost, and `sc_focus` logging was extended to match, so a dead gate is
visible in the log rather than silent. The standalone `boost_focus_ancestors.py`
helper no longer exists in this tree.

Observer note (third vanilla session, `japanese` -> `axis` repick): the peak
timeout worked as designed. Japan held at peak from 1938.1, both ultimatums were
submitted, the join lever fired (GER and SOV joined), and on 1939.1 the arc
derailed with `sc_derail peak_timeout` and repicked to `axis`. The axis arc then
compressed its ladder (crises and peak on consecutive ticks) and reached peak
with CZE/POL ultimatums and JAP/HUN joiners within a month. `sc_focus` showed
zero lines: the gate `is_scenario_actor` called the aggressor branch without
parentheses, so the compiler dropped it and only targets could log; fixed.

l10n note: `99_sandbox_l_english.yml` must stay UTF-8 **with BOM**. HOI4
silently drops a localisation file without it, and every string falls back to
its raw key (the leader-personality tooltip is the tell). The event-key
generator writes with `utf-8-sig` for this reason. Separately, every key the
engine points at must exist: the `scenario_ally` opinion modifier was missing
and surfaced as a raw key in the diplomacy tooltip. Game-rule
`option = sandbox_<arc>` ids are not l10n keys and need no entry.

## Second iteration (specified in `.scratch/salient-mechanics/spec.md`)

- **Ultimatum stakes and `Appeasement` outcome**: shipped with issue 08. Real state transfers or concession spirits on every `Submit` (base AI weight 15, doubled only against a hopeless target), and a fully yielded arc closes as `Appeasement` (`sc_appeased` + `sc_end`, phase 3, repick) with its own settlement broadcast. The `Defy` wargoals, the variant-aware `crises` functions and the split `nazi_germany` ultimatum texts shipped with issue 07 (see "Ultimatum casus belli", "Variant-aware crises", "Target routing in `nazi_germany`" and "Ultimatum stakes and `Appeasement`" above).
- **`Join lever` war entry and Honor conflict handling**: shipped with issue 09.
  Peak joiners are tracked in `global.sandbox_joiners[]` (bilateral `scenario_ally`, mutual access, mutual pact, still no pre-war faction) and called into the war at `Ignition` through `sandbox_join.1` (`+10 Honor`, the `-50` / `-40` betrayal charge when the victim was a friend, or `-15 Honor` for shirking).
- **Human crisis statecraft (ADR-0010)**: shipped with issue 09. `Align with Revisionist Camp` and `Guarantee Crisis Target` let a human third party take a side at phases 1-2, with a per-arc lock-out between them (keeping ADR-0009's rule that humans are never picked as random aggressors). The diegetic `crises` and `peak` `news_event`s shipped with issue 07; the `Appeasement` broadcast follows the outcome in ticket 08.
- **World crisis header block (issue 04, both mods)**: `GetSandboxStatecraftCrisis` renders only while `global.sandbox_scenario > 0` and `1 <= global.sandbox_scenario_phase <= 2`, so a session that never picked an arc and the `smolder` phase both stay silent. It prints the aggressor, the threatened targets and the stage in diegetic wording - `tension is rising, no shot fired yet` at `crises`, `the ultimatum stands, war may follow` at `peak` - and never names an internal arc slug. The aggressor is not discovered by walking the world: `sandbox_seed_from_targets()` runs in the aggressor's own scope and writes `global.sandbox_aggressor = THIS` there, so every pick and repick refreshes the value the header reads.

## Out of scope for this iteration

- The full 28-arc catalog: only Waves 1-2 ship here (eighteen wired arcs,
  ids 1-6 and 8-19, plus the parked USA draft).
- Concurrent arcs.
- Scenario behaviour in historical mode: sandbox-only.
- A push that makes the Aggressor declare war at peak, for example an
  `ai_strategy` `declare_war` toward the declared targets while restraint is
  off. Deferred by the user on 2026-12-21. Without it, an arc whose focus tree
  has no focus that declares the war relies on the AI using the arc's wargoal on
  its own. Rt56 session of 2026-12-21: arc 16 `ottoman_restoration` held
  `sc_goal tur_on_gre` from 1939-12 to 1940-10 at `ratio` 9.4-10.9 with
  `hold=0`, TUR never declared, and the arc ended on `peak_timeout`.

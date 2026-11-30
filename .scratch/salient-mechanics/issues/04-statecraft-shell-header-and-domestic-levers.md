# 04: Statecraft category shell, live status header, and Honor/Tyranny levers

Status: ready-for-human
Type: task
Blocked by: 01, 02

## What to build

Create the player-only `sandbox_statecraft` decision category (`is_ai = no`,
zero `interface/*.gui` files per ADR-0010) with its live `scripted_localisation`
dashboard and the four country-scoped Honor and Tyranny levers.

- Render four live status blocks in the `sandbox_statecraft` category header:
  1. **Honor & Tyranny**: current scores, active band names, net monthly change,
     and individual rate terms (`obligation_gain` and zero-drift for Honor;
     `war_rate`, `stability_rate`, `tyranny_law_rate`, and home-drift for
     Tyranny).
  2. **Our Rivals**: all three `rivals[]` slots (personal slot 0, national slots
     1-2) showing flag, country name, numeric intensity `0..100`, and band.
  3. **External Threats**: countries in `incoming_threats[]`, rebuilt monthly
     for human countries only (any country holding the human in `rivals[]` at
     `Rival` or `Feud`, or currently embargoing the human).
  4. **World Crisis**: hidden while no scenario runs or during `smolder`
     (phase 0); at `crises` (phase 1) or `peak` (phase 2), shows the active
     aggressor, threatened targets, and crisis stage in diegetic diplomatic
     language (never naming internal arc slugs).
- Add four player-only (`is_ai = no`) country decisions inside
  `sandbox_statecraft`, all routing Honor/Tyranny writes through `$add_honor`
  and `$add_tyranny`:
  - `Emergency Crackdown`: gated on `tyranny >= -75` (not `Libertarian`), 365d
    cooldown; costs `-0.05` stability, grants `+50 PP` and `$add_tyranny(+15)`.
  - `Constitutional Concessions`: gated on `tyranny < 75` (not `Despotic`), 365d
    cooldown; costs `75 PP`, grants `+0.05` stability and `$add_tyranny(-15)`.
  - `Suppress Opposition`: gated on `is_authoritarian_leader()` (`tyranny >= 25`),
    365d cooldown; costs `75 PP` and `-0.05` stability, adds `+0.10` popularity
    to the ruling party and `$add_tyranny(+10)` (fulfilling the Authoritarian
    coup advantage without replacing vanilla focus `available` blocks).
  - `Reaffirm Commitments`: gated on carrying at least one guarantee or faction
    ally and `honor_justify_pulses == 0`, 730d cooldown; costs `100 PP` and
    grants `$add_honor(+10)`.
- Sync shared files from core into both `_sandbox` and `_sandbox-r56`, compile
  both mods, and document the Statecraft surface in the Honor and Tyranny GDD
  chapters.

## Acceptance criteria

- [x] Zero `interface/*.gui` files exist in either mod (ADR-0010).
      Code-verified: `find <mod>/interface -name "*.gui" | wc -l` is 0 in both.
- [x] `sandbox_statecraft` is visible only when `is_sandbox_mode_on()` holds and
      `is_ai = no`; AI countries never evaluate or spend PP on its decisions.
      Code-verified: the category `visible` block holds both triggers, and every
      decision repeats `is_ai = no` in `visible` and in `available`.
- [ ] The header accurately reflects live Honor/Tyranny component rates
      (including `tyranny_law_rate`), numeric `0..100` Rivalry slots,
      `incoming_threats[]`, and phase 1-2 World Crisis status (staying hidden at
      phase 0).
- [ ] Taking each of the four decisions applies its exact cost, cooldown, band
      gate, trait swap, tooltip, and `#sandbox` log entry.
- [ ] `Suppress Opposition` raises ruling-party popularity by 10 percentage
      points for `Authoritarian` and `Despotic` leaders and is unavailable below
      `tyranny = 25`.
- [ ] Both mods pass core sync, compile cleanly, and produce no raw localisation
      keys or `error.log` entries.

## Out of scope

- Targeted Rivalry decisions and `Press Casus Belli` (ticket 05).
- Human `Civil-war backing` decisions (ticket 06).
- Scenario crisis intervention decisions (ticket 09).

## Comments

### Implementation (2026-11-24)

Shipped as one core-first change, like ticket 03: the category, the levers and
the header support are shared files, so they were written in
`C:/Users/evgeny/Repos/HoI4/sandbox-mod-core` and synced outward.

Files:

- `core/common/decisions/categories/99_sandbox_statecraft.hsl` (new): the
  category shell - `icon(generic_political_actions)`, `priority(3)`,
  `visible = { is_sandbox_mode_on, is_ai = no }`. No `scripted_gui`: ADR-0010.
- `core/common/decisions/99_sandbox_statecraft.hsl` (new): the container
  `sandbox_statecraft = { ... }` with the four country decisions inside it.
  The nesting is not cosmetic - vanilla groups decisions under a block named
  after the category (`common/decisions/MEX.txt:1290` defines
  `MEX_category_church_power` around its decisions), and a bare list of
  top-level decision blocks would not have been picked up.
- `core/common/scripted_effects/99_sandbox_scripted_effects.hsl`:
  `sandbox_refresh_incoming_threats()`; `&incoming_threats[].resize(3)`,
  `&honor_zero_drift = 0` and `&tyranny_home_drift = 0` seeded in
  `initialize_country_for_sandbox_mode()`; the clamp results of both factor
  passes are now stored (`honor_zero_drift`, `tyranny_home_drift`) instead of
  living in locals.
- `core/common/scripted_localisation/99_sandbox_scripted_localisation.hsl`:
  `GetSandboxHonorBand`, `GetSandboxTyrannyBand`, `GetSandboxStatecraftStats`,
  `GetSandboxStatecraftRivals` + `GetSandboxRivalEntry{0,1,2}`,
  `GetSandboxStatecraftThreats` + `GetSandboxThreat{0,1,2}`,
  `GetSandboxStatecraftCrisis`, `GetSandboxCrisisAggressor`,
  `GetSandboxCrisisTargets` + `GetSandboxCrisisTarget{0,1,2}`,
  `GetSandboxCrisisStage`.
- `core/common/scripted_effects/99_sandbox_engine.hsl`:
  `sandbox_seed_from_targets()` writes `global.sandbox_aggressor = THIS` in the
  aggressor's own scope, so the header does not walk the world to find it.
- `core/common/on_actions/99_sandbox_core_on_actions.hsl`: the monthly
  `if is_ai(no): sandbox_refresh_incoming_threats()` right after the economic
  posture pass. Both mods' generated `99_sandbox_on_actions.hsl` were edited by
  hand to match - that file is on the sync exclude list.
- `localisation/english/99_sandbox_l_english.yml` in both mods: the category
  name and its `_desc` dashboard, 15 `LocKey_statecraft_*` strings, the four
  decision names and their descriptions.

Deliberate deviations from the literal ticket text:

1. **Two category files, not one.** The engine reads categories from
   `common/decisions/categories/` and decision blocks from `common/decisions/`,
   so the shell (icon, priority, visibility) and the container carrying the
   decisions are separate sources.
2. **`visible`, not `available`, as the `is_ai = no` guard.** Both are used:
   the category already hides the panel from the AI, and each decision repeats
   `is_ai = no` in `visible` *and* `available`, so an AI never even evaluates
   the cost. The band gates (`tyranny >= -75`, `tyranny < 75`,
   `is_authoritarian_leader()`, the Honor commitment test) sit in `available`,
   which is what greys a lever out instead of hiding it.
3. **The four deltas travel in temps.** `$add_tyranny(15, ...)` compiles to
   `check_variable = { var=15 ... }` - a number where a variable name belongs -
   because the macro's first argument is a NAME, not a value. Every caller must
   pass a temp; `crackdown_delta`, `concessions_delta`, `suppress_delta` and
   `reaffirm_delta` are those temps. This is the same landmine that bit ticket
   03's effect signature, in a different form.
4. **Two new readout variables.** The Honor and Tyranny factor passes kept
   their `clamp(...)` drift in a local; a localisation string cannot recompute
   it, so the values are now stored in `honor_zero_drift` and
   `tyranny_home_drift`. Both are seeded in the init effect, so the header has
   numbers on day one rather than only after the first weekly tick.
5. **`global.sandbox_aggressor` is a stored tag.** The header needs the arc's
   aggressor and the only place that knows it for certain is the aggressor's
   own scope at seed time; every pick and repick re-seeds, so the value tracks
   the live arc. The alternative - walking `scenario_enemies[]` per frame in a
   loc string - is not expressible.
6. **Per-slot loc lines.** `rivals^n` / `incoming_threats^n` /
   `global.sandbox_targets^n` read with an empty slot substitute the current
   scope, so each slot has its own `defined_text` that falls back to
   `LocKey_empty` instead of rendering the player's own tag.
7. **No lever swaps a leader trait directly.** The acceptance line mentions a
   "trait swap"; none of the four decisions adds or removes one. Both
   `$add_honor` and `$add_tyranny` already end with
   `update_country_leader_traits()`, so the band trait follows the score on its
   own - which is the behaviour the line is after, without a second writer of
   band traits.
8. **`Suppress Opposition` uses `is_authoritarian_leader()` rather than a bare
   `tyranny >= 25`.** The trigger is `has_country_leader_with_trait(
   authoritarian_leader | despotic_leader)`, which the trait system already
   pins to 25 and 75, so the two forms agree by construction and the decision
   keeps one source of truth with the rest of the mod.

Verification actually run:

- `compiler.py` for both mods (vanilla root and Rt56 workshop root): 0 error
  lines, and the compiled
  `common/decisions/99_sandbox_statecraft.txt` reads back with exactly one
  top-level block (`sandbox_statecraft`) holding the four decisions, each with
  its `cost`, `days_re_enable`, `fire_only_once`, `visible`, `available` and
  `complete_effect`.
- Compiled `99_sandbox_scripted_effects.txt` read back:
  `sandbox_refresh_incoming_threats` emits `clear_array`, the
  `every_other_country` walk with the `rivals^slot` / `rivalry^slot` pair, the
  `is_embargoing = ROOT` test, and the bounded `add_to_array = {
  ROOT.incoming_threats = THIS }` behind `ROOT.incoming_threats^num < 3`.
- Localisation consistency script: 0 `GetSandbox*` names referenced by the
  header without a `defined_text`, 0 declared-and-unused header blocks, 0
  `localization_key` entries without a matching yml key.
- `interface/*.gui` in both mods: 0 files (ADR-0010 acceptance line).
- `check_economic_posture.py`: `problems: 0`, so ADR-0007's 825-plan invariant
  is untouched. `check_if_else.py`: `problems: 0`.
- Asset names checked against vanilla `interface/decisions.gfx`:
  `GFX_decision_generic_civil_support` (688),
  `GFX_decision_generic_political_discourse` (678),
  `GFX_decision_generic_nationalism` (823), and
  `GFX_decision_category_generic_political_actions` (32).
- GDD in both mods: `Honor System.md` (the statecraft lever promoted from "still
  to come" to shipped, plus the header description), `Tyranny System.md` (the
  three levers with their exact gates, costs and event tags, plus the header),
  `Rivals System.md` (`incoming_threats[]` replaces the "still ticket 04"
  sentence), `Scenarios.md` (the world-crisis block and
  `global.sandbox_aggressor`).

Still open for the playtest (acceptance boxes deliberately left unticked):

- The header rendering in game: the four blocks, the band names, and the
  per-term rates - a compile pins the wiring, not the layout.
- `incoming_threats[]` actually filling and emptying across a monthly boundary
  for a human, and staying empty for an AI.
- Each of the four levers: exact cost deducted, cooldown of 365/730 days
  honoured, band gate honouring, and the `#sandbox` log line with its event tag
  (`tyranny_decision_crackdown`, `tyranny_decision_concessions`,
  `tyranny_decision_suppress`, `honor_decision_reaffirm`).
- `Suppress Opposition` moving the ruling party by 10 points for both
  `Authoritarian` and `Despotic`, and being unavailable below `tyranny = 25`.
- The World Crisis block hiding at phase 0 and at phase 3.
- `error.log` cleanliness for the new category, the four decisions and the 15
  new loc keys; not inferable from a compile.

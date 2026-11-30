# 03: Rivalry Feud war spirit and incoming threat alerts

Status: ready-for-human
Type: task
Blocked by: None (can start immediately)

## What to build

Give `Feud` (`rivalry >= 75`) combat stakes and notify the human player when
meaningful AI countries escalate into `Feud` or impose an `Embargo`, without
generating per-tag `targeted_modifier` ideas (ADR-0011).

- Add a single national spirit (`sandbox_feud_war_spirit`:
  `army_core_defence_factor +0.10`, `army_attack_factor +0.05`,
  `surrender_limit +0.05`, `war_support_weekly +0.002`), automatically added
  when a country is at war with at least one current rival in `rivals[]` at
  `rivalry >= 75` and removed as soon as no such war holds (checked on war
  declaration, peace/capitulation/annexation, and monthly rival review). Log
  transitions as `rivals_feud_spirit_on` and `rivals_feud_spirit_off`.
- Fire a diplomatic warning `country_event` on a human player (`rivals_alert_feud`)
  when an AI country's rival slot holding that player crosses upward into `Feud`
  (`>= 75`), filtered by anti-spam rules:
  - Only fire if the AI country is a major power (`is_major = yes`), a neighbor
    (`is_neighbor_of`), or already listed in the player's own `rivals[]`.
  - Enforce a 12-month cooldown per `(AI actor, human)` pair so `74 <-> 75`
    oscillations cannot re-fire the alert.
  - Provide two options: acknowledge, or reciprocate (`+15` rivalry toward the
    actor if already slotted, or slot via the event-rival rule if a national
    slot is free or `< 25`).
- Fire an unconditional notification `country_event` on a human player
  (`ec_alert_embargo`) whenever an AI country sends a sandbox `Embargo` against
  them (AI embargoes are already capped at two per actor).
- Sync from core, compile both mods, and update the Rivals and Economic posture
  GDD chapters.

## Acceptance criteria

- [x] No per-tag `targeted_modifier` ideas or 275-arm `add_ideas` dispatchers
      are added (ADR-0011). One idea in `core/common/ideas/99_sandbox_ideas.hsl`,
      granted and revoked by a literal id; `check_economic_posture.py` stays at
      `problems: 0` (825 plans) in both mods.
- [ ] Entering a war against a `Feud` rival applies `sandbox_feud_war_spirit`;
      ending the war or dropping below `Feud` removes it on the next hook or
      monthly pass. Code pins both directions; the run is the evidence.
- [ ] Crossing upward to `Feud >= 75` against a human player fires the warning
      event for majors, neighbors, and the player's own rivals, skips distant
      unrelated minors, and respects the 12-month pair cooldown. Code pins the
      filter and the cooldown; needs a playtest with a human country.
- [ ] Choosing the reciprocate option raises or seeds the player's rivalry
      toward the threatening AI without duplicating slots.
- [ ] An AI `Embargo` sent against a human player fires the embargo notification
      event once per send.
- [ ] Historical mode emits none of these spirits or events; both mods compile
      with a clean `error.log`. Compile is clean in both; `error.log` needs a run.

## Out of scope

- `Press Casus Belli` and other clickable Rivalry levers (belong to ticket 05).
- The `incoming_threats[]` readout inside the Statecraft header (belongs to
  ticket 04).

## Comments

### Implementation (2026-11-24)

Shipped as one core-first change: the spirit, the two alerts and the on_actions
hooks are shared core files, so they were written in
`C:/Users/evgeny/Repos/HoI4/sandbox-mod-core` and synced outward.

Files:

- `core/common/ideas/99_sandbox_ideas.hsl`: `sandbox_feud_war_spirit` with
  `army_core_defence_factor 0.10`, `army_attack_factor 0.05`,
  `surrender_limit 0.05`, `war_support_weekly 0.002`. Not selectable:
  `allowed = { always = no }`, `removal_cost = -1`,
  `allowed_civil_war = { always = yes }`.
- `core/common/scripted_effects/99_sandbox_scripted_effects.hsl`:
  `sandbox_feud_war_spirit()` (walks our own three slots, `has_war_with` at
  `rivalry >= 75`), `sandbox_feud_alert()`, `sandbox_feud_alert_reciprocate()`,
  `sandbox_embargo_alert()`. The two alert ledgers
  (`&feud_alert_tag[].resize(3)`, `&feud_alert_month[].resize(3)`) are seeded in
  `initialize_country_for_sandbox_mode()`.
- `core/common/macros.hml`: the Feud crossing hook sits inside
  `$add_rivalry`, the single writer of `rivalry[]`.
- `core/common/on_actions/99_sandbox_core_on_actions.hsl`:
  `sandbox_feud_war_spirit()` on `on_monthly` (after the rival pass), on
  `on_declare_war` for both parties, and on `on_capitulation`; a new
  `on_peaceconference_ended` block. The two mods' generated
  `99_sandbox_on_actions.hsl` were edited by hand to match (that file is on the
  sync exclude list).
- `core/events/99_sandbox_alerts.hsl` (new): namespace `sandbox_rivals`,
  `sandbox_rivals.1` (Feud warning, two options) and `sandbox_rivals.2`
  (embargo notice). `core/tools/sync_core.py` grew an `events/` branch so a
  core-owned event file reaches both mods; before this the sync only walked
  `common/`.
- `localisation/english/99_sandbox_l_english.yml` in both mods: the idea name
  plus six event keys.

Deliberate deviations from the literal ticket text:

1. **The alert hook sits outside the monthly/drift branch.** `$add_rivalry`
   classifies a change as discrete (`|d| >= 10`) or monthly, and only the monthly
   branch carried band-crossing logs. A `+15` / `+25` jump straight from 60 to
   75 (a war declaration, `become_event_rival`) would have crossed the band
   silently, so the crossing test now runs before the branch split and both a
   monthly `+1` and a discrete jump fire the alert.
2. **The neighbour test is read from the target's side**
   (`is_neighbor_of(PREV)` inside `var:feud_alert_target:`) because
   `is_neighbor_of = var:x` has no vanilla precedent while
   `is_neighbor_of = PREV` does (vanilla `common/decisions/CZE.txt:1241`). The
   result lands back in the actor's own temp through `PREV`.
3. **The `+15` runs in the human's scope.** Reciprocate sets `rival_tag = FROM`
   and calls `add_rivalry_vs()` in the player's own scope; the first draft
   hopped into `FROM:`, which would have raised the AI's rivalry toward the
   player instead of the player's toward the AI.
4. **Effect signature.** HSL scripted effects take no arguments, so the slot
   travels in the temp `feud_alert_slot` rather than as a parameter. The first
   draft used `sandbox_feud_alert(_slot_)` and failed to compile
   (`Unexpected token Token('COLON', ':')` at the definition line).

Verification actually run:

- `compiler.py` for both mods (vanilla root and Rt56 workshop root): `EXIT=0`
  with 0 error lines in each log.
- Compiled output read back in `_sandbox`: the three spirit grant/revoke call
  sites in `99_sandbox_on_actions.txt`, the `on_peaceconference_ended` block,
  `sandbox_feud_alert` with `country_exists = var:feud_alert_target` and
  `is_neighbor_of = PREV`, `sandbox_feud_alert_reciprocate` with
  `set_temp_variable = { rival_tag = FROM }` and no scope hop,
  `sandbox_embargo_alert` gated on `is_sandbox_mode_on = yes`, and
  `events/99_sandbox_alerts.txt` with both events.
- `check_economic_posture.py`: `problems: 0` in both mods, so the 825-plan
  ADR-0007 invariant is untouched (ADR-0011's constraint).
- Asset names checked against vanilla: `GFX_idea_generic_war_preparation`
  (`interface/ideas.gfx:531`), `GFX_report_event_generic_sign_treaty1` and
  `...treaty2` (`interface/eventpictures.gfx:44,49`).
- GDD in both mods: `docs/gdd/Rivals System.md` (hooks list, a new "Feud stakes
  and threat alerts" telemetry section, the second-iteration bullets, three
  acceptance lines) and `docs/gdd/Economic Posture.md` (`ec_alert_embargo` in
  the telemetry list, the second-iteration bullet, one acceptance line).

Still open for the playtest:

- A real war against a `Feud` rival must log `rivals_feud_spirit_on`, and peace
  or a drop below 75 must log `rivals_feud_spirit_off`.
- The alert on a human country: one `rivals_alert_feud` line, event
  `sandbox_rivals.1`, and no second firing within 12 months.
- `ec_alert_embargo` plus `sandbox_rivals.2` on an AI embargo against a human,
  and nothing when the target is an AI.
- `error.log` cleanliness for the new idea and both events; not inferable from
  a compile.

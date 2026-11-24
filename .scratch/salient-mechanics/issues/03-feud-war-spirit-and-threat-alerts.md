# 03: Rivalry Feud war spirit and incoming threat alerts

Status: ready-for-agent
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

- [ ] No per-tag `targeted_modifier` ideas or 275-arm `add_ideas` dispatchers
      are added (ADR-0011).
- [ ] Entering a war against a `Feud` rival applies `sandbox_feud_war_spirit`;
      ending the war or dropping below `Feud` removes it on the next hook or
      monthly pass.
- [ ] Crossing upward to `Feud >= 75` against a human player fires the warning
      event for majors, neighbors, and the player's own rivals, skips distant
      unrelated minors, and respects the 12-month pair cooldown.
- [ ] Choosing the reciprocate option raises or seeds the player's rivalry
      toward the threatening AI without duplicating slots.
- [ ] An AI `Embargo` sent against a human player fires the embargo notification
      event once per send.
- [ ] Historical mode emits none of these spirits or events; both mods compile
      with a clean `error.log`.

## Out of scope

- `Press Casus Belli` and other clickable Rivalry levers (belong to ticket 05).
- The `incoming_threats[]` readout inside the Statecraft header (belongs to
  ticket 04).

# Avoid per-tag Honor plans and per-tag Feud ideas

Status: accepted

## Context

Two second-iteration goals appeared to call for new 275-tag generated tables:

1. Making `Dishonorable` and `Treacherous` leaders diplomatic pariahs suggested
   a fourth per-tag `ai_strategy` plan (`diplo_action_acceptance = -200` on
   non-aggression pacts, faction invites and guarantees), because Clausewitz
   requires `id = <TAG>` on `diplo_action_acceptance`.
2. Giving `Feud` (`rivalry >= 75`) combat and wargoal teeth was previously
   listed in `docs/gdd/Rivals System.md` ("Out of scope") as per-tag national
   spirits carrying `targeted_modifier = { tag = <TAG> attack_bonus_against =
   ... }`.

Adding a fourth per-tag `ai_strategy` tier would raise the universal plan count
from 825 (`275 x 3`, capped in ADR-0007) to 1,100 evaluated by every country on
every AI tick. Per-tag `targeted_modifier` ideas avoid the AI-plan tick cost,
but `add_ideas` and `remove_ideas` reject `var:rival_tag`, so swapping ideas on
band crossings would require generating and maintaining a 275-branch `if/elif`
dispatcher in scripted effects.

## Decision

Keep the generated per-tag footprint frozen at the existing 825 `ai_strategy`
plans:

- **Honor pariah and coalition-anchor effects** use scaled bilateral Opinion on
  the Honor traits (`-30/-60` and `+20/+40` in vanilla; `-60/-120` and
  `+40/+80` in Rt56), which feeds directly into the engine's diplomatic
  acceptance math, paired with country-level trait modifiers
  (`enemy_justify_war_goal_time`, `guarantee_cost`, `guarantee_tension`,
  `send_volunteers_tension`, `subjects_autonomy_gain`,
  `defensive_war_stability_factor`) and an immediate `-10` Honor charge on day
  one of manual wargoal justification against a friend.
- **Feud military and casus belli effects** use one country-level national
  spirit (`sandbox_feud_war_spirit`, active whenever at war with any current
  rival at `rivalry >= 75`) plus a player-facing `target_array = rivals`
  statecraft decision (`Press Casus Belli`, gated by `rivalry >= 75` and
  `can_PREV_get_wargoal_on_THIS()`).

## Considered Options

- **Fourth generated `ai_strategy` plan per tag for Dishonorable/Treacherous
  leaders (rejected).** Adds 275 universal plans beyond the ADR-0007 budget for
  acceptance behaviour that opinion scaling and trait modifiers already drive.
- **275 generated `targeted_modifier` ideas plus a 275-arm `add_ideas`
  dispatcher (rejected).** `justify_war_goal_time` is not valid inside
  `targeted_modifier` anyway, and a single `sandbox_feud_war_spirit` plus a
  `target_array = rivals` wargoal decision delivers the gameplay loop without a
  generated 275-tag idea file and effect dispatcher.

## Consequences

- `common/ai_strategy/99_sandbox_rivals_system.hsl` remains at 825 plans;
  `check_economic_posture.py` needs no fourth-tier baseline change.
- No per-tag idea generator is built; the stale `targeted_modifier` bullet in
  `docs/gdd/Rivals System.md` is superseded by this decision.
- `sandbox_feud_war_spirit` applies to all fronts while fighting at least one
  `Feud` rival, an accepted simplification over per-tag combat modifiers.

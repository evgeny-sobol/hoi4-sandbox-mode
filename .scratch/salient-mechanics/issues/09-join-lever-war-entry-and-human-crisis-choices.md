# 09: Join lever war entry on Ignition, Honor conflict check, and human crisis choices

Status: implemented (awaiting playtest verdict)
Type: task
Blocked by: 04, 07

## What to build

Make `Join lever` alignments bring allies into the scenario war on `Ignition`
without forming a focus-breaking pre-war faction, enforce `Honor` when a joiner
has conflicting promises to the victim, and let human third parties intervene on
either side of the crisis via `sandbox_statecraft`.

- **Pre-war alignment (`global.sandbox_joiners[]`)**:
  - Clear `global.sandbox_joiners[]` on startup and on every scenario repick.
  - When an invited AI accepts the peak join offer (`.4` across all six arcs in
    both mods), append `THIS` to `global.sandbox_joiners[]`, apply
    `scenario_ally` **bilaterally** between joiner and aggressor, grant mutual
    military access and a mutual non-aggression pact, and leave any old faction
    Honor-free. Still form **no** faction before war starts.
- **Call to arms at `Ignition`** (both `on_declare_war` ignition and the monthly
  ongoing-war sweep, whichever fires first for the active arc):
  - Determine the scenario aggressor and the opposing scenario target(s) now at
    war with the aggressor, and send each live, non-capitulated country in
    `global.sandbox_joiners[]` (not already at war with either side) a
    call-to-arms `country_event`:
    - **Honor the alignment (`add_to_war`)**: enters the war on the aggressor's
      side against the scenario enemy. If that enemy is currently a **friend**
      (`$is_friend_of`: ally, guaranteed by joiner, or NAP partner) of the
      joiner, apply the standard betrayal charge (`-50` for breaking a NAP,
      `-40` for attacking a guaranteed country; AI joiners with
      `is_honored_leader()` weight this option at `0` when the enemy is their
      friend). If not a friend, grant `$add_honor(+10, honor_join_scenario_call)`.
      Log `sc_join_call_accept`.
    - **Stand aside**: stay out of the war, strip `scenario_ally` in both
      directions, pay `$add_honor(-15, honor_shirk_scenario_pact)`, and log
      `sc_join_call_shirk`.
- **Human third-party intervention in `sandbox_statecraft` (`is_ai = no`)**:
  - While `global.sandbox_scenario_phase` is `1` (`crises`) or `2` (`peak`) and
    the human country is neither the aggressor nor a declared target (ADR-0009
    unchanged):
    - `Align with Revisionist Camp`: available if not at war with the aggressor,
      not enemy ideology with the aggressor, not already in `sandbox_joiners[]`,
      and not guaranteeing any `sandbox_targets[]`; costs `50 PP` and enrolls
      the human in `global.sandbox_joiners[]` with the same bilateral access,
      NAP, and `scenario_ally` terms (receiving the same `Ignition` call-to-arms
      event when war starts).
    - `Guarantee Crisis Target` (`target_array = global.sandbox_targets`):
      available if `FROM` exists, human is not in `sandbox_joiners[]`, and not
      already guaranteeing or at war with `FROM`; costs `25 PP` and calls
      `give_guarantee(FROM)` (earning the standard `+15 Honor` when honored).
- Sync core, compile both mods, and update the Scenarios GDD chapter in both
  mods.

## Acceptance criteria

- [ ] Accepting a peak join offer still creates no faction prior to `Ignition`,
      preserving `is_in_faction = no` focuses on GER, ITA, and JAP.
- [ ] On `Ignition` (whether triggered by aggressor declaration, target
      declaration, or the monthly war sweep), every live `sandbox_joiners[]`
      member receives the call-to-arms event and, on acceptance, actually joins
      the war via `add_to_war`.
- [ ] A joiner bound by a NAP or guarantee to the scenario victim pays `-50` /
      `-40` Honor if it joins the attack, whereas an `Honorable` / `Righteous`
      AI joiner refuses to betray its friend and takes the `-15` shirk path
      instead; a joiner with no conflicting promise gains `+10` Honor.
- [ ] A human third party sees both `Align with Revisionist Camp` and
      `Guarantee Crisis Target` during phases 1-2, and picking one locks out the
      other for the remainder of that arc.
- [ ] Repicking an arc clears `global.sandbox_joiners[]` so old joiners are
      never pulled into a later arc's war.
- [ ] Both mods pass core sync and compile cleanly with zero `error.log` lines.

## Out of scope

- Allowing a human country to be rolled as a random scenario aggressor
  (prohibited by ADR-0009).

## Comments

### Implementation (2026-11-25)

Commits: core `213da9c`, `_sandbox` and `_sandbox-r56` follow in this session.
Both mods pin core at `213da9c`; nothing pushed.

Files changed (the same set in both mods except the per-mod catalogs):

- `sandbox-mod-core`: `common/macros.hml` (`$sandbox_mutual_nap`,
  `$sandbox_joiner_enroll`), `common/scripted_effects/99_sandbox_join_calls.hsl`
  (new - broadcast, send, accept, shirk, the two statecraft effects),
  `common/scripted_effects/99_sandbox_engine.hsl` (broadcast on both ignition
  paths), `common/scripted_effects/99_sandbox_scripted_effects.hsl` (the ledger
  seeds), `common/scripted_triggers/99_sandbox_engine_triggers.hsl` (third-party
  gate, lever gates, the `ai_chance` Honor rule),
  `common/decisions/99_sandbox_statecraft.hsl` (the two crisis decisions),
  `events/99_sandbox_join.hsl` (new - `sandbox_join.1`), `tools/sync_core.py`
  and `.scratch/scripts/check_join_lever.py` (new guard).
- `_sandbox` / `_sandbox-r56`: all six `events/99_sandbox_scenario_*.hsl` (the
  `.4` accept option now calls `$sandbox_joiner_enroll`),
  `common/scripted_effects/99_sandbox_scenarios.hsl` (the two `sandbox_joiners[]`
  clears), `localisation/english/99_sandbox_l_english.yml`,
  `docs/gdd/Scenarios.md`.

Decisions worth keeping:

1. **`global.` is not a country argument.** `tag = global.x` compiles and is
   the one form vanilla uses, but it is a tag comparison; `has_war_with =
   global.x`, `has_guaranteed = global.x` and friends need `var:global.x`
   (`events/BBA_Ethiopia.txt:3497`). The trigger file states this, and every
   runtime tag there now goes through `var:`.
2. **The call to arms is fired from the aggressor's own scope.** Both ignition
   paths run in different scopes (a declaration runs in the declarer, which may
   be the target), so `sandbox_join_call_broadcast()` re-enters
   `var:global.sandbox_aggressor` before sending. That also re-reads the ledger
   instead of trusting a caller, and guards `country_exists` first.
3. **`add_to_war` takes keywords, not runtime tags.** `enemy = var:x` has no
   precedent in vanilla or Rt56. The join therefore hops into the victim
   (`var:join_enemy:`) and calls `add_to_war` from there, where `PREV` is the
   joiner and `FROM` is still the event's sender - both are scope keywords.
4. **The Honor direction is easy to invert.** With the victim as `PREV` and the
   joiner as `THIS`, the guarantee leg is `has_guaranteed(PREV)` ("we promised
   them"). `is_guaranteed_by(PREV)` there would price the victim's promise to us,
   and breaking that is no betrayal at all. Both spellings compile.
5. **Alliance betrayal is priced at the pact tier (`-50`).** The ticket names
   the NAP (`-50`) and the guarantee (`-40`) only; a faction ally is the
   strictest promise of the three and shares the NAP constant
   (`$break_non_aggression_pact_with`).
6. **`honor_answered_call` is stamped before the join.** `on_join_allies` pays
   `+10` for entering someone's war; without the stamp a clean join would earn
   `+20` and a betrayal would be softened by it. The same ledger is what the
   guarantee path already uses for "once per war".
7. **The lock-out ledger stores an arc id, not a boolean.** `sandbox_crisis_arc`
   never needs a per-arc reset sweep: an id from a repicked arc simply stops
   matching `global.sandbox_scenario`. `sandbox_crisis_side` distinguishes the
   two levers so a guarantee only blocks the alignment, and the other threatened
   country of the same arc can still be guaranteed.
8. **Both crisis decisions are `fire_only_once(no)`.** Aligning is a one-shot
   act in practice (the ledger greys it out), and the guarantee menu is
   per-target.
9. **The enrolment macro owns the dedup.** Both entry points (the AI `.4`
   accept option and the human alignment) call `$sandbox_joiner_enroll`, so a
   country can never appear twice in the ledger.

Unproven, needs a sandbox run:

- That the call to arms reaches a joiner on both ignition paths, and that
  `add_to_war` from inside the victim's scope actually pulls it into the whole
  war rather than only that front.
- That `is_honored_leader` + `sandbox_join_call_betrays_friend` produce
  `factor(0)` on acceptance in the AI's own evaluation (the trigger reads ROOT,
  the event's owner, which is the joiner).
- That both crisis decisions appear at phases 1-2 and grey each other out as the
  ledger intends, including the second guarantee of the same arc.
- That the `var:global.sandbox_aggressor` hop in the trigger file behaves for
  `has_enemy_ideology_with_PREV` and `any_guaranteed_country`.

Guards: `check_join_lever` (new), `check_if_else`, `check_peak_coverage`,
`check_pick_gate`, `check_repick_gate`, `check_peak_timeout_detail`,
`check_economic_posture`, `check_focus_splices`, `check_derail_arms` - all clean.
Both mods compile; r56 reports `ERRORS: 256`, all pre-existing `Vanilla source
not found` / `Block path segment` noise. l10n kept its BOM and LF in both mods.

Note: `sync_core.py` still overwrites each mod's `AGENTS.md` with core's copy
(the `handoff-05` false drift). Both were reverted before committing.

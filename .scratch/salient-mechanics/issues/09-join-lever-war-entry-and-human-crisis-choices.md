# 09: Join lever war entry on Ignition, Honor conflict check, and human crisis choices

Status: ready-for-agent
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

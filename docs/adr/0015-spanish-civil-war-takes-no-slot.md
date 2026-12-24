# The Spanish Civil War does not take the civil-war slot

Status: accepted, amended by ADR-0016

## Context

ADR-0012 exempted the Spanish Civil War from the AI civil-war cap and cooldown
but kept it in `sandbox_civil_war_count`, so it occupied the only slot for as
long as it ran.

Spain's war is long. In a vanilla session (2026-12-20) fighting lasted from
July 1936 to May 1941, and from then until the session ended in January 1943 the
count never returned to 0. No capped fuse got a turn: `POL_peasants_strike` was
deferred 315 times and `MEX_mission_cedillos_rebellion` 270 times, once a week.

## Decision

The Spanish Civil War is a mandatory war, so it does not use up the slot meant
for optional ones.

- A country whose original tag is `SPR` is not counted. That covers both sides,
  every rebel tag and a later civil war in Spain, whether the AI or a human runs
  it.
- While it runs, the AI may start one event/mission civil war beside it, and its
  end rolls no cooldown.
- Focus ignitions (ADR-0006) and wars a live arc requires still take the slot.
- Nothing delays Spain: that part of ADR-0012 stands.
- Civil-war backing of the Spanish sides does not change.

This reverses two things in ADR-0012: the paragraph "It still counts in
`sandbox_civil_war_count` once it starts ...", and the rejected option "Exempt
Spain and do not count it".

## Trade-off

ADR-0012 rejected this because a second long war beside Spain brings back the
pile-up the cap exists to prevent. That cost is now accepted: one more AI war
may run beside Spain. Keeping Spain in the count costs more, because it locks
out the optional civil wars for years of a session.

## Consequences

- `update_sandbox_civil_war_count()` skips `SPR`. The cooldown follows from the
  count and needs no condition of its own.
- `cw_declare` and `cw_end` are still logged for Spain, with the same number on
  both sides of the arrow. Spain no longer writes a `cw_count` line, so
  `cw_event` is what marks the start of its war.
- A save made while Spain held the slot: the first recount after loading leaves
  Spain out. If Spain was the only war counted, the count drops from 1 to 0 and
  one cooldown is rolled. Accepted.

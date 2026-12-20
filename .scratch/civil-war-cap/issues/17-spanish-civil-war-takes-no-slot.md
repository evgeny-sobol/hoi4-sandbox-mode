# 17 - The Spanish Civil War does not take the slot (both mods)

Status: ready-for-agent
Type: task
Blocked by: none

## What to build

A civil war in Spain no longer counts toward the civil-war cap. While it runs,
the AI may still start one event/mission civil war, and its end starts no
cooldown.

Decided by the user on 2026-12-20: the Spanish Civil War is a mandatory war, so
it must not use up the slot meant for optional ones. This reverses one part of
ADR-0012, which exempted Spain from the cap but kept it in the count. The other
part stands: nothing ever delays Spain.

Evidence, vanilla session of 2026-12-20. Fighting in Spain lasted from July 1936
to May 1941. The count never returned to 0 from then until the session ended in
January 1943, so no capped fuse got a turn: `POL_peasants_strike` was deferred
315 times and `MEX_mission_cedillos_rebellion` 270 times, once a week.

Scope of the rule:

- It goes by original tag `SPR`, so it covers both sides, every rebel tag, and a
  later civil war in Spain.
- It holds whether Spain is run by the AI or by a human.
- Focus ignitions and wars a live arc requires still take the slot.
- Civil-war backing of the Spanish sides does not change.

## Acceptance criteria

- [ ] With only a Spanish civil war running, the count is 0 and the cap is not reached.
- [ ] With Spain and one other civil war running, the count is 1 and the cap is reached.
- [ ] The end of the Spanish war rolls no cooldown. The end of the last counted war still does, even while Spain fights on.
- [ ] The start and end of the Spanish war stay readable in `game.log` (`cw_event`, `cw_declare`, `cw_end`), with an unchanged count in the arrow.
- [ ] Majors still back the Spanish sides.
- [ ] A new ADR in each mod records the decision and its reason, and ADR-0012 points to it as superseded in part.
- [ ] `CONTEXT.md` and `docs/gdd/Civil Wars.md` of both mods no longer say that Spain occupies the slot, and the acceptance items match the new count.
- [ ] Core is in sync in both mods, and both compile with zero errors.

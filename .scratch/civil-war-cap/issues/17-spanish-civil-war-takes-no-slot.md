# 17 - The Spanish Civil War does not take the slot (both mods)

Status: resolved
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

- [x] With only a Spanish civil war running, the count is 0 and the cap is not reached.
- [x] With Spain and one other civil war running, the count is 1 and the cap is reached.
- [x] The end of the Spanish war rolls no cooldown. The end of the last counted war still does, even while Spain fights on.
- [x] The start and end of the Spanish war stay readable in `game.log` (`cw_event`, `cw_declare`, `cw_end`), with an unchanged count in the arrow.
- [x] Majors still back the Spanish sides.
- [x] A new ADR in each mod records the decision and its reason, and ADR-0012 points to it as superseded in part.
- [x] `CONTEXT.md` and `docs/gdd/Civil Wars.md` of both mods no longer say that Spain occupies the slot, and the acceptance items match the new count.
- [x] Core is in sync in both mods, and both compile with zero errors.

## Answer

Resolved in both mods (ADR-0015).

- Core: `update_sandbox_civil_war_count()` skips `original_tag = SPR`. The
  cooldown follows from the count; no second condition was needed.
- Docs: new ADR-0015, ADR-0012 marked superseded in part, `CONTEXT.md` and
  `docs/gdd/Civil Wars.md` updated, `National Focuses.md` (shared) and its RU
  copy no longer justify the uncapped roots by Spain holding the slot.
- Acceptance items: "After Spain, one more war may start" was rewritten and
  unticked; vanilla's ticked "no `cw_declare` while capped" item was unticked,
  because `cap` now leaves Spain out.

Checked on the compiled scripts: only the count function differs, both mods
compile with zero errors and are in sync with core. Every side of the Spanish
war has original tag `SPR` (`SPA` to `SPD` are tag aliases of it). Backing
walks `has_civil_war()` and reads neither the count nor `seen[]`.

Not seen in game: the criteria are ticked as far as the compiled script shows.

A save made while Spain held the slot: the first recount after loading leaves
Spain out, so a count of 1 drops to 0 and one cooldown is rolled. Accepted,
no code.

# 18 - A protracted civil war frees the slot (both mods)

Status: ready-for-agent
Type: task
Blocked by: none

## What to build

A civil war that has occupied the slot of the civil-war cap for 12 months
becomes a protracted civil war and no longer counts. The war runs on; only the
slot frees, so a waiting event/mission ignition can start beside it once the
cooldown ends.

Decided by the user on 2026-12-21 and recorded in ADR-0016 of each mod. It
amends ADR-0006 and ADR-0015 (and ADR-0014 in `_sandbox-r56`): a focus ignition
or a war the live arc requires occupies the slot only until it becomes
protracted. The docs are already written: `CONTEXT.md` ("Protracted civil war",
"Civil-war cap") and `docs/gdd/Civil Wars.md` ("Protracted civil war", the
counter, the exemptions, the cooldown, the log table, the acceptance checklist).
Read them before changing code.

Evidence, vanilla session run to July 1940. The Hungarian focus ignition
`wuw_HUN_reviving_the_spirit_of_1848` started on 1937-10-27 and still ran when
the session ended, so it held the slot for almost three years. No capped fuse
got a turn: `MEX_mission_cedillos_rebellion` and `CHL_nacista_coup_attempt`
were deferred 219 times each, the Estonian Vaps missions about 200 times,
`POL_peasants_strike` 173 times and the Persian fuse 134 times.

Scope of the rule:

- It covers every counted war, whatever started it: a focus ignition, an
  event/mission ignition, a war the live arc requires, a war a human runs.
  Spain is never counted (ADR-0015), so it never gets a `cw_protracted` line.
- The clock is per original tag. It starts at the first recount that sees the
  war and is cleared once that tag has no civil war, so a later war of the same
  country gets its own 12 months.
- 12 months, hard-coded. Not a game rule, and not tied to an arc's
  `civil_war_max_months`.
- If the count drops to 0 this way, the usual cooldown is rolled.
- Nothing else about the war changes: civil-war backing goes on, and the arc
  derail keeps its own month count.
- The counter still records no origin of a war (ADR-0006).

## Acceptance criteria

- [ ] A counted civil war stops counting 12 months after the first recount that saw it, while the war goes on.
- [ ] That moment writes one `cw_protracted` line for the tag, then a `cw_count` line with the drop.
- [ ] When the count drops to 0 this way, `cool=` shows a fresh cooldown roll; a count that drops to 1 rolls none.
- [ ] After the cooldown, a capped AI event/mission ignition may start beside the protracted war, and the cap holds the next one as usual.
- [ ] A war that ends and a later civil war of the same original tag get separate clocks: the later war counts again for its own 12 months.
- [ ] The rule applies the same way to a focus ignition, an event/mission ignition, a war the live arc requires and a human's war; the Spanish Civil War is untouched.
- [ ] A save loaded while a war runs gives that war a full 12 months from the first recount after loading, with no error and no immediate `cw_protracted`.
- [ ] Civil-war backing of a protracted war's sides does not change.
- [ ] `docs/gdd/Civil Wars.md` "Implementation notes" name where the start months are kept and how they are cleared, in both mods.
- [ ] Core is in sync in both mods, and both compile with zero errors.

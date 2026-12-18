# 11 - A Soviet focus ignition does not wait for the slot (r56)

Status: ready-for-agent
Type: task
Blocked by: none

## What to build

In `_sandbox-r56`, once the AI Soviet Union completes `SOV_the_hands_do`,
`SOV_left_opposition_coup` or `SOV_coup_detat`, its civil war starts regardless
of the civil-war cap and the civil-war cooldown. This always applies, whichever
arc is live, because ADR-0006 exempts every focus ignition.

This closes the known gap from ticket 05 and replaces its "the r56 NSB overlay
is unchanged" criterion. The overlay was kept because two callers share the
war-starter events: the focuses, and the daily `on_daily_SOV` roll (opposition
in power, paranoia above 89, 20 percent a day), which Rt56 opens to the AI. The
completed focus tells the two apart:

- focus completed: focus ignition, exempt;
- no such focus completed: event/mission ignition, waits for the slot as today.

The weekly Soviet retry lives in core and defers on the same block, so it needs
the same distinction. `_sandbox` carries no overlay on these events, and its
behavior must not regress.

Evidence, Rt56 session of 2026-12-18: SOV completed `SOV_the_hands_do` on
1938-09-04, then logged `cw_defer NSB_Soviet_fascist_civil_war.001` for 93
weeks, until the session ended.

This also unblocks arc 19 (`romanov_russia`). Its path needs
`SOV_consolidate_power`, which needs `SOV_the_hands_do` completed and the Soviet
civil war over.

## Acceptance criteria

- [ ] Each of the three focuses starts its war while the cap is reached, and while the cooldown runs.
- [ ] A war from the daily roll, with none of the three focuses completed, still waits for the slot.
- [ ] No weekly `cw_defer` line appears for a Soviet war whose focus is completed.
- [ ] The war starts once: the focus and the weekly retry do not both fire it.
- [ ] The running war is counted in the slot.
- [ ] `docs/gdd/Civil Wars.md` and `docs/gdd/Road to 56.md` no longer say that the focus ignition stays capped in Rt56.
- [ ] Both mods compile with zero errors, and core is in sync in both.

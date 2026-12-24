# 11 - A Soviet focus ignition does not wait for the slot (r56)

Status: resolved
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

- [x] Each of the three focuses starts its war while the cap is reached, and while the cooldown runs.
- [x] A war from the daily roll, with none of the three focuses completed, still waits for the slot.
- [x] No weekly `cw_defer` line appears for a Soviet war whose focus is completed.
- [x] The war starts once: the focus and the weekly retry do not both fire it.
- [x] The running war is counted in the slot.
- [x] `docs/gdd/Civil Wars.md` and `docs/gdd/Road to 56.md` no longer say that the focus ignition stays capped in Rt56.
- [x] Both mods compile with zero errors, and core is in sync in both.

## Answer

Each Soviet war-starter event in `_sandbox-r56` now passes when its own ignition
focus is completed, capped or not. The weekly retry in core no longer defers for
a completed focus. Both routes check `SOV_soviet_civil_war`, so the war starts
once.

Two things differ from the ticket text:

- "The daily roll waits for the slot as today" was not true. The roll sets
  `SOV_civil_war_triggered_flag` before it fires, and that flag stops the next
  roll and the ignition focuses. A capped war was therefore lost, not deferred.
  The retry now fires `NSB_soviet_civil_war_common.003` again once the slot is
  free, and logs `cw_defer` until then.
- The exiles' war is also exempt from the roll's wait while arc 19 is live,
  under the rule of ticket 10 (`sandbox_arc_requires_soviet_war()`, ADR-0014).

In `_sandbox` the events still carry no overlay, and the roll branch is idle
because vanilla rolls for a human only.

Checked statically (compile, emitted script, fuse guard, core sync). Not yet
seen in a game session.

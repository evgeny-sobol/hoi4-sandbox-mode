# 12 - The American civil war of the fascist branch is not lost (both mods)

Status: resolved
Type: task
Blocked by: none

## What to build

In `_sandbox` and `_sandbox-r56`, the civil war that follows
`USA_ally_with_the_silver_shirts` / `USA_voter_registration_act` starts
regardless of the civil-war cap and the civil-war cooldown.

Today the ignition overlay on `mtg_usa_civil_war_democrats.20` discards the
event when the slot is taken or the cooldown runs. Nothing queues it again, so
the war is lost for good. The overlay comment and the GDD call the event an MTTH
event that is not focus-queued. That is wrong:

- `.20` is triggered only, and only `.2` queues it, 180 or 280 days later.
- `.2` is fired by the two focuses, or by the MTTH event `.32`.
- `.32` needs the flag that `.1` sets, and only the two focuses fire `.1`.

So every route starts from one of the two focuses. The war is a focus ignition
and ADR-0006 exempts it.

The fascist America arc depends on this war for its regime change. That arc is
still `draft`, but the AI can take the focuses without it.

## Acceptance criteria

- [x] In both mods, `mtg_usa_civil_war_democrats.20` fires while the cap is reached, and while the cooldown runs.
- [x] The event still writes a `cw_event` line, so an acceptance run can see it.
- [x] The running war is counted in the slot.
- [x] `docs/gdd/Civil Wars.md` in both mods lists the event as focus-queued, not among the gated event families.
- [x] The civil-war fuse guard reports no new finding for this event in either mod.
- [x] Both mods compile with zero errors.

## Answer

The overlay on `mtg_usa_civil_war_democrats.20` no longer has a trigger gate in
either mod; it only logs `cw_event`. The GDD of both mods lists the event with
the focus-queued ignitions.

Checked statically (compile, emitted script, fuse guard). Not yet seen in a game
session.

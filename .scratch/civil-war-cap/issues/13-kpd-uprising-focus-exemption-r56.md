# 13 - The KPD uprising focus does not wait for the slot (r56)

Status: resolved
Type: task
Blocked by: none

## What to build

In `_sandbox-r56`, when the AI completes `GER_shake_off_the_fascist_yoke`, the
KPD uprising (`new_ger.29`) starts regardless of the civil-war cap and the
civil-war cooldown.

Only this focus fires `new_ger.29`, so it is a focus ignition and ADR-0006
exempts it. Today the ignition overlay discards the event for a capped AI, and
nothing queues it again. The focus is available only while Germany is already in
a civil war, and that war itself holds the slot. So the AI always loses the
uprising, not just sometimes.

The focus also carries neither the ignition weight nor a `cw_ignition` line.

## Acceptance criteria

- [x] `new_ger.29` fires for an AI Germany while its own civil war holds the slot.
- [x] The event still writes a `cw_event` line, and the focus writes `cw_ignition`.
- [x] The focus carries the same ignition weight as the other ignition focuses.
- [x] The other German fuses stay gated as before.
- [x] The GDD no longer lists `new_ger.29` among the gated events.
- [x] The mod compiles with zero errors, and the civil-war fuse guard reports nothing new.

## Answer

`new_ger.29` no longer has a trigger gate in `_sandbox-r56`; it only logs
`cw_event`. `GER_shake_off_the_fascist_yoke` carries the ignition weight (0.25)
and logs `cw_ignition`. Both GDD files list the event as focus-queued.

Checked statically (compile, emitted script, fuse guard). Not yet seen in a game
session.

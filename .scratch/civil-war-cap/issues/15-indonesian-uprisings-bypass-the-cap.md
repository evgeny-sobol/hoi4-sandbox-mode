# 15 - Indonesian uprisings bypass the cap (both mods)

Status: ready-for-agent
Type: bug
Blocked by: none

## Problem

Both mods. A communist Indonesia lights civil wars abroad with the decision
`INS_launch_revolution`: it costs 100 political power, marks the target with
`INS_has_already_done_revolution` and queues `INS_communist_events.1` in the
target. Option a of that event holds the `start_civil_war`.

The ignition overlay gates `INS_communist_events.4` instead. That event is only
the notice to the target's overlord. So the war is never held back, and a capped
overlord never hears of it. The fuse audit (ticket 09) named `.4` by mistake,
and the GDD repeats it.

Evidence, vanilla session of 2026-12-20. Three AI wars started over the cap with
no `cw_event` or `cw_ignition` line. The autosave carries the Indonesian flag on
all three targets:

| Date       | Target | Count |
|------------|--------|-------|
| 1940-12-12 | AST    | 2->3  |
| 1941-05-14 | PHI    | 1->2  |
| 1942-04-24 | MAL    | 1->2  |

## What to build

An AI Indonesia does not take `INS_launch_revolution` while the cap is reached
or the cooldown runs, and takes it once the slot is free (Pattern D: zero AI
weight on the decision). The gate sits on the decision, not on the event: a
discarded event would cost Indonesia the political power and use up the target
for good. Who plays the target does not matter; a human Indonesia is never held
back.

The steps before the launch (`INS_instigate_in_country`, militias, propaganda)
stay free, because they start no war.

## Acceptance criteria

- [ ] In both mods an AI Indonesia does not launch a revolution while capped, and does so after the slot frees.
- [ ] `INS_communist_events.4` is no longer gated.
- [ ] The war writes a `cw_event INS_communist_events.1` line.
- [ ] A human Indonesia can launch a revolution at any time.
- [ ] Both `docs/gdd/Civil Wars.md` name the decision as the gated fuse, not `.4`.
- [ ] Both mods compile with zero errors, and the civil-war fuse guard reports nothing new.

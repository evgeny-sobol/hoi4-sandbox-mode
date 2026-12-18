# 10 - A civil war the live arc requires ignores the cap (r56 arc 18)

Status: ready-for-human
Type: task
Blocked by: none

## What to build

When the live arc cannot advance without a civil war in its aggressor, that
civil war starts regardless of the civil-war cap and the civil-war cooldown.
The first user is arc 18 (`last_conspiracy`, GER) in `_sandbox-r56`.

Today the arc blocks itself. Both follow-up focuses of
`GER_die_letzte_verschwoerung` need the flag that `new_ger.1` sets, and
`new_ger.1` is that civil war. The ignition overlay zeroes the AI weight of the
three Valkyrie decisions that queue it (`GER_sideline_goerdeler_decision`,
`GER_unite_the_right_decision`, `GER_the_center_reforged_decision`) and also
discards the event itself.

Evidence, Rt56 session of 2026-12-18 (player ETH): GER completed
`GER_die_letzte_verschwoerung` on 1936-03-11. The cooldown ran until the
Spanish Civil War took the slot in July 1936, and the slot was never free again
before the session ended. The arc derailed with `no_regime_change` on
1938-07-01.

Decisions already made:

- The exemption is per arc and per civil-war fuse, not per country. Every other
  event/mission ignition of the aggressor still waits for the slot.
- It holds only while that arc is live and THIS is its driving aggressor. The
  trigger that also matches declared targets is too wide.
- The war still occupies the slot once it runs, like a focus ignition
  (ADR-0006).
- Arc numbers differ between the mods, so shared core code must not hardcode
  one.

The audit of all arc specs in both mods found two more arcs that run into a
capped fuse. Tickets 11 and 12 cover them.

## Acceptance criteria

- [x] With arc 18 live, the AI weight of the three decisions is not zeroed by the cap or the cooldown, and `new_ger.1` fires while either is active.
- [x] With any other arc live, or after arc 18 has ended, all four are gated as before.
- [x] Other German event/mission ignitions stay gated while arc 18 is live.
- [x] The running war is counted in the slot (`cw_count` rises).
- [x] The rule is recorded in an ADR, and `docs/gdd/Civil Wars.md` describes the exemption next to the focus and Spanish ones, with the telemetry to expect (`cw` above `cap` after `cw_event new_ger.1`).
- [x] Every edited mod compiles with zero errors, and core is in sync in both mods.
- [ ] A session pinned to arc 18 shows `cw_event new_ger.1` while the slot is taken or the cooldown runs.

## Answer

The live arc's required war now passes the gate in `_sandbox-r56`. A per-mod
trigger, `sandbox_arc_requires_valkyrie_war()`, holds while arc 18 is live and
THIS is its driving aggressor. The three Valkyrie decisions and `new_ger.1` read
it; no other German fuse does. Recorded in r56 ADR-0014 and the GDD section
"Live-arc exemption".

Checked statically: both mods compile with zero errors, the emitted script holds
the expected conditions, the fuse guard reports nothing new, core is in sync.

Left for a human: the session pinned to arc 18 (last criterion).

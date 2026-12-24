# The Spanish Civil War is exempt from the AI civil-war cap

Status: accepted, superseded in part by ADR-0015

## Context

The AI civil-war cap (1 event/mission war at a time) and the 0-12 month
cooldown were written against the alt-history pile-up: Cedillo, the Vaps,
veterans' revolts and the like, all firing in the same 1936-37 window.
`docs/gdd/Civil Wars.md` put Spain under the same rule: "It is **not** exempt
from the cap ... When the cap is reached, AI Spain waits". The plot missions
`SPA_military_plot_nationalists` / `SPR_military_plot_republicans` sat in the
shared weekly delay loop and behind an `activation` gate, `spain.1` / `spain.10`
behind a trigger gate, and the wait was logged as `cw_defer spain`.

The Spanish Civil War is not an alt-history fuse. It is the scripted 1936
anchor that half the vanilla and Rt56 content of the late 1930s reacts to
(intervention, volunteers, "lessons from the Spanish Civil War", the
Italian and German doctrine branches), and the world reads wrong without it.

A Rt56 session played as France on 0.5.3 (2026-12-11) showed what the gate
does in practice. AI Spain logged `cw_defer spain` from 1936-01-04 to
1937-01-24, with a gap from June to mid-August 1936. The session-start
cooldown held it until May, and each of those 15 weeks pushed the
`SPA_military_plot_nationalists` timeout back 8 days (about four months), so
the plot had not come due while the slot stood free in the summer. From
1936-08-12 the Australian veterans' revolt held the slot, and from October the
Mandate of Palestine collapse. The war then started anyway, at
`cw=2 cap=1`, through `lar_spain.2` from a route the gate did not cover
(`SPR_disband_the_army_mission` or the `SPR_disband_the_army` focus).
`lar_spain.2` has four routes in, so the gate was both harmful (half a year
late) and leaky.

## Decision

The Spanish Civil War is exempt from the cap and from the cooldown, for the AI
as well as for a human Spain, the same way a focus ignition is (ADR-0006). It
fires on its vanilla schedule through whichever route vanilla or Rt56 takes.

It still counts in `sandbox_civil_war_count` once it starts: it occupies the
slot, so new AI event/mission ignitions wait while it runs and through the
cooldown after it ends. The counter needs no change, since it already counts
SPR and its rebel tags as one `original_tag`.

- The plot missions leave `sandbox_delay_capped_cw_missions()` (core).
- `common/decisions/SPR.include` (the `activation` gate) is gone.
- `events/Spain.include` keeps only the `cw_event spain.1` / `spain.10` logs;
  the trigger gate is gone. `events/LAR_Spain.include` keeps its
  `cw_event lar_spain.2` log.
- `sandbox_log_waiting_cw_fuses()` no longer logs `cw_defer spain`.

## Considered Options

- **Keep Spain under the cap and close the leaks (rejected).** It would add
  `SPR_disband_the_army_mission` to the delay loop and tag the
  `SPR_disband_the_army` focus. The gate would then hold, and that is the
  problem: the anchor war would still slide by up to a year whenever an
  alt-history fuse or the cooldown gets there first.
- **Reserve a slot for Spain (rejected).** With a cap of 1, a reserved slot
  means no other AI event/mission war at all until Spain starts, and longer if
  Spain's own conditions are late. It also needs a "reserved" state the
  counter does not keep.
- **Exempt Spain and do not count it (rejected).** Spain is a long, large war
  that draws in the majors. Letting another alt-history war start beside it
  brings back the pile-up the cap exists to prevent.

## Consequences

- AI Spain is never delayed. `cw_defer spain` and `cw_defer` for the two plot
  missions no longer appear in `game.log`.
- `cw_count` can rise above `cap` when Spain starts while another war already
  holds the slot (`cw=2 cap=1`). That is expected, as it is for a focus
  ignition; the line to read is the `cw_event spain.1` / `spain.10` /
  `lar_spain.2` just before it.
- While Spain runs, other AI event/mission ignitions wait. When it ends, the
  usual cooldown starts.
- `docs/gdd/Civil Wars.md` gains a "Spanish Civil War exemption" section, and
  the old "not exempt" paragraph, the Spain coverage entry, the Pattern A
  example and the Spain acceptance items change with it. The "reserve a slot
  for Spain" open question is closed by this record.

# 58 - Second American Civil War is not counted

Status: needs-triage
Type: bug
Blocked by: none

## Problem

The uprising against a left-leaning USA (`mtg_usa_civil_war_fascists.*`,
`events/MTG_USA.txt`) is a civil war in the story, but an ordinary war in the
script. `mtg_usa_civil_war_fascists.21` gives the CSA its states and runs
`declare_war_on = { target = USA type = annex_everything }`, with no
`start_civil_war` and no `add_civil_war_target`. CSA and USA are static tags, so
our scripts see no `has_civil_war()`: the war takes no slot, writes no `cw_`
line and gets no backing. The neutral bloc USB is formed by the same chain
(`.22`). Vanilla has the same `declare_war_on` in the same file.

`docs/gdd/Civil Wars.md` (both mods) names "USA and CSA" as an example of two
sides that share an original tag. That does not hold for this chain.

Evidence, Rt56 session of 2026-12-22 (run to 1940-07-01):

| Date       | Line                                                                      |
|------------|---------------------------------------------------------------------------|
| 1937-12-15 | first lines of CSA and USB (`tyranny_election ... t=0`)                   |
| 1937-12-17 | `USA rivals_war_support_attacked other=CSA`                               |
| 1937-12-17 | `error.log`: `MTG_USA.txt:527`, inside `.21`, right after the declaration |
| 1938-02-14 | `HUN cw_count 1->0`; the USA war is still running                         |
| 1938-06-05 | `MPL cw_event mandate_palestine.510 cw=0 cap=0`                           |
| 1938-10-14 | `USA cw_ignition USA_union_representation_act`, ten months into the war   |
| 1939-07-23 | `USA rivals_clear_annex other=CSA`                                        |

Effects:

- The war ran for 19 months without a slot, so the Palestine collapse, an
  event ignition, started beside it.
- No major backed any side.
- The log does not show the start or the end of the war as a civil war.

## Which focus starts it

`.2` queues `.20` after 200 days, and `.20` queues `.21` after 3 days. Counted
back from 1937-12-17, `.2` ran about 1937-05-28 (derived, not logged). `.2` is
reached from:

- the focus `USA_full_desegregation` or `USA_union_representation_act` (the
  latter fires `.1` first when `.1` has not run yet);
- `.1` option b, 90 days later;
- the hidden event `.32`, when communism is over 30%.

`USA_union_representation_act` completed only on 1938-10-14, so the chain most
likely began with `USA_full_desegregation` (an inference). That focus has no
`cw_ignition` line; `USA_union_representation_act` has one.

## What to build

To be decided with the user. Options to bring:

- Log only: a `cw_ignition` line on `USA_full_desegregation` and a `cw_event`
  line at `.21`. The counter does not change.
- Count it: CSA, USB and USA as one war that takes one slot. The focus ignition
  stays exempt from the cap; the slot then defers event and mission ignitions.
- Count it and back it: also let majors back a side. Check first how the pair
  rule of ADR-0018 copes with three static sides, and that
  `sandbox_cw_pair_partner` tests `has_civil_war()`, which is false here.
- Mark the war with `add_civil_war_target`. Not checked: what the engine does
  to peace, volunteers and lend-lease then.

## Acceptance criteria

- [ ] The list of civil wars made with a plain `declare_war_on` is complete for
      vanilla and Rt56, or the ticket says what was not searched.
- [ ] The user has picked an option; the ticket records it.
- [ ] The start of this war is visible in the `cw_` lines.
- [ ] If the war is counted: `cw_count` rises by 1 when it starts and falls when
      it ends, and an event ignition is deferred while it runs.
- [ ] `docs/gdd/Civil Wars.md` in both mods no longer uses USA and CSA as an
      example of a shared original tag without naming the exception.
- [ ] Both mods compile with zero errors, `sync_core.py --check` reports no
      drift, and `check_acceptance_static.py` reports 0 problems.

## Answer

## Comments

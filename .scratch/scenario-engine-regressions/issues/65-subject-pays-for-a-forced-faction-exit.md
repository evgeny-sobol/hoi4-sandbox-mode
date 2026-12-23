# 65 - A subject pays Honor for a faction exit it did not choose

Status: ready-for-human
Type: bug
Blocked by: none

## Problem

Both mods share the rule; seen in Rt56. A subject that leaves a faction while its
overlord stays in it is charged. `docs/gdd/Honor System.md` calls this a betrayal.
By ADR-0020 only the country that decided pays, and one exit looks forced.

D10, a subject of GRE in the faction of ENG, session 3 of December 2026:

| Time             | Line                                                                      |
|------------------|---------------------------------------------------------------------------|
| 1940-08-25 01:00 | SOV makes AUS, LIE and D11 its subjects (`honor_subject_start`)           |
| 1940-08-25 01:00 | `D10 honor_leave_probe from=ENG subject=1 overlord_in=1 branch=booked_war` |
| 1940-08-25 01:00 | `D10 honor_ruling_party`: the government of D10 changes                   |
| 1940-08-25 02:00 | `D10 honor_leave_faction_war`, -30, Honor -51.37 to -81.37                |

AUS, LIE and D11 change their governments in the same hour. This looks like a
peace conference. That is inferred: the log has no line for a conference and does
not show what took D10 out of the faction.

A second case has no known cause: XIC, a subject of CHI, left the faction of PRC
on 1939-05-15 and paid -10. It may be its own choice.

## Decision

User, 2026-12-23: a subject does not pay for leaving a faction if its government
changed in the hour of the exit. Every other subject that leaves while its
overlord stays still pays, so the case of XIC does not change.

## What to build

Add the exemption where the booked charge is settled, an hour after the exit. The
government change can come before or after the leave call in that hour: for D10 the
leave call was logged first. It writes its own `honor_leave_skip_*` line.

What took D10 out of the faction stays unknown; the fix does not depend on it.

## Acceptance criteria

- [x] A subject whose government changed in the hour of its exit gets no
      `honor_leave_faction_*` line, whichever of the two came first, and logs the
      new skip line.
- [ ] A government change at another time does not excuse the exit, and an old
      mark never excuses a later one.
- [x] A country that is no subject is charged as before, also with a government
      change in the same hour.
- [x] A subject with no government change is charged as before.
- [x] `docs/gdd/Honor System.md` in both mods lists the exemption and the line.
- [x] Both mods compile; the static checks report no problems.
- [ ] Game run: the new line appears and no charge follows it.

## Comments

### 2026-12-23: fix

`on_ruling_party_change` now calls `sandbox_honor_note_government_change()` (the hook that wrote D10's
`honor_ruling_party` line; `on_government_change` is not used). A charge booked in the same hour is skipped with
`honor_leave_skip_government_change` if the leaver was a subject at the exit.

- Change before the leave call: the flag `sandbox_honor_gov_changed` is read at the booking.
- Change after it: the hook sets `sandbox_exit_gov_changed` on the pending charge.
- The flag is cleared an hour later by `sandbox_honor_exit.2` (one day as a backstop) and the booking rewrites the
  variable, so no mark excuses a later exit.

Criterion 2 is left open: a leave call in the hour after a change, made before the clearing event of that hour runs,
would still be excused. The engine's order there is not known.

Checked in the compiled script of both mods (both orders and the reset); both compile; `check_if_else` reports no
problems; `check_acceptance_static` reports only `[sync]` drift against the core pin.

Needs a game run: the new line appears with no charge after it. The exemption for a country that is no subject and for
a subject without a government change is checked in the script only.

### 2026-12-23: game check, Rt56 run to 1941-11-23

The new line did not come up: no subject left a faction in the hour of a government
change.

A second case like XIC: SHX, a subject since 1936 or later, left the faction of PRC on
1939-01-31 at 11:00 while its overlord stayed in it, and paid -10. Its government did
not change in that hour, and the log does not show the cause. By the rule the charge
is correct. No change is planned; watch for more exits of this kind.

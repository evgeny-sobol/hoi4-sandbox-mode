# 65 - A subject pays Honor for a faction exit it did not choose

Status: ready-for-agent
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

- [ ] A subject whose government changed in the hour of its exit gets no
      `honor_leave_faction_*` line, whichever of the two came first, and logs the
      new skip line.
- [ ] A government change at another time does not excuse the exit, and an old
      mark never excuses a later one.
- [ ] A country that is no subject is charged as before, also with a government
      change in the same hour.
- [ ] A subject with no government change is charged as before.
- [ ] `docs/gdd/Honor System.md` in both mods lists the exemption and the line.
- [ ] Both mods compile; the static checks report no problems.
- [ ] Game run: the new line appears and no charge follows it.

## Comments

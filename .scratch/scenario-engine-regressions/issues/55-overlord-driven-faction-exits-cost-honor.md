# 55 - Overlord-driven faction exits cost Honor

Status: resolved
Type: bug
Blocked by: none

## Problem

Both mods (the hook is in core). Follow-up to ticket 53. The `on_leave_faction`
hook still charges two kinds of exit that the leaving country did not choose:

- **A subject follows its overlord out.** When an overlord leaves a faction, its
  subjects leave with it. The hook skips a subject only when it is a subject of
  the faction leader (`is_subject_of(FROM)`), so a subject of another member is
  charged as if it had walked out.
- **A subject is freed and pushed out.** A script sets the subject free with
  `set_autonomy` and then calls `leave_faction` on it. The release exemption
  (`sandbox_honor_skip_leave_faction`) is set only by `on_release_as_free`, not
  by `on_subject_free`, so the freed country is charged.

Evidence:

| Date       | Session         | Who | Charge | `other=` | What happened                                                                                    |
|------------|-----------------|-----|--------|----------|--------------------------------------------------------------------------------------------------|
| 1936-10-04 | Rt56 2026-12-21 | EGY | -10    | ENG      | `end_puppet` (second run, on the first build): `subject=0`, `freed=0`.                           |
| 1937-11-22 | Rt56 2026-12-21 | FRI | -10    | ENG      | French Indochina, a subject of FRA, left in the same tick as FRA (FRA had just changed party).   |
| 1938-05-22 | Rt56 2026-12-21 | MON | -10    | SOV      | SOV's civil war disbanded its faction; members called first (third run).                         |
| 1938-05-22 | Rt56 2026-12-21 | TAN | -10    | SOV      | SOV's civil war disbanded its faction; members called first (third run).                         |
| 1938-06-20 | Rt56 2026-12-21 | EGY | -30    | ENG      | `egypt.3.b` (ENG refuses Egypt's demand): `set_autonomy` free, `EGY = { leave_faction = yes }`.  |
| 1939-11-01 | Rt56, ticket 53 | PHI | -10    | -        | A subject following its overlord out, inferred from the tick order (see ticket 53).              |

Other Rt56 scripts that free a subject and then call `leave_faction` on it:

- `common/on_actions/04_mtg_on_actions.txt`: ENG frees RAJ, MAL and BHU and
  calls `leave_faction` on them.
- `common/on_actions/r56_on_actions.txt`, `on_subject_free`: a freed country at
  peace leaves its faction when the leader's government differs from its own.
- Several events with the same pattern (`set_autonomy` free, then
  `leave_faction`), for example in `NSB_Poland.txt`.

The second run also showed a third kind: **a subject freed by `end_puppet`** and
taken out of the faction. It is no subject at its call and nothing marks it.

The third run showed a fourth kind: **a leader that disbands its faction**.
The members' calls come first, while the leader still leads (`from_leads=1`),
so the `dissolved` branch does not see it. On 1939-12-23 XSM, GSM and NXM were
booked before PRC's own call in the same way.

## What to build

- A subject that leaves a faction because its overlord left it is not charged.
- A country set free (`on_subject_free`) and taken out of its faction in the
  same chain is not charged, the same as a country released with
  `on_release_as_free`. The guard does not outlive the week, like the existing
  release flag.
- Each skip logs its own `honor_leave_skip_*` line, and `honor_leave_probe`
  names the new branches.
- A member whose leader leaves its own faction within the hour after the
  member's exit is not charged (added after the third run).
- A booked charge whose settle event never runs expires instead of waiting
  for the country's next exit (added after the third run).
- A member that leaves a faction on its own is charged as today: -10 in peace,
  -30 while the leader is at war.

Find out first what the hook can read at the call:

- For a subject that follows its overlord: is it still a subject at the call,
  and is its overlord already out of FROM's faction?
- For a freed subject: does `on_subject_free` run before the `leave_faction`
  that follows `set_autonomy` in the same effect block? Rt56's own
  `on_subject_free` calls `leave_faction` itself, so check the order in which
  the core and the Rt56 `on_subject_free` handlers run.

Record what you find in `docs/gdd/Honor System.md` ("Leaving a faction").

## Acceptance criteria

- [x] A subject that follows its overlord out of a faction gets no
      `honor_leave_faction_*` line. (compiled script; not seen in game)
- [x] A country freed by `set_autonomy` and then taken out of its faction (the
      `egypt.3.b` path) gets no `honor_leave_faction_*` line. (compiled script; not seen in game)
- [x] A freed country that leaves through Rt56's `on_subject_free` gets no
      `honor_leave_faction_*` line. (compiled script; not seen in game)
- [x] A country freed by `end_puppet` and then taken out of its former
      overlord's faction (`EGY_sever_the_ties`, `egypt.3.a`) gets no
      `honor_leave_faction_*` line. (compiled script; not seen in game)
- [x] A member of a faction its leader disbands is not charged
      (`honor_leave_skip_dissolved`). (compiled script; not seen in game)
- [x] A booked charge whose event never runs is dropped with
      `honor_leave_skip_expired`. (compiled script; not seen in game)
- [x] A voluntary exit from a faction that goes on existing still logs
      `honor_leave_faction_peace` (-10) or `honor_leave_faction_war` (-30). (compiled script; not seen in game)
      The known failures in the Answer are the exceptions.
- [x] `docs/gdd/Honor System.md` in both mods lists the new exemptions, how the
      hook detects them, and the new log lines.
- [x] Both mods compile with zero errors, `sync_core.py --check` reports no
      drift, and `check_acceptance_static.py` reports 0 problems.

## Answer

Implemented in the core and synced into both mods; nothing is committed.

**Design (both parts decided by the user 2026-12-21).** A member's charge lands
**one hour after the exit**. The branches that did not charge (released,
scenario_join, subject of the leader, capitulated, leader, expelled, dissolved)
are decided at the call, as before; the former war and peace branches book the
charge and fire the hidden event `sandbox_honor_exit.1`. The event, first match
first:

0. The leader has disbanded the faction: `honor_leave_skip_dissolved`.
1. `on_subject_free` marked the country: `honor_leave_skip_freed`.
2. It is no longer a subject, was one within 8 days, and left a faction its
   remembered overlord leads, belongs to, or left that day:
   `honor_leave_skip_former_subject`.
3. A subject whose overlord has left that faction too:
   `honor_leave_skip_overlord`.
4. Otherwise -30 or -10, with the leader and the war state of the call.

The memory for step 2 is written by the per-country `on_weekly` pass, which
already runs for every country (one `is_subject` test per country). A skip by
step 1 or 2 uses up both marks. A subject's own scripted exit (SIA) is charged.
One booked charge per country.

**Expiry.** The booking sets the one-day flag `sandbox_honor_exit_fresh`. A
charge still booked without it is dropped with `honor_leave_skip_expired`, by
the weekly pass or by the next exit, whichever comes first. One day, because
the marks the settle tests read live that long. Dropped, not charged: after
that the tests cannot tell a forced exit from a walk-out, and the unsettled
charges seen were forced. In the third run 3 of 13 booked exits have no settle
line (XSM, GSM, NXM on 1939-12-23, when PRC disbanded its faction). XSM and
NXM were annexed; GSM has no monthly line afterwards, so it most likely was
too (an inference).

**Disbanded faction.** The leader's own call marks every pending charge booked
against it (`sandbox_honor_excuse_members`, `sandbox_exit_disbanded`), and the
event tests the mark first: like the `dissolved` branch it then uses up no
freed or subject mark, and the order of the engine's calls does not matter. The
leader's `sandbox_honor_left_faction` flag is not read instead: it lives a day,
so it would excuse a walk-out from a faction founded right after the old one,
and the leader may be annexed by the event (PRC, 1939-12-23). The line is the
existing `honor_leave_skip_dissolved`; the probe's `branch=booked_*` tells it
from the skip at the call.

**`end_puppet`.** The engine documentation names no `on_action` for it. The run
shows that neither `on_subject_free` nor `on_release_as_free` / `on_liberate`
ran for EGY, if it was freed in the chain that took it out. Whether
`on_subject_autonomy_level_change` fires is not established; the new
`honor_autonomy_probe` line records it and decides nothing. Which Egypt path
ran is not in the log; nothing fires `egypt.3`, so `EGY_sever_the_ties` is
likely (an inference).

**Known failures.**
- A country freed by any means that walks out of its ex-overlord's faction on
  its own within about 8 days is not charged (the first such exit only).
- A country made a subject and freed between two weekly passes is still charged;
  so is one freed before its first pass, or one that changed overlords after the
  last pass.
- A country that is another's subject by the event is charged.
- A country that `on_subject_free` marked and that walks out on its own within a
  day is skipped.
- A subject's own exit in the same hour as its overlord's is skipped.
- A follower whose overlord leaves more than an hour later is charged.
- A member that walks out on its own less than an hour before its leader
  disbands the faction is not charged.
- A member whose leader leaves more than an hour after it is charged.
- A walk-out whose settle event does not run is not charged (no such case is
  known).
- A faction taken down without a call for its leader charges its members;
  whether `dismantle_faction` always calls the leader is not established.
- A subject that walks out on its own is skipped if its overlord left the same
  faction within the past day, or if the whole faction is gone within the hour.

**Not established, needs a game run.** Whether a follower still reads as a
subject at its call (if not, it is charged), and whether `on_subject_free` runs
after `set_autonomy` to `autonomy_free`. The `subject=`, `freed=` and
`was_subject=` fields of `honor_leave_probe` answer them; an hour later there
should be an `honor_leave_skip_*` line and no `honor_leave_faction_*`.

The criteria marked "not seen in game" were walked through by interpreting the
compiled script over a mock world, for both mods, assuming that the leaver is
still in the faction at its call, that `end_puppet` fires no `on_action`, and
that a disbanding leader is called within the hour after its members.

## Comments

### 2026-12-23: closed

Checked against the three Rt56 sessions of December 2026 (1936 to 1941-01-01). The cases work in the game:

| Line                              | Seen for                          |
|-----------------------------------|-----------------------------------|
| `honor_leave_skip_overlord`       | FRI, JOR, COG                     |
| `honor_leave_skip_former_subject` | EGY, AST, SAF, MPL, BHU, ICE      |
| `honor_leave_skip_dissolved`      | members of the faction of SOV     |
| `honor_leave_skip_expired`        | nobody; rests on the script       |

A follower still reads as a subject at its call, which was the open question.

Two subjects were charged while their overlord stayed in the faction: XIC (-10,
1939-05-15) and D10 (-30, 1940-08-25). The rule of this ticket charges that case
on purpose, but the exit of D10 looks forced. Ticket 65 has it.

# 55 - Overlord-driven faction exits cost Honor

Status: ready-for-agent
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
| 1937-11-22 | Rt56 2026-12-21 | FRI | -10    | ENG      | French Indochina, a subject of FRA, left in the same tick as FRA (FRA had just changed party).   |
| 1938-06-20 | Rt56 2026-12-21 | EGY | -30    | ENG      | `egypt.3.b` (ENG refuses Egypt's demand): `set_autonomy` free, `EGY = { leave_faction = yes }`.  |
| 1939-11-01 | Rt56, ticket 53 | PHI | -10    | -        | A subject following its overlord out, inferred from the tick order (see ticket 53).              |

Other Rt56 scripts that free a subject and then call `leave_faction` on it:

- `common/on_actions/04_mtg_on_actions.txt`: ENG frees RAJ, MAL and BHU and
  calls `leave_faction` on them.
- `common/on_actions/r56_on_actions.txt`, `on_subject_free`: a freed country at
  peace leaves its faction when the leader's government differs from its own.
- Several events with the same pattern (`set_autonomy` free, then
  `leave_faction`), for example in `NSB_Poland.txt`.

## What to build

- A subject that leaves a faction because its overlord left it is not charged.
- A country set free (`on_subject_free`) and taken out of its faction in the
  same chain is not charged, the same as a country released with
  `on_release_as_free`. The guard does not outlive the week, like the existing
  release flag.
- Each skip logs its own `honor_leave_skip_*` line, and `honor_leave_probe`
  names the new branches.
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

- [ ] A subject that follows its overlord out of a faction gets no
      `honor_leave_faction_*` line.
- [ ] A country freed by `set_autonomy` and then taken out of its faction (the
      `egypt.3.b` path) gets no `honor_leave_faction_*` line.
- [ ] A freed country that leaves through Rt56's `on_subject_free` gets no
      `honor_leave_faction_*` line.
- [ ] A voluntary exit from a faction that goes on existing still logs
      `honor_leave_faction_peace` (-10) or `honor_leave_faction_war` (-30).
- [ ] `docs/gdd/Honor System.md` in both mods lists the new exemptions, how the
      hook detects them, and the new log lines.
- [ ] Both mods compile with zero errors, `sync_core.py --check` reports no
      drift, and `check_acceptance_static.py` reports 0 problems.

## Answer

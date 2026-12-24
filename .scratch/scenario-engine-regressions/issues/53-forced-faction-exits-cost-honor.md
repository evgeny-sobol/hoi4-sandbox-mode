# 53 - Forced faction exits cost Honor

Status: resolved
Type: bug
Blocked by: none

## Problem

Both mods. The `on_leave_faction` hook in the core on_actions skeleton charges
every exit from a faction: -30 (`honor_leave_faction_war`) when the faction
leader is at war, else -10 (`honor_leave_faction_peace`). It skips only three
cases: the leaving country is a subject of the leader, the leader has
capitulated, or the country was just released (`sandbox_honor_skip_leave_faction`).

Two kinds of exit that are not a choice of the leaving country are charged as
betrayals:

- **The faction is dissolved.** Every member gets the charge, in the same tick.
- **A faction leader leaves its own faction** (ROOT is FROM, so the log line
  names the country itself as `other=`). This looks like a faction of one being
  disbanded.

Evidence, Rt56 session of 2026-12-21 (run to 1943-01-11):

| Date       | Who                         | Charge   | `other=` | What the log shows                                                                                            |
|------------|-----------------------------|----------|----------|---------------------------------------------------------------------------------------------------------------|
| 1938-05-25 | 36 members of ENG's faction | -10 each | ENG      | All in the same tick. ENG census `ob=` falls from 1.00 (1 May) to 0.30 (1 June). The cause is not in the log. |
| 1941-05-12 | NGA, TAN, COL               | -10 each | SOV      | Same tick as the Soviet civil war start (`SOV_the_hands_do`, then `NSB_Soviet_fascist_civil_war.001`).        |
| 1941-05-12 | SOV                         | -10      | SOV      | Same tick; the leader leaves its own faction.                                                                 |
| 1940-04-27 | AFG                         | -10      | AFG      | Leader leaves its own faction.                                                                                |
| 1940-07-20 | AST                         | -10      | AST      | Leader leaves its own faction.                                                                                |
| 1941-08-07 | PRC                         | -30      | PRC      | Leader leaves its own faction while at war (`honor_leave_faction_war`).                                       |
| 1942-01-01 | URG                         | -10      | URG      | Leader leaves its own faction.                                                                                |

`docs/gdd/Honor System.md` ("Leaving a faction: -30 at war, -10 in peace") lists only the three
exemptions above and says nothing about a dissolved faction or a leader.

## What to build

- A faction leader that leaves its own faction is not charged.
- A member is not charged when it leaves because the faction is dissolved,
  whether the leader dissolves it or the engine does (for example a civil war
  starting in the leader).
- A member that leaves a faction that goes on existing is charged as today:
  -10 in peace, -30 while the leader is at war.
- The expulsion path (`expelled_by_leader`) is unchanged.

Find out first how the engine fires `on_leave_faction` when a faction is
dissolved: the order of the per-member calls, what FROM is, and whether FROM
still leads a faction at that moment. The hook can only tell a dissolution from
a voluntary exit by what it can read then. Record what you find in the GDD.

## Acceptance criteria

- [x] No `honor_leave_faction_peace` or `honor_leave_faction_war` line names the country itself as `other=`. (compiled script; not seen in game)
- [x] When a faction is dissolved, no member gets a `honor_leave_faction_*` line. (seen in game, see Comments)
- [x] A start of a civil war in a faction leader charges no member. (seen in game, see Comments)
- [x] A voluntary exit from a faction that goes on existing still logs `honor_leave_faction_peace` (-10) or `honor_leave_faction_war` (-30). (compiled script; not seen in game)
- [x] `docs/gdd/Honor System.md` in both mods lists the new exemptions and how the hook detects them.
- [x] Both mods compile with zero errors, `sync_core.py --check` reports no drift, and `check_acceptance_static.py` reports 0 problems.

## Answer

Built (core `on_leave_faction`, both mods), as agreed with the coordinator:

- A leader leaving its own faction (ROOT is FROM) is not charged.
- A member is not charged when FROM no longer leads a faction at the call
  (`FROM->is_faction_leader(no)`). This works only if the engine has taken the
  faction down before it calls the members, which is not known. If it has not,
  members are charged as before. It cannot skip a walk-out from a faction that
  goes on existing.
- Exits made by a scenario join are not charged: the 18 vanilla and 22 Rt56
  join events now set `sandbox_honor_scenario_exit`, which the hook reads on
  ROOT and on FROM. Before this, a joiner that led a faction left its members
  charged (SWE joining Turkey charged FIN, DEN and NOR on 1939-11-01).
- Each of the three skips logs its own line (`honor_leave_skip_leader`,
  `_dissolved`, `_join`), and `honor_leave_probe` records, for every call, what
  the engine shows and which branch ran.

Open:

- **Dissolutions from game content** (the Soviet civil war calls
  `dismantle_faction`, as do the Nordic decisions and several focuses): the next
  run must show `from_leads`. `from_leads=0 branch=dissolved` settles the two
  unticked criteria; `from_leads=1 branch=peace` or `war` means the hook-time
  test cannot work and a deferred charge is needed.
- **1938-05-25, 36 members of ENG's faction**: ENG got no line and the log
  does not show what removed the faction. The next run must show it.
- **A subject that follows its overlord out of a faction is charged** unless
  the faction leader is its overlord (PHI, 1939-11-01, inferred from the tick
  order). Not changed.

In game: run until a faction is dissolved or a scenario join takes a leader out
of its own faction, then read `honor_leave_probe` in `game.log`, or dissolve a
faction you lead. Members should show `honor_leave_skip_join` or
`honor_leave_skip_dissolved` and no `honor_leave_faction_*`; a member that walks
out of a surviving faction still shows the charge.

## Comments

### 2026-12-23: closed

Checked against the three Rt56 sessions of December 2026 (1936 to 1941-01-01):

- The Soviet civil war disbanded the faction of SOV twice: 1938-09-04 (COL,
  TAN, MON) and 1938-10-09 (MON). Each member logged only
  `honor_leave_skip_dissolved`, SOV logged `honor_leave_skip_leader`; nobody paid.
- No charge names the country itself as `other=`.
- Exits from a faction that goes on existing are still charged.

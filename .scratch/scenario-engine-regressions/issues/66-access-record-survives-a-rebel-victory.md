# 66 - The access record of a backing survives a rebel victory

Status: ready-for-agent
Type: bug
Blocked by: none

## Problem

Both mods share the code; seen in Rt56. A civil-war backing records the military
access it gives in `cw_back_gave_access[]` of the backer, and the teardown erases the
record (ticket 59). In some cases the record stays after the backing has ended:

| Save       | Backer   | Record      | Likely side |
|------------|----------|-------------|-------------|
| 1941-01-22 | JAP      | 10784.12865 | AFG         |
| 1941-11-23 | JAP, FRA | 10787.42864 | POL         |

The sides are inferred. In the first save 10787.42864 is POL. In the second game JAP
and FRA both backed POL, and the rebels D08 won on 1939-12-13. In the first game JAP
backed AFG, and the rebels won on 1937-04-28. So the backed government lost each time.

Likely cause, not proven: after a rebel victory the stored reference to the loser
opens the scope of the winner, but is not equal to it in an array test. Ticket 60 found
the same for treaties. The teardown then takes the branch for a side that exists, the
test finds no record, and nothing is erased.

## Effect

Small. If the lost government returns and is backed again, a teardown can take back
access that the backing did not give. The volunteer record
(`cw_back_gave_volunteers[]`) is erased with the same kind of test, so it may stay too.

To check on the way: the opposite lend-lease and volunteer strategies, and the removal
of the opinion modifier, may be aimed at the winner instead of the lost side.

## Acceptance criteria

- [ ] The cause is confirmed in the compiled script, or recorded as an inference.
- [ ] After a backing ends because its side lost to rebels, the backer holds no access
      or volunteer record for that side.
- [ ] The records of other running backings stay.
- [ ] The normal teardown of ticket 59 is unchanged.
- [ ] What the teardown does to the winner is checked, and recorded here.
- [ ] Both mods compile; the static checks report no problems.
- [ ] Game run: after a rebel victory, the save holds no record for the lost side.

## Comments

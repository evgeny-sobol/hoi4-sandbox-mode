# 66 - The access record of a backing survives a rebel victory

Status: resolved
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

- [x] The cause is confirmed in the compiled script, or recorded as an inference.
- [x] After a backing ends because its side lost to rebels, the backer holds no access
      or volunteer record for that side.
- [x] The records of other running backings stay.
- [x] The normal teardown of ticket 59 is unchanged.
- [x] What the teardown does to the winner is checked, and recorded here.
- [x] Both mods compile; the static checks report no problems.
- [x] Game run: after a rebel victory, the save holds no record for the lost side.

## Comments

### 2026-12-24: trace, fix, and what reaches the winner (not run in the game)

**Trace.** JAP and FRA backed POL; the rebels D08 won on 1939-12-13.

| Step                                                                                     | Basis                                        |
|------------------------------------------------------------------------------------------|----------------------------------------------|
| `on_civil_war_end` calls no teardown; the callers are the weekly sweep, a government     | compiled script                              |
| change and `Withdraw Backing`                                                            |                                              |
| The weekly sweep ran the prune with `sandbox_cw_strict = 0`: no `cw_withdraw` line for   | inferred from the log; a strict prune logs   |
| POL, and `Withdraw Backing` is for a human only                                          | it when the side exists                      |
| Which of the two walks of the sweep took JAP and FRA (eligible or prune only)            | not known; both reach the same prune         |
| The prune passes the ledger value `w` on as `sandbox_cw_end_kin`                         | compiled script                              |
| `w` is not live (the winner is at peace), so the entry is dropped                        | compiled script; the save of 1941-11-23      |
|                                                                                          | holds no POL entry in either ledger          |
| `country_exists` is true and `var:sandbox_cw_end_kin` opens D08                          | inferred (tickets 60, 66)                    |
| `is_in_array = { PREV.cw_back_gave_access = THIS }` compares D08 with the stored POL     | inferred: the record is still there, with    |
| value, and fails, so nothing is erased                                                   | the value unchanged (10787.42864)            |
| `is_in_array = { cw_back_gave_volunteers = PREV }` compares D08 the same way             | inferred; neither backer had such a record   |

The cause in the ticket is consistent with all of it, and stays an inference: the script cannot show what a stored
reference opens.

**Fix** (core, synced): the two `remove_from_array` lines with `value = sandbox_cw_end_kin` left the `else` and now run
after the `if`, in every case. The array operation compares the stored value, which opens no scope. Only the value of
the ended backing is removed, so other records stay. In the normal path the access record is already gone at that point
and the line does nothing; the access cancel, opinion and strategy effects are as before.

**What the teardown does to the winner** (the stored loser opens its scope):

| Effect                                   | Reaches the winner                                                             |
|------------------------------------------|--------------------------------------------------------------------------------|
| Access cancel                            | No: the record test fails. It would pass only for a record holding the         |
|                                          | winner's own value, which the loser's record is not                            |
| `remove_opinion_modifier cw_back_kin`    | Yes, and finds nothing: the backer gave the winner none for this backing       |
| `send_lend_lease_desire` -200            | **Yes.** The backer gave the +200 to the loser                                 |
| `send_volunteers_desire` -200            | No: the record test fails                                                      |
| `remove_opinion_modifier cw_back_rival`  | Opens the rival. For JAP and FRA the rival is the winner itself, which is      |
|                                          | right: the modifier belongs to the ended backing                               |

No real access of the winner is taken. The save of 1941-11-23 shows no access between JAP or FRA and POL or D08. It
does not store AI strategies, so whether the engine moved the +200 to D08 is not known.

**Open: the lend-lease -200.** It does not match the user's choice B of ticket 59 (nothing is reversed for a side that
is gone). Proposed, not built: in the teardown, treat a stored side that opens a country it does not match in an array
test like a gone side, and skip the whole kin branch. Cost: about six lines, one more game run, and a second reliance
on the inferred mismatch; if the engine does move the +200 to the winner, skipping would leave it there. The effect
today is on AI lend-lease desire only.

**Limits.**

- Records already left in an old save stay; nothing migrates them.
- If the winner is in a new civil war at the next weekly sweep, the loser's entry reads as live and is kept, and the
  monthly equipment would go to the winner (inferred).
- The fix rests on the ledger and the record holding the same value; both are written from the kin side's scope.

**GDD and changelog.** One paragraph in `docs/gdd/Civil Wars.md` of both mods. No changelog entry: only a record
changes, with no effect a player would notice.

**Checks** (both mods): both compile; the compiled teardown is the same in both. `check_if_else` and
`check_economic_posture`: no problems. `check_cw_fuses`: no new fuses with vanilla for `_sandbox`, and with vanilla,
workshop and the mod for r56 (without the mod root it lists `common/bop/AFG.txt`). `check_acceptance_static`: only the
expected `[sync]` drift. `check_rival_slot_uniqueness`: one duplicate (SIL, D09) in the log extract of 2026-12-23 on
this machine, which is data from a run and not from this change. For that reason and the `[sync]` drift the checks
criterion is not ticked.

Needs a game run: after a rebel victory, the save holds no record for the lost side.

### 2026-12-24: decision and review

**Decision (user):** the lend-lease -200 towards the winner stays as it is. The proposal above is not built.

**The duplicate (SIL, D09) is a false report.** SIL appeared on 1940-08-10 and got rivals in slots 1 and 2 before the
mod initialized it. The initialization on 1940-08-12 filled all three slots again. `select_minor_rival()` writes slots 1
and 2 only when they are empty, so D09 was no longer in slot 2. `check_rival_slot_uniqueness` replays the log lines and
does not know about the initialization. The census rows show no repeated tag. The `[sync]` drift ends with the core
commit, so the checks criterion is ticked.

### 2026-12-24: game check, Rt56 run to 1941-01-01

The rebels D08 won against SOV on 1938-11-14; IRQ and JAP backed SOV. The save of 1941-01-01 holds no record for SOV.
For every backer the access records are the same list as the kin ledger, and the volunteer records are a part of it, so
no record is left from an ended backing. The two runs before the fix each kept a record after such a defeat.

Not shown by the log: whether IRQ and JAP gave SOV access that had to be recorded.

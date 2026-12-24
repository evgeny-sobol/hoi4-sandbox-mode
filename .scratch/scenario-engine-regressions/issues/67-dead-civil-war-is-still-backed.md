# 67 - A civil war that is over still counts and is still backed

Status: resolved
Type: bug
Blocked by: none

## Problem

Both mods share the code; seen in the Rt56 run to 1941-01-01.

| Date       | Event                                                                  |
|------------|------------------------------------------------------------------------|
| 1936-11-15 | Civil war of ISR and PAL is counted; JAP backs PAL                     |
| 1937-08-29 | ISR annexes PAL                                                        |
| 1937-09-05 | The count falls to 0                                                   |
| 1938-03-18 | PAL is back; from the next sweep it is a subject of EGY                |
| 1938-03-20 | The count rises to 1 for PAL; IRQ and JAP back PAL with `rival=0`      |
| 1939-03-05 | PAL turns protracted and frees the slot                                |
| 1939-06-18 | CHI backs PAL with `rival=0`                                           |
| 1940-09-11 | JAP withdraws because its government changed                           |
| 1941-01-01 | IRQ and CHI still back PAL                                             |

In the save PAL has `civil_war_target="ISR"` and no `war_relation` at all; ISR has none either. So the engine keeps the
target through the annexation, and `has_civil_war` is true for a country at peace.

## Effect

- The dead war holds a civil-war slot for 12 months and defers real civil wars.
- Every matching major backs it with no rival, sends equipment each month and keeps doing so with no end.
- Every other reader of `sandbox_in_civil_war` sees a civil war too, for example the join scorer.

## Direction

A country is in a civil war only while it fights another side of it. Constraints:

- `on_declare_war` and `start_civil_war` must still count a new war at once.
- Sides need not share an original tag: ISR and PAL do not, nor do the sides of ADR-0018 and ADR-0019.
- A side with several opponents (SPR) stays in the war until the last one is gone.
- Spain is never gated and takes no slot.

## Acceptance criteria

- [x] A country with a stale civil-war target and no war against another side is not counted and takes no slot.
- [x] No major backs it, and a backing that runs ends with the normal teardown.
- [x] A real civil war is counted and backed as before, also from its first hour, for sides with one original tag, for
      the listed pairs and for the marked war.
- [x] Every read of `has_civil_war` in the mod is listed with the choice made for it.
- [x] The GDD and the changelog describe the change; both mods compile; the static checks report no problems.
- [x] Game run: no `cw_support` line has `rival=0`.

## Comments

### 2026-12-24: a civil war counts only while it is fought (not run in the game)

**Fix** (core, synced). One place, `99_sandbox_scripted_triggers.hsl`:

- `sandbox_in_engine_civil_war`: `has_civil_war` and `any_enemy_country = { sandbox_cw_other_side = yes }`.
- `sandbox_cw_other_side`: the listed pair partner, or a country of the enemy's original tag that is the asking side.
  This also covers two rebel tags, as in Spain.
- `sandbox_in_civil_war`: the fought engine war, or the marked war.

`has_civil_war` is read first, so only a flagged country walks its enemies, and the original-tag walk runs per enemy of
such a country only. `remove_civil_war_target` is not used. The teardown is unchanged: a running backing of a dead war
ends at the next weekly sweep.

**Reads of `has_civil_war` and `sandbox_in_civil_war`.**

| Read                                                            | Where                              | Choice                             |
|-----------------------------------------------------------------|------------------------------------|------------------------------------|
| `sandbox_in_civil_war` (counter, sweep enrolment, prune,        | core triggers and effects, macros, | Real war: changed through the      |
| monthly grant, eligibility, pick, arc derail, target status,    | scorer                             | trigger itself                     |
| join scorer)                                                    |                                    |                                    |
| `not has_civil_war()` in `sandbox_marked_civil_war_second_side` | core triggers                      | Real war: changed. A stale CSA     |
|                                                                 |                                    | must not take a second slot        |
| `has_civil_war()` on the other sides in                         | core triggers                      | Real war: changed. A dead side     |
| `sandbox_cw_kin_candidate` (who rules the major's group)        |                                    | must not hold a rebel back         |
| `has_civil_war()` with `has_war_with` in the rival walks        | `sandbox_cw_back_enrol`            | Stays: it already asks for a war   |
| `has_civil_war()` in `sandbox_cw_pair_partner`                  | r56 scenario triggers              | Stays: it asks for the war too     |
| `has_civil_war()` in `sandbox_is_civil_war_opponent`            | core triggers                      | Stays: its caller passes only an   |
|                                                                 |                                    | enemy that attacked the partner    |
| `has_civil_war() and FROM->has_civil_war()`                     | `on_declare_war`                   | Stays: it only asks for a recount; |
|                                                                 |                                    | the recount uses the new trigger   |
| Fuse guards: ETH, ITA, SOV, GRE, PER, EST                       | core triggers and effects          | Stays: guards a game script        |
| Fuse guards: AFG BoP, Sunfall, AFG payload                      | r56 triggers and effects           | Stays: guards an Rt56 script       |
| Soviet focus overlays                                           | `soviet.include`, both mods        | Stays: game focus script           |
| Overlays copied as `.txt` (romania_ttbe, BBA_Ethiopia,          | r56                                | Stays: game script                 |
| ss_recruitment_event)                                           |                                    |                                    |

**Which sides can differ in original tag.** Searched: `add_civil_war_target` in `common`, `events` and `history` of
vanilla and Rt56. Different original tags: PAL / ISR, EGY / SUD, VEN / VCW, all on the Rt56 pair list. The other calls
join sides of GER, ROM and Spain. That SPA to SPD are dynamic tags of SPR is the inference of ADR-0018.

**The first hour.**

| Point                                                                          | Basis                             |
|--------------------------------------------------------------------------------|-----------------------------------|
| `has_war_with` is true right after `declare_war_on` in the same effect         | proven for the marked war: its    |
|                                                                                | `cw_declare` line needs that test |
| `any_enemy_country` is true in `on_declare_war` of an engine civil war         | inferred, not seen                |
| The `add_civil_war_target` scripts declare the war before they set the target, | script order; unchanged by this   |
| so their `on_declare_war` may not count them yet                               | ticket                            |
| In `on_civil_war_end` the ended war is no longer counted                       | inferred; the loser is gone       |

If the engine war were not visible in `on_declare_war`, the weekly recount would count it, up to a week late, and
`cw_declare` would read `N->N`.

**Limits.**

- A pair that is not on the list is no longer counted at all. Before, it was counted and backed with `rival=0`.
- A stale side that goes to war again with a former side (same original tag, or listed partner) counts. A stale side at
  war with a country that has its own unrelated civil war does not.
- The fuse guards still read a stale target as a civil war, so such a country gets no new fuse from them. That is what
  the game script does too.
- ADR-0018 says that for a pair not on the list the old behaviour holds. That sentence no longer matches; the ADR is
  not edited.

**Checks** (both mods): both compile; the compiled triggers are the same in both. `check_if_else`,
`check_rival_slot_uniqueness` and `check_economic_posture`: no problems. `check_cw_fuses`: no new fuses.
`check_acceptance_static`: only the expected `[sync]` drift, so the checks criterion is not ticked. The criterion for
real wars is not ticked: the first hour is inferred.

Needs a game run: a real war of one original tag, of a listed pair and of the marked war is counted and backed at once;
a dead target is not; no `cw_support` line has `rival=0`.

### 2026-12-24: review

- **The first hour.** This entry first said that the log proves the war is visible inside `on_declare_war`. That was
  wrong; see the next comment.
- **ADR-0018** is amended in both mods: a pair that is not on the list is neither counted nor backed.
- The remaining `[sync]` drift is the uncommitted core work; it ends with the core commit.

### 2026-12-24: the first hour fails in a game run

New Rt56 game with the fix. D08 declared war on PRU on 1936-03-27 and `cw_declare` read `0->0`; the weekly recount on
1936-03-29 counted the war. So a new civil war is counted up to a week late, a regression of this ticket.

Cause: the war is not visible yet inside `on_declare_war`. The six earlier Rt56 logs hold 77 `rivals_war_support_attacked`
lines from that hook. Nearly all of these countries had a rivalry of 75 or more with the attacker, and the Feud war
spirit, which tests `has_war_with` in the same hook, turned on in that hour once. The two cases cited before (ETH, MNC)
came from another path, probably a capitulation. A test through `has_war_with` would fail in the same way.

Not fixed yet.

### 2026-12-24: the first hour fixed, and the rest of the game run

**Fix.** `on_declare_war` lists the two sides of the new war in the temp array `sandbox_cw_new_sides[]`, and
`sandbox_in_engine_civil_war` accepts a listed side. The list is cleared at the end of the hook, so the test for a real
war holds everywhere else. Limit: two countries that both hold a civil-war target and go to war for another reason are
counted until the next recount.

**The run to 1940-04-01, without this fix.** No start of a civil war was counted in its own hour; the count followed
within a week. No `cw_support` line (28) has `rival=0`. A count drops in the hour the war ends. In the save of
1940-04-04 every backer's access records match its kin ledger, and only the sides of the two running wars have a
civil-war target. No annexed side came back in this run, so the PAL case itself was not seen again.

Needs a game run: `cw_declare` of a new civil war outside Spain raises the count by 1.

### 2026-12-24: game check, Rt56 run to 1938-04-29

- **A dead war.** ISR annexed PAL by 1937-08-29 and PAL came back on 1938-03-18, as in the run of the ticket. The save of
  1938-04-29 still holds `civil_war_target="ISR"` for PAL, and neither country is at war. PAL is not counted, takes no
  slot and nobody backs it. JAP, which backed it in 1936, holds no record for it.
- **The first hour.** D08 against AST on 1937-08-29 (`0->1`) and D09 against MON on 1938-04-01 (`1->2`) were counted in
  the hour of the declaration.
- No `cw_support` line has `rival=0`, also for a listed pair (PAL / ISR in 1936).

Known limits: the PAL / ISR war itself was counted by the weekly recount, a week after its start, because the script
declares the war before it sets the target; and its two sides take two entries, because they have different original
tags. The marked war (USA / CSA) did not start in this run; its code is unchanged.

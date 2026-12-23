# 56 - Palestine civil war takes two slots

Status: resolved
Type: bug
Blocked by: none

## Problem

`_sandbox-r56`. The civil-war counter (`update_sandbox_civil_war_count()` in
core) counts every country with `has_civil_war()` and merges countries that
share an original tag, so a government and its rebels take one slot.
`docs/gdd/Civil Wars.md` states the premise: "Both sides of one war share an
`original_tag` ... one war is 1, not 2-4."

The Rt56 collapse of the British Mandate of Palestine breaks that premise. The
fuse `mandate_palestine.510` runs `MPL_trigger_collapse_PAL`
(`common/scripted_effects/MPL_scripted_effects.txt`): it releases ISR and PAL,
hands MPL's states out, and sets them at war. ISR and PAL are static tags with
their own original tags, and no `start_civil_war` is involved, yet both read
`has_civil_war()` in our scripts. So one war takes two slots.

Evidence, Rt56 session of 2026-12-21 (run to 1942-01-05):

| Date       | Line                                                                                     |
|------------|------------------------------------------------------------------------------------------|
| 1936-11-09 | `MPL cw_event mandate_palestine.510 cw=0 cap=0`                                          |
| 1936-11-15 | `HAI cw_count 0->2 cw=2 cap=1 t0=PAL t1=ISR`                                             |
| 1936-11-15 | `cw_support kin=ISR rival=0` (ENG, FRA, USA) and `kin=PAL rival=0` (JAP)                 |
| 1937-09-05 | `HAI cw_count 2->0`; no `cw_declare`, `cw_end` or `cw_protracted` line for PAL or ISR    |

Effects:

- The war counts as 2 at a cap of 1 for ten months.
- No `cw_declare` or `cw_end` line is written, so the log does not show when
  the war started or how it ended; the cooldown rolled on the recount.
- Civil-war backing finds no rival side (the rival search walks one original
  tag), so `cw_support` prints `rival=0` and nobody gets the `cw_back_rival`
  opinion. The legitimate-government rule of ADR-0017 also cannot apply: both
  sides are static tags.

## What to find out first

- Why ISR and PAL read `has_civil_war()` with no `start_civil_war`: the war
  type the collapse uses, or something else in the MPL scripts. Give the source.
- Whether any other Rt56 or vanilla script starts a war like this (released
  static tags that read `has_civil_war()`).
- Why no `cw_declare` and no `cw_end` line was written, and how that war ended.

## What to build

To be decided with the user once the facts are in. Options to bring:

- Count the Palestine war as one war (for example by treating ISR and PAL as
  sides of one war in the counter, the backing and the log).
- Exempt it from the cap like the Spanish Civil War (ADR-0015).
- Leave the counter alone and only document the case.

## Acceptance criteria

- [x] The facts above are established, with sources, and recorded in
      `docs/gdd/Civil Wars.md` (both mods, the code is shared).
- [x] The user has picked how the Palestine war counts; the ticket records it
      (option 5, backing only, 2026-12-21).
- [x] A major whose government group matches both sides of a listed pair
      (PAL / ISR, EGY / SUD, VEN / VCW) backs neither (the user's pick B1,
      ADR-0018). One that matches one side backs that side. Proven on compiled
      script and a model only.
- [x] The rival search finds the other side of a listed pair, so `cw_support`
      prints a non-zero `rival=` and the `cw_back_rival` opinion is applied.
      Proven on compiled script and a model only.
- [x] Vanilla defines the pair trigger empty (`always(no)`), so its backing is
      unchanged.
- [x] The civil-war counter, the cap, the cooldown and the `cw_declare` /
      `cw_end` lines are unchanged (no code touched there; one Palestine
      collapse still reads `cw=2`).
- [x] Both mods compile with zero errors, `sync_core.py --check` reports no
      drift (88 core files), and `check_acceptance_static.py` reports 0
      problems.
- [x] A game run shows a major backing one side of PAL / ISR with `rival=` set,
      or neither. Seen in the Rt56 session of 2026-12-22.

## Answer

Option 5, picked by the user on 2026-12-21: backing only. The rival search and
the "one backed side per war" rule of ADR-0017 work across a pair of sides that
do not share an original tag (PAL / ISR, and the same shape in EGY / SUD and
VEN / VCW). The civil-war counter, the cap and the `cw_declare` / `cw_end` lines
stay as they are.

The two points the pick left open were picked by the user on 2026-12-21:

- **A1, a fixed pair list.** Each mod lists its pairs in the trigger
  `sandbox_cw_pair_partner` (THIS = the other side, PREV = the side asked
  about) in `common/scripted_triggers/99_sandbox_scenario_triggers.hsl`. That is
  a per-mod file that `sync_core.py` never overwrites, and it already holds the
  mod-local triggers the core calls by name (`sandbox_arc_tick_hosts`). Rt56
  lists PAL / ISR, EGY / SUD and VEN / VCW; vanilla defines it `always(no)`.
  The generic rule (A2) was built first by the worker and is dropped.
- **B1, a major that matches both sides of a listed pair backs neither**
  (ADR-0017's own fallback for a war with no legitimate government). A major that
  matches one side backs it and its rival is the other side of the pair.

Recorded as ADR-0018 (a new ADR with ADR-0017 marked "amended by", the practice
of ADR-0015 and ADR-0016). Known failure cases: a pair Rt56 adds later is missed
until someone adds it to the list (the old behaviour holds for it); EGY and VEN
lose backing from a major that matches both sides of their pair; the counter,
the cap and the `cw_declare` / `cw_end` lines stay as they are, so the pair still
reads `cw=2` with no declare or end line.

## Comments

Rt56 session of 2026-12-21, second run (to 1941-01-13): not reproduced.

- No `cw_event mandate_palestine.510` line was written, so the collapse fuse
  did not fire.
- On 1937-11-22 MPL left ENG's faction as a former subject
  (`honor_leave_skip_former_subject`) and changed government; ISR and PAL
  first appear the same hour (`honor_ruling_party ... t=0`) and still have
  lines in 1940, as does MPL (`tyranny_election` on 1937-11-23).
- No `cw_` line names ISR or PAL, nobody backed either of them, and the
  civil-war count stayed 0 from 1937-11 to 1938-05 (the monthly `census`
  `cw=` field).

So in that run ISR and PAL appeared without a war that read as a civil war.
The run does not show which MPL script released them. The case of the first
run stays open: it needs the `mandate_palestine.510` path.

### Research (2026-12-21, no code changed)

`R` is the Rt56 workshop folder `820260968`, `V` the game folder.

**Why ISR and PAL read `has_civil_war()`** (established).
`R/common/scripted_effects/MPL_scripted_effects.txt`, `MPL_trigger_collapse_PAL`:
`release = ISR`, `release = PAL`, then in PAL's scope
`declare_war_on = { target = ISR type = annex_everything }` and
`add_civil_war_target = ISR` (`MPL_trigger_collapse_ISR` mirrors it).
`V/documentation`: `add_civil_war_target` "Adds a country as a civil war target
(added to both sides)"; `has_civil_war` "check if participant in civil war as
revolter or target". The only live caller is `mandate_palestine.510` (the debug
decisions aside; `MPL_collapse_focus` is `always = no` and nothing completes it).

**This was already known.** Commit 4bd0536 in `_sandbox-r56` (2026-12-11) gated
`.510` under the cap after a playtest (PAL / ISR, 1936-10-11) and accepted the
second slot; `docs/gdd/Civil Wars.md` there and the comment above
`sandbox_mpl_collapse_fire_payload` say so. The cap reads `count >= 1` only, so
2 gates exactly what 1 would.

**Other wars of this kind** (established from the scripts, not seen in a run).

| Pair      | Made by                                                        | Under the cap                     |
|-----------|----------------------------------------------------------------|-----------------------------------|
| PAL / ISR | `MPL_trigger_collapse_PAL` / `_ISR` at `mandate_palestine.510` | deferred while capped (Pattern C) |
| EGY / SUD | `egypt.39.c`; `EGY_calculate_sudanese_separatism`              | AI choice gated; mission delayed  |
| VEN / VCW | `venezuela.33`, queued by the focus `VEN_rebellion`            | focus ignition, exempt            |

Same original tag on both sides, so one slot: Germany (`GER_civil_war_declare_wars`,
`r56_Germany`), Romania, Spain (exempt). Vanilla: Spain and Romania only.
Not established: `declare_war_on` with `type = civil_war` alone (VIN on FRI, KAT
in `WUW_Congo`).

**No `cw_declare`.** Established: the line is written only in `on_declare_war`
when both sides read `has_civil_war`, and the script declares before it marks.
The count first moved at the weekly recount, six days after `.510`. Inferred:
that order is the reason.

**No `cw_end`, and how the war ended.** Established: the line is written only by
`on_civil_war_end`, so that hook did not run. Not established: how the war ended
(the log is gone) and whether the engine ever runs the hook for such a war. The
scripted peace is `PAL_mandate_collapse_mission` timing out (`white_peace`, then
`annex_country` ISR). It lasts 250 days, +25, +40 and -30 by the side missions:
none of those sums falls between 29 August and 5 September 1937 (293-300 days
after 9 November), so a capitulation is more likely (an inference).

**The second run** (inferred, high confidence): `MPL_jerusalem_conference_effect`
(focus `MPL_jerusalem_conference` or `MPL_two_people_union`) released ISR and PAL
without a war. It frees MPL, takes it out of its faction, sets a democratic
government, creates ISR and PAL by handing them states and makes them
protectorates. That matches 1937-11-22: MPL's `honor_leave_skip_former_subject`,
its ruling-party change, the first ISR and PAL lines in the same hour and MPL's
election the next day. ENG's focus that releases ISR and PAL does not take MPL
out of the faction.

### Options put to the user

| Option                | Change                                                   | Failure cases                                                                             |
|-----------------------|----------------------------------------------------------|-------------------------------------------------------------------------------------------|
| 1 document only       | none beyond this record                                  | log reads cw=2 at cap 1; no cw_declare / cw_end; rival=0; a major can back both sides     |
| 2a no slot, gate kept | collapse war skipped by the counter; .510 still deferred | another AI event war can run beside it; no cooldown after it; backing unchanged           |
| 2b exempt like Spain  | 2a and the .510 gate removed (reverts 4bd0536)           | as 2a, and the collapse starts over a running war, the case 4bd0536 fixed                 |
| 3 one slot            | pair rule in the counter only                            | no gameplay change; a pair list to maintain; backing and log unchanged                    |
| 4 one war everywhere  | 3, backing across the pair, cw_declare after the mark    | two static sides have no legitimate government (ADR-0017 needs a rule); cw_end still open |
| 5 backing only        | rival search and one backed side per war across the pair | count still reads 2; same ADR-0017 question; a pair list to maintain                      |

The user picked option 5 (backing only) on 2026-12-21; see the Answer. The
earlier note that the worker took option 1 on its own is superseded: options 1
to 4 are closed.

### Built (2026-12-21, option 5, A1 + B1)

Core: an extra clause in `sandbox_cw_kin_candidate`
(`99_sandbox_scripted_triggers.hsl`) and a pair walk before the walks by original
tag in `sandbox_cw_back_enrol` (`99_sandbox_scripted_effects.hsl`); both call
`sandbox_cw_pair_partner`, which core does not define. Per mod, in
`common/scripted_triggers/99_sandbox_scenario_triggers.hsl`: the Rt56 list, and
`always(no)` in vanilla. Core is synced into both mods and both compile with no
errors. Docs: `docs/gdd/Civil Wars.md` and `CONTEXT.md` (term "Pair war") in both
mods, ADR-0018, ADR-0017 status.

Established: the compiled trigger and effect read as intended (checked in the
`.txt`: six `AND` pairs with `PREV = { tag = ... }` in Rt56), the fuse guards,
scenario catalog, builder tests (108) and static check pass. Inferred, not seen
in a game: that the engine evaluates `any_country` with `PREV.PREV` this way
inside the sweep (the same chain the existing walks use), and that the two sides
read `has_war_with` each other for the whole war. A model of the rule (`sim56.py`
in the worker scratch: both match, one matches, neither, frozen ledger,
Spain-shaped war, two listed pairs at war with each other, a pair that is not on
the list, VEN / VCW, vanilla with an empty list, enemy outside a civil war,
vanilla war) passes.

### Rt56 session of 2026-12-22 (to 1940-07-01): confirmed in game

| Date       | Line                                                                       |
|------------|----------------------------------------------------------------------------|
| 1938-06-05 | `MPL cw_event mandate_palestine.510 cw=0 cap=0`                            |
| 1938-06-12 | `HAI cw_count 0->2 cw=2 cap=1 t0=PAL t1=ISR`                               |
| 1938-06-12 | `ENG cw_support kin=ISR rival=PAL`                                         |
| 1938-06-12 | `IRQ cw_support kin=PAL rival=ISR`, `JAP cw_support kin=PAL rival=ISR`     |
| 1939-03-25 | `ISR rivals_clear_annex other=PAL`; PAL is gone                            |
| 1939-03-26 | `HAI cw_count 3->1`; no `cw_end` line for PAL or ISR                       |

- The pair rule works in the engine: each backer took one side and got the other
  as its rival. The case of a major that matches both sides (B1) did not occur.
- **How the war ended.** A script ended it, 293 days after `.510`. In the hour
  PAL disappeared `game.log` has "rise up, gaza fighters?" and "rise up, negev
  fighters?", which only the Rt56 event `israel.112` prints
  (`events/israel.txt`). Its branch with these lines runs when EGY and JOR have
  the flag `MPL_arab_declaring_war`: EGY takes states 949 and 1017 and JOR
  annexes PAL.
- This corrects the inference in the research above that a capitulation was more
  likely. The first run fits the same event (`cw_count 2->0` 293 to 300 days
  after `.510`), but its log is gone, so that stays an inference.

### 2026-12-23: closed

All criteria are met, including the game run. A major that matches both sides
(B1) did not occur in a game; that case rests on the compiled script.

# 58 - Second American Civil War is not counted

Status: resolved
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

Correction (2026-12-22): `USA_full_desegregation` calls `.2` only when `.1` has
run before; otherwise it calls `.1`, which the AI answers with option a (no
follow-up) at 80%. In the run `.2` came before the second focus completed, so it
came from `.1` option b or from `.32`. USB is neutral, guaranteed by both sides,
and is no side of the war.

## What to build

Decided with the user; see the Answer. The options were:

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

- [x] The list of civil wars made with a plain `declare_war_on` is complete for
      vanilla and Rt56, or the ticket says what was not searched.
- [x] The user has picked an option; the ticket records it.
- [x] The start of this war is visible in the `cw_` lines.
- [x] `cw_count` rises by 1 (not 2) when the war starts and falls when it ends or
      turns protracted after 12 months; its end rolls the cooldown; an event
      ignition is deferred while it holds the slot.
- [ ] For the AI, `.20` waits while the cap or the cooldown holds when `.2` came
      from `.1` option b or `.32`, and does not wait when a focus called `.2`. A
      human is never held back.
- [ ] A major backs one side; the other is its rival. A major that matches both
      backs the USA.
- [ ] The mark goes for good at peace or when a side is gone. A later war between
      USA and CSA, or a CSA made by a peace deal, is not counted.
- [ ] Arc 12 derails after 18 months of this war.
- [x] The end of the war is visible in the `cw_` lines.
- [x] `docs/gdd/Civil Wars.md` in both mods no longer uses USA and CSA as an
      example of a shared original tag without naming the exception.
- [x] Both mods compile with zero errors, `sync_core.py --check` reports no
      drift, and `check_acceptance_static.py` reports 0 problems.

## Answer

Decided by the user on 2026-12-22, recorded in ADR-0019 (both mods):

- It is a civil war. A war of secession is not (glossary term "Civil war").
- The mod marks it itself: the mark is set in `.21` and removed for good at peace
  or when a side is gone. `add_civil_war_target` is rejected.
- One slot, with the normal rules: protracted after 12 months, then the cooldown.
- The cap defers it only on the event routes (`.1` option b, `.32`), checked in
  `.20`, for the AI only. The focus that calls `.2` directly is exempt.
- Normal backing. A major that matches both sides backs the USA.
- The start and the end of the war are logged.
- Arc 12 (`communist_america`) allows 18 months of it. The arc does not need the
  war, so ADR-0014 gives no exemption from the cap.
- Both mods. EGY / SUD stays as it is, because the game marks that war.

### Built (2026-12-22)

- Core triggers: `sandbox_in_civil_war` (the one question), `sandbox_in_marked_civil_war`, `sandbox_marked_civil_war_on` / `_opponent` / `_second_side`, `sandbox_usa_uprising_deferred`.
- Core effects: `sandbox_marked_civil_war_start()` / `_prune()` / `_log_end()` / `_check()`. Every recount prunes first; `on_annex`, `on_capitulation` and `on_peaceconference_ended` call `_check()`.
- `sandbox_log_cw_war` takes an optional other side for `ai=` (`FROM` as before).
- Per mod: `events/MTG_USA.include` (`.20` immediate replaced by `sandbox_usa_uprising_20()`, defined in `99_sandbox_scenarios.hsl`; `.21` appends the start), `usa.include` (focus flag on both focuses, `cw_ignition` and, by the user's decision, `$ai_civil_war_ignition_modifier()` on `USA_full_desegregation`), the join scorer, the arc 12 spec (`civil_war_max_months = 18`, accepted by the builder without a hold gate) and the regenerated files.
- `check_cw_fuses.py` baseline unchanged: no new site (141 vanilla, 241 Rt56).

### Every `has_civil_war` read

| Read                                                             | Choice                                                      |
|------------------------------------------------------------------|-------------------------------------------------------------|
| `update_sandbox_civil_war_count()` walk                          | moved; the CSA is folded into the USA entry                 |
| `sandbox_cw_backer_eligible`, `sandbox_cw_human_backer_eligible` | moved                                                       |
| `sandbox_cw_kin_candidate`, top condition                        | moved                                                       |
| `sandbox_cw_kin_candidate`, legitimate-government walk           | kept: engine splits by original tag; own clause for the war |
| backing loop, `sandbox_cw_backing_prune()`, monthly grant        | moved                                                       |
| rival walks in `sandbox_cw_back_enrol()`                         | kept; the other side of the war is set beside the pair rule |
| arc derail and `sc_target` status (`macros.hml`)                 | moved                                                       |
| join-lever scorer (core and both mods)                           | moved                                                       |
| `on_declare_war` recount (`has_civil_war` on both)               | kept: `.21` starts the marked war itself, so no second line |
| `sandbox_cw_pair_partner` (Rt56)                                 | kept: the war is not a listed pair                          |
| ITA, SOV, GRE, PER, EST retries; ETH fuse trigger                | kept: they guard game scripts of other countries            |
| AFG BoP and Sunfall triggers (Rt56)                              | kept: same reason                                           |
| Soviet focus overlays (`soviet.include`)                         | kept: same reason                                           |

### Criterion 1: what was searched

A script over `events`, `common/decisions`, `common/national_focus`, `common/scripted_effects` and `common/on_actions` of vanilla and Rt56 listed blocks where a country gets states or is released and then declares war, without `start_civil_war` or `add_civil_war_target`. Besides the uprising it found Iceland's SCO / WLS / NIR, AST's ENG on NIR, KAR, CRO, BAN / PAK, TTS and GER on POL. These are taken to be wars of secession or between states from their tags and file names; the blocks were not read (inference).

Not searched: a war whose states were handed over in an earlier block or event, a declarer that already exists, sides made by `puppet` or `set_nationality`, and other mods.

### Proof

| Criterion                          | How it was checked                                                  | State                |
|------------------------------------|---------------------------------------------------------------------|----------------------|
| Start and end in the `cw_` lines   | compiled start and log-end effects                                  | compiled script only |
| Count +1, protracted, cooldown     | compiled recount walk; the protracted and cooldown code is reused   | compiled script only |
| Deferral by route, human exempt    | compiled `.20` effect and focus overlays                            | compiled script only |
| One side, rival, USA for both      | compiled pick and enrolment                                         | compiled script only |
| Mark removed for good              | compiled prune and the three hooks                                  | compiled script only |
| Arc 12 at 18 months                | generated seed stamps 18; the derail asks `sandbox_in_civil_war`    | compiled script only |
| Compile, sync, static acceptance   | compiles exit 0, sync check drifted=0, catalog check in sync,       | done (core 616c54b)  |
|                                    | builder tests 108/108; static check: 0 problems in both mods       |                      |

Established by the scripts: the compiled scopes above. Inferred: `has_war_with` is true right after `declare_war_on` in the same effect (if not, no mark and no line are made); the three hooks fire for the ways this war ends (the weekly recount covers it otherwise).

### Known failure cases

- The count rises at `.21`; a fuse in the three days after `.20` still finds the slot free.
- A save where `.2` already ran from a focus is held like an event route; a save with the war running stays uncounted.
- A peace and a new war within one week, with no hook firing, keeps the mark.
- While `.20` waits, an AI USA picks an option each retry; the Rt56 option b (`change_tag_from`) is taken to do nothing for an AI (inference).
- A USA that is in an engine civil war during the marked war shares one entry, and one 12-month clock, with it.

## Comments

### Game check (2026-12-22, Rt56 run to 1941-01-01)

The war happened once and was counted:

| Date       | Line                                                                    |
|------------|-------------------------------------------------------------------------|
| 1938-01-04 | `USA cw_event mtg_usa_civil_war_fascists.20`, the slot was free         |
| 1938-01-06 | `USA cw_count 0->1`, `CSA cw_declare other=USA`                         |
| 1938-01-09 | `ENG cw_support kin=USA rival=CSA`                                      |
| 1938-01-30 | `PRC cw_support kin=USA rival=CSA`                                      |
| 1939-01-08 | `USA cw_protracted`, `cw_count 2->1`: the slot is free after 12 months  |
| 1939-06-27 | `USA cw_end other=CSA`                                                  |

Not exercised: the wait of `.20` while the cap or the cooldown holds, a major
that matches both sides, and the derail of arc 12 (that arc was not active).

### 2026-12-23: game check, Rt56 run to 1941-11-23, closed

The Second American Civil War came up for the first time:

| Date       | Line                                                                             |
|------------|----------------------------------------------------------------------------------|
| 1938-04-14 | `USA cw_defer mtg_usa_civil_war_fascists.20`, while the war in POL held the slot |
| 1938-07-06 | `USA cw_event mtg_usa_civil_war_fascists.20`, `cw=0`, no cooldown                |
| 1938-07-09 | `cw_count 0->1`, `CSA cw_declare other=USA`                                      |
| 1938-07-10 | JAP backs CSA, PRC backs USA, each with the other side as its rival              |
| 1939-07-02 | `USA cw_protracted`, `cw_count 1->0`, a cooldown of 2 months                     |
| 1940-07-22 | `USA cw_end other=CSA`; the count of the war in GER does not change              |

While the war held the slot, other ignitions were deferred each week (EST, CHL, JAP,
MEX).

Not seen in a game, resting on the compiled script: a major that matches both sides,
the derail of arc 12 after 18 months, a focus that calls `.2`, a human USA, and a
later war between USA and CSA.

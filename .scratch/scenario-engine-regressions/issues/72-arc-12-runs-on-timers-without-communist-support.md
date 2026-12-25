# 72 - Arc 12 runs on timers in a USA without communist support

Status: ready-for-human
Type: bug
Blocked by: none

## Problem

The key focus `USA_end_monarchism` of arc 12 (`communist_america`) needs `communism > 0.3`, in Rt56 and in vanilla. The
spec has no hold gate: its notes say communist support builds while the New Deal trunk runs. When support does not
build, the key focuses stay shut and the arc runs on the clock alone. The crisis fires, and the peak comes through the
fallback, so a democratic USA sends the ultimatums.

The closed-path test (ticket 37) does not see this: it reads focuses, not party support.

## Evidence

Rt56 run, 1936 to 1940-10-01, version 0.7.0:

- 1939-03-01: `sc_repick communist_america`, variant a (ENG, FRA). The USA had already taken the trunk up to
  `USA_reach_out_to_the_ware_group`, or took it without a log line: the arc has no `sc_focus` line of the USA.
- 1940-07-01: `sc_phase crises`, `sc_crisis communist_america_crisis`. The autosave of that day shows a democratic
  government, democratic 59.8%, fascism 17.2%, communism 1.5%. `USA_end_monarchism` is not completed.
- The peak is due by the fallback at arc month 44, November 1942 at the latest.

## Decision (user, 2026-12-25)

The arc clock stands still until communist support in the USA reaches the 30% that `USA_end_monarchism` asks for. If
that does not happen for 30 months, the arc is parked and the director picks another one.

## Notes

- The `hold_*` set of the arc spec does this for a government (`hold_ideology`), not for party support. The builder
  (`core/tools/build_scenario_catalog.py`) needs a support variant of the hold, so the change starts in core.
- The spec notes and the header comment say "No hold gate"; correct them in both mods.

## Acceptance criteria

- [ ] While `communism` in the USA is not above 0.3, arc 12 does not advance its clock, and no crisis or ultimatum
      fires.
- [ ] After the hold limit the arc is parked with its own logged reason, and the repick runs as after any derail.
- [x] Arcs with a `hold_ideology` gate and arcs without a hold behave as before.
- [x] Both mods: spec, generated files, GDD and changelog are updated; both compile; the static checks report no
      problems.
- [ ] Game run: a USA below 30% holds the arc, and the log shows it parked or advancing after the threshold.

## Comments

### 2026-12-25

Implemented, not run in the game.

- Core builder: a support form of the hold, `hold_support`, `hold_support_min`, `hold_support_focus`, sharing
  `hold_max_months` and `hold_reason`. It rejects a mix with `hold_ideology`, an incomplete set, an unknown ideology
  name, a threshold outside 0 to 1 and a focus outside the aggressor's graph. The ideology form generates as before.
- Arc 12, both mods: `communism`, 0.3, `USA_end_monarchism`, 30 months, reason `no_communist_support`.
- The threshold compiles to `communism > 0.3`, the focus's own line, in the trigger
  `sandbox_communist_america_hold_passed`, together with `has_completed_focus = USA_end_monarchism`.
- `global.sandbox_scenario_hold_passed` latches the first month the trigger holds. It is cleared at the pick and at
  the repick. The hold runs only in `smolder` with the latch down.
- While held the derail arm takes back the month the tick just added to `arc_months`. The clock stands still; it is
  not reset. In a new game it stays at 0.
- A save with arc 12 past `smolder` is never held. A save still in `smolder` is held from that month: the clock
  stops where it is and the 30 months start at 0.
- A pinned session goes through the same hold and, once parked, gets no repick, as with the ideology form.
- Nothing in the log shows the hold while it runs; the ideology form writes nothing either. The park writes
  `sc_derail` and `sc_end` with `no_communist_support`.
- Support is read once a month. A rise above 30% that falls back between two ticks is not seen, unless
  `USA_end_monarchism` was completed.

| Claim                                                          | Status     | Basis                                            |
|----------------------------------------------------------------|------------|--------------------------------------------------|
| Builder accepts and rejects the new set                        | proven     | 114 of 114 builder tests (108 before)            |
| Only arc 12 changes in the generated files                     | proven     | diff of both mods against HEAD                   |
| Compiled condition is `communism > 0.3`                        | proven     | compiled `.txt` of both mods                     |
| Both mods compile                                              | proven     | compiler exit 0                                  |
| Static checks report no problems                               | proven     | with the `core` pin on this ticket's core commit |
| No crisis, ultimatum or fallback while held                    | inferred   | all three read `arc_months`; not run in game     |
| The park is followed by a repick                               | inferred   | tick order: derail, then repick; not run in game |
| The trigger reads party support as the focus does              | inferred   | same line as the focus; not run in game          |
| An AI USA seldom or never reaches 30% with historical focus on | inferred   | see below                                        |

#### Can the AI reach 30%

Read from the vanilla and Rt56 game files; nothing was changed for it.

- The USA starts at 1% communism (vanilla) or 1.2% (Rt56).
- The trunk up to `USA_end_monarchism` (`USA_continue_the_new_deal`, `USA_suspend_the_presecution`, `USA_wpa`,
  `USA_agricultural_adjustment_act`, `USA_reach_out_to_the_ware_group`) adds no communist popularity and no drift in
  its rewards. The `usa.txt` focuses that add popularity need more than 35% already, or a communist advisor or
  government.
- The source found is the advisor Earl Browder (`communism_drift = 0.1`, about 3 points a month), open after
  `USA_suspend_the_presecution`. The AI gets him free only with `USA_AI_RANDOM_COMMUNIST` or the COMMUNIST game
  rule. Otherwise it has to hire him, and his `ai_will_do` is 0 with historical focus on and the default USA rule.
- So in that setting the arc will most likely park after 30 months. With the drift, 30% takes about 10 months after
  he is hired.
- Not checked: events, decisions, other countries' influence and every other source outside `usa.txt` focuses and
  this advisor. The 1.5% of the run above agrees, but one run proves no rate.

With historical focus off, as in the run above, Browder is within reach: the AI gets him free with
`USA_AI_RANDOM_COMMUNIST` (20 of 100 in the Rt56 roll) or may hire him (`ai_will_do` 10). But he is closed once
`USA_limited_intervention` or `USA_neutrality_act` is taken or in progress. The USA of that run took
`USA_limited_intervention`, so it could no longer hire him. The closed-path test does not see this, so a repick can offer
the arc to such a USA, and the hold then runs its 30 months for nothing.

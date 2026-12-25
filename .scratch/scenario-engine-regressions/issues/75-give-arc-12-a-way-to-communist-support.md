# 75 - Give arc 12 a way to communist support

Status: ready-for-human
Type: feature
Blocked by: none (72 is implemented; its game run is still open)

## Problem

Since ticket 72, arc 12 (`communist_america`) waits until communist support in the USA is above 30% and is parked after
30 months without it. The key focuses of the arc do not raise that support. The one steady source found is the advisor
Earl Browder (`communism_drift = 0.1`, about 3 points a month), and most AI Americas do not get him:

- **Free**, as a reward of `USA_suspend_the_presecution`: an AI with the flag `USA_AI_RANDOM_COMMUNIST`, or the COMMUNIST
  game rule.
- **Hired** as political advisor: `USA_suspend_the_presecution` completed, and neither `USA_neutrality_act` nor
  `USA_limited_intervention` taken or in progress. His `ai_will_do` is 10, or 0 with historical focus on and the default
  USA rule.

The game rolls the flag once at the start, only with historical focus off or the RANDOM rule: 20 of 100 in Rt56; vanilla
starts from the same 20 and can lower it. The other results are `USA_AI_RANDOM_DEMOCRATIC_ALTERNATE`,
`USA_AI_DEMOCRATIC_HISTORICAL` and `USA_AI_RANDOM_FASCIST`. Each selects an AI strategy plan.

Rt56 run to 1940-10-01, version 0.7.0: the arc was picked on 1939-03-01. On 1940-07-01 the USA had completed
`USA_suspend_the_presecution` and `USA_limited_intervention`, and communism stood at 1.5%.

## Decision (user, 2026-12-25)

1. When arc 12 is picked, the USA gets the communist line, and Browder with it.
2. If the way to Browder is already closed, the director does not offer the arc.
3. If the arc is parked after all, the USA keeps the line and Browder.
4. With the USA AI rule set to a fixed path other than the communist one (FASCIST, DEMOCRATIC_HISTORICAL,
   DEMOCRATIC_ALTERNATE), the director does not offer arc 12 at the pick or at a repick, and logs the skip.
   COMMUNIST, DEFAULT and RANDOM do not block it.
5. Arc 12 chosen by the player in the scenario game rule (pinned): the USA gets the communist line and Browder in
   any case, also against such a USA rule. The pin wins.
6. `USA_suspend_the_presecution` completed, Browder not in office and every political advisor slot taken: the arc is
   not offered. No advisor is dismissed.

## Notes

- **Line.** The four flags are meant to exclude each other. Setting only the communist one beside another would enable
  two strategy plans, so the pick has to replace the rolled line. Check whether the game's roll runs before or after the
  pick at startup: a roll that comes later would add its flag again.
- **Repick.** The free Browder comes only with the completion of `USA_suspend_the_presecution`. If that focus is already
  done at the pick and he is not in office, the pick has to give him itself. Check that his slot is free, and what the
  game does when it is not.
- **After the pick.** `USA_neutrality_act` and `USA_limited_intervention` close the way to hire him while the arc waits.
  The spec has a `suppress` list for such focuses; today it holds only `USA_reestablish_the_gold_standard`. Check whether
  the two are needed there once he is in office, and that neither lies on the arc path.
- **Closed way.** `skip_if` in the arc spec names a hand-written trigger for what the focus tree cannot show, and logs
  `sc_skip`. The way is closed when Browder is not in office, support is not above 30%, and one of the two focuses is
  taken or in progress. An arc whose USA already passed the hold must not be skipped.
- **Builder.** The `grant` table sets story flags at the pick, but it takes them back at a derail, which decision 3 rules
  out, and the builder rejects a grant together with a hold. Either extend it in core or do it in the hand-written seed
  of both mods.
- A human USA is never the aggressor; nothing may be given to it.
- The repick of a session and a pinned arc (game rule) go through the same seed. The pool test does not apply to a pin.
- Without Man the Guns the vanilla arc is out of the pool; the Rt56 arc has no such gate.

## Acceptance criteria

- [ ] After a pick of arc 12, at startup, on a repick or by the game rule, an AI USA has only the communist line flag.
- [ ] Browder comes into office when `USA_suspend_the_presecution` is completed, or at the pick if it already is.
- [ ] With the way to Browder closed, the arc is skipped at the pick and at the repick with an `sc_skip` line.
- [ ] After arc 12 is parked, the USA still has the line and Browder.
- [x] Other arcs, other countries and a human USA are not changed.
- [x] GDD and changelog are updated in both mods; both compile; the static checks report no problems.
- [ ] Game run: with arc 12 picked, communism in the USA rises, the hold ends and the crisis fires.

## Comments

### 2026-12-25

Implemented, not run in the game.

- Startup order: the game's roll and the director's pick are both `on_startup` effects, in `00_on_actions` and
  `99_sandbox_on_actions`. The game files do not document the order between files, so it is not relied on: the pick
  sets the line and the arc's first monthly tick sets it again.
- Flags: in sandbox mode both mods switch off every USA strategy plan (`is_sandbox_mode_on = no` in `enable`), so a
  flag enables no plan and two flags would not enable two plans (the first note above does not hold there). The
  flags still drive the free advisor of `USA_suspend_the_presecution` and of the fascist focus, a few event weights
  and `USA_is_on_historical_plan_trigger`. Vanilla and Rt56 have the same option names. The weight effects the
  vanilla roll calls only balance later rolls, so the pick does not call them.
- Advisor: the game's own reward uses `add_ideas = earl_browder`, so the pick does too. A free slot is tested as
  vanilla tests it, `amount_taken_ideas` on `political_advisor`; both games have three such slots. In office is
  `has_idea = earl_browder`.
- Leaving office: no focus, event or effect found in either game removes him. The two focuses only limit hiring, and
  their spirits carry no drift penalty. Once he is in office both focuses are unavailable, so neither is in
  `suppress`. The closed-path test comes from `paths`, not from `suppress`.
- Closed way, as built: `USA_suspend_the_presecution` completed, Browder not in office, support not above 30%,
  `USA_end_monarchism` not completed, and `USA_neutrality_act` or `USA_limited_intervention` completed or in
  progress. Before the persecution focus is completed nothing is closed.
- The slot skip also lets an arc through once support is above 30% or `USA_end_monarchism` is completed, following
  the note that an arc whose USA passed the hold must not be skipped. The rule skip has no such exception.
- A pin with no free slot dismisses nobody: the USA gets the line only, logged as `browder_no_slot`.
- A save with arc 12 already live gets no line and no Browder on load.
- Builder: a `skip_reasons` table (label = trigger) gives the two new skips their own lines, `sc_skip_usa_rule` and
  `sc_skip_advisor_slots`. The closed way uses `skip_if` and logs `sc_skip`.
- The pick logs `sc_usa_line` with `browder_given`, `browder_with_focus`, `browder_in_office`, `browder_no_slot` or
  `browder_not_added`.

| Claim                                            | Status   | Basis                                                 |
|--------------------------------------------------|----------|-------------------------------------------------------|
| Builder accepts and rejects `skip_reasons`       | proven   | 117 of 117 builder tests (114 before)                 |
| Only arc 12 changes in the generated files       | proven   | diff of both mods against HEAD                        |
| Effects and triggers compile as written          | proven   | compiled `.txt` of both mods read                     |
| A human USA gets nothing                         | proven   | `is_ai` gate in the compiled effects                  |
| Static checks report no problems                 | proven   | with the `core` pin on this ticket's core commit      |
| `add_ideas` seats him whatever `available` says  | inferred | the game's reward relies on it; not run               |
| The reward still gives him after a locking focus | inferred | rests on the row above                                |
| He stays in office when a locking focus is taken | inferred | `available` gates hiring; no removal found            |
| The line holds against the startup roll          | inferred | set again at the first tick; not run in game          |
| `amount_taken_ideas` counts the three slots      | inferred | vanilla uses the same form; not run in game           |
| Support reaches 30% with him in office           | inferred | 0.1 drift a day from about 1%; not run in game        |

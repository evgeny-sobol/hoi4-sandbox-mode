# 75 - Give arc 12 a way to communist support

Status: ready-for-agent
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
- [ ] Other arcs, other countries and a human USA are not changed.
- [ ] GDD and changelog are updated in both mods; both compile; the static checks report no problems.
- [ ] Game run: with arc 12 picked, communism in the USA rises, the hold ends and the crisis fires.

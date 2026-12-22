# 63 - The monthly penalties for ignored obligations never apply

Status: ready-for-human
Type: bug
Blocked by: none

## Problem

`apply_honor_for_unmet_obligations()` (core, scripted effects) must charge a
country each month for a war it leaves to others, as `docs/gdd/Honor System.md`
("Ignoring obligations") describes:

| Case                                                       | Log cause                | Per month |
|------------------------------------------------------------|--------------------------|-----------|
| A country we guarantee fights a defensive war without us   | `honor_ignore_guarantee` | -5 each   |
| A faction ally is at war with a country we do not fight    | `honor_ignore_call`      | -3 each   |

Neither has ever been charged. The conditions in both loops change scope and
then name the loop country `x`, which compiles to `THIS`, the new scope: the
script tests whether a country is at war with itself. This is the mistake of
ticket 61, found by its search and split off by the user's decision, because the
fix changes the balance.

## The fix

Ask from the side of `x`, in both loops (it compiled correctly in both mods):

```
if has_war_with(other) and not has_war_with(ROOT) and not is_in_faction_with(ROOT):
  if not is_subject_of(ROOT) and other not in ROOT.&unmet_guarantees[]:
```

## Effect on the balance

- There is no cap. A member that stays out of a war of ten allies loses 30
  Honor a month, from the second month of the war.
- The ally case does not look at who started the war, so a war of aggression by
  an ally counts too. The guarantee case needs a defensive war.

## Decisions (user, 2026-12-22)

1. The two penalties together cost a country at most 10 Honor a month.
2. Only defensive wars count, for faction allies as for guaranteed countries. A
   war that the ally started costs nothing.

## What to build

1. The scope fix above, in both loops.
2. An ally or a guaranteed country counts only through a country `x` it fights a
   defensive war with (`has_defensive_war_with`, asked of the partner about `x`),
   so a partner that is both attacked and an attacker is judged war by war.
3. The monthly cap over both causes. Guarantees are charged first; allies get
   what is left of the 10. The log shows the amounts really charged, and a cause
   that charges nothing writes no line.
4. `docs/gdd/Honor System.md` ("Ignoring obligations") describes both rules.

## Acceptance criteria

- [ ] The GDD describes both decisions.
- [ ] No country is charged more than 10 a month for both causes together.
- [ ] A war started by an ally is not charged.
- [ ] From the second month of such a war the two causes appear in the log, with
      the agreed amounts; the first month stays free.
- [ ] A subject is not charged.
- [ ] `docs/CHANGELOG.md` of both mods has an entry.
- [ ] Both mods compile; the static checks report no problems.

## Comments

### 2026-12-22: implemented (not committed)

`apply_honor_for_unmet_obligations()` in core, synced to both mods:

- Both loops now ask from `x`'s side. Compiled in both mods (identical):
  `PREV = { has_defensive_war_with = PREV }` (scope: the partner, value: `x`),
  `NOT = { has_war_with = ROOT }`, `NOT = { is_in_faction_with = ROOT }`, `NOT = { is_subject_of = ROOT }`
  (scope: `x`), `add_to_array = { ROOT.unmet_* = PREV }` (value: the partner).
- The ally prefilter is `has_defensive_war()` instead of `has_war()`.
- Cap: `guarantee_penalty = max(-5 * n_g, -10)`, `ally_penalty = max(-3 * n_a, -10 - guarantee_penalty)`.
  A cause left at 0 is skipped by `$add_honor()` and writes no line. Possible ally amounts are 0, 3, 5, 6, 9 and 10,
  so none falls under the macro's log threshold of 2.
- Unchanged: both snapshots (free first month), the subject exemption.
- `docs/gdd/Honor System.md` ("Ignoring obligations") and both changelogs updated.

Note: at Honor -100 a charge still writes a line with `d=0`; this is how `$add_honor()` treats every clamped change.

Checks: both mods compile; `check_if_else` reports no problems; `check_acceptance_static` reports only `[sync]`
drift against the core submodule pin, expected while core is uncommitted.

Needs a game session: the two causes never ran before. Check that the first month is free, that both causes appear
from the second month with the agreed amounts and a total of at most 10, that a war started by an ally and a
subject are not charged, and how often the penalties fire.

### 2026-12-22: Rt56 run to 1941-01-01, reopened

- `honor_ignore_guarantee` was charged to SWI only: -5 in each of 13 months
  (1940-01-01 to 1941-01-01), Honor from 4.45 to -53.25.
- The cap held. The war began on 1939-11-15 and the first charge came on
  1940-01-01, so the first month was free.
- `honor_ignore_call` was never charged; whether it works is not shown.

**Defect.** SWI guarantees both LIE and AUS (the save of 1941-01-01 lists both),
and LIE fights a defensive war against AUS. To help LIE, SWI must attack a
country it guarantees, which costs more. No choice is free of a penalty.

**Decided by the user, 2026-12-22:** an enemy `x` that we guarantee, or with
which we have a non-aggression pact, does not count, neither for a guaranteed
country nor for a faction ally.

- [ ] A partner whose only enemies are countries we guarantee or have a pact
      with costs nothing.
- [ ] If the partner also defends itself against another country, that war still
      counts.
- [ ] The GDD describes the rule; both mods compile; the static checks report no
      problems.

### 2026-12-22: treaty enemies no longer count (not committed)

Both loops skip an enemy `x` that we guarantee or have a non-aggression pact with. Compiled in both mods, in the
scope of `x`: `NOT = { is_guaranteed_by = ROOT }` (we guarantee `x`, not the reverse) and
`NOT = { has_non_aggression_pact_with = ROOT }`. Both are read from the game, not from the stored lists. The rule is
per enemy, because the partner is listed if any other enemy passes. In the SWI case AUS no longer counts.

The GDD section and the existing v0.6.1 changelog line of both mods are extended.

One consequence of the existing two-snapshot rule: a partner that starts to count because our treaty with `x` ended is
free for that first month.

Checks: both mods compile; `check_if_else` reports no problems; `check_acceptance_static` reports only `[sync]` drift
against the core submodule pin, expected while core is uncommitted.

Needs a game session: a guarantor of both sides (the SWI, LIE, AUS setup) pays nothing; a partner also defending
against a third country still costs; `honor_ignore_call` has not been seen to fire yet.

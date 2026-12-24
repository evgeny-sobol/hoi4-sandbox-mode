# 63 - The monthly penalties for ignored obligations never apply

Status: resolved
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

- [x] The GDD describes both decisions.
- [x] No country is charged more than 10 a month for both causes together.
- [x] A war started by an ally is not charged.
- [x] From the second month of such a war the two causes appear in the log, with
      the agreed amounts; the first month stays free.
- [x] A subject is not charged.
- [x] `docs/CHANGELOG.md` of both mods has an entry.
- [x] Both mods compile; the static checks report no problems.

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

- [x] A partner whose only enemies are countries we guarantee or have a pact
      with costs nothing.
- [x] If the partner also defends itself against another country, that war still
      counts.
- [x] The GDD describes the rule; both mods compile; the static checks report no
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

### 2026-12-22: second Rt56 run to 1941-01-01, reopened

`honor_ignore_guarantee` was charged 22 times, -5 each:

| Charged | Months | Period                   | Partner | How the partner entered the war                         |
|---------|--------|--------------------------|---------|---------------------------------------------------------|
| AFG     | 14     | 1939-12-01 to 1941-01-01 | TUR     | as an ally of POL (save: reason `ally`)                 |
| BEL     | 5      | 1939-12-01 to 1940-04-01 | ENG     | through a guarantee (save: reason `guarantee`)          |
| CHI     | 3      | 1939-07-01 to 1939-09-01 | GER     | most likely as an ally of NOR, attacked by DEN in May   |

The log does not name the partner. For AFG and BEL it follows from the save of
1941-01-01 and the dates (GER declared war on POL at 02:00 on 1939-10-11, TUR
and ENG are at war with GER from 03:00). For CHI the war is over and it is
inferred from the log only.

**Defect.** The game counts a partner that joins the defending side as being in
a defensive war. So a guarantor pays although nobody attacked the country it
guarantees.

The treaty-enemy rule was not exercised: AUS and LIE were not at war.
`honor_ignore_call` has still never been charged.

**Decided by the user, 2026-12-22:** only a war in which the enemy attacked the
partner itself counts, for guaranteed countries and faction allies alike. A
partner that joined someone else's war costs nothing.

- [x] First find out how a script can tell the country that was attacked from
      one that joined the defending side. If there is no reliable way, stop and
      report.
- [x] A guaranteed country or ally that joined a war as an ally, a guarantor or
      an overlord or subject of the attacked country costs nothing.
- [x] An ally or guaranteed country that was attacked itself still counts, also
      in wars started by scripts (focuses, events, the scenarios).
- [x] The free first month, the treaty-enemy rule, the subject exemption and the
      cap of 10 a month stay.
- [x] The log names the partner and the enemy behind each charge.
- [x] The GDD and the v0.6.1 changelog of both mods describe the rule; both mods
      compile; the static checks report no problems.

### 2026-12-22: research, attacked or joined (no code written)

**No way is proven, so nothing was built.**

Documented (the game's `documentation/` and `common/on_actions/_documentation.md`):

- `has_defensive_war_with` says only "One country has defensive war against other country". The runs show that a
  joiner of the defending side passes it.
- `has_war_with_wargoal_against`: "Checks if country has a war started with a wargoal against the target."
- `on_declare_war`, `on_war_relation_added` and `on_war` exist. No trigger, effect or dynamic variable for "who was
  attacked" was found; no script reader was found for the `reason` the save keeps.

Vanilla usage:

- `on_declare_war`: ROOT attacker, FROM "war target".
- `on_war_relation_added`: ROOT "attacking side", FROM "defending side", for every new pair at war, so it does not
  separate the attacked from a joiner.
- Several vanilla files comment that `on_war_relation_added` fires after `on_declare_war` and "is triggered ALWAYS",
  which hints that `on_declare_war` is not.
- `has_war_with_wargoal_against` is used in one AI strategy and in peace conference files. None of these uses shows
  what it returns for a country that joined.

Candidates, both unproven:

| Way                                                      | For                                      | Unproven or missing                                                                                |
|----------------------------------------------------------|------------------------------------------|----------------------------------------------------------------------------------------------------|
| `x = { has_war_with_wargoal_against = partner }`         | no storage; peace, annexation, old saves | whether x gets a goal against a joiner; script wars and civil wars; goals justified during the war |
| `on_declare_war` stores on FROM that ROOT attacked it    | the hook names the target                | whether it fires for scripted `declare_war_on` and civil wars; wars older than the change          |

Suggested next step (not built): a log-only line, as in ticket 62. For every partner and enemy the monthly pass would
charge, log `has_war_with_wargoal_against`, and log every `on_declare_war` pair. One run with an attacked partner, a
joined partner and a scripted war decides between the two. The criterion "the log names the partner and the enemy"
would be met by the same line.

### 2026-12-22: the logs already answer it, build on `on_declare_war`

No probe run is needed. The mod's own lines in the two Rt56 runs of 2026-12-22
show when `on_declare_war` fires (`apply_honor_on_declare_war()` and
`apply_rivalry_on_declare_war()` run there):

| Case                  | Fires | Evidence                                                                    |
|-----------------------|-------|-----------------------------------------------------------------------------|
| Direct attack         | yes   | 1939-10-11 02:00 GER on POL: `honor_war_break_pact_window`                  |
| War of a scenario     | yes   | `honor_scenario_exempt` and `sc_ignite`: POL on LIT, ITA on FRA             |
| Civil war             | yes   | `cw_declare` for PRU, ETH, SPR, EGY, SOV, JAP, USA, AUS                     |
| Joiner, as ROOT       | no    | ENG at war with GER from 03:00, GER its rival at 50: no line for ENG        |
| Joiner, as FROM       | no    | IRE at war with GER from 03:00, IRE a rival of GER at 100: no line for GER  |

A joiner in either role would have written `rivals_war_support_declare`, which
needs only a rival at 50 or more. In a civil war both directions can fire in
the same hour (AUS and D08, 1939-11-15), so the store alone does not say who
attacked; `has_defensive_war_with` stays as the second condition.

Not shown: wars that a focus or event starts with `declare_war_on` outside the
scenarios. If the hook does not fire there, the partner costs nothing, which is
the harmless side to fail on. The same holds for wars older than the change.

### 2026-12-22: attacks recorded from `on_declare_war` (not committed)

- `sandbox_remember_attack()` (`on_declare_war`) adds ROOT to FROM's `sandbox_attackers[]`;
  `sandbox_forget_ended_attacks()` (weekly) drops those no longer at war with the country.
- Both loops of `apply_honor_for_unmet_obligations()` use one trigger, `sandbox_is_ignored_enemy` (scope `x`, PREV the
  partner). It adds `is_in_array = { PREV.sandbox_attackers = THIS }` to the conditions kept from before.
- Log: `#sandbox <date> <TAG> honor_ignore_enemy cause=guarantee|call partner=<TAG> enemy=<TAG> t=<month>`, gated by
  `sandbox_log_honor`, written for partners in both snapshots of a cause that charged something.
- With the cap, a cause charged only in part lists all of its partners; which of them is "unpaid" is not defined.
- GDD and the existing v0.6.1 changelog line of both mods updated.

Wars older than the record cost nothing. A war that ends and starts again within one week keeps the old entry.

Checks: both mods compile; `check_if_else` reports no problems; `check_acceptance_static` reports only `[sync]` drift
against the core submodule pin, expected while core is uncommitted.

Needs a game session: a joiner costs nothing; an attacked partner costs from the second month, with matching
`honor_ignore_enemy` lines; a scenario war counts; whether a focus or event `declare_war_on` outside the scenarios is
recorded.

### 2026-12-22: Rt56 run to 1941-01-01 with the fix, reopened for civil wars

`honor_ignore_call` was charged for the first time, 49 times, -3 each, with a
matching `honor_ignore_enemy` line:

| Charged | Months | Partner | Enemy | Total |
|---------|--------|---------|-------|-------|
| ITA     | 13     | POL     | D09   | -39   |
| HUN     | 13     | POL     | D09   | -39   |
| AUS     | 11     | POL     | D09   | -33   |
| SPR     | 7      | POL     | D09   | -21   |
| CHI     | 5      | PRC     | HUN   | -15   |

- The first month is free: the Polish civil war began on 1939-06-15, the first
  charge came on 1939-08-01.
- `honor_ignore_guarantee` was never charged, so the guarantee side, the cap and
  the treaty-enemy rule are not shown.
- Whether a partner that only joined a war was present is not checked for the
  guarantee side.

All charges but those of CHI are for a civil war: D09 are the rebels of POL.

**Decided by the user, 2026-12-22:** staying out of a partner's civil war costs
nothing, neither for a guaranteed country nor for a faction ally.

- [x] The other side of the partner's own civil war does not count as an enemy.
      This includes civil wars with more than two sides (Spain) and those the mod
      marks itself because the game does not know them as civil wars (USA).
- [x] A foreign country that attacks the partner during its civil war still
      counts.
- [x] The GDD and the existing v0.6.1 changelog line of both mods say so; both
      mods compile; the static checks report no problems.

### 2026-12-22: a partner's civil war costs nothing (not committed)

`sandbox_is_ignored_enemy` also asks `not sandbox_is_civil_war_opponent` (scope `x`, PREV the partner). The new trigger
is true for: an `x` with `has_civil_war` that shares an original tag with the partner
(`any_country_with_original_tag`, which covers every side of Spain and two rebel sides), a listed pair
(`sandbox_cw_pair_partner`), or the marked war (`sandbox_marked_civil_war_opponent`). Judged per pair, so a foreign
attacker of the partner still counts. GDD and the existing v0.6.1 changelog line of both mods updated.

Not proven: that `any_country_with_original_tag` given a dynamic `x` uses its original tag (the mod's backing code
already relies on it).

Checks: both mods compile; `check_if_else` reports no problems; `check_acceptance_static` reports only `[sync]` drift.

Needs a game session: no charge for a partner's civil war (rebel as enemy, and government as enemy of a rebel partner),
Spain and the USA war included; a foreign attacker still charged.

### 2026-12-23: game check, Rt56 run to 1941-01-22, closed

- **Guarantee side.** JAP attacked CHI on 1940-03-07. GER guarantees CHI, has no
  treaty with JAP and stayed out: -5 a month from 1940-05-01 to 1941-01-01, nine
  charges, each with its `honor_ignore_enemy` line. The first month was free.
- **A partner's civil war is free.** POL has fought D10 since 1940-09-14. The save
  lists D10 among the attackers of POL. FRA is in the faction of POL, is not at war
  with D10 and has no treaty with it, and was not charged.
- `honor_ignore_call` for a foreign attacker was seen in the earlier runs only.

Not seen in a game, resting on the compiled script: the cap of 10 a month, an enemy
with whom the charged country has a treaty, and the civil wars of Spain and the USA.

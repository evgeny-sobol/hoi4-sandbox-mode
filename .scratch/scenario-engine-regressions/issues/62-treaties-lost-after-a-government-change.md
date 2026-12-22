# 62 - Treaties lost after a government change cost Honor

Status: needs-triage
Type: research
Blocked by: none

## Problem

Some countries lose guarantees and non-aggression pacts within a week of a
government change, theirs or their partner's. The weekly check cannot tell this
from a withdrawal, so both sides can be charged -10
(`honor_withdraw_guarantee`). What ends the treaties is not known.

Evidence, Rt56 session of 2026-12-22 (run to 1942-01-01):

| Date       | Government change | What was lost by the next weekly check                      |
|------------|-------------------|-------------------------------------------------------------|
| 1938-04-01 | TUR               | guarantees TUR/AFG both ways, -10 for each side; their pact |
| 1940-07-27 | TUR               | ENG's guarantee of TUR, -10 for ENG; pacts with ALB, TAN    |
| 1940-12-28 | NXM               | pacts with 11 countries                                     |
| 1941-01-24 | XSM               | pacts with 11 countries                                     |
| 1941-09-21 | KAR, KYR          | pacts with 14 countries each                                |

- 18 of 188 government changes after 1936-02-01 were followed by a loss within
  7 days. For a random week of the same countries it is 0.7%.
- 192 of 385 `honor_pact_dropped` lines and 3 of 14 `honor_withdraw_guarantee`
  lines have a government change of one side in the 7 days before them.
- Most government changes end nothing (FRA kept its 6 guarantees in September
  1937), so a further condition must exist.
- The earlier run of the same day has a possible case: IRQ changed government on
  1940-03-28, and ENG and IRQ lost their guarantees by 1940-04-01.

Ruled out so far: the TUR/AFG block in Rt56 `on_government_change` is marked
(ticket 57) and would have written `honor_guarantee_lapsed`; no such line was
written for 1938-04-01.

Confounder: a war in the same week also ends treaties (ticket 61). The losses of
September 1941 in Central Asia were not checked for one.

## Questions

1. What ends the treaties: the engine, a script, the AI cancelling them in
   diplomacy, or a war?
2. What separates the changes that end treaties from those that do not (old and
   new ideology, election or coup, faction, war)?
3. Do vanilla and Rt56 differ?

For the user, after question 1: who pays, if anybody. ADR-0020 charges the
country that decided; a new government that cancels the treaties of the old one
is a decision only if it was a choice.

## Comments

# 62 - Treaties lost after a government change cost Honor

Status: needs-info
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

### 2026-12-22: the likely cause is becoming a subject, not the government change

The same log was read again. In most cases the country became a subject, or got
another overlord, at the time of the loss. The new overlord usually changes the
government too, so the government change is a side effect.

| What happened                         | Cases | Countries                                                       |
|---------------------------------------|-------|-----------------------------------------------------------------|
| Became a subject or changed overlord  | 12    | TUR (twice), MON, SIC, IRQ, NXM, XSM, KAR, KYR, CRI, CIN, UZB   |
| A civil war began on the same day     | 2     | TIB, AUS                                                        |
| Not explained, one or two pacts each  | 4     | MAL, ZIM, BOT, CRO                                              |

How it was seen: the log has no line for the start of subject status. It was
inferred from `honor_ignore_skip_subject` (written monthly, only while the
overlord is at war) and, for IRQ, from `rivals_clear_subject` with SAU. NXM was
an overlord itself on 1940-12-01 and a subject of CHI on 1941-01-01; it lost its
pacts by 1940-12-30.

This is a match of dates, not a proof:

- SHX became a subject of CHI in April 1938 and logged no loss. Whether it had
  treaties to lose was not checked.
- For MON, SIC, KAR, KYR, CRI, CIN and UZB the first subject line comes up to
  three weeks after the loss, because the line is monthly.
- MAL and CRO were subjects before their loss. ZIM and BOT left the faction of
  CAN in the same week.

`NAP_EXPIRY_MONTHS = 48` in the vanilla defines was taken for a cause of lost
pacts. That is wrong, see the correction below.

### Next steps

1. A diagnostic log line for the start of subject status (given to the worker).
2. A test in the game by the user, in a new paused game: give ARG and PRU a pact
   with BRA and a guarantee from CHL, make ARG a subject of SOV with `puppet`,
   change the ruling party of PRU with `set_politics`, and compare their
   treaties a day later. The cause is confirmed if only ARG loses them.
3. Decided by the user, 2026-12-22: when a country is made a subject, nobody
   pays for the treaties that end with it, neither the new subject nor its
   partners. The fix waits for the cause to be confirmed (steps 1 and 2).

### 2026-12-22: step 1, the diagnostic line (not committed)

Event `honor_subject_start`, gated by `sandbox_log_honor` in sandbox mode. Logging only.

| Field               | Meaning                                                                           |
|---------------------|-----------------------------------------------------------------------------------|
| `overlord`          | the new overlord                                                                  |
| `old`               | `source=weekly` only: the overlord stored a week ago, or `none`                   |
| `source`            | `on_puppet` (that hour) or `weekly` (before the dropped obligations of that pass) |
| `guarantees`        | guarantees the country gives now, read from the game                              |
| `guaranteed_by`     | guarantees it receives now (added: a lost incoming guarantee charges the giver)   |
| `pacts`             | non-aggression pacts now                                                          |
| `stored_guarantees` | size of `guaranting[]` from the last weekly pass                                  |
| `stored_pacts`      | size of `na_pacts[]` from the last weekly pass                                    |

Example (made-up values):

```
#sandbox 09:00, 1 April, 1938 TUR honor_subject_start overlord=SOV old=none source=weekly guarantees=0 guaranteed_by=0 pacts=0 stored_guarantees=1 stored_pacts=2 t=27
```

The stored overlord (`sandbox_subject_overlord`) is updated weekly in sandbox mode even with the log flag off, so a
flag set mid-game reports no stale change.

### 2026-12-22: Rt56 run to 1941-01-01, with the new line

**Becoming a subject.** 11 countries logged `honor_subject_start`. Three had
pacts in the stored list, and at the time of the line none was left:

| Date       | Subject | Overlord | Stored pacts | Pacts now | Dropped lines             |
|------------|---------|----------|--------------|-----------|---------------------------|
| 1937-01-31 | SIC     | CHI      | 1            | 0         | with CHI, the overlord    |
| 1937-11-28 | SYR     | FRA      | 2            | 0         | with IRQ and EGY          |
| 1938-08-14 | POR     | ITA      | 1            | 0         | none                      |

- The other eight had nothing to lose. No subject kept a treaty.
- `on_puppet` fired for SYR only; the weekly comparison caught all 11. A fix
  cannot rest on `on_puppet` alone.
- SYR is the one clear case with third parties.

**Joining a faction, a second likely cause.** A guarantee seems to end when the
two sides are members of different factions:

| Date       | Charged, -10 each | What happened                                                      |
|------------|-------------------|--------------------------------------------------------------------|
| 1936-11-15 | SOV, for SIK      | SIK is in the faction of PRC, whose leader date is 1936-11-14      |
| 1940-12-09 | TUR and AFG       | TUR is in the faction of ENG on 1941-01-01; AFG leads its own      |

In the save of 1941-01-01 no guarantee connects two different factions. This is
a match, not a proof. The date on which TUR joined is not in the save; its wars
with the enemies of that faction start on 1940-12-03 and 1940-12-04.

The fourth charge of the run, ENG for AUS on 1939-01-08, is correct: ENG yielded
to the ultimatum of ITA, which drops its guarantees.

**Correction.** The note above that pacts end by themselves after 48 months is
wrong. The save of 1941-01-01 still lists 14 pacts past their `end_date`, among
them AFG with TUR (1940-01-01).

**Decided by the user, 2026-12-22:** when a guarantee ends because a side joins
another faction, nobody pays, as when a country is made a subject.

Next: the test in the game also covers factions (two countries with a mutual
guarantee join different factions). No fix before the causes are confirmed.

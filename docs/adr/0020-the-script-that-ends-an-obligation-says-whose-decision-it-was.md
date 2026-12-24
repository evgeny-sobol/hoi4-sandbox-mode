# The script that ends an obligation says whose decision it was

Status: accepted

## Context

The mod finds a guarantee or a non-aggression pact that is gone by comparing
weekly snapshots. The engine has no hook for the end of either and no trigger that
tells who ended it. So the guarantor paid 10 Honor for every guarantee that
disappeared, also when a focus of the guaranteed country or an event nobody chose
had ended it, and after a pact ended both partners stayed liable for a betrayal
for 6 months, also the one whose partner had torn it up.

## Decision

Honor judges only a country's own decision, made in diplomacy or in a script
(decided 2026-12-22).

- A vanilla or Road to 56 script that ends an obligation without the decision of a
  country it bound is marked where it does so, by an overlay. The mark releases
  that country at once: no charge and no 6-month window.
- An event whose recipient has a single option is no decision of the recipient.
- A bound country that started the chain of events (by its focus, decision or
  demand) decided the end, whoever gets the last event. It pays for its own
  guarantee and stays liable for its pact; only the other side is released. An
  offer or a request for something else is no such start: if the country that
  gets it has a real choice, that country decided.
- For a pact, the side that ended it stays liable for 6 months and the other side
  is released. If neither side decided, both are released.
- An end with no mark is treated as before: the guarantor pays, and both pact
  partners stay liable. An end made in diplomacy always falls here.
- A country does not pay for ending a guarantee another country gave it, and
  ending a pact without a war stays free.

## Considered Options

- **Read the opinion modifier `betrayed_guarantee` (rejected).** One Rt56 decision
  sets it, no vanilla script does.
- **Exempt a week after a change of government (rejected).** It looked right on the
  dates of one run, but the scripts that fit two of its four cases were the
  guarantor's own choice. It would also give a human a free week.
- **Exempt every end whose cause is unknown (rejected).** A guarantee dropped in
  diplomacy would cost nothing.

## Consequences

- The list of marked scripts has to follow the game and Rt56. A check script
  compares the sites with a baseline and reports new ones.
- A script nobody has marked still charges a country unfairly. The log shows the
  marks that worked, so a missing one can be found.

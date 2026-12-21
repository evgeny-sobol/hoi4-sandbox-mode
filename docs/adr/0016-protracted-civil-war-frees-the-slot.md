# A protracted civil war frees the civil-war slot

Status: accepted

## Context

ADR-0006 exempts a focus ignition from the AI civil-war cap and the cooldown,
but keeps it in `sandbox_civil_war_count`: a running focus ignition occupies
the only slot for as long as it runs. A war the live arc requires does the same
(`docs/gdd/Civil Wars.md`, "Live-arc exemption"). ADR-0015 took the Spanish
Civil War out of the count because a long mandatory war locked the optional
ones out for years.

Any counted war can run that long. In a vanilla session run to July 1940, the
Hungarian focus ignition `wuw_HUN_reviving_the_spirit_of_1848` started on
1937-10-27 and was still running when the session ended, so it held the slot
for almost three years. No capped fuse got a turn in that time:
`MEX_mission_cedillos_rebellion` and `CHL_nacista_coup_attempt` were deferred
219 times each, the Estonian Vaps missions about 200 times,
`POL_peasants_strike` 173 times and the Persian fuse 134 times, once a week.

## Decision

A civil war that has occupied the slot for 12 months becomes a protracted civil
war and no longer counts in `sandbox_civil_war_count` (decided 2026-12-21).

- The rule does not ask what started the war. It covers a focus ignition, an
  event/mission ignition, a war the live arc requires and a war a human runs.
  The Spanish Civil War is not counted at all (ADR-0015).
- The clock starts at the first recount that sees the war, so up to a week
  after it breaks out. It resets when the war ends, so a later civil war of the
  same country gets its own 12 months.
- The threshold is 12 months and is hard-coded. It is not a game rule, and it
  does not follow an arc's `civil_war_max_months` (ADR-0014): that limit decides
  when an arc derails, not when the slot frees.
- When the count drops to 0 because a war became protracted, the cooldown is
  rolled, as it is when a counted war ends.
- `cw_protracted` is logged once per war, followed by the `cw_count` line.
- The war itself is untouched: it runs on, majors keep backing its sides, and
  the arc derail keeps its own month count.

This amends ADR-0006 ("A running focus ignition still occupies the slot") and
ADR-0015 ("Focus ignitions ... and wars a live arc requires still take the
slot"): such a war occupies the slot until it becomes protracted.

## Considered Options

- **Keep the slot taken until the war ends (rejected).** This is what ADR-0006
  wrote. A branch whose war stalls then locks out every optional war for the
  rest of the session.
- **A focus ignition takes no slot, as Spain does (rejected).** It reverses the
  option ADR-0006 rejected, needs the origin of each war recorded at the
  ignition site, and still leaves a long event/mission war or arc war holding
  the slot.
- **Raise the cap to 2 (rejected).** It doubles the pile-up in the ordinary
  case, not only when a war stalls.

## Trade-off

One rule covers every kind of counted war, the counter needs only the month it
first saw each war (not its origin), and the 12 months are the default the arc
derail already uses. The cost: in a long session several protracted wars can
run side by side, about one more per year plus the cooldown. That cost is
accepted.

## Consequences

- The counter keeps a start month per counted war, cleared when that war ends.
  It still records no origin, so the reason ADR-0006 gave against origin memory
  stands.
- `cw_count` can drop while every war still runs. The `cw_protracted` line just
  before it tells that drop from a `cw_end`.
- A save loaded while a war runs: the war has no start month yet, so it gets a
  full 12 months from the first recount after loading. Accepted.
- `CONTEXT.md` gains the term "Protracted civil war", and
  `docs/gdd/Civil Wars.md` describes the rule in the counter, the exemptions,
  the cooldown, the log table and the acceptance checklist.

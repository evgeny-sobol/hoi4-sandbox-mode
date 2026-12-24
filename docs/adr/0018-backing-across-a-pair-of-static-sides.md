# Backing across a pair of static sides

Status: accepted (amends ADR-0017)

## Context

ADR-0017 joins the sides of a civil war by their original tag: the legitimate
government is the side with the war's original tag, and the rival side is found
among the countries of that tag. Some wars are made between two static tags with
`add_civil_war_target`, so the sides have different original tags and neither is
the legitimate government. In the Road to 56 these are PAL / ISR (the collapse of
the Mandate of Palestine), EGY / SUD and VEN / VCW (ticket
`scenario-engine-regressions/56-palestine-civil-war-takes-two-slots`). Backing
saw two wars: a major whose government matched both sides backed both, and the
rival search found nothing (`cw_support ... rival=0`). Vanilla has no such pair.

The user picked backing only for that ticket (2026-12-21): the counter, the cap
and the `cw_declare` / `cw_end` lines stay as they are, and the pair still reads
`cw=2`. The user then picked the two open points on 2026-12-21: pairs are
found by a fixed list, and a major that matches both sides of a pair backs
neither.

## Decision

Each mod lists its pairs in `sandbox_cw_pair_partner`
(`common/scripted_triggers/99_sandbox_scenario_triggers.hsl`, a per-mod file that
`sync_core.py` never overwrites). THIS is the other side and PREV the side asked
about. The shared backing code calls it in both mods; vanilla defines it as
`always(no)`, Rt56 lists PAL / ISR, EGY / SUD and VEN / VCW. The partner must
read `has_civil_war()` and be at war with the side asked about.

- The kin side of a listed side is held back while its partner rules the major's
  government group, and while the major's ledger holds the partner. So a major
  that matches both sides of a pair backs neither, which is ADR-0017's rule for a
  war with no legitimate government; a major that matches one backs that one.
- The rival side of a listed side is its partner. The walks by original tag
  still run after it and override it, so a war that has dynamic sides keeps the
  rival it had.
- Both the AI sweep and `Back Kin Side` read `sandbox_cw_kin_candidate`, so
  both follow the rule.

## Considered Options

- **A generic rule: two static sides that both read `has_civil_war()` and fight
  each other (rejected by the user).** No list to maintain and it would catch a
  pair added later, but it cannot tell a pair from two unrelated wars whose
  static sides fight each other (for example ISR at war with EGY while both
  pairs run): they would read as one war and a major would back at most one side
  across them.
- **A flag set when the war is made.** Works only for the Palestine collapse,
  which the mod fires itself; EGY / SUD and VEN / VCW run from workshop events
  the mod cannot wrap. Not taken.
- **The side that holds the original country's capital, or a per-pair choice of
  the legitimate side.** Need the original country of each pair, and for
  Palestine a decision about which side is legitimate that is a setting
  question, not a code fact. Not taken; the list can carry it later.

## Trade-off

The list is exact and has no false positives, but it is a list: a pair Rt56 adds
later (or another mod makes) is not known until someone adds it, and until then
the old behaviour holds for it (both sides backed, `rival=0`).

Amended 2026-12-24: a civil war counts only while it is fought by two sides the
mod knows, so a pair that is not on the list is neither counted nor backed.

## Consequences

- A major that matches both PAL and ISR (EGY and SUD, VEN and VCW) backs
  neither. The real government of EGY / SUD and VEN / VCW gets no backing from a
  major that matches both sides.
- A pair of one match now has a rival: `cw_support` prints the partner and the
  `cw_back_rival` opinion is applied.
- A major that backed one side of a pair before the change keeps it until the
  war ends, and gets no second side of it.
- Spain is not affected: it is not on the list, and SPA, SPB, SPC and SPD are in
  no `country_tags` file, so they are taken to be dynamic tags with the original
  tag SPR (an inference, not seen in a run).
- The counter, the cap, the cooldown and the `cw_declare` / `cw_end` lines are
  unchanged.
- `docs/gdd/Civil Wars.md` describes the rule and `CONTEXT.md` has the term
  "Pair war".

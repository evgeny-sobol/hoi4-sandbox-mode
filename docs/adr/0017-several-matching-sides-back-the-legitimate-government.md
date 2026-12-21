# Several matching sides: back the legitimate government

Status: accepted, amended by ADR-0018

## Context

Civil-war backing tested every side of every civil war on its own: a major
backed each side whose ruling government group matched its own. When two or
more sides of one war shared that group, the major backed all of them, each
with its own opinion bonus, military access, AI aid and monthly equipment.

In an Rt56 session run to January 1940, ENG, USA and HOL backed both sides of
the Polish civil war, five majors backed both sides of the Turkish one, and four
majors backed the Spanish Republic and two of its rebel sides at once. A war
whose sides all shared one group also gave no rival side.

## Decision

A major backs at most one side of a civil war (decided 2026-12-21).

- When exactly one side matches the major's government group, that side is
  backed, as before.
- When two or more sides match, the major backs only the legitimate government:
  the side whose tag is the war's original tag.
- When the legitimate government is not among the matching sides, the major
  backs no side of that war.
- The rival side is a side of the same war that is at war with the backed side.
  When several qualify, one of another government group is preferred.
- The rule holds for the AI sweep and for a human's `Back Kin Side`: both read
  `sandbox_cw_kin_candidate`.

## Considered Options

- **Back no side of an ambiguous war (rejected by the user).** A government and
  its own breakaway of the same group would get no backing from that group.
- **Keep backing every matching side and only document it (rejected by the
  user).** A major would keep arming both sides of one war.

## Trade-off

The legitimate government is one test on the tag and needs no memory. The cost:
a war can leave a major out although two of its sides share the major's
government, and a war whose original government is gone has no legitimate
government at all.

## Consequences

- The choice stays frozen (only a war end, the backer's own government change
  or a human's `Withdraw Backing` drops it), so a major that holds a side of a
  war takes no other side of it, even when a side changes government and another
  one starts to match.
- A matching legitimate government that is at war with the major leaves the
  major with no backing in that war. It does not pass to a rebel.
- A backing enrolled before this change stays until its war ends, two sides of
  one war included. No migration.
- An unresolved rival prints as `rival=0` in `cw_support`. A war the major
  skips writes no line.
- `CONTEXT.md` gains the term "Legitimate government" and sharpens "Kin side"
  and "Rival side", and `docs/gdd/Civil Wars.md` describes the rule.

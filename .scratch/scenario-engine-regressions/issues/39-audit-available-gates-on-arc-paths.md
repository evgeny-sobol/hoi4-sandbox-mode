# 39 - Audit availability conditions on arc paths

Status: ready-for-agent
Type: research
Blocked by: none

## Question

Which arc paths hold a condition that the arc does not satisfy by itself and
that may never come true?

A path can be open in the focus tree and still be out of reach: a key focus or
one of its prerequisites has an `available` condition of that kind. The closed
path test of ticket 37 does not see it.

## Decisions

- A finding is only a condition that may never come true: a one-shot story
  flag, a required country leader, an external event chain.
- Temporary conditions are not findings: war, being a subject, control of a
  state, army size. The aggressor can wait for them.
- Method: read the scripts. Run a pinned session only where the code leaves the
  answer unclear.
- Output: a table of findings in this ticket and one new ticket per fix. This
  ticket changes no code.

## Scope

Every wired arc and variant: the key focuses and their prerequisites,
`available`, `allow_branch` and `bypass`. `_sandbox-r56` is audited separately;
its focus trees differ.

## Candidates from a first scan (not verified)

- Arc 19: `ENG_concessions_to_the_trade_unions`, a key focus of both variants,
  tests the flags of the abdication crisis.
- Arc 17: `SOV_consolidate_power` needs the global flag
  `SOV_soviet_civil_war_over`.
- Arc 3: several JAP focuses wait for story flags.

The known case, the arc 13 flag `TUR_ottoman_officers_invited_back`, is handled
in ticket 37.

## Acceptance

- [ ] Every arc and variant is audited in both mods.
- [ ] Each finding is in the table with its arc, focus, condition and why it
      may never come true.
- [ ] Each fix has its own ticket.

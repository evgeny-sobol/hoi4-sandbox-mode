# 39 - Audit availability conditions on arc paths

Status: resolved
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

- [x] Every arc and variant is audited in both mods.
- [x] Each finding is in the table with its arc, focus, condition and why it
      may never come true.
- [x] Each fix has its own ticket.

## Answer

| Arc (vanilla / Rt56) | Focus                                          | Condition                   | Why it may never come true                     | Ticket |
|----------------------|------------------------------------------------|-----------------------------|------------------------------------------------|--------|
| 4 / 4                | `SOV_restoration_and_development`              | fourth plan flag            | set only after a peace conference              | 40     |
| 6 / 6                | `ENG_the_kings_party`                          | Edward married Wallis       | needs refusal to abdicate; never if historical | 41     |
| 19 / 21              | `ENG_concessions_to_the_trade_unions`          | no refusal to abdicate      | one-shot 1936 event                            | 41     |
| - / 18b              | `GER_kill_hitler`                              | old German tree rule        | excludes the rule the root needs               | 42     |
| - / 18               | `GER_found_the_german_interim_government`      | Valkyrie flags              | decision chain off the path                    | 43     |
| 5, 18 / -            | `FRA_utilize_the_leagues` and others           | not `review_foreign_policy` | permanent once taken                           | 44     |
| 4 / 4                | `SOV_third_five_year_plan`                     | not curtailment             | permanent once taken                           | 44     |
| 5a / 20              | `FRA_army_reform`, `FRA_fascist_threat`        | a starting spirit is gone   | removed only off the path                      | 45     |
| 17 / 19              | `SOV_beaten_but_not_defeated`                  | no great purge yet          | the counter never falls                        | 46     |
| 15b / -              | `CHI_avoid_another_crisis`                     | a JAP mission is active     | another country, time limit                    | 47     |
| 3b / 3b              | `JAP_formalize_japan_china_manchukuo_alliance` | China accepted demands      | another country's choice                       | 48     |

The candidates of the first scan: arc 19 is in the table; `SOV_consolidate_power`
is not a finding, because `SOV_the_hands_do` on the same path starts the war
that ends it; the JAP story flags come from JAP's own missions and events.

Unclear from the code, so only a pinned run can settle them (no tickets):

- arc 17: `SOV_embrace_the_black_hundreds` needs a start state for the rising,
  chosen by a SOV decision;
- arc 19: the government turns communist through a trade union mission;
- arc 8: the Sanation opposition spirits (vanilla) and the power balance (Rt56);
  `POL_lithuanian_annexation` also waits for GER's Anschluss (vanilla);
- arc 3: the Aizawa trial and the Harakiri debate come from JAP missions;
- Rt56 arc 5: no deflation spirit for `FRA_the_new_continental_system`.

Not findings: the Turkish multi-party election chain of arc 13 (the observer
session passed it); leaders that rule from the start (Mussolini, Ibn Saud,
Lopez), lost only if the government changes.

## Method and limits

- A script listed, for every wired arc and variant in both mods, each key focus
  and each focus no legal choice can avoid, with `available` or `allow_branch`
  conditions that are not plainly temporary. I read that list and traced the
  suspect flags to their sources.
- A condition on one of several alternative parents is not listed.
- `bypass` was not read: it can only let a focus be skipped.
- Government conditions were taken as met when the path or the arc gate brings
  that government.
- No game run.


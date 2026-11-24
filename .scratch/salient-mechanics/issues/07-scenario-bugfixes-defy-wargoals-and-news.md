# 07: Scenario arc bugfixes, Defy wargoal parity, and world news broadcasts

Status: ready-for-agent
Type: task
Blocked by: None (can start immediately)

## What to build

Repair variant routing and missing `Defy` wargoals in the shipped scenario arcs,
and broadcast `crises` and `peak` escalations via diegetic world `news_event`s
in both `_sandbox` and `_sandbox-r56`.

- **Fix `Defy` wargoal parity**: in `nazi_germany`, `fascist_italy`, and
  `militarist_japan` (both mods), make the `Defy` option of every peak ultimatum
  grant the aggressor a wargoal against the defying target
  (`$create_wargoal(PREV, topple_government)`), matching `napoleonic_france`,
  `soviet_west`, and `monarchical_great_britain`.
- **Fix variant-blind `crises` triggers and swapped `nazi_germany` targets**:
  - Make the phase-1 `crises` fire functions and event rivalry boosts respect
    `global.sandbox_target_variant` in `nazi_germany` (variant A heats `CZE`,
    variant B heats `FRA`) and `fascist_italy` (variant A heats `ENG`, variant B
    heats `YUG`), plus audit the remaining four shipped arcs in both mods for
    any hardcoded variant-A tag in phase 1.
  - Fix the swapped/shared `nazi_germany` ultimatum events and localisation so
    `CZE`, `POL`, `FRA`, and `ENG` each receive prose naming their own capital
    and disputed frontier (no more `CZE` or `FRA` reading Warsaw/Corridor text
    or `POL`/`ENG` reading Paris text).
- **Broadcast world `news_event`s (`major = yes`)**:
  - Fire one world `news_event` per arc when the aggressor escalates at the
    `crises` rung (phase 1) and one when peak ultimatums are dispatched at the
    `peak` rung (phase 2), in both `_sandbox` and `_sandbox-r56`.
  - Keep all prose strictly diegetic (naming capitals, rulers, and frontiers;
    never mentioning "scenario", "arc", or "variant" per `CONTEXT.md`:
    `Crisis`).
- Recompile both mods, ensure `99_sandbox_l_english.yml` keeps UTF-8 with BOM in
  both mods, and update the Scenarios GDD chapter where it noted the missing
  GER/ITA/JAP wargoals.

## Acceptance criteria

- [ ] Every peak ultimatum's `Defy` option across all six shipped arcs in both
      `_sandbox` and `_sandbox-r56` grants the aggressor a wargoal against the
      defying target.
- [ ] Rolling variant B in `nazi_germany` or `fascist_italy` fires `crises` even
      if `CZE` or `ENG` no longer exists, adds `+10` rivalry against the live
      variant's target, and shows matching frontier prose on every ultimatum.
- [ ] Every human country in the session receives one diegetic world
      `news_event` at `crises` and one at `peak` (at most two broadcasts before
      resolution).
- [ ] Localisation files retain UTF-8 BOM, no raw localisation keys appear, and
      both mods compile with zero `error.log` entries.

## Out of scope

- Changing `Submit` payouts or adding the `Appeasement` arc outcome (ticket 08).
- `Join lever` war entry and Statecraft crisis decisions (ticket 09).

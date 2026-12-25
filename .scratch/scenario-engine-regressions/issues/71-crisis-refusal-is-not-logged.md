# 71 - An aggressor that declines its arc crisis leaves no log line

Status: resolved
Type: telemetry
Blocked by: none

## Problem

At the `crises` rung the aggressor gets the crisis event of its arc (`sandbox_<arc>.1`). Option a logs
`sc_crisis <arc>_crisis`; option b (AI weight 15 in arc 14) logs nothing. A log then cannot tell a declined crisis from
an event that never fired. All crisis events of both mods are built this way: 16 arcs are in both mods and 8 in one of
them, 40 events in total.

Seen in the vanilla run of arc 14 (`estado_novo`): `sc_phase crises` on 1938-01-01 and no `sc_crisis` line until the
ultimatums of 1940-03-01.

## Decision (user, 2026-12-24)

Declining writes a line too: `sc_crisis <arc>_crisis_declined`.

## Acceptance criteria

- [x] Option b of every crisis event in both mods logs `sc_crisis <arc>_crisis_declined`, with the same `<arc>` as its
      option a. Nothing else in the option changes.
- [x] A static check fails when an option of a crisis event writes no `sc_crisis` line.
- [x] Whatever reads `sc_crisis` (scripts, generated telemetry labels, GDD) knows the new label.
- [x] The GDD and the changelog describe it; both mods compile; the static checks report no problems.
- [x] Game run: a declined crisis logs the line.

## Comments

### 2026-12-24: a declined crisis is logged (not run in the game)

**Owner.** The scenario event files are per mod and hand-written: core holds no scenario events, and
`.scratch/scripts/gen_vanilla_events.py` is stale (it writes six arcs under names that no longer exist). So the
`.hsl` files were edited in each mod.

**Fix.** Option b of every `sandbox_<arc>.1` ends with `$sandbox_log_sc(sc_crisis, <arc>_crisis_declined)`: 18 events
in vanilla, 22 in Rt56, one added line each, nothing else.

**Static check.** New check `crisis_log` in core `.scratch/scripts/check_acceptance_static.py` (synced): each option of
each crisis event must write its `sc_crisis` line with the arc's name. The self-test has two broken fixtures for it
and reports no failures.

**Readers of `sc_crisis`.** No script parses the crisis labels: `extract_sandbox.py` keeps every `#sandbox` line, and
`fix_ultimatum_inversion.py` matches only `_defy`. No label file is generated. `docs/gdd/Scenarios.md` of both mods
now names the two labels.

**Checks.** Both mods compile. The static checks pass except the expected `[sync]` drift of
`check_acceptance_static.py` until core is committed, so that criterion is left unticked.

### 2026-12-25: confirmed in the game

Rt56 run to 1940-10-01, version 0.7.0. COL declined on 1937-01-01: `sc_crisis gran_colombia_crisis_declined`. The USA
accepted on 1940-07-01: `sc_crisis communist_america_crisis`.

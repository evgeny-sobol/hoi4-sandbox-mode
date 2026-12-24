# 71 - An aggressor that declines its arc crisis leaves no log line

Status: ready-for-agent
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

- [ ] Option b of every crisis event in both mods logs `sc_crisis <arc>_crisis_declined`, with the same `<arc>` as its
      option a. Nothing else in the option changes.
- [ ] A static check fails when an option of a crisis event writes no `sc_crisis` line.
- [ ] Whatever reads `sc_crisis` (scripts, generated telemetry labels, GDD) knows the new label.
- [ ] The GDD and the changelog describe it; both mods compile; the static checks report no problems.
- [ ] Game run: a declined crisis logs the line.

## Comments

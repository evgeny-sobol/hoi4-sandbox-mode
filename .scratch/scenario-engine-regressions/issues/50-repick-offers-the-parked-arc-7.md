# 50 - The repick offers the parked arc 7

Status: ready-for-agent
Type: bug
Blocked by: none

## Problem

Both mods. Id 7 belongs to the fascist-America draft. It has no `number`, so no
code is generated for it, and the first pick never offers it. The repick still
does: `sandbox_scenario_maybe_repick()` adds 7 to the pool by hand while the USA
exists, is run by the AI and is not at war with Canada or Mexico.

`docs/gdd/Scenarios.md` calls that line harmless because no dispatcher has an
id-7 branch. The opposite is true. With no branch there are no targets, no
ladder and no derail, so once 7 is drawn the engine stays in `smolder` until the
session ends, and no other arc is ever picked.

Evidence, vanilla session of 2026-12-20: after arc 8 derailed on 1942-03-01 the
log shows `sc_phase smolder sc=7` with no `sc_repick`, `sc_pick` or `sc_variant`
line. Nothing about scenarios follows. The autosave of 1943-01-11 holds
`sandbox_scenario=7`, `sandbox_scenario_phase=0`, `sandbox_scenario_arc_months=10`.

## What to build

A repick offers only arcs that are wired, in both mods. The draft spec stays.

## Acceptance criteria

- [ ] The repick of both mods cannot draw id 7.
- [ ] The other leftover id-7 branches (the goal-expired telemetry hook) are gone, or the ticket answer says why one stays.
- [ ] A static check fails when the pick or the repick offers an id that no spec with a `number` declares.
- [ ] `docs/gdd/Scenarios.md` no longer calls the leftover harmless; both mods agree.
- [ ] Both mods compile with zero errors and `build_scenario_catalog.py --check` is in sync.

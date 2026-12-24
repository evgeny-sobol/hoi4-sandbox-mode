# 50 - The repick offers the parked arc 7

Status: resolved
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

- [x] The repick of both mods cannot draw id 7.
- [x] The other leftover id-7 branches (the goal-expired telemetry hook) are gone, or the ticket answer says why one stays.
- [x] A static check fails when the pick or the repick offers an id that no spec with a `number` declares.
- [x] `docs/gdd/Scenarios.md` no longer calls the leftover harmless; both mods agree.
- [x] Both mods compile with zero errors and `build_scenario_catalog.py --check` is in sync.

## Answer

Changes:

- Both mods: the hand-written `eligible[].add(7)` arm is removed from
  `sandbox_scenario_maybe_repick()`.
- The vanilla goal-expired id-7 branch was not produced from any source:
  `tools/extract_arc_hooks.py` copied it over from the previous output file
  (`preserve_unnumbered_arcs`), only so that a drawable draft arc kept its
  telemetry. That function is deleted from the core generator and both hook files
  are regenerated. No id-7 branch is left. Rt56 had none.
- Side effect in vanilla: `99_sandbox_arc_hooks.hsl` had not been regenerated
  since commit `5f19417` and stopped at arc 7, so it now also carries the
  `sc_goal_end` gates for arcs 8-19. These are log lines only. The Rt56 file is
  unchanged by the regeneration.
- `build_scenario_catalog.py` (`build` and `--check`) fails on an
  `eligible[].add(N)` in the hand catalog when no spec with a `number` declares
  N. Unit test: `test_offered_id_without_numbered_spec_fails`.
- `docs/gdd/Scenarios.md` in both mods says the draft is never offered and why.

Checked:

- Both mods compile with exit 0 and no errors; the compiled scenario effects
  hold no id-7 offer and the compiled hooks no id-7 branch.
- Builder tests 100/100; `--check` in sync for both mods (19 and 23 specs);
  sync drift 0 for both.
- On a temporary copy of each mod with the hand catalog from `HEAD`, `--check`
  exits 1 with `offers arc 7, which no spec with a number declares` (vanilla
  line 248, Rt56 line 437); with the new catalog the same copy passes.
- The `.scratch/scripts/check_*.py` results are the same before and after.

Not seen in a game session: no repick was run in the game, and the new vanilla
`sc_goal_end` lines for arcs 8-19 have not been seen in a log.

Limits:

- A save that already holds `sandbox_scenario=7` stays parked; this change only
  stops new draws.
- The static check reads literal `eligible[].add(N)` lines of the hand catalog.
  It does not follow a direct `sandbox_scenario = N` assignment (none exists).

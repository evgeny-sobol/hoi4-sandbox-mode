# 16 - Vanilla logs a wait for an Rt56-only event

Status: resolved
Type: bug
Blocked by: none

## Problem

`sandbox_log_waiting_cw_fuses()` lives in core and logs `cw_defer sfl.1` for
Japan. The event `sfl.1` exists only in Road to 56, so in `_sandbox` the line
describes a fuse that cannot fire. The vanilla session of 2026-12-20 holds 367
of them, one for every week, about a quarter of all `cw_defer` lines. Gameplay
is unaffected.

## What to build

Only `_sandbox-r56` logs the wait for `sfl.1`. Core keeps no Rt56-only fuse: the
check and its trigger move to the per-mod files, as with the other Rt56 fuses.

## Acceptance criteria

- [x] `_sandbox` never writes `cw_defer sfl.1`.
- [x] `_sandbox-r56` writes it under the same conditions as before.
- [x] The vanilla `docs/gdd/Civil Wars.md` no longer lists `sfl.1` as a fuse of that mod.
- [x] Core is in sync in both mods, and both compile with zero errors.

## Answer

Resolved. Core no longer knows about `sfl.1`.

- Core: the check left `sandbox_log_waiting_cw_fuses()`, the trigger
  `sandbox_jap_sfl_fuse_ready` was deleted, and the `cw_defer` comment in
  `common/macros.hml` no longer names it.
- `_sandbox-r56`: the trigger is in `99_sandbox_scenario_triggers.hsl`. The new
  `sandbox_log_waiting_jap_sfl_fuse()` in `99_sandbox_scenarios.hsl` is called
  from `sandbox_arc_on_weekly()` and keeps the same nesting of conditions. Both
  weekly calls run one after the other in the same scope.
- GDDs: `sfl.1` is gone from the vanilla one; the Rt56 one names the new effect.
  The same sentences also dropped a stale `spain` (ADR-0012).

Checked: no vanilla event or script names `sfl.1`. Compiled `_sandbox` has no
`sfl.1` in any `.txt`; compiled `_sandbox-r56` has exactly one
`cw_defer sfl.1` log, identical to the block that left the shared file. Both
compile with zero errors, both mods are in sync with core. Not seen in game.

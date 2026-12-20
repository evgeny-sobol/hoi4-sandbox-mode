# 16 - Vanilla logs a wait for an Rt56-only event

Status: ready-for-agent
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

- [ ] `_sandbox` never writes `cw_defer sfl.1`.
- [ ] `_sandbox-r56` writes it under the same conditions as before.
- [ ] The vanilla `docs/gdd/Civil Wars.md` no longer lists `sfl.1` as a fuse of that mod.
- [ ] Core is in sync in both mods, and both compile with zero errors.

# 05: Multi-target war-focus migration for Rt56

**What to build:** Wire the shared multi-target force-assessment macro into all static multi-target war focuses in the `_sandbox-r56` mod so Rt56 matches vanilla's war-focus evaluation behaviour.

**Blocked by:** 04: Multi-target war-focus macro and vanilla migration

**Status:** resolved

- [x] `_sandbox-r56` is synced with core and every static multi-target war focus applies the multi-target force-assessment multiplier.
- [x] `_sandbox-r56` compiles cleanly with zero errors.

## Answer

Migrated all static multi-target war focuses in `_sandbox-r56` to use the shared core multi-target force-assessment accumulator macros:

- **Rt56 migration (`_sandbox-r56/common/national_focus/*.include`)**: Wired `$force_assessment_init()`, `$force_assessment_target_into($TAG)` (per listed target), and `$force_assessment_scale(antagonism)` into all 305 static multi-target `antagonism = 1 - ...` blocks across 78 `.include` files (verified `migrated=305, unmigrated=0`; dynamic state-owner focuses untouched).
- **Sync & compilation**: `sync_core.py --check` confirmed `drifted=0` for both `_sandbox` and `_sandbox-r56`, and `compiler.py` compiled `_sandbox-r56` with exit code `0` (`Total files processed: 78, up to date (skipped): 451`).
- **Deviations**: None.

# 04: Multi-target war-focus macro and vanilla migration

**What to build:** Add an `O(1)` multi-target force-assessment macro in core that combines target strengths as the strongest target's Defensive coalition plus the own power of the remaining listed targets (avoiding double-counting shared guarantors or faction allies). Wire this macro into all static multi-target war focuses in the vanilla `_sandbox` mod and document the force-assessment focus rules (including ADR-0013) in the National Focuses GDD.

**Blocked by:** 01: Core force assessment engine and single-target war-focus weighting

**Status:** resolved

- [x] Core provides a reusable multi-target force-assessment macro supporting 2+ targets with safe guards for non-existent tags/aliases and zero denominators.
- [x] Every static multi-target war focus in `_sandbox` applies the multi-target force-assessment multiplier alongside its antagonism and rivalry modifiers.
- [x] The National Focuses GDD documents both the embedded single-target behaviour (ADR-0013) and the multi-target pattern.
- [x] `_sandbox` compiles cleanly with zero errors.

## Answer

Implemented the reusable `O(1)` multi-target force-assessment accumulator macros in core, migrated all 241 static multi-target war focuses in `_sandbox`, and updated `docs/gdd/National Focuses.md`:

- **Core multi-target macros (`C:\Users\evgeny\Repos\HoI4\sandbox-mod-core\common\macros.hml`)**: Added `force_assessment_init()`, `force_assessment_target_into(_tag_)`, and `force_assessment_scale(var_)`, which compute `effective_def = max(Ti.defensive_power) + sum(other Ti.own_power)` via `sum(Ti.own_power) + max(Ti.defensive_power - Ti.own_power)` in `O(1)` per listed target, guard every target with `country_exists(_tag_)`, guard the denominator `>= 1`, and apply `force_assessment_curve` only for AI countries (`is_ai(yes)`) when at least one listed target exists.
- **Vanilla `_sandbox` migration (`_sandbox/common/national_focus/*.include`)**: Wired `$force_assessment_init()`, `$force_assessment_target_into($TAG)` (per listed target), and `$force_assessment_scale(antagonism)` into all 241 static multi-target `antagonism = 1 - ...` blocks across 55 `.include` files (verified 241 migrated, 0 unmigrated; dynamic state-owner focuses untouched).
- **Documentation (`C:\Users\evgeny\Repos\HoI4\sandbox-mod-core\docs\gdd\National Focuses.md`)**: Documented both the embedded single-target force-assessment behaviour (ADR-0013) and the composable multi-target accumulator pattern.
- **Sync & compilation**: Synced core to both `_sandbox` and `_sandbox-r56` (`drifted=0`), and compiled both `_sandbox` and `_sandbox-r56` cleanly with `compiler.py` (exit `0`).
- **Deviations**: None.

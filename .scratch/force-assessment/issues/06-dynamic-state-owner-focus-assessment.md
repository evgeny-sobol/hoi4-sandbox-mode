# 06: Dynamic state-owner war-focus force assessment

**What to build:** Extend the weekly national-focus target updaters for dynamic state-owner war focuses so each updater computes the exact deduplicated union of unique state owners' Defensive coalitions and folds the force-assessment multiplier into that focus's stored antagonism factor across both mods.

**Blocked by:** 01: Core force assessment engine and single-target war-focus weighting

**Status:** resolved

- [x] Weekly state-owner focus updaters compute a deduplicated Defensive coalition union across all unique non-self state owners and apply the standard 0.0 -> 1.0 -> 1.25 curve to the focus's antagonism variable.
- [x] Focuses with no valid external state owners default cleanly without zero-division or invalid-scope errors.
- [x] Both `_sandbox` and `_sandbox-r56` sync cleanly from core and compile with zero errors.

## Answer

Implemented deduplicated Defensive coalition union force assessment for all 40 dynamic state-owner war focuses across both mods:

- **Core helper macro (`C:\Users\evgeny\Repos\HoI4\sandbox-mod-core\common\macros.hml`)**: Added `sandbox_fold_dynamic_force_assessment(antag_var_)`. For AI countries (`is_ai(yes)`), it iterates `every_country()` once (skipping `PREV`, the focus owner), sums `own_power` at most once per country that is either in `unique_owners[]` or in a faction/subject/overlord/guarantor relationship with any non-self existing entry in `unique_owners[]`, guards the union denominator `>= 1`, applies `$force_assessment_curve(fa_ratio, fa_mult)`, and folds `fa_mult` into `&antag_var_`.
- **Weekly updaters (`C:\Users\evgeny\Repos\HoI4\sandbox-mod-core\common\scripted_effects\99_sandbox_*_scripted_effects.hsl`)**: Wired `$sandbox_fold_dynamic_force_assessment(<focus>_antagonism)` inside the `if n > 0:` branch of all 40 dynamic state-owner focuses across all 15 updater files (`AFG`, `CHI`, `CHL`, `COG`, `ENG`, `EST`, `GER`, `HOL`, `HUN`, `JAP`, `NOR`, `POL`, `SOV`, `SPR`, `USA`). Focuses with `n == 0` external owners keep `&<focus>_antagonism = 1` without invoking the force-assessment loop.
- **Documentation (`C:\Users\evgeny\Repos\HoI4\sandbox-mod-core\docs\gdd\National Focuses.md`)**: Documented `$sandbox_fold_dynamic_force_assessment` under the state-owner focus section.
- **Sync & compilation**: Synced core to both `_sandbox` and `_sandbox-r56` (`sync_core.py --check`: `drifted=0`), and compiled both `_sandbox` and `_sandbox-r56` cleanly with `compiler.py` (exit `0`).
- **Deviations**: None.

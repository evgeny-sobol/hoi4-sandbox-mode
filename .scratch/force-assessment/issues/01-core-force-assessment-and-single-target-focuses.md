# 01: Core force assessment engine and single-target war-focus weighting

**What to build:** Precompute every country's scalar power (battalions / 10 + k * military factories), deduplicated Offensive coalition power, and deduplicated Defensive coalition power at game startup and monthly thereafter in the shared core module. Embed the smooth force-assessment multiplier (0.0 at ratio <= 0.5, linear to 1.0 at parity, linear to 1.25 at ratio >= 1.5) inside the single-target antagonism macro per ADR-0013 so every single-target war focus across both mods immediately weighs target coalition strength for AI countries while leaving human players unrestricted.

**Blocked by:** None (can start immediately)

**Status:** resolved

- [x] Every country's own power, Offensive coalition power, and Defensive coalition power are computed at startup and refreshed monthly without division-by-zero or invalid-scope errors.
- [x] Coalition sums deduplicate countries (faction allies, subjects/overlord, guarantors, and for a live Aggressor, enrolled Join lever members) so no country is counted twice on one side.
- [x] The single-target antagonism macro applies the 0.0 -> 1.0 -> 1.25 force-assessment curve for AI countries only (human players unaffected, and non-existent targets/aliases guarded safely).
- [x] Both mods sync cleanly from core and compile with zero errors, activating force assessment on all single-target war focuses in both vanilla and Rt56.

## Answer

Implemented the core force-assessment engine and embedded the single-target force-assessment multiplier inside `$ai_antagonism_modifier(_tag_)` per ADR-0013:

- **Power & coalition computation (`C:\Users\evgeny\Repos\HoI4\sandbox-mod-core\common\scripted_effects\99_sandbox_engine.hsl`)**: Added `sandbox_update_force_assessment()`, which runs a first pass over `every_country()` to compute `own_power = num_battalions / 10 + $force_assessment_factory_weight() * num_of_military_factories` (with `force_assessment_factory_weight` = `1.0` in `macros.hml`), followed by a second pass using a single `every_other_country()` scan per country so each ally, subject/overlord, guarantor, or live-Aggressor `global.sandbox_joiners[]` member is counted at most once on each side (`offensive_power` and `defensive_power`).
- **Startup, monthly, and post-startup seeding (`99_sandbox_core_on_actions.hsl`, `99_sandbox_scripted_effects.hsl`)**: Wired `sandbox_update_force_assessment()` into `on_startup` (via `HAI` after country init and `sandbox_pick_scenario()`) and into the `on_monthly` host chain (`HAI` -> `GER` -> `SOV` -> `JAP` -> `ITA` -> `ENG` -> `USA`) before `sandbox_scenario_tick()`. Also seeded `own_power`, `offensive_power`, and `defensive_power` in `initialize_country_for_sandbox_mode()` so post-startup tags (civil-war rebels, released nations) have valid values before their first monthly refresh.
- **Single-target antagonism macro (`C:\Users\evgeny\Repos\HoI4\sandbox-mod-core\common\macros.hml`)**: Added `force_assessment_curve(ratio_, out_)` (0.0 at `<= 0.5`, linear to 1.0 at parity, linear to 1.25 at `>= 1.5`) and embedded it into `ai_antagonism_modifier(_tag_)` gated on `is_ai(yes) and country_exists(_tag_)` with a denominator floor of `1.0`.
- **Sync & compilation**: Synced core outward to `_sandbox` and `_sandbox-r56` (`drifted=0`), regenerated `99_sandbox_on_actions.hsl` and `99_sandbox_arc_hooks.hsl` via `extract_arc_hooks.py`, and compiled both mods with `compiler.py` (exit 0).
- **Deviations**: None.

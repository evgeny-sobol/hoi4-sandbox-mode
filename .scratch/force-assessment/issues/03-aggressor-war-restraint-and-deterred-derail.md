# 03: Aggressor war-declaration restraint and Deterred derail

**What to build:** Generate per-target war-restraint AI strategies from arc specs so a live Aggressor holds back from declaring war (blocking war declaration and cancelling Rivals Feud conquer desire while preserving border troop preparation) against any declared target whose Defensive coalition exceeds the current ratio threshold across smolder, crises, and peak. Decay the required ratio linearly from 1.0 down to 0.75 over the 12-month peak window; if the arc reaches peak timeout still restrained against every live target, derail with reason `deterred` instead of generic peak timeout. Update the Scenarios GDD to document buildup, restraint, Deterred derail, and `sc_balance`.

**Blocked by:** 02: Live aggressor pairwise assessment, Scenario buildup, and telemetry

**Status:** resolved

- [x] Scenario catalog generation emits per-target war-restraint strategies for every target tag declared in arc specs, blocking war declaration and counteracting Feud conquer desire while keeping border preparation active.
- [x] Restraint applies per live target across smolder, crises, and peak, with the required ratio decaying linearly from 1.0 at peak start to 0.75 by peak month 12.
- [x] Reaching peak timeout while restrained against every live target derails the arc with `sc_derail deterred` (triggering normal repick on random sessions), while leaving unrestrained timeouts as `peak_timeout`.
- [x] Both mods regenerate cleanly (passing catalog `--check`), compile with zero errors, and the Scenarios GDD is updated.

## Answer

Implemented per-target war-declaration restraint generation, `deterred` derail handling, and Scenarios GDD updates across `sandbox-mod-core`, `_sandbox`, and `_sandbox-r56`:

- **Catalog restraint generation (`C:\Users\evgeny\Repos\HoI4\sandbox-mod-core\tools\build_scenario_catalog.py`, `tools\sync_core.py`)**: Added `render_restraint_hsl(specs)` and `RESTRAINT_HSL_REL` (`common/ai_strategy/99_sandbox_scenario_restraint_gen.hsl`), emitting `sandbox_restraint_<TAG>` for every unique target tag in `docs/scenarios/*.toml`. Each strategy enables when `is_live_scenario_aggressor()`, `country_exists(<TAG>)`, `<TAG> in global.sandbox_targets[]`, and `<TAG>->has_country_flag(sandbox_scenario_hold)` hold, applying `declare_war = -2000` and `conquer = -200` (cancelling Rivals Feud `conquer = 100`) while leaving `prepare_for_war = 100` intact. Excluded `99_sandbox_scenario_restraint_gen.hsl` from `sync_core.py` as a per-mod generated file and added drift verification to `check_mod()`.
- **Threshold decay & Deterred derail (`_sandbox/common/scripted_effects/99_sandbox_scenarios.hsl`, `_sandbox-r56/common/scripted_effects/99_sandbox_scenarios.hsl`)**: The monthly pairwise assessment (ticket 02) decays the restraint threshold linearly from `1.0` to `0.75` over the 12-month peak window and sets `global.sandbox_scenario_all_restrained = 1` when every live target is held (`sandbox_clear_arc_ledgers()` clears `sandbox_scenario_hold` on pick/repick). In `sandbox_log_peak_timeout_actor()`, when `global.sandbox_scenario_all_restrained == 1` at `peak_timeout`, both mods now emit `sc_derail deterred` and `sc_end deterred` (with normal repick on random sessions) instead of `peak_timeout`.
- **Scenarios GDD (`docs/gdd/Scenarios.md` in both `_sandbox` and `_sandbox-r56`)**: Documented Scenario buildup, war-declaration restraint, `deterred` derail, and `sc_balance` telemetry.
- **Verification**: `sync_core.py --check` (`drifted=0`), `build_scenario_catalog.py --check` (`7 spec(s), artifacts in sync` for both mods), `check_peak_timeout_detail.py` (`problems 0` for core and both mods), and `compiler.py` (exit `0` for both mods).
- **Deviations**: `sandbox_log_peak_timeout_actor()` logs `sc_end deterred` rather than `sc_end <arc>_deterred`, matching the existing `sc_end peak_timeout` format in the shared actor logger.

# 02: Live aggressor pairwise assessment, Scenario buildup, and telemetry

**What to build:** Add an exact monthly pairwise Force assessment for the live scenario Aggressor against each live declared target, resolving overlapping allies or Join lever members that also guarantee the target by Honor (Honorable counts for the Defensive coalition; non-Honorable counts for the Offensive coalition). Drive generic AI buildup strategies from the smolder phase onward whenever the Aggressor's Offensive coalition is below 1.2x of its strongest live target's Defensive coalition, and log a monthly `sc_balance` telemetry line per live target.

**Blocked by:** 01: Core force assessment engine and single-target war-focus weighting

**Status:** resolved

- [x] Monthly pairwise assessment runs for the live Aggressor against every live declared target and applies the Honor-based overlap rule accurately.
- [x] Scenario buildup activates from smolder whenever the Aggressor falls below 1.2x of its strongest live target's Defensive coalition, using generic (non-per-tag) AI strategies for army size, wanted divisions, and military factory ratio, and turns off once the margin is reached.
- [x] Monthly `sc_balance` telemetry logs Aggressor and target tags, offensive power, defensive power, ratio, active threshold, buildup state, and hold state under the scenario log gate.
- [x] Both mods sync cleanly from core and compile with zero errors.

## Answer

Implemented the live Aggressor's pairwise Force assessment, Scenario buildup `ai_strategy`, and monthly `sc_balance` telemetry in `sandbox-mod-core`:

- **Pairwise assessment & overlap resolution (`C:\Users\evgeny\Repos\HoI4\sandbox-mod-core\common\scripted_effects\99_sandbox_engine.hsl`)**: Added `sandbox_update_aggressor_force_assessment()` (called at the end of `sandbox_update_force_assessment()`). For each live target in `global.sandbox_targets[]`, it evaluates every other country once: overlapping allies or `global.sandbox_joiners[]` members that also ally, subject/overlord, or guarantee the target are assigned to the Defensive coalition if `is_honored_leader()` holds and to the Offensive coalition otherwise. It computes the active restraint threshold (`1.0` in smolder/crises/peak start, decaying linearly to `0.75` over the 12-month peak window), sets `global.sandbox_scenario_buildup` (`1` whenever `pair_off < 1.2 * pair_def`), sets `global.sandbox_scenario_all_restrained` (`1` when every live target is held), and stamps per-target `sandbox_aggressor_off_power`, `sandbox_aggressor_def_power`, `sandbox_aggressor_ratio`, and `sandbox_scenario_hold` country flag for ticket 03.
- **Generic Scenario buildup strategy (`C:\Users\evgeny\Repos\HoI4\sandbox-mod-core\common\ai_strategy\99_sandbox_force_assessment.hsl`)**: Added `sandbox_scenario_buildup` (non-per-tag, ADR-0011) gated on `is_live_scenario_aggressor()` and `global.sandbox_scenario_buildup == 1`, applying `force_build_armies` (`100`), `ai_wanted_divisions_factor` (`50`), and `added_military_to_civilian_factory_ratio` (`50`).
- **Monthly `sc_balance` telemetry (`99_sandbox_core_on_actions.hsl`, `99_sandbox_engine.hsl`)**: `on_startup` sets `fa_log_balance = 0` and the `on_monthly` host chain sets `fa_log_balance = 1`. When `fa_log_balance == 1` and `sandbox_log_scenarios` is set, `sc_balance` logs `target`, `off`, `def`, `ratio`, `thr`, `buildup`, and `hold` per live target under `#sandbox`.
- **Sync & compilation**: Synced core to both `_sandbox` and `_sandbox-r56` (`drifted=0`), regenerated `99_sandbox_on_actions.hsl` and `99_sandbox_arc_hooks.hsl` via `extract_arc_hooks.py`, and compiled both mods with `compiler.py` (exit 0).
- **Deviations**: None.

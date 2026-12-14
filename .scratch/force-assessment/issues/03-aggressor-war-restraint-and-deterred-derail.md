# 03: Aggressor war-declaration restraint and Deterred derail

**What to build:** Generate per-target war-restraint AI strategies from arc specs so a live Aggressor holds back from declaring war (blocking war declaration and cancelling Rivals Feud conquer desire while preserving border troop preparation) against any declared target whose Defensive coalition exceeds the current ratio threshold across smolder, crises, and peak. Decay the required ratio linearly from 1.0 down to 0.75 over the 12-month peak window; if the arc reaches peak timeout still restrained against every live target, derail with reason `deterred` instead of generic peak timeout. Update the Scenarios GDD to document buildup, restraint, Deterred derail, and `sc_balance`.

**Blocked by:** 02: Live aggressor pairwise assessment, Scenario buildup, and telemetry

**Status:** ready-for-agent

- [ ] Scenario catalog generation emits per-target war-restraint strategies for every target tag declared in arc specs, blocking war declaration and counteracting Feud conquer desire while keeping border preparation active.
- [ ] Restraint applies per live target across smolder, crises, and peak, with the required ratio decaying linearly from 1.0 at peak start to 0.75 by peak month 12.
- [ ] Reaching peak timeout while restrained against every live target derails the arc with `sc_derail deterred` (triggering normal repick on random sessions), while leaving unrestrained timeouts as `peak_timeout`.
- [ ] Both mods regenerate cleanly (passing catalog `--check`), compile with zero errors, and the Scenarios GDD is updated.

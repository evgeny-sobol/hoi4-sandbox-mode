# 02: Live aggressor pairwise assessment, Scenario buildup, and telemetry

**What to build:** Add an exact monthly pairwise Force assessment for the live scenario Aggressor against each live declared target, resolving overlapping allies or Join lever members that also guarantee the target by Honor (Honorable counts for the Defensive coalition; non-Honorable counts for the Offensive coalition). Drive generic AI buildup strategies from the smolder phase onward whenever the Aggressor's Offensive coalition is below 1.2x of its strongest live target's Defensive coalition, and log a monthly `sc_balance` telemetry line per live target.

**Blocked by:** 01: Core force assessment engine and single-target war-focus weighting

**Status:** ready-for-agent

- [ ] Monthly pairwise assessment runs for the live Aggressor against every live declared target and applies the Honor-based overlap rule accurately.
- [ ] Scenario buildup activates from smolder whenever the Aggressor falls below 1.2x of its strongest live target's Defensive coalition, using generic (non-per-tag) AI strategies for army size, wanted divisions, and military factory ratio, and turns off once the margin is reached.
- [ ] Monthly `sc_balance` telemetry logs Aggressor and target tags, offensive power, defensive power, ratio, active threshold, buildup state, and hold state under the scenario log gate.
- [ ] Both mods sync cleanly from core and compile with zero errors.

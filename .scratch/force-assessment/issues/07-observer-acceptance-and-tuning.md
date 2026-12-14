# 07: Observer acceptance run and tuning verification

**What to build:** Run observer sandbox sessions and inspect game logs and error logs to verify Force assessment, Scenario buildup, war-declaration restraint, `Ignition` vs `Deterred` derail, and AI war-focus behaviour end to end, tuning the military-factory weight `k` or buildup strategy strengths if observer data shows over-deterrence or under-buildup.

**Blocked by:** 03: Aggressor war-declaration restraint and Deterred derail, 04: Multi-target war-focus macro and vanilla migration, 05: Multi-target war-focus migration for Rt56, 06: Dynamic state-owner war-focus force assessment

**Status:** ready-for-agent

- [ ] `error.log` shows zero errors attributable to force-assessment variables, macros, strategies, or focus modifiers.
- [ ] Monthly `sc_balance` telemetry appears cleanly in extracted sandbox logs with plausible offensive/defensive power figures and threshold decay during peak.
- [ ] Observer runs demonstrate Scenario buildup raising an outmatched Aggressor's power during smolder/crises, restraint preventing premature suicidal declarations, and either `Ignition` once parity is approached or `sc_derail deterred` when hopelessly outmatched.
- [ ] Any tuning adjustments to `k` or buildup weights are synced across core and both mods and reflected in the GDD.

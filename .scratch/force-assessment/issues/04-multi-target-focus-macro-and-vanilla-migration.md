# 04: Multi-target war-focus macro and vanilla migration

**What to build:** Add an `O(1)` multi-target force-assessment macro in core that combines target strengths as the strongest target's Defensive coalition plus the own power of the remaining listed targets (avoiding double-counting shared guarantors or faction allies). Wire this macro into all static multi-target war focuses in the vanilla `_sandbox` mod and document the force-assessment focus rules (including ADR-0013) in the National Focuses GDD.

**Blocked by:** 01: Core force assessment engine and single-target war-focus weighting

**Status:** ready-for-agent

- [ ] Core provides a reusable multi-target force-assessment macro supporting 2+ targets with safe guards for non-existent tags/aliases and zero denominators.
- [ ] Every static multi-target war focus in `_sandbox` applies the multi-target force-assessment multiplier alongside its antagonism and rivalry modifiers.
- [ ] The National Focuses GDD documents both the embedded single-target behaviour (ADR-0013) and the multi-target pattern.
- [ ] `_sandbox` compiles cleanly with zero errors.

# 01: Core force assessment engine and single-target war-focus weighting

**What to build:** Precompute every country's scalar power (battalions / 10 + k * military factories), deduplicated Offensive coalition power, and deduplicated Defensive coalition power at game startup and monthly thereafter in the shared core module. Embed the smooth force-assessment multiplier (0.0 at ratio <= 0.5, linear to 1.0 at parity, linear to 1.25 at ratio >= 1.5) inside the single-target antagonism macro per ADR-0013 so every single-target war focus across both mods immediately weighs target coalition strength for AI countries while leaving human players unrestricted.

**Blocked by:** None (can start immediately)

**Status:** ready-for-agent

- [ ] Every country's own power, Offensive coalition power, and Defensive coalition power are computed at startup and refreshed monthly without division-by-zero or invalid-scope errors.
- [ ] Coalition sums deduplicate countries (faction allies, subjects/overlord, guarantors, and for a live Aggressor, enrolled Join lever members) so no country is counted twice on one side.
- [ ] The single-target antagonism macro applies the 0.0 -> 1.0 -> 1.25 force-assessment curve for AI countries only (human players unaffected, and non-existent targets/aliases guarded safely).
- [ ] Both mods sync cleanly from core and compile with zero errors, activating force assessment on all single-target war focuses in both vanilla and Rt56.

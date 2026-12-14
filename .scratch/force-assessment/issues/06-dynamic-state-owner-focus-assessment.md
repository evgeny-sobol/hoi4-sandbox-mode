# 06: Dynamic state-owner war-focus force assessment

**What to build:** Extend the weekly national-focus target updaters for dynamic state-owner war focuses so each updater computes the exact deduplicated union of unique state owners' Defensive coalitions and folds the force-assessment multiplier into that focus's stored antagonism factor across both mods.

**Blocked by:** 01: Core force assessment engine and single-target war-focus weighting

**Status:** ready-for-agent

- [ ] Weekly state-owner focus updaters compute a deduplicated Defensive coalition union across all unique non-self state owners and apply the standard 0.0 -> 1.0 -> 1.25 curve to the focus's antagonism variable.
- [ ] Focuses with no valid external state owners default cleanly without zero-division or invalid-scope errors.
- [ ] Both `_sandbox` and `_sandbox-r56` sync cleanly from core and compile with zero errors.

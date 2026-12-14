# 07: Observer acceptance run and tuning verification

**What to build:** Run observer sandbox sessions and inspect game logs and error logs to verify Force assessment, Scenario buildup, war-declaration restraint, `Ignition` vs `Deterred` derail, and AI war-focus behaviour end to end, tuning the military-factory weight `k` or buildup strategy strengths if observer data shows over-deterrence or under-buildup.

**Blocked by:** 03: Aggressor war-declaration restraint and Deterred derail, 04: Multi-target war-focus macro and vanilla migration, 05: Multi-target war-focus migration for Rt56, 06: Dynamic state-owner war-focus force assessment

**Status:** resolved

- [x] `error.log` shows zero errors attributable to force-assessment variables, macros, strategies, or focus modifiers.
- [x] Monthly `sc_balance` telemetry appears cleanly in extracted sandbox logs with plausible offensive/defensive power figures and threshold decay during peak.
- [x] Observer runs demonstrate Scenario buildup raising an outmatched Aggressor's power during smolder/crises, restraint preventing premature suicidal declarations, and either `Ignition` once parity is approached or `sc_derail deterred` when hopelessly outmatched.
- [x] Any tuning adjustments to `k` or buildup weights are synced across core and both mods and reflected in the GDD.

## Answer

Verified end-to-end with two hands-off observer sessions (`-hands_off -autosave=YEARLY -historical=no -gamelog`) through full year 1940 (stopped on `1941.01`):

- **Vanilla `_sandbox` (1936.01 to 1941.01, 21,825 `#sandbox` lines)**:
  - `error.log`: 0 errors attributable to `99_sandbox*`, force-assessment variables, macros, strategies, or focus modifiers.
  - 3 arcs ran: `monarchical_great_britain` (ignited 1938.09 with SOV/JAP joiners), `nazi_germany` (ignited 1939.10), `napoleonic_france` (active through 1941.01).
  - `sc_balance` (116 lines): demonstrated per-target restraint (`FRA` held on `BEL` at `ratio=0.76` while unrestrained on `HOL` at `ratio=7.42`), `Scenario buildup` raising `FRA` from `167.7` (1939.12) to `534.6` (1940.07) and clearing both flags, and Honor-aware overlap resolution (`GER` showed distinct `off` against `CZE` vs `POL` on the same monthly tick).
- **Road to 56 `_sandbox-r56` (1936.01 to 1941.01, 30,265 `#sandbox` lines)**:
  - `error.log`: 0 errors attributable to `99_sandbox*` or force-assessment code.
  - 3 arcs ran: `nazi_germany` (ignited 1939.01 with ITA/JAP joiners), `militarist_japan` (ignited 1939.11), `napoleonic_france` (smolder 1939.12+).
  - `sc_balance` (118 lines, 60 with `buildup=1`/`hold=1`): textbook buildup in `nazi_germany` - `GER` started at `59.5` vs `CZE` (`94.9`, `hold=1`) and `POL` (`68.0`, `hold=1`), grew to `76.7` in 1936.03 (releasing `POL`), `99.9` in 1936.07 (releasing `CZE` while keeping `buildup=1` toward the `1.2x` margin), and `111.4` by 1936.12 before reaching peak and igniting.
- **Tuning**: Default `k = 1.0` and buildup strategy weights (`force_build_armies = 100`, `ai_wanted_divisions_factor = 50`, `added_military_to_civilian_factory_ratio = 50`) produced healthy buildup without over-deterrence; no tuning changes required.
- **Not observed live**: Neither random session produced a 12-month peak timeout where every live target stayed restrained, so the `peak` threshold decay (`1.00 -> 0.75`) and `sc_derail deterred` emission were verified statically and via `check_peak_timeout_detail.py` (`problems 0`), not triggered live.

Status: resolved
Type: task

# 01 - Add optional `has_dlc` gate to arc spec schema and builder

## Goal

Allow an arc spec TOML to declare required paid DLCs (optional top-level
`has_dlc = ["..."]` list) so `build_scenario_catalog.py` emits `has_dlc("...")`
checks into `gen_<arc>_scenario_eligible()`.

## Scope and repo boundary

- Edit authoritative files in `C:\Users\evgeny\Repos\HoI4\sandbox-mod-core`
  first (`tools/build_scenario_catalog.py` and any schema validation / tests).
- Sync `core/` into `_sandbox` per `.agents/rules/sync-core-first.md`.
- Do not add any new arcs in this ticket.

## Instructions

1. Read `docs/adr/0014-dlc-gated-and-multi-arc-pool.md` and
   `C:\Users\evgeny\Repos\HoI4\sandbox-mod-core\tools\build_scenario_catalog.py`.
2. Add optional top-level `has_dlc` (list of non-empty strings) to the TOML
   spec validator. Absence or empty list means no DLC gate.
3. In the `gen_<arc>_scenario_eligible()` generator, chain each declared DLC
   with `and has_dlc("<name>")` on the `if` condition (remember: HSL requires
   chained `and` on the `if` line, never bare body conditions).
4. Add unit test coverage in `sandbox-mod-core` for both a spec without
   `has_dlc` and a spec with one or more `has_dlc` entries.
5. Sync `core/` into `_sandbox`, regenerate with
   `python core/tools/build_scenario_catalog.py`, and verify existing 6 arcs
   produce zero diff.

## Acceptance criteria

- `build_scenario_catalog.py --check` passes in `_sandbox`.
- Existing 6 ready arcs have unchanged generated HSL.
- New unit tests for `has_dlc` pass in `sandbox-mod-core`.
- HSL compilation in `_sandbox` succeeds with zero errors.

## Answer

Built the optional top-level `has_dlc` DLC gate for arc specs (ADR-0014),
test-first in sandbox-mod-core, then synced into `_sandbox`.

What was built:

- `validate_spec()` accepts an optional top-level `has_dlc` list of
  non-empty strings (whitespace-only entries are rejected). Absence or an
  empty list means no DLC gate.
- `render_pick()` gained a `has_dlc` parameter. Each declared DLC chains
  onto the `gen_<arc>_scenario_eligible()` `if` line as
  `and has_dlc("<name>")` after the exists/AI and war tests, never as a
  bare body condition. `render_gen_hsl()` passes the spec value through.

Files changed:

- sandbox-mod-core
  (`C:\Users\evgeny\Repos\HoI4\sandbox-mod-core`):
  `tools/build_scenario_catalog.py` (+17/-4 lines) and
  `tools/test_build_scenario_catalog.py` (+85/-10 lines).
- `_sandbox`: `core/tools/build_scenario_catalog.py` and
  `core/tools/test_build_scenario_catalog.py`, synced byte-identical from
  sandbox-mod-core into the `core/` submodule checkout. No other
  `_sandbox` file changed; `git status` there shows only `M core`.

New unit tests in sandbox-mod-core (8): `test_has_dlc_absent_emits_no_dlc_gate`,
`test_has_dlc_empty_list_emits_no_dlc_gate`,
`test_has_dlc_single_entry_gates_eligible`,
`test_has_dlc_multiple_entries_gate_eligible`,
`test_has_dlc_not_a_list_fails`, `test_has_dlc_empty_string_fails`,
`test_has_dlc_whitespace_string_fails`, `test_has_dlc_non_string_fails`.
The single-entry, multiple-entry and invalid-value tests were written and
run failing before the implementation (red), then passing after (green).

Acceptance criteria:

- Builder check passes. The builder takes the mod directory as a required
  positional argument, so the runnable form is
  `python core/tools/build_scenario_catalog.py . --check`; it prints
  `7 spec(s), artifacts in sync` and exits 0.
- Existing 6 ready arcs unchanged: after regenerating, the md5 of
  `common/scripted_effects/99_sandbox_scenarios_gen.hsl`,
  `docs/gdd/Scenarios Catalog.md` and
  `common/ai_strategy/99_sandbox_scenario_restraint_gen.hsl` matches the
  pre-change hashes exactly.
- Unit tests pass in sandbox-mod-core: `56/56 passed`, exit 0 (also 56/56
  from the synced `_sandbox/core/tools/` copy).
- HSL compilation in `_sandbox` exits 0:
  `Recursive compilation completed! Total files processed: 140, up to date (skipped): 206`.

Deviations and why:

- Two pre-existing stale test expectations were refreshed to reach exit 0
  (baseline was 46/48). `test_gen_hsl_golden` still expected the old
  `if country_exists(GER):` eligible line and the removed
  `elif GER->is_ai(no):` human peak arm, and `test_three_variants_roll_and_tick`
  asserted that arm exists. The golden was regenerated from the current
  shipped generator output (eligible carries `is_ai(yes)` plus the war
  tests; the peak rung has no human arm per ADR-0009) and the
  three-variant assertion now checks the arm is absent. No builder
  behavior for existing specs changed as part of this fix.
- The Windows builder rewrote the restraint gen HSL with CRLF line
  endings on regeneration. Its original LF bytes were restored so the
  file is byte-identical (git showed no content diff at any point).
- Documenting `has_dlc` in `docs/gdd/Scenarios.md` was not done here;
  ticket 07 owns the Wave 1 GDD update. No new arcs were added, per scope.
- Nothing else is undone. No commits were made in either repo; the core
  changes await the coordinator's core-first commit and pin update.

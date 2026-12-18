Status: ready-for-agent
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

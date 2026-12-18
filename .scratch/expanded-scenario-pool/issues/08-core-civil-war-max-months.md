Status: ready-for-agent
Type: task
Blocked by: 01

# 08 - Add optional `gate.civil_war_max_months` to arc spec and core derail check

## Goal

Allow an arc spec to declare `civil_war_max_months` under `[gate]` (positive
integer, default 12) so scripted civil-war arcs can tolerate longer civil wars
before `aggressor_civil_war` derails them.

## Scope and repo boundary

- Edit authoritative files in `C:\Users\evgeny\Repos\HoI4\sandbox-mod-core`
  first (`tools/build_scenario_catalog.py` and the core civil-war derail
  effect).
- Sync `core/` into `_sandbox` per `.agents/rules/sync-core-first.md`.
- Do not add any new arcs in this ticket.

## Instructions

1. Read `docs/adr/0014-dlc-gated-and-multi-arc-pool.md` and
   `sandbox_scenario_check_civil_war_derail()` in `sandbox-mod-core`.
2. Add optional `civil_war_max_months` (integer >= 12) to `[gate]` validation
   in `tools/build_scenario_catalog.py`.
3. Emit the per-arc threshold (or stamp a global threshold at pick/seed,
   defaulting to 12 when absent) so `sandbox_scenario_check_civil_war_derail()`
   compares `sandbox_scenario_civil_war_months` against it.
4. Add unit test coverage in `sandbox-mod-core`.
5. Sync `core/` into `_sandbox`, regenerate, run `--check`, and compile HSL.

## Acceptance criteria

- Existing arcs without `civil_war_max_months` keep the 12-month threshold.
- Unit tests pass in `sandbox-mod-core`.
- `build_scenario_catalog.py --check` and HSL compile pass in `_sandbox`.

Status: resolved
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

## Answer

Added the optional per-arc civil-war derail cap `gate.civil_war_max_months`
(ADR-0014) test-first in sandbox-mod-core, then synced into `_sandbox`
only (`_sandbox-r56` untouched, per dispatch).

Design (the ticket's stamp-a-global option): every generated
`gen_<arc>_seed()` now stamps `global.&sandbox_scenario_civil_war_max_months`
- the declared gate value, or the default 12 when absent - before seeding
actors. Stamping on every seed (not only when declared) is deliberate: a
repick re-seeds, so the cap can never leak from the previous arc into the
next. The core derail macro reads the stamped global instead of a literal
12, with a below-floor fallback to 12 if the global is unstamped or
under 12 (defensive; validated specs can only stamp >= 12 or the default).

Files changed:

- sandbox-mod-core (`C:\Users\evgeny\Repos\HoI4\sandbox-mod-core`):
  - `tools/build_scenario_catalog.py` (+21/-1): `[gate]` validation accepts
    optional `civil_war_max_months` as an integer >= 12 (instruction 2;
    the goal text's "positive integer" is read through it - a tighter cap
    than the standard 12 is not offered); a gate carrying only this field
    no longer trips the "derail pair nor hold set" error; new
    `civil_war_max_months(data)` helper (declared value or 12); seed
    emission stamps the global for every wired arc.
  - `common/macros.hml` (+6/-1): `$sandbox_check_aggressor_civil_war()`
    compares against the stamped global via a `cw_limit` temp (floored
    at 12) instead of the literal 12. Counter increment/reset and the
    `aggressor_civil_war` log pair are unchanged.
  - `tools/test_build_scenario_catalog.py` (+53/-0): 5 new tests (below)
    plus the GEN_GOLDEN seed block gaining the default stamp line.
- `_sandbox`: `core/tools/build_scenario_catalog.py` and
  `core/tools/test_build_scenario_catalog.py` synced byte-identical
  under `core/tools/`; `common/macros.hml` (+6/-1) synced to both the
  mod root and `core/common/` (manual copies, deliberately not a plain
  `sync_core.py` run, which would also have written `_sandbox-r56`);
  regenerated `99_sandbox_scenarios_gen.hsl` (+11: exactly one
  `= 12` stamp line per wired arc, since no shipped spec declares the
  field yet). Catalog and restraint artifacts are byte-identical to
  before (md5-verified; the builder's CRLF rewrite of the restraint
  file was restored to its LF bytes).

New unit tests (5, written and run failing before implementation):
`test_civil_war_max_months_absent_stamps_default_12`,
`test_civil_war_max_months_declared_stamps_value` (standalone gate, 24),
`test_civil_war_max_months_with_hold_stamps_value` (hold trio plus 18,
the Wave 2 ticket shape), `test_civil_war_max_months_below_12_fails`,
`test_civil_war_max_months_non_int_fails`. Suite total 71/71.

Acceptance criteria:

- Existing arcs keep the 12-month threshold: every generated seed stamps
  12 for them (diff is only those stamp lines), and the macro floors any
  unstamped/under-12 value at 12. No shipped spec declares the field yet,
  so no arc's behaviour changes in this ticket.
- Unit tests pass in sandbox-mod-core: `71/71 passed`, exit 0.
- `python core/tools/build_scenario_catalog.py . --check` prints
  `12 spec(s), artifacts in sync`, exit 0.
- HSL compilation exits 0: `Recursive compilation completed! Total files
  processed: 143, up to date (skipped): 208`; the compiled macro was
  spot-checked (`cw_limit` temp, `< 12` guard, threshold compare). Extra
  guards `check_derail_arms.py` and `check_pick_gate.py` report 0
  problems for both mods.

Deviations and why:

- Validation floor is >= 12 per instruction 2, not merely positive as
  the goal sentence says; a sub-12 cap would only derail sooner than the
  standard rule and no Wave 2 ticket asks for one (18/24/18 planned).
- `sync_core.py --check` now reports `_sandbox: drifted=0` and
  `_sandbox-r56: drifted=1` (`common/macros.hml` only). Rt56 was left
  untouched per dispatch; its macro picks the change up whenever the
  coordinator next syncs Rt56 (the macro is behaviour-identical there
  until a spec declares the field).
- Documenting `gate.civil_war_max_months` in `docs/gdd/Scenarios.md`
  remains ticket 16's scope. No new arcs were added. Nothing else is
  undone; no commits were made in either repo (core changes await the
  coordinator's core-first commit and pin update, then the `_sandbox`
  commit).

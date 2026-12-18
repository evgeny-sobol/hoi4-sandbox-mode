Status: ready-for-agent
Type: task
Blocked by: 02, 03, 04, 05, 06

# 07 - Wave 1 GDD update and full verification

## Goal

Update `docs/gdd/Scenarios.md` for Wave 1 (Arcs 8-12 and `has_dlc`) and verify
the entire `_sandbox` build.

## Instructions

1. Update `docs/gdd/Scenarios.md`:
   - Document the optional `has_dlc` field in the Arc schema section.
   - Remove the obsolete `HUN` exclusion under "Excluded majors".
   - Update the pool arc-id list (1-6, 8-12; 7 remains unused/parked).
2. Run `python core/tools/build_scenario_catalog.py --check`.
3. Run the repo's HSL compile command and any `.scratch/scripts/` check scripts
   (such as `check_peak_timeout_detail.py`).
4. Confirm zero errors and clean generated `docs/gdd/Scenarios Catalog.md`.

## Acceptance criteria

- `docs/gdd/Scenarios.md` matches the live schema and arc list.
- `build_scenario_catalog.py --check` and HSL compilation pass cleanly.

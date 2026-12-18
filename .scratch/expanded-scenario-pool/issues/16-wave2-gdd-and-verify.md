Status: ready-for-agent
Type: task
Blocked by: 09, 10, 11, 12, 13, 14, 15

# 16 - Wave 2 GDD update and full verification

## Goal

Update `docs/gdd/Scenarios.md` for Wave 2 (Arcs 13-19 and
`gate.civil_war_max_months`) and verify the full `_sandbox` build.

## Instructions

1. Update `docs/gdd/Scenarios.md`:
   - Document `gate.civil_war_max_months` in the Arc schema and Lifecycle
     sections.
   - Update the pool arc-id list (1-6, 8-19; 7 remains unused/parked).
2. Run `python core/tools/build_scenario_catalog.py --check`.
3. Run the repo's HSL compile command and all `.scratch/scripts/` check
   scripts.
4. Confirm zero errors and clean generated `docs/gdd/Scenarios Catalog.md`.

## Acceptance criteria

- `docs/gdd/Scenarios.md` matches the live schema and arc list.
- `build_scenario_catalog.py --check` and HSL compilation pass cleanly.

# 10: Static guards and acceptance verification across both mods

Status: ready-for-agent
Type: task
Blocked by: 03, 05, 06, 08, 09

## What to build

Lock the iteration-2 invariants with automated static checks and verify the full
feature set in `_sandbox` and `_sandbox-r56` playtest/observer logs.

- Add or extend shared static guards under `.scratch/scripts/` (synced from
  `sandbox-mod-core` into both mods):
  - Assert zero `interface/*.gui` files exist in either mod (ADR-0010).
  - Assert `check_economic_posture.py` still passes at 825 plans and zero
    per-tag `targeted_modifier` idea files exist (ADR-0007, ADR-0011).
  - Assert every peak ultimatum event across all shipped arcs in both `_sandbox`
    and `_sandbox-r56` carries a `create_wargoal` on `Defy` and a non-trivial
    concession (`transfer_state`, `puppet`, or
    `sandbox_appeasement_concessions`) on `Submit`.
  - Assert `sync_core.py --check`, `build_scenario_catalog.py --check`, and
    `disable_ai_for_national_focuses.py --check` all exit 0.
- Run verification sessions (via `.scratch/scripts/extract_sandbox.py`, raising
  only the needed `#sandbox` log gates per run so `game.log` stays readable):
  - Verify `honor_justify_friend_start`, `tyranny_law_rate` in census,
    `rivals_feud_spirit_on` / `_off`, `sc_appeased` or `sc_ignite` +
    `sc_join_call_*`, zero raw localisation keys, and zero mod-attributable
    `error.log` lines in both `_sandbox` and `_sandbox-r56` (including the 200
    opinion scale in Rt56).
- Tick verified items in the GDD acceptance checklists of each mod and record
  evidence in `.scratch/salient-mechanics/verification-run.md`.

## Acceptance criteria

- [ ] All static guard scripts exit `0` on both `_sandbox` and `_sandbox-r56`
      and fail when deliberately fed a violation (negative self-test).
- [ ] `sync_core.py --check` reports `drifted=0` across both mods (excluding any
      known documented `AGENTS.md` lore-attribution line).
- [ ] `error.log` shows zero script, trigger, modifier, scope, or localisation
      errors attributable to `_sandbox` or `_sandbox-r56`.
- [ ] Verification run evidence is recorded in
      `.scratch/salient-mechanics/verification-run.md` and proven acceptance
      boxes are ticked in `docs/gdd/*.md`.

## Out of scope

- Balancing numerical weights beyond fixing defects uncovered by the acceptance
  runs.

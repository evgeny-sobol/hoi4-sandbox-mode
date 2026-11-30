# 10: Static guards and acceptance verification across both mods

Status: implemented (static half done, runtime half awaiting a playtest)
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

## Comments

### Static half: done, in the record

`python .scratch/scripts/check_acceptance_static.py` exits 0 on both mods and
`--self-test` reports `selftest failures: 0`, i.e. every check is proven to fail on
a fixture that violates it. Output and per-check figures:
`.scratch/salient-mechanics/verification-run.md`.

- **Zero `interface/*.gui`** in both mods (ADR-0010).
- **825 plans** per mod, `275 / 275 / 275` across the tiers, per-tier contract intact
  (ADR-0007); **no per-tag `targeted_modifier` idea table** (ADR-0011).
- **Every peak ultimatum priced**: 6 arcs, 16 unique ultimatums, 28 call sites per
  mod. Each `Defy` carries `$create_wargoal(PREV, topple_government)`; each
  `Submit` transfers states, puppets the target, or applies
  `sandbox_appeasement_concessions`, signs a mutual NAP, and (where it transfers
  land) falls back to the concessions inside `if sandbox_submit_land == 0`.
- `sync_core.py --check` and `build_scenario_catalog.py --check` both exit 0, the
  only remaining sync line being the documented `AGENTS.md` overwrite. The guard
  filters exactly that line and nothing else.
- `disable_ai_for_national_focuses.py --check` needs `-in`/`-out`, so it is run by
  the guard with the vanilla focus dir and the mod's own `common/national_focus`,
  and the guard turns its exit into a problem line. On `_sandbox-r56` the vanilla
  tool cannot read the includes back (they carry per-focus extras), so r56 is
  checked by source parity instead: every Rt56 focus has a row and every row has an
  `ai_will_do`.

### Two r56 defects this ticket found and fixed

`_sandbox-r56/common/national_focus/spain.include` was stale against the Rt56
source: `SPR_factory_and_plant_committees` and `SPR_to_do_that_which_is_right` had
no row at all, and `SPR_portuguese_anarchism` / `SPR_support_french_communists` had
lost their `sandbox_log_cw_ignition` completion reward. Both are silent in the
compiler - a missing row is an omission, not a failed splice - so nothing but a
coverage check catches them. Regenerated the file (16-line diff) and recompiled.

The same investigation produced a compile-command correction worth keeping: the
Rt56 overlay compiles against the **workshop** root
`C:\Games\Steam\steamapps\workshop\content\394360\820260968`, per
`docs/gdd/Road to 56.md`. Against the vanilla root the run reports `ERRORS: 283`,
all of it `Vanilla source not found` / `Block path segment` for Rt56-only paths;
against the correct root the same run reports 475 files and no error count at all.

### Runtime half: not run, and no box ticked from it

No sandbox session was launched this iteration, so no GDD acceptance box is ticked
on the strength of this ticket. The last extract (2026-11-23, 7,270 lines) predates
tickets 09 and 10 and contains none of the tokens in question, so it is not
evidence. `verification-run.md` lists each remaining box with the grep it needs and
records that all eight tokens are wired in both mods' source, so a run that reaches
the state will log them.

### Guards

`check_acceptance_static` joins the ten-guard set; all ten run clean in both mods
(`check_join_lever`, `check_if_else`, `check_peak_coverage`, `check_derail_arms`,
`check_pick_gate`, `check_repick_gate`, `check_peak_timeout_detail`,
`check_economic_posture`, `check_focus_splices`, `check_acceptance_static`).

### Commits

core `51b10d0` (guard + sync entry), `_sandbox` `eacda08` (pin + guard),
`_sandbox-r56` `27e8dc6` (pin + guard + `spain.include`). Nothing pushed.
`AGENTS.md` reverted in both mods after the sync, as before.

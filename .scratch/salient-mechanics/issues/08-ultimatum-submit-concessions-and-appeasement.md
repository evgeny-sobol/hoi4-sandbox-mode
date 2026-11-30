# 08: Meaningful ultimatum Submit concessions and Appeasement arc resolution

Status: implemented (awaiting playtest verdict)
Type: task
Blocked by: 07

## What to build

Eliminate the nearly free `-10%` war-support `Submit` exploit on peak ultimatums
across all six shipped arcs in `_sandbox` and `_sandbox-r56`, and introduce the
`Appeasement` end state (`CONTEXT.md`) when every target yields without war.

- Reweight AI `Submit` (`ai_chance`): lower base weight from `30` to `15`,
  doubled (`x2`) only when the target fields fewer than 25% of the aggressor's
  divisions and has neither a faction ally nor a major guarantor.
- Replace the placeholder war-support-only `Submit` effect on every peak
  ultimatum in both mods with real geopolitical concessions:
  - **Contiguous border/claim targets** (`CZE` Sudetenland, `POL` Corridor/east,
    `FRA` Alsace-Lorraine, `EST`/`LAT`/`LIT`, `ROM` Bessarabia, `BEL`/`HOL`/`LUX`,
    `YUG` coast / `SWI` Alpine border, `IRE`, `CHI` northern border): transfer
    the disputed border states that the target currently owns/controls to the
    aggressor (or puppet micro-states such as `LUX` / Baltic trio where complete
    submission is the demand), plus establish a mutual non-aggression pact. If
    the target no longer owns the specific border states, fall back cleanly to
    the concession spirit below so `Submit` is never a free click.
  - **Great-power / overseas hegemony targets** (`ENG`, `USA`, `SOV`, `JAP`,
    `AST`, `MON`): apply the 365-day `sandbox_appeasement_concessions` national
    spirit (`cic_to_target_factor = 0.20` to the aggressor via targeted or
    factory-transfer effect / spirit, `stability_factor -0.15`,
    `war_support_factor -0.20`), drop active guarantees on the aggressor's
    neighbors, and sign a non-aggression pact.
- Track yielded targets in `global.sandbox_submitted_targets[]` (cleared at
  startup and on every repick). Whenever all existing targets in
  `global.sandbox_targets[]` have submitted (and none defied or entered war with
  the aggressor):
  - Resolve the arc via **`Appeasement`**: log `sc_appeased` + `sc_end`
    (`<arc>_appeased`), fire a diegetic world `news_event` announcing the
    diplomatic settlement, set `global.sandbox_scenario_phase = 3`, and trigger
    the standard repick gate (`sandbox_scenario_repick_pending = 1`) on random
    sessions so the arc never idles for 12 months into `peak_timeout`.
- Update the Scenarios GDD chapter in both mods and compile cleanly.

## Acceptance criteria

- [ ] No peak ultimatum in either mod allows a human or AI target to `Submit`
      for a bare war-support penalty alone; every `Submit` transfers states,
      puppets, or applies `sandbox_appeasement_concessions` + NAP.
- [ ] Guarded state transfers never fail or log errors if a third party already
      annexed one of the disputed states (falling back to the concession spirit).
- [ ] When every live target of the active variant chooses `Submit`, the arc
      transitions to `phase = 3` within the same event/tick, emits
      `sc_appeased` + `sc_end` (never `sc_derail`), fires the settlement
      `news_event`, and repicks on random sessions.
- [ ] If at least one target chooses `Defy` while another chooses `Submit`, the
      arc stays at `phase = 2` so the aggressor presses its wargoal against the
      defying target.
- [ ] Both mods compile cleanly with UTF-8 BOM localisation intact and zero
      `error.log` entries.

## Out of scope

- Adding new scenario arcs beyond the six shipped arcs in each mod.

## Comments

### Implementation (2026-11-25)

Commits: core `2070a34`, `_sandbox` `cfca077`, `_sandbox-r56` `9d259c1`.
Both mods pin core at `2070a34`, trees clean, nothing pushed.

Files changed (same set in both mods except the per-mod catalogs):

- `sandbox-mod-core`: `common/ideas/99_sandbox_ideas.hsl` (spirit),
  `common/macros.hml` (the `$sandbox_submit_*` price macros),
  `common/scripted_effects/99_sandbox_engine.hsl`
  (`sandbox_scenario_check_appeasement`, `sandbox_scenario_stamp_submit_threshold`).
- `_sandbox` / `_sandbox-r56`: all six `events/99_sandbox_scenario_*.hsl`,
  `events/99_sandbox_scenario_news.hsl` (six settlements),
  `common/scripted_effects/99_sandbox_scenarios.hsl` (resolver + ledger clears
  + threshold stamps), `localisation/english/99_sandbox_l_english.yml`,
  `docs/gdd/Scenarios.md`.

Decisions worth keeping:

1. **`ai_chance` is a trigger body.** The first draft computed the division
   inside the modifier with `set_temp_variable`; that is an effect in a trigger
   block, dropped by the engine. The threshold is now
   `global.sandbox_submit_cut`, stamped once per arc by
   `sandbox_scenario_stamp_submit_threshold()` at the top of each
   `sandbox_fire_<arc>_peak()`. `check_variable = { THIS.num_divisions <
   global.sandbox_submit_cut }` is the comparison form that needs no temp.
2. **`THIS` is not `THIS` inside a nested scope.** `$sandbox_submit_drop_guarantees`
   first used `limit: ROOT->has_guaranteed(THIS)` inside `ROOT = { }` under a
   neighbour loop; there THIS *is* ROOT, so the test asked whether the target
   guarantees itself and cancelled nothing. It compiles and reads correctly.
   Fixed by moving the test into the body as `if has_guaranteed(PREV)`, where
   PREV is still the neighbour.
3. **HSL scripted effects take no arguments.** The first draft put the price
   logic in `sandbox_submit_border(_agg_, _states_)`; only macros are
   parameterised. Everything lives in `common/macros.hml`, and macro libraries
   resolve calls at definition time, so `$sandbox_submit_hopeless` must be
   declared before `$sandbox_submit_ai_chance` that calls it.
4. **`num_divisions` is a value, not an arithmetic operand.** `GER.num_divisions`
   works in `check_variable` and in `set_variable`'s math block, which is what
   the threshold stamp uses.
5. **The industrial concession is a factory transfer, not `cic_to_target_factor`.**
   That modifier only works in a `targeted_modifier`, which needs a literal
   `tag =` at idea-definition time, and the aggressor is a runtime value - the
   per-tag idea table ADR-0011 forbids. `add_offsite_building` moves two
   civilian factories to the aggressor instead (vanilla precedent:
   `events/AAT_Denmark.txt:5955`, `CZE_outsourced_weapons_production`).
6. **Resolution runs from the submission, not only from the tick.** The ticket
   asks for "within the same event/tick", so `$sandbox_submit_record` calls
   `sandbox_scenario_check_appeasement()` directly; `sandbox_scenario_tick()`
   calls it once more as a safety net before the derail dispatcher. The gate is
   phase `== 2` and the resolver sets phase 3, so a mixed `Defy`/`Submit` arc
   finds a hold-out and stays at peak.
7. **`sc_appeased` replaces `sc_success`.** Ignition is the director's success;
   an appeased arc is neither a war nor a derail (`CONTEXT.md`: Appeasement), so
   it logs `sc_appeased` + `sc_end <arc>_appeased` only.
8. **State choices**: `CZE` 69/74/972 (Sudeten), `POL` 85/807/86,
   `FRA` 17 (Alsace) and 735 (Savoy), `YUG` 102/103, `SWI` 846 (Ticino),
   `ROM` 78/766 (Bessarabia), `BEL` 980/977, `HOL` 7, `IRE` 113, `CHI` 1039/608.
   Puppets: `LUX`, `EST`, `LAT`, `LIT`.

Unproven, needs a sandbox run:

- That a full-yield arc closes in the event and repicks, with one settlement
  broadcast and no `sc_derail`.
- That `has_guaranteed(PREV)` cancels only the guarantees the yielding country
  actually holds, and that the aggressor's neighbour list is the right set.
- That `puppet(PREV)` from the aggressor's scope takes the yielding target
  without an autonomy crash.
- That `add_offsite_building` at `level = -2` on the target is accepted when it
  has exactly two factories.

Guards: `check_peak_coverage`, `check_if_else`, `check_derail_arms`,
`check_pick_gate`, `check_repick_gate`, `check_peak_timeout_detail`,
`check_economic_posture`, `check_focus_splices` - all clean. Both mods compile;
r56 reports `ERRORS: 256`, all pre-existing `Vanilla source not found` and
`Block path segment` noise. l10n kept its BOM in both mods
(`raw[:3] == b"\xef\xbb\xbf"`).

Note: `sync_core.py` still overwrites each mod's `AGENTS.md` with core's copy
(the `handoff-05` false drift). Both were reverted before committing; this
ticket does not fix it.

### Correction (review)

`transfer_state` runs in the aggressor's scope (`$sandbox_submit_state` hops
into `_agg_`). France yields state 28 (Alsace-Lorraine) and state 17
(Lorraine). The industrial price is `round(civilian factories * 0.2)`, not a
flat two. `$sandbox_submit_nap` is gone; callers use `$sandbox_mutual_nap`.

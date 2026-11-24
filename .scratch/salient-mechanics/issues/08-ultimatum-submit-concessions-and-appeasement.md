# 08: Meaningful ultimatum Submit concessions and Appeasement arc resolution

Status: ready-for-agent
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

# 07: Scenario arc bugfixes, Defy wargoal parity, and world news broadcasts

Status: implemented (awaiting playtest verdict)
Type: task
Blocked by: None (can start immediately)

## What to build

Repair variant routing and missing `Defy` wargoals in the shipped scenario arcs,
and broadcast `crises` and `peak` escalations via diegetic world `news_event`s
in both `_sandbox` and `_sandbox-r56`.

- **Fix `Defy` wargoal parity**: in `nazi_germany`, `fascist_italy`, and
  `militarist_japan` (both mods), make the `Defy` option of every peak ultimatum
  grant the aggressor a wargoal against the defying target
  (`$create_wargoal(PREV, topple_government)`), matching `napoleonic_france`,
  `soviet_west`, and `monarchical_great_britain`.
- **Fix variant-blind `crises` triggers and swapped `nazi_germany` targets**:
  - Make the phase-1 `crises` fire functions and event rivalry boosts respect
    `global.sandbox_target_variant` in `nazi_germany` (variant A heats `CZE`,
    variant B heats `FRA`) and `fascist_italy` (variant A heats `ENG`, variant B
    heats `YUG`), plus audit the remaining four shipped arcs in both mods for
    any hardcoded variant-A tag in phase 1.
  - Fix the swapped/shared `nazi_germany` ultimatum events and localisation so
    `CZE`, `POL`, `FRA`, and `ENG` each receive prose naming their own capital
    and disputed frontier (no more `CZE` or `FRA` reading Warsaw/Corridor text
    or `POL`/`ENG` reading Paris text).
- **Broadcast world `news_event`s (`major = yes`)**:
  - Fire one world `news_event` per arc when the aggressor escalates at the
    `crises` rung (phase 1) and one when peak ultimatums are dispatched at the
    `peak` rung (phase 2), in both `_sandbox` and `_sandbox-r56`.
  - Keep all prose strictly diegetic (naming capitals, rulers, and frontiers;
    never mentioning "scenario", "arc", or "variant" per `CONTEXT.md`:
    `Crisis`).
- Recompile both mods, ensure `99_sandbox_l_english.yml` keeps UTF-8 with BOM in
  both mods, and update the Scenarios GDD chapter where it noted the missing
  GER/ITA/JAP wargoals.

## Acceptance criteria

- [ ] Every peak ultimatum's `Defy` option across all six shipped arcs in both
      `_sandbox` and `_sandbox-r56` grants the aggressor a wargoal against the
      defying target.
- [ ] Rolling variant B in `nazi_germany` or `fascist_italy` fires `crises` even
      if `CZE` or `ENG` no longer exists, adds `+10` rivalry against the live
      variant's target, and shows matching frontier prose on every ultimatum.
- [ ] Every human country in the session receives one diegetic world
      `news_event` at `crises` and one at `peak` (at most two broadcasts before
      resolution).
- [ ] Localisation files retain UTF-8 BOM, no raw localisation keys appear, and
      both mods compile with zero `error.log` entries.

## Out of scope

- Changing `Submit` payouts or adding the `Appeasement` arc outcome (ticket 08).
- `Join lever` war entry and Statecraft crisis decisions (ticket 09).

## Comments

### Implementation (2026-11-25)

Commits: core `fd60e2c`, `_sandbox` `0553aca`, `_sandbox-r56` `f581939`. Both
mods pin core at `fd60e2c`; nothing pushed.

Files, identical in both mods except the catalog's mod-specific top half:

- `common/scripted_effects/99_sandbox_scenarios.hsl` - the six `*_crises`
  functions and the six `*_peak` functions.
- `events/99_sandbox_scenario_nazi_germany.hsl` - split ultimatums + variant
  gate on `.1`.
- `events/99_sandbox_scenario_fascist_italy.hsl`,
  `events/99_sandbox_scenario_militarist_japan.hsl`,
  `events/99_sandbox_scenario_soviet_west.hsl` - variant gate on `.1`, two
  `Defy` wargoals each (ITA, JAP).
- `events/99_sandbox_scenario_news.hsl` (new) - `sandbox_news.1`-`.12`.
- `localisation/english/99_sandbox_l_english.yml` - split `.2`/`.3` keys,
  new `.6`/`.7`, twelve news triples. BOM preserved, LF restored.
- `docs/gdd/Scenarios.md` - three new behaviour paragraphs, two backlog
  bullets rewritten, four acceptance boxes.
- `.scratch/scripts/check_peak_coverage.py` - core change, synced.

### Decisions worth knowing

1. **News broadcast rides the rung, not the event.** The `news_event` call sits
   in the aggressor's scope in the fire function, not inside a country event
   option. A rung that fires broadcasts once even when its crisis event is
   suppressed (dead lead target), and a variant-B session cannot lose its
   broadcast to the variant gate. `major = yes` reaches every human.
2. **Event ids were split rather than made conditional.** `nazi_germany.2/.3`
   were shared by two capitals each, so conditional `title:`/`desc:` blocks
   would have doubled every block and still left the rival `tag(A | B)` trigger.
   `.6`/`.7` carry FRA/ENG with their own prose and a single-tag trigger, which
   is what `check_peak_coverage`'s call-site pairing can verify.
3. **Only GER, ITA, JAP and SOV crises needed the variant gate.** FRA's lead
   target is `BEL` and ENG's is `IRE` in every variant, so gating them would add
   a branch that can never differ. The ticket's "audit the remaining four" is
   satisfied by that, not skipped.
4. **The rivalry boost moved into the gate too, not just the country check.**
   The ticket asks for `+10` against the live variant's target; gating only the
   `country_exists` test would still have heated `CZE` in a B session.
5. **Two of the four "swapped" targets were not swapped, they were shared.**
   `CZE`/`FRA` both ran `.2` and `POL`/`ENG` both ran `.3`; the prose was
   Warsaw/Corridor for all of them. Hence four events, not a remap of two.
6. **News prose is variant-conditional.** A plain `desc` would have named Paris
   in a variant-A broadcast. The `desc: text(...) trigger:` pair keeps one
   broadcast per rung while letting the wording follow the target pair. Single
   variant arcs (FRA, ENG) use plain `desc(...)`.
7. **`check_peak_coverage.py` was wrong, not the new events.** It demanded
   `_t/_d/_a/_b` for every scenario event. `sandbox_rivals.2` has one option and
   no `_b` (false positive that predates this ticket), and a variant-aware
   news event has no plain `_d`. The guard now reads the keys each event
   actually references. Committed in core first, then synced.

### Not proven

No sandbox run yet. Open for the playtest:

- Every `Defy` leaves `sc_goal <aggressor>_on_<target>` (all six arcs).
- A variant-B `nazi_germany` / `fascist_italy` session with `CZE` / `ENG` gone
  still raises `crises`, and the `rivals_terms` line shows the boost on `FRA` /
  `YUG`.
- One broadcast at `crises`, one at `peak`, none after.
- `error.log` clean (the r56 compile reports 214 pre-existing "Vanilla source
  not found" lines for Rt56-only paths; those are the known noise, not this
  change).

### Notes for the next session

- `extract_arc_hooks.py` silently drops the `fascist_america` draft arc (it has
  no `number`), removing arc 7 from the generated `sc_goal_end` gate. That is a
  pre-existing generator gap, unrelated to this ticket, so its output was
  reverted rather than committed. Worth its own ticket.
- `build_scenario_catalog.py . --check` reports "7 spec(s), artifacts in sync".

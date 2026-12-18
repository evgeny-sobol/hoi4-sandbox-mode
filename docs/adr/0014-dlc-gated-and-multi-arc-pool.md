# Support DLC-gated arcs, multi-arc aggressors, and configurable civil-war limits in the scenario pool

Status: accepted

## Context

The initial `_sandbox` scenario pool held one arc per major power (6 ready
arcs, plus 1 parked USA draft), all relying on base-game focus trees. Expanding
the pool with regional-power aggressors and second arcs for existing majors
introduces three structural tensions:

1. Almost all interesting non-major focus trees in vanilla HoI4 (and several
   alt-history major branches) are gated by paid DLCs, and some countries
   (`CHI`) even swap entire focus trees depending on active DLCs.
2. Allowing a second arc for existing majors (`GER`, `SOV`, `FRA`, `ENG`,
   `USA`) means multiple arcs share one aggressor tag, raising the question of
   whether random selection should be uniform over arcs or two-stage (aggressor
   first, then arc).
3. Several high-value alt-history arcs (`GER` Kaiser, `SOV` Romanovs, `FRA`
   Communist) intentionally trigger a scripted civil war, whereas the engine's
   global `aggressor_civil_war` derail currently hard-caps every arc at 12
   consecutive months of civil war.

## Decision

1. **DLC-gated arcs in the pool**: Allow arcs that depend on paid DLCs in
   `_sandbox`. Each such arc spec declares its required DLCs, and the generated
   `eligible` predicate checks `has_dlc` (or the any-of `has_dlc_any` group,
   where vanilla unlocks the tree under alternative DLCs - Poland: United
   and Ready or No Step Back) so the arc is silently excluded from random
   selection when the player does not own the required DLC.
2. **Uniform roll over arcs (including regional powers)**: Regional-power
   aggressors join the same random pool as majors (including `HUN`, reversing
   its earlier exclusion). When a country has multiple arcs, random selection
   remains a single uniform roll over all eligible arcs rather than a two-stage
   roll by aggressor.
3. **Configurable civil-war derail limit**: Keep the default 12-month
   `aggressor_civil_war` derail limit, and add an optional
   `civil_war_max_months` field under `[gate]` in the arc spec for arcs whose
   premise includes a protracted scripted civil war.

## Considered Options

- **Base-game content-portable arcs only (rejected).**
  Avoids DLC checks, but limits non-major expansion to `POL`, `ROM`, `HUN`,
  `YUG`, and `CZE` and excludes the richest regional trees (`PER`, `TUR`,
  `BRA`, `CHI`) and major alt-history branches.
- **Two-stage random roll: aggressor first, then arc (rejected).**
  Gives every aggressor tag equal probability regardless of arc count, but
  complicates the pick/repick logic and flattens majors down to the same
  frequency as minor regional powers.
- **Separate game-rule pool for regional powers (rejected).**
  Preserves a majors-only default, but fragments testing and hides regional
  arcs from standard random sessions.
- **Exempt civil-war arcs from `aggressor_civil_war` derail entirely (rejected).**
  Risks stalling a session forever if the AI deadlocks in a civil war; an
  explicit per-arc `civil_war_max_months` cap preserves derail safety.

## Consequences

- `core/tools/build_scenario_catalog.py` and the arc spec schema need two
  small additions: optional DLC requirements (`has_dlc` all-of and
  `has_dlc_any` any-of) emitted into `eligible` (Wave 1)
  and optional `gate.civil_war_max_months` emitted into the civil-war derail
  check (Wave 2).
- Majors with two arcs roll twice as often as regional powers with one arc in
  random sessions, which is intentional.
- `docs/gdd/Scenarios.md` must be updated when Wave 1 lands to remove the
  obsolete `HUN` exclusion note and document the new spec fields.

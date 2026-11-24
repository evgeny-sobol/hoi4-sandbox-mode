# 04: Statecraft category shell, live status header, and Honor/Tyranny levers

Status: ready-for-agent
Type: task
Blocked by: 01, 02

## What to build

Create the player-only `sandbox_statecraft` decision category (`is_ai = no`,
zero `interface/*.gui` files per ADR-0010) with its live `scripted_localisation`
dashboard and the four country-scoped Honor and Tyranny levers.

- Render four live status blocks in the `sandbox_statecraft` category header:
  1. **Honor & Tyranny**: current scores, active band names, net monthly change,
     and individual rate terms (`obligation_gain` and zero-drift for Honor;
     `war_rate`, `stability_rate`, `tyranny_law_rate`, and home-drift for
     Tyranny).
  2. **Our Rivals**: all three `rivals[]` slots (personal slot 0, national slots
     1-2) showing flag, country name, numeric intensity `0..100`, and band.
  3. **External Threats**: countries in `incoming_threats[]`, rebuilt monthly
     for human countries only (any country holding the human in `rivals[]` at
     `Rival` or `Feud`, or currently embargoing the human).
  4. **World Crisis**: hidden while no scenario runs or during `smolder`
     (phase 0); at `crises` (phase 1) or `peak` (phase 2), shows the active
     aggressor, threatened targets, and crisis stage in diegetic diplomatic
     language (never naming internal arc slugs).
- Add four player-only (`is_ai = no`) country decisions inside
  `sandbox_statecraft`, all routing Honor/Tyranny writes through `$add_honor`
  and `$add_tyranny`:
  - `Emergency Crackdown`: gated on `tyranny >= -75` (not `Libertarian`), 365d
    cooldown; costs `-0.05` stability, grants `+50 PP` and `$add_tyranny(+15)`.
  - `Constitutional Concessions`: gated on `tyranny < 75` (not `Despotic`), 365d
    cooldown; costs `75 PP`, grants `+0.05` stability and `$add_tyranny(-15)`.
  - `Suppress Opposition`: gated on `is_authoritarian_leader()` (`tyranny >= 25`),
    365d cooldown; costs `75 PP` and `-0.05` stability, adds `+0.10` popularity
    to the ruling party and `$add_tyranny(+10)` (fulfilling the Authoritarian
    coup advantage without replacing vanilla focus `available` blocks).
  - `Reaffirm Commitments`: gated on carrying at least one guarantee or faction
    ally and `honor_justify_pulses == 0`, 730d cooldown; costs `100 PP` and
    grants `$add_honor(+10)`.
- Sync shared files from core into both `_sandbox` and `_sandbox-r56`, compile
  both mods, and document the Statecraft surface in the Honor and Tyranny GDD
  chapters.

## Acceptance criteria

- [ ] Zero `interface/*.gui` files exist in either mod (ADR-0010).
- [ ] `sandbox_statecraft` is visible only when `is_sandbox_mode_on()` holds and
      `is_ai = no`; AI countries never evaluate or spend PP on its decisions.
- [ ] The header accurately reflects live Honor/Tyranny component rates
      (including `tyranny_law_rate`), numeric `0..100` Rivalry slots,
      `incoming_threats[]`, and phase 1-2 World Crisis status (staying hidden at
      phase 0).
- [ ] Taking each of the four decisions applies its exact cost, cooldown, band
      gate, trait swap, tooltip, and `#sandbox` log entry.
- [ ] `Suppress Opposition` raises ruling-party popularity by 10 percentage
      points for `Authoritarian` and `Despotic` leaders and is unavailable below
      `tyranny = 25`.
- [ ] Both mods pass core sync, compile cleanly, and produce no raw localisation
      keys or `error.log` entries.

## Out of scope

- Targeted Rivalry decisions and `Press Casus Belli` (ticket 05).
- Human `Civil-war backing` decisions (ticket 06).
- Scenario crisis intervention decisions (ticket 09).

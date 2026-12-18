# Expanded Scenario Pool (`_sandbox`, vanilla)

Status: planned
Scope: vanilla HoI4 (`_sandbox` only; `_sandbox-r56` deferred)

## Decisions

- **DLC policy**: Paid-DLC arcs are allowed, gated via `has_dlc` in the
  generated `eligible` check (see ADR-0014).
- **Pool composition**: Regional-power aggressors and second arcs for existing
  majors share the single random pool. Selection stays uniform over eligible
  arcs.
- **HUN**: Re-included in the pool (Habsburg restoration).
- **USA**: Add Communist USA (`End Monarchism / Shatter the Empires`) in Wave
  1; keep the parked Fascist USA draft (`USA_fascist_america_scenario.toml`)
  parked for now.
- **Civil-war arcs**: Allowed in Wave 2, using `hold_ideology` plus an optional
  `gate.civil_war_max_months` override (default remains 12 months).

## Wave 1: Clean arcs (no civil war, minimal engine changes)

Engine prerequisite: optional `has_dlc` list in arc spec -> `eligible`.

| # | Tag | Arc concept                         | Ideology / start  | DLC requirement         | Candidate target variants          |
|---|-----|-------------------------------------|-------------------|-------------------------|------------------------------------|
| 1 | POL | Sanation Revanchism                 | Neutrality (same) | Poland: United / NSB    | A: `LIT, LAT, EST`; B: `CZE, LIT`  |
| 2 | ROM | Balkan Dominance                    | Democratic (same) | DoD (base game)         | A: `BUL, HUN`; B: `BUL, GRE, TUR`  |
| 3 | HUN | Habsburg Restoration                | Neutrality (same) | DoD (base game)         | A: `AUS`; B: `AUS, CZE` or `ROM`   |
| 4 | PER | Pahlavi Imperial Expansion          | Neutrality (same) | Graveyard of Empires    | A: `AFG`; B: `AFG, IRQ`            |
| 5 | USA | Communist Anti-Imperialism          | Communism (flip)  | Man the Guns (check)    | A: `ENG, FRA`; B: `JAP, GER`       |

## Wave 2: Deep, regime-flip, and civil-war arcs

Engine prerequisite: optional `gate.civil_war_max_months` in arc spec.

| #  | Tag | Arc concept                         | Ideology / start    | DLC requirement         | Candidate target variants          |
|----|-----|-------------------------------------|---------------------|-------------------------|------------------------------------|
| 6  | TUR | Ottoman Restoration                 | Neutrality (flip)   | Battle for the Bosporus | A: `GRE, IRQ`; B: `GRE, YUG`       |
| 7  | BRA | Estado Novo / South American Hegem. | Neutrality (flip)   | Trial of Allegiance     | A: `BOL, URG`; B: `BOL, CHL`       |
| 8  | CHI | Nationalist China (`_sea` tree)     | Neutrality (same)   | NCNS                    | A: `SIK, XSM, TIB`; B: `MAN, JAP`  |
| 9  | GER | Kaiser / Monarchist Restoration     | Neutrality (CW)     | Gotterdammerung         | A: `BEL, LUX`; B: `FRA, ENG` / SOV |
| 10 | SOV | Romanov Restoration (Tsar)          | Neutrality (CW)     | No Step Back            | Eastern / Pacific empire targets   |
| 11 | FRA | Communist World Revolution          | Communism (CW)      | La Resistance           | A: `ENG, GER`; B: `ITA, SPR`       |
| 12 | ENG | Communist Britain                   | Communism (flip)    | Man the Guns            | A: `GER`; B: `USA`                 |

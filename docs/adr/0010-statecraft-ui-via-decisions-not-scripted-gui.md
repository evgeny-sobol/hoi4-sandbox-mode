# Build player-facing statecraft UI on decisions and events, not Scripted GUI

Status: accepted

## Context

The first iteration of Honor, Tyranny, Rivals, Economic posture, Civil-war
backing and Scenarios exposed player-facing state only through a leader-trait
tooltip (`leader_personality`) and focus `available` gates. Making those
mechanics salient and interactive requires a persistent status readout (band
progress, drift terms, who holds the player as a rival, active crisis phase)
and clickable levers between national focuses.

Hearts of Iron IV overhaul mods normally build custom panels with `scripted_gui`
and `interface/*.gui` files. However, `_sandbox` and `_sandbox-r56` deliberately
ship zero `interface/*.gui` overrides so vanilla patches (1.20+) and The Road to
56 updates cannot break layout containers or require maintaining two parallel
GUI trees.

## Decision

All player-facing sandbox dashboards and interactive levers live on standard
Clausewitz surfaces: one `decision_category` header rendered with
`scripted_localisation`, targeted decisions (`is_ai = no`, using bounded
`target_array` lists), diplomatic/news events, leader traits and national
spirits. No `scripted_gui` or `interface/*.gui` files are added.

## Considered Options

- **Custom `scripted_gui` windows embedded in Politics and Diplomacy
  (rejected).** Gives graphical bars and buttons next to leader portraits, but
  couples both mods to upstream `.gui` container names and layout coordinates
  across vanilla and Rt56 patches.
- **Keep leader-trait tooltips and focus gates as the only UI (rejected).**
  Leaves the player with no active levers outside focus trees and hides incoming
  rivalries and world-crisis progression.

## Consequences

- Every state readout must fit cleanly into `scripted_localisation` text blocks
  inside the decision category description and event descriptions.
- Interactive buttons stay `is_ai = no` so AI countries continue to run their
  calibrated monthly loops without spending political power on player levers.
- Shared statecraft decisions and localisation keys can live in
  `sandbox-mod-core` and sync into both `_sandbox` and `_sandbox-r56` without
  per-mod GUI adaptation.

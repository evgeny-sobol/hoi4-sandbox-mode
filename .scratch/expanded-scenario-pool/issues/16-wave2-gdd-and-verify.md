Status: resolved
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

## Answer

Updated `docs/gdd/Scenarios.md` (+45/-23) for Wave 2 and verified the
full `_sandbox` build. No code, spec or generated-artifact changes were
needed: the GDD was the only stale surface, and every Wave 2 mechanism
it now describes (civil-war cap stamping, arc-scoped splices) was
already shipped and spot-checked in tickets 08 and 12-15.

GDD changes:

- Selection: arc-id list extended to 1 GER, 2 ITA, 3 JAP, 4 SOV, 5 FRA,
  6 ENG, 8 POL, 9 ROM, 10 HUN, 11 PER, 12 USA, 13 TUR, 14 BRA, 15 CHI,
  16 GER (Kaiser), 17 SOV (Romanov), 18 FRA (communist), 19 ENG
  (communist); id 7 remains unused/parked. Regional aggressors listed
  with TUR/BRA/CHI added, and the multi-arc rule stated: GER, SOV, FRA
  and ENG each carry a second arc and the uniform roll means a
  multi-arc major rolls twice as often (ADR-0014).
- Pool and selection: pin paragraph updated from eleven to the eighteen
  wired pin functions (ids 1-6 and 8-19).
- Arc schema: the TOML `[gate]` example gained `civil_war_max_months`,
  and the prose now documents it (integer >= 12, seed-stamped into
  `global.sandbox_scenario_civil_war_max_months` every pick/repick so a
  repick never inherits the previous arc's cap, macro compares against
  the stamped value floored at 12; shipped overrides Kaiser 18,
  Romanov 24, communist France 18, all else default 12). The boosts
  paragraph also gained the multi-arc scoping rule: aggressors with
  more than one wired arc emit `$ai_scenario_focus_boost_arc(N)`,
  `$ai_scenario_focus_boost_variant_arc(N, variant)`, scenario-lined
  completion-gated blocks and `$ai_scenario_focus_suppress_arc(N)` so
  boosts/suppresses hold only under their own arc; single-arc
  aggressors keep the unscoped forms.
- Ladder table and text: calendars extended to all eighteen shipped
  specs with arc numbers disambiguating second arcs of the same tag
  (GER 1 vs 16, SOV 4 vs 17, FRA 5 vs 18, ENG 6 vs 19): TUR deep 18/34,
  BRA and the second GER/FRA/ENG arcs 14/28, CHI on the 12/24 template.
- Lifecycle: the civil-war derail now reads against the arc's stamped
  cap instead of a flat 12 months; the repick sentence updated to wired
  ids 1-6 and 8-19.
- Out of scope: the Wave 2 bullet removed as shipped; the catalog
  bullet now reads Waves 1-2, eighteen wired arcs, ids 1-6 and 8-19,
  plus the parked USA draft.

Files changed: `docs/gdd/Scenarios.md` (+45/-23) in `_sandbox` only
(no core copy of this per-mod doc exists, ASCII-clean, LF throughout,
tables kept pipe-aligned in the existing style). No other file was
modified; sandbox-mod-core is untouched.

Verification (final lines):

- `python core/tools/build_scenario_catalog.py . --check`:
  `19 spec(s), artifacts in sync`, exit 0 (18 wired arcs plus the
  parked draft; generated catalog clean, no drift reported).
- HSL compilation: `Recursive compilation completed! Total files
  processed: 0, up to date (skipped): 358`, exit 0 (incremental; the
  touching compiles ran in tickets 09-15).
- No-argument code guards, all exit 0 with 0 problems/offenders:
  `check_derail_arms.py`, `check_economic_posture.py`,
  `check_focus_splices.py`, `check_if_else.py`, `check_join_lever.py`,
  `check_peak_coverage.py`, `check_peak_timeout_detail.py`,
  `check_pick_gate.py`, `check_repick_gate.py`,
  `check_scorer_self_exclusion.py`, and `check_acceptance_static.py`
  `--self-test` (0 failures).
- Argument guards, correctly invoked, exit 0: `check_cw_fuses.py`
  (vanilla roots: `ok: no new civil-war fuses (141 sites)`; Rt56 roots:
  241 sites), `check_rivalry_delta.py <extract>` (per-term probe:
  `pair-months judged: 16034`, `problems: 0`).

Three guards do not exit 0, all on inputs outside this repo's code and
all failing identically at the ticket-07 baseline:

- `check_acceptance_static.py` (problems: 4) fails only its sync
  sub-check: `DIFF common/macros.hml` (ticket 08) and
  `DIFF localisation/english/99_sandbox_l_english.yml` (Waves 1-2
  strings), both `_sandbox-r56`-side drift. Every dispatch since
  ticket 08 forbids touching `_sandbox-r56`, and `_sandbox` itself
  reports `drifted=0`; all other acceptance sub-checks (ultimatum
  prices over all 18 peaks, catalog agreement, focus gate, ADR
  guards) pass within the same run.
- `check_rival_slot_uniqueness.py` replays the 2026-12-16 session
  extract (pre-Wave-1): event stream 0 duplicate writes, census
  `HUN: census shows HUN in more than one slot` on 2 of 504 rows.
  Historical session data, not a current-code verdict.
- `check_ru_mirror.py docs/gdd/National Focuses.md "docs/gdd/National
  Focuses - RU.md"`: `sections: False` - the RU mirror lacks the EN
  sections "Advisors and slot-limited focuses" and "Scenario modifiers
  (generated)" (checkboxes match). Pre-existing translation lag in a
  per-mod RU file, unrelated to Scenarios.md. (The script rewrites the
  RU file's punctuation in place; its line endings were restored
  afterwards so the file is git-clean.)

Deviations and why: none in scope. The three non-zero guards above are
reported rather than fixed: one is the intentional Rt56 sync lag the
dispatches forbid touching, one judges a past game session, and one a
Russian translation. Nothing else is undone; no commits were made in
either repo. Wave 1+2 are now both shipped in `_sandbox`: 18 wired
arcs (ids 1-6, 8-19), DLC gates (all-of and any-of), per-arc civil-war
caps, and arc-scoped splices for the four multi-arc aggressors.

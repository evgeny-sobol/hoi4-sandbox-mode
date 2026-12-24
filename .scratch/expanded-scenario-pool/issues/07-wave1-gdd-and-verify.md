Status: resolved
Type: task
Blocked by: 02, 03, 04, 05, 06

# 07 - Wave 1 GDD update and full verification

## Goal

Update `docs/gdd/Scenarios.md` for Wave 1 (Arcs 8-12 and `has_dlc`) and verify
the entire `_sandbox` build.

## Instructions

1. Update `docs/gdd/Scenarios.md`:
   - Document the optional `has_dlc` field in the Arc schema section.
   - Remove the obsolete `HUN` exclusion under "Excluded majors".
   - Update the pool arc-id list (1-6, 8-12; 7 remains unused/parked).
2. Run `python core/tools/build_scenario_catalog.py --check`.
3. Run the repo's HSL compile command and any `.scratch/scripts/` check scripts
   (such as `check_peak_timeout_detail.py`).
4. Confirm zero errors and clean generated `docs/gdd/Scenarios Catalog.md`.

## Acceptance criteria

- `docs/gdd/Scenarios.md` matches the live schema and arc list.
- `build_scenario_catalog.py --check` and HSL compilation pass cleanly.

## Answer

Updated `docs/gdd/Scenarios.md` (+51/-28) for Wave 1 and verified the
whole `_sandbox` build. Two hardcoded arc-count guards were also fixed
at their authoritative core copies, and the shared localisation was
synced into `_sandbox-r56` (see deviations).

GDD changes (`docs/gdd/Scenarios.md` only; no core copy exists):

- Selection: pool predicate now includes met DLC requirements
  (ADR-0014); arc ids listed as 1 GER, 2 ITA, 3 JAP, 4 SOV, 5 FRA,
  6 ENG, 8 POL, 9 ROM, 10 HUN, 11 PER, 12 USA, id 7 unused/parked;
  regional aggressors share the single uniform pool.
- Pool and selection: pin paragraph updated from six to the eleven
  wired pin functions; the eligibility bullet documents the DLC gate
  chaining and that a pin bypasses it.
- Excluded majors: the obsolete HUN exclusion bullet is removed. The
  section now carries only the parked USA fascist draft (id 7, no
  dispatchable branches) and notes HUN ships as Arc 10.
- Arc schema: the TOML example gained `has_dlc` and `has_dlc_any`
  lines, and the prose now documents both: `has_dlc` is the all-of
  list chained as `and has_dlc("<name>")` on the eligible line
  (absence/empty = no gate), `has_dlc_any` is the any-of group for
  alternative-DLC trees emitted as `(has_dlc("<a>") or has_dlc("<b>"))`,
  with Poland (PUR-or-NSB) as the shipped example and PER/USA as the
  single-DLC examples. Also removed a stale "(humans proceed on
  schedule)" clause: the generated peak rung has no human arm
  (ADR-0009), matching the builder and the shipped code.
- Ladder table and text: calendars extended to all eleven shipped
  specs (ROM joins the 12/24 template; ENG/HUN 10/20; FRA 14/30;
  POL 16/30; PER 16/28; SOV/USA 16/32).
- Lifecycle: repick roll now described over the wired ids 1-6 and
  8-12, id 7 noted as the parked draft with no dispatchable branches.
- Out of scope: the stale "flip and imperial arcs live in Rt56" and
  "six arcs plus the USA draft" bullets replaced with Wave 2
  (`gate.civil_war_max_months`) and eleven wired arcs plus the draft.

Guard fixes (authoritative in sandbox-mod-core, synced into `_sandbox`
and `_sandbox/core/`):

- `.scratch/scripts/check_join_lever.py` (+6/-4): expected peak invite
  count was hardcoded to 6; it now derives one-per-arc-event-file, so
  `_sandbox` (11) and `_sandbox-r56` (6) both pass.
- `.scratch/scripts/check_acceptance_static.py` (+5/-2): the ultimatum
  peak-function count was hardcoded to 6; it now derives the same
  per-mod arc-file count. Its `--self-test` still passes (0 failures).

Verification (final lines):

- `python core/tools/build_scenario_catalog.py . --check`:
  `12 spec(s), artifacts in sync`, exit 0 (11 wired arcs plus the
  parked draft; generated catalog clean, no drift reported).
- HSL compilation: `Recursive compilation completed! Total files
  processed: 0, up to date (skipped): 351`, exit 0 (incremental; the
  touching compiles ran in tickets 02-06).
- No-argument guards, all exit 0 with 0 problems/offenders:
  `check_acceptance_static.py` (also `--self-test`: 0 failures),
  `check_derail_arms.py`, `check_economic_posture.py`,
  `check_focus_splices.py`, `check_if_else.py`, `check_join_lever.py`,
  `check_peak_coverage.py`, `check_peak_timeout_detail.py`,
  `check_pick_gate.py`, `check_repick_gate.py`,
  `check_scorer_self_exclusion.py`.
- Argument guards, correctly invoked, exit 0: `check_cw_fuses.py`
  (vanilla roots: `ok: no new civil-war fuses (141 sites)`; Rt56 roots:
  241 sites), `check_rivalry_delta.py <extract>` (per-term probe:
  `pair-months judged: 16034`, `problems: 0`).

Two guards do not exit 0, both on inputs outside this repo's code and
both failing identically before any ticket-07 edit (baseline runs taken
first):

- `check_rival_slot_uniqueness.py` replays the 2026-12-16 session
  extract (`logs/sandbox_extract.txt`, game.log 22:33 that day, before
  Wave 1): event stream 0 duplicate writes, but census reports
  `HUN: census shows HUN in more than one slot` on 2 of 504 rows.
  That is historical session data, not a current-code verdict; a fresh
  session (or an engine follow-up if it reproduces) is the coordinator's
  call.
- `check_ru_mirror.py docs/gdd/National Focuses.md "docs/gdd/National
  Focuses - RU.md"`: `sections: False` - the RU mirror lacks the EN
  sections "Advisors and slot-limited focuses" and "Scenario modifiers
  (generated)" (checkboxes match, no stray non-Cyrillic). Pre-existing
  translation lag in a per-mod RU file; translating it is outside this
  ticket. (The script rewrites the RU file's punctuation in place; its
  line endings were restored afterwards so the file is git-clean.)

Deviations and why:

- `_sandbox-r56` working tree now carries the mechanically synced core
  files (`localisation/..._l_english.yml`, the two fixed check scripts,
  and the same three inside its `core/` submodule checkout; git status
  there shows those plus `M core`). This was required for the sync
  guard to pass at all after the Wave 1 localisation growth; no Rt56
  behaviour changed (extra localisation keys and two guard scripts).
  The coordinator decides the Rt56-side commit.
- The two log/translation guard failures above are reported rather
  than fixed: one judges a past game session, the other a Russian
  translation. Neither is caused by Wave 1 code or docs.
- Nothing else is undone. No commits were made in `_sandbox` or
  sandbox-mod-core (core script fixes await the coordinator's
  core-first commit and pin update, then the `_sandbox` commit).

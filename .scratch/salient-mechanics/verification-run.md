# Verification run for iteration 2 (issue 10)

Status: static half closed; runtime half ready-to-run.
Scope: `_sandbox` and `_sandbox-r56`.

Issue 10 has two halves. The **static half** locks the iteration-2 invariants with
guards and is closed below with the commands and their output. The **runtime
half** needs a sandbox session per mod (the game cannot be driven from here), so
it is written as the exact grep each box needs, with the checks already done
against the source named per line.

## Static guards

One command runs every static check:

```
python .scratch/scripts/check_acceptance_static.py
```

Run from either mod root, and from `sandbox-mod-core` for the same mods. Output on
both mods, after the fixes in this ticket:

```
problems: 0
```

The script asserts seven things. Per mod, as of the commits recorded at the bottom:

| Check | What it asserts | `_sandbox` | `_sandbox-r56` |
| --- | --- | --- | --- |
| `gui` | zero `*.gui` files (ADR-0010) | 0 found | 0 found |
| `economic_posture` | `check_economic_posture.py` at 825 plans, per-tier contract (ADR-0007) | 825 / 275 / 275 / 275 | 825 / 275 / 275 / 275 |
| `targeted_modifier` | no per-tag `targeted_modifier` idea table (ADR-0011) | 0 found | 0 found |
| `ultimatum` | 6 peak functions, 16 unique ultimatums, 28 call sites; every `Defy` has a `create_wargoal`, every `Submit` a real price | 0 problems | 0 problems |
| `sync` | `sync_core.py --check` clean apart from the documented `AGENTS.md` line | clean | clean |
| `catalog` | `build_scenario_catalog.py --check` | `7 spec(s), artifacts in sync` | `7 spec(s), artifacts in sync` |
| `focus_gate` | every loaded focus carries the sandbox `ai_will_do` gate | vanilla tool clean | source parity clean |

### The guard fails when fed a violation

`python .scratch/scripts/check_acceptance_static.py --self-test` builds fixtures
that violate each rule and requires every check to report a problem:

```
selftest failures: 0
```

Covered negatives: a stray `interface/panel.gui`; a `targeted_modifier = { tag =
POL ... }` line in the sandbox ideas; a peak ultimatum whose `Defy` option drops
`$create_wargoal`; one whose `Submit` option is reduced to `add_war_support(0.1)`;
and an empty mod tree for `economic_posture`, `sync`, `catalog`, `focus_gate` and
the Rt56 focus scan.

### Two defects the new `focus_gate` check found and this ticket fixed

`_sandbox-r56/common/national_focus/spain.include` predated two focuses Rt56 had
added to `spain.txt` (`SPR_factory_and_plant_committees`,
`SPR_to_do_that_which_is_right`) and predated the civil-war ignition log on
`SPR_portuguese_anarchism` / `SPR_support_french_communists`. Result: two focuses
ran with no sandbox `ai_will_do` gate, and two ignition focuses never logged, which
silently blanks their `Civil Wars.md` rows. The compiler cannot see this — a
missing row is an omission, not a bad splice. Regenerated that one file from
`.scratch/scripts/generate_focus_includes.py`: a 16-line diff, nothing else.

`_sandbox` was already correct here, which is why only r56 moved.

### Compile

Both mods compile with zero real errors:

- `_sandbox`: `Total files processed: 0, up to date (skipped): 343`.
- `_sandbox-r56`: `Total files processed: 475` with **no** error count. The earlier
  `ERRORS: 283` in this session came from passing the vanilla game root; the Rt56
  overlay must be compiled against
  `C:\Games\Steam\steamapps\workshop\content\394360\820260968`, as
  `docs/gdd/Road to 56.md` says. Against the correct root every
  `Vanilla source not found` / `Block path segment` line disappears.

## Runtime half (not run in this session)

The game is not driven from this environment, so no session was launched. What is
established here is that every token the boxes grep for exists in the shipped
source of **both** mods, so a run that reaches the state will log it:

```
honor_justify_friend_start   _sandbox 1   _sandbox-r56 1
tyranny_law_rate             _sandbox 3   _sandbox-r56 3
rivals_feud_spirit           _sandbox 2   _sandbox-r56 2
sc_appeased                  _sandbox 7   _sandbox-r56 7
sc_ignite                    _sandbox 6   _sandbox-r56 6
sc_join_call                 _sandbox 2   _sandbox-r56 2
```

Read the log through the extractor, never raw:

```
python "C:\Users\evgeny\Documents\Paradox Interactive\Hearts of Iron IV\mod\_sandbox\.scratch\scripts\extract_sandbox.py"
```

The last extracted session (2026-11-23, 7,270 lines) predates tickets 09 and 10: it
contains `sc_power`, `census`, `rivals_terms`, `cw_*`, `honor_*`, `ec_*` and
`tyranny_*` lines but not one `sc_pick`, `sc_ignite`, `sc_appeased`, `sc_join_call`
or `honor_justify_friend_start`, and its `census` lines carry no `law=` field. It
cannot close any box below and must not be quoted as if it did.

### Boxes to close, and the grep each one needs

1. `honor_justify_friend_start` — justify a wargoal on a friend as any country with
   the honor gate up; expect
   `<date> <TAG> honor_justify_friend_start <old>->[?new] d=-10.00 age=0`.
2. `tyranny_law_rate` in census — one monthly `census` line per census tag must
   carry `law=` with a non-zero value while a law change is in flight.
3. `rivals_feud_spirit_on` / `_off` — push a rivalry across 75 and back below it;
   both lines must appear for the same `(THIS, other)` pair.
4. `sc_appeased` **or** `sc_ignite` + `sc_join_call_*` — one pinned arc per mod;
   `sc_appeased` + `sc_end <arc>_appeased` when all targets submit, or `sc_ignite`
   followed by `sc_join_call_accept` / `sc_join_call_shirk` for a ledgered joiner.
5. Zero raw localisation keys — no `sc_crisis.<n>.desc`-shaped text in the UI. The
   static half already proves every key an event names exists: 189 keys referenced,
   0 missing, in both mods (`check_peak_coverage.py` l10n pass), so a raw key in a
   run would mean a key is named somewhere the guard does not read.
6. Zero mod-attributable `error.log` lines in both mods, including the Rt56 200
   opinion scale. In the last session `rg -c "99_sandbox" logs/error.log` returns
   nothing (exit 1) and no line names either mod directory; the lines that do
   appear — `mal_independence_decisions.txt` overlord target, `SOV.txt`
   `has_trait` scope, `germany.txt:6319 is_character`, `add_offsite_building`,
   entity and equipment noise — all belong to vanilla or the Rt56 base, not to a
   sandbox file. That is the baseline a run must match.

## Commits

- core `51b10d0` — `check_acceptance_static.py` plus its `sync_core.py` entry.
- `_sandbox` `eacda08` — pin bump and the synced guard.
- `_sandbox-r56` `27e8dc6` — pin bump, the synced guard, and the `spain.include`
  regeneration above.

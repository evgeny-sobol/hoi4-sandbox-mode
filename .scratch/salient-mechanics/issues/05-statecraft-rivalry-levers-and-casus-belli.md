# 05: Statecraft Rivalry levers and Press Casus Belli

Status: ready-for-human
Type: task
Blocked by: 04

## What to build

Give the human player direct control over national rivalries and a dedicated
`Feud` casus belli path inside `sandbox_statecraft`, using bounded `target_array`
lists with zero full-world per-tick scans.

- Build `rival_candidates[]` monthly for human countries only (`is_ai = no`) as
  the deduplicated union of land `neighbors` and `global.majors`, excluding
  self, faction allies, subjects, overlord, countries already in `rivals[]`, and
  countries on the 24-month `former_rivals[]` cooldown.
- Add four player-only (`is_ai = no`) targeted decisions to `sandbox_statecraft`:
  - `Seek Detente` (`target_array = rivals`): available when `rivalry > 0`, not
    at war with `FROM`, and `FROM` is not in `scenario_enemies[]`; 180-day
    per-target cooldown; costs `50 PP` and applies `-20` rivalry via
    `$add_rivalry` (triggering the standard detente slot clear and 24-month
    cooldown when intensity hits `0`, unlocking rival-gated 1-2 partner
    cooperation focuses).
  - `Stoke Rivalry` (`target_array = rivals`): available when `rivalry < 100`
    and `FROM` is not a friend; 180-day per-target cooldown; costs `35 PP`,
    adds `+20` rivalry via `$add_rivalry`, and grants `+0.02` war support.
  - `Declare National Rival` (`target_array = rival_candidates`): available when
    national slot 1 or 2 is empty, or when the lower of slots 1-2 has
    `rivalry <= 50`, is not in `scenario_enemies[]`, and is not at war with
    `ROOT`; costs `75 PP`, clears any displaced slot with the standard 24-month
    `former_rivals[]` cooldown, and sets `FROM` into that national slot at
    `rivalry = 50`.
  - `Press Casus Belli` (`target_array = rivals`): available when the slot
    holding `FROM` has `rivalry >= 75` (`Feud`), `FROM` passes the tiered Honor
    gate `can_PREV_get_wargoal_on_THIS()`, and the two are not at war; costs
    `75 PP`, runs for 60 days (`days_remove = 60`), and on completion grants a
    wargoal against `FROM` (`take_claimed_state` if `ROOT` holds a claim/core on
    `FROM`, else `topple_government`).
- Sync from core, compile both mods, and update the Rivals GDD chapter in both
  mods.

## Acceptance criteria

- [x] All four decisions bind to `rivals` or `rival_candidates` (`target_array`)
      and never run an uncached `every_country` / `any_country` trigger scan.
      Code-verified: the compiled decision file has four `target_array` lines
      and zero unscoped scans; the pool is built by two bounded walks
      (`every_neighbor_country`, `global.majors`) once a month, for humans only.
- [ ] Using `Seek Detente` enough times to reach `0` clears the rival slot,
      removes the rival opinion modifier, and immediately unblocks a 1-2 partner
      cooperation focus gated by `$not_rival_of_PREV`.
      Code path: `-20` per use, gate `rivalry >= 1`, and `$add_rivalry` owns the
      clear at 0. Needs a session to show it.
- [ ] `Declare National Rival` works at a 1936 start when slots 1-2 sit at `50`,
      refuses to displace a slot above `50`, a `scenario_enemies[]` target, or
      an active war enemy, and never touches personal slot `0`.
      Gate is `sandbox_national_rival_slot_free`; slots 1-2 only. Needs a session.
- [ ] `Press Casus Belli` requires `Feud >= 75` and respects the Honor tiers
      (blocked against a NAP partner when `Honorable`/`Righteous`, against a
      guaranteed country above `Dishonorable`, and against an ally above
      `Treacherous`).
      Gate is `$is_feud` + `FROM->can_PREV_get_wargoal_on_THIS()`, which is the
      tiered trigger. Needs a session to walk the five bands.
- [x] AI countries never take these decisions; both mods compile with a clean
      `error.log`.
      Code-verified for the first half: all four carry `is_ai = no` in both
      `visible` and `available`. Compiles: a full `-f` rebuild of both mods
      (340 and 472 files) reports zero errors. `error.log` at runtime is not
      inferable from a compile and stays open.

## Out of scope

- Changing how AI countries select or update their own `rivals[]`.

## Comments

### Implementation (2026-11-24)

Shipped core-first like 03 and 04: every shared file lives in
`C:/Users/evgeny/Repos/HoI4/sandbox-mod-core` and was synced outward. The
per-mod files (`on_actions`, localisation) were edited in both mods by hand
because they are on the sync exclude list.

Files (core):

- `common/decisions/99_sandbox_statecraft.hsl`: the four targeted decisions
  inside the existing `sandbox_statecraft = { ... }` container, not as new
  top-level blocks.
- `common/scripted_effects/99_sandbox_scripted_effects.hsl`:
  `sandbox_refresh_rival_candidates()`, `sandbox_rival_lever_add()`,
  `sandbox_rival_lever_declare()`, `sandbox_rival_lever_press_casus()`, and
  `&rival_candidates[].clear()` seeded in `initialize_country_for_sandbox_mode()`.
- `common/scripted_triggers/99_sandbox_scripted_triggers.hsl`:
  `sandbox_is_rival_candidate` (THIS/ROOT, used by the walk),
  `sandbox_is_rival_candidate_FROM` (FROM/ROOT, used by `target_trigger`) and
  `sandbox_national_rival_slot_free`.
- `common/macros.hml`: `$is_rivalry_below` (the mirror of
  `$is_rivalry_at_least`, needed for the `rivalry < 100` ceiling) and
  `$sandbox_log_statecraft(_event_, _cost_)`.
- `common/on_actions/99_sandbox_core_on_actions.hsl`: the monthly
  `sandbox_refresh_rival_candidates()` next to the existing
  `sandbox_refresh_incoming_threats()`, both under `if is_ai(no)`; and the
  `sandbox_log_statecraft` gate in `on_startup`.

Files (per mod, both `_sandbox` and `_sandbox-r56`):

- `common/on_actions/99_sandbox_on_actions.hsl`: the same two edits by hand.
- `localisation/english/99_sandbox_l_english.yml`: the four decision names and
  descriptions plus `LocKey_statecraft_casus_belli_tt`. Both files keep their
  UTF-8 BOM - the Rt56 copy lost it during the edit and was restored, which is
  the difference between a working panel and every key falling back to its raw
  name.
- `docs/gdd/Rivals System.md`: the "Statecraft levers" bullet in "Second
  iteration" rewritten from a one-line summary into the shipped behaviour.

### Code review pass (2026-11-24, same session)

A review against the spec found seven real defects that the first commit shipped.
They are fixed in `7382970` (core) / `cb04dbd` (`_sandbox`) / `f2557de` (r56).
Recording them because each one compiles clean and reads as correct:

1. **The lever delta never reached the effect.** The decisions wrote
   `detente_delta` / `stoke_delta`, `sandbox_rival_lever_add()` read
   `lever_delta`. `$add_rivalry`'s own `if _var_ != 0` gate then made both
   levers a no-op that still charged 50 / 35 PP - and the `if lever_delta < 0`
   telemetry branch fired the wrong event name for either. Both callers now set
   `lever_delta`. This is the second time a macro-argument variable name has
   bitten this project; grep for the `set_temp_variable` and the read side
   together, not separately.
2. **`Seek Detente` gated on `>= 25`.** `$is_rival_or_above` is the Rival band,
   so 50 -> 30 -> 10 never reached 0 and the acceptance scenario was
   unreachable. Now `$is_rivalry_peak_at_least(FROM, 1)`, which is the spec's
   `rivalry > 0`.
3. **The candidate pool was not deduplicated.** The comment claimed the
   membership test deduplicated the two walks; no such test existed, so a
   neighbour that is also a major entered twice and spent two of the ten slots.
   `THIS not in ROOT.rival_candidates[]` (`FROM ...` in the decision twin) is
   that test.
4. **`Declare National Rival` demanded `<= 50` of BOTH national slots.** The
   spec only constrains the slot that is actually displaced. Slots at 30 and 80
   were refused although displacing the 30 is legal. The check now sits inside
   the arm that picks the lower slot.
5. **The Rt56 localisation had a duplicate `sandbox_reaffirm_commitments_desc`**
   from the append, plus no trailing newline - which drops the last key. Removed
   and repaired; both files verified at 234 unique keys with the BOM intact.
6. **The slot-hop in `sandbox_national_rival_slot_free` had no existence guard.**
   A slot can hold a tag that died between two monthly passes, and stepping into
   it logs `Invalid Scope` - the regression the Rivals GDD checklist already
   guards against. `exists()` now runs first inside the hop, the vanilla shape
   (`common/scoring/.../generic_operation_strats.txt:6`).
7. **`Press Casus Belli` could fire on a dead target.** Its 60-day `remove_effect`
   now opens with `country_exists(FROM)` and a `FROM in rivals[]` re-test.

A second, subtler class was also fixed under the same commit: the gates and the
effect disagreed about **which slot** they mean. `$is_rivalry_at_least` is "some
slot", the effect charged the lowest slot, so a tag held in slots 0 and 1 could
pass the gate on the national slot and cool the ruler's personal rival instead.
The levers now use `$is_rivalry_peak_at_least` / `_below` (the highest-intensity
slot, which is the number the header prints) and the effect charges that same
slot. The `$is_rivalry_below` comment claiming "highest slot" was corrected to
"some slot".

Two smaller changes from the same pass: `Press Casus Belli` lost its
`days_re_enable(60)` (the spec gives it a timer, not a cooldown), and the first
three levers gained `custom_effect_tooltip` lines so the panel no longer shows a
cost with an empty effect list.

### Deliberate decisions worth reading before a review

1. **No cooldown ledger of our own.** The spec asks for a "180-day per-target
   cooldown". A targeted decision's `days_re_enable` is already tracked per
   (decision, target) by the engine - vanilla relies on exactly that in
   `BUL_balkan_federation_propaganda` (`common/decisions/BUL.txt:8621`), a
   multi-target decision with `days_re_enable = 180`. A three-slot
   `rival_lever_cooldown_*` ledger was written and then deleted as redundant
   state with its own eviction policy to get wrong.
2. **Two candidate triggers, not one.** The monthly walk runs in the
   candidate's scope with the human in ROOT (`THIS`/`ROOT`); a decision hands
   the picked country in as FROM with the player as ROOT (`FROM`/`ROOT`). HSL
   scripted triggers cannot rebind their scope arguments, so the rule exists
   twice and the two bodies must be kept in step. The decision-side
   `target_trigger` is the second caller on purpose: it drops a country from
   the menu the day it stops qualifying, instead of waiting for the next
   monthly rebuild.
3. **`Press Casus Belli` grants the wargoal in `remove_effect`.** With
   `days_remove = 60` the decision is a 60-day timer; `complete_effect` fires
   on the click. The spec says "on completion", so the wargoal and the
   `statecraft_press_casus_belli` log line sit in `remove_effect`, and
   `complete_effect` carries only the tooltip.
4. **The `Stoke Rivalry` friend gate is spelled out.** `$is_friend_of` is an OR
   block, and HSL has no one-line negation of a macro's OR; `$is_friend_of_PREV`
   is a trigger, so `NOT:` around it does not wrap a macro call either. The
   three tests (`is_ally_with`, `is_guaranteed_by`, NAP) are written out.
5. **Self-exclusion is a scope hop, not a keyword comparison.** `FROM != ROOT`
   compiles to `check_variable = { var=FROM ... }`, which reads a *variable*
   called FROM and is always false. Both forms are therefore
   `tag`-comparisons inside the other country's scope (`not tag(ROOT)` in THIS,
   `FROM->NOT->tag(ROOT)` in a decision), which is the idiom vanilla uses
   (`common/decisions/ROM.txt:4527`).
6. **The national-slot test hops into the slot holder.** `sandbox_national_rival_slot_free`
   reads `var:rivals[1]` / `var:rivals[2]` and tests
   `is_scenario_enemy_of_PREV` and `has_war_with(ROOT)` from inside, rather than
   passing an array element to `has_war_with`: a rejected array argument fails
   at runtime and silently, with no compile error.
7. **`take_claimed_state` is chosen by a claim-or-core read.** The completion
   effect enters the target's scope, asks `any_owned_state->is_claimed_by(ROOT)`
   and `...->is_core_of(ROOT)`, and writes the answer back through PREV - a
   temp written inside a scope hop does not travel out, the same pattern
   `sandbox_feud_alert()` uses. `topple_government` otherwise.
8. **The candidate pool is capped at ten.** `global.majors` plus one country's
   neighbours is already bounded, but the array is what the menu renders, so
   the cap keeps the list readable. Neighbours are appended first, so a border
   country is never crowded out by a distant major.

Verification actually run:

- `compiler.py` for both mods (vanilla root, Rt56 workshop root): 0 errors.
- Compiled `common/decisions/99_sandbox_statecraft.txt` read back: four
  `target_array` bindings (`rivals`, `rivals`, `rival_candidates`, `rivals`),
  the expected `cost` / `days_re_enable` / `days_remove` per lever, and no
  `every_country` / `any_country` / `every_other_country` anywhere in the file
  (the only match is the comment saying there is none).
- Compiled `99_sandbox_scripted_triggers.txt` read back:
  `sandbox_is_rival_candidate` emits `NOT = { tag = ROOT }` plus the two
  `is_in_array` exclusions and the faction/subject pair;
  `sandbox_national_rival_slot_free` emits the `var:rivals^1` / `var:rivals^2`
  hops.
- Compiled `99_sandbox_scripted_effects.txt` read back:
  `sandbox_refresh_rival_candidates` walks `every_neighbor_country` and then
  `for_each_scope_loop` over `global.majors`, both capped behind
  `ROOT.rival_candidates^num < 10`; the four lever log lines carry their event
  name and cost inline (`statecraft_seek_detente cost=50`).
- `check_if_else.py`, `check_economic_posture.py`, `check_focus_splices.py`:
  `problems: 0`, so ADR-0007's 825-plan invariant is untouched.
- Localisation: all nine new keys present in both mods, both files carry the
  UTF-8 BOM.

Still open for the playtest (the acceptance boxes stay unticked until a session
shows them):

- `Seek Detente` from 50 to 0 over three uses, the slot clearing, the opinion
  modifier disappearing, and a 1-2 partner cooperation focus unlocking.
- `Declare National Rival` at a 1936 start (both national slots at 50),
  refusing a slot above 50, a `scenario_enemies[]` target and an active war
  enemy, and never touching slot 0.
- `Press Casus Belli` against a NAP partner, a guaranteed country and an ally
  across the five Honor bands, and the wargoal actually arriving after 60 days.
- `rival_candidates[]` filling for a human and staying empty for an AI.
- `error.log` cleanliness for the four decisions, the two triggers and the nine
  loc keys - not inferable from a compile.

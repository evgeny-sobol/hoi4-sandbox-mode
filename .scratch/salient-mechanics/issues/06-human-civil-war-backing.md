# 06: Human Civil-war backing via Statecraft

Status: ready-for-human
Type: task
Blocked by: 04

## What to build

Open `Civil-war backing` to human major powers through `sandbox_statecraft`
while preserving automatic enrollment exclusively for AI majors (`CONTEXT.md`:
`Backer`).

- Maintain a bounded `cw_kin_candidates[]` array for human major powers
  (`is_ai = no`, `is_major = yes`), rebuilt on civil-war start/end and weekly:
  every country with `has_civil_war = yes` whose ruling government group matches
  the human major's own, not at war with the human major, and not already in
  `cw_back_kin[]`.
- Add two player-only (`is_ai = no`) targeted decisions in `sandbox_statecraft`:
  - `Back Kin Side` (`target_array = cw_kin_candidates`): requires
    `is_major = yes`, `not has_civil_war()`, `$has_stability(0.20)`, same
    government group as `FROM`, and not at war with `FROM`; costs `25 PP`,
    enrolls `FROM` into `cw_back_kin[]` and its opposing civil-war side into
    `cw_back_rival[]`, applies `cw_back_kin` / `cw_back_rival` opinion
    modifiers, grants military access, and logs `cw_support` (`ai=0`).
  - `Withdraw Backing` (`target_array = cw_back_kin`): `0 PP`; removes `FROM`
    and its paired rival side from `cw_back_kin[]` / `cw_back_rival[]`, strips
    both opinion modifiers, and logs `cw_withdraw` (`ai=0`).
- Extend the lifecycle passes so human backings behave identically to AI ones
  once enrolled:
  - Monthly stockpile rifle grant (`sandbox_cw_backing_monthly()`) also runs for
    human countries with `cw_back_kin[].size() > 0`.
  - Weekly ended-war prune drops finished wars and cleans up opinion modifiers
    for human backers without auto-enrolling new wars for humans.
  - `on_government_change` strict pass drops any human backing whose `Kin side`
    no longer matches the human's new government group (`cw_withdraw`), without
    auto-enrolling the opposite side for a human.
- Sync from core, compile both mods, and update the Civil wars GDD chapter in
  both mods.

## Acceptance criteria

- [ ] AI majors continue to auto-enroll and supply `Kin side` civil-war tags
      unchanged; human majors never auto-enroll without clicking `Back Kin Side`.
- [ ] Clicking `Back Kin Side` as a human major applies `cw_back_kin` and
      `cw_back_rival` opinion modifiers (100-scale in vanilla, 200-scale in
      Rt56), grants military access, logs `cw_support` with `ai=0`, and begins
      monthly `infantry_equipment` transfers from the player's stockpile.
- [ ] Clicking `Withdraw Backing`, ending the civil war, or changing the human
      major's government group cleanly removes the ledger entries and both
      opinion modifiers, stopping monthly equipment transfers.
- [ ] Both mods pass core sync and compile cleanly with zero `error.log` lines.

## Out of scope

- Allowing minor powers (`is_major = no`) to use `Civil-war backing` or backing
  an off-ideology side.

## Comments

### Implementation (2026-11-25)

Shipped core-first, like 03-05: shared files live in
`C:/Users/evgeny/Repos/HoI4/sandbox-mod-core` and were synced outward; the
per-mod `on_actions` and localisation were edited in both mods by hand (both are
sync-excluded).

Files (core):

- `common/scripted_effects/99_sandbox_scripted_effects.hsl`:
  `sandbox_cw_backing_for_major()` split into `sandbox_cw_backing_for_major()`
  (prune + enrol, AI) and `sandbox_cw_backing_prune()` (prune only); the enrol
  body extracted into `sandbox_cw_back_enrol()` (side scope, PREV = backer) and
  its inverse `sandbox_cw_back_withdraw()` (backer scope, FROM = side). New
  `sandbox_refresh_cw_kin_candidates()`, `sandbox_cw_human_back()`,
  `sandbox_cw_human_withdraw()`. `&cw_back_kin[]` / `&cw_back_rival[]` are now
  cleared in `initialize_country_for_sandbox_mode()` so the membership tests
  read a defined array.
- `common/scripted_triggers/99_sandbox_scripted_triggers.hsl`:
  `sandbox_cw_human_backer`, `sandbox_cw_human_backer_eligible`, `sandbox_cw_kin_candidate`.
- `common/decisions/99_sandbox_statecraft.hsl`: `sandbox_back_kin_side` (25 PP,
  `target_array = cw_kin_candidates`) and `sandbox_withdraw_backing` (0 PP,
  `target_array = cw_back_kin`).
- `common/on_actions/99_sandbox_core_on_actions.hsl`: pool rebuild weekly, on a
  civil-war `on_declare_war` and on `on_civil_war_end`.

Files (per mod, both `_sandbox` and `_sandbox-r56`): `99_sandbox_on_actions.hsl`
(the same three rebuilds), `localisation/english/99_sandbox_l_english.yml` (two
names, two descriptions, two tooltip keys), `docs/gdd/Civil Wars.md`.

### Traps hit, worth knowing

1. **`ROOT` is not the human inside the pool walk.** `sandbox_refresh_cw_kin_candidates()`
   is called from `on_startup`'s `for every_country()`, where `ROOT` is HAI. The
   walk therefore reads THIS/PREV, which is also exactly the pair a
   `target_trigger` gives after `FROM->` (THIS = FROM, PREV = the human). One
   trigger body serves both call shapes; the rival pools read ROOT only because
   their single caller is an on_action.
2. **A rebuilt pool needs no `target_trigger` hop.** `FROM->sandbox_cw_kin_candidate()`
   compiles to `FROM = { sandbox_cw_kin_candidate = yes }`, vanilla's own shape
   (`target_trigger = { FROM = { is_hosting_exile = ROOT } }`).
3. **Enrolment removes the side from the pool, so both completions rebuild it.**
   Without `sandbox_refresh_cw_kin_candidates()` in the completion the menu keeps
   offering the just-enrolled side for a week (a silent no-op thanks to the
   membership guard) and a withdrawn side stays missing for a week.
4. **`sandbox_cw_human_backer` is a maintenance predicate, not an eligibility
   one.** No `is_major` and no stability floor: a human who loses major status or
   enters a war still needs the ledger pruned and `Withdraw Backing` visible.
   Eligibility lives in `sandbox_cw_human_backer_eligible`, read by `available`.
5. **`remove_from_array` by index, not `erase(value)`.** The ledger is
   index-aligned with `cw_back_rival[]`, so the withdraw walks `cw_back_kin[]`
   for the index and removes both slots at it; erasing by value would desync the
   pair.

### Deviations from the ticket text

- **`Withdraw Backing` has no `days_re_enable`.** The ticket gives it 0 PP and no
  cooldown; a cooldown on an undo is a trap.
- **`sandbox_cw_human_backer` drops the ticket's `is_major`.** See trap 4.
- **The `cw_support` / `cw_withdraw` token rows in the GDD were corrected.** Both
  said `ai=1` always ("backing is AI-only"), which stopped being true.

### Not proven

Needs a sandbox run: the four acceptance boxes are unchecked in the GDD
checklist. No test harness exists for `.hsl`; the seam is the compile plus the
`.scratch/scripts/check_*` guards (`check_if_else`, `check_economic_posture`,
`check_focus_splices`, `check_cw_fuses`, `check_scorer_self_exclusion` - all 0
problems) and the compiled-script read-back.

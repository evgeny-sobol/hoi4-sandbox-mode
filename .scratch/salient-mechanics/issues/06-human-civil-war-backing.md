# 06: Human Civil-war backing via Statecraft

Status: ready-for-agent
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

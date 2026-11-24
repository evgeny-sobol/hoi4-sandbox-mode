# 05: Statecraft Rivalry levers and Press Casus Belli

Status: ready-for-agent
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

- [ ] All four decisions bind to `rivals` or `rival_candidates` (`target_array`)
      and never run an uncached `every_country` / `any_country` trigger scan.
- [ ] Using `Seek Detente` enough times to reach `0` clears the rival slot,
      removes the rival opinion modifier, and immediately unblocks a 1-2 partner
      cooperation focus gated by `$not_rival_of_PREV`.
- [ ] `Declare National Rival` works at a 1936 start when slots 1-2 sit at `50`,
      refuses to displace a slot above `50`, a `scenario_enemies[]` target, or
      an active war enemy, and never touches personal slot `0`.
- [ ] `Press Casus Belli` requires `Feud >= 75` and respects the Honor tiers
      (blocked against a NAP partner when `Honorable`/`Righteous`, against a
      guaranteed country above `Dishonorable`, and against an ally above
      `Treacherous`).
- [ ] AI countries never take these decisions; both mods compile with a clean
      `error.log`.

## Out of scope

- Changing how AI countries select or update their own `rivals[]`.

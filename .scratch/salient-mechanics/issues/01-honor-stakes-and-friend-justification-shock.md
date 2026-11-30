# 01: Honor stakes - pariah vs coalition-anchor bands and friend-justification shock

Status: ready-for-agent
Type: task
Blocked by: None (can start immediately)

## What to build

Make every Honor band carry real diplomatic and strategic weight for both human
and AI countries across `_sandbox` and `_sandbox-r56`, without adding any new
per-tag `ai_strategy` plans (ADR-0011).

- Scale bilateral Opinion on the Honor leader traits so the engine's own
  diplomatic acceptance math isolates oathbreakers and rewards trusted partners:
  `-30` (`Dishonorable`), `-60` (`Treacherous`), `+20` (`Honorable`), `+40`
  (`Righteous`) on the 100-point vanilla scale, and doubled (`-60`, `-120`,
  `+40`, `+80`) on the 200-point Rt56 scale.
- Add country-level pariah penalties to `Dishonorable` and `Treacherous`:
  faster enemy wargoal justification against the pariah
  (`enemy_justify_war_goal_time -0.15 / -0.30`), restless subjects
  (`subjects_autonomy_gain +0.15 / +0.30`), costlier guarantees
  (`guarantee_cost +0.25 / +0.50`), and stronger monthly opinion decay
  (`opinion_gain_monthly_factor -0.10 / -0.25`), keeping existing trade-opinion
  and license-cost terms.
- Add coalition-anchor bonuses to `Honorable` and `Righteous`: cheaper and
  earlier guarantees (`guarantee_cost -0.25 / -0.50`,
  `guarantee_tension -0.10 / -0.25`), lower world-tension floor to send
  volunteers (`send_volunteers_tension -0.15 / -0.30`), loyal subjects
  (`subjects_autonomy_gain -0.15 / -0.30`), and defensive-war resilience
  (`defensive_war_stability_factor +0.10 / +0.20`).
- Close the "start and cancel" manual justification exploit against friends:
  when manual wargoal justification pulses against a friend (outside declared
  scenario enemies) for the first time in a justification cycle, charge `-10`
  Honor immediately (`honor_justify_friend_start`) and record the target until
  justification against it stops; raise the recurring 30-pulse drip from `-2`
  to `-5` (`honor_justify_friend`).
- Update the Honor chapter of the GDD in both mods to describe the shipped
  values and sync shared behavior from core before compiling both mods.

## Acceptance criteria

- [x] No new `ai_strategy` plans are generated; the per-tag plan count remains
      at 825 (ADR-0007, ADR-0011).
- [x] `Dishonorable`, `Treacherous`, `Honorable`, and `Righteous` apply the
      specified Opinion values (`-30/-60/+20/+40` in vanilla;
      `-60/-120/+40/+80` in Rt56) and country-level trait modifiers.
- [ ] Starting manual wargoal justification on a non-scenario-enemy friend
      charges `-10` Honor on the first pulse (`honor_justify_friend_start`), does
      not repeat on subsequent daily pulses of the same justification, resets
      once justification ends, and charges `-5` per 30 pulses while active.
- [ ] Declared scenario enemies remain exempt from both the day-1 shock and the
      30-pulse drip.
- [ ] Core sync check passes, both mods compile cleanly with zero `error.log`
      entries from the new modifiers, and the Honor GDD chapter in both mods
      matches the shipped rules.

## Out of scope

- The `Reaffirm Commitments` player lever (belongs to ticket 04).
- Scenario `Join lever` double-obligation Honor checks (belongs to ticket 09).

## Comments

Code shipped in both mods (core: traits, friend-justification ledger, pulse
hook; per-mod: opinion magnitudes, GDD chapter). Ticked boxes are the ones
static evidence proves; the rest need a sandbox run.

Evidence per box:

- Plan count 825: `python .scratch/scripts/check_economic_posture.py` reports
  `problems: 0` against `check_economic_posture_baseline` for both mods.
- Trait values: read back from the compiled `99_sandbox_traits.txt` and
  `99_sandbox_opinion_modifiers.txt` in both mods (trait lines identical, only
  the opinion magnitudes differ per mod).
- Not proven yet: the day-1 shock, its reset, and the scenario-enemy exemption
  are code paths in `on_justifying_wargoal_pulse`; `error.log` cleanliness needs
  a run. The reset depends on the monthly
  `expire_justify_shocked_friends()`, so a 1st-of-month boundary is the first
  thing to inspect in the run: cancel a justification before the month ticks and
  the target stays shocked (no second -10) until the next monthly prune.
- Core sync `--check` reports `drifted=0` for every core-owned HSL file; the one
  remaining `DIFF AGENTS.md` in both mods predates this change (core carries the
  lore attribution stub, each mod its own lore block) and is not touched here.

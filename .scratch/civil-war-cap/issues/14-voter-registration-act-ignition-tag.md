# 14 - Tag USA_voter_registration_act as an ignition focus (both mods)

Status: resolved
Type: task
Blocked by: 12

## What to build

`USA_voter_registration_act` fires the same event chain as
`USA_ally_with_the_silver_shirts` (`mtg_usa_civil_war_democrats.1` or `.2`, then
`.20`), but only the latter is tagged. In `_sandbox` and `_sandbox-r56` both
focuses get the same treatment: the AI ignition weight and a `cw_ignition` line.
Without the line, an acceptance run cannot tell this exempt war from a leak.

## Acceptance criteria

- [x] In both mods the focus carries the ignition weight, under the same condition as `USA_ally_with_the_silver_shirts` in that mod.
- [x] Completing the focus writes `cw_ignition USA_voter_registration_act`.
- [x] Both mods compile with zero errors.

## Answer

`USA_voter_registration_act` carries the ignition weight (0.25) and logs
`cw_ignition` in both mods. In `_sandbox` the weight is lifted for a live
scenario aggressor, as it is for `USA_ally_with_the_silver_shirts` there;
`_sandbox-r56` has no such condition on either focus.

Checked statically (compile, emitted script). Not yet seen in a game session.

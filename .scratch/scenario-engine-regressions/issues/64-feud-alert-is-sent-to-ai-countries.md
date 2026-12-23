# 64 - The Feud alert is sent to AI countries

Status: resolved
Type: bug
Blocked by: none

## Problem

Both mods. `sandbox_feud_alert()` (core, `99_sandbox_feud.hsl`) must warn only a
human that an AI country has crossed into `Feud` with it. The comments in the
file and `docs/gdd/Rivals System.md` ("Incoming `Feud` alerts") both say so. The
test that the target already lists the actor is not limited to a human target:

```
if is_ai(no):
  PREV:
    feud_alert_worth = 1
if PREV in rivals[]:
  PREV:
    feud_alert_worth = 2
```

An AI target that lists the actor therefore passes too:

- `rivals_alert_feud` is logged for a pair of AI countries;
- the target gets `sandbox_rivals.1` and picks `Answer in kind` with a weight of
  15 to 85, which adds +15 rivalry toward the actor.

Evidence: 71 `rivals_alert_feud` lines in the three Rt56 sessions of December
2026, mostly between AI countries. Example: ITA and ETH warned each other on
1936-07-01.

## What to build

Only a human target gets the alert. The conditions on the actor stay as they are:
it must be AI, and must be a major power, a neighbour of the human, or already
listed in the human's `rivals[]`.

`sandbox_embargo_alert()` does not have this mistake: its log line and its event
both sit inside `is_ai(no)`.

## Acceptance criteria

- [x] An AI target gets no `sandbox_rivals.1`, no `rivals_alert_feud` line and no
      entry in the cooldown ledger of the actor.
- [x] The conditions for a human target are unchanged.
- [x] Both mods compile; the static checks report no problems.
- [x] Game run: each `rivals_alert_feud` line has a human country as `other=`.

## Comments

### 2026-12-23: fix

In `sandbox_feud_alert()` the "target lists the actor" test now sits inside the human test, so an AI target leaves
`feud_alert_worth` at 0: no event, no log line, no ledger entry. The conditions for a human target are unchanged. Both
mods have a v0.6.1 changelog line; the Rivals GDD already states the rule.

Checked in the compiled script of both mods; both compile; `check_if_else` reports no problems;
`check_acceptance_static` reports only `[sync]` drift against the core pin (core uncommitted).

Needs a game run: each `rivals_alert_feud` line has a human country as `other=`.

Review addition: `feud_alert_ok` was reset only when the target had passed the first
test. The monthly pass runs the effect for each rival slot, so after a warning to a
human the next slot could still pass with an AI target. The reset now comes before
the test. Both mods were compiled again and the compiled script was read back.

### 2026-12-23: game check, Rt56 run to 1941-01-22, closed

No `rivals_alert_feud` line, though 98 `rivals_feud` crossings were logged. The three
earlier runs had 21 to 27 alerts each. The warning to a human did not come up: no
country that meets the conditions crossed into Feud with GER, the country of the
player in the save. That half rests on the compiled script.

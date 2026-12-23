# 64 - The Feud alert is sent to AI countries

Status: ready-for-agent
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

- [ ] An AI target gets no `sandbox_rivals.1`, no `rivals_alert_feud` line and no
      entry in the cooldown ledger of the actor.
- [ ] The conditions for a human target are unchanged.
- [ ] Both mods compile; the static checks report no problems.
- [ ] Game run: each `rivals_alert_feud` line has a human country as `other=`.

## Comments

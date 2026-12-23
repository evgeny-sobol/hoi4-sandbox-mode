# 05 - Trade agreement channel: deny rivals, try the positive seller

Status: resolved
Type: task
Blocked by: 01

## What to build

Wave 3, and the only part of the design that rests on an undocumented engine
behaviour.

- Denial half (safe): `diplo_action_desire` with `id = <rival tag>` and
  `target = market_access_rights`, value -200 at Feud, folded into
  `rival_feud` so the file stays at three plans per tag (ADR-0007). The DLC
  question is issue 02's: declarative entries cannot be guarded individually,
  so verify on the base game and only fall back to a DLC-gated tier if the log
  is dirty.
- Positive half (experimental): `equipment_market_buy` with
  `seller = <scoped variable>`. The vanilla documentation says the field "can
  be scoped variable" (`common/ai_strategy/_documentation.md`). Set the
  variable monthly to our best-opinion country that holds no rival slot, and
  add the entry with value +30 in a plan that is not per tag.
- If the engine refuses the variable form (an invalid-class log line, or the
  entry demonstrably does not change purchases in an observer run), delete the
  entry, log `ec_channel_unavailable` once per session, and keep the denial
  half. The rejected repair is 825 per-tag plans: the whole point of ADR-0007
  is that this cost is not paid.
- Whatever the outcome, the GDD chapter records which half shipped, and the
  spec's Risks section is updated with what was observed.

## Acceptance criteria

- [x] Feud pairs show the negative `market_access_rights` desire in the
      generated file.
- [ ] Void, the seller channel is dropped (see Comments): either the variable
      form changes purchase behaviour in an observer run, or the entry is gone
      and `ec_channel_unavailable` appears exactly once.
- [x] The generated file still holds three plans per tag on both paths.
- [x] Base game: `error.log` clean, sharing issue 02's answer.
- [x] The spec's Risks section carries the observed result rather than the
      expectation.

## Out of scope

- New `scripted_diplomatic_actions` as a real trade agreement: vanilla ships the
  folder as a documentation stub with no definition anywhere, and Rt56 does not
  use it.
- Purchase contracts as such: the engine creates them; we only bias who is
  chosen, and the contract terms stay the engine's.

Half implemented, waiting on the observer run. **Shipped**: the denial half,
folded into `rival_feud` (`diplo_action_desire`, `id` = the tag,
`target = market_access_rights`, -200), so the file still holds three plans per
tag; vanilla uses the same target in `common/ai_strategy/DEN.txt`, and the
checker asserts the entry's address and value. **Not shipped**: the positive
seller channel. Its picking half needs a monthly scan of the country's
best-opinion partner, which is exactly the O(n) scan this design refuses
elsewhere, and the `seller` - scoped-variable form is unverified; writing both on
a guess would have put an unverified entry and a world scan into the monthly path
for a +30 nudge. What the run has to decide: either the variable form is shown to
move purchases (then the channel is written, with the scan argued as its own
decision first), or it is rejected and `ec_channel_unavailable` is emitted once
per session. `ec_channel_unavailable` is reserved in the GDD's telemetry list and
emitted by nothing today.

## Comments

### 2026-12-23: closed

Decided by the user: the positive seller channel is dropped. It would give a
nudge of +30 for a monthly scan of the world per country. The denial half stays.

- The second criterion is void: the entry was never written, and
  `ec_channel_unavailable` is removed from the GDD and the spec.
- The generated file holds 275 `market_access_rights` entries and three plans per
  tag (`check_economic_posture.py`: 0 problems).
- The base game log is clean (issue 08, configuration 2).
- The Risks section of the spec carries the decision.

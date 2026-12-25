# Honor

Honor is a per-ruler reputation for keeping one's word (*pacta sunt servanda*). It answers one question other countries ask about a leader: "if we sign something with them, will they honor it?"

Honor is **not**:
- Tyranny (domestic freedom vs. repression). Nukes, purges, conscription, annexations do not touch Honor.
- Opinion (how much a given country likes us). Honor feeds opinion through leader traits, never the other way around.
- Rivalry (whom we want to fight; see `docs/gdd/Rivals System.md`). A rival under a pact or guarantee is protected by Honor like anyone else; rivalry never lowers the cost of a betrayal.

Sandbox-only: every rule below runs under `is_sandbox_mode_on()`.

## Scale and bands

`honor` is a country variable in `[-100.0, 100.0]`, clamped by `$add_honor()` in `common/macros.hml`.

Bands (existing, `update_country_leader_traits()` in `common/scripted_effects/99_sandbox_scripted_effects.hsl` and `common/country_leader/99_sandbox_traits.hsl`):
- `< -75` Treacherous (`treacherous_leader`: opinion -60 in vanilla / -120 in Rt56, `opinion_gain_monthly_factor -0.25`, `trade_opinion_factor -0.30`, `license_purchase_cost +0.35`, `enemy_justify_war_goal_time -0.30`, `subjects_autonomy_gain +0.30`, `guarantee_cost +0.50`)
- `< -25` Dishonorable (`dishonorable_leader`: opinion -30 in vanilla / -60 in Rt56, `opinion_gain_monthly_factor -0.10`, `trade_opinion_factor -0.10`, `license_purchase_cost +0.15`, `enemy_justify_war_goal_time -0.15`, `subjects_autonomy_gain +0.15`, `guarantee_cost +0.25`)
- `< 25` Inglorious (`inglorious_leader`, no modifiers)
- `< 75` Honorable (`honorable_leader`: opinion +20 in vanilla / +40 in Rt56, `opinion_gain_monthly_factor +0.05`, `trade_opinion_factor +0.15`, `license_purchase_cost -0.15`, `guarantee_cost -0.25`, `guarantee_tension -0.10`, `send_volunteers_tension -0.15`, `subjects_autonomy_gain -0.15`, `defensive_war_stability_factor +0.10`)
- `>= 75` Righteous (`righteous_leader`: opinion +40 in vanilla / +80 in Rt56, `opinion_gain_monthly_factor +0.15`, `trade_opinion_factor +0.30`, `license_purchase_cost -0.35`, `guarantee_cost -0.50`, `guarantee_tension -0.25`, `send_volunteers_tension -0.30`, `subjects_autonomy_gain -0.30`, `defensive_war_stability_factor +0.20`)

The Opinion magnitudes live in each mod's `common/opinion_modifiers/99_sandbox_opinion_modifiers.hsl` (vanilla 100-point scale / Rt56 200-point scale); the trait modifier lines are shared from
`sandbox-mod-core` and identical in both mods. Opinion is where the band bites hardest: the engine's own acceptance math for alliances, guarantees, faction invitations and access reads it, so no per-tag `ai_strategy` plan is generated for Honor (ADR-0011).

The country-level terms split the two ends of the scale:

- **Pariah (Dishonorable, Treacherous)**: enemies justify wargoals against us faster (`enemy_justify_war_goal_time`), our subjects drift toward autonomy (`subjects_autonomy_gain`), our guarantees cost more political power (`guarantee_cost`) and other countries' opinion of us decays faster (`opinion_gain_monthly_factor`). A Treacherous pariah cannot buy trust back quickly: the same monthly opinion gain buys half as much.
- **Coalition anchor (Honorable, Righteous)**: guarantees are cheaper and add less world tension (`guarantee_cost`, `guarantee_tension`), volunteers can be sent at a lower world-tension floor (`send_volunteers_tension`), subjects stay loyal (`subjects_autonomy_gain` negative) and a defensive war costs less stability (`defensive_war_stability_factor`).

Initial value for a fresh sandbox leader (`initialize_new_country_leader()`): `0` when the country is human (`is_ai = no`), otherwise `randi(-100, 100)`. A country the player takes over after that roll keeps the value it already has.

## Design goals

1. Trust is lost fast and in large discrete chunks; it is earned slowly and passively by actually carrying obligations.
2. Only promise-related conduct moves Honor: non-aggression pacts, guarantees, factions, calls to arms.
3. Numbers are tuned to the bands: one betrayal (-50) always drops an Inglorious leader to at least Dishonorable; a second one drops them to Treacherous. Climbing from Inglorious to Honorable by honest conduct takes roughly 3-5 game years.
4. Reputation that is not backed by deeds fades toward zero, in both directions.

## Definitions

A country is a **friend** of ours if `$is_friend_of()` holds: we are allied (same faction), guaranteed by them, or share a non-aggression pact. This is the existing macro in `common/macros.hml`.

A **betrayal focus** is any national focus that breaks a promise to a friend (removes a pact, leaves a faction, or grants a wargoal on a friend). These are the focuses currently gated by `is_honored_leader(no)` / `can_PREV_get_wargoal_on_THIS()` (see `docs/gdd/National Focuses.md`, "Antagonism").

## Honor losses (discrete events)

All values are applied once per event via `$add_honor(-X)` and are shown in the tooltip of the effect that causes them.

Declared scenario enemies (`docs/gdd/Scenarios.md`, "Levers") are exempt: wars between them skip every charge in this section, including the justification drip.

### Breaking a non-aggression pact by war: -50

The pact partner is attacked (the focus removes the pact via `diplomatic_relation ... active = no`, then a wargoal is granted or war is declared).

Implementation: the macro `$break_non_aggression_pact_with(_tag_)` (in `common/macros.hml`) removes the pact, applies `$add_honor(-50, honor_break_pact_focus)`, and erases the tag from `na_pacts[]` and `prev_na_pacts[]` in one place; use it in sandbox-authored focuses instead of a bare `diplomatic_relation`. Vanilla focuses remove pacts with their own `diplomatic_relation` inside `completion_reward`, which the include deltas cannot replace, so the general path is `on_declare_war` -> `apply_honor_on_declare_war()` (ROOT = attacker, FROM = target): charge -50 (`honor_war_break_pact`) if FROM is in the current or **previous week's** `na_pacts[]` snapshot, or in the **dropped-obligation window** (`honor_war_break_pact_window`, below). A hit erases FROM from both snapshots so the charge cannot repeat.

### Attacking a country we guarantee: -40

Declared in `apply_honor_on_declare_war()` when `FROM` is in the current or previous week's `guaranting[]` (event `honor_war_attack_guaranteed`), or in the dropped-obligation window (then -30, event `honor_war_attack_dropped_guarantee`, because -10 was already paid when the guarantee was withdrawn). The checks are an ordered `elif` chain, not independent tests: pact (current, then dropped) beats guarantee, so a declaration that breaks both costs only the larger -50.

### Dropped-obligation window: 6 months

The AI typically removes a pact or guarantee, *then* justifies a wargoal for weeks, *then* declares war. A one-week snapshot would miss that. Every dropped pact/guarantee is therefore remembered with the month it was dropped (`dropped_pacts[]` / `dropped_guarantees[]` plus parallel `*_month[]` arrays, `months_elapsed` counter). A war declared on that country within **6 months** is charged as a betrayal; `expire_dropped_obligations()` purges older entries monthly and logs `honor_window_expire` with the age. A hit logs `honor_window_hit` with the age and then forgets the entry (`forget_dropped_pact_with_FROM()` / `forget_dropped_guarantee_of_FROM()`), so the same window cannot be charged twice. A release by a mark ("Obligations ended by a script") removes the entry at once.

A withdrawn guarantee is charged -10 **and** recorded in `dropped_guarantees[]`; a cancelled pact is recorded in `dropped_pacts[]` with the `honor_pact_dropped` line and no immediate charge. The drop is skipped when the partner vanished for a reason outside our control: it does not exist, capitulated, became our subject, joined our faction, or we are already at war with it (`apply_honor_for_dropped_obligations()` tests all five before recording). A treaty ended by a status change is skipped too ("Obligations ended by a change of status").

### Leaving a faction: -30 in a war, -10 in peace or in the leader's own war

`on_leave_faction` (ROOT = leaving country, FROM = faction leader; events `honor_leave_faction_war` / `honor_leave_faction_own_war` / `honor_leave_faction_peace`). The charge is for walking out on a faction that goes on existing.

**What the leader's war costs** (decided 2026-12-25). A leader that is only in wars it started itself costs -10 to leave, as in peace. If anybody attacked the leader and that war goes on, it stays -30. The state is read at the moment of leaving. A leader that has a war is only in wars it started (`sandbox_only_own_war`) when all of these hold:
- it is in no defensive war (`not has_defensive_war()`), so nobody attacked it and it defends nobody;
- it is in no civil war of its own (`not sandbox_in_civil_war()`, which counts an engine civil war, the listed pairs of ADR-0018 and the war the mod marks itself, ADR-0019);
- at least one present enemy records it as its attacker (`sandbox_attackers[]`, "Only defensive wars count" below), so it did not merely join an ally's attack.

Every other leader at war costs -30: one that was attacked, that joined a defender (the decision does not cover a joiner) or only an ally's attack, one in a civil war (not covered either), and one whose war is older than the attack record or was declared without `on_declare_war`. The countries that join the defender do not change the answer: one enemy with the record is enough.

What the test cannot tell apart:
- A leader that started a war of its own and also joined an ally's attack costs -10.
- A leader whose own target is annexed while the target's allies fight on costs -30, because no present enemy keeps the record.
- A record lives until the weekly pass after the war ends, so a leader that joins an ally's attack on the country it has just made peace with can cost -10 for those days.

**A member's charge lands one hour after the exit.** The call alone does not tell a member that walked out from a subject following its overlord or a country being set free: an overlord can still be in the faction at its subject's call, the order of `on_subject_free` and the exit is not known, and `end_puppet` shows nothing at all, and a disbanding faction calls its members before its leader. So the hook books the charge on ROOT (the leader, the state of its wars, the overlord if ROOT is a subject) and the hidden event `sandbox_honor_exit.1` settles it an hour later.

At the call, the branches are tested in this order, and the first match ends the hook:

| Case                               | How the hook tells it                                              | Charge and line                         | `branch=`        |
|------------------------------------|--------------------------------------------------------------------|-----------------------------------------|------------------|
| A released nation's automatic exit | ROOT has `sandbox_honor_skip_leave_faction` (`on_release_as_free`) | none                                    | `released`       |
| An exit made by a scenario join    | ROOT or FROM has `sandbox_honor_scenario_exit` (join events)       | none, `honor_leave_skip_join`           | `scenario_join`  |
| A subject of the leader            | `is_subject_of(FROM)`                                              | none                                    | `subject`        |
| The leader has capitulated         | `FROM->has_capitulated()`                                          | none                                    | `capitulated`    |
| A leader leaves its own faction    | ROOT is FROM (`tag(FROM)`)                                         | none, `honor_leave_skip_leader`         | `leader`         |
| An expelled member                 | ROOT has `expelled_by_leader`                                      | -15 to the leader, `honor_expel_member` | `expelled`       |
| The faction is dissolved           | FROM no longer leads a faction (`FROM->is_faction_leader(no)`)     | none, `honor_leave_skip_dissolved`      | `dissolved`      |
| A member leaves, leader in own war | `FROM->has_war()` and `FROM->sandbox_only_own_war()`               | booked: -10 in an hour                  | `booked_own_war` |
| A member leaves, leader at war     | `FROM->has_war()`, any other war                                   | booked: -30 in an hour                  | `booked_war`     |
| A member leaves, leader at peace   | anything else                                                      | booked: -10 in an hour                  | `booked_peace`   |

At the event, a booked charge is settled, again first match first:

| Case                                         | How the event tells it                                                                    | Charge and line                            |
|----------------------------------------------|-------------------------------------------------------------------------------------------|--------------------------------------------|
| The leader has disbanded the faction         | ROOT has `sandbox_exit_disbanded`, set by the leader's own call (below)                   | none, `honor_leave_skip_dissolved`         |
| The country was set free                     | ROOT has `sandbox_honor_freed` (`on_subject_free`, lives 1 day)                           | none, `honor_leave_skip_freed`             |
| The country stopped being a subject recently | ROOT is no subject, was one within 8 days, and left its former overlord's faction (below) | none, `honor_leave_skip_former_subject`    |
| A subject followed its overlord out          | the overlord it had at the call has left FROM's faction (below)                           | none, `honor_leave_skip_overlord`          |
| A subject whose government changed           | its ruling party changed in the hour of the exit (below)                                  | none, `honor_leave_skip_government_change` |
| A walk-out, leader at war                    | the state of the leader's wars as stored at the call                                      | -30, `honor_leave_faction_war`             |
| A walk-out, leader in own war                | the state of the leader's wars as stored at the call                                      | -10, `honor_leave_faction_own_war`         |
| A walk-out, leader at peace                  | the state of the leader's wars as stored at the call                                      | -10, `honor_leave_faction_peace`           |

**A disbanded faction.** When a leader takes its faction down, the engine calls the members first, while FROM still leads it (`from_leads=1`), and the leader after them in the same hour, so the `dissolved` branch does not see it. The leader's own call (ROOT is FROM) therefore runs `sandbox_honor_excuse_members()`: every country whose booked charge names this leader gets `sandbox_exit_disbanded`. The event tests it first, like the `dissolved` branch at the call, so it uses up no freed or subject mark and the result does not depend on which call comes first. It writes `honor_leave_skip_dissolved` as well; the `branch=` of the probe an hour earlier (`booked_*` or `dissolved`) tells the two apart. The event does not read the leader's `sandbox_honor_left_faction` instead: that flag lives a day, so it would also excuse a walk-out from a faction the leader founds after leaving the old one (5 vanilla and 9 Rt56 script blocks hold both calls; a text count), and the leader may be annexed by then.

"The overlord has left" means that it is not in FROM's faction at the event and either was in it at the call or left that faction within the past day. The hook records the second on every leaver (`sandbox_honor_left_faction`, `sandbox_left_leader`), which covers an overlord whose own call came first. An overlord that was never a member has not left, so its subject is charged.

**A country set free without `on_subject_free`.** `end_puppet` does not reach the freed-country mark (below), so the mod remembers who was a subject. The per-country `on_weekly` pass, which already runs for every country, gives every subject the flag `sandbox_honor_was_subject` for 8 days and stores its overlord in `sandbox_was_overlord`; the flag is never cleared for no longer being a subject. At the event, a leaver that is no longer a subject, still has the flag, and left a faction that its remembered overlord leads, still belongs to, or left within the past day is skipped. A skip by this test or by `sandbox_honor_freed` uses up both flags, so one freeing excuses one exit.

A subject that leaves a faction its overlord stays in is charged, including a scripted exit of the subject alone (SIA in `INS_martial_law_events.9.b`): it counts as a betrayal. The one exception is a change of government in the hour of the exit, below.

**A government changed under a subject.** A subject whose ruling party changed in the hour of its exit did not decide to leave (ADR-0020), so the booked charge is skipped. Either may come first. `on_ruling_party_change` calls `sandbox_honor_note_government_change()` unless the stored ruling party already rules ("Leader change"): a call for the same party is no change of government. With no party stored a change cannot be ruled out, so it is called then too. It sets `sandbox_honor_gov_changed`, which the booking reads and the hidden event `sandbox_honor_exit.2` clears an hour later, and it marks a charge already booked. The booking rewrites the mark, so it cannot excuse a later exit. A country that is no subject at the exit is charged as before. Seen once without the rule (D10, 2026-12-22); what took D10 out of its faction is not known.

A country has at most one booked charge. The data is stored on the leaver, so two countries never share it, and a second exit that finds a charge still booked settles it at once, before anything is overwritten (or drops it, if it has expired). The first booked event then settles the second one, less than an hour after it.

**A booked charge expires.** The booking also sets `sandbox_honor_exit_fresh`, a one-day flag, and the settle clears it. A charge still booked without the flag is one whose event did not run. It is dropped, not charged, and logs `honor_leave_skip_expired`. The per-country `on_weekly` pass does this (one flag test per country), and so does the hook before it books a new exit, so for a country that exists the line comes within about 8 days of the exit, and otherwise at its first pass or exit after it returns. Within the day a new exit settles the old charge by the tests above. The hour at which the engine drops a day flag is not established.

It is dropped rather than charged because the tests that tell a forced exit from a walk-out read marks that live a day (`sandbox_honor_freed`, `sandbox_honor_left_faction`), so a late charge would be decided without them, and because the unsettled charges seen so far were no walk-outs. In the Rt56 session of 2026-12-21, 3 of 13 booked exits have no settle line: XSM, GSM and NXM, all booked when PRC disbanded its faction on 23 December 1939. XSM and NXM were annexed in the same hour. GSM logged a line on the first of every month up to 1 December 1939 and none after the booking, although the run goes to January 1941, so it most likely ceased to exist too (an inference).

`sandbox_honor_scenario_exit` is set on every country that leaves its faction to join a scenario aggressor, just before `leave_faction`. It covers the joiner and, when the joiner leads a faction, the members that the same `leave_faction` takes out with it. A member's call clears the flag on itself; a leading joiner keeps it so that each member's call can read it, and the weekly clear in `on_weekly` removes it together with `sandbox_honor_skip_leave_faction`.

**Known failures of the delayed test.**
- A country freed by any means that walks out of its ex-overlord's faction on its own within about 8 days is not charged (the first such exit only).
- A country made a subject and freed between two weekly passes is still charged. The same holds for one freed before its first pass, or one that changed overlords after the last pass.
- A country that is another's subject by the event (moved to a new overlord in the same chain) is charged.
- A country that `on_subject_free` marked and that walks out of any faction on its own within a day is skipped, unless an earlier exit already used up the mark.
- A subject's own exit in the same hour as its overlord's is skipped.
- A follower whose overlord leaves more than an hour later is charged.
- A member that walks out on its own less than an hour before its leader disbands the faction is not charged.
- A member whose leader leaves more than an hour after it is charged.
- A walk-out whose settle event does not run is not charged (no such case is known).
- A subject that walks out on its own is skipped if its overlord left the same faction within the past day, or if the whole faction is gone within the hour.

**What the engine does at a dissolution.** Established from the game files and Rt56 sessions:
- `on_leave_faction` fires for each member, with FROM = the leader. `SOV_start_civil_war` calls `dismantle_faction`; the session logged NGA, TAN, COL and then SOV itself in one tick (one sample of the order).
- A leader's `leave_faction` takes its members out the same way: SWE joining a scenario charged FIN, DEN and NOR.
- FROM still leads the faction at the members' calls. Rt56 session of 2026-12-21: on 22 May 1938 the Soviet fascist civil war disbanded SOV's faction; TAN and MON read `from_leads=1`, then SOV logged `branch=leader` in the same hour, and both members were charged -10 (on a build without the skip above). On 23 December 1939 XSM, GSM and NXM were booked before PRC's own call.

Not established:
- Whether `dismantle_faction` always calls the leader. In the session of the first point 36 members of ENG's faction were charged in one tick with no line for ENG, and the log does not show what removed the faction. Without the leader's call the members are charged.

**What the hook reads at a follower's or a freed country's call.** Established:
- The leaver is still in the faction at its own call: every logged call read `root_in=1`.
- A follower's call can come before its overlord's: in one Rt56 session FRI, a subject of FRA, was logged before FRA in the same tick (one sample).

Not established (the `subject=` and `freed=` fields of the probe answer the first two):
- Whether a follower still reads as a subject at its call. If it does not, no overlord is stored and it is charged.
- Whether `on_subject_free` runs before the `leave_faction` that follows `set_autonomy`, or runs at all after `set_autonomy` to `autonomy_free`. The order does not matter as long as it runs within the hour; if it never runs, only the remembered-subject test excuses the freed country.

The order of the core and Rt56 `on_subject_free` handlers does not matter: the core one only sets a flag that is read an hour later.

**`end_puppet`.** Established:
- The engine documentation says only that it stops the country being a puppet of the current country; it names no `on_action`.
- Rt56 session of 2026-12-21: EGY, a protectorate of ENG at the start, read `subject=0` and `freed=0` at its call on 4 October 1936 and was charged an hour later, and the whole run has no `honor_release` or `honor_liberate` line. So neither `on_subject_free` (within the day) nor `on_release_as_free` or `on_liberate` ran for it, if it was freed in the chain that took it out.
- 42 Rt56 and 7 vanilla script blocks call both `end_puppet` and `leave_faction` (a text count, not a check that each can run).

Not established:
- Whether `end_puppet` fires `on_subject_autonomy_level_change` or any other `on_action`. `honor_autonomy_probe` (ROOT, `from=`, `subject=`, `autonomy_ratio=`; the engine exposes no autonomy state name) answers the first. It decides nothing.
- Which Egypt path ran. No script in vanilla, Rt56 or the mod fires `egypt.3`, so the focus `EGY_sever_the_ties` is likely (an inference).

**Log lines of the hook** (gate `sandbox_log_honor`):

| Event                                | Written when                                                                                               |
|--------------------------------------|------------------------------------------------------------------------------------------------------------|
| `honor_leave_faction_war`            | a member is charged -30, an hour after its exit                                                            |
| `honor_leave_faction_own_war`        | a member is charged -10, an hour after its exit from a leader in its own war                               |
| `honor_leave_faction_peace`          | a member is charged -10, an hour after its exit from a leader at peace                                     |
| `honor_expel_member`                 | the leader is charged -15 for expelling a member                                                           |
| `honor_leave_skip_join`              | no charge: the exit comes from a scenario join                                                             |
| `honor_leave_skip_leader`            | no charge: a leader leaves its own faction                                                                 |
| `honor_leave_skip_dissolved`         | no charge: FROM no longer leads a faction at the call, or, an hour after the exit, its leader disbanded it |
| `honor_leave_skip_freed`             | no charge, an hour after the exit: `on_subject_free` ran                                                   |
| `honor_leave_skip_former_subject`    | no charge, an hour after the exit: the remembered-subject test matched                                     |
| `honor_leave_skip_overlord`          | no charge, an hour after the exit: a subject followed its overlord                                         |
| `honor_leave_skip_government_change` | no charge, an hour after the exit: a subject's government changed in the hour of the exit                  |
| `honor_leave_skip_expired`           | no charge: the event of a booked charge did not run within a day (weekly pass or next exit)                |
| `honor_leave_probe`                  | diagnostic, every call of the hook (below)                                                                 |
| `honor_autonomy_probe`               | diagnostic, every `on_subject_autonomy_level_change` (below)                                               |

`honor_leave_probe` carries `from=`, `from_leads=`, `from_in=`, `root_in=` (1 or 0: does FROM lead a faction, is FROM in one, is ROOT in one), `subject=` (ROOT is a subject), `overlord_in=` (its overlord is in FROM's faction), `freed=` (ROOT has `sandbox_honor_freed`), `was_subject=` (ROOT has `sandbox_honor_was_subject`), all as the engine shows them at the call, and `branch=` (the last column of the first table). It is a diagnostic: once a run shows what `from_leads`, `subject` and `freed` read, remove it or keep it as the record of which path fired.

### Faction leader expels a member at war: -15 to the leader

Same hook, with the member as ROOT and the leader as FROM, charged through `FROM: $add_honor(-15, honor_expel_member)`. Expulsion does fire `on_leave_faction` and is indistinguishable from a voluntary exit, so the shape is: whatever expels the member sets `expelled_by_leader` on it immediately before the removal, and the hook reads that flag (and clears it). **Implemented in the hook, but not wired at any call site**: no focus or decision sets `expelled_by_leader` in either mod, so this penalty is currently unreachable.

### Withdrawing a guarantee without war: -10

Detected in the weekly update by diffing `guaranting[]` against last week's snapshot (`apply_honor_for_dropped_obligations()`, event `honor_withdraw_guarantee`); the penalty is charged to the guarantor. A script that ends a guarantee without the guarantor's decision releases the guarantor first (see "Obligations ended by a script" below), so what the diff finds counts as withdrawn. Skip it if the partner disappeared for reasons outside our control: it was annexed, capitulated, became our subject, joined our faction, or we are already at war with it (that case is the -40 above). Every drop that is charged is also recorded in the 6-month window, which is where the later -30 comes from.

Cancelling a non-aggression pact carries **no immediate penalty**, in diplomacy as in a script. A drop made in diplomacy or by an unmarked script is recorded in the 6-month window of both partners, because the game does not report who cancelled, so a war that follows is charged the full -50. A partner released by a mark is not. Known limitation: a pact partner who cancels and attacks *us* is charged by their own `on_declare_war`; we are not charged anything.

### Obligations ended by a script

Honor judges only a country's own decision, made in diplomacy or in a script (ADR-0020, decided 2026-12-22; ticket `scenario-engine-regressions/57-guarantee-dropped-by-the-other-side-costs-honor`). The weekly diff sees that a guarantee or a pact is gone, not who ended it, and no on_action or trigger tells that. So the script that ends one without the decision of a country it bound is **marked** where it does so, by an `.include` overlay.

What the sources establish:

- The block ends the guarantee that the **scope country gives to `country =`**. Seen in `india.421.a` (the block runs in ENG with `country = RAJ`, and the log charges ENG with `other=RAJ`) and in a vanilla focus that tests `BEL = { has_guaranteed = FRA }` before dropping `country = FRA` in the BEL scope. Whether a call from the other side would end the same guarantee is not established.
- The engine gives no way to read who took the step. The on_action documentation lists no event for a guarantee or a diplomatic relation; `has_guaranteed` and `is_guaranteed_by` read the state only; the decision `AFG_rescind_the_turkish_afghan_defense_treaty` leaves no flag or event behind.
- The only mark of a betrayed side is the opinion modifier `betrayed_guarantee` (-100 for 36 months). No game script adds it; one Rt56 decision, `AFG_rescind_the_turkish_afghan_defense_treaty`, adds it to the country that did not take the decision (`hoi4.exe` also names it, what the engine does with it is not known). `has_opinion_modifier` is documented as "check if a country has the opinion modifier", and every script in the game and in Rt56 uses it as `has_opinion_modifier = NAME`, with no target.
- The Rt56 run to 1941-01-13 showed two charges the rules below answer: `TUR honor_withdraw_guarantee other=AFG` and `AFG honor_withdraw_guarantee other=TUR` in the same hour on 1940-11-04 (the decision took both guarantees; the log does not name the taker, so that AFG took it is an inference from `allowed = { original_tag = AFG }`), and `ENG honor_withdraw_guarantee` for RAJ, PAK and BRM on 1939-08-27 (`india.421.a`, a choice of the guarantor).

Who decides: a focus is picked by the owner of its tree, a decision by the country that takes it, an event option by the recipient when the event has two or more options. An event with a single option is no decision of its recipient; an on_action and an idea's removal by its own cancel rule are nobody's. A bound country that **started the chain** of events (by its focus, decision or demand) decided the end, whoever gets the last event: its own guarantee is withdrawn, its pact binds it on, and only the other side is released. The starter of every event chain is listed with the sites.

| Ended by                                              | Guarantee                             | Pact                               |
|-------------------------------------------------------|---------------------------------------|------------------------------------|
| diplomacy, or a script nobody has marked              | withdrawn: -10 and the 6-month window | both partners stay bound           |
| the guarantor: its own choice, or a chain it started  | withdrawn: -10 and the window         | the guarantor side stays bound     |
| a pact partner: its own choice, or a chain it started | -                                     | it stays bound, the other is freed |
| the guaranteed country or a third country             | lapsed: nothing                       | a third country: both freed        |
| an on_action, an event with one option nobody started | lapsed: nothing                       | both freed                         |

- A country pays only for its own guarantee. Ending a guarantee another country gave it costs nothing. Ending a pact without a war stays free.
- A mark calls `$lapse_guarantee(guarantor, guaranteed, cause)` or `$release_pact(released, partner, cause)` (`common/macros.hml`; `$release_pact_of_group` for the Balkan Pact and Little Entente of Rt56, where the member who dissolves it carries the flag `sandbox_ends_pact_group` for 40 days and stays bound). The effects `sandbox_lapse_guarantee()` / `sandbox_release_pact()` erase the partner from this week's and last week's snapshot and from the window, so neither the weekly diff nor a war declared the same week charges it. They act only with sandbox mode on and only on an obligation a snapshot holds.
- A release writes `honor_guarantee_lapsed` or `honor_pact_released` (`sandbox_log_honor` gate): the released country is the subject, `other=` the other country, `d=0.00`, and `cause=` the focus, event, decision, idea or on_action.
- Every site, its deciding country and its mark, or why it has none, is listed in `.scratch/scenario-engine-regressions/57-guarantee-drop-sites.md`. Not marked: blocks that run at game start before the first snapshot (the 1939 history blocks, Rt56 `on_startup`), events no script fires, the Rt56 blocks that sign the same pact again on the next line (`new_ger.171`, `KMT_event.20` to `KMT_event.25`), a starter's own guarantee, and the `BUL_defy_moscow` / `FIN_*_threat` blocks that target their own scope (what the engine does with them is inferred: nothing).
- `.scratch/scripts/check_obligation_sites.py` fails when a game or Rt56 update adds or moves a site. The overlays address blocks by position, so run it after every update before trusting a compile.

Known limits:

- An obligation made and ended within one week is in no snapshot: no line, and an older window entry for the same country stays.
- A guarantee withdrawn in diplomacy and then "ended" again by a marked script in the same week is released, because the mark reads the snapshot, not the game.
- Four events look like a started chain and are not treated as one (decided 2026-12-22): in `denmark.44` SOV had a real choice and DEN proposed trade, so DEN is released; in `germany.1002` GER chose to honour the pact and its ally broke it, so both are released; in `bftb_turkey.77` IRQ decides and the TUR focus was support for IRQ, so the guarantees lapse; in `rt56.balkan_pact.3` (Rt56) the neighbour refused ROM's offer to strengthen the Balkan Pact, so ROM's guarantee lapses.

### Obligations ended by a rebel victory

A government that loses a civil war takes its guarantees and pacts with it. A stored reference to it then reads as the winner (seen in three rebel victories in two Rt56 runs; the rewrite is done before `on_civil_war_end`), so the weekly diff would charge every partner of the old government as if it had dropped the winner.

`sandbox_release_treaties_after_rebel_victory()` runs from `on_civil_war_end` when the winner is a rebel tag (a dynamic country, or one whose tag is not its original tag), before the next weekly diff:

- Every snapshot entry for the winner that no real guarantee or pact backs is released, and so is every such entry in the winner's own lists. A real treaty with the winner stays, and dropping it later is charged.
- Entries for the loser are released too, in case the engine rewrites the references only after `on_civil_war_end`.
- A government can also disappear without losing the war on the engine's own path: a peace conference removes it, `on_civil_war_end_before_annexation` does not run and no loser is stored (seen once, POL, 2026-12-22). Its entries read as the winner but did not match the winner in the array test (inferred from that run). So every stored entry of every country is also entered as a scope (`sandbox_release_entries_reading_as_winner()`): one that reads as the winner, with no real guarantee or pact behind it, is released as it is stored.
- Each release writes `honor_guarantee_lapsed` / `honor_pact_released` with `cause=civil_war_end`.
- The `dropped_*` windows are left alone: an obligation a country really dropped before the victory was its decision. What its entry reads as after the victory is not settled.

A victory of the original government runs nothing new. The loser of any civil war is named by the `cw_loser` line, written by `on_civil_war_end_before_annexation`; after a rebel victory the `other=` of `cw_end` can name the winner.

Seen in the game for pacts (2026-12-22). Not seen yet: the release after a peace conference, a guarantee ended this way, and whether the winner ever takes over a treaty of the loser.

### Obligations ended by a change of status

Nobody pays, now or later, for a treaty that ends because a side became a subject or changed faction: neither side decided to end it (ADR-0020). That the game ends these treaties is inferred from the dates and states of two runs, not from a controlled test.

| Treaty    | Excused when, since the last weekly pass                                                   | Release line                              |
|-----------|--------------------------------------------------------------------------------------------|-------------------------------------------|
| Guarantee | either side became a subject or got another overlord                                       | `honor_guarantee_lapsed`, `cause=subject` |
| Guarantee | either side joined or founded a faction, and the two are now members of different factions | `honor_guarantee_lapsed`, `cause=faction` |
| Pact      | either side became a subject or got another overlord                                       | `honor_pact_released`, `cause=subject`    |

A release records no dropped-obligation window. A withdrawal with no such change in that week still costs -10, also between members of different factions. A change of faction alone does not excuse a pact, and ceasing to be a subject excuses nothing.

The change is judged from the snapshot the charged country took at its own last pass (`sandbox_snapshot_treaty_sides()`): its overlord and faction, and those of every partner. The result therefore does not depend on which country has its weekly pass first, nor on `on_puppet`. A faction is identified by its members, not by its leader alone: up to two other members are stored, the leader first, and a side has changed faction when it is with none of them. A change of leader moves nobody. The first pass after the snapshot is introduced (an older save) has nothing to compare with and excuses nothing.

Between the moment a treaty ends and the next weekly pass the stored lists still hold it, so a war declared on the former partner in those days is charged as before.

### Justifying a wargoal on a friend: -10 to start, then -5 per 30 pulses

`on_justifying_wargoal_pulse` (ROOT = justifier, FROM = target) fires **daily** in vanilla, so the penalty is expressed in pulses, not in days. The first pulse against a friend costs **-10** on its own (event `honor_justify_friend_start`) and appends the target to `justify_shocked_friends[]`; that list is what stops "start the justification, cancel it, start it again" from being free intimidation. While the same justification runs, `honor_justify_pulses` counts the pulses and charges **-5** every 30 of them (event `honor_justify_friend`, ~ -5 per month); the counter resets to 0 on each charge.

`expire_justify_shocked_friends()` (monthly) rebuilds the list from `every_other_country()`, keeping only targets we still justify against (`is_justifying_wargoal_against(var:v)`), so ending the justification frees the target and a later justification cycle pays the -10 again. When the list empties the justification cycle is over, and `honor_justify_pulses` resets to 0 with it, so a new cycle also starts with a fresh 30-pulse count. The counter is a single value per country, not one per target: justifying against two friends at once shares it.

Both charges telegraph the coming betrayal: neighbours see the leader slide toward Dishonorable before war starts. Declared scenario enemies are exempt from the shock and the drip (`FROM not in &scenario_enemies[]`).

### Ignoring obligations (monthly): -5 / -3 per case, at most -10

`apply_honor_for_unmet_obligations()`, from `on_monthly`. Each month it snapshots the previous lists into `prev_unmet_guarantees[]` / `prev_unmet_allies[]`, rebuilds `unmet_guarantees[]` / `unmet_allies[]`, and then charges only the entries present in **both**:
- A country we guarantee (`other->is_guaranteed_by(ROOT)`) has a defensive war against some X that declared it on them, that we are neither at war with nor in a faction with, and that is not our subject: **-5 per such country per month** (`honor_ignore_guarantee`).
- A faction ally has a defensive war against some X that declared it on them, that we are neither at war with nor in a faction with, and that is not our subject (declined or ignored call to arms): **-3 per such ally per month** (`honor_ignore_call`).

Only defensive wars count, for faction allies as for guaranteed countries: a war that the ally started costs nothing. The partner is judged war by war (`other->has_defensive_war_with(x)`), so a partner that is both attacked and an attacker counts only through the wars it is defending.

Only a war in which X attacked the partner itself counts, so a partner that joined someone else's war (as an ally, a guarantor, an overlord or a subject) costs nothing. The game counts a joiner of the defending side as being in a defensive war, so the mod records the attacks: `on_declare_war` fires for the country declared on and not for joiners, and `sandbox_remember_attack()` stores the attacker in the target's `sandbox_attackers[]`. Both conditions are needed, because a civil war can declare in both directions. Every week `sandbox_forget_ended_attacks()` drops the attackers we are no longer at war with. Wars older than this record, and any war the hook does not report (not checked for `declare_war_on` in scripts outside the scenarios), cost nothing.

The other side of the partner's own civil war is not an enemy we are asked to fight, so staying out costs nothing (`sandbox_is_civil_war_opponent`). It is judged per pair of partner and X: both sides of an engine civil war share an original tag (every side of Spain does), the pairs made with `add_civil_war_target` are listed in `sandbox_cw_pair_partner` (ADR-0018), and the war the mod marks itself is `sandbox_marked_civil_war_opponent` (ADR-0019). A foreign country that attacks the partner during its civil war still counts.

An enemy X that we guarantee, or have a non-aggression pact with, does not count, for a guaranteed country and for a faction ally alike: helping the partner would mean breaking our other promise. The rule is per enemy, so the partner's defensive war against another country still counts. Both are read from the game at the time of the check (`x->is_guaranteed_by(ROOT)`, `x->has_non_aggression_pact_with(ROOT)`); a guarantee that X gives us does not count.

The two causes together cost at most **10 Honor per month**. Guarantees are charged first and allies get what is left of the 10. The log shows the amounts really charged, and a cause that is left with nothing writes no line. Each partner and enemy behind a charge is logged as `honor_ignore_enemy` (`cause=guarantee` or `cause=call`, `partner=`, `enemy=`); when the cap cuts a cause short, all its partners are listed.

Grace period: the first full month of the war is free, so a country that simply has not been called yet is not punished; that is exactly what the both-snapshots test buys.

Subjects are exempt: `if is_subject()` skips the whole obligation scan and logs `honor_ignore_skip_subject` when the overlord is at war. They cannot declare war on their own, so their overlord's wars are not their broken promises.

Refusing a call to arms has no on_action, so this monthly check is the only reliable detection. Each capped aggregate is passed through a temp (`guarantee_penalty` / `ally_penalty`) because a macro argument must be a plain value, not an arithmetic expression.

## Honor gains

### Passive gain for obligations carried (monthly)

`update_honor_gain_monthly_factor()` (runs weekly, applies monthly):
- `+0.20` per country we guarantee (`guaranting[]`)
- `+0.05` per non-aggression pact (`na_pacts[]`)
- `+0.05` per faction ally (`is_in_faction_with(ROOT)`, counted into `allies` and not stored in an array)
- Sum is **capped at +1.00 per month** (`honor_obligation_gain`)

Rationale for the cap: a major with ten allies and several guarantees would otherwise reach Righteous within a year.

### Honoring a guarantee: +15

We enter a war on the side of a country we guarantee after it was attacked, either by answering its call (`on_join_allies`, FROM = caller, `FROM->is_guaranteed_by(ROOT)`, event `honor_join_allies_guarantee`) or by declaring war ourselves on a country that is at war with a guaranteed country in a defensive war (`apply_honor_on_declare_war()`, else-branch after all betrayal checks, event `honor_honor_guarantee`). Once per war: the else-branch walks `guaranting[]`, and the first match sets the one-shot flag `honor_guarantee_granted`, which the same effect clears before and after the walk.

### Answering a call to arms: +10

`on_join_allies` (ROOT = joining country, FROM = caller, event `honor_join_allies_call`). Once per war. If both this and the guarantee bonus apply, grant only the larger (+15) - the `on_join_allies` handler tests `FROM->is_guaranteed_by(ROOT)` first and never awards both.

"Once per war" is tracked in `honor_answered_call[]` (one entry per country we joined for); the list is cleared in `on_monthly` whenever we are at peace, so the same ally can be rewarded again in a later war. The `on_join_allies` handler shares that array with the `on_declare_war` guarantee branch, so a country cannot collect twice for the same war.

### Releasing a nation as independent: +5

`on_release_as_free` (event `honor_release`) and `on_liberate` (event `honor_liberate`), granted to the releasing/liberating country (FROM). Puppeting and annexing grant nothing. `on_release_as_free` also sets the one-shot flag `sandbox_honor_skip_leave_faction` on the released nation, so its automatic exit from our faction is not charged as a betrayal.

### Natural pact expiry: 0

A pact that ends without war is already rewarded monthly through the passive gain.

## Drift toward zero

Every month Honor moves **0.25 toward 0** regardless of sign, in addition to the passive gain:

```
drift = -0.25 if honor > 0.25, +0.25 if honor < -0.25, 0 otherwise
honor_gain_monthly_factor = clamp(obligation_gain, 0, 1.0) + drift
```

Consequences to preserve when tuning:
- A Treacherous leader with no new betrayals recovers to Dishonorable in about 8 years.
- Righteous is stable only for a leader who actually carries obligations: one guarantee roughly offsets the drift; two or more raise Honor.
- Without drift every non-belligerent would become Honorable within a few years, which makes the bands meaningless.

The tooltip `LocKey_honor_tt` shows `honor_gain_monthly_factor` (formatted `|.2=+`); it keeps showing the combined value (gain + drift).

## Leader change

Honor belongs to the ruler, not the state. The reroll needs a ruling party that really changed (decided 2026-12-25). The game also calls `on_ruling_party_change` when a script sets the party that already rules, and can call it twice in an hour, so `sandbox_on_ruling_party_change()` compares the ruling party with the one the mod stored last (`sandbox_ruling_party`): `has_government = var:sandbox_ruling_party` is true while the same party rules. It is stored when a country is initialised, at every call of the hook, for a civil-war winner and on each weekly pass, so a save made earlier gets it on its first weekly pass.

| Call                                                                   | Log line                                | Honor, Tyranny, personal rival |
|------------------------------------------------------------------------|-----------------------------------------|--------------------------------|
| The stored party differs from the ruling one                           | `honor_party_reroll old= new=`          | rerolled                       |
| The stored party rules already                                         | `honor_party_skip reason=same_party`    | kept                           |
| No party is stored: a new country, or a save before its weekly pass    | `honor_party_skip reason=no_record`     | kept                           |
| A party is stored, but the country is not initialised yet              | `honor_party_skip reason=new_country`   | kept                           |

A skipped call on an initialised country puts the band traits on the leader again (`prev_honor` / `prev_tyranny` reset to `999`), so a new leader of the same party carries the right ones; `tyranny_home` is not recomputed. A country that is not initialised has no ruler to inherit from: its first weekly pass rolls one.

A reroll (`inherit_honor_on_ruling_party_change()`):

A human country keeps half the signed value (`honor = 0.5 * honor`): 60 becomes 30, -80 becomes -40. An AI country keeps that half and adds the new ruler's disposition, `clamp(0.5 * honor + randi(0, 100) - 50, -100, 100)`. `prev_honor` is reset to the `999` "no previous value" sentinel first, so the band logger reports the whole change as one step. Then `update_country_leader_traits()` runs and `reroll_leader_rival()` gives the new ruler a fresh personal rival (`docs/gdd/Rivals System.md`).

Civil war winner (`on_civil_war_end`, ROOT = winner, `reset_honor_for_new_ruler()`): a human winner is set to 0; an AI winner gets a fresh `randi(-100, 100)`. Nothing is inherited.

In a civil war with three or more sides the engine runs the hook for every side that is left, each time one is removed (seen for the Spanish Civil War). Honor, Tyranny and the personal rival are rerolled only for a side that has no opponent left in the civil war (`not sandbox_in_engine_civil_war()`). A side that still fights another side keeps all three. The treaty release, the civil-war recount, the `cw_end` line and the human backing menu run for every side. The war the mod marks itself (ADR-0019) does not hold the reroll back.

Rebel tags, coup regimes, and released nations are created after startup and never saw `on_startup`. They are initialised lazily: `on_weekly` runs `initialize_country_for_sandbox_mode()` for any country without the `sandbox_initialized` flag, which rolls Honor/Tyranny exactly like a startup country. `on_coup_succeeded` is deliberately not used: its ROOT is the country the coup was staged *against*, not the new regime.

A new character installed without a party change (a civil-war split, a `promote_leader`) is caught by the skip above and by `on_government_change`, which re-runs `update_country_leader_traits()`. That function is guarded by `has_ruling_country_leader()` (exists, and has a `is_country_leader()` character), because `add_country_leader_trait` is invalid without one; a missing band trait forces `prev_honor` / `prev_tyranny` back to `999`, so the next tick applies the right trait from scratch.

## Programmatic surface

No caller reads `&honor` directly. Everything goes through these entry points, all in `core/common/scripted_effects/99_sandbox_scripted_effects.hsl` unless noted:

- `$add_honor(_var_, _event_)` (`common/macros.hml`): the only writer. Clamps, updates traits, and owns the logging rule.
- `initialize_new_country_leader()`: sets `honor` to 0 for a human country and rolls `randi(-100, 100)` for an AI country, sets `prev_honor = 999`, applies traits, picks the personal rival.
- `update_country_leader_traits()` / `remove_honor_leader_traits()` / `remove_tyranny_leader_traits()`: band-trait maintenance. The remove helpers exist because civil-war copies can already carry the parent's traits.
- `sandbox_log_honor_band_if_changed()` / `sandbox_log_tyranny_band_if_changed()`: emit `honor_band_*` / `tyranny_band_*` only on a band crossing, which is the only place the 0.25 monthly drift becomes visible (the `|d| >= 2` rule in `$add_honor` suppresses it).
- `update_honor_gain_monthly_factor()` and `update_tyranny_gain_monthly_factor()`: recompute the monthly factors on `on_weekly`.
- `apply_honor_on_declare_war()`, `apply_honor_for_dropped_obligations()`, `apply_honor_for_unmet_obligations()`, `expire_dropped_obligations()`, `forget_dropped_pact_with_FROM()`, `forget_dropped_guarantee_of_FROM()`, `sandbox_lapse_guarantee()`, `sandbox_release_pact()`, `sandbox_release_treaties_after_rebel_victory()`: the on_action and monthly bodies.
- `sandbox_on_ruling_party_change()`, `inherit_honor_on_ruling_party_change()`, `reset_honor_for_new_ruler()`: the leader-change rules.

The change log has two layers. Every discrete act above has its own event name in the `#sandbox honor_*` line: `honor_init`, `honor_war_break_pact`, `honor_war_break_pact_window`, `honor_war_attack_guaranteed`, `honor_war_attack_dropped_guarantee`, `honor_withdraw_guarantee`, `honor_pact_dropped`, `honor_guarantee_lapsed`, `honor_pact_released`, `honor_window_hit`, `honor_window_expire`, `honor_justify_friend_start`, `honor_justify_friend`, `honor_ignore_guarantee`, `honor_ignore_call`, `honor_ignore_enemy`, `honor_ignore_skip_subject`, `honor_honor_guarantee`, `honor_join_allies_guarantee`, `honor_join_allies_call`, `honor_leave_faction_war`, `honor_leave_faction_own_war`, `honor_leave_faction_peace`, `honor_leave_skip_join`, `honor_leave_skip_leader`, `honor_leave_skip_dissolved`, `honor_leave_skip_freed`, `honor_leave_skip_former_subject`, `honor_leave_skip_overlord`, `honor_leave_skip_government_change`, `honor_leave_probe`, `honor_autonomy_probe`, `honor_subject_start`, `honor_expel_member`, `honor_release`, `honor_liberate`, `honor_break_pact_focus`, `honor_scenario_exempt`, `honor_party_reroll`, `honor_party_skip`, `honor_ruling_party`, `honor_civil_war`, `honor_factor_change` and the `honor_band_*` set. The `#sandbox` gate is `sandbox_log_honor`, off by default; the monthly cross-system census (`sandbox_log_census()`, the nine `is_sandbox_census_country()` tags) prints honor, factor, obligation gain, tyranny, the two tyranny rates, obligations, justification pulses, all three rival slots and the civil-war count in one line whenever any of the honor/tyranny/rivals gates is up.

## Tooltips

`$add_honor` / `$add_tyranny` carry a `custom_effect_tooltip` (`LocKey_honor_change_tt` / `_tyranny_change_tt`), so a focus that grants Honor shows "Honor -50" in its own tooltip without a hand-written `effect_tooltip`.

## Gating betrayal focuses by band

Shipped. Each Honor band has its own meaning, and the required band depends on the relation between the two countries:

- **Inglorious or worse** (`honor < 25`): may break a non-aggression pact.
- **Dishonorable or worse** (`honor < -25`): may additionally attack a country it guarantees.
- **Treacherous** (`honor < -75`): may additionally attack a faction ally it fights alongside.

Implementation: `can_PREV_get_wargoal_on_THIS` in `core/common/scripted_triggers/99_sandbox_scripted_triggers.hsl` is tier-aware. It tests another country only: a country never blocks its own focus. Focuses that read the owners of a list of states put the country itself in that list when it holds one of them, and the game counts a country as its own friend. The check is an `if`, not one more `OR` branch, so a tooltip shows no unmet line about the country itself. Inside it the `OR` is ordered and evaluated as written:

```
if not tag(PREV):                          # a country never blocks its own focus
  THIS in PREV.scenario_enemies[]          # declared scenario enemies: always allowed
  is_friend_of_PREV(no)                    # a non-friend is always allowed
  AND: is_ally_with(PREV)      + PREV->is_treacherous_leader()
  AND: not ally, is_guaranteed_by(PREV) + PREV->is_dishonorable_leader()
  AND: not ally, not guaranteed, has_non_aggression_pact_with(PREV) + PREV->is_honored_leader(no)
```

The triggers `is_dishonorable_leader` (Dishonorable or Treacherous) and `is_treacherous_leader` (Treacherous only) live beside `is_honored_leader` (Honorable or Righteous) and carry `LocKey_is_*_leader_tt` / `_tt_NOT` tooltip keys. The alias-safe wrapper `$can_get_wargoal_on($TAG)` (in `common/macros.hml`, `OR: not country_exists / $TAG->can_PREV_get_wargoal_on_THIS`) is what focus files should call for a tag that may be an alias; the `docs/gdd/National Focuses.md` "Antagonism" patterns already use the tiered trigger.

Note the pact branch still reads `is_honored_leader(no)`, i.e. its negation: a leader who is **not** Honorable or Righteous may break a pact. That is deliberately the Inglorious-or-worse band, but it is expressed through the inverted trigger rather than a dedicated `is_inglorious_leader`, so no extra tooltip key is needed.

## AI weighting

Every betrayal focus gets a betrayal factor next to the existing antagonism modifier: `clamp((25 - honor) / 125, 0, 1)`, applied only while at least one target is a friend. It is packaged as `$ai_betrayal_modifier()` (bare factor, caller supplies the friend trigger) and `$ai_betrayal_modifier_vs($TAG)` (single fixed target; also checks `country_exists` before entering the scope, then `is_friend_of_PREV()` and `is_scenario_enemy_of_PREV(no)`) in `common/macros.hml`; the exact focus-side patterns for single, multiple, and state-owner targets are in `docs/gdd/National Focuses.md`, "Antagonism".

A Treacherous AI (honor -100) betrays at full weight; an Inglorious AI at 24 almost never does. Combined with the tiered gate this keeps betrayals rare but not impossible for middling leaders. Declared scenario enemies are exempt: `$ai_betrayal_modifier_vs($TAG)` fails when the target is a scenario enemy, so an arc's war focuses are never damped by Honor.

Other countries' AI already reacts through the opinion modifiers of the leader traits (-60/-30/+20/+40 in vanilla, -120/-60/+40/+80 in Rt56); no additional AI strategy is required for this iteration.

## Implementation notes

Hooks and scopes (from vanilla `common/on_actions/00_on_actions.txt`; verify scopes marked "check" in game):
- `on_declare_war`: ROOT attacker, FROM target. Carries all betrayal penalties and the "declared on the aggressor" +15.
- `on_leave_faction`: ROOT leaving country, FROM faction leader.
- `on_subject_free`: ROOT freed country, FROM previous overlord. Only marks the freed country for the faction-exit charge.
- `on_subject_autonomy_level_change`: ROOT subject, FROM overlord. Only writes `honor_autonomy_probe`.
- `on_join_allies`: ROOT joining country, FROM caller (check).
- `on_justifying_wargoal_pulse`: ROOT justifier, FROM target; **daily**.
- `on_release_as_free`, `on_liberate`: ROOT released country, FROM releasing country (check).
- `on_ruling_party_change`, `on_civil_war_end` (ROOT winner), `on_monthly`, `on_weekly`.
- Not used: `on_coup_succeeded` (ROOT is the victim of the coup), `on_war_relation_added` (redundant with `on_declare_war`).

Diplomatic actions without hooks (cancel guarantee, cancel pact, decline call to arms) are detected by snapshots:
- Weekly (`update_honor_gain_monthly_factor()`): clear `guaranting[]` / `na_pacts[]`, rebuild them from `every_other_country()`, then copy them into `prev_guaranting[]` / `prev_na_pacts[]` and call `apply_honor_for_dropped_obligations()`, which diffs the two pairs. Drops go into `dropped_guarantees[]` / `dropped_pacts[]` with `months_elapsed` stamps.
- Monthly: `months_elapsed += 1`, `expire_dropped_obligations()` purges drops older than 6 months, `expire_justify_shocked_friends()` prunes the friend-justification ledger of targets no longer justified against, `apply_honor_for_unmet_obligations()` keeps last month's list of unmet obligations for the grace period, and `honor_answered_call[]` is cleared whenever the country is at peace.

`update_honor_gain_monthly_factor()` computes `honor_obligation_gain = clamp(0.20*len(guaranting) + 0.05*len(na_pacts) + 0.05*allies, 0, 1.0)`, then adds the drift and stores the sum in `honor_gain_monthly_factor`. The drift reads `honor > 0.25` / `< -0.25`, so the dead band is `|honor| <= 0.25`. The obligation arrays are cleared **before** repopulating, which is the fix for the historical inflation defect; `prev_honor_gain_monthly_factor` holds the previous week's factor so the census logs `honor_factor_change` only when the number actually moves.

Late-created countries: `on_weekly` initialises any country without `sandbox_initialized` (flag set inside `initialize_country_for_sandbox_mode()`).

One-shot flags: `sandbox_honor_skip_leave_faction` (set by `on_release_as_free` so the released nation's automatic faction exit is not a betrayal) is cleared every week so it cannot swallow a later, genuine exit; `sandbox_honor_scenario_exit` (set by the scenario-join events) is cleared the same way. `expelled_by_leader` is **read by `on_leave_faction` and cleared by it**, but nothing in the mod sets it: no focus or decision calls `set_country_flag(expelled_by_leader)` today. The -15 expulsion penalty is therefore unreachable until an expelling focus or decision sets the flag immediately before the removal. The delayed faction-exit charge uses five more: `sandbox_honor_freed` (set by `on_subject_free`, lives 1 day, cleared when it skips a charge), `sandbox_honor_left_faction` (set on every country the hook sees leaving, lives 1 day), `sandbox_honor_was_subject` (set on every subject by the weekly pass, lives 8 days, used up with a skip), `sandbox_honor_exit_pending` (a booked charge, cleared when it is settled or expires) and `sandbox_honor_exit_fresh` (lives 1 day; a booked charge without it has expired).

Macros with a `_country_` parameter that build a tooltip key (`$is_friend_of(FROM)` -> `LocKey_is_friend_of_FROM_tt`) need that key in localisation even when used inside a hidden effect.

Historical defect fixed by this change: `update_honor_gain_monthly_factor()` did not clear `guaranting[]` / `na_pacts[]` while running weekly, so the monthly factor inflated linearly over time. Both arrays are now cleared (after copying to the `prev_` snapshots) before repopulating.

All Honor changes go through `$add_honor()` so that the trait, the opinion modifiers, and the tooltip stay consistent. Do not write `&honor` directly outside `initialize_new_country_leader()` and the leader-change rule.

## Acceptance checklist

Log-first: a box is ticked only when the corresponding `#sandbox honor_*` line (raise the `sandbox_log_honor` gate first) or the census line proves it. An unticked box may still have its code shipped - see the section that describes it.

- [ ] A leader at Honor 20 with a pact partner completes a betrayal focus against it: Honor becomes -30, trait becomes Dishonorable, all other countries get the -30 opinion modifier, and the focus tooltip showed "Honor -50".
- [ ] The same leader betrays a second pact: Honor -80, Treacherous.
- [ ] A vanilla focus removes a pact; the AI justifies for 3 months and then declares war: no penalty at removal, -50 at the declaration (window), nothing more afterwards. If it declares after 7 months instead, nothing is charged.
- [ ] A guarantee is withdrawn: -10 the same week; war on that country 2 months later adds -30 (total -40). Two guarantees withdrawn in one week: -20.
- [ ] Rt56, `AFG_rescind_the_turkish_afghan_defense_treaty`: AFG logs `honor_withdraw_guarantee other=TUR` (-10); TUR logs `honor_guarantee_lapsed other=AFG cause=AFG_rescind_the_turkish_afghan_defense_treaty` and no charge.
- [ ] A guarantee the guarantor ends in diplomacy, by its own focus or by `india.421.a`, `sik.2` or `sik.6.a` still logs `honor_withdraw_guarantee` (-10) and no lapse line.
- [ ] A marked guarantee (for example `BEL_repudiate_treaty_with_france`, `rt56.rom_general_election.5`) logs `honor_guarantee_lapsed` once, and a war on that country later costs no `honor_war_attack_dropped_guarantee`.
- [ ] After a marked pact end the released side declares war in the same week and again within 6 months with no -50; the side that ended the pact still pays it.
- [ ] A marked script whose guarantee or pact does not exist writes no line and changes nothing.
- [ ] After a rebel victory no guarantor or pact partner of the old government logs `honor_withdraw_guarantee` or `honor_pact_dropped` for the winner; each logs a release with `cause=civil_war_end`, and `cw_loser` names the loser.
- [ ] A guarantee or pact made with the winner during the war survives the victory and is charged when dropped later.
- [ ] Justifying a wargoal on a pact partner for 90 days costs -20 (-10 on the first pulse, then -5 at pulse 30 and pulse 60, so two charges); cancelling after a day and restarting the next day costs the -10 again only once the monthly expiry pruned the target, and nothing more while the same justification keeps running.
- [x] A rebel tag spawned by a civil war has Honor/Tyranny traits by the end of its first week; the coup victim's values are untouched.
- [x] A subject whose overlord fights a war the subject has not joined loses nothing for "ignoring" it.
- [ ] A country at Honor 0 with no obligations and no events stays at 0 indefinitely.
- [ ] A country at Honor 60 with no obligations declines to 30 after 10 years (0.25 x 120 months).
- [ ] A country at Honor 0 guaranteeing two minors and in a pact with one more gains `0.20*2 + 0.05 - 0.25 = +0.20` per month and reaches Honorable (25) after ~10.5 years; with four guarantees it reaches it in ~3.5 years.
- [x] Passive gain never exceeds +1.00 before drift, regardless of how many allies/guarantees exist.
- [ ] A Treacherous leader (opinion -60 in vanilla) is refused an alliance by a country that would accept it at Inglorious, and an Honorable one (+20) is accepted where an Inglorious leader is not: the numbers move the engine's own acceptance math rather than a scripted gate.
- [ ] A guarantor that ignores a guaranteed country's defensive war loses 5 per month starting from the second month, and stops losing the moment it declares on the aggressor, gaining +15 once.
- [x] After a peaceful ruling-party change, an AI country's Honor equals half the old value plus a random offset in [-50, 50], clamped.
- [ ] After a peaceful ruling-party change, a human country's Honor equals half the old signed value, with no random offset.
- [ ] A human civil-war winner's Honor is 0. An AI winner rolls `randi(-100, 100)`.
- [ ] A side removed from a three-sided civil war: the sides that still fight log no `honor_civil_war` line; the last side left logs one.
- [ ] A leader at Honor -30 can take a "break pact" and "attack guaranteed" focus but not a "leave faction to attack ally" focus; at -80 all three are available. Unblocked by code: `can_PREV_get_wargoal_on_THIS` is tiered (`is_honored_leader(no)` for a pact, `is_dishonorable_leader()` for a guarantee, `is_treacherous_leader()` for a faction ally). What is still missing is the run itself.
- [x] The monthly factor shown in `LocKey_honor_tt` does not grow week over week when the diplomatic situation is unchanged (regression test for the array-clear bug).
- [ ] A faction disbanded by its leader's own exit charges no member: each logs `honor_leave_skip_dissolved` within an hour.
- [ ] A booked charge whose event does not run logs `honor_leave_skip_expired` and costs nothing.
- [ ] A member that walks out on a leader that attacked somebody logs `branch=booked_own_war` and `honor_leave_faction_own_war` (-10); on a leader under attack it logs `booked_war` and -30.
- [ ] A subject that follows its overlord out of a faction, and a country set free and taken out of its faction, log `honor_leave_skip_overlord` / `honor_leave_skip_freed` / `honor_leave_skip_former_subject` an hour later and no charge; a member that walks out on its own logs `honor_leave_faction_*` an hour later.

## Second iteration (specified in `.scratch/salient-mechanics/spec.md`)

Shipped (issue 01, both mods):

- **Scaled Opinion and systemic band modifiers (ADR-0011)**: Honor trait opinion is `-30/-60` and `+20/+40` in vanilla, `-60/-120` and `+40/+80` in Rt56, without adding per-tag `ai_strategy` plans (the plan count stays at 825). Pariah penalties (`enemy_justify_war_goal_time`, `subjects_autonomy_gain`, `guarantee_cost`) and coalition-anchor bonuses (`guarantee_cost`, `guarantee_tension`, `send_volunteers_tension`, `subjects_autonomy_gain`, `defensive_war_stability_factor`) ship on the four band traits.
- **Day-1 friend justification shock**: `-10 Honor` on the first pulse of a justification cycle against a friend, and the 30-pulse drip raised from `-2` to `-5`.

Shipped (issue 04, both mods):

- **Statecraft lever (ADR-0010)**: `Reaffirm Commitments` in `sandbox_statecraft`. A country decision, `is_ai = no`, `cost = 100`, `days_re_enable = 730`. The gate is "a commitment is still worth restating": at least one country in `guaranting[]` or faction membership, and `honor_justify_pulses = 0` (an open justification against a friend is the Honor System's own abstention signal). The effect is `$add_honor(10, honor_decision_reaffirm)`, so the change logs through the normal Honor channel with `honor_decision_reaffirm` as its event tag.
- **Statecraft header, Honor half**: the category description prints `honor`, `GetSandboxHonorBand` (the band trait's own name, so the text cannot drift from the trait the leader carries), `honor_gain_monthly_factor`, and the two terms separately - `honor_obligation_gain` and a new `honor_zero_drift`. `update_honor_gain_monthly_factor()` now stores the clamp result in `honor_zero_drift` instead of keeping it in a local, because a loc string cannot recompute `clamp(±0.25)`. Both new variables are seeded to 0 in `initialize_country_for_sandbox_mode()`.

The four levers and the header blocks together are the whole `sandbox_statecraft` surface; the targeted Rivalry decisions and `Press Casus Belli` belong to ticket 05.

## Out of scope for this iteration

- Honor for subjects toward their overlord (a puppet leaving its overlord's faction is not a betrayal).
- Attributing a cancelled non-aggression pact to the side that cancelled it (the game does not expose it; see "Withdrawing a guarantee without war").
- Historical-mode behaviour: everything here is sandbox-only.

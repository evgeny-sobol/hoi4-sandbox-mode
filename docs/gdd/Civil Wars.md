# Civil wars

A civil war is the most expensive way a country can change its politics: it splits the tag, burns divisions, and pulls neighbours in. In a randomised sandbox world a few of these are flavour. A dozen at once is noise - the player cannot tell a story in a map that is already on fire.

This document is about **how often** the AI starts one and **how major powers react** when one runs. It does not redesign vanilla civil-war content (Spanish Civil War, Cedillo, Vaps, second Finnish war). Those scripts stay. Sandbox only changes whether the AI walks into them, whether the AI is allowed to start another while one is already burning, and which side major powers back.

Civil wars are **not**:
- Honor. Starting a civil war does not cost Honor; Honor is about promises to *other* countries (`docs/gdd/Honor System.md`).
- Tyranny as a value. A purge or a coup may raise Tyranny; the civil war itself is a method, not a Tyranny source (`docs/gdd/Tyranny System.md`). Unconstitutional focuses that happen to start a war still use the existing tyranny tilt.
- A substitute for the revolution events `political.21/22/23`. Those already have an AI-only peaceful referendum; do not touch them here.

Sandbox-only: every rule below runs under `is_sandbox_mode_on()`. Historical mode is unchanged.

## Why this is needed

`$ai_sandbox_modifier()` (`docs/gdd/National Focuses.md`) sets every focus to weight 40 and historical AI plans are aborted. Political roots that vanilla AI almost never takes - `USA_america_first`, Baltic "break the silence" / Vaps, Norwegian fascist and communist openers - now compete with industry. Party-popularity factors then pull those roots. By 1936-37 several AIs complete the focus that actually fires `start_civil_war` in the same window.

The first pass zeroed `ai_will_do` on ignition **focuses** once three distinct `original_tag`s were at war. That did not stop the pile-up. Observed sandbox observer game (v0.1.1, `historical=0`, through Feb 1938): `cw` reached **8**. After `cap=1` / `ignition_base=0` the extra wars were still `cw_declare` from rebels (AST, GRE, then MEX, LIT, PER, POL, ITA) - missions, MTTH/plot events, BoP, `on_daily` - not tagged focuses (`cw_ignition` never fired). The counter was honest; the fuse was not on a focus.

Spain is the scripted 1936 war: it is exempt from the cap and cooldown and fires on its vanilla schedule (ADR-0012), and it takes no slot (ADR-0015). The others are alt-history fuses that vanilla fires without asking the focus AI.

What does **not** cause this pile-up (leave it alone in this iteration):
- Generic `prepare_for_*_civil_war` decisions: `ai_will_do = 0`.
- Revolution events `political.21/22/23`: AI picks the hidden referendum.
- Spy coup operations (`00_operations.txt`).

## Design goals

1. At most one event/mission civil war runs for the AI at a time. A focus ignition or the Spanish Civil War may run beside it, so the map can still show two or more wars; a new event/mission ignition waits until the slot frees and its cooldown ends. A protracted civil war (12 months in the slot) frees the slot without ending, so one stalled war cannot hold the optional ones back for years (ADR-0016).
2. A civil-war focus is a rare political beat, not a peer of "build civilian factories". The AI may still take it, especially a high-Tyranny ruler on an ideological branch.
3. Weight the **root** of a civil-war branch, not only the last focus. The cooldown, not the root weight, now stops the AI from detonating the moment a slot frees.
4. Do not cancel or rewrite vanilla `start_civil_war` payloads (states, ideology, OOBs, character splits). The cap applies to *new* AI-started wars from **any** script that lights the fuse - focus, event, mission, decision, BoP range, `on_action`. Wars already running continue.
5. Player-started wars are unrestricted. Cap and the 0.25 factor are AI-only (`ai_will_do` / `ai_chance` / `is_ai = yes` on the overlay). A human Spain still gets 1936; a human Mexico still gets Cedillo if they let the mission expire.

## Model

### Active-war counter

Country-agnostic global `sandbox_civil_war_count`: number of **distinct `original_tag`** that are currently in a civil war (a fought engine war, see "A civil war counts only while it is fought", or the war the mod marks, below; `sandbox_in_civil_war`), without `SPR` (the Spanish Civil War takes no slot, ADR-0015) and without a protracted civil war (see "Protracted civil war", ADR-0016).

Both sides of one engine civil war share an `original_tag` (a Baltic government and its rebel). Counting tags, not countries, means one war is 1, not 2-4. The sides of the war against the USA do not: CSA and USA are static tags, and the counter folds them into one entry itself (see "The civil war the mod marks" below).

**Exception: a war made by `add_civil_war_target`.** The effect turns an ordinary war into a civil war: the engine documentation says it "adds a country as a civil war target (added to both sides)", and `has_civil_war` is true for a participant "as revolter or target". Between two countries with different original tags such a war takes two slots. Vanilla calls the effect only for Spain and Romania, where every side has one original tag, so no vanilla war does this; the Road to 56 has three such pairs (the same section of `_sandbox-r56`).

The cap reads only `sandbox_civil_war_count >= 1`, and the cooldown rolls when the count reaches 0, so event and mission gating is the same as for one war. What differs:

- `cw_count` and `cw=` read 2, and each side has its own 12-month clock.
- Backing treats the two sides as one war (ADR-0018, "Backing across a pair of static sides" below, for the pairs the mod lists); before that rule `cw_support` printed `rival=0` and a major matching both sides backed both.
- The log may have no `cw_declare` and no `cw_end` for it: `cw_declare` needs both sides to read `has_civil_war` in `on_declare_war`, and `cw_end` comes only from `on_civil_war_end`.

Rebuild every `on_weekly` (and on `on_civil_war_end` so a slot frees without waiting a week). Also rebuild on `on_declare_war` when **both** ROOT and FROM have `has_civil_war` (so a new slot is visible the same day, without treating Italy intervening in Spain as a new civil war):

```
sandbox_civil_war_count = 0
seen[] cleared
every_country:
  if sandbox_in_civil_war and original_tag != SPR and not the CSA of the marked war:
    t = original_tag
    if t not in seen[]:
      start month of t = now, if t has none yet
      if t has occupied the slot for less than 12 months:
        seen[].add(t)
        sandbox_civil_war_count += 1
      else if t is newly protracted:
        log cw_protracted for t
clear the start month of every t that no longer has a civil war
```

**Cap: 1.** Scripted trigger `sandbox_civil_war_cap_reached`: `is_sandbox_mode_on()` and `sandbox_civil_war_count >= 1`.

While the cap is reached, the AI must not start another event/mission civil war. Wars already running continue. The player may still ignite another. A **focus ignition** is exempt (see "Focus exemption").

AI-blocked helper (events, missions, on_actions, BoP - anything that is not `ai_will_do`):

```
sandbox_civil_war_ai_blocked:
  is_ai = yes
  OR:
    sandbox_civil_war_cap_reached()
    sandbox_civil_war_cooldown_active()
```

`sandbox_civil_war_cap_reached` already requires sandbox mode. Do not fold `is_ai` into the cap trigger: aiview should still show the cap as a country-level fact.

### A civil war counts only while it is fought

`has_civil_war` alone does not show that a war runs. A civil-war target can outlive its war: PAL kept `civil_war_target="ISR"` through its annexation and release, and read `has_civil_war` at peace (Rt56 save of 1941-01-01). So `sandbox_in_engine_civil_war` asks for both:

- `has_civil_war`, and
- an enemy that is another side of the war (`sandbox_cw_other_side`): a country of the same original tag, two rebel tags included, or the listed partner of a pair (ADR-0018).

The engine does not show a new war inside `on_declare_war`, so that hook lists the two sides in the temp array `sandbox_cw_new_sides[]` and the recount takes them from there. A side with several opponents stays in the war until the last is gone. A side at war only with unrelated countries is not in a civil war. A pair that is not on the list is not counted and not backed. In vanilla and the Road to 56, the only `add_civil_war_target` calls between different original tags are the three pairs on the Rt56 list; the others join sides of GER, ROM and Spain.

The mod's own fuses and the game scripts they guard still read `has_civil_war`.

### The civil war the mod marks

The uprising against a left-leaning USA (`mtg_usa_civil_war_fascists.*`) is a civil war, but `.21` only runs `declare_war_on`, so neither side reads `has_civil_war`. The mod marks it itself (ADR-0019). USB, the neutral bloc of the same chain, is no side of it.

- **Mark**: the global flag `sandbox_usa_civil_war`, set by `sandbox_marked_civil_war_start()` after the declaration in `.21`. A side is the USA or the CSA while the flag is set and the two are at war (`sandbox_in_marked_civil_war`). A human who switched to CSA in `.20` changes nothing.
- **End**: every recount first removes the flag for good when the two are at peace or one is gone (`sandbox_marked_civil_war_prune`). A recount runs weekly, and at once from `on_annex`, `on_capitulation` and `on_peaceconference_ended`. A later war between USA and CSA, or a CSA made by a peace deal, is not counted.
- **One question**: every mod rule asks `sandbox_in_civil_war` (a fought engine war or the mark): the counter, backing eligibility and pick, the prune, the monthly grant, the arc derail and target status, the join scorer. Reads that guard a game script (the ITA, ETH, SOV, GRE, PER and EST fuses, the Soviet focus overlays) stay on `has_civil_war`.
- **Counter**: one entry under the USA and one slot. The protracted rule and the cooldown apply unchanged.
- **Cap**: `.20` waits for the AI while the slot is held or the cooldown runs, when `.2` came from `.1` option b or from `.32`. It logs `cw_defer` and tries again in 7 days; nothing is split off meanwhile (`sandbox_usa_uprising_20`). When `USA_full_desegregation` or `USA_union_representation_act` called `.2` directly it is a focus ignition, exempt: the focus sets `sandbox_usa_uprising_focus`. A human is never held back.
- **Backing**: the other side is the rival. A major that matches both sides backs the USA; the CSA is not offered to it. One side per war. A major at war with the side it matches does not take it, and at war with the USA does not pass to the CSA when it matches both. The USA and the CSA take no side in any civil war while this one runs.
- **Arc 12** (`communist_america`) derails after 18 months of civil war (`gate.civil_war_max_months`).

Known gaps:

- The count rises at `.21`, three days after `.20`. A fuse that fires in those days still finds the slot free.
- A peace and a new war between the two inside one week, with none of the hooks above, keeps the mark.
- A save in which `.2` already ran from a focus before this rule has no focus flag, so its `.20` is held like an event route.
- A save in which the war is already running has no mark, and the war stays uncounted.
- A war of this kind made by another script has to be found and added by hand.

### Focus exemption

A war that starts from a national-focus completion reward, directly or through a script the focus always calls, is a **focus ignition**. It is exempt from both the cap and the cooldown: the AI chose that branch on purpose, and the observed pile-up came from event/mission fuses, not focuses. A running focus ignition still counts in `sandbox_civil_war_count`, so it occupies the slot and blocks event/mission ignitions until it becomes a protracted civil war (ADR-0016). Do not add a cap modifier to an ignition focus's `ai_will_do`; keep `$ai_civil_war_ignition_modifier()` (0.25) alone. No origin is recorded: the exemption lives at the ignition site, not in the counter.

### Spanish Civil War exemption

The Spanish Civil War is exempt from the cap and the cooldown (ADR-0012), whichever route starts it: no-LaR `spain.1` / `spain.10`; with LaR, `lar_spain.2` from the military-plot missions `SPA_military_plot_nationalists` / `SPR_military_plot_republicans`, from `SPR_disband_the_army_mission` or from the `SPR_disband_the_army` focus. It is the scripted 1936 anchor that the late-1930s content reacts to, not an alt-history fuse, so the AI never holds it back. It takes no slot either (ADR-0015): `update_sandbox_civil_war_count()` skips every country whose `original_tag` is `SPR`, which covers both sides, every rebel tag (`SPA` to `SPD` are aliases of it) and a later civil war in Spain, run by the AI or a human. So one AI event/mission war may run beside it, and its end rolls no cooldown. Majors still back its sides. The overlays on `spain.1` / `spain.10` / `lar_spain.2` only log `cw_event`; nothing delays the plot missions, and there is no `cw_defer spain`. In `game.log`, `cw_event` is the start marker: the count does not move, so no `cw_count` line follows, and the first outbreak may write no `cw_declare` either. The `cw_declare` of a later side and `cw_end` carry the same number on both sides of the arrow.

### Live-arc exemption

A civil war that the live arc cannot advance without is exempt from the cap and the cooldown, only while that arc is live and the country is its driving aggressor. It still counts in `sandbox_civil_war_count` until it becomes a protracted civil war. No arc of this mod needs it today: the war of arc 17 (`romanov_russia`) starts from a focus, and vanilla opens the daily Soviet roll to a human only. `sandbox_arc_requires_soviet_war()` exists here because the shared Soviet retry calls it by name; `_sandbox-r56` is where the rule bites (its ADR-0014).

### Protracted civil war

A civil war that has occupied the slot for 12 months is a **protracted civil war** and no longer counts in `sandbox_civil_war_count` (ADR-0016). The war runs on; only the slot frees.

- Every counted war is covered, whatever started it: a focus ignition, an event/mission ignition, a war the live arc requires, a war a human runs. Spain is never counted (ADR-0015).
- The clock is per `original_tag`. It starts at the first recount that sees the war (up to a week after it breaks out) and is cleared when that tag no longer has a civil war, so a later war of the same country gets its own 12 months.
- 12 months is hard-coded. It is not a game rule and does not follow an arc's `civil_war_max_months`: that limit decides when the arc derails, not when the slot frees.
- If the count drops to 0 this way, the cooldown is rolled as for a war that ends.
- The war still gets civil-war backing, and the arc derail keeps its own month count.
- A save loaded while a war runs: that war has no start month yet, so it gets a full 12 months from the first recount after loading.
- The cost: in a long session several protracted wars can run side by side, about one more per year plus the cooldown. Accepted.

### Cooldown

After a capped civil war ends, the slot is not free at once. A global `sandbox_civil_war_cooldown` holds the months left: it is set to `randi(0, 12)` at session start and every time `sandbox_civil_war_count` drops to 0 (a war ended or became protracted), and decremented once a month. `sandbox_civil_war_cooldown_active` is `sandbox_civil_war_cooldown > 0`. The cooldown gates event/mission and decision ignitions; a focus ignition, the Spanish Civil War and a war the live arc requires ignore it. Spain is not counted, so the end of its war rolls no cooldown, and the end of the last counted war rolls one even while Spain fights on.

### Civil-war backing

For every ongoing civil war, each eligible AI major power backs at most one side, its **kin side**. Eligibility is `sandbox_cw_backer_eligible` (`is_major = yes`, `is_ai = yes`, `not sandbox_in_civil_war()`, `$has_stability(0.2)`). `sandbox_cw_kin_candidate` picks the side among those whose ruling government group matches the major's own (ADR-0017):

- **One side of the war matches**: that side.
- **Two or more match**: the **legitimate government**, the side whose tag is the war's original tag. When it is not among the matching sides, the major backs no side of that war.

The sides of one war share an original tag, so the legitimate government is the one side that is not a dynamic country (`is_dynamic_country = no`; dynamic tags are `D01`-`D50`, the civil-war breakaways). A war whose original government is gone, for example one inside a country that earlier rebels took over, has no legitimate government: two or more matching sides there mean no backing.

The picked side must also not be at war with the major; a matching legitimate government at war with the major does not pass the backing to a rebel. And the major must hold no side of that war yet.

#### Backing across a pair of static sides

Some wars are made between two static tags with `add_civil_war_target`, so their sides have different original tags and neither is a legitimate government (ADR-0018). Each mod lists its pairs in `sandbox_cw_pair_partner` (`common/scripted_triggers/99_sandbox_scenario_triggers.hsl`, a per-mod file that `sync_core.py` does not overwrite; THIS = the other side, PREV = the side asked about). Vanilla defines it as `always(no)`: no vanilla war is made between two static tags that read `has_civil_war()`. For a listed side:

- It is not offered when its partner rules the major's government group, or when the major's ledger holds the partner. A major that matches both sides backs neither, the same outcome as a war with no legitimate government.
- Its rival side is its partner. The walks by original tag run after it and override it, so a war with dynamic sides keeps its rival.

The list is exact, with no false positives, and it is a list: a pair that is not on it is not seen as a civil war (not counted, not backed) until someone adds it. A major that matches both sides of EGY / SUD or VEN / VCW backs neither, so the real government gets no backing from it. The counter, the cap, the cooldown and the `cw_declare` / `cw_end` lines are not part of the rule. A backing taken before it keeps until its war ends.

The sweep (`sandbox_cw_backing_sweep()`) runs weekly in the host country (`docs/gdd/Scenarios.md` "Monthly host chain"), fans out to every eligible major, and each major runs its own pass (`sandbox_cw_backing_for_major()`).

The choice is **frozen: only a war end drops it.** There is no ongoing check that the side still matches the backer's government. A backer that changes its own government mid-war re-evaluates on `on_government_change` (`sandbox_cw_backing_on_gov_change()`), which runs the same pass in strict mode: it drops any kin side it no longer matches, logging `cw_withdraw`, and runs the same pick again without waiting for the weekly sweep. Nothing else re-evaluates: a side that changes its government mid-war neither moves a backing nor adds a second one.

Per backed war, from the major's scope:

- **Opinion**: `cw_back_kin` (+20 in vanilla, +40 in Rt56) toward the kin side, and `cw_back_rival` (-20 in vanilla, -40 in Rt56) toward the **rival side**: a side of the same war that is at war with the kin side, one of another government group when there is such a side (found by walking `every_country_with_original_tag`, and for a listed side its pair partner first). The ledger is per major: `cw_back_kin[]` / `cw_back_rival[]` hold the two sides of each backed war, index-aligned, with `0` in `cw_back_rival[]` when no side of the war fights the kin side; `cw_support` then prints `rival=0`.
- **Access and AI pressure**: `give_military_access` to the kin side, `send_lend_lease_desire` (`value = 200`), and `send_volunteers_desire` (`value = 200` when the backer is fascist or communist).
- **Material aid**: `sandbox_cw_backing_monthly()` sends `infantry_equipment` monthly to each backed kin side, `clamp(5 * num_of_military_factories, 100, 2000)` with a floor of 100 when the backer has no military factories. It runs monthly in the host country, so the grant repeats while the war runs and stops once the prune drops the ended war.
- **Lifecycle**: backing is logged once per (backer, war) as `cw_support`, and a war the pick skips writes no line; the weekly sweep is the prune and drops a backing (with everything it gave, see "What ends with a backing") once the kin side is no longer in a civil war (`sandbox_in_civil_war`).

Gaps to know about: an ally-of-the-war check exists only in the sense above (backer vs the kin side); and a backer that is at war with the *rival* side is unaffected, since the shield reads the kin side.

#### Lifecycle of a backing for an ineligible AI country

Eligibility gates taking a new side and the monthly equipment, not the upkeep of the ledger. An AI country that holds a ledger and fails `sandbox_cw_backer_eligible` (no longer a major, a civil war of its own, or stability below 20%) runs the prune alone. `sandbox_cw_prune_only_backer` (ledger not empty, not eligible) selects it, and selects a human backer too; the ledger is tested first.

| Pass              | Eligible AI                   | Ineligible AI with a ledger |
|-------------------|-------------------------------|-----------------------------|
| Weekly sweep      | prune (not strict), then take | prune (not strict)          |
| Government change | prune (strict), then take     | prune (strict)              |
| Monthly equipment | sent for each live backing    | none                        |

- A war's end drops the entry at the next weekly sweep, with everything the backing gave.
- A government change drops a kin side the country no longer matches, with `cw_withdraw`. It is strict while the country is still ineligible, because the later weekly sweep is not strict.
- A live, matching backing stays in the ledger. Once the country is eligible again it receives the monthly equipment for it.

Not covered:

- An annexed country is in no walk, so its ledger is not pruned while it does not exist. If the tag returns, the next weekly sweep prunes it (not strict).

#### What ends with a backing

A backing ends by the prune (war over, or a government change; eligible or ineligible AI, or human) or by `Withdraw Backing`. Both run `sandbox_cw_back_teardown()`, so what the enrolment gave is taken back the same way.

| Given at enrolment                | Taken back                                                                                  |
|-----------------------------------|---------------------------------------------------------------------------------------------|
| `cw_back_kin` / `cw_back_rival`   | removed                                                                                     |
| Military access to the kin side   | only if the backing gave it (`cw_back_gave_access[]`); access already there is left         |
| `send_lend_lease_desire` 200      | always, by adding -200                                                                      |
| `send_volunteers_desire` 200      | only if the backing gave it (`cw_back_gave_volunteers[]`), by adding -200                   |

The access given at enrolment is the kin side's access to the backer's territory. It is cancelled from the kin side's scope, `diplomatic_relation` naming the backer: run from the backer's scope, the cancel does nothing (Rt56 save of 1941-01-22).

The current government is not consulted: a backer that stopped being fascist or communist still loses the volunteer strategy it was given.

Two rules are the user's choices (2026-12-22):

- **A kin side that no longer exists: nothing is reversed for it, and its records are dropped.** The rival's opinion modifier is still removed if the rival exists. No source says whether the engine keeps a strategy aimed at an annexed country. If it does, the +200 stays on a returning or reused tag, a new backing stacks to 400, and access that survived is read as someone else's and never removed. A backed side that loses its war is normally annexed, so this is a common path.
- **A backing from a save older than the records: the opinions and lend-lease are taken back, access and volunteers are not.** They linger, and a new backing of the same side stacks the volunteer strategy to 400.

**A kin side that loses to rebels.** The records are erased by the value stored for the side, so none stays for it. The rest of the teardown follows what the stored reference opens. Inferred from saves and from the treaty lists (see "Obligations ended by a rebel victory" in the Honor System), not from a source: it opens the winner, although the stored value does not change. The teardown then adds `send_lend_lease_desire` -200 towards the winner, takes no access from it and does not cancel a volunteer strategy. Whether the engine moves the old +200 strategies to the winner is not known.

#### Human backing (Statecraft, issue 06)

The auto-enrol above is **AI only**. A human major takes two decisions in the
`sandbox_statecraft` panel instead; once enrolled, its backing is maintained by
exactly the same passes.

- `Back Kin Side` (25 PP) is a targeted decision over `cw_kin_candidates[]`:
  every country `sandbox_cw_kin_candidate` passes for the human, the same pick the
  AI makes: at most one side per war, and none for a war already backed. The
  pool is rebuilt in the human's own scope on the weekly tick,
  on a civil-war `on_declare_war` and on `on_civil_war_end` (vanilla has no
  `on_civil_war_start`), and once at startup. `available` is
  `sandbox_cw_human_backer_eligible` (`is_ai = no`, `is_major = yes`, not in a civil war,
  `$has_stability(0.2)`); `target_trigger` re-runs `sandbox_cw_kin_candidate` per
  element, so a side that leaves the war drops out of the menu between rebuilds.
- `Withdraw Backing` (0 PP) is a targeted decision over `cw_back_kin[]`, gated by
  `sandbox_cw_human_backer` (`is_ai = no`, `cw_back_kin[] != null`). Free on
  purpose: aid the player cannot afford to stop is a trap, not a lever.

Both completions call the same helpers the AI path uses - `sandbox_cw_back_enrol()`
(side scope, PREV = backer) and `sandbox_cw_back_withdraw()` (backer scope,
FROM = side) - so opinion, military access, AI pressure, the rival-side pairing
and the `cw_support` / `cw_withdraw` lines are identical, with `ai=0` on a human
backer. There is no second copy of that logic to drift.

Maintenance, unchanged from the AI rules except that nothing enrols for a human:

- **Monthly equipment**: `sandbox_cw_backing_monthly()` grants to
  `sandbox_cw_human_backer` as well as to `sandbox_cw_backer_eligible`, so a
  human's stockpile feeds the war it chose at the same rate.
- **Weekly prune**: `sandbox_cw_backing_sweep()` runs `sandbox_cw_backing_prune()`
  (not the enrol half) for every human backer (`sandbox_cw_prune_only_backer`), so an ended war and its two
  opinion modifiers are dropped the same week.
- **Government change**: `sandbox_cw_backing_on_gov_change()` prunes strictly for
  a human backer - a kin side that no longer matches the new government is
  dropped with `cw_withdraw` - and enrols nothing. The human re-picks from the
  panel if they want the new kin side.

`sandbox_cw_human_backer` is deliberately loose: no major test and no stability
floor. It is a maintenance predicate, not an eligibility one - a human who loses
major status still needs the ledger pruned and the withdraw lever visible.

### Civil-war focus (definition)

A focus is a **civil-war ignition** focus if its `completion_reward` (or a scripted effect / event it always calls) can `start_civil_war` for ROOT.

A focus is a **civil-war root** if it is the first mutually exclusive pick that commits the tree to a branch whose later ignition focus is the normal outcome (not a rare random_list). Examples: `USA_america_first`, `USA_union_representation_act`, `FIN_the_second_finnish_civil_war`, `BALTIC_overthrow_the_government`, `EST_march_on_talinn`'s exclusive opener toward the Vaps, the Norwegian fascist / communist / "democratic to civil war" openers.

A focus that merely *reacts* to someone else's war (`SPR_lessons_from_the_civil_war`, intervention, volunteers) is neither. Do not tag it.

### Event and mission ignition (definition)

An **event/mission ignition** is any vanilla script **outside** a national-focus `completion_reward` that can `start_civil_war` for ROOT (or for FROM / a scripted target) and thereby occupy a new `original_tag` slot.

Surfaces:
- Country events with MTTH / `trigger` (no-LaR `spain.1` / `spain.10` are this kind, but exempt: see "Spanish Civil War exemption").
- `is_triggered_only` events whose `immediate` or only option always starts the war (`mexico.1`, `PER_revolution_events.1`).
- Events with an AI-chosen civil-war option (`election.11.b` / `election.12.b`, some GRE/BFTB options).
- Decision `complete_effect` / mission `timeout_effect` / `complete_effect` (Cedillo, Polish peasant strike, AST veterans).
- `on_action` / `on_daily_TAG` (`on_daily_AST` veterans revolt).
- BoP `on_activate` that fires a civil-war event (ITA grand council total-control range -> `BBA_italy_civil_war.1`).

Not ignition (do not overlay):
- Intervention, volunteers, "lessons from the Spanish Civil War".
- Character/OOB follow-ups that run **after** `has_civil_war` is already true.
- `political.21/22/23` (AI civil-war options already have `ai_chance = 0`).

Spain's 1936 war is an event/mission ignition by surface (no-LaR: `spain.1`; LaR: election `lar_spain.1` then military-plot **missions**), but it is **exempt** from the cap and cooldown (ADR-0012, "Spanish Civil War exemption"). It fires as vanilla for the AI and a human alike, and it takes no slot once the war starts (ADR-0015).

A war started **by another tag** (ENG decision lighting AST, LIT event lighting POL) is still an ignition for the **target**'s `original_tag`. Gate the AI actor. The player taking that decision is unrestricted.

## AI weighting (focuses)

Macros in `common/macros.hml`, patterns in `docs/gdd/National Focuses.md`. Unchanged from the first pass.

**Ignition** (`$ai_civil_war_ignition_modifier()`), next to `$ai_sandbox_modifier()`:

```
macro ai_civil_war_ignition_modifier():
  factor(0.25)
  is_sandbox_mode_on()
```

No cap modifier sits on the ignition focus: a focus ignition is exempt from the cap and cooldown ("Focus exemption"). The weight is only:

```
      +modifier:
        $ai_civil_war_ignition_modifier()
```

`factor(0.25)` applies even with an empty map: civil war is uncommon, not "only when the cap is hit". Combined with party/Tyranny factors the ignition focus is still takeable for a fascist/communist despot on an empty cap.

**Root** (`$ai_civil_war_root_modifier()`): same 0.25, **no cap**. Neither root nor ignition is capped now: a focus ignition is exempt, so a branch the AI committed to can always fire. The cap and cooldown stop event/mission ignitions only.

Tyranny: ignition focuses that are also unconstitutional already have `$ai_high_tyranny_tilt()` / fork macros. Keep those. Do not add a second tyranny factor on the same block.

## Event and mission overlays

Do **not** wrap `start_civil_war` in a generic scripted effect: the payload (ideology, size, states, characters) is different at every call site. Overlay around the call. Delay; do not delete the fuse.

`is_triggered_only` events and mission timeouts often set "already revolted" flags in `immediate` **before** `start_civil_war`. If you skip the war after those flags, the revolt is eaten forever. Gate **before** the flag, or restart the mission / re-fire the event without setting the flag.

### Pattern A - MTTH / daily trigger

The event re-evaluates every day. Add `NOT sandbox_civil_war_ai_blocked()` to `trigger` (or an equivalent `OR = { is_ai = no NOT cap }`). When the cap frees, vanilla MTTH continues. A failed trigger cannot log: a weekly `cw_defer` line from `sandbox_log_waiting_cw_fuses()` (`on_daily_AST`) or from a retry helper is what proves the AI is waiting. When the event actually fires, `cw_event <event id>`.

Spain used to be this pattern's example (`spain.1` / `spain.10`, plus the LaR military-plot missions). Since ADR-0012 its overlays only log `cw_event`.

### Pattern B - AI-choice option (elections, some country events)

On the option that calls `start_civil_war`:

```
ai_chance:
  +modifier:
    factor(0)
    sandbox_civil_war_ai_blocked()
```

The peaceful / other option stays. Player still sees both. If **every** option starts a war (ITA `BBA_italy_civil_war.1`), this pattern cannot save it - use C at the **caller** (BoP `on_activate`, focus, mission). `ai_chance = 0` cannot log a skip; the civil-war option logs `cw_event` when taken.

### Pattern C - Forced fuse (immediate, timeout, on_daily, BoP)

```
if:
  sandbox_civil_war_ai_blocked()
  # defer: activate_mission again, or country_event = { id = X days = 7 }, or skip this on_daily tick
  log("#sandbox ... cw_defer ...")
else:
  # vanilla start_civil_war / country_event unchanged
```

For `on_daily_AST` veterans: add `NOT sandbox_civil_war_ai_blocked()` to the existing `if` limit. Next day, if stability is still low and a slot is free, it fires. Do not clear `AST_veterans_revolt_active` on a deferred tick.

For ITA BoP: do not fire `BBA_italy_civil_war.1` while blocked; check again when the range is still active and the cap frees (weekly / next `on_activate` if the range re-triggers; if it does not, a short hidden event on `on_weekly` while the range is active).

### Pattern D - Decisions the AI can take

Same as focuses: `ai_will_do` `factor(0)` via `$ai_civil_war_decision_cap()`, which fires when `sandbox_civil_war_cap_reached()` OR `sandbox_civil_war_cooldown_active()` (the cooldown gates decision ignitions too). `available` unchanged (player). Includes ENG decisions that `start_civil_war` on a dominion.

## Coverage

### Focuses (first pass, keep)

Tag every vanilla focus whose reward contains `start_civil_war` (or `effect_tooltip` of one that the actual reward then runs). Known list in `common/national_focus/*.txt` as of 1.19:

- Direct `start_civil_war` in the focus: `AFG_the_faqirs_revolt`, `AFG_return_of_the_emir`, `AFG_parliamentary_democracy`, `AFG_socialist_coup`, `ARG_viva_la_revolucion`, `BALTIC_overthrow_the_government`, `BALTIC_arm_baltic_reds`, `BRA_ban_political_parties`, `BRA_launch_the_revolution`, `BUL_overthrow_the_tsar`, `BUL_abolish_the_monarchy`, `BUL_depose_the_tsar`, `CHL_avenge_the_pacification_of_araucania`, `COG_strike_while_the_rion_is_hot`, `COG_uniao_dos_povos_do_norte_de_angola`, `CZE_kohler_faction`, `DEN_seize_power`, `DEN_ask_for_support`, `EST_march_on_talinn`, `FIN_the_second_finnish_civil_war`, `FIN_a_fascist_regime`, `FRA_destroy_the_counter_revolution`, `wuw_HUN_reviving_the_spirit_of_1848`, `RAJ_give_me_blood_and_i_will_grant_you_freedom`, `RAJ_indian_peoples_army`, `RAJ_indian_national_army`, `IRQ_kurdish_revolt`, `JAP_cast_the_die`, `JAP_pre_emptive_coup`, `PER_strengthen_iranian_parliament`, `PER_force_abdication`, `PER_iranian_socialist_revolution`, `PER_march_on_saadabad`, `POR_reorganization_of_the_communist_party`, `lar_portugal_iberian_workers_united`, `POR_allow_free_elections`, `POR_ditadura_militar`, `POR_restoration_of_the_monarchy`, `SIA_the_kings_gambit`, `SIA_and_spring_the_trap`, `SIA_unseat_the_government`, `SAF_support_the_german_coup`, `AAT_Sweden_nationalists`, `TUR_restack_the_officer_corps`.

- Event / scripted-effect ignition **from a focus**: tag **root + ignition** on NOR / EST / LAT / LIT / POL / USA / MEX. A focus ignition is exempt from the cap, so the overlay must not block the event/mission the focus fires. Un-overlay the events reachable only from an ignition focus (`PER_revolution_events.1` in both mods; r56 `lithuania.16`, `portugal.44` / `portugal.45`; the vanilla NSB war-starters `.001` / `.003` / `fascist.001`). Where a non-focus fuse shares the event (the r56 NSB war-starters, which `on_daily_SOV` reaches through `NSB_soviet_civil_war_common.003`), keep the overlay and let the completed ignition focus pass it: the focus ignition is exempt, the daily roll waits. The r56 USA focuses that fire `mtg_usa_civil_war_*` are untagged; tag them with `$ai_civil_war_ignition_modifier()`.

Do not tag intervention / "lessons from the Spanish Civil War" / volunteer focuses.

### Events, missions, decisions, on_actions (this pass)

Walk vanilla `start_civil_war` outside `common/national_focus/`. Overlay every ignition. Known holes from the v0.1.1 playtest, plus the same-family scripts:

- **Spain**: exempt (ADR-0012) and not counted (ADR-0015). `spain.1` / `spain.10` / `lar_spain.2` carry only the `cw_event` log; no plot mission is delayed.
- **Mexico**: `MEX_mission_cedillos_rebellion` timeout -> `mexico.1`; Cristiada / second-revolution missions -> `mexico.28` / `mexico.30`.
- **Australia**: `on_daily_AST` veterans revolt; `AST_veterans_revolt` mission timeout; TAOG paths that call `AST_instigate_civil_war_in_target` on AST itself.
- **Greece**: BFTB events that `start_civil_war` (`bftb_greece.105` via `bftb_greece.100` else_if + weekly retry, `.218` from `.207.b` Pattern B - not the "start a war in Turkey" options unless TUR is the target slot).
- **Poland**: sanation decisions (`POL.txt` -> `POL_sanation_left_opposition_up` / `POL_sanation_right_opposition_up`, Pattern D), `NSB_poland_monarchist_events.5` (Pattern B), and the peasant-strike timeout (Pattern C). The sanation path was the prime ungated hole; the peasant strike was gated only at `activation`.
- **Baltic**: LIT/LAT/EST decisions and NSB events that start a war in ROOT (and LIT events that start one in POL - gate the actor, count the target). `EST_vaps_down_effect` (same pattern as Iron Wolf). `EST_events.7` trigger + weekly retry (`sandbox_retry_est_civil_war_fuse`). `LAT_events.8` (both options war; mission `available` + event trigger). `LIT_events.10` / `EST_events.9` Pattern B. The mission delay covers `EST_vaps_uprising`, `EST_stomp_the_vaps`, `EST_vaps_crackdown` (non-historical AI with Vaps at idea 3/4 starts the war on timeout), `LAT_perkonkrust_uprising`, `LIT_iron_wolf_partisans` and `BALTIC_belarus_uprising`.
- **Persia**: `PER_revolution_events.1` (event trigger + weekly retry, `sandbox_retry_per_civil_war_fuse`) and ignition on `PER_revive_old_ways`; `PER_civil_war_imminent` mission delay.
- **Italy**: BoP `ITA_grand_council_total_control_range` -> `BBA_italy_civil_war.1` (event trigger + weekly retry). Overlays use `sandbox_civil_war_ai_allowed()` (`= yes`), not `scripted_trigger = no`.
- **Ethiopia**: BoP total-control ranges -> `BBA_ethiopia_balance_of_power_events.01`; weekly retry while the range is still live.
- **Siam**: `siam.8` (Songsuradet, delayed from `siam.7`); `SIA_war_fervor_coup` mission; the khana-ratsadon coup missions `SIA_khana_ratsadon_military_coup_mission` / `SIA_khana_ratsadon_civilian_coup_mission` (activation gate + mission delay). `SIA_war_fervor_coup_dummy` has no caller in vanilla and is unreachable.
- **The remaining ids in the shared delay loop** (Mexico is covered above): the four `ENG_support_imperialist_coup_in_{canada,south_africa,australia,new_zealand}_mission_1`, `GRE_civil_war_imminent` plus `_1`..`_4`, `HUN_the_incoming_fascist_civil_war_mission`, `GUAY_military_coup_mission`, `CHL_nacista_coup_attempt`, `ARG_military_coup_attempt`, and the two `RAJ_communist_unions_promised_*_mission` ids. The list lives in `sandbox_delay_capped_cw_missions()` in core plus the per-mod tail; `MEX_mission_second_cristiada` and `MEX_mission_second_revolution` are there too, beside the Cedillo mission.
- **Soviets**: ignition focuses `SOV_left_opposition_coup` / `SOV_coup_detat` / `SOV_the_hands_do`, plus the events they queue.
- **Lithuania**: `LIT_iron_wolf_partisans` / `LIT_iron_wolf_down_effect` (Iron Wolf idea tick at bad_4). `EST_vaps_down_effect` is the same family.
- **Elections**: `election.11.b` / `election.12.b` - Pattern B.
- **UK/dominions**: ENG decisions that `start_civil_war` on CAN/SAF/AST/NZL.
- **Stability crises**: `common/decisions/stability_war_support.txt` missions - Pattern C. The v0.2 playtest showed they cluster, so they are now under the cap. The ids the weekly delay loop actually holds are `draft_dodging_mission`, `strikes_mission`, `mutiny_mission`, `demob_economic_mission` and `demob_manpower_mission` (the GDD previously named the missions without their `_mission` suffix).
- **Decisions**: the CHL / BUL / GUAY / HUN / USA / RAJ_GOE / SWE / BALTIC decisions that `start_civil_war` - each AI path verified and gated (Pattern D). CHL / BUL / SWE now have overlays; GUAY / HUN / RAJ_GOE go through the mission delay; USA / BALTIC were already gated. CHL also has the `CHL_nacista_coup_attempt` mission (978-day timeout -> `CHL_political_events.14`) - Pattern A + C. The `ignite_the_*_civil_war` decisions are player-only (`ai_will_do factor = 0`).
- **Uprising against the USA**: `mtg_usa_civil_war_fascists.20` (Pattern C, event routes only). `USA_full_desegregation` and `USA_union_representation_act` log `cw_ignition` and are exempt when they call `.2` themselves. `USA_full_desegregation` has no ignition weight modifier.
- **Spy coups**: `common/operations/00_operations.txt` (`operation_coup_government`) and the LaR_FRA coup can start an AI civil war past the cap. Deliberately left ungated (see Out of scope).
- **Ethiopia (BBA)**: the BoP `.01` event - Pattern A (a Pattern B `ai_chance` gate did not stop the forced option). The fascist `.02` / `.03` / `.04` events only carry `custom_effect_tooltip` tooltips, not a real `start_civil_war`, so they are not gated; `.07` is focus-queued and exempt.
- **Bulgaria (BFTB)**: `bftb_bulgaria_fatherland_front.2` (Pattern A; the weekly `on_weekly_BUL` retry re-fires `BUL_ff_tries_to_stage_a_coup_effect`).
- **Yugoslavia (DOD)**: `DOD_yugoslavia.701.b` (Pattern B; the resist option runs `YUG_start_peters_coup`). `DOD_yugoslavia.1` has no caller in vanilla.
- **Japan (SEA)**: `SEA_japan_popup_events.22` / `.29` are queued only by the Japan focus tree, so they are focus-exempt and left ungated.
- **Focus-queued ignitions**: a focus whose reward queues a civil-war event is a focus ignition (exempt). Log `cw_ignition` on the focus (`$sandbox_log_cw_ignition`) plus the `$ai_civil_war_ignition_modifier()`, so the acceptance run can tell an exempt ignition from a leak. Tagged this pass: `GER_oppose_hitler_ww` (queues `wtt_germany.1`), `ETH_declare_for_italy` (`BBA_ethiopia_fascist_events.07`), `ITA_defy_the_duce` (`BBA_italy_civil_war.300`), `JAP_revoke_the_peace_preservation_law` (`SEA_japan_popup_events.22` / `.29`), `LIT_king_of_poland` (`NSB_poland_monarchist_events.5`), `SPR_portuguese_anarchism` / `SPR_support_french_communists`, `ARG_march_to_la_casa_rosada` / `ARG_joint_military_exercises`, `TUR_democratic_capstone_focus` / `TUR_support_the_golden_square`, `GRE_ally_tito`, `ENG_isolate_the_mediterranean_threat`, `POR_the_empire_of_brazil`, `JAP_ignite_the_korean_peninsula`, `AST_support_indonesian_uprising`. `USA_ally_with_the_silver_shirts` / `USA_voter_registration_act` -> `mtg_usa_civil_war_democrats.20` belongs here too: `.20` is triggered only, only `.2` queues it, and `.2` comes from the two focuses or from `.32`, which needs the flag those focuses set through `.1`. Its overlay only logs `cw_event`. (`CZE_exclude_the_slovaks`, `BEL_adriaan_martens_crisis` / `BEL_snap_election`, `YUG_purchase_foreign` and `MAN_tsr_a_new_dawn_over_manchuria` were checked and are NOT ignitions, so they are not tagged.)
- **Self-rearming / countdown missions**: `POL_sanation_left_irritation` / `POL_sanation_right_irritation` start the war in their `timeout_effect` and re-arm. The Pattern C mission delay alone did not hold (observed POL 1937-09, PER 1937-11), so the `timeout_effect` is replaced (`-timeout_effect:` + `+timeout_effect:`) with a gated version that skips the war while `sandbox_civil_war_ai_allowed()` is false but keeps re-arming. `PER_civil_war_imminent` gets the same `timeout_effect` gate. `BUL_impending_zveno_coup` gets only an activation gate (it auto-activates on `BUL_impending_zveno_coup_flag`); its 236-line `timeout_effect` is not expressible in the overlay DSL, so a cap that fills mid-mission relies on the Pattern C delay alone. The `-name:` removal is a new overlay capability, used only here.
- **Indonesia (TAOG)**: the fuse is the decision `INS_launch_revolution` (Pattern D). Its war is option a of `INS_communist_events.1` in the target country, which logs `cw_event INS_communist_events.1`; option b gives up without a war and logs nothing. The steps before the launch (`INS_instigate_in_country`, militias, propaganda) start no war and stay free. `INS_communist_events.4` is only the notice to the target's overlord and is not gated.
- **Event / idea / on_action families** (Pattern A unless noted, all confirmed not focus-queued): `france.14`, `germany.65` / `germany.73`, the eight `SEA_japan_foreign_policy.*` war events, `wuw_GER_civil_war.6` / `wuw_GER_diplomacy.75` / `wuw_GER_realpolitik.27-29`, `mtg_britain.33` / `.55`, `mtg_netherlands.73`, `mtg_news.58`, `AAT_Sweden_communism.4` / `AAT_Sweden_flashpoints.53`, `AUS_political_events.89`, `ARG_political_events.11`, `tfv_canada.30`, `south_american_news.8`, `GOE_RAJ.46`, `lar_low_stability_civil_war.1` / `.2`, `wtt_germany.31-34`, `britain.23`, `CHL_political_events.83` / `.85`, `ss_recruitment_event.14` / `.26`, `stability.33`, `DOD_yugoslavia.184.a` (Pattern B).
- **Player-only, not gated**: `political_decisions.txt` `ignite_the_*_civil_war` (`ai_will_do factor = 0`), the spy coups (`common/operations`), and the commented-out `soviet.24` / `.36` / `czech.14` sites.
- **Focus-queued, left exempt**: `congo_independence_struggle.15` / `.24`, `SEA_warlords.39` / `.46`, `wtt_germany.28`, `germany.61` / `.66` / `.92`, `SEA_japan_popup_events.38`, `SEA_china_democratic.5`, `denmark_fascist_event.3` (Danish focus -> `.1.b` -> `.3`).
- **Not ignitions, do not overlay**: `political.5` / `.7` (every `start_civil_war` is commented out) and `political.21` / `.22` / `.23` (AI war options already `ai_chance = 0`; the AI takes the referendum).
- **Soviets (NSB)**: the war-starter events are queued only by the SOV ignition focuses, so they are focus-exempt and left ungated.
- **Norway**: `NOR_start_communist_civil_war` / `NOR_fcw_effect_*` are reached only from the focus tree, a debug decision, or player-only paths, so no AI-reachable non-focus fuse remains.
- Pattern B (`ai_chance` 0) blocks on `sandbox_civil_war_ai_blocked()` (cap OR cooldown), not `sandbox_civil_war_cap_reached()` alone, so a cooldown also steers the AI off the war option.

If unsure whether a `random_list` can skip the war, still overlay: the cap only delays the AI, it does not delete the reward.

## Honor, Tyranny, Rivals

No Honor change when a civil war starts. The winner still rolls Honor/Tyranny on `on_civil_war_end` as today.

Rivals: `on_civil_war_end` already re-rolls the winner's personal rival. No extra rule. A civil-war opponent is not auto-added as a rival (they are at war; `$is_rival_of()` already treats that as rivalry for gating).

## Implementation notes

- Counter and `seen[]` live in global scope. `seen[]` is a temp rebuild of the counted tags, not a persistent list of old wars.
- The start months of a protracted civil war (ADR-0016) are the counter's only state: `sandbox_civil_war_wars[]` holds one entry per running war and `sandbox_civil_war_starts[]`, at the same index, the month the war was first seen on `global.sandbox_host_months`, or `-1` once it is protracted and logged. An entry names the static country of the war's original tag, even when only `Dxx` sides are left, because the engine hands an annexed `Dxx` tag to a later war. Each recount moves both arrays into temps and writes back only the wars it still sees, so a tag with no civil war left is cleared without a step of its own. A save without the arrays gives every running war its 12 months from the first recount.
- A side is matched to an entry as `PREV->original_tag(PREV)` inside the entry's scope: the side's original tag against the static country. Written the other way round it may compare with a rebel's own `Dxx` tag.
- The 12 months are 12 ticks of `global.sandbox_host_months`: a war drops out at the first recount after the twelfth. The host advances it once a month, and it is seeded from HAI's `months_elapsed` when first read, so the start months an older save holds stay comparable. `months_elapsed` itself is per country and stops for an annexed one.
- `sandbox_civil_war_cap_reached` is a scripted trigger so focus files do not read the variable with a raw `compare`. Vanilla overlay `limit` / `trigger` blocks use `sandbox_civil_war_ai_allowed()` (`NOT` of `sandbox_civil_war_ai_blocked`). Do not write `sandbox_civil_war_ai_blocked = no`: custom `scripted_trigger = no` does not reliably invert.
- `$ai_civil_war_ignition_modifier` is `factor(0.25)` alone. Do not add a `factor(0)` cap block: a focus ignition is exempt from the cap and cooldown.
- `$ai_sandbox_modifier()` stays on those focuses. Order: sandbox 40, then 0.25, then party/Tyranny as today.
- Rebuild the counter on `on_weekly`, `on_civil_war_end`, and civil-war `on_declare_war`. Do not wait a week after a counted war ends to open a slot.
- `original_tag` of a rebel is usually the parent's. A dynamic `Dxx` tag with its own original_tag has no other side by original tag, so it counts only if it is one of a listed pair.
- Empty `t*` slots in `#sandbox` lines often print the logging country (the host on a pulse, SPR on a Spanish line), because the array slot is empty. Trust `cw=`, not `t*` tags.
- Compile after tagging `.include` files (`compile-after-hsl` rule), including `events/` and `common/decisions/` overlays.
- The cooldown is global (`sandbox_civil_war_cooldown`), rolled by `sandbox_civil_war_roll_cooldown()` at session start and again inside `update_sandbox_civil_war_count()` whenever the count drops to 0 (also when the last counted war becomes protracted), and decremented monthly by `sandbox_civil_war_cooldown_tick()` in the host country.
- The delay helper is `$sandbox_delay_mission_if_capped(_mission_)`: it adds 8 days to an **active** mission's timeout and logs `cw_defer`. The loop lives in `sandbox_delay_capped_cw_missions()` in core, which holds only vanilla ids; `sandbox_delay_capped_cw_missions_mod()` in each mod's per-mod catalog appends the ids that are not portable (vanilla adds `POL_sanation_left_irritation` / `POL_sanation_right_irritation`; the Rt56 catalog has its own tail). `on_weekly` calls the pair once per country, so every country's own active missions get the extension.
- The weekly retry helpers `sandbox_retry_ita_civil_war_fuse()`, `sandbox_retry_eth_civil_war_fuse()`, `sandbox_retry_sov_civil_war_fuse()`, `sandbox_retry_gre_civil_war_fuse()`, `sandbox_retry_per_civil_war_fuse()` and `sandbox_retry_est_civil_war_fuse()` fire the fuse **from `on_weekly`, in every country's scope**, each guarded by `original_tag(...)` and `not has_civil_war()`. They are the deferred-ignition path for a `on_activate`/`on_daily` fuse that a Pattern C skip would otherwise eat. A helper logs `cw_event` only when its event does not log itself: the ITA, ETH, SOV and PER events carry the line in their own `immediate`, so it appears once whichever path fires them; the GRE and EST events do not, and their helpers log it. The Soviet helper is AI-only and tells two fuses apart by the completed focus. With an ignition focus completed it never defers; it is the backstop for the event the focus queues, and both check `SOV_soviet_civil_war`, so the war starts once. The helper also re-fires a capped war from the daily Soviet roll, which only Rt56 opens to the AI; that branch is idle here. `sandbox_log_waiting_cw_fuses()` is the read-only companion that logs `cw_defer` for the Pattern A fuse that cannot log itself (`on_daily_AST`).
- Backing liveness is `sandbox_in_civil_war()` on the ledger's kin side, not the backer's government. A `cw_back_kin[]` entry whose side still fights is kept even after the backer's government changed; only the `on_government_change` strict pass removes it.
- The fuse guard `.scratch/scripts/check_cw_fuses.py` (shared from core; per-mod baseline, 141 sites at the last rebuild, run as `check_cw_fuses.py "<Hearts of Iron IV>" .`) counts `start_civil_war` and `add_civil_war_target` outside `common/national_focus`. `add_civil_war_target` counts because a war declared on a released tag becomes a civil war without any `start_civil_war`. It scans `common/bop` (the old list named `common/balance_of_power`, which does not exist), names a BoP site after its range, and skips lines inside `effect_tooltip` / `custom_effect_tooltip` blocks, which are display-only. The `add_civil_war_target` sites at that rebuild: `lar_spain.2` / `.7` / `.8` / `.9` / `.10` and `05_lar_on_actions` `on_capitulation` (the Spanish Civil War, exempt, ADR-0012), and `ROM_setup_civil_war`, reached only from the tagged focus ignition `ROM_the_peoples_revolution`.

## How to read `game.log`

First line is the version (`#sandbox Mode Overhaul v0.7.0`, matching `descriptor.mod`). Next is `sandbox_start historical=0` or `historical=1`.

| Token                         | When                                          | What to read                                                                                                                                                                                                                                                                                                                                                       |
|-------------------------------|-----------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `cw_pulse`                    | weekly, host                                  | Census. Use `cw=` and `cap=`. The `N->N` arrow is the post-rebuild snapshot, not a weekly delta. Ignore `t*` for identity.                                                                                                                                                                                                                                         |
| `cw_count`                    | counter actually changed                      | Same fields; the arrow *is* the delta. A drop with no `cw_end` before it follows a `cw_protracted`. `1->1` is a war turning protracted as another is first counted.                                                                                                                                                                                                |
| `cw_protracted`               | recount, once per war                         | A counted war reached 12 months in the slot and stopped counting (ADR-0016). The war runs on; the `cw_count` line that follows shows the drop, and `cool=` the roll if the count reached 0.                                                                                                                                                                        |
| `cw_declare`                  | civil-war `on_declare_war`                    | A civil war started. Arrow should be `N->N+1` (one war is 1, not one per side); Spain takes no slot, so its lines read `N->N`. `ai=0` if **either** ROOT or FROM is human (ROOT is often a Dxx rebel). `other=` is the other side - use that, not Dxx, to name the war. The war against the USA writes it from `.21`, not from `on_declare_war`, with `other=USA`. |
| `cw_loser`                    | `on_civil_war_end_before_annexation`          | The winner writes it while the loser still exists; `other=` is the loser. The count has not moved yet. Not written for the war against the USA.                                                                                                                                                                                                                    |
| `cw_end`                      | `on_civil_war_end`                            | A civil war ended. A counted war frees the slot the same day, and then a waiting fuse may fire that day or within a week; Spain's keeps the count. The war against the USA writes it from the recount that removes the mark, on the side that is left, `other=` the other one. After a rebel victory `other=` can name the winner; `cw_loser` has the loser.       |
| `cw_ignition` / `cw_root`     | focus `completion_reward`                     | `ai=0` is the player. Neither root nor ignition is capped; a focus ignition is exempt.                                                                                                                                                                                                                                                                             |
| `cw_defer`                    | Pattern C skip this week                      | Tag + fuse id (mission id, `BBA_italy_civil_war.1`, `on_daily_AST`). Proves the AI is waiting, not that vanilla has not rolled yet. `mtg_usa_civil_war_fascists.20` while the cap holds the uprising.                                                                                                                                                              |
| `cw_event`                    | fuse actually fired                           | `spain.1` / `spain.10`, `election.11.b` / `12.b`, ITA retry. `ai=` is THIS (the country running the event), not a rebel. `mtg_usa_civil_war_fascists.20` when the uprising proceeds.                                                                                                                                                                               |
| `cw_support`                  | weekly sweep, or `Back Kin Side`              | A major backs a civil-war kin side (feature: civil-war backing). `kin=` / `rival=` name the two sides, `rival=0` if none fights the kin side; `ai=0` for a human's `Back Kin Side`. Emitted once per (backer, war).                                                                                                                                                |
| `cw_withdraw`                 | `on_government_change`, or `Withdraw Backing` | A backer drops a kin side: on a government change it no longer matches (issue 04), or because the player took `Withdraw Backing` (issue 06). `kin=` names the dropped side; `ai=0` for a human.                                                                                                                                                                    |
| `statecraft_back_kin`         | `Back Kin Side`                               | Human major enrolled in a civil war: `cost=25`, `other=` is the kin side. Paired with the `cw_support` line the same click writes.                                                                                                                                                                                                                                 |
| `statecraft_withdraw_backing` | `Withdraw Backing`                            | Human major ended a backing: `cost=0`. Paired with `cw_withdraw`.                                                                                                                                                                                                                                                                                                  |

**Fail the cap** if an event/mission ignition other than Spain's starts while `cap=1` or `cool>0`, or if `cw=` rises without a focus ignition behind it. `cool=` is months left in the cooldown (0 = inactive). A player (`ai=0`) is unrestricted.

**Name an ungated fuse:** an AI `cw_declare` that raises the count with no `cw_ignition`, `cw_event`, or `cw_defer` for that original_tag in the days before it. v0.1.1 playtest extras (AST, GRE, MEX, LIT, PER, POL, ITA) must now show `cw_defer` or `cw_event` first. A new extra without those tokens is a hole (NSB events, `bftb_greece.105` from `.100`, `bftb_greece.218`).

**Silent by design:** Pattern A (`+trigger`), Pattern B skip (`ai_chance` 0) and Pattern D (`ai_will_do` 0) do not log the *deferral*: while the cap is full the event / option / decision is discarded, so no `cw_*` line is emitted. A Pattern A overlay may still log `cw_event` when the event fires once the cap frees (e.g. Ethiopia). Prove them by the fail rule above, not by a defer line. (Pattern C logs `cw_defer`.)

Historical: after `sandbox_start historical=1` the rest of the log must not contain `cw_`. Overlay files still exist; their gates require sandbox mode, so they are no-ops.

## Acceptance checklist

Log-first. Observer sandbox unless the item says human or aiview. Tick only when the grep holds (compound items split so a partial pass is visible).

- [x] First `#sandbox` line is the current version; next is `sandbox_start historical=0`.
- [ ] Spain 1936 on its vanilla schedule, whatever `cw=` and `cool=` say: `cw_event spain.1` / `spain.10` / `lar_spain.2`. Its war takes no slot (ADR-0015): no `cw_count` line follows, and any `cw_declare` for a later side has the same number on both sides of the arrow.
- [ ] No `cw_defer spain`, `cw_defer SPA_military_plot_nationalists` or `cw_defer SPR_military_plot_republicans` anywhere. With only the Spanish war running, `cw_pulse` shows `cw=0 cap=0`.
- [ ] USA fascist branch while capped: `cw_event mtg_usa_civil_war_democrats.20` 180 or 280 days after `.2`.
- [ ] Human SPR: `cw_event spain.1` (or `lar_spain.2`) with `ai=0`; any `cw_declare` has `ai=0` and an unchanged count.
- [ ] While the Spanish war runs, one event/mission war may start beside it: `cw_event`, or `cw_defer` and later `cw_declare`, with the arrow `0->1`; a focus ignition (`cw_ignition`) may overlap it.
- [ ] The Spanish war ends: `cw_end` with an unchanged count, and `cool=` does not rise.
- [ ] The other war ends while Spain fights on: `cw_end` with `1->0`, then `cool=` shows the rolled months (the roll can be 0).
- [ ] Majors still back the Spanish sides: `cw_support` for the Spanish war, even at `cw=0`.
- [ ] A counted war that runs 12 months: `cw_protracted` for its tag about 12 months after its `cw_count` rise, then `cw_count` with `1->0` and `cool=` showing the rolled months, while the war goes on (no `cw_end`).
- [ ] After that, once `cool=0`, a waiting event/mission fuse may fire beside the protracted war: no more `cw_defer` for it, then its `cw_event` or `cw_declare` with `0->1`.
- [ ] `cw_protracted` appears once per war, never for Spain, and a later civil war of the same tag counts again from its own start.
- [ ] The uprising against the USA from an event route while the cap holds: `cw_defer mtg_usa_civil_war_fascists.20` weekly, no CSA state and no war; once free, `cw_event`, then `cw_declare` with `0->1` and `other=USA` on the CSA line.
- [ ] The same war from a focus: `cw_ignition` on the focus and no `cw_defer`, even with the slot held.
- [ ] While it runs: one `cw_count` rise (not 2), each matching major writes one `cw_support` with `rival=` the other side, `kin=USA` for a major that matches both, and event ignitions log `cw_defer`.
- [ ] It ends: `cw_end` within a week, the count falls, `cool=` shows the roll, and a later USA-CSA war writes no `cw_` line.
- [ ] Arc 12: `sc_derail aggressor_civil_war` after 18 months of it, not 12.
- [ ] No AI event/mission `cw_declare` that raises the count while `cap=1` or `cool>0`, except a spy coup. v0.1.1 hit 8 via event/mission after `cap=1`; that must not recur through 1938.
- [ ] Capped ITA BoP: `cw_defer BBA_italy_civil_war.1` weekly while the range is active; after `cw_end`, `cw_event BBA_italy_civil_war.1` (same week or next).
- [x] Capped Cedillo / peasants / veterans with the mission already ticking: `cw_defer MEX_mission_cedillos_rebellion` (or `POL_peasants_strike` / `AST_veterans_revolt` / `on_daily_AST`); after `cw_end`, the timeout may fire within a week (no more defer, then `cw_declare`). `POL_peasants_strike` is gated in its own decision file (`common/decisions/POL.include` puts `sandbox_civil_war_ai_allowed()` on the decision's `activation`), not through the weekly mission-delay loop.
- [ ] `cw_root USA_america_first` may appear while `cap=1`. A focus ignition (`cw_ignition USA_ally_with_the_silver_shirts` / `USA_union_representation_act`) is exempt, so it may appear at `cap=1`; only event/mission ignitions must wait.
- [ ] Human USA ignition or human Mexico Cedillo timeout at `cap=1`: `cw_ignition` / `cw_declare` with `ai=0`; no `cw_defer` from that player tag.
- [ ] Historical: `sandbox_start historical=1`, then no `cw_` lines. Vanilla Spain 1936 still happens in-game.
- [ ] aiview (in-game, not the log) on an ignition focus: sandbox 40 x 0.25 = 10, times party/Tyranny, at any cap (a focus ignition is not capped).
- [ ] A war whose sides share one government group (POL vs D08, TUR vs D09): each matching major writes one `cw_support`, `kin=` the original tag and `rival=` the other side.
- [ ] Spain: a major matching the Republic and rebel sides writes one `cw_support`, `kin=SPR`, with `rival=` a side that fights SPR.
- [ ] A major that matches only two or more rebel sides of a war writes no `cw_support` for it; a war with one matching side is backed, rebel or government.
- [ ] No `cw_support` line names the backer's own tag in `rival=`; an unresolved rival reads `rival=0`.
- [ ] `Back Kin Side` lists at most one side per war, the one the AI would back, and none for a war the human already backs.
- [ ] Human `Civil-war backing`: as a human major while an AI civil war runs, `Back Kin Side` lists the kin side and nothing else; clicking it writes `statecraft_back_kin cost=25 other=<kin>` plus `cw_support ... ai=0`, and the next monthly tick sends `infantry_equipment` from the player's stockpile.
- [ ] `Withdraw Backing` writes `statecraft_withdraw_backing` plus `cw_withdraw kin=<side> ai=0`, the two opinion modifiers are gone and no equipment moves the following month.
- [ ] Ending that civil war, or a `Back Kin Side` pick whose government group then changes under the player, drops the ledger entry with `cw_withdraw` and stops the grant without a click - and auto-enrols nothing for the human.
- [ ] An AI backer below 20% stability changes government: `cw_withdraw ... ai=1` for each side it no longer matches, and no `cw_support`.
- [ ] A backing ends (war over, government change, `Withdraw Backing`) while the kin side exists: its military access to the backer is gone unless it had it before, and in `aiview` the lend-lease and volunteer strategies toward it are back to their earlier value.
- [ ] An AI backer that lost major status or has its own civil war: within a week of the backed war ending, both opinion modifiers toward its sides are gone.
- [ ] A human major with no backing shows `Withdraw Backing` nowhere (`sandbox_cw_human_backer` is false on an empty ledger), and an AI major never writes `statecraft_back_kin`.

## Out of scope for this iteration

- Rewriting Spain, Cedillo, or any `start_civil_war` payload (states, ideology, OOBs).
- Player decisions "start / join a civil war" besides applying the same AI gate as other decisions.
- Spy coup operations (`00_operations.txt`). They can still start an AI civil war past the cap. This is deliberate: the coup is the spy system's outcome, not a scripted civil-war fuse, and a spy-coup `cw_declare` is an allowed exception to the acceptance rule.
- (Stability-crisis missions moved in scope: the v0.2 playtest showed they cluster - see Coverage.)
- News events / notifications about the cap.
- A game rule for the cap. Hard-code 1; promote to a rule only if testers want it tighter.

## Second iteration (not blocking)

- **Human `Civil-war backing` via Statecraft** (ADR-0010) is shipped, see "Human backing" above: `Back Kin Side` / `Withdraw Backing` in `sandbox_statecraft`, sharing the AI enrolment helper, the monthly grant and the weekly prune while auto-enrolment stays AI-only.
- If the 1936 cluster is still too hot because many AIs *finish* the branch the week Spain starts: lower root 0.25, or delay ignition with `days = 30` only when the cap is reached (hidden event) - that second option is a content change, not a weight change, and needs a separate pass.
- Reserving a slot for Spain: closed by ADR-0012 and ADR-0015 (Spain is exempt from the cap and takes no slot).
- Count "player's civil war" toward the cap or not (currently it does, which is what we want; a Spanish war is the exception, whoever plays it, ADR-0015).
- `stability.3` is now gated (see Coverage); revisit if the mission delay proves too weak.

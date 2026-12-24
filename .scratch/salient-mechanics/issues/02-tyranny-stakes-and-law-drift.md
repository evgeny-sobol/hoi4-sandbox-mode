# 02: Tyranny stakes and weekly domestic-law drift

Status: resolved
Type: task
Blocked by: None (can start immediately)

## What to build

Turn Tyranny into a spirit-scale domestic trade-off between civic initiative
and coercive mobilization, and tie its monthly drift to the country's active
economy, trade, and conscription laws across both mods.

- Amplify the four non-neutral Tyranny band traits:
  - `Libertarian` (`< -75`): `research_speed_factor +0.10`,
    `consumer_goods_factor -0.10`, `compliance_growth +0.04`,
    `trade_opinion_factor +0.15`, `justify_war_goal_time +0.30`,
    `drift_defence_factor -0.30`, `political_power_factor -0.15`,
    `foreign_subversive_activites +0.15`.
  - `Liberal` (`-75 <= t < -25`): `research_speed_factor +0.05`,
    `consumer_goods_factor -0.05`, `compliance_growth +0.02`,
    `trade_opinion_factor +0.05`, `justify_war_goal_time +0.15`,
    `drift_defence_factor -0.15`, `political_power_factor -0.05`.
  - `Authoritarian` (`25 <= t < 75`): `political_power_factor +0.10`,
    `justify_war_goal_time -0.10`, `war_stability_factor +0.10`,
    `drift_defence_factor +0.15`, `research_speed_factor -0.05`,
    `consumer_goods_factor +0.05`, `resistance_target +0.05`,
    `compliance_growth -0.02`, `trade_opinion_factor -0.05`.
  - `Despotic` (`>= 75`): `political_power_factor +0.20`,
    `justify_war_goal_time -0.25`, `war_stability_factor +0.20`,
    `drift_defence_factor +0.35`, `research_speed_factor -0.10`,
    `consumer_goods_factor +0.10`, `resistance_target +0.10`,
    `compliance_growth -0.05`, `trade_opinion_factor -0.10`.
- Compute `tyranny_law_rate` weekly inside the Tyranny monthly-factor update
  using `has_idea` checks on the shared economy, trade, and conscription laws
  (zero overlays in `common/ideas/`):
  - Economy & trade: `tot_economic_mobilisation` / `totaler_krieg_economy`
    `+0.20`; `war_economy` `+0.05`; `closed_economy` / `autarkic_economy` /
    `autarkic_economy_improved` `+0.10`; `civilian_economy` `-0.10`;
    `free_trade` / `uncontrolled_exports` `-0.10`.
  - Conscription: `scraping_the_barrel` `+0.25`; `all_adults_serve` `+0.15`;
    `service_by_requirement` `+0.10`; `disarmed_nation` / `volunteer_only`
    `-0.10`.
- Fold `tyranny_law_rate` into `tyranny_gain_monthly_factor`, expose it in the
  monthly `#sandbox` census alongside `war_rate` and `stability_rate`, and
  update the Tyranny GDD chapter in both mods.

## Acceptance criteria

- [x] All four non-neutral Tyranny traits carry the specified economic,
      research, war-justification, stability, and occupation modifiers.
      Code-verified: read back from the compiled
      `common/country_leader/99_sandbox_traits.txt` in both mods.
- [x] `tyranny_law_rate` updates weekly without any `common/ideas/` overlay
      files and contributes to `tyranny_gain_monthly_factor` in sandbox mode
      only.
- [x] A democracy on `tot_economic_mobilisation` and `service_by_requirement`
      accrues `+0.30` monthly law drift before home drift; a peacetime country
      on `civilian_economy`, `free_trade`, and `volunteer_only` accrues `-0.30`.
- [x] `sandbox_log_census()` prints `tyranny_law_rate` and `tyranny_factor_change`
      fires when a law change moves the net monthly factor.
- [x] Core sync check passes, both mods compile cleanly, and the Tyranny GDD
      chapter in both mods is updated. Verified: `sync_core.py --check` gives
      `_sandbox-r56 drifted=0` (`_sandbox` only the known `AGENTS.md` lore
      stub), `compiler.py` clean for both mods, chapter rewritten in both.

## Out of scope

- Statecraft decisions (`Emergency Crackdown`, `Constitutional Concessions`,
  `Suppress Opposition`), which belong to ticket 04.
- Content pass tagging additional liberal national focuses.

## Comments

Implemented in both mods from the core copy. No sandbox run was made, so boxes
stay unticked except where a static check pins the number; the GDD chapter in
each mod carries the same evidence split.

What shipped:

- `core/common/country_leader/99_sandbox_traits.hsl`: the four non-neutral
  Tyranny traits replaced with the amplified trade-off sets, grouped with a
  one-line intent comment per end. `despotic_leader` loses
  `resistance_growth(0.03)` and gains the specified `resistance_target`,
  `compliance_growth`, `war_stability_factor` and `justify_war_goal_time`
  terms. Every modifier name was checked against vanilla
  `common/country_leader/00_traits.txt`, which uses all ten.
- `core/common/scripted_effects/99_sandbox_scripted_effects.hsl`:
  `update_tyranny_gain_monthly_factor()` now computes `law_rate` from three
  `elif` chains (`has_idea` only; no `common/ideas/` overlay was added, the
  only file there is the existing `99_sandbox_ideas.hsl` with the
  `anti_*_sentiments` ideas, and `_sandbox-r56`'s `common/ideas/` is empty),
  stores it in `&tyranny_law_rate`, and folds it into
  `&tyranny_gain_monthly_factor = war_rate + stability_rate + law_rate + drift`.
  `initialize_country_for_sandbox_mode()` seeds `&tyranny_law_rate = 0` so a
  late-created country never reads an undefined variable.
- `sandbox_log_census()`: `law=[?tyranny_law_rate|.2]` added between `stab=`
  and `g=`; `tyranny_factor_change` continues to fire on a net factor move.
- `docs/gdd/Tyranny System.md` in both mods: band modifier lists, an updated
  "Domestic law drift" section with the law table and the `+0.55 / -0.30`
  bounds, the corrected factor formula, and the census fields.

Verification actually run:

- `compiler.py` for both mods (vanilla root and Rt56 workshop root): 2 files
  compiled, no errors. Compiled output read back: the three `elif` chains,
  `set_variable = { tyranny_law_rate = law_rate }`, the factor expression
  `((war_rate + stability_rate) + law_rate) + drift`, the `law=` census field,
  and the new trait modifier lists.
- `sync_core.py --check`: `_sandbox drifted=1`, `_sandbox-r56 drifted=0`, the
  single remaining diff is the known `AGENTS.md` lore-stub difference in
  `_sandbox`; every core-owned HSL file matches.
- `check_economic_posture.py`: `problems: 0` in both mods, so the 825-plan
  invariant is intact.

Deliberate deviation from the ticket text: the arithmetic section of the spec
says `tyranny_gain_monthly_factor = war_rate + stability_rate + tyranny_law_rate
+ drift`, while the acceptance criterion says the law term is accrued "before
home drift". The implementation puts `law_rate` inside the summed factor, so
drift is added on top rather than being displaced by it, which is the reading
both texts agree on.

Open for the playtest: a law switch must move `law=` in the next monthly census
line and fire `tyranny_factor_change`; `error.log` cleanliness for
`resistance_target` and `war_stability_factor` on a leader trait (both are used
by vanilla traits and spirits, but neither was observed on a run here).

### 2026-12-23: closed

Checked against the three Rt56 sessions of December 2026 (1936 to 1941-01-01): all 49 changes of `law=` in the
census came with a `tyranny_factor_change` in the same month. The mod has no line
in `error.log`. There is no log of a vanilla session.

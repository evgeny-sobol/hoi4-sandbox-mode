# 02: Tyranny stakes and weekly domestic-law drift

Status: ready-for-agent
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

- [ ] All four non-neutral Tyranny traits carry the specified economic,
      research, war-justification, stability, and occupation modifiers.
- [ ] `tyranny_law_rate` updates weekly without any `common/ideas/` overlay
      files and contributes to `tyranny_gain_monthly_factor` in sandbox mode
      only.
- [ ] A democracy on `tot_economic_mobilisation` and `service_by_requirement`
      accrues `+0.30` monthly law drift before home drift; a peacetime country
      on `civilian_economy`, `free_trade`, and `volunteer_only` accrues `-0.30`.
- [ ] `sandbox_log_census()` prints `tyranny_law_rate` and `tyranny_factor_change`
      fires when a law change moves the net monthly factor.
- [ ] Core sync check passes, both mods compile cleanly, and the Tyranny GDD
      chapter in both mods is updated.

## Out of scope

- Statecraft decisions (`Emergency Crackdown`, `Constitutional Concessions`,
  `Suppress Opposition`), which belong to ticket 04.
- Content pass tagging additional liberal national focuses.

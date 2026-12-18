# Scenarios Catalog

Generated from `docs/scenarios/*.toml` by `core/tools/build_scenario_catalog.py` -
do not edit by hand. The arc schema lives in `docs/gdd/Scenarios.md`.

## Reading a diagram

- `([id])` rounded - a branch entry / path root.
- `[[id]]` double-bordered - a key focus the director boosts and logs.
- `[id]` plain - an intermediate prerequisite, boosted as part of the path closure.
- `A --> B` - B requires A.
- `A x--x B` - mutually exclusive: taking one hides the other.

## United States

| # | Aggressor | Arc | Variant a | Variant b | Key focuses | Status |
|---|---|---|---|---|---|---|
| - | USA | Fascist america scenario | CAN, MEX |  | `ally_with_the_silver_shirts`, `recruit_the_free_corps`, `work_with_the_bund`, `voter_registration_act`, `national_prosperity_program`, `privatize_the_TVA`, `de_regulate_the_banking_sector`, `national_employment_strategy`, `honor_the_confederacy` | draft |
| 12 | USA | Communist america scenario | ENG, FRA | JAP, GER | `continue_the_new_deal`, `wpa`, `agricultural_adjustment_act`, `suspend_the_presecution`, `reach_out_to_the_ware_group`, `end_monarchism`, `shatter_the_empires` | ready |

### Arc -: Fascist america scenario

The non-historical arc: a fascist America turns on the hemisphere. The name is
fiction - the vanilla mechanics deliver a non-aligned "American Junta" (the
civil-war regime), so the join filter reads non-aligned, not fascism. The arc
holds its clock until that regime change, then releases claims and incidents at
the crises rung and ultimatums plus join offers at peak.

**Telemetry labels**: `sc_goal`: ; `sc_justify`: .

```mermaid
flowchart TD
    subgraph arc0
        USA_adjusted_compensation_act["USA_adjusted_compensation_act"]
        USA_ally_with_the_silver_shirts[["USA_ally_with_the_silver_shirts"]]
        USA_america_first["USA_america_first"]
        USA_de_regulate_the_banking_sector[["USA_de_regulate_the_banking_sector"]]
        USA_empower_the_huac["USA_empower_the_huac"]
        USA_extend_the_chinese_exclusion_acts["USA_extend_the_chinese_exclusion_acts"]
        USA_honor_the_confederacy[["USA_honor_the_confederacy"]]
        USA_invite_foreign_support["USA_invite_foreign_support"]
        USA_labour_management_relations_act["USA_labour_management_relations_act"]
        USA_national_employment_strategy[["USA_national_employment_strategy"]]
        USA_national_prosperity_program[["USA_national_prosperity_program"]]
        USA_privatize_the_TVA[["USA_privatize_the_TVA"]]
        USA_recruit_the_free_corps[["USA_recruit_the_free_corps"]]
        USA_reestablish_the_gold_standard(["USA_reestablish_the_gold_standard"])
        USA_send_lindbergh_to_germany["USA_send_lindbergh_to_germany"]
        USA_voter_registration_act[["USA_voter_registration_act"]]
        USA_work_with_the_bund[["USA_work_with_the_bund"]]
        USA_adjusted_compensation_act --> USA_labour_management_relations_act
        USA_ally_with_the_silver_shirts --> USA_invite_foreign_support
        USA_ally_with_the_silver_shirts --> USA_national_prosperity_program
        USA_america_first --> USA_ally_with_the_silver_shirts
        USA_america_first --> USA_extend_the_chinese_exclusion_acts
        USA_de_regulate_the_banking_sector --> USA_national_employment_strategy
        USA_empower_the_huac --> USA_voter_registration_act
        USA_extend_the_chinese_exclusion_acts --> USA_empower_the_huac
        USA_invite_foreign_support --> USA_send_lindbergh_to_germany
        USA_labour_management_relations_act --> USA_empower_the_huac
        USA_national_employment_strategy --> USA_honor_the_confederacy
        USA_national_prosperity_program --> USA_de_regulate_the_banking_sector
        USA_national_prosperity_program --> USA_privatize_the_TVA
        USA_privatize_the_TVA --> USA_national_employment_strategy
        USA_reestablish_the_gold_standard --> USA_adjusted_compensation_act
        USA_reestablish_the_gold_standard --> USA_america_first
        USA_send_lindbergh_to_germany --> USA_recruit_the_free_corps
        USA_send_lindbergh_to_germany --> USA_work_with_the_bund
        USA_work_with_the_bund --> USA_honor_the_confederacy
    end
```

### Arc 12: Communist america scenario

The anti-imperial arc: America continues the New Deal, courts the Ware
group while communist support builds past the threshold the later
focuses demand, ends monarchism abroad and shatters the empires. The
variant roll picks the Atlantic pair (ENG, FRA) or the Pacific pair
(JAP, GER); the ladder releases claims and incidents at the crises rung
and ultimatums plus join offers at peak. No hold gate: the trunk runs
under a democratic government and the gate focuses ask for communist
support, not a communist government.

**Telemetry labels**: `sc_goal`: eng_on_usa, fra_on_usa, ger_on_usa, jap_on_usa, usa_on_eng, usa_on_fra, usa_on_ger, usa_on_jap; `sc_justify`: usa_on_eng, usa_on_fra, usa_on_ger, usa_on_jap.

```mermaid
flowchart TD
    subgraph arc12
        USA_agricultural_adjustment_act[["USA_agricultural_adjustment_act"]]
        USA_continue_the_new_deal(["USA_continue_the_new_deal"])
        USA_end_monarchism[["USA_end_monarchism"]]
        USA_reach_out_to_the_ware_group[["USA_reach_out_to_the_ware_group"]]
        USA_shatter_the_empires[["USA_shatter_the_empires"]]
        USA_suspend_the_presecution[["USA_suspend_the_presecution"]]
        USA_wpa[["USA_wpa"]]
        USA_agricultural_adjustment_act --> USA_reach_out_to_the_ware_group
        USA_continue_the_new_deal --> USA_suspend_the_presecution
        USA_continue_the_new_deal --> USA_wpa
        USA_end_monarchism --> USA_shatter_the_empires
        USA_reach_out_to_the_ware_group --> USA_end_monarchism
        USA_suspend_the_presecution --> USA_reach_out_to_the_ware_group
        USA_wpa --> USA_agricultural_adjustment_act
    end
```

## Germany

| # | Aggressor | Arc | Variant a | Variant b | Key focuses | Status |
|---|---|---|---|---|---|---|
| 1 | GER | Nazi germany scenario | CZE, POL | FRA, ENG | `remilitarize_the_rhineland`, `anschluss`, `demand_sudetenland`, `danzig_or_war`, `around_maginot`, `war_with_france` | ready |
| 16 | GER | Kaiser germany scenario | BEL, LUX, FRA | POL, SOV | `oppose_hitler_ww`, `tend_to_the_future_of_germany`, `monarchist_sentiment`, `revive_the_kaiserreich_ww`, `return_of_the_kaiser_ww`, `realpolitik`, `reject_the_locarno_treaty`, `schlieffen_once_more_ww`, `oppose_hitler_ww`, `tend_to_the_future_of_germany`, `monarchist_sentiment`, `revive_the_kaiserreich_ww`, `return_of_the_kaiser_ww`, `restore_the_brest_litovsk_borders`, `subduing_the_baltic_states`, `strike_eastward` | ready |

### Arc 1: Nazi germany scenario

The historical arc: Germany remilitarizes, absorbs Austria, pressures
Czechoslovakia and Poland through ultimatums, then turns on France. The
variant roll picks the eastern pair (CZE, POL) or the western pair
(FRA, ENG); the ladder releases claims and incidents at the crises rung
and ultimatums plus join offers at peak.

**Telemetry labels**: `sc_goal`: cze_on_ger, eng_on_ger, fra_on_ger, ger_on_cze, ger_on_eng, ger_on_fra, ger_on_pol, pol_on_ger; `sc_justify`: ger_on_cze, ger_on_eng, ger_on_fra, ger_on_pol.

```mermaid
flowchart TD
    subgraph arc1
        GER_anschluss[["GER_anschluss"]]
        GER_around_maginot[["GER_around_maginot"]]
        GER_danzig_or_war[["GER_danzig_or_war"]]
        GER_demand_sudetenland[["GER_demand_sudetenland"]]
        GER_fate_of_czechoslovakia["GER_fate_of_czechoslovakia"]
        GER_first_vienna_award["GER_first_vienna_award"]
        GER_heed_von_neuraths_concerns["GER_heed_von_neuraths_concerns"]
        GER_integrate_czechoslovakia(["GER_integrate_czechoslovakia"])
        GER_operation_weserubung["GER_operation_weserubung"]
        GER_reassert_eastern_claims["GER_reassert_eastern_claims"]
        GER_remilitarize_the_rhineland(["GER_remilitarize_the_rhineland"])
        GER_reorganize_the_wehrmacht["GER_reorganize_the_wehrmacht"]
        GER_war_preparations["GER_war_preparations"]
        GER_war_with_france[["GER_war_with_france"]]
        GER_anschluss --> GER_demand_sudetenland
        GER_anschluss --> GER_reassert_eastern_claims
        GER_around_maginot --> GER_war_with_france
        GER_danzig_or_war --> GER_around_maginot
        GER_danzig_or_war --> GER_operation_weserubung
        GER_demand_sudetenland --> GER_first_vienna_award
        GER_first_vienna_award --> GER_fate_of_czechoslovakia
        GER_heed_von_neuraths_concerns --> GER_anschluss
        GER_heed_von_neuraths_concerns --> GER_war_preparations
        GER_operation_weserubung --> GER_war_with_france
        GER_reassert_eastern_claims --> GER_danzig_or_war
        GER_remilitarize_the_rhineland --> GER_heed_von_neuraths_concerns
        GER_remilitarize_the_rhineland --> GER_reorganize_the_wehrmacht
        GER_reorganize_the_wehrmacht --> GER_anschluss
        GER_heed_von_neuraths_concerns x--x GER_reorganize_the_wehrmacht
    end
```

### Arc 16: Kaiser germany scenario

The monarchist arc: Germany opposes Hitler, tenders the future of the
Reich to the monarchists and brings back the Kaiser after the civil
war for the crown. The variant roll picks the western coup de main
(BEL, LUX, FRA) or the eastern restoration (POL, SOV); the ladder
releases claims and incidents at the crises rung and ultimatums plus
join offers at peak. The arc holds its clock until the regime change
lands, and tolerates a longer civil war than the standard cap while
the crown is fought for.

**Telemetry labels**: `sc_goal`: bel_on_ger, fra_on_ger, ger_on_bel, ger_on_fra, ger_on_lux, ger_on_pol, ger_on_sov, lux_on_ger, pol_on_ger, sov_on_ger; `sc_justify`: ger_on_bel, ger_on_fra, ger_on_lux, ger_on_pol, ger_on_sov.

```mermaid
flowchart TD
    subgraph arc16
        GER_build_the_eastern_bulwark["GER_build_the_eastern_bulwark"]
        GER_danzig_for_guarantees_ww(["GER_danzig_for_guarantees_ww"])
        GER_demand_further_polish_concessions["GER_demand_further_polish_concessions"]
        GER_demand_lithuanian_integration["GER_demand_lithuanian_integration"]
        GER_demand_the_return_of_southern_jutland["GER_demand_the_return_of_southern_jutland"]
        GER_establish_eastern_grand_duchies["GER_establish_eastern_grand_duchies"]
        GER_hold_joint_military_drills["GER_hold_joint_military_drills"]
        GER_liberate_oppressed_people["GER_liberate_oppressed_people"]
        GER_memel_ultimatum["GER_memel_ultimatum"]
        GER_monarchist_sentiment[["GER_monarchist_sentiment"]]
        GER_offer_military_production_support["GER_offer_military_production_support"]
        GER_oppose_hitler_ww(["GER_oppose_hitler_ww"])
        GER_realpolitik[["GER_realpolitik"]]
        GER_reject_the_locarno_treaty[["GER_reject_the_locarno_treaty"]]
        GER_restore_eastern_imperial_possessions["GER_restore_eastern_imperial_possessions"]
        GER_restore_the_brest_litovsk_borders[["GER_restore_the_brest_litovsk_borders"]]
        GER_return_of_the_kaiser_ww[["GER_return_of_the_kaiser_ww"]]
        GER_revive_the_kaiserreich_ww[["GER_revive_the_kaiserreich_ww"]]
        GER_safeguard_poland(["GER_safeguard_poland"])
        GER_safeguard_the_baltic_ww(["GER_safeguard_the_baltic_ww"])
        GER_schlieffen_once_more_ww[["GER_schlieffen_once_more_ww"]]
        GER_strike_eastward[["GER_strike_eastward"]]
        GER_subduing_the_baltic_states[["GER_subduing_the_baltic_states"]]
        GER_tend_to_the_future_of_germany[["GER_tend_to_the_future_of_germany"]]
        GER_tributes_for_guarantees(["GER_tributes_for_guarantees"])
        GER_build_the_eastern_bulwark --> GER_hold_joint_military_drills
        GER_danzig_for_guarantees_ww --> GER_build_the_eastern_bulwark
        GER_danzig_for_guarantees_ww --> GER_liberate_oppressed_people
        GER_danzig_for_guarantees_ww --> GER_offer_military_production_support
        GER_demand_further_polish_concessions --> GER_establish_eastern_grand_duchies
        GER_demand_lithuanian_integration --> GER_establish_eastern_grand_duchies
        GER_demand_the_return_of_southern_jutland --> GER_reject_the_locarno_treaty
        GER_establish_eastern_grand_duchies --> GER_subduing_the_baltic_states
        GER_hold_joint_military_drills --> GER_strike_eastward
        GER_liberate_oppressed_people --> GER_hold_joint_military_drills
        GER_memel_ultimatum --> GER_demand_lithuanian_integration
        GER_monarchist_sentiment --> GER_revive_the_kaiserreich_ww
        GER_offer_military_production_support --> GER_hold_joint_military_drills
        GER_oppose_hitler_ww --> GER_tend_to_the_future_of_germany
        GER_realpolitik --> GER_reject_the_locarno_treaty
        GER_realpolitik --> GER_restore_the_brest_litovsk_borders
        GER_reject_the_locarno_treaty --> GER_schlieffen_once_more_ww
        GER_restore_eastern_imperial_possessions --> GER_demand_further_polish_concessions
        GER_restore_the_brest_litovsk_borders --> GER_memel_ultimatum
        GER_restore_the_brest_litovsk_borders --> GER_restore_eastern_imperial_possessions
        GER_return_of_the_kaiser_ww --> GER_demand_the_return_of_southern_jutland
        GER_revive_the_kaiserreich_ww --> GER_realpolitik
        GER_revive_the_kaiserreich_ww --> GER_return_of_the_kaiser_ww
        GER_safeguard_poland --> GER_build_the_eastern_bulwark
        GER_safeguard_poland --> GER_liberate_oppressed_people
        GER_safeguard_poland --> GER_offer_military_production_support
        GER_safeguard_the_baltic_ww --> GER_build_the_eastern_bulwark
        GER_safeguard_the_baltic_ww --> GER_liberate_oppressed_people
        GER_safeguard_the_baltic_ww --> GER_offer_military_production_support
        GER_subduing_the_baltic_states --> GER_strike_eastward
        GER_tend_to_the_future_of_germany --> GER_monarchist_sentiment
        GER_tributes_for_guarantees --> GER_build_the_eastern_bulwark
        GER_tributes_for_guarantees --> GER_liberate_oppressed_people
        GER_tributes_for_guarantees --> GER_offer_military_production_support
        GER_danzig_for_guarantees_ww x--x GER_safeguard_poland
        GER_safeguard_the_baltic_ww x--x GER_tributes_for_guarantees
    end
```

## Italy

| # | Aggressor | Arc | Variant a | Variant b | Key focuses | Status |
|---|---|---|---|---|---|---|
| 2 | ITA | Fascist italy scenario | ENG, FRA | YUG, SWI | `ethiopian_war_logistics_bba`, `italian_highways_bba`, `culto_del_duce`, `strengthen_the_regime`, `subdue_the_sentinels`, `ethiopian_war_logistics_bba`, `italian_highways_bba`, `culto_del_duce`, `strengthen_the_regime`, `all_roads_lead_to_rome` | ready |

### Arc 2: Fascist italy scenario

The historical arc: Italy consolidates at home and in Ethiopia, then presses
its rivals around the Mediterranean. The variant roll picks the western pair
(ENG, FRA) or the Adriatic-Alpine pair (YUG, SWI); the ladder releases claims
and incidents at the crises rung and ultimatums plus join offers at peak.

**Telemetry labels**: `sc_goal`: eng_on_ita, fra_on_ita, ita_on_eng, ita_on_fra, ita_on_swi, ita_on_yug, swi_on_ita, yug_on_ita; `sc_justify`: ita_on_eng, ita_on_fra, ita_on_swi, ita_on_yug.

```mermaid
flowchart TD
    subgraph arc2
        ITA_agents_of_the_church["ITA_agents_of_the_church"]
        ITA_all_roads_lead_to_rome[["ITA_all_roads_lead_to_rome"]]
        ITA_bend_the_bars["ITA_bend_the_bars"]
        ITA_blackshirt_loyalty["ITA_blackshirt_loyalty"]
        ITA_christian_democracy["ITA_christian_democracy"]
        ITA_consolidate_power["ITA_consolidate_power"]
        ITA_conspiracies_in_the_shadows["ITA_conspiracies_in_the_shadows"]
        ITA_cooperate_with_moderates["ITA_cooperate_with_moderates"]
        ITA_crush_opposition["ITA_crush_opposition"]
        ITA_culto_del_duce[["ITA_culto_del_duce"]]
        ITA_democratic_king["ITA_democratic_king"]
        ITA_depose_mussolini(["ITA_depose_mussolini"])
        ITA_dino_grandi_focus["ITA_dino_grandi_focus"]
        ITA_disband_the_blackshirts["ITA_disband_the_blackshirts"]
        ITA_divino_duce["ITA_divino_duce"]
        ITA_ethiopian_war_logistics_bba(["ITA_ethiopian_war_logistics_bba"])
        ITA_expand_intelligence_services["ITA_expand_intelligence_services"]
        ITA_expand_the_royal_guard["ITA_expand_the_royal_guard"]
        ITA_gloria_al_regno_d_italia["ITA_gloria_al_regno_d_italia"]
        ITA_italian_highways_bba(["ITA_italian_highways_bba"])
        ITA_italo_balbo_focus["ITA_italo_balbo_focus"]
        ITA_la_battaglia_del_grano["ITA_la_battaglia_del_grano"]
        ITA_la_battaglia_per_la_terra["ITA_la_battaglia_per_la_terra"]
        ITA_la_battaglia_per_le_nascite["ITA_la_battaglia_per_le_nascite"]
        ITA_mare_nostrum_bba["ITA_mare_nostrum_bba"]
        ITA_monarchia_d_italia["ITA_monarchia_d_italia"]
        ITA_power_to_the_king["ITA_power_to_the_king"]
        ITA_purge_the_party["ITA_purge_the_party"]
        ITA_revoke_the_acerbo_law["ITA_revoke_the_acerbo_law"]
        ITA_seek_papal_support["ITA_seek_papal_support"]
        ITA_servizio_informazione_militare["ITA_servizio_informazione_militare"]
        ITA_setting_course["ITA_setting_course"]
        ITA_solid_progress(["ITA_solid_progress"])
        ITA_stop_the_squandering["ITA_stop_the_squandering"]
        ITA_strengthen_the_papacy["ITA_strengthen_the_papacy"]
        ITA_strengthen_the_regime[["ITA_strengthen_the_regime"]]
        ITA_struggle_in_ethiopia(["ITA_struggle_in_ethiopia"])
        ITA_subdue_the_sentinels[["ITA_subdue_the_sentinels"]]
        ITA_the_abyssinian_fiasco(["ITA_the_abyssinian_fiasco"])
        ITA_the_fate_of_mussolini["ITA_the_fate_of_mussolini"]
        ITA_the_italian_legions["ITA_the_italian_legions"]
        ITA_towards_a_greater_italy["ITA_towards_a_greater_italy"]
        ITA_triumph_in_africa_bba["ITA_triumph_in_africa_bba"]
        ITA_undermine_the_duce["ITA_undermine_the_duce"]
        ITA_utilize_the_blackshirts["ITA_utilize_the_blackshirts"]
        ITA_agents_of_the_church --> ITA_strengthen_the_papacy
        ITA_bend_the_bars --> ITA_subdue_the_sentinels
        ITA_blackshirt_loyalty --> ITA_mare_nostrum_bba
        ITA_blackshirt_loyalty --> ITA_towards_a_greater_italy
        ITA_christian_democracy --> ITA_cooperate_with_moderates
        ITA_christian_democracy --> ITA_expand_intelligence_services
        ITA_consolidate_power --> ITA_purge_the_party
        ITA_cooperate_with_moderates --> ITA_crush_opposition
        ITA_crush_opposition --> ITA_setting_course
        ITA_culto_del_duce --> ITA_la_battaglia_del_grano
        ITA_culto_del_duce --> ITA_la_battaglia_per_la_terra
        ITA_democratic_king --> ITA_cooperate_with_moderates
        ITA_democratic_king --> ITA_expand_intelligence_services
        ITA_democratic_king --> ITA_gloria_al_regno_d_italia
        ITA_depose_mussolini --> ITA_dino_grandi_focus
        ITA_depose_mussolini --> ITA_italo_balbo_focus
        ITA_depose_mussolini --> ITA_monarchia_d_italia
        ITA_dino_grandi_focus --> ITA_consolidate_power
        ITA_dino_grandi_focus --> ITA_stop_the_squandering
        ITA_disband_the_blackshirts --> ITA_expand_the_royal_guard
        ITA_divino_duce --> ITA_blackshirt_loyalty
        ITA_expand_intelligence_services --> ITA_crush_opposition
        ITA_expand_the_royal_guard --> ITA_gloria_al_regno_d_italia
        ITA_gloria_al_regno_d_italia --> ITA_setting_course
        ITA_italo_balbo_focus --> ITA_consolidate_power
        ITA_italo_balbo_focus --> ITA_stop_the_squandering
        ITA_la_battaglia_del_grano --> ITA_la_battaglia_per_le_nascite
        ITA_la_battaglia_per_la_terra --> ITA_la_battaglia_per_le_nascite
        ITA_la_battaglia_per_le_nascite --> ITA_strengthen_the_regime
        ITA_mare_nostrum_bba --> ITA_the_italian_legions
        ITA_monarchia_d_italia --> ITA_power_to_the_king
        ITA_monarchia_d_italia --> ITA_revoke_the_acerbo_law
        ITA_power_to_the_king --> ITA_disband_the_blackshirts
        ITA_power_to_the_king --> ITA_seek_papal_support
        ITA_power_to_the_king --> ITA_utilize_the_blackshirts
        ITA_purge_the_party --> ITA_the_fate_of_mussolini
        ITA_revoke_the_acerbo_law --> ITA_christian_democracy
        ITA_revoke_the_acerbo_law --> ITA_democratic_king
        ITA_revoke_the_acerbo_law --> ITA_disband_the_blackshirts
        ITA_seek_papal_support --> ITA_agents_of_the_church
        ITA_servizio_informazione_militare --> ITA_triumph_in_africa_bba
        ITA_setting_course --> ITA_mare_nostrum_bba
        ITA_setting_course --> ITA_towards_a_greater_italy
        ITA_solid_progress --> ITA_servizio_informazione_militare
        ITA_stop_the_squandering --> ITA_purge_the_party
        ITA_strengthen_the_papacy --> ITA_setting_course
        ITA_strengthen_the_regime --> ITA_mare_nostrum_bba
        ITA_strengthen_the_regime --> ITA_towards_a_greater_italy
        ITA_struggle_in_ethiopia --> ITA_servizio_informazione_militare
        ITA_struggle_in_ethiopia --> ITA_undermine_the_duce
        ITA_the_abyssinian_fiasco --> ITA_servizio_informazione_militare
        ITA_the_fate_of_mussolini --> ITA_divino_duce
        ITA_the_italian_legions --> ITA_all_roads_lead_to_rome
        ITA_towards_a_greater_italy --> ITA_bend_the_bars
        ITA_triumph_in_africa_bba --> ITA_culto_del_duce
        ITA_undermine_the_duce --> ITA_conspiracies_in_the_shadows
        ITA_utilize_the_blackshirts --> ITA_expand_the_royal_guard
        ITA_christian_democracy x--x ITA_democratic_king
        ITA_dino_grandi_focus x--x ITA_italo_balbo_focus
        ITA_dino_grandi_focus x--x ITA_monarchia_d_italia
        ITA_disband_the_blackshirts x--x ITA_utilize_the_blackshirts
        ITA_italo_balbo_focus x--x ITA_monarchia_d_italia
        ITA_la_battaglia_del_grano x--x ITA_la_battaglia_per_la_terra
        ITA_mare_nostrum_bba x--x ITA_towards_a_greater_italy
        ITA_power_to_the_king x--x ITA_revoke_the_acerbo_law
        ITA_solid_progress x--x ITA_struggle_in_ethiopia
        ITA_solid_progress x--x ITA_the_abyssinian_fiasco
        ITA_struggle_in_ethiopia x--x ITA_the_abyssinian_fiasco
    end
```

## Japan

| # | Aggressor | Arc | Variant a | Variant b | Key focuses | Status |
|---|---|---|---|---|---|---|
| 3 | JAP | Militarist japan scenario | CHI, AST | SOV, MON | `reinforce_the_beijing_garrison`, `new_order_in_east_asia`, `sea_greater_east_asian_co_properity_sphere`, `nanshin_ron`, `ensure_temporary_peace_with_china`, `formalize_japan_china_manchukuo_alliance`, `sea_greater_east_asian_co_properity_sphere`, `hokushin_ron` | ready |

### Arc 3: Militarist japan scenario

The historical arc: Japan tightens its hold on Manchuria and northern China,
then turns on its rivals across the continent and the Pacific. The variant roll
picks the southward pair (CHI, AST) or the strike-north pair (SOV, MON); the
ladder releases claims and incidents at the crises rung and ultimatums plus
join offers at peak.

**Telemetry labels**: `sc_goal`: ast_on_jap, chi_on_jap, jap_on_ast, jap_on_chi, jap_on_mon, jap_on_sov, mon_on_jap, sov_on_jap; `sc_justify`: jap_on_ast, jap_on_chi, jap_on_mon, jap_on_sov.

```mermaid
flowchart TD
    subgraph arc3
        JAP_enact_religious_organizations_law["JAP_enact_religious_organizations_law"]
        JAP_ensure_temporary_peace_with_china[["JAP_ensure_temporary_peace_with_china"]]
        JAP_formalize_japan_china_manchukuo_alliance[["JAP_formalize_japan_china_manchukuo_alliance"]]
        JAP_hokushin_ron[["JAP_hokushin_ron"]]
        JAP_imperial_rule_assistance_association["JAP_imperial_rule_assistance_association"]
        JAP_issue_the_ten_commandments_for_marriage["JAP_issue_the_ten_commandments_for_marriage"]
        JAP_konoes_first_cabinet["JAP_konoes_first_cabinet"]
        JAP_nanshin_ron[["JAP_nanshin_ron"]]
        JAP_new_order_in_east_asia[["JAP_new_order_in_east_asia"]]
        JAP_new_order_movement["JAP_new_order_movement"]
        JAP_promulgate_the_military_ministers_system["JAP_promulgate_the_military_ministers_system"]
        JAP_reinforce_the_beijing_garrison[["JAP_reinforce_the_beijing_garrison"]]
        JAP_reiterate_the_three_principles_of_hirota["JAP_reiterate_the_three_principles_of_hirota"]
        JAP_reprimand_hamada_kunimatsu["JAP_reprimand_hamada_kunimatsu"]
        JAP_revere_the_emperor_destroy_the_traitors(["JAP_revere_the_emperor_destroy_the_traitors"])
        JAP_revisit_the_thirteen_demands["JAP_revisit_the_thirteen_demands"]
        JAP_sea_greater_east_asian_co_properity_sphere[["JAP_sea_greater_east_asian_co_properity_sphere"]]
        JAP_sea_national_spiritual_mobliization_movement["JAP_sea_national_spiritual_mobliization_movement"]
        JAP_sea_purge_the_kodoha_faction(["JAP_sea_purge_the_kodoha_faction"])
        JAP_sea_state_general_mobilization_law["JAP_sea_state_general_mobilization_law"]
        JAP_the_harakiri_debate["JAP_the_harakiri_debate"]
        JAP_enact_religious_organizations_law --> JAP_new_order_movement
        JAP_hokushin_ron --> JAP_ensure_temporary_peace_with_china
        JAP_imperial_rule_assistance_association --> JAP_sea_greater_east_asian_co_properity_sphere
        JAP_issue_the_ten_commandments_for_marriage --> JAP_enact_religious_organizations_law
        JAP_konoes_first_cabinet --> JAP_new_order_in_east_asia
        JAP_konoes_first_cabinet --> JAP_sea_national_spiritual_mobliization_movement
        JAP_new_order_movement --> JAP_imperial_rule_assistance_association
        JAP_promulgate_the_military_ministers_system --> JAP_reprimand_hamada_kunimatsu
        JAP_promulgate_the_military_ministers_system --> JAP_the_harakiri_debate
        JAP_reiterate_the_three_principles_of_hirota --> JAP_formalize_japan_china_manchukuo_alliance
        JAP_reiterate_the_three_principles_of_hirota --> JAP_sea_national_spiritual_mobliization_movement
        JAP_reprimand_hamada_kunimatsu --> JAP_reiterate_the_three_principles_of_hirota
        JAP_revere_the_emperor_destroy_the_traitors --> JAP_hokushin_ron
        JAP_revere_the_emperor_destroy_the_traitors --> JAP_nanshin_ron
        JAP_revere_the_emperor_destroy_the_traitors --> JAP_revisit_the_thirteen_demands
        JAP_revisit_the_thirteen_demands --> JAP_reinforce_the_beijing_garrison
        JAP_sea_national_spiritual_mobliization_movement --> JAP_issue_the_ten_commandments_for_marriage
        JAP_sea_national_spiritual_mobliization_movement --> JAP_sea_state_general_mobilization_law
        JAP_sea_purge_the_kodoha_faction --> JAP_hokushin_ron
        JAP_sea_purge_the_kodoha_faction --> JAP_nanshin_ron
        JAP_sea_purge_the_kodoha_faction --> JAP_promulgate_the_military_ministers_system
        JAP_sea_purge_the_kodoha_faction --> JAP_revisit_the_thirteen_demands
        JAP_sea_state_general_mobilization_law --> JAP_enact_religious_organizations_law
        JAP_the_harakiri_debate --> JAP_konoes_first_cabinet
        JAP_reprimand_hamada_kunimatsu x--x JAP_the_harakiri_debate
        JAP_revere_the_emperor_destroy_the_traitors x--x JAP_sea_purge_the_kodoha_faction
    end
```

## Soviet Union

| # | Aggressor | Arc | Variant a | Variant b | Key focuses | Status |
|---|---|---|---|---|---|---|
| 4 | SOV | Soviet west scenario | EST, LAT, LIT | POL, ROM | `restoration_and_development`, `the_bloc_of_rights_and_trotskyites`, `the_comintern`, `baltic_security`, `claims_in_baltic`, `secure_leningrad`, `control_scandinavia`, `restoration_and_development`, `the_bloc_of_rights_and_trotskyites`, `the_comintern`, `baltic_security`, `respect_baltic_self_determination`, `claims_on_poland`, `demand_eastern_poland` | ready |
| 17 | SOV | Romanov russia scenario | CAN, USA | MAN, JAP | `beaten_but_not_defeated`, `unification_of_the_exiles`, `the_true_tsars`, `embrace_the_black_hundreds`, `reconvene_the_zemsky_sobor`, `romanov_reconstruction`, `restore_the_old_eastern_empire`, `beaten_but_not_defeated`, `unification_of_the_exiles`, `the_true_tsars`, `embrace_the_black_hundreds`, `reconvene_the_zemsky_sobor`, `romanov_reconstruction`, `an_empire_in_the_pacific` | ready |

### Arc 4: Soviet west scenario

The historical arc: the Soviet Union consolidates its western approaches,
pressing the Baltic states first then Poland and Romania. The variant roll
picks the Baltic trio (EST, LAT, LIT) or the western pair (POL, ROM); the
ladder releases claims and incidents at the crises rung and ultimatums plus
join offers at peak.

**Telemetry labels**: `sc_goal`: est_on_sov, lat_on_sov, lit_on_sov, pol_on_sov, rom_on_sov, sov_on_est, sov_on_lat, sov_on_lit, sov_on_pol, sov_on_rom; `sc_justify`: sov_on_est, sov_on_lat, sov_on_lit, sov_on_pol, sov_on_rom.

```mermaid
flowchart TD
    subgraph arc4
        SOV_baltic_security[["SOV_baltic_security"]]
        SOV_claims_in_baltic[["SOV_claims_in_baltic"]]
        SOV_claims_on_poland[["SOV_claims_on_poland"]]
        SOV_control_scandinavia[["SOV_control_scandinavia"]]
        SOV_demand_eastern_poland[["SOV_demand_eastern_poland"]]
        SOV_finish_the_five_year_plan["SOV_finish_the_five_year_plan"]
        SOV_heavy_industry(["SOV_heavy_industry"])
        SOV_industrial_modernization["SOV_industrial_modernization"]
        SOV_infrastructure_effort_nsb(["SOV_infrastructure_effort_nsb"])
        SOV_optimize_production_lines["SOV_optimize_production_lines"]
        SOV_reorganize_the_pc_of_heavy_industry["SOV_reorganize_the_pc_of_heavy_industry"]
        SOV_respect_baltic_self_determination[["SOV_respect_baltic_self_determination"]]
        SOV_restoration_and_development[["SOV_restoration_and_development"]]
        SOV_secure_leningrad[["SOV_secure_leningrad"]]
        SOV_shift_to_armaments_production["SOV_shift_to_armaments_production"]
        SOV_the_anti_soviet_trotskyist_center["SOV_the_anti_soviet_trotskyist_center"]
        SOV_the_bloc_of_rights_and_trotskyites[["SOV_the_bloc_of_rights_and_trotskyites"]]
        SOV_the_centre["SOV_the_centre"]
        SOV_the_comintern[["SOV_the_comintern"]]
        SOV_the_military_conspiracy["SOV_the_military_conspiracy"]
        SOV_the_path_of_marxism_leninism(["SOV_the_path_of_marxism_leninism"])
        SOV_the_stalin_constitution["SOV_the_stalin_constitution"]
        SOV_the_workers_dictatorship["SOV_the_workers_dictatorship"]
        SOV_the_zinovyevite_terrorist_center["SOV_the_zinovyevite_terrorist_center"]
        SOV_third_five_year_plan["SOV_third_five_year_plan"]
        SOV_baltic_security --> SOV_claims_in_baltic
        SOV_baltic_security --> SOV_respect_baltic_self_determination
        SOV_claims_in_baltic --> SOV_claims_on_poland
        SOV_claims_in_baltic --> SOV_secure_leningrad
        SOV_claims_on_poland --> SOV_demand_eastern_poland
        SOV_finish_the_five_year_plan --> SOV_third_five_year_plan
        SOV_heavy_industry --> SOV_finish_the_five_year_plan
        SOV_industrial_modernization --> SOV_restoration_and_development
        SOV_infrastructure_effort_nsb --> SOV_finish_the_five_year_plan
        SOV_optimize_production_lines --> SOV_restoration_and_development
        SOV_reorganize_the_pc_of_heavy_industry --> SOV_industrial_modernization
        SOV_respect_baltic_self_determination --> SOV_claims_on_poland
        SOV_respect_baltic_self_determination --> SOV_secure_leningrad
        SOV_secure_leningrad --> SOV_control_scandinavia
        SOV_shift_to_armaments_production --> SOV_optimize_production_lines
        SOV_the_anti_soviet_trotskyist_center --> SOV_the_workers_dictatorship
        SOV_the_centre --> SOV_the_stalin_constitution
        SOV_the_comintern --> SOV_baltic_security
        SOV_the_military_conspiracy --> SOV_the_bloc_of_rights_and_trotskyites
        SOV_the_path_of_marxism_leninism --> SOV_the_centre
        SOV_the_path_of_marxism_leninism --> SOV_the_comintern
        SOV_the_stalin_constitution --> SOV_the_zinovyevite_terrorist_center
        SOV_the_workers_dictatorship --> SOV_the_military_conspiracy
        SOV_the_zinovyevite_terrorist_center --> SOV_the_anti_soviet_trotskyist_center
        SOV_third_five_year_plan --> SOV_reorganize_the_pc_of_heavy_industry
        SOV_third_five_year_plan --> SOV_shift_to_armaments_production
        SOV_claims_in_baltic x--x SOV_respect_baltic_self_determination
        SOV_reorganize_the_pc_of_heavy_industry x--x SOV_shift_to_armaments_production
    end
```

### Arc 17: Romanov russia scenario

The restoration arc: beaten but not defeated, the exiles unify around
the true Tsars, the black hundreds are embraced, the zemsky sobor is
reconvened and the Romanov reconstruction begins - through a civil war
for the crown that this arc tolerates longer than the standard cap.
The variant roll picks the old eastern empire overseas (CAN, USA) or
the Pacific empire (MAN, JAP); the ladder releases claims and incidents
at the crises rung and ultimatums plus join offers at peak.

**Telemetry labels**: `sc_goal`: can_on_sov, jap_on_sov, man_on_sov, sov_on_can, sov_on_jap, sov_on_man, sov_on_usa, usa_on_sov; `sc_justify`: sov_on_can, sov_on_jap, sov_on_man, sov_on_usa.

```mermaid
flowchart TD
    subgraph arc17
        SOV_an_empire_in_the_pacific[["SOV_an_empire_in_the_pacific"]]
        SOV_article_124["SOV_article_124"]
        SOV_beaten_but_not_defeated(["SOV_beaten_but_not_defeated"])
        SOV_consolidate_power["SOV_consolidate_power"]
        SOV_eastern_expansion["SOV_eastern_expansion"]
        SOV_embrace_the_black_hundreds[["SOV_embrace_the_black_hundreds"]]
        SOV_fascist_youth_union["SOV_fascist_youth_union"]
        SOV_intervention_in_the_americas["SOV_intervention_in_the_americas"]
        SOV_memories_of_1905["SOV_memories_of_1905"]
        SOV_muster_the_old_guard["SOV_muster_the_old_guard"]
        SOV_national_unification["SOV_national_unification"]
        SOV_organize_wreckers["SOV_organize_wreckers"]
        SOV_pacify_the_rim["SOV_pacify_the_rim"]
        SOV_rebuild_the_far_eastern_fleet["SOV_rebuild_the_far_eastern_fleet"]
        SOV_rebuild_the_savior_cathedral["SOV_rebuild_the_savior_cathedral"]
        SOV_reconvene_the_zemsky_sobor[["SOV_reconvene_the_zemsky_sobor"]]
        SOV_reformalize_the_role_of_the_patriarchate["SOV_reformalize_the_role_of_the_patriarchate"]
        SOV_reopen_novodevichi["SOV_reopen_novodevichi"]
        SOV_restore_the_old_eastern_empire[["SOV_restore_the_old_eastern_empire"]]
        SOV_romanov_reconstruction[["SOV_romanov_reconstruction"]]
        SOV_south_manchuria_railway["SOV_south_manchuria_railway"]
        SOV_the_eyes_fear["SOV_the_eyes_fear"]
        SOV_the_hands_do["SOV_the_hands_do"]
        SOV_the_lonely_island["SOV_the_lonely_island"]
        SOV_the_synod["SOV_the_synod"]
        SOV_the_true_tsars[["SOV_the_true_tsars"]]
        SOV_tolkachi["SOV_tolkachi"]
        SOV_unification_of_the_exiles[["SOV_unification_of_the_exiles"]]
        SOV_womens_fascist_movement["SOV_womens_fascist_movement"]
        SOV_article_124 --> SOV_reopen_novodevichi
        SOV_beaten_but_not_defeated --> SOV_article_124
        SOV_beaten_but_not_defeated --> SOV_unification_of_the_exiles
        SOV_consolidate_power --> SOV_reconvene_the_zemsky_sobor
        SOV_eastern_expansion --> SOV_intervention_in_the_americas
        SOV_embrace_the_black_hundreds --> SOV_fascist_youth_union
        SOV_embrace_the_black_hundreds --> SOV_muster_the_old_guard
        SOV_fascist_youth_union --> SOV_organize_wreckers
        SOV_fascist_youth_union --> SOV_south_manchuria_railway
        SOV_fascist_youth_union --> SOV_tolkachi
        SOV_intervention_in_the_americas --> SOV_restore_the_old_eastern_empire
        SOV_memories_of_1905 --> SOV_the_lonely_island
        SOV_muster_the_old_guard --> SOV_organize_wreckers
        SOV_muster_the_old_guard --> SOV_south_manchuria_railway
        SOV_muster_the_old_guard --> SOV_tolkachi
        SOV_national_unification --> SOV_embrace_the_black_hundreds
        SOV_organize_wreckers --> SOV_the_eyes_fear
        SOV_pacify_the_rim --> SOV_eastern_expansion
        SOV_pacify_the_rim --> SOV_rebuild_the_far_eastern_fleet
        SOV_rebuild_the_far_eastern_fleet --> SOV_memories_of_1905
        SOV_rebuild_the_savior_cathedral --> SOV_reformalize_the_role_of_the_patriarchate
        SOV_reconvene_the_zemsky_sobor --> SOV_romanov_reconstruction
        SOV_reformalize_the_role_of_the_patriarchate --> SOV_reconvene_the_zemsky_sobor
        SOV_reopen_novodevichi --> SOV_rebuild_the_savior_cathedral
        SOV_reopen_novodevichi --> SOV_the_synod
        SOV_romanov_reconstruction --> SOV_pacify_the_rim
        SOV_south_manchuria_railway --> SOV_the_eyes_fear
        SOV_the_eyes_fear --> SOV_the_hands_do
        SOV_the_hands_do --> SOV_consolidate_power
        SOV_the_lonely_island --> SOV_an_empire_in_the_pacific
        SOV_the_synod --> SOV_reformalize_the_role_of_the_patriarchate
        SOV_the_true_tsars --> SOV_embrace_the_black_hundreds
        SOV_tolkachi --> SOV_the_eyes_fear
        SOV_unification_of_the_exiles --> SOV_national_unification
        SOV_unification_of_the_exiles --> SOV_the_true_tsars
        SOV_unification_of_the_exiles --> SOV_womens_fascist_movement
        SOV_womens_fascist_movement --> SOV_embrace_the_black_hundreds
    end
```

## France

| # | Aggressor | Arc | Variant a | Variant b | Key focuses | Status |
|---|---|---|---|---|---|---|
| 5 | FRA | Napoleonic france scenario | BEL, HOL, LUX |  | `proclaim_the_third_empire`, `army_reform` | ready |
| 18 | FRA | Communist france scenario | ENG, GER | ITA, SPR | `form_the_popular_front`, `invite_communist_ministers`, `strengthen_the_unions`, `celebrate_the_commune`, `force_the_issue`, `revolution_to_the_utmost`, `destroy_the_counter_revolution`, `loyalty_to_the_cause`, `carry_the_revolution_north`, `carry_the_revolution_east`, `form_the_popular_front`, `invite_communist_ministers`, `strengthen_the_unions`, `celebrate_the_commune`, `force_the_issue`, `revolution_to_the_utmost`, `destroy_the_counter_revolution`, `loyalty_to_the_cause`, `carry_the_revolution_south`, `carry_the_revolution_west` | ready |

### Arc 5: Napoleonic france scenario

The non-historical arc: France leaves the Third Republic behind, restores an
empire, and presses its natural borders into the Low Countries. A single target
set (BEL, HOL, LUX) means no variant roll; the ladder releases claims and
incidents at the crises rung and ultimatums plus join offers at peak. Join
offers are filtered to states on France's continent that share its government.

**Telemetry labels**: `sc_goal`: bel_on_fra, fra_on_bel, fra_on_hol, fra_on_lux, hol_on_fra, lux_on_fra; `sc_justify`: fra_on_bel, fra_on_hol, fra_on_lux.

```mermaid
flowchart TD
    subgraph arc5
        FRA_aggressive_focus["FRA_aggressive_focus"]
        FRA_air_dominance["FRA_air_dominance"]
        FRA_air_ground_cooperation["FRA_air_ground_cooperation"]
        FRA_alpine_forts["FRA_alpine_forts"]
        FRA_army_reform[["FRA_army_reform"]]
        FRA_artillery_focus["FRA_artillery_focus"]
        FRA_battle_of_maneuver["FRA_battle_of_maneuver"]
        FRA_begin_rearmament(["FRA_begin_rearmament"])
        FRA_cas_focus["FRA_cas_focus"]
        FRA_defensive_focus["FRA_defensive_focus"]
        FRA_extend_the_maginot_line["FRA_extend_the_maginot_line"]
        FRA_firepower_kills["FRA_firepower_kills"]
        FRA_flying_artillery["FRA_flying_artillery"]
        FRA_fortification_focus["FRA_fortification_focus"]
        FRA_heavy_armor_focus["FRA_heavy_armor_focus"]
        FRA_infantry_focus["FRA_infantry_focus"]
        FRA_light_medium_armor["FRA_light_medium_armor"]
        FRA_mechanized_focus["FRA_mechanized_focus"]
        FRA_methodical_battle["FRA_methodical_battle"]
        FRA_motorized_focus["FRA_motorized_focus"]
        FRA_proclaim_the_third_empire[["FRA_proclaim_the_third_empire"]]
        FRA_repeal_the_law_of_exile["FRA_repeal_the_law_of_exile"]
        FRA_revise_the_constitution["FRA_revise_the_constitution"]
        FRA_revive_the_national_bloc(["FRA_revive_the_national_bloc"])
        FRA_the_council_of_rambouillet["FRA_the_council_of_rambouillet"]
        FRA_utilize_the_leagues["FRA_utilize_the_leagues"]
        FRA_aggressive_focus --> FRA_air_dominance
        FRA_aggressive_focus --> FRA_battle_of_maneuver
        FRA_air_dominance --> FRA_cas_focus
        FRA_air_ground_cooperation --> FRA_flying_artillery
        FRA_alpine_forts --> FRA_extend_the_maginot_line
        FRA_artillery_focus --> FRA_heavy_armor_focus
        FRA_battle_of_maneuver --> FRA_motorized_focus
        FRA_begin_rearmament --> FRA_aggressive_focus
        FRA_begin_rearmament --> FRA_defensive_focus
        FRA_cas_focus --> FRA_air_ground_cooperation
        FRA_defensive_focus --> FRA_firepower_kills
        FRA_defensive_focus --> FRA_methodical_battle
        FRA_extend_the_maginot_line --> FRA_army_reform
        FRA_firepower_kills --> FRA_infantry_focus
        FRA_flying_artillery --> FRA_army_reform
        FRA_fortification_focus --> FRA_alpine_forts
        FRA_heavy_armor_focus --> FRA_army_reform
        FRA_infantry_focus --> FRA_artillery_focus
        FRA_light_medium_armor --> FRA_army_reform
        FRA_mechanized_focus --> FRA_light_medium_armor
        FRA_methodical_battle --> FRA_fortification_focus
        FRA_motorized_focus --> FRA_mechanized_focus
        FRA_repeal_the_law_of_exile --> FRA_proclaim_the_third_empire
        FRA_revise_the_constitution --> FRA_repeal_the_law_of_exile
        FRA_revive_the_national_bloc --> FRA_utilize_the_leagues
        FRA_the_council_of_rambouillet --> FRA_revise_the_constitution
        FRA_utilize_the_leagues --> FRA_the_council_of_rambouillet
        FRA_aggressive_focus x--x FRA_defensive_focus
        FRA_air_dominance x--x FRA_battle_of_maneuver
        FRA_firepower_kills x--x FRA_methodical_battle
    end
```

### Arc 18: Communist france scenario

The revolution arc: France forms the Popular Front, invites communist
ministers, celebrates the Commune and forces the issue into a communist
government, then carries the revolution abroad. The variant roll picks
the northern and eastern capitals (ENG, GER) or the southern and
western ones (ITA, SPR); the ladder releases claims and incidents at
the crises rung and ultimatums plus join offers at peak. The arc holds
its clock until the regime change lands, and tolerates a longer civil
war than the standard cap while the revolution is fought for.

**Telemetry labels**: `sc_goal`: eng_on_fra, fra_on_eng, fra_on_ger, fra_on_ita, fra_on_spr, ger_on_fra, ita_on_fra, spr_on_fra; `sc_justify`: fra_on_eng, fra_on_ger, fra_on_ita, fra_on_spr.

```mermaid
flowchart TD
    subgraph arc18
        FRA_carry_the_revolution_east[["FRA_carry_the_revolution_east"]]
        FRA_carry_the_revolution_north[["FRA_carry_the_revolution_north"]]
        FRA_carry_the_revolution_south[["FRA_carry_the_revolution_south"]]
        FRA_carry_the_revolution_west[["FRA_carry_the_revolution_west"]]
        FRA_celebrate_the_commune[["FRA_celebrate_the_commune"]]
        FRA_destroy_the_counter_revolution[["FRA_destroy_the_counter_revolution"]]
        FRA_force_the_issue[["FRA_force_the_issue"]]
        FRA_form_the_popular_front(["FRA_form_the_popular_front"])
        FRA_invite_communist_ministers[["FRA_invite_communist_ministers"]]
        FRA_legal_equality["FRA_legal_equality"]
        FRA_loyalty_to_the_cause[["FRA_loyalty_to_the_cause"]]
        FRA_revolution_to_the_utmost[["FRA_revolution_to_the_utmost"]]
        FRA_strengthen_the_unions[["FRA_strengthen_the_unions"]]
        FRA_womens_suffrage["FRA_womens_suffrage"]
        FRA_carry_the_revolution_east --> FRA_carry_the_revolution_south
        FRA_carry_the_revolution_north --> FRA_carry_the_revolution_east
        FRA_carry_the_revolution_north --> FRA_carry_the_revolution_west
        FRA_carry_the_revolution_west --> FRA_carry_the_revolution_south
        FRA_celebrate_the_commune --> FRA_force_the_issue
        FRA_destroy_the_counter_revolution --> FRA_loyalty_to_the_cause
        FRA_force_the_issue --> FRA_revolution_to_the_utmost
        FRA_form_the_popular_front --> FRA_invite_communist_ministers
        FRA_invite_communist_ministers --> FRA_strengthen_the_unions
        FRA_invite_communist_ministers --> FRA_womens_suffrage
        FRA_legal_equality --> FRA_force_the_issue
        FRA_loyalty_to_the_cause --> FRA_carry_the_revolution_north
        FRA_revolution_to_the_utmost --> FRA_destroy_the_counter_revolution
        FRA_strengthen_the_unions --> FRA_celebrate_the_commune
        FRA_womens_suffrage --> FRA_legal_equality
    end
```

## United Kingdom

| # | Aggressor | Arc | Variant a | Variant b | Variant c | Variant d | Key focuses | Status |
|---|---|---|---|---|---|---|---|---|
| 6 | ENG | Monarchical great britain scenario | ITA, IRE | JAP, IRE | SOV, IRE | USA, IRE | `consolidate_the_british_isles`, `take_out_the_regia_marina`, `consolidate_the_british_isles`, `bring_the_dominions_back_into_the_fold`, `consolidate_the_british_isles`, `imperial_conscription`, `pre_empt_the_ideological_threat`, `consolidate_the_british_isles`, `unite_the_anglosphere` | ready |
| 19 | ENG | Communist britain scenario | GER | USA |  |  | `a_change_in_course`, `concessions_to_the_trade_unions`, `the_fate_of_the_royal_family`, `eliminate_the_upper_class`, `for_the_good_of_the_revolution`, `the_british_communist_alternative`, `liberate_the_home_of_marx`, `a_change_in_course`, `concessions_to_the_trade_unions`, `the_fate_of_the_royal_family`, `eliminate_the_upper_class`, `for_the_good_of_the_revolution`, `the_british_communist_alternative`, `crush_the_dream` | ready |

### Arc 6: Monarchical great britain scenario

The non-historical arc: Britain turns to the Crown, consolidates the Isles,
then presses its chosen rival among the great powers. The variant roll picks
the rival pair - Italy, Japan, the Soviets or the United States - always beside
Ireland; the ladder releases claims and incidents at the crises rung and
ultimatums plus join offers at peak.

**Telemetry labels**: `sc_goal`: eng_on_ire, eng_on_ita, eng_on_jap, eng_on_sov, eng_on_usa, ire_on_eng, ita_on_eng, jap_on_eng, sov_on_eng, usa_on_eng; `sc_justify`: eng_on_ire, eng_on_ita, eng_on_jap, eng_on_sov, eng_on_usa.

```mermaid
flowchart TD
    subgraph arc6
        ENG_a_change_in_course(["ENG_a_change_in_course"])
        ENG_alliance_with_germany["ENG_alliance_with_germany"]
        ENG_appeal_to_imperial_loyalists["ENG_appeal_to_imperial_loyalists"]
        ENG_bring_the_dominions_back_into_the_fold[["ENG_bring_the_dominions_back_into_the_fold"]]
        ENG_ceylon_forward_operating_base["ENG_ceylon_forward_operating_base"]
        ENG_consolidate_the_british_isles[["ENG_consolidate_the_british_isles"]]
        ENG_god_save_the_king["ENG_god_save_the_king"]
        ENG_imperial_conscription[["ENG_imperial_conscription"]]
        ENG_isolate_the_mediterranean_threat["ENG_isolate_the_mediterranean_threat"]
        ENG_noninterference_treaty_with_germany["ENG_noninterference_treaty_with_germany"]
        ENG_organize_the_blackshirts["ENG_organize_the_blackshirts"]
        ENG_pre_empt_the_ideological_threat[["ENG_pre_empt_the_ideological_threat"]]
        ENG_reassess_continental_commitments["ENG_reassess_continental_commitments"]
        ENG_take_out_the_regia_marina[["ENG_take_out_the_regia_marina"]]
        ENG_the_kings_party["ENG_the_kings_party"]
        ENG_unite_the_anglosphere[["ENG_unite_the_anglosphere"]]
        ENG_a_change_in_course --> ENG_organize_the_blackshirts
        ENG_a_change_in_course --> ENG_the_kings_party
        ENG_alliance_with_germany --> ENG_take_out_the_regia_marina
        ENG_appeal_to_imperial_loyalists --> ENG_bring_the_dominions_back_into_the_fold
        ENG_bring_the_dominions_back_into_the_fold --> ENG_unite_the_anglosphere
        ENG_ceylon_forward_operating_base --> ENG_imperial_conscription
        ENG_god_save_the_king --> ENG_appeal_to_imperial_loyalists
        ENG_god_save_the_king --> ENG_ceylon_forward_operating_base
        ENG_god_save_the_king --> ENG_consolidate_the_british_isles
        ENG_imperial_conscription --> ENG_pre_empt_the_ideological_threat
        ENG_imperial_conscription --> ENG_unite_the_anglosphere
        ENG_isolate_the_mediterranean_threat --> ENG_alliance_with_germany
        ENG_isolate_the_mediterranean_threat --> ENG_noninterference_treaty_with_germany
        ENG_noninterference_treaty_with_germany --> ENG_take_out_the_regia_marina
        ENG_organize_the_blackshirts --> ENG_god_save_the_king
        ENG_reassess_continental_commitments --> ENG_isolate_the_mediterranean_threat
        ENG_take_out_the_regia_marina --> ENG_pre_empt_the_ideological_threat
        ENG_the_kings_party --> ENG_god_save_the_king
        ENG_the_kings_party --> ENG_reassess_continental_commitments
        ENG_alliance_with_germany x--x ENG_noninterference_treaty_with_germany
        ENG_organize_the_blackshirts x--x ENG_the_kings_party
    end
```

### Arc 19: Communist britain scenario

The revolution arc: Britain takes a change in course, concedes to the
trade unions, settles accounts with the royal family and the upper
class, and emerges under a communist government - then carries the
revolution to Germany in variant A or across the Atlantic to the
United States in variant B. The ladder releases claims and incidents
at the crises rung and ultimatums plus join offers at peak. The arc
holds its clock until the regime change lands.

**Telemetry labels**: `sc_goal`: eng_on_ger, eng_on_usa, ger_on_eng, usa_on_eng; `sc_justify`: eng_on_ger, eng_on_usa.

```mermaid
flowchart TD
    subgraph arc19
        ENG_a_change_in_course(["ENG_a_change_in_course"])
        ENG_bermuda_invasion_launch_point["ENG_bermuda_invasion_launch_point"]
        ENG_concessions_to_the_trade_unions[["ENG_concessions_to_the_trade_unions"]]
        ENG_crush_the_dream[["ENG_crush_the_dream"]]
        ENG_eliminate_the_upper_class[["ENG_eliminate_the_upper_class"]]
        ENG_enforce_decolonization["ENG_enforce_decolonization"]
        ENG_for_the_good_of_the_revolution[["ENG_for_the_good_of_the_revolution"]]
        ENG_liberate_the_home_of_marx[["ENG_liberate_the_home_of_marx"]]
        ENG_preparing_the_second_front["ENG_preparing_the_second_front"]
        ENG_reach_out_across_the_channel["ENG_reach_out_across_the_channel"]
        ENG_tackle_capitalism(["ENG_tackle_capitalism"])
        ENG_tackle_fascism(["ENG_tackle_fascism"])
        ENG_the_british_communist_alternative[["ENG_the_british_communist_alternative"]]
        ENG_the_fate_of_the_royal_family[["ENG_the_fate_of_the_royal_family"]]
        ENG_the_one_true_revolution["ENG_the_one_true_revolution"]
        ENG_a_change_in_course --> ENG_concessions_to_the_trade_unions
        ENG_bermuda_invasion_launch_point --> ENG_crush_the_dream
        ENG_concessions_to_the_trade_unions --> ENG_eliminate_the_upper_class
        ENG_concessions_to_the_trade_unions --> ENG_the_fate_of_the_royal_family
        ENG_eliminate_the_upper_class --> ENG_for_the_good_of_the_revolution
        ENG_enforce_decolonization --> ENG_the_one_true_revolution
        ENG_for_the_good_of_the_revolution --> ENG_the_british_communist_alternative
        ENG_preparing_the_second_front --> ENG_liberate_the_home_of_marx
        ENG_reach_out_across_the_channel --> ENG_the_one_true_revolution
        ENG_tackle_capitalism --> ENG_bermuda_invasion_launch_point
        ENG_tackle_fascism --> ENG_preparing_the_second_front
        ENG_the_british_communist_alternative --> ENG_enforce_decolonization
        ENG_the_british_communist_alternative --> ENG_reach_out_across_the_channel
        ENG_the_fate_of_the_royal_family --> ENG_for_the_good_of_the_revolution
        ENG_the_one_true_revolution --> ENG_liberate_the_home_of_marx
        ENG_enforce_decolonization x--x ENG_reach_out_across_the_channel
        ENG_tackle_capitalism x--x ENG_tackle_fascism
    end
```

## Poland

| # | Aggressor | Arc | Variant a | Variant b | Key focuses | Status |
|---|---|---|---|---|---|---|
| 8 | POL | Sanation revanchism scenario | LIT, LAT, EST | CZE, LIT | `complete_april_constitution`, `polish_militarism`, `consolidate_sanation_government`, `the_sanation_right`, `second_man_of_the_state`, `ozon`, `polish_revanchism`, `lithuanian_annexation`, `baltic_ultimatums`, `complete_april_constitution`, `polish_militarism`, `consolidate_sanation_government`, `the_sanation_right`, `second_man_of_the_state`, `ozon`, `polish_revanchism`, `pan_slavic_revanchism`, `annex_czech` | ready |

### Arc 8: Sanation revanchism scenario

The Sanation arc: Poland completes the April constitution, consolidates the
Sanation government around the colonels, and turns outward. The variant roll
picks the Baltic trio (LIT, LAT, EST) or the southern pair (CZE, LIT); the
ladder releases claims and incidents at the crises rung and ultimatums plus
join offers at peak.

**Telemetry labels**: `sc_goal`: cze_on_pol, est_on_pol, lat_on_pol, lit_on_pol, pol_on_cze, pol_on_est, pol_on_lat, pol_on_lit; `sc_justify`: pol_on_cze, pol_on_est, pol_on_lat, pol_on_lit.

```mermaid
flowchart TD
    subgraph arc8
        POL_annex_czech[["POL_annex_czech"]]
        POL_baltic_ultimatums[["POL_baltic_ultimatums"]]
        POL_common_organization_of_society(["POL_common_organization_of_society"])
        POL_complete_april_constitution(["POL_complete_april_constitution"])
        POL_consolidate_sanation_government[["POL_consolidate_sanation_government"]]
        POL_draw_closer_to_britain["POL_draw_closer_to_britain"]
        POL_internationalism(["POL_internationalism"])
        POL_liberalism_focus["POL_liberalism_focus"]
        POL_lithuanian_annexation[["POL_lithuanian_annexation"]]
        POL_ozon[["POL_ozon"]]
        POL_pan_slavic_revanchism[["POL_pan_slavic_revanchism"]]
        POL_polish_militarism[["POL_polish_militarism"]]
        POL_polish_revanchism[["POL_polish_revanchism"]]
        POL_second_man_of_the_state[["POL_second_man_of_the_state"]]
        POL_the_castle["POL_the_castle"]
        POL_the_sanation_left["POL_the_sanation_left"]
        POL_the_sanation_right[["POL_the_sanation_right"]]
        POL_complete_april_constitution --> POL_polish_militarism
        POL_consolidate_sanation_government --> POL_the_castle
        POL_consolidate_sanation_government --> POL_the_sanation_left
        POL_consolidate_sanation_government --> POL_the_sanation_right
        POL_internationalism --> POL_liberalism_focus
        POL_liberalism_focus --> POL_draw_closer_to_britain
        POL_lithuanian_annexation --> POL_baltic_ultimatums
        POL_ozon --> POL_polish_revanchism
        POL_pan_slavic_revanchism --> POL_annex_czech
        POL_polish_militarism --> POL_consolidate_sanation_government
        POL_polish_revanchism --> POL_baltic_ultimatums
        POL_polish_revanchism --> POL_lithuanian_annexation
        POL_polish_revanchism --> POL_pan_slavic_revanchism
        POL_second_man_of_the_state --> POL_ozon
        POL_the_sanation_right --> POL_second_man_of_the_state
    end
```

## Romania

| # | Aggressor | Arc | Variant a | Variant b | Key focuses | Status |
|---|---|---|---|---|---|---|
| 9 | ROM | Balkan dominance scenario | BUL, HUN | BUL, GRE, TUR | `balkans_dominance`, `puppet_bulgaria`, `align_hungary`, `balkans_dominance`, `puppet_bulgaria`, `secure_greece`, `secure_the_bosporus` | ready |

### Arc 9: Balkan dominance scenario

The Balkan arc: Romania drops the Greater Romania defence line, moves on
Bulgaria first, then turns on the neighbour the roll names - Hungary in
variant A, or Greece and the straits in variant B. The ladder releases
claims and incidents at the crises rung and ultimatums plus join offers
at peak.

**Telemetry labels**: `sc_goal`: bul_on_rom, gre_on_rom, hun_on_rom, rom_on_bul, rom_on_gre, rom_on_hun, rom_on_tur, tur_on_rom; `sc_justify`: rom_on_bul, rom_on_gre, rom_on_hun, rom_on_tur.

```mermaid
flowchart TD
    subgraph arc9
        ROM_align_hungary[["ROM_align_hungary"]]
        ROM_balkans_dominance(["ROM_balkans_dominance"])
        ROM_puppet_bulgaria[["ROM_puppet_bulgaria"]]
        ROM_secure_greece[["ROM_secure_greece"]]
        ROM_secure_the_bosporus[["ROM_secure_the_bosporus"]]
        ROM_balkans_dominance --> ROM_align_hungary
        ROM_balkans_dominance --> ROM_puppet_bulgaria
        ROM_puppet_bulgaria --> ROM_secure_greece
        ROM_secure_greece --> ROM_secure_the_bosporus
    end
```

## Hungary

| # | Aggressor | Arc | Variant a | Variant b | Key focuses | Status |
|---|---|---|---|---|---|---|
| 10 | HUN | Habsburg restoration scenario | AUS | AUS, CZE | `balanced_budget`, `strengthen_the_monarchists`, `elect_a_king`, `invite_the_habsburg_prince`, `take_austria_by_force` | ready |

### Arc 10: Habsburg restoration scenario

The restoration arc: Hungary balances its budget, strengthens the
monarchists, elects a king and invites the Habsburg prince home, then
moves on Austria before anyone else can take it. The variant roll picks
Austria alone or Austria with Czechoslovakia; the ladder releases claims
and incidents at the crises rung and ultimatums plus join offers at peak.
The fast ladder is deliberate: the arc must act before Berlin
consumes Austria itself.

**Telemetry labels**: `sc_goal`: aus_on_hun, cze_on_hun, hun_on_aus, hun_on_cze; `sc_justify`: hun_on_aus, hun_on_cze.

```mermaid
flowchart TD
    subgraph arc10
        HUN_balanced_budget(["HUN_balanced_budget"])
        HUN_elect_a_king[["HUN_elect_a_king"]]
        HUN_invite_the_habsburg_prince[["HUN_invite_the_habsburg_prince"]]
        HUN_strengthen_the_monarchists[["HUN_strengthen_the_monarchists"]]
        HUN_take_austria_by_force[["HUN_take_austria_by_force"]]
        HUN_balanced_budget --> HUN_strengthen_the_monarchists
        HUN_elect_a_king --> HUN_invite_the_habsburg_prince
        HUN_invite_the_habsburg_prince --> HUN_take_austria_by_force
        HUN_strengthen_the_monarchists --> HUN_elect_a_king
    end
```

## Persia

| # | Aggressor | Arc | Variant a | Variant b | Key focuses | Status |
|---|---|---|---|---|---|---|
| 11 | PER | Pahlavi imperium scenario | AFG | AFG, IRQ | `the_pahlavi_imperium`, `legacy_of_greatness`, `assessing_the_opposition`, `imperial_expansionism`, `tehran_moscow_pact`, `demand_afghan_territory`, `war_plan_darius`, `usurp_afghanistan`, `the_pahlavi_imperium`, `legacy_of_greatness`, `assessing_the_opposition`, `imperial_expansionism`, `tehran_moscow_pact`, `demand_afghan_territory`, `demand_iraqi_territory`, `war_plan_cambyses`, `path_through_iraq` | ready |

### Arc 11: Pahlavi imperium scenario

The imperial arc: Persia takes the Pahlavi imperium road, assesses the
opposition, and turns expansionist with a pact signed in Tehran. The
variant roll picks Afghanistan alone or Afghanistan with Iraq; the
ladder releases claims and incidents at the crises rung and ultimatums
plus join offers at peak.

**Telemetry labels**: `sc_goal`: afg_on_per, irq_on_per, per_on_afg, per_on_irq; `sc_justify`: per_on_afg, per_on_irq.

```mermaid
flowchart TD
    subgraph arc11
        PER_assessing_the_opposition[["PER_assessing_the_opposition"]]
        PER_demand_afghan_territory[["PER_demand_afghan_territory"]]
        PER_demand_iraqi_territory[["PER_demand_iraqi_territory"]]
        PER_imperial_expansionism[["PER_imperial_expansionism"]]
        PER_legacy_of_greatness[["PER_legacy_of_greatness"]]
        PER_path_through_iraq[["PER_path_through_iraq"]]
        PER_tehran_moscow_pact[["PER_tehran_moscow_pact"]]
        PER_the_pahlavi_imperium(["PER_the_pahlavi_imperium"])
        PER_usurp_afghanistan[["PER_usurp_afghanistan"]]
        PER_war_plan_cambyses[["PER_war_plan_cambyses"]]
        PER_war_plan_darius[["PER_war_plan_darius"]]
        PER_assessing_the_opposition --> PER_imperial_expansionism
        PER_demand_afghan_territory --> PER_war_plan_cambyses
        PER_demand_afghan_territory --> PER_war_plan_darius
        PER_demand_iraqi_territory --> PER_war_plan_cambyses
        PER_demand_iraqi_territory --> PER_war_plan_darius
        PER_imperial_expansionism --> PER_tehran_moscow_pact
        PER_legacy_of_greatness --> PER_assessing_the_opposition
        PER_tehran_moscow_pact --> PER_demand_afghan_territory
        PER_tehran_moscow_pact --> PER_demand_iraqi_territory
        PER_the_pahlavi_imperium --> PER_legacy_of_greatness
        PER_war_plan_cambyses --> PER_path_through_iraq
        PER_war_plan_darius --> PER_usurp_afghanistan
    end
```

## Turkey

| # | Aggressor | Arc | Variant a | Variant b | Key focuses | Status |
|---|---|---|---|---|---|---|
| 13 | TUR | Ottoman restoration scenario | GRE, IRQ | GRE, YUG | `pivot_to_the_past`, `purge_the_kemalists`, `restore_the_divan`, `return_of_the_sultan`, `reclaim_macedonia`, `secure_the_iraqi_oil`, `pivot_to_the_past`, `purge_the_kemalists`, `restore_the_divan`, `return_of_the_sultan`, `reclaim_macedonia`, `press_the_austro_hungarian_claim` | ready |

### Arc 13: Ottoman restoration scenario

The restoration arc: Turkey pivots to the past, purges the Kemalists,
restores the divan and returns the sultan, whose restored government is
what carries the imperial claims that follow. The variant roll picks
the southern pair (GRE, IRQ) or the Balkan pair (GRE, YUG); the ladder
releases claims and incidents at the crises rung and ultimatums plus
join offers at peak. The long ladder matches the deep tree: the crown
focuses sit near the end of a long democratic trunk. No civil-war cap
override is declared: the trunk's flip comes from focus rewards, not a
scripted civil war.

**Telemetry labels**: `sc_goal`: gre_on_tur, irq_on_tur, tur_on_gre, tur_on_irq, tur_on_yug, yug_on_tur; `sc_justify`: tur_on_gre, tur_on_irq, tur_on_yug.

```mermaid
flowchart TD
    subgraph arc13
        TUR_a_common_destiny_for_all_of_turkey["TUR_a_common_destiny_for_all_of_turkey"]
        TUR_abuse_the_office_of_soil_products["TUR_abuse_the_office_of_soil_products"]
        TUR_approve_the_funkplan["TUR_approve_the_funkplan"]
        TUR_assess_our_future["TUR_assess_our_future"]
        TUR_continue_the_policy_of_etatism["TUR_continue_the_policy_of_etatism"]
        TUR_cooperate_with_the_debt_council["TUR_cooperate_with_the_debt_council"]
        TUR_create_the_turkish_workers_militia["TUR_create_the_turkish_workers_militia"]
        TUR_deal_for_the_oniki_islands["TUR_deal_for_the_oniki_islands"]
        TUR_democratic_capstone_focus["TUR_democratic_capstone_focus"]
        TUR_democratic_transition_focus["TUR_democratic_transition_focus"]
        TUR_expanding_our_armaments["TUR_expanding_our_armaments"]
        TUR_fatherland_first["TUR_fatherland_first"]
        TUR_form_the_redshirts["TUR_form_the_redshirts"]
        TUR_fully_integrate_the_is_bank["TUR_fully_integrate_the_is_bank"]
        TUR_georgian_manganese_extraction["TUR_georgian_manganese_extraction"]
        TUR_halk_ve_devlet["TUR_halk_ve_devlet"]
        TUR_holding_our_first_multi_party_election["TUR_holding_our_first_multi_party_election"]
        TUR_hunt_down_fifth_columnist_islamists["TUR_hunt_down_fifth_columnist_islamists"]
        TUR_integrate_the_fascist_council["TUR_integrate_the_fascist_council"]
        TUR_intervene_in_the_spanish_civil_war["TUR_intervene_in_the_spanish_civil_war"]
        TUR_invite_german_officers_to_izmir["TUR_invite_german_officers_to_izmir"]
        TUR_join_the_axis["TUR_join_the_axis"]
        TUR_kemalism_and_the_modern_movement["TUR_kemalism_and_the_modern_movement"]
        TUR_kemalist_socialist_theory["TUR_kemalist_socialist_theory"]
        TUR_lift_the_ban_on_other_political_parties["TUR_lift_the_ban_on_other_political_parties"]
        TUR_loosen_the_laws_on_secularism["TUR_loosen_the_laws_on_secularism"]
        TUR_patriotism_over_internationalism["TUR_patriotism_over_internationalism"]
        TUR_peace_at_home["TUR_peace_at_home"]
        TUR_peace_in_the_world["TUR_peace_in_the_world"]
        TUR_permit_regional_elections["TUR_permit_regional_elections"]
        TUR_pivot_to_the_past[["TUR_pivot_to_the_past"]]
        TUR_press_the_austro_hungarian_claim[["TUR_press_the_austro_hungarian_claim"]]
        TUR_privatize_our_infrastructure["TUR_privatize_our_infrastructure"]
        TUR_privatize_the_anadolu_agency["TUR_privatize_the_anadolu_agency"]
        TUR_purchase_italian_light_tanks["TUR_purchase_italian_light_tanks"]
        TUR_purge_the_kemalists[["TUR_purge_the_kemalists"]]
        TUR_purify_the_diyanet["TUR_purify_the_diyanet"]
        TUR_ratify_the_six_arrows["TUR_ratify_the_six_arrows"]
        TUR_rebuilding_our_nation["TUR_rebuilding_our_nation"]
        TUR_reclaim_macedonia[["TUR_reclaim_macedonia"]]
        TUR_rehabilitate_the_kadro_movement["TUR_rehabilitate_the_kadro_movement"]
        TUR_reinvigorate_turkish_nationalism["TUR_reinvigorate_turkish_nationalism"]
        TUR_restack_the_officer_corps["TUR_restack_the_officer_corps"]
        TUR_restore_the_divan[["TUR_restore_the_divan"]]
        TUR_return_of_the_sultan[["TUR_return_of_the_sultan"]]
        TUR_revive_turkish_revolutionism["TUR_revive_turkish_revolutionism"]
        TUR_salt_the_scars_of_the_great_war["TUR_salt_the_scars_of_the_great_war"]
        TUR_secure_the_iraqi_oil[["TUR_secure_the_iraqi_oil"]]
        TUR_the_clodius_agreement["TUR_the_clodius_agreement"]
        TUR_the_german_turkish_friendship_treaty(["TUR_the_german_turkish_friendship_treaty"])
        TUR_the_guardians_of_kemalism["TUR_the_guardians_of_kemalism"]
        TUR_the_hatay_issue["TUR_the_hatay_issue"]
        TUR_the_italo_turkish_naval_academy["TUR_the_italo_turkish_naval_academy"]
        TUR_the_montreux_convention(["TUR_the_montreux_convention"])
        TUR_the_pontic_redoubt["TUR_the_pontic_redoubt"]
        TUR_the_sanayiciler["TUR_the_sanayiciler"]
        TUR_the_second_five_year_plan["TUR_the_second_five_year_plan"]
        TUR_the_sun_language_theory["TUR_the_sun_language_theory"]
        TUR_the_tuz_golu_training_facility["TUR_the_tuz_golu_training_facility"]
        TUR_turk_ulusu["TUR_turk_ulusu"]
        TUR_turkish_state_railways["TUR_turkish_state_railways"]
        TUR_utilize_foreign_capital["TUR_utilize_foreign_capital"]
        TUR_variant_turkish_tax_focus["TUR_variant_turkish_tax_focus"]
        TUR_a_common_destiny_for_all_of_turkey --> TUR_hunt_down_fifth_columnist_islamists
        TUR_approve_the_funkplan --> TUR_invite_german_officers_to_izmir
        TUR_assess_our_future --> TUR_the_hatay_issue
        TUR_continue_the_policy_of_etatism --> TUR_ratify_the_six_arrows
        TUR_continue_the_policy_of_etatism --> TUR_revive_turkish_revolutionism
        TUR_cooperate_with_the_debt_council --> TUR_utilize_foreign_capital
        TUR_create_the_turkish_workers_militia --> TUR_halk_ve_devlet
        TUR_deal_for_the_oniki_islands --> TUR_salt_the_scars_of_the_great_war
        TUR_democratic_capstone_focus --> TUR_pivot_to_the_past
        TUR_democratic_transition_focus --> TUR_expanding_our_armaments
        TUR_democratic_transition_focus --> TUR_permit_regional_elections
        TUR_expanding_our_armaments --> TUR_privatize_our_infrastructure
        TUR_fatherland_first --> TUR_abuse_the_office_of_soil_products
        TUR_fatherland_first --> TUR_deal_for_the_oniki_islands
        TUR_form_the_redshirts --> TUR_deal_for_the_oniki_islands
        TUR_fully_integrate_the_is_bank --> TUR_privatize_the_anadolu_agency
        TUR_fully_integrate_the_is_bank --> TUR_ratify_the_six_arrows
        TUR_georgian_manganese_extraction --> TUR_salt_the_scars_of_the_great_war
        TUR_halk_ve_devlet --> TUR_georgian_manganese_extraction
        TUR_holding_our_first_multi_party_election --> TUR_democratic_transition_focus
        TUR_hunt_down_fifth_columnist_islamists --> TUR_salt_the_scars_of_the_great_war
        TUR_integrate_the_fascist_council --> TUR_fatherland_first
        TUR_integrate_the_fascist_council --> TUR_form_the_redshirts
        TUR_integrate_the_fascist_council --> TUR_restack_the_officer_corps
        TUR_intervene_in_the_spanish_civil_war --> TUR_a_common_destiny_for_all_of_turkey
        TUR_invite_german_officers_to_izmir --> TUR_join_the_axis
        TUR_join_the_axis --> TUR_the_tuz_golu_training_facility
        TUR_kemalism_and_the_modern_movement --> TUR_integrate_the_fascist_council
        TUR_kemalism_and_the_modern_movement --> TUR_intervene_in_the_spanish_civil_war
        TUR_kemalist_socialist_theory --> TUR_intervene_in_the_spanish_civil_war
        TUR_kemalist_socialist_theory --> TUR_patriotism_over_internationalism
        TUR_lift_the_ban_on_other_political_parties --> TUR_holding_our_first_multi_party_election
        TUR_loosen_the_laws_on_secularism --> TUR_purify_the_diyanet
        TUR_patriotism_over_internationalism --> TUR_create_the_turkish_workers_militia
        TUR_peace_at_home --> TUR_turkish_state_railways
        TUR_peace_in_the_world --> TUR_democratic_capstone_focus
        TUR_permit_regional_elections --> TUR_privatize_our_infrastructure
        TUR_pivot_to_the_past --> TUR_purge_the_kemalists
        TUR_privatize_our_infrastructure --> TUR_democratic_capstone_focus
        TUR_privatize_the_anadolu_agency --> TUR_lift_the_ban_on_other_political_parties
        TUR_purchase_italian_light_tanks --> TUR_the_italo_turkish_naval_academy
        TUR_purge_the_kemalists --> TUR_rebuilding_our_nation
        TUR_purge_the_kemalists --> TUR_restore_the_divan
        TUR_purify_the_diyanet --> TUR_restack_the_officer_corps
        TUR_ratify_the_six_arrows --> TUR_assess_our_future
        TUR_ratify_the_six_arrows --> TUR_peace_at_home
        TUR_ratify_the_six_arrows --> TUR_privatize_the_anadolu_agency
        TUR_ratify_the_six_arrows --> TUR_revive_turkish_revolutionism
        TUR_ratify_the_six_arrows --> TUR_the_sanayiciler
        TUR_rebuilding_our_nation --> TUR_return_of_the_sultan
        TUR_reclaim_macedonia --> TUR_press_the_austro_hungarian_claim
        TUR_rehabilitate_the_kadro_movement --> TUR_kemalism_and_the_modern_movement
        TUR_rehabilitate_the_kadro_movement --> TUR_kemalist_socialist_theory
        TUR_reinvigorate_turkish_nationalism --> TUR_loosen_the_laws_on_secularism
        TUR_reinvigorate_turkish_nationalism --> TUR_the_second_five_year_plan
        TUR_reinvigorate_turkish_nationalism --> TUR_the_sun_language_theory
        TUR_restack_the_officer_corps --> TUR_fatherland_first
        TUR_restack_the_officer_corps --> TUR_the_pontic_redoubt
        TUR_restore_the_divan --> TUR_return_of_the_sultan
        TUR_return_of_the_sultan --> TUR_reclaim_macedonia
        TUR_revive_turkish_revolutionism --> TUR_rehabilitate_the_kadro_movement
        TUR_revive_turkish_revolutionism --> TUR_reinvigorate_turkish_nationalism
        TUR_the_clodius_agreement --> TUR_approve_the_funkplan
        TUR_the_clodius_agreement --> TUR_purchase_italian_light_tanks
        TUR_the_german_turkish_friendship_treaty --> TUR_the_clodius_agreement
        TUR_the_guardians_of_kemalism --> TUR_turk_ulusu
        TUR_the_guardians_of_kemalism --> TUR_variant_turkish_tax_focus
        TUR_the_hatay_issue --> TUR_peace_in_the_world
        TUR_the_hatay_issue --> TUR_turk_ulusu
        TUR_the_italo_turkish_naval_academy --> TUR_join_the_axis
        TUR_the_montreux_convention --> TUR_continue_the_policy_of_etatism
        TUR_the_montreux_convention --> TUR_fully_integrate_the_is_bank
        TUR_the_pontic_redoubt --> TUR_abuse_the_office_of_soil_products
        TUR_the_sanayiciler --> TUR_cooperate_with_the_debt_council
        TUR_the_second_five_year_plan --> TUR_the_guardians_of_kemalism
        TUR_the_second_five_year_plan --> TUR_the_sun_language_theory
        TUR_the_sun_language_theory --> TUR_the_pontic_redoubt
        TUR_the_sun_language_theory --> TUR_variant_turkish_tax_focus
        TUR_the_tuz_golu_training_facility --> TUR_secure_the_iraqi_oil
        TUR_turk_ulusu --> TUR_abuse_the_office_of_soil_products
        TUR_turkish_state_railways --> TUR_the_guardians_of_kemalism
        TUR_turkish_state_railways --> TUR_the_second_five_year_plan
        TUR_utilize_foreign_capital --> TUR_democratic_transition_focus
        TUR_variant_turkish_tax_focus --> TUR_the_pontic_redoubt
        TUR_variant_turkish_tax_focus --> TUR_turk_ulusu
        TUR_continue_the_policy_of_etatism x--x TUR_fully_integrate_the_is_bank
        TUR_kemalism_and_the_modern_movement x--x TUR_kemalist_socialist_theory
        TUR_peace_at_home x--x TUR_revive_turkish_revolutionism
        TUR_rehabilitate_the_kadro_movement x--x TUR_reinvigorate_turkish_nationalism
    end
```

## Brazil

| # | Aggressor | Arc | Variant a | Variant b | Key focuses | Status |
|---|---|---|---|---|---|---|
| 14 | BRA | Estado novo scenario | BOL, URG | BOL, CHL | `tribunal_de_seguranca_nacional`, `ensure_continued_military_support`, `estado_novo`, `the_polaca`, `domination_of_the_americas`, `attack_bolivia`, `tribunal_de_seguranca_nacional`, `ensure_continued_military_support`, `estado_novo`, `the_polaca`, `domination_of_the_americas`, `attack_bolivia`, `attack_chile` | ready |

### Arc 14: Estado novo scenario

The Estado Novo arc: Brazil builds the national security tribunal,
keeps the military's support and proclaims the new state under Vargas,
whose restored government then carries the domination of the Americas
southward. The variant roll picks the River Plate pair (BOL, URG) or
the Pacific pair (BOL, CHL); the ladder releases claims and incidents
at the crises rung and ultimatums plus join offers at peak. The arc
holds its clock until the regime change lands: Brazil starts
democratic, and the domination focuses ask for the new government.

**Telemetry labels**: `sc_goal`: bol_on_bra, bra_on_bol, bra_on_chl, bra_on_urg, chl_on_bra, urg_on_bra; `sc_justify`: bra_on_bol, bra_on_chl, bra_on_urg.

```mermaid
flowchart TD
    subgraph arc14
        BRA_anaue(["BRA_anaue"])
        BRA_attack_bolivia[["BRA_attack_bolivia"]]
        BRA_attack_chile[["BRA_attack_chile"]]
        BRA_ban_political_parties["BRA_ban_political_parties"]
        BRA_brazil_integral["BRA_brazil_integral"]
        BRA_cohen_plan["BRA_cohen_plan"]
        BRA_constitutional_monarchy["BRA_constitutional_monarchy"]
        BRA_decree_no_37["BRA_decree_no_37"]
        BRA_demand_portugese_submission["BRA_demand_portugese_submission"]
        BRA_demand_portugese_territory["BRA_demand_portugese_territory"]
        BRA_departamento_feminino["BRA_departamento_feminino"]
        BRA_domination_of_the_americas[["BRA_domination_of_the_americas"]]
        BRA_empire_of_brazil["BRA_empire_of_brazil"]
        BRA_ensure_continued_military_support[["BRA_ensure_continued_military_support"]]
        BRA_establish_psad["BRA_establish_psad"]
        BRA_estado_novo[["BRA_estado_novo"]]
        BRA_ethical_internationalism["BRA_ethical_internationalism"]
        BRA_federal_employment_plan["BRA_federal_employment_plan"]
        BRA_guyana_crisis["BRA_guyana_crisis"]
        BRA_in_vargas_we_trust["BRA_in_vargas_we_trust"]
        BRA_integrity_of_the_fatherland["BRA_integrity_of_the_fatherland"]
        BRA_paraguay_intervention["BRA_paraguay_intervention"]
        BRA_petropolis_line["BRA_petropolis_line"]
        BRA_reclaim_territory_in_south_america["BRA_reclaim_territory_in_south_america"]
        BRA_reject_cosmopolitanism["BRA_reject_cosmopolitanism"]
        BRA_restoration_of_honor["BRA_restoration_of_honor"]
        BRA_restore_the_coffee_barons["BRA_restore_the_coffee_barons"]
        BRA_reward_army_loyalty["BRA_reward_army_loyalty"]
        BRA_romanticize_the_old_empire(["BRA_romanticize_the_old_empire"])
        BRA_secure_our_borders["BRA_secure_our_borders"]
        BRA_the_polaca[["BRA_the_polaca"]]
        BRA_tribunal_de_seguranca_nacional(["BRA_tribunal_de_seguranca_nacional"])
        BRA_undermine_democracy["BRA_undermine_democracy"]
        BRA_use_the_national_security_law["BRA_use_the_national_security_law"]
        BRA_vassouras_line["BRA_vassouras_line"]
        BRA_work_with_the_integralists["BRA_work_with_the_integralists"]
        BRA_anaue --> BRA_departamento_feminino
        BRA_anaue --> BRA_reject_cosmopolitanism
        BRA_attack_bolivia --> BRA_attack_chile
        BRA_ban_political_parties --> BRA_decree_no_37
        BRA_ban_political_parties --> BRA_federal_employment_plan
        BRA_brazil_integral --> BRA_ethical_internationalism
        BRA_cohen_plan --> BRA_estado_novo
        BRA_constitutional_monarchy --> BRA_undermine_democracy
        BRA_decree_no_37 --> BRA_reward_army_loyalty
        BRA_demand_portugese_submission --> BRA_restoration_of_honor
        BRA_demand_portugese_territory --> BRA_restoration_of_honor
        BRA_departamento_feminino --> BRA_in_vargas_we_trust
        BRA_departamento_feminino --> BRA_integrity_of_the_fatherland
        BRA_domination_of_the_americas --> BRA_guyana_crisis
        BRA_empire_of_brazil --> BRA_demand_portugese_submission
        BRA_empire_of_brazil --> BRA_demand_portugese_territory
        BRA_empire_of_brazil --> BRA_reclaim_territory_in_south_america
        BRA_ensure_continued_military_support --> BRA_cohen_plan
        BRA_ensure_continued_military_support --> BRA_estado_novo
        BRA_establish_psad --> BRA_decree_no_37
        BRA_establish_psad --> BRA_federal_employment_plan
        BRA_estado_novo --> BRA_the_polaca
        BRA_ethical_internationalism --> BRA_domination_of_the_americas
        BRA_federal_employment_plan --> BRA_reward_army_loyalty
        BRA_guyana_crisis --> BRA_attack_bolivia
        BRA_guyana_crisis --> BRA_paraguay_intervention
        BRA_in_vargas_we_trust --> BRA_brazil_integral
        BRA_integrity_of_the_fatherland --> BRA_brazil_integral
        BRA_paraguay_intervention --> BRA_attack_chile
        BRA_petropolis_line --> BRA_restore_the_coffee_barons
        BRA_reclaim_territory_in_south_america --> BRA_restoration_of_honor
        BRA_reject_cosmopolitanism --> BRA_in_vargas_we_trust
        BRA_reject_cosmopolitanism --> BRA_integrity_of_the_fatherland
        BRA_restoration_of_honor --> BRA_secure_our_borders
        BRA_restore_the_coffee_barons --> BRA_constitutional_monarchy
        BRA_reward_army_loyalty --> BRA_secure_our_borders
        BRA_romanticize_the_old_empire --> BRA_petropolis_line
        BRA_romanticize_the_old_empire --> BRA_vassouras_line
        BRA_secure_our_borders --> BRA_domination_of_the_americas
        BRA_the_polaca --> BRA_ban_political_parties
        BRA_the_polaca --> BRA_establish_psad
        BRA_tribunal_de_seguranca_nacional --> BRA_ensure_continued_military_support
        BRA_tribunal_de_seguranca_nacional --> BRA_work_with_the_integralists
        BRA_undermine_democracy --> BRA_use_the_national_security_law
        BRA_use_the_national_security_law --> BRA_empire_of_brazil
        BRA_vassouras_line --> BRA_restore_the_coffee_barons
        BRA_work_with_the_integralists --> BRA_cohen_plan
        BRA_demand_portugese_submission x--x BRA_demand_portugese_territory
        BRA_in_vargas_we_trust x--x BRA_integrity_of_the_fatherland
        BRA_petropolis_line x--x BRA_vassouras_line
    end
```

## China_nationalist_sea

| # | Aggressor | Arc | Variant a | Variant b | Key focuses | Status |
|---|---|---|---|---|---|---|
| 15 | CHI | Nationalist china scenario | SIK, XSM, TIB | MAN, JAP | `dang_guo`, `denounce_feudalism`, `one_nation_undivided`, `from_many_to_one`, `the_sky_cannot_have_two_suns`, `preemptive_strike`, `dang_guo`, `prepare_for_a_change_in_leadership`, `avoid_another_crisis`, `preempt_the_inevitable` | ready |

### Arc 15: Nationalist china scenario

The unification arc: Nationalist China takes the party-state road,
denounces feudalism and speaks of one nation undivided, then turns on
the warlords of the interior - or, in the other variant, prepares for
the leadership change, avoids another crisis and pre-empts the
inevitable war with Japan. The ladder releases claims and incidents at
the crises rung and ultimatums plus join offers at peak.

**Telemetry labels**: `sc_goal`: chi_on_jap, chi_on_man, chi_on_sik, chi_on_tib, chi_on_xsm, jap_on_chi, man_on_chi, sik_on_chi, tib_on_chi, xsm_on_chi; `sc_justify`: chi_on_jap, chi_on_man, chi_on_sik, chi_on_tib, chi_on_xsm.

```mermaid
flowchart TD
    subgraph arc15
        CHI_a_functioning_bureaucracy_first["CHI_a_functioning_bureaucracy_first"]
        CHI_affirm_civilian_primacy["CHI_affirm_civilian_primacy"]
        CHI_appoint_sympathetic_judges["CHI_appoint_sympathetic_judges"]
        CHI_avoid_another_crisis[["CHI_avoid_another_crisis"]]
        CHI_close_whampoa["CHI_close_whampoa"]
        CHI_dang_guo(["CHI_dang_guo"])
        CHI_denounce_feudalism[["CHI_denounce_feudalism"]]
        CHI_expand_the_tongzi_jun["CHI_expand_the_tongzi_jun"]
        CHI_from_many_to_one[["CHI_from_many_to_one"]]
        CHI_impair_the_control_yuan["CHI_impair_the_control_yuan"]
        CHI_infiltrate_the_examination_yuan["CHI_infiltrate_the_examination_yuan"]
        CHI_inspect_the_troops["CHI_inspect_the_troops"]
        CHI_introduce_the_baojia_system["CHI_introduce_the_baojia_system"]
        CHI_lay_the_foundation_for_a_united_china["CHI_lay_the_foundation_for_a_united_china"]
        CHI_look_for_allies["CHI_look_for_allies"]
        CHI_one_nation_undivided[["CHI_one_nation_undivided"]]
        CHI_our_people_in_the_legislative["CHI_our_people_in_the_legislative"]
        CHI_politicise_the_process["CHI_politicise_the_process"]
        CHI_preempt_the_inevitable[["CHI_preempt_the_inevitable"]]
        CHI_preemptive_strike[["CHI_preemptive_strike"]]
        CHI_prepare_for_a_change_in_leadership[["CHI_prepare_for_a_change_in_leadership"]]
        CHI_take_control_of_the_executive_yuan["CHI_take_control_of_the_executive_yuan"]
        CHI_the_freedom_to_abject["CHI_the_freedom_to_abject"]
        CHI_the_sky_cannot_have_two_suns[["CHI_the_sky_cannot_have_two_suns"]]
        CHI_towards_a_popular_army["CHI_towards_a_popular_army"]
        CHI_towards_a_professional_army["CHI_towards_a_professional_army"]
        CHI_a_functioning_bureaucracy_first --> CHI_preemptive_strike
        CHI_affirm_civilian_primacy --> CHI_preemptive_strike
        CHI_appoint_sympathetic_judges --> CHI_the_freedom_to_abject
        CHI_avoid_another_crisis --> CHI_preempt_the_inevitable
        CHI_close_whampoa --> CHI_affirm_civilian_primacy
        CHI_dang_guo --> CHI_denounce_feudalism
        CHI_dang_guo --> CHI_prepare_for_a_change_in_leadership
        CHI_denounce_feudalism --> CHI_one_nation_undivided
        CHI_expand_the_tongzi_jun --> CHI_inspect_the_troops
        CHI_from_many_to_one --> CHI_towards_a_popular_army
        CHI_from_many_to_one --> CHI_towards_a_professional_army
        CHI_impair_the_control_yuan --> CHI_the_freedom_to_abject
        CHI_infiltrate_the_examination_yuan --> CHI_a_functioning_bureaucracy_first
        CHI_infiltrate_the_examination_yuan --> CHI_politicise_the_process
        CHI_inspect_the_troops --> CHI_from_many_to_one
        CHI_introduce_the_baojia_system --> CHI_inspect_the_troops
        CHI_lay_the_foundation_for_a_united_china --> CHI_look_for_allies
        CHI_look_for_allies --> CHI_infiltrate_the_examination_yuan
        CHI_look_for_allies --> CHI_our_people_in_the_legislative
        CHI_look_for_allies --> CHI_take_control_of_the_executive_yuan
        CHI_one_nation_undivided --> CHI_expand_the_tongzi_jun
        CHI_one_nation_undivided --> CHI_introduce_the_baojia_system
        CHI_our_people_in_the_legislative --> CHI_appoint_sympathetic_judges
        CHI_our_people_in_the_legislative --> CHI_close_whampoa
        CHI_our_people_in_the_legislative --> CHI_impair_the_control_yuan
        CHI_politicise_the_process --> CHI_preemptive_strike
        CHI_prepare_for_a_change_in_leadership --> CHI_avoid_another_crisis
        CHI_prepare_for_a_change_in_leadership --> CHI_lay_the_foundation_for_a_united_china
        CHI_take_control_of_the_executive_yuan --> CHI_appoint_sympathetic_judges
        CHI_take_control_of_the_executive_yuan --> CHI_impair_the_control_yuan
        CHI_the_freedom_to_abject --> CHI_preemptive_strike
        CHI_the_sky_cannot_have_two_suns --> CHI_preemptive_strike
        CHI_towards_a_popular_army --> CHI_the_sky_cannot_have_two_suns
        CHI_towards_a_professional_army --> CHI_the_sky_cannot_have_two_suns
        CHI_a_functioning_bureaucracy_first x--x CHI_politicise_the_process
        CHI_denounce_feudalism x--x CHI_prepare_for_a_change_in_leadership
        CHI_expand_the_tongzi_jun x--x CHI_introduce_the_baojia_system
        CHI_towards_a_popular_army x--x CHI_towards_a_professional_army
    end
```

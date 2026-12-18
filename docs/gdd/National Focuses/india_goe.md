# RAJ_ammunition_factory_khadki

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n1(("RAJ_ammunition_factory_khadki"))
        n2["RAJ_mechanization_of_the_cavalry"]
    end
    subgraph tier_1["Tier 1"]
        n3["RAJ_gun_and_shell_factory_cossipore"]
        n4["RAJ_rifle_factory_ishapore_west_bengal"]
    end
    subgraph tier_2["Tier 2"]
        n5["RAJ_cordite_factory_aruvankadu_tamil_nadu"]
        n6["RAJ_ordnance_factory_kanpur_uttar_pradesh"]
        n7["RAJ_ordnance_factory_khamaria_jabalpur"]
        n8["RAJ_ordnance_factory_medak"]
    end
    subgraph tier_3["Tier 3"]
        n9["RAJ_chariot_of_victory"]
        n10["RAJ_engineering_revolution"]
        n11["RAJ_the_ordnance_factories_board"]
    end
    n8 --> n9
    n6 --> n9
    n3 --> n5
    n2 --> n10
    n7 --> n10
    n1 --> n3
    n4 --> n6
    n3 --> n7
    n4 --> n8
    n1 --> n4
    n5 --> n11
    n6 --> n11
```

# RAJ_bombay_baroda_and_central_india_railway

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n12(("RAJ_bombay_baroda_and_central_india_railway"))
        n13["RAJ_east_india_railways_dlc"]
    end
    subgraph tier_1["Tier 1"]
        n14["RAJ_establish_the_alupuram_works"]
        n15["RAJ_great_indian_peninsula_railway_dlc"]
        n16["RAJ_tata_steel_dlc"]
    end
    subgraph tier_2["Tier 2"]
        n17["RAJ_north_western_state_railway"]
        n18["RAJ_south_indian_railway_company"]
        n19{"RAJ_supply_center_fortifications"}
    end
    subgraph tier_3["Tier 3"]
        n20["RAJ_prioritize_army_cargo"]
        n21["RAJ_prioritize_civilian_cargo"]
    end
    n12 --> n14
    n13 --> n15
    n12 --> n15
    n15 --> n17
    n19 --> n20
    n19 --> n21
    n15 --> n18
    n15 --> n19
    n12 --> n16
    n20 x--x n21
```

# RAJ_east_india_railways_dlc

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n12["RAJ_bombay_baroda_and_central_india_railway"]
        n13(("RAJ_east_india_railways_dlc"))
    end
    subgraph tier_1["Tier 1"]
        n22["RAJ_assam_oil_dlc"]
        n15["RAJ_great_indian_peninsula_railway_dlc"]
        n23["RAJ_the_burma_road"]
        n24["RAJ_the_calcutta_line"]
    end
    subgraph tier_2["Tier 2"]
        n17["RAJ_north_western_state_railway"]
        n18["RAJ_south_indian_railway_company"]
        n19{"RAJ_supply_center_fortifications"}
        n25["RAJ_the_ledo_road"]
    end
    subgraph tier_3["Tier 3"]
        n20["RAJ_prioritize_army_cargo"]
        n21["RAJ_prioritize_civilian_cargo"]
    end
    n13 --> n22
    n13 --> n15
    n12 --> n15
    n15 --> n17
    n19 --> n20
    n19 --> n21
    n15 --> n18
    n15 --> n19
    n13 --> n23
    n13 --> n24
    n23 --> n25
    n20 x--x n21
```

# RAJ_great_depression_price_controls

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n26{"RAJ_great_depression_price_controls"}
        n27["RAJ_his_majestys_loyal_government"]
        n28["RAJ_provincial_autonomy"]
    end
    subgraph tier_1["Tier 1"]
        n29["RAJ_look_to_the_future"]
        n30["RAJ_look_to_the_past"]
        n31["RAJ_trade_port"]
    end
    subgraph tier_2["Tier 2"]
        n32["RAJ_fortify_aden"]
        n33["RAJ_lobby_parliment"]
        n34["RAJ_secure_weapons"]
        n35["RAJ_seek_intial_funding"]
        n36["RAJ_stir_unrest_in_the_north"]
    end
    subgraph tier_3["Tier 3"]
        n37["RAJ_incorporation_of_the_east_india_company"]
        n38["RAJ_the_mughal_uprising"]
    end
    subgraph tier_4["Tier 4"]
        n39["RAJ_appoint_a_c_suite"]
        n40["RAJ_forging_the_mughal_arsenal"]
        n41["RAJ_reform_the_agricultural_system"]
        n42["RAJ_the_legacy_of_babur"]
    end
    subgraph tier_5["Tier 5"]
        n43["RAJ_a_peacock_prince"]
        n44["RAJ_company_bonuses"]
        n45["RAJ_corporate_expansion"]
        n46["RAJ_form_a_police_force"]
        n47["RAJ_take_over_administrative_rights"]
    end
    subgraph tier_6["Tier 6"]
        n48["RAJ_halls_of_knowledge"]
        n49["RAJ_headhunt_army_personell"]
        n50["RAJ_land_grab"]
        n51["RAJ_legalize_the_opium_trade"]
        n52["RAJ_princely_autonomy"]
        n53["RAJ_privatized_healthcare"]
        n54["RAJ_privatized_tutelage"]
        n55["RAJ_reviving_the_workshop_of_the_world"]
        n56["RAJ_revolt_of_the_princes"]
        n57["RAJ_sharpen_the_tulwar"]
        n58["RAJ_timurid_bureaucracy"]
        n59["RAJ_union_busting"]
    end
    subgraph tier_7["Tier 7"]
        n60["RAJ_a_private_military"]
        n61["RAJ_arrest_congress_leaders"]
        n62["RAJ_conquer_afghanistan"]
        n63["RAJ_deforestation"]
        n64["RAJ_elephants_for_the_modern_age"]
        n65["RAJ_force_china_to_accept_opium_trade"]
        n66["RAJ_funnel_british_investments_into_princely_states"]
        n67["RAJ_halls_of_knowledge_2"]
        n68["RAJ_hostile_takeover"]
        n69["RAJ_rebuilding_the_empires_roads"]
        n70{"RAJ_unite_the_subcontinent"}
    end
    subgraph tier_8["Tier 8"]
        n71["RAJ_halls_of_knowledge_3"]
        n72["RAJ_legacy_of_timur"]
        n73["RAJ_lobby_for_increased_policing_responsibilities"]
        n74["RAJ_secular_rule"]
        n75["RAJ_theocratic_rule"]
        n76["RAJ_through_the_wakhan_corridor"]
        n77["RAJ_thunder_elephants"]
        n78["RAJ_vertical_integration"]
    end
    subgraph tier_9["Tier 9"]
        n79["RAJ_bombay_trade_port"]
        n80["RAJ_circuvment_demobilization_restrictions"]
        n81["RAJ_expand_tax_loopholes"]
        n82["RAJ_manipulate_army_statistics"]
        n83["RAJ_mughal_court"]
        n84["RAJ_new_economic_policy"]
        n85["RAJ_secret_weapons"]
        n86["RAJ_special_economic_zones"]
        n87["RAJ_the_silk_road"]
    end
    subgraph tier_10["Tier 10"]
        n88["RAJ_across_the_himalayas"]
        n89["RAJ_conquerors_of_persia"]
        n90["RAJ_creative_accounting"]
        n91["RAJ_open_up_new_markets"]
        n92["RAJ_peacock_throne_for_the_modern_age"]
        n93["RAJ_phantom_armies"]
        n94["RAJ_purchase_destroyers_and_subs"]
        n95["RAJ_restrictive_administration_budget"]
        n96["RAJ_shareholder_democracy"]
        n97["RAJ_take_in_british_naval_experts"]
        n98["RAJ_the_need_for_a_mercantile_navy"]
        n99["RAJ_the_true_mongols"]
    end
    subgraph tier_11["Tier 11"]
        n100{"RAJ_acquire_new_resources"}
        n101["RAJ_conquerors_of_iraq"]
        n102["RAJ_conquerors_of_turkey"]
        n103["RAJ_corporate_domination"]
        n104["RAJ_debt_manipulation"]
        n105["RAJ_institutional_money_laundering"]
        n106["RAJ_purchase_cruisers_and_dreadnoughts"]
        n107["RAJ_revisiting_inquities"]
        n108["RAJ_the_crown_and_the_world"]
        n109["RAJ_trade_protection"]
    end
    subgraph tier_12["Tier 12"]
        n110["RAJ_deathknell_to_the_raj"]
        n111["RAJ_mineral_exploitation_institute"]
        n112["RAJ_night_shifts"]
        n113["RAJ_procure_the_armor"]
        n114["RAJ_procure_the_guns"]
        n115["RAJ_procure_the_task_force"]
        n116["RAJ_productivity_mandate"]
        n117["RAJ_restore_the_timurid_empire"]
    end
    subgraph tier_13["Tier 13"]
        n118["RAJ_attract_scientists"]
        n119["RAJ_just_good_business"]
        n120["RAJ_mass_production"]
        n121["RAJ_the_varuna_class"]
    end
    subgraph tier_14["Tier 14"]
        n122["RAJ_crush_the_anathema"]
        n123["RAJ_nothing_personal"]
    end
    subgraph tier_15["Tier 15"]
        n124["RAJ_trade_federation_of_india"]
    end
    n42 --> n43
    n49 --> n60
    n91 --> n100
    n87 --> n88
    n37 --> n39
    n59 --> n61
    n111 --> n118
    n73 --> n79
    n73 --> n80
    n39 --> n44
    n58 --> n62
    n89 --> n101
    n87 --> n89
    n89 --> n102
    n93 --> n103
    n39 --> n45
    n81 --> n90
    n119 --> n122
    n105 --> n110
    n93 --> n104
    n50 --> n63
    n57 --> n64
    n78 --> n81
    n51 --> n65
    n38 --> n40
    n39 --> n46
    n31 --> n32
    n52 --> n66
    n43 --> n48
    n48 --> n67
    n67 --> n71
    n46 --> n49
    n54 --> n68
    n53 --> n68
    n33 --> n37
    n35 --> n37
    n95 --> n105
    n96 --> n105
    n110 --> n119
    n45 --> n50
    n62 --> n72
    n45 --> n51
    n60 --> n73
    n29 --> n33
    n26 --> n29
    n26 --> n30
    n73 --> n82
    n116 --> n120
    n112 --> n120
    n100 --> n111
    n74 --> n83
    n75 --> n83
    n78 --> n84
    n100 --> n112
    n119 --> n123
    n80 --> n91
    n82 --> n91
    n83 --> n92
    n81 --> n93
    n47 --> n52
    n47 --> n53
    n47 --> n54
    n109 --> n113
    n109 --> n114
    n109 --> n115
    n100 --> n116
    n94 --> n106
    n79 --> n94
    n55 --> n69
    n38 --> n41
    n102 --> n117
    n101 --> n117
    n86 --> n95
    n92 --> n107
    n43 --> n55
    n43 --> n56
    n71 --> n85
    n77 --> n85
    n70 --> n74
    n30 --> n34
    n29 --> n35
    n84 --> n96
    n43 --> n57
    n78 --> n86
    n30 --> n36
    n79 --> n97
    n39 --> n47
    n92 --> n108
    n38 --> n42
    n36 --> n38
    n34 --> n38
    n79 --> n98
    n76 --> n87
    n72 --> n87
    n87 --> n99
    n114 --> n121
    n115 --> n121
    n113 --> n121
    n70 --> n75
    n62 --> n76
    n64 --> n77
    n43 --> n58
    n122 --> n124
    n123 --> n124
    n26 --> n31
    n28 --> n31
    n98 --> n109
    n97 --> n109
    n46 --> n59
    n56 --> n70
    n68 --> n78
    n26 x--x n27
    n26 x--x n28
    n29 x--x n30
    n112 x--x n116
    n74 x--x n75
```

# RAJ_his_majestys_loyal_government

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n26["RAJ_great_depression_price_controls"]
        n27{"RAJ_his_majestys_loyal_government"}
        n28["RAJ_provincial_autonomy"]
    end
    subgraph tier_1["Tier 1"]
        n125["RAJ_expand_the_zamindari_system"]
        n126{"RAJ_indian_gentleman_officers"}
        n127["RAJ_the_government_of_india_act"]
    end
    subgraph tier_2["Tier 2"]
        n128["RAJ_consult_with_congress_leaders"]
        n129["RAJ_crown_commodities"]
        n130["RAJ_linlithgows_declaration_of_war"]
        n131["RAJ_preemptive_invasion_of_iran"]
        n132["RAJ_the_aden_protectorate"]
        n133["RAJ_the_riches_of_the_raj"]
        n134{"RAJ_work_with_local_leaders"}
    end
    subgraph tier_3["Tier 3"]
        n135["RAJ_concessions_to_the_industrialists"]
        n136["RAJ_curtail_the_zamindars"]
        n137["RAJ_empower_provincial_authorities"]
        n138["RAJ_imperial_rail_renewal_act"]
        n139["RAJ_mobilization_of_the_indian_army"]
        n140["RAJ_strengthen_ties_with_british_investors_GOE"]
    end
    subgraph tier_4["Tier 4"]
        n141["RAJ_assume_eastern_naval_responsibilities"]
        n142{"RAJ_confer_with_the_congress"}
        n143["RAJ_exploit_the_frontier"]
        n144["RAJ_overlords_railway_investment"]
        n145["RAJ_raise_import_duties"]
        n146["RAJ_reform_the_agricultural_sector"]
        n147["RAJ_south_east_asia_command"]
        n148["RAJ_support_naval_invasions"]
        n149["RAJ_the_empires_workshop"]
    end
    subgraph tier_5["Tier 5"]
        n150{"RAJ_court_the_princes"}
        n151["RAJ_desert_training"]
        n152{"RAJ_favor_the_muslim_league"}
        n153["RAJ_hill_training"]
        n154["RAJ_imperial_industry_initiative"]
        n155["RAJ_jungle_training_GOE"]
        n156["RAJ_rural_development_plan"]
        n157["RAJ_rural_mechanization_program"]
        n158["RAJ_urban_training"]
    end
    subgraph tier_6["Tier 6"]
        n159["RAJ_defense_of_burma"]
        n160["RAJ_defense_of_malaya"]
        n161["RAJ_fortify_el_alamein"]
        n162["RAJ_free_abyssinia"]
        n163["RAJ_princely_state_donations_GOE"]
        n164["RAJ_territorial_development_scheme"]
        n165["RAJ_the_defense_of_hong_kong"]
        n166["RAJ_the_great_recovery"]
        n167["RAJ_the_indian_parliament"]
        n168["RAJ_the_integrity_of_india_act"]
    end
    subgraph tier_7["Tier 7"]
        n169["RAJ_holding_the_gates_of_india"]
        n170["RAJ_institute_of_fundamental_research_GOE"]
        n171["RAJ_the_jewel_becomes_the_crown"]
        n172["RAJ_the_punjab_accord"]
    end
    subgraph tier_8["Tier 8"]
        n173["RAJ_keep_calm_and_carry_on"]
        n174["RAJ_the_dominion_of_india"]
    end
    n139 --> n141
    n134 --> n135
    n135 --> n142
    n137 --> n142
    n126 --> n128
    n142 --> n150
    n125 --> n129
    n134 --> n136
    n155 --> n159
    n153 --> n159
    n155 --> n160
    n147 --> n151
    n134 --> n137
    n27 --> n125
    n138 --> n143
    n142 --> n152
    n151 --> n161
    n153 --> n162
    n147 --> n153
    n159 --> n169
    n145 --> n154
    n133 --> n138
    n27 --> n126
    n164 --> n170
    n149 --> n170
    n147 --> n155
    n170 --> n173
    n126 --> n130
    n130 --> n139
    n128 --> n139
    n138 --> n144
    n126 --> n131
    n150 --> n163
    n136 --> n145
    n136 --> n146
    n145 --> n156
    n146 --> n157
    n129 --> n157
    n139 --> n147
    n129 --> n140
    n133 --> n140
    n139 --> n148
    n156 --> n164
    n146 --> n164
    n126 --> n132
    n158 --> n165
    n172 --> n174
    n129 --> n149
    n140 --> n149
    n27 --> n127
    n154 --> n166
    n156 --> n166
    n152 --> n167
    n150 --> n167
    n150 --> n168
    n152 --> n168
    n167 --> n171
    n168 --> n171
    n167 --> n172
    n168 --> n172
    n125 --> n133
    n147 --> n158
    n127 --> n134
    n135 x--x n137
    n128 x--x n130
    n150 x--x n152
    n136 x--x n125
    n26 x--x n27
    n27 x--x n28
    n167 x--x n168
```

# RAJ_indian_air_force

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n175["RAJ_abolish_agrarian_society_criteria"]
        n176(("RAJ_indian_air_force"))
    end
    subgraph tier_1["Tier 1"]
        n177["RAJ_trainer_planes"]
        n178["RAJ_womens_auxiliary_air_force"]
    end
    subgraph tier_2["Tier 2"]
        n179["RAJ_douglas_dakota"]
        n180["RAJ_ground_pounder"]
        n181["RAJ_long_range_escorts"]
        n182["RAJ_spitfire"]
    end
    subgraph tier_3["Tier 3"]
        n183["RAJ_british_air_experts"]
        n184["RAJ_vultee_vengeance"]
    end
    subgraph tier_4["Tier 4"]
        n185["RAJ_royal_indian_air_force_dlc"]
        n186["RAJ_smiling_buddah"]
        n187["RAJ_special_operations_executive"]
    end
    n182 --> n183
    n181 --> n183
    n177 --> n179
    n177 --> n180
    n177 --> n181
    n183 --> n185
    n183 --> n186
    n175 --> n186
    n183 --> n187
    n177 --> n182
    n176 --> n177
    n180 --> n184
    n176 --> n178
```

# RAJ_indianize_the_army

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n188(("RAJ_indianize_the_army"))
        n189["RAJ_keep_british_generals"]
    end
    subgraph tier_1["Tier 1"]
        n190["RAJ_defense_of_india_act"]
        n191{"RAJ_forming_an_indian_doctrine"}
    end
    subgraph tier_2["Tier 2"]
        n192{"RAJ_model_after_germany"}
        n193{"RAJ_model_after_soviet"}
        n194{"RAJ_model_after_usa"}
    end
    subgraph tier_3["Tier 3"]
        n195["RAJ_automating_the_army"]
        n196["RAJ_for_the_people_by_the_people"]
    end
    n194 --> n195
    n192 --> n195
    n188 --> n190
    n189 --> n190
    n194 --> n196
    n193 --> n196
    n188 --> n191
    n191 --> n192
    n191 --> n193
    n191 --> n194
    n195 x--x n196
    n188 x--x n189
    n192 x--x n193
    n192 x--x n194
    n193 x--x n194
```

# RAJ_keep_british_generals

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n188["RAJ_indianize_the_army"]
        n189(("RAJ_keep_british_generals"))
    end
    subgraph tier_1["Tier 1"]
        n190["RAJ_defense_of_india_act"]
        n197["RAJ_learn_from_the_crown"]
    end
    subgraph tier_2["Tier 2"]
        n198["RAJ_colonial_cadet_exchange"]
        n199["RAJ_join_the_shadow_scheme"]
    end
    subgraph tier_3["Tier 3"]
        n200["RAJ_learn_from_the_secret_intelligence_service"]
        n201["RAJ_purchase_british_supply_equipment"]
    end
    n197 --> n198
    n188 --> n190
    n189 --> n190
    n197 --> n199
    n189 --> n197
    n198 --> n200
    n198 --> n201
    n188 x--x n189
```

# RAJ_local_recruitment_offices

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n183["RAJ_british_air_experts"]
        n202(("RAJ_local_recruitment_offices"))
        n203["RAJ_military_pensions"]
    end
    subgraph tier_1["Tier 1"]
        n204["RAJ_legacy_of_military_service"]
    end
    subgraph tier_2["Tier 2"]
        n205["RAJ_indian_army_corps_of_engineers"]
        n206["RAJ_regimental_loyalty"]
        n207["RAJ_relax_agrarian_society_criteria"]
    end
    subgraph tier_3["Tier 3"]
        n175["RAJ_abolish_agrarian_society_criteria"]
        n208["RAJ_military_engineer_services"]
        n209["RAJ_siege_batteries"]
    end
    subgraph tier_4["Tier 4"]
        n210["RAJ_campaign_against_agrarian_societys"]
        n186["RAJ_smiling_buddah"]
    end
    n207 --> n175
    n206 --> n175
    n175 --> n210
    n204 --> n205
    n203 --> n205
    n202 --> n204
    n205 --> n208
    n204 --> n206
    n204 --> n207
    n205 --> n209
    n183 --> n186
    n175 --> n186
```

# RAJ_military_pensions

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n204["RAJ_legacy_of_military_service"]
        n203{"RAJ_military_pensions"}
        n211["RAJ_mountain_guns"]
        n212{"RAJ_royal_indian_artillery_dlc"}
    end
    subgraph tier_1["Tier 1"]
        n213["RAJ_frontier_corps"]
        n205["RAJ_indian_army_corps_of_engineers"]
        n214["RAJ_indian_states_force"]
        n215["RAJ_specialized_dietary_requirement"]
        n216["RAJ_standardized_rations"]
        n217["RAJ_womens_auxiliary_corps"]
    end
    subgraph tier_2["Tier 2"]
        n218["RAJ_indian_territorial_force"]
        n208["RAJ_military_engineer_services"]
        n219["RAJ_quinine"]
        n209["RAJ_siege_batteries"]
        n220["RAJ_the_burma_rifles"]
        n221["RAJ_viceroys_body_guard"]
    end
    subgraph tier_3["Tier 3"]
        n222["RAJ_gurkhas"]
        n223["RAJ_help_from_the_nagas"]
        n224["RAJ_re_establish_the_khyber_rifles"]
    end
    subgraph tier_4["Tier 4"]
        n225["RAJ_chindits_dlc"]
        n226["RAJ_lions_of_the_great_war_dlc"]
    end
    n224 --> n225
    n203 --> n213
    n220 --> n222
    n218 --> n223
    n204 --> n205
    n203 --> n205
    n203 --> n214
    n213 --> n218
    n222 --> n226
    n205 --> n208
    n215 --> n219
    n216 --> n219
    n218 --> n224
    n211 --> n224
    n205 --> n209
    n203 --> n215
    n212 --> n215
    n203 --> n216
    n212 --> n216
    n213 --> n220
    n214 --> n221
    n203 --> n217
    n215 x--x n216
```

# RAJ_provincial_autonomy

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n26["RAJ_great_depression_price_controls"]
        n27["RAJ_his_majestys_loyal_government"]
        n28(("RAJ_provincial_autonomy"))
    end
    subgraph tier_1["Tier 1"]
        n227["RAJ_princely_states_policy"]
        n228{"RAJ_purna_swaraj"}
        n31["RAJ_trade_port"]
    end
    subgraph tier_2["Tier 2"]
        n32["RAJ_fortify_aden"]
        n229{"RAJ_league_against_gandhism"}
        n230["RAJ_mahatma"]
        n231["RAJ_swadeshi_movement"]
        n232["RAJ_uplifting_the_people_of_india"]
    end
    subgraph tier_3["Tier 3"]
        n233{"RAJ_a_congress_resurgent"}
        n234{"RAJ_all_india_kisan_sabha"}
        n235["RAJ_boycott_british_made_goods"]
        n236["RAJ_form_a_federal_court"]
        n237["RAJ_forward_bloc"]
        n238["RAJ_khadi_movement"]
        n239{"RAJ_rally_the_indian_left"}
        n240["RAJ_tenancy_reforms"]
    end
    subgraph tier_4["Tier 4"]
        n241["RAJ_agricultural_cooperatives"]
        n242["RAJ_cottage_industries"]
        n243["RAJ_debt_relief"]
        n244["RAJ_freedom_of_the_press"]
        n245["RAJ_india_united"]
        n246["RAJ_litteracy_effort"]
        n247["RAJ_national_planning_committee"]
        n248["RAJ_promote_violence_against_the_british"]
        n249["RAJ_protest_against_the_howell_monument"]
        n250["RAJ_red_in_the_shadows"]
        n251["RAJ_two_nation_theory_dlc"]
    end
    subgraph tier_5["Tier 5"]
        n252["RAJ_all_india_students_federation"]
        n253["RAJ_azad_hind_dlc"]
        n254{"RAJ_give_me_blood_and_i_will_grant_you_freedom"}
        n255["RAJ_go_into_hiding"]
        n256["RAJ_handloom_weaving"]
        n257["RAJ_indian_legion"]
        n258["RAJ_indo_centric_curriculum"]
        n259{"RAJ_local_resistance_to_land_taxes"}
        n260["RAJ_orchestrate_train_robberies"]
        n261["RAJ_power_sharing_agreement"]
        n262["RAJ_rani_of_jhansi_regiment"]
        n263["RAJ_royal_indian_navy_mutiny"]
        n264{"RAJ_tea_exports"}
        n265["RAJ_the_pakistan_movement"]
    end
    subgraph tier_6["Tier 6"]
        n266["RAJ_a_permanent_muslim_governmental_seat"]
        n267["RAJ_azad_hind_dlc_radio"]
        n268["RAJ_cabinet_mission_plan"]
        n269["RAJ_cripps_mission_dlc"]
        n270["RAJ_enrollment_of_dali_children"]
        n271["RAJ_founding_of_the_peoples_republic"]
        n272["RAJ_haripura_session_of_the_indian_national_congress"]
        n273["RAJ_hindutva"]
        n274["RAJ_infiltrate_aden"]
        n275{"RAJ_lahore_resolution"}
        n276{"RAJ_netaji"}
        n277["RAJ_seek_domestic_allies"]
        n278["RAJ_seek_japanese_support"]
        n279["RAJ_temple_entry_movements"]
        n280["RAJ_the_red_curtain_falls_over_asia"]
        n281["RAJ_war_taxes"]
    end
    subgraph tier_7["Tier 7"]
        n282["RAJ_akhand_bharat"]
        n283["RAJ_authoritarianship"]
        n284["RAJ_azad_hind_dlc_bank"]
        n285["RAJ_bhutanese_protectorate"]
        n286["RAJ_coal_fire_and_steel"]
        n287{"RAJ_constitution_for_the_masses"}
        n288["RAJ_cult_of_personality"]
        n289["RAJ_eastern_pakistan"]
        n290["RAJ_exile_princes"]
        n291["RAJ_expand_healthcare_facilities"]
        n292["RAJ_extend_indian_security_zone"]
        n293["RAJ_guided_democracy"]
        n294["RAJ_hindu_mahasabha"]
        n295["RAJ_inclusive_nationalism"]
        n296["RAJ_indian_independence_act"]
        n297["RAJ_jugantar"]
        n298{"RAJ_purge_the_reactionaries"}
        n299["RAJ_red_punjab_operation"]
        n300["RAJ_sanatani"]
        n301["RAJ_secure_rajahsthan"]
        n302["RAJ_sikh_religious_guarantees"]
        n303["RAJ_strike_eastern_pakistan"]
        n304["RAJ_the_enemy_of_my_enemy"]
        n305["RAJ_the_indian_national_army"]
        n306["RAJ_the_second_duar_war"]
        n307["RAJ_united_bengal"]
    end
    subgraph tier_8["Tier 8"]
        n308["RAJ_a_secular_state"]
        n309["RAJ_agrarian_socialism"]
        n310["RAJ_appoint_german_friendly_government"]
        n311["RAJ_deathblow_to_imperial_remnants"]
        n312["RAJ_demand_return_of_imperialist_colonies"]
        n313["RAJ_education_efforts_2"]
        n314["RAJ_heavy_industries"]
        n315["RAJ_hedgemony_of_the_subcontinent"]
        n316["RAJ_high_altitude_training"]
        n317["RAJ_hindi_as_a_national_language"]
        n318["RAJ_integrate_the_princes"]
        n319["RAJ_join_the_co_prospherity_sphere"]
        n320["RAJ_partition_preparation"]
        n321["RAJ_punjab_autonomy"]
        n322["RAJ_seek_financial_aid_from_the_ussr"]
        n323["RAJ_seven_shackles"]
        n324["RAJ_shaheed_and_swaraj"]
        n325["RAJ_strike_against_china"]
        n326["RAJ_the_second_gorkha_war"]
        n327["RAJ_the_sword_and_the_saffron"]
        n328["RAJ_urban_industrialism"]
    end
    subgraph tier_9["Tier 9"]
        n329["RAJ_appoint_soviet_friendly_government"]
        n330["RAJ_burn_down_the_cellular_jail"]
        n331["RAJ_central_comittee_authority"]
        n332["RAJ_comrades_of_the_city"]
        n333["RAJ_cultural_reawekening"]
        n334["RAJ_decentralize_the_party"]
        n335["RAJ_focus_on_the_countryside"]
        n336["RAJ_industrialize_the_ganges"]
        n337["RAJ_integrate_the_princes2"]
        n338["RAJ_land_of_the_tillers"]
        n339["RAJ_nationalize_british_owned_factories"]
        n340["RAJ_planned_economy"]
        n341["RAJ_rashtriya_swayamsevak_sangh"]
        n342["RAJ_stopping_the_japanese_threat_into_central_asia"]
        n343["RAJ_strike_burma"]
        n344{"RAJ_tryst_with_destiny"}
    end
    subgraph tier_10["Tier 10"]
        n345["RAJ_bhoodan_movement"]
        n346["RAJ_five_year_plan"]
        n347["RAJ_i_am_death"]
        n348["RAJ_pledge_for_the_allies"]
        n349["RAJ_sideline_the_conflict"]
        n350["RAJ_the_hindu_martial_tradition"]
        n351["RAJ_the_sun_sets"]
    end
    subgraph tier_11["Tier 11"]
        n352["RAJ_destroyer_of_worlds"]
        n353["RAJ_indian_socialism"]
        n354["RAJ_kingmaker"]
        n355["RAJ_preamble_to_the_constitution_of_india"]
        n356["RAJ_soviet_influence"]
    end
    subgraph tier_12["Tier 12"]
        n357["RAJ_arm_the_peasantry"]
        n358["RAJ_break_the_zamindars"]
        n359["RAJ_education_for_the_masses"]
        n360["RAJ_expand_industry_in_hyderabad"]
        n361["RAJ_india_indivisible"]
        n362["RAJ_indian_national_highways"]
        n363["RAJ_reorganize_the_five_year_plan_towards_heavy_industry"]
        n364["RAJ_rolling_nuke_barrages"]
        n365["RAJ_soviet_indian_industrial_cooperation"]
        n366["RAJ_the_peoples_liberation_army"]
        n367["RAJ_uranium_tipped_bullets"]
    end
    subgraph tier_13["Tier 13"]
        n368["RAJ_an_economy_unbound"]
        n369["RAJ_annex_goa"]
        n370["RAJ_contamination_cleanup_crew"]
        n371["RAJ_defend_burma"]
        n372["RAJ_every_man_a_gun"]
        n373["RAJ_focus_on_military_industry"]
        n374["RAJ_invite_soviet_industrial_experts"]
        n375["RAJ_jaguar"]
        n376["RAJ_nationalize_tata_group"]
        n377["RAJ_planned_but_decentralized"]
        n378["RAJ_suppress_paramilitary_organizations"]
        n379["RAJ_the_revolutionary_army_marches"]
    end
    subgraph tier_14["Tier 14"]
        n380["RAJ_a_tiger_unchained"]
        n381["RAJ_bathe_in_hellfire"]
        n382["RAJ_every_man_a_leader"]
        n383["RAJ_import_substitution_industrialisation"]
        n384["RAJ_nationalize_gun_carriage_agency"]
        n385["RAJ_planned_economy2"]
        n386["RAJ_quality_training"]
        n387["RAJ_socialist_self_reliance"]
    end
    subgraph tier_15["Tier 15"]
        n388["RAJ_continue_the_five_year_plan"]
        n389["RAJ_defenders_of_the_revolution"]
        n390["RAJ_fight_malnutrition"]
        n391["RAJ_iron_will_indoctrination"]
        n392["RAJ_land_reforms"]
        n393["RAJ_mixed_economy"]
    end
    subgraph tier_16["Tier 16"]
        n394["RAJ_education_efforts"]
    end
    subgraph tier_17["Tier 17"]
        n395["RAJ_to_shake_the_world"]
    end
    n230 --> n233
    n261 --> n266
    n295 --> n308
    n369 --> n380
    n298 --> n309
    n287 --> n309
    n240 --> n241
    n273 --> n282
    n229 --> n234
    n246 --> n252
    n361 --> n368
    n361 --> n369
    n288 --> n310
    n322 --> n329
    n353 --> n357
    n276 --> n283
    n249 --> n253
    n281 --> n284
    n253 --> n267
    n370 --> n381
    n375 --> n381
    n338 --> n345
    n276 --> n285
    n231 --> n235
    n353 --> n358
    n323 --> n330
    n261 --> n268
    n328 --> n331
    n276 --> n286
    n273 --> n286
    n328 --> n332
    n271 --> n287
    n367 --> n370
    n387 --> n388
    n384 --> n388
    n385 --> n388
    n240 --> n242
    n264 --> n269
    n276 --> n288
    n323 --> n333
    n317 --> n333
    n299 --> n311
    n301 --> n311
    n303 --> n311
    n240 --> n243
    n309 --> n334
    n361 --> n371
    n382 --> n389
    n283 --> n312
    n293 --> n312
    n347 --> n352
    n275 --> n289
    n390 --> n394
    n284 --> n313
    n353 --> n359
    n258 --> n270
    n357 --> n372
    n372 --> n382
    n280 --> n290
    n270 --> n291
    n353 --> n360
    n356 --> n360
    n276 --> n292
    n383 --> n390
    n334 --> n346
    n331 --> n346
    n363 --> n373
    n309 --> n335
    n232 --> n236
    n31 --> n32
    n229 --> n237
    n263 --> n271
    n236 --> n244
    n249 --> n254
    n248 --> n254
    n249 --> n255
    n276 --> n293
    n242 --> n256
    n241 --> n256
    n259 --> n272
    n286 --> n314
    n289 --> n315
    n307 --> n315
    n292 --> n316
    n300 --> n317
    n273 --> n294
    n276 --> n294
    n254 --> n273
    n344 --> n347
    n368 --> n383
    n268 --> n295
    n266 --> n295
    n355 --> n361
    n233 --> n245
    n272 --> n296
    n269 --> n296
    n249 --> n257
    n353 --> n362
    n356 --> n362
    n346 --> n353
    n334 --> n353
    n246 --> n258
    n328 --> n336
    n257 --> n274
    n255 --> n274
    n290 --> n318
    n316 --> n337
    n363 --> n374
    n386 --> n391
    n364 --> n375
    n304 --> n319
    n280 --> n297
    n231 --> n238
    n349 --> n354
    n265 --> n275
    n309 --> n338
    n383 --> n392
    n228 --> n229
    n236 --> n246
    n241 --> n259
    n235 --> n259
    n228 --> n230
    n383 --> n393
    n240 --> n247
    n311 --> n339
    n373 --> n384
    n362 --> n376
    n360 --> n376
    n254 --> n276
    n250 --> n260
    n307 --> n320
    n289 --> n320
    n359 --> n377
    n358 --> n377
    n322 --> n340
    n374 --> n385
    n344 --> n348
    n245 --> n261
    n349 --> n355
    n348 --> n355
    n347 --> n355
    n28 --> n227
    n237 --> n248
    n237 --> n249
    n302 --> n321
    n271 --> n298
    n28 --> n228
    n379 --> n386
    n229 --> n239
    n237 --> n262
    n250 --> n262
    n327 --> n341
    n234 --> n250
    n239 --> n250
    n280 --> n299
    n356 --> n363
    n352 --> n364
    n250 --> n263
    n273 --> n300
    n280 --> n301
    n255 --> n277
    n292 --> n322
    n253 --> n278
    n300 --> n323
    n304 --> n324
    n344 --> n349
    n279 --> n302
    n270 --> n302
    n258 --> n302
    n377 --> n387
    n356 --> n365
    n346 --> n356
    n331 --> n356
    n311 --> n342
    n292 --> n325
    n312 --> n343
    n280 --> n303
    n361 --> n378
    n228 --> n231
    n241 --> n264
    n258 --> n279
    n232 --> n240
    n278 --> n304
    n317 --> n350
    n341 --> n350
    n281 --> n305
    n251 --> n265
    n356 --> n366
    n263 --> n280
    n366 --> n379
    n276 --> n306
    n306 --> n326
    n285 --> n326
    n343 --> n351
    n300 --> n327
    n393 --> n395
    n392 --> n395
    n394 --> n395
    n26 --> n31
    n28 --> n31
    n307 --> n344
    n289 --> n344
    n308 --> n344
    n233 --> n251
    n275 --> n307
    n228 --> n232
    n352 --> n367
    n298 --> n328
    n287 --> n328
    n253 --> n281
    n309 x--x n328
    n283 x--x n293
    n285 x--x n306
    n269 x--x n272
    n289 x--x n307
    n237 x--x n250
    n26 x--x n28
    n273 x--x n276
    n27 x--x n28
    n347 x--x n348
    n347 x--x n349
    n245 x--x n251
    n229 x--x n230
    n348 x--x n349
```

# RAJ_royal_indian_artillery_dlc

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n218["RAJ_indian_territorial_force"]
        n203{"RAJ_military_pensions"}
        n7["RAJ_ordnance_factory_khamaria_jabalpur"]
        n212{"RAJ_royal_indian_artillery_dlc"}
    end
    subgraph tier_1["Tier 1"]
        n396["RAJ_armoured_corps_center_and_school"]
        n211["RAJ_mountain_guns"]
        n215["RAJ_specialized_dietary_requirement"]
        n216["RAJ_standardized_rations"]
    end
    subgraph tier_2["Tier 2"]
        n2["RAJ_mechanization_of_the_cavalry"]
        n219["RAJ_quinine"]
        n224["RAJ_re_establish_the_khyber_rifles"]
    end
    subgraph tier_3["Tier 3"]
        n225["RAJ_chindits_dlc"]
        n10["RAJ_engineering_revolution"]
        n397["RAJ_mountain_tanks"]
    end
    n212 --> n396
    n224 --> n225
    n2 --> n10
    n7 --> n10
    n396 --> n2
    n212 --> n211
    n2 --> n397
    n215 --> n219
    n216 --> n219
    n218 --> n224
    n211 --> n224
    n203 --> n215
    n212 --> n215
    n203 --> n216
    n212 --> n216
    n215 x--x n216
```

# RAJ_royal_indian_navy_dlc

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n398(("RAJ_royal_indian_navy_dlc"))
    end
    subgraph tier_1["Tier 1"]
        n399{"RAJ_black_swan_sloops"}
        n400{"RAJ_expand_mazagon_dock_dlc"}
        n401["RAJ_indian_marine_corps"]
    end
    subgraph tier_2["Tier 2"]
        n402["RAJ_found_scindia_shipyard_dlc"]
        n403["RAJ_madras_ship_repair_factories"]
        n404["RAJ_obtain_british_naval_contracts"]
    end
    subgraph tier_3["Tier 3"]
        n405["RAJ_dominate_the_bay_of_bengal"]
        n406["RAJ_indian_cruiser_development"]
        n407["RAJ_purchase_decomissioned_british_ships"]
        n408["RAJ_request_transfer_of_british_commanders"]
    end
    subgraph tier_4["Tier 4"]
        n409["RAJ_increase_funding_for_the_GRSE"]
        n410["RAJ_obtain_modern_ship_contracts"]
        n411["RAJ_womens_royal_indian_naval_service"]
    end
    subgraph tier_5["Tier 5"]
        n412["RAJ_eastern_shipyard_construction"]
        n413["RAJ_modernizing_navy_dlc"]
    end
    n398 --> n399
    n402 --> n405
    n409 --> n412
    n398 --> n400
    n399 --> n402
    n400 --> n402
    n405 --> n409
    n406 --> n409
    n402 --> n406
    n398 --> n401
    n401 --> n403
    n410 --> n413
    n409 --> n413
    n399 --> n404
    n400 --> n404
    n407 --> n410
    n404 --> n407
    n404 --> n408
    n406 --> n411
    n402 x--x n404
```

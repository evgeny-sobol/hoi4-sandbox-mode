# AFG_adopt_nufus

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n1(("AFG_adopt_nufus"))
        n2["AFG_khyber_pass_riflining"]
        n3["AFG_maintain_quami"]
    end
    subgraph tier_1["Tier 1"]
        n4["AFG_establish_naval_bases"]
        n5["AFG_expand_border_guards"]
        n6["AFG_new_army"]
        n7["AFG_officialize_the_turkish_afghan_defense_treaty"]
        n8["AFG_utilize_cameleers"]
    end
    subgraph tier_2["Tier 2"]
        n9["AFG_approach_foreign_inteligence_services"]
        n10["AFG_establish_camelry_regiments"]
        n11["AFG_expand_academy"]
        n12{"AFG_naval_academy"}
        n13{"AFG_shipyards"}
    end
    subgraph tier_3["Tier 3"]
        n14["AFG_foreign_military_advisors"]
        n15["AFG_mountain_training"]
        n16["AFG_purchase_aircraft"]
        n17["AFG_purchase_destroyers"]
        n18["AFG_purchase_tanks"]
        n19["AFG_research_bonus_1"]
    end
    subgraph tier_4["Tier 4"]
        n20["AFG_expand_equipment_purchases"]
        n21["AFG_expand_standing_army"]
        n22["AFG_increase_air_purchases"]
        n23["AFG_mountain_training_2"]
        n24["AFG_purchase_capital_ships"]
        n25["AFG_research_bonus_2"]
    end
    subgraph tier_5["Tier 5"]
        n26["AFG_prussians_of_the_orient"]
    end
    n5 --> n9
    n8 --> n10
    n1 --> n4
    n6 --> n11
    n3 --> n5
    n1 --> n5
    n18 --> n20
    n14 --> n21
    n11 --> n14
    n16 --> n22
    n2 --> n15
    n11 --> n15
    n15 --> n23
    n4 --> n12
    n1 --> n6
    n1 --> n7
    n21 --> n26
    n22 --> n26
    n20 --> n26
    n11 --> n16
    n17 --> n24
    n13 --> n17
    n12 --> n17
    n11 --> n18
    n13 --> n19
    n12 --> n19
    n19 --> n25
    n4 --> n13
    n3 --> n8
    n1 --> n8
    n1 x--x n3
    n17 x--x n19
```

# AFG_against_kabul

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n27{"AFG_against_kabul"}
        n28["AFG_support_king_zahir"]
    end
    subgraph tier_1["Tier 1"]
        n29["AFG_contact_amanullah_loyalists"]
        n30["AFG_remember_the_khost_rebellion"]
    end
    subgraph tier_2["Tier 2"]
        n31["AFG_contact_rural_loyalists"]
        n32["AFG_invite_waziristan_rebels"]
        n33["AFG_request_german_support"]
        n34["AFG_request_japanese_support"]
        n35["AFG_secure_army_support"]
        n36["AFG_stir_unrest_in_the_east"]
    end
    subgraph tier_3["Tier 3"]
        n37["AFG_hold_a_loya_jirga"]
        n38["AFG_return_of_the_emir"]
        n39{"AFG_the_faqirs_revolt"}
    end
    subgraph tier_4["Tier 4"]
        n40["AFG_crown_the_bukharan_emir"]
        n41["AFG_crown_the_golden_emir"]
        n42["AFG_expand_the_madrasas"]
        n43["AFG_extend_a_hand_to_tokyo"]
        n44["AFG_invite_the_mughal_prince"]
        n45["AFG_revive_the_1923_constitution"]
        n46["AFG_unify_the_islamic_world"]
    end
    subgraph tier_5["Tier 5"]
        n47["AFG_education_for_women_and_girls"]
        n48["AFG_enforce_the_pashtunwali"]
        n49["AFG_enforce_western_attire"]
        n50["AFG_form_the_khuddamul_furqan"]
        n51["AFG_hone_the_shamshir"]
        n52["AFG_promote_muslim_work_ethic"]
        n53["AFG_raise_lashkar_regiments"]
        n54["AFG_reclaim_moghulistan"]
        n55["AFG_rehabilitate_the_saqqawists"]
        n56["AFG_reorganize_the_royal_guard"]
        n57["AFG_restore_herat"]
        n58["AFG_timurid_bureaucracy"]
    end
    subgraph tier_6["Tier 6"]
        n59["AFG_ally_the_sikhs"]
        n60["AFG_establish_darulaman"]
        n61["AFG_expand_state_run_factories"]
        n62["AFG_instate_a_compulsory_jizya"]
        n63["AFG_integrate_the_basmachi_movement"]
        n64["AFG_prepare_the_war_industries"]
        n65["AFG_proclaim_the_second_afghan_empire"]
        n66["AFG_reinforce_the_royal_guard"]
        n67["AFG_reintroduce_heavy_cavalry"]
        n68["AFG_reintroduce_war_elephants"]
        n69["AFG_return_to_delhi"]
        n70["AFG_support_nort_west_frontier_rebels"]
        n71["AFG_ulugh_beg_academy"]
    end
    subgraph tier_7["Tier 7"]
        n72["AFG_ally_the_brahui_khanate"]
        n73["AFG_appraoch_anti_communist_theologians"]
        n74["AFG_custail_pashtunwali_primacy"]
        n75["AFG_darulaman_university"]
        n76["AFG_increase_land_and_animal_taxes"]
        n77["AFG_rebuild_the_silk_road"]
        n78["AFG_reclaim_transoxiana"]
        n79["AFG_revive_the_workshop_of_the_world"]
        n80["AFG_the_conquerors_of_persia"]
        n81["AFG_the_echoes_of_panipat"]
    end
    subgraph tier_8["Tier 8"]
        n82["AFG_agreement_with_germany"]
        n83["AFG_ally_basmachi_remnants"]
        n84["AFG_eyes_on_the_north"]
        n85["AFG_form_the_turkestan_legion"]
        n86{"AFG_from_the_ashes"}
        n87["AFG_renounce_the_durand_line"]
        n88["AFG_restore_the_timurid_empire"]
        n89{"AFG_the_amu_darya_plan"}
        n90["AFG_unite_pashtunistan"]
    end
    subgraph tier_9["Tier 9"]
        n91["AFG_alliance_with_turkik_peoples"]
        n92["AFG_exploit_turko_persian_heritage"]
        n93["AFG_fortify_pakistan"]
        n94["AFG_heirs_of_the_chagatai"]
        n95["AFG_proclaim_a_new_caliphate"]
        n96["AFG_the_crown_and_the_world"]
        n97["AFG_topple_iran"]
        n98["AFG_turanist_abitions"]
        n99["AFG_work_with_gestapo"]
    end
    subgraph tier_10["Tier 10"]
        n100["AFG_into_the_plains_of_india"]
        n101["AFG_reclaim_the_emperors_lost_domain"]
        n102["AFG_red_threat"]
        n103["AFG_secure_baghdad"]
    end
    subgraph tier_11["Tier 11"]
        n104["AFG_a_turanian_empire"]
        n105["AFG_pashtun_empire"]
        n106["AFG_reforging_the_yuan_dynastry"]
        n107["AFG_savior_of_the_holy_lands"]
    end
    n101 --> n104
    n98 --> n104
    n74 --> n82
    n84 --> n91
    n74 --> n83
    n63 --> n72
    n58 --> n59
    n70 --> n73
    n27 --> n29
    n29 --> n31
    n30 --> n31
    n39 --> n40
    n39 --> n41
    n66 --> n74
    n60 --> n75
    n45 --> n47
    n41 --> n48
    n45 --> n49
    n47 --> n60
    n49 --> n61
    n39 --> n42
    n86 --> n92
    n39 --> n43
    n74 --> n84
    n41 --> n50
    n73 --> n85
    n87 --> n93
    n74 --> n86
    n89 --> n94
    n31 --> n37
    n44 --> n51
    n40 --> n51
    n61 --> n76
    n50 --> n62
    n57 --> n63
    n93 --> n100
    n39 --> n44
    n30 --> n32
    n100 --> n105
    n102 --> n105
    n55 --> n64
    n52 --> n64
    n90 --> n95
    n57 --> n65
    n51 --> n65
    n42 --> n52
    n41 --> n53
    n69 --> n77
    n44 --> n54
    n94 --> n101
    n98 --> n101
    n69 --> n78
    n91 --> n102
    n101 --> n106
    n94 --> n106
    n42 --> n55
    n47 --> n66
    n49 --> n66
    n56 --> n67
    n56 --> n68
    n27 --> n30
    n74 --> n87
    n42 --> n56
    n29 --> n33
    n30 --> n33
    n30 --> n34
    n40 --> n57
    n77 --> n88
    n35 --> n38
    n58 --> n69
    n51 --> n69
    n38 --> n45
    n64 --> n79
    n71 --> n79
    n103 --> n107
    n29 --> n35
    n92 --> n103
    n97 --> n103
    n30 --> n36
    n50 --> n70
    n48 --> n70
    n81 --> n89
    n65 --> n80
    n69 --> n80
    n88 --> n96
    n65 --> n81
    n63 --> n81
    n36 --> n39
    n32 --> n39
    n44 --> n58
    n86 --> n97
    n89 --> n98
    n55 --> n71
    n52 --> n71
    n39 --> n46
    n73 --> n90
    n82 --> n99
    n27 x--x n28
    n29 x--x n30
    n40 x--x n41
    n40 x--x n44
    n41 x--x n44
    n92 x--x n97
    n43 x--x n46
    n94 x--x n98
```

# AFG_align_with_the_allies

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n108(("AFG_align_with_the_allies"))
        n109["AFG_pursue_our_own_agenda"]
    end
    subgraph tier_1["Tier 1"]
        n110["AFG_anti_soviet_cooperation"]
        n111["AFG_prepare_for_operation_countenance"]
    end
    subgraph tier_2["Tier 2"]
        n112["AFG_protector_of_the_tajiks"]
        n113["AFG_secure_iran"]
    end
    subgraph tier_3["Tier 3"]
        n114["AFG_future_of_balochistan"]
        n115["AFG_khorasan_buffer_state"]
        n116["AFG_repeal_the_durand_line"]
    end
    subgraph tier_4["Tier 4"]
        n117["AFG_linchpin_of_global_defense"]
    end
    n109 --> n110
    n108 --> n110
    n113 --> n114
    n113 --> n115
    n116 --> n117
    n114 --> n117
    n108 --> n111
    n110 --> n112
    n113 --> n116
    n111 --> n113
```

# AFG_alternative_partnerships

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n118(("AFG_alternative_partnerships"))
        n109["AFG_pursue_our_own_agenda"]
    end
    subgraph tier_1["Tier 1"]
        n119["AFG_graveyard_of_empires"]
        n120["AFG_officer_training"]
        n121["AFG_permit_axis_airbases"]
    end
    subgraph tier_2["Tier 2"]
        n122["AFG_axis_airforce"]
        n123["AFG_axis_equipment"]
        n124["AFG_join_axis"]
    end
    subgraph tier_3["Tier 3"]
        n125["AFG_kabul_conference"]
    end
    n121 --> n122
    n120 --> n123
    n109 --> n119
    n118 --> n119
    n121 --> n124
    n120 --> n124
    n124 --> n125
    n118 --> n120
    n118 --> n121
```

# AFG_expand_telegraph_network

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n126(("AFG_expand_telegraph_network"))
        n127["AFG_parliamentary_democracy"]
        n128["AFG_promote_the_counter_elite"]
    end
    subgraph tier_1["Tier 1"]
        n129["AFG_clear_malarial_swamps"]
        n130{"AFG_fruit_packing"}
        n131["AFG_infrastructure_construction"]
        n132["AFG_ministry_of_supply"]
        n133["AFG_spinzar_cotton_factory"]
        n134{"AFG_sugar_processing"}
    end
    subgraph tier_2["Tier 2"]
        n135["AFG_connect_the_cities"]
        n136["AFG_electrification"]
        n137["AFG_expand_karakul_lambskin_industry"]
        n138["AFG_implement_currency_controls"]
        n139["AFG_look_to_other_partners"]
        n140["AFG_qargha_dam"]
        n141["AFG_renew_soviet_trade_agreement"]
    end
    subgraph tier_3["Tier 3"]
        n142["AFG_75_year_oil_concessions"]
        n143["AFG_establish_radio_networks"]
        n144["AFG_kajaki_dam"]
        n145["AFG_rail_construction"]
        n146["AFG_salang_pass"]
        n147["AFG_truck_factory"]
    end
    subgraph tier_4["Tier 4"]
        n148["AFG_chromite_mines"]
        n149["AFG_expand_kabul_university"]
        n150["AFG_iron_mines"]
        n151["AFG_socialist_coup"]
    end
    subgraph tier_5["Tier 5"]
        n152["AFG_international_brigades"]
        n153["AFG_modern_economy"]
        n154["AFG_request_soviet_support"]
        n155["AFG_soviet_research_cooperation"]
        n156["AFG_state_atheism"]
        n157["AFG_state_industries"]
    end
    subgraph tier_6["Tier 6"]
        n158["AFG_communist_industrialization"]
        n159["AFG_support_soviets_in_asia"]
    end
    subgraph tier_7["Tier 7"]
        n160["AFG_communist_propaganda"]
        n161["AFG_integrate_tajik_and_uzbek_republics"]
        n162["AFG_sov_iran_war"]
    end
    subgraph tier_8["Tier 8"]
        n163["AFG_development_in_taj"]
        n164["AFG_development_in_tms"]
        n165["AFG_development_in_uzb"]
    end
    subgraph tier_9["Tier 9"]
        n166["AFG_central_asian_unification"]
    end
    n139 --> n142
    n163 --> n166
    n165 --> n166
    n164 --> n166
    n144 --> n148
    n126 --> n129
    n156 --> n158
    n155 --> n158
    n158 --> n160
    n131 --> n135
    n161 --> n163
    n161 --> n164
    n161 --> n165
    n131 --> n136
    n136 --> n143
    n143 --> n149
    n145 --> n149
    n130 --> n137
    n134 --> n137
    n126 --> n130
    n132 --> n138
    n126 --> n131
    n158 --> n161
    n159 --> n161
    n151 --> n152
    n127 --> n152
    n144 --> n150
    n140 --> n144
    n130 --> n139
    n126 --> n132
    n150 --> n153
    n148 --> n153
    n129 --> n140
    n135 --> n145
    n134 --> n141
    n151 --> n154
    n141 --> n146
    n147 --> n151
    n146 --> n151
    n128 --> n151
    n159 --> n162
    n151 --> n155
    n126 --> n133
    n151 --> n156
    n149 --> n157
    n126 --> n134
    n156 --> n159
    n155 --> n159
    n141 --> n147
    n139 x--x n141
```

# AFG_maintain_quami

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n1["AFG_adopt_nufus"]
        n11["AFG_expand_academy"]
        n3(("AFG_maintain_quami"))
    end
    subgraph tier_1["Tier 1"]
        n167["AFG_asymmetric_warfare"]
        n5["AFG_expand_border_guards"]
        n8["AFG_utilize_cameleers"]
    end
    subgraph tier_2["Tier 2"]
        n9["AFG_approach_foreign_inteligence_services"]
        n10["AFG_establish_camelry_regiments"]
        n168["AFG_expand_quami_template"]
        n2["AFG_khyber_pass_riflining"]
    end
    subgraph tier_3["Tier 3"]
        n169["AFG_militia_cavalry"]
        n15["AFG_mountain_training"]
        n170["AFG_scavenging"]
    end
    subgraph tier_4["Tier 4"]
        n171["AFG_cross_border_ties"]
        n172["AFG_encourage_jezail_production"]
        n23["AFG_mountain_training_2"]
    end
    n5 --> n9
    n3 --> n167
    n169 --> n171
    n170 --> n172
    n8 --> n10
    n3 --> n5
    n1 --> n5
    n167 --> n168
    n167 --> n2
    n2 --> n169
    n2 --> n15
    n11 --> n15
    n15 --> n23
    n2 --> n170
    n3 --> n8
    n1 --> n8
    n1 x--x n3
```

# AFG_pursue_our_own_agenda

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n108["AFG_align_with_the_allies"]
        n118["AFG_alternative_partnerships"]
        n109{"AFG_pursue_our_own_agenda"}
    end
    subgraph tier_1["Tier 1"]
        n173["AFG_afghan_pakistan_cold_War"]
        n110["AFG_anti_soviet_cooperation"]
        n119["AFG_graveyard_of_empires"]
        n174["AFG_propose_confederation_with_pakistan"]
    end
    subgraph tier_2["Tier 2"]
        n175["AFG_accelerate_integration"]
        n176["AFG_hot_war_with_pakistan"]
        n112["AFG_protector_of_the_tajiks"]
    end
    n174 --> n175
    n109 --> n173
    n109 --> n110
    n108 --> n110
    n109 --> n119
    n118 --> n119
    n173 --> n176
    n109 --> n174
    n110 --> n112
    n173 x--x n174
```

# AFG_support_king_zahir

```mermaid
swimlane-beta TD
    subgraph tier_0["Tier 0"]
        n27["AFG_against_kabul"]
        n146["AFG_salang_pass"]
        n28{"AFG_support_king_zahir"}
        n147["AFG_truck_factory"]
    end
    subgraph tier_1["Tier 1"]
        n177["AFG_biding_our_time"]
        n178["AFG_expand_the_kings_powerbase"]
    end
    subgraph tier_2["Tier 2"]
        n179["AFG_forge_a_national_identity"]
        n180["AFG_placeholder_1"]
        n181["AFG_retire_the_uncles"]
        n182["AFG_seek_british_investment"]
        n183["AFG_visit_foreign_capitals"]
    end
    subgraph tier_3["Tier 3"]
        n184["AFG_expand_royal_guard"]
        n185["AFG_introduce_national_service"]
        n128["AFG_promote_the_counter_elite"]
        n186["AFG_reform_2"]
    end
    subgraph tier_4["Tier 4"]
        n187["AFG_ally_the_young_afghans"]
        n188["AFG_gain_religious_support_for_reforms"]
        n189["AFG_gant_refuge_to_jadidists"]
        n127["AFG_parliamentary_democracy"]
        n190["AFG_secure_dynasty"]
        n151["AFG_socialist_coup"]
    end
    subgraph tier_5["Tier 5"]
        n191["AFG_hold_elections"]
        n152["AFG_international_brigades"]
        n192["AFG_maintain_neutrality"]
        n193["AFG_reform_1"]
        n154["AFG_request_soviet_support"]
        n155["AFG_soviet_research_cooperation"]
        n156["AFG_state_atheism"]
    end
    subgraph tier_6["Tier 6"]
        n158["AFG_communist_industrialization"]
        n194["AFG_expel_allied_nationals"]
        n195["AFG_expel_axis_nationals"]
        n196["AFG_recruit_foreign_experts"]
        n197["AFG_reform_3"]
        n198["AFG_reform_4"]
        n159["AFG_support_soviets_in_asia"]
    end
    subgraph tier_7["Tier 7"]
        n160["AFG_communist_propaganda"]
        n199["AFG_concessions_to_pashtuns"]
        n161["AFG_integrate_tajik_and_uzbek_republics"]
        n200["AFG_rapprochement_with_non_pashtuns"]
        n201["AFG_seek_american_aid"]
        n162["AFG_sov_iran_war"]
    end
    subgraph tier_8["Tier 8"]
        n202["AFG_defending_democracy"]
        n163["AFG_development_in_taj"]
        n164["AFG_development_in_tms"]
        n165["AFG_development_in_uzb"]
    end
    subgraph tier_9["Tier 9"]
        n166["AFG_central_asian_unification"]
        n203["AFG_follower_of_islam"]
        n204["AFG_republic_of_afghanistan"]
        n205["AFG_sinkiang_intervention"]
    end
    n128 --> n187
    n28 --> n177
    n163 --> n166
    n165 --> n166
    n164 --> n166
    n156 --> n158
    n155 --> n158
    n158 --> n160
    n197 --> n199
    n200 --> n202
    n161 --> n163
    n161 --> n164
    n161 --> n165
    n183 --> n184
    n28 --> n178
    n192 --> n194
    n192 --> n195
    n202 --> n203
    n201 --> n203
    n178 --> n179
    n177 --> n179
    n128 --> n188
    n128 --> n189
    n127 --> n191
    n158 --> n161
    n159 --> n161
    n151 --> n152
    n127 --> n152
    n183 --> n185
    n190 --> n192
    n128 --> n127
    n177 --> n180
    n181 --> n128
    n198 --> n200
    n193 --> n196
    n188 --> n196
    n127 --> n193
    n188 --> n193
    n180 --> n186
    n182 --> n186
    n193 --> n197
    n191 --> n197
    n193 --> n198
    n202 --> n204
    n199 --> n204
    n151 --> n154
    n178 --> n181
    n186 --> n190
    n196 --> n201
    n177 --> n182
    n202 --> n205
    n147 --> n151
    n146 --> n151
    n128 --> n151
    n159 --> n162
    n151 --> n155
    n151 --> n156
    n156 --> n159
    n155 --> n159
    n178 --> n183
    n177 --> n183
    n27 x--x n28
    n177 x--x n178
```

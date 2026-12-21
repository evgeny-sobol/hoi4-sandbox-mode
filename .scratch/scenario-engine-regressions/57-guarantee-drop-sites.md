# Guarantee drops in scripts (research for ticket 57)

Every block with `relation = guarantee` and `active = no` found by reading the
game folder (V) and the Rt56 workshop folder (R) read-only, 181 active
sites after merging the two (and 11 inside `effect_tooltip`, which only
draw text and end nothing). Found with a brace-aware scan of `*.txt` under
`common/`, `events/` and `history/`; the scan sees only literal
`diplomatic_relation` blocks, not a guarantee ended any other way.

How to read it:

- S is the scope the block runs in, X the `country =` value. The scope is the
  guarantor: in `india.421.a` the block runs in `ENG` with `country = RAJ`, and
  the log charges ENG with `other=RAJ` (inferred from that one case and from
  `BEL_repudiate_treaty_with_france`, which tests `BEL = { has_guaranteed = FRA }`
  before it drops `country = FRA` in the BEL scope).
- Where: V = the game files only (Rt56 replaces the file); R = Rt56 only; V+R =
  both; V+R* = a game file that Rt56 does not replace, so it runs in both.
- Who chooses is read from the container: a focus is picked by its owner (the
  tree's country, taken from the focus id prefix), an event option by the
  recipient, a decision by the country that takes it. For events the recipient
  is not resolved per event ("recipient; not resolved"): it is S, X or a third
  country, and each event has to be read. `ROOT` in an event is the recipient.
- A variable scope (`PREV`, `FROM`, `THIS`) needs the surrounding loop to say
  which country it is.

| Who chooses                          | Sites |
|--------------------------------------|-------|
| recipient; not resolved              |    74 |
| the guarantor (focus owner)          |    46 |
| the guaranteed country (focus owner) |    17 |
| a third country (focus owner)        |    16 |
| recipient; variable scope            |     7 |
| no one (on_action)                   |     6 |
| recipient = guaranteed               |     4 |
| recipient = guarantor                |     4 |
| no one (history date block)          |     4 |
| the taker (AFG)                      |     2 |
| read the focus (variable scope)      |     1 |

| Where | Kind      | Container                                        | S (guarantor)                        | X (guaranteed) | Who chooses                          | File:line                                               |
|-------|-----------|--------------------------------------------------|--------------------------------------|----------------|--------------------------------------|---------------------------------------------------------|
| V+R   | focus     | BEL_repudiate_treaty_with_france                 | ENG                                  | BEL            | the guaranteed country (focus owner) | focus/belgium.txt:V2056/R1858                           |
| V+R   | focus     | BEL_repudiate_treaty_with_france                 | FRA                                  | BEL            | the guaranteed country (focus owner) | focus/belgium.txt:V2015/R1817                           |
| V+R   | focus     | BEL_repudiate_treaty_with_france                 | focus                                | ENG            | the guarantor (focus owner)          | focus/belgium.txt:V2071/R1873                           |
| V+R   | focus     | BEL_repudiate_treaty_with_france                 | focus                                | FRA            | the guarantor (focus owner)          | focus/belgium.txt:V2030/R1832                           |
| V+R   | focus     | BUL_defy_moscow                                  | focus                                | ROOT           | the guarantor (focus owner)          | focus/bulgaria.txt:V4754/R4654                          |
| V+R   | focus     | CZE_trust_in_the_west                            | ROM                                  | CZE            | the guaranteed country (focus owner) | focus/czechoslovakia.txt:V2788/R2707                    |
| V+R   | focus     | CZE_trust_in_the_west                            | focus                                | YUG            | the guarantor (focus owner)          | focus/czechoslovakia.txt:V2782/R2701                    |
| V+R   | focus     | FIN_british_threat                               | focus                                | ROOT           | the guarantor (focus owner)          | focus/finland.txt:V2784/R2864                           |
| V+R   | focus     | FIN_german_threat                                | focus                                | ROOT           | the guarantor (focus owner)          | focus/finland.txt:V4068/R4195                           |
| V+R   | focus     | FIN_keepers_of_the_baltic_countries              | ROOT                                 | PREV           | the guarantor (focus owner)          | focus/finland.txt:V3169/R3260                           |
| V+R   | focus     | FIN_keepers_of_the_north                         | ROOT                                 | PREV           | the guarantor (focus owner)          | focus/finland.txt:V9340/R9743                           |
| V+R   | focus     | FIN_soviet_threat                                | focus                                | ROOT           | the guarantor (focus owner)          | focus/finland.txt:V4310/R4451                           |
| V     | focus     | FRA_buy_time                                     | ROOT                                 | CZE            | the guarantor (focus owner)          | focus/france.txt:V4319                                  |
| V     | focus     | FRA_buy_time                                     | ROOT                                 | YUG            | the guarantor (focus owner)          | focus/france.txt:V4299                                  |
| V+R   | focus     | FRA_diplomatic_freedom                           | ROOT                                 | PREV           | the guarantor (focus owner)          | focus/france.txt:V5688/R4815                            |
| R     | focus     | FRA_go_with_britain                              | ROOT                                 | CZE            | the guarantor (focus owner)          | focus/france.txt:R3738                                  |
| R     | focus     | FRA_go_with_britain                              | ROOT                                 | YUG            | the guarantor (focus owner)          | focus/france.txt:R3718                                  |
| V+R   | focus     | GER_democratic_shield                            | ROOT                                 | PREV           | the guarantor (focus owner)          | focus/germany.txt:V26367/R28467                         |
| V+R   | focus     | GER_end_european_communism                       | ROOT                                 | PREV           | the guarantor (focus owner)          | focus/germany.txt:V32528/R34442                         |
| V+R   | focus     | GER_hegemony_over_europe                         | ROOT                                 | PREV           | the guarantor (focus owner)          | focus/germany.txt:V23776/R26291                         |
| V+R   | focus     | GER_the_end_to_fascist_europe                    | ROOT                                 | PREV           | the guarantor (focus owner)          | focus/germany.txt:V23602/R26118                         |
| V+R   | focus     | GER_the_final_blow_to_communism                  | ROOT                                 | PREV           | the guarantor (focus owner)          | focus/germany.txt:V15831/R17446                         |
| V     | focus     | GRE_bring_home_the_exiled_republicans            | ROM                                  | GRE            | the guaranteed country (focus owner) | focus/greece.txt:V61                                    |
| V     | focus     | GRE_recruit_the_fascists                         | ROM                                  | GRE            | the guaranteed country (focus owner) | focus/greece.txt:V2298                                  |
| R     | focus     | HON_corporate_expansion                          | USA                                  | COL            | a third country (focus owner)        | focus/honduras.txt:R2302                                |
| R     | focus     | HON_corporate_expansion                          | USA                                  | ECU            | a third country (focus owner)        | focus/honduras.txt:R2301                                |
| R     | focus     | HON_reclaim_costarica                            | USA                                  | COS            | a third country (focus owner)        | focus/honduras.txt:R5976                                |
| R     | focus     | HON_reclaim_cuba                                 | USA                                  | CUB            | a third country (focus owner)        | focus/honduras.txt:R6030                                |
| R     | focus     | HON_reclaim_guatemala                            | USA                                  | GUA            | a third country (focus owner)        | focus/honduras.txt:R5925                                |
| R     | focus     | HON_reclaim_hispanola                            | USA                                  | DOM            | a third country (focus owner)        | focus/honduras.txt:R6090                                |
| R     | focus     | HON_reclaim_hispanola                            | USA                                  | HAI            | a third country (focus owner)        | focus/honduras.txt:R6086                                |
| R     | focus     | HON_reclaim_mexico                               | USA                                  | MEX            | a third country (focus owner)        | focus/honduras.txt:R6151                                |
| R     | focus     | HON_reclaim_nicaragua                            | USA                                  | NIC            | a third country (focus owner)        | focus/honduras.txt:R5875                                |
| R     | focus     | HON_reclaim_salvador                             | USA                                  | ELS            | a third country (focus owner)        | focus/honduras.txt:R5828                                |
| R     | focus     | HON_restoration_wars                             | USA                                  | HON            | the guaranteed country (focus owner) | focus/honduras.txt:R5786                                |
| R     | focus     | HON_take_elsalvador                              | USA                                  | ELS            | a third country (focus owner)        | focus/honduras.txt:R1411                                |
| R     | focus     | HON_take_panama                                  | USA                                  | PAN            | a third country (focus owner)        | focus/honduras.txt:R1654                                |
| V+R   | focus     | IRQ_kurdish_revolt                               | ENG                                  | ROOT           | the guaranteed country (focus owner) | focus/iraq.txt:V9826/R8729                              |
| V+R   | focus     | IRQ_nationalize_the_anglo_iraqi_oil_company      | ENG                                  | ROOT           | the guaranteed country (focus owner) | focus/iraq.txt:V1299/R1117                              |
| V     | focus     | IRQ_revoke_anglo_iraq_treaty                     | ENG                                  | ROOT           | the guaranteed country (focus owner) | focus/iraq.txt:V7636                                    |
| V+R   | focus     | IRQ_take_advantage_of_british_weakness           | ENG                                  | ROOT           | the guaranteed country (focus owner) | focus/iraq.txt:V6875/R5952                              |
| V+R   | focus     | JAP_strike_down_the_enemy_of_the_people          | ROOT                                 | PREV           | the guarantor (focus owner)          | focus/japan.txt:V4999/R4973                             |
| R     | focus     | PRU_hit_colombia                                 | USA                                  | PRU            | the guaranteed country (focus owner) | focus/peru.txt:R10675                                   |
| R     | focus     | PRU_liberate_all_cab                             | USA                                  | DOM            | a third country (focus owner)        | focus/peru.txt:R9830                                    |
| R     | focus     | PRU_liberate_all_cab                             | USA                                  | HAI            | a third country (focus owner)        | focus/peru.txt:R9831                                    |
| R     | focus     | PRU_liberate_cub                                 | USA                                  | CUB            | a third country (focus owner)        | focus/peru.txt:R9790                                    |
| R     | focus     | POL_Align_With_Italy                             | POL                                  | FRA            | the guarantor (focus owner)          | focus/poland.txt:R17516                                 |
| R     | focus     | POL_Align_With_Italy                             | POL                                  | ROM            | the guarantor (focus owner)          | focus/poland.txt:R17520                                 |
| R     | focus     | POL_Align_With_Russia                            | POL                                  | FRA            | the guarantor (focus owner)          | focus/poland.txt:R17569                                 |
| R     | focus     | POL_Align_With_Russia                            | POL                                  | ROM            | the guarantor (focus owner)          | focus/poland.txt:R17573                                 |
| R     | focus     | POL_Found_Our_Own_Faction                        | POL                                  | FRA            | the guarantor (focus owner)          | focus/poland.txt:R19495                                 |
| R     | focus     | POL_Seek_Accommodation_With_Germany              | POL                                  | FRA            | the guarantor (focus owner)          | focus/poland.txt:R14695                                 |
| R     | focus     | POL_Seek_Accommodation_With_The_USSR             | POL                                  | FRA            | the guarantor (focus owner)          | focus/poland.txt:R16958                                 |
| R     | focus     | POL_Seek_Accommodation_With_The_USSR             | POL                                  | ROM            | the guarantor (focus owner)          | focus/poland.txt:R16962                                 |
| R     | focus     | POL_The_Intermarium                              | POL                                  | FRA            | the guarantor (focus owner)          | focus/poland.txt:R19359                                 |
| R     | focus     | POL_The_National_Radical_Camp                    | POL                                  | FRA            | the guarantor (focus owner)          | focus/poland.txt:R15939                                 |
| R     | focus     | POL_Third_Europe                                 | POL                                  | FRA            | the guarantor (focus owner)          | focus/poland.txt:R16316                                 |
| R     | focus     | POL_the_sanation_left                            | POL                                  | FRA            | the guarantor (focus owner)          | focus/poland.txt:R4516                                  |
| R     | focus     | bra_mercosul_expansao_focus                      | USA                                  | PREV           | read the focus (variable scope)      | focus/r56_brazil.txt:R3031                              |
| V     | focus     | ROM_appoint_german_friendly_government           | focus                                | CZE            | the guarantor (focus owner)          | focus/romania.txt:V2624                                 |
| V     | focus     | ROM_appoint_german_friendly_government           | focus                                | GRE            | the guarantor (focus owner)          | focus/romania.txt:V2629                                 |
| V     | focus     | ROM_appoint_german_friendly_government           | focus                                | TUR            | the guarantor (focus owner)          | focus/romania.txt:V2634                                 |
| V     | focus     | ROM_appoint_german_friendly_government           | focus                                | YUG            | the guarantor (focus owner)          | focus/romania.txt:V2619                                 |
| R     | focus     | ROM_exile_or_execution                           | focus                                | CZE            | the guarantor (focus owner)          | focus/romania.txt:R749                                  |
| R     | focus     | ROM_exile_or_execution                           | focus                                | GRE            | the guarantor (focus owner)          | focus/romania.txt:R754                                  |
| R     | focus     | ROM_exile_or_execution                           | focus                                | TUR            | the guarantor (focus owner)          | focus/romania.txt:R759                                  |
| R     | focus     | ROM_exile_or_execution                           | focus                                | YUG            | the guarantor (focus owner)          | focus/romania.txt:R744                                  |
| V+R*  | focus     | ROM_break_the_balkan_pact                        | focus                                | GRE            | the guarantor (focus owner)          | focus/romania_ttbe.txt:V8427                            |
| V+R*  | focus     | ROM_break_the_balkan_pact                        | focus                                | TUR            | the guarantor (focus owner)          | focus/romania_ttbe.txt:V8440                            |
| V+R*  | focus     | ROM_cooperate_against_communism                  | ROOT                                 | PREV           | the guarantor (focus owner)          | focus/romania_ttbe.txt:V8833                            |
| V+R*  | focus     | ROM_strengthen_german_relations                  | focus                                | GRE            | the guarantor (focus owner)          | focus/romania_ttbe.txt:V9039                            |
| V+R*  | focus     | ROM_strengthen_german_relations                  | focus                                | TUR            | the guarantor (focus owner)          | focus/romania_ttbe.txt:V9061                            |
| V+R*  | focus     | ROM_strengthen_german_relations                  | focus                                | YUG            | the guarantor (focus owner)          | focus/romania_ttbe.txt:V9050                            |
| V     | focus     | TUR_reconfigure_our_foreign_policy               | ROM                                  | TUR            | the guaranteed country (focus owner) | focus/turkey.txt:V5479                                  |
| R     | focus     | TUR_renew_the_turkish_soviet_non_aggression_pact | ROM                                  | TUR            | the guaranteed country (focus owner) | focus/turkey.txt:R6087                                  |
| R     | focus     | TUR_the_anglo_turkish_agreement                  | ROM                                  | TUR            | the guaranteed country (focus owner) | focus/turkey.txt:R3851                                  |
| R     | focus     | TUR_the_chester_concession                       | ROM                                  | TUR            | the guaranteed country (focus owner) | focus/turkey.txt:R4094                                  |
| R     | focus     | TUR_the_german_turkish_friendship_treaty         | ROM                                  | TUR            | the guaranteed country (focus owner) | focus/turkey.txt:R5120                                  |
| R     | focus     | TUR_the_italo_turkish_friendship_treaty          | ROM                                  | TUR            | the guaranteed country (focus owner) | focus/turkey.txt:R4770                                  |
| R     | focus     | VEN_latin_america_guardian                       | USA                                  | PREV           | a third country (focus owner)        | focus/venezuela.txt:R5163                               |
| V     | event     | -                                                | GER                                  | FIN            | recipient; not resolved              | events/AAT_Finland.txt:V3945                            |
| V     | event     | -                                                | GER                                  | FIN            | recipient; not resolved              | events/AAT_Finland.txt:V4166                            |
| R     | event     | -                                                | GER                                  | FIN            | recipient; not resolved              | events/AAT_Finland.txt:R3915                            |
| R     | event     | -                                                | GER                                  | FIN            | recipient; not resolved              | events/AAT_Finland.txt:R4136                            |
| R     | event     | -                                                | country_event                        | AUS            | recipient; not resolved              | events/Austria.txt:R7297                                |
| R     | event     | -                                                | country_event                        | AUS            | recipient; not resolved              | events/Austria.txt:R7335                                |
| R     | event     | -                                                | country_event                        | AUS            | recipient; not resolved              | events/Austria.txt:R7373                                |
| V     | event     | -                                                | ITA                                  | AUS            | recipient; not resolved              | events/BBA_Italy.txt:V10872                             |
| R     | event     | -                                                | ITA                                  | AUS            | recipient; not resolved              | events/BBA_Italy.txt:R10853                             |
| R     | event     | -                                                | FRA                                  | BEL            | recipient; not resolved              | events/BEL_additional_events.txt:R2003                  |
| R     | event     | -                                                | FRA                                  | BEL            | recipient; not resolved              | events/BEL_additional_events.txt:R2050                  |
| V     | event     | -                                                | country_event                        | TUR            | recipient; not resolved              | events/BFTB_Greece.txt:V7195                            |
| R     | event     | -                                                | country_event                        | TUR            | recipient; not resolved              | events/BFTB_Greece.txt:R7099                            |
| V     | event     | -                                                | GER                                  | IRQ            | recipient; not resolved              | events/BFTB_Turkey.txt:V3429                            |
| R     | event     | -                                                | GER                                  | IRQ            | recipient; not resolved              | events/BFTB_Turkey.txt:R3277                            |
| V     | event     | -                                                | ITA                                  | IRQ            | recipient; not resolved              | events/BFTB_Turkey.txt:V3441                            |
| R     | event     | -                                                | ITA                                  | IRQ            | recipient; not resolved              | events/BFTB_Turkey.txt:R3289                            |
| V     | event     | -                                                | TUR                                  | IRQ            | recipient; not resolved              | events/BFTB_Turkey.txt:V3417                            |
| R     | event     | -                                                | TUR                                  | IRQ            | recipient; not resolved              | events/BFTB_Turkey.txt:R3265                            |
| V     | event     | -                                                | country_event                        | YUG            | recipient; not resolved              | events/Britain.txt:V483                                 |
| R     | event     | -                                                | country_event                        | YUG            | recipient; not resolved              | events/Britain.txt:R489                                 |
| R     | event     | -                                                | country_event                        | MAC            | recipient; not resolved              | events/Bulgaria_events.txt:R1635                        |
| R     | event     | -                                                | SOV                                  | DEN            | recipient; not resolved              | events/DanishEvents.txt:R1742                           |
| V     | event     | -                                                | country_event                        | YUG            | recipient; not resolved              | events/France.txt:V1719                                 |
| V     | event     | -                                                | country_event                        | YUG            | recipient; not resolved              | events/France.txt:V1916                                 |
| R     | event     | -                                                | country_event                        | YUG            | recipient; not resolved              | events/France.txt:R3784                                 |
| R     | event     | -                                                | country_event                        | YUG            | recipient; not resolved              | events/France.txt:R3990                                 |
| R     | event     | -                                                | ENG                                  | CZE            | recipient; not resolved              | events/Germany.txt:R2866                                |
| R     | event     | -                                                | FRA                                  | CZE            | recipient; not resolved              | events/Germany.txt:R3087                                |
| R     | event     | -                                                | FRA                                  | CZE            | recipient; not resolved              | events/Germany.txt:R3372                                |
| R     | event     | -                                                | FRA                                  | YUG            | recipient; not resolved              | events/Germany.txt:R3104                                |
| R     | event     | -                                                | FRA                                  | YUG            | recipient; not resolved              | events/Germany.txt:R3389                                |
| R     | event     | -                                                | HOL                                  | CZE            | recipient; not resolved              | events/Germany.txt:R2848                                |
| V     | event     | -                                                | LIT                                  | POL            | recipient; not resolved              | events/Germany.txt:V8844                                |
| V     | event     | -                                                | country_event                        | CZE            | recipient; not resolved              | events/Germany.txt:V2332                                |
| V     | event     | -                                                | country_event                        | CZE            | recipient; not resolved              | events/Germany.txt:V2717                                |
| V     | event     | -                                                | country_event                        | CZE            | recipient; not resolved              | events/Germany.txt:V3107                                |
| V     | event     | -                                                | country_event                        | LIT            | recipient; not resolved              | events/Germany.txt:V8838                                |
| V     | event     | -                                                | country_event                        | YUG            | recipient; not resolved              | events/Germany.txt:V2745                                |
| V     | event     | -                                                | country_event                        | YUG            | recipient; not resolved              | events/Germany.txt:V3124                                |
| R     | event     | -                                                | ENG                                  | BRM            | recipient; not resolved              | events/India.txt:R3167                                  |
| R     | event     | -                                                | ENG                                  | PAK            | recipient; not resolved              | events/India.txt:R3152                                  |
| R     | event     | -                                                | ENG                                  | RAJ            | recipient; not resolved              | events/India.txt:R3142                                  |
| R     | event     | -                                                | SWI                                  | LIE            | recipient; not resolved              | events/Liechtenstein.txt:R1142                          |
| R     | event     | -                                                | country_event                        | LIE            | recipient; not resolved              | events/Liechtenstein.txt:R805                           |
| V     | event     | -                                                | country_event                        | CZE            | recipient; not resolved              | events/MUN_Czechoslovakia.txt:V1101                     |
| R     | event     | -                                                | country_event                        | CZE            | recipient; not resolved              | events/MUN_Czechoslovakia.txt:R1070                     |
| V     | event     | -                                                | FROM                                 | ROOT           | recipient = guaranteed               | events/NSB_Baltic.txt:V350                              |
| R     | event     | -                                                | FROM                                 | ROOT           | recipient = guaranteed               | events/NSB_Baltic.txt:R337                              |
| V     | event     | -                                                | country_event                        | FROM           | recipient; variable scope            | events/NSB_Baltic.txt:V344                              |
| R     | event     | -                                                | country_event                        | FROM           | recipient; variable scope            | events/NSB_Baltic.txt:R331                              |
| V     | event     | -                                                | ROOT                                 | PREV           | recipient = guarantor                | events/NSB_Soviet.txt:V6392                             |
| R     | event     | -                                                | ROOT                                 | PREV           | recipient = guarantor                | events/NSB_Soviet.txt:R6256                             |
| V     | event     | -                                                | country_event                        | ROOT           | recipient = guaranteed               | events/NSB_Soviet.txt:V6381                             |
| R     | event     | -                                                | country_event                        | ROOT           | recipient = guaranteed               | events/NSB_Soviet.txt:R6245                             |
| R     | event     | -                                                | POL                                  | FRA            | recipient; not resolved              | events/Poland.txt:R19                                   |
| R     | event     | -                                                | POL                                  | ROM            | recipient; not resolved              | events/Poland.txt:R20                                   |
| V     | event     | -                                                | country_event                        | FROM           | recipient; variable scope            | events/WUW_Austria.txt:V2966                            |
| R     | event     | -                                                | country_event                        | FROM           | recipient; variable scope            | events/WUW_Austria.txt:R3028                            |
| V     | event     | -                                                | LIT                                  | POL            | recipient; not resolved              | events/WUW_Germany.txt:V16881                           |
| V     | event     | -                                                | LIT                                  | POL            | recipient; not resolved              | events/WUW_Germany.txt:V17229                           |
| R     | event     | -                                                | LIT                                  | POL            | recipient; not resolved              | events/WUW_Germany.txt:R16792                           |
| R     | event     | -                                                | LIT                                  | POL            | recipient; not resolved              | events/WUW_Germany.txt:R17137                           |
| V     | event     | -                                                | ROOT                                 | FROM           | recipient = guarantor                | events/WUW_Germany.txt:V6159                            |
| R     | event     | -                                                | ROOT                                 | FROM           | recipient = guarantor                | events/WUW_Germany.txt:R6395                            |
| V     | event     | -                                                | country_event                        | LIT            | recipient; not resolved              | events/WUW_Germany.txt:V16875                           |
| V     | event     | -                                                | country_event                        | LIT            | recipient; not resolved              | events/WUW_Germany.txt:V17223                           |
| R     | event     | -                                                | country_event                        | LIT            | recipient; not resolved              | events/WUW_Germany.txt:R16786                           |
| R     | event     | -                                                | country_event                        | LIT            | recipient; not resolved              | events/WUW_Germany.txt:R17131                           |
| R     | event     | -                                                | USA                                  | PRU            | recipient; not resolved              | events/honduras.txt:R864                                |
| R     | event     | -                                                | country_event                        | GRE            | recipient; not resolved              | events/r56_Greece.txt:R398                              |
| R     | event     | -                                                | country_event                        | MON            | recipient; not resolved              | events/r56_KMT_events.txt:R10841                        |
| R     | event     | -                                                | country_event                        | TAN            | recipient; not resolved              | events/r56_KMT_events.txt:R10852                        |
| R     | event     | -                                                | country_event                        | TAN            | recipient; not resolved              | events/r56_KMT_events.txt:R11798                        |
| R     | event     | -                                                | ROM                                  | CZE            | recipient; not resolved              | events/r56_Poland.txt:R4083                             |
| R     | event     | -                                                | country_event                        | CZE            | recipient; not resolved              | events/r56_Poland.txt:R626                              |
| R     | event     | -                                                | ROM                                  | FROM           | recipient; variable scope            | events/r56_romania.txt:R738                             |
| R     | event     | -                                                | country_event                        | CZE            | recipient; not resolved              | events/r56_romania.txt:R1969                            |
| R     | event     | -                                                | country_event                        | GRE            | recipient; not resolved              | events/r56_romania.txt:R1974                            |
| R     | event     | -                                                | country_event                        | ROM            | recipient; not resolved              | events/r56_romania.txt:R1988                            |
| R     | event     | -                                                | country_event                        | TUR            | recipient; not resolved              | events/r56_romania.txt:R1979                            |
| R     | event     | -                                                | country_event                        | YUG            | recipient; not resolved              | events/r56_romania.txt:R1964                            |
| R     | event     | -                                                | country_event                        | KHM            | recipient; not resolved              | events/r56_sinkiang.txt:R164                            |
| R     | event     | -                                                | country_event                        | KHM            | recipient; not resolved              | events/r56_sinkiang.txt:R245                            |
| R     | event     | -                                                | country_event                        | SIK            | recipient; not resolved              | events/r56_sinkiang.txt:R346                            |
| R     | decision  | BEL_declaration_of_neutrality                    | FRA                                  | BEL            | recipient; not resolved              | decisions/BEL_HOL_decisions.txt:R40                     |
| R     | decision  | prepare_for_socialist_civil_war77                | POL                                  | FRA            | recipient; not resolved              | decisions/POL_socialism_political_decisions.txt:R27     |
| V+R   | decision  | SIA_start_limited_war_indochina                  | SIA_start_limited_war_indochina      | FROM           | recipient; variable scope            | decisions/SIA.txt:V849/R849                             |
| V+R   | decision  | SIA_start_limited_war_malaysia_burma             | SIA_start_limited_war_malaysia_burma | FROM           | recipient; variable scope            | decisions/SIA.txt:V1080/R1080                           |
| R     | decision  | AFG_rescind_the_turkish_afghan_defense_treaty    | AFG                                  | TUR            | the taker (AFG)                      | decisions/r56_AFG.txt:R12221                            |
| R     | decision  | AFG_rescind_the_turkish_afghan_defense_treaty    | TUR                                  | AFG            | the taker (AFG)                      | decisions/r56_AFG.txt:R12239                            |
| V     | on_action | -                                                | ROOT                                 | PREV           | no one (on_action)                   | on_actions/00_on_actions.txt:V1069                      |
| R     | on_action | -                                                | ROOT                                 | PREV           | no one (on_action)                   | on_actions/00_on_actions.txt:R791                       |
| R     | on_action | -                                                | AFG                                  | TUR            | no one (on_action)                   | on_actions/r56_focus_tree_selection_on_actions.txt:R201 |
| R     | on_action | -                                                | TUR                                  | AFG            | no one (on_action)                   | on_actions/r56_focus_tree_selection_on_actions.txt:R346 |
| R     | on_action | -                                                | AFG                                  | TUR            | no one (on_action)                   | on_actions/r56_on_actions.txt:R3999                     |
| R     | on_action | -                                                | TUR                                  | AFG            | no one (on_action)                   | on_actions/r56_on_actions.txt:R4026                     |
| V     | history   | -                                                | None                                 | ENG            | no one (history date block)          | history/countries/BEL - Belgium.txt:V590                |
| V     | history   | -                                                | None                                 | FRA            | no one (history date block)          | history/countries/BEL - Belgium.txt:V580                |
| V     | history   | -                                                | None                                 | BEL            | no one (history date block)          | history/countries/ENG - Britain.txt:V433                |
| V     | history   | -                                                | None                                 | BEL            | no one (history date block)          | history/countries/FRA - France.txt:V412                 |

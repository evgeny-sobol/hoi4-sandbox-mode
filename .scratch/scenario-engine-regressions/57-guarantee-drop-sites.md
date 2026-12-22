# Scripts that end a guarantee or a non-aggression pact (ticket 57)

Every `diplomatic_relation = { relation = guarantee / non_aggression_pact
active = no }` block in `common/`, `events/` and `history/` of the game
folder and of the Rt56 workshop folder, read-only, with the decision of the
ticket applied to it (ADR-0020).

- Mod: V = the vanilla mod (the game files), R = the Rt56 mod (the Rt56 file,
  or the game file where Rt56 does not replace it). A line number is that of the
  Rt56 file where a row is in both.
- Scope is the country or loop the block runs in (`own` = the scope of the focus,
  decision or event option itself); it is the guarantor, or one pact partner.
- Decided by: a focus is picked by the owner of its tree, a decision by the
  country that takes it, an event option by the recipient if the event has two
  or more options, and nobody decides an event with one option. Recipients are
  read from the scripts that fire the event, or from its own trigger; that is an
  inference from the scripts, not from a run.
- A block inside `effect_tooltip` only draws text and is left out. A guarantee or
  pact ended any other way (by the engine) is not seen.
- Guarantee blocks: 82 for the vanilla mod, 150 for the Rt56 mod. Pact blocks:
  36 and 72.
- A country that is bound by the obligation and started the chain of events (by
  its focus, decision or demand) decided the end, whoever gets the last event: it
  pays for its own guarantee and stays liable for its pact.
- `.scratch/scripts/check_obligation_sites.py` fails when a game or Rt56 update
  adds or moves a block.

## Cases decided by the user (2026-12-22)

Their starter is not treated as the one that ended the obligation:

| Event                | Outcome                           | Reason                                                                                   |
|----------------------|-----------------------------------|------------------------------------------------------------------------------------------|
| `denmark.44`         | SOV bound, DEN released           | SOV had a real choice, and DEN proposed trade, not an end of the pact                    |
| `germany.1002`       | GER and SOV released              | GER chose to honour the pact, its ally broke it, and `germany.14` comes to GER by itself |
| `bftb_turkey.77`     | guarantees of TUR, GER, ITA lapse | IRQ decides (option `77.a`, "fight"), and the TUR focus was support for IRQ              |
| `rt56.balkan_pact.3` | guarantee of ROM lapses           | ROM offered to strengthen the pact; the neighbour had a real choice and refused          |

## National focuses: guarantees (92)

| Mod | Container                                          | Scope | country = | Decided by  | Outcome                                                                 | File and line           |
|-----|----------------------------------------------------|-------|-----------|-------------|-------------------------------------------------------------------------|-------------------------|
| V+R | `BEL_repudiate_treaty_with_france`                 | FRA   | BEL       | BEL         | lapsed (marked)                                                         | belgium.txt:2015        |
| V+R | `BEL_repudiate_treaty_with_france`                 | ENG   | BEL       | BEL         | lapsed (marked)                                                         | belgium.txt:2056        |
| V+R | `BEL_repudiate_treaty_with_france`                 | own   | ENG       | BEL         | withdrawn, no mark                                                      | belgium.txt:2071        |
| V+R | `BEL_repudiate_treaty_with_france`                 | own   | ENG       | BEL         | withdrawn, no mark                                                      | belgium.txt:2049        |
| V+R | `BEL_repudiate_treaty_with_france`                 | own   | FRA       | BEL         | withdrawn, no mark                                                      | belgium.txt:2030        |
| V+R | `BEL_repudiate_treaty_with_france`                 | own   | FRA       | BEL         | withdrawn, no mark                                                      | belgium.txt:2008        |
| V+R | `BUL_defy_moscow`                                  | own   | ROOT      | focus owner | no mark: the block targets its own scope, so it ends nothing (inferred) | bulgaria.txt:4754       |
| V+R | `CZE_trust_in_the_west`                            | ROM   | CZE       | CZE         | lapsed (marked)                                                         | czechoslovakia.txt:2788 |
| V+R | `CZE_trust_in_the_west`                            | own   | YUG       | CZE         | withdrawn, no mark                                                      | czechoslovakia.txt:2782 |
| V+R | `FIN_british_threat`                               | own   | ROOT      | focus owner | no mark: the block targets its own scope, so it ends nothing (inferred) | finland.txt:2784        |
| V+R | `FIN_german_threat`                                | own   | ROOT      | focus owner | no mark: the block targets its own scope, so it ends nothing (inferred) | finland.txt:4068        |
| V+R | `FIN_keepers_of_the_baltic_countries`              | ROOT  | PREV      | FIN         | withdrawn, no mark                                                      | finland.txt:2909        |
| V+R | `FIN_keepers_of_the_baltic_countries`              | ROOT  | PREV      | FIN         | withdrawn, no mark                                                      | finland.txt:3039        |
| V+R | `FIN_keepers_of_the_baltic_countries`              | ROOT  | PREV      | FIN         | withdrawn, no mark                                                      | finland.txt:3169        |
| V+R | `FIN_keepers_of_the_north`                         | ROOT  | PREV      | FIN         | withdrawn, no mark                                                      | finland.txt:9340        |
| V+R | `FIN_keepers_of_the_north`                         | ROOT  | PREV      | FIN         | withdrawn, no mark                                                      | finland.txt:8706        |
| V+R | `FIN_keepers_of_the_north`                         | ROOT  | PREV      | FIN         | withdrawn, no mark                                                      | finland.txt:8815        |
| V+R | `FIN_keepers_of_the_north`                         | ROOT  | PREV      | FIN         | withdrawn, no mark                                                      | finland.txt:8923        |
| V+R | `FIN_keepers_of_the_north`                         | ROOT  | PREV      | FIN         | withdrawn, no mark                                                      | finland.txt:9059        |
| V+R | `FIN_keepers_of_the_north`                         | ROOT  | PREV      | FIN         | withdrawn, no mark                                                      | finland.txt:9200        |
| V+R | `FIN_soviet_threat`                                | own   | ROOT      | focus owner | no mark: the block targets its own scope, so it ends nothing (inferred) | finland.txt:4310        |
| V   | `FRA_buy_time`                                     | ROOT  | CZE       | FRA         | withdrawn, no mark                                                      | france.txt:4319         |
| V   | `FRA_buy_time`                                     | ROOT  | YUG       | FRA         | withdrawn, no mark                                                      | france.txt:4299         |
| V+R | `FRA_diplomatic_freedom`                           | ROOT  | PREV      | FRA         | withdrawn, no mark                                                      | france.txt:5688         |
| R   | `FRA_go_with_britain`                              | ROOT  | CZE       | FRA         | withdrawn, no mark                                                      | france.txt:3738         |
| R   | `FRA_go_with_britain`                              | ROOT  | YUG       | FRA         | withdrawn, no mark                                                      | france.txt:3718         |
| V+R | `GER_democratic_shield`                            | ROOT  | PREV      | GER         | withdrawn, no mark                                                      | germany.txt:26367       |
| V+R | `GER_end_european_communism`                       | ROOT  | PREV      | GER         | withdrawn, no mark                                                      | germany.txt:32528       |
| V+R | `GER_hegemony_over_europe`                         | ROOT  | PREV      | GER         | withdrawn, no mark                                                      | germany.txt:23776       |
| V+R | `GER_the_end_to_fascist_europe`                    | ROOT  | PREV      | GER         | withdrawn, no mark                                                      | germany.txt:23602       |
| V+R | `GER_the_final_blow_to_communism`                  | ROOT  | PREV      | GER         | withdrawn, no mark                                                      | germany.txt:15831       |
| V   | `GRE_bring_home_the_exiled_republicans`            | ROM   | GRE       | GRE         | lapsed (marked)                                                         | greece.txt:61           |
| V   | `GRE_recruit_the_fascists`                         | ROM   | GRE       | GRE         | lapsed (marked)                                                         | greece.txt:2298         |
| R   | `HON_corporate_expansion`                          | USA   | COL       | HON         | lapsed (marked)                                                         | honduras.txt:2302       |
| R   | `HON_corporate_expansion`                          | USA   | ECU       | HON         | lapsed (marked)                                                         | honduras.txt:2301       |
| R   | `HON_reclaim_costarica`                            | USA   | COS       | HON         | lapsed (marked)                                                         | honduras.txt:5976       |
| R   | `HON_reclaim_cuba`                                 | USA   | CUB       | HON         | lapsed (marked)                                                         | honduras.txt:6030       |
| R   | `HON_reclaim_guatemala`                            | USA   | GUA       | HON         | lapsed (marked)                                                         | honduras.txt:5925       |
| R   | `HON_reclaim_hispanola`                            | USA   | DOM       | HON         | lapsed (marked)                                                         | honduras.txt:6090       |
| R   | `HON_reclaim_hispanola`                            | USA   | HAI       | HON         | lapsed (marked)                                                         | honduras.txt:6086       |
| R   | `HON_reclaim_mexico`                               | USA   | MEX       | HON         | lapsed (marked)                                                         | honduras.txt:6151       |
| R   | `HON_reclaim_nicaragua`                            | USA   | NIC       | HON         | lapsed (marked)                                                         | honduras.txt:5875       |
| R   | `HON_reclaim_salvador`                             | USA   | ELS       | HON         | lapsed (marked)                                                         | honduras.txt:5828       |
| R   | `HON_restoration_wars`                             | USA   | HON       | HON         | lapsed (marked)                                                         | honduras.txt:5786       |
| R   | `HON_take_elsalvador`                              | USA   | ELS       | HON         | lapsed (marked)                                                         | honduras.txt:1411       |
| R   | `HON_take_panama`                                  | USA   | PAN       | HON         | lapsed (marked)                                                         | honduras.txt:1654       |
| V+R | `IRQ_kurdish_revolt`                               | ENG   | ROOT      | IRQ         | lapsed (marked)                                                         | iraq.txt:9826           |
| V+R | `IRQ_nationalize_the_anglo_iraqi_oil_company`      | ENG   | ROOT      | IRQ         | lapsed (marked)                                                         | iraq.txt:1299           |
| V   | `IRQ_revoke_anglo_iraq_treaty`                     | ENG   | ROOT      | IRQ         | lapsed (marked)                                                         | iraq.txt:7636           |
| V+R | `IRQ_take_advantage_of_british_weakness`           | ENG   | ROOT      | IRQ         | lapsed (marked)                                                         | iraq.txt:6875           |
| V+R | `JAP_strike_down_the_enemy_of_the_people`          | ROOT  | PREV      | JAP         | withdrawn, no mark                                                      | japan.txt:4999          |
| R   | `PRU_hit_colombia`                                 | USA   | PRU       | PRU         | lapsed (marked)                                                         | peru.txt:10675          |
| R   | `PRU_liberate_all_cab`                             | USA   | DOM       | PRU         | lapsed (marked)                                                         | peru.txt:9830           |
| R   | `PRU_liberate_all_cab`                             | USA   | HAI       | PRU         | lapsed (marked)                                                         | peru.txt:9831           |
| R   | `PRU_liberate_cub`                                 | USA   | CUB       | PRU         | lapsed (marked)                                                         | peru.txt:9790           |
| R   | `POL_Align_With_Italy`                             | POL   | FRA       | POL         | withdrawn, no mark                                                      | poland.txt:17516        |
| R   | `POL_Align_With_Italy`                             | POL   | ROM       | POL         | withdrawn, no mark                                                      | poland.txt:17520        |
| R   | `POL_Align_With_Russia`                            | POL   | FRA       | POL         | withdrawn, no mark                                                      | poland.txt:17569        |
| R   | `POL_Align_With_Russia`                            | POL   | ROM       | POL         | withdrawn, no mark                                                      | poland.txt:17573        |
| R   | `POL_Found_Our_Own_Faction`                        | POL   | FRA       | POL         | withdrawn, no mark                                                      | poland.txt:19495        |
| R   | `POL_Seek_Accommodation_With_Germany`              | POL   | FRA       | POL         | withdrawn, no mark                                                      | poland.txt:14695        |
| R   | `POL_Seek_Accommodation_With_The_USSR`             | POL   | FRA       | POL         | withdrawn, no mark                                                      | poland.txt:16958        |
| R   | `POL_Seek_Accommodation_With_The_USSR`             | POL   | ROM       | POL         | withdrawn, no mark                                                      | poland.txt:16962        |
| R   | `POL_The_Intermarium`                              | POL   | FRA       | POL         | withdrawn, no mark                                                      | poland.txt:19359        |
| R   | `POL_The_National_Radical_Camp`                    | POL   | FRA       | POL         | withdrawn, no mark                                                      | poland.txt:15939        |
| R   | `POL_Third_Europe`                                 | POL   | FRA       | POL         | withdrawn, no mark                                                      | poland.txt:16316        |
| R   | `POL_the_sanation_left`                            | POL   | FRA       | POL         | withdrawn, no mark                                                      | poland.txt:4516         |
| R   | `bra_mercosul_expansao_focus`                      | USA   | PREV      | BRA         | lapsed (marked)                                                         | r56_brazil.txt:3031     |
| V   | `ROM_appoint_german_friendly_government`           | own   | CZE       | ROM         | withdrawn, no mark                                                      | romania.txt:2624        |
| V   | `ROM_appoint_german_friendly_government`           | own   | GRE       | ROM         | withdrawn, no mark                                                      | romania.txt:2629        |
| V   | `ROM_appoint_german_friendly_government`           | own   | TUR       | ROM         | withdrawn, no mark                                                      | romania.txt:2634        |
| V   | `ROM_appoint_german_friendly_government`           | own   | YUG       | ROM         | withdrawn, no mark                                                      | romania.txt:2619        |
| R   | `ROM_exile_or_execution`                           | own   | CZE       | ROM         | withdrawn, no mark                                                      | romania.txt:749         |
| R   | `ROM_exile_or_execution`                           | own   | GRE       | ROM         | withdrawn, no mark                                                      | romania.txt:754         |
| R   | `ROM_exile_or_execution`                           | own   | TUR       | ROM         | withdrawn, no mark                                                      | romania.txt:759         |
| R   | `ROM_exile_or_execution`                           | own   | YUG       | ROM         | withdrawn, no mark                                                      | romania.txt:744         |
| V+R | `ROM_break_the_balkan_pact`                        | own   | GRE       | ROM         | withdrawn, no mark                                                      | romania_ttbe.txt:8427   |
| V+R | `ROM_break_the_balkan_pact`                        | own   | TUR       | ROM         | withdrawn, no mark                                                      | romania_ttbe.txt:8440   |
| V+R | `ROM_cooperate_against_communism`                  | ROOT  | PREV      | ROM         | withdrawn, no mark                                                      | romania_ttbe.txt:8833   |
| V+R | `ROM_strengthen_german_relations`                  | own   | GRE       | ROM         | withdrawn, no mark                                                      | romania_ttbe.txt:9039   |
| V+R | `ROM_strengthen_german_relations`                  | own   | TUR       | ROM         | withdrawn, no mark                                                      | romania_ttbe.txt:9061   |
| V+R | `ROM_strengthen_german_relations`                  | own   | YUG       | ROM         | withdrawn, no mark                                                      | romania_ttbe.txt:9050   |
| V   | `TUR_reconfigure_our_foreign_policy`               | ROM   | TUR       | TUR         | lapsed (marked)                                                         | turkey.txt:5479         |
| R   | `TUR_renew_the_turkish_soviet_non_aggression_pact` | ROM   | TUR       | TUR         | lapsed (marked)                                                         | turkey.txt:6087         |
| R   | `TUR_the_anglo_turkish_agreement`                  | ROM   | TUR       | TUR         | lapsed (marked)                                                         | turkey.txt:3851         |
| R   | `TUR_the_chester_concession`                       | ROM   | TUR       | TUR         | lapsed (marked)                                                         | turkey.txt:4094         |
| R   | `TUR_the_german_turkish_friendship_treaty`         | ROM   | TUR       | TUR         | lapsed (marked)                                                         | turkey.txt:5120         |
| R   | `TUR_the_italo_turkish_friendship_treaty`          | ROM   | TUR       | TUR         | lapsed (marked)                                                         | turkey.txt:4770         |
| R   | `VEN_latin_america_guardian`                       | USA   | PREV      | VEN         | lapsed (marked)                                                         | venezuela.txt:5148      |
| R   | `VEN_latin_america_guardian`                       | USA   | PREV      | VEN         | lapsed (marked)                                                         | venezuela.txt:5153      |
| R   | `VEN_latin_america_guardian`                       | USA   | PREV      | VEN         | lapsed (marked)                                                         | venezuela.txt:5158      |
| R   | `VEN_latin_america_guardian`                       | USA   | PREV      | VEN         | lapsed (marked)                                                         | venezuela.txt:5163      |

## National focuses: non-aggression pacts (29)

| Mod | Container                                 | Scope               | country = | Decided by  | Outcome                                                                 | File and line             |
|-----|-------------------------------------------|---------------------|-----------|-------------|-------------------------------------------------------------------------|---------------------------|
| V+R | `BUL_defy_moscow`                         | own                 | ROOT      | focus owner | no mark: the block targets its own scope, so it ends nothing (inferred) | bulgaria.txt:4744         |
| V+R | `FIN_british_threat`                      | own                 | ROOT      | focus owner | no mark: the block targets its own scope, so it ends nothing (inferred) | finland.txt:2774          |
| V+R | `FIN_german_threat`                       | own                 | ROOT      | focus owner | no mark: the block targets its own scope, so it ends nothing (inferred) | finland.txt:4058          |
| V+R | `FIN_keepers_of_the_baltic_countries`     | ROOT                | PREV      | FIN         | released: the other country of the loop (marked)                        | finland.txt:2899          |
| V+R | `FIN_keepers_of_the_baltic_countries`     | ROOT                | PREV      | FIN         | released: the other country of the loop (marked)                        | finland.txt:3029          |
| V+R | `FIN_keepers_of_the_baltic_countries`     | ROOT                | PREV      | FIN         | released: the other country of the loop (marked)                        | finland.txt:3159          |
| V+R | `FIN_keepers_of_the_north`                | ROOT                | PREV      | FIN         | released: the other country of the loop (marked)                        | finland.txt:9330          |
| V+R | `FIN_keepers_of_the_north`                | ROOT                | PREV      | FIN         | released: the other country of the loop (marked)                        | finland.txt:8696          |
| V+R | `FIN_keepers_of_the_north`                | ROOT                | PREV      | FIN         | released: the other country of the loop (marked)                        | finland.txt:8805          |
| V+R | `FIN_keepers_of_the_north`                | ROOT                | PREV      | FIN         | released: the other country of the loop (marked)                        | finland.txt:8913          |
| V+R | `FIN_keepers_of_the_north`                | ROOT                | PREV      | FIN         | released: the other country of the loop (marked)                        | finland.txt:9049          |
| V+R | `FIN_keepers_of_the_north`                | ROOT                | PREV      | FIN         | released: the other country of the loop (marked)                        | finland.txt:9190          |
| V+R | `FIN_soviet_threat`                       | own                 | ROOT      | focus owner | no mark: the block targets its own scope, so it ends nothing (inferred) | finland.txt:4300          |
| R   | `GER_an_eye_towards_the_east`             | own                 | EST       | GER         | released: EST (marked)                                                  | germany.txt:46177         |
| R   | `GER_an_eye_towards_the_east`             | own                 | LAT       | GER         | released: LAT (marked)                                                  | germany.txt:46167         |
| R   | `GER_an_eye_towards_the_east`             | own                 | SOV       | GER         | released: SOV (marked)                                                  | germany.txt:46187         |
| V+R | `GER_democratic_shield`                   | ROOT                | PREV      | GER         | released: the other country of the loop (marked)                        | germany.txt:26379         |
| V+R | `GER_end_european_communism`              | ROOT                | PREV      | GER         | released: the other country of the loop (marked)                        | germany.txt:32540         |
| V+R | `GER_hegemony_over_europe`                | ROOT                | PREV      | GER         | released: the other country of the loop (marked)                        | germany.txt:23788         |
| V+R | `GER_the_end_to_fascist_europe`           | ROOT                | PREV      | GER         | released: the other country of the loop (marked)                        | germany.txt:23614         |
| V+R | `GER_the_final_blow_to_communism`         | ROOT                | PREV      | GER         | released: the other country of the loop (marked)                        | germany.txt:15844         |
| V+R | `JAP_occupy_siam`                         | own                 | SIA       | JAP         | released: SIA (marked)                                                  | japan.txt:14163           |
| V+R | `JAP_strike_down_the_enemy_of_the_people` | ROOT                | PREV      | JAP         | released: the other country of the loop (marked)                        | japan.txt:5011            |
| R   | `MON_rebuke_1932_mediation_issue`         | every_other_country | PREV      | MON         | released: every_other_country (marked)                                  | mongolia.txt:5679         |
| R   | `POL_Draw_Closer_To_France`               | POL                 | GER       | POL         | released: GER (marked)                                                  | poland.txt:18830          |
| R   | `POL_Minsk_Or_War`                        | POL                 | SOV       | POL         | released: SOV (marked)                                                  | poland.txt:19881          |
| R   | `POL_Nationalist_Rhetoric`                | POL                 | GER       | POL         | released: GER (marked)                                                  | poland.txt:15879          |
| R   | `POL_Silesia_Or_War`                      | POL                 | GER       | POL         | released: GER (marked)                                                  | poland.txt:18067          |
| R   | `AFG_waaidu`                              | own                 | SOV       | AFG         | released: SOV (marked)                                                  | r56_afghanistan.txt:11101 |

## Events: guarantees (64)

| Mod | Container                                | Scope                           | country = | Started by                  | Decided by                          | Outcome                             | File and line                  |
|-----|------------------------------------------|---------------------------------|-----------|-----------------------------|-------------------------------------|-------------------------------------|--------------------------------|
| V+R | `AAT_finland_continuation_war.10`        | GER                             | FIN       | FIN                         | FIN (starter)                       | lapsed (marked)                     | AAT_Finland.txt:3945           |
| V+R | `AAT_finland_continuation_war.12`        | GER                             | FIN       | FIN                         | FIN (starter)                       | lapsed (marked)                     | AAT_Finland.txt:4166           |
| R   | `austria.138`                            | every_country_with_original_tag | AUS       | AUS                         | the recipient, who is the guarantor | withdrawn, no mark                  | Austria.txt:7297               |
| R   | `austria.138`                            | every_country_with_original_tag | AUS       | AUS                         | the recipient, who is the guarantor | withdrawn, no mark                  | Austria.txt:7335               |
| R   | `austria.139`                            | every_country_with_original_tag | AUS       | AUS                         | no one (one option)                 | lapsed (marked)                     | Austria.txt:7373               |
| V+R | `BBA_italy_interaction_events.24`        | ITA                             | AUS       | GER                         | the recipient, who is the guarantor | withdrawn, no mark                  | BBA_Italy.txt:10872            |
| R   | `belgium.118`                            | FRA                             | BEL       | BEL                         | BEL                                 | lapsed (marked)                     | BEL_additional_events.txt:2003 |
| R   | `belgium.119`                            | FRA                             | BEL       | BEL                         | BEL                                 | lapsed (marked)                     | BEL_additional_events.txt:2050 |
| V+R | `bftb_greece.234`                        | own                             | TUR       | not traced further          | the recipient, who is the guarantor | withdrawn, no mark                  | BFTB_Greece.txt:7195           |
| V+R | `bftb_turkey.77`                         | TUR                             | IRQ       | TUR (game), EGY (Rt56)      | IRQ                                 | lapsed (marked)                     | BFTB_Turkey.txt:3417           |
| V+R | `bftb_turkey.77`                         | GER                             | IRQ       | TUR (game), EGY (Rt56)      | IRQ                                 | lapsed (marked)                     | BFTB_Turkey.txt:3429           |
| V+R | `bftb_turkey.77`                         | ITA                             | IRQ       | TUR (game), EGY (Rt56)      | IRQ                                 | lapsed (marked)                     | BFTB_Turkey.txt:3441           |
| V+R | `britain.14`                             | own                             | YUG       | GER                         | the recipient, who is the guarantor | withdrawn, no mark                  | Britain.txt:483                |
| R   | `axis_minors_bulgaria.71`                | own                             | MAC       | BUL                         | BUL (starter)                       | withdrawn, no mark                  | Bulgaria_events.txt:1635       |
| R   | `denmark.44`                             | SOV                             | DEN       | DEN                         | SOV                                 | withdrawn, no mark                  | DanishEvents.txt:1742          |
| V+R | `france.25`                              | own                             | YUG       | GER                         | the recipient, who is the guarantor | withdrawn, no mark                  | France.txt:1719                |
| V+R | `france.26`                              | own                             | YUG       | GER                         | the recipient, who is the guarantor | withdrawn, no mark                  | France.txt:1916                |
| V   | `germany.40`                             | own                             | CZE       | GER                         | the recipient, who is the guarantor | withdrawn, no mark                  | Germany.txt:2332               |
| R   | `germany.40`                             | HOL                             | CZE       | GER                         | the recipient, who is the guarantor | withdrawn, no mark                  | Germany.txt:2848               |
| R   | `germany.40`                             | ENG                             | CZE       | GER                         | the recipient, who is the guarantor | withdrawn, no mark                  | Germany.txt:2866               |
| V   | `germany.41`                             | own                             | CZE       | GER                         | the recipient, who is the guarantor | withdrawn, no mark                  | Germany.txt:2717               |
| R   | `germany.41`                             | FRA                             | CZE       | GER                         | the recipient, who is the guarantor | withdrawn, no mark                  | Germany.txt:3087               |
| V   | `germany.41`                             | own                             | YUG       | GER                         | the recipient, who is the guarantor | withdrawn, no mark                  | Germany.txt:2745               |
| R   | `germany.41`                             | FRA                             | YUG       | GER                         | the recipient, who is the guarantor | withdrawn, no mark                  | Germany.txt:3104               |
| V   | `germany.42`                             | own                             | CZE       | GER                         | the recipient, who is the guarantor | withdrawn, no mark                  | Germany.txt:3107               |
| R   | `germany.42`                             | FRA                             | CZE       | GER                         | the recipient, who is the guarantor | withdrawn, no mark                  | Germany.txt:3372               |
| V   | `germany.42`                             | own                             | YUG       | GER                         | the recipient, who is the guarantor | withdrawn, no mark                  | Germany.txt:3124               |
| R   | `germany.42`                             | FRA                             | YUG       | GER                         | the recipient, who is the guarantor | withdrawn, no mark                  | Germany.txt:3389               |
| V   | `germany.86`                             | own                             | LIT       | GER                         | POL                                 | withdrawn, no mark                  | Germany.txt:8838               |
| V   | `germany.86`                             | LIT                             | POL       | GER                         | POL                                 | lapsed (marked)                     | Germany.txt:8844               |
| R   | `hon.39`                                 | USA                             | PRU       | -                           | no one (one option)                 | lapsed (marked)                     | honduras.txt:864               |
| R   | `india.421`                              | ENG                             | BRM       | RAJ                         | the recipient, who is the guarantor | withdrawn, no mark                  | India.txt:3167                 |
| R   | `india.421`                              | ENG                             | PAK       | RAJ                         | the recipient, who is the guarantor | withdrawn, no mark                  | India.txt:3152                 |
| R   | `india.421`                              | ENG                             | RAJ       | RAJ                         | the recipient, who is the guarantor | withdrawn, no mark                  | India.txt:3142                 |
| R   | `liechtenstein.21`                       | own                             | LIE       | LIE                         | the recipient, who is the guarantor | withdrawn, no mark                  | Liechtenstein.txt:805          |
| R   | `liechtenstein.31`                       | SWI                             | LIE       | LIE                         | no one (one option)                 | lapsed (marked)                     | Liechtenstein.txt:1142         |
| V+R | `MUN_czech.7`                            | own                             | CZE       | GER                         | the recipient, who is the guarantor | withdrawn, no mark                  | MUN_Czechoslovakia.txt:1101    |
| V+R | `BALTIC_events.203`                      | own                             | FROM      | the taker (LIT, LAT or EST) | the taker (starter)                 | lapsed (marked)                     | NSB_Baltic.txt:344             |
| V+R | `BALTIC_events.203`                      | FROM                            | ROOT      | the taker (LIT, LAT or EST) | the taker (starter)                 | withdrawn, no mark                  | NSB_Baltic.txt:350             |
| V+R | `NSB_soviet_foreign_politics_events.285` | ROOT                            | PREV      | SIK                         | SIK                                 | withdrawn, no mark                  | NSB_Soviet.txt:6392            |
| V+R | `NSB_soviet_foreign_politics_events.285` | every_other_country             | ROOT      | SIK                         | SIK                                 | lapsed (marked)                     | NSB_Soviet.txt:6381            |
| R   | `poland.1`                               | POL                             | FRA       | GER                         | no one (one option)                 | lapsed (marked)                     | Poland.txt:19                  |
| R   | `poland.1`                               | POL                             | ROM       | GER                         | no one (one option)                 | lapsed (marked)                     | Poland.txt:20                  |
| R   | `greece.17`                              | own                             | GRE       | -                           | -                                   | no mark: no script fires this event | r56_Greece.txt:398             |
| R   | `KMT_event.13`                           | own                             | MON       | CHI                         | the recipient, who is the guarantor | withdrawn, no mark                  | r56_KMT_events.txt:10841       |
| R   | `KMT_event.13`                           | own                             | TAN       | CHI                         | the recipient, who is the guarantor | withdrawn, no mark                  | r56_KMT_events.txt:10852       |
| R   | `KMT_event.40`                           | own                             | TAN       | -                           | -                                   | no mark: no script fires this event | r56_KMT_events.txt:11798       |
| R   | `poland.112`                             | ROM                             | CZE       | POL                         | CZE                                 | lapsed (marked)                     | r56_Poland.txt:4083            |
| R   | `poland_r56.22`                          | random_country                  | CZE       | POL                         | the recipient, who is the guarantor | withdrawn, no mark                  | r56_Poland.txt:626             |
| R   | `rt56.balkan_pact.3`                     | ROM                             | FROM      | ROM                         | FROM, who refused ROM's offer       | lapsed (marked)                     | r56_romania.txt:738            |
| R   | `rt56.rom_general_election.5`            | own                             | CZE       | ROM                         | ROM (starter)                       | withdrawn, no mark                  | r56_romania.txt:1969           |
| R   | `rt56.rom_general_election.5`            | own                             | GRE       | ROM                         | ROM (starter)                       | withdrawn, no mark                  | r56_romania.txt:1974           |
| R   | `rt56.rom_general_election.5`            | every_country                   | ROM       | ROM                         | ROM (starter)                       | lapsed (marked)                     | r56_romania.txt:1988           |
| R   | `rt56.rom_general_election.5`            | own                             | TUR       | ROM                         | ROM (starter)                       | withdrawn, no mark                  | r56_romania.txt:1979           |
| R   | `rt56.rom_general_election.5`            | own                             | YUG       | ROM                         | ROM (starter)                       | withdrawn, no mark                  | r56_romania.txt:1964           |
| R   | `sik.2`                                  | own                             | KHM       | SIK                         | the recipient, who is the guarantor | withdrawn, no mark                  | r56_sinkiang.txt:164           |
| R   | `sik.2`                                  | own                             | KHM       | SIK                         | the recipient, who is the guarantor | withdrawn, no mark                  | r56_sinkiang.txt:245           |
| R   | `sik.6`                                  | own                             | SIK       | SOV                         | the recipient, who is the guarantor | withdrawn, no mark                  | r56_sinkiang.txt:346           |
| V+R | `AUS_political_events.30`                | own                             | FROM      | AUS                         | the recipient, who is the guarantor | withdrawn, no mark                  | WUW_Austria.txt:2966           |
| V+R | `wuw_GER_diplomacy.113`                  | ROOT                            | FROM      | GER                         | recipient                           | withdrawn, no mark                  | WUW_Germany.txt:6159           |
| V+R | `wuw_GER_realpolitik.17`                 | own                             | LIT       | GER                         | POL                                 | withdrawn, no mark                  | WUW_Germany.txt:16875          |
| V+R | `wuw_GER_realpolitik.17`                 | LIT                             | POL       | GER                         | POL                                 | lapsed (marked)                     | WUW_Germany.txt:16881          |
| V+R | `wuw_GER_realpolitik.20`                 | own                             | LIT       | GER                         | POL                                 | withdrawn, no mark                  | WUW_Germany.txt:17223          |
| V+R | `wuw_GER_realpolitik.20`                 | LIT                             | POL       | GER                         | POL                                 | lapsed (marked)                     | WUW_Germany.txt:17229          |

## Events: non-aggression pacts (31)

| Mod | Container                                | Scope               | country = | Started by | Decided by      | Outcome                                                          | File and line            |
|-----|------------------------------------------|---------------------|-----------|------------|-----------------|------------------------------------------------------------------|--------------------------|
| V+R | `AAT_finland_continuation_war.10`        | FIN                 | GER       | FIN        | FIN (starter)   | released: GER (marked)                                           | AAT_Finland.txt:3938     |
| V+R | `AAT_finland_continuation_war.12`        | FIN                 | GER       | FIN        | FIN (starter)   | released: GER (marked)                                           | AAT_Finland.txt:4159     |
| R   | `denmark.103`                            | own                 | GER       | -          | -               | no mark: no script fires this event                              | DanishEvents.txt:901     |
| R   | `denmark.44`                             | SOV                 | DEN       | DEN        | SOV             | released: DEN (marked)                                           | DanishEvents.txt:1737    |
| V+R | `germany.1002`                           | GER                 | SOV       | GER        | a third country | both released (marked)                                           | Germany.txt:1086         |
| V+R | `germany.14`                             | own                 | SOV       | GER        | GER             | released: SOV (marked)                                           | Germany.txt:807          |
| V   | `germany.88`                             | OVERLORD            | GER       | GER        | GER (starter)   | released: OVERLORD (marked)                                      | Germany.txt:8933         |
| V   | `germany.88`                             | POL                 | GER       | GER        | GER (starter)   | released: POL (marked)                                           | Germany.txt:8948         |
| R   | `mongol_foreign_influence.15`            | every_country       | FROM      | MON        | MON (starter)   | the other side released; an ally of MON too (marked)             | Mongolia.txt:8367        |
| V+R | `NSB_polish_fascist_events.1`            | own                 | SOV       | POL        | GER             | released: SOV (marked)                                           | NSB_Poland.txt:3257      |
| V+R | `NSB_soviet_foreign_politics_events.285` | every_other_country | ROOT      | SIK        | SIK             | released: every_other_country (marked)                           | NSB_Soviet.txt:6403      |
| R   | `poland.4`                               | SOV                 | POL       | SOV        | SOV (starter)   | released: POL (marked)                                           | Poland.txt:286           |
| R   | `poland.7`                               | SOV                 | POL       | SOV        | SOV (starter)   | released: POL (marked)                                           | Poland.txt:455           |
| R   | `new_ger.171`                            | own                 | GER       | GER        | -               | no mark: the same block signs the pact again, so it does not end | r56_Germany.txt:16033    |
| R   | `KMT_event.20`                           | own                 | CHI       | CHI        | -               | no mark: the same block signs the pact again, so it does not end | r56_KMT_events.txt:11127 |
| R   | `KMT_event.21`                           | own                 | CHI       | CHI        | -               | no mark: the same block signs the pact again, so it does not end | r56_KMT_events.txt:11168 |
| R   | `KMT_event.22`                           | own                 | CHI       | CHI        | -               | no mark: the same block signs the pact again, so it does not end | r56_KMT_events.txt:11207 |
| R   | `KMT_event.23`                           | own                 | CHI       | CHI        | -               | no mark: the same block signs the pact again, so it does not end | r56_KMT_events.txt:11246 |
| R   | `KMT_event.24`                           | own                 | CHI       | CHI        | -               | no mark: the same block signs the pact again, so it does not end | r56_KMT_events.txt:11285 |
| R   | `KMT_event.25`                           | own                 | CHI       | CHI        | -               | no mark: the same block signs the pact again, so it does not end | r56_KMT_events.txt:11327 |
| R   | `poland.77`                              | POL                 | SOV       | POL        | POL (starter)   | released: SOV (marked)                                           | r56_Poland.txt:2363      |
| R   | `poland.97`                              | POL                 | SOV       | POL        | POL (starter)   | released: SOV (marked)                                           | r56_Poland.txt:3350      |
| R   | `poland.99`                              | POL                 | SOV       | POL        | POL (starter)   | released: SOV (marked)                                           | r56_Poland.txt:3507      |
| V+R | `soviet.60`                              | own                 | GER       | SOV        | SOV             | released: GER (marked)                                           | SovietUnion.txt:2510     |
| V+R | `AST_diplomatic_events.62`               | own                 | ENG       | AST        | IRE             | released: ENG (marked)                                           | TAOG_Australia.txt:2402  |
| V+R | `wuw_GER_diplomacy.113`                  | ROOT                | FROM      | GER        | the recipient   | released: FROM (marked)                                          | WUW_Germany.txt:6172     |
| V+R | `wuw_GER_realpolitik.19`                 | OVERLORD            | ROOT      | GER        | GER             | released: OVERLORD (marked)                                      | WUW_Germany.txt:17014    |
| V+R | `wuw_GER_realpolitik.19`                 | FROM                | ROOT      | GER        | GER             | released: FROM (marked)                                          | WUW_Germany.txt:17030    |
| V+R | `wuw_GER_realpolitik.22`                 | OVERLORD            | ROOT      | GER        | GER (starter)   | released: OVERLORD (marked)                                      | WUW_Germany.txt:17355    |
| V+R | `wuw_GER_realpolitik.22`                 | FROM                | ROOT      | GER        | GER (starter)   | released: FROM (marked)                                          | WUW_Germany.txt:17371    |
| V+R | `yugoslavia.2`                           | own                 | GER       | ENG        | YUG             | released: GER (marked)                                           | Yugoslavia.txt:114       |

## Decisions: guarantees (6)

| Mod | Container                                       | Scope         | country = | Decided by            | Outcome                            | File and line                            |
|-----|-------------------------------------------------|---------------|-----------|-----------------------|------------------------------------|------------------------------------------|
| R   | `BEL_declaration_of_neutrality`                 | FRA           | BEL       | BEL (mission timeout) | lapsed (marked)                    | BEL_HOL_decisions.txt:40                 |
| R   | `prepare_for_socialist_civil_war77`             | POL           | FRA       | POL                   | withdrawn, no mark                 | POL_socialism_political_decisions.txt:27 |
| R   | `AFG_rescind_the_turkish_afghan_defense_treaty` | TUR           | AFG       | AFG                   | lapsed (marked)                    | r56_AFG.txt:12239                        |
| R   | `AFG_rescind_the_turkish_afghan_defense_treaty` | AFG           | TUR       | AFG                   | withdrawn, no mark                 | r56_AFG.txt:12221                        |
| V+R | `SIA_start_limited_war_indochina`               | every_country | FROM      | SIA                   | lapsed, except SIA itself (marked) | SIA.txt:849                              |
| V+R | `SIA_start_limited_war_malaysia_burma`          | every_country | FROM      | SIA                   | lapsed, except SIA itself (marked) | SIA.txt:1080                             |

## Decisions: non-aggression pacts (7)

| Mod | Container                                      | Scope               | country = | Decided by                          | Outcome                                         | File and line                  |
|-----|------------------------------------------------|---------------------|-----------|-------------------------------------|-------------------------------------------------|--------------------------------|
| R   | `MON_prepare_invasion_of_nation_in_asia`       | own                 | FROM      | MON                                 | released: FROM (marked)                         | MON.txt:10804                  |
| R   | `MON_prepare_invasion_of_sov_insurgents`       | own                 | FROM      | MON                                 | released: FROM (marked)                         | MON.txt:5021                   |
| R   | `r56_abandon_the_balkan_pact`                  | every_other_country | PREV      | the country that takes the decision | taker stays bound, all others released (marked) | r56_generic_decisions.txt:2595 |
| R   | `r56_abandon_the_balkan_pact`                  | YUG                 | ROM       | the country that takes the decision | taker stays bound, all others released (marked) | r56_generic_decisions.txt:2614 |
| R   | `r56_abandon_the_little_entente`               | every_other_country | PREV      | the country that takes the decision | taker stays bound, all others released (marked) | r56_generic_decisions.txt:2677 |
| R   | `r56_abandon_the_little_entente`               | YUG                 | ROM       | the country that takes the decision | taker stays bound, all others released (marked) | r56_generic_decisions.txt:2697 |
| R   | `SOV_follow_stipulations_of_pact_with_germany` | own                 | POL       | SOV                                 | released: POL (marked)                          | r56_SOV_decisions.txt:90       |

## Ideas: non-aggression pacts (4)

| Mod | Container                | Scope               | country = | Decided by               | Outcome                                         | File and line      |
|-----|--------------------------|---------------------|-----------|--------------------------|-------------------------------------------------|--------------------|
| R   | `r56_YUG_balkan_pact`    | every_other_country | PREV      | whoever removes the idea | taker stays bound, all others released (marked) | yugoslavia.txt:193 |
| R   | `r56_YUG_little_entente` | every_other_country | PREV      | whoever removes the idea | taker stays bound, all others released (marked) | yugoslavia.txt:109 |
| R   | `r56_YUG_balkan_pact`    | YUG                 | ROM       | whoever removes the idea | taker stays bound, all others released (marked) | yugoslavia.txt:212 |
| R   | `r56_YUG_little_entente` | YUG                 | ROM       | whoever removes the idea | taker stays bound, all others released (marked) | yugoslavia.txt:129 |

## On actions: guarantees (6)

| Mod | Container              | Scope | country = | Decided by | Outcome                                                       | File and line                               |
|-----|------------------------|-------|-----------|------------|---------------------------------------------------------------|---------------------------------------------|
| R   | `on_capitulation`      | ROOT  | PREV      | no one     | lapsed (marked)                                               | 00_on_actions.txt:791                       |
| V   | `on_capitulation`      | ROOT  | PREV      | no one     | lapsed (marked)                                               | 00_on_actions.txt:1069                      |
| R   | `on_startup`           | TUR   | AFG       | no one     | no mark: runs at game start, before the first weekly snapshot | r56_focus_tree_selection_on_actions.txt:346 |
| R   | `on_startup`           | AFG   | TUR       | no one     | no mark: runs at game start, before the first weekly snapshot | r56_focus_tree_selection_on_actions.txt:201 |
| R   | `on_government_change` | TUR   | AFG       | no one     | lapsed (marked)                                               | r56_on_actions.txt:4026                     |
| R   | `on_government_change` | AFG   | TUR       | no one     | lapsed (marked)                                               | r56_on_actions.txt:3999                     |

## On actions: non-aggression pacts (3)

| Mod | Container              | Scope | country = | Decided by | Outcome                                                       | File and line                               |
|-----|------------------------|-------|-----------|------------|---------------------------------------------------------------|---------------------------------------------|
| R   | `on_startup`           | AFG   | SOV       | no one     | no mark: runs at game start, before the first weekly snapshot | r56_focus_tree_selection_on_actions.txt:191 |
| R   | `on_startup`           | AFG   | TUR       | no one     | no mark: runs at game start, before the first weekly snapshot | r56_focus_tree_selection_on_actions.txt:196 |
| R   | `on_government_change` | AFG   | TUR       | no one     | both released (marked)                                        | r56_on_actions.txt:3994                     |

## History: guarantees (4)

| Mod | Container           | Scope | country = | Decided by         | Outcome                                                       | File and line         |
|-----|---------------------|-------|-----------|--------------------|---------------------------------------------------------------|-----------------------|
| V   | `BEL - Belgium.txt` | own   | ENG       | history date block | no mark: runs at game start, before the first weekly snapshot | BEL - Belgium.txt:590 |
| V   | `BEL - Belgium.txt` | own   | FRA       | history date block | no mark: runs at game start, before the first weekly snapshot | BEL - Belgium.txt:580 |
| V   | `ENG - Britain.txt` | own   | BEL       | history date block | no mark: runs at game start, before the first weekly snapshot | ENG - Britain.txt:433 |
| V   | `FRA - France.txt`  | own   | BEL       | history date block | no mark: runs at game start, before the first weekly snapshot | FRA - France.txt:412  |

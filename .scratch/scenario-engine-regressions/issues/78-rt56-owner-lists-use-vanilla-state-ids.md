# 78 - Rt56 owner lists use vanilla state ids

Status: ready-for-human
Type: bug
Blocked by: 77

## Problem

Focuses aimed at the owners of certain lands read a list of states that `update_<TAG>_national_focuses()` fills. These
updaters are shared core files with the state ids of the vanilla game. Rt56 replaces `history/states` and gives some of
the ids to other land, so in `_sandbox-r56` twelve lists read the owners of unrelated states. The war goal gate and the
AI weight of the focus then look at the wrong countries: a friend that holds the real land is not protected, and a
country that has nothing to do with the focus can close it.

## Evidence

Compared by the state file names of both games. 196 ids carry another name in Rt56; some of them only by spelling.

| List                                 | Wrong ids | Example                                           |
|--------------------------------------|-----------|---------------------------------------------------|
| CHI_overlordship_over_indochina      | 5 of 9    | 1066: Mekong Delta in vanilla, Santa Cruz in Rt56 |
| CHI_sea_guidance_and_support         | 5 of 9    | same five                                         |
| CHI_sea_overlordship_over_indochina  | 5 of 9    | same five                                         |
| CHL_enter_patagonia                  | 3 of 4    | 954: Santa Cruz in vanilla, Atacama in Rt56       |
| CHL_taking_back_patagonia            | 3 of 4    | same three                                        |
| GER_carve_up_czechoslovakia          | 1 of 10   | 972: South Sudetenland, Virgin Islands            |
| HUN_balkan_ambitions                 | 5 of 43   | 970: Western Macedonia, Shetland                  |
| JAP_occupy_indochina                 | 1 of 5    | 1017: Trung Bo, Beersheba                         |
| NOR_claims_on_scotland               | 1 of 2    | 933: Shetland, Batna                              |
| NOR_swedish_claims                   | 2 of 2    | 916: Dalarna, Perak                               |
| POL_support_monarchy_in_CZE          | 1 of 10   | 972, as for GER                                   |
| wuw_HUN_reclaim_the_pannonian_steppe | 1 of 11   | 975: Burgenland, North Sulawesi                   |

The files: `99_sandbox_{CHI,CHL,GER,HUN,JAP,NOR,POL}_scripted_effects.hsl`.

## Decision

Each mod has its own state ids for these lists. The logic of the updaters stays shared in core where that is possible.
Ships in v0.7.1 with tickets 76 and 77.

The Rt56 ids come from the reward of the focus in the Rt56 tree, not from a translation of the vanilla list by name: the
Rt56 focus may take other land.

## Acceptance criteria

- [x] In `_sandbox-r56` every owner list names the states its Rt56 focus takes, also the lists that are not in the table.
- [x] The lists of `_sandbox` do not change.
- [x] The number of index tests in the focus include (`targets[0]` to `targets[n]`) fits the length of the list.
- [x] A static check compares the ids of our sources with the state files of the game of each mod, reports no problems,
      and fails on the old state.
- [x] No other place in core or `_sandbox-r56` uses a vanilla id that is other land in Rt56, or the ticket lists it.
- [x] GDD and changelog are updated where they describe this; both mods compile; the static checks report no problems.
- [ ] Game run: in Rt56 the tooltip of `CHL_enter_patagonia` names the owners of Patagonia.

## Answer

Code, docs and checks are done. Open: the game run.

### How ids and logic are split

The updaters stay in core and name no state: each calls `$sandbox_states_<list>()`. The macros live in
`common/sandbox_state_lists.hml`, one file per mod, never synced. The file name sorts after `macros.hml` because HSL
expands a nested macro when the outer one is defined. No updater had to leave core. The index tests of the Rt56 includes
were set to the list lengths.

### Owner lists (39)

| List                                            | `_sandbox` (vanilla)                                    | `_sandbox-r56`                       | Why they differ                                                                     |
|-------------------------------------------------|---------------------------------------------------------|--------------------------------------|-------------------------------------------------------------------------------------|
| `AFG_proclaim_a_new_caliphate`                  | 34 countries, no states                                 | the same                             | -                                                                                   |
| `CHI_overlordship_over_indochina`               | 671 670 286 741 1017 1066 1067 1068 1069                | 671 670 286 741                      | 1066-1069 are Argentina in Rt56; 1017 is Beersheba and this reward does not name it |
| `CHI_sea_guidance_and_support`                  | 671 670 286 741 1017 1066 1067 1069 1068                | 671 670 286 741 1017                 | 1066-1069 are Argentina; the reward itself names 1017 (Beersheba)                   |
| `CHI_sea_overlordship_over_indochina`           | 671 670 286 741 1017 1066 1067 1068 1069                | 671 670 286 741 1017                 | as the focus above                                                                  |
| `CHL_taking_back_patagonia`                     | 512 955 954 953                                         | 512 1067 1066 1065                   | 953-955 are Mitrovica, Atacama, Dobruja; Patagonia is 1065-1067                     |
| `CHL_enter_patagonia`                           | 512 955 954 953                                         | 512 1067 1066 1065                   | as the focus above                                                                  |
| `COG_uniao_dos_povos_do_norte_de_angola`        | 540 796 892 891                                         | the same                             | -                                                                                   |
| `CONGO_great_war_of_africa`                     | 19 states                                               | the same                             | -                                                                                   |
| `ENG_consolidate_the_british_isles`             | 113 134 135 119 122 133 121 136 120                     | the same                             | -                                                                                   |
| `EST_unite_karelia`                             | 147 216 215 146                                         | 213 215 216                          | other land taken: the war goal names 213 215 216, not 146 147                       |
| `GER_realize_mittelafrika`                      | 30 states                                               | the same                             | -                                                                                   |
| `GER_carve_up_czechoslovakia`                   | 70 664 72 71 73 69 9 75 74 972                          | 70 664 72 71 73 69 9 75 74 1078 996  | 972 is the Virgin Islands; the reward names 1078 and 996                            |
| `GER_demand_slovenia`                           | 102 853                                                 | the same                             | -                                                                                   |
| `HOL_taking_back_french_flanders`               | 29                                                      | the same                             | -                                                                                   |
| `HUN_take_austria_by_force`                     | 4                                                       | 152 153 4 848 1054 1086              | other land taken: all six Austrian states                                           |
| `HUN_demand_the_vojvodina`                      | 45                                                      | 45 764 952                           | other land taken: 45 764 952                                                        |
| `wuw_HUN_reintigrate_slovakia`                  | 664 70 71 73 72                                         | 664 996 70 71 73 72                  | the reward also names 996 (Uzhhorod)                                                |
| `wuw_HUN_the_triple_kingdom`                    | 109 103                                                 | the same                             | -                                                                                   |
| `wuw_HUN_restore_the_lombardo_venetian_kingdom` | 160 850 159                                             | 160 850                              | other land taken: 159 is not in the reward                                          |
| `wuw_HUN_undoing_the_yugoslav_mistake`          | 109 103 45 764                                          | the same                             | -                                                                                   |
| `wuw_HUN_reclaim_the_slovak_possessions`        | 664 70 71 73                                            | the same                             | -                                                                                   |
| `wuw_HUN_revenge_for_1919`                      | 82 83 84 76                                             | the same                             | -                                                                                   |
| `wuw_HUN_demand_the_vojvodina`                  | 45                                                      | the same                             | -                                                                                   |
| `wuw_HUN_reclaim_the_pannonian_steppe`          | 73 664 71 70 76 84 83 82 764 45 975                     | 73 664 71 70 76 84 83 82 764 45 1086 | 975 is North Sulawesi; Burgenland is 1086                                           |
| `wuw_HUN_the_second_northern_campaign`          | 73 664 71 70                                            | the same                             | -                                                                                   |
| `wuw_HUN_revenge_for_the_romanian_humiliations` | 76 84 83 82                                             | the same                             | -                                                                                   |
| `wuw_HUN_march_south`                           | 764 45                                                  | the same                             | -                                                                                   |
| `HUN_balkan_ambitions`                          | 43 states                                               | 55 states                            | Rt56 has its own list; 934 970 971 973 974 are other land                           |
| `JAP_occupy_indochina`                          | 670 286 1017 741 728                                    | 670 286 928 741 728                  | 1017 is Beersheba; North Annam is 928                                               |
| `JAP_democratic_war_with_china`                 | 613                                                     | the same                             | -                                                                                   |
| `NOR_swedish_claims`                            | 916 917                                                 | 969 1028 968                         | 916 917 are Perak and Hwanghae                                                      |
| `NOR_bjarmeland`                                | 214 215                                                 | 213 214 215                          | other land taken: the reward also takes 213                                         |
| `NOR_claims_on_scotland`                        | 120 933                                                 | 120 970                              | 933 is Batna; Shetland is 970                                                       |
| `NOR_old_vinland`                               | 331 332                                                 | the same                             | -                                                                                   |
| `POL_support_monarchy_in_CZE`                   | 664 69 972 70 71 72 73 74 75 9                          | 664 69 1078 70 71 72 73 996 74 75 9  | 972 is the Virgin Islands; the reward names 1078 and 996                            |
| `POL_reclaim_west_slavia`                       | 66 67 68 63 5 763                                       | the same                             | -                                                                                   |
| `rightful_heir_to_empire`                       | 2 454 797                                               | 2 454 1016 1017 797                  | the reward also takes 1016 1017 (Jerusalem, Beersheba)                              |
| `SPA_claim_west_africa`                         | 557 272 780 556 779 778 781 777 776 773 774 660 539 772 | the same                             | -                                                                                   |
| `USA_seize_cuba`                                | 315                                                     | the same                             | -                                                                                   |
| `USA_pacific_decolonisation`                    | 523                                                     | the same                             | -                                                                                   |

`HUN_balkan_ambitions` (43 to 55): Rt56 adds `102 164 182 187 341 736 797 852 853 910 950 952 953 955 956 958 959 961 962 963` and does not take
`43 154 155 934 970 971 973 974`. No listed focus is missing from the Rt56 trees.

### Other vanilla ids found (scenario ultimatums)

A submitting country transfers a state only if it owns it, so the first six lines below were skipped and the intended land stayed where it was;
Afghanistan did own Bamian and lost it.

| Event file (`_sandbox-r56`) | Vanilla id | In Rt56 it is  | Now     | Land                                  |
|-----------------------------|------------|----------------|---------|---------------------------------------|
| `militarist_japan`          | 1039       | Oulu           | 1118    | Kalgan                                |
| `napoleonic_france`         | 980        | Hormozgan      | 1095    | Ardennes                              |
| `napoleonic_france`         | 977        | Inner Borneo   | 1094    | Antwerp                               |
| `nazi_germany`              | 972        | Virgin Islands | 1078    | Southern Sudetenland                  |
| `ottoman_restoration`       | 1011       | Badakhshan     | 1045    | Basra                                 |
| `pahlavi_imperium`          | 1011       | Badakhshan     | 1045    | Basra                                 |
| `pahlavi_imperium`          | 1009       | Bamian         | removed | Farah is inside 415, already demanded |

Decisions, scripted effects and triggers, on_actions and AI strategy of core and `_sandbox-r56` name no other vanilla
id. Region ids appear only in `99_sandbox_war_targets.hsl`, copied from Rt56 rewards. No province ids are used.

### Static checks (new)

- Check 10: every state id exists in the game of the mod; a file synced from core names no state whose file name differs
  between vanilla and Rt56 (spelling marks are ignored); a `_sandbox-r56` file does not repeat such an id from the same
  block of the `_sandbox` file of that name. One exception with its reason: 1017 in the two CHI sea lists. No spelling
  allow list was needed. Localisation names are not compared: Rt56 renames hundreds of states for flavour.
- Check 11: the include tests exactly `targets[0]` to `targets[n-1]` of each list.
- Limit: an id typed straight into a `_sandbox-r56` file that `_sandbox` does not have there is not caught; the check
  cannot know which land was meant.

### Proven and inferred

| Statement                                           | State    | How                                                                                         |
|-----------------------------------------------------|----------|---------------------------------------------------------------------------------------------|
| Each Rt56 list holds the states its reward takes    | proven   | script comparison with all 39 rewards; the only extra ids in a reward get a core or a claim |
| The compiled `_sandbox` output did not change       | proven   | 367 `.txt` files identical to a forced compile made before the change                       |
| The compiled Rt56 lists and gates match             | proven   | 39 lists equal in the `.txt`; gate indices 0 to n-1                                         |
| No shared file names a state that is other land     | proven   | check 10                                                                                    |
| No other vanilla id is left in `_sandbox-r56`       | proven   | search of state, region and province syntax; hand read of the hits                          |
| The new ultimatum ids are the same land             | proven   | state file names and victory point cities of both games                                     |
| The tooltip of `CHL_enter_patagonia` names ARG      | inferred | not seen in game                                                                            |
| The focuses behave with the longer lists (55 tests) | inferred | not run                                                                                     |

### Checks

| Check                                          | Result                                                |
|------------------------------------------------|-------------------------------------------------------|
| compile `_sandbox` (forced) and `_sandbox-r56` | clean                                                 |
| `check_acceptance_static.py`, both mods        | only `[sync]` (core not committed)                    |
| `--self-test`                                  | 0 failures                                            |
| check 10 on commit `c9e0445` (core `d0d0dd8`)  | fails: 40 findings (33 in updaters, 7 in Rt56 events) |
| `check_if_else.py`, both mods                  | 0 problems                                            |
| `check_rival_slot_uniqueness.py`               | not run: there is no `logs/sandbox_extract.txt`       |
| `sync_core.py --check`                         | drifted=0 in both                                     |

### Review

A separate script compared the `_sandbox-r56` lists with the Rt56 state files and the focus rewards. Every new id is the
intended land, and every id of a changed list that belongs to a focus reward is named in that reward. Three rewards
name more states than their list. Read by hand: those states only get cores or claims, and the war goals use the listed
states (`CHL_taking_back_patagonia`, `wuw_HUN_restore_the_lombardo_venetian_kingdom`,
`wuw_HUN_reclaim_the_pannonian_steppe`). `rightful_heir_to_empire` was not covered: the script found no focus with that name.

### For the user

- `CHI_sea_guidance_and_support` and `CHI_sea_overlordship_over_indochina` in Rt56 name state 1017, which is Beersheba
  there. It looks like an Rt56 error, but the reward really gives a war goal on its owner, so the list holds it.
- `rightful_heir_to_empire` in Rt56 takes Jerusalem and Beersheba (1016, 1017); the list follows.
- The Rt56 war goal of `EST_unite_karelia` is always aimed at SOV. The list holds the owners of 213 215 216, as decided;
  if another country owns one of them, the gate tests that owner.
- In Rt56 the states 608 and 1118 that Japan's ultimatum asks of China belong to HBC at the start. A China that does not
  hold them pays concessions instead.

Docs: `National Focuses.md` (core, synced) and `National Focuses - RU.md` (both mods) say where the ids live; the
docstring of `sync_core.py` names the per-mod file. Changelog of `_sandbox-r56` v0.7.1: Chile removed from the line about
own lands (its focuses were closed by the wrong list), two lines added.

## Comments

> *This was generated by AI during triage.*

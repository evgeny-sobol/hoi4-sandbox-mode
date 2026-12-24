v0.6.1:
* fix: a guarantee or non-aggression pact that ends because one side became a puppet, or a guarantee that ends because one side joined another faction, no longer costs anyone Honor
* fix: when rebels win a civil war, even if a peace conference removes the old government, the countries that guaranteed it or had a non-aggression pact with it no longer lose Honor or stay bound to the new regime, as if they had broken their word themselves
* fix: going to war with a country you guaranteed or had a non-aggression pact with no longer also counts as withdrawing from it in peacetime
* fix: a subject's overlord is no longer offered or picked as its rival, nor picked to join its subject's scenario, and a country that holds core land of another now sees that country as a likelier rival
* fix: staying out of a war that an enemy declared on a guaranteed country or a faction ally now costs Honor every month, at most 10 in total; wars they started or only joined cost nothing, their own civil wars cost nothing, and neither does an enemy you guarantee or have a non-aggression pact with
* fix: AI countries no longer receive the Feud warning meant for the player, so they no longer raise their rivalry in answer to it
* fix: a puppet whose government is changed in the same hour it leaves a faction no longer loses Honor for leaving
* fix: military access given by backing a side in a civil war is now taken back when the backing ends
* fix: a scenario no longer invites another country's subject to join its war
* fix: the Feud war spirit now appears as soon as a war with a Feud rival is declared, not up to a month later
* fix: a civil war that is over no longer counts towards the civil-war limit or gets backing when the game still treats a country as split by it
* fix: in a civil war with three or more sides, a side that is still fighting no longer gets a new Honor, Tyranny and personal rival each time another side is defeated; only the last side left does
* fix: the scenario log now records when an aggressor turns down its crisis, so a refusal no longer looks like a crisis that never happened

v0.6.0:
* feat: AI countries now weigh the combined strength of a target and its allies, subjects, overlord and guarantors (counting both deployed battalions and military factories) before picking war focuses - single-target, multi-target and state-owner focuses alike - avoiding suicidal wars while leaving human players unrestricted
* feat: scenario aggressors actively build up their army and military industry from the start of their arc whenever their coalition falls short of surpassing their strongest target's coalition
* feat: scenario aggressors hold back from declaring war on any target whose coalition outmatches them (including Honor-aware handling of overlapping allies and guarantors), gradually relaxing the threshold during the peak window and backing down as deterred if they still cannot match any live target by the end of peak

v0.5.3:
* fix: the scenario was not actually random - a script error pinned the draw to the first arc that qualified, so every session (and every repick) got the same one; arcs are drawn evenly again
* fix: Estonia's Vaps crackdown no longer breaks out into a civil war while the civil-war limit is full; it waits for a free slot
* fix: the Spanish Civil War is no longer held back by the civil-war limit or the cool-down between civil wars - they could push it from 1936 into 1937, and then it broke out over the limit anyway through the plot missions. Spain's war of 1936 now breaks out on its own schedule, and it still takes a slot once it starts

v0.5.2:
* feat: the mod now runs on Hearts of Iron IV 1.20.2
* fix: game update 1.20.2 gave Romania two new To The Bitter End AI plans, an alternative communist and an alternative democratic path, that kept running in sandbox mode; both are switched off there now, like the rest of Romania's plans

v0.5.1:
* feat: the mod text is now shipped in all ten game languages - Brazilian Portuguese, English, French, German, Japanese, Korean, Polish, Russian, Simplified Chinese and Spanish - instead of falling back to raw keys outside English
* fix: the Statecraft levers Emergency Crackdown, Constitutional Concessions, Suppress Opposition and Reaffirm Commitments show their Tyranny and Honor change in the tooltip again instead of an internal variable name

v0.5.0:
* feat: Honor carries diplomatic weight now - the Honor bands gain pariah and coalition-anchor opinion modifiers, so oathbreakers are shunned and trusted partners are anchored, and starting a justification against a friend costs Honor from the first daily pulse (-10, then -5 every 30 days; scenario enemies are exempt)
* feat: Tyranny's band traits are real trade-offs now - Libertarian and Liberal gain research speed, cheaper consumer goods and open trade and pay in justification time, political power and drift defence; Authoritarian and Despotic gain political power, faster justification and war-time stability and pay in research, consumer goods and occupation resistance
* feat: Tyranny drifts with your laws - a total mobilization state creeps toward repression, while a civilian free-trade state drifts back
* feat: Feud has combat stakes now - a country in Feud gets a Feud war spirit, and you get a Feud warning when a country slides into Feud with you, or an embargo notice when one embargoes you
* feat: a new Statecraft panel shows your Honor, Tyranny, rivals, incoming threats and the world crisis, with four levers: Emergency Crackdown, Constitutional Concessions, Suppress Opposition and Reaffirm Commitments
* feat: the Statecraft panel also holds rivalry levers - Seek Detente, Stoke Rivalry, Declare National Rival and Press Casus Belli
* feat: a human major can back a civil-war side from the Statecraft panel with Back Kin Side (25 political power) or Withdraw Backing; auto-enrolment stays AI-only
* feat: a human can join an arc's war as a third party while a crisis is on the ladder, and invited joiners are tracked for the war they were recruited for, so they cannot be pulled into a later arc
* feat: Submit has a real price now - all sixteen peak ultimatums transfer a border state, puppet a micro-state or pay concessions, and an arc closes as Appeasement once every live target has yielded
* feat: each arc posts a world news item when its crisis starts and another at its peak
* fix: crises follow their own variant's lead target, so a variant whose target is gone no longer heats the wrong country, and each German ultimatum target has its own text
* fix: a defied peak ultimatum in Germany, Italy and Japan now gives the aggressor a wargoal against the defier, so the arc no longer sits at peak until it times out
* fix: a human's Honor is deterministic - it starts at 0, keeps half its value on a ruling-party change and returns to 0 after winning a civil war
* fix: France yields Alsace-Lorraine as well as Lorraine, and the Soviet variant B crisis broadcast names Warsaw and Bucharest
* fix: repaired the script errors the playtest found - declared arc targets are no longer counted as joiners, the feud cooldown parses, rival candidates read the right scope, and a pact is written once

v0.4.4:
* feat: the mod now runs on Hearts of Iron IV 1.20, so the game no longer flags it as outdated
* feat: Romania's new To The Bitter End focus tree is wired into sandbox mode - all 235 focuses are weighted like every other tree, so Romanian AI follows the sandbox rules instead of vanilla priorities, and its two AI plans are switched off while sandbox mode is on
* fix: the focuses that game update 1.19.4 added were still running on their vanilla weights - the AI could chase the Afghan branches at ten times normal priority and ignore the Spanish, Turkish and Indian ones entirely. All eight now weigh like the rest of their trees
* fix: Scientist Haven, the Manhattan Project and the First Ljubljana Award each carried two priority blocks at once, so their normal weighting was overridden; each has one again
* fix: the Siam and Australia focus trees carried a gate that never actually blocked anything - it asked whether a country may attack itself, which is always allowed, so the AI was steered by an empty condition and a nonsense line in the tooltip. The gates now name the real rival or are gone, and every remaining focus in both trees is weighed again
* fix: Indonesia's focus tree had 25 focuses the mod never gated, so its AI took them at vanilla priority; the same applied to 14 Australian and 26 Siamese focuses, all now gated

v0.4.2:
* fix: after a scenario's war broke out, the scenario system went quiet for the rest of the game - it now records the finished arc and picks a fresh one, so the next crisis still comes
* fix: the scenario pick could hand a whole arc to the country you were playing, which no AI lever can move - a demand you never press just sits there until it times out. Your country is no longer drawn as the aggressor, though it can still be a target
* fix: a scenario could be handed an aggressor already at war with the country it was meant to threaten, so the war declared itself and the arc was spent in a month. A spent pair is now skipped and stays available for a later pick
* fix: countries were growing a rivalry out of nothing - every pair took a permanent +2 a month, so a neighbour you had never fought climbed to Feud on its own and stayed there for years. Rivalries that nothing feeds now cool down
* fix: a country could hold the same rival in two of its three slots, and could even count itself as one, which made a grudge grow twice as fast and had the AI embargoing itself. Each rival now holds one slot, and a country never holds itself

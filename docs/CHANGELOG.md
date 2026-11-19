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

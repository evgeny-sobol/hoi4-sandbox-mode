# Sandbox Mode Overhaul (vanilla)

A sandbox-only overhaul of vanilla Hearts of Iron IV: it strips the historical
AI engine and rebuilds it from player- and AI-facing systems (Honor, Tyranny,
Rivals, Civil Wars, National Focuses), of which the scenario director is the
war-driving one. This file is the shared vocabulary; it is not a spec.

## Language

**Scenario**:
The session-level choice the director makes once at startup: exactly one arc
runs per session (pinned by a game rule or rolled at random).
_Avoid_: mode, campaign, playthrough

**Arc**:
A catalog entry: one plausible 1930s conflict the aggressor drives toward
(aggressor, targets, ideology gate, ladder calendar). An arc is data; the
scenario is the session's pick of it. Each arc is described by its **arc spec**.
_Avoid_: branch, path, story, plot

**Arc spec**:
The TOML file that records an arc's design decisions: aggressor, target
variants, ordered focus paths, ladder months, joiners, optional ideology gate,
and notes. Decisions live here; scripted events and effects stay in the HSL
catalog. Tooling derives the catalog, the focus diagrams, the boost closure and
the telemetry labels from the specs. One spec per arc per mod.
_Avoid_: config, manifest, data file

**Path**:
One ordered sequence of key focuses inside an arc's spec, from a branch entry
to the focus that gates the peak, war focus or not. An arc has one or more paths; each path declares the target
variants it serves (a missing field means shared) and an optional `after` focus
list that holds the path's boost until those focuses are completed. The director
boosts each path's foci plus their prerequisite closure only while one of its
variants runs; shared focuses stay boosted whenever the aggressor is live. The
last focus of the live path is the peak gate: AI ultimatums wait for it. Put
rarely-bypassed focuses last: a bypassed tail stalls the arc to the peak
fallback.
_Avoid_: branch, chain, route

**Closed path**:
A path with at least one key focus the aggressor can no longer complete,
because of a focus it has already taken or is taking now. The fork may sit on
the key focus itself or higher in its prerequisite tree, and it closes the path
whichever way the tree writes the exclusion. Flags, government and other
availability conditions do not close a path.
_Avoid_: blocked path, locked branch, derail (that parks a live arc)

**Contradictory path**:
A path whose key focuses no aggressor can all complete, because one of them
needs a fork that excludes another. It is a flaw of the arc spec itself, while a
closed path comes from what the aggressor did in one session.
_Avoid_: broken path, dead path, closed path

**Grant**:
Something the director gives the aggressor when it picks an arc, so that the
path can open. It is taken back if the arc derails before the aggressor starts
the path.
_Avoid_: cheat, bonus, buildup (that is Scenario buildup)

**ready / draft** (arc status):
An arc spec's `status`. `ready` means the arc is in the shipped pool; `draft`
means it is authored but not in the pool. `number` (the director's
`sandbox_scenario` id) is written when the arc has code, in either status.
_Avoid_: implemented, planned, coded

**Target variant**:
The arc's chosen target set, one of the spec's `targets` keys, rolled evenly at
pick and fixed for the session. Variant A is the historical default; later
variants are catalog alts; a single-variant arc always uses A.
_Avoid_: target set, option, side

**Aggressor**:
The arc's driving country, the one the director seeds, boosts and gates. It
may be a major power or a regional power, and a single country may be the
aggressor of more than one arc. Its tag is passed explicitly into derail/gate
checks, never read from scope.
_Avoid_: attacker, actor, protagonist

**Ladder**:
The three-rung calendar every arc runs: smolder, crises, peak. Each rung fires
once at a month threshold and releases that phase's content.
_Avoid_: timeline, schedule, progression

**Crisis**:
Scripted content released by a ladder rung (claims, border incidents,
ultimatums). The only scenario content the player sees; it never names the arc.
_Avoid_: event chain, incident chain (an incident is one crisis beat)

**Derail**:
Parking a dead arc at phase 3 (ended): the aggressor is gone, capitulated,
off-ideology, in a protracted civil war, or no viable target remains. On random
sessions a derail repicks; pinned sessions go quiet.
_Avoid_: abort, cancel, fail, end (an arc "ends" by ignition instead)

**Ignition**:
The arc's success: any war between declared scenario enemies, in either
direction, detected at declaration or by the monthly ongoing-war sweep.
_Avoid_: trigger, success (success is logged separately as `sc_success`)

**Appeasement**:
The arc's bloodless resolution: every live target of the active variant yields
to its peak ultimatum, handing over the demanded states or concessions without
war. Ends the arc at phase 3 and repicks on random sessions like ignition or
derail, but logs separately from both (`sc_appeased`).
_Avoid_: derail (that is a failed arc), ignition (that requires war), surrender

**Join lever**:
The peak-phase mechanism that aligns the top-N scored AI outsiders (plus an
optional human statecraft alignment) with the aggressor without forming a
pre-war faction, then calls those aligned states into the war on ignition.
_Avoid_: recruitment, alliance, ally system, bloc

**Join filter**:
A per-arc condition on a join lever's candidate pool, declared in the spec's
`require` list: `same_ideology` (candidate and aggressor share a government
group) or `same_continent` (their capitals are on one continent). A filter
narrows the pool; the scorer ranks what remains.
_Avoid_: join gate, join condition, constraint

**Content-portable arc**:
An arc whose key focuses and targets exist in the target mod without
substitution and without a DLC gate. Portability is a per-mod property: an arc
can be portable in one mod and not another.
_Avoid_: compatible, supported, available

**DLC-gated arc**:
An arc whose focus tree or key branch requires one or more paid DLCs. It
declares its required DLCs in the arc spec and is excluded from the random
pool when any required DLC is absent.
_Avoid_: paid arc, expansion arc, optional arc

**Character**:
A person record: name, portraits, and one or more roles.
_Avoid_: advisor (a role, not the person)

**Advisor**:
A hireable role of a character in a slot (political advisor, army chief):
the player or AI spends political power to hire it. Hiring is gated by
`available` (hard gate) and weighted for the AI by `ai_will_do`.
_Avoid_: character, minister

**Opinion**:
The engine-tracked country-to-country total: individual modifiers add into
it and the clamp cuts the sum, [-100, 100] in vanilla and [-200, 200]
in Rt56.
_Avoid_: rivalry, relation

**Rivalry**:
The mod's own 0-100 per-slot intensity toward a declared rival; it feeds
opinion through fixed modifiers and never reads it.
_Avoid_: opinion, hostility

**Withdrawn guarantee**:
A guarantee that ended by its guarantor's own decision: in diplomacy, by its own
focus or by its own choice in an event. It costs the guarantor Honor. A
guarantee that ended for an unknown reason counts as withdrawn.
_Avoid_: dropped guarantee, cancelled guarantee

**Lapsed guarantee**:
A guarantee that ended without a decision of its guarantor, for example by an act
of the guaranteed country. It costs no Honor.
_Avoid_: withdrawn guarantee, betrayed guarantee

**Cancelled pact**:
A non-aggression pact ended by the decision of one partner. The partner who ended
it is still bound by it for 6 months; the other one is released. If it is not
known who ended it, both are still bound.
_Avoid_: broken pact (a pact broken by war), dropped pact

**Lapsed pact**:
A non-aggression pact that ended without a decision of either partner. Both are
released.
_Avoid_: cancelled pact, expired pact

**Statecraft**:
The player-only decision category that surfaces a country's live sandbox state
(Honor, Tyranny, Rivalry, external hostility, and active world crises) and
offers paid political and diplomatic levers between national focuses.
_Avoid_: sandbox menu, custom GUI, cheat panel

**Economic posture**:
The economic-diplomacy behaviour a country derives from its attitude towards
another country. Two axes, and every act reads exactly one: hostility (Rivalry
bands Cold / Rival / Feud) and sympathy (the country's own Opinion of the
target, thresholds as fractions of the opinion scale). The axes never mix
arithmetically.
_Avoid_: stance, relation, trade policy

**Embargo**:
A persistent hostile act; the engine effects `send_embargo` and `break_embargo`
(By Blood Alone). The mod tracks its own embargoes in a bounded ledger, because
the engine's queries are per country.
_Avoid_: sanction (no such engine concept), blockade

**Licensed production**:
Engine licensing: a country lets another produce its equipment. The mod steers
who grants a licence; it cannot make an AI ask for one.
_Avoid_: licence deal, patent

**Equipment purchase**:
Buying and selling on the engine's international equipment market (Arms Against
Tyranny).
_Avoid_: arms trade, arms sale

**Trade agreement**:
The market relationship the engine creates (market access plus purchase
contracts), which posture biases. Not a diplomatic action of our own.
_Avoid_: trade deal, pact (that is a non-aggression pact)

**Civil war**:
A war between sides of one country over who rules the whole of it, whatever kind
of war the script declares, or any war the game itself marks as a civil war. A
war of secession, where a new country only wants to leave, is not one unless the
game marks it.
_Avoid_: uprising, rebellion, secession

**Civil-war backing**:
The rule that a major power backs at most one side of every ongoing civil war:
the side whose ruling government matches the major's own, or the legitimate
government when several sides match.
_Avoid_: support (the scenario join lever), intervention

**Backer**:
A major power that backs the kin side of an ongoing civil war, automatically
for AI majors and by statecraft decision for a human major.
_Avoid_: patron, sponsor

**Kin side**:
The one side of a civil war a backer supports: the only side whose ruling
government matches the backer's, or the legitimate government when several
match. When several match and the legitimate government is not one of them
(or the war is a pair war), the backer has no kin side in that war. The kin side gets opinion, military access,
equipment and AI pressure, and the choice is frozen.
_Avoid_: ally side, friendly side

**Legitimate government**:
The side of a civil war whose tag is the war's original tag; every other side is
a breakaway with a dynamic tag. A war has none when the original government is
gone.
_Avoid_: loyalist side, original side, incumbent

**Rival side**:
A side of the same civil war that fights the kin side, one of another
government when there is a choice (for a side of a listed pair, its partner). The
backer gives it a negative opinion modifier.
_Avoid_: enemy side, opposing side

**Pair war**:
A civil war made between two static tags with `add_civil_war_target` and listed
in the mod's `sandbox_cw_pair_partner` (Rt56: PAL / ISR, EGY / SUD, VEN / VCW;
vanilla has none). Its sides have different original tags, so it takes two slots
and has no legitimate government; backing treats the sides as one war and a
major that matches both sides backs neither.
_Avoid_: two-tag war, static civil war

**Major power**:
Any country where the engine's `is_major = yes` holds, so Rt56 `set_major`
grants (e.g. China later) count.
_Avoid_: great power, big country (a major is not a world power)

**Civil-war cap**:
The limit of one concurrent civil war for the AI: while one war runs, the AI
starts no new event/mission ignition. A focus ignition is exempt, and so is a
war the live arc requires, but either one still occupies the slot until it
becomes a protracted civil war. The Spanish Civil War is exempt and takes no
slot.
_Avoid_: limit, threshold

**Protracted civil war**:
A civil war that has run for 12 months or longer. It no longer occupies the
slot of the civil-war cap, whatever started it. An arc whose aggressor fights
one derails; an arc may allow its aggressor a longer war before that.
_Avoid_: stalled war, long war, frozen war

**Focus ignition**:
A civil war that starts from a national-focus completion reward, directly or
through a script the focus always calls. Exempt from the civil-war cap and
its cooldown.
_Avoid_: ignition (that is the scenario term), focus war

**Event/mission ignition**:
A civil war that starts from a non-focus script (event, mission, decision,
on_action, balance of power). Subject to the civil-war cap, unless the live arc
requires that war.
_Avoid_: scripted war, event war

**Civil-war cooldown**:
The random wait of 0 to 12 months after a capped civil war ends, before the
AI may start another event/mission ignition. A focus ignition and a war the
live arc requires ignore it. The end of the Spanish Civil War starts none.
_Avoid_: delay, pause

**Civil-war fuse**:
A script that can start a civil war for a country: a focus reward, an event, a
mission timeout, a decision, an on_action, or a balance of power. A focus fuse
is a focus ignition (exempt from the cap); every other fuse is an event/mission
ignition (capped).
_Avoid_: trigger, source, spark

**Ignition overlay**:
The mod's gate on a civil-war fuse: a `sandbox_civil_war_ai_allowed()` check
added to the fuse, so a capped AI defers it instead of losing it.
_Avoid_: block, filter, patch

**Force assessment**:
The periodic balance-of-power comparison between an evaluating country's
offensive coalition and a target's defensive coalition. It scales war-focus
weights for all AI countries and governs war restraint and buildup for the live
aggressor.
_Avoid_: power check, strength score, threat rating

**Offensive coalition**:
The deduplicated set of countries counted on the attacker's side in a force
assessment: the country itself, its faction allies, its subjects, and (for a
live aggressor) countries enrolled through the join lever.
_Avoid_: attacker side, our bloc

**Defensive coalition**:
The deduplicated set of countries counted on the defender's side in a force
assessment: the target, its faction allies, its subjects or overlord, and its
guarantors. For a live aggressor, an overlapping ally or joiner that guarantees
the target is assigned to either side according to its Honor.
_Avoid_: defender side, enemy bloc, guarantee web

**Scenario buildup**:
The live aggressor's accelerated military preparation, active from smolder
whenever its offensive coalition falls short of the desired margin over its
strongest live target's defensive coalition.
_Avoid_: rearmament, mobilization, army push

**Deterred**:
The derail outcome when a live aggressor reaches the end of its peak window
still below the minimum force-assessment threshold against every live target;
recorded separately from a generic peak timeout.
_Avoid_: stalled, backed down, appeased

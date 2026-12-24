# The mod marks a civil war the game does not

Status: accepted

## Context

Every civil-war rule reads `has_civil_war()`. The uprising against the USA
(`mtg_usa_civil_war_fascists.21`, vanilla and Road to 56) splits the country, but
the script gives the CSA its states and declares an ordinary war. CSA and USA are
static tags with different original tags, so the war took no slot, drew no
backing and wrote no log line. In an Rt56 session of 2026-12-22 it ran from
December 1937 to July 1939, and an event ignition (the Palestine collapse)
started beside it.

## Decision

A war between sides of one country over who rules the whole of it is a civil war,
whatever the script declares (decided 2026-12-22). A war of secession is not. A
war the game itself marks as a civil war always is.

- The mod keeps its own mark for such a war. It is set when the war starts and
  removed for good when the sides make peace or one of them is gone. A later war
  between the same two countries is an ordinary war.
- Every civil-war rule of the mod reads that mark beside `has_civil_war()`.
- The war takes one slot, not one per tag, and follows the normal rules: it
  turns protracted after 12 months, and its end rolls the cooldown.
- The original country is the legitimate government: a major that matches both
  sides backs the USA.
- The cap defers the war for the AI only when an event starts it. The route on
  which a focus calls the second event directly is a focus ignition, exempt.
- Arc 12 (`communist_america`) derails after 18 months of this war, not 12.

The USA against the CSA is the only war of this kind found so far.

## Considered Options

- **Log lines only (not chosen).** The cap would keep ignoring a war that looks
  like every other civil war on the map.
- **Mark the war with `add_civil_war_target` (rejected).** The mark would reach
  the whole engine: focuses and decisions of the USA test `has_civil_war`, and
  many scripts hang on the engine's civil-war end. The war would also take two
  slots, one per original tag.

## Consequences

- A new war of this kind has to be found and added by hand.
- While the war runs, the USA counts as a country in a civil war for the mod: it
  takes no new side in another civil war.
- Unlike the pair wars of ADR-0018, this war has a legitimate government.
- USB, the neutral bloc the same chain creates, is no side of the war.

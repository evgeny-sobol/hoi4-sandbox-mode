# 18 - A protracted civil war frees the slot (both mods)

Status: resolved
Type: task
Blocked by: none

## What to build

A civil war that has occupied the slot of the civil-war cap for 12 months
becomes a protracted civil war and no longer counts. The war runs on; only the
slot frees, so a waiting event/mission ignition can start beside it once the
cooldown ends.

Decided by the user on 2026-12-21 and recorded in ADR-0016 of each mod. It
amends ADR-0006 and ADR-0015 (and ADR-0014 in `_sandbox-r56`): a focus ignition
or a war the live arc requires occupies the slot only until it becomes
protracted. The docs are already written: `CONTEXT.md` ("Protracted civil war",
"Civil-war cap") and `docs/gdd/Civil Wars.md` ("Protracted civil war", the
counter, the exemptions, the cooldown, the log table, the acceptance checklist).
Read them before changing code.

Evidence, vanilla session run to July 1940. The Hungarian focus ignition
`wuw_HUN_reviving_the_spirit_of_1848` started on 1937-10-27 and still ran when
the session ended, so it held the slot for almost three years. No capped fuse
got a turn: `MEX_mission_cedillos_rebellion` and `CHL_nacista_coup_attempt`
were deferred 219 times each, the Estonian Vaps missions about 200 times,
`POL_peasants_strike` 173 times and the Persian fuse 134 times.

Scope of the rule:

- It covers every counted war, whatever started it: a focus ignition, an
  event/mission ignition, a war the live arc requires, a war a human runs.
  Spain is never counted (ADR-0015), so it never gets a `cw_protracted` line.
- The clock is per original tag. It starts at the first recount that sees the
  war and is cleared once that tag has no civil war, so a later war of the same
  country gets its own 12 months.
- 12 months, hard-coded. Not a game rule, and not tied to an arc's
  `civil_war_max_months`.
- If the count drops to 0 this way, the usual cooldown is rolled.
- Nothing else about the war changes: civil-war backing goes on, and the arc
  derail keeps its own month count.
- The counter still records no origin of a war (ADR-0006).

## Acceptance criteria

- [x] A counted civil war stops counting 12 months after the first recount that saw it, while the war goes on. (not seen in game)
- [x] That moment writes one `cw_protracted` line for the tag, then a `cw_count` line with the drop. (not seen in game)
- [x] When the count drops to 0 this way, `cool=` shows a fresh cooldown roll; a count that drops to 1 rolls none. (not seen in game)
- [x] After the cooldown, a capped AI event/mission ignition may start beside the protracted war, and the cap holds the next one as usual. (not seen in game)
- [x] A war that ends and a later civil war of the same original tag get separate clocks: the later war counts again for its own 12 months. (not seen in game)
- [x] The rule applies the same way to a focus ignition, an event/mission ignition, a war the live arc requires and a human's war; the Spanish Civil War is untouched. (not seen in game)
- [x] A save loaded while a war runs gives that war a full 12 months from the first recount after loading, with no error and no immediate `cw_protracted`. (not seen in game)
- [x] Civil-war backing of a protracted war's sides does not change. (not seen in game)
- [x] `docs/gdd/Civil Wars.md` "Implementation notes" name where the start months are kept and how they are cleared, in both mods.
- [x] Core is in sync in both mods, and both compile with zero errors.

## Answer

Implemented in `sandbox-mod-core`, synced into both mods, not committed.

What changed:

- `update_sandbox_civil_war_count()` (`99_sandbox_scripted_effects.hsl`) keeps
  one entry per running war in `global.sandbox_civil_war_wars[]` and
  `global.sandbox_civil_war_starts[]`. A war whose start is 12 months old gets
  `-1`, logs `cw_protracted` once and is no longer added to the count or `seen[]`.
- `macros.hml`: new `sandbox_log_cw_protracted()`:
  `[TAG] cw_protracted cw= cap= cool= t= home=`.
- `docs/gdd/Civil Wars.md` in both mods: "Implementation notes" and one sentence
  in the `cw_count` row of the log table.

Why the store survives the government losing or being annexed: it is global, and
an entry names the static country of the original tag, never a side. When only
`Dxx` sides are visible, the static country is looked up with
`every_possible_country`. A `Dxx` tag would not do: the engine reuses it for a
later war. Sides are matched by their original tag, so any remaining side finds
the entry.

Differences from the pseudocode and the existing code:

- `every_country_with_original_tag` dedup is replaced by a match against the
  stored entries: `seen[]` no longer lists protracted wars, so it cannot dedup.
- The cooldown roll moved above the log lines, so `cw_count` and `cw_protracted`
  show the fresh `cool=`. This also applies to a drop from a war that ended.
- `cw_count` is also written when a war turns protracted and another is first
  counted in the same recount (`1->1`), so `cw_protracted` is always followed by
  a `cw_count`. No cooldown is rolled there: the count never reached 0.
- The clock is HAI's `months_elapsed` (the variable is per country).

Month boundary: a war first seen at HAI month `m` is dropped by the first recount
(weekly HAI pulse, declaration or war end) with month `m + 12`, that is after
HAI's twelfth monthly pulse. In calendar time that is a little over 11 months to
about 12 months plus a week, depending on the day the war started.

Checked:

- Both mods compile with zero errors; core drifted=0; both fuse guards
  (141 / 241 sites); scenario catalog `--check` (19 / 23 specs); builder tests
  108/108; static acceptance on a temporary copy with the new core: 0 problems.
- Compiled output against the pre-change snapshot: only
  `99_sandbox_scripted_effects.txt` differs in each mod; outside the recount the
  only differences are the compiler's temp-counter numbers.
- The compiled recount was run through a small interpreter (one war over 12
  months; end at month 11 and a new war a month later; 2->1 then 1->0 with Spain
  beside; an older save; annexed government; only `Dxx` sides; `1->1`).

Not seen in game. In particular these engine behaviours are assumed: a `var:`
scope into an annexed static country runs, `PREV = { original_tag = PREV }`
compares the side's original tag with that country, and `for_each_loop` and
`every_possible_country` behave as the interpreter models them.

Limitation, as before: if HAI is annexed, its month counter stops, so no war
turns protracted (the weekly recount and the cooldown tick already stop then).

# Embed force assessment inside the single-target antagonism macro

Status: accepted

## Context

Every single-target war focus across both `_sandbox` (515 call sites) and
`_sandbox-r56` (1,202 call sites) already invokes `$ai_antagonism_modifier($TAG)`
in `ai_will_do`, with 100% co-occurrence with `$ai_war_support_modifier()`. Adding
a separate `$ai_strength_modifier($TAG)` beside it would mirror
`$ai_rivalry_modifier($TAG)` conceptually, but would require mechanical edits
across ~200 national-focus `.include` files in two mods and create ongoing
drift risk whenever new war focuses are added.

## Decision

Embed the force-assessment weight multiplier directly inside
`$ai_antagonism_modifier($TAG)` in `sandbox-mod-core`. Single-target war focuses
inherit force assessment automatically with zero `.include` changes. Only
multi-target inline antagonism blocks (via a dedicated multi-target helper macro)
and dynamic state-owner focus updaters need explicit edits.

## Considered Options

- **Separate `$ai_strength_modifier($TAG)` macro on every war focus (rejected).**
  Keeps `$ai_antagonism_modifier` pure opinion, but requires touching ~1,717
  single-target focus blocks across two mods for zero behavioural gain.
- **Embed force assessment inside `$ai_antagonism_modifier($TAG)` (chosen).**
  Covers every single-target war focus in both mods from one core macro while
  leaving multi-target and dynamic focuses explicit.

## Consequences

- `$ai_antagonism_modifier($TAG)` now multiplies opinion antagonism by the
  force-assessment factor; `docs/gdd/National Focuses.md` must document this
  explicitly so future readers do not treat it as an opinion-only macro.
- Do not place `$ai_antagonism_modifier($TAG)` on non-war hostile focuses that
  should not be suppressed by enemy coalition strength.

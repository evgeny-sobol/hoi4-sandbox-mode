# 54 - Civil-war backing picks every matching side

Status: resolved
Type: bug
Blocked by: none

## Problem

Both mods (the code is in core). The civil-war backing sweep
(`sandbox_cw_backing_for_major()`) tests every side of every civil war on its
own: each side whose government group matches the major's is backed. When two
or more sides of one war share that group, the major backs all of them, each
with its own +40 opinion (+20 in vanilla), military access, lend-lease and
volunteer pressure and the monthly `infantry_equipment` grant.

The rival-side search in `sandbox_cw_back_enrol()` looks only for a side whose
group differs from the kin side. In a war where both sides share one group it
finds none, so the ledger holds `0`, nobody gets `cw_back_rival`, and the
`cw_support` line prints the backer's own tag as `rival=` (an unset variable
printed with `GetTag`, the defect already fixed in the census line).

`docs/gdd/Civil Wars.md` ("Civil-war backing") and `CONTEXT.md` (**Kin side**,
**Rival side**) define the kin side as "the side whose ruling government
matches" and say nothing about a war where more than one side matches.

Evidence, Rt56 session of 2026-12-21 (run to 1940-01-07):

| War             | Backers                 | `cw_support` lines per backer                           |
|-----------------|-------------------------|---------------------------------------------------------|
| POL vs D08      | ENG, USA, HOL           | `kin=POL rival=ENG` and `kin=D08 rival=ENG` (for ENG)   |
| TUR vs D09      | YUG, CHI, IRQ, JAP, CUB | `kin=TUR rival=YUG` and `kin=D09 rival=YUG` (for YUG)   |
| Spain (4 sides) | CHI, IRQ, YUG, CUB      | `kin=SPR`, `kin=D02` and `kin=D03`, each `rival=D01`    |

## What to build

Decided with the user on 2026-12-21:

- **Which side is backed.** When exactly one side of a war matches the major's
  government group, it is backed as today. When two or more sides match, the
  major backs only the **legitimate government**: the side whose tag equals the
  war's original tag. When the legitimate government is not among the matching
  sides, the major backs no side of that war.
- **Rival side.** The rival is a side of the same war (same original tag) that
  is at war with the backed side. When several qualify, prefer one whose
  government group differs. The `cw_back_rival` opinion applies to it as today.
- **Log.** An unresolved rival prints as `rival=0` in `cw_support`, in the way
  the census line prints an empty rival slot. No new log line: a skipped war is
  visible as the absence of `cw_support`.
- **Human backer.** The `Back Kin Side` candidate pool
  (`sandbox_cw_kin_candidate`) follows the same rule, so the AI and the human
  paths stay identical.
- **Saves.** No migration: a backing enrolled before the change stays until its
  war ends (the choice is frozen).
- **Docs.**
  - A new ADR-0017 in both mods: when several sides match, back the legitimate
    government. Record the rejected options: back no side of an ambiguous war
    (A), and keep backing every matching side and only document it (C).
  - `CONTEXT.md` in both mods: sharpen **Kin side** and **Rival side**, add
    **Legitimate government**.
  - `docs/gdd/Civil Wars.md` in both mods: update "Civil-war backing" (the rule,
    the rival search, `rival=0`) and its verification checklist.

The strict pass on the backer's own government change
(`sandbox_cw_backing_on_gov_change()`) runs the same per-major pass, so it
picks up the rule with no separate change; confirm that it does.

## Acceptance criteria

- [x] In a war whose sides share one group (POL vs D08, TUR vs D09), a matching
      major has one `cw_support` line, with `kin=` the legitimate government
      and `rival=` the other side. (compiled script; not seen in game)
- [x] In Spain, a major whose group matches SPR and other sides backs SPR only,
      and its rival is a side at war with SPR. (compiled script; not seen in game)
- [x] A major whose group matches only rebel sides of a multi-side war backs no
      side of that war. (compiled script; not seen in game)
- [x] A war with exactly one matching side is backed as before. (compiled script; not seen in game)
- [x] No `cw_support` line prints the backer's own tag as `rival=`; an
      unresolved rival prints `rival=0`. (compiled script; not seen in game)
- [x] `Back Kin Side` offers a human the same sides the AI would back. (compiled script; not seen in game)
- [x] ADR-0017, `CONTEXT.md` and `docs/gdd/Civil Wars.md` are updated in both
      mods.
- [x] Both mods compile with zero errors, `sync_core.py --check` reports no
      drift, and `check_acceptance_static.py` reports 0 problems.

## Answer

Implemented in the core and synced into both mods; nothing is committed.

- `sandbox_cw_kin_candidate` now carries the rule, and the AI sweep calls it, so
  the sweep and `Back Kin Side` cannot differ.
- "Legitimate government" is tested with `is_dynamic_country = no`: the engine
  docs define a dynamic country as tag `D01`-`D50`, vanilla pairs it with a tag
  test (`events/GOE_Raj.txt:1213`), and the sides of one war share an original
  tag, so the one side that is not dynamic is the side whose tag is that tag.
- The rival is a side at war with the kin side, one of another government group
  when there is one. An unresolved rival prints `rival=0`.
- One condition goes beyond the text of "What to build": a major that holds a
  side of a war takes no other side of it. Without it the frozen choice lets a
  side that changes government mid-war give a major two sides of one war, for
  example a rebel backed as the only match plus the government once it matches.
- The strict pass needs no change of its own: it prunes, then runs the same
  per-major pass.
- A war whose original government is gone has no legitimate government, so two
  matching sides there give no backing.

The criteria marked "not seen in game" were walked through by interpreting the
compiled script over a mock world, for both mods, with the old output as a
control that reproduces the logged defect.

## Comments

### 2026-12-23: closed

Checked against the three Rt56 sessions of December 2026 (1936 to 1941-01-01): 66 `cw_support` lines. None has
the backer itself or 0 as `rival=`, and no major backs two sides of one war.

Not proven by the log: the case of two sides that share the group of the backer.
The log does not print the government group. It rests on the compiled script.

# 69 - The Feud war spirit comes late when a war is declared

Status: ready-for-human
Type: bug
Blocked by: none

## Problem

`on_declare_war` runs `sandbox_feud_war_spirit()` for both sides, so that the spirit starts with the war. The effect tests
`has_war_with`, and the engine does not show the new war inside that hook. Six Rt56 logs hold 77 declarations with a
`rivals_war_support_attacked` line; the rivalry was 75 or more in nearly all of them, and the spirit turned on in the
same hour once. The others got it from the monthly pass, up to a month late.

## Answer

The hook names each side's enemy in the temp `sandbox_new_enemy`, and the effect counts a war with that rival too. The
temp is 0 after the two calls, so the other callers test only real wars. Shared code, both mods.

Limit: only the declarer and the target get it at once. A country that joins the war later gets it at the monthly pass,
as before.

## Acceptance criteria

- [x] The declarer and the target get the spirit in the hour of the declaration if the enemy is a Feud rival. (compiled
      script; not seen in game)
- [x] The monthly pass, a capitulation and a peace conference decide as before.
- [x] The GDD and the changelog describe it; both mods compile; the static checks report no problems.
- [ ] Game run: `rivals_feud_spirit_on` in the hour of a declaration against a Feud rival.

## Comments

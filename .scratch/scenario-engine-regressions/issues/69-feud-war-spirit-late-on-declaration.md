# 69 - The Feud war spirit comes late when a war is declared

Status: resolved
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

- [x] The declarer and the target get the spirit in the hour of the declaration if the enemy is a Feud rival. (seen in
      game, see Comments)
- [x] The monthly pass, a capitulation and a peace conference decide as before.
- [x] The GDD and the changelog describe it; both mods compile; the static checks report no problems.
- [x] Game run: `rivals_feud_spirit_on` in the hour of a declaration against a Feud rival.

## Comments

### 2026-12-24: game check, Rt56 run to 1938-04-29

Two declarations against a country with a rivalry of 75 or more: NXM on KHM (1937-04-11) and D02 on SPR (1937-07-20). The
target logged `rivals_feud_spirit_on` in the hour of the declaration both times. The declarer's side was not seen
separately; it runs the same effect.

### 2026-12-24: game check, vanilla run to 1941-01-01

The declarer's side was seen: JAP declared war on CHI on 1938-02-25 (rivalry 75 at the last monthly pass, no war with
CHI before), and both logged `rivals_feud_spirit_on` in that hour.

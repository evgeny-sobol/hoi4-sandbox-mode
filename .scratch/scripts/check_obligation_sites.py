"""Guard against new scripts that end a guarantee or a non-aggression pact.

Honor charges a country for an obligation that is gone unless the script that
ended it is marked (ADR-0020, docs/gdd/Honor System.md). The marks are
.include overlays, so a game or Rt56 update can add a site nobody has marked,
or move a marked block so that an overlay lands in another one. This guard
fails on both: a site is named after its file and the full path of blocks down
to it, with their positions among same-named siblings.

Usage:
  check_obligation_sites.py <root> [<root> ...] [--update]

Give the game roots only, in override order: a later root's file at the same
relative path replaces an earlier one. Do not give the mod itself, its
compiled files would hide what the game changed.

  vanilla mod:  check_obligation_sites.py <vanilla>
  Rt56 mod:     check_obligation_sites.py <vanilla> <workshop>

The baseline is a file beside this script, one per mod. Without --update the
run exits 1 if a site is new; with --update it rewrites the baseline.

Only a literal `diplomatic_relation` block is seen. A block inside
`effect_tooltip` ends nothing and is skipped.
"""
from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

SCAN_DIRS = ["common", "events", "history"]
TOKEN = re.compile(r'#[^\n]*|"(?:[^"\\]|\\.)*"|[{}]|[<>]=?|\?=|=|[^\s{}=<>#"]+')
OPERATORS = {"=", "<", ">", "<=", ">=", "?="}
RELATIONS = {"guarantee", "non_aggression_pact"}
BASELINE = Path(__file__).with_name("check_obligation_sites_baseline")


class Block:
    def __init__(self, key: str, parent: "Block | None") -> None:
        self.key = key
        self.parent = parent
        self.blocks: list[Block] = []
        self.values: dict[str, str] = {}


def parse(text: str) -> Block:
    tokens = [t for t in TOKEN.findall(text) if not t.startswith("#")]
    root = cur = Block("", None)
    i = 0
    while i < len(tokens):
        tok = tokens[i]
        is_pair = i + 2 < len(tokens) and tokens[i + 1] in OPERATORS
        if tok == "}":
            cur = cur.parent or cur
            i += 1
        elif tok == "{" or (is_pair and tokens[i + 2] == "{"):
            child = Block("" if tok == "{" else tok, cur)
            cur.blocks.append(child)
            cur = child
            i += 1 if tok == "{" else 3
        elif is_pair:
            cur.values.setdefault(tok, tokens[i + 2])
            i += 3
        else:
            i += 1
    return root


def segment(block: Block) -> str:
    """Name a block among its siblings: by id or name, else by position."""
    for key in ("id", "name"):
        value = block.values.get(key)
        if value and block.key in ("focus", "shared_focus", "joint_focus",
                                   "country_event", "news_event", "option"):
            return f"{block.key}[{value}]"
    same = [b for b in block.parent.blocks if b.key == block.key]
    position = same.index(block)
    return block.key if position == 0 else f"{block.key}[{position}]"


def walk(block: Block):
    for child in block.blocks:
        yield child
        yield from walk(child)


def sites_in(text: str):
    for block in walk(parse(text)):
        relation = block.values.get("relation")
        if (block.key != "diplomatic_relation" or relation not in RELATIONS
                or block.values.get("active") != "no"):
            continue
        path: list[str] = []
        parent = block.parent
        while parent.parent is not None:
            path.append(segment(parent))
            parent = parent.parent
        if "effect_tooltip" in (p.split("[")[0] for p in path):
            continue
        country = block.values.get("country", "?").strip('"')
        yield f"{'>'.join(reversed(path))}:{relation}:{country}"


def current(roots: list[Path]) -> Counter:
    winner: dict[str, tuple[str, Path]] = {}
    for root in roots:
        for d in SCAN_DIRS:
            for p in (root / d).rglob("*.txt"):
                rel = p.relative_to(root).as_posix()
                winner[rel.lower()] = (rel, p)
    out: Counter = Counter()
    for rel, p in winner.values():
        text = p.read_text(encoding="utf-8-sig", errors="replace")
        if "diplomatic_relation" not in text:
            continue
        for site in sites_in(text):
            out[f"{rel}:{site}".replace(" ", "_")] += 1
    return out


def main() -> int:
    args = sys.argv[1:]
    update = "--update" in args
    roots = [Path(a) for a in args if a != "--update"]
    if not roots:
        print(__doc__, file=sys.stderr)
        return 2
    missing = [r for r in roots if not (r / "common").is_dir()]
    if missing:
        print(f"not a game root: {missing[0]}", file=sys.stderr)
        return 2
    now = current(roots)
    lines = sorted(f"{site}#{n}" for site, count in now.items()
                   for n in range(1, count + 1))
    if update:
        BASELINE.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
        print(f"baseline written: {len(lines)} sites")
        return 0
    if not BASELINE.is_file():
        print("no baseline; run with --update", file=sys.stderr)
        return 2
    base = set(BASELINE.read_text(encoding="utf-8").split())
    new = sorted(set(lines) - base)
    gone = sorted(base - set(lines))
    if new:
        print(f"new or moved sites (mark them or record why not): {len(new)}")
        for site in new:
            print(f"  {site}")
        return 1
    if gone:
        print(f"note: {len(gone)} baseline sites are gone (a game update?)")
    print(f"ok: no new sites that end a guarantee or a pact ({len(lines)} sites)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Guard: the iteration-2 invariants that compile clean when broken (issue 10).

Eleven checks, each one asserting a decision recorded in an ADR or the spec:

1. ADR-0010: zero `*.gui` files in the mod (no `interface/` overrides, no
   `scripted_gui` panels). A `.gui` copy silently couples both mods to upstream
   container names and coordinates.
2. ADR-0007: `check_economic_posture.py` still passes, which pins the 825 generated
   `ai_strategy` plans and the per-tier economic contract.
3. ADR-0011: no per-tag `targeted_modifier` idea table in the sandbox idea files.
4. Spec section 5: every peak ultimatum in every shipped arc carries a
   `create_wargoal` on `Defy` and a real price on `Submit` (state transfer, puppet
   or `sandbox_appeasement_concessions`). A `Submit` that only costs war support is
   the defect ticket 08 fixed and the one a retyped option reintroduces.
5. `sync_core.py --check` reports no drift other than the documented `AGENTS.md`
   lore-attribution line (the tool overwrites that file with core's copy).
6. `build_scenario_catalog.py --check` agrees with the arc specs.
7. The national-focus `ai_will_do` gate covers every focus the game loads: the
   vanilla tool for `_sandbox`, and a parity scan against the Rt56 sources for
   `_sandbox-r56`, whose includes carry per-focus extras the vanilla tool cannot
   read back.
8. Every option of every crisis event (`sandbox_<arc>.1`) writes its
   `sc_crisis` line: `<arc>_crisis` for option a, `<arc>_crisis_declined` for
   the others. Without it a refusal reads like an event that never fired.
9. Ticket scenario-engine-regressions/77: no focus include aims a war goal gate
   or a diplomacy weight at its own country. `$PREV` and `$ROOT` at the level of
   a focus block are the country that takes the focus, so such a gate tests
   itself and the AI weight reads an opinion of itself.
10. Ticket scenario-engine-regressions/78: a state id in our sources names the
    land we mean in the game of that mod. It exists in `history/states`; an id
    whose state file has another name in Rt56 than in vanilla is never written in
    a file synced from core; and a `_sandbox-r56` file does not repeat such an id
    from the same block of the `_sandbox` file of the same name, which is how a
    vanilla id gets copied over.
11. Ticket scenario-engine-regressions/78: a focus include tests `targets[0]` to
    `targets[n-1]` of an owner list, where n is what the mod's
    `sandbox_state_lists.hml` and the updater put into it.

Usage:
    check_acceptance_static.py [mod_dir ...] [--self-test]

Without a mod_dir both default mod folders are checked. `--self-test` runs each
check against a deliberately broken fixture and requires every one to report a
problem, so the guard itself is proven to fail when fed a violation. Exit 1 on
any violation, 2 on a usage error.
"""
from __future__ import annotations

import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata

HERE = pathlib.Path(__file__).resolve().parent
MODS = [
    pathlib.Path(r"C:\Users\evgeny\Documents\Paradox Interactive\Hearts of Iron IV\mod\_sandbox"),
    pathlib.Path(r"C:\Users\evgeny\Documents\Paradox Interactive\Hearts of Iron IV\mod\_sandbox-r56"),
]
VANILLA_FOCUS = pathlib.Path(r"C:\Games\Steam\steamapps\common\Hearts of Iron IV\common\national_focus")
RT56_FOCUS = pathlib.Path(
    r"C:\Games\Steam\steamapps\workshop\content\394360\820260968\common\national_focus")

CATALOG = pathlib.Path("common/scripted_effects/99_sandbox_scenarios.hsl")
EVENTS = pathlib.Path("events")
IDEAS = pathlib.Path("common/ideas")

PEAK = re.compile(r"(?m)^sandbox_fire_(\w+)_peak\(\):")
NEXT_EFFECT = re.compile(r"(?m)^[a-z_0-9]+\(\):")
EVENT_CALL = re.compile(r"country_event:\s*\n\s*id\((sandbox_[\w.]+)\)")
# The three ways a `Submit` can cost something real; the macro names are the
# only spelling in the arc files, the raw tokens are accepted so a future arc
# that inlines the effect is not reported as free.
SUBMIT_PRICE = ("$sandbox_submit_state(", "$sandbox_submit_puppet(",
                "$sandbox_submit_concessions(", "transfer_state = {",
                "transfer_state(", "puppet = {", "puppet(",
                "sandbox_appeasement_concessions")
DEFY_PRICE = ("$create_wargoal(", "create_wargoal = {")
OPTION = re.compile(r"(?m)^  option:\n")
SELF = r"\$(?:PREV|ROOT)\b"
SELF_TARGET = re.compile(
    SELF + r"\s*->\s*(?:can_PREV_get_wargoal_on_THIS|is_friend_of_PREV)\b"
    + "|" + SELF + r"\s+in\s+rivals\[\]"
    + r"|\$(?:ai_antagonism_modifier|ai_rivalry_modifier(?:_max)?|ai_betrayal_modifier_vs"
    r"|ai_cooperation_modifier|not_rival_of_PREV|can_get_wargoal_on|opinion_factor"
    r"|rivalry_vs_into|force_assessment_target_into)\([^)]*" + SELF)


def peak_ultimatums(catalog: str) -> dict[str, list[str]]:
    """Arc -> the event ids its peak fires, in call order."""
    out: dict[str, list[str]] = {}
    starts = list(PEAK.finditer(catalog))
    for i, m in enumerate(starts):
        end = len(catalog)
        nxt = NEXT_EFFECT.search(catalog, m.end())
        if nxt:
            end = nxt.start()
        elif i + 1 < len(starts):
            end = starts[i + 1].start()
        out[m.group(1)] = EVENT_CALL.findall(catalog[m.end():end])
    return out


def option_body(block: str, name_suffix: str) -> str | None:
    """The body of the option whose name ends in `name_suffix`."""
    parts = OPTION.split(block)
    for part in parts[1:]:
        if re.search(rf"name\([\w.]*{name_suffix}\)", part):
            return part
    return None


def ultimatum_problems(mod: pathlib.Path) -> list[str]:
    out: list[str] = []
    catalog_path = mod / CATALOG
    if not catalog_path.is_file():
        return [f"{mod.name}: missing {CATALOG}"]
    peaks = peak_ultimatums(catalog_path.read_text(encoding="utf-8", errors="replace"))
    arc_files = [p for p in (mod / EVENTS).glob("99_sandbox_scenario_*.hsl")
                 if p.name != "99_sandbox_scenario_news.hsl"]
    if len(peaks) != len(arc_files):
        out.append(f"{mod.name}: {len(peaks)} peak function(s) in the catalog, "
                   f"expected {len(arc_files)} (one per arc event file)")
    for arc, ids in peaks.items():
        if not ids:
            out.append(f"{mod.name}: {arc} peak fires no ultimatum event")
            continue
        path = mod / EVENTS / f"99_sandbox_scenario_{arc}.hsl"
        if not path.is_file():
            out.append(f"{mod.name}: {arc} peak names event(s) with no arc file {path.name}")
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for eid in sorted(set(ids)):
            pos = text.find(f"id({eid})")
            if pos < 0:
                out.append(f"{path.name}: {eid} is fired by the peak but not defined")
                continue
            nxt = re.search(r"\ncountry_event:", text[pos:])
            block = text[pos:pos + nxt.start()] if nxt else text[pos:]
            submit = option_body(block, "_a")
            defy = option_body(block, "_b")
            if submit is None or defy is None:
                out.append(f"{path.name}: {eid} is not a two-option ultimatum")
                continue
            if not any(tok in submit for tok in SUBMIT_PRICE):
                out.append(f"{path.name}: {eid} Submit option transfers nothing "
                           f"(no state, puppet or appeasement spirit)")
            if not any(tok in defy for tok in DEFY_PRICE):
                out.append(f"{path.name}: {eid} Defy option grants the aggressor no wargoal")
    return out


def crisis_log_problems(mod: pathlib.Path) -> list[str]:
    out: list[str] = []
    for path in sorted((mod / EVENTS).glob("99_sandbox_scenario_*.hsl")):
        if path.name == "99_sandbox_scenario_news.hsl":
            continue
        arc = path.stem.removeprefix("99_sandbox_scenario_")
        eid = f"sandbox_{arc}.1"
        text = path.read_text(encoding="utf-8", errors="replace")
        pos = text.find(f"id({eid})")
        if pos < 0:
            out.append(f"{path.name}: no crisis event {eid}")
            continue
        nxt = re.search(r"\ncountry_event:", text[pos:])
        block = text[pos:pos + nxt.start()] if nxt else text[pos:]
        options = OPTION.split(block)[1:]
        if not options:
            out.append(f"{path.name}: {eid} has no option")
        for part in options:
            suffix = "crisis" if re.search(rf"name\([\w.]*_a\)", part) else "crisis_declined"
            line = f"$sandbox_log_sc(sc_crisis, {arc}_{suffix})"
            if not any(l.strip() == line for l in part.splitlines()):
                out.append(f"{path.name}: an option of {eid} does not write "
                           f"sc_crisis {arc}_{suffix}")
    return out


def gui_problems(mod: pathlib.Path) -> list[str]:
    files = [p for p in mod.rglob("*.gui") if "core" not in p.relative_to(mod).parts]
    return [f"{mod.name}: {p.relative_to(mod).as_posix()} is a .gui override (ADR-0010)"
            for p in sorted(files)]


def targeted_modifier_problems(mod: pathlib.Path) -> list[str]:
    out: list[str] = []
    for path in sorted((mod / IDEAS).glob("99_sandbox*")):
        if not path.is_file():
            continue
        for n, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            if "targeted_modifier" in line.split("#", 1)[0]:
                out.append(f"{path.relative_to(mod).as_posix()}:{n}: per-tag "
                           f"targeted_modifier table (ADR-0011)")
    return out


def run(cmd: list[str], cwd: pathlib.Path | None = None) -> tuple[int, str]:
    proc = subprocess.run(cmd, cwd=str(cwd) if cwd else None,
                          capture_output=True, text=True)
    return proc.returncode, proc.stdout + proc.stderr


def economic_posture_problems(mod: pathlib.Path) -> list[str]:
    code, text = run([sys.executable, str(HERE / "check_economic_posture.py"), str(mod)])
    return [] if code == 0 else [f"{mod.name}: check_economic_posture.py exit {code}\n{text.strip()}"]


def sync_problems(mod: pathlib.Path) -> list[str]:
    tool = mod / "core/tools/sync_core.py"
    if not tool.is_file():
        return [f"{mod.name}: no {tool.relative_to(mod)}"]
    code, text = run([sys.executable, str(tool), "--check"], mod)
    # The tool writes core's AGENTS.md over each mod's copy, so that one file is
    # expected to differ; every other DIFF/ONLY-CORE entry is real drift. The
    # tool also checks the sibling mod, so read per-file entries only.
    lines = [l for l in text.splitlines()
             if re.match(r"^\s+(DIFF|ONLY-CORE) ", l) and "AGENTS.md" not in l]
    if lines:
        return [f"{mod.name}: sync_core.py --check reports drift\n" + "\n".join(lines)]
    return []


def catalog_problems(mod: pathlib.Path) -> list[str]:
    tool = mod / "core/tools/build_scenario_catalog.py"
    if not tool.is_file():
        return [f"{mod.name}: no {tool.relative_to(mod)}"]
    code, text = run([sys.executable, str(tool), ".", "--check"], mod)
    return [] if code == 0 else [f"{mod.name}: build_scenario_catalog.py --check exit {code}\n{text.strip()}"]


def focus_gate_problems(mod: pathlib.Path) -> list[str]:
    """Every focus the game loads must carry the sandbox `ai_will_do` gate."""
    if "r56" in mod.name:
        return rt56_focus_coverage(mod)
    # The vanilla tool is per-mod tooling, not a core file; use the mod's own
    # copy when this guard runs from `sandbox-mod-core`.
    tool = mod / ".scratch/scripts/disable_ai_for_national_focuses.py"
    if not tool.is_file():
        tool = HERE / "disable_ai_for_national_focuses.py"
    if not tool.is_file():
        return [f"{mod.name}: disable_ai_for_national_focuses.py not found"]
    code, text = run([sys.executable, str(tool),
                      "-in", str(VANILLA_FOCUS), "-out", str(mod / "common/national_focus"),
                      "--check"])
    return [] if code == 0 else [f"{mod.name}: focus includes drift from vanilla\n{text.strip()}"]


ROW = re.compile(r"(?m)^[ \t]*(focus|shared_focus|joint_focus)\[id = ([A-Za-z0-9_\-]+)\]:")
# A vanilla focus block opens with `focus = {` and names its id a few lines in.
# The pair of patterns was checked against the brace-aware parser in
# `disable_ai_for_national_focuses.py` on every vanilla and Rt56 focus file
# (284 files, zero disagreements), so it is a safe standalone reader here: this
# script must also run from `sandbox-mod-core`, where that tool is absent.
SRC_FOCUS = re.compile(
    r"\b(focus|shared_focus|joint_focus)\s*=\s*\{\s*(?:#[^\n]*\n\s*)*id\s*=\s*([A-Za-z0-9_\-]+)")


def rt56_focus_coverage(mod: pathlib.Path) -> list[str]:
    """Rt56 includes carry extras the vanilla tool cannot read back, so coverage
    is checked directly: every focus in the Rt56 source has a row, and the row's
    body carries an `ai_will_do` gate."""
    out: list[str] = []
    inc_dir = mod / "common/national_focus"
    if not RT56_FOCUS.is_dir():
        return [f"{mod.name}: Rt56 national_focus not found: {RT56_FOCUS}"]
    for src in sorted(RT56_FOCUS.glob("*.txt")):
        rows = SRC_FOCUS.findall(src.read_text(encoding="utf-8-sig", errors="replace"))
        if not rows:
            continue
        inc = inc_dir / (src.stem + ".include")
        if not inc.is_file():
            out.append(f"{mod.name}: no include for {src.name} ({len(rows)} focus(es))")
            continue
        body = inc.read_text(encoding="utf-8", errors="replace")
        marks = list(ROW.finditer(body))
        spans = {m.group(2): (m.end(), marks[i + 1].start() if i + 1 < len(marks) else len(body))
                 for i, m in enumerate(marks)}
        for row in rows:
            span = spans.get(row[1])
            if span is None:
                out.append(f"{inc.name}: {row[1]} has no row in the include")
            elif "ai_will_do" not in body[span[0]:span[1]]:
                out.append(f"{inc.name}: {row[1]} row carries no ai_will_do gate")
    return out


def self_target_problems(mod: pathlib.Path) -> list[str]:
    out = []
    for path in sorted((mod / "common/national_focus").glob("*.include")):
        focus = None
        for no, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
            head = re.match(r"\s*\w*focus\[id\s*=\s*([^\]\s]+)\]", line)
            if head:
                focus = head.group(1)
            elif not line.lstrip().startswith("#") and SELF_TARGET.search(line):
                out.append(f"{mod.name}: {path.name}:{no} {focus} targets itself: {line.strip()}")
    return out


STATE_DIRS = {"vanilla": VANILLA_FOCUS.parents[1] / "history/states",
              "rt56": RT56_FOCUS.parents[1] / "history/states"}
STATE_REFS = (
    # a macro or trigger that takes a state id, alone or after one name
    re.compile(r"(?:\$\w*state(?!craft)\w*|\b(?:owns_state|controls_state|state|transfer_state"
               r"|has_full_control_of_state|add_state_claim|remove_state_claim|add_state_core"
               r"|remove_state_core|capital))\s*(?:\(|=)\s*(?:[A-Za-z_]\w*\s*,\s*)?(\d+)\b"),
    re.compile(r"(?<![\w.^@$?:\[])(\d+)\s*->"),
)
STATE_SCOPE = re.compile(r"^(\s*)(\d+)\s*(?::|=\s*\{)\s*$")
# (file, top-level block, state id) `_sandbox-r56` shares with `_sandbox` on
# purpose. The Rt56 reward of the two CHI sea focuses names 1017 itself
# (Beersheba there), so the war goal goes to its owner and the gate follows.
COPIED_STATE_OK = {
    ("common/sandbox_state_lists.hml", f"macro sandbox_states_{name}():", 1017)
    for name in ("CHI_sea_guidance_and_support", "CHI_sea_overlordship_over_indochina")
}
LIST_MACRO = re.compile(r"(?m)^macro sandbox_states_(\w+)\(\):\n((?:  .*\n?)+)")


def state_names(game: str) -> dict[int, str]:
    """State id -> state file name, folded so that spelling marks do not count."""
    out = {}
    for path in STATE_DIRS[game].glob("*.txt"):
        found = re.search(r"\bid\s*=\s*(\d+)",
                          re.sub(r"#.*", "", path.read_text(encoding="utf-8-sig", errors="replace")))
        if found:
            name = unicodedata.normalize("NFKD", re.sub(r"^\d+\s*-\s*", "", path.stem)).lower()
            out[int(found.group(1))] = re.sub(r"[^a-z0-9]", "", name)
    return out


def state_refs(path: pathlib.Path) -> list[tuple[int, str, int]]:
    """(line number, top-level block, state id) of every state a file names."""
    out, parents = [], []
    for no, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
        code = line.split("#")[0].rstrip()
        if not code:
            continue
        indent = len(code) - len(code.lstrip())
        parents = [(i, text) for i, text in parents if i < indent]
        scope = STATE_SCOPE.match(code)
        block = parents[0][1] if parents else code
        # a number heading a block is a state, except a weight of random_list
        if scope and not (parents and "random_list" in parents[-1][1]):
            out.append((no, block, int(scope.group(2))))
        out += [(no, block, int(n)) for pattern in STATE_REFS for n in pattern.findall(code)]
        parents.append((indent, code))
    return out


def sources(mod: pathlib.Path) -> list[pathlib.Path]:
    return [p for sub in ("common", "events") for p in sorted((mod / sub).rglob("*"))
            if p.suffix in (".hsl", ".hml", ".include")]


def state_id_problems(mod: pathlib.Path) -> list[str]:
    if not all(d.is_dir() for d in STATE_DIRS.values()):
        return [f"{mod.name}: history/states of a game not found"]
    vanilla, rt56 = state_names("vanilla"), state_names("rt56")
    here = rt56 if "r56" in mod.name else vanilla
    other_land = {i for i in here if vanilla.get(i) != rt56.get(i)}
    out = []
    for path in sources(mod):
        rel = path.relative_to(mod).as_posix()
        refs = state_refs(path)
        shared = path.suffix != ".include" and (mod / "core" / rel).is_file()
        sibling = mod.parent / "_sandbox" / rel
        copied = ({(block, i) for _, block, i in state_refs(sibling)}
                  if "r56" in mod.name and not shared and sibling.is_file() else set())
        for no, block, i in refs:
            at = f"{mod.name}: {rel}:{no} state {i}"
            if i not in here:
                out.append(f"{at} does not exist in this game")
            elif i in other_land and shared:
                out.append(f"{at} is other land in the other game ({vanilla.get(i)} / "
                           f"{rt56.get(i)}) and the file is synced from core")
            elif (i in other_land and (block, i) in copied
                  and (rel, block, i) not in COPIED_STATE_OK):
                out.append(f"{at} is a vanilla id copied from _sandbox: '{vanilla.get(i)}' "
                           f"there, '{rt56.get(i)}' in Rt56")
    return out


def list_index_problems(mod: pathlib.Path) -> list[str]:
    lists = mod / "common/sandbox_state_lists.hml"
    if not lists.is_file():
        return []
    size = {name: body.count("$add_state_owner_to_targets(")
            for name, body in LIST_MACRO.findall(lists.read_text(encoding="utf-8"))}
    # entries the updater adds itself, besides the states
    for path in (mod / "common/scripted_effects").glob("99_sandbox_???_scripted_effects.hsl"):
        for name in re.findall(r"(\w+)_targets\[\]\.add\(", path.read_text(encoding="utf-8")):
            if name in size:
                size[name] += 1
    out, gated = [], set()
    for path in sorted((mod / "common/national_focus").glob("*.include")):
        tests: dict[tuple[str, str], list[int]] = {}
        focus = ""
        for line in path.read_text(encoding="utf-8-sig").splitlines():
            head = re.match(r"\s*\w*focus\[id\s*=\s*([^\]\s]+)\]", line)
            if head:
                focus = head.group(1)
            for name, index in re.findall(r"var:(\w+)_targets\[(\d+)\]", line.split("#")[0]):
                tests.setdefault((focus, name), []).append(int(index))
        for (focus, name), found in tests.items():
            gated.add(name)
            if sorted(found) != list(range(size.get(name, 0))):
                out.append(f"{mod.name}: {path.name} {focus} tests {len(found)} entries of "
                           f"{name}_targets, the list holds {size.get(name, 0)}")
    out += [f"{mod.name}: no include tests {name}_targets" for name in size if name not in gated]
    return out


CHECKS = (
    ("gui", gui_problems),
    ("targeted_modifier", targeted_modifier_problems),
    ("ultimatum", ultimatum_problems),
    ("crisis_log", crisis_log_problems),
    ("economic_posture", economic_posture_problems),
    ("sync", sync_problems),
    ("catalog", catalog_problems),
    ("focus_gate", focus_gate_problems),
    ("self_target", self_target_problems),
    ("state_id", state_id_problems),
    ("list_index", list_index_problems),
)
CHECKS_BY_NAME = dict(CHECKS)


# ---------------------------------------------------------------------------
# negative self-test: every check must fail on a fixture that violates it
# ---------------------------------------------------------------------------

ARCS = ("nazi_germany", "fascist_italy", "militarist_japan",
        "soviet_west", "napoleonic_france", "monarchical_great_britain")


def fixture(root: pathlib.Path, name: str) -> pathlib.Path:
    mod = root / name
    (mod / "common/scripted_effects").mkdir(parents=True, exist_ok=True)
    (mod / "common/ideas").mkdir(parents=True, exist_ok=True)
    (mod / "events").mkdir(parents=True, exist_ok=True)
    (mod / CATALOG).write_text("\n".join(
        f"sandbox_fire_{a}_peak():\n  if x:\n    T:\n      country_event:\n        id(sandbox_{a}.2)\n"
        for a in ARCS), encoding="utf-8")
    for arc in ARCS:
        (mod / EVENTS / f"99_sandbox_scenario_{arc}.hsl").write_text(
            f"country_event:\n  id(sandbox_{arc}.1)\n  option:\n"
            f"    name(sandbox_{arc}_1_a)\n    $sandbox_log_sc(sc_crisis, {arc}_crisis)\n"
            f"  option:\n    name(sandbox_{arc}_1_b)\n"
            f"    $sandbox_log_sc(sc_crisis, {arc}_crisis_declined)\n"
            f"country_event:\n  id(sandbox_{arc}.2)\n  option:\n"
            f"    name(sandbox_{arc}_2_a)\n    $sandbox_submit_state(T, 1)\n"
            f"  option:\n    name(sandbox_{arc}_2_b)\n    $create_wargoal(PREV, topple_government)\n",
            encoding="utf-8")
    return mod


def negative_self_test() -> int:
    failures = 0
    with tempfile.TemporaryDirectory() as tmp:
        root = pathlib.Path(tmp)
        mod = fixture(root / "mods", "_sandbox")

        def broken(check, label, mutate) -> None:
            nonlocal failures
            work = root / label
            shutil.copytree(mod, work)
            mutate(work)
            if not CHECKS_BY_NAME[check](work):
                print(f"SELFTEST FAIL {check}: {label} was not caught")
                failures += 1

        for check, fn in CHECKS:
            if check in ("economic_posture", "sync", "catalog", "focus_gate"):
                continue  # subprocess/vanilla checks: proven below
            if fn(mod):
                print(f"SELFTEST FAIL {check}: flagged the clean fixture")
                failures += 1

        def add_gui(m: pathlib.Path) -> None:
            (m / "interface").mkdir(exist_ok=True)
            (m / "interface/panel.gui").write_text("guiTypes = {}\n", encoding="utf-8")

        def add_targeted(m: pathlib.Path) -> None:
            (m / "common/ideas/99_sandbox_ideas.txt").write_text(
                "\t\ttargeted_modifier = { tag = POL attack_bonus_against = 0.1 }\n",
                encoding="utf-8")

        def strip(token: str, repl: str):
            def mutate(m: pathlib.Path) -> None:
                p = m / EVENTS / "99_sandbox_scenario_nazi_germany.hsl"
                p.write_text(p.read_text(encoding="utf-8").replace(token, repl), encoding="utf-8")
            return mutate

        def add_self_target(line: str):
            def mutate(m: pathlib.Path) -> None:
                (m / "common/national_focus").mkdir(parents=True, exist_ok=True)
                (m / "common/national_focus/x.include").write_text(
                    f"  focus[id = X_y-z]:\n    available:\n      {line}\n", encoding="utf-8")
            return mutate

        broken("self_target", "self_gate", add_self_target("$PREV->can_PREV_get_wargoal_on_THIS()"))
        broken("self_target", "self_weight", add_self_target("$ai_antagonism_modifier($ROOT)"))
        broken("self_target", "self_mixed", add_self_target("$ai_rivalry_modifier_max($TUR, $PREV)"))
        broken("self_target", "self_rival", add_self_target("$ROOT in rivals[]"))

        broken("gui", "gui", add_gui)
        broken("targeted_modifier", "targeted_modifier", add_targeted)
        broken("ultimatum", "ultimatum_defy", strip("$create_wargoal(PREV, topple_government)", ""))
        broken("crisis_log", "crisis_declined",
               strip("$sandbox_log_sc(sc_crisis, nazi_germany_crisis_declined)", ""))
        broken("crisis_log", "crisis_taken",
               strip("$sandbox_log_sc(sc_crisis, nazi_germany_crisis)", ""))
        broken("ultimatum", "ultimatum_submit", strip("$sandbox_submit_state(T, 1)", "add_war_support(0.1)"))

        def tree(label: str, files: dict[str, str]) -> pathlib.Path:
            base = root / "states" / label
            for rel, text in files.items():
                target = base / rel
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(text, encoding="utf-8")
            return base / "_sandbox-r56"

        def caught(check: str, label: str, files: dict[str, str], expected: bool = True) -> None:
            nonlocal failures
            if bool(CHECKS_BY_NAME[check](tree(label, files))) != expected:
                print(f"SELFTEST FAIL {check}: {label}")
                failures += 1

        # 972 is South Sudetenland in vanilla and the Virgin Islands in Rt56
        use = "x():\n  $add_state_owner_to_targets(L, 972)\n"
        caught("state_id", "shared", {"_sandbox-r56/common/x.hsl": use,
                                      "_sandbox-r56/core/common/x.hsl": use})
        caught("state_id", "copied", {"_sandbox-r56/events/x.hsl": use, "_sandbox/events/x.hsl": use})
        caught("state_id", "own", {"_sandbox-r56/events/x.hsl": use}, expected=False)
        caught("state_id", "missing", {"_sandbox-r56/events/x.hsl": "x():\n  99999->owner->y()\n"})
        caught("state_id", "weight", {"_sandbox-r56/events/x.hsl":
                                      "x():\n  random_list:\n    99999:\n      y()\n"}, expected=False)
        lists = ("macro sandbox_states_L():\n"
                 "  $add_state_owner_to_targets(L_targets, 1)\n"
                 "  $add_state_owner_to_targets(L_targets, 2)\n")
        gate = "  focus[id = X]:\n    available:\n" + "".join(
            f"      var:L_targets[{k}]->y()\n" for k in range(2))
        caught("list_index", "fit", {"_sandbox-r56/common/sandbox_state_lists.hml": lists,
                                     "_sandbox-r56/common/national_focus/x.include": gate},
               expected=False)
        caught("list_index", "short", {"_sandbox-r56/common/sandbox_state_lists.hml": lists,
                                       "_sandbox-r56/common/national_focus/x.include":
                                       gate.replace("      var:L_targets[1]->y()\n", "")})
        caught("list_index", "ungated", {"_sandbox-r56/common/sandbox_state_lists.hml": lists})

        # The subprocess checks are proven against a tree that has nothing they
        # need: no plans, no specs, nothing synced, no includes.
        empty = root / "empty/_sandbox"
        empty.mkdir(parents=True)
        for check in ("economic_posture", "sync", "catalog", "focus_gate"):
            if not CHECKS_BY_NAME[check](empty):
                print(f"SELFTEST FAIL {check}: an empty mod tree was not caught")
                failures += 1

        if not rt56_focus_coverage(mod):
            print("SELFTEST FAIL rt56_focus_coverage: a mod with no includes was not caught")
            failures += 1

    print(f"selftest failures: {failures}")
    return 1 if failures else 0


def main() -> int:
    if "--self-test" in sys.argv:
        return negative_self_test()
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    mods = [pathlib.Path(a).resolve() for a in args] or MODS
    problems: list[str] = []
    for mod in mods:
        if not mod.is_dir():
            print("usage: check_acceptance_static.py [mod_dir ...] [--self-test]", file=sys.stderr)
            return 2
        for check, fn in CHECKS:
            found = fn(mod)
            if found:
                problems.append(f"[{check}]")
                problems += found
    for msg in problems:
        print(f"FAIL {msg}")
    print(f"problems: {len(problems)}")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())

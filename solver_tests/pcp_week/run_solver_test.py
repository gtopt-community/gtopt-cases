#!/usr/bin/env python3
# SPDX-License-Identifier: CC0-1.0
"""Run one problem of the PCP week solver tests with any solver CLI.

Downloads the files of a problem listed in manifest.json (next to this
script), checks the SHA-256 of the asset and of the decompressed file,
runs a solver command on the decompressed MPS and checks its status and
objective against the manifest.  See README.md.

    python3 run_solver_test.py --list
    python3 run_solver_test.py pcp_week_relaxation --solver highs
    python3 run_solver_test.py pcp_week_relaxation --solver cuopt
    python3 run_solver_test.py pcp_week_verify_r1 \\
        --cmd "mysolver --threads 4 {mps}" \\
        --status-regex "status: (\\w+)" --objective-regex "obj: (\\S+)"

Exit codes: 0 pass, 1 fail, 2 usage or data error.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent

# Built-in solver presets: the command, and how to read the status and the
# objective from its output.  Status words are mapped by STATUS_WORDS.
PRESETS = {
    "highs": {
        "cmd": "highs --model_file {mps} --options_file {options}",
        "options": "threads = {threads}\n",
        "status_regex": r"Model\s+status\s*:\s*(.+)",
        "objective_regex": r"Objective value\s*:\s*(\S+)",
    },
    "cuopt": {
        "cmd": "cuopt_cli {mps}",
        "options": None,
        "status_regex": r"(?:Status|status)\s*[:=]\s*([A-Za-z_ ]+)",
        "objective_regex": r"[Oo]bjective(?: value)?\s*[:=]?\s*([-+0-9.eE]+)",
    },
}

# Lower-case status text of a solver -> optimal / infeasible / other.
STATUS_WORDS = {
    "optimal": "optimal",
    "infeasible": "infeasible",
    "primal infeasible": "infeasible",
    "primal_infeasible": "infeasible",
}


def cache_dir() -> Path:
    env = os.environ.get("GTOPT_SOLVER_TESTS_CACHE")
    if env:
        return Path(env)
    xdg = os.environ.get("XDG_CACHE_HOME")
    base = Path(xdg) if xdg else Path.home() / ".cache"
    return base / "gtopt-solver-tests"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fetch(asset: dict, release: str) -> Path:
    """Download (if needed), verify and decompress one asset."""
    root = cache_dir() / release
    root.mkdir(parents=True, exist_ok=True)
    packed = root / asset["name"]
    if not packed.exists() or sha256(packed) != asset["sha256"]:
        print(f"fetching {asset['url']}", flush=True)
        part = packed.with_name(packed.name + ".part")
        with urllib.request.urlopen(asset["url"], timeout=120) as r:
            with part.open("wb") as f:
                shutil.copyfileobj(r, f)
        got = sha256(part)
        if got != asset["sha256"]:
            part.unlink()
            raise SystemExit(
                f"{asset['name']}: SHA-256 {got}, expected {asset['sha256']}"
            )
        part.replace(packed)
    plain = root / asset["decompressed"]["name"]
    if plain.exists() and sha256(plain) == asset["decompressed"]["sha256"]:
        return plain
    cmd = [w.replace("{file}", str(packed)) for w in asset["decompress"]]
    if shutil.which(cmd[0]) is None:
        raise SystemExit(f"{cmd[0]} not found: needed to decompress {asset['name']}")
    part = plain.with_name(plain.name + ".part")
    with part.open("wb") as out:
        subprocess.run(cmd, stdout=out, check=True)
    got = sha256(part)
    if got != asset["decompressed"]["sha256"]:
        part.unlink()
        raise SystemExit(
            f"decompressed {plain.name}: SHA-256 {got}, expected "
            f"{asset['decompressed']['sha256']}"
        )
    part.replace(plain)
    return plain


def classify(status: str) -> str:
    s = status.strip().lower()
    for word, kind in STATUS_WORDS.items():
        if s == word or s.startswith(word):
            return kind
    return "other"


def check(problem: dict, status_text: str | None, objective: float | None) -> list[str]:
    """Return the failures of one run against the manifest."""
    expected = problem["expected_status"]
    got = classify(status_text) if status_text else "other"
    errors = []
    if expected == "infeasible":
        # A solver that cannot prove infeasibility may stop "not optimal"
        # (numerical trouble, limits); claiming optimal (or suboptimal, a
        # solution) is the failure.
        if got == "optimal" or "optimal" in (status_text or "").lower():
            errors.append(f"status {status_text!r} on an infeasible LP")
    elif expected == "optimal":
        if got != "optimal":
            errors.append(f"status {status_text!r}, expected optimal")
        ref = problem["reference"]
        if objective is None:
            errors.append("no objective found in the solver output")
        elif ref.get("objective") is None:
            # MIP with unknown optimum: the claimed optimum must lie between
            # the LP bound and the best known feasible objective
            lo, hi = ref["bounds"]["lower"], ref["bounds"]["upper"]
            tol = ref["rel_tol"]
            print(f"objective {objective!r} vs bounds [{lo!r}, {hi!r}]")
            if objective < lo - tol * abs(lo) or objective > hi + tol * abs(hi):
                errors.append("objective outside [LP bound, best known feasible]")
        else:
            rel = abs(objective - ref["objective"]) / max(1.0, abs(ref["objective"]))
            print(
                f"objective {objective!r} vs reference {ref['objective']!r}: "
                f"relative error {rel:.3g} (tolerance {ref['rel_tol']:g})"
            )
            if rel > ref["rel_tol"]:
                errors.append("objective off the reference")
    return errors


def main() -> int:
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument("problem", nargs="?", help="problem id (see --list)")
    ap.add_argument("--list", action="store_true", help="list the problems and exit")
    ap.add_argument("--manifest", type=Path, default=HERE / "manifest.json")
    ap.add_argument("--solver", choices=sorted(PRESETS), help="built-in preset")
    ap.add_argument(
        "--cmd",
        help="command template; {mps} is the model file, "
        "{threads} the thread count, {options} an options file",
    )
    ap.add_argument("--status-regex", help="regex with one group: the status")
    ap.add_argument("--objective-regex", help="regex with one group: the objective")
    ap.add_argument("--threads", type=int, default=4)
    ap.add_argument(
        "--fetch-only",
        action="store_true",
        help="download and verify the files, print their paths",
    )
    args = ap.parse_args()

    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    problems = {p["id"]: p for p in manifest["problems"]}
    assets = {a["name"]: a for a in manifest["assets"]}
    if args.list or not args.problem:
        for p in manifest["problems"]:
            print(
                f"{p['id']:28s} {p['kind']:4s} expected {p['expected_status']:10s} "
                f"{p['description']}"
            )
        return 0
    if args.problem not in problems:
        print(f"unknown problem {args.problem!r} (--list)", file=sys.stderr)
        return 2
    problem = problems[args.problem]
    mps = fetch(assets[problem["asset"]], manifest["release"]["tag"])
    if args.fetch_only:
        print(mps)
        return 0

    preset = PRESETS.get(args.solver or "", {})
    template = args.cmd or preset.get("cmd")
    if not template:
        print("give --solver or --cmd", file=sys.stderr)
        return 2
    status_re = re.compile(args.status_regex or preset.get("status_regex") or r"$^")
    obj_re = re.compile(args.objective_regex or preset.get("objective_regex") or r"$^")
    options = mps.with_name(f"{args.problem}.{args.solver or 'cmd'}.opts")
    if preset.get("options"):
        options.write_text(
            preset["options"].format(threads=args.threads), encoding="utf-8"
        )
    cmd = [
        w.format(mps=mps, threads=args.threads, options=options)
        for w in shlex.split(template)
    ]
    print("running", shlex.join(cmd), flush=True)
    t0 = time.monotonic()
    run = subprocess.run(cmd, capture_output=True, text=True, check=False)
    wall = time.monotonic() - t0
    out = run.stdout + run.stderr
    sys.stdout.write(out)
    status = None
    objective = None
    for m in status_re.finditer(out):
        status = m.group(1).strip()
    for m in obj_re.finditer(out):
        try:
            objective = float(m.group(1))
        except ValueError:
            pass
    print(
        f"RESULT problem={args.problem} status={status!r} objective={objective!r} "
        f"wall={wall:.1f}s exit={run.returncode}"
    )
    errors = check(problem, status, objective)
    for e in errors:
        print("FAIL:", e)
    print("FAIL" if errors else "PASS")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())

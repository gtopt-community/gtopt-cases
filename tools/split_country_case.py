#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later OR LicenseRef-gtopt-commercial
"""Cut one country out of a multi-country gtopt case.

The input is a gtopt case whose elements carry a country prefix in their
names (``CL_``, ``PE_``, ``BO_``, ...), with countries that are NOT
connected (no interconnector).  The output is the standalone case of one
country: the same simulation (stages, blocks, scenarios, phases,
apertures) and options, only the elements whose name starts with the
prefix, the PAMPL files whose references are all of that country, and
the Parquet inputs reduced to the rows of the kept uids.

Elements without the prefix (the aggregated lines ``agg_*`` of a reduced
network level) are kept when every bus they reference is kept.  Cascade
level system files (``options.cascade_options.level_array[*].system_file``)
are cut the same way and written next to the case.

Usage::

    python split_country_case.py CASE_JSON --prefix PE_ --out OUT_DIR \
        [--input-dir DIR] [--name NAME]

The input directory defaults to ``options.input_directory`` of the case
(relative to the case file).  The output case reads its inputs from its
own directory (``input_directory: "."``).
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
from pathlib import Path

import pyarrow.compute as pc
import pyarrow.parquet as pq

# Parquet directory -> system array whose uids index its rows
CLASS_DIRS = {
    "Battery": "battery_array",
    "Bus": "bus_array",
    "Commitment": "commitment_array",
    "Demand": "demand_array",
    "Flow": "flow_array",
    "FlowRight": "flow_right_array",
    "Fuel": "fuel_array",
    "Generator": "generator_array",
    "GeneratorProfile": "generator_profile_array",
    "Junction": "junction_array",
    "Line": "line_array",
    "Reservoir": "reservoir_array",
    "Turbine": "turbine_array",
    "UserConstraint": "user_constraint_array",
    "Waterway": "waterway_array",
}
# Parquet directories without a uid column, copied unchanged
PLAIN_DIRS = ("BlockHourMap",)
REF_RE = re.compile(r"\b[a-z_]+\(\s*'([^']+)'\s*\)")


def keep_element(elem: object, prefix: str, buses: set) -> bool:
    if not isinstance(elem, dict):
        return False
    name = str(elem.get("name", ""))
    if name.startswith(prefix):
        return True
    ends = [elem[k] for k in ("bus_a", "bus_b", "bus") if k in elem]
    return bool(ends) and all(e in buses for e in ends)


def split_system(system: dict, prefix: str, pampl: dict[str, str]) -> dict:
    buses = set()
    for b in system.get("bus_array", []):
        if str(b.get("name", "")).startswith(prefix):
            buses.update((b["uid"], b["name"]))
    out = {}
    for key, val in system.items():
        if key == "user_constraint_files":
            out[key] = [f for f in val if f in pampl]
        elif isinstance(val, list):
            out[key] = [e for e in val if keep_element(e, prefix, buses)]
        else:
            out[key] = val
    return out


def pampl_files(system: dict, base: Path, prefix: str) -> dict[str, str]:
    """PAMPL file -> text, for the files that reference only ``prefix``."""
    keep = {}
    for f in system.get("user_constraint_files", []):
        text = (base / f).read_text(encoding="utf-8")
        code = "\n".join(line.split("#", 1)[0] for line in text.splitlines())
        refs = set(REF_RE.findall(code))
        if refs and all(r.startswith(prefix) for r in refs):
            keep[f] = text
        elif any(r.startswith(prefix) for r in refs):
            raise SystemExit(f"{f}: mixes {prefix} and other elements")
    return keep


def write_parquet(src: Path, dst: Path, system: dict) -> list[str]:
    log = []
    for sub in sorted(p for p in src.iterdir() if p.is_dir()):
        files = sorted(sub.glob("*.parquet"))
        if not files:
            continue
        if sub.name in PLAIN_DIRS:
            (dst / sub.name).mkdir(parents=True, exist_ok=True)
            for f in files:
                shutil.copy2(f, dst / sub.name / f.name)
            continue
        arr = CLASS_DIRS.get(sub.name)
        if arr is None:
            raise SystemExit(f"unknown input directory {sub}")
        uids = [e["uid"] for e in system.get(arr, [])]
        for f in files:
            table = pq.read_table(f)
            table = table.filter(
                pc.is_in(table["uid"], value_set=pc.cast(uids, table["uid"].type))
            )
            if table.num_rows == 0:
                log.append(f"dropped {sub.name}/{f.name} (no rows of the country)")
                continue
            (dst / sub.name).mkdir(parents=True, exist_ok=True)
            pq.write_table(table, dst / sub.name / f.name, compression="zstd")
    return log


def referenced_names(system: dict) -> set[str]:
    return {
        str(e.get("name"))
        for v in system.values()
        if isinstance(v, list)
        for e in v
        if isinstance(e, dict)
    }


def fix_options(opts: dict, system: dict, prefix: str) -> None:
    opts["input_directory"] = "."
    names = referenced_names(system)
    mo = opts.get("model_options", {})
    if "seepage_mode_reservoirs" in mo:
        res = [r for r in mo["seepage_mode_reservoirs"] if r in names]
        if res:
            mo["seepage_mode_reservoirs"] = res
        else:
            mo.pop("seepage_mode_reservoirs")
            mo.pop("seepage_mode", None)
    if "variable_scales" in opts:
        uids = {
            (cls, e["uid"])
            for cls, arr in (("Reservoir", "reservoir_array"),)
            for e in system.get(arr, [])
        }
        opts["variable_scales"] = [
            v for v in opts["variable_scales"] if (v["class_name"], v["uid"]) in uids
        ]
        if not opts["variable_scales"]:
            opts.pop("variable_scales")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("case", type=Path)
    ap.add_argument("--prefix", required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--input-dir", type=Path, default=None)
    ap.add_argument("--name", default=None, help="output case file stem")
    args = ap.parse_args()

    case_path = args.case.resolve()
    base = case_path.parent
    case = json.loads(case_path.read_text(encoding="utf-8"))
    opts = case.get("options", {})
    src = args.input_dir or Path(opts.get("input_directory", "."))
    src = src if src.is_absolute() else (base / src)
    out = args.out
    out.mkdir(parents=True, exist_ok=True)
    stem = args.name or case_path.stem

    pampl = pampl_files(case["system"], base, args.prefix)
    system = split_system(case["system"], args.prefix, pampl)
    name = system.get("name")
    if name:
        system["name"] = stem
    for f, text in pampl.items():
        (out / Path(f).name).write_text(text, encoding="utf-8")
    system["user_constraint_files"] = [Path(f).name for f in pampl]
    case["system"] = system
    fix_options(opts, system, args.prefix)

    levels = opts.get("cascade_options", {}).get("level_array", [])
    for lvl in levels:
        sf = lvl.get("system_file")
        if not sf:
            continue
        sp = Path(sf) if Path(sf).is_absolute() else base / sf
        lc = json.loads(sp.read_text(encoding="utf-8"))
        lsys = split_system(lc["system"], args.prefix, pampl)
        lsys["user_constraint_files"] = [Path(f).name for f in pampl]
        if lsys.get("name"):
            lsys["name"] = stem
        lc["system"] = lsys
        if "options" in lc:
            fix_options(lc["options"], lsys, args.prefix)
            lc["options"].pop("cascade_options", None)
        target = f"{stem}.{lvl['name']}.json"
        lvl["system_file"] = target
        (out / target).write_text(json.dumps(lc, indent=1) + "\n", encoding="utf-8")

    for f in write_parquet(src, out, system):
        print(f)
    solvers = src / "solvers"
    if solvers.is_dir():
        shutil.copytree(solvers, out / "solvers", dirs_exist_ok=True)
    (out / f"{stem}.json").write_text(
        json.dumps(case, indent=1) + "\n", encoding="utf-8"
    )
    counts = {k: len(v) for k, v in system.items() if isinstance(v, list) and v}
    print(json.dumps({"case": str(out / f"{stem}.json"), "elements": counts}))


if __name__ == "__main__":
    main()

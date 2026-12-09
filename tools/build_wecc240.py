#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later OR LicenseRef-gtopt-commercial
"""Build the WECC 240-bus (2018) gtopt cases from the files in source/.

The source is the PYPOWER case ``wecc240_2018.py`` of eudoxys/wecc240
(MIT licence).  It is read as data, never executed: the ``ppc[...] =
array([...])`` tables are parsed with :mod:`ast` and written as a
MATPOWER ``.m`` case, which gtopt's converters read:

``opf``
    ``pp2gtopt``: one-hour DC OPF of the case as published (2018
    dispatch point, NREL 2018 generator costs by type; the linear cost
    coefficient is kept, the quadratic term dropped by pp2gtopt).
``week``
    ``pp2gtopt --profiles``: the same network and costs over one week of
    hourly bus loads (``source/wecc240_bus_mw_<week>.csv.zst``, MW per
    PSS/E bus, a one-week extract of eudoxys/wecc240
    ``wecc240/data/bus_mw.csv.gz``); 7 daily stages of 24 one-hour blocks.

Usage::

    tools/build_wecc240.py opf --source S -o OUT/x.json
    tools/build_wecc240.py week --source S -o OUT/x.json

Called by ``tools/get_case.py rebuild`` through the case's catalog ``argv``.

Needs the gtopt Python tools (``pp2gtopt`` with the ``matpower`` extra).
"""

from __future__ import annotations

import argparse
import ast
import csv
import subprocess
import sys
import tempfile
from pathlib import Path

CASE_PY = "wecc240_2018.py"
TABLES = ("bus", "gen", "branch", "gencost")


def read_ppc(path: Path) -> dict[str, object]:
    """The ``ppc`` tables of a PYPOWER case file, parsed without running it."""
    ppc: dict[str, object] = {}
    for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
        if not (isinstance(node, ast.Assign) and len(node.targets) == 1):
            continue
        target = node.targets[0]
        if not (
            isinstance(target, ast.Subscript) and isinstance(target.slice, ast.Constant)
        ):
            continue
        value = node.value
        if isinstance(value, ast.Call) and value.args:  # array([...])
            value = value.args[0]
        ppc[str(target.slice.value)] = ast.literal_eval(value)
    return ppc


def fmt(x: object) -> str:
    return repr(x) if isinstance(x, (int, float)) else str(x)


def write_matpower(ppc: dict[str, object], name: str, out: Path) -> Path:
    """MATPOWER version-2 case with the bus/gen/branch/gencost tables.

    The two HVDC ``dcline`` rows of the case (Pacific DC Intertie and
    Intermountain) are not written: pp2gtopt has no DC-line element.
    """
    lines = [
        f"function mpc = {name}",
        f"%{name.upper()}  WECC 240-bus 2018 case (eudoxys/wecc240, MIT licence),",
        "%   written by gtopt-cases benchmarks/wecc/build_wecc240.py",
        "mpc.version = '2';",
        f"mpc.baseMVA = {fmt(ppc['baseMVA'])};",
    ]
    for table in TABLES:
        rows = ppc[table]
        assert isinstance(rows, list)
        lines.append(f"mpc.{table} = [")
        lines += ["\t" + "\t".join(fmt(v) for v in row) + ";" for row in rows]
        lines.append("];")
    path = out / f"{name}.m"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def zstd_to(src: Path, dest: Path) -> None:
    subprocess.run(["zstd", "-q", "-d", "-f", "-o", str(dest), str(src)], check=True)


def to_bus_index(src: Path, mfile: Path, dest: Path) -> None:
    """Profile columns ``load@bus:<n>`` (PSS/E / MATPOWER bus number) ->
    ``load@bus_index:<i>`` (pandapower bus index of that bus).

    pandapower's MATPOWER import leaves the bus names empty, so pp2gtopt
    would read ``<n>`` as a pandapower index (gtopt-dev, pp2gtopt
    profiles); the index is taken here from the bus row order instead,
    and checked against the base kV of each row.
    """
    from pp2gtopt.convert import load_network

    net = load_network(mfile)
    rows = read_ppc_rows(mfile)
    if len(rows) != len(net.bus):
        sys.exit(f"{mfile}: {len(rows)} buses, pandapower has {len(net.bus)}")
    index = {}
    for (number, kv), (idx, vn) in zip(rows, net.bus["vn_kv"].items(), strict=True):
        if abs(kv - float(vn)) > 1e-6:
            sys.exit(f"bus {number}: base kV {kv} vs pandapower {vn}")
        index[number] = int(idx)
    with (
        src.open(newline="", encoding="utf-8") as fi,
        dest.open("w", newline="", encoding="utf-8") as fo,
    ):
        reader, writer = csv.reader(fi), csv.writer(fo)
        header = next(reader)
        out = [header[0]]
        for col in header[1:]:
            kind, _, num = col.partition("@bus:")
            out.append(f"{kind}@bus_index:{index[int(num)]}")
        writer.writerow(out)
        writer.writerows(reader)


def read_ppc_rows(mfile: Path) -> list[tuple[int, float]]:
    """(bus number, base kV) of each ``mpc.bus`` row of ``mfile``."""
    rows, inside = [], False
    for line in mfile.read_text(encoding="utf-8").splitlines():
        if line.startswith("mpc.bus = ["):
            inside = True
        elif inside and line.startswith("];"):
            break
        elif inside:
            v = line.strip().rstrip(";").split("\t")
            rows.append((int(float(v[0])), float(v[9])))
    return rows


def run(*argv: str | Path) -> None:
    print("+ " + " ".join(map(str, argv)), flush=True)
    subprocess.run([str(a) for a in argv], check=True)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("variant", choices=("opf", "week"))
    ap.add_argument("--source", type=Path, required=True, help="the case's source/")
    ap.add_argument("-o", "--out-json", type=Path, required=True)
    args = ap.parse_args(argv)
    out = args.out_json.resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    name = out.name.removesuffix(".json")
    with tempfile.TemporaryDirectory(prefix="wecc240-") as tmp:
        work = Path(tmp)
        mfile = write_matpower(read_ppc(args.source / CASE_PY), name, work)
        if args.variant == "opf":
            run(
                "pp2gtopt",
                "-f",
                mfile,
                "-o",
                out,
                "--solver",
                "monolithic",
                "--no-check",
            )
        elif args.variant == "week":
            prof = sorted(args.source.glob("wecc240_bus_mw_*.csv.zst"))
            if len(prof) != 1:
                sys.exit(f"expected one wecc240_bus_mw_*.csv.zst in {args.source}")
            csv_path = work / prof[0].name.removesuffix(".zst")
            zstd_to(prof[0], work / "bus.csv")
            to_bus_index(work / "bus.csv", mfile, csv_path)
            run(
                "pp2gtopt",
                "-f",
                mfile,
                "-o",
                out,
                "--profiles",
                csv_path,
                "--hours",
                "0:168",
                "--stage-hours",
                "24",
                "--no-check",
            )
    return 0


if __name__ == "__main__":
    sys.exit(main())

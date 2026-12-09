#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later OR LicenseRef-gtopt-commercial
"""Run a gtopt ``cases/<name>/make_case.py`` builder on the files in source/.

Some benchmark cases are built by the case builders of the gtopt
repository (``cases/ac_check_rts_gmlc``, ``cases/sced_rts_gmlc``,
``cases/ac_check_matpower``), which download their inputs into a cache
directory under fixed names.  This script fills such a cache from the
case's own ``source/`` (upstream relative paths, ``.csv.zst`` / ``.xz``
compressed), so the builder never goes to the network, runs it and
leaves the planning JSON (plus side inputs) in the output directory.

    tools/stage_make_case.py rts_dispatch --source S --gtopt-src G \
        --out-json OUT/rts_gmlc_w01.json --days 7 --start-day 1
    tools/stage_make_case.py rts_uc --source S --gtopt-src G \
        --out-json OUT/rts_gmlc_uc_d195.json --day 195
    tools/stage_make_case.py activsg --source S --gtopt-src G \
        --out-json OUT/activsg2000_w01.json --case case_ACTIVSg2000 --days 7

Called by ``tools/get_case.py rebuild <case>`` through the ``argv`` of the
case's catalog entry.  Standard library only, plus the ``zstd`` command
(or Python >= 3.14 ``compression.zstd``).
"""

from __future__ import annotations

import argparse
import csv
import datetime
import lzma
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

RTS = "RTS_Data/"
#: cache name the gtopt builders read -> path below source/ (RTS-GMLC layout)
RTS_FILES = {
    "bus.csv": RTS + "SourceData/bus.csv",
    "branch.csv": RTS + "SourceData/branch.csv",
    "gen.csv": RTS + "SourceData/gen.csv",
    "load.csv": RTS + "timeseries_data_files/Load/DAY_AHEAD_regional_Load.csv",
    "pv.csv": RTS + "timeseries_data_files/PV/DAY_AHEAD_pv.csv",
    "rtpv.csv": RTS + "timeseries_data_files/RTPV/DAY_AHEAD_rtpv.csv",
    "wind.csv": RTS + "timeseries_data_files/WIND/DAY_AHEAD_wind.csv",
    "hydro.csv": RTS + "timeseries_data_files/Hydro/DAY_AHEAD_hydro.csv",
}
RTS_RT_FILES = {
    "rt_load.csv": RTS + "timeseries_data_files/Load/REAL_TIME_regional_Load.csv",
    "rt_pv.csv": RTS + "timeseries_data_files/PV/REAL_TIME_pv.csv",
    "rt_rtpv.csv": RTS + "timeseries_data_files/RTPV/REAL_TIME_rtpv.csv",
    "rt_wind.csv": RTS + "timeseries_data_files/WIND/REAL_TIME_wind.csv",
}


def zstd_decompress(src: Path, dest: Path) -> None:
    """``src`` (.zst) decompressed into ``dest``."""
    try:
        from compression import zstd  # type: ignore[import-not-found]
    except ImportError:
        if shutil.which("zstd") is None:
            sys.exit("needs the zstd command (or Python >= 3.14)")
        subprocess.run(
            ["zstd", "-q", "-d", "-f", "-o", str(dest), str(src)], check=True
        )
        return
    with zstd.open(src, "rb") as fi, dest.open("wb") as fo:
        shutil.copyfileobj(fi, fo)


def stage_file(source: Path, rel: str, dest: Path, required: bool = True) -> bool:
    """``source/<rel>`` (plain, ``.zst`` or ``.xz``) as plain ``dest``."""
    for suffix in ("", ".zst", ".xz"):
        path = source / (rel + suffix)
        if not path.is_file():
            continue
        if suffix == ".zst":
            zstd_decompress(path, dest)
        elif suffix == ".xz":
            with lzma.open(path, "rb") as fi, dest.open("wb") as fo:
                shutil.copyfileobj(fi, fo)
        else:
            shutil.copyfile(path, dest)
        return True
    if required:
        sys.exit(f"{source / rel}[.zst|.xz]: not found")
    return False


def stage_rts(
    source: Path, cache: Path, files: dict[str, str], *, only: set[str]
) -> None:
    """RTS-GMLC tables into ``cache``; tables outside ``only`` that the
    builder reads but does not use are written as empty files."""
    cache.mkdir(parents=True, exist_ok=True)
    for name, rel in files.items():
        if name in only:
            stage_file(source, rel, cache / name)
            if "DAY_AHEAD" in rel:
                pad_hourly_year(cache / name)
        else:
            (cache / name).write_text("", encoding="utf-8")


def pad_hourly_year(path: Path, year: int = 2020) -> None:
    """Rewrite an hourly ``Year,Month,Day,Period,...`` table that holds an
    extract (some days only) as the full ``year``, missing hours as 0.

    The gtopt RTS builders pick their days by row offset (row
    ``(day - 1) * 24`` is the first hour of ``day``); source/ keeps only
    the days a case uses, so the rows are put back at their offset.  The
    filler hours are never read by the builder.
    """
    with path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    if not rows:
        return
    header, body = rows[0], rows[1:]
    days = 366 if year % 4 == 0 else 365
    if len(body) == days * 24:
        return
    have = {(int(r[1]), int(r[2]), int(r[3])): r for r in body}
    zeros = ["0"] * (len(header) - 4)
    out = [header]
    first = datetime.date(year, 1, 1)
    for d in range(days):
        date = first + datetime.timedelta(days=d)
        for h in range(1, 25):
            key = (date.month, date.day, h)
            out.append(
                have.get(key)
                or [str(year), str(date.month), str(date.day), str(h), *zeros]
            )
    with path.open("w", newline="", encoding="utf-8") as f:
        csv.writer(f, lineterminator="\n").writerows(out)


def run(*argv: str | Path) -> None:
    print("+ " + " ".join(map(str, argv)), flush=True)
    subprocess.run([str(a) for a in argv], check=True)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("recipe", choices=("rts_dispatch", "rts_uc", "activsg"))
    ap.add_argument("--source", type=Path, required=True, help="the case's source/")
    ap.add_argument("--gtopt-src", type=Path, required=True, help="gtopt checkout")
    ap.add_argument("--out-json", type=Path, required=True)
    ap.add_argument("--days", type=int, default=7)
    ap.add_argument("--start-day", type=int, default=1)
    ap.add_argument("--day", type=int, default=195, help="rts_uc: day of 2020")
    ap.add_argument("--case", default="case_ACTIVSg2000", help="activsg: MATPOWER name")
    args = ap.parse_args(argv)
    cases = args.gtopt_src.resolve() / "cases"
    out = args.out_json.resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    py = sys.executable
    with tempfile.TemporaryDirectory(prefix="stage-make-case-") as tmp:
        cache = Path(tmp) / "cache"
        if args.recipe == "rts_dispatch":
            stage_rts(args.source, cache, RTS_FILES, only=set(RTS_FILES))
            run(
                py,
                cases / "ac_check_rts_gmlc" / "make_case.py",
                "--days",
                str(args.days),
                "--start-day",
                str(args.start_day),
                "--cache",
                cache,
                "--out",
                out,
            )
        elif args.recipe == "rts_uc":
            stage_rts(
                args.source,
                cache,
                RTS_FILES | RTS_RT_FILES,
                only=set(RTS_FILES) | set(RTS_RT_FILES),
            )
            work = Path(tmp) / "out"
            run(
                py,
                cases / "sced_rts_gmlc" / "make_case.py",
                "--day",
                str(args.day),
                "--cache",
                cache,
                "--out-dir",
                work,
            )
            shutil.move(work / "sced_rts_gmlc.json", out)
            snap = out.parent / "snapshots_5min.csv.zst"
            run("zstd", "-q", "-19", "-f", "-o", snap, work / "snapshots_5min.csv")
        else:
            stage_rts(args.source, cache, RTS_FILES, only={"load.csv"})
            mp = Path(tmp) / "matpower"
            mp.mkdir()
            stage_file(args.source, f"{args.case}.m", mp / f"{args.case}.m")
            run(
                py,
                cases / "ac_check_matpower" / "make_case.py",
                "--case",
                args.case,
                "--days",
                str(args.days),
                "--start-day",
                str(args.start_day),
                "--cache",
                mp,
                "--rts-cache",
                cache,
                "--out",
                out,
            )
    return 0


if __name__ == "__main__":
    sys.exit(main())

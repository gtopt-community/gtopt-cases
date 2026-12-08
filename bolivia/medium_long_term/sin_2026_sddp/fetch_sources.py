#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later OR LicenseRef-gtopt-commercial
"""Download the public source files of this case and check their sha256.

The CNDC data are of public access and may be reproduced citing the
source (https://www.cndc.bo/); to keep the repository small the CNDC and
Bolivian government files are not vendored.  This script fetches them from
the publishers' sites into a directory OUTSIDE the repository, using
``source_manifest.json``.

Usage::

    python3 fetch_sources.py OUT_DIR [--only SUBSTRING] [--no-daily]

``--no-daily`` skips the 2025 daily dispatch files (about 700 files);
``--only`` keeps the entries whose path contains SUBSTRING.  Files whose
content changed since the manifest was written are reported (the
publisher may have revised them) and kept under ``<name>.new``.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
UA = "gtopt-cases-fetch/1 (+https://github.com/gtopt-community/gtopt-cases)"


def fetch(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=120) as resp:
        return resp.read()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("out", type=Path)
    ap.add_argument("--only", default=None)
    ap.add_argument("--no-daily", action="store_true")
    args = ap.parse_args()

    man = json.loads((HERE / "source_manifest.json").read_text(encoding="utf-8"))
    entries = list(man["files"]) + [
        e for e in man["other_sources"]["files"] if e.get("file")
    ]
    bad = 0
    for e in entries:
        rel = e["file"]
        if args.no_daily and "/diaria/" in rel:
            continue
        if args.only and args.only not in rel:
            continue
        dst = args.out / rel
        if (
            dst.is_file()
            and hashlib.sha256(dst.read_bytes()).hexdigest() == e["sha256"]
        ):
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        try:
            data = fetch(e["url"])
        except OSError as err:
            print(f"FAILED {e['url']}: {err}", file=sys.stderr)
            bad += 1
            continue
        if hashlib.sha256(data).hexdigest() != e["sha256"]:
            print(f"CHANGED {rel} (sha256 differs from the manifest)", file=sys.stderr)
            dst = dst.with_name(dst.name + ".new")
            bad += 1
        dst.write_bytes(data)
        print(f"ok {rel}")
        time.sleep(0.5)  # be gentle with the publisher's server
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

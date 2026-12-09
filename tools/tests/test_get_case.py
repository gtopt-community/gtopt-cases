# SPDX-License-Identifier: AGPL-3.0-or-later OR LicenseRef-gtopt-commercial
"""Tests of ``tools/get_case.py fetch``: which ``source.files`` entries it
downloads, and the not-redistributed cases whose catalog entries only
reference the publisher's files (no sha256), e.g. ``cndc_sin_2025``.

Run from the repository root: ``python3 -m pytest -q tools/tests``.
No network: downloads use ``file://`` URLs or are recorded by a stub.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import lzma
import shutil
import subprocess
from pathlib import Path
from typing import Any

import pytest

TOOLS = Path(__file__).resolve().parent.parent
REAL_REPO = TOOLS.parent


def load_get_case() -> Any:
    spec = importlib.util.spec_from_file_location("get_case", TOOLS / "get_case.py")
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture
def gc(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Any:
    """get_case with REPO and CACHE in tmp_path; convert() is recorded."""
    mod = load_get_case()
    monkeypatch.setattr(mod, "REPO", tmp_path / "repo")
    monkeypatch.setattr(mod, "CACHE", tmp_path / "cache")
    mod.converted = []

    def fake_convert(entry: dict[str, Any], args: argparse.Namespace) -> Path:
        mod.converted.append((entry["id"], args.source))
        return tmp_path / "case.json"

    monkeypatch.setattr(mod, "convert", fake_convert)
    return mod


def write_catalog(gc: Any, *cases: dict[str, Any]) -> None:
    gc.REPO.mkdir(parents=True, exist_ok=True)
    (gc.REPO / "catalog.json").write_text(json.dumps({"cases": list(cases)}))


def case(cid: str, files: list[dict[str, Any]], **source: Any) -> dict[str, Any]:
    return {
        "id": cid,
        "path": cid,
        "converter": {"tool": "dummy2gtopt", "flags": []},
        "source": {"redistributed": False, "files": files, **source},
    }


def fetch_args(name: str, source: str | None = None) -> argparse.Namespace:
    return argparse.Namespace(case=name, source=source, out=None)


def test_file_kind() -> None:
    gc = load_get_case()
    assert gc.file_kind({"archive": "a.zip", "url": "u", "sha256": "x"}) == "archive"
    assert gc.file_kind({"manifest": "m.sha256", "base_url": "u"}) == "manifest"
    assert gc.file_kind({"url": "u", "path": "p", "sha256": "x"}) == "download"
    # cndc_sin_2025: a repo-local manifest, the url is an index page
    assert gc.file_kind({"url": "u", "path": "source_manifest.json"}) == "reference"
    # upme_2015_uninodal: no url at all
    assert gc.file_kind({"path": "source_manifest.json", "note": "n"}) == "reference"


@pytest.mark.parametrize(
    "files",
    [
        [{"path": "source_manifest.json", "url": "https://example.org/", "note": "n"}],
        [{"path": "source_manifest.json", "note": "n"}],
    ],
    ids=["reference_with_url", "reference_without_url"],
)
def test_fetch_reference_only_exits_cleanly(
    gc: Any, monkeypatch: pytest.MonkeyPatch, files: list[dict[str, Any]]
) -> None:
    """The KeyError 'sha256' of ``fetch cndc_sin_2025``: now a clear exit,
    no download attempted, no conversion."""
    write_catalog(gc, case("xx/app/ref_case", files, redistribution_note="Not here."))

    def no_download(*_a: Any) -> None:
        raise AssertionError("a reference must never be downloaded")

    monkeypatch.setattr(gc, "download", no_download)
    with pytest.raises(SystemExit) as exc:
        gc.cmd_fetch(fetch_args("ref_case"))
    msg = str(exc.value)
    assert "no file that fetch can download" in msg
    assert "Not here." in msg
    assert "--source" in msg
    assert gc.converted == []


def test_fetch_reference_with_source_converts(gc: Any, tmp_path: Path) -> None:
    files = [{"path": "source_manifest.json", "note": "n"}]
    write_catalog(gc, case("xx/app/ref_case", files))
    src = str(tmp_path / "publisher_files")
    gc.cmd_fetch(fetch_args("ref_case", source=src))
    assert gc.converted == [("xx/app/ref_case", src)]


def test_fetch_download_verified(gc: Any, tmp_path: Path) -> None:
    """Normal case: url + path + sha256 is downloaded and checked."""
    payload = b"bus,pmax\n1,10\n"
    remote = tmp_path / "remote.csv"
    remote.write_bytes(payload)
    files = [
        {
            "url": remote.as_uri(),
            "path": "source/data.csv",
            "sha256": hashlib.sha256(payload).hexdigest(),
        },
        {"path": "source_manifest.json", "note": "reference next to a download"},
    ]
    write_catalog(gc, case("xx/app/dl_case", files))
    gc.cmd_fetch(fetch_args("dl_case"))
    assert (gc.REPO / "xx/app/dl_case/source/data.csv").read_bytes() == payload
    assert gc.converted == [("xx/app/dl_case", None)]


def test_fetch_download_bad_sha256(gc: Any, tmp_path: Path) -> None:
    remote = tmp_path / "remote.csv"
    remote.write_bytes(b"tampered")
    files = [{"url": remote.as_uri(), "path": "source/data.csv", "sha256": "0" * 64}]
    write_catalog(gc, case("xx/app/dl_case", files))
    with pytest.raises(SystemExit, match="sha256 differs"):
        gc.cmd_fetch(fetch_args("dl_case"))
    assert gc.converted == []


def test_fetch_manifest(gc: Any, monkeypatch: pytest.MonkeyPatch) -> None:
    cid = "xx/app/man_case"
    files = [{"manifest": "files.sha256", "base_url": "https://example.org/r"}]
    write_catalog(gc, case(cid, files))
    case_dir = gc.REPO / cid
    case_dir.mkdir(parents=True)
    (case_dir / "files.sha256").write_text(f"{'a' * 64}  dir/one.csv\n")
    got: list[tuple[str, Path, str]] = []
    monkeypatch.setattr(gc, "download", lambda u, d, s: got.append((u, d, s)))
    gc.cmd_fetch(fetch_args("man_case"))
    assert got == [
        ("https://example.org/r/dir/one.csv", case_dir / "source/dir/one.csv", "a" * 64)
    ]
    assert gc.converted == [(cid, None)]


def test_real_catalog_entries_classify(monkeypatch: pytest.MonkeyPatch) -> None:
    """Every not-redistributed case of the real catalog: fetch_files never
    raises KeyError, downloads always carry a sha256, and a case that has
    nothing to download is reported, not crashed on."""
    gc = load_get_case()
    catalog = json.loads((REAL_REPO / "catalog.json").read_text(encoding="utf-8"))
    calls: list[str] = []
    monkeypatch.setattr(gc, "download", lambda _u, _d, s: calls.append(s))
    monkeypatch.setattr(Path, "read_text", lambda *_a, **_k: "")  # manifests
    for entry in catalog["cases"]:
        if entry["source"].get("redistributed", True):
            continue
        for f in entry["source"]["files"]:
            kind = gc.file_kind(f)
            assert kind in {"archive", "manifest", "download", "reference"}
            if kind == "download":
                assert len(f["sha256"]) == 64
        gc.fetch_files(entry)
    assert all(len(s) == 64 for s in calls)


@pytest.mark.skipif(shutil.which("zstd") is None, reason="needs the zstd command")
def test_postprocess_json_zst(tmp_path: Path) -> None:
    """A case_json named ``*.json.zst`` is written zstd-compressed, no plain copy."""
    mod = load_get_case()
    raw, dest = tmp_path / "raw", tmp_path / "case"
    raw.mkdir()
    (raw / "big.json").write_text(json.dumps({"system": {"name": "big"}}))
    out = mod.postprocess(raw, dest, "big.json.zst", None, [])
    assert out == dest / "big.json.zst"
    assert not (dest / "big.json").exists()
    plain = subprocess.run(
        ["zstd", "-dc", str(out)], check=True, capture_output=True
    ).stdout
    assert json.loads(plain) == {"system": {"name": "big"}}


def test_stage_make_case_stages_rts_and_matpower(tmp_path: Path) -> None:
    """stage_make_case fills the builder cache from source/ (.zst / .xz /
    plain) and writes the unused RTS tables empty."""
    spec = importlib.util.spec_from_file_location(
        "stage_make_case", TOOLS / "stage_make_case.py"
    )
    assert spec is not None and spec.loader is not None
    smc = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(smc)
    src = tmp_path / "source"
    load = src / smc.RTS_FILES["load.csv"]
    load.parent.mkdir(parents=True)
    load.write_text("Year,Month,Day,Period,1\n")
    (src / "case_X.m.xz").write_bytes(lzma.compress(b"mpc"))
    cache = tmp_path / "cache"
    smc.stage_rts(src, cache, smc.RTS_FILES, only={"load.csv"})
    assert (cache / "load.csv").read_text().startswith("Year")
    assert (cache / "bus.csv").read_text() == ""
    assert smc.stage_file(src, "case_X.m", tmp_path / "case_X.m")
    assert (tmp_path / "case_X.m").read_bytes() == b"mpc"
    with pytest.raises(SystemExit, match="not found"):
        smc.stage_file(src, "missing.csv", tmp_path / "m.csv")

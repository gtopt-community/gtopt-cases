# ieee24_tep_corridors — IEEE RTS-79 24-bus transmission expansion with seven new corridors

> [!WARNING]
> **Provided AS IS — not validated by the data authors.**  This case is
> built with gtopt's own conversion tools and checked only as far as the
> gtopt authors can; it has **not** been validated by the data authors,
> by the system operators named below or by any utility, and comes
> **with no warranty**.  It is not a model of today's grid and must
> **never** be used as a reference for operational or financial analysis.
> All rights to the original data belong to their authors.  See
> [DISCLAIMER.md](../../../DISCLAIMER.md).

**Represents:** nothing: a **generic test system**.  The IEEE Reliability Test System (RTS-79) was built by the IEEE Reliability Test System Task Force as a generic system (IEEE Trans. PAS-98(6), 1979) and represents no region; it is listed in the [USA section](../../../usa/README.md) among the generic US-origin systems.


Transmission expansion (MIP) on the IEEE RTS 24-bus network with seven
**new corridors** (candidate lines with no installed capacity), the new
rights-of-way of the RTS transmission-expansion literature: 1-8, 2-8,
6-7, 13-14, 14-23, 16-23 and 19-23 (two 150 MW modules each, 20,000
USD/MW-year, whole modules).  Loads are scaled to 35 % and the existing
line ratings to 30 % so that the network binds; one block of one hour,
DC OPF; `model_options.candidate_line_kvl_disjunctive = true` (an
unbuilt corridor does not tie the angles of its end buses).

| Field | Value |
|---|---|
| Case id | `benchmarks/ieee/ieee24_tep_corridors` |
| In this repository | **recipe only**: README and catalog entry; `tools/get_case.py fetch ieee24_tep_corridors` downloads the pinned file, checks its sha256 and builds the git-ignored `case/` |

## Source and licence

| | |
|---|---|
| Case | hand-built gtopt case `cases/ieee_24b_tep/ieee_24b_tep.json` of the gtopt repository, commit `ba9426d3571679c38bdc03af4511a291559467ff` (AGPL-3.0-or-later OR LicenseRef-gtopt-commercial); downloaded, not redistributed here |
| Network data | IEEE RTS-79 as distributed by pandapower (`pandapower.networks.case24_ieee_rts`) |

Cite the IEEE RTS: IEEE RTS Task Force, "IEEE Reliability Test System," *IEEE Trans. PAS* 98(6), 1979, pp. 2047-2054, doi: [10.1109/TPAS.1979.319398](https://doi.org/10.1109/TPAS.1979.319398).

## Get and build the case

```bash
pip install -e <gtopt checkout>/scripts     # the gtopt converters
tools/get_case.py fetch ieee24_tep_corridors
# in effect: download ieee_24b_tep.json (pinned commit, sha256 checked) -> case/ieee_24b_tep.json
```

## How to run

Results are never written into this repository: run from an output
directory outside it (here `~/gtopt-cases-out/<case id>`).

```bash
ulimit -c unlimited
REPO=$(git rev-parse --show-toplevel)      # this checkout
C=$REPO/benchmarks/ieee/ieee24_tep_corridors/case
OUT=~/gtopt-cases-out/benchmarks/ieee/ieee24_tep_corridors
mkdir -p "$OUT/output" && cd "$OUT/output"
gtopt "$C/ieee_24b_tep.json" --set input_directory="$C" -d . --solver highs
```

- Solver: any LP/MIP solver plugin works (`gtopt --solvers` lists
  them); HiGHS is the open-source reference used to check the case.
- Checked: smoke-solved with HiGHS 1.16.1 (gtopt 1.4.0).  No results are published here.

## Limitations

- A demonstration of candidate-line Kirchhoff modelling, not a planning
  study: loads and ratings are scaled to make the network bind.

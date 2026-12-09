# pjm2017_example1_fast_start — PJM 2017 fast-start pricing, Example 1 (`pricing_mode = fast_start`)

> [!WARNING]
> **Provided AS IS — not validated by the data authors.**  This case is
> built with gtopt's own conversion tools and checked only as far as the
> gtopt authors can; it has **not** been validated by the data authors,
> by the system operators named below or by any utility, and comes
> **with no warranty**.  It is not a model of today's grid and must
> **never** be used as a reference for operational or financial analysis.
> All rights to the original data belong to their authors.  See
> [DISCLAIMER.md](../../../DISCLAIMER.md).

**Represents:** an **illustrative 3-bus example published by PJM**
([PJM Interconnection](https://www.pjm.com), the regional transmission
organization of 13 eastern US states and the District of Columbia) to
explain fast-start pricing; it is **not a model of the PJM network**.
Part of the [USA section](../../README.md).


PJM's three-bus integer-relaxation example: a triangle of buses with
every reactance 0.1 p.u., line 1-3 limited to 50 MW, load 600 MW at bus
1 and 100 MW at bus 3; two flexible units (quadratic cost, as a secant
piecewise-linear cost on a 5 MW grid) and two block-loaded 100 MW units
with a start-up cost.  A mixed-integer problem, priced with gtopt
`pricing_mode = "fast_start"` (PJM's pricing run with integer relaxation of the fast-start units).  PJM's published prices are in its
Tables 3 and 4 (see the document).

| Field | Value |
|---|---|
| Case id | `usa/unit_commitment/pjm2017_example1_fast_start` |
| In this repository | **recipe only**: README and catalog entry; `tools/get_case.py fetch pjm2017_example1_fast_start` downloads the pinned file, checks its sha256 and builds the git-ignored `case/` |

## Source and licence

| | |
|---|---|
| Case | hand-built gtopt case `cases/uc_pricing_lit_pjm1_fast_start/uc_pricing_lit_pjm1_fast_start.json` of the gtopt repository, commit `9708b66a019d01b7044451bc927efe6d6d355963` (AGPL-3.0-or-later OR LicenseRef-gtopt-commercial); downloaded, not redistributed here |
| Data | PJM Interconnection, "Proposed Enhancements to Energy Price Formation", 15 November 2017, Appendix B "Integer Relaxation Model and Examples", Example 1 (Figure 10, Tables 2-4), the proposal behind FERC docket EL18-34; announcement: <https://insidelines.pjm.com/pjm-proposes-enhancements-to-electric-energy-price-formation/> |

Cite the PJM document above.  Pricing analysis: `gtopt_pricing_uplift <output dir> --planning <case json>` (gtopt tools).

## Get and build the case

```bash
pip install -e <gtopt checkout>/scripts     # the gtopt converters
tools/get_case.py fetch pjm2017_example1_fast_start
# in effect: download uc_pricing_lit_pjm1_fast_start.json (pinned commit, sha256 checked) -> case/uc_pricing_lit_pjm1_fast_start.json
```

## How to run

Results are never written into this repository: run from an output
directory outside it (here `~/gtopt-cases-out/<case id>`).

```bash
ulimit -c unlimited
REPO=$(git rev-parse --show-toplevel)      # this checkout
C=$REPO/usa/unit_commitment/pjm2017_example1_fast_start/case
OUT=~/gtopt-cases-out/usa/unit_commitment/pjm2017_example1_fast_start
mkdir -p "$OUT/output" && cd "$OUT/output"
gtopt "$C/uc_pricing_lit_pjm1_fast_start.json" --set input_directory="$C" -d . --solver highs
```

- Solver: any LP/MIP solver plugin works (`gtopt --solvers` lists
  them); HiGHS is the open-source reference used to check the case.
- Checked: smoke-solved with HiGHS 1.16.1 (gtopt 1.4.0).  No results are published here.

## Limitations

- A teaching example: three buses, four units, one hour.
- gtopt has no quadratic cost: the flexible units use a secant
  piecewise-linear cost exact at the published operating points.

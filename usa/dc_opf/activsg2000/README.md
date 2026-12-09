# activsg2000 — Texas A&M synthetic grid `case_ACTIVSg2000` (DC OPF)

> [!WARNING]
> **Provided AS IS — not validated by the data authors.**  This case is
> built with gtopt's own conversion tools and checked only as far as the
> gtopt authors can; it has **not** been validated by the data authors,
> by the system operators named below or by any utility, and comes
> **with no warranty**.  It is not a model of today's grid and must
> **never** be used as a reference for operational or financial analysis.
> All rights to the original data belong to their authors.  See
> [DISCLAIMER.md](../../../DISCLAIMER.md).

**Represents:** synthetic, representative of Texas ([ERCOT](https://www.ercot.com)), **not the
real network**.  The file header states it is "entirely synthetic ...
geographically situated in the US state of Texas", designed to be
"statistically similar to actual transmission system models but without
modeling any actual lines", and that it "does not represent the actual
grid ... and contains no CEII".  Part of the [USA section](../../README.md).

The Texas A&M ACTIVSg synthetic grid `case_ACTIVSg2000` (500, 230, 161 and 115 kV network over the Texas footprint) as distributed with
MATPOWER 8.1, converted to a gtopt **single-hour DC optimal power flow**:
DC power flow (Kirchhoff) constraints, the branch ratings of the source
and the linear coefficient of each MATPOWER generator cost.

| Field | Value |
|---|---|
| Case id | `usa/dc_opf/activsg2000` |
| Represents | Synthetic grid, representative of the US state of Texas (the ERCOT footprint, https://www.ercot.com), not the real network: 'entirely synthetic 2000 bus case, geographically situated in the US state of Texas ... statistically similar to actual transmission system models but without modeling any actual lines' (file header) |
| Network | 2,000 buses, 3,206 lines/branches |
| Units | 432 generators |
| Demands | 1,125 |
| Time | 1 block(s) of 1 h, 1 stage(s), 1 scenario |
| Method / profile | monolithic LP, no profile (self-contained JSON) |
| Source | [`source/case_ACTIVSg2000.m.xz`](source/case_ACTIVSg2000.m.xz) (MATPOWER 8.1) |
| Converter | `pp2gtopt` (gtopt master, December 2026; revision in `catalog.json`) |

## Source and licence

| | |
|---|---|
| Authors | A. B. Birchfield, T. Xu, K. M. Gegner, K. S. Shetye, T. J. Overbye, Texas A&M University (US ARPA-E GRID DATA project) |
| Exact file | [`data/case_ACTIVSg2000.m`](https://github.com/MATPOWER/matpower/blob/1a828c7af590714499284e36ee9c81273388c594/data/case_ACTIVSg2000.m), MATPOWER tag `8.1`, commit `1a828c7af590714499284e36ee9c81273388c594` (byte-identical in MATPOWER 8.0) |
| sha256 (`.m.xz`) | `415a4efe3934fc9dfcd729c59ee94c95f91b36ce92912b6cef5174bbf6a73900` |
| Licence | **CC BY 4.0**, stated in the file header: "Copyright (c) 2017-2018 by A.B. Birchfield, T. Xu, K.M. Gegner, K.S. Shetye, and T.J. Overbye. Licensed under the Creative Commons Attribution 4.0 International license".  (MATPOWER's own BSD licence does not cover its case files; this file carries its own licence.)  Text: [`LICENSES/CC-BY-4.0.txt`](../../../LICENSES/CC-BY-4.0.txt) |
| More formats | <https://electricgrids.engr.tamu.edu> |

**Citation** (requested in the file header):
A. B. Birchfield, T. Xu, K. M. Gegner, K. S. Shetye and T. J. Overbye,
"Grid Structural Characteristics as Validation Criteria for Synthetic
Networks," *IEEE Transactions on Power Systems*, vol. 32, no. 4,
pp. 3258-3265, July 2017,
doi: [10.1109/TPWRS.2016.2616385](https://doi.org/10.1109/TPWRS.2016.2616385).
Please also cite MATPOWER (R. D. Zimmerman et al., IEEE TPWRS 26(1), 2011,
doi: [10.1109/TPWRS.2010.2051168](https://doi.org/10.1109/TPWRS.2010.2051168)).

Changes: `source/` is the MATPOWER file unmodified except xz compression;
`case/` is the pp2gtopt conversion (DC approximation, quadratic cost terms
dropped, out-of-service elements skipped).

## How to run

Results are never written into this repository: run from an output
directory outside it (here `~/gtopt-cases-out/<case id>`).

```bash
ulimit -c unlimited
REPO=$(git rev-parse --show-toplevel)      # this checkout
C=$REPO/usa/dc_opf/activsg2000/case
OUT=~/gtopt-cases-out/usa/dc_opf/activsg2000
mkdir -p "$OUT/output" && cd "$OUT/output"
gtopt "$C/activsg2000.json.zst" --set input_directory="$C" -d . --solver highs
```

- Solver: any LP solver plugin works (`gtopt --solvers` lists
  them); HiGHS is the open-source reference used to check the case.
- Checked: smoke-solved with HiGHS 1.16.1 (gtopt 1.4.0).  No results are published here.
- Expected resources: single-hour DC OPF, 2,000 buses; seconds, < 1 GB RAM.

### Rebuild `case/` from `source/`

```bash
tools/get_case.py rebuild activsg2000
# in effect: xz -dk source/case_ACTIVSg2000.m.xz
#            pp2gtopt -f source/case_ACTIVSg2000.m -o case/activsg2000.json --solver monolithic --no-check
#            zstd -19 --rm case/activsg2000.json      # kept as .json.zst (gtopt reads it directly)
```

## Limitations

- **Single snapshot** (one hour): no load or renewable time series, no
  unit-commitment data.
- DC (lossless) approximation of an AC power-flow case.
- Generator costs are the linear MATPOWER coefficients of a synthetic
  case, not market data.
- The AC-check variant (gtopt `cases/ac_check_matpower`) is held back
  until a gtopt builder fix (reference-bus unit and static generators)
  is released.

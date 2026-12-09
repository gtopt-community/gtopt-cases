# wecc179 — WECC 179-bus reduced model (DC OPF, one hour)

> [!WARNING]
> **Provided AS IS — not validated by the data authors.**  This case is
> built with gtopt's own conversion tools and checked only as far as the
> gtopt authors can; it has **not** been validated by the data authors,
> by the system operators named below or by any utility, and comes
> **with no warranty**.  It is not a model of today's grid and must
> **never** be used as a reference for operational or financial analysis.
> All rights to the original data belong to their authors.  See
> [DISCLAIMER.md](../../../DISCLAIMER.md).

**Represents:** a **reduced dynamic-study equivalent of the Western Interconnection**
([WECC](https://www.wecc.org)), **not the real network**: 179 buses and 29
machines, "originally reported in an EPRI DC multi-infeed study (EPRI
TR-104586, 1994)", whose "generator inertia data were built with
reference to the WECC system and may not match the real system", per the
IEEE PES test cases library of power system sustained oscillations
(<https://web.eecs.utk.edu/~kaisun/Oscillation/>).  The copy used is the
one distributed with ANDES, marked "CURENT WECC 179-BUS 263-BRANCH SYSTEM
(MODIFIED)".  Part of the [USA section](../../README.md).


The power-flow data of the WECC 179-bus system as a gtopt **single-hour
DC optimal power flow** (`psse2gtopt`): 179 buses, 263 branches, 29
machines plus 13 negative loads as fixed injections, 91 demands
(60.8 GW).  A dynamic-study case has **no economic data**: every unit gets
psse2gtopt's uniform **synthetic cost of 10 USD/MWh**, so the case is a
network / feasibility case, not an economic dispatch.

| Field | Value |
|---|---|
| Case id | `usa/dc_opf/wecc179` |
| In this repository | **recipe only**: README and catalog entry; `tools/get_case.py fetch wecc179` downloads the pinned file, checks its sha256 and builds the git-ignored `case/` |

## Source and licence

| | |
|---|---|
| File | [`andes/cases/wecc/wecc.raw`](https://github.com/CURENT/andes/blob/9341e6270cec68ebf118e67e612d28c85bc000b8/andes/cases/wecc/wecc.raw), ANDES commit `9341e6270cec68ebf118e67e612d28c85bc000b8`, sha256 `623ba186fc317abd3e61be456129bebfe8b1512819307e91b659ea7a299baad3` |
| Licence | ANDES is GPL-3.0; the original 179-bus data carry **no stated licence**, so the file is **not redistributed** here |

Cite ANDES (H. Cui, F. Li and K. Tomsovic, "Hybrid Symbolic-Numeric Framework for Power System Modeling and Analysis," *IEEE Trans. Power Systems* 36(2), 2021, doi: [10.1109/TPWRS.2020.3017019](https://doi.org/10.1109/TPWRS.2020.3017019)) and the test cases library (S. Maslennikov et al., "A test cases library for methods locating the sources of sustained oscillations," *IEEE PES GM 2016*, doi: [10.1109/PESGM.2016.7741772](https://doi.org/10.1109/PESGM.2016.7741772)).

## Get and build the case

```bash
pip install -e <gtopt checkout>/scripts     # the gtopt converters
tools/get_case.py fetch wecc179
# in effect: psse2gtopt -i source/wecc.raw -o <tmp>/wecc179 -> case/wecc179.json
```

## How to run

Results are never written into this repository: run from an output
directory outside it (here `~/gtopt-cases-out/<case id>`).

```bash
ulimit -c unlimited
REPO=$(git rev-parse --show-toplevel)      # this checkout
C=$REPO/usa/dc_opf/wecc179/case
OUT=~/gtopt-cases-out/usa/dc_opf/wecc179
mkdir -p "$OUT/output" && cd "$OUT/output"
gtopt "$C/wecc179.json" --set input_directory="$C" -d . --solver highs
```

- Solver: any LP solver plugin works (`gtopt --solvers` lists
  them); HiGHS is the open-source reference used to check the case.
- Checked: smoke-solved with HiGHS 1.16.1 (gtopt 1.4.0).  No results are published here.

## Limitations

- Synthetic uniform costs (10 USD/MWh): the dispatch among units is
  arbitrary; only the network flows and feasibility mean something.
- Single snapshot, DC approximation; no commitment or time series.
- The stability data (`.dyr`) are not used by gtopt planning; the
  dynamic case is in gtopt-stability.

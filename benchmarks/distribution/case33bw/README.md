# case33bw — Baran and Wu 33-bus feeder, loss-minimum reconfiguration

> [!WARNING]
> **Provided AS IS — not validated by the data authors.**  This case is
> built with gtopt's own conversion tools and checked only as far as the
> gtopt authors can; it has **not** been validated by the authors of the
> data or by the MATPOWER developers and comes **with no warranty**.  It
> is a benchmark / test system, not a model of any real power system's
> operation, and must **never** be used as a reference for operational or
> financial analysis.  All rights to the original data belong to their
> authors.  See [DISCLAIMER.md](../../../DISCLAIMER.md).

**Recipe only: nothing of this case is redistributed here.**  MATPOWER's
BSD-3-Clause licence does not cover its case files and this file states
no other licence, so this folder holds only this README;
`tools/get_case.py fetch` runs `mpdist2gtopt`, which downloads
`data/case33bw.m` of the MATPOWER 8.0 release, and writes the git-ignored
`case/`.

The radial 12.66 kV feeder of the network-reconfiguration literature
(33 buses, 37 branches (5 normally open ties)) as a gtopt **LinDistFlow MIP**: every branch is
`switchable`, `model_options.ldf_radiality` keeps the network a
spanning tree rooted at the substation, the loads are fixed and the
substation energy is priced, so the optimum is the loss-minimum
radial configuration.  Losses are `r(P² + Q²)/V²` at nominal voltage:
the P part with the `piecewise` loss mode and the Q part with
`ldf_q_loss_segments`.

| Field | Value |
|---|---|
| Case id | `benchmarks/distribution/case33bw` |
| Network | 33 buses, 37 branches (5 normally open ties), 12.66 kV |
| Time | 1 block of 1 h, 1 stage, 1 scenario |
| LP | 765 rows, 3,952 cols, 10,647 nnz (gtopt development revision `c3c5628f7a`) |
| Method / profile | monolithic MIP, no profile (self-contained JSON) |
| Source | MATPOWER 8.0 `data/case33bw.m` (downloaded by the converter) |
| Converter | `mpdist2gtopt build case33bw` (gtopt) |

## Source and licence

| | |
|---|---|
| Data | `data/case33bw.m`, MATPOWER release 8.0, <https://github.com/MATPOWER/matpower/blob/8.0/data/case33bw.m> |
| sha256 (`case33bw.m`, MATPOWER 8.0) | `b40831eeb444669ae876e2996f0dda9f05cd83e81b314b8dfca51e4890cca95d` |
| Original publication | M. E. Baran and F. F. Wu, "Network reconfiguration in distribution systems for loss reduction and load balancing," *IEEE Transactions on Power Delivery*, vol. 4, no. 2, pp. 1401-1407, 1989, doi: [10.1109/61.25627](https://doi.org/10.1109/61.25627) |
| Licence | **None stated for the data**: MATPOWER's `LICENSE` says that *"the MATPOWER case files distributed with MATPOWER are not covered by the BSD license"*; the file is **not redistributed** here (the converted case is not either) |

MATPOWER asks the users of its data files to cite the MATPOWER paper:
R. D. Zimmerman, C. E. Murillo-Sánchez and R. J. Thomas, "MATPOWER:
Steady-State Operations, Planning and Analysis Tools for Power Systems
Research and Education," *IEEE Transactions on Power Systems*, vol. 26,
no. 1, pp. 12-19, 2011, doi:
[10.1109/TPWRS.2010.2051168](https://doi.org/10.1109/TPWRS.2010.2051168).

**Published optimum (context, from the literature).**  opening branches 7, 9, 14, 32 and 37 gives 139.55 kW of losses and a minimum voltage of 0.9378 p.u. (base case 202.68 kW); this is the global optimum proved by R. A. Jabr, R. Singh and B. C. Pal, "Minimum loss network reconfiguration using mixed-integer convex programming," *IEEE Transactions on Power Systems*, vol. 27, no. 2, pp. 1106-1115, 2012, doi: [10.1109/TPWRS.2011.2180406](https://doi.org/10.1109/TPWRS.2011.2180406).

## Get and build the case

```bash
pip install -e <gtopt checkout>/scripts     # the gtopt converters
tools/get_case.py fetch benchmarks/distribution/case33bw
```

`fetch` runs, in effect:

```bash
mpdist2gtopt build case33bw -o case/case33bw.json --threads 0
```

`mpdist2gtopt` downloads the MATPOWER file on first use into
`~/.cache/gtopt/matpower/` (`--cache DIR` points it elsewhere).  Other
build options: `--loss-segments` and `--q-loss-segments` (default 32),
`--switchable ties` (only the normally open ties switch), `--big-m
circuit`, `--vmin`.

## How to run

Results are never written into this repository: run from an output
directory outside it (here `~/gtopt-cases-out/<case id>`).

```bash
ulimit -c unlimited
REPO=$(git rev-parse --show-toplevel)      # this checkout
C=$REPO/benchmarks/distribution/case33bw/case
OUT=~/gtopt-cases-out/benchmarks/distribution/case33bw
mkdir -p "$OUT/output" && cd "$OUT/output"
gtopt "$C/case33bw.json" --set input_directory="$C" -d . --solver highs
```

To score the configuration with an exact AC power flow, next to the
published optimum (builds, solves with `$GTOPT_BIN` and recomputes):

```bash
GTOPT_BIN=$(command -v gtopt) mpdist2gtopt run case33bw --solver highs \
  --work "$OUT/ac" --json "$OUT/score.json"
```

- Self-contained case: no profile.
- MIP (switch status): use a MIP-capable solver (HiGHS, CBC, CPLEX, …), never CLP.
- Expected resources: small MIP; seconds, < 1 GB RAM.

## Limitations

- A balanced single-phase test feeder with fixed loads; one hour.
- LinDistFlow divides the losses by the nominal voltage instead of the
  actual one, so its loss estimate is a few per cent below the exact AC
  losses of the same configuration; `mpdist2gtopt run` reports both.

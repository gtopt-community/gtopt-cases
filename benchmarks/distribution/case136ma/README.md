# case136ma — Mantovani et al. 136-bus feeder, loss-minimum reconfiguration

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
`data/case136ma.m` of the MATPOWER 8.0 release, and writes the git-ignored
`case/`.

The radial 13.8 kV feeder of the network-reconfiguration literature
(136 buses, 156 branches (21 normally open ties)) as a gtopt **LinDistFlow MIP**: every branch is
`switchable`, `model_options.ldf_radiality` keeps the network a
spanning tree rooted at the substation, the loads are fixed and the
substation energy is priced, so the optimum is the loss-minimum
radial configuration.  Losses are `r(P² + Q²)/V²` at nominal voltage:
the P part with the `piecewise` loss mode and the Q part with
`ldf_q_loss_segments`.

| Field | Value |
|---|---|
| Case id | `benchmarks/distribution/case136ma` |
| Network | 136 buses, 156 branches (21 normally open ties), 13.8 kV |
| Time | 1 block of 1 h, 1 stage, 1 scenario |
| LP | 3,216 rows, 16,625 cols, 44,824 nnz (gtopt development revision `c3c5628f7a`) |
| Method / profile | monolithic MIP, no profile (self-contained JSON) |
| Source | MATPOWER 8.0 `data/case136ma.m` (downloaded by the converter) |
| Converter | `mpdist2gtopt build case136ma` (gtopt) |

## Source and licence

| | |
|---|---|
| Data | `data/case136ma.m`, MATPOWER release 8.0, <https://github.com/MATPOWER/matpower/blob/8.0/data/case136ma.m> |
| sha256 (`case136ma.m`, MATPOWER 8.0) | `48881ec7c07559bdb1749c81176e6fceca41748d4a73b3a2691484598c970d42` |
| Original publication | J. R. S. Mantovani, F. Casari and R. A. Romero, "Reconfiguração de sistemas de distribuição radiais utilizando o critério de queda de tensão," *Revista Brasileira de Controle & Automação (SBA)*, vol. 11, pp. 150-159, 2000 |
| Licence | **None stated for the data**: MATPOWER's `LICENSE` says that *"the MATPOWER case files distributed with MATPOWER are not covered by the BSD license"*; the file is **not redistributed** here (the converted case is not either) |

MATPOWER asks the users of its data files to cite the MATPOWER paper:
R. D. Zimmerman, C. E. Murillo-Sánchez and R. J. Thomas, "MATPOWER:
Steady-State Operations, Planning and Analysis Tools for Power Systems
Research and Education," *IEEE Transactions on Power Systems*, vol. 26,
no. 1, pp. 12-19, 2011, doi:
[10.1109/TPWRS.2010.2051168](https://doi.org/10.1109/TPWRS.2010.2051168).

**Published optimum (context, from the literature).**  The minimum
reported for this feeder is 280.19 kW of losses with a minimum voltage
of 0.9589 p.u. (base case 320.36 kW): M. Lavorato, J. F. Franco, M. J.
Rider and R. Romero, "Imposing radiality constraints in distribution
system optimization problems," *IEEE Transactions on Power Systems*,
vol. 27, no. 1, pp. 172-180, 2012, doi:
[10.1109/TPWRS.2011.2161349](https://doi.org/10.1109/TPWRS.2011.2161349).
The open branches are listed in gtopt's `mpdist2gtopt` benchmark table.

## Get and build the case

```bash
pip install -e <gtopt checkout>/scripts     # the gtopt converters
tools/get_case.py fetch benchmarks/distribution/case136ma
```

`fetch` runs, in effect:

```bash
mpdist2gtopt build case136ma -o case/case136ma.json --threads 0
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
C=$REPO/benchmarks/distribution/case136ma/case
OUT=~/gtopt-cases-out/benchmarks/distribution/case136ma
mkdir -p "$OUT/output" && cd "$OUT/output"
gtopt "$C/case136ma.json" --set input_directory="$C" -d . --solver highs
```

To score the configuration with an exact AC power flow, next to the
published optimum (builds, solves with `$GTOPT_BIN` and recomputes):

```bash
GTOPT_BIN=$(command -v gtopt) mpdist2gtopt run case136ma --solver highs \
  --work "$OUT/ac" --json "$OUT/score.json"
```

- Self-contained case: no profile.
- MIP (switch status): use a MIP-capable solver (HiGHS, CBC, CPLEX, …), never CLP.
- Expected resources: a small but hard MIP for open-source solvers: hours with HiGHS on one thread (give it several); < 2 GB RAM.

## Limitations

- A balanced single-phase test feeder with fixed loads; one hour.
- LinDistFlow divides the losses by the nominal voltage instead of the
  actual one, so its loss estimate is a few per cent below the exact AC
  losses of the same configuration; `mpdist2gtopt run` reports both.

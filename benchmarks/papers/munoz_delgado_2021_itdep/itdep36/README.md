# itdep36 — integrated T&D expansion, 36-node system (Muñoz-Delgado et al., 2021)

> [!WARNING]
> **Provided AS IS — not validated by the data authors.**  This case is
> built with gtopt's own conversion tools and checked only as far as the
> gtopt authors can; it has **not** been validated by the authors of the
> paper or of the dataset and comes **with no warranty**.  It is a
> benchmark / test system, not a model of any real power system's
> operation, and must **never** be used as a reference for operational or
> financial analysis.  All rights to the original data belong to their
> authors.  See [DISCLAIMER.md](../../../../DISCLAIMER.md).

The 36-node test system of G. Muñoz-Delgado, J. Contreras, J. M. Arroyo,
A. Sánchez de la Nieta and M. Gibescu, "Integrated Transmission and
Distribution System Expansion Planning Under Uncertainty," *IEEE
Transactions on Smart Grid*, 12(5), 2021, doi:
[10.1109/TSG.2021.3071385](https://doi.org/10.1109/TSG.2021.3071385),
without distributed generation (Fig. 1(b) and the "no DG" column of
Table II of the paper), converted by gtopt's `opendss2gtopt-bench-itdep`
into one mixed-integer program:

- a Garver-based 6-node **transmission** system in DC power flow, with 8
  candidate circuits (disjunctive candidate KVL, `node_angle`
  Kirchhoff) and a wind candidate of up to 250 MVA at node 1;
- two 15-node **distribution** systems at transmission nodes 4 and 5 in
  LinDistFlow without losses: 16 fixed and 10 replaceable feeders, 10
  replacement alternatives (11.7 → 23.4 MVA, `Line.replaces`) and 10 new
  feeders to 4 new nodes, radial (`model_options.ldf_radiality`), voltage
  band 0.95-1.05 p.u., box MVA limits (`mva_polygon_sides = 4`);
- interface feeders as boundary branches (voltage 1 p.u. at the
  transmission end, reactive power free);
- a static target year of **420 operating conditions** (3 demand-growth
  scenarios × 4 seasons × 35 demand / wind conditions) as blocks of
  duration probability × hours, annualised investment costs and the
  annual investment budget of 25 M$ as one user constraint.

28 binary decisions in all (8 transmission, 20 distribution); the wind
sizes are continuous.

| Field | Value |
|---|---|
| Case id | `benchmarks/papers/munoz_delgado_2021_itdep/itdep36` |
| Network | 36 buses (6 transmission, 30 distribution incl. 4 new nodes) |
| Time | 420 blocks, 1 stage, 1 scenario (the growth scenarios are blocks) |
| LP | 187,530 rows, 77,001 cols, 529,201 nnz (gtopt development revision `c3c5628f7a`) |
| Method / profile | monolithic MIP, no profile (self-contained JSON) |
| Source | [`source/01. 36 Node Test System Input Data.xlsx`](source/) (Zenodo record 16452440) |
| Converter | `opendss2gtopt-bench-itdep --name itdep36` (gtopt) |

## Files

- `source/01. 36 Node Test System Input Data.xlsx` — the workbook exactly
  as published on Zenodo.
- `case/itdep36.json` — the gtopt case (single self-contained JSON).

## Source and licence

| | |
|---|---|
| Data | `01. 36 Node Test System Input Data.xlsx` of N.-U.-R. Chowdhury, G. Muñoz-Delgado, N. Alguacil and J. Contreras, *Electronic companion (Dataset) — Privacy-Preserving Coordinated Expansion Planning of Transmission and Distribution Systems*, Zenodo, 2025, doi: [10.5281/zenodo.16452440](https://doi.org/10.5281/zenodo.16452440) |
| Licence | **CC BY 4.0** (Zenodo record; text in [`LICENSES/CC-BY-4.0.txt`](../../../../LICENSES/CC-BY-4.0.txt)) |
| sha256 | `c73ab71a48ecdd6d53f14f3ab67b96583d674713041a3035a43bbe40769103c3` |
| Changes | none to the workbook; the conversion maps the paper's model onto gtopt elements (above and Limitations) |

The 2025 dataset carries the 36-node system of the 2021 paper: its
annual costs per MVA reproduce Table II of that paper.

Suggested attribution: *"36-node test system input data, Chowdhury,
Muñoz-Delgado, Alguacil and Contreras, Zenodo doi:10.5281/zenodo.16452440
(CC BY 4.0); converted to gtopt by the gtopt authors."*

**Published optimum (context, from the paper).**  Table II of the paper
gives a total cost of **103.258 M$** without distributed generation
(transmission circuits 1-5, 2-3, 2-6, 3-5 and 4-6 built, Fig. 1(b)) and
95.534 M$ with it.

## How to run

Results are never written into this repository: run from an output
directory outside it (here `~/gtopt-cases-out/<case id>`).

```bash
ulimit -c unlimited
REPO=$(git rev-parse --show-toplevel)      # this checkout
C=$REPO/benchmarks/papers/munoz_delgado_2021_itdep/itdep36/case
OUT=~/gtopt-cases-out/benchmarks/papers/munoz_delgado_2021_itdep/itdep36
mkdir -p "$OUT/output" && cd "$OUT/output"
gtopt "$C/itdep36.json" -d . --solver highs --set solver_options.mip_gap=0.01
opendss2gtopt-bench-itdep -o "$C" --summarize .     # Table II cost split, T and D
```

- Self-contained case: no profile.
- MIP: use a MIP-capable solver (HiGHS, CBC, CPLEX, …), never CLP.
- Expected resources: medium MIP (28 binaries, 420 operating conditions); use a 1 % gap with open-source solvers; < 4 GB RAM.
- `--summarize` prints generation and network investment, production and
  load shedding split between transmission and distribution, next to
  Table II.

### Variants

```bash
S=$REPO/benchmarks/papers/munoz_delgado_2021_itdep/itdep36/source
opendss2gtopt-bench-itdep -o /tmp/itdep --data "$S" --dg --name itdep36_dg     # with DG
opendss2gtopt-bench-itdep -o /tmp/itdep --data "$S" --conditions 1 --name itdep36_c1
```

`--dg` adds the existing and candidate distributed generation (unity
power factor; `--dg-q box` relaxes it to |Q| ≤ 5 MVA).  `--conditions K`
keeps the K longest conditions per season (hours rescaled) and
`--growth-scenarios` a subset of the growth scenarios: these reduced
cases do not represent the year (the longest conditions are low-wind
ones) and are meant for quick tests.

### Rebuild `case/` from `source/`

```bash
tools/get_case.py rebuild itdep36 --out /tmp/itdep36
# or by hand:
opendss2gtopt-bench-itdep -o case --data source --name itdep36
```

## Limitations

- The split of load shedding and production between transmission and
  distribution is degenerate in this system (one transmission load and
  the loads of the system under it have the same shedding cost, and two
  units the same production cost); compare totals per item.
- The wind DG of the paper has |Q| ≤ μ·x; gtopt's reactive bounds are
  fixed numbers, so the `--dg` variant uses unity power factor (a
  restriction) or a box (a relaxation).
- The radiality rows force the new nodes to be connected, which the
  paper leaves to the costs.

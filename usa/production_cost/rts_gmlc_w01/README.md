# rts_gmlc_w01 — RTS-GMLC, first week of 2020 (hourly dispatch with AC check)

> [!WARNING]
> **Provided AS IS — not validated by the data authors.**  This case is
> built with gtopt's own conversion tools and checked only as far as the
> gtopt authors can; it has **not** been validated by the data authors,
> by the system operators named below or by any utility, and comes
> **with no warranty**.  It is not a model of today's grid and must
> **never** be used as a reference for operational or financial analysis.
> All rights to the original data belong to their authors.  See
> [DISCLAIMER.md](../../../DISCLAIMER.md).

**Represents:** synthetic, representative of the **US Southwest**, **not
the real network**.  The RTS-GMLC authors placed the RTS-96 topology, by
"arbitrary choice", in a "geographic region in SW United States that
roughly covers L.A. to L.V." and took the regional load profiles of the
Los Angeles Department of Water and Power ([LADWP](https://www.ladwp.com), region 3),
[NV Energy](https://www.nvenergy.com) (region 2) and Arizona Public
Service ([APS](https://www.aps.com), region 1); the system is "not
intended to represent existing infrastructure" (`RTS-GMLC.pdf` of the
release; the bus coordinates of `bus.csv` span 32.8-36.4 °N,
113.1-118.9 °W: southern California, southern Nevada and western
Arizona).  Part of the [USA section](../../README.md).

The RTS-GMLC 73-bus system over the **first week of its 2020 year**
(168 hourly blocks in 7 daily stages) as a DC Kirchhoff economic
dispatch, built by gtopt's `cases/ac_check_rts_gmlc/make_case.py`:

- buses with base kV, shunts, the reference bus and coordinates; 120
  branches with R, X, B, taps and the continuous rating;
- thermal, nuclear, hydro and synchronous-condenser units with their
  reactive range and voltage set-point;
- linear cost = fuel price x average heat rate + VOM; no unit
  commitment;
- PV, rooftop PV, wind and hydro at their day-ahead hourly profiles;
- bus demand = the bus share of its area load x the area's day-ahead
  load;
- `model_options.ac_check = report` on every block (AC power-flow check
  of each dispatch);
- storage and CSP left out.

| Field | Value |
|---|---|
| Case id | `usa/production_cost/rts_gmlc_w01` |
| Represents | Synthetic system, representative of the US Southwest, not the real network: the RTS-96 topology placed 'in SW United States that roughly covers L.A. to L.V.', with regional load profiles of LADWP (region 3), NV Energy (region 2) and Arizona Public Service (region 1); 'not intended to represent existing infrastructure' (RTS-GMLC.pdf, GridMod/RTS-GMLC v0.2.3) |
| Network | 73 buses, 120 lines/branches |
| Units | 156 generators |
| Demands | 51 |
| Time | 168 block(s) of 1 h, 7 stage(s), 1 scenario |
| Method / profile | monolithic, no profile (self-contained JSON) |
| Converter | gtopt builder via `tools/stage_make_case.py rts_dispatch --days 7 --start-day 1` |

## Source and licence

| | |
|---|---|
| Data | RTS-GMLC, release **v0.2.3**, <https://github.com/GridMod/RTS-GMLC> (tag commit `3ece0d3725c844056132393ee252b3083dd4eab4`), `RTS_Data/` |
| Publisher | NREL (operated by Alliance for Sustainable Energy, LLC, for the U.S. DOE), Grid Modernization Laboratory Consortium |
| Licence | NREL **data use disclaimer agreement**: the right "to use, copy, and distribute these Data for any purpose whatsoever, provided that this entire notice appears in all copies"; publications must credit DOE/NREL/ALLIANCE.  The entire notice is in [`source/NOTICE.md`](source/NOTICE.md), [`case/NOTICE.md`](case/NOTICE.md) and [`LICENSES/LicenseRef-NREL-RTS-GMLC-data-use.txt`](../../../LICENSES/LicenseRef-NREL-RTS-GMLC-data-use.txt) |

**Citation:** C. Barrows et al., "The IEEE Reliability Test System: A
Proposed 2019 Update," *IEEE Transactions on Power Systems*, vol. 35,
no. 1, pp. 119-127 Jan. 2020,
doi: [10.1109/TPWRS.2019.2925557](https://doi.org/10.1109/TPWRS.2019.2925557).
Credit DOE/NREL/ALLIANCE in any publication that uses these data.

Changes: `source/` holds the upstream CSVs the case reads, zstd-compressed
when 4 KiB or more (the repository's CSV rule); the time-series files
are **extracts**: the header and the rows of the days the case uses
(`tools/stage_make_case.py` puts them back at their day-of-year offset
for the gtopt builder).  `case/` is built by the gtopt builder named
below.

## How to run

Results are never written into this repository: run from an output
directory outside it (here `~/gtopt-cases-out/<case id>`).

```bash
ulimit -c unlimited
REPO=$(git rev-parse --show-toplevel)      # this checkout
C=$REPO/usa/production_cost/rts_gmlc_w01/case
OUT=~/gtopt-cases-out/usa/production_cost/rts_gmlc_w01
mkdir -p "$OUT/output" && cd "$OUT/output"
gtopt "$C/rts_gmlc_w01.json" --set input_directory="$C" -d . --solver highs
```

- Solver: any LP solver plugin works (`gtopt --solvers` lists
  them); HiGHS is the open-source reference used to check the case.
- Checked: smoke-solved with HiGHS 1.16.1 (gtopt 1.4.0).  No results are published here.
- Expected resources: LP of one week, 73 buses, 156 units; under a minute, < 1 GB RAM.

### Rebuild `case/` from `source/`

```bash
export GTOPT_SRC=<gtopt checkout>     # the builders live in gtopt cases/
tools/get_case.py rebuild rts_gmlc_w01
# in effect: tools/stage_make_case.py rts_dispatch --days 7 --start-day 1 --source source \
#            --gtopt-src "$GTOPT_SRC" --out-json case/rts_gmlc_w01.json
```

## Limitations

- No unit commitment, reserves or ramps (see `rts_gmlc_uc_d195` for a
  commitment case).
- Storage and CSP units are left out.
- Linear costs from the average heat rate, not the piecewise curves.

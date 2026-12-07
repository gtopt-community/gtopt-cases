# sen_2026 — Chilean SEN alone, year 2026 (SDDP cascade)

> [!WARNING]
> Provided **AS IS**, not validated by the CEN, which keeps all rights
> over the data.  See the [disclaimer](../../../DISCLAIMER.md).

The Chilean side of the Chile – Bolivia interconnection case
([`interconnections/chile_bolivia`](../../../interconnections/chile_bolivia/README.md),
variant `clbo_S0_g650`), published by itself: the same SEN network,
plants, demand, hydrologies, calendar and boundary cuts, with every
Bolivian (`BO_`) element removed.  It is the reference "Chile alone"
run of that study: its results can be compared element by element with
the `CL_` part of the interconnection variants (same names and uids).

The SEN data come from the CEN **PLP** (*Programa de Largo Plazo*)
medium-term programme, the input set of
[`plp_5y`](../plp_5y/README.md) (same network and units), mapped to one
calendar year: 2026 as 12 monthly stages of 9 blocks each.

| Field | Value |
|---|---|
| Case id | `chile/medium_long_term/sen_2026` |
| Horizon | 2026: 12 monthly stages = 12 SDDP phases, 9 blocks per stage (108 blocks), 8,760 h |
| Hydrologies | 16 equiprobable scenarios (historical years 1969 – 2021 of `plpaflce.dat`, see `scenario_schedule.csv`), 16 apertures per phase |
| Network | 241 buses, 345 lines (DC, Kirchhoff, losses at the last cascade level) |
| Units | 1,880 generators, 68 batteries, 10 reservoirs, 177 turbines, 139 demands, 3 flow rights |
| Constraints | 65 user constraints (60 battery charge sources, 5 minimum river flows) + `cl_colbun_floor.pampl` (Colbún agreement floor, state-linked) |
| Future cost | `system.future_cost_array`: `boundary_cuts.csv` (1,666 PLP cuts on the 10 CL reservoirs), `mode: phi_expectation` |
| Method | `cascade` (SDDP): `L0_zones` (single bus), `L1_r03` (reduced network, 111 buses), `L2_full_u1` (full network, no losses), `L3_full` (full network with losses) |
| Objective | `scale_objective` 1000; costs in USD |

## Files

All in `case/` (large JSON and CSV files are zstd-compressed, gtopt
reads them directly):

- `case.json.zst` — planning JSON (options, calendar, full system, cascade
  levels); `case_L0.json.zst` the same system with a uniform-network
  cascade (`L0_ap4` → `L1_ap8` → `L2_full`, apertures 4 → 8 → 16).
- `case.L0_zones.json.zst`, `case.L1_r03.json.zst`,
  `L2_full_u1.system.json.zst` — systems of the cascade levels, with their
  `*.aggregator.csv`, `*.busmap.csv`, `*.linemap.csv` and
  `*.state_map.csv` maps to the full network.
- Per-class Parquet inputs (`Generator/`, `Demand/`, `Line/`, `Flow/`,
  `Reservoir/`, `Waterway/`, `Battery/`, `UserConstraint/`,
  `BlockHourMap/`).
- `boundary_cuts.csv.zst` — end-of-horizon future-cost cuts.
- `cl_colbun_floor.pampl` (+ `cl_colbun_floor.json`, how it was derived),
  `rule_margin.json`, `strict_emin_cl.json` — reservoir-rule
  screening notes.
- `stages.csv`, `joint_blocks.csv`, `scenario_schedule.csv.zst` — how
  stages, blocks and hydrologies map to the PLP stages, blocks and
  inflow columns.
- `solvers/highs_warmstart.opts` — HiGHS warm-start options.

## How to run

Results are never written into this repository: run from an output
directory outside it.

```bash
ulimit -c unlimited
REPO=$(git rev-parse --show-toplevel)      # this checkout
C=$REPO/chile/medium_long_term/sen_2026/case
OUT=~/gtopt-cases-out/chile/medium_long_term/sen_2026
mkdir -p "$OUT/output" && cd "$OUT/output"
gtopt "$C/case.json.zst" --set input_directory="$C" -d . --solver highs
```

- A quick check (one SDDP iteration per level, 4 apertures):
  add `--set cascade_options.level_array.N.sddp_options.max_iterations=1
  --set cascade_options.level_array.N.sddp_options.min_iterations=1
  --set cascade_options.level_array.N.sddp_options.num_apertures=4`
  for N = 0 … 3.
- Expected resources: **large** — SDDP over 16 scenes × 12 phases per
  level; plan for 8+ cores and 16+ GB RAM.

## How it was derived

From `interconnections/chile_bolivia/clbo_S0_g650` (Chile and Bolivia
isolated, same calendar) by removing:

- every `BO_` element: 103 buses, 133 lines, 44 generators, 65 demands,
  21 junctions, 18 waterways, 7 inflows, 6 reservoirs, 11 turbines,
  5 flow rights, 1 gas fuel, 20 commitments, 12 generator profiles, and
  in the reduced cascade levels the aggregated lines and zone buses of
  Bolivia;
- their inputs: `bo_*` Parquet tables, BO rows of the shared tables
  (`Reservoir/emin_margin`), the Bolivian user-constraint files
  (`misicuni*.pampl`, `san_jacinto.pampl`), the BO reservoir variable
  scales, the BO screening notes and the BO hydrology map;
- BO rows of the cascade aggregation, bus, line and state maps;
- the CPLEX / Gurobi / MindOpt parameter files.

The boundary cuts already involve only the ten Chilean reservoirs and
are unchanged.  The `g650` suffix of the interconnection variants is the
Bolivian gas price (6.5 USD/MMBtu) and does not apply here.

## Source

* CEN — Coordinador Eléctrico Nacional, <https://www.coordinador.cl>:
  PLP medium-term programme input set, kept in
  [`../plp_5y/source/`](../plp_5y/README.md) (published on the CEN
  "Programa de Operación" portal).
* No other data: no Bolivian data remain in this case.

# sen_interconnect_base — Chilean SEN, 2026, SDDP base for cross-border cases

> [!WARNING]
> Provided **AS IS**, not validated by the publishers, who keep all
> rights over the data.  Not a reference for official operation
> scheduling or for financial analysis.  See the
> [disclaimer](../../../DISCLAIMER.md).

The Chilean *Sistema Eléctrico Nacional* (SEN) for calendar year 2026,
as it enters the gtopt multi-country cases (Chile-Peru and
Chile-Bolivia): same network, units, hydrology, initial and final
conditions, operating rules and SDDP setup, **without any
interconnector and without the other country**.  Built from the CEN PLP
5-year input set already published in
[`../plp_5y/source/`](../plp_5y/source) (not duplicated here).

| Field | Value |
|---|---|
| Case id | `chile/medium_long_term/sen_interconnect_base` |
| Case file | `case/sen_2026.json` (+ three cascade level files) |
| Horizon | 2026: 12 monthly stages = 12 SDDP phases, 9 load blocks per month (108 blocks, 8,760 h) |
| Hydrologies | 16 equiprobable historical years (scenario uid = year): 2021, 1970, 1978, 1993, 2001, 2011, 2013, 2015, 1969, 1979, 1980, 1982, 1985, 1987, 2009, 2019; 16 apertures (one per year), sorted wettest to driest per phase |
| Network | 241 buses, 345 lines (one normally open), DC with Kirchhoff (`node_angle`), `tangent_signed_flow` losses (`centered` PWL) |
| Units | 1,880 generators, 68 batteries, 10 reservoirs, 177 turbines, 3 flow rights, 65 user constraints + 1 PAMPL file |
| LP (`--lp-only`, full network) | 1,403,440 rows, 3,802,304 cols, 5,829,056 nnz over 192 (scene, phase) LPs (gtopt development revision `70769bdf49`) |
| Method | `cascade` of SDDP levels (below); `scale_objective` 1000 |
| Source | CEN PLP 5-year base ([`plp_5y`](../plp_5y/README.md)); end-of-year volume targets from CNE public reports |

## How it differs from `plp_5y`

`plp_5y` is the straight `plp2gtopt` conversion of the PLP input set
(72 weekly/monthly stages, 4 hydrologies, PLP boundary cuts).  This case
is the same system transformed for a one-year, monthly, multi-country
SDDP:

1. **Conversion** of `plp_5y/source` with `plp2gtopt -y 1-65 -a all
   --method sddp` plus the development options `--rules-mode hard_first
   --infeasible-rules adjust --pmin-min-flow on` (hydro minimum outputs,
   minimum flows, `plpminembh` floors, `emin` schedules and the final
   volumes are **hard** rows after a perfect-operation screen; the PLP
   minimum outputs that encode a river flow, at PALMUCHO, PANGUE,
   PILMAIQUEN, MACHICURA and ABANICO, become minimum flows on turbine +
   spill, `UserConstraint/cl_pmin_min_flow`), and `--line-override`
   setting `r = 0` on `Chuquicamata100->S-AA100` (the PLP file holds a
   placeholder R = 0.001 Ω, X = 0.5 Ω).
2. **Monthly stages**: the weekly PLP stages are aggregated into months.
3. **Base adjustments**: RALCO spills to the sink with a 6,550 m³/s
   spillway; the other reservoirs keep their PLP downstream spill;
   `Trupan220->Charrua220` is normally open (three parallel 220 kV paths
   between the same substations; opened at the load-split point);
   `battery_cost_eps` = `loss_cost_eps` = 0.1 USD/MWh.
4. **Calendar 2026**: 12 monthly stages, 9 blocks per month (a block grid
   shared with the other countries of the multi-country cases, so every
   country sees the same hours; `simulation.block_hour_map` maps each hour
   of 2026 to its block), the 16 historical years above, initial volumes
   of 1 January 2026, annual discount 10 %.
5. **End of horizon**: each reservoir has a soft final volume `efin`
   with an `efin_cost`; the target is the mean observed end-of-December
   volume 2019-2025 (CNE *Reporte Mensual*), capped at the initial
   volume.  No boundary cuts.
6. **Hard storage floors** (`strict_storage_emin: true`): `emin` is a
   hard bound on every volume column.  Where a floor cannot be met from
   the 2026 initial state in the driest hydrology, the per-block floor is
   the deliverable level (a ramp from the initial volume, never a
   penalty): `Reservoir/cl_emin_strict*.parquet`.  COLBUN keeps its
   physical minimum, **381.6243 hm³, hard**.
7. **COLBUN agreement floor** (`cl_colbun_floor.pampl`): the
   `plpminembh` ramp of the 2025 Maule savings agreement is replaced by
   one hard state-linked row per month, `efin_COLBUN >= a eini_COLBUN +
   c (eini_CIPRESES + eini_PEHUENCHE) + b`, the tightest line that is
   deliverable from any reachable state in the driest hydrology.
8. **Rule re-screen** from the 2026 initial state: rules perfect
   operation cannot deliver in some hydrology are lowered to the
   deliverable level (`Reservoir/cl_emin_rescreen.parquet`,
   `Waterway/cl_fmin_rules.parquet`), then an LP screen (each hard row
   elastic at a high price, perfect foresight per hydrology) lowers the
   remaining violated rows (`Reservoir/lp_emin_lp.parquet`, the
   per-block floor of RAPEL); a hard re-solve confirms feasibility.
9. **Seepage**: `segment_at_start` for CIPRESES and ELTORO (their PLP
   seepage curves are not convex); COLBUN keeps `max_of_lines`.
10. **Cascade levels** for SDDP (see How to run).

## Files

- `case/sen_2026.json` — planning (options, simulation, system).
- `case/sen_2026.L0_1node.json`, `case/sen_2026.L1_r03.json`,
  `case/sen_2026.L2_full_u1.json` — systems of the reduced cascade levels.
- `case/<Class>/*.parquet` — time-varying inputs, long format
  (`[scenario,] stage, [block,] uid, value`).
- `case/cl_colbun_floor.pampl` — the COLBUN floor rows.
- `case/solvers/` — solver parameter files.
- `source/NOTICE.md` — where the source data are.

No results, logs or solver outputs are included.

## How to run

National systems are solved with **CPLEX** by the authors (`--solver
cplex`); any gtopt LP plugin reads the case.  Results are never written
into this repository: run from an output directory outside it.

```bash
ulimit -c unlimited
REPO=$(git rev-parse --show-toplevel)      # this checkout
C=$REPO/chile/medium_long_term/sen_interconnect_base/case
OUT=~/gtopt-cases-out/chile/medium_long_term/sen_interconnect_base
mkdir -p "$OUT/output" && cd "$OUT/output"
# full run: the cascade of the case JSON
gtopt "$C/sen_2026.json" --set input_directory="$C" -d . --solver cplex
# LP build only (check that your gtopt reads the case)
gtopt "$C/sen_2026.json" --set input_directory="$C" -d . --solver cplex --lp-only
```

The level files are referenced by names relative to `case/`; with
`input_directory` set as above gtopt finds them.

SDDP setup in the case JSON (`options.sddp_options` and
`options.cascade_options`):

| Level | Network | Model | Iterations (min-max) | Apertures |
|---|---|---|---|---|
| `L0_1node` | one node | transport, no losses | 5-60, tolerance 1 % | 16, stride |
| `L1_r03` | ~30 % of the buses (lines that carry constraints kept) | transport, no losses | 3-15, tolerance 1 % | 16, stride |
| `L2_full_u1` | full | DC Kirchhoff, no line losses, 1 % demand loss factor | 2-4, tolerance 1 % | 16, stride |
| `L3_full` | full | base model (Kirchhoff, line losses) | 4-12 | 16, stride |

Common options: `cut_sharing_mode: multicut`, `elastic_mode:
multi_cut`, warm aperture solves with `full_cross` basis reuse, dual
simplex in the forward and backward passes, `alpha_min: 0`, Ruiz
equilibration, `aperture_timeout` 1800 s, `stationary_gap_ceiling` 0.40;
the reduced levels pass their optimality cuts on
(`inherit_optimality_cuts: -1`).  A single-level SDDP on the full
network is `--set method=sddp`; a one-iteration smoke run is `--set
sddp_options.max_iterations=1` with `method=sddp`.

Resources: **large** (16 scenes x 12 phases per level; plan for 8+ cores
and 16+ GB RAM).

## Rebuild

`case/` is provided as built.  Steps 1 and 6-8 use converter and
screening features that were in gtopt development branches when the case
was made (`plp2gtopt --rules-mode hard_first`, the rule and LP screens);
the steps above document every transformation of the PLP data.  The
country cut itself (dropping the other country and the link from a
multi-country case) is [`tools/split_country_case.py`](../../../tools/split_country_case.py).

## Data terms

- CEN PLP data: public CEN publication, CEN keeps the rights; see
  [`THIRD_PARTY_DATA.md`](../../../THIRD_PARTY_DATA.md#cen-chile).
- CNE *Reporte Mensual* (end-of-December reservoir volumes, used only for
  the ten `efin` targets): public publication of the Comisión Nacional de
  Energía, <https://www.cne.cl>.

Attribution: *"Source: Coordinador Eléctrico Nacional (CEN), PLP model
bases, and Comisión Nacional de Energía (CNE), Reporte Mensual;
transformed and converted to gtopt by the gtopt authors."*

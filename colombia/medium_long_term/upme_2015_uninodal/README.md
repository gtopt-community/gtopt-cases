# upme_2015_uninodal — Colombia SIN, UPME SDDP long-term scenario 12 (2015–2030, uninodal)

> [!WARNING]
> Provided **AS IS**, not validated by the UPME, which keeps all rights
> over the data.  See the [disclaimer](../../../DISCLAIMER.md).

> [!NOTE]
> **The input SDDP database is not published by the UPME.**  No
> download of it was found on <https://www.upme.gov.co> (checked
> 2026-12-07).  This case is a gtopt conversion (`sddp2gtopt`) of that
> UPME PSR SDDP database, `baseUPME.mes_15anos_uninodal`, case *Esc 12*.
> The original `.dat` files are **not redistributed** here; their names,
> sha256 and sizes are in [`source_manifest.json`](source_manifest.json).
> **Cited source:** the public UPME *Plan de Expansión de Referencia
> Generación – Transmisión 2015-2029* (PDF, link below).

A 16-year monthly hydrothermal model of the Colombian *Sistema
Interconectado Nacional* (SIN), one bus (no network), converted with
`sddp2gtopt` from the UPME PSR SDDP base.  The database's study title is
*Esc 12*.  Horizon, title and scenario number match long-term scenario 12
of the UPME Plan 2015-2029: the "optimal mix" of conventional and
non-conventional sources (1,020 MW coal, 1,174 MW wind in La Guajira,
geothermal, biomass and distributed solar), the scenario that ranked best
in the plan.  The UPME has not confirmed this link.

| Field | Value |
|---|---|
| Case id | `colombia/medium_long_term/upme_2015_uninodal` |
| Horizon | 2015-01 … 2030-12: 192 monthly stages × 5 load blocks = 960 blocks, 140,256 h |
| Uncertainty | 40 scenarios = historical hydrologies 1975–2014 (`hinflw.dat`), probability 0.025 each; SDDP with one phase per month and 40 apertures per phase |
| Network | uninodal (SDDP `REPRESENTACION DE LA RED 0`): 1 bus, no lines |
| Plants | 170 generators: 102 thermal (incl. the UPME expansion candidates `ExpCarbon*`, geothermal `Geo20`, biomass `CAÑA`/`PALMA` and the small-plant aggregates `MEN_*`), 68 hydro-file plants (39 hydro, plus 8 wind `Eolo_*`, 20 solar `Sol*` and 1 biomass `BIOPALMA` that the UPME models as hydro plants fed by resource series) |
| Hydro | 97 junctions, 27 reservoirs, 67 turbines, 57 waterways, 81 inflows |
| Demand | 1 aggregate demand: 65,797 GWh in 2015 rising to 103,068 GWh in 2030 |
| Costs | US$; `demand_fail_cost` 1,054.63 US$/MWh (first segment of the SDDP deficit curve); 8 % annual discount rate (`sddp.dat`); `scale_objective` 1000 |
| Method | `sddp` (one phase per month, one scene per hydrology) |

## Source

| Item | Reference | Public |
|---|---|---|
| PSR SDDP database `baseUPME.mes_15anos_uninodal`, case *Esc 12* (SDDP v12 `.dat` files, monthly, 192 stages, 5 blocks, 40 series, 1 system) | UPME (Unidad de Planeación Minero Energética), Colombia; file list with sha256 in [`source_manifest.json`](source_manifest.json) | **no**: not hosted by the UPME, not redistributed here |
| *Plan de Expansión de Referencia Generación – Transmisión 2015-2029* (UPME, December 2015), long-term scenarios 1–13 and SDDP methodology | <https://rise.esmap.org/data/files/library/colombia/Renewable%20Energy/Colombia_Plan_GT_2015-2029_VF_22-12-2015.pdf> (copy kept by ESMAP RISE) | yes |
| Adoption of the plan: Resolución MinMinas 40095 de 2016 | <https://gestornormativo.creg.gov.co/gestor/entorno/docs/resolucion_minminas_40095_2016.htm> | yes |

## How to run

Results are never written into this repository: run from an output
directory outside it.

```bash
ulimit -c unlimited
REPO=$(git rev-parse --show-toplevel)      # this checkout
C=$REPO/colombia/medium_long_term/upme_2015_uninodal/case
OUT=~/gtopt-cases-out/colombia/medium_long_term/upme_2015_uninodal
mkdir -p "$OUT/output" && cd "$OUT/output"
gtopt "$C/upme_2015_uninodal.json.zst" --set input_directory="$C" -d . \
    --solver highs --set sddp_options.max_iterations=10 \
    --set sddp_options.alpha_min=0
```

- The planning file is zstd-compressed (`.json.zst`, 317 KB raw);
  gtopt reads it directly.
- `options.method` is `sddp`.  Each iteration solves 40 × 192 forward
  LPs and up to 40 × 191 × 40 backward LPs; lower the work with
  `--set sddp_options.num_apertures=8`.
- `sddp_options.alpha_min=0` is valid here (every cost is
  non-negative: thermal `gcost` ≥ 29.70 US$/MWh) and keeps the early
  lower bounds meaningful.  Without it the first cuts, extrapolated far
  from their linearisation points, give a very loose (negative) lower
  bound in the first iterations.
- Size: 7,680 phase LPs of 960 rows and about 2,523 columns each.
- Expected resources: **large**: about 11 GB RAM; one SDDP iteration
  (40 scenes, 40 apertures) took 65 s on 8+ cores with CPLEX.
- Quick load check: `--set sddp_options.max_iterations=1`.

## How to rebuild

The source is not in this repository.  Anyone holding the same UPME
database can check its files against
[`source_manifest.json`](source_manifest.json) and run

```bash
sddp2gtopt -i "<baseUPME.mes_15anos_uninodal>/Escenario 12" -o <dir>/gtopt_upme_e12
```

The case was produced by `sddp2gtopt` at gtopt development revision
`5c24b9c3a5` (legacy SDDP v12 `.dat` input and the uninodal fixes; see
`catalog.json`).  The converter writes `gtopt_upme_e12.json`; it is
stored here, byte for byte, as `upme_2015_uninodal.json.zst` (the sha256
of the decompressed file is in `catalog.json`).

## What is modelled

| PSR SDDP | gtopt |
|----------|-------|
| Demand `deme05co` (GWh per block) | one `Demand` on the system bus (MW per block) |
| Thermal plants `ctermico`/`mtermico`, fuels `ccombuco`, maintenance `pmtrmeco` | `Generator`: `gcost` = CEsp × fuel + CVaria; `pmax` from GerMax × maintenance × (1 − Teif)(1 − Ih) |
| Hydro `chidroco`/`mhidroco`, topology `htopol`, maintenance `pmhimeco` | `Junction`, `Turbine` (FPMed), `Reservoir` with state (VMin/VMax), turbined and spilled `Waterway`s |
| `hinflw` | `Flow` inflows per scenario (historical years 1975–2014) |
| Wind / solar / biomass plants entered as hydro plants with resource series | hydro plants as in the source (run-of-river) |
| Deficit curve 10 % @ 1,054.63 US$/MWh, 90 % @ 2,796.66 US$/MWh | single `demand_fail_cost` = 1,054.63 US$/MWh |

## Simplified or not modelled

- **Inflows.**  The SDDP run (`CAUDALES 1`) samples synthetic ARP
  inflows; this case uses the 40 historical hydrologies 1975–2014 of
  `hinflw.dat` as scenarios.
- **Deficit.**  One deficit price (the first segment) instead of the
  two-segment curve.
- **Thermal unit commitment.**  Monthly blocks are not chronological, so
  start-ups, ramps and minimum up/down times are relaxed; GerMin applies
  only to must-run units.
- **Hydro physics.**  Head-dependent production factor, evaporation,
  filtration and non-controllable spill are not modelled; the mean
  factor (FPMed) is used.  The inflow of 16 out-of-service stations
  with no in-service downstream plant leaves the system.
- **Policy.**  No external future-cost function; gtopt builds its own
  SDDP policy over the 192 months, with no boundary future cost.
- Two small-plant aggregates (`MEN_CONEXION`, `MENPROYECCIO`) have a
  monthly `pmax` slightly above their nominal capacity in a few months,
  as in the source.

## Data terms

The UPME publishes no licence or reuse terms for its SDDP databases, and
does not host this one publicly.  The source files are therefore not
redistributed; only the gtopt case derived from them is, with
attribution.  The UPME keeps all rights; this repository grants no
licence over the data.  The case is not an official UPME product.
Removal on request of the rights holder (see
[`DISCLAIMER.md`](../../../LICENSING.md#removal-requests)).

Attribution: *"Source: UPME (Unidad de Planeación Minero Energética,
Colombia), SDDP database of the Plan de Expansión de Referencia
Generación – Transmisión 2015-2029, scenario 12; converted to gtopt by
the gtopt authors."*

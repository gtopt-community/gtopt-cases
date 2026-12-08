# cndc_sin_2025 — Bolivian SIN, year 2025, monthly typical days with unit commitment

> [!WARNING]
> Provided **AS IS**, not validated by the CNDC, which keeps all rights
> over the data.  See the [disclaimer](../../../DISCLAIMER.md).

> [!NOTE]
> **Built from public CNDC publications, not from the CNDC SDDP
> database.**  The CNDC medium-term programming database (SDDP/NCP), its
> PowerFactory network and the plans behind the agents' login ("Acceso
> MEM") were **not** used.  The network, plants, demand and inflows are
> rebuilt from the public statistics and the annual report; parameters
> the CNDC does not publish (line reactances, transformer impedances,
> start costs, ...) are engineering assumptions, listed below.

A one-year model of the Bolivian *Sistema Interconectado Nacional* (SIN)
for 2025: the STI transmission network (500/230/115/69 kV) as a DC network,
thermal plants in commitment groups with per-plant gas supply limits,
hydro systems as energy-unit reservoirs fed by the 2025 CNDC inflows, and
wind, solar and biomass with their 2025 hourly shapes.  Each month is one
stage holding one chronological typical day of 24 hourly blocks (block
duration = days of the month).

| Field | Value |
|---|---|
| Case id | `bolivia/production_cost/cndc_sin_2025` |
| Horizon | 2025: 12 monthly stages × 24 hourly blocks (typical day, cyclic) = 288 blocks, 8,760 h, 1 scenario |
| Network | 103 buses, 133 branches (STI line sections + 500/230, 230/115, 230/69, 115/69 kV banks); DC, Kirchhoff, no losses; 50 Hz |
| Units | 44 generators: 20 thermal commitment groups (min output, start costs, min up/down; binary), hydro, wind, solar, biomass |
| Fuel | 10 gas fuels (one per plant), 1.23 US$/MMBtu (2025 declared mean without VAT), monthly supply cap per plant |
| Storage | 6 hydro systems as energy-unit reservoirs (1 unit = 1 GWh): Corani, Zongo, Taquesi, Miguillas, San Jacinto, Misicuni; Kanata and Quehata run-of-river |
| Demand | 65 withdrawal nodes; 11,181 GWh (CNDC 2025: 11,176 GWh) |
| Method | monolithic MIP (`scale_objective` 1000, `demand_fail_cost` 1000 US$/MWh) |

## Source

| Input | Source (publisher: CNDC, Comité Nacional de Despacho de Carga) | URL | Public |
|---|---|---|---|
| STI lines (kV, ends, conductor, MW rating, km), transformer banks (MVA) | *Memoria y Resultados de la Operación del SIN 2025*, capacity tables | <https://www.cndc.bo/wp-content/uploads/memorias/memyres_2025.pdf> | yes |
| Plant capacities, variable costs per unit / CC mode | same report (Cuadro 4, Gráfico 20) | same | yes |
| Node energies (injections, withdrawals) 2025 and 2026 | annual statistics `inretkw_2025.xlsx`, `inretkw_2026.xlsx` | <https://www.cndc.bo/estadisticas/> | yes |
| Gas use, heating value, declared gas price per plant | `consgas_2025.xlsx`, `pcalorifico_2025.xlsx`, `pgas_2025.xlsx` | same | yes |
| Hourly output per unit (SCADA), every day of 2025 | daily *Despacho de Carga Realizado* `dcdr_DDMMYY.zip` | same | yes |
| Hourly system demand, every day of 2025 | daily load curves `c_DDMMYY.zip` | same | yes |
| Weekly inflows and stored volumes 2002-2026 | `caudales_*`, `volumen_*` | same | yes |

The exact files (URL, sha256, size) are listed in
[`source_manifest.json`](source_manifest.json).  They are **not
redistributed** here (see [Data terms](#data-terms)); download them from
the URLs.  The intermediate tables extracted from them are in
[`case/derived/`](case/derived) (CSV, zstd-compressed when larger than
4 KiB).

## Assumptions (not published by the CNDC)

Confidence: H = official CNDC figure, M = derived from CNDC data with a
check, L = engineering assumption.

| Item | Value used | Conf. |
|---|---|---|
| Line reactance / resistance | from conductor type and length: X = 0.0628·ln(GMD/GMR) Ω/km at 50 Hz, GMD 8.8 m (230 kV), 4.5 m (115 kV), 2.5 m (69 kV); 500 kV 0.28 Ω/km (4-bundle); ≈ 0.42 Ω/km at 230 kV | L |
| Transformer impedance | 12 % (500/230), 10 % (230/x), 8 % (115/69) on own MVA base | L |
| Busbars of one substation joined by sub-2 km ties (Entre Ríos, Santiváñez 2, Santa Cruz 69 kV) | merged into one bus | M |
| CRE 69 kV ring | one equivalent tie Guaracachi-Urubó 69 kV | L |
| Thermal pmax / min stable output | 2025 SCADA maximum / 5th percentile while online | M |
| Heat rate per plant | 2025 gas use × heating value / 2025 SCADA energy | M |
| Start costs, minimum up / down times | typical values per technology (CC 3,000 US$ and 4 h; GT 500 US$ and 1 h) | L |
| Gas supply limit | per plant and month, 2025 observed use × (1 + margin) | M/L |
| Hydro energy factor k (GWh/hm³) and storage | 2025 calibration of plant energy against inflows; storage = historical maximum useful volume × k | M |
| Spillway capacity | Misicuni 180 m³/s (press statement of the operator, Los Tiempos 2022-04-08); others 6000 m³/s default | M / L |
| Hourly demand per node | node monthly share × system hourly curve | L |

## How to run

Results are never written into this repository: run from an output
directory outside it.

```bash
ulimit -c unlimited
REPO=$(git rev-parse --show-toplevel)      # this checkout
C=$REPO/bolivia/production_cost/cndc_sin_2025/case
OUT=~/gtopt-cases-out/bolivia/production_cost/cndc_sin_2025
mkdir -p "$OUT/output" && cd "$OUT/output"
gtopt "$C/cndc_sin_2025.json" --set input_directory="$C" -d . --solver highs
```

A MIP with 20 commitment groups over 288 blocks (about 227,000 rows and
445,000 columns).  Resources: its LP relaxation solves with HiGHS 1.16.1
in about 5 minutes on 2 threads (< 1 GB RAM); the MIP with HiGHS on 2
threads needs more than 15 minutes, so give it more threads or a
`solver_options.mip_gap`.

## Rebuild

`case/` was written by a Python builder (json + pandas) that is not yet
part of the public gtopt converters.  The derived tables in
`case/derived/` and `case/build_info.json` (per-plant thermal parameters,
hydro energy factors, spillway capacities with their sources) document
every number it used.

## Data terms

The operational, statistical and regulatory data that the CNDC
(*Comité Nacional de Despacho de Carga*) publishes on its portal are of
public access and may be reproduced citing the source,
<https://www.cndc.bo/>.  The CNDC is a public legal entity (non-state,
non-profit) in charge of administering the Bolivian Wholesale
Electricity Market with transparency.  The source files are not vendored
only to keep the repository small (URLs and sha256 in
`source_manifest.json`); this repository grants no further licence over
the data.

Attribution: *"Source: CNDC (Comité Nacional de Despacho de Carga,
Bolivia), Memoria y Resultados de la Operación del SIN 2025 and 2025
operating statistics, www.cndc.bo; converted to gtopt by the gtopt
authors, with the engineering assumptions listed in the case README."*

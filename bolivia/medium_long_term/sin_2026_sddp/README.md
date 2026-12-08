# sin_2026_sddp — Bolivian SIN, 2026, SDDP base for cross-border cases

> [!WARNING]
> Provided **AS IS**, not validated by the CNDC or the Ministerio de
> Hidrocarburos y Energías.  Not
> a reference for official operation scheduling or for financial
> analysis.  See the [disclaimer](../../../DISCLAIMER.md).

> [!NOTE]
> **Built from public CNDC publications, not from the CNDC SDDP
> database.**  The CNDC medium-term programming database (SDDP/NCP), its
> network model and the plans behind the agents' login were **not**
> used.  Parameters the CNDC does not publish (line reactances,
> transformer impedances, start costs, ...) are engineering assumptions,
> listed below.  The source files are not vendored, to keep the
> repository small (see [Data terms](#data-terms)); `fetch_sources.py`
> downloads them.

The Bolivian *Sistema Interconectado Nacional* (SIN) for calendar year
2026, as it enters the gtopt multi-country case Chile-Bolivia: same
network, units, hydrology, initial and final conditions, reservoir
operating rules and SDDP setup, **without any interconnector and
without Chile**.  A hydrothermal SDDP case: 6 regulating reservoirs in
energy units, thermal plants burning one system gas supply, wind, solar
and biomass with hourly shapes.

| Field | Value |
|---|---|
| Case id | `bolivia/medium_long_term/sin_2026_sddp` |
| Case file | `case/sin_2026.json` (+ three cascade level files) |
| Horizon | 2026: 12 monthly stages = 12 SDDP phases, 9 load blocks per month (108 blocks, 8,760 h) |
| Hydrologies | 16 equiprobable scenarios; each carries the CNDC inflows of one Bolivian historical year (`case/scenario_inflow_years.csv`); 16 apertures, sorted wettest to driest per phase |
| Network | 103 buses, 133 branches (STI 500/230/115/69 kV line sections and transformer banks), 50 Hz, DC with Kirchhoff (`node_angle`), `tangent_signed_flow` losses |
| Units | 44 generators: 20 thermal (commitment groups, LP-relaxed), 12 hydro, 4 biomass, 8 wind / solar / other renewables (12 generator profiles); 6 reservoirs, 11 turbines, 5 flow rights |
| Fuel | one system gas fuel, 1.23 US$/MMBtu (MHE plan price 1.13 US$/MPC without VAT), monthly supply cap from the plan's 5.4 MMm³/day for power in 2026 |
| Demand | 65 withdrawal nodes, 11,406 GWh in 2026 (CNDC 2026 actual January-October + November-December 2025 x year-to-date growth 2.0 %) |
| LP (`--lp-only`, full network) | 353,376 rows, 552,672 cols, 1,053,312 nnz over 192 (scene, phase) LPs (gtopt development revision `70769bdf49`) |
| Method | `cascade` of SDDP levels (below); `scale_objective` 1000, unserved energy 1000 US$/MWh |

## Model

- **Network**: STI lines of the CNDC *Memoria y Resultados 2025*
  capacity tables (kV, ends, conductor, MW rating, km) and the
  transformer banks (MVA); busbars of one substation joined by sub-2 km
  ties (Entre Ríos, Santiváñez 2, Santa Cruz 69 kV) are merged.
- **Thermal**: per plant / combined-cycle mode, CNDC 2025 variable costs,
  `pmax` = 2025 SCADA maximum, minimum stable output from 2025 SCADA, heat
  rates from 2025 gas use x heating value / energy; commitment groups with
  start costs and minimum up / down times, relaxed (`relax: true`) in
  this SDDP case.
- **Hydro**: Corani, Zongo, Taquesi, Miguillas, San Jacinto and Misicuni
  as energy-unit reservoirs (1 unit = 1 GWh; factor k in GWh/hm³ in each
  reservoir's `description`); Kanata and other plants run-of-river.
  Inflows: CNDC weekly inflow history 2002-2025 aggregated by month; each
  scenario takes the same calendar year when the record has it, the other
  scenarios a Bolivian year by quantile of annual inflow energy
  (`scenario_inflow_years.csv`).  Spill goes to the sink; Misicuni
  spillway 180 m³/s (statement of the operator, Los Tiempos 2022-04-08),
  6,000 m³/s elsewhere.
- **Initial / final volumes**: initial volumes of 2 January 2026 (CNDC
  weekly volume record); final volume = initial, soft (`efin_cost`
  120,000 US$/GWh).
- **Operating rules** (`*.pampl`, flow rights `BO_FR_*`):
  - Misicuni (`misicuni.pampl`, `misicuni_linear_rule.pampl`): SEMAPA
    drinking water (minimum 0.50 m³/s, target 0.65 m³/s), ecological flow
    0.20 m³/s, Chijllawiri community compensation (minimum 0.181 m³/s),
    irrigation of the Ramales (hard part 0.361 m³/s, storage-linked
    minimum), minimum operating level 26.66 hm³, drought guard 50.54 hm³,
    flood guard 162.6 hm³ (December-March), and the volume-linked caps of
    the emergency (<= 54.8 hm³) and scarcity (<= 92.5 hm³) stages as a
    linear rule (concave hull).  Source: *Lineamientos de Gestión y
    Protocolo ... del Sistema Múltiple Misicuni* (2019) and Empresa
    Misicuni reports.
  - San Jacinto (`san_jacinto.pampl`): irrigation canal 1.71 m³/s
    May-November (PROMETA / GAD Tarija dam register 2022).
- **Demand**: node share of the CNDC node energies x CNDC hourly system
  load shape (2025), blocks of the shared grid (Bolivia clock UTC-4).
- **Wind / solar / biomass**: 2025 CNDC hourly output shapes.

### Assumptions (not published by the CNDC)

Confidence: H = official figure, M = derived from CNDC data with a check,
L = engineering assumption.

| Item | Value used | Conf. |
|---|---|---|
| Line reactance / resistance | from conductor and length, X = 0.0628 ln(GMD/GMR) Ω/km at 50 Hz (GMD 8.8 / 4.5 / 2.5 m at 230 / 115 / 69 kV); 500 kV 0.28 Ω/km; 230 kV floor 0.2962 Ω/km | L |
| Transformer impedance | 12 % (500/230), 10 % (230/x), 8 % (115/69) on own MVA | L |
| Start costs, minimum up / down | typical per technology (CC 3,000 US$, 4 h; GT 500 US$, 1 h) | L |
| Hydro factor k and storage | 2025 calibration of plant energy against inflows; storage = historical maximum useful volume x k | M |
| Spillway capacity | Misicuni 180 m³/s (M); others 6,000 m³/s (L) | M / L |
| Hourly demand per node | node monthly share x system hourly shape | L |
| Gas supply | one system cap from the MHE plan (5.4 MMm³/day, 920 BTU/ft³) | M |
| Months missing in the inflow record | filled with the monthly mean ratio to the Corani series over the common years (Misicuni and San Jacinto: short records) | L |

## Files

- `case/sin_2026.json` — planning (options, simulation, system).
- `case/sin_2026.L0_1node.json`, `case/sin_2026.L1_r03.json`,
  `case/sin_2026.L2_full_u1.json` — systems of the reduced cascade levels.
- `case/<Class>/*.parquet` — time-varying inputs, long format.
- `case/*.pampl` — reservoir operating rules.
- `case/scenario_inflow_years.csv` — Bolivian inflow year of each scenario.
- `case/solvers/` — solver parameter files.
- `source_manifest.json` — every public source file (URL, sha256, size,
  fetch date); `fetch_sources.py` downloads and checks them.

No results, logs or solver outputs are included.

## How to run

The authors solve national systems with **CPLEX** (`--solver cplex`);
any gtopt LP plugin reads the case.  Run from an output directory outside
the repository.

```bash
ulimit -c unlimited
REPO=$(git rev-parse --show-toplevel)
C=$REPO/bolivia/medium_long_term/sin_2026_sddp/case
OUT=~/gtopt-cases-out/bolivia/medium_long_term/sin_2026_sddp
mkdir -p "$OUT/output" && cd "$OUT/output"
gtopt "$C/sin_2026.json" --set input_directory="$C" -d . --solver cplex
# LP build only
gtopt "$C/sin_2026.json" --set input_directory="$C" -d . --solver cplex --lp-only
```

SDDP setup in the case JSON: the same four-level cascade as
[`chile/medium_long_term/sen_interconnect_base`](../../../chile/medium_long_term/sen_interconnect_base/README.md#how-to-run)
(`L0_1node` transport 5-60 iterations, `L1_r03` ~30 % of the buses
transport 3-15, `L2_full_u1` full DC without line losses and 1 % demand
loss factor 3-8, `L3_full` base model 4-12; 16 stride apertures, multicut
cuts, `elastic_mode: multi_cut`, `alpha_min: 0`, `stationary_gap_ceiling`
0.40).  `--set method=sddp` runs one SDDP level on the full network;
`--set sddp_options.max_iterations=1` makes it a smoke run.

Resources: **medium** (16 scenes x 12 phases of a ~100-bus system).

To fetch the sources (outside the repository):

```bash
python3 fetch_sources.py ~/data/cndc_bolivia --no-daily   # annual, hydro, plan
python3 fetch_sources.py ~/data/cndc_bolivia              # + ~700 daily files
```

## Rebuild

`case/` is provided as built by a Python builder (json + pandas) that is
not part of the public gtopt converters; the model section and the
assumption table above document every number it used.  The country cut
(dropping Chile from the joint case) is
[`tools/split_country_case.py`](../../../tools/split_country_case.py).

## Data terms

- **CNDC** (<https://www.cndc.bo/>): the operational, statistical and
  regulatory data that the CNDC (*Comité Nacional de Despacho de Carga*)
  publishes on its portal are of public access and may be reproduced
  citing the source.  The CNDC is a public legal entity (non-state,
  non-profit) in charge of administering the Bolivian Wholesale
  Electricity Market with transparency.  The source files are not
  vendored only to keep the repository small: `source_manifest.json`
  lists them (URL, sha256) and `fetch_sources.py` downloads and checks
  them.
- **Ministerio de Hidrocarburos y Energías** (<https://www.mhe.gob.bo>),
  *Plan Eléctrico Referencial 2035*: no terms stated on the site; two
  figures are used (gas price, gas for power in 2026); the document is
  not redistributed.
- Reservoir rule documents (Empresa Misicuni, PROMETA / GAD Tarija,
  press): public documents, cited in `source_manifest.json`; only the
  rule values are used.

Attribution: *"Source: CNDC (Comité Nacional de Despacho de Carga,
Bolivia), Memoria y Resultados de la Operación del SIN 2025 and operating
and hydrological statistics, www.cndc.bo; Ministerio de Hidrocarburos y
Energías, Plan Eléctrico Referencial 2035; converted to gtopt by the
gtopt authors, with the engineering assumptions listed in the case
README."*  This repository grants no licence over the third-party data
beyond what their publishers allow.

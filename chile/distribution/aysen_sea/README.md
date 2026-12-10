# aysen_sea — Sistema Mediano de Aysén reconstructed from public data

> [!WARNING]
> Provided **AS IS**, without warranty; not validated by the SEC, the
> CNE, Edelaysén or any other publisher of the data, who keep all rights
> over their data.  A reconstruction, not the real network.  See the
> [disclaimer](../../../DISCLAIMER.md).

This case was first published in the gtopt repository
(`cases/aysen_sea`, gtopt v1.3.0); the inputs here are the same files
(gtopt commit `b5f901180e37bca92f300d54fa862102385276e4`), without the
solver outputs of that folder.

The Sistema Mediano de Aysén (SEA, Edelaysén, Chile) as one year of
operation (2024, 22 representative blocks): the 33 / 23 kV backbone,
every plant of the system, and 12 distribution feeders (2 891 buses)
rebuilt from public data with
[`gridrecon2gtopt`](https://github.com/gtopt-community/gtopt/blob/master/docs/scripts/gridrecon2gtopt.md).  No network
model of the feeders is published: the routes, conductors and loads
are a **reconstruction**, checked against the published system totals
(see [Validation](#validation)).  The case shows how gtopt couples a
DC transmission zone with LinDistFlow distribution feeders, and how the
three network models compare on the same system.

## The system

- **Backbone** (DC zone in the mixed model): Tehuelche, Divisadero and
  Baguales (23 kV, Coyhaique), Lago Atravesado (two 23 kV circuits to
  Tehuelche), Alto Baguales (wind), the 96 km Aysén – Baguales 33 kV
  line with the San Víctor tap, Chacabuco, Villa Ortega, Mañihuales,
  Ñireguao and El Gato (33 kV), and the 33/23 kV transformers at
  Baguales and Aysén.  The 33 kV lines that carry rural feeders are cut
  into 10 km sections whose taps feed them.  23 backbone buses.
- **Plants** (CNE capacity and technology): Tehuelche diesel (11.3 MW)
  and its provisional units (6.4 MW), Chacabuco diesel (9.7 MW), Aysén
  hydro (6.6 MW) and diesel (2.8 MW), Lago Atravesado hydro (10.5 MW),
  San Víctor hydro (3 MW), Mañihuales diesel (1.6 MW), Alto Baguales 2
  wind (1.8 MW); embedded in the feeders: Monreal hydro (3 MW), El
  Blanco solar (3 MW), Puerto Ibáñez diesel (0.4 MW).  Diesel cost =
  litres per MWh of 2024 (CNE fuel workbook) × 1 USD/l + 12 USD/MWh.
  No import: Tehuelche is the reference bus, so diesel serves what
  hydro, wind and solar cannot.
- **Feeders**: 801, 802, 821 and 806 (Puerto Aysén), 804, 805, 809,
  826, 827, 828 (Coyhaique), 815 (Mañihuales), 829 (Villa Ortega –
  Ñireguao – El Gato).  806, 815 and 829 run along 33 kV lines and are
  split by their nearest tap.  1 743 loaded distribution transformers.
- **Blocks**: 20 k-means clusters of the 8 784 hours of 2024 plus the
  peak and the minimum hour; per block a demand factor and the wind,
  solar and hydro availability.

## How the case is built

`gridrecon2gtopt build --config source/sea.json` turns public layers
into the gtopt case in these steps (assumptions in
[Assumptions](#assumptions), sources in [Sources](#sources)):

1. **Backbone.**  Substations, 23 / 33 kV lines and their ratings from
   the CNE AMEBA model of the 2022-26 SSMM tariff study; impedances
   from the 2018-22 line table; 33/23 kV transformers at Baguales and
   Aysén.  The 33 kV lines that carry rural feeders are cut into 10 km
   sections so each feeder hangs from its nearest tap.
2. **Plants.**  Every unit of the SEA from the CNE installed-capacity
   table (technology, MW), placed at its substation or, for the
   embedded plants, at the nearest feeder bus.  Diesel cost from the
   CNE 2024 fuel workbook (litres per MWh × 1 USD/l + 12 USD/MWh).
3. **Distribution transformers.**  The 3 457 Edelaysén transformers of
   the SEC layer (kVA, pole coordinates, feeder id), kept for the 12
   feeders of the SEA; customers per transformer from the aggregated
   `Empalme` layer.  1 743 of them carry load.
4. **Feeder routes.**  For each feeder, a Steiner tree over the
   OpenStreetMap road graph joins its transformers to the feeding
   substation; every tree edge becomes a line, every junction a bus
   (2 891 buses in all).
5. **Conductors.**  Each section is sized by the kVA downstream of it
   (design factor 0.6) from the conductor sizes that dominate the SEC
   VNR inventory of Edelaysén.
6. **Loads.**  The 2024 regulated sales of each comuna group (CNE
   Energía Abierta) are spread over its transformers: low-voltage
   energy by customers, high-voltage energy by the kVA of dedicated
   transformers; power factor 0.95.
7. **Blocks.**  The hourly year 2024 (the AMEBA 2020 hourly demand
   shape scaled to the CNE daily gross generation; the AMEBA wind and
   solar shapes scaled to the CNE daily energy; hydro from the CNE
   daily hydro energy) is grouped by k-means into 20 blocks, plus the
   peak and the minimum hour as one-hour blocks (`source/sea_blocks.csv`).
8. **Variants.**  The same network is written as the mixed DC +
   LinDistFlow case, the all-LinDistFlow case and the 23-bus DC
   equivalent (see [Network variants](#network-variants)).
9. **Calibration and validation.**  The loads are scaled so that the
   model serves the published regulated sales; `gridrecon2gtopt
   validate` compares energy, peak and losses with the published
   system totals (`source/sea_published.json`).

![The SEA network](figures/sea_network_map.png)

*The SEA network (backbone and the 12 reconstructed feeders) on
geographic coordinates.*

![Coyhaique network on OpenStreetMap](figures/coyhaique_network_osm.png)

*Coyhaique: 23 kV and 33 kV backbone, the eight Coyhaique feeders
(23 kV; transformers sized by kVA, with count and total MVA per feeder)
and the substations over an OpenStreetMap base map.  The secondary
voltage 0.4 kV (380/220 V) is the Chilean standard, assumed: the SEC
layer gives only kVA.*

## Network variants

| File | Variant | Transmission | Feeders | Size |
|------|---------|--------------|---------|------|
| `case/aysen_sea.json.zst` | **mixed** (main) | DC (`Bus.network_model = "dc"`, `ldf_voltage_max = 23`) | LinDistFlow, one area per feeding substation behind its boundary transformer `hd_<sub>` | 2 891 buses |
| `case/ldf/aysen_sea_ldf.json.zst` | all LinDistFlow | LinDistFlow | LinDistFlow | 2 891 buses |
| `case/dc_equiv/aysen_sea_dc.json` | DC equivalent | DC with losses, `ac_check = "report"` on every block | one equivalent load per feeding substation | 23 buses |

**The mixed model.**  Every bus is at the 23 kV case base (33 kV
impedances are referred to it), so the zone is set per bus: the
backbone buses carry `network_model = "dc"` and `ldf_voltage_max = 23`
leaves the unmarked feeder buses in the LinDistFlow zone (the per-bus
`network_model` acts only when `ldf_voltage_max` is set).  Each feeding
substation `<sub>` gets a medium-voltage bus `<sub>_mv`; the branch
`hd_<sub>` between them is the boundary (the HV/MV transformer, at the
LP's `w = 1` p.u. on the DC end; reactive exchange in the power-factor
band, `ldf_boundary_q = "pf_band"`).  No transformer impedance or tap
range is published: `hd_<sub>` is 0.01 + j0.05 Ω with an on-load tap
range of 0.95 – 1.05 (assumed).  Each `<sub>` carries
`reference_voltage = 1`, which gives the LinDistFlow AC check one
reference per area.

**Switching variants.**  The three files are complete cases; regenerate
them, or another variant, with

```bash
gridrecon2gtopt build --config source/sea.json --data-root <data> \
    --variant {mixed,ldf,dc_equiv} --parquet --name <name> -o <dir>
```

(`<data>` holds the public layers listed under [Sources](#sources)).
Within a case, `--set model_options.ldf_ac_check=slp` turns the AC
report into the sequential-LP correction of LinDistFlow.

## How to run

Results are never written into this repository: run from an output
directory outside it (here `~/gtopt-cases-out/<case id>`).  Needs gtopt
**1.3.0** or later.

```bash
ulimit -c unlimited
REPO=$(git rev-parse --show-toplevel)      # this checkout
C=$REPO/chile/distribution/aysen_sea/case
OUT=~/gtopt-cases-out/chile/distribution/aysen_sea
mkdir -p "$OUT"/{mixed,ldf,dc} && cd "$OUT"
# DC equivalent, 23 buses (under a second)
(cd dc && gtopt "$C/dc_equiv/aysen_sea_dc.json" --set input_directory="$C/dc_equiv/aysen_sea_dc" -d . --write-out all)
# mixed DC + LinDistFlow, 2,891 buses (minutes)
(cd mixed && gtopt "$C/aysen_sea.json.zst" --set input_directory="$C/aysen_sea" -d . --write-out all)
# all LinDistFlow (minutes)
(cd ldf && gtopt "$C/ldf/aysen_sea_ldf.json.zst" --set input_directory="$C/ldf/aysen_sea_ldf" -d . --write-out all)
gridrecon2gtopt validate --case-dir "$C" --results mixed --energy \
    --substations Tehuelche Divisadero Baguales Aysen Chacabuco
```

LP sizes: the mixed and all-LinDistFlow variants are one LP of about
1.42 M columns and 0.95 M rows (minutes with HiGHS on one core); the DC
equivalent about 11 k columns and 3 k rows.  Any LP solver plugin works
(`gtopt --solvers`); HiGHS is the open-source reference.

## Operation results (HiGHS)

Made from the gtopt v1.3.0 results of this case solved with HiGHS (open
source): dispatch and demand of the mixed variant, marginal costs (bus
duals) of the DC-equivalent variant, which has losses.  The figure
labels are in Spanish.

![Operation 2024 by block](figures/sea_operation_2024.png)

*Year 2024 in the 22 representative blocks, sorted by demand (block
width = hours of the year): dispatch by technology and total demand
[MW], marginal cost at Tehuelche and its range over the 23 backbone
buses [USD/MWh], and annual energy: generation 170.4 GWh (hydro 55 %,
diesel 38 %, wind 4 %, solar 3 %), demand 161.4 GWh, losses 9.0 GWh;
demand-weighted marginal cost at Tehuelche 264 USD/MWh (diesel sets
the price almost every hour).*

![Typical day by season](figures/sea_typical_day_by_season.png)

*Typical day per season (December–February summer, …), built from the
same block results: each hour of 2024 takes the result of its block
(the k-means assignment of the build, same seed), averaged by hour of
day within each season.  The hourly shape therefore comes from the
block assignment, not from an hourly solve.*

## Known limitations

- The model serves exactly the published regulated sales (the
  calibration); plant auxiliaries are not modelled.
- The 2017 published line impedances of the Chacabuco – Aysén and
  Villa Ortega – Mañihuales 33 kV lines imply high marginal losses, which
  shift diesel dispatch towards the local units; the real system has
  newer conductors or other dispatch criteria (unit commitment,
  reserves, voltage support).
- The assumed conductors and regulator of feeder 804 (Puerto Ibáñez,
  130 km) are weaker than the real ones.
- Voltage control along the long radial 33 kV lines is not published,
  so voltages at their far ends are not representative.

## AC validation: what is and is not checked

The mixed model has a known gap: no AC check covers its DC backbone yet.

- **mixed** (`ldf_ac_check`): the LinDistFlow AC check runs on the
  LinDistFlow zone only — every feeder area, each from its feeding
  substation held at 1 p.u. (the `reference_voltage` of `<sub>`).
  The DC zone (backbone lines, plant buses) is **not** AC-checked:
  `ac_check` is skipped under `network_model = "lindistflow"`
  ("ac_check is for the DC network model"), and without a reference
  voltage in each LinDistFlow area the LinDistFlow check finds no
  reference and checks 0 blocks.  The backbone AC losses and voltages
  come from the DC-equivalent variant instead.
- **all LinDistFlow** (`ldf_ac_check`): one AC power flow of the whole
  system (2 891 buses, every line) per block; no island is skipped.
- **DC equivalent** (`ac_check = "report"`, `ac_check_blocks = "all"`):
  the backbone with the feeders as loads, one island, every block.

## Assumptions

Every item below is a modelling choice, not published data:

1. **Feeder routes** — Steiner trees over the OpenStreetMap road graph
   joining the transformers of each feeder (SEC feeder id); real
   routes cross fields, follow other roads or are underground.
2. **Conductors** — sized by downstream kVA (design factor 0.6) from a
   catalogue of the sizes that dominate the SEC VNR inventory of
   Edelaysén; trunks of feeders above 500 kVA are Al 120 mm² for the
   first 8 km.
3. **Loads** — the 2024 regulated sales of Coihaique + Río Ibáñez
   (feeders 804, 805, 809, 826–829) and of Aisén (801, 802, 806, 815,
   821), spread over the transformers: low-voltage energy by customers,
   high-voltage energy by the kVA of the dedicated transformers; one
   block shape for all loads (the AMEBA 2020 hourly demand scaled to
   the CNE 2024 daily generation); power factor 0.95 (assumed).
4. **Backbone** — topology and ratings of the CNE SSMM 2022-26 AMEBA
   model; impedances of the CNE SSMM 2018-22 line table (per unit on an
   inferred 100 MVA base); Baguales – Divisadero 23 kV (8 km) as Cu 2/0;
   33/23 kV transformers 6.5 MVA, z = 0.8 % + j7 %; the San Víctor
   9.5 km spur and the Farellones branch are not modelled; bus
   locations of Divisadero and Ñireguao from OpenStreetMap features
   assumed to be them.
5. **Regulator on 804** — the 130 km Balmaceda feeder gets a step
   regulator (±10 %) at 35 km on its trunk; its existence and setting
   are not published.
6. **Boundary transformers** `hd_<sub>`: 0.01 + j0.05 Ω, taps 0.95 – 1.05.
7. **Plants** — hydro availability = the CNE daily hydro energy over the
   installed hydro capacity, flat within the day (the real dispatch,
   used as availability: it calibrates rather than predicts hydro);
   wind and solar = the AMEBA hourly shapes scaled to the CNE daily
   energy; diesel at 1 USD/l; reactive range ±0.5 × pmax; no unit
   commitment, no voltage set points.
8. **Not modelled** — the separate systems of General Carrera and
   Palena, low-voltage networks, plant auxiliaries.

## Sources

- **SEC / Ministerio de Energía, piloto Esri Chile** — distribution
  transformers (`TRANSFORMADOR_DISTRIBUIDORA`: kVA, pole coordinates,
  feeder) and per-transformer customer counts (aggregates of the
  `Empalme` layer; no customer rows are in this case):
  <https://experience.arcgis.com/experience/4a78489b911f438ca443b978e4a35e7a/>,
  <https://services6.arcgis.com/n6f6pwEWjiuZeR3f/arcgis/rest/services/TRANSFORMADOR_DISTRIBUIDORA/FeatureServer/0>.
- **CNE, Sistemas Medianos** — tariff studies of SM Aysén (AMEBA
  model of the 2022-26 study, line tables of the 2018-22 study):
  <https://www.cne.cl/tarificacion/electrica/tarificacion-sistemas-medianos/>;
  daily gross generation
  <https://www.cne.cl/wp-content/uploads/2025/03/Generacion_Bruta_SSMM.xlsx>;
  fuel use
  <https://www.cne.cl/wp-content/uploads/2026/08/Consumos-de-Combustibles-SSMM.xlsx>.
- **CNE, Energía Abierta** — installed capacity and regulated billing
  per comuna: <https://energiaabierta.cl/categorias-estadistica/electricidad/>.
- **Ministerio de Energía / SMA IDE** — plant and SEA line layers:
  <https://ideserver.sma.gob.cl/arcgis/rest/services/IDE/Energia/MapServer>.
- **OpenStreetMap** — roads, places and substations,
  © OpenStreetMap contributors, <https://www.openstreetmap.org/copyright>.

`source/` holds the config and the derived inputs (block table, plant
list, published figures); `case/derived/` the per-transformer,
per-feeder and per-segment tables the build wrote (no customer-level
data; the two large ones zstd-compressed).

## Licence

The feeder routes, and so the bus and line arrays of the LinDistFlow
variants, are derived from OpenStreetMap data, © OpenStreetMap
contributors.  This case is therefore a derived database made
available under the [Open Database License (ODbL 1.0)](https://opendatacommons.org/licenses/odbl/1-0/):
you may use, share and adapt it, attributing OpenStreetMap and the
Chilean public sources above, and a database you derive from it must
be shared under the ODbL as well.  The SEC, CNE and Ministerio de
Energía data are public data of the Chilean state, used with
attribution.

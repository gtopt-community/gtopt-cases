# Chile — transmission + distribution: Sistema Mediano de Aysén (SEA)

> [!WARNING]
> Provided **AS IS**, not validated by the publishers, who keep all
> rights over the data.  See the [disclaimer](../../DISCLAIMER.md).

| Case | System | Network | Needs |
|---|---|---|---|
| [`aysen_sea`](aysen_sea/README.md) | Sistema Mediano de Aysén (Edelaysén), 2024, 22 representative blocks | 33 / 23 kV backbone, every plant, 12 medium-voltage feeders (2,891 buses) | gtopt **1.3.0** or later |

The Aysén medium-size system is Chile's second system in gtopt, next to
the national SEN of the [other folders](../README.md).  It is a **hybrid
transmission + distribution** case: the backbone runs in the DC model,
every medium-voltage feeder in LinDistFlow (voltages, reactive power,
losses), and a Newton AC power flow checks the dispatch.  No network
model of the feeders is published: routes, conductors and loads are a
**reconstruction** from public data with gtopt's `gridrecon2gtopt`,
checked against the published system totals (energy, peak, generation
mix, losses).

## Where the case is

In [`aysen_sea/`](aysen_sea/README.md): `source/` holds the
`gridrecon2gtopt` configuration and inputs, `case/` the three network
variants.  Its README lists every source, every assumption, the
validation against the published 2024 figures and the known
limitations.

## How to run

```bash
ulimit -c unlimited
REPO=$(git rev-parse --show-toplevel)      # this checkout
C=$REPO/chile/distribution/aysen_sea/case
mkdir -p ~/gtopt-cases-out/aysen_sea && cd ~/gtopt-cases-out/aysen_sea
gtopt "$C/dc_equiv/aysen_sea_dc.json" --set input_directory="$C/dc_equiv/aysen_sea_dc" -d dc  # 23 buses, < 1 s
gtopt "$C/aysen_sea.json.zst" --set input_directory="$C/aysen_sea" -d mixed                   # DC + LinDistFlow, 2,891 buses
gtopt "$C/ldf/aysen_sea_ldf.json.zst" --set input_directory="$C/ldf/aysen_sea_ldf" -d ldf     # all LinDistFlow
```

The three files are the same system under three network models:

| File | Transmission | Feeders |
|---|---|---|
| `case/aysen_sea.json.zst` (main) | DC | LinDistFlow, one area per substation behind its HV/MV transformer |
| `case/ldf/aysen_sea_ldf.json.zst` | LinDistFlow | LinDistFlow |
| `case/dc_equiv/aysen_sea_dc.json` | DC with losses, AC check on every block | one equivalent load per substation |

## Sources

- **SEC / Ministerio de Energía** (piloto Esri Chile): geolocated
  distribution transformers (kVA, feeder) and per-transformer customer
  counts; only aggregates are used, no customer rows.
- **CNE, Sistemas Medianos**: tariff studies of SM Aysén (backbone
  model and line tables), daily gross generation and fuel use.
- **CNE, Energía Abierta**: installed capacity and regulated billing
  per comuna.
- **Ministerio de Energía / SMA IDE**: plant and line layers.
- **OpenStreetMap**: roads, places and substations, © OpenStreetMap
  contributors, under the ODbL.

The URLs, and the ODbL attribution and share-alike terms of the
OSM-derived routes, are in the case README.

<sub>**Terms.**
**AC check**: an AC power-flow run on the dispatch to verify voltages, reactive power and losses.
**LinDistFlow**: a linear power-flow model for radial distribution feeders.</sub>

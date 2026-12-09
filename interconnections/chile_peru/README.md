# <img src="https://flagcdn.com/w40/cl.png" width="28" align="absmiddle" alt="🇨🇱"> <img src="https://flagcdn.com/w40/pe.png" width="28" align="absmiddle" alt="🇵🇪"> Chile – Peru (SEN + SEIN)

> [!WARNING]
> Provided **AS IS**; the data publishers (CEN, COES) keep all rights.
> See the [disclaimer](../../DISCLAIMER.md).

**Status: inputs published** (S0 and HVDC 1500 MW; results to follow).

One calendar year (2026), 12 monthly stages = 12 SDDP phases (9 blocks
each, 108 blocks, 8,760 h), the Chilean SEN of the CEN PLP medium-term
programme and the Peruvian SEIN of the COES SDDP base case 2026 on one
joint block structure (each system keeps its own hours per block,
`joint_blocks.csv`), 16 historical hydrologies paired by calendar year
(scenario uid = year: 2021, 1970, 1978, 1993, 2001, 2011, 2013, 2015,
1969, 1979, 1980, 1982, 1985, 1987, 2009, 2019; `scenario_schedule.csv`),
element names prefixed `CL_` / `PE_`: 511 buses, 657 lines (+ the link),
2,037 generators, 272 demands, 70 reservoirs, 68 batteries.

Each national part is the national base already published here, with
the same transformations (hard operating rules, strict storage floors,
small Peruvian reservoirs, network corrections):

- Chile: [`chile/medium_long_term/sen_interconnect_base`](../../chile/medium_long_term/sen_interconnect_base/README.md)
  (CEN PLP 5-year base, sources in
  [`plp_5y`](../../chile/medium_long_term/plp_5y/README.md));
- Peru: [`peru/medium_long_term/coes_mrfo_interconnect_base`](../../peru/medium_long_term/coes_mrfo_interconnect_base/README.md)
  (COES MRFO 2026-2029, sources in
  [`coes_mrfo_2026-2029`](../../peru/medium_long_term/coes_mrfo_2026-2029/README.md)).

Those READMEs describe every step (conversion, calendar, network,
operating rules, end-of-horizon volumes).  The national bases are the
`clpe_S0` case below cut by country with
[`tools/split_country_case.py`](../../tools/split_country_case.py).

## Variants

| Variant | Link | Status |
|---|---|---|
| [`clpe_S0/`](clpe_S0/) | no link (both systems isolated, same calendar) | inputs published |
| [`clpe_S2_HVDC1500/`](clpe_S2_HVDC1500/) | Kimal (CL, 500 kV) – Montalvo (PE, 500 kV), ±500 kV HVDC, 1500 MW, in service all year | inputs published |
| `B2B200` | Parinacota (CL) – Los Héroes (PE), 200 MW HVDC back-to-back (AF-Mercados 2019) | planned, not yet built |
| `HVDC1000` | Kimal – Montalvo, 1000 MW HVDC (U. de Chile 2017; CNE 2015) | planned, not yet built |

1500 MW is the upper end of the 1000-1500 MW range of the Universidad
de Chile 2017 thesis (see [`../links_catalogue.json`](../links_catalogue.json)).
The link is a DC line (Peru runs at 60 Hz): no reactance, a controllable
flow, lossless (R = 0), modelled like the Kimal - Lo Aguirre HVDC of the
CEN PLP cases.  No link costs are given here.

## Operating rules

The `*.pampl` files are the national rules: `cl_colbun_floor.pampl`
(Chile: state-linked Colbún floor of the Maule savings agreement) and
`class_a.pampl`, `pe_hard.pampl`, `dry_fmin.pampl` (Peru).  The hard
parts of the Peruvian rules come from a perfect-foresight screen of each
variant, so `pe_hard.pampl` differs between the two variants in two
July parameters (Junín and Electroperú lagoons rule curves).

## Files (per variant)

- `case.json.zst` — planning (options, simulation, full-network system,
  level `L3_full`).
- `case.L0_2node.json.zst`, `case.L1_r03.json.zst`,
  `L2_full_u1.system.json.zst` — systems of the reduced cascade levels;
  `case.L*.{aggregator,busmap,linemap,state_map}.csv[.zst]` document the
  network reductions (gtopt does not read them).
- `<Class>/*.parquet` — time-varying inputs, long format.
- `*.pampl` — operating rules; `solvers/` — solver parameter files.
- `stages.csv`, `joint_blocks.csv`, `scenario_schedule.csv.zst` —
  calendar, joint blocks and the hydrology of each country per scenario.

Files the two variants share are symlinks into `clpe_S0/`.  No results,
logs or solver outputs are included.

## How to run

Run a variant from its folder (`input_directory` is `.`) and write the
output outside the repository.  gtopt reads the `.json.zst` files
directly (gtopt-dev#857); with an older binary decompress the four JSON
files first (`zstd -d *.json.zst`).

```bash
ulimit -c unlimited
cd interconnections/chile_peru/clpe_S2_HVDC1500
OUT=~/gtopt-cases-out/interconnections/chile_peru/clpe_S2_HVDC1500
gtopt case.json.zst --set output_directory="$OUT"
# LP build only (checks the inputs, no solve)
gtopt case.json.zst --set output_directory="$OUT" --lp-only
```

SDDP setup in the case JSON (`"method": "cascade"`): `L0_2node` (one
node per country, transport, 5-60 iterations), `L1_r03` (about 30 % of
the buses, transport, 3-15), `L2_full_u1` (full DC network without line
losses, 1 % demand loss factor, 2-4), `L3_full` (full network, Kirchhoff
`node_angle`, line losses, 4-12); 16 stride apertures, multicut cuts,
`stationary_gap_ceiling` 0.40; each level inherits the cuts of the
previous one.  `--set method=sddp` runs one SDDP level on the full
network; `--set sddp_options.max_iterations=1` makes it a smoke run.

Resources: **large** (16 scenes x 12 phases per level; the full-network
LP build alone takes about 3 GiB; 16+ cores and 32+ GB RAM recommended).

## Data terms

CEN and COES data: public publications of the system operators, which
keep the rights; see [`THIRD_PARTY_DATA.md`](../../THIRD_PARTY_DATA.md)
and the national base READMEs for the attribution text.  Link
parameters: [`../links_catalogue.json`](../links_catalogue.json), with
the public source of each value.

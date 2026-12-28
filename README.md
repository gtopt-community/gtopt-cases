# gtopt-cases

**Real power-system cases, ready to run with
[gtopt](https://github.com/gtopt-community/gtopt).**  From a one-hour DC
OPF to a 23-year hydrothermal SDDP, the transmission planning bases of
the Chilean system operator and a transmission + distribution model of
the Aysén medium-size system, built from data published by system operators
and research groups, plus standard benchmark systems.  Needs gtopt
**1.5.0 or later** (large case JSONs are `<name>.json.zst`)
([releases](https://github.com/gtopt-community/gtopt/releases)).

> [!WARNING]
> The cases are provided **AS IS**, without warranty of any kind.  They
> were built with gtopt's own converters and checked only as far as the
> gtopt authors can; they are **not validated by the institutions that
> published the data**, and they must not be used as a reference for
> official operation, planning or financial analysis.  All rights to the
> source data remain with their publishers (AEMO, CNDC, CEN, AMM, EOR,
> COES, UPME, the SEM Committee, R. Korab / MATPOWER, and the authors of
> the US test-system and benchmark data); no licence over that data is granted here beyond the open
> licences under which some benchmark data are published.  Read the [disclaimer](DISCLAIMER.md) and
> [licensing](LICENSING.md) before using any case.

## Contents

- **[Real systems](#countries)** from the countries below (Australia, Bolivia,
  Chile, Colombia, Guatemala, Ireland, Peru, Poland, United States): unit commitment and dispatch,
  hydrothermal SDDP, transmission planning bases, DC OPF and a hybrid
  transmission + distribution system (Aysén, Chile), built from data
  published by system operators and regulators.
- **[Benchmark cases](#benchmark-cases)**: standard test systems (IEEE /
  PGLib-OPF), example systems of other tools (UnitCommitment.jl, NREL
  Sienna, NREL-118) and published case studies (clustered unit
  commitment, IEEE 39 and 118 buses), to compare gtopt with other
  models.

## Countries

Nine countries so far, plus cases that interconnect them. Each one
has its own folder with a README that describes the power system, the
publisher of the data and the cases. The table says, for each system,
what it is, who operates or regulates it, and what each case is.

| Country | System | Cases |
|---|---|---|
| <img src="https://flagcdn.com/w40/au.png" width="28" align="absmiddle" alt="Australia"> [**Australia**](australia/README.md) | **[National Electricity Market (NEM)](australia/README.md)**: the interconnected grid and wholesale market of eastern and southern Australia (Queensland, New South Wales, Victoria, South Australia, Tasmania), operated by [AEMO](https://www.aemo.com.au) | • four one-week hourly dispatches of 2027, one per season, with 15 sub-regions and the renewable energy zones, from AEMO's 2026 Integrated System Plan (PLEXOS, Step Change scenario)<br>• two expansion-planning prototypes, FY2028–FY2030 |
| <img src="https://flagcdn.com/w40/bo.png" width="28" align="absmiddle" alt="Bolivia"> [**Bolivia**](bolivia/README.md) | **[National Interconnected System (SIN)](bolivia/README.md)**: Bolivia's national grid, mostly gas-fired with hydro and growing solar and wind, operated by the [CNDC](https://www.cndc.bo) | • one-year production cost with unit commitment (2025, typical days per month), built from the CNDC public statistics<br>• one monthly SDDP of 2026, the national base of the cross-border cases |
| <img src="https://flagcdn.com/w40/cl.png" width="28" align="absmiddle" alt="Chile"> [**Chile**](chile/README.md) | **[National Electric System (SEN)](chile/README.md)**: Chile's main grid, a long hydrothermal system with large solar and wind shares from Arica to Chiloé, operated by the [Coordinador Eléctrico Nacional (CEN)](https://www.coordinador.cl) | • 14 daily operation programmes: the week-ahead hourly unit commitment and dispatch the operator publishes every day (PLEXOS); 14 more days as source data<br>• long-term hydrothermal programme (PLP): stochastic SDDP over 2, 5 and 23 years that sets the value of water in the reservoirs, with the Laja and Maule irrigation agreements<br>• two SDDP cases of 2026, the national base of the cross-border cases<br>• six cases of the 2027 transmission expansion planning process (PET 2027) |
| <img src="https://flagcdn.com/w40/cl.png" width="28" align="absmiddle" alt="Chile"> [**Chile**](chile/distribution/aysen_sea/README.md) | **[Aysén medium-size system (SEA)](chile/distribution/aysen_sea/README.md)**: a small isolated system in Chilean Patagonia supplied by hydro, wind and diesel, regulated by the [SEC](https://www.sec.cl) and the [CNE](https://www.cne.cl) | • hybrid transmission + distribution model rebuilt from public data: high-voltage backbone in DC, 12 distribution feeders in LinDistFlow (2,891 buses), AC check of the dispatch |
| <img src="https://flagcdn.com/w40/co.png" width="28" align="absmiddle" alt="Colombia"> [**Colombia**](colombia/README.md) | **[National Interconnected System (SIN)](colombia/README.md)**: Colombia's hydro-dominated national grid; the case comes from the planning unit [UPME](https://www.upme.gov.co) of the Ministry of Mines and Energy | • one 16-year monthly SDDP on a single node, from the UPME 2015–2029 reference expansion plan (scenario 12) |
| <img src="https://flagcdn.com/w40/gt.png" width="28" align="absmiddle" alt="Guatemala"> [**Guatemala**](guatemala/README.md) | **[National Interconnected System (SNI)](guatemala/README.md)**: Guatemala's grid, operated by the wholesale market administrator [AMM](https://www.amm.org.gt) and connected to the Central American regional market run by the [EOR](https://www.enteoperador.org) | • daily and weekly dispatch programmes (PSR NCP)<br>• six network snapshots of the AMM long-term study, for power flow (PSS®E)<br>• six annual hydrothermal SDDP programmes (PSR SDDP) |
| <img src="https://flagcdn.com/w40/ie.png" width="28" align="absmiddle" alt="Ireland"> [**Ireland**](ireland/README.md) | **[Single Electricity Market (SEM)](ireland/README.md)**: the all-island market of Ireland and Northern Ireland, one price zone with a high wind share and HVDC links to Great Britain, regulated by the [SEM Committee](https://www.semcommittee.com) and operated by [EirGrid](https://www.eirgrid.ie) and SONI | • four one-week unit commitments of 2025, one per season, from the SEM PLEXOS Forecast Model 2024–2032 (116 units)<br>• downloaded and converted on your machine |
| <img src="https://flagcdn.com/w40/pe.png" width="28" align="absmiddle" alt="Peru"> [**Peru**](peru/README.md) | **[National Interconnected Electric System (SEIN)](peru/README.md)**: Peru's national hydrothermal grid, operated by the [COES](https://www.coes.org.pe) | • four annual hydrothermal SDDP cases, 2026–2029, from the COES study that checks the firm reserve margin<br>• one SDDP of 2026, the national base of the cross-border cases |
| <img src="https://flagcdn.com/w40/pl.png" width="28" align="absmiddle" alt="Poland"> [**Poland**](poland/README.md) | **[Polish transmission system](poland/README.md)**: the 400/220/110 kV network of Poland at the winter 2007–08 evening peak, prepared by Roman Korab (Silesian University of Technology) and distributed with [MATPOWER](https://matpower.org) | • single-hour DC optimal power flow over 3,374 buses |
| <img src="https://flagcdn.com/w40/us.png" width="28" align="absmiddle" alt="United States"> [**United States**](usa/README.md) | **[US systems that represent a region](usa/README.md)**: synthetic or historical systems, none of them a real operator's network today; the section says which region each one stands for | • Texas, synthetic: ACTIVSg2000, a 2,000-bus grid drawn over the [ERCOT](https://www.ercot.com) footprint by Texas A&M (DC OPF)<br>• Western US, synthetic: ACTIVSg10k, 10,000 buses over the [WECC](https://www.wecc.org) footprint (DC OPF)<br>• Western US, reduced: the WECC 240-bus model with the 2018 fleet, one-hour DC OPF and an hourly week of 23–29 July 2018; the WECC 179-bus equivalent (DC OPF, recipe)<br>• US Southwest, synthetic: RTS-GMLC, the IEEE reliability test system placed there by NREL with real 2020 solar, wind and load profiles (day-ahead UC and 5-minute SCED)<br>• US Midwest, historical: IEEE 14, 30, 57 and 118 buses, portions of the [AEP](https://www.aep.com) system in 1961–62 (single-hour DC OPF)<br>• NREL-118, hybrid: the IEEE 118-bus network (historical AEP) with its generation fleet reconfigured as three regions of the US Western Interconnection ([WECC](https://www.wecc.org) 2024 Common Case) and hourly load, wind and solar series; one week (recipe)<br>• New England, historical: the 39-bus equivalent of the [ISO-NE](https://www.iso-ne.com) region (DC OPF)<br>• [PJM](https://www.pjm.com) examples: the 5-bus system of PJM training material (DC OPF) and the 3-bus example of PJM's 2017 fast-start pricing proposal (UC pricing) |
| <img src="https://flagcdn.com/w40/cl.png" width="28" align="absmiddle" alt="Chile"><img src="https://flagcdn.com/w40/pe.png" width="28" align="absmiddle" alt="Peru"> [**Chile – Peru**](interconnections/chile_peru/README.md) | **[SEN + SEIN interconnection](interconnections/chile_peru/README.md)**: the Chilean and Peruvian national systems coupled through a cross-border link, built from the Chilean (CEN) and Peruvian (COES) cases above | • monthly SDDP of 2026 without a link (reference)<br>• the same with a 1,500 MW HVDC link Kimal – Montalvo<br>• planned, not yet published: 200 MW back-to-back and 1,000 MW HVDC variants |
| <img src="https://flagcdn.com/w40/cl.png" width="28" align="absmiddle" alt="Chile"><img src="https://flagcdn.com/w40/bo.png" width="28" align="absmiddle" alt="Bolivia"> [**Chile – Bolivia**](interconnections/chile_bolivia/README.md) | **[SEN + SIN interconnection](interconnections/chile_bolivia/README.md)**: the Chilean and Bolivian national systems coupled through a cross-border link, built from the Chilean (CEN) and Bolivian (CNDC) cases above | • monthly SDDP of 2026 without a link (reference)<br>• the same with a 150 MW AC line Litio – Conchi |

<sub>**Terms.**
**SDDP**: Stochastic Dual Dynamic Programming, the method that plans the use of reservoirs over months or years under uncertain inflows and computes the value of water.
**UC**: unit commitment, deciding which plants are on in each hour, with start-up costs, minimum output and minimum up/down times (a mixed-integer problem).
**SCED**: security-constrained economic dispatch, the real-time dispatch (every 5 minutes in the US) that sets each committed plant's output within line limits.
**OPF**: optimal power flow, the least-cost dispatch that respects the network.
**DC OPF** uses the linear (DC) approximation of the network, active power only.
**AC check**: an AC power-flow run on the dispatch to verify voltages, reactive power and losses.
**LinDistFlow**: a linear power-flow model for radial distribution feeders.
**HVDC**: high-voltage direct current.
**PLEXOS**, **PSR SDDP / NCP**, **PSS®E**, **MATPOWER**: the commercial or open tools whose models the cases were converted from.
**PLP**: the CEN's long-term hydrothermal programme.
**ISP**: AEMO's Integrated System Plan.
**PET**: Chile's transmission expansion planning process.</sub>

### Model size

How large the systems are, counted as gtopt elements in the converted
cases: buses and lines of the network, generators (thermal, hydro,
wind, solar and, where the source models them, neighbouring markets as
price bids), demands, hydro reservoirs and batteries (including pumped
storage modelled as a battery).  The horizon is the period each case
simulates: one hour for the OPF and network snapshots, one week for
unit commitment and dispatch, and one to 23 years for the SDDP cases.
The Chilean `plp_2y` case is two years plus end-of-horizon fill stages.
`plp_23y` and the PET 2027 bases are 23-year horizons (276 monthly
stages, all in `source/`); to keep the repository small their committed
`case/` holds only the first year, and each case README gives the
`plp2gtopt` command that builds the full 23 years on your machine (drop
`-s 12`, e.g. `plp2gtopt -i source -o <out> -y 1 -a 0 --method sddp`).
Where a country has several cases the
table gives the range.  The Ireland figures describe the cases that
`tools/get_case.py fetch` builds locally, since its data are not
redistributed here.

| Country | Horizon | Buses | Lines | Generators | Demands | Reservoirs | Batteries |
|---|---|---:|---:|---:|---:|---:|---:|
| <img src="https://flagcdn.com/w40/au.png" width="28" align="absmiddle" alt="🇦🇺"> [Australia](australia/README.md) | 1 week (hourly) · 1 year (1 week per month) · 4 years (1 day per month) | 15 | 18 | 523–765 | 15–32 | 22 | 85–223 |
| <img src="https://flagcdn.com/w40/bo.png" width="28" align="absmiddle" alt="🇧🇴"> [Bolivia](bolivia/README.md) | 1 year (monthly typical days, hourly) · 1 year (monthly SDDP) | 103 | 133 | 44 | 65 | 6 | — |
| <img src="https://flagcdn.com/w40/cl.png" width="28" align="absmiddle" alt="🇨🇱"> [Chile](chile/README.md) | 1 week · 1 year · 2 years (+ fill) · 4.5 years · 23 years | 237–339 | 305–449 | 933–1,892 | 127–161 | 10–12 | 0–202 |
| <img src="https://flagcdn.com/w40/co.png" width="28" align="absmiddle" alt="🇨🇴"> [Colombia](colombia/README.md) | 16 years (monthly) | 1 | — | 170 | 1 | 27 | — |
| <img src="https://flagcdn.com/w40/gt.png" width="28" align="absmiddle" alt="🇬🇹"> [Guatemala](guatemala/README.md) | 1 hour · 1 week · 1 year | 461–877 | 519–955 | 75–230 | 116–261 | 0–44 | — |
| <img src="https://flagcdn.com/w40/ie.png" width="28" align="absmiddle" alt="🇮🇪"> [Ireland](ireland/README.md) | 1 week (hourly) | 3 | 2–3 | 116 | 3 | — | 23–25 |
| <img src="https://flagcdn.com/w40/pe.png" width="28" align="absmiddle" alt="🇵🇪"> [Peru](peru/README.md) | 1 year | 270 | 312–394 | 157–163 | 133–135 | 60 | — |
| <img src="https://flagcdn.com/w40/pl.png" width="28" align="absmiddle" alt="🇵🇱"> [Poland](poland/README.md) | 1 hour | 3,374 | 4,161 | 489 | 2,414 | — | — |
| <img src="https://flagcdn.com/w40/us.png" width="28" align="absmiddle" alt="🇺🇸"> [United States](usa/README.md) | 1 hour · 1 day (hourly) · 1 week (hourly) | 3–10,000 | 3–12,706 | 4–1,937 | 2–4,170 | — | — |
| [Interconnections](interconnections/README.md): Chile – Bolivia | 1 year (monthly SDDP) | 344 | 478–479 | 1,924 | 204 | 16 | 68 |
| [Interconnections](interconnections/README.md): Chile – Peru | 1 year (monthly SDDP) | 511 | 657–658 | 2,037 | 272 | 70 | 68 |

Interconnection cases (several systems joined by international links)
are in [`interconnections/`](interconnections/README.md): Chile – Bolivia
and Chile – Peru (inputs published).

Per-case detail (demands, turbines,
water rights, unit commitments, blocks, scenarios, LP size) is in the
[case index](docs/cases.md) and [`catalog.json`](catalog.json).

## Benchmark cases

Standard test systems, example systems of other tools and published case
studies, in [`benchmarks/`](benchmarks/README.md), grouped by family.
Where the source has an open licence its files are kept with the case;
otherwise the folder holds a recipe that `tools/get_case.py fetch`
downloads (pinned commit, sha256-checked) and converts on your machine.

| Family | Cases | Source · licence |
|---|---|---|
| [**IEEE**](benchmarks/ieee/README.md) | 3 single-hour DC OPF: RTS-79, RTS-96, IEEE 300 | PGLib-OPF v23.07 · CC BY 4.0 |
| [**UnitCommitment.jl**](benchmarks/unitcommitment_jl/README.md) | 3 unit-commitment MIPs (IEEE 14 and 118 buses) | UnitCommitment.jl fixtures · BSD-3-Clause |
| [**Sienna**](benchmarks/sienna/README.md) | 7 small PowerSimulations.jl test systems (PJM 5-bus) | Sienna PowerSystemsTestData · no licence |
| [**Distribution**](benchmarks/distribution/README.md) | 2 distribution feeders, loss-minimum reconfiguration (Baran–Wu 33-bus, Mantovani 136-bus) | MATPOWER 8.0 case files · no licence |
| [**Papers**](benchmarks/papers/README.md) | Morales-España and Tejada-Arango (2019), clustered UC: IEEE 39 and 118 buses; Muñoz-Delgado et al. (2021), integrated T&D expansion: 36-node system | CUC-data · no licence; Zenodo companion · CC BY 4.0 |

## What each case contains

```
<country>/<application>/<case>/     (benchmarks: benchmarks/<family>/<case>/)
├── README.md   what it is, how to run it, how to rebuild it
├── source/     the data exactly as published (xz-compressed)
└── case/       the gtopt case built from it
```

Inputs only: no gtopt results, logs or solutions.  Run the cases and
compare on your own.  A few case READMEs show figures the publisher itself
released (e.g. CEN's PET 2027 diagnosis), with their source, as context.

Where the data may not be redistributed (Ireland, the benchmark sources
without a licence), or a public file is
left out to keep the repository small (ten Chilean PCP days), the case
folder holds only a recipe: `tools/get_case.py fetch <case>` downloads the
files from the publisher, checks their hashes and converts them on your
machine.

## Quick start

```bash
git clone --depth 1 https://github.com/gtopt-community/gtopt-cases.git
cd gtopt-cases/poland/dc_opf/case3375wp   # small: runs in a moment
cat README.md                             # the exact gtopt command to run it
```

## Releases

The current release is
[**1.5.1**](https://github.com/gtopt-community/gtopt-cases/releases/tag/v1.5.1)
(2026-12-28), numbered after the gtopt release its cases were checked
with; it needs gtopt **1.5.0 or later**.  With gtopt 1.4.0 use
[1.4.0](https://github.com/gtopt-community/gtopt-cases/releases/tag/v1.4.0)
([`CHANGELOG.md`](CHANGELOG.md)).  It brings 94 cases (and 14
source-only CEN days):

- 🇦🇺 **Australia**: 4 weekly dispatches of the NEM, one per season of
  2027, and 2 expansion-planning cases (AEMO ISP 2026, Step Change);
- 🇧🇴 **Bolivia**: 1 annual production cost with unit commitment and 1
  SDDP base (CNDC);
- 🇨🇱 **Chile**: 14 weekly unit commitments from the CEN daily operation
  programmes (plus 14 source-only days), 5 SDDP cases (2, 5 and 23
  years with the Laja and Maule irrigation agreements, the SEN of 2026),
  6 SDDP bases of the PET 2027 transmission planning process, and the
  Aysén medium-size system (transmission + distribution);
- 🇨🇴 **Colombia**: 1 SDDP of 16 years (UPME);
- 🇬🇹 **Guatemala**: 2 daily/weekly dispatches and 12 SDDP programmes;
- 🇮🇪 **Ireland**: 4 weekly unit commitments of the SEM (recipe only);
- 🇵🇪 **Peru**: 5 SDDP cases (COES);
- 🇵🇱 **Poland**: 1 DC OPF of 3,374 buses;
- 🇺🇸 **USA**: 16 cases (IEEE, ACTIVSg, RTS-GMLC, WECC 240, PJM);
- **Interconnections**: Chile – Bolivia and Chile – Peru;
- **Benchmarks**: 19 standard test systems and published case studies.

Plus `catalog.json` with provenance and model size for every case, the
[case index](docs/cases.md) and `tools/get_case.py` to download and
rebuild cases.  Changes between releases are in the
[changelog](CHANGELOG.md).

## Documentation

- 📋 [**Case index**](docs/cases.md): all cases by application and country, sizes and resources
- ▶️ [**Running a case**](docs/running.md): command line, profiles, output outside the repository
- 🔧 [**Getting and rebuilding cases**](docs/tools.md): `tools/get_case.py` and the gtopt converters
- 🧾 [**Provenance**](docs/provenance.md): where each dataset comes from and how it was converted
- ⚖️ [**Licensing**](LICENSING.md): rights, attribution, removal requests
- 🤝 [**Contributing**](CONTRIBUTING.md): propose a case, data checklist, size rules

## Community

Questions, results and new data:
[gtopt Discussions](https://github.com/gtopt-community/gtopt/discussions).
Have public data for another system?  Open an issue with the
[new-case form](https://github.com/gtopt-community/gtopt-cases/issues/new?template=new-case.yml).

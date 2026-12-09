# <img src="https://flagcdn.com/w40/cl.png" width="28" align="absmiddle" alt="🇨🇱"> Chile — SEN and the Aysén medium-size system (SEA)

> [!WARNING]
> Provided **AS IS**, not validated by the publishers, who keep all
> rights over the data.  See the [disclaimer](../DISCLAIMER.md).

Two Chilean power systems:

- the **national system (SEN)**, built from data published by the
  **[Coordinador Eléctrico Nacional (CEN)](https://www.coordinador.cl)**,
  the independent system operator;
- the **Sistema Mediano de Aysén (SEA)**, a hybrid transmission +
  distribution case rebuilt from public data of the [SEC](https://www.sec.cl)
  (Superintendencia de Electricidad y Combustibles), the
  [CNE](https://www.cne.cl) (Comisión Nacional de Energía) and the
  Ministerio de Energía, with the backbone in DC, every feeder in LinDistFlow
  and an AC check of the dispatch ([distribution/](distribution/README.md)).

| Application | Folder | Source | Converter |
|---|---|---|---|
| Daily scheduling | [daily_scheduling/](daily_scheduling/README.md) | CEN daily operation programme (PCP), daily PLEXOS model | `plexos2gtopt` |
| Medium / long term | [medium_long_term/](medium_long_term/README.md) (`plp_2y`, `plp_5y`, `plp_23y`, `sen_2026`) | PLP — *Programa de Largo Plazo*, hydrothermal SDDP | `plp2gtopt` |
| Transmission planning | [transmission_planning/](transmission_planning/README.md) (`plp_pet27`: `e01`–`e03`, `e0N_sens`) | PLP-PET27 — Proceso de Planificación de la Transmisión 2027 (PLP bases of the PET 2027 Diagnóstico) | `plp2gtopt` |
| Expansion | [expansion/](expansion/README.md) | — | — |
| Transmission + distribution (SEA, Aysén) | [distribution/](distribution/README.md) ([`aysen_sea`](distribution/aysen_sea/README.md), needs gtopt ≥ 1.3.0) | SEC transformer layer, CNE Sistemas Medianos, Energía Abierta | `gridrecon2gtopt` |

## Getting the data

The CEN publishes the PCP and PLP model bases on its "Programa de
Operación" portal (`programa.coordinador.cl`).  `tools/get_case.py pcp
<date>` and `tools/get_case.py plp <date>` download them with the gtopt
fetcher `cen2gtopt-pcp-archive` and convert them.  **The portal's download
bucket only serves Chilean IP addresses**: from abroad, use a relay/VPN in
Chile, or copy the files by hand (PCP: `DATOS<date>.zip.xz` into the case
`source/` and pass the solution bundle with `--res`).  Many PCP days up
to September 2025 are also published as `PLEXOS<date>.zip` on
`www.coordinador.cl`, reachable from any country; ten source-only PCP days
are fetched from there with `tools/get_case.py fetch <case>` (see
[daily_scheduling/](daily_scheduling/README.md#source-only-days)).

## Provenance and rights

* **Rights holder: Coordinador Eléctrico Nacional (CEN).**  All rights to
  the original models and data (PCP PLEXOS bundles, PLP data) belong to
  their authors and/or the CEN; this repository claims no ownership of
  them (see [DISCLAIMER.md](../DISCLAIMER.md)).
  * CEN: <https://www.coordinador.cl> — PCP model bases (PLEXOS) on the
    "Programa de Operación" portal
    <https://programa.coordinador.cl/operacion/pcp/bases-modelo>.
  * CEN transmission planning (PET 2027): PLP bases and methodology of
    the Diagnóstico annexes,
    <https://www.coordinador.cl/desarrollo/documentos/desarrollo-de-la-transmision/propuesta-de-expansion-de-transmision-del-sen-2027/diagnostico-2027/anexos-diagnostico-2027/>.
* **Aysén (SEA):** public data of the SEC / Ministerio de Energía, the
  CNE and OpenStreetMap (ODbL); sources and terms in
  [distribution/](distribution/README.md).
* Converter, gtopt revision, flags and file hashes per case:
  [`catalog.json`](../catalog.json).

## Data terms

All input data are derived from public CEN publications.  The CEN keeps
the rights on the original data; check its terms of use before
redistributing them.  Only inputs are published here: PLEXOS solution
databases (`RES*.zip`) and any other result are not redistributed (they
remain available from the CEN portal).

<sub>**Terms.**
**SDDP**: Stochastic Dual Dynamic Programming, the method that plans the use of reservoirs over months or years under uncertain inflows and computes the value of water.
**AC check**: an AC power-flow run on the dispatch to verify voltages, reactive power and losses.
**LinDistFlow**: a linear power-flow model for radial distribution feeders.
**PLEXOS**, **PSR SDDP / NCP**, **PSS®E**, **MATPOWER**: the commercial or open tools whose models the cases were converted from.
**PLP**: the CEN's long-term hydrothermal programme.
**PET**: Chile's transmission expansion planning process.</sub>

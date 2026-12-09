# Interconnections — cases with more than one power system

> [!WARNING]
> Provided **AS IS**; the data publishers keep all rights.  See the
> [disclaimer](../DISCLAIMER.md).

Cases that couple power systems of different countries or areas through
international links (interties), to value transfers, hydro-thermal and
solar-hydro complementarity and the size of a link.  Each case is built
from the single-system cases of this repository (same publishers, same
terms) plus the link parameters below, whose public basis is stated.

| Pair | Folder | Systems (data from) | Status |
|---|---|---|---|
| <img src="https://flagcdn.com/w40/cl.png" width="20" align="absmiddle" alt="🇨🇱"> <img src="https://flagcdn.com/w40/pe.png" width="20" align="absmiddle" alt="🇵🇪"> Chile – Peru | [chile_peru/](chile_peru/README.md) | SEN (CEN PLP) + SEIN (COES SDDP) | inputs published (S0, HVDC 1500 MW); B2B 200 MW and HVDC 1000 MW planned, not yet built |
| <img src="https://flagcdn.com/w40/cl.png" width="20" align="absmiddle" alt="🇨🇱"> <img src="https://flagcdn.com/w40/bo.png" width="20" align="absmiddle" alt="🇧🇴"> Chile – Bolivia | [chile_bolivia/](chile_bolivia/README.md) | SEN (CEN PLP) + SIN (CNDC public statistics) | inputs published (S0, A2 150 MW) |

The single-system parts are already here:
[`chile/medium_long_term/`](../chile/medium_long_term/README.md),
[`peru/medium_long_term/coes_mrfo_2026-2029`](../peru/medium_long_term/coes_mrfo_2026-2029/README.md),
[`bolivia/production_cost/cndc_sin_2025`](../bolivia/production_cost/cndc_sin_2025/README.md).

## Link parameters

[`links_catalogue.json`](links_catalogue.json) lists the candidate links
with the source of every parameter.  None of the links exists today.

| Link | Type | MW | Basis (public) |
|---|---|---:|---|
| Parinacota (CL) – Los Héroes (PE) | HVDC back-to-back 50/60 Hz, 220 kV AC sides | 200 | AF-Mercados EMI for the Chilean Ministry of Energy / IDB, 2019, [study](https://www.energia.gob.cl/sites/default/files/documentos/af_mercados-2019_conexion_chile-peru_2da_etapa.pdf) |
| Kimal (CL) – Montalvo (PE) | ±500 kV HVDC, ~610 km | 1000 (1000-1500; published case: 1500) | Universidad de Chile thesis 2017, [repository](https://repositorio.uchile.cl/handle/2250/150333); CNE 2015, [Anexo 1](https://www.cne.cl/wp-content/uploads/2015/07/ANEXO1-Proyectos-de-interconexion.pdf) |
| Pagador (BO) – Nueva Lagunas (CL), "A1" | 230 kV AC double circuit | illustrative 2 × 150-250 | ends and voltage: Bolivia *Plan Eléctrico Referencial 2035*, §6.4.3, [PDF](https://www.mhe.gob.bo/wp-content/uploads/2025/10/PLAN-ELECTRICO-REFERENCIAL-2035-FINAL.pdf); MW not published |
| Litio (BO) – Nueva Cerro Pabellón (CL), "A2" | 230 kV AC | 150 (illustrative) | ends: same plan; size class: CIER interconnection map 2023, ref. 16 (Laguna Colorada – Chuquicamata 220 kV, 150 MW, under study), [PDF](https://cierstaging.org/wp-content/uploads/2024/08/MapaInterconexiones.pdf) |

Chile and Bolivia both run at 50 Hz (an AC tie is possible, with
reactance and Kirchhoff); Peru runs at 60 Hz, so a Chile–Peru link is DC
(no reactance, a controllable flow).  The link capacity is a scenario
parameter of every interconnection case: the published studies give a
size class, not a decided project.  No link costs are given here.

<sub>**Terms.**
**SDDP**: Stochastic Dual Dynamic Programming, the method that plans the use of reservoirs over months or years under uncertain inflows and computes the value of water.
**HVDC**: high-voltage direct current.
**PLP**: the CEN's long-term hydrothermal programme.</sub>

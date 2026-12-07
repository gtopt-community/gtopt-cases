# Chile – Peru (SEN + SEIN)

> [!WARNING]
> Provided **AS IS**; the data publishers (CEN, COES) keep all rights.
> See the [disclaimer](../../DISCLAIMER.md).

**Status: in preparation; no case files yet.**

Planned case: one calendar year (2026), 12 monthly SDDP phases, the
Chilean SEN of the CEN PLP medium-term programme
([`chile/medium_long_term/`](../../chile/medium_long_term/README.md)) and
the Peruvian SEIN of the COES SDDP base case 2026
([`peru/medium_long_term/coes_mrfo_2026-2029/2026`](../../peru/medium_long_term/coes_mrfo_2026-2029/2026/README.md))
on one joint block structure (each system keeps its own hours per block),
historical hydrologies paired by calendar year, element names prefixed
`CL_` / `PE_`, and one variant per link of
[`../links_catalogue.json`](../links_catalogue.json):

| Variant | Link |
|---|---|
| `S0` | no link (both systems isolated, same calendar) |
| `B2B200` | Parinacota – Los Héroes, 200 MW HVDC back-to-back (AF-Mercados 2019) |
| `HVDC1000` | Kimal – Montalvo, 1000 MW HVDC (U. de Chile 2017; CNE 2015) |

The inputs come only from the CEN and COES publications already in this
repository plus the link parameters of the catalogue.

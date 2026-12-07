# Chile – Bolivia (SEN + SIN)

> [!WARNING]
> Provided **AS IS**; the data publishers (CEN, CNDC) keep all rights.
> See the [disclaimer](../../DISCLAIMER.md).

**Status: in preparation; no case files yet.**

Planned case: one calendar year (2026), 12 monthly SDDP phases, the
Chilean SEN of the CEN PLP medium-term programme
([`chile/medium_long_term/`](../../chile/medium_long_term/README.md)) and
the Bolivian SIN of
[`bolivia/production_cost/cndc_sin_2025`](../../bolivia/production_cost/cndc_sin_2025/README.md)
(network, plants and hourly shapes of 2025, CNDC 2026 demand, CNDC
weekly inflow history paired with the Chilean hydrologies), element
names prefixed `CL_` / `BO_`, and one variant per link of
[`../links_catalogue.json`](../links_catalogue.json):

| Variant | Link |
|---|---|
| `S0` | no link (both systems isolated, same calendar) |
| `A1` | Pagador – Nueva Lagunas 230 kV, double circuit, illustrative MW |
| `A2_150` | Litio – Nueva Cerro Pabellón 230 kV, 150 MW (size class of the CIER map) |

Both systems run at 50 Hz: the links are AC lines with reactance.  The
inputs come only from the CEN and CNDC publications in this repository
plus the link parameters of the catalogue.

# <img src="https://flagcdn.com/w40/cl.png" width="28" align="absmiddle" alt="🇨🇱"> <img src="https://flagcdn.com/w40/bo.png" width="28" align="absmiddle" alt="🇧🇴"> Chile – Bolivia (SEN + SIN)

> [!WARNING]
> Provided **AS IS**; the data publishers (CEN, CNDC) keep all rights.
> See the [disclaimer](../../DISCLAIMER.md).

**Status: inputs published** (results to follow).

One calendar year (2026), 12 monthly stages (9 blocks each), the Chilean
SEN of the CEN PLP medium-term programme
([`chile/medium_long_term/`](../../chile/medium_long_term/README.md)) and
the Bolivian SIN of
[`bolivia/production_cost/cndc_sin_2025`](../../bolivia/production_cost/cndc_sin_2025/README.md)
(network, plants and hourly shapes of 2025, CNDC 2026 demand, CNDC
weekly inflow history paired with the Chilean hydrologies; see
`scenario_schedule.csv`), element names prefixed `CL_` / `BO_`:
344 buses, 479 lines, 1,924 generators.  Solved with SDDP
(`"method": "cascade"`: zonal `case.L0_zones`, reduced network
`case.L1_r03`, full network `L2_full_u1.system`).

| Variant | Link |
|---|---|
| [`clbo_S0_g650/`](clbo_S0_g650/) | no link (both systems isolated, same calendar) |
| [`clbo_S2_A2_150_g650/`](clbo_S2_A2_150_g650/) | Litio (BO, 230 kV) – Conchi (CL, 220 kV), 150 MW AC line with losses (Litio – Nueva Cerro Pabellón of the catalogue) |

The Chilean SEN alone (the `CL_` part of `clbo_S0_g650`, every `BO_`
element removed; same names, uids, calendar, hydrologies and boundary
cuts) is published as
[`chile/medium_long_term/sen_2026`](../../chile/medium_long_term/sen_2026/README.md):
the Chile-alone reference of this study.

The files the two variants share are symlinks into `clbo_S0_g650/`.
Run a variant from its folder:

```bash
cd interconnections/chile_bolivia/clbo_S2_A2_150_g650
gtopt case.json.zst -d ../../../../gtopt-cases-out/clbo_S2_A2_150
```

Both systems run at 50 Hz: the links are AC lines with reactance.  The
inputs come only from the CEN and CNDC publications in this repository
plus the link parameters of the catalogue.

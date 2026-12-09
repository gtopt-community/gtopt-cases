# <img src="https://flagcdn.com/w40/bo.png" width="28" align="absmiddle" alt="🇧🇴"> Bolivia — Sistema Interconectado Nacional (SIN)

> [!WARNING]
> Provided **AS IS**, not validated by the CNDC.  See the
> [disclaimer](../DISCLAIMER.md).

Cases of the Bolivian power system built from data published by the
**[CNDC](https://www.cndc.bo/)** (*Comité Nacional de Despacho de Carga*),
the system operator.

| Application | Folder | CNDC source | Converter |
|---|---|---|---|
| Production cost (year 2025, monthly typical days, unit commitment) | [production_cost/cndc_sin_2025](production_cost/cndc_sin_2025/README.md) | *Memoria y Resultados 2025* + 2025 operating statistics (public); **not** the CNDC SDDP database (login only) | case builder (not yet a public converter) |
| Medium / long term (2026 monthly SDDP, national base of the cross-border cases) | [medium_long_term/](medium_long_term/README.md) | *Memoria y Resultados 2025*, annual, daily and hydrological statistics (public); **not** the CNDC SDDP database | case builder (not yet a public converter) |


The Bolivian SIN also appears, coupled to the Chilean SEN, in
[`../interconnections/`](../interconnections/README.md).

## Provenance and rights

* **Publisher: CNDC** (<https://www.cndc.bo/>), a public legal entity
  (non-state, non-profit) in charge of administering the Bolivian
  Wholesale Electricity Market with transparency.  The operational,
  statistical and regulatory data it publishes on its portal are of
  public access and may be reproduced citing the source.
* The source files are not vendored, to keep the repository small: each
  case lists them (URL, sha256) in `source_manifest.json`
  (`sin_2026_sddp` also has `fetch_sources.py`, which downloads and checks
  them).  Cite the CNDC as the source; attribution text per case in
  [`THIRD_PARTY_DATA.md`](../THIRD_PARTY_DATA.md).
* Parameters the CNDC does not publish are engineering assumptions,
  listed with a confidence level in each case README.

<sub>**Terms.**
**SDDP**: Stochastic Dual Dynamic Programming, the method that plans the use of reservoirs over months or years under uncertain inflows and computes the value of water.
**UC**: unit commitment, deciding which plants are on in each hour, with start-up costs, minimum output and minimum up/down times (a mixed-integer problem).</sub>

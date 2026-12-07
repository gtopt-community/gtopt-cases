# <img src="https://flagcdn.com/w40/bo.png" width="28" align="absmiddle" alt="🇧🇴"> Bolivia — Sistema Interconectado Nacional (SIN)

> [!WARNING]
> Provided **AS IS**, not validated by the CNDC, which keeps all rights
> over the data.  See the [disclaimer](../DISCLAIMER.md).

Cases of the Bolivian power system built from data published by the
**[CNDC](https://www.cndc.bo)** (*Comité Nacional de Despacho de Carga*),
the system operator.

| Application | Folder | CNDC source | Converter |
|---|---|---|---|
| Production cost (year 2025, monthly typical days, unit commitment) | [production_cost/cndc_sin_2025](production_cost/cndc_sin_2025/README.md) | *Memoria y Resultados 2025* + 2025 operating statistics (public); **not** the CNDC SDDP database (login only) | case builder (not yet a public converter) |


The Bolivian SIN also appears, coupled to the Chilean SEN, in
[`../interconnections/`](../interconnections/README.md).

## Provenance and rights

* **Rights holder: CNDC.**  The CNDC website states "Todos los derechos
  reservados" and gives no reuse terms for its statistics.  The source
  files are not redistributed (URLs and sha256 in each case's
  `source_manifest.json`); the derived gtopt case is published with
  attribution and will be removed on request of the rights holder (see
  [DISCLAIMER.md](../DISCLAIMER.md)).
* Parameters the CNDC does not publish are engineering assumptions,
  listed with a confidence level in each case README.

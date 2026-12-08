# Notice: gtopt case derived from third-party data

This directory holds the gtopt case `bolivia/production_cost/cndc_sin_2025`.

- **Derived from** public publications of the Comité Nacional de Despacho
  de Carga (CNDC), Bolivia: *Memoria y Resultados de la Operación del SIN
  2025* and the 2025 operating statistics of <https://www.cndc.bo>
  (files listed with URL and sha256 in
  [`../source_manifest.json`](../source_manifest.json); fetched on demand).
  `derived/` holds the tables extracted from them; `build_info.json` the
  per-plant parameters the builder computed.
- **Not the original model:** the CNDC SDDP/NCP database was not used.
  Network electrical parameters, start costs and other values the CNDC
  does not publish are engineering assumptions, listed in
  [`../README.md`](../README.md).  The case has **not** been reviewed,
  validated or endorsed by the CNDC.
- **Rights:** the operational, statistical and regulatory data that the
  CNDC publishes on its portal are of public access and may be reproduced
  citing the source (<https://www.cndc.bo/>).  No further licence over
  the third-party data is granted.
- **Conversion layer:** to the extent the gtopt authors hold any rights in
  what they add (file layout, assumptions, metadata), they dedicate them to
  the public domain under CC0-1.0
  ([`LICENSES/CC0-1.0.txt`](../../../../LICENSES/CC0-1.0.txt)), without
  granting any right in the third-party data.
- **Attribution:** Source: CNDC (Comité Nacional de Despacho de Carga,
  Bolivia), Memoria y Resultados de la Operación del SIN 2025 and 2025
  operating statistics, www.cndc.bo; converted to gtopt by the gtopt
  authors.

Provided AS IS, without warranty; read
[`DISCLAIMER.md`](../../../../DISCLAIMER.md) before use.  Removal
requests: <marcelomatusacuna@gmail.com>, subject "gtopt-cases removal
request".  This notice is not legal advice.

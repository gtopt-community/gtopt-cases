# <img src="https://flagcdn.com/w40/co.png" width="28" align="absmiddle" alt="🇨🇴"> Colombia — Sistema Interconectado Nacional (SIN)

> [!WARNING]
> Provided **AS IS**, not validated by the UPME, which keeps all rights
> over the data.  See the [disclaimer](../DISCLAIMER.md).

Cases of the Colombian power system built from planning data of the
**[UPME](https://www.upme.gov.co)** (*Unidad de Planeación Minero
Energética*), the planning unit of the Ministerio de Minas y Energía.

| Application | Folder | UPME source | Converter |
|---|---|---|---|
| Daily scheduling | — | — | — |
| Medium / long term | [medium_long_term/](medium_long_term/README.md) | PSR SDDP database of the *Plan de Expansión de Referencia Generación – Transmisión 2015-2029*, scenario 12 (monthly, 2015-2030, uninodal); **not hosted publicly by the UPME** | `sddp2gtopt` |
| Expansion | — | — | — |

## Provenance and rights

* **Rights holder: UPME.**  All rights to the original model and data
  belong to the UPME; this repository claims no ownership of them (see
  [DISCLAIMER.md](../DISCLAIMER.md)).
  * Public reference: *Plan de Expansión de Referencia Generación –
    Transmisión 2015-2029* (UPME, December 2015),
    <https://rise.esmap.org/data/files/library/colombia/Renewable%20Energy/Colombia_Plan_GT_2015-2029_VF_22-12-2015.pdf>.
* The UPME does not publish the SDDP database on its website, so the
  source `.dat` files are **not redistributed**; their sha256 are in the
  case's `source_manifest.json`.  Converter, gtopt revision and file
  hashes per case: [`catalog.json`](../catalog.json).

## Data terms

The UPME states no licence or reuse terms for its SDDP databases.  Only
the derived gtopt case inputs are published here, with attribution, and
will be removed on request of the rights holder.  No PSR SDDP results
are redistributed.

<sub>**Terms.**
**SDDP**: Stochastic Dual Dynamic Programming, the method that plans the use of reservoirs over months or years under uncertain inflows and computes the value of water.</sub>

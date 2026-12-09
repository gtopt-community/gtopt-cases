# Third-party data

Every case in this repository is derived from data published by third
parties.  This file lists **all** data sources, their licence or terms of
use, and the attribution to give.  It complements
[`LICENSING.md`](LICENSING.md) (the gtopt tools are AGPL-3.0-or-later +
GTOpt Solver Plugin Exception, or the GTOpt Commercial License, and the
gtopt-authored conversion layer is CC0-1.0; **neither extends to the case
data**) and
[`DISCLAIMER.md`](DISCLAIMER.md) (all cases are provided AS IS, not
validated by the publishers, and must never be used as a reference for
official operation analysis or financial analysis).

All rights to the original data belong to their authors and/or the
publishing institutions.  `source/` holds the data unmodified except for
xz compression and splitting into parts (the AEMO trace files are also
cut to the rows of the case week); `case/` holds gtopt conversions
derived from it, which remain subject to the publishers' rights; no
licence is granted over either.  The conversion layer added by the gtopt
authors is CC0-1.0, without granting any right in the third-party data.
The full rights statement is in [`LICENSING.md`](LICENSING.md); per-case
terms are in each `source/NOTICE.md`, `case/NOTICE.md` and the `terms`
object of [`catalog.json`](catalog.json).  This is not legal advice.

**Removal requests**: e-mail <marcelomatusacuna@gmail.com> with the
subject "gtopt-cases removal request" (or, for non-confidential requests,
open an issue with the data removal form).  We acknowledge within 5
working days, remove the material from `main` promptly and, when required,
rewrite the git history and ask GitHub Support to purge cached views; see
[`DISCLAIMER.md`](LICENSING.md#removal-requests).

## Summary

| Data source | Cases | Rights holder / author | Licence or terms | In this repo |
|---|---|---|---|---|
| AEMO — 2026 Integrated System Plan (ISP) PLEXOS model, Step Change scenario | `australia/production_cost/isp2026_sc_2027w03`, `w16`, `w29`, `w42` | Australian Energy Market Operator (AEMO) | AEMO copyright permissions: general permission to use AEMO material for any purpose, with accurate and appropriate attribution of the material and of AEMO as its author (confidential and third-party commissioned reports excluded) | Scenario XML unchanged (xz) + the 250 to 264 trace files read by each case, cut to the case week + gtopt case |
| CNDC — public operating statistics 2025 and *Memoria y Resultados 2025* | `bolivia/production_cost/cndc_sin_2025` | Comité Nacional de Despacho de Carga (CNDC), Bolivia | Operational, statistical and regulatory data published on the CNDC portal are of public access and may be reproduced citing the source (<https://www.cndc.bo/>) | Source files fetched on demand, not vendored (URLs + sha256 in `source_manifest.json`); derived tables + gtopt case |
| CNDC — public operating and hydrological statistics, *Memoria y Resultados 2025*; MHE *Plan Eléctrico Referencial 2035* | `bolivia/medium_long_term/sin_2026_sddp` | Comité Nacional de Despacho de Carga (CNDC), Bolivia; Ministerio de Hidrocarburos y Energías (MHE), Bolivia | CNDC: as above.  MHE: no terms stated | Source files fetched on demand, not vendored (URLs + sha256 in `source_manifest.json`, `fetch_sources.py`); gtopt case derived from them, with attribution |
| CEN — PCP daily programme (PLEXOS model bases) | `chile/daily_scheduling/pcp_*` (28: 14 cases + 14 source-only days) | Coordinador Eléctrico Nacional (CEN), Chile | No open licence stated; public CEN publications, CEN keeps the rights; check CEN terms before redistribution | PLEXOS input bundles (`DATOS*.zip.xz`) + gtopt cases (14 days); input bundles only (4 source-only days); README and catalog entry only (10 source-only days fetched by `tools/get_case.py fetch` from the public `PLEXOS<date>.zip` files on www.coordinador.cl, to keep the repository under its size limit); PLEXOS results (`RES*.zip`) not redistributed |
| CEN — PLP medium/long-term programme | `chile/medium_long_term/plp_*` (3) | Coordinador Eléctrico Nacional (CEN), Chile | As above | PLP inputs + gtopt cases |
| CEN — PLP 5-year base (via `plp_5y`) + CNE *Reporte Mensual* (end-of-December reservoir volumes) | `chile/medium_long_term/sen_interconnect_base` | CEN; Comisión Nacional de Energía (CNE), Chile | As above (CNE: public publication, no licence stated) | gtopt case only (sources = `plp_5y/source`; ten CNE volume figures in the case) |
| CEN — transmission planning PET 2027 (PLP-PET27) | `chile/transmission_planning/plp_pet27/*` (6) | Coordinador Eléctrico Nacional (CEN), Chile | As above | PLP inputs (Diagnóstico Anexo IV.1) + gtopt cases + Anexo II methodology PDF |
| UPME — PSR SDDP database of the *Plan de Expansión de Referencia Generación – Transmisión 2015-2029*, scenario 12 (monthly, uninodal) | `colombia/medium_long_term/upme_2015_uninodal` | Unidad de Planeación Minero Energética (UPME), Colombia | No licence or reuse terms stated; the SDDP database is not hosted publicly by the UPME; UPME keeps the rights | Source files NOT redistributed (names + sha256 in `source_manifest.json`); gtopt case only |
| AMM / EOR — PSR NCP daily/weekly programme | `guatemala/daily_scheduling/ncp_*` (2) | Administrador del Mercado Mayorista (AMM) and Ente Operador Regional (EOR) | No open licence stated; public AMM/EOR publications, they keep the rights; check their terms | Selected converter inputs (xz) + gtopt cases; original `.rar` archives and operator results not redistributed |
| AMM — PSS®E long-term study (BDD 2026-2027) | `guatemala/medium_long_term/psse_bdd_2026-2027/*` (6) | AMM (and EOR for regional data) | As above | PSS®E `.raw` / spreadsheets (xz) + gtopt cases |
| SEM Committee — SEM-25-010, SEM PLEXOS Forecast Model 2024-2032 (public version) | `ireland/unit_commitment/sem_2025w03`, `w16`, `w29`, `w42` | SEM Committee: Commission for Regulation of Utilities (CRU), Ireland, and Utility Regulator (UR), Northern Ireland; model by NERA Economic Consulting | No licence stated; redistribution needs the publishers' written permission | **Nothing redistributed**: README and catalog entry only; `tools/get_case.py fetch` downloads and converts the public files locally |
| COES — MRFO 2026-2029 study, Anexo D (PSR SDDP base cases) | `peru/medium_long_term/coes_mrfo_2026-2029/*` (4) | Comité de Operación Económica del Sistema Interconectado Nacional (COES), Peru | No open licence stated; public COES publication, COES keeps the rights; cite COES; check its terms | SDDP inputs read by the converter (xz) + gtopt cases; original zip and PSR results not redistributed |
| COES — MRFO 2026-2029 Anexo D (via `coes_mrfo_2026-2029`) + COES *Evaluación Anual* 2016-2025 (31-December useful volumes) | `peru/medium_long_term/coes_mrfo_interconnect_base` | COES, Peru | As above | gtopt case only (sources = `coes_mrfo_2026-2029/source`) |
| MATPOWER `case3375wp` (Polish system, winter 2007-08 evening peak) | `poland/dc_opf/case3375wp` | Roman Korab, Silesian University of Technology; distributed by MATPOWER (PSERC / R. D. Zimmerman, C. E. Murillo-Sánchez) | **No explicit licence**: MATPOWER's BSD-3-Clause licence explicitly does **not** cover its case files; distributed with MATPOWER *"with the permission of Roman Korab"*; MATPOWER asks users of its data files to cite the MATPOWER paper | `.m` file unchanged (xz) + gtopt case |
| PGLib-OPF v23.07 (IEEE PES Power Grid Library) | `benchmarks/ieee/pglib_opf_*` (RTS-79, RTS-96, IEEE 300) and `usa/dc_opf/pglib_opf_*` (IEEE 14, 30, 57, 118, New England 39, PJM 5-bus) | Authors named in each file: R. D. Christie, University of Washington (IEEE 14, 30, 57, 118, 300); IEEE (RTS-79, RTS-96, New England 39, PJM 5-bus); distributed by PGLib-OPF | **CC BY 4.0** (data licence of PGLib-OPF, repeated in each file header) | `.m` files unchanged (xz) + gtopt cases |
| Aysén medium-size system reconstruction (gtopt `cases/aysen_sea`) | `chile/distribution/aysen_sea` | The gtopt authors, from public data of the SEC, CNE, Ministerio de Energía / SMA and OpenStreetMap (© OpenStreetMap contributors) | **ODbL 1.0** for the case (feeder routes derived from OpenStreetMap); the Chilean public data are used with attribution | gridrecon2gtopt config and derived inputs + gtopt cases (three variants); no solver outputs |
| Texas A&M ACTIVSg synthetic grids (`case_ACTIVSg2000`, `case_ACTIVSg10k`, MATPOWER 8.1) | `usa/dc_opf/activsg2000`, `usa/dc_opf/activsg10k` | A. B. Birchfield, T. Xu, K. M. Gegner, K. S. Shetye and T. J. Overbye, Texas A&M University; distributed by MATPOWER | **CC BY 4.0**, stated in each file header (MATPOWER's own licence does not cover its case files) | `.m` files unchanged (xz) + gtopt cases |
| RTS-GMLC v0.2.3 (GridMod) | `usa/production_cost/rts_gmlc_w01`, `usa/unit_commitment/rts_gmlc_uc_d195` | NREL, operated by Alliance for Sustainable Energy, LLC, for the U.S. DOE; GridMod consortium | **NREL data use disclaimer agreement**: use, copy and distribute for any purpose, provided the entire notice appears in all copies; credit DOE/NREL/ALLIANCE (`LICENSES/LicenseRef-NREL-RTS-GMLC-data-use.txt`) | CSVs used by the cases unchanged (zstd) + upstream README + gtopt cases; full notice in each `NOTICE.md` |
| eudoxys/wecc240 (WECC 240-bus reduced model, 2018 case, and hourly bus loads) | `usa/dc_opf/wecc240_2018`, `usa/production_cost/wecc240_2018w30` | Eudoxys Sciences LLC; Alliance for Sustainable Energy, LLC | **MIT** (`LICENSE` and `COPYRIGHT.md` of the repository, copied into each `source/`) | PYPOWER case file unchanged + one-week extract of the bus loads (zstd) + gtopt cases |
| ANDES `wecc.raw` (WECC 179-bus, modified) | `usa/dc_opf/wecc179` | Original data: EPRI TR-104586 (1994) via the IEEE PES test cases library; ANDES copy by CURENT | ANDES is GPL-3.0; the 179-bus data have **no stated licence** | **Nothing redistributed**: README and catalog entry only; `tools/get_case.py fetch` downloads the pinned file and runs `psse2gtopt` |
| gtopt repository hand-built cases (`uc_pricing_lit_pjm1_*`, `ieee_24b_tep`) | `usa/unit_commitment/pjm2017_example1_*` (2), `benchmarks/ieee/ieee24_tep_corridors` | The gtopt authors (case files, AGPL-3.0-or-later OR LicenseRef-gtopt-commercial); data from PJM's 2017 price-formation paper and the IEEE RTS-79 | gtopt licence for the files; the PJM example values are cited from PJM's public paper | **Nothing redistributed**: `tools/get_case.py fetch` downloads the file from a pinned gtopt commit |
| UnitCommitment.jl test fixtures | `benchmarks/unitcommitment_jl/*` (3) | UChicago Argonne, LLC (Argonne National Laboratory) | **BSD-3-Clause** (UnitCommitment.jl `LICENSE.md`, reproduced in each `source/NOTICE.md`) | fixtures unchanged (gzip) + gtopt cases |
| Sienna PowerSystemsTestData (`118-Bus/`; `5-Bus/` and `psy_data/`) | `usa/production_cost/nrel118_2024w01`, `benchmarks/sienna/*` (7) | NREL / Alliance for Sustainable Energy, LLC; NREL-118 data by I. Peña, C. B. Martinez-Anido and B.-M. Hodge | **No licence** (no licence file in the repository) | **Nothing redistributed**: README, sha256 manifest and catalog entry only; `tools/get_case.py fetch` downloads the pinned commit and converts locally |
| CUC-data (Morales-España and Tejada-Arango, 2019) | `benchmarks/papers/morales_espana_2019_cuc/*` (2) | G. Morales-España and D. A. Tejada-Arango | **No licence** (no licence file in the repository) | **Nothing redistributed**: README and catalog entry only; `tools/get_case.py fetch` downloads the pinned workbook and converts it with `cucdata2gtopt` |
| MATPOWER 8.0 distribution feeders `case33bw`, `case136ma` | `benchmarks/distribution/*` (2) | Data authors: M. E. Baran and F. F. Wu (33-bus); J. R. S. Mantovani, F. Casari and R. A. Romero (136-bus); distributed by MATPOWER (PSERC) | **No licence** for the data: MATPOWER's BSD-3-Clause licence explicitly does **not** cover its case files | **Nothing redistributed**: README and catalog entry only; `tools/get_case.py fetch` runs `mpdist2gtopt`, which downloads the MATPOWER 8.0 file and converts it locally |
| 36-node T&D test system, electronic companion (Chowdhury, Muñoz-Delgado, Alguacil and Contreras, 2025) | `benchmarks/papers/munoz_delgado_2021_itdep/itdep36` | N.-U.-R. Chowdhury, G. Muñoz-Delgado, N. Alguacil and J. Contreras | **CC BY 4.0** (Zenodo record 16452440) | workbook unchanged + gtopt case |

## Details and attribution

### CNDC and MHE (Bolivia)

- Publishers: Comité Nacional de Despacho de Carga, <https://www.cndc.bo/>;
  Ministerio de Hidrocarburos y Energías, <https://www.mhe.gob.bo>.
- Sources: CNDC *Memoria y Resultados de la Operación del SIN 2025*
  (<https://www.cndc.bo/wp-content/uploads/memorias/memyres_2025.pdf>) and
  the annual, daily and hydrological statistics of
  <https://www.cndc.bo/estadisticas/>; for `sin_2026_sddp` also the MHE
  *Plan Eléctrico Referencial 2035*
  (<https://www.mhe.gob.bo/wp-content/uploads/2025/10/PLAN-ELECTRICO-REFERENCIAL-2035-FINAL.pdf>)
  and public reservoir-rule documents (Empresa Misicuni, PROMETA / GAD
  Tarija).  Every file with URL and sha256 in the `source_manifest.json`
  of `bolivia/production_cost/cndc_sin_2025` and
  `bolivia/medium_long_term/sin_2026_sddp`.  The CNDC SDDP/NCP programming
  database (agents' login) was not used.
- Terms: the operational, statistical and regulatory data that the CNDC
  publishes on its portal are of public access and may be reproduced
  citing the source, <https://www.cndc.bo/>.  The CNDC is a public legal
  entity (non-state, non-profit) in charge of administering the Bolivian
  Wholesale Electricity Market (*Mercado Eléctrico Mayorista*) with
  transparency.  The MHE site states no terms; two figures of its plan
  are used.  The source files are not vendored only to keep the
  repository small: each case's `source_manifest.json` lists them
  (`fetch_sources.py` of `sin_2026_sddp` downloads and checks them).
- Attribution: *"Source: CNDC (Comité Nacional de Despacho de Carga,
  Bolivia), Memoria y Resultados de la Operación del SIN 2025 and
  operating and hydrological statistics, www.cndc.bo; converted to gtopt
  by the gtopt authors."*  For `sin_2026_sddp` add *"Ministerio de
  Hidrocarburos y Energías, Plan Eléctrico Referencial 2035"*.
- See [`bolivia/README.md`](bolivia/README.md).

### AEMO (Australia)

- Publisher: Australian Energy Market Operator, <https://www.aemo.com.au>.
- Source: 2026 Integrated System Plan (ISP) PLEXOS model and trace files,
  <https://www.aemo.com.au/energy-systems/major-publications/integrated-system-plan-isp/2026-integrated-system-plan-isp>
  (`2026 ISP Model.zip`, sha256
  `d25ad3905dd6e8bffcdd53f323d6caccd4d188f2e10c600d5a97a35d9616e6f2`, and
  the Solar, Wind, Hydro and Timeslice trace zips; hashes in the case
  README).  Scenario: Step Change.
- Terms: AEMO's copyright permissions
  (<https://aemo.com.au/privacy-and-legal-notices/copyright-permissions>):
  *"AEMO confirms its general permission for anyone to use AEMO Material
  for any purpose, but only with accurate and appropriate attribution of
  the relevant AEMO Material and AEMO as its author. You do not need to
  obtain specific permission to use AEMO Material in this way."*
  Confidential documents and reports commissioned by third parties are
  excluded.  AEMO gives no warranty on the model, which had confidential
  data removed.
- Attribution: *"Source: Australian Energy Market Operator (AEMO), 2026
  Integrated System Plan PLEXOS model (Step Change), © AEMO, used under
  AEMO's copyright permissions; converted to gtopt format."*
- See [`australia/README.md`](australia/README.md).

### CEN (Chile)

- Publisher: Coordinador Eléctrico Nacional, <https://www.coordinador.cl>.
- PCP model bases (PLEXOS): "Programa de Operación" portal,
  <https://programa.coordinador.cl/operacion/pcp/bases-modelo> (download
  bucket serves Chilean IP addresses only).  PLP data: same portal.
  Many earlier PCP days (up to September 2025) are also published as
  `PLEXOS<YYYYMMDD>.zip` under
  `https://www.coordinador.cl/wp-content/uploads/<YYYY>/<MM>/`; ten
  source-only days are fetched from there (URL and sha256 in
  `catalog.json`), not redistributed.
- Transmission planning (PET 2027): Diagnóstico annexes,
  <https://www.coordinador.cl/desarrollo/documentos/desarrollo-de-la-transmision/propuesta-de-expansion-de-transmision-del-sen-2027/diagnostico-2027/anexos-diagnostico-2027/>
  (Anexo IV.1 Base PLP, Anexo II Metodología); attribution *"Source:
  Coordinador Eléctrico Nacional (CEN), Propuesta de Expansión de
  Transmisión del SEN 2027, Diagnóstico, Anexo IV.1 (Base PLP)"*.
- Terms: data derived from public CEN publications; CEN keeps the rights
  on the original data.  No open licence is stated.
- Attribution: *"Source: Coordinador Eléctrico Nacional (CEN), Programa
  de Operación, PCP/PLP model bases of <date>; converted to gtopt by the
  gtopt authors."*
- `chile/medium_long_term/sen_interconnect_base` also uses ten
  end-of-December reservoir volumes from the CNE *Reporte Mensual*
  (Comisión Nacional de Energía, <https://www.cne.cl>; public publication,
  no licence stated).
- See [`chile/README.md`](chile/README.md).

### AMM and EOR (Guatemala)

- Publishers: Administrador del Mercado Mayorista, <https://www.amm.org.gt>
  (planning publications
  <https://www.amm.org.gt/ultpub/ultimas_pub_plani.php>; long-term
  programme databases such as
  `pdfs2/programas_despacho/03_PROGRAMAS_DE_LARGO_PLAZO/2026-2027/Base_de_datos_Programacion_2026-2027_Definitiva.rar`);
  Ente Operador Regional, <https://www.enteoperador.org> (maximum
  transfers, transfer-capacity studies).
- Terms: data derived from public AMM/EOR publications, which keep the
  rights; no open licence stated.
- Attribution: *"Source: Administrador del Mercado Mayorista (AMM) and
  Ente Operador Regional (EOR); converted to gtopt by the gtopt authors."*
- See [`guatemala/README.md`](guatemala/README.md).

### SEM Committee (Ireland)

- Publisher: SEM Committee (CRU, <https://www.cru.ie>, and Utility
  Regulator, <https://www.uregni.gov.uk>), <https://www.semcommittee.com>.
- Source: SEM-25-010, *SEM PLEXOS Model Validation 2024-2032 and
  Backcast Report*, 24 March 2025,
  <https://www.semcommittee.com/publications/sem-25-010-sem-plexos-model-validation-2024-2032-and-backcast-report>;
  model prepared by NERA Economic Consulting.
- Terms: no licence is stated on the page or in the archives; the CRU's
  terms have no reuse clause, the Utility Regulator's terms restrict
  reuse to personal, non-commercial use without written permission, and
  the NERA report carries a NERA copyright notice.  **The data are not
  redistributed here**; ask the CRU (<info@cru.ie>) before redistributing
  them or cases derived from them.
- Attribution: *"Source: SEM Committee (CRU and Utility Regulator), SEM
  PLEXOS Forecast Model 2024-2032, public version (SEM-25-010, March
  2025), model by NERA Economic Consulting; converted to gtopt."*
- See [`ireland/README.md`](ireland/README.md).

### COES (Peru)

- Publisher: Comité de Operación Económica del Sistema Interconectado
  Nacional, <https://www.coes.org.pe>.
- Source: *Estudio de Verificación del Margen de Reserva Firme Objetivo
  2026-2029*, Anexo D, `DatosSDDP_CasoBase.zip` (PSR SDDP 17.3 base cases).
- Terms: public COES publication; COES keeps the rights; cite COES as the
  source; no open licence stated.
- Attribution: *"Source: COES, Estudio de Verificación del Margen de
  Reserva Firme Objetivo 2026-2029, Anexo D; converted to gtopt by the
  gtopt authors."*
- `peru/medium_long_term/coes_mrfo_interconnect_base` also uses the
  31-December useful volumes of the COES *Evaluación Anual* 2016-2025
  (<https://www.coes.org.pe>).
- See [`peru/README.md`](peru/README.md).

### UPME (Colombia)

- Publisher: Unidad de Planeación Minero Energética, <https://www.upme.gov.co>.
- Source: PSR SDDP database `baseUPME.mes_15anos_uninodal`, case *Esc
  12* (monthly, 2015-2030, uninodal), taken to be long-term scenario 12
  of the *Plan de Expansión de Referencia Generación – Transmisión
  2015-2029* (UPME, December 2015;
  <https://rise.esmap.org/data/files/library/colombia/Renewable%20Energy/Colombia_Plan_GT_2015-2029_VF_22-12-2015.pdf>,
  adopted by Resolución MinMinas 40095 de 2016).  The SDDP database is
  not hosted publicly by the UPME; its file names and sha256 are in
  `colombia/medium_long_term/upme_2015_uninodal/source_manifest.json`.
- Terms: no licence or reuse terms stated.  The source files are not
  redistributed here; the derived gtopt case is, with attribution,
  removable on request.
- Attribution: *"Source: UPME (Unidad de Planeación Minero Energética,
  Colombia), SDDP database of the Plan de Expansión de Referencia
  Generación – Transmisión 2015-2029, scenario 12; converted to gtopt by
  the gtopt authors."*
- See [`colombia/README.md`](colombia/README.md).

### MATPOWER `case3375wp` (Poland)

- Data author: Roman Korab, Silesian University of Technology
  (Politechnika Śląska), Gliwice.  File: MATPOWER `data/case3375wp.m`,
  tag 8.1, commit `1a828c7af590714499284e36ee9c81273388c594`,
  <https://github.com/MATPOWER/matpower>; sha256
  `f814bc31845cfbfb7754610f3c9b496a2dfd5eb3f86601ff8be015c21653722f`.
- Terms: MATPOWER `LICENSE`: *"The MATPOWER case files distributed with
  MATPOWER are not covered by the BSD license.  In most cases, the data
  has either been included with permission or has been converted from data
  available from a public source."*  File header: *"This data was
  graciously provided by, and is distributed with the permission of, Roman
  Korab"*.  Redistributed here unchanged, with attribution.
- Citations (MATPOWER `CITATION`: publications using MATPOWER *or its data
  files* should cite the MATPOWER paper):
  - R. D. Zimmerman, C. E. Murillo-Sánchez and R. J. Thomas, "MATPOWER:
    Steady-State Operations, Planning, and Analysis Tools for Power
    Systems Research and Education," *IEEE Trans. Power Systems*, vol. 26,
    no. 1, pp. 12-19, Feb. 2011, doi: 10.1109/TPWRS.2010.2051168.
  - R. D. Zimmerman and C. E. Murillo-Sánchez, *MATPOWER (Version 8.1)*,
    2025, doi: 10.5281/zenodo.15871662.
  - Origin of the Polish cases: J. Snodgrass et al. (incl. R. Korab),
    "Case Study of Enhancing the MATPOWER Polish Electric Grid," *2022 IEEE
    Texas Power and Energy Conference (TPEC)*, doi:
    10.1109/TPEC54980.2022.9750807.
- Attribution: *"Polish system winter 2007-08 evening peak (case3375wp),
  data by R. Korab (Silesian University of Technology), distributed with
  MATPOWER 8.1; converted to gtopt by the gtopt authors."*
- See [`poland/dc_opf/case3375wp/README.md`](poland/dc_opf/case3375wp/README.md).

### PGLib-OPF (benchmarks/ieee, usa/dc_opf)

- Publisher: IEEE PES Task Force on Benchmarks for Validation of Emerging
  Power System Algorithms, <https://github.com/power-grid-lib/pglib-opf>,
  tag `v23.07`, commit `dc6be4b2f85ca0e776952ec22cbd4c22396ea5a3`.
- Terms: PGLib-OPF `LICENSE`: *"Data License: Creative Commons Attribution
  4.0 International license ... See data files for specific copyright
  holders and attribution details."*  Each file names its copyright holder
  and repeats the CC BY 4.0 licence (text in
  [`LICENSES/CC-BY-4.0.txt`](LICENSES/CC-BY-4.0.txt)).  The changes made
  (xz compression; conversion to a DC OPF with linear costs) are listed in
  each case README.
- Citation: S. Babaeinejadsarookolaee et al., "The Power Grid Library for
  Benchmarking AC Optimal Power Flow Algorithms," arXiv:1908.02788, 2019,
  and the original source named in each file.
- Attribution: *"<system>, `<file>.m` from PGLib-OPF v23.07 (<copyright
  holder>; CC BY 4.0); converted to gtopt by the gtopt authors."*  (exact
  text per case in `catalog.json`, `terms.attribution`).
- See [`benchmarks/ieee/README.md`](benchmarks/ieee/README.md).

### Aysén reconstruction (chile/distribution/aysen_sea)

- Built by the gtopt authors with `gridrecon2gtopt` from public data:
  SEC / Ministerio de Energía distribution layers, CNE Sistemas Medianos
  tariff studies and statistics, CNE Energía Abierta, Ministerio de
  Energía / SMA layers and OpenStreetMap.  The feeder routes derive from
  OpenStreetMap (© OpenStreetMap contributors), so the case is a derived
  database under the **ODbL 1.0** ([`LICENSES/ODbL-1.0.txt`](LICENSES/ODbL-1.0.txt)):
  attribute OpenStreetMap and the Chilean sources, and share databases
  derived from it under the ODbL.  URLs in the case README.

### Texas A&M ACTIVSg (usa/dc_opf/activsg2000, activsg10k)

- Files `case_ACTIVSg2000.m` and `case_ACTIVSg10k.m` of MATPOWER 8.1
  (commit `1a828c7af590714499284e36ee9c81273388c594`); each header says
  "Licensed under the Creative Commons Attribution 4.0 International
  license" (**CC BY 4.0**, [`LICENSES/CC-BY-4.0.txt`](LICENSES/CC-BY-4.0.txt)).
- Cite A. B. Birchfield et al., IEEE TPWRS 32(4), 2017,
  doi:10.1109/TPWRS.2016.2616385.  Changes: xz compression; DC
  conversion by `pp2gtopt`.

### RTS-GMLC (usa/production_cost/rts_gmlc_w01, usa/unit_commitment/rts_gmlc_uc_d195)

- GridMod/RTS-GMLC v0.2.3 (commit `3ece0d3725c844056132393ee252b3083dd4eab4`).
  The NREL data use disclaimer agreement allows use, copying and
  distribution for any purpose "provided that this entire notice
  appears in all copies"; the entire notice is in
  [`LICENSES/LicenseRef-NREL-RTS-GMLC-data-use.txt`](LICENSES/LicenseRef-NREL-RTS-GMLC-data-use.txt)
  and in every `source/NOTICE.md` and `case/NOTICE.md` of these cases.
- Cite C. Barrows et al., IEEE TPWRS 35(1), 2020,
  doi:10.1109/TPWRS.2019.2925557, and credit DOE/NREL/ALLIANCE.

### WECC 240-bus (usa/dc_opf/wecc240_2018, usa/production_cost/wecc240_2018w30)

- eudoxys/wecc240 (commit `193dd98fc6012c15e070cf8fad07af1d2017f144`),
  **MIT**: © Eudoxys Sciences LLC and Alliance for Sustainable Energy,
  LLC; `LICENSE` and `COPYRIGHT.md` copied into each `source/`
  ([`LICENSES/MIT.txt`](LICENSES/MIT.txt)).
- Cite H. Yuan et al., IEEE PES T&D 2020, doi:10.1109/TD39804.2020.9299666.

### WECC 179-bus and gtopt-repository recipes

- `usa/dc_opf/wecc179`: ANDES `wecc.raw` (commit
  `9341e6270cec68ebf118e67e612d28c85bc000b8`); the data have no stated
  licence, so nothing is redistributed.
- `usa/unit_commitment/pjm2017_example1_*` and
  `benchmarks/ieee/ieee24_tep_corridors`: case files of the gtopt
  repository (AGPL-3.0-or-later OR LicenseRef-gtopt-commercial),
  downloaded from a pinned commit, not redistributed.

### UnitCommitment.jl (benchmarks/unitcommitment_jl)

- Publisher: Argonne National Laboratory,
  <https://github.com/ANL-CEEESA/UnitCommitment.jl>, branch `dev`, commit
  `3e4fd1b6370900b4053eb04856d534dc72e37012`, files `test/fixtures/*.json.gz`.
- Terms: BSD-3-Clause, *"Copyright © 2020-2022, UChicago Argonne, LLC"*;
  the licence text and disclaimer are reproduced in each case's
  `source/NOTICE.md`, which must accompany redistributed copies.  The
  365-day benchmark instances UnitCommitment.jl serves from its website
  are outside the licensed repository and are not included.
- Citation: A. S. Xavier, A. M. Kazachkov, O. Yurdakul, J. He and F. Qiu,
  *UnitCommitment.jl (Version 0.4)*, Zenodo, 2024,
  doi:10.5281/zenodo.4269874.
- See [`benchmarks/unitcommitment_jl/README.md`](benchmarks/unitcommitment_jl/README.md).

### Sienna PowerSystemsTestData (benchmarks/nrel, benchmarks/sienna)

- Publisher: NREL Sienna, <https://github.com/Sienna-Platform/PowerSystemsTestData>
  (formerly `NREL-Sienna/PowerSystemsTestData`), commit
  `a2ecae9ff3cfe6d219744f1b10e4edd4eeecabc9`.
- Terms: **no licence** file or statement in the repository.  **Nothing
  is redistributed here**: the NREL-118 recipe lists the 125 files it
  needs with their sha256 (`upstream.sha256`); the Sienna 5-bus recipes
  rely on gtopt's `sienna2gtopt`, which pins the commit and the sha256
  of the 13 files it downloads.
- Citation (NREL-118): I. Peña, C. B. Martinez-Anido and B.-M. Hodge, "An
  Extended IEEE 118-Bus Test System With High Renewable Penetration,"
  IEEE Trans. Power Systems 33(1), 2018, doi:10.1109/TPWRS.2017.2695963.
- See [`benchmarks/nrel/README.md`](benchmarks/nrel/README.md) and
  [`benchmarks/sienna/README.md`](benchmarks/sienna/README.md).

### CUC-data (benchmarks/papers/morales_espana_2019_cuc)

- Authors: G. Morales-España and D. A. Tejada-Arango,
  <https://github.com/datejada/CUC-data>, commit
  `624abbbdc9f83095c02b34174e52c76f77ddfa36`.
- Terms: **no licence** file or statement in the repository; nothing is
  redistributed here.  `tools/get_case.py fetch` downloads the workbooks
  (sha256 in `catalog.json`).
- Citation: G. Morales-España and D. A. Tejada-Arango, "Modeling the
  Hidden Flexibility of Clustered Unit Commitment," IEEE Trans. Power
  Systems 34(4), 2019, pp. 3294-3296, doi:10.1109/TPWRS.2019.2908051.
- See [`benchmarks/papers/morales_espana_2019_cuc/README.md`](benchmarks/papers/morales_espana_2019_cuc/README.md).

### MATPOWER distribution feeders (benchmarks/distribution)

- Distributor: MATPOWER, <https://github.com/MATPOWER/matpower>, release
  `8.0`, files `data/case33bw.m` and `data/case136ma.m` (sha256 in each
  case README).
- Terms: MATPOWER's `LICENSE`: *"The MATPOWER case files distributed with
  MATPOWER are not covered by the BSD license."*  These two files state no
  other licence, so nothing is redistributed here: `tools/get_case.py
  fetch` runs gtopt's `mpdist2gtopt`, which downloads the file and builds
  the case locally.
- Citation: the original data source named in each case README (Baran
  and Wu, 1989; Mantovani, Casari and Romero, 2000) and the MATPOWER
  paper (R. D. Zimmerman, C. E. Murillo-Sánchez and R. J. Thomas, IEEE
  Trans. Power Systems 26(1), 2011, doi:10.1109/TPWRS.2010.2051168).
- See [`benchmarks/distribution/README.md`](benchmarks/distribution/README.md).

### 36-node T&D test system (benchmarks/papers/munoz_delgado_2021_itdep)

- Authors: N.-U.-R. Chowdhury, G. Muñoz-Delgado, N. Alguacil and
  J. Contreras, *Electronic companion (Dataset) — Privacy-Preserving
  Coordinated Expansion Planning of Transmission and Distribution
  Systems*, Zenodo, 2025, doi:10.5281/zenodo.16452440, file `01. 36 Node
  Test System Input Data.xlsx`.
- Terms: **CC BY 4.0** (Zenodo record; text in
  [`LICENSES/CC-BY-4.0.txt`](LICENSES/CC-BY-4.0.txt)).  The workbook is
  redistributed unchanged; the gtopt case is converted from it.
- Citation: G. Muñoz-Delgado, J. Contreras, J. M. Arroyo, A. Sánchez de
  la Nieta and M. Gibescu, "Integrated Transmission and Distribution
  System Expansion Planning Under Uncertainty," IEEE Trans. Smart Grid
  12(5), 2021, pp. 4113-4125, doi:10.1109/TSG.2021.3071385, and the
  dataset above.
- Attribution: *"36-node test system input data, Chowdhury,
  Muñoz-Delgado, Alguacil and Contreras, Zenodo
  doi:10.5281/zenodo.16452440 (CC BY 4.0); converted to gtopt by the
  gtopt authors."*
- See [`benchmarks/papers/munoz_delgado_2021_itdep/itdep36/README.md`](benchmarks/papers/munoz_delgado_2021_itdep/itdep36/README.md).

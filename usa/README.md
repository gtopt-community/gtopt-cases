# United States of America

> [!WARNING]
> **Provided AS IS — not validated by the data authors.**  These cases are
> built with gtopt's own conversion tools and checked only as far as the
> gtopt authors can.  They have **not** been validated by the authors of
> the data, by the system operators named below or by the utilities whose
> historical networks some of them derive from, and they come **with no
> warranty**.  None of them is a model of today's US grid; never use one
> as a reference for operational or financial analysis.  All rights to
> the original data belong to their authors.  See
> [DISCLAIMER.md](../DISCLAIMER.md).

Entry point for every US-origin power system in this repository.  A
system is placed here when it **represents** a US region or a real (often
historical) US system, even when the network is synthetic or reduced; the
"Represents" column says which, links the operator or utility, and cites
the source of the claim.  US-origin test systems that represent no
region stay in [`benchmarks/`](../benchmarks/README.md) and are listed at
the end of this page.

Each case folder has its own README: origin and citation, licence,
how the case was built (converter command), how to run it with gtopt, and
the solver (any LP solver; HiGHS is the open-source reference).  Inputs
only: no results are published here.

## Systems in this section

| System | Represents | Size | gtopt cases | Licence of the data |
|---|---|---|---|---|
| IEEE 14-bus (PGLib-OPF v23.07) | Historical portion of the **American Electric Power (AEP)** system, US Midwest, February 1962; not today's grid ([AEP](https://www.aep.com)). Source: [UW Power Systems Test Case Archive](https://labs.ece.uw.edu/pstca/pf14/pg_tca14bus.htm) | 14 buses, 5 units, 20 branches | DC OPF: [pglib_opf_case14_ieee](dc_opf/pglib_opf_case14_ieee/README.md) | CC BY 4.0 (vendored) |
| IEEE 30-bus (PGLib-OPF v23.07) | Historical portion of the **AEP** system, US Midwest, late 1961. Source: [UW archive](https://labs.ece.uw.edu/pstca/pf30/pg_tca30bus.htm) | 30 buses, 6 units, 41 branches | DC OPF: [pglib_opf_case30_ieee](dc_opf/pglib_opf_case30_ieee/README.md) | CC BY 4.0 (vendored) |
| IEEE 57-bus (PGLib-OPF v23.07) | Historical portion of the **AEP** system, US Midwest, early 1960s. Source: [UW archive](https://labs.ece.uw.edu/pstca/pf57/pg_tca57bus.htm) | 57 buses, 7 units, 80 branches | DC OPF: [pglib_opf_case57_ieee](dc_opf/pglib_opf_case57_ieee/README.md) | CC BY 4.0 (vendored) |
| IEEE 118-bus (PGLib-OPF v23.07) | Historical portion of the **AEP** system, US Midwest, December 1962. Source: [UW archive](https://labs.ece.uw.edu/pstca/pf118/pg_tca118bus.htm) | 118 buses, 54 units, 186 branches | DC OPF: [pglib_opf_case118_ieee](dc_opf/pglib_opf_case118_ieee/README.md) | CC BY 4.0 (vendored) |
| NREL-118 | The IEEE 118-bus AEP network (above) with NREL's modern fleet and renewable / load time series (Peña, Martinez-Anido and Hodge, IEEE TPWRS 33(1), 2018, doi:[10.1109/TPWRS.2017.2695963](https://doi.org/10.1109/TPWRS.2017.2695963)); a test system, not today's AEP grid | 118 buses, 327 units, 186 lines | Production cost (one week, hourly): [nrel118_2024w01](production_cost/nrel118_2024w01/README.md) | no licence stated: fetch recipe |
| New England 39-bus (PGLib-OPF v23.07) | Reduced historical equivalent of the **New England** power system (PGLib-OPF header: "39 bus New England system"); not today's grid ([ISO New England](https://www.iso-ne.com)) | 39 buses, 10 units, 46 branches | DC OPF: [pglib_opf_case39_epri](dc_opf/pglib_opf_case39_epri/README.md) | CC BY 4.0 (vendored) |
| PJM 5-bus (PGLib-OPF v23.07) | Illustrative example based on PJM training material (Li and Bo, IEEE PES GM 2010, doi:[10.1109/PES.2010.5589973](https://doi.org/10.1109/PES.2010.5589973)); **not** a model of the PJM network ([PJM](https://www.pjm.com)) | 5 buses, 5 units, 6 branches | DC OPF: [pglib_opf_case5_pjm](dc_opf/pglib_opf_case5_pjm/README.md) | CC BY 4.0 (vendored) |

Being added (next update of this page; inputs prepared, licences checked):
Texas A&M synthetic grids **ACTIVSg2000** (synthetic, representative of
Texas, [ERCOT](https://www.ercot.com)) and **ACTIVSg10k** (synthetic,
representative of the US part of the Western Interconnection,
[WECC](https://www.wecc.org)), both CC BY 4.0; **RTS-GMLC** (synthetic,
placed in the US Southwest between Los Angeles and Las Vegas, with load
shapes of LADWP, NV Energy and APS; NREL data-use agreement); **WECC
240-bus** (NREL reduced WECC model, 2018 fleet; MIT); **WECC 179-bus**
(reduced WECC equivalent; fetch recipe); and the **PJM 2017 fast-start
pricing example** (PJM, "Proposed Enhancements to Energy Price
Formation", 2017).

## Generic US-origin test systems (kept in `benchmarks/`)

These come from US sources but represent no region or real system:

| System | Why generic | Where |
|---|---|---|
| IEEE RTS-79 (24 buses) and RTS-96 (73 buses) | Built by the IEEE Reliability Test System Task Force as a generic reliability test system (IEEE Trans. PAS-98(6), 1979; IEEE TPWRS 14(3), 1999); RTS-96 is three copies of the RTS-79 area | [pglib_opf_case24_ieee_rts](../benchmarks/ieee/pglib_opf_case24_ieee_rts/README.md), [pglib_opf_case73_ieee_rts](../benchmarks/ieee/pglib_opf_case73_ieee_rts/README.md) |
| IEEE 300-bus | Developed by the IEEE Test Systems Task Force (1993); no documented regional basis | [pglib_opf_case300_ieee](../benchmarks/ieee/pglib_opf_case300_ieee/README.md) |
| Sienna `c_sys5*` systems | PowerSimulations.jl test fixtures built on the PJM 5-bus topology | [benchmarks/sienna](../benchmarks/sienna/README.md) |

Machine-readable index: [`catalog.json`](../catalog.json) (entries with
`"country": "usa"`; moved entries keep their former id in `moved_from`).

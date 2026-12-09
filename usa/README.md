# <img src="https://flagcdn.com/w40/us.png" width="28" align="absmiddle" alt="🇺🇸"> United States — synthetic and historical systems that represent US regions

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

Every US-origin power system in this repository.  **None is a real
operator's network today**: each one is a synthetic grid drawn over a
real region, a reduced equivalent of a real interconnection, or a
historical portion of a utility's system.  A system is placed here when
it **represents** a US region; the "Represents" line of each case README
says which, links the operator or utility, and cites the source of the
claim.  US-origin test systems that represent no region stay in
[`benchmarks/`](../benchmarks/README.md) and are listed at the end.

Each case folder has its own README: origin and citation, licence, how
the case was built (converter command), how to run it with gtopt, and
the solver (any LP solver; HiGHS is the open-source reference).  Inputs
only: no results are published here.

## Systems in this section

| Region | System | Cases |
|---|---|---|
| Texas | **ACTIVSg2000**: a 2,000-bus synthetic grid drawn by Texas A&M University over the footprint of the Electric Reliability Council of Texas ([ERCOT](https://www.ercot.com)), "statistically similar to actual transmission system models but without modeling any actual lines" (file header); CC BY 4.0, files kept here | • [activsg2000](dc_opf/activsg2000/README.md): single-hour DC optimal power flow, 2,000 buses, 432 units, 3,206 branches |
| Western US | **ACTIVSg10k**: a 10,000-bus synthetic grid by Texas A&M over the US part of the Western Interconnection, whose reliability rules are set by the Western Electricity Coordinating Council ([WECC](https://www.wecc.org)); CC BY 4.0, files kept here | • [activsg10k](dc_opf/activsg10k/README.md): single-hour DC optimal power flow, 10,000 buses, 1,937 units, 12,706 branches |
| Western US | **WECC 240-bus reduced model**: an equivalent of the whole Western Interconnection, first built by the California ISO as a market-design prototype and updated by NREL to the 2018 generation fleet (Yuan et al., 2020, doi:[10.1109/TD39804.2020.9299666](https://doi.org/10.1109/TD39804.2020.9299666)); 2018 case of [eudoxys/wecc240](https://github.com/eudoxys/wecc240), MIT, files kept here | • [wecc240_2018](dc_opf/wecc240_2018/README.md): single-hour DC optimal power flow of the 2018 case, 243 buses, 140 units<br>• [wecc240_2018w30](production_cost/wecc240_2018w30/README.md): hourly economic dispatch of the week of 23–29 July 2018, with hourly loads at 130 buses |
| Western US | **WECC 179-bus reduced model**: a 29-machine dynamic-study equivalent of the Western Interconnection from an EPRI study of 1994, per the IEEE PES test cases library of sustained oscillations ([UTK](https://web.eecs.utk.edu/~kaisun/Oscillation/)); no licence stated, so a recipe downloads it | • [wecc179](dc_opf/wecc179/README.md): single-hour DC optimal power flow with uniform synthetic costs (10 USD/MWh, a network case, not an economic one) |
| US Southwest | **RTS-GMLC**: the IEEE Reliability Test System (73 buses) placed by NREL and the Grid Modernization Laboratory Consortium "in SW United States that roughly covers L.A. to L.V.", with the 2020 load shapes of the Los Angeles Department of Water and Power, NV Energy and Arizona Public Service and solar and wind profiles of the region; "not intended to represent existing infrastructure"; NREL data use agreement, files kept here with its notice | • [rts_gmlc_w01](production_cost/rts_gmlc_w01/README.md): hourly economic dispatch of the first week of 2020 with an AC power-flow check of every hour<br>• [rts_gmlc_uc_d195](unit_commitment/rts_gmlc_uc_d195/README.md): day-ahead hourly unit commitment of 13 July 2020, plus the 5-minute real-time loads and renewables of that day for a security-constrained economic dispatch replay |
| US Midwest (historical) | **IEEE 14, 30, 57 and 118 buses**: portions of the American Electric Power ([AEP](https://www.aep.com)) system as it was in 1961–62, per the University of Washington [Power Systems Test Case Archive](https://labs.ece.uw.edu/pstca/); not today's grid; PGLib-OPF, CC BY 4.0, files kept here | • [pglib_opf_case14_ieee](dc_opf/pglib_opf_case14_ieee/README.md): DC optimal power flow, 14 buses (February 1962)<br>• [pglib_opf_case30_ieee](dc_opf/pglib_opf_case30_ieee/README.md): DC optimal power flow, 30 buses (late 1961)<br>• [pglib_opf_case57_ieee](dc_opf/pglib_opf_case57_ieee/README.md): DC optimal power flow, 57 buses (early 1960s)<br>• [pglib_opf_case118_ieee](dc_opf/pglib_opf_case118_ieee/README.md): DC optimal power flow, 118 buses (December 1962) |
| US Midwest network, Western US fleet (hybrid) | **NREL-118**: Hybrid, not a real system: the network is the IEEE 118-bus test case, a historical portion of the American Electric Power ([AEP](https://www.aep.com)) system (US Midwest, December 1962; [UW Power Systems Test Case Archive](https://labs.ece.uw.edu/pstca/pf118/pg_tca118bus.htm)), and the generation fleet is reconfigured into three regions of the US Western Interconnection from the WECC 2024 Common Case, with time-synchronous hourly load, wind and solar series for 8,784 hours (Peña, Martinez-Anido and Hodge, IEEE TPWRS 33(1), 2018, doi:[10.1109/TPWRS.2017.2695963](https://doi.org/10.1109/TPWRS.2017.2695963); abstract, [OSTI 1416258](https://www.osti.gov/biblio/1416258)); no licence stated, so a recipe downloads it | • [nrel118_2024w01](production_cost/nrel118_2024w01/README.md): hourly economic dispatch of the first week of the year |
| New England (historical) | **New England 39-bus**: a reduced historical equivalent of the New England system (PGLib-OPF header: "39 bus New England system"), the region of [ISO New England](https://www.iso-ne.com) today; PGLib-OPF, CC BY 4.0, files kept here | • [pglib_opf_case39_epri](dc_opf/pglib_opf_case39_epri/README.md): DC optimal power flow, 39 buses, 10 units |
| PJM examples | Teaching examples of [PJM Interconnection](https://www.pjm.com), the regional transmission organization of 13 eastern states and the District of Columbia; **not** models of the PJM network | • [pglib_opf_case5_pjm](dc_opf/pglib_opf_case5_pjm/README.md): DC optimal power flow of the 5-bus system based on PJM training material (Li and Bo, 2010, doi:[10.1109/PES.2010.5589973](https://doi.org/10.1109/PES.2010.5589973))<br>• [pjm2017_example1_fixed](unit_commitment/pjm2017_example1_fixed/README.md): the 3-bus example of PJM's 2017 fast-start pricing proposal, prices with the commitment fixed (recipe)<br>• [pjm2017_example1_fast_start](unit_commitment/pjm2017_example1_fast_start/README.md): the same example priced with the fast-start units relaxed (recipe) |

Not built yet: AC-check variants of ACTIVSg and WECC 240 (waiting for a
gtopt builder fix) and a unit-commitment variant of WECC 240 (the source
has no commitment data).

## Generic US-origin test systems (kept in `benchmarks/`)

These come from US sources but represent no region or real system:

| System | Why generic | Cases |
|---|---|---|
| IEEE RTS-79 (24 buses) and RTS-96 (73 buses) | Built by the IEEE Reliability Test System Task Force as a generic reliability test system (IEEE Trans. PAS-98(6), 1979; IEEE TPWRS 14(3), 1999); RTS-96 is three copies of the RTS-79 area | • [pglib_opf_case24_ieee_rts](../benchmarks/ieee/pglib_opf_case24_ieee_rts/README.md): DC optimal power flow<br>• [pglib_opf_case73_ieee_rts](../benchmarks/ieee/pglib_opf_case73_ieee_rts/README.md): DC optimal power flow<br>• [ieee24_tep_corridors](../benchmarks/ieee/ieee24_tep_corridors/README.md): transmission expansion with seven new corridors (recipe) |
| IEEE 300-bus | Developed by the IEEE Test Systems Task Force (1993); no documented regional basis | • [pglib_opf_case300_ieee](../benchmarks/ieee/pglib_opf_case300_ieee/README.md): DC optimal power flow |
| Sienna `c_sys5*` systems | PowerSimulations.jl test fixtures built on the PJM 5-bus topology | • [benchmarks/sienna](../benchmarks/sienna/README.md): seven test systems (recipes) |

Machine-readable index: [`catalog.json`](../catalog.json) (entries with
`"country": "usa"`; moved entries keep their former id in `moved_from`).

<sub>**Terms.**
**OPF**: optimal power flow, the least-cost dispatch that respects the network.
**DC OPF** uses the linear (DC) approximation of the network, active power only.
**UC**: unit commitment, deciding which plants are on in each hour, with start-up costs, minimum output and minimum up/down times (a mixed-integer problem).
**SCED**: security-constrained economic dispatch, the real-time dispatch (every 5 minutes in the US) that sets each committed plant's output within line limits.
**AC check**: an AC power-flow run on the dispatch to verify voltages, reactive power and losses.
**HVDC**: high-voltage direct current.
**MATPOWER**: the open power-flow tool whose case files several systems come from.
**ISO / RTO**: independent system operator / regional transmission organization.</sub>

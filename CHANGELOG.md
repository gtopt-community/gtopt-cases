# Changelog

All notable changes to gtopt-cases are recorded here.  The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and releases
are numbered with [Semantic Versioning](https://semver.org/):

- **major**: a case is removed or moved to another path, or the case
  format needs a newer gtopt major version;
- **minor**: new cases, countries or applications, or a case rebuilt
  with different results (new source data, converter flags or profile);
- **patch**: documentation, metadata and tooling fixes that leave every
  `case/` unchanged.

Each release states the minimum gtopt version its cases need.  From
1.4.0 on, a release takes the number of the gtopt release it is built
and checked with (gtopt-cases 1.4.0 = gtopt 1.4.0); a fix between gtopt
releases is a patch (1.4.1, ...), and the rules above decide whether a
change waits for the next gtopt minor release.

## [Unreleased]

## [1.5.1] - 2026-12-28

Needs **gtopt 1.5.0 or later** (checked with 1.5.1): the cases below do
not load with it in their 1.4.0 form, and gtopt 1.4.0 does not read the
new one.

### Fixed

- **Option names of gtopt 1.5.0.**  `loss_cost_eps` is now
  `loss_thermal_cost` (same values), and the removed
  `stationary_gap_ceiling` is gone; without this gtopt 1.5 stops with
  "Could not find member in JSON class".  Cases: `plp_2y`, `plp_5y`,
  `plp_23y`, the six `plp_pet27`, `sen_2026`, `sen_interconnect_base`,
  Peru `coes_mrfo_interconnect_base`, Bolivia `cndc_sin_2025` and
  `sin_2026_sddp`, and the four `interconnections/`.  Nothing else in
  these JSON files changes.  The SDDP cases that had
  `stationary_gap_ceiling: 0.4` now stop by gtopt's own stationary rule.
- **The SDDP cases state their cut sharing.**  `cut_sharing_mode: none`,
  the mode they already ran with, is now written in the case, so that a
  new default of gtopt does not change them: Colombia
  `upme_2015_uninodal`, the six Guatemala `sddp_plp_*` and the four Peru
  `coes_mrfo_*`.
- **Hard operating rules say `penalty hard`.**  The reservoir rules
  (`*.pampl`) of `sin_2026_sddp`, `coes_mrfo_interconnect_base` and the
  four `interconnections/` wrote a hard row as a penalty of 0, which
  gtopt refuses as ambiguous since 1.4.1.  The rows and their right-hand
  sides are the same (the LP files gtopt 1.4.0 writes are identical);
  params that nothing reads any more are dropped.
- **Converter flags**: `--loss-cost-eps` is `--loss-thermal-cost` in
  `catalog.json` and the READMEs, as `plexos2gtopt` 1.5 names it, so
  `tools/get_case.py` works with the gtopt 1.5 Python tools.

## [1.4.0] - 2026-12-14

Needs **gtopt 1.4.0 or later**: large case JSONs are `<name>.json.zst`.
The version number follows gtopt from this release on (1.1.0 - 1.3.0
were never released).

### Added

- **aysen_sea: figures and how the case is built.**  The README gets a
  step-by-step description of the `gridrecon2gtopt` build, a network map
  of the SEA, a Coyhaique map on OpenStreetMap with nominal voltages per
  feeder and transformer, and the 2024 operation (by block and a typical
  day per season) from the HiGHS results.  `case/` unchanged.

### Changed

- **`demand_fail_cost` now carries the PLP falla cost (VOLL); was 0.**
  The plp2gtopt-derived and cascade cases wrote
  `model_options.demand_fail_cost: 0` and priced every demand with its
  own `fcost`.  `demand_fail_cost` is now the cheapest falla / deficit
  cost of the case (owner decision: the minimum when it varies):
  492.4 USD/MWh (plp_2y), 467.2 USD/MWh (plp_5y, sen_2026, both
  interconnection families), 850 USD/MWh (plp_23y, plp_pet27), 1000
  USD/MWh (Bolivia sin_2026), 6000 USD/MWh (Peru sein_2026).  The
  per-demand `fcost` equal to it is removed (redundant).  It is kept
  only where a bus prices curtailment differently: the Bolivian
  (1000 USD/MWh) and Peruvian (6000 USD/MWh) demands of the
  `interconnections/chile_bolivia` and `interconnections/chile_peru`
  cases.  Every demand already had a curtailment column at that cost,
  so demand curtailment is unchanged; what changes is the price of the
  SDDP elastic slacks (and of `loss_overflow_cost` / calibrated AC
  reserves where used), which fell back to the built-in 1000 USD/MWh
  when `demand_fail_cost` was 0.  44 case JSONs.

- **No violated-constraint cost in the cases**: the cases no longer use
  the removed inputs `model_options.state_violation_cost`, the
  per-element `scost` of storages or `model_options.elastic_energy_value`.
  Only `state_violation_cost: 1000` was present: it is dropped from 36
  case JSONs of the Chile, Peru, Bolivia and interconnection SDDP /
  cascade cases.  It is also dropped, with the plp2gtopt argument
  `state_fail_cost`, from 3 `plp2gtopt_state.json` snapshots.  gtopt no longer has a state-violation
  cost: the SDDP elastic slacks are priced only at `demand_fail_cost`
  times the element's energy-equivalent factor.  The released gtopt
  resolves these cases (`demand_fail_cost: 0`) to the built-in 1000
  USD/MWh, the value they set, so released gtopt gives the same results.
  Results of SDDP runs with elastic activity may change once a gtopt
  without the old keys is used.
- **Committed CSV files of 4 KiB or more are `.csv.zst`** (zstd -19),
  smaller ones plain; `.csv.xz` / `.gz` / `.bz2` / `.lz4` are no longer
  committed.  The 18 `.csv.xz` sources of the Chilean PLP cases and the
  Guatemala `ncp_pdd` case are now `.csv.zst` (catalog hashes updated;
  cases unchanged).  The `boundary_cuts.csv` of the PLP cases and the
  large Australia trace CSVs stay plain while released gtopt reads them
  only uncompressed (`tools/csv_uncompressed_allow.txt`).
  `tools/check_committed_csv.py`, run by `tools/check_repo.sh`, guards the
  rule (CONTRIBUTING.md, "Compressed CSV files").
- **Case JSONs over 1 MB are `.json.zst`** (zstd -19): the 14 Chilean
  PCP days, the two Australian ISP expansion cases, `case3375wp`,
  `case118_initcond`, the two Guatemala NCP cases and the two Aysén
  distribution cases (132.6 MB -> 5.4 MB).  gtopt reads `.json.zst`
  directly (and falls back from `x.json` to `x.json.zst`); run commands,
  `catalog.json` and the READMEs name the new files.  The history is
  not rewritten: git already packs the old plain JSONs to about 7.5 MB,
  so the change shrinks checkouts, not clones.

### Added

- **United States section (`usa/`)**: every US-origin system that
  represents a US region, with a "Represents" line and its source.
  - Moved from `benchmarks/` (pointers left there): IEEE 14, 30, 57 and
    118 buses (historical AEP portions), New England 39, PJM 5-bus,
    NREL-118.
  - New, vendored: Texas A&M ACTIVSg2000 and ACTIVSg10k DC OPF (CC BY
    4.0); RTS-GMLC first week of 2020 and the 13 July 2020 unit
    commitment with 5-minute snapshots (NREL data use agreement); WECC
    240-bus 2018 DC OPF and one hourly week (MIT).
  - New, recipes: WECC 179-bus DC OPF, PJM 2017 fast-start pricing
    example (two pricing modes).
  - Tools: `tools/stage_make_case.py`, `tools/build_wecc240.py`;
    `tools/get_case.py` writes `.json.zst` outputs.
- **Benchmarks**: `benchmarks/ieee/ieee24_tep_corridors` (recipe),
  IEEE RTS-79 transmission expansion with seven new corridors.
- **Chile: `chile/distribution/aysen_sea/`**, the Aysén case inputs
  (first published in gtopt 1.3.0), now in this repository.

- **Colombia** (SIN · UPME): `colombia/medium_long_term/upme_2015_uninodal`,
  a 16-year monthly SDDP case (2015-2030, 5 load blocks, 40 historical
  hydrologies, one bus) converted with `sddp2gtopt` from the UPME PSR
  SDDP database of the *Plan de Expansión de Referencia Generación –
  Transmisión 2015-2029*, scenario 12.  The SDDP database is not hosted
  publicly by the UPME and is not redistributed (file names and sha256 in
  `source_manifest.json`); only the gtopt case is published.
- **Chile: `chile/medium_long_term/sen_2026`**, the SEN alone of the
  Chile – Bolivia study: `interconnections/chile_bolivia/clbo_S0_g650`
  with every Bolivian element removed (2026, 12 monthly stages × 9
  blocks, 16 hydrologies, SDDP cascade, PLP boundary cuts).  Linked from
  `interconnections/chile_bolivia/README.md` as the Chile-alone reference.
- **Chile: the Aysén medium-size system (SEA)**, a second Chilean
  system next to the SEN: a hybrid transmission + distribution case
  (DC backbone, LinDistFlow feeders, AC check) rebuilt from public SEC,
  CNE and Ministerio de Energía data.  It was first
  published in gtopt 1.3.0 (`cases/aysen_sea`); `chile/distribution/`
  describes it and how to run it.
- **Benchmarks** for the study catalogue of the gtopt 1.3.0 manual:
  - `benchmarks/distribution/`: a new family, the Baran–Wu 33-bus
    (`case33bw`) and Mantovani et al. 136-bus (`case136ma`) distribution
    feeders as LinDistFlow loss-minimum reconfiguration MIPs; recipes
    only (MATPOWER's case files have no licence), built by
    `tools/get_case.py fetch` with gtopt's `mpdist2gtopt`;
  - `benchmarks/papers/munoz_delgado_2021_itdep/itdep36`: the 36-node
    integrated transmission and distribution expansion system of
    Muñoz-Delgado et al. (IEEE Trans. Smart Grid, 2021), from the CC BY
    4.0 Zenodo companion of the authors; the workbook in `source/`, the
    gtopt case (mixed DC / LinDistFlow MIP, no distributed generation)
    in `case/`, built with `opendss2gtopt-bench-itdep`.
  Needs gtopt master of December 2026 or later.
- **Australia**: `australia/expansion/isp2026_sc_exp_fy28_cheby64`, the
  FY2028 expansion year of the AEMO 2026 ISP Step Change database with
  one typical week per month sampled at 64 Chebyshev nodes (point
  stages, Clenshaw-Curtis `cc` storage rule), solved as one monolithic
  LP; the README gives the HiGHS reference objective.  `source/` keeps
  the scenario XML only (same file as `isp2026_sc_exp_fy28_3y`).  Needs
  gtopt master of 26 November 2026 or later.
- **Benchmarks**: a new top-level collection, `benchmarks/`, for standard
  test systems, example systems of other tools and published case
  studies, grouped by family (catalog entries with
  `"collection": "benchmarks"` and a `family`; the country entries get
  `"collection": "countries"`):
  - `benchmarks/ieee/`: 9 single-hour DC OPF cases from PGLib-OPF v23.07
    (CC BY 4.0): PJM 5-bus, IEEE 14, 30, 57, 118 and 300 buses, IEEE
    RTS-79 (24 buses) and RTS-96 (73 buses), New England 39-bus; source
    `.m` files kept (xz), converted with `pp2gtopt`;
  - `benchmarks/unitcommitment_jl/`: 3 unit-commitment MIPs from the
    UnitCommitment.jl test fixtures (BSD-3-Clause): `case14`,
    `case14_profiled`, `case118_initcond`; converted with
    `tools/ucjl2gtopt.py --mip`;
  - recipes only, no data redistributed (the sources have no licence):
    `benchmarks/nrel/nrel118_2024w01` (NREL-118, first week, from Sienna
    PowerSystemsTestData, `nrel118_to_gtopt`), 7 Sienna PowerSimulations.jl
    5-bus systems in `benchmarks/sienna/` (`sienna2gtopt`), and the two
    clustered unit-commitment case studies of Morales-España and
    Tejada-Arango (2019) in `benchmarks/papers/morales_espana_2019_cuc/`
    (CUC-data; converter `cucdata2gtopt`).
  Licence texts `LICENSES/CC-BY-4.0.txt` and `LICENSES/BSD-3-Clause.txt`.
- `tools/get_case.py`: plain-file and sha256-manifest downloads from a
  pinned upstream commit, cases whose converter fetches its own data
  (`"fetched_by": "converter"`), converters with their own command line
  (`converter.argv`, placeholders `{input}`, `{out_json}`, `{gtopt_src}`),
  `.xz`/`.gz` source decompression and `flatten` of a converter's
  time-series folder.
- This changelog.
- **Chile**: 14 source-only CEN PCP days, with no gtopt case built:
  test days for the study of negative nodal prices (2024-09-01,
  2024-10-03, 2024-12-15, 2025-02-17, 2025-04-10, 2025-04-27, 2025-06-26,
  2025-09-16) and for the comparison of line-loss models (2021-10-17,
  2021-10-24, 2026-05-10, 2026-05-25, 2026-11-03, 2026-11-09).  The four
  2026 days keep their PLEXOS input (`DATOS*.zip.xz`) in `source/`; the
  other ten are fetched on demand from the public `PLEXOS<date>.zip`
  files on www.coordinador.cl (sha256 in `catalog.json`), to keep the
  repository under its 400 MB limit.  PLEXOS databases 8.100 (2021),
  9.000 (2024) and 10.000 (2025-2026); they need `plexos2gtopt` from
  gtopt master of November 2026 or later.
- `tools/get_case.py fetch`: CEN PCP days (public PLEXOS file, or the
  bundle in `source/` plus the portal), `cache_members` extracted into
  the download cache, a default `case_json` for source-only entries, and
  the gtopt run command printed after each conversion.
- **Australia**: a first expansion-planning case,
  `australia/expansion/isp2026_sc_exp_fy28_3y`, from the AEMO 2026 ISP
  Step Change database: generation, storage and network-augmentation
  candidates over FY2028-FY2030 (plus a fill year), one representative
  day of 24 hourly blocks per month, solved as one monolithic LP.
  `source/` keeps the scenario XML only (the trace archives are not
  kept; see `source/NOT_KEPT.txt`).  Needs a gtopt build newer than the
  current release.
- **Australia**: three more weekly dispatches from the AEMO 2026 ISP
  Step Change database, so there is one week per season of 2027:
  `isp2026_sc_2027w16` (19-25 April), `isp2026_sc_2027w29` (19-25 July)
  and `isp2026_sc_2027w42` (18-24 October), each with its own `source/`
  (scenario XML and the trace files it reads, cut to the week) and
  `case/`.
- **Ireland**: three more weekly unit-commitment recipes from the SEM
  PLEXOS Forecast Model 2024-2032, one week per season of 2025:
  `sem_2025w16` (14-20 April), `sem_2025w29` (14-20 July) and
  `sem_2025w42` (13-19 October).  From April 2025 the model includes the
  Greenlink interconnector.  As for `sem_2025w03`, the data are not
  redistributed; `tools/get_case.py fetch <case>` builds them locally.

### Fixed

- **Chile PCP cases** (the 14 `pcp_*` weeks) load in gtopt 1.4: a
  penalty param declared in several `uc_*.pampl` files is now one
  family-prefixed param per file (`operational_soft_floor_penalty`,
  `reserve_penalty_1000`, ...; gtopt rejects a param defined twice), and
  the 12 weeks whose reserve constraints reference a battery's
  `uc_<bat>_gen` set `model_options.battery_commitment_synthetic = true`
  (battery unit commitment is opt-in since gtopt 1.4).  Both match what
  `plexos2gtopt` writes today; the LP is unchanged (LP-only build, same
  LP file).  Until gtopt accepts the inactive `0 <= 0` stubs of
  `uc_gas_offtake.pampl` again, run with
  `--set sanity_options.pampl_limits.reject_trivial_constraints=false`.
- `aysen_sea`: the run commands (catalog, READMEs) set `input_directory`
  to the folders holding the parquet data (`case/aysen_sea/`,
  `case/ldf/aysen_sea_ldf/`, `case/dc_equiv/aysen_sea_dc/`); they stopped
  with "no input file" before.
- **Chile PCP cases** (the 14 `pcp_*` weeks): rebuilt with
  `plexos2gtopt` from gtopt master `1d112feb1` (public `3dfa808d8`),
  flags unchanged.  The rebuild picks up the converter changes since the
  earlier development revision:
  - the end-of-horizon water values move from
    `monolithic_options.boundary_cuts_file` to `system.future_cost_array`
    (same `boundary_cuts.csv`);
  - BESS reserves are modelled natively (default `--bess-reserve
    native`) in the 12 weeks from 2025-11-09 on: the batteries that offer
    reserve carry `reserve_sustain_hours: 1`, their reserve provisions
    use provision factor 1 (instead of the hourly PLEXOS factors, e.g.
    0.2-0.82), and the PLEXOS `*_CF_GEN_COMP`, `*_CF_LOAD_COMP` and
    `UP/DOWNStorageBound_*` constraints that emulated them are kept but
    inactive;
  - the inactive constraint `Quintero_priority2` moves from
    `uc_operational.pampl` to the planning JSON (still inactive).
  The converter fix in this revision (battery charge power taken from the
  `Gen_Rating` data file instead of the 2 MW `Max Load` placeholder) has
  no effect on the published inputs, which predate the regression: every
  battery keeps `pmax_charge = pmax_discharge`.
  3 of 14 checked with CPLEX (`gtopt --lp-only`, gtopt `ef27b5f59`):
  `pcp_2025-10-05` (LP unchanged), `pcp_2026-04-22` and `pcp_2026-05-17`
  (4,440 and 4,400 fewer rows, same columns: the deactivated BESS
  constraints); `catalog.json` `size.lp` and the README LP rows are
  updated for those three only.
- **Chile PLP cases** (`plp_2y`, `plp_5y`, `plp_23y` and the three
  `plp_pet27` scenarios): the irrigation-diversion flow rights
  `RieSur123SCDZ_irrigation_right` and `RieSaltos_irrigation_right`,
  whose PLP `PotMax` is the 9999 "no limit" sentinel, now carry an
  explicit `fmax: 9999`.  Without it gtopt read the missing bound as
  zero and blocked those districts' offtake.  Rebuilt with `plp2gtopt`
  from gtopt master `ef27b5f59`; nothing else changes (the Parquet files
  are identical, and the LP keeps its size).  These sources have no
  `plpess.dat`, so the batteries still carry no `annual_loss` and gtopt
  applies its default battery self-discharge.
- **Hydro cascade topology of the `sddp2gtopt` cases** (Peru and
  Guatemala).  PSR SDDP gives each hydro plant two downstream plants:
  `TAA` receives the turbined water and `VAA` the spilled water.  Earlier
  `sddp2gtopt` swapped them (SDDP cases) or read only `VAA` (NCP cases),
  so water reached the wrong plants.  Rebuilt with gtopt master
  `16d307666` or later:
  - **Peru** `coes_mrfo_2026-2029/2026` … `2029`: Machupicchu now turbines
    into Santa Teresa and Mantaro into Restitución, and cascades pass
    through plants not yet in service (Sibinacocha → … → Machupicchu).
    6 turbines and 24 spill paths change destination; the LPs keep their
    rows and gain 20,160 columns (spill arcs to the next plant).
  - **Guatemala** `sddp_plp_2021-2022` … `sddp_plp_2026-2027`: 5 turbines
    and 5 spill paths change destination (e.g. `MTO-H` now turbines into
    `REC-H`, and `CAN-H` spills past `MTO-H`); LP size unchanged.
  - **Guatemala** `ncp_week_2026-06-21`: the parallel units of a plant
    (`CHX-H1`…`H5`, `JUR-H1`…`H3`, `LVA-H1`…`H4`, …) spill into the next
    unit but turbine to the river, so the same water is no longer
    turbined several times; the `JUR-H` units now turbine into `HSM-H`.  This
    rebuild also picks up the converter changes since the earlier
    development revision (the `--import-limit` cap now covers every
    interconnection import, bus voltages), so its LP grows from 160,608
    to 192,024 rows.
  - **Guatemala** `ncp_pdd_2026-06-22`: same parallel-unit and Jurún fixes
    as `ncp_week`.
- **Guatemala** `ncp_pdd_2026-06-22` and `ncp_week_2026-06-21`:
  interconnection imports are available only in the hours where they
  have an offer, and neither case adds an aggregate import limit (the
  sources set none; the old `--import-limit 200` is dropped from the
  flags).  Rebuilt with `sddp2gtopt` from gtopt commit `5a4fd2ef8`:
  - `ncp_pdd`: a blank or zero `PRECIOSMEX.csv` price closes the import
    in that hour, so imports run only on 21–22 Jun (`MEX-I`, never
    priced, is left out); `EDC-I` keeps its fixed `RESTMEX.csv` schedule.
    The old cap made the case infeasible, because it cut `EDC-I` below
    that schedule.  `case/boundary_cuts_gtopt_fcf.csv` (gtopt's own FCF,
    A/B alternative) is recomputed from the rebuilt case.  LP: 192,056
    rows, 302,762 columns, 605,654 nnz.
  - `ncp_week`: without `PRECIOSMEX.csv`, import units whose fuel costs
    $0 have no offer and are left out (16 units).  LP: 192,024 rows,
    281,898 columns, 585,262 nnz.

- **Australia** (`isp2026_sc_2027w03`, `w16`, `w29`, `w42`): rebuilt with
  the corrected `plexos2gtopt.aemo_isp` converter and its default flags.
  - **Hydro water units.**  Reservoirs declare
    `flow_conversion_rate = 0.0036` hm³ per m³/s·h.  Older gtopt builds
    assumed 3.6 when it was absent, so turbines moved 1000 times the water
    the inflows supplied.
  - **Pumped storage.**  Kidston, Shoalhaven, Wivenhoe and Tumut 3 pump
    from their tail to their head storage (`Waterway` + `Pump` + flexible
    `Demand`).  Before, they could only generate.
  - **Start and end levels.**  Week-start levels follow the source data
    (horizon-start `Initial Volume`, else `Target Week` / `Target`, else
    mid level), not an empty or arbitrary level.  End levels follow
    `Target Week` and `End Effects Method` Recycle.  Other storages end at
    their start volume, with no water value and no 10,000 $/hm³ penalty.
  - **Fuel cost per sent-out MWh.**  Fuel cost, gas offtake and
    emissions use `Heat Rate / (1 − Aux Incr)`, because the generator
    capacity is already net of auxiliary load.
  - Constraint terms on one flow direction (`Flow Forward` /
    `Flow Back`) use a directional flow variable instead of the signed
    flow.

  The default converter also adds the operational PLEXOS constraints:
  REZ buses with radial export / import lines, transmission group and
  purchaser-network limits, gas-zone daily offtake, electrolyser and
  industrial purchasers with pro-rated hydrogen demand, and emission
  tracking.  Each `source/traces/` therefore also keeps the DNSP and
  gas-zone trace files the case reads, cut to the week.  Objective values
  differ from 1.0.0.

### Changed

- `tools/get_case.py fetch`: cases that use the same archives share one
  download folder (`source.cache` in `catalog.json`), so the four Irish
  weeks download the SEM archives once.

## [1.0.0] - 2026-11-20

First public release: 41 real power-system cases from six countries, from
a one-hour DC OPF to a 23-year hydrothermal SDDP.  Needs gtopt **1.1.0
or later**.

### Added

- **Australia** (NEM · AEMO): one weekly dispatch converted from the
  PLEXOS model of the 2026 Integrated System Plan, Step Change scenario.
- **Chile** (SEN · CEN):
  - 14 daily operation programmes (PCP), each scheduling one week, as
    unit commitment MIPs converted from the published PLEXOS databases;
  - three SDDP cases of 2, 5 and 23 years from the PLP medium/long-term
    programme inputs, with the Laja and Maule irrigation agreements and
    selectable hydrologies;
  - three SDDP bases of the 2027 Transmission Planning Process
    (PET 2027, scenarios E01, E02 and E03) with the planned line works.
- **Guatemala** (SNI · AMM, EOR): two daily/weekly NCP dispatches, six
  annual long-term SDDP programmes (2021-2022 to 2026-2027) and six
  PSS®E network snapshots.
- **Ireland** (SEM · SEM Committee): one weekly unit commitment
  (116 units, 61 with commitment) from the SEM PLEXOS model.  Recipe
  only: the data are not redistributed, and `tools/get_case.py fetch
  sem_2025w03` downloads them from the official source and converts them
  locally.  The case runs at a 0.1 % MIP gap.
- **Peru** (SEIN · COES): four annual SDDP cases from the 2026-2029
  reserve-margin study.
- **Poland** (R. Korab / MATPOWER): a 3,374-bus DC OPF (case3375wp).
- Per case: `source/` with the data as published (xz-compressed),
  `case/` with the gtopt case, and a README with the commands to run
  it and to rebuild it with gtopt's converters (`plexos2gtopt`,
  `plp2gtopt`, `sddp2gtopt`, `psse2gtopt`, `pp2gtopt`).
- `catalog.json` with provenance (converter, flags, SHA-256 and size of
  every source file) and model size for every case, and the
  [case index](docs/cases.md).
- `tools/get_case.py` to download the source of a case and convert or
  rebuild it with the pinned flags, and `tools/check_repo.sh` to keep the
  repository inputs-only and small.
- Disclaimer, licensing (REUSE annotations; third-party data keep their
  publishers' rights) and contribution guide.

### Notes

- The 23-year Chilean cases (`plp_23y`, PET 2027) ship the full
  276-stage source, but their `case/` holds only the first year to keep
  the repository small; each README gives the command that builds the
  full horizon.
- The cases are inputs only; no gtopt results are published.

[Unreleased]: https://github.com/gtopt-community/gtopt-cases/compare/v1.4.0...HEAD
[1.4.0]: https://github.com/gtopt-community/gtopt-cases/compare/v1.0.0...v1.4.0
[1.0.0]: https://github.com/gtopt-community/gtopt-cases/releases/tag/v1.0.0

# coes_mrfo_interconnect_base — Peruvian SEIN, 2026, SDDP base for cross-border cases

> [!WARNING]
> Provided **AS IS**, not validated by the COES, which keeps all rights
> over the data.  Not a reference for official operation scheduling or
> for financial analysis.  See the [disclaimer](../../../DISCLAIMER.md).

The Peruvian *Sistema Eléctrico Interconectado Nacional* (SEIN) for
calendar year 2026, as it enters the gtopt multi-country case
Chile-Peru: same network, units, hydrology, initial and final
conditions, reservoir operating rules and SDDP setup, **without any
interconnector and without Chile**.  Built from the 2026 case of
[`../coes_mrfo_2026-2029`](../coes_mrfo_2026-2029/README.md) (COES MRFO
2026-2029 study, PSR SDDP base case), whose sources are already
published there (not duplicated here).

| Field | Value |
|---|---|
| Case id | `peru/medium_long_term/coes_mrfo_interconnect_base` |
| Case file | `case/sein_2026.json` (+ three cascade level files) |
| Horizon | 2026: 12 monthly stages = 12 SDDP phases, 9 load blocks per month (108 blocks, 8,760 h) |
| Hydrologies | 16 equiprobable historical years (scenario uid = year): 2021, 1970, 1978, 1993, 2001, 2011, 2013, 2015, 1969, 1979, 1980, 1982, 1985, 1987, 2009, 2019; 16 apertures, sorted wettest to driest per phase |
| Network | 270 buses, 312 lines (one normally open), DC with Kirchhoff (`node_angle`), `tangent_signed_flow` losses (`centered` PWL) |
| Units | 157 generators, 53 generator profiles, 60 reservoirs (23 SDDP state variables), 56 turbines; 45 operating-rule rows in 3 PAMPL files |
| LP (`--lp-only`, full network) | 1,024,720 rows, 1,778,560 cols, 3,128,192 nnz over 192 (scene, phase) LPs (gtopt development revision `70769bdf49`) |
| Method | `cascade` of SDDP levels (below); `scale_objective` 1000 |
| Source | COES MRFO 2026-2029, Anexo D ([`coes_mrfo_2026-2029/source`](../coes_mrfo_2026-2029/source)); end-of-year volumes from COES annual reports |

## How it differs from `coes_mrfo_2026-2029/2026`

The public 2026 case is the straight `sddp2gtopt` conversion (5 blocks
per month, 56 hydrologies 1966-2021, the COES rules as PSR SDDP
penalties).  This case is the same system transformed for a one-year,
monthly, multi-country SDDP:

1. **Conversion** with `sddp2gtopt` (reservoir spill to the sink).
2. **Calendar 2026**: 9 blocks per month on a block grid shared with the
   other countries of the multi-country cases, every hour of 2026 mapped
   to its block (`simulation.block_hour_map`, Peru clock); the 16
   historical years above (Peruvian inflows of the same calendar year);
   annual discount 10 %.
3. **Network**: `PE_BELA_TARA138_2927` normally open (opened at the
   load-split point of the 138 kV Tingo María-Aucayacu-Tocache-Bellavista-
   Tarapoto-Moyobamba chain, which otherwise closes a ring with the 220 kV
   backbone); 76 lines with placeholder ratings get a loss envelope;
   `battery_cost_eps` = `loss_cost_eps` = 0.1 USD/MWh.
4. **Small reservoirs**: those with less than 5 hm³ of storage cycle
   within the day (`daily_cycle`); those with a usable band below 1 hm³
   or below 7 days of their own mean inflow are closed per stage
   (`use_state_variable: false`: Paron_Em, Malpaso, CAguila, Chaglla).
   The state reservoirs with `emax` < 50 hm³ carry an energy
   `variable_scales` of 0.1 (LP volume x 10): Yuracmayo_Em, Viconga_Em,
   Cullicoch_Em, Aguascoch_Em, Charcani5, Pomacocha_Em, Arcata_Em,
   Rajucolta_Em, Eulalia2_Em.
5. **End of horizon**: each state reservoir has a soft final volume
   `efin` with an `efin_cost`; the target is the observed useful volume
   on 31 December (mean 2015-2025, COES *Evaluación Anual*), capped at the
   initial volume.  No boundary cuts.
6. **Operating rules, native hard set** (`*.pampl`):
   - `class_a.pampl`: drinking-water and ecological minimum flows and the
     Lago Junín level / outlet limits (SEDAPAL, SEDAPAR, ANA), hard;
   - `pe_hard.pampl`: the COES release programmes and rule curves
     (`mxtome`, `mntome`, `vminme`, ANA and operator plans), each as its
     hard part = rule minus the largest slack perfect operation leaves in
     any of the 16 hydrologies, with a 1 % margin;
   - `dry_fmin.pampl`: hydrology-dependent (inflow-linked) minimums of
     La Atarjea and Mantaro in the dry months.
7. **Hard storage floors** (`strict_storage_emin: true`), soft COES
   floors in `Reservoir/pe_soft_emin.parquet`.
8. **LP screen** (each hard row elastic at a high price, perfect
   foresight per hydrology, CPLEX): the rows it found undeliverable were
   lowered to the deliverable level (Santa Eulalia lagoons alert volume in
   October-November, Electroperú lagoons rule curve in July: monthly
   parameters of `pe_hard.pampl`); minimum flows clipped by an earlier
   screen are in `Waterway/pe_fmin_rescreen.parquet`.  A hard re-solve
   confirms feasibility.
9. **Cascade levels** for SDDP (see How to run).

## Files

- `case/sein_2026.json` — planning (options, simulation, system).
- `case/sein_2026.L0_1node.json`, `case/sein_2026.L1_r03.json`,
  `case/sein_2026.L2_full_u1.json` — systems of the reduced cascade levels.
- `case/<Class>/*.parquet` — time-varying inputs, long format.
- `case/class_a.pampl`, `case/pe_hard.pampl`, `case/dry_fmin.pampl` —
  operating rules.
- `case/solvers/` — solver parameter files.
- `source/NOTICE.md` — where the source data are.

No results, logs or solver outputs are included.

## How to run

National systems are solved with **CPLEX** by the authors (`--solver
cplex`); any gtopt LP plugin reads the case.  Run from an output
directory outside the repository.

```bash
ulimit -c unlimited
REPO=$(git rev-parse --show-toplevel)
C=$REPO/peru/medium_long_term/coes_mrfo_interconnect_base/case
OUT=~/gtopt-cases-out/peru/medium_long_term/coes_mrfo_interconnect_base
mkdir -p "$OUT/output" && cd "$OUT/output"
gtopt "$C/sein_2026.json" --set input_directory="$C" -d . --solver cplex
# LP build only
gtopt "$C/sein_2026.json" --set input_directory="$C" -d . --solver cplex --lp-only
```

SDDP setup in the case JSON: the same four-level cascade as
[`chile/medium_long_term/sen_interconnect_base`](../../../chile/medium_long_term/sen_interconnect_base/README.md#how-to-run)
(`L0_1node` transport 5-60 iterations, `L1_r03` ~30 % of the buses
transport 3-15, `L2_full_u1` full DC without line losses and 1 % demand
loss factor 2-4, `L3_full` base model 4-12; 16 stride apertures; multicut
cuts, `elastic_mode: multi_cut`, `alpha_min: 0`, `stationary_gap_ceiling`
0.40).  `--set method=sddp` runs one SDDP level on the full network;
`--set sddp_options.max_iterations=1` makes it a smoke run.

Resources: **large** (16 scenes x 12 phases per level; 8+ cores, 16+ GB
RAM).

## Rebuild

`case/` is provided as built.  Steps 3-8 used rule-screening tools that
are not part of the public gtopt converters; the steps above document
every transformation of the COES data.  The country cut (dropping Chile
from the joint case) is
[`tools/split_country_case.py`](../../../tools/split_country_case.py).

## Data terms

COES data: public COES publications, COES keeps the rights; see
[`THIRD_PARTY_DATA.md`](../../../THIRD_PARTY_DATA.md#coes-peru).  The rule
texts behind the operating rules (ANA water-use plans, SEDAPAL / SEDAPAR
requirements) are public Peruvian government and utility documents; only
the numbers the rules need are used.

Attribution: *"Source: COES, Estudio de Verificación del Margen de
Reserva Firme Objetivo 2026-2029, Anexo D, and COES Evaluación Anual
2016-2025; transformed and converted to gtopt by the gtopt authors."*

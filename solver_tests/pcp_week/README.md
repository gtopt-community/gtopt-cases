# Solver test data: PCP week (168 h unit commitment, Chile)

> [!WARNING]
> Provided **AS IS**, not validated by the publisher, who keeps all rights
> over the data.  See the [disclaimer](../../DISCLAIMER.md).

> [!NOTE]
> This directory is an exception to the inputs-only rule of this repository.
> It holds LP/MIP files and reference results of open-source solvers, as
> regression and benchmark data for LP/MIP solvers.  The files are assets of
> the data release
> [`solver-tests-pcp-week-1`](https://github.com/gtopt-community/gtopt-cases/releases/tag/solver-tests-pcp-week-1);
> the tree holds only this README, the [manifest](manifest.json) and a
> [runner](run_solver_test.py).  The release is data only: it is not a
> version of gtopt-cases.

## The case

A one-week, hourly (168 blocks) unit-commitment problem of the Chilean
national system (SEN), in the style of the CEN daily operation programme
(PCP).  gtopt built it from the CEN PLP model base of May 2026 for the
week 2026-05-25 to 2026-06-01.  Its features:

- DC power flow with node angles (Kirchhoff);
- line losses: tangent signed flow with a centered piecewise-linear secant;
- unit commitment (status, start-up and shut-down binaries);
- reserves and hydro cascades;
- batteries;
- the end-of-week water value as three boundary cuts of an SDDP future-cost
  function.

Source: the Coordinador Eléctrico Nacional (CEN) publishes the PLP and PCP
data at <https://www.coordinador.cl>.  The publisher states no licence
(see [THIRD_PARTY_DATA.md](../../THIRD_PARTY_DATA.md)).

## Problems

Objective units: the gtopt objective divided by its `scale_objective`
(1000).

| Problem | Kind | Rows | Cols | Nonzeros | Integers | Expected | Reference objective |
|---|---|---:|---:|---:|---:|---|---:|
| `pcp_week_relaxation` | LP | 1,382,491 | 800,958 | 3,857,908 | 0 | optimal | 959789.547265 |
| `pcp_week_verify_r1` | LP | 1,382,491 | 800,958 | 3,857,908 | 0 | optimal | 960704.414157 |
| `pcp_week_mip` | MIP | 1,382,491 | 800,958 | 3,857,908 | 62,230 | optimal | in [959789.547265, 960704.414157] |

- **pcp_week_mip**: the week MIP exactly as gtopt solves it (boundary cuts
  included), written by gtopt's MPS writer with its column and row names.
  The optimum is not known.  The LP relaxation gives a lower bound and the
  verified start an upper bound; the gap between them is 0.095 %.  A
  solver's dual bound must lie in that interval, and its incumbent must not
  be below its own bound.
- **pcp_week_relaxation**: the MIP with integrality dropped.
- **pcp_week_verify_r1**: the fixed-integer "verify" LP of gtopt's MIP
  start.  It is the MIP with all 62,230 integer columns fixed at the start
  that gtopt verified after one elastic repair round, with integrality
  dropped.  It is feasible.
- The round-0 verify LP (infeasible) and the elastic repair LP are not
  here: gtopt cannot write them.  cuOpt-internal versions may be added to
  the release as `cuopt-` assets.  For an **infeasible** LP, the expected
  status is `infeasible`.  A solver that cannot prove infeasibility may
  stop with a status that is not optimal (numerical trouble, a limit) and
  still pass.  Returning **optimal** is a failure.

The tolerance on the reference objective is 1e-7, relative to
max(1, |reference|).  How each reference was established, and the
cross-checks behind it, are in the manifest (`problems[].reference`).

## Files and how they were made

| Asset | Bytes | MPS bytes | xz -9e | zstd -19 | zstd -22 --long=31 |
|---|---:|---:|---:|---:|---:|
| `pcp_week_mip.mps.xz` | 7,530,880 | 479,481,373 | 7,530,880 | 11,534,057 | not run |
| `pcp_week_relaxation.mps.xz` | 7,497,136 | 479,657,245 | 7,497,136 | 11,501,520 | not run |
| `pcp_week_verify_r1.mps.xz` | 7,505,616 | 479,657,245 | 7,505,616 | 11,512,096 | not run |

The assets are compressed with `xz -9e`, the smallest of the three
compressors tried.  A 210 MB LP of the same case gave xz -9e 7.9 MB,
zstd -19 10.8 MB and zstd --ultra -22 --long=31 11.0 MB.  zstd -22 was
not run on these three files: it runs single-threaded and was never the
smallest.  The manifest gives the SHA-256 of every asset and of its
decompressed MPS.

Generation, with gtopt 1.5.0 development build (`git describe`
`v1.4.0-1250-g82a76fa8244b`) and HiGHS 1.16.1 of the gtopt fork
(`gtopt-1.16.1-dse.5`):

1. `gtopt uc_week.json --solver highs --lp-file pcp_week_mip --lp-format mps
   --lp-only` writes the MIP.
2. A gtopt run of the case with `--mip-start` and
   `--set monolithic_options.mip_start.dump_file=<file>` writes the
   complete solution of its verified start.  gtopt reports the fixed-integer
   LP at 960704415 (gtopt units).  Two runs gave identical dumps.
3. The driver of the HiGHS-dse slow tests (`check/slow` of
   [HiGHS-dse](https://github.com/gtopt-community/HiGHS-dse)) reads the MIP.
   `--mode relaxation --write-model` writes `pcp_week_relaxation.mps`.
   `--mode fixed_lp --fix <integer values> --write-model` writes
   `pcp_week_verify_r1.mps`.

## Running a solver

```bash
python3 run_solver_test.py --list
python3 run_solver_test.py pcp_week_relaxation --solver highs     # highs on PATH
python3 run_solver_test.py pcp_week_verify_r1 --solver cuopt      # cuopt_cli on PATH
python3 run_solver_test.py pcp_week_relaxation \
    --cmd "mysolver --threads {threads} {mps}" \
    --status-regex "status: (\w+)" --objective-regex "objective: (\S+)"
python3 run_solver_test.py pcp_week_mip --fetch-only   # just download + verify
```

What the runner does:

1. It downloads the asset of the problem into a cache (`$GTOPT_SOLVER_TESTS_CACHE`,
   else `~/.cache/gtopt-solver-tests`).
2. It checks both SHA-256 and decompresses the asset.
3. It runs the command and reads the status and the objective from the
   output: the built-in `highs` / `cuopt` presets, or your regular
   expressions.
4. It checks them against the manifest and prints `PASS` or `FAIL` (exit 0 / 1).

The `cuopt` preset's patterns are generic.  Adjust them with
`--status-regex` / `--objective-regex` if your cuOpt version prints
otherwise.

## Results

`results` in the manifest has one entry per solver, version and problem:

- status and objective;
- wall time, threads or GPU;
- the key options.

Add a solver by adding entries.  Only open-source solvers go here.

| Solver | Problem | Status | Objective | Wall (s) | Threads | Options |
|---|---|---|---:|---:|---:|---|
@RESULTS_TABLE@

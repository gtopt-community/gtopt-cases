# wecc240_2018 — WECC 240-bus reduced model, 2018 case (DC OPF, one hour)

> [!WARNING]
> **Provided AS IS — not validated by the data authors.**  This case is
> built with gtopt's own conversion tools and checked only as far as the
> gtopt authors can; it has **not** been validated by the data authors,
> by the system operators named below or by any utility, and comes
> **with no warranty**.  It is not a model of today's grid and must
> **never** be used as a reference for operational or financial analysis.
> All rights to the original data belong to their authors.  See
> [DISCLAIMER.md](../../../DISCLAIMER.md).

**Represents:** a **reduced (synthetic-equivalent) model of the Western
Interconnection**, the grid run under the reliability rules of the
Western Electricity Coordinating Council ([WECC](https://www.wecc.org))
across the western United States, two Canadian provinces and northern
Baja California; **not the real network**.  The 240-bus model was first
built by the California ISO as a market-design prototype (Price and
Goodin, IEEE PES GM 2011) and updated by NREL to the **2018 generation
mix** of the Western Interconnection (Yuan et al., IEEE PES T&D 2020,
doi: [10.1109/TD39804.2020.9299666](https://doi.org/10.1109/TD39804.2020.9299666)).
The 2018 case used here (243 buses) is the PYPOWER version of
[eudoxys/wecc240](https://github.com/eudoxys/wecc240).  Part of the
[USA section](../../README.md).

The 2018 case as published (its bus loads, about 138.6 GW, and the NREL
2018 generator costs by unit type) as a gtopt **single-hour DC optimal
power flow**: DC power flow (Kirchhoff) constraints, branch ratings of
the case, linear cost coefficient of each unit (the quadratic term is
dropped).

| Field | Value |
|---|---|
| Case id | `usa/dc_opf/wecc240_2018` |
| Represents | Reduced (synthetic equivalent) model of the US/Canada/Mexico Western Interconnection footprint (WECC, https://www.wecc.org), 2018 generation fleet (NREL, Yuan et al. 2020); not the real network |
| Network | 243 buses, 447 lines/branches |
| Units | 140 generators |
| Demands | 137 |
| Time | 1 block(s) of 1 h, 1 stage(s), 1 scenario |
| Method / profile | monolithic LP, no profile |
| Converter | [`tools/build_wecc240.py`](../../../tools/build_wecc240.py) `opf` (pp2gtopt) |

## Source and licence

| | |
|---|---|
| Files | [eudoxys/wecc240](https://github.com/eudoxys/wecc240), commit `193dd98fc6012c15e070cf8fad07af1d2017f144`: `wecc240/wecc240_2018.py` (PYPOWER case: buses, generators, branches, generator costs by type from NREL's `WECC240_2018_Generation_scheduling.xlsx`) |
| Rights holders | Eudoxys Sciences LLC (2025-2026) and Alliance for Sustainable Energy, LLC (2026), per the repository's `COPYRIGHT.md` |
| Licence | **MIT** (copied as [`source/LICENSE.wecc240`](source/LICENSE.wecc240) and [`source/COPYRIGHT.wecc240.md`](source/COPYRIGHT.wecc240.md); text in [`LICENSES/MIT.txt`](../../../LICENSES/MIT.txt)) |

**Citation:** H. Yuan, R. S. Biswas, J. Tan and Y. Zhang, "Developing a
Reduced 240-Bus WECC Dynamic Model for Frequency Response Study of High
Renewable Integration," *2020 IEEE/PES Transmission and Distribution
Conference and Exposition (T&D)*, Chicago, 2020,
doi: [10.1109/TD39804.2020.9299666](https://doi.org/10.1109/TD39804.2020.9299666);
J. E. Price and J. Goodin, "Reduced network modeling of WECC as a market
design prototype," *2011 IEEE PES General Meeting*,
doi: [10.1109/PES.2011.6039476](https://doi.org/10.1109/PES.2011.6039476).

The PYPOWER file is **read as data, never executed**:
[`tools/build_wecc240.py`](../../../tools/build_wecc240.py) parses its
`ppc[...] = array([...])` tables with Python's `ast`, writes a MATPOWER
`.m` case and runs `pp2gtopt`.

## How to run

Results are never written into this repository: run from an output
directory outside it (here `~/gtopt-cases-out/<case id>`).

```bash
ulimit -c unlimited
REPO=$(git rev-parse --show-toplevel)      # this checkout
C=$REPO/usa/dc_opf/wecc240_2018/case
OUT=~/gtopt-cases-out/usa/dc_opf/wecc240_2018
mkdir -p "$OUT/output" && cd "$OUT/output"
gtopt "$C/wecc240_2018.json" --set input_directory="$C" -d . --solver highs
```

- Solver: any LP solver plugin works (`gtopt --solvers` lists
  them); HiGHS is the open-source reference used to check the case.
- Checked: smoke-solved with HiGHS 1.16.1 (gtopt 1.4.0).  No results are published here.
- Expected resources: single-hour DC OPF, 243 buses; seconds, < 1 GB RAM.

### Rebuild `case/` from `source/`

```bash
tools/get_case.py rebuild wecc240_2018
# in effect: tools/build_wecc240.py opf --source source -o case/wecc240_2018.json
```

## Limitations

- Single snapshot; no time series, no unit commitment.
- The two HVDC lines of the case (Pacific DC Intertie and Intermountain)
  are not converted: pp2gtopt has no DC-line element.
- Linear costs only (quadratic terms dropped); hydro, wind, solar and
  nuclear types carry zero or near-zero cost in the source.

Not built yet: an AC-check variant (held back until a gtopt builder fix
is released) and a unit-commitment variant (the source has no commitment
data).

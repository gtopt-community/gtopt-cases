# Distribution feeders

> [!WARNING]
> Provided **AS IS**, not validated by the data authors, who keep all
> rights over the data.  See the [disclaimer](../../DISCLAIMER.md).

Radial distribution test feeders from the network-reconfiguration
literature, as distributed with [MATPOWER](https://matpower.org) 8.0,
converted by gtopt's `mpdist2gtopt` into LinDistFlow mixed-integer
programs: every branch is switchable, a radiality constraint keeps the
network a tree rooted at the substation, and the objective prices the
substation energy, so the optimum is the loss-minimum configuration.
`mpdist2gtopt run` also recomputes the chosen configuration with an
exact AC power flow and prints it next to the published optimum.

MATPOWER's BSD-3-Clause licence explicitly does **not** cover its case
files, and these two files state no other licence: every case here is a
recipe, built locally by `tools/get_case.py fetch` (the converter
downloads the MATPOWER 8.0 file itself).

| Case | What | Network | Application | In this repository |
|---|---|---|---|---|
| [case33bw](case33bw/README.md) | Baran and Wu 33-bus feeder, loss-minimum reconfiguration | 33 buses, 37 branches (5 ties) | distribution | recipe only |
| [case136ma](case136ma/README.md) | Mantovani et al. 136-bus feeder, loss-minimum reconfiguration | 136 buses, 156 branches (21 ties) | distribution | recipe only |

The IEEE 13, 34 and 123-bus test feeders (OpenDSS form) are not
catalogued here: gtopt's `opendss2gtopt` downloads them on demand from the
[DSS-Extensions mirror](https://github.com/dss-extensions/electricdss-tst)
of the OpenDSS test cases (see the gtopt `opendss2gtopt` guide).

Licence, citation and the exact converter command of each case are in its
README; machine-readable provenance is in [`catalog.json`](../../catalog.json).

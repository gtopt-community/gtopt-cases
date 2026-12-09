# Notice: third-party data

This directory holds third-party data used by `usa/production_cost/wecc240_2018w30`.

- **Origin:** eudoxys/wecc240 (https://github.com/eudoxys/wecc240, commit 193dd98fc6012c15e070cf8fad07af1d2017f144): wecc240/wecc240_2018.py, one-week extract of wecc240/data/bus_mw.csv.gz (sha256 3534477691d7399e0ef4f82ef7672587b180876509498bb28f9ebd7a5d5d236e)
- **Rights holder(s):**
  - Eudoxys Sciences LLC and Alliance for Sustainable Energy, LLC (eudoxys/wecc240), <https://github.com/eudoxys/wecc240>
- **Licence:** **MIT** (`LICENSE.wecc240` and `COPYRIGHT.wecc240.md` in this directory; text in [`LICENSES/MIT.txt`](../../../../LICENSES/MIT.txt)).
- **Modifications:** source: wecc240_2018.py unmodified; wecc240_bus_mw_2018w30.csv.zst = the 168 hours 2018-07-23 00:00 to 2018-07-29 23:00 (America/Los_Angeles) of bus_mw.csv.gz, buses with load only, empty cells as 0, columns renamed load@bus:<n>.  File hashes (sha256) and sizes are in
  [`catalog.json`](../../../../catalog.json).
- **No affiliation:** the gtopt project is not affiliated with or endorsed
  by the rights holders.
- **Attribution:** WECC 240-bus 2018 case from eudoxys/wecc240 (Copyright (c) 2025-2026 Eudoxys Sciences LLC, (c) 2026 Alliance for Sustainable Energy, LLC; MIT), based on the NREL reduced 240-bus WECC model (Yuan et al., IEEE T&D 2020); converted to gtopt by the gtopt authors.
- **Removal requests:** see [`DISCLAIMER.md`](../../../../DISCLAIMER.md#removal-requests).

Details: [`THIRD_PARTY_DATA.md`](../../../../THIRD_PARTY_DATA.md) and
[`LICENSING.md`](../../../../LICENSING.md).  This notice is not legal advice.

# November or December for online retail?

**Decision:** Should a Great Britain retailer wait until December to prepare for the seasonal shift towards online sales?

**Answer:** No. November exceeded December in all eight complete years examined. November ranked first among all twelve months in six years; January ranked first in 2021 and 2022. In 2025 the November–December difference was 2.9 percentage points.

**Scope:** This is the online share of retail sales value, not online revenue, order counts or a staffing forecast. It describes national retail activity, not any individual retailer. The ranking does not identify the cause of a peak.

**Source and reuse:** [ONS, Internet sales as a percentage of total retail sales, J4MC](https://www.ons.gov.uk/businessindustryandtrade/retailindustry/timeseries/j4mc/drsi), monthly observations, January 2018 to December 2025. Snapshot taken 17 December 2026. Annual and quarterly rows and incomplete 2026 are excluded. Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).

**Reproduce:** Run `python3 build.py` in this folder. It loads the frozen source values into SQLite, checks that each year contains all twelve months, verifies the peak counts and signs of the paired differences, and generates the standalone dashboard. No package installation or network connection is required. Open `index.html` to explore.

**SQL:** `ranked` uses a within-year dense rank to preserve joint peaks; `holiday` uses conditional aggregation to put November and December on the same row and subtract their shares. In SQLite run `.read analysis.sql` and `SELECT * FROM holiday ORDER BY year;`.

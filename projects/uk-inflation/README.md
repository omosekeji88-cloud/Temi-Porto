# UK inflation: did the return to 2% last?

Weekly SQL portfolio series, 3 December 2026. Open `index.html` directly or serve this folder on a static host. Select a year to compare the monthly trend on a fixed scale; expand the table for precise values.

**Finding:** The annual rate peaked at 11.1% in October 2022. After first returning to 2% in May 2024, it was above 2% in 27 of the following 29 observations. That denominator excludes the first return and includes October 2026.

**Reproduce:** Run `python3 build.py` with SQLite JSON functions available. The build uses a fresh in-memory database, validates dates and benchmark counts, and generates the dashboard from `template.html`. To inspect the query directly, open a fresh SQLite session, run `.read analysis.sql`, then `SELECT * FROM findings;`.

**Source:** [ONS CPI annual rate, all items (D7G7)](https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/d7g7/mm23). Monthly figures from the 18 November 2026 release, reproduced under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). The fixed snapshot in `analysis.sql` omits the source's annual and quarterly rows. Month-to-month differences in annual rates are percentage points, not monthly inflation. The analysis is descriptive, not a forecast.

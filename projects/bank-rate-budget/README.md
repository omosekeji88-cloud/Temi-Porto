# How reliable was a January interest budget?

**Decision:** Should a treasury team leave a floating-rate interest budget unchanged for a full year? This backtest compares the rate on 1 January with the rates actually in force throughout each of six complete calendar years, 2020–2025.

For a hypothetical £100,000 balance, 2022 cost £1,216 more than the opening-rate budget, followed by £1,179 more in 2023. In 2020 it cost £522 less. A rolling budget should account for the timing as well as the size of rate changes. The model describes benchmark exposure, not a particular loan, future rates or financial advice.

## Reproduce

Run `python3 build.py` with Python 3.9+ and SQLite 3.25+; open `index.html`. No packages or internet connection required. To inspect results separately, load `analysis.sql` into an empty SQLite database and run:

```sql
SELECT y, days_in_year, opening, round(weighted,4) AS average_rate,
       round(gap_pp * 100000 / 100,2) AS variance_gbp
FROM budgets ORDER BY abs(gap_pp) DESC;
```

The SQL turns effective dates into non-overlapping intervals using LEAD, then intersects them with year boundaries. Each change applies on its stated date. The 2018 observation supplies the opening rate in 2020. The cost is the constant balance times the day-weighted annual rate divided by 100. Positive variance means the budget was too low. The annual denominator is 365 or 366 days; no margin, fees, lag, compounding or repayments. Display values are rounded only after calculation.

The build independently reconstructs the prevailing rate for each of 2,192 days and checks the SQL sequence, opening rates, leap-year coverage, weighted means and year of largest absolute variance. The dashboard lets readers select a year and balance and inspect the individual periods.

## Data

[Bank of England Database, official Bank Rate history](https://www.bankofengland.co.uk/boeapps/database/Bank-Rate.asp), retrieved 31 December 2026. The 23 relevant change dates and percentage rates are frozen in the SQL. This analysis ends on 31 December 2025 to avoid treating the day of publication as a completed year. Data copyright the Governor and Company of the Bank of England. Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). [Database reuse terms](https://www.bankofengland.co.uk/legal).

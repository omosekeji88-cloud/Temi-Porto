# Which month-end closes move earlier in 2027?

Decision: when should a UK finance team schedule its last-working-day close? Move May's close to Friday 28 May for all three calendars. Scotland also closes a day early on Monday 29 November, unlike the other two divisions. These dates illustrate a planning convention, not statutory or bank settlement deadlines.

**Provenance:** [GOV.UK bank holidays JSON](https://www.gov.uk/bank-holidays.json), accessed 24 December 2026. The frozen extract retains only the date and title of listed 2027 holidays for each division. To reproduce that extraction: `jq 'to_entries|map({division:.key,events:[.value.events[]|select(.date|startswith("2027"))|{date,title}]})' bank-holidays.json`. Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).

**Rebuild:** Run `python3 build.py` (standard library). The SQL generates every date recursively, cross joins it with three divisions, then left joins the holiday list. For each division and month it compares the final calendar date with the latest eligible working day. A holiday is identified as the reason when the close precedes even the final weekday.

**Validation:** Primary keys reject duplicate holiday dates per division. The build checks 1,095 calendar rows and validates the close date, calendar-day shift and number of working days for each of the 36 division-month pairs against an independent Python calculation. Open `index.html` without a server. The calendar selector and earlier-closes filter update the monthly view; the comparison table always shows all divisions.

Local holidays, differing workweeks, working on bank holidays, employer policy and payment cut-offs are not modelled. This is a dated snapshot; verify future changes with GOV.UK.

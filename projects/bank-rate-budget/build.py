"""Run with Python 3.9+ and SQLite 3.25+. Uses no network or external libraries."""
import calendar
import json
import sqlite3
from datetime import date, timedelta
from math import isclose
from pathlib import Path

root = Path(__file__).resolve().parent
db = sqlite3.connect(":memory:")
db.row_factory = sqlite3.Row
db.executescript((root / "analysis.sql").read_text())
events = [(date.fromisoformat(d), r) for d, r in db.execute("SELECT * FROM changes ORDER BY effective")]
years = [dict(r) for r in db.execute("SELECT * FROM budgets ORDER BY y")]
assert len(events) == 23 and [r["y"] for r in years] == list(range(2020, 2026))
for row in years:
    y = row["y"]
    n = 366 if calendar.isleap(y) else 365
    assert row["days_in_year"] == n
    # Independent check: look up the most recent change on every calendar day.
    daily = []
    for offset in range(n):
        day = date(y, 1, 1) + timedelta(days=offset)
        daily.append(next(rate for start, rate in reversed(events) if start <= day))
    assert row["opening"] == daily[0]
    assert isclose(row["weighted"], sum(daily)/n, abs_tol=1e-10)
    spans = [dict(r) for r in db.execute("SELECT * FROM periods WHERE y=? ORDER BY start_date", (y,))]
    assert [s["rate"] for s in spans for _ in range(s["days"])] == daily
    row["periods"] = spans
    print(y, n, round(row["weighted"], 4), round(row["gap_pp"] * 1000, 2))
assert max(years, key=lambda r: abs(r["gap_pp"]))["y"] == 2022
html = (root / "template.html").read_text()
assert html.count("__BUDGETS__") == 1
(root / "index.html").write_text(html.replace("__BUDGETS__", json.dumps(years)))

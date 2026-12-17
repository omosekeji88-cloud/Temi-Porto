"""Rebuild with Python 3.8+ and SQLite 3.25+. No external dependencies."""
from pathlib import Path
import json
import sqlite3

root = Path(__file__).resolve().parent
db = sqlite3.connect(":memory:")
db.row_factory = sqlite3.Row
db.executescript((root / "analysis.sql").read_text())
rows = [dict(r) for r in db.execute("SELECT * FROM ranked ORDER BY year, month")]
years = [dict(r) for r in db.execute("SELECT * FROM holiday ORDER BY year")]
assert [(r["year"], r["month"]) for r in rows] == [
    (y, m) for y in range(2018, 2026) for m in range(1, 13)]
assert all(r["gap_pp"] > 0 for r in years)
assert sum("11" in r["peak_months"].split(",") for r in years) == 6
assert [(r["year"],r["peak_months"]) for r in years if r["peak_months"]!="11"] == [(2021,"1"),(2022,"1")]
assert years[-1]["gap_pp"] == 2.9
page = (root / "template.html").read_text().replace("__ROWS__",json.dumps(rows)).replace("__YEARS__",json.dumps(years))
(root / "index.html").write_text(page)
print("96 months; 8 complete years; all checks passed.")

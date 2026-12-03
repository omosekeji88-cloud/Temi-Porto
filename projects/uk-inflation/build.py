"""Build the standalone dashboard. Run with Python 3 and SQLite with JSON support."""
from pathlib import Path
import json
import sqlite3

root = Path(__file__).resolve().parent
db = sqlite3.connect(":memory:")
db.row_factory = sqlite3.Row
db.executescript((root / "analysis.sql").read_text())
rows = [dict(row) for row in db.execute("SELECT * FROM monthly ORDER BY month")]
assert len(rows) == 70 and rows[0]["month"] == "2021-01" and rows[-1]["month"] == "2026-10"
assert not db.execute("""SELECT 1 FROM (SELECT month, lag(month) OVER (ORDER BY month) prev
 FROM monthly) WHERE date(month||'-01') != date(prev||'-01','+1 month')""").fetchall()
facts = dict(db.execute("SELECT * FROM findings").fetchone())
assert (facts["peak_month"], facts["return_month"]) == ("2022-10", "2024-05")
assert facts["subsequent_months"] == 29 and facts["months_back_above"] == 27
page = (root / "template.html").read_text().replace("__DATA__", json.dumps(rows))
for key, value in facts.items():
    page = page.replace("{{"+key+"}}", str(value))
assert "{{" not in page
(root / "index.html").write_text(page)
print(f"{len(rows)} monthly observations validated.", facts)

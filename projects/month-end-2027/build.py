"""Build from the pinned public calendar; no network access or dependencies."""
import calendar
from datetime import date, timedelta
import json
from pathlib import Path
import sqlite3

root = Path(__file__).resolve().parent
groups = json.loads((root / "holidays.json").read_text())
assert {g["division"] for g in groups} == {"england-and-wales","scotland","northern-ireland"}
db = sqlite3.connect(":memory:")
db.row_factory = sqlite3.Row
db.execute("CREATE TABLE holidays(division TEXT NOT NULL, day TEXT NOT NULL, title TEXT NOT NULL, PRIMARY KEY(division,day))")
for g in groups:
    for e in g["events"]:
        assert date.fromisoformat(e["date"]).year == 2027
        db.execute("INSERT INTO holidays VALUES (?,?,?)",(g["division"],e["date"],e["title"]))
db.executescript((root / "analysis.sql").read_text())
rows = [dict(r) for r in db.execute("SELECT * FROM schedule ORDER BY division,month")]
assert len(rows) == 36 and db.execute("SELECT COUNT(*) FROM daily").fetchone()[0] == 1095
for row in rows:
    blocked = {e["date"] for g in groups if g["division"]==row["division"] for e in g["events"]}
    month = int(row["month"][-2:])
    last = calendar.monthrange(2027,month)[1]
    eligible = [date(2027,month,i) for i in range(1,last+1)
                if date(2027,month,i).weekday()<5 and date(2027,month,i).isoformat() not in blocked]
    assert eligible[-1].isoformat()==row["close_day"] and len(eligible)==row["working_days"]
    assert (date(2027,month,last)-eligible[-1]).days==row["days_earlier"]
page = (root / "template.html").read_text().replace("__ROWS__",json.dumps(rows))
(root / "index.html").write_text(page)
for r in rows:
    if r["reason"]=="Bank holiday":
        print(r["division"],r["month"],r["close_day"],r["days_earlier"])

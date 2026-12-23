"""Prepare the supplied PhonePe CSVs for the dashboard using only Python stdlib."""
import csv
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).parent
DATA = ROOT / "data"

def rows(name):
    with (DATA / name).open(encoding="utf-8-sig", newline="") as f:
        yield from csv.DictReader(f)

records = defaultdict(lambda: {"count": 0, "amount": 0, "users": 0, "types": {}})
for row in rows("aggregated_transaction.csv"):
    key = (row["states"], int(row["year"]), int(row["quarter"]))
    n, v = int(row["trans_counts"]), float(row["amount"])
    records[key]["count"] += n
    records[key]["amount"] += v
    records[key]["types"][row["trans_type"]] = {"count": n, "amount": v}

# District totals cover the full period; the device-brand file ends at 2022 Q1.
for row in rows("map_user.csv"):
    key = (row["states"], int(row["year"]), int(row["quarter"]))
    records[key]["users"] += int(row["registered_user_counts"])

out = [{"state": s, "year": y, "quarter": q, **v}
       for (s, y, q), v in sorted(records.items())]
(ROOT / "dashboard_data.json").write_text(json.dumps(out, separators=(",", ":")), encoding="utf-8")
(ROOT / "dashboard_data.js").write_text("window.PHONEPE_DATA=" + json.dumps(out, separators=(",", ":")) + ";", encoding="utf-8")
(ROOT / "india_states.js").write_text("window.INDIA_GEO=" + (ROOT / "india_states.geojson").read_text(encoding="utf-8") + ";", encoding="utf-8")
print(f"Prepared {len(out)} state-quarter records from {len(set(x['state'] for x in out))} states/UTs")

"""Export hourly/event summaries from a hub plant.db snapshot.

Usage: python analysis/export_summary.py path/to/plant.db [out_dir]

Reads a consistent copy of the hub database (take it with
sqlite3.Connection.backup, never by copying a live WAL database) and writes
the small summary CSVs that analysis/build_dataset.py turns into data/.
These are the exact queries used for the October 2026 close-out export.
"""
import csv
import os
import sqlite3
import sys

QUERIES = {
    "sensor_hourly": (
        "SELECT substr(ts,1,13) hr, device, sensor, unit, count(*) n, "
        "min(value) mn, avg(value) av, max(value) mx "
        "FROM sensor_readings GROUP BY hr, device, sensor, unit ORDER BY hr"
    ),
    "actuator_events": "SELECT * FROM actuator_events ORDER BY ts",
    "camera_readings": "SELECT * FROM camera_readings ORDER BY ts",
    "runs": "SELECT * FROM runs",
    "status_hourly": (
        "SELECT substr(ts,1,13) hr, device, status, metric, count(*) n, "
        "min(value) mn, max(value) mx "
        "FROM system_status GROUP BY hr, device, status, metric ORDER BY hr"
    ),
    "mqtt_topics": (
        "SELECT topic, count(*) n, min(ts) first, max(ts) last_ts, "
        "payload last_payload FROM mqtt_messages GROUP BY topic"
    ),
}


def export(db_path, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    con = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    tables = {r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    written = []
    for name, query in QUERIES.items():
        source = query.split(" FROM ")[1].split()[0]
        if source not in tables:
            print(f"skip {name}: table {source} not in database")
            continue
        cur = con.execute(query)
        path = os.path.join(out_dir, f"{name}.csv")
        with open(path, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow([d[0] for d in cur.description])
            w.writerows(cur)
        written.append(path)
    con.close()
    return written


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for p in export(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "summary"):
        print("wrote", p)

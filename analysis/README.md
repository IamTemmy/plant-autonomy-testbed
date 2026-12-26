# Analysis

These scripts turn a hub database snapshot into the curated dataset and the figures. Each step is plain Python (pandas and matplotlib, both listed in `requirements-dev.txt`).

| Step | Script | Input → output |
|---|---|---|
| 1 | `export_summary.py` | `plant.db` snapshot → `summary/*.csv` (hourly aggregates and event tables) |
| 2 | `build_dataset.py` | `summary/` → `data/*.csv` (tidy, documented; see [`data/README.md`](../data/README.md)) |
| 3 | `make_figures.py` | `data/` → `docs/images/results/*.png` |

```
python analysis/export_summary.py plant_snapshot.db summary
python analysis/build_dataset.py summary data
python analysis/make_figures.py data docs/images/results
```

Take the snapshot with SQLite's backup API on the Pi, never with `cp` on a live WAL database:

```
./venv/bin/python -c "import sqlite3;s=sqlite3.connect('plant.db');d=sqlite3.connect('/tmp/plant_snapshot.db');s.backup(d);d.close()"
```

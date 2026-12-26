# AGENTS.md

This is the operating guide for AI agents (Claude or others) working in this repository. Read it before changing anything. Humans may find it a useful summary too.

## Project state

**Concluded (v1.0, December 2026).** The first basil run ended in October 2026; see [`docs/postmortem.md`](docs/postmortem.md). The hardware may be powered down or repurposed, so don't assume the Pi (`planthub`), the WROVER or the camera node is reachable. Ask before trying.

## Map

| Path | What |
|---|---|
| `firmware/integrated/` | Production ESP32-WROVER firmware (PlatformIO, Arduino). Pure watering logic lives in `src/water_logic.h` |
| `firmware/camera-node/` | XIAO ESP32-S3 Sense capture node |
| `firmware/test-sketches/`, `firmware/bottom-water-calibration/` | Phase 1 bench sketches and the retired Phase 5 harness. History; don't flash the harness (DL-157) |
| `hub/NN-*/` | Raspberry Pi services, numbered in bring-up order (listener, dashboard, camera receiver, photoperiod, retention, monitors, capture scheduler, `plantctl`) |
| `tests/` | Host tests: pytest for hub logic, `tests/firmware/` for `water_logic.h` |
| `data/`, `analysis/` | Curated dataset from the 2026 run and the scripts that rebuild it |
| `docs/decision-log.md` | The authoritative engineering record. Read the relevant entries before changing behaviour |

## Run the tests

```
python -m pip install -r requirements-dev.txt
pytest
g++ -std=c++11 -Wall -Wextra -Ifirmware/integrated/src tests/firmware/test_water_logic.cpp -o /tmp/test_water_logic && /tmp/test_water_logic
```

CI (`.github/workflows/tests.yml`) runs both on every push to `main`. ESP32 firmware can't be compiled in CI; a firmware change is unvalidated until it's built with `pio run` and flashed by a human.

## Conventions

- **One change, one decision-log entry.** Take the next free `DL-NNN`, add an index row near the top, and append the full entry above "Maintaining this log". The log is append-only: never edit an old entry's content. You may only add a cross-reference on its **Status** line.
- **Commit per slice**, using the existing message style: `area: DL-NNN — what changed` (`firmware:`, `hub:`, `docs:`, `data:`, `analysis:`, `chore:`). Keep each commit small enough to review alone, and push after each one.
- **Validate, then document.** Fill DL validation lines from real results. Never write "validated on hardware" for something that wasn't.
- **The CHANGELOG** tracks repository-level changes and cites the DL that explains each one.
- **Timezone:** America/Chicago everywhere, set explicitly with `ZoneInfo`. Stored timestamps are UTC.
- **Prose:** plain, factual, no inflated claims. The owner values accuracy over polish.

## Safety rules

- **Never commit secrets.** MQTT and ntfy credentials live in `/etc/plant-hub/credentials` on the Pi and in `secrets.h` (gitignored) for firmware. If a value looks like a real password or token, stop and ask.
- **No hardware actions without explicit approval in the current conversation.** This covers flashing firmware, deploying to the Pi, restarting services, and publishing MQTT commands. `plant/cmd/dose` drives the pump.
- **Database:** read a live `plant.db` only through a snapshot taken with SQLite's backup API (see `analysis/README.md`). Never `cp` a live WAL database, and never write to it.
- **Images:** strip EXIF before committing photos. Phone photos carry GPS coordinates (DL-208).
- **Large files:** raw databases and camera image sets stay out of git. Curate them into `data/` instead.

## How work runs now

Until September 2026 the AI proposed changes and the owner copied commands into a terminal, applied patches, and committed them himself (see [`docs/ai-use.md`](docs/ai-use.md)). Since the close-out, agents run the commands, tests and analysis themselves and commit directly, under these rules. The owner still sets direction, approves designs before they're built, and makes every call that touches physical hardware or loses data.

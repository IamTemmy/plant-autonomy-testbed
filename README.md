# Plant Autonomy Testbed

> A self-contained device that autonomously keeps a basil plant healthy — built as a demonstration of transferable autonomous-systems engineering.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-ESP32--WROVER-blue.svg)](https://www.espressif.com/en/products/socs/esp32)
[![Status](https://img.shields.io/badge/Status-Concluded%20%C2%B7%20v1.0-lightgrey.svg)](#project-status)

## Overview

The Plant Autonomy Testbed senses soil moisture, air conditions, and light, then waters a basil plant with a precisely metered dose **only when the soil actually needs it** — and verifies that each watering had an effect. It runs the grow-light on a daily photoperiod, reports its status to a live remote dashboard, and degrades safely when a sensor, actuator, or the network fails, so the plant can be left unattended.

It originated from an engineering interview question — *"how would you design a system to autonomously care for a plant, including for when you travel?"* — and has been built into a complete, working answer, with every engineering decision recorded in a [decision log](docs/decision-log.md).

## Project status

**Concluded (v1.0, December 2026).** The testbed ran one basil plant from June to October 2026, with sensing, telemetry, dashboard, camera, lighting and autonomous watering all live on hardware. During an unattended stretch in September and October the plant stopped improving. The run was ended, and the plant given away. What happened, and what a second run would change, is in the [postmortem](docs/postmortem.md). The code stays here as a complete reference implementation, and the run's telemetry is in [`data/`](data/README.md).

| Phase | Scope | Status |
|---|---|---|
| **Phase 1** | Each hardware component validated in isolation (bench sketches) | ✅ Complete |
| **Phase 2** | Integrated ESP32-WROVER firmware — sensing, the watering state machine, dosing, fault detection | ✅ Complete |
| **Phase 3** | Raspberry Pi telemetry hub — MQTT broker, database, live dashboard | ✅ Complete |
| **Phase 4** | Camera vision node — XIAO ESP32-S3 Sense capture, Pi-side greenness metrics, dashboard panel | ✅ Complete |
| **Phase 5** | Root/bottom-watering — probe recalibration, volume-metered dose→settle→evaluate loop ported to the production firmware and hardware-validated, phone alerts, dashboard + remote start/abort control | ✅ Complete |
| **Close-out** | Postmortem, curated dataset, reproducible analysis and result figures | ✅ Complete (v1.0) |

## Results

![Soil moisture over the final month](docs/images/results/soil-moisture.png)

The autonomy stack held up: 45 days of controller uptime, about 240 smart-plug reboots absorbed without losing a lit hour, and zero failed services. The plant didn't do as well. After the watering band was raised to 60–80 %, the root zone sat wetter than the probe's saturation anchor for 10+ days. A 15–17 °C cold spell hit while it was still wet. Then a set of reboots left watering paused for the final nine days, unnoticed, because an intentional pause raised no alert. The most likely cause is root-zone stress from saturation plus cold. The roots were never inspected, so that's inferred from telemetry. The main lesson is a monitoring gap: the system was built to catch watering that *didn't work* (a dry pot, a dead pump), but nothing flagged soil that stayed *too wet*, or a pause left on too long.

- [Postmortem](docs/postmortem.md): timeline, evidence, root-cause table, and what run 2 would change
- [Dataset](data/README.md): curated hourly telemetry, actuator and camera history, with a data dictionary
- [Analysis](analysis/README.md): scripts that rebuild the dataset and every figure from a database snapshot

## Engineering framing

The plant is the demonstration vehicle. The point is the engineering pattern.

The system is built on the **sense → plan → act** autonomy loop common to robotics, aerospace, industrial automation, and self-driving vehicles. The principles it exercises are general:

- **Closed-loop verification** — every action is checked against its expected effect. If the pump runs but the soil never gets wetter, the system concludes something is wrong (empty reservoir, failed pump, dead float), stops, and raises a fault rather than pumping into the void.
- **Graceful degradation** — sensor or actuator failure does not produce unsafe behavior. Invalid sensor data halts watering; loss of WiFi/MQTT is non-fatal and the controller keeps running locally.
- **Defined fallback states** — leaks, emergency stop, and ineffective watering each latch into a known safe state (pump off) and wait for an explicit acknowledgement.
- **Explicit, inspectable behavior** — a state machine governs watering, and a detailed decision log makes every design choice auditable after the fact.

## System architecture

Four functional layers:

| Layer | Components |
|---|---|
| **Perception** | Capacitive soil-moisture sensor · BME280 (air temp/humidity/pressure) · BH1750 (light) · float switch (reservoir level) · conductive leak sensor |
| **Planning** | ESP32-WROVER firmware — a `millis()`-based, non-blocking state machine with threshold logic, closed-loop watering verification, fault detection, and safety-first evaluation |
| **Action** | 12 V peristaltic pump via a logic-level MOSFET · grow-light on a Shelly Plug US Gen4, photoperiod enforced Pi-side over local RPC with the plug's onboard schedule as fallback (DL-074) · OLED, traffic-light status LEDs, and buzzer for local feedback |
| **Telemetry** | WiFi → MQTT → Raspberry Pi 4 hub running Mosquitto, SQLite, and a Streamlit dashboard; remote access over Tailscale |

## What the system does

- **Autonomous watering** — the ESP32 waters from a `millis()`-based state machine: when soil drops below the trigger it doses a precisely metered volume, settles, and evaluates the effect against a moisture-plateau, supplementing toward target and bounding total water with a per-session cap. The final band was 60→80% (raised from 20→40% once two weeks of dry-down data showed the plant was chronically under-watered, DL-203). This root/bottom-watering loop (a rework of the original top-water logic, which showed large sensor-vs-actuator lag) is now the production firmware — volume-metered, reboot-safe, and controllable remotely (start/abort) as well as at the plant (Phase 5; DL-104–204). Auto-triggering on a natural dry-down is implemented and unit-tested, and has run end-to-end on hardware.
- **Closed-loop watering watchdog** — detects watering that isn't moving soil moisture and latches a `watering_fault` instead of running dry (catches an empty reservoir, dead pump, clog, or disconnected float).
- **Safety states** — leak detection, emergency stop, reservoir-empty, sensor-fault, and per-session volume-cap handling, surfaced on status LEDs, an OLED, and a buzzer.
- **Scheduled grow-light** — a fixed daily photoperiod (07:00–19:00) enforced from the always-on Pi every ~2 min over local RPC, self-healing a plug reboot within one tick; the smart plug's onboard schedule is kept as a fallback so the light still cycles if the Pi is down (DL-074). Within the lit day the enforcer also holds the light **off** during five short measurement windows so the top-down camera can capture the plant free of the close grow-light's specular glare (DL-199).
- **Live remote dashboard** — current state, sensor readings, a soil-moisture trend with watering episodes overlaid, and power telemetry.
- **Device-presence awareness** — if the controller drops offline, the dashboard notices (via the MQTT Last-Will, and a hub-side timeout watchdog that also catches a device hung but still TCP-connected), greys out stale readings, and flags when contact was lost. Controller reboots are detected from uptime resets and surfaced, with a warning if they start flapping.
- **Push alerting** — genuine problems (leak, watering fault, empty reservoir, prolonged offline, flapping reboots) send a phone push notification over ntfy, each with a "Resolved" recovery ping, plus a low-priority morning heartbeat and a 9 pm end-of-day summary reporting the day's net soil-moisture change (DL-202) — reaching the operator anywhere, independent of the lab network.

## Dashboard

A Streamlit dashboard on the Pi (LAN- and Tailscale-accessible) shows live state, sensor cards, and history across separate Overview, Watering, Camera, and Grow light pages. It stays read-only over the data — its one control, a maintenance pause/resume toggle, acts only by publishing an MQTT command. The soil-moisture trend overlays watering episodes, making the sense → act → verify loop visible at a glance.

![Dashboard — overview](docs/images/dashboard-overview.png)
![Dashboard — soil & watering history](docs/images/dashboard-watering.png)

## Hardware

A single 12 V supply feeds the actuators directly and an LM2596 buck converter for the logic rail; the ESP32 only ever sources gate signals, never actuator current.

| Subsystem | Part | Notes |
|---|---|---|
| Main controller | Freenove ESP32-WROVER (with extension board) | dual-core + PSRAM; extension board for power & breakout |
| Telemetry hub | Raspberry Pi 4 | Mosquitto broker, SQLite, Streamlit dashboard |
| Soil moisture | Capacitive soil-moisture sensor | non-corroding; 4-point calibrated (DL-020, DL-042) |
| Air | BME280 | temperature, humidity, pressure (I²C) |
| Light | BH1750 | calibrated lux (I²C) |
| Reservoir level | Float switch | mounted through the lid on a carbon-fiber rod (DL-050) |
| Leak detection | Conductive leak sensor | tray-level, debounced (DL-026) |
| Pump | 12 V peristaltic pump | ~1.0 mL/s, calibrated (DL-048) |
| Pump driver | IRLB8721 logic-level N-channel MOSFET | + 1N4007 flyback diode (DL-009, DL-018) |
| Logic power | LM2596 buck converter | 12 V → 5 V ahead of the extension board (DL-016, DL-017) |
| Grow-light control | Shelly Plug US Gen4 | local RPC/MQTT; Pi-side photoperiod enforcement (DL-074), device schedule as fallback (DL-054) |
| Local feedback | SSD1306 OLED (128×64), 3× traffic-light status LEDs, active buzzer | (DL-024, DL-044, DL-047) |
| Operator input | 3× push buttons — STOP / MANUAL / ACK | (DL-025) |

## Repository layout

```
firmware/
  test-sketches/   Phase 1 — one standalone PlatformIO sketch per component (01–16), each with a README; includes later bench diagnostics (15 i2c-scanner, 16 supervised float-divider — an explored, not-adopted, sensing approach)
  integrated/      Phase 2 — the integrated WROVER firmware (state machine, sensors, MQTT)
  camera-node/     Phase 4 — vision node (XIAO ESP32-S3 Sense): capture + HTTP POST to the Pi receiver
  bottom-water-calibration/   Phase 5 — the standalone prototype harness for soil recalibration + the bottom-watering loop; retired (DL-157, do-not-flash) once the loop was ported into integrated, kept for history
hub/
  01-pi-setup … 13-capture-scheduler   Phases 3+ — Pi hub: broker, listener, dashboard, camera receiver, grow-light, retention, monitors, capture orchestrator
data/              curated telemetry from the 2026 run + data dictionary
analysis/          snapshot → dataset → figures scripts
docs/
  decision-log.md  the authoritative engineering record
  postmortem.md    close-out analysis of the 2026 run
  explainers/      narrative walkthroughs
  images/          validation and build evidence; results/ holds the generated figures
AGENTS.md          operating guide for AI agents working in this repo
```

## Firmware

Built with the **Arduino framework on ESP32, managed by PlatformIO** for reproducible builds. The integrated firmware is non-blocking throughout (no `delay()` in the main loop); sensors return validity-flagged structs, and lighting runs as logic parallel to the watering state machine. From a project directory, `pio run -t upload` compiles and flashes, then `pio device monitor` shows serial output.

## Decision log

Every meaningful choice — part substitutions, pin assignments, calibration, the state-machine design, fault-handling philosophy — is recorded in [`docs/decision-log.md`](docs/decision-log.md), with rationale and alternatives considered. It is the best place to understand *why* the system is built the way it is.

## Use of AI

This project was built with AI assistance (Anthropic's Claude), used as a design and implementation partner under human direction and review — I made the decisions, did all the hardware and testing, and reviewed every change before it landed. See [`docs/ai-use.md`](docs/ai-use.md) for a full account of what the AI did, what I did, and how we worked.

## Future work

The project is concluded. If it restarts with a new plant, the first changes are the monitoring gaps listed in the [postmortem](docs/postmortem.md#if-there-is-a-run-2). The longer-term ideas from the original roadmap:

- **Watering refinement** — the sense → dose → settle → evaluate loop is built, ported into the production firmware, and hardware-validated, with recalibrated moisture anchors, ntfy alerts, and dashboard + remote start/abort control (DL-104–188). What remains is refinement rather than core work: gathering real dose→response data to build a consumption model (regression first, ML later) so dose sizing adapts as the plant grows, and tuning plateau-detection timing against more real, hours-long wicking cycles.
- **Vision analysis** — the Seeed XIAO ESP32-S3 Sense node (replacing the original ESP32-CAM, DL-034) and Pi-side greenness metrics are live (DL-076–090); what remains is turning the greenness trend into growth/health analysis beyond foliage-area-in-frame.
- **Adaptive lighting** — supplement the photoperiod from the BH1750 against a daily-light-integral target, rather than a fixed schedule.
- **Security hardening** — the threat model and the deliberate deferral of MQTT ACLs / camera auth (the system is single-operator, private-tailnet, no internet exposure) are documented in [SECURITY.md](SECURITY.md). Future work if the deployment ever broadens: dashboard authentication and MQTT over TLS.

## License

MIT — see [LICENSE](LICENSE).

## Author

**Temiloluwa Adesola** — [@IamTemmy](https://github.com/IamTemmy)

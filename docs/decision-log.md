# Decision Log

This log records the engineering decisions made on the Plant Autonomy Testbed and the reasoning behind each. It is **append-only and chronological**: existing entries are never rewritten or deleted, even when superseded by a later decision.

Each entry has a unique ID (DL-NNN). When a later decision modifies or replaces an earlier one, the later entry explicitly says so, and the earlier entry's status is updated to reflect that.

The README and code describe *what* and *how*. This file documents *why*.

## Entry format

- **ID and title** — short, scannable
- **Date** — when the decision was made (or recorded, for retroactive baseline entries)
- **Context** — what prompted the decision
- **Decision** — what was chosen
- **Rationale** — why this option won
- **Status** — Active, Superseded by DL-XXX, or Reversed
- **Alternatives considered** — what was passed on, and why

## Index

| ID | Date | Title | Status |
|---|---|---|---|
| [DL-001](#dl-001) | 2026-05-16 | Plant choice: basil | Active |
| [DL-002](#dl-002) | 2026-05-16 | Pot size and growing medium | Active |
| [DL-003](#dl-003) | 2026-05-16 | Sensor suite | Active |
| [DL-004](#dl-004) | 2026-05-16 | Actuator switching: MOSFET, not relay | Active |
| [DL-005](#dl-005) | 2026-05-16 | Telemetry hub and stack | Active |
| [DL-006](#dl-006) | 2026-05-16 | Firmware framework | Active |
| [DL-007](#dl-007) | 2026-05-16 | Vision as a separate node | Active |
| [DL-008](#dl-008) | 2026-05-16 | PCB deferred, protoboard as final form | Active |
| [DL-009](#dl-009) | 2026-05-25 | MOSFET part substitution: IRLZ44N → IRLB8721 | Active |
| [DL-010](#dl-010) | 2026-05-25 | Grow light strategy: LBW lamp + Shelly smart plug | Active |
| [DL-011](#dl-011) | 2026-05-25 | Protoboard deferred from immediate Phase 1 | Active |
| [DL-012](#dl-012) | 2026-05-25 | Power distribution discipline | Active |
| [DL-013](#dl-013) | 2026-05-25 | Leak sensor added as a fault input | Active |
| [DL-014](#dl-014) | 2026-05-25 | Reservoir construction and float switch mounting | Active |
| [DL-015](#dl-015) | 2026-05-26 | BME280 bench test validated | Active |
| [DL-016](#dl-016) | 2026-05-26 | Power architecture: keep buck converter | Active |
| [DL-017](#dl-017) | 2026-05-26 | LM2596 buck converter validated | Active |
| [DL-018](#dl-018) | 2026-05-27 | Peristaltic pump + IRLB8721 MOSFET driver validated | Active |
| [DL-019](#dl-019) | 2026-05-29 | BME280 re-validated on integrated bench | Active |
| [DL-020](#dl-020) | 2026-05-29 | Soil moisture sensor validated and calibrated | Active |
| [DL-021](#dl-021) | 2026-05-29 | BH1750 light sensor validated | Active |
| [DL-022](#dl-022) | 2026-05-29 | Grow-light control strategy: deferred | Active |
| [DL-023](#dl-023) | 2026-05-29 | Float switch validated and orientation mapped | Active |
| [DL-024](#dl-024) | 2026-05-30 | OLED display validated, three-device I²C bus confirmed | Active |
| [DL-025](#dl-025) | 2026-05-31 | User-feedback subsystem validated (LEDs, buttons, buzzer, state machine) | Active |
| [DL-026](#dl-026) | 2026-05-31 | Leak sensor validated and calibrated | Active |
| [DL-027](#dl-027) | 2026-05-31 | Hub bootstrap: Pi online, Mosquitto installed | Active |
| [DL-028](#dl-028) | 2026-05-31 | Campus deployment network deferred; project on home WiFi for now | Active |
| [DL-029](#dl-029) | 2026-05-31 | Mosquitto broker verified via loopback pub/sub | Active |
| [DL-030](#dl-030) | 2026-06-02 | Mosquitto broker configured for LAN access with authentication | Active |
| [DL-031](#dl-031) | 2026-06-02 | Shelly Plug US Gen4 ("basilplug") paired and joined JSU_DEVICE | Active |
| [DL-032](#dl-032) | 2026-06-02 | Shelly Plug US Gen4 validated as MQTT client; MQTT username renamed | Active |
| [DL-033](#dl-033) | 2026-06-03 | Pi power supply: CanaKit 5.1V/3.5A for permanent independent operation | Active |
| [DL-034](#dl-034) | 2026-06-03 | ESP32-CAM bench validation deferred pending hardware replacement | Active |
| [DL-035](#dl-035) | 2026-06-03 | Phase 3 hub services kickoff (Python listener, SQLite, Streamlit) | Active |
| [DL-036](#dl-036) | 2026-06-04 | Promote listener to systemd service; credentials in root-only EnvironmentFile | Active |
| [DL-037](#dl-037) | 2026-06-04 | Streamlit dashboard with light cream theme; UTC storage, America/Chicago display | Active |
| [DL-038](#dl-038) | 2026-06-04 | Tailscale for remote dashboard access; tailnet IP adopted as canonical URL | Active |
| [DL-039](#dl-039) | 2026-06-05 | Shelly unexpected reboot diagnosed from telemetry; "Restore last state" mitigation applied | Active |
| [DL-040](#dl-040) | 2026-06-05 | Phase 2 WROVER integrated firmware: architectural principles | Active |
| [DL-041](#dl-041) | 2026-06-06 | WROVER telemetry convention: topics, presence + Last Will, per-sensor payload, EAV projection | Active |
| [DL-042](#dl-042) | 2026-06-06 | Soil moisture: % mapping from 3-condition data, single far-from-inflow probe, closed-loop handles growth | Active |
| [DL-043](#dl-043) | 2026-06-06 | Float + leak sensors: report-only modules, fault interpretation deferred to FSM | Active |
| [DL-044](#dl-044) | 2026-06-06 | Third status LED (yellow, GPIO23): green/yellow/red traffic-light state indication | Active |
| [DL-045](#dl-045) | 2026-06-06 | Traffic-light LEDs bench-validated after rewire (green 18 / yellow 19 / red 23) | Active |
| [DL-046](#dl-046) | 2026-06-06 | Watering state machine: safety-first FSM, stubbed pump, validated on bench | Active |
| [DL-047](#dl-047) | 2026-06-06 | Buzzer alarm (leak only) + OLED status display, FSM-driven | Active |
| [DL-048](#dl-048) | 2026-06-06 | Pump flow calibrated at ~1.0 mL/s; daily cap set to 200 mL | Active |
| [DL-049](#dl-049) | 2026-06-06 | Real pump enabled (GPIO25); dosing tuned (~5 mL pulse / 10 s settle); autonomous loop validated | Active |
| [DL-050](#dl-050) | 2026-06-06 | Float switch mounting: carbon-fiber rod through lid, center-vertical | Active |
| [DL-051](#dl-051) | 2026-06-06 | Pot tube routing: drilled inlet for gentle surface delivery | Active |
| [DL-052](#dl-052) | 2026-06-06 | Dashboard state banner: FSM state surfaced via plant/state/wrover | Active |
| [DL-053](#dl-053) | 2026-06-06 | Watering-effectiveness watchdog: fault if soil doesn't respond to pumping | Active |
| [DL-054](#dl-054) | 2026-06-06 | Grow-light daily photoperiod (07:00\u201319:00) via Shelly device-side scheduler | Active |
| [DL-055](#dl-055) | 2026-06-06 | Device-silence detection: WROVER presence via Last-Will, offline-aware dashboard | Active |
| [DL-056](#dl-056) | 2026-06-08 | Stale-flag WROVER environment cards on the dashboard when offline | Active |
| [DL-057](#dl-057) | 2026-06-08 | Soil-moisture trend chart with watering episodes overlaid on the dashboard | Active |
| [DL-058](#dl-058) | 2026-06-09 | True mL daily cap + NTP calendar-midnight reset (rolling-window fallback) | Active |
| [DL-059](#dl-059) | 2026-06-10 | Hub-side timeout watchdog: detect a device silent but still connected | Active |
| [DL-060](#dl-060) | 2026-06-10 | Reboot detection from uptime resets, surfaced on the dashboard | Active |
| [DL-061](#dl-061) | 2026-06-10 | ntfy push alerting: faults, offline, flapping reboots, recoveries, daily heartbeat | Active |
| [DL-062](#dl-062) | 2026-06-11 | ESP32-CAM bring-up: prior failures; sketch 11 validated | Active |
| [DL-063](#dl-063) | 2026-06-12 | Grow-light photoperiod verification (lux vs schedule); threshold in data-collection phase | Active |
| [DL-064](#dl-064) | 2026-06-12 | External-watering detection: flag a soil rise the pump didn't cause | Active |
| [DL-065](#dl-065) | 2026-06-12 | Fix timestamp-windowing in hub time-range queries (string compare → julianday) | Active |
| [DL-066](#dl-066) | 2026-06-14 | Fix listener crash-loop & dashboard DB-locks (WAL + loop hardening + busy_timeout) | Active |
| [DL-067](#dl-067) | 2026-06-14 | Make windowed queries sargable (use existing (sensor,ts)/(device,ts) indexes) | Active |
| [DL-068](#dl-068) | 2026-06-14 | Nightly DB retention — prune high-frequency tables to rolling windows | Active |
| [DL-069](#dl-069) | 2026-06-15 | Validate grow-light lux threshold (30) against 10 days of data — confirmed | Active |
| [DL-070](#dl-070) | 2026-06-15 | Instrument Shelly uptime/RSSI — separate reboots from WiFi dropouts | Active |
| [DL-071](#dl-071) | 2026-06-15 | Power-chart gridlines + land the DL-067 sargable code (omitted from 5d717e6) | Active |
| [DL-072](#dl-072) | 2026-06-15 | Housekeeping — unify Shelly device label to grow-light; dedup import; gitignore handoff | Active |
| [DL-073](#dl-073) | 2026-06-15 | Lower soil watering trigger to ~30% (was ~21.6%) | Active |
| [DL-074](#dl-074) | 2026-06-16 | Hub-side photoperiod enforcement — self-heal Shelly reboots/misfires | Active |
| [DL-075](#dl-075) | 2026-06-17 | Shelly reboot cause investigation — not WiFi/RAM/power; flaky unit, masked by DL-074 | Active |
| [DL-076](#dl-076) | 2026-06-19 | Camera vision arc, slice 1 — Pi image receiver: HTTP bytes, ExG greenness, no OpenCV | Active |
| [DL-077](#dl-077) | 2026-06-19 | XIAO ESP32-S3 Sense vision-node bring-up validated (PSRAM, OV3660, frames); data-cable lesson | Active |
| [DL-078](#dl-078) | 2026-06-20 | Camera node v1 — capture + HTTP POST to the Pi receiver, validated end-to-end | Active |
| [DL-079](#dl-079) | 2026-06-21 | Receiver dual-metric: greenness on largest green blob (self-locating), green_area + green_ratio | Active |
| [DL-080](#dl-080) | 2026-06-21 | Deployment capture resolution: UXGA chosen (SVGA/UXGA/QXGA compared); evidence images committed | Active |
| [DL-081](#dl-081) | 2026-06-21 | Deployment firmware: UXGA + jpeg_quality 10 + hourly cadence; photoperiod gating left to the receiver | Active |
| [DL-082](#dl-082) | 2026-06-21 | Receiver photoperiod gating (shared grow-light window) + installed as a systemd service | Active |
| [DL-083](#dl-083) | 2026-06-21 | Camera metrics interpretation guide (METRICS.md); calibration deferred to the baseline run | Active |
| [DL-084](#dl-084) | 2026-06-21 | Camera receiver stores ts in UTC (was naive local) — matches hub standard, fixes dashboard display | Active |
| [DL-085](#dl-085) | 2026-06-24 | Shelly went unreachable unattended (WiFi-drop, no reconnect); 3-layer self-recovery: restore_last + daily reboot + on-device WiFi watchdog | Active |
| [DL-086](#dl-086) | 2026-06-29 | Repo audit fixes: corrected a dangling CHANGELOG doc reference, made the alerter photoperiod check wrap-aware, and moved camera_readings into schema.sql | Active |
| [DL-087](#dl-087) | 2026-06-29 | Documented the 7-day camera baseline ranges in METRICS.md (descriptive only, no alert thresholds yet) | Active |
| [DL-088](#dl-088) | 2026-06-30 | Silent-camera alert: the alerter notifies if no camera image arrives during the lit window (catches a dead node or receiver) | Active |
| [DL-089](#dl-089) | 2026-06-30 | FSM maintenance mode: an NVS-persisted, intentional watering pause toggled by a long-press of the MANUAL button (distinct from a fault) | Active |
| [DL-090](#dl-090) | 2026-06-30 | Dashboard camera panel (latest image + green_ratio/green_area trend with the DL-087 baseline band); also taught the dashboard the maintenance state | Active |
| [DL-091](#dl-091) | 2026-06-30 | Dashboard performance: slowed the refresh to 30s and downscaled+cached the camera image, fixing scroll/image failures on Safari and mobile | Active |
| [DL-092](#dl-092) | 2026-06-30 | Rolling camera-image retention: the nightly job now prunes JPEG files older than 90 days while keeping the small camera_readings metric rows | Active |
| [DL-093](#dl-093) | 2026-07-01 | Remote maintenance command (slice 1): the WROVER subscribes to plant/cmd/maintenance and toggles the pause on on/off, the device's first inbound MQTT command | Active |
| [DL-094](#dl-094) | 2026-07-01 | Remote maintenance command (slice 2): a state-aware dashboard button publishes the same command, the dashboard's first action control | Active |
| [DL-095](#dl-095) | 2026-07-02 | Split the single-file dashboard into a multipage app — the real fix for mobile heaviness | Active |
| [DL-096](#dl-096) | 2026-07-02 | Recompose the Overview: hoist active faults and listener-run into the top status cluster, and drop the camera green_ratio/green_area cards there (already shown on the Camera page) | Active |
| [DL-097](#dl-097) | 2026-07-02 | Rename the Power page to Grow light and move recent activity onto it, slim the Overview, and set the nav order (Overview · Watering · Camera · Grow light · Controls) with a gear icon for Controls | Active |
| [DL-098](#dl-098) | 2026-07-02 | Rewrite the dashboard README for the multipage app (tree, pages, live environment, scoped maintenance control, pillow/paho-mqtt deps) and refresh the desktop screenshots | Active |
| [DL-099](#dl-099) | 2026-07-02 | Correct the top-level and dashboard-service READMEs to the current system: drop the read-only overstatement, repoint dashboard images, and note the maintenance MQTT credentials and that Tailscale remote access is already in place | Active |
| [DL-100](#dl-100) | 2026-07-03 | Per-page refresh cadence sized to each page's data rate (Overview/Controls 30s, Watering/Grow light 60s, Camera 5 min) replacing the global 30s; dropped the now-misleading global-refresh caption | Active |
| [DL-101](#dl-101) | 2026-07-03 | Replace the deprecated `use_container_width=True` with `width="stretch"` across the dashboard pages, clearing the per-refresh deprecation warnings, and drop the now-obsolete log-noise note from the service README | Active |
| [DL-102](#dl-102) | 2026-07-09 | Documentation currency audit — bring README and secondary docs back in step with the DL-101 system; applied in per-document sections | Active |
| [DL-103](#dl-103) | 2026-07-10 | Pi-vs-repo deployment reconciliation — hash-compare the flat `/home/basilpi/plant-hub/` deploy against origin; all runtime code current, two stale non-runtime files refreshed | Active |
| [DL-104](#dl-104) | 2026-07-15 | Bottom-watering calibration session — first supervised root/tray watering via the Phase-5 harness; hours-long dose→probe lag confirmed, moisture scale found mis-anchored; probe recalibration and FSM rework deferred until the sand topdressing is installed | Active |
| [DL-105](#dl-105) | 2026-07-16 | Fungus-gnat barrier + monitoring — bark removed, probe reseated, ~0.5"+ coarse sand laid (moisture baseline unchanged 2493→2491, barrier decoupled from sensing); two yellow sticky traps installed for adult monitoring; Bti held in reserve until the soil is moist enough for it to work | Active |
| [DL-106](#dl-106) | 2026-07-18 | Soil-probe recalibration for the bottom-watering regime — new anchors dry/0%=2585, wet/100%=2250 (from observed raw extremes), replacing the top-water-era 2523/1953 that under-reported healthy soil and invited over-watering; both firmware files updated | Active |
| [DL-107](#dl-107) | 2026-07-18 | Autonomous bottom-watering control loop — designed, implemented in the harness, and logic-validated via a fast-timings bench test (all paths + an overshoot bug found and fixed: target is now a hard stop); real-timings supervised cycle on the plant still pending soil dry-down | Active |
| [DL-108](#dl-108) | 2026-07-18 | AI-use transparency disclosure — added `docs/ai-use.md` (what AI did, what the author did, the human-in-the-loop working model, traceability via the decision log) with a README pointer | Active |
| [DL-109](#dl-109) | 2026-07-18 | ntfy push alerts for the bottom-watering loop — the listener forwards the harness's session `reason` to the alerter, which pushes once per new alert-worthy outcome (stalled / failed / capped / reservoir / leak / done); validated live | Active |
| [DL-110](#dl-110) | 2026-07-18 | Dashboard Start/Abort watering buttons on the Controls page — a `send_dose_cmd` helper (mirroring the maintenance toggle) publishes `start`/`abort` to `plant/cmd/dose`; the UI half of the harness's dual trigger | Active |
| [DL-111](#dl-111) | 2026-07-18 | README currency — added Phase 5 (root/bottom watering, in progress) to the status table, corrected the "watering autonomously" claim to reflect the rework, and added a bottom-watering roadmap entry | Active |
| [DL-112](#dl-112) | 2026-07-18 | Decided **not** to suppress alerts during maintenance mode — a real leak/unexplained-rise/offline event is more likely, not less, while hands-on with the hardware; occasional predictable false positives are the acceptable price of not muting a real one | Active |
| [DL-113](#dl-113) | 2026-07-18 | Fixed the maintenance NVS/runtime divergence — a fault preempting maintenance then ACKed used to drop runtime to monitoring while NVS kept `maint=true` (reboot silently re-entered maintenance); fault-ACK now returns to maintenance if that's where it was interrupted, cached at the single persist point so they can't drift | Active |
| [DL-114](#dl-114) | 2026-07-18 | Repo audit — firmware comment/safety fixes: corrected `pump.h`'s false "STUBBED" header (the pump is live), flagged the legacy top-water thresholds as miscalibrated under the new 2585/2250 anchors (latent over-water risk if the old FSM is re-enabled), and refreshed the stale camera-cadence comment | Active |
| [DL-115](#dl-115) | 2026-07-18 | CHANGELOG currency — brought the `[Unreleased]` section current from DL-101 through DL-114 (bottom-watering firmware, recalibration, ntfy alerts, dashboard buttons, ai-use disclosure, maintenance fix, audit fixes) | Active |
| [DL-116](#dl-116) | 2026-07-24 | Soil-probe integrity incident — a "moisture rose, no watering" alert traced (via data ruling out pump/leak/reservoir/reboot/grow-light, then an air test) to loose probe seating in the sand layer, not a bad probe; reseated deeper into packed mix, 18 h stable + wet-response check confirmed the fix and that the 2585/2250 anchors still hold | Active |
| [DL-117](#dl-117) | 2026-07-26 | First real bottom-watering cycle — the loop physically worked end-to-end (auto-trigger → dose → settle → supplement, guards/alerts all fired), but exposed a ~10 h sensor-vs-actuator lag that makes the iterate-and-re-dose design structurally over-dose: 300 mL took a 12% pot past the 100% ceiling. Decision: move to a single metered dose by volume. Manually aborted at ~79%; stays in maintenance pending redesign | Active |
| [DL-118](#dl-118) | 2026-07-26 | README currency pass — corrected the status badge ("watering rework in progress"), reframed the "What it does now" watering bullet to reflect the maintenance/rework reality, de-brittled the hardcoded decision-log count (removed twice), and added `firmware/bottom-water-calibration/` to the repository layout | Active |
| [DL-119](#dl-119) | 2026-07-30 | Campus network/power episode — grow light found off (Pi couldn't reach the Shelly), Pi dropped off both LAN and Tailscale (recovered by power-cycle, DB integrity verified `ok`), WROVER unheard then cleared by an EN/RST reset. Key findings: "X offline" always means "the Pi can't reach X"; a reset brings the harness back **armed** in monitor (not the latched safe state) — reinforcing the need to park in integrated+maintenance (reboot-safe via NVS). Motivates a device-unreachable alert | Active |
| [DL-120](#dl-120) | 2026-08-03 | Post-watering dry-down data — 10-day raw trace confirms the probe is healthy (smooth, monotonic, normal daily range) and that the "stuck at 100% for 7 days" was mapping, not a fault: the soil over-saturated to raw ~1700 (far below the 2250 wet anchor), so the whole sub-2250 region clips to 100%. Two moves: the wet anchor (2250) is set too dry and hides the top of the range → re-base to real saturation (~1700–1780); and the DL-117 over-dose was larger than thought → single-dose volume must be well under 300 mL | Active |
| [DL-121](#dl-121) | 2026-08-10 | Wet-anchor recalibration (pass 1 of 2) — `SOIL_RAW_WET` 2250 → **1700** in both firmwares to reflect true saturation (DL-120), un-clipping the top of the scale that hid ~2 weeks of real drying. Dry anchor (2585) kept as interim and thresholds (trigger/target) deferred to a pass-2 recalibration once the current dry-down plateaus. Board to be parked in integrated+maintenance so the shifted scale can't trigger the pump mid-chase | Active |
| [DL-122](#dl-122) | 2026-08-10 | Grow-light "can't verify" alert — closes the DL-119 blind spot where the lux-based light check (`_check_grow_light`) silently stood down whenever its lux input was stale (WROVER offline), so a light-off outage during the day went unalerted. Sustained stale lux (>30 min) *during lit hours* now fires a push, with a recovery notice; brief blips and nighttime staleness stay silent. Also: buzzer fixed (re-seated a loose connection) | Active |
| [DL-123](#dl-123) | 2026-08-11 | `plantctl` diagnostics CLI (v1) — a read-only tool encoding the operational runbook so a check is one command instead of pasted SQL. First command `health` (services, WROVER heartbeat + FSM, soil raw+% on current anchors, light vs schedule, pump mode, DB freshness). Bakes in the UTC-age discipline and firmware-matched anchors. `soil`/`light`/`watering`/`incident` to follow incrementally; shared-config source of truth deferred to pass-2 recal. Also: DL-121 validated (dashboard 25%, maintenance) | Active |
| [DL-124](#dl-124) | 2026-08-14 | Pass-2 calibration + single metered dose — with the plant wilting at raw ~2530 (~6%), finalized watering on the corrected scale: trigger 20%→**30%** (safely above the observed wilt zone), target 85%→**70%** (no re-saturation), single dose **150 mL** via `SESSION_CAP == DOSE1` (supplement structurally impossible), implementing the DL-117 volume-dose redesign with proven harness code. Also documents the accelerating-draw observation honestly against the transpiration/stomatal-closure literature. For a supervised bottom-water rescue run | Active |
| [DL-125](#dl-125) | 2026-08-16 | Probe is blind to bottom-watering — the DL-124 150 mL was fully absorbed (tray drained ~3 h, new canopy growth) yet the probe never rose above ~6%, so the mid/upper-column probe doesn't register a tray-fed dose that reaches the roots. Consequences: keep the wide 2585/1700 mapping but define the *healthy band empirically* (what the probe reads when the plant is verifiably thriving), not by assumed %; the probe alone can't tell "just watered" from "dry", so autonomy needs a second signal (watering-event memory and/or the camera). Action: supervised **100 mL** study dose (2nd tray-safe increment) to measure the 100 mL → Δmoisture-over-time response | Active |
| [DL-126](#dl-126) | 2026-08-17 | External technical safety audit (ChatGPT, under Temmy's direction) triaged — 15 findings reviewed against HEAD e012704. Agreed on all five **P0** gates (reboot amnesia, network-before-safety, stale-EMA trigger, millis-rollover, fail-unsafe float/leak) as blockers before any unattended autonomy; none resolved by DL-125. Records per-finding verdicts and a greenlight order (reliability sprint). Key operational rule: the board is safe only while parked/latched — every P0 hazard activates on re-arm | Active |
| [DL-127](#dl-127) | 2026-08-17 | Audit P0-1 fix — reboot-safe watering transaction. Harness now mirrors the session (state, delivered mL, dose-in-flight) to NVS on every transition (and before any water flows), and on boot refuses to resume autonomy if a session was interrupted: it enters a new pump-off **`ST_RECOVERY_HOLD`** and waits for a deliberate operator ACK (→ latched STOPPED, a 2nd ACK re-arms). Closes the "reboot → MONITOR zeroed → blind re-dose" hazard. Verified on hardware: reset mid-settle booted into recovery_hold, no re-dose; two-ACK clear works | Active |
| [DL-128](#dl-128) | 2026-08-17 | Maintenance / safe-resting-state in the harness — a persisted `maintenance` flag that blocks **auto**-triggering while still allowing **manual** doses (button / MQTT `start`), toggled via `plant/cmd/maintenance` on\|off, surfaced in the state payload. **Boots into maintenance every time** (Q1-a), so a flash/reboot never fires the pump; watering is armed explicitly. Mirrors the integrated firmware's maintenance concept, protects data cleanliness during sprint testing, and (with DL-127) means a post-recovery return to monitor no longer surprise-doses | Active |
| [DL-129](#dl-129) | 2026-08-17 | Audit P0-2 fix — physical safety independent of the network. An independent hard pump-on ceiling (`MAX_PUMP_ON_MS` = 165 s, above the largest legit dose) is enforced at the **very top of `loop()` before any MQTT work**, latching to STOPPED if tripped; `mqtt_tick()` moved to the **end** of the loop so all safety/FSM/telemetry run first; MQTT socket timeout cut to 2 s to bound any blocked reconnect. The pump can no longer overrun because a broker failure delayed the cutoff | Active |
| [DL-130](#dl-130) | 2026-08-17 | Audit P0-3 fix — sensor freshness + `ST_SENSOR_FAULT`. Soil readings get a freshness timestamp; if no valid reading arrives within `SOIL_STALE_MS` (30 s), soil is "stale" and **auto- and manual starts are both blocked** (no more triggering off a frozen EMA from a dead probe). Stale *during* a session cuts the pump and latches the new `ST_SENSOR_FAULT` (clears on ACK once fresh). A fresh boot is "stale" until the first valid read, so the board can't act before it has real data | Active |
| [DL-131](#dl-131) | 2026-08-17 | Audit P0-4 fix — rollover-safe periodic timing. The four cadence timers (sensor read, publish, heartbeat, MQTT-retry) stored an absolute future deadline (`now >= next_ms`), which breaks at the ~49.7-day `millis()` wrap; converted to the elapsed idiom `(uint32_t)(now - last_ms) >= interval`. The pump-critical timers (dose cutoff, settle, grace, P0-2 hard deadline) were already elapsed-style and untouched. Low severity (cadence only; board reboots far more often than 49 days) but now correct | Active |
| [DL-132](#dl-132) | 2026-08-17 | I2C diagnostic — the BME280+BH1750 telemetry that went stale at 2026-08-14 21:17:44Z stopped at the exact instant the board was reflashed from integrated to the watering harness (which reads no I2C), strongly suggesting the sensors are alive and simply weren't being read, not a hardware fault. Added a side-effect-free I2C scanner sketch (`test-sketches/15-i2c-scanner`, no pump/WiFi/watering) to confirm on the bus before assuming any hardware failure | Active |
| [DL-133](#dl-133) | 2026-08-17 | Dashboard Phase-5 awareness (audit P1-7) — the dashboard showed the harness's `monitor` state as raw "monitor" and never surfaced maintenance (it only knew the integrated firmware's names + dropped the `maintenance` flag at the listener). Fixed: listener now persists the `maintenance` flag as its own `system_status` metric; `STATE_DISPLAY` gains the harness state names (monitor/dosing/settle/grace/recovery_hold/sensor_fault); the banner shows "Maintenance" when the flag is on (but real faults like recovery_hold/sensor_fault are never masked) | Active |
| [DL-134](#dl-134) | 2026-08-17 | Audit P1-9 fix — runtime/build identity. The boot banner hardcoded "triggers at <=20%, target 85%" (wrong; real values 30/70) which caused a false deploy diagnosis mid-audit. Banner now prints the **actual compiled** `TRIGGER_PCT`/`TARGET_PCT`, plus a `Build: <git-sha> @ <time>` stamp injected via `platformio.ini`; the git SHA also rides in the retained MQTT status payload (`"build"`), so the deployed firmware identity is machine-readable rather than un-provable from the repo alone | Active |
| [DL-135](#dl-135) | 2026-08-17 | Audit P1-6 (partial) — hub now captures the harness's water-volume telemetry. The harness publishes `session_ml`/`dose_count`, but the listener only extracted the integrated firmware's `daily_pump_ms` (which the harness never sends) → the "~0 mL watered today" summaries. Fixed: listener persists `session_ml`+`dose_count` as metrics; `_daily_ml` (alerter) and a new `daily_ml_delivered()` (dashboard) compute the 24 h total by summing positive `session_ml` deltas across sessions, falling back to `daily_pump_ms` for the integrated firmware | Active |
| [DL-136](#dl-136) | 2026-08-17 | plantctl maintenance-detection fix — `plantctl health` checked `fsm_state == "maintenance"`, but maintenance is a separate flag (DL-128) stored as its own `metric='maintenance'` (DL-133), so plantctl was blind to it and implied watering was enabled while the board was parked. Now reads the maintenance metric and reports "maintenance — auto-watering disabled (state: …)", consistent with the firmware and dashboard. Read-only diagnostic; verified against a synthetic DB | Active |
| [DL-137](#dl-137) | 2026-08-17 | plantctl grow-light false-alarm fix — under the harness (which reads no I2C) `plantctl health` warned "lux stale — can't verify light (WROVER offline?)", misleading since the WROVER is up and just isn't reading light. Now distinguishes by evidence: if soil is fresh but lux stale → calm INFO "not reported by current firmware"; if soil is *also* stale → keeps the real WARN (board may be down). Honest in both modes without muting a genuine outage; verified both cases against synthetic DBs | Active |
| [DL-138](#dl-138) | 2026-08-17 | Reboot-alert fatigue fix — every dev flash/reset fired the high-priority "controller rebooting repeatedly" push, desensitizing a serious alert. Now the listener classifies reboots by the **pre-reboot** maintenance state (dev flash = was in maintenance → `reboot_maint`; genuine reboot = was armed → `reboot`); the flap alert counts only armed reboots, so developer churn never triggers it while a real reboot storm still does. Dev flashes still appear in the low-priority daily summary as a note. Keeps the serious alert serious | Active |
| [DL-139](#dl-139) | 2026-08-18 | Grow-light "can't verify / WROVER offline" false alarm — the alerter's `_check_grow_light` cried offline whenever lux was stale during lit hours, but under the harness (no I2C) lux is always absent while the board is fine. Applied the same evidence-based gate as DL-137: if soil is fresh the board is demonstrably alive, so suppress the offline alarm; only alert when soil is *also* stale (genuinely unreachable). Confirmed not a timezone issue (Pi still America/New_York; soil live, lux stale since the 08-14 harness flash) | Active |
| [DL-140](#dl-140) | 2026-08-18 | Audit P0-5 (leak half) — fail-safe leak sensor on disconnect. Added a 100k pull-up from GPIO39 to 3.3V so a disconnected leak sensor floats to full-scale instead of reading ~0 ("no leak"). Firmware now treats a reading ≥ `LEAK_DISCONNECT_RAW` (3500) as a **sensor fault** (latches ST_LEAK_FAULT, distinct reason "leak sensor disconnected") rather than a valid value, and won't ACK-clear until the sensor reads dry **and** connected. Bench-validated: dry-connected raw 0, disconnected raw 4095 — 3500 sits safely between the ~2067 submerged ceiling and the disconnect. Float half still open | Active |
| [DL-141](#dl-141) | 2026-08-18 | Audit P0-5 (float half) — supervised-disconnect evaluated, **deferred**; float kept on digital GPIO27. A supervised resistor-divider (R1 10k pull-up on GPIO35 + R2 10k across the switch) was designed and bench-validated (empty raw 0, water raw ~1868, both rock-steady) — but detecting a *cut* requires R2 mounted out at the float (so a break removes it with the switch), a permanent connection not worth committing now given the low, bounded severity (a disconnected float only risks a dry-run, already capped by P0-2's `MAX_PUMP_ON_MS` + volume metering + the working leak sensor). Reverted intent to GPIO27 digital and **fixed a real latent bug: the missing `pinMode(FLOAT_PIN, INPUT_PULLUP)`** — the float had been read without its pull-up | Active |
| [DL-142](#dl-142) | 2026-08-18 | **Watering strategy settled** (design, pre-P1-8) — plateau-gated volume dosing on a 20–40% band. Trigger < 20%, target ≥ 40%, but 40% is an *equilibrated outcome of metered volume*, not a live probe cutoff (the probe is blind to the filling direction, DL-125). Cycle: dose 150 mL → wait `SETTLE_MIN_MS` (~2–3 h) then watch for the probe to **plateau** (reuse existing PLATEAU detector) → if plateau < 40% supplement **100 mL** → re-plateau → repeat; ≥ 40% stops until it drifts < 20%. Per-dose ≤ 150 mL hard cap (tray never overflows; multi-dose, never single big dose). Re-enables supplements (`SESSION_CAP > DOSE1`). Wide moist band prevents hydrophobia; the 40%→20% descent per cycle becomes the draw-down dataset. Hydrophobia-adaptive branch deferred | Active |
| [DL-143](#dl-143) | 2026-08-19 | **P1-8 port step 1/N** — leak-disconnect flag into integrated firmware. Ported the DL-140 P0-5 fail-safe (leak `disconnected` = raw ≥ `LEAK_DISCONNECT_RAW` 3500) into integrated's modular `leak` module (`config.h` constant, `LeakReading.disconnected` field, three-way classify in `leak_read`). Behavior-preserving: the old FSM still reads `.detected` unchanged (a disconnect reads `detected=false` as before); the new flag is added for the FSM port to consume in a later step. Modular structure preserved per the P1-8 plan; one change per commit | Active |
| [DL-144](#dl-144) | 2026-08-19 | **P1-8 port step 2/N** — DL-142 watering constants into integrated `config.h`. Added the settled bottom-watering params (TRIGGER_PCT 20, TARGET_PCT 40, DOSE1_ML 150, SUPPLEMENT_ML 100, MAX_DOSE_ML 150, SESSION_CAP_ML 600, SETTLE_MIN_MS ~3h, PLATEAU_WINDOW/SLOPE, GRACE_MS) plus the P0 safety constants (MAX_PUMP_ON_MS 165s, SOIL_STALE_MS 30s, MOIST_EMA_ALPHA) as a marked block. Behavior-neutral — nothing references them until the FSM port; the legacy raw-threshold pulse constants (SOIL_THRESHOLD_*, WATER_PULSE_MS, etc.) stay for now and retire *with* the old FSM in the port. Compiles clean, no name collisions | Active |
| [DL-145](#dl-145) | 2026-08-19 | **P1-8 port step 3/N** — build identity into integrated. Ported the DL-134 git-SHA stamp: `platformio.ini` injects `FW_GIT_SHA` via the `%`-free `!echo` idiom, and `mqtt_publish_status` gains a `"build":"<sha>"` field (matching the harness, so the hub can confirm which firmware is live). `#ifndef` fallback keeps it compiling as "unknown" if injection doesn't expand. `session_ml`/`dose_count`/full state-payload reconciliation deliberately deferred to the FSM-port step, where that data is born (integrated already had maintenance-command handling from DL-089). Compiles clean | Active |
| [DL-146](#dl-146) | 2026-08-19 | **P1-8 port step 5a/N** — FSM port, structure only. Added the harness bottom-watering states (`ST_DOSING`, `ST_SETTLE`, `ST_GRACE`, `ST_RECOVERY_HOLD`, `ST_SENSOR_FAULT`) to integrated's `fsm.cpp` enum, `state_name`, and `drive_leds` (LED semantics mirror the harness). Purely additive/behavior-neutral: the new states are **defined but unreached** — the old top-water pulse FSM still runs unchanged; dosing/plateau logic + safety chain wire them in over later sub-steps (5b–5e). Old states retained until the logic swaps. Both switches cover all enum values (no -Wswitch gaps); compiles clean | Active |
| [DL-147](#dl-147) | 2026-08-19 | **P1-8 port step 5b/N — the FSM watering brain** (the big one). Replaced integrated's old top-water pulse FSM (`run_pulse`/`enter_watering`/watchdog + ST_WATERING/MANUAL/DAILY_LIMIT/WATERING_FAULT) with the harness's hardened plateau-gated volume-dosing loop (DL-142) plus all audit P0 fail-safes: P0-1 NVS reboot-safe transaction + `ST_RECOVERY_HOLD`, P0-2 independent hard pump ceiling at tick top, P0-3 soil freshness + `ST_SENSOR_FAULT`, P0-5 leak-disconnect (consumes `LeakReading.disconnected`). Boot-default-ON maintenance (DL-128). **Re-expressed as a module** in integrated's contract: main.cpp reads sensors and passes them into `fsm_tick(soil,flt,leak)`; the FSM owns only decision state/pump/NVS/LEDs/buttons/publish (no direct sensor/WiFi reads). Pump-on time tracked in-FSM (integrated's `pump.h` doesn't expose it). Added `ABSORB_RISE_PCT` 7.0 to config. Interface unchanged (fsm_begin/tick/request_maintenance/state_name/daily_pump_ms). Legacy raw-threshold constants left for a follow-up cleanup (still referenced by the OLED daily-limit display). **Needs bench flash-test before production** | Active |
| [DL-148](#dl-148) | 2026-08-19 | **P1-8 port step 6/N** — state payload. Widened integrated's `mqtt_publish_state` to carry the bottom-watering fields the hub already parses: `session_ml`, `dose_count`, `moist_pct`, `maintenance`, `reason` (matching the harness payload exactly). FSM's `publish_state_now()` now passes its real session statics. **Zero hub changes needed** — the listener/dashboard/plantctl were built for these field names (DL-133/135); the listener's "absent for integrated" comment is now stale (a hub doc nit for later). Compiles clean | Active |
| [DL-149](#dl-149) | 2026-08-19 | **P1-8 port step 7/N — bench flash-test PASSED.** Flashed the unified integrated firmware and validated on the bench (tube to a bottle, not the plant). Confirmed: safe boot (maintenance ON, **no auto-water despite soil at 19.9% — below the 20% trigger**, proving DL-128 boot-default); **lux + temp reading again** (BME280 @0x77 23.1C, BH1750 5 lux — the I2C sensors the harness couldn't read, the core P1-8 payoff); manual dose (MANUAL short-press → dosing, pump ON); STOP/abort (→ stopped); ACK/clear (→ monitor); **P0-5 leak-disconnect** (pulled GPIO39 → leak_fault reason "leak sensor disconnected", buzzer, phone push, ACK refused while disconnected, cleared once reconnected+dry). Soil-stale (P0-3) not hand-tested (probe left undisturbed; shares the validated debounce/latch/ACK machinery). Turns DL-147's "awaiting flash-test" into validated | Active |
| [DL-150](#dl-150) | 2026-08-19 | **P1-8 port step 8/N** — dead-constant cleanup. Removed the 7 legacy top-water pulse-FSM constants now unused after the DL-147 FSM port (`SOIL_THRESHOLD_TRIGGER/STOP`, `WATER_PULSE_MS`, `WATER_SETTLE_MS`, `WATER_WATCHDOG_PULSES`, `WATER_RESPONSE_MARGIN`, `DAILY_WINDOW_MS`) plus their stale DL-114 warning comment. Verified zero references remain in src. `MAX_DAILY_PUMP_ML` kept (still feeds the OLED daily-budget row — a cosmetically-stale display now showing 0/N since the new FSM has no daily-limit model; the OLD row refresh is a separate follow-up, Option B). Compiles clean | Active |
| [DL-151](#dl-151) | 2026-08-19 | **P1-8 COMPLETE — system armed, autonomous watering live.** Moved the pump tube from the flash-test bottle back to the plant tray, filled the reservoir, confirmed sensors connected, and armed via `plant/cmd/maintenance off` (serial: `[MAINT] armed`). The first autonomous cycle ran as designed on the real plant — trigger (<20%) → dose → settle, per the DL-142 strategy. The unified integrated firmware is now the production firmware: reads all sensors (lux/temp restored), runs the hardened DL-142 plateau-gated dosing with all P0 fail-safes, and waters the plant unattended. This first cycle establishes the real draw-down baseline (the prior ~17% was contaminated by a stray DL-129 test dose). Two-firmware split resolved; harness superseded. **Milestone: closed-loop autonomous watering achieved** | Active |
| [DL-152](#dl-152) | 2026-08-19 | **P2-13 step 1/N** — host-test harness seeded. Added pytest scaffolding (`pytest.ini`, `tests/conftest.py` putting the numbered hub dirs on `sys.path`) and a first real test module: 9 tests for `retention.py`'s `prune()` (cutoff correctness, keep-recent, empty table, batch-boundary looping) and `prune_images()` (mtime pruning, non-JPG safety, disabled/missing-dir). Tests run against synthetic in-memory SQLite + tmp dirs — no hardware/network/live DB. Mutation-checked: breaking `prune` fails 3 tests, confirming they have teeth. 9/9 green. CI workflow is the next commit | Active |
| [DL-153](#dl-153) | 2026-08-19 | **P2-13 step 2/N** — CI runner. Added `.github/workflows/tests.yml` (GitHub Actions): on every push/PR to main, checks out, sets up Python 3.12, installs pytest, runs the suite. Tested modules are stdlib-only so CI installs just pytest (a `requirements-dev.txt` gets added when coverage reaches modules with third-party imports). This makes the DL-152 host-tests automatic — regressions now caught on every change, with a visible pass/fail on GitHub. Validated: YAML parses, `pytest` from repo root is 9/9 green (the exact CI command) | Active |
| [DL-154](#dl-154) | 2026-08-20 | **Dose-size tune + first-cycle calibration data.** The first autonomous cycle (DL-151) gave a clean 12-hour draw-down curve: auto-trigger fired at ~03:00 (soil <20%), then a 150 mL dose equilibrated **slowly over ~12h to a ~70% plateau** — well past the 40% target (at the +3h SETTLE_MIN mark it was only ~40%, still climbing; validates why plateau-detection, not a fixed wait, gates supplements). So 150 mL overshoots. Reduced `DOSE1_ML` 150→100 and `SUPPLEMENT_ML` 100→50 for a finer approach to 40%. Caveat: one cycle; the mL→% relation will shift as the plant grows and consumes more — this is a step, not a final calibration. The accumulating descent cycles are the dataset for a future consumption model (regression/ML). Requires a live reflash + re-arm; data on the Pi is unaffected. Constants coherent (both ≤ MAX_DOSE 150; SESSION_CAP 600 > DOSE1 so supplements stay enabled) | Active |
| [DL-155](#dl-155) | 2026-08-20 | **P2-13 step 3/N** — alerter host-tests. Added 15 tests for `alerter.py`'s query helpers, covering the exact logic we'd had bugs in: `_soil_age_s` board-liveness (DL-139), `_latest_lux`/`_soil_pct`, and the `_reboots_24h`/`_dev_reboots_24h` armed-vs-maintenance reboot classification (DL-138), plus `_presence`. Runs against synthetic in-memory SQLite; `alerter.py` imports clean on host (stdlib only). Mutation-checked: making `_reboots_24h` count dev flashes (the original DL-138 bug) correctly fails a test. Suite now 24/24. Added `hub/04-listener` to the test path | Active |
| [DL-156](#dl-156) | 2026-08-20 | **P2-13 step 4/N — Direction A complete.** Added test modules for the two remaining stdlib-only hub modules with real pure logic: `test_photoperiod.py` (14 tests for `desired_on` — normal window + the subtle overnight-midnight-wrap branch + full-day coverage) and `test_plantctl.py` (14 tests for `_soil_pct` raw→% clamping on the DL-121 2585/1700 anchors, `_age_s` two-format parsing, `_fmt_age` bucket boundaries). Both mutation-checked (break the overnight-wrap → 5 fail; remove the %-clamp → 2 fail). Suite now **52/52**. `shelly_monitor` left untested (its surface is just poll/record I/O wrappers). Hub-side stdlib logic coverage is now complete; further coverage (listener/dashboard) needs paho/streamlit/pandas dev-deps in CI — a separate step. Firmware logic tests (Direction B) remain the higher-value future frontier | Active |
| [DL-157](#dl-157) | 2026-08-20 | **P1-8 housekeeping** — post-port doc cleanup. (1) Deprecation banner on the harness README (`firmware/bottom-water-calibration/`): its watering loop graduated into production `integrated/` (P1-8, validated DL-149, armed DL-151); marked superseded, do-not-flash-to-plant (reads no I²C). (2) Fixed the now-untrue `listener.py` comments that said `maintenance`/`session_ml` were 'harness only, absent for integrated' — DL-148 made integrated report them too. Doc/comment-only; listener compiles, 52 tests green | Active |
| [DL-158](#dl-158) | 2026-08-20 | **OLED daily-row refresh** (last P1-8 small bit). The OLED row 6 showed a dead 'Daily: 0/Ns' pump-budget line left from the retired daily-limit model; replaced with the live 'Session: <ml>mL/<n>d' — the current/last watering session's delivered volume + dose count, the data the new FSM actually produces. Added `fsm_session_ml()`/`fsm_dose_count()` accessors (retired the dead `fsm_daily_pump_ms()`), updated `oled_render` signature + body + the main.cpp call site, and finally removed the now-fully-dead `MAX_DAILY_PUMP_ML` (completing the DL-150 cleanup). 5 files, signatures consistent, braces balanced. **Needs a reflash** to take effect on the display | Active |
| [DL-159](#dl-159) | 2026-08-20 | **P2-13 Direction B step 1/3** — extract pure watering logic. Added `firmware/integrated/src/water_logic.h`: the DL-142 dosing decisions as free functions of plain values (no Arduino/hardware/globals/side-effects) — `is_soil_stale`, `should_trigger`, `target_reached`, `is_plateau`, `clamp_dose`, `evaluate_decision`. Proven host-compilable (g++ -std=c++11 -Wall -Wextra, Arduino-free). **Additive/behavior-neutral**: no .cpp includes it yet, firmware byte-identical. Stage 2 wires fsm.cpp to call these (identical behavior, reflash); stage 3 adds the host C++ test harness + CI. This is the highest-value test gap — the pump-path decision logic, currently only bench-validated | Active |
| [DL-160](#dl-160) | 2026-08-20 | **P2-13 Direction B step 2/3** — host C++ tests for the watering logic + CI. Added `tests/firmware/test_water_logic.cpp` (31 assertions, no gtest — a tiny runner so CI needs only g++) covering every `water_logic.h` function: freshness, trigger (incl. maintenance/stale gates + boundary), target, plateau (window + slope + up/down drift), dose clamping (cap vs budget vs zero), and all 5 `evaluate_decision` outcomes. Mutation-checked: flipping the trigger `<=`→`<` fails the boundary check with exit 1. Added a `firmware-logic` CI job (compiles + runs it) alongside `pytest`. Now the pump-path DECISION logic has automated coverage. Step 3/3 (wire fsm.cpp to call these, reflash) remains | Active |
| [DL-161](#dl-161) | 2026-08-20 | **P2-13 Direction B step 3/3 — wire fsm.cpp to the tested logic.** Replaced all inline watering-decision math in `fsm.cpp` with calls to the `water_logic::` functions covered by DL-160's tests: `is_soil_stale`, `should_trigger`, `target_reached` (×2), `is_plateau`, `clamp_dose`, `evaluate_decision`. **Behavior-identical relocate** — each site verified equivalent (incl. begin_dose's capped-vs-silent-return split, plateau re-arm, uint32 rollover cast); no inline decision math remains. Now **the tested code is the running code** — closing the drift gap. C++ tests still 31/31 green (water_logic.h untouched). **Pump-path change → needs reflash + bench spot-check** (trigger/dose/evaluate unchanged). Closes Direction B | Active |
| [DL-162](#dl-162) | 2026-08-20 | **Dashboard maintenance toggle — fixed for integrated firmware.** The controls page already had an arm/maintenance button (DL-095) but it derived state from `_fsm['state'] == 'maintenance'` — wrong under the integrated firmware, which keeps state `monitor` while the maintenance *flag* is on. Rewired it to `latest_maintenance()` (the authoritative `maintenance` metric, which integrated now publishes per DL-148 and the listener stores), with a clear armed/paused indicator and correct toggle direction; added fault-state and not-yet-reported guards. Fixed the stale `latest_maintenance()` docstring ('integrated doesn't publish it' — now untrue). Button publishes `off`/`on` to `plant/cmd/maintenance` (same path as the CLI re-arm and the MANUAL long-press). Both files py_compile; needs dashboard restart to deploy | Active |
| [DL-163](#dl-163) | 2026-08-20 | **Audit fix F1 — `stop_session()` never set `last_reason`.** Confirmed against HEAD: `stop_session()` called `publish_state_now()` without assigning `last_reason`, so it shipped the stale prior reason (normally `""`) — while `finish_done()` 12 lines up does it correctly. Effect: the three watering-failure outcomes (`capped: target not reached`, `failed: not absorbing`, `reservoir empty`) — all real keys in `_WATERING_ALERTS` — halted the pump but sent **NO phone alert**. Fix: `last_reason = reason;` before publish (one line, matches finish_done). Introduced in the DL-147 port; found by the post-P1-8 audits (Claude Code F1). **Pump-path change → needs reflash + verify each outcome publishes its reason.** First of the audit-remediation series | Active |
| [DL-164](#dl-164) | 2026-08-20 | **Audit fix #2 — hard-ceiling cutoff lost dose accounting + persistence.** Confirmed at HEAD: the P0-2 pump ceiling set `state=ST_STOPPED` at tick top, but `prev_state` wasn't assigned until later (mid-tick) — so it captured the ALREADY-changed STOPPED, not the entry DOSING. Result when the 165s ceiling fires mid-dose: pump stops (good) BUT (a) `session_ml += dose_delivered_ml()` never runs (`prev_state==ST_DOSING` false) so ~165s of water goes uncounted, and (b) the STOPPED transition isn't NVS-persisted or published (`state!=prev_state` false) — leaving NVS `dosing=true` and telemetry stale, mis-triggering P0-1 recovery on reboot. Fix: capture `prev_state = state` as the FIRST line of `fsm_tick`, before the ceiling; removed the redundant mid-tick assignment. Verified no `prev_state` reads occur between the two positions, so only the ceiling case changes (the bug). From ChatGPT audit #2. **Pump path → batched reflash.** 31 C++ tests green | Active |
| [DL-165](#dl-165) | 2026-08-20 | **Audit fix #5 — ACK no longer bypasses the plateau/settle gate (Option A).** In production the ACK button could force-advance dosing: an ACK during `ST_SETTLE` called `evaluate()` immediately, skipping the 3h min-settle AND plateau wait (if early rise ≥7% but <40%, it could authorize a supplement before the probe caught up — bypassing the whole safety basis of bottom watering); ACK in `ST_GRACE` similarly force-ended the recovery wait. A harness-era bench accelerator ported verbatim. Removed both force-advance branches — settle now always runs min-time→plateau, grace runs its full timeout. ACK's four legitimate fault-clears (leak/sensor/stopped/recovery_hold) untouched. From ChatGPT audit #5; chose Option A (ACK only clears faults) over gating behind maintenance. **Pump path → batched reflash** (DL-163/164/165 together). 31 C++ tests green | Active |
| [DL-166](#dl-166) | 2026-08-20 | **Audit fixes F3 + F6 (hub, no reflash)** — two more harness-era stale-value bugs, same class as DL-162. **F3:** dashboard `_FAULT_STATES` was hardcoded `{leak_fault, stopped, watering_fault}` — missing integrated's `sensor_fault`/`recovery_hold` (so the arm button was offered during those latched faults) and carrying the dead `watering_fault`. Now derived from `STATE_DISPLAY`'s `fault` tier so the two can't drift. **F6:** `plantctl` `TRIGGER_PCT` defaulted to 30 vs firmware's 20 — cried wolf across the normal 20-40% band; set to 20. Both py_compile; deploy = scp + dashboard restart (plantctl picks up on next run) | Active |
| [DL-167](#dl-167) | 2026-08-20 | **Audit fixes F2 + F5 (alerter, no reflash)** — restore missing fault alerts + fix leak-disconnect copy. **F2:** three P0 fail-safes fired the pump-off latch but sent NO push. Added `sensor_fault` + `recovery_hold` to state-keyed `FAULT_ALERTS` (dropped dead `watering_fault`); added `"pump max-runtime exceeded"` to reason-keyed `_WATERING_ALERTS`. **F5:** `leak_fault` state alert said "Water detected" for BOTH a real leak and a disconnected sensor (opposite responses). Since `reason` isn't persisted (only flows event-driven via `on_watering_state`), added a distinct `"leak sensor disconnected"` reason alert (check-the-connector copy) and made the reason-blind polled `leak_fault` state alert neutral ("leak or disconnect — check sensor and tray"). Every P0 fail-safe now alerts; leak vs disconnect distinguished. py_compile + 15 alerter tests green; deploy = scp alerter.py + restart plant-listener | Active |
| [DL-168](#dl-168) | 2026-08-20 | **Audit fix F4 (dashboard, no reflash)** — removed the dead/lying dose buttons. The controls page's Start/Abort buttons published to `plant/cmd/dose`, which the integrated (production) firmware doesn't subscribe to — so `send_dose_cmd` returned True and the UI reported "the pump will stop and the session will end" while nothing happened: a dangerous false safety affordance during an emergency. Replaced both with an honest note (remote dose/abort not yet available; use the maintenance toggle to pause remotely, or MANUAL at the plant to dose); dropped the now-unused `send_dose_cmd` import (helper kept in dash_common for the planned real implementation). This is the interim fix; **Option 2 — actually implementing remote dose/abort in the firmware — is the follow-up feature.** py_compile OK; deploy = scp controls.py + dashboard restart | Active |
| [DL-169](#dl-169) | 2026-08-20 | **Option 2a — remote abort (firmware).** Integrated now subscribes to `plant/cmd/dose` and handles payload `"abort"` → `fsm_request_abort()`, a latching one-shot ORed into the same `req_abort` path as the physical STOP button (→ pump off, `stopped`, reason "abort"). Mirrors the `cmd/maintenance` request pattern exactly. **Safe by construction: can only STOP a session, never start one** — `"start"` is explicitly ignored for now (remote start is the riskier, later half). Added `fsm_request_abort()` (fsm.h/.cpp), `MQTT_TOPIC_CMD_DOSE` (config.h), and the handler+subscribe (net_mqtt.cpp). Braces balanced, 31 C++ tests green. **Needs reflash + verify remote abort stops an active dose.** Dashboard Abort button restored in a follow-up once verified | Active |
| [DL-170](#dl-170) | 2026-08-20 | **Option 2a — restore truthful dashboard Abort button.** With remote abort verified on hardware (DL-169), restored a real Abort button on the controls page — now honest, since the firmware actually stops the session. Shown **only while a session is active** (`dosing`/`settle`/`grace`) so it never implies control when there's nothing to stop; otherwise an honest caption. Publishes `abort` to `plant/cmd/dose` via `send_dose_cmd`. Remote **start** still NOT offered (deferred riskier half — dose via MANUAL at the plant). Fixed the stale `send_dose_cmd` docstring. Closes the F4 loop properly (interim removal DL-168 → real capability DL-169 → truthful UI DL-170). py_compile OK; deploy = scp controls.py + dash_common.py + dashboard restart | Active |
| [DL-171](#dl-171) | 2026-08-20 | **Audit fix F15 — alert-contract test** (the durable guard against F1/F2/F5). New `tests/test_alert_contract.py` (7 tests) parses the actual state/reason strings out of `fsm.cpp` and asserts them against the alerter's two dicts: every fault STATE has a `FAULT_ALERTS` entry; every stop/fault REASON is in `_WATERING_ALERTS`, covered by its state alert, or on an explicit intentional-silence allowlist (`abort`/`maintenance`/`recovery cleared`/`target reached`/`soil sensor stale`); no dead alert keys the firmware never emits; plus explicit P0 guards + the F5 leak/disconnect distinction. Parses firmware directly so it tracks reality, not a hand-copy. Mutation-verified: re-removing `sensor_fault` or the pump-max-runtime reason fails it. Suite now 59 Python + 31 C++. Would have caught all three of F1/F2/F5 | Active |
| [DL-172](#dl-172) | 2026-08-20 | **Audit fix F11 — store moist_pct (the FSM decision variable).** The firmware publishes `moist_pct` (the smoothed EMA the watering logic actually acts on) in the state payload (DL-148), but the listener parsed every other field and silently dropped it — so the exact variable that drives dosing decisions was never persisted, unrecoverable for the future consumption model. Now stored in `system_status` as metric `moist_ema` (distinct from the raw `soil_raw`/`moisture` in sensor_readings — this is what the FSM *believed*, not the instantaneous probe), skipping the firmware's `-1` no-reading sentinel. listener.py py_compiles; hub-only, deploy = scp + restart plant-listener. Follow-up: a `listener.route_message` test (audit F15) needs paho in CI (requirements-dev.txt) — deferred | Active |
| [DL-173](#dl-173) | 2026-08-20 | **Audit fix F7 — lux carve-out no longer masks a dead BH1750.** The DL-137/139 board-liveness gate treated "board alive (soil fresh) but no lux" as benign — correct for the harness (no I2C, never any lux) but wrong for integrated, which reads lux: a died/disconnected BH1750 during daytime went completely unreported. Fix: added `_lux_ever_seen()` and split the carve-out — if the board is up, lux is absent 30+ min during lit hours, AND lux was ever recorded (lux-capable firmware), alert "Light sensor not reporting" (dead/disconnected BH1750); a board that never reported lux (true harness) stays silent as before. Added recovery notification + `lux_dead_since`/`lux_dead_alerted` trackers. +3 tests for `_lux_ever_seen` (mutation-verified). Same harness-era-assumption class as DL-162/172; hub-only, deploy = scp + restart plant-listener | Active |
| [DL-174](#dl-174) | 2026-08-20 | **Audit fix #1 — network-independent pump safety (`fsm_safety_tick`).** The P0-2 hard pump ceiling lived inside `fsm_tick`, which `loop()` calls AFTER `mqtt_tick` — so a blocking PubSubClient reconnect (socket timeout) could delay cutting a runaway pump. Split the physical half into `fsm_safety_tick()` called FIRST in `loop()`, before wifi/mqtt: it only checks the ceiling and `pump_off()`s + latches a flag. `fsm_tick` (later, same loop) observes the flag and does the state/accounting/NVS bookkeeping — so the DL-164 accounting fix is preserved AND the pump-off can never be gated behind a network call. Real severity was bounded (~2s worst-case overrun on a 165s ceiling) but the principle — safety never blocked by I/O — is now enforced structurally. 3 files; braces balanced, 31 C++ tests green. **Pump path → reflash + verify safe boot/arm** | Active |
| [DL-175](#dl-175) | 2026-08-20 | **Audit fix F9 — remove fabricated daily-mL fallback.** Both `alerter._daily_ml` and dashboard `daily_ml_delivered` summed session_ml positive deltas over 24h (correct — integrated publishes session_ml, DL-148), but fell back to reading `fsm_state.value` as `daily_pump_ms/1000` when no session data. `daily_pump_ms` was retired with the daily-limit model (DL-150/158) and integrated no longer sends it, so `fsm_state.value` is null and the fallback computed a meaningless "mL" number (dividing null/pump-ms by 1000). Removed the fallback from both; the session_ml-delta sum is now the sole, correct source (returns 0 when no session data). The misleading `daily_pump_ms` dict key in `latest_fsm_state` is now read only by F8's dead watering-page overlay — cleaned up together with F8. Both py_compile; 62 tests green; hub-only deploy | Active |
| [DL-176](#dl-176) | 2026-08-20 | **Audit fix F8 — revive the watering-page episode overlay.** `watering_episodes` keyed off retired states (`watering`/`manual`) and computed volume from the retired `daily_pump_ms` delta — so under integrated it detected zero episodes and the soil chart never shaded a watering bout. Rewrote it to derive episodes from integrated data: an episode is a contiguous span in an active state (`dosing`/`settle`/`grace`), and delivered volume is the **peak `session_ml`** reached during the span (real data, DL-148/172). Also retired the now-unread misleading `daily_pump_ms` key from `latest_fsm_state` (→ `value`), completing the F9 coupling. Trigger labeled 'Auto' (integrated state history doesn't distinguish manual). py_compile OK, 62+31 tests green; dashboard-only deploy | Active |
| [DL-177](#dl-177) | 2026-08-20 | **Audit fixes F12 + F13 — query correctness across the hub.** **F12 (same-second tie ordering):** `ts` is 1-second-resolution text, so `ORDER BY ts DESC LIMIT 1` picks an arbitrary row among same-second ties instead of the newest. Converted all latest-row queries to `ORDER BY id DESC` (unique monotonic rowid): plantctl `_latest` helper + 4 inline queries, and the dash_common camera-readings query. **F13 (missing device predicates):** EAV queries that filtered only on sensor/metric could mix devices if a name ever overlapped. Pinned each to its verified device (sensors publish on per-sensor topics → lux=`bh1750`, moisture/soil=`soil`, air=`bme280`): plantctl pump-on query (+`device='wrover'`), alerter `_latest_lux`/`_lux_ever_seen` (+`device='bh1750'`), alerter external-water pump-count (+`device='wrover'`), alerter `_soil_avg` (+`device='soil'`). Updated 3 F7 lux tests to the bh1750 device. 62 Python + 31 C++ green; hub-only deploy | Active |
| [DL-178](#dl-178) | 2026-08-20 | **Audit fix F14 — stale-comment sweep** (documentation only, zero behavior change). Removed post-P1-8 comments that now contradict the code: alerter + listener both claimed "the integrated firmware sends no reason, so only the harness triggers these" / "no-op for integrated" — false since the port (integrated publishes reasons; F1/DL-163 restored the stop ones and the alerts are load-bearing). Fixed the `DOSE_CMD_TOPIC` comment ("harness start|abort" → integrated handles abort, start deferred, DL-169). Clarified the plantctl lux-stale comment (integrated DOES read lux, so sustained stale lux can mean a dead BH1750 per DL-173 — plantctl reports INFO as a point-in-time check). Left accurate historical notes intact. Verified diff is comments-only; 62+31 tests green | Active |
| [DL-179](#dl-179) | 2026-08-20 | **Audit fix #6 — last rollover-unsafe timer.** Inventory of fsm.cpp time comparisons found all timers already use the rollover-safe `(uint32_t)(now - last_ms) >= interval` form EXCEPT one: the periodic state-publish used `if (now >= state_pub_next_ms)` — an absolute deadline that misfires once every ~49.7 days when `millis()` wraps (would spuriously publish then stop republishing until the next wrap). Converted to elapsed-since form (`state_pub_next_ms` → `state_pub_last_ms`), mirroring the existing `blink_last_ms` pattern. Telemetry-only timer (not pump-path), low risk. Braces balanced, 31 C++ tests green. **Batches with #3 for one final firmware reflash** | Active |
| [DL-180](#dl-180) | 2026-08-20 | **Audit fix #3 — reboot-safe dose reservation (Option A: reserve-then-reconcile).** Before, `begin_dose` saved `session_ml` to NVS *before* the dose but the delivered volume was only added *after* the dose completed — so a reboot mid-dose lost up to one dose's water from the session total, letting the 600mL `SESSION_CAP_ML` be under-budgeted on resume. Fix: `begin_dose` now RESERVES the full intended dose into `session_ml` and persists it to NVS before the pump starts; when leaving DOSING the accounting RECONCILES down to actually-delivered (returns the unused remainder on abort/fault/short dose). A clean dose nets ~0 correction; a mid-dose reboot never reaches the reconcile, so the reserved (conservative) count stands — the cap can only be over-, never under-counted. clamp_dose still runs pre-reserve (no double-count). Braces balanced, 31 C++ tests green. **Last substantive firmware item; reflash batches DL-179+DL-180 (and DL-174 if not yet flashed)** | Active |
| [DL-181](#dl-181) | 2026-08-20 | **CI dev-deps + listener.route_message tests** (closes the last audit test-infra gap, F15's other half). Added `requirements-dev.txt` (pytest + paho-mqtt) and switched the CI pytest job to install from it — previously CI installed only pytest, so any test importing `listener.py` (which imports `paho.mqtt.client` at module top) couldn't run. New `tests/test_listener.py` (10 tests) drives `route_message` against the real `schema.sql` on an in-memory DB (no hardware/network — alerter no-ops without NTFY_TOPIC): sensor fan-out + per-device storage, non-JSON rejection, null-field skipping, and the state-message fields the audits touched — **F11 moist_ema stored + -1 sentinel skipped**, session_ml/dose_count, maintenance, pump. Mutation-verified (forcing the moist_ema guard false / breaking fan-out fails the right tests). Suite now 72 Python + 31 C++ | Active |
| [DL-182](#dl-182) | 2026-08-20 | **Option 2b — remote start (firmware).** Integrated now handles `plant/cmd/dose` payload `"start"` → `fsm_request_start()`, a latching one-shot ORed into the existing `req_start` signal (same path as the MANUAL short-press) — so it inherits every gate: acts only in `ST_MONITOR`, rejected on stale soil, blocked by leak/abort/reservoir safety (which override before the switch), dose clamped by the session cap. **Unlike the MANUAL button, remote start RESPECTS maintenance** — the one-shot is always consumed but only fires when armed (`!maintenance`); in maintenance it logs "ignored — arm first" and does nothing, so an unattended command can't override a deliberate pause (the agreed conservative design). Triggers the normal plateau-gated session (`start_session`, DOSE1_ML→supplements); sessions log "remote" vs "button". Added `fsm_request_start()` (fsm.h/.cpp), the cmd/dose start branch (net_mqtt.cpp). Braces balanced, 31 C++ tests green. **Reflash + verify: remote start doses when armed, is ignored in maintenance. Dashboard Start button is the DL-183 follow-up** | Active |
| [DL-183](#dl-183) | 2026-08-20 | **Option 2b UI — dashboard Start button (remote-control feature complete).** With remote start verified on hardware (DL-182), added a truthful "Start watering session" button to the controls page, shown ONLY when armed + `monitor` (idle, ready) — exactly the state the firmware honours. Rewrote the session-control area to map every FSM state to one truthful control: active session→Abort, armed+monitor→Start, maintenance→"arm first" caption, fault→"clear fault" caption, else neutral caption. Simulated all state×maintenance combos for exclusivity/coverage. Publishes `start` to `plant/cmd/dose` via `send_dose_cmd`. Completes the remote-control arc: DL-168 (removed lying buttons)→169/170 (abort)→182/183 (start). py_compile OK; dashboard-only deploy | Active |
| [DL-184](#dl-184) | 2026-08-20 | **Pin CI test deps for reproducible builds** (P2 hygiene). `requirements-dev.txt` used `>=` ranges, so a future `pip install` could pull a newer pytest/paho whose behaviour differs from what the suite was validated against. Pinned to the exact known-good versions (`pytest==9.1.1`, `paho-mqtt==2.1.0`) — bumps become deliberate + re-tested rather than silent drift. CI GitHub Actions (checkout@v4, setup-python@v5, python 3.12) were already appropriately pinned. Verified install resolves + 72 tests pass under the pins | Active |
| [DL-185](#dl-185) | 2026-08-20 | **SECURITY.md — threat model + deliberate hardening deferrals.** Documented the security model rather than adding controls for their own sake: single-operator, single-plant, nothing internet-exposed, remote access only via a private Tailscale tailnet limited to the operator's own devices; authenticated MQTT (no anon), git-ignored secrets, on-device EnvironmentFile creds. Explicitly records MQTT per-topic ACLs and camera-node auth as **deliberately deferred** — they defend against a broker-reachable-but-limited party, which the network model doesn't have (anyone who can reach the broker is already the operator) — with the exact revisit conditions and intended role model for if the deployment ever broadens. Notes the real watering safety lives in firmware fail-safes, not the network layer. Linked from the README roadmap. Closes the P2 'security hardening' item as a reasoned decision, not a checkbox | Active |
| [DL-186](#dl-186) | 2026-08-20 | **Audit R1 — remote abort no longer strands the system from idle.** DL-169 ORed remote abort into the *unconditional* `req_abort` path (same as the physical STOP). Fine for STOP (operator present at the ACK button), but dangerous for remote: the dashboard's 30s-refresh Abort button can linger ~30s after a session ends, so a click from `ST_MONITOR` latched `ST_STOPPED` — which clears ONLY via physical ACK, killing auto-watering until someone's at the bench (breaks the unattended premise). A regression introduced by DL-169, caught by the post-remote-control audit. Fix: gate `remote_abort` on the existing `active` predicate (`dosing`/`settle`/`grace`) — from idle it's consumed but ignored (logs "no active session"), no STOPPED latch. **Physical STOP stays unconditional** (emergency stop); no remote ACK added (keeping ACK physical is a deliberate safety property). Braces balanced, 31 C++ tests green. **Firmware → batches reflash with any further firmware fixes** | Active |
| [DL-187](#dl-187) | 2026-08-20 | **Audit F10 — plantctl online/offline now agrees with the rest of the hub.** Two real bugs in `_check_wrover`: (1) it aged the newest `status='online'` row and ignored whether a newer `offline` row superseded it — so `plantctl health` could print ✓online while the watchdog/dashboard/alerter said offline; (2) its 300s staleness threshold disagreed with the listener watchdog's 90s. Fix mirrors `alerter._presence`: read the LATEST presence row (`metric IS NULL`, online|offline) and treat `offline` as down; otherwise age the freshest telemetry from ANY wrover signal (sensors ~2s / state 30s — the same 'any publish' liveness the watchdog uses) against a new `WROVER_SILENCE_S=120` aligned with the watchdog's 90s + margin. Also removed the dead `row = _latest(...)` assignment (F10-minor, plantctl:145). py_compile + 72 tests green; `_check_wrover` is a console-print fn (no direct test, consistent with existing design — helpers it uses are tested). Hub-only, no reflash | Active |
| [DL-188](#dl-188) | 2026-08-20 | **Audit follow-up — drop the retention-bound `_lux_ever_seen` guard (F7 hardening).** The DL-173 guard distinguished a lux-less calibration harness (stay quiet) from a lux-capable board whose BH1750 died (alert), by checking whether lux had EVER been recorded. But it queried only `sensor_readings`, which is pruned at 30 days — so a BH1750 dead longer than 30 days aged out its last lux row, `_lux_ever_seen` flipped to False, and F7's mask silently returned (a dead sensor stopped alerting). Fix (Option 2, chosen over adding a durable marker table): remove the guard entirely. The harness is retired (DL-157, do-not-flash) so the only board is the lux-capable integrated firmware, and a BH1750 that never worked is itself a real fault worth surfacing — so F7 now alerts whenever the board is alive (fresh soil) + no lux for 30 min during lit hours, with no history dependency and no retention hole. Removed the helper + its 3 tests; updated the branch comment. py_compile + 69 Python + 31 C++ green. Hub-only, no reflash. (A future genuinely lux-less node would be re-gated then — harnesses remain buildable anytime) | Active |
| [DL-189](#dl-189) | 2026-08-20 | **Post-audit cleanup sweep** (hub + docs; the audit's minor tier). (1) **Retained-message guard:** the dashboard's `send_maintenance_cmd`/`send_dose_cmd` relied on paho's default `retain=False`; made it explicit + commented, so a command can never be accidentally retained (which would replay to the WROVER on every reconnect, re-dosing/re-toggling). (2) **Stale comments from DL-182/183:** `DOSE_CMD_TOPIC` comment and `send_dose_cmd` docstring both said `"start" deferred/not handled` — false since DL-182; corrected. (3) **listener state-payload:** comment claimed the WROVER publishes `daily_pump_ms` (it doesn't since the P1-8 port); removed the permanently-None `daily = data.get(...)` read and now write the `fsm_state` row's numeric value as explicit `None` (behaviour-preserving — it was always NULL via `daily`), with an accurate comment. (4) **DL-186 validation record** added from the 2026-08-22 hardware test. py_compile + 69 Python + 31 C++ green; hub deploy (dashboard + listener) | Active |
| [DL-190](#dl-190) | 2026-08-20 | **README currency pass** — the README still described the pre-P1-8-port world (bottom-watering as a separate prototype harness, watering "rework in progress"). Updated to reflect reality: status badge "watering rework in progress" → "autonomous watering live"; status intro reframed (rework done, volume-metered loop ported to production + hardware-validated + remote control); Phase 5 🚧→✅ Complete; "Next" row now Vision + adaptive lighting (security hardening moved to documented-in-SECURITY.md); the "Autonomous watering" bullet rewritten from "paused pending rework/prototype" to the production bottom-watering FSM (volume-metered, reboot-safe, remote-controllable), with an honest note that auto-triggering is implemented+unit-tested and the loop has run end-to-end on hardware; repo-layout note that the calibration harness is retired (DL-157); roadmap's bottom-watering item reframed to remaining refinement (consumption model); and stale "daily-limit" → per-session volume cap. Docs only; no test/behavior change | Active |
| [DL-191](#dl-191) | 2026-08-20 | **Commit the supervised float-divider bench sketch (`16-float-divider`) + record the float-sensing decision.** An untracked, complete PlatformIO diagnostic was sitting in the working tree: it characterizes a 3-state supervised float divider (empty ~0 / water ~2048 / wire-cut ~4095 on GPIO35) — testing whether to give the float the disconnect-detection the leak sensor got under P0-5 (DL-140). **Decision recorded:** production kept the simpler 2-state digital float (GPIO27, INPUT_PULLUP, closed=empty); the supervised-disconnect pattern was retained only for the leak sensor (where a disconnected sensor is the more dangerous failure), while a disconnected float is caught in practice by the watering watchdog (no moisture rise → watering_fault). Committed per the test-sketches convention (all 01–16 are tracked with READMEs) as bench evidence of a measured-and-set-aside alternative. Fixed the stale `platformio.ini` pin comment (said GPIO32; code uses GPIO35, since 32 is BTN_ABORT); added a README; bumped the repo-layout sketch range 01–14→01–16. Numbering confirmed contiguous (15 = i2c-scanner). No build/test/behavior change | Active |
| [DL-192](#dl-192) | 2026-08-20 | **Fix the stale `fsm.h` states-list comment** (the last known stale comment; the DL-190 follow-up). The header's docstring still listed the *original* top-water states from DL-046 — `monitoring, watering, manual, daily_limit, watering_fault` — none of which exist after the P1-8 port, and called the pump `(stubbed)`. Rewrote it to the actual 10 states (`monitor, dosing, settle, grace, reservoir_empty, recovery_hold, sensor_fault, leak_fault, stopped, maintenance`), verified against the enum + published names, and updated the safety/recoverable-block/maintenance notes (incl. remote toggle DL-182) and the pump ('stubbed' -> real). **Re-examined `fsm.cpp:15` (the other flagged comment) and left it: it correctly describes the old states as what the port REPLACED — accurate history, not staleness.** Comment-only header change: byte-identical binary, no reflash needed. Braces balanced | Active |
| [DL-193](#dl-193) | 2026-08-20 | **Docs polish sweep** (portfolio pass; docs only, no code/behavior). Ran a deep scan of the portfolio-facing prose for LLM-slop tells, typos, and inconsistencies. Findings were reassuring: zero filler words (comprehensive/robust/seamless/leverage/delve/etc.) across README, SECURITY.md, ai-use.md, and the sketch READMEs; no typos or doubled words; the README em-dashes are overwhelmingly the legitimate `Term — definition` bullet pattern, not a tic. Fixes applied: standardized `grow light` → `grow-light` (chosen house style; README ×3 + xiao-cam sketch README ×1), hyphenated one `bottom watering` → `bottom-watering`, and tightened one convoluted device-presence sentence (nested em-dash aside → cleaner parenthetical). **Deliberately NOT done:** the decision log's ~1,436 em-dashes were left untouched — bulk replacement would inject grammatical errors into the append-only permanent record for near-zero benefit; agreed path is to leave history and lighten future entries. Also left `WiFi` (self-consistent) and well-structured dense prose (over-editing sands off voice) | Active |
| [DL-194](#dl-194) | 2026-08-23 | **Fix camera-page crash — regression from DL-177.** The dashboard camera panel threw `sqlite3.OperationalError: no such column: id` on `latest_camera()`. Cause: DL-177's F12 id-ordering fix changed the `camera_readings` query to `ORDER BY id DESC`, but unlike `sensor_readings`/`system_status` (both `id INTEGER PRIMARY KEY AUTOINCREMENT`), `camera_readings` has no `id` column — its PK is `ts TEXT PRIMARY KEY`. Reverted that one query to `ORDER BY ts DESC`, which is correct AND tie-safe here since `ts` is the unique primary key (the same-second-tie concern F12 addressed can't occur). Audited all other `ORDER BY id` queries: every one targets an id-bearing table, so this was the only broken query. py_compile + 69 Python + 31 C++ green. Hub-only (dashboard); remote scp + restart — no lab visit needed | Active |
| [DL-195](#dl-195) | 2026-08-23 | **Regression test for the camera query (closes the gap that let DL-194 ship).** The camera-page crash reached production because `latest_camera()`'s query had zero test coverage and `camera_readings`' schema (PK `ts`, no `id`) differs from the EAV tables. Added `tests/test_dashboard.py` (4 tests) that run the camera SELECT against the real `schema.sql` on an in-memory DB: query executes against the actual schema (the DL-194 guard — a stale column raises here), newest-by-ts ordering, None-when-empty, and the five-column shape. To avoid dragging streamlit/pandas/PIL into CI just to test one SQL string, the test **extracts the query from `dash_common.py` source at runtime** rather than importing the module — keeps CI lean and guarantees the test tracks the real query (can't drift). Mutation-verified: re-introducing `ORDER BY id` fails all 4 with the exact production error. Added `hub/06-dashboard` to conftest paths. Suite 73 Python + 31 C++ green; no new CI deps; test-only, no deploy | Active |
| [DL-196](#dl-196) | 2026-08-24 | **Vision phase, Piece 1 — camera node accepts a Pi-triggered capture over MQTT.** First slice of the top-down-camera rework: the plan is 5 grow-light-OFF measurement windows/day (glare-free, feed the calibrated metric) + a 30-min lit time-lapse (visual record only), all Pi-orchestrated. Only the Pi knows the wall clock and owns the grow-light, so capture becomes Pi-triggered (single authority, no cross-clock drift). Added MQTT to the camera node (it was WiFi+HTTP only): connects to the broker as client `camera`, retained presence on `plant/status/camera` + Last-Will, subscribes to `plant/cmd/capture`. Payload is the capture CONTEXT ("dark"/"lit"); the callback only latches a one-shot + context (no blocking capture inside the MQTT callback — mirrors the WROVER remote-start/abort pattern), and the loop does the capture+POST, echoing the context as the `X-Capture-Context` HTTP header for the receiver to tag (Piece 2). Self-timer kept as a 2h resilience FALLBACK, tagged "fallback" so uncoordinated frames never pollute the calibrated metric (D2). Mirrors WROVER net_mqtt exactly; PubSubClient ^2.8. Braces/parens balanced, signatures consistent, include graph resolves. **Firmware — awaiting reflash of the XIAO; verify: `mosquitto_pub plant/cmd/capture -m dark` triggers a capture+POST** | Active |
| [DL-197](#dl-197) | 2026-08-24 | **Vision phase, Piece 2a — receiver tags each capture with its context.** The node now sends `X-Capture-Context` (DL-196); the Pi receiver reads it and stores it so downstream can keep only the grow-light-OFF `dark` frames for the calibrated metric. Added a `context TEXT` column to `camera_readings` via the existing idempotent `ALTER TABLE ADD COLUMN` migration (DL-079 pattern, auto-upgrades the live DB); `record()` and the POST handler carry it; absent header → `"unknown"` (never mistaken for calibration-grade `dark`); response + serial log echo it. All in-window captures are stored regardless of context (filtering to `dark` happens later at the metric step). Backward-compatible: every `camera_readings` query selects explicit columns (no `SELECT *`), so the DL-194 dashboard query and the DL-195 tests are unaffected. Updated `hub/09-camera/README.md` for the tagged POST. py_compile OK; 73 tests green. Deploy: scp receiver + restart plant-image-receiver (column auto-migrates) | Active |
| [DL-198](#dl-198) | 2026-08-24 | **Vision phase, Piece 2b — camera-node firmware doc-banner cleanup (comment-only, no reflash).** The DL-196 code change left the firmware's file banners describing the *old* self-timed model: `main.cpp`, `platformio.ini`, and `README.md` still said "on a timer," "cadence hourly," "node carries no clock," and "MQTT capture event / presence is a later slice" — all false since capture is now Pi-triggered over MQTT with a slow fallback. Rewrote the four banners to the current model (Pi-published `plant/cmd/capture` trigger, context tagging, self-timer as resilience fallback, presence over MQTT), preserving accurate context (DL refs, WiFi-non-fatal, Pi-side photoperiod gating) and the legitimately-still-future watchdog slice. Verified comment-only: the `.cpp`/`.ini` diffs contain zero non-comment lines → byte-identical binary, **no reflash**. 73 tests unaffected (no hub/python touched) | Active |
| [DL-199](#dl-199) | 2026-08-24 | **Vision phase, Piece 3 — photoperiod holds the grow-light OFF during dark capture windows.** For the top-down camera to measure the plant free of the close grow-light's specular glare, the light must be off at capture time. Taught the Pi grow-light enforcer about 5 short dark windows (centers 08:00/10:00/12:00/14:00/16:00, each center-2min..center+3min = 07:58-08:03 etc., matching the agreed schedule), read from shared config (single source of truth with the Piece-4 orchestrator, per D1). `desired_on(hour)` is UNCHANGED (all its tests still pass); added minute-precise `in_dark_window(now)` + `grow_light_should_be_on(now) = desired_on(hour) and not in_dark_window`. `main()` now uses the combined decision and logs a dark-hold distinctly from a real correction (so the journal doesn't read it as the plug misbehaving). Also clarified the receiver's `within_photoperiod` docstring: it stays hour-based and intentionally NO LONGER mirrors `desired_on` (a dark-window frame is daytime and must be STORED). 8 new mutation-verified tests; 81 Python + 31 C++ green. Deploy: scp photoperiod.py + receiver, restart services (enforcer picks up next timer tick) | Active |
| [DL-200](#dl-200) | 2026-08-26 | **Vision phase, Piece 4 — the capture orchestrator (ties it together).** New hub service `hub/13-capture-scheduler/`: a oneshot run every minute by a systemd timer that publishes `plant/cmd/capture` with the right context. `dark` at the 5 window centers (08:00/10:00/12:00/14:00/16:00, read from the SAME `DARK_WINDOW_CENTERS` env as the enforcer — no drift); `lit` every 30 min (:00/:30) through the lit day; nothing at night (the node's 2h fallback covers liveness). Pure trigger + single authority (D1): it NEVER sets the plug — before a `dark` capture it reads the plug state (read-only Shelly RPC) and only fires if the light is confirmed OFF, else skips-and-logs (a missed dark frame is harmless; a second plug-setter would not be). Dark center takes precedence over the :00 lit slot. `decide(now, centers)` is a pure, unit-tested core; plug-query + publish are the I/O around it. Publish mirrors the dashboard's `mqtt_publish.single(..., retain=False)` (a retained capture cmd would replay on reconnect). 8 new mutation-verified tests (89 Python + 31 C++). Deploy: scp script + install service/timer, enable timer | Active |
| [DL-201](#dl-201) | 2026-08-26 | **Fix DL-200 orchestrator crash — wrong Python interpreter (`ModuleNotFoundError: paho`).** The capture-scheduler service used `/usr/bin/python3` (system Python), copied from the photoperiod/retention service pattern — but those are stdlib-only, while the orchestrator imports `paho`, which lives in the project venv (`/home/basilpi/plant-hub/venv/`, same as the dashboard/listener). So the service failed every minute at import. Fix: point `ExecStart` at `/home/basilpi/plant-hub/venv/bin/python`. Documented the interpreter rule in the component README (stdlib-only → system python; imports paho → venv). Caught the night of deploy via journal check before it mattered (night = no captures anyway); had it gone unnoticed, tomorrow's dark/lit captures would never have fired. Deploy: re-copy service file, daemon-reload, restart timer | Active |
| [DL-202](#dl-202) | 2026-08-26 | **Add a 9pm end-of-day summary with the day's net soil change.** Complements the existing 9am heartbeat (alerter.py section 7) with an evening wrap-up at `EVENING_HOUR` (default 21), its own once-a-day gate (`last_evening_date`). Same core as the morning brief (soil, state, mL watered, reboots) but framed as end-of-day and adding **net soil change today** = soil now - soil at local midnight (`+N%`/`-N%`), so paired with the mL-watered it tells the day's water story (dried faster than watered, or the reverse). New helpers `_soil_at_day_start` (earliest moisture reading at/after local midnight; local->UTC conversion compared against indexed ts, sargable) and `_soil_net_change_today`. Evening notify uses a distinct title ("Evening plant summary") + moon tag. 6 new mutation-verified tests (sign + day-boundary + missing-endpoint); 95 Python + 31 C++ green. Deploy: scp alerter.py + restart plant-alerter | Active |
| [DL-203](#dl-203) | 2026-09-02 | **Raise the watering band 20-40% -> 60-80% (plant was chronically under-watered).** Two weeks of soil data showed the plant watered once (Aug 20 -> ~71%) then a linear ~2.5%/day dry-down for 13 straight days to 28% today, never re-triggering because it never hit the old 20% floor -- and physical signs (browning leaf edges, curled-but-green leaves, dried leaves) confirmed water stress. The plant drew down the Aug-20 ~71% healthily, so it tolerates/prefers the higher range. Changed `TRIGGER_PCT` 20->60 and `TARGET_PCT` 40->80 (config.h only; dose constants unchanged). At 28% the plant is well below the new 60% trigger, so it waters on the first cycle after flashing. **Watch the first cycle or two:** the only prior equilibration data (100mL -> ~70%) was at the old 40% target; the supplement loop will now chase 80%, and delayed wicking could overshoot -- confirm where it actually settles before tuning dose sizes. Firmware verified: only 2 thresholds + comments changed, braces balanced, 31 C++ checks pass. Awaiting reflash | Active |
| [DL-204](#dl-204) | 2026-09-03 | **Fix premature watering fault on drought recovery — `ABSORB_RISE_PCT` 7->2.** After DL-203 raised the band to 60/80, the first watering of the bone-dry plant (28% after 13 days) dosed 100mL, the probe rose only ~3% (28->30.7 EMA), and the old 7% "absorbed" bar misread that real absorption as a stall -> GRACE -> STOP_FAILED, so it faulted after a single dose instead of supplementing toward target. Root cause: the 7% threshold was over-fit to the normal moisture range; in very dry (or near-full) media the same dose moves the probe less. Confirmed by a later session in the normal range that rose >=7% and correctly supplemented to 80% in 2 doses (150mL) with no fault. Fix: lower `ABSORB_RISE_PCT` to 2% -- any real positive rise counts as absorption; only ~0% (dead pump/empty reservoir) still faults. Chosen for asymmetric cost: a false stall strands a thirsty plant, a false-absorbed just adds one capped 50mL supplement, so bias toward watering. C++ tests: added 6 cases at the production 2.0 threshold using the real numbers (3% dry-recovery -> SUPPLEMENT, 8% normal -> SUPPLEMENT, ~0.5% failure -> GRACE/STOP_FAILED, near-target -> DONE); mutation-verified (reverting to 7.0 fails the 3% case). 37 C++ checks + 95 Python green. Awaiting reflash | Active |
| [DL-205](#dl-205) | 2026-09-03 | **Fix "dark" captures coming back lit — stale camera frame buffer.** Every grow-light-OFF capture showed the light ON despite correct scheduling, a corrected clock, and the enforcer verifiably holding the light off (15:58 OFF -> 16:04 ON, capture at 16:00). An on-demand test settled it: light physically OFF (watched by eye, Shelly `was_on:true`->off), capture fired, image still lit -> the node was returning a **stale buffered frame** from before the light went off. Cause: `camera.cpp` used `grab_mode = CAMERA_GRAB_WHEN_EMPTY` with `fb_count=2`, so `esp_camera_fb_get()` handed back a queued pre-light-off frame; `camera_capture()` did a single grab with no flush. Fix: `grab_mode = CAMERA_GRAB_LATEST` + `camera_capture()` now drains the queued buffers (grab+return fb_count times, 120ms between so AE/AGC re-adapts to the dark scene) before grabbing the fresh frame it returns. Framebuffer discipline preserved (no leak). Explains the whole "dark frames look lit" saga; timezone (DL earlier today) was a separate real bug. Camera-node reflash; braces/parens balanced, only camera.cpp changed | Active |
| [DL-206](#dl-206) | 2026-09-03 | **Purge corrupted/test camera rows from plant.db (data hygiene for calibration).** After DL-205 fixed the stale-buffer bug, removed the data it had polluted so the eventual dark-frame calibration/ML set is clean: deleted 44 rows + their JPEGs -- all 33 `dark` rows (Aug 27-Sep 3, every one a pre-fix stale-buffer LIT frame mislabelled dark), the 2 manual `darktest`/`darktest2` test rows, and 9 `fallback` rows (node self-timer, uncontrolled lighting, never metric-valid). **Kept** the 126 `lit` time-lapse rows and the 948 empty-context rows (the Jun 22-Aug 25 pre-tagging growth baseline -- valuable history, and their empty context cleanly excludes them from any dark-frame filter). Live-DB op (no repo change): SELECT-confirmed 44 before deleting, removed image files first then rows, `changes()`=44, after-state = only `lit`(126) + empty(948). Net effect: `context='dark'` now contains only genuinely-dark frames captured from the DL-205 fix onward | Active |
| [DL-207](#dl-207) | 2026-09-03 | **README currency pass for the vision phase + watering changes.** Brought the top-level README in line with the system as built (docs only). Updated: the "Next" roadmap row (the glare-free dark-window capture pipeline is built + hardware-validated; what remains is greenness-metric calibration on those frames + adaptive lighting); the autonomous-watering bullet (60->80% band with the DL-203 rationale, DL range 104->204); the grow-light bullet (notes the five enforcer-held dark measurement windows, DL-199); the repo layout (hub range 01…11 -> 01…13-capture-scheduler + capture orchestrator in the description); and the push-alerting bullet (adds the 9pm end-of-day summary with net soil-moisture change, DL-202). Deliberately framed the capture *architecture* as done and the *calibration/analysis* as next -- accurate, since the clean pipeline is one day old and multi-day collection hasn't run yet. Left Phase 4 row as-is (accurate for the original camera bring-up). No terminology regressions | Active |
| [DL-208](#dl-208) | 2026-12-26 | **Project close-out (v1.0).** First basil run concluded and the plant given away. Telemetry analysis traced the decline to a saturated root zone (probe past the 1700 "true saturation" anchor for 10+ days) overlapping a 15-17 C cold spell, then 9 days with watering paused after the controller rebooted into maintenance; roots never inspected, so inferred. Added curated dataset (`data/`), analysis scripts, result figures and `docs/postmortem.md`; stripped GPS EXIF from docs photos; README moved to Concluded | Active |

---

## Part 1 — Project Baseline (Project Definition v2.0, 16 May 2026)

These entries record the original decisions from the project definition so the log is self-contained — a reader can understand the project from this file alone.

<a id="dl-001"></a>
### DL-001 — Plant choice: basil

**Date:** 2026-05-16 · **Status:** Active

**Context.** The project needs a plant that gives fast visible feedback for control-loop tuning, has real-world parallel, is hardy enough to survive bench testing, and fits a single small pot.

**Decision.** Basil (*Ocimum basilicum*).

**Rationale.** Fast growth means the system's effectiveness shows quickly. Basil is a common commercial indoor crop, giving the project real-world parallel. It is hardy enough for an imperfect first build, edible, and fits a 5–6" pot.

**Alternatives considered.** Succulents (too slow for control-loop feedback). Snake plant or peace lily (too large, slow growth). Mint (invasive). Parsley (slow germination).

---

<a id="dl-002"></a>
### DL-002 — Pot size and growing medium

**Date:** 2026-05-16 · **Status:** Active

**Context.** Pot size affects both root development and the dynamics of the soil-moisture control loop. Too small and sensor noise dominates; too large and the soil never reaches the sensor in a meaningful way.

**Decision.** 5–6" pot with mandatory drainage hole. Plain indoor potting mix, no moisture-retention additives.

**Rationale.** 5–6" smooths moisture dynamics enough to give the control loop margin while still being small enough that under-rooted soil does not stay waterlogged. The drainage hole prevents root rot. Plain mix means the sensor reads actual water content rather than the buffered reservoir of polymer crystals.

**Alternatives considered.** 4–5" pot (twitchier control problem). 6–8" pot (oversized for basil). Moisture-control soil with water-retention crystals (would fight the control system).

---

<a id="dl-003"></a>
### DL-003 — Sensor suite

**Date:** 2026-05-16 · **Status:** Active

**Context.** The system needs to perceive soil moisture, air conditions, light, and reservoir level.

**Decision.** Capacitive soil moisture sensor; BME280 for air (temperature, humidity, pressure); BH1750 for light (calibrated lux); float switch for reservoir level.

**Rationale.** Capacitive sensors do not corrode (resistive probes do, defeating long-term reliability). BME280 covers three useful air parameters on one I²C device. BH1750 returns calibrated lux and covers the full indoor range. A float switch is the simplest reliable low-water detector.

**Alternatives considered.** Resistive soil sensor (corrodes). DHT22 air sensor (no pressure, lower precision). TSL2591 (wider light range, judged unnecessary indoors). Ultrasonic water-level sensor (more complex than required for a binary low-water signal).

---

<a id="dl-004"></a>
### DL-004 — Actuator switching: MOSFET, not relay

**Date:** 2026-05-16 · **Status:** Active. See also DL-009 (specific part) and DL-010 (grow light no longer uses this method).

**Context.** The pump and grow light both need to be switched by the ESP32. The two main options are mechanical relays and logic-level MOSFETs.

**Decision.** Logic-level N-channel MOSFETs in a low-side configuration, with a flyback diode across the pump.

**Rationale.** MOSFETs are silent (no relay click), have no mechanical wear, switch fast enough for PWM dimming if needed, and tolerate frequent cycling. Relays would have meant audible clicking every watering cycle and limited operational life.

**Alternatives considered.** Mechanical relay (noise, wear, no PWM). Solid-state relay (overkill for low-voltage DC). Direct GPIO drive (insufficient current).

---

<a id="dl-005"></a>
### DL-005 — Telemetry hub and stack

**Date:** 2026-05-16 · **Status:** Active

**Context.** The system needs remote telemetry, persistent logging, a dashboard, and push alerts. Options span paid cloud SaaS to fully self-hosted local.

**Decision.** Raspberry Pi 4 hub running Mosquitto (MQTT broker), a Python data service, SQLite database, and a Streamlit web dashboard. Push alerts via ntfy.sh; non-urgent summaries by email.

**Rationale.** The Pi 4 is already owned; the stack has no recurring cost and no message limits. MQTT is the industry-standard telemetry protocol, so the skills are transferable. Streamlit gives a browser dashboard with minimal code. ntfy.sh is free and self-hostable.

**Alternatives considered.** AWS IoT or Azure IoT Hub (recurring cost, vendor lock-in). Blynk or Adafruit IO (free tier message limits). Custom mobile app (out of scope for a portfolio piece).

---

<a id="dl-006"></a>
### DL-006 — Firmware framework

**Date:** 2026-05-16 · **Status:** Active

**Context.** ESP32 firmware can be written against ESP-IDF (native), the Arduino framework, or in MicroPython.

**Decision.** C++ on the Arduino framework, built and managed by PlatformIO.

**Rationale.** Arduino keeps the firmware approachable while running bare-metal. PlatformIO pins library versions in `platformio.ini` (in the repo), giving reproducible builds — anyone who clones the repo gets an identical environment. This matters for a project whose goal includes replicability.

**Alternatives considered.** ESP-IDF (more capable, harder to replicate). MicroPython (slower, less suited to real-time sensor reads). Arduino IDE without PlatformIO (no environment lock — versions drift across machines).

---

<a id="dl-007"></a>
### DL-007 — Vision as a separate node

**Date:** 2026-05-16 · **Status:** Active

**Context.** The system needs a camera for time-lapse and basic visual health observation. The main ESP32 already manages many sensors and actuators.

**Decision.** ESP32-CAM as a dedicated second node for capture and upload. All image processing happens on the Pi.

**Rationale.** The ESP32-CAM uses most of its GPIO pins for the camera bus and cannot simultaneously drive sensors and actuators. Dedicating it keeps responsibilities clean (single-responsibility per node) and matches the broader architectural principle of separation of concerns. Pi-side processing has access to more compute and Python's image ecosystem.

**Alternatives considered.** Camera on the main ESP32 (impossible — pin conflict). USB camera on the Pi (no — vision should be at the plant). On-device ML on the ESP32-CAM (deferred to v2 per the project definition).

---

<a id="dl-008"></a>
### DL-008 — PCB deferred, protoboard as final form

**Date:** 2026-05-16 · **Status:** Active. Refined further by DL-011 (deferred even out of Phase 1).

**Context.** The final assembly needs to be cleaner than a breadboard for a portfolio-quality demonstration.

**Decision.** A clean protoboard build is the acceptable final form. A custom KiCad PCB is optional, pursued only if time allows.

**Rationale.** Protoboard transcription of a verified breadboard gives a professional finish without the PCB design cycle (schematic, layout, fabrication, assembly, debug). The engineering content of this project is in the firmware, system design, and autonomy logic — not the board layout — so PCB time is not the highest-leverage investment.

**Alternatives considered.** Stay on breadboard (looks unfinished). PCB now (significant time cost). Wire-wrap (legible but slow).

---

## Part 2 — Phase 1 Refinements (25 May 2026)

These entries record decisions made after the project definition was published, during procurement and bench-test planning. Where they modify the PDF baseline, that supersession is called out explicitly.

<a id="dl-009"></a>
### DL-009 — MOSFET part substitution: IRLZ44N → IRLB8721

**Date:** 2026-05-25 · **Status:** Active. Supersedes the IRLZ44N specification in PDF §2 and §7.

**Context.** The PDF specifies two IRLZ44N MOSFETs. The MOSFET actually ordered (Adafruit's standard logic-level N-channel) is the IRLB8721.

**Decision.** Use IRLB8721 as the pump driver. Pin order, gate resistor, and flyback-diode configuration are identical to the original IRLZ44N plan.

**Rationale.** IRLB8721 is also a logic-level N-channel MOSFET fully turned on at 3.3 V gate drive. Rds(on) at logic-level drive is actually lower than IRLZ44N (~16 mΩ vs ~22 mΩ), giving slightly less heat dissipation. Pinout (G/D/S) is identical. No design changes required.

**Alternatives considered.** Order IRLZ44N separately (extra shipping and delay). Use a dedicated MOSFET driver IC (overkill at this current).

---

<a id="dl-010"></a>
### DL-010 — Grow light strategy: LBW lamp + Shelly smart plug

**Date:** 2026-05-25 · **Status:** Active. **Supersedes** the grow light specification in PDF §2 (Concluded Decisions), §6 (Wiring — grow-light MOSFET on GPIO26), and §7 (BOM grow light entry).

**Context.** The PDF specified a full-spectrum 12 V DC LED grow light panel switched and PWM-dimmed by a MOSFET, with Daily Light Integral (DLI) ramping for graceful supplementation. The grow light actually purchased is an AC-powered floor lamp with an integrated driver and a mechanical on/off switch (LBW Grow Light with adjustable tripod stand, 15–48").

**Decision.** Keep the LBW lamp. Control it via a Shelly smart plug speaking MQTT to the existing Mosquitto broker on the Pi. The 12 V DC MOSFET-controlled panel is deferred to "later, if needed."

**Rationale.** The LBW lamp cannot be MOSFET-switched or PWM-dimmed because its driver is internal and runs on AC mains. The Shelly smart plug speaks MQTT natively, so it integrates cleanly into the existing telemetry stack: the ESP32 (or the Pi-side orchestrator) publishes a `light/cmd` topic, the Shelly subscribes and acts. The DLI control logic adapts from a smooth PWM ramp to an on-until-target-then-off pattern — the requirement (supplement light when the day's accumulated DLI will fall short) is still satisfied, just with coarser control granularity.

**Alternatives considered.** Return the LBW lamp and order a 12 V DC panel (restores original design, but discards a part already in hand). SSR or mechanical relay on the AC line (works, but adds AC mains complexity to the build — undesirable for a portfolio piece unless the demonstration intent is AC switching). Keep the LBW lamp manual or always-on (defeats the autonomy framing for the lighting subsystem).

---

<a id="dl-011"></a>
### DL-011 — Protoboard deferred from immediate Phase 1

**Date:** 2026-05-25 · **Status:** Active. Refines DL-008.

**Context.** The PDF (§7 BOM, §8 Phase 1) included the protoboard in the Phase 1 shopping list. On reflection, breadboard testing is sufficient until integration begins, and protoboard transcription belongs to a later phase.

**Decision.** Remove the protoboard from the immediate Phase 1 BOM. Treat it as deferred or optional, to be revisited when Phase 2 integration begins (if at all).

**Rationale.** Phase 1's goal is component validation, not permanence. Breadboard is faster to iterate on, easier to rewire when a sensor needs to move. Protoboard transcription belongs to Phase 2, when the integrated wiring is stable and ready to be made semi-permanent.

**Alternatives considered.** Build to protoboard from day one (slows iteration). Skip protoboard entirely in favor of PCB (re-opens the PCB time-cost discussion).

---

<a id="dl-012"></a>
### DL-012 — Power distribution discipline

**Date:** 2026-05-25 · **Status:** Active. Refines PDF §6 (Wiring).

**Context.** The PDF describes the power tree at a logical level (12 V → buck → 5 V to ESP32; 12 V → pump and light) but does not specify the physical hardware for cleanly splitting the 12 V rail among multiple loads, nor does it state explicitly that actuator current must not flow through the breadboard or the ESP32 board.

**Decision.** Use WAGO / lever-nut connectors for clean 12 V rail and ground distribution. Explicit ground-discipline rule: all grounds (12 V supply, MOSFET source, buck converter output, ESP32) are tied together at a single common ground. The ESP32 only sources gate signals; actuator current never flows through breadboard traces or through the ESP32 board's regulator.

**Rationale.** WAGO lever connectors are professional, reusable, and far more reliable than twisted-wire splices or breadboard rails for the kind of current the pump and grow-light circuits carry. Stating the ground-discipline rule in writing makes it inspectable and replicable. Forgetting common ground is a classic bug; documenting it prevents it.

**Alternatives considered.** Soldered splices (less reusable, harder to reconfigure). Terminal strip (acceptable, bulkier). Running actuator current through the breadboard (unsafe — breadboard contact resistance and current limits make this risky).

---

<a id="dl-013"></a>
### DL-013 — Leak sensor added as a fault input

**Date:** 2026-05-25 · **Status:** Active. Extends PDF §4 (Control State Machine, Fault state).

**Context.** The PDF defines fault detection for sensor failure and closed-loop verification of watering, but does not include a sensor for detecting water *outside* the reservoir — leaks, overflow, or burst tubing.

**Decision.** Add a water-detection pad (leak sensor) under the reservoir/pump area, wired as a digital input to the ESP32. Firmware behavior: wet detected outside the reservoir → immediately stop the pump → enter Fault state → alert the operator.

**Rationale.** This fits the project's engineering framing directly. Detecting a leak before it floods is exactly the kind of failure mode an autonomous system should handle gracefully. The cost is small, the safety upside is significant, and it makes the closed-loop fault detection story stronger.

**Alternatives considered.** No leak sensor (the original PDF position — relies on tubing not failing). Pressure sensor on the reservoir (more complex, less direct signal). Camera-based leak detection (deferred — falls in the ML scope for v2).

---

<a id="dl-014"></a>
### DL-014 — Reservoir construction and float switch mounting

**Date:** 2026-05-25 · **Status:** Active. Refines PDF §5 (Physical Setup) and §7 (BOM — reservoir entry).

**Context.** The PDF specifies a ~2 L food-grade reservoir with a float switch mounted through the lid or wall, but does not detail tube routing, float-switch mount placement, or the relationship between the lid and the internal components.

**Decision.** Select a food-safe reservoir container with a drillable lid, target cost under ~$15. Drill the lid for: (1) the pump inlet tube, which extends down to reach near (but not flush against) the bottom of the reservoir, and (2) the float switch, which hangs from the lid into the water. The pump outlet tube routes to the pot. The float switch's NO/NC orientation is tested with a multimeter before firmware logic is committed.

**Rationale.** A drilled lid keeps the assembly clean, contains splashes, suppresses evaporation, and provides a stable mount point for the float switch. Inlet tube reaching near the bottom (but not flush) lets the pump draw nearly all the water without the tube end being blocked by the container floor. Testing NO/NC orientation up front prevents inverted-logic bugs in firmware.

**Alternatives considered.** Open reservoir with side-mounted float (less clean, more evaporation, weaker float mount). Inlet tube fixed flat against the bottom (flow blockage risk). Skip the lid entirely (no float mount, evaporation, debris ingress).

---

<a id="dl-015"></a>
### DL-015 — BME280 bench test validated

**Date:** 2026-05-25 · **Status:** Active

**Context.** Phase 1 component validation requires every sensor to be exercised individually before integration. BME280 is the first sensor under test.

**Decision.** BME280 bench test passes. The sensor is detected on the ESP32's default I²C bus, returns plausible indoor temperature, humidity, and pressure readings, and responds correctly to a breath stimulus (temperature and humidity both rise within seconds and recover to baseline within ~60 seconds). The sensor is approved for integration.

**Rationale.** The sketch confirms: (1) the I²C bus is wired correctly and the auto-detect across addresses 0x76/0x77 works as written; (2) the Adafruit library returns calibrated values, not raw counts; (3) values pass plausibility-bound checks (no `[WARN: implausible reading]` lines); (4) the sensor is not stuck — the breath response proves real-time measurement, not a constant fake value. This last point matters more than the absolute accuracy: a sensor that always reads "24°C, 45%" looks healthy but is useless to a control loop.

**Alternatives considered.** None — this is a validation outcome, not a design choice. Evidence: `docs/images/bme280-validation.png`.

---

<a id="dl-016"></a>
### DL-016 — Power architecture: keep buck converter ahead of the extension board

**Date:** 2026-05-26 · **Status:** Active

**Context.** The Freenove ESP32-WROVER kit ships with an extension board that the WROVER module plugs into. The extension board has a DC jack and an onboard regulator that handles input across a range (5–12V, verified by direct test — plugging the 12V adapter straight into the DC jack powers the system and it runs). All power to the ESP32-WROVER module flows through the extension board, not into the WROVER module directly.

This made the buck converter genuinely optional. The 12V supply could be tied directly to the extension board's DC jack and the system would work. The question was whether the buck still earns its place in the design or should be removed.

**Decision.** Keep the buck converter. The 12V supply feeds the buck; the buck's 5V output feeds the extension board's DC jack; the extension board powers the ESP32-WROVER module and produces EXT 3.3V for any 3.3V peripherals.

**Rationale.**

1. **Thermal.** The extension board's onboard regulator is the type of linear regulator that dissipates the voltage difference as heat. With 12V at its input and 3.3V at its output, the regulator drops 8.7V — at the ESP32's typical ~150 mA draw, that is over a watt of heat in a small package. Run a buck ahead of the extension board and the regulator only has to handle the 5V → 3.3V drop, which is roughly five times less power to dissipate. The buck itself converts at ~85–90% efficiency regardless of input voltage, so the heat comes off the regulator without going somewhere worse.

2. **Reliability under transient load.** The ESP32 draws sudden current spikes during WiFi transmits (up to ~500 mA). Onboard linear regulators stretched across a large input-output gap are more brownout-prone under those spikes than the same regulator running off a closer-to-target input. Brownouts manifest as random resets and unreliable WiFi — exactly the class of failure that undermines an autonomy system.

3. **The buck is already paid for and validated.** It's owned, on the bench, and passed its Phase 1 validation (see DL-017). Removing it from the design now would not save any time, money, or board space worth caring about.

4. **It is the standard pattern for mixed-voltage embedded systems.** A single high-voltage input (12V in our case, to drive the pump) branching through a buck to a logic-level rail is what reviewers expect to see. Tying the high-voltage rail directly to a dev board with an onboard regulator is functionally fine but reads as a corner-cut.

**Alternatives considered.** Tie 12V directly to the extension board's DC jack (rejected for the thermal and reliability reasons above — the system would run, just hotter and more brownout-prone). Use a 5V wall adapter for the extension board and a separate 12V adapter for the pump (works, but adds a second wall wart, a second point of failure, and forfeits the single-supply intent). Power the extension board over USB during the build and a separate 12V for actuators (fine for the bench, but doesn't generalize to the deployed system).

---

<a id="dl-017"></a>
### DL-017 — LM2596 buck converter validated

**Date:** 2026-05-26 · **Status:** Active

**Context.** Phase 1 component validation for the LM2596 step-down converter that supplies 5V to the extension board's DC jack from the 12V system rail (see DL-016 for the power-architecture decision).

**Decision.** LM2596 bench test passes. The converter is approved for integration into the power tree.

**Rationale.** Bench measurements:

- Input voltage from 12V adapter: **12.34V**
- Output voltage before trim adjustment: **11.5V** (significantly above target — see safety note below)
- Output voltage after trim adjustment: **5.0V**
- Stability over 30 seconds, no load: no drift observed
- Power-cycle recheck (unplug, replug adapter): output returned to 5.0V — trim setting holds
- Load test with 220Ω resistor (~23 mA at 5V), measured with the load connected: no voltage sag observed under load

**Safety observation worth recording.** The pre-adjustment output of 11.5V confirms the standard practice of trimming the output to target *before* connecting any load. Connecting the extension board's DC jack to an uncalibrated 11.5V output would have placed the extension board's onboard regulator under a much larger voltage drop than the design intends — well inside its tolerated input range, but exactly the high-dissipation, brownout-prone condition the buck exists to avoid (see DL-016). The procedure of adjust-then-load remains correct discipline, but the failure mode it prevents here is reliability degradation, not exceeding spec. The procedure of adjust-then-load is now part of the project's bench-test discipline.

**What this test verified.** The LM2596 module is functional, the trim pot is adjustable and holds its setting across power cycles, the output is stable under no-load and at a small (~23 mA) load, and the 12V adapter delivers within spec at the buck's input.

**What this test did not verify** (deferred to Phase 2 integration). Behavior under the realistic load of the ESP32-WROVER plus extension board plus any peripherals on the EXT 3.3V rail — that includes the ~500 mA WiFi-transmit current spikes. Cross-load behavior when the pump is also drawing from the 12V rail upstream of the buck. Long-term thermal behavior under sustained load. The LM2596 is rated to 3A and the 12V adapter to 3A, so these should be well within spec, but they are not yet directly measured.

**Alternatives considered.** None — this is a validation outcome, not a design choice.

---

<a id="dl-018"></a>
### DL-018 — Peristaltic pump and IRLB8721 MOSFET driver validated

**Date:** 2026-05-26 · **Status:** Active

**Context.** Phase 1 component validation for the actuator driver pattern that the entire system depends on. The IRLB8721 N-channel MOSFET switches a 12V peristaltic pump from a 3.3V GPIO signal, with a 1N4007 diode catching the inductive turn-off spike. This is the canonical pattern for any future 12V actuator added to the system.

**Decision.** Pump and MOSFET driver bench test passes. The subsystem is approved for integration.

**Rationale.** Bench observations across three or more full ON/OFF cycles:

- Pump runs cleanly during commanded ON intervals; silent during commanded OFF intervals
- Stop transitions are clean — no continued dribble or coast after the OFF command, confirming the flyback diode is catching the inductive spike as intended
- ESP32 does not reset across pump transitions, confirming common ground is correctly established and the 12V load is electrically isolated from the ESP32's power domain
- IRLB8721 runs warm but not hot under continuous cycling — consistent with low Rds(on) at logic-level gate drive and the modest pump current (~100 mA)
- Wet test (suction tube in water vessel, output tube to empty container) confirms the pump actually moves water and the direction is consistent with the polarity wiring

**On flow rate.** Observed flow rate is slow. This is expected and correct: the Adafruit peristaltic pump is specified at roughly 100 mL/min at 12V. Peristaltic pumps trade flow rate for dose precision, which is the right tradeoff for the system's actual use case ("deliver N mL of water on a watering decision"). A faster pump would deliver more water per second but with less control over total dose volume.

**Pre-power continuity verification.** Before power was applied, the wiring was verified by a continuity-test matrix covering common ground, gate signal path through the 220Ω series and 10kΩ pull-down resistors, drain path through the pump, diode orientation (forward voltage measured at ~0.596V — within normal range for a silicon diode), and absence of a 12V-to-ground short. An apparent +12V-to-drain short was correctly diagnosed as conduction through the pump's motor winding, not a wiring fault — verified by disconnecting one pump lead and re-running the relevant check. This diagnostic discipline (verify continuity before power, distinguish real shorts from coil-mediated paths) is now part of the project's bench-test practice. Evidence: `docs/images/pump-mosfet-validation.png`.

**What this test did not verify** (deferred to Phase 2 integration). Closed-loop verification — running the pump and confirming via the soil moisture sensor that water actually reached the soil. Dose calibration — measuring mL delivered per second of runtime so the firmware can convert a target volume into a runtime. Long-duration thermal behavior of the MOSFET under realistic duty cycles. Behavior when the buck converter is sharing the 12V rail under load simultaneously with the pump.

**Alternatives considered.** None — this is a validation outcome, not a design choice.

---

<a id="dl-019"></a>
### DL-019 — BME280 re-validated on integrated bench

**Date:** 2026-05-29 · **Status:** Active. Re-validates DL-015 after physical re-mounting.

**Context.** Phase 1 was originally tested component-by-component on a clear breadboard, with the BME280 removed after its first validation (DL-015). The current Phase 1 approach is to grow a single integrated test bench organically: each new component is wired onto the same breadboard alongside the previously-validated ones, tested with its own sketch, and left in place. This makes the breadboard the natural integration platform by the end of Phase 1, without a "big bang" reorganization step.

For this approach to be sound, re-mounting a previously-validated component must not silently regress its behavior. The BME280 was re-wired onto the breadboard already populated by the pump + MOSFET driver and the LM2596 buck converter, and re-validated against the same criteria as DL-015.

**Decision.** BME280 re-validation passes. The sensor remains approved for integration, now permanently placed on the integrated test bench.

**Rationale.** The 01-bme280 sketch was re-flashed unchanged. The sensor was detected at its I²C address, returned plausible indoor readings, and responded to a breath stimulus exactly as in DL-015 — no behavioral regression from being physically re-mounted alongside an actuator subsystem.

**Why this matters.** Confirms the integration approach is sound: previously-validated subsystems can coexist with newly-added components without losing their validation status. Each new component going forward can be added to the same breadboard with confidence that the existing components stay healthy.

**What this did not verify.** Behavior of the BME280 while the pump is actively cycling on the same breadboard — that's a true co-operation test and is deferred until enough subsystems are present to make it meaningful (likely after soil moisture, BH1750, and OLED join the bench).

---

<a id="dl-020"></a>
### DL-020 — Soil moisture sensor validated and calibrated

**Date:** 2026-05-29 · **Status:** Active

**Context.** Phase 1 component validation for the capacitive soil moisture sensor. Unlike a digital sensor, an analog sensor's raw reading has no inherent meaning until it is calibrated against known conditions in the specific physical setup (this sensor, this soil mix, this insertion depth). The bench test therefore combines validation (does it work?) with initial calibration (what does the data actually mean?).

**Decision.** Soil moisture sensor passes validation. Initial calibration values recorded below. The sensor is approved for integration. Final threshold values will be refined in Phase 2 when observing the sensor in the actual plant pot over real watering cycles.

**Rationale.** Sensor wired to GPIO34 (ADC1, input-only, WiFi-safe). The test sketch reads at 1 Hz with 20-sample averaging per read; this reduced jitter to ~15 ADC counts (~0.4% of full scale) across all three conditions — well below the operational range of interest. Readings monotonically decrease as moisture increases, consistent with capacitive-sensor physics. The dry-air, dry-soil, and wet-soil conditions are well-separated, confirming the sensor distinguishes between the relevant physical states.

**Calibration data** (potting mix from current bag, room temperature, probe at working depth, container without drainage):

| Condition | Raw ADC range | % of ADC scale |
|---|---|---|
| Dry air (probe in hand, no medium) | 2846 – 2862 | 69.5 – 69.9% |
| Dry soil (potting mix, untreated) | 2518 – 2528 | 61.4 – 61.9% |
| Wet soil (~30 min post-watering, distributed) | 1946 – 1960 | 47.3 – 48.1% |

**Implications for firmware.**
- The operational range for the watering decision is approximately **2523 (dry) → 1953 (wet)**, a span of ~570 counts.
- A midpoint threshold (~2238) would mean "water when soil is halfway between dry and wet" — likely too late for a real plant.
- A more realistic Phase 2 starting threshold is approximately **2350–2400**, corresponding to roughly 25–30% of the way from wet to dry — i.e. water when the soil has dried out about a third of the way. This will be refined empirically by observing the actual plant's daily moisture cycles in Phase 2.
- Hysteresis around the threshold (e.g. trigger at 2400, stop at 2200) is recommended to prevent toggling near the threshold. Noise of ~15 counts is small enough that a 200-count hysteresis band is more than sufficient.

**What this test did not verify.** Long-term sensor drift over weeks of use. Behavior with the actual plant's root system in place (roots affect soil structure and water distribution near the probe). Temperature dependence (capacitive sensors have some thermal coefficient). Behavior during the transient period immediately after watering, before water has distributed. All of these are addressed in Phase 2 observation.

**Alternatives considered.** None for the validation outcome itself. For the calibration methodology, using the actual plant pot was considered and rejected — calibrating in the plant pot would require driving the live plant to both moisture extremes (dry stress and saturation), which is unacceptable. A separate container with the same soil mix gives valid calibration that transfers to the plant pot because the dielectric properties depend on the soil composition, not the container.

---

<a id="dl-021"></a>
### DL-021 — BH1750 light sensor validated

**Date:** 2026-05-29 · **Status:** Active

**Context.** Phase 1 component validation for the BH1750 ambient light sensor. The BH1750 returns calibrated lux directly — no analog-style calibration is required for the sensor itself. The test was also an opportunity to verify that the I²C bus tolerates two devices (BME280 at 0x76, BH1750 at 0x23) sharing SDA and SCL without interference.

**Decision.** BH1750 passes validation. The sensor is approved for integration.

**Rationale.** Sensor wired to the existing I²C bus on the breadboard alongside the BME280. Both devices respond to their respective addresses; neither interferes with the other. The BH1750 returns plausible lux values that respond correctly to light changes — covering the sensor drops the reading toward zero, exposing it to a strong light source raises the reading proportionally.

**Bench observations** (room with fluorescent overhead lighting):
- Ambient with room lights on: ~6.7 lux
- Hand covering sensor: < 6 lux
- Room lights off (sensor sees only stray light): ~0 lux ("dark")
- Grow light brought near sensor: > 50 lux

The sensor responds correctly to relative changes — the validation criterion for Phase 1.

**On the classifier labels.** The sketch includes a coarse classifier (`dark / dim / room / bright / very bright`) with thresholds taken from generic indoor-lighting reference tables (typical incandescent or LED-lit residential rooms in the 100–500 lux range). The test environment's actual measured ambient is ~6.7 lux under fluorescent overhead lighting — substantially lower than generic indoor references because fluorescent fixtures often produce lower task-surface illuminance than incandescent fixtures of comparable perceived brightness, and because the sensor's orientation reads reflected rather than direct light. The classifier labels are therefore not well-calibrated to this specific environment, but this does not affect sensor validation: the labels are debug-print color only and the firmware does not act on them.

**Sensor's role under the revised grow-light architecture.** When the project was originally designed, the BH1750 was intended to drive smooth PWM dimming of a MOSFET-controlled 12V DC grow light via Daily Light Integral (DLI) ramping. DL-010 changed the grow light to an AC fixture controlled by a Shelly smart plug over MQTT, which is binary — the light is either on or off. This does not retire the BH1750 from the project. The sensor is still what informs the decision *when* to command the smart plug on or off: the firmware integrates lux over the day, compares the accumulated DLI against basil's target, and triggers the grow light when natural light is falling short. The control granularity is coarser (on/off rather than continuous dimming), but the decision logic is still data-driven by the BH1750 rather than running on a dumb time-of-day schedule.

**Implications for Phase 2 firmware.** The grow-light supplementation logic requires a real lux threshold below which supplementation triggers. That threshold cannot be set from generic reference tables given the observed mismatch with this environment. It must be set empirically by recording lux readings across a representative day-cycle (morning, midday, evening) and during the desired grow-light operating window, in the actual final sensor mounting position (height, orientation, distance from windows and overhead fixtures). This is a Phase 2 task and is explicitly deferred.

**What this test did not verify.** Long-term sensor stability. Behavior in direct sunlight (the sensor has multiple measurement modes for different ranges; the current sketch uses high-resolution continuous mode, suitable for indoor lighting but may saturate near 100,000 lux). Behavior during rapid light transitions (sensor has settling time). Multi-day drift. These are addressed by Phase 2 observation in the deployed environment.

**Alternatives considered.** TSL2591 was the rejected alternative at the project-definition stage for wider range and higher sensitivity; the BH1750 was kept as sufficient for this project's indoor-only use case. This validation confirms the BH1750 choice is appropriate for the operating environment.

---

<a id="dl-022"></a>
### DL-022 — Grow-light control strategy: deferred pending operating-environment characterization

**Date:** 2026-05-29 · **Status:** Active. Deferred — to be resolved before Phase 2 firmware integration.

**Context.** With the grow-light architecture revised in DL-010 (AC fixture controlled via Shelly smart plug, binary on/off) and the BH1750 validated in DL-021, the next question is how Phase 2 firmware should decide when to command the grow light on or off. Two strategies are on the table, and the choice depends on factors that cannot be evaluated until the system is observed in its actual operating environment.

**Decision.** Defer the choice between closed-loop DLI control and scheduled operation until the operating environment is better characterized. Both strategies remain viable. Phase 2 will start with whichever is appropriate based on observations made closer to deployment.

**The two candidate strategies.**

**Strategy A — Closed-loop DLI control.** Firmware integrates measured lux from the BH1750 over the day, compares the accumulated daily light integral against basil's target, and commands the grow light on when accumulated light is falling short. Reactive to actual conditions; theoretically the more autonomous choice.

**Strategy B — Scheduled operation with BH1750 as verification.** Firmware runs the grow light on a fixed daily schedule (e.g. 7am–9pm) sized to give basil its target light hours. The BH1750 is used to (1) verify the grow light actually turned on when commanded (closed-loop fault detection — if lux does not rise after a grow-light-on command, the smart plug or fixture has failed), and (2) log ambient light data for portfolio purposes. Simpler, more predictable, less sensitive to environmental contamination.

**Why this is not yet a clear choice.**

1. **The operating environment is shared and uncontrolled.** The room has dimmable overhead lighting used by other occupants. Their lighting behavior cannot be predicted. The BH1750 cannot distinguish their light from natural light or from the grow light — it reads total ambient lux.
2. **Lux is not photosynthetically meaningful.** A given lux value from fluorescent overhead lighting delivers substantially less photosynthetic energy to a plant than the same lux from a dedicated grow light, because plants respond to specific wavelengths (PAR) that lux measurement does not weight for. The BH1750 cannot measure PAR; a PAR sensor would cost ~10×–20× more and is out of scope.
3. **The user has partial control over the operating environment.** During summer the room is less shared and lighting patterns are more predictable, making Strategy A potentially viable. During the academic semester the room is more variable and Strategy B becomes more defensible.

**What would force the decision.**
- If observations show the room's ambient lux varies wildly during the period the system will be deployed, Strategy B is the honest choice — the BH1750 readings would be too contaminated to drive reliable DLI control.
- If observations show the room's ambient lighting is reliably predictable during the deployment window (because the user controls the room or the deployment is short enough to plan around), Strategy A becomes viable.
- The decision can also remain pragmatic: start with Strategy B (simpler, lower risk), and migrate to Strategy A later only if observations of how the plant actually grows under scheduled lighting suggest a more reactive approach would help.

**Implications for hardware.** None. Both strategies use the same hardware (BH1750 + Shelly smart plug + grow light). The choice is firmware-only and can be revisited without any wiring changes.

**Implications for the BH1750's role.** The sensor stays in the build regardless of which strategy is chosen. Under Strategy A it is the primary input; under Strategy B it is the verification and logging input. Either way, the validation in DL-021 stands.

**Alternatives considered.** Hybrid (schedule + BH1750 trims the schedule) — possible, but adds complexity without clearly outperforming either of the simpler strategies in the user's mixed-lighting environment. Same deferral logic applies.

---

<a id="dl-023"></a>
### DL-023 — Float switch validated and orientation mapped

**Date:** 2026-05-29 · **Status:** Active

**Context.** Phase 1 component validation for the reservoir float switch. Float switches are sold without standardized polarity — the same physical state can produce either an open or closed circuit depending on how the manufacturer wired the internal reed switch. The bench test determines which orientation corresponds to which state for *this specific switch*, so the firmware's "is the reservoir low?" check can be written with correct polarity.

**Decision.** Float switch passes validation. The orientation-to-state mapping is recorded below and will be referenced when Phase 2 firmware reads the reservoir level input.

**Rationale.** Switch wired between GPIO27 (configured `INPUT_PULLUP`) and GND. With pull-up enabled, an open switch reads HIGH (3.3V via the internal pull-up) and a closed switch reads LOW (shorted to GND). Transitions were clean — no flickering when held still, immediate response on inversion. The test was conducted dry (no water) because the float's position is controlled by gravity alone; flipping the device between right-side-up and inverted produces the same internal magnet movement as water rising and falling in a reservoir.

**Orientation mapping for this specific switch.**

| Physical state | Real-world meaning | Switch state | GPIO27 reads |
|---|---|---|---|
| Threaded end up, float at bottom (gravity-pulled down) | Empty reservoir | CLOSED | LOW |
| Inverted, float at top (gravity-pulled up, simulating water lift) | Full reservoir | OPEN | HIGH |

This is the "normally closed" wiring convention (closed circuit when the float is at the bottom of the tube). The opposite convention also exists in commercial float switches, so the mapping must be explicit in firmware comments.

**Firmware implications.**
- `digitalRead(FLOAT_PIN) == LOW` → reservoir is empty → enter Fault state, alert operator, do not run pump
- `digitalRead(FLOAT_PIN) == HIGH` → reservoir has water → normal operation
- The polarity is the *opposite* of the intuitive "open means low water" assumption, so the firmware should include a clear comment block above the float read with the mapping table to prevent future bugs.

**What this test did not verify.** Behavior under actual water (the test was dry — flipping the device replaced rising water). Long-term reliability of the reed switch under repeated cycling. Behavior at marginal water levels (the float oscillating near the threshold position). These are addressed in Phase 2 with the switch mounted in the actual reservoir.

**Alternatives considered.** None — this is a validation outcome, not a design choice.

---

<a id="dl-024"></a>
### DL-024 — OLED display validated, three-device I²C bus confirmed

**Date:** 2026-05-30 · **Status:** Active

**Context.** Phase 1 component validation for the SSD1306-based 0.96-inch, 128×64 yellow/blue OLED display. The OLED is the first *output* device in the project (everything previously validated was a sensor or actuator) and is the third I²C device to join the shared bus after BME280 and BH1750. This test therefore validates two things simultaneously: the display itself, and the I²C bus's ability to host three devices without interference.

**Decision.** OLED passes validation. The display is approved for integration. The shared I²C bus is confirmed healthy with three devices attached.

**Rationale.** OLED detected at default I²C address 0x3C on first try. The splash screen rendered correctly, transitioned cleanly to a mock dashboard. The dashboard renders the system title and phase label in the yellow zone (top 16 pixels — a fixed hardware property of this OLED variant, not a software setting) and mock sensor values plus a live uptime counter in the blue zone (bottom 48 pixels). The uptime counter increments once per second, confirming the display is being actively refreshed rather than locked on a static frame. No rendering artifacts, no flickering, no I²C bus errors.

**Bus integrity.** Three devices on the same SDA/SCL pair: BME280 (0x76 or 0x77), BH1750 (0x23), SSD1306 OLED (0x3C). All three remained reachable and functional during the OLED test. This is the first multi-device I²C validation in the project and de-risks the eventual integrated firmware, which will read all three devices in the same `loop()`.

**Mock dashboard layout** (preview of the Phase 2 status UI):

| Zone | Pixel range | Content |
|---|---|---|
| Yellow | y = 0..15 | Title "PLANT AUTONOMY"; subtitle "Phase 1 bench test" |
| Blue | y = 16..63 | Temp, humidity, light, soil, uptime + pump state (five lines) |

The values displayed are mocked, not live — that integration belongs to Phase 2. The layout choice reserves the yellow band for status-at-a-glance information (title now; later, an alert indicator or system state) and the blue band for the actual sensor data, which is the natural reading hierarchy for a yellow/blue split OLED.

**What this test did not verify.** Live data rendering (the values are hardcoded in the sketch — the integration with BME280/BH1750/soil sensor happens in Phase 2). Long-term burn-in characteristics of the OLED (OLED pixels age with use; static UI elements may show after months of operation, but this is a known property of the technology and is mitigated by occasional layout changes or low-power sleep). Behavior under voltage sag (the test was run with the buck-converted 5V supply through the extension board's 3.3V regulator, all known stable from prior validations).

**Alternatives considered.** None — this is a validation outcome, not a design choice.

---

<a id="dl-025"></a>
### DL-025 — User-feedback subsystem validated: LEDs, buttons, buzzer, and state machine

**Date:** 2026-05-31 · **Status:** Active

**Context.** The original PDF specified three status LEDs, three buttons, and a buzzer as a single subsystem for local user feedback and control. With the OLED already validated as the primary status display (DL-024) and the eventual MQTT dashboard available for remote control, the original specification was reconsidered against actual need before any wiring or code began. The goal: justify each component's presence in terms of a real fault mode or interaction scenario, rather than carrying components forward by default.

**Decision.** The user-feedback subsystem is reduced and validated in its revised form: **2 LEDs (green, red), 3 buttons (STOP, ACK, MANUAL), and 1 active buzzer**. All six components pass validation, both individually and together via a four-state state machine. The subsystem is approved for integration.

**Rationale for the revised scope.**

The driving principle is the "Waymo manual-override" scenario: in a real fault, the operator may not be present, and a remote helper (someone the operator phones from a distance) must be able to describe what they see and execute simple recovery actions on the operator's behalf. The subsystem is therefore scoped to that interaction, not to general convenience.

- **2 LEDs** — Green and red, deliberately distinct colors, easy to describe over the phone ("the red one is solid"). Two LEDs support five visually distinct states via blink patterns: green steady (IDLE), green slow blink (MEASURING), green fast blink (ACTION), red steady (FAULT), red fast blink (CRITICAL). The third LED was dropped — incremental information value did not justify the additional pin, resistor, and wiring complexity.
- **3 buttons** — Each maps to a specific fault-recovery action: STOP (latch the system into FAULT), ACK (acknowledge and clear FAULT or CRITICAL), MANUAL (override to trigger one watering cycle from IDLE). The MANUAL button is the bench-utility addition over the strict-minimum two-button design; it earns its place during Phase 2 testing and as a "make the plant get water now" affordance for the operator.
- **1 active buzzer** — The only audible channel. Chosen over the passive buzzer because the system needs a single fault alarm rather than melodies; the active type is louder at the same drive level. Driven through an NPN transistor (1 kΩ base resistor) to keep the GPIO from sourcing the buzzer's current directly; powered from the 5V rail rather than 3.3V to maximize loudness.

**Pin assignment changes.**

The original PDF allocated GPIO16 and GPIO17 for two of the LEDs. These pins are not broken out on the ESP32-WROVER variant — they are reserved internally for the WROVER's PSRAM. This was not caught at the project-definition stage and is corrected here. Working assignments:

| Component | Pin | Notes |
|---|---|---|
| Green LED | GPIO18 | output, via 270Ω to GND |
| Red LED | GPIO19 | output, via 270Ω to GND |
| Button A (STOP) | GPIO32 | INPUT_PULLUP |
| Button B (ACK) | GPIO33 | INPUT_PULLUP |
| Button C (MANUAL) | GPIO26 | INPUT_PULLUP — reclaimed from grow-light MOSFET (freed by DL-010) |
| Buzzer | GPIO4 | GPIO → 1kΩ → NPN base; emitter → GND; collector → buzzer(−); buzzer(+) → 5V |

Button C was initially wired to GPIO35, which is input-only on the ESP32 and *also* lacks internal pull-up/pull-down resistors — a property easy to miss because the broader "input-only" labeling does not call this out explicitly. With INPUT_PULLUP configured but no actual pull-up present, the pin would have floated when the button was released, producing random false triggers. Caught during bench planning before any code ran; the wire was moved to GPIO26 (available because DL-010 moved grow-light control off the MOSFET). This is an instance of the engineering value of writing down the GPIO inventory explicitly — the pin reclamation only worked because the project tracks which pins are actually in use, not just which were originally specified.

**State machine validated by the test sketches.**

| State | LEDs | Buzzer | Entry condition |
|---|---|---|---|
| IDLE | green steady | silent | boot; ACK from FAULT or CRITICAL |
| ACTION | green fast blink | silent | MANUAL from IDLE (3 s, then auto-returns to IDLE) |
| FAULT | red steady | silent | STOP from IDLE or ACTION |
| CRITICAL | red fast blink | **ON** | STOP from FAULT (escalation: unacknowledged fault) |

A fifth pattern (MEASURING — green slow blink) was demonstrated in the first test sketch but is not currently reachable through button input alone; it is reserved for Phase 2 when the firmware enters MEASURING during a sensor read cycle.

**Test methodology — three iterative sketches.**

Rather than build one combined sketch, the validation was done across three discrete sketches, each preserved as its own artifact in the repo. This gives a clear record of how each component was first validated:

- `07-feedback-io` — LEDs only; cycles every state pattern automatically to confirm visual distinguishability.
- `08-buttons` — Adds buttons; introduces the IDLE/ACTION/FAULT state machine driven by button presses; implicitly re-validates the LEDs in their state-indicator role.
- `09-buzzer` — Adds the buzzer and the CRITICAL state; introduces the STOP-from-FAULT escalation; implicitly re-validates the LEDs and buttons.

The state-machine logic is mocked: STOP unconditionally triggers FAULT, escalating to CRITICAL on a second press, with no actual fault condition behind it. The real fault triggers (low water, leak detected, watering verification failure, etc.) belong to Phase 2 firmware. What this test validates is that the *components and the state-rendering logic* are correct, so Phase 2 can connect real conditions to a known-good rendering layer.

**Safety property exercised.** The state machine enforces that the MANUAL button is inert when the system is in FAULT or CRITICAL. The fault state is *latched* — it does not clear by itself, and the operator (local or remote) must explicitly acknowledge it via ACK before any further actions are accepted. This is the standard pattern for safety-critical state machines (the same pattern used in industrial control, aerospace, and autonomous vehicles) and was verified observationally during the buzzer test: pressing MANUAL during FAULT produced no state change.

**What this test did not verify.**

- Real fault triggers (deferred to Phase 2: low-water signal from the float switch, leak detection, watering-verification failure, sensor-stuck detection, etc.).
- Long-term buzzer reliability under repeated CRITICAL events.
- Behavior when multiple buttons are pressed simultaneously (the current code services them in serial order each loop iteration — adequate for typical operator behavior, but not formally tested).
- Debouncing under noisy mechanical contacts (the 10 ms loop delay provides crude debouncing; if any button shows flicker on a press, software debouncing will be added in Phase 2).

**Alternatives considered.**

- Original 3+3+1 plan (rejected — components without specific justified roles).
- 1+1+1 ultra-minimal plan (rejected — insufficient state granularity for a remote helper to describe; "the light is on" doesn't distinguish IDLE from FAULT).
- Passive buzzer with PWM tones for variable alert sounds (rejected — over-spec for a single-alarm use case).
- Bi-color (red/green in one package) LED instead of two discrete LEDs (rejected — one pin and one resistor savings, but harder to wire reliably on a breadboard and slightly harder to describe over the phone).

---

<a id="dl-026"></a>
### DL-026 — Leak sensor validated and calibrated

**Date:** 2026-05-31 · **Status:** Active

**Context.** Phase 1 component validation and calibration for the DIYables comb-pattern water-detection sensor. This sensor was added to the project in DL-013 as a leak-detection input that would trigger the system's CRITICAL fault state if water appeared outside the reservoir. The bench test validates that the sensor works and establishes the operational range so the Phase 2 firmware can set a meaningful trigger threshold.

**Decision.** Leak sensor passes validation. The sensor is approved for integration. The Phase 2 firmware will treat the analog reading as a sensitive binary trip wire rather than a calibrated continuous measurement.

**Rationale.** Sensor wired to GPIO39 (ADC1, input-only, WiFi-safe). The test sketch reads at 2 Hz with 20-sample averaging per read; the dry baseline reads cleanly at 0 ADC counts (0%) with no measurable drift, providing a stable zero against which any wet signal is unambiguous.

**Calibration data.**

| Condition | Raw ADC | % of full scale |
|---|---|---|
| Dry pads (no contact with water) | 0 | 0% |
| Tissue lightly damp around sensor | ~283 | 6.9% |
| Tissue wet, squeezed against sensor | ~1376 | 33.2% |
| Sensor partially submerged in water | ~2067 | 50.5% |

**On the ~50% ceiling.** The sensor's output does not approach the full 0–4095 ADC range even when fully submerged. This is a physical property of conductive-pad water sensors, not a sensor defect: ordinary tap water is a poor conductor by electrical standards, so the resistance between the interleaved copper pads never falls low enough to drive the divider's output to its full-scale voltage. Higher-conductivity water (saltwater, mineral-rich runoff) would push the reading higher; deionized water would push it lower. For the project's intended deployment (detecting a leak of plain water onto a damp surface near the reservoir), a 0–50% practical range is the available signal, and the dry baseline of 0 is the meaningful reference point.

**Implications for the Phase 2 firmware.**

- The trigger threshold for entering CRITICAL on a leak event should be set at approximately **200 raw counts (~5% of full scale)**. This is well above the dry baseline of 0, well below the lightly-damp reading of ~283, and gives the sensor a sensitive trip-wire character — a small amount of water near the sensor (the kind that would indicate the *start* of a leak) is detected before it becomes a flood.
- Once triggered, the system enters CRITICAL state and remains latched until manually acknowledged via Button B (ACK). The fault does not auto-clear even if the reading falls back to zero, because a single brief wet reading still indicates that water reached a place it should not have — the operator needs to inspect and confirm the situation, not have the system silently dismiss the event.
- Hysteresis is not needed in the same way as the soil sensor: this is a one-shot event detector, not a continuous control input.
- The sensor reads in the opposite polarity from the soil moisture sensor: **higher = wetter** here, **lower = wetter** for soil moisture. The firmware comment block above each read must call this out to prevent inverted-logic bugs.

**What this test did not verify.**

- Long-term sensor stability under sustained wet exposure (the exposed copper pads will corrode over months of contact with water). The deployment plan is to mount the sensor on the *surface below* the reservoir and pump assembly, where it should remain dry under normal operation and only become wet during an actual fault. This minimizes corrosion exposure.
- Behavior with non-pure water (potting-mix runoff has dissolved minerals that increase conductivity; this could shift the practical range upward, which would be conservative — i.e. easier to trigger).
- Behavior at temperature extremes (water conductivity is temperature-dependent; for indoor operation this is negligible).
- Whether a slow drip is detected as quickly as a pour (the test used relatively rapid wetting; very slow drips might take longer to bridge the pads conductively, but should still trigger eventually).

**Alternatives considered.** None — this is a validation outcome, not a design choice. The sensor itself was chosen in DL-013 as the simplest, cheapest, most appropriate option for a binary leak detector.

---

<a id="dl-027"></a>
### DL-027 — Hub bootstrap: Raspberry Pi online, Mosquitto installed

**Date:** 2026-05-31 · **Status:** Active. Work-in-progress milestone — broker configuration and Shelly integration are next.

**Context.** The Raspberry Pi 4 is the project's hub, running the MQTT broker, data services, database, and dashboard. This entry records the first step of standing it up: getting the Pi online, updating the OS, and installing the Mosquitto package. Broker configuration and end-to-end MQTT testing are deferred to a subsequent entry.

**Decision.** The Pi is treated as a fully-fledged subsystem in the repository, with its setup and service installation documented as discrete steps under `hub/` — mirroring the per-component structure used for firmware test sketches. Each step gets its own subdirectory with a README that documents the procedure, the current state, and what remains. Configuration files and verification scripts will be added to those directories as the work progresses.

**Rationale.** A monolithic "hub setup guide" document was rejected in favor of incremental, per-step directories for three reasons. First, parity with the firmware structure: a reader scanning the repo sees the same organizational pattern in both `firmware/test-sketches/` and `hub/`, which is internally consistent and easier to navigate. Second, partial completion is honestly representable: each step's README can say "done X, not yet Y" without forcing the entire document into "draft" or "complete" states. Third, atomic commits: a single step's progress can be committed without rewriting an umbrella document, which keeps the git history meaningful.

**Current hub state.**
- Raspberry Pi 4 Model B flashed with Raspberry Pi OS Lite (64-bit) onto a SanDisk 64 GB microSD card. Older cards considered (1 GB, 16 GB) were rejected for size.
- SSH operational from the developer machine.
- `sudo apt update && sudo apt upgrade -y` completed.
- `mosquitto` and `mosquitto-clients` installed via apt. Broker not yet configured or tested.

**On the deployment WiFi.** Initial work was done using the developer's home WiFi for productivity reasons. The intended deployment environment is on the JSU campus network, where a first attempt suggested a *client-isolation* policy: devices on the network cannot reach each other directly, even on the same SSID. This would block both SSH from the developer machine to the Pi and MQTT between ESP32 nodes and the Pi. The diagnosis was made via ARP table inspection but is not yet conclusive — the initial WiFi credentials may also have failed to write during OS flashing (the configuration file was missing on the Pi after boot), so the campus WiFi was never actually attempted with valid credentials. **Action item:** retest the campus WiFi with verified credentials on the next campus visit; if client isolation is confirmed, escalate to campus IT for a viable network segment (separate AP, MAC registration, or wired Ethernet). If neither is available, fall back to a personal mobile hotspot dedicated to the deployed system.

**Implications.** The hub work can proceed on home WiFi without blocking, since the Pi just needs internet for package installs and the broker's loopback for local testing. The deployment-network question only becomes blocking when the ESP32 nodes and Shelly need to connect to the same broker, which is two to three commits away.

**What this entry does not record.** Broker configuration choices (listener interface, persistence settings, authentication). The decision to use Mosquitto over alternatives — that was made at project definition. The choice of Pi 4 over Pi Zero or other variants — also made earlier. Static IP assignment for the Pi — deferred until broker testing reveals whether DHCP-stable or static is needed.

**Alternatives considered.** Single monolithic hub-setup document (rejected, see Rationale). Skipping documentation until everything is working (rejected — would lose the procedural detail and the campus-WiFi diagnostic, which is exactly the kind of friction worth recording for replicability).

---

<a id="dl-028"></a>
### DL-028 — Campus deployment network deferred; project on home WiFi pending IT consultation

**Date:** 2026-05-31 · **Status:** Resolved 2026-06-02 — JSU_DEVICE confirmed viable across three devices (Pi, Mac, Shelly Plug US Gen4); proceeding with project on JSU_DEVICE as the deployment network

**Context.** The project's intended deployment environment is the JSU campus lab where Phase 2+ integration testing will happen. The hub bootstrap session (DL-027) attempted to bring the Pi up on a campus-accessible network so the Pi, the future ESP32 nodes, and the Shelly smart plug could all communicate over the same broker. The attempt failed and the investigation surfaced architectural constraints that would have blocked the project later if discovered during integration rather than now.

**Decision.** Continue all hub and integration work on home WiFi for the immediate term. Deferral of the campus-network choice until a consultation with campus IT confirms whether any available campus network path satisfies the four criteria listed below. If no campus path qualifies, fall back to a personal mobile hotspot dedicated to the deployed system or wired Ethernet from a vetted jack.

**Rationale — what was tried at the lab.**

- **Direct association with the campus IoT-style network (JSU_DEVICE).** WPA2-Personal authentication (verified — not enterprise EAP), so IoT-class devices like the Pi and Shelly can in principle join. Client isolation was suspected (devices on the same SSID cannot reach each other directly) but was never conclusively tested before the session ended.
- **TP-Link Archer A6 router uplinked to a campus wall jack.** The router obtained a WAN IP, but devices attached to its WiFi kept dropping. A factory reset did not stabilize the router. Discarded as a hardware issue rather than a network issue.
- **Netgear R6400v2 uplinked to the same wall jack.** The router itself was healthy and got upstream connectivity — direct IP pings to 8.8.8.8 succeeded — but DNS lookups resolved hostnames to the router's own LAN IP. That signature is characteristic of an upstream **captive portal** holding the network until the client authenticates through a web page. macOS repeatedly disconnected from the router's WiFi because it could not verify real internet access. A headless Pi has no browser, so even if the Mac side had cleared the portal, the Pi could not.
- **Direct Ethernet from the wall jack to the Pi.** Considered but not attempted — would have required either a connected monitor for headless diagnostics or pre-configured static networking, neither of which was set up that session.

**Diagnostic signatures worth recording.**
- **Captive portal** — DNS resolves hostnames to the router's own LAN IP regardless of the lookup; pings to bare IP addresses (e.g., 8.8.8.8) succeed; macOS shows the "no internet" yellow exclamation on the WiFi icon and may auto-disconnect.
- **Client isolation** — devices can reach the gateway and internet but cannot reach each other; ARP table on one device does not contain the other's MAC; `ping <other-device>` times out even though both devices are confirmed associated with the same SSID.

**Criteria the deployment network must satisfy.** The next campus-IT conversation should request a path that meets all four. Any path missing one of these is unworkable for this architecture, regardless of how friendly it is in other respects.

1. **Shared Layer 2 broadcast domain across participating devices** — Pi, both ESP32 nodes, and the Shelly must all be on a network where they can reach each other by IP. mDNS (`planthub.local`) is convenient but not required; raw IP works fine if `arp` and `ping` succeed device-to-device.
2. **No captive portal** — or, if one exists, a mechanism to bypass it for registered MAC addresses. A headless Pi and a headless Shelly cannot complete a browser-based portal.
3. **WPA2-Personal (PSK), not WPA2-Enterprise (EAP)** — the Shelly Plug US Gen4 does not support enterprise authentication. WPA3-Personal is acceptable on the Pi and ESP32 sides but the Shelly may not support it; verify before committing.
4. **Outbound internet** — for OTA updates, ntfy.sh alerts, optional remote dashboard access, and package installs. Strictly speaking the broker and dashboard work LAN-only, but losing outbound internet narrows the project's feature set significantly.

**What this entry does not commit to.** A specific campus network. A specific fallback (mobile hotspot vs. Ethernet vs. dedicated AP). A timeline for moving off home WiFi. The campus-IT conversation defines the next decision; this entry just establishes what that decision needs to satisfy.

**Implications for the immediate hub work.** None blocking. The Pi is online via home WiFi; the broker, Python services, and dashboard will all install and verify identically on any compatible network. When the deployment network is chosen, the Pi can be re-pointed via `sudo raspi-config` (WiFi) or `dhcpcd.conf` (Ethernet) with no other changes. The ESP32 firmware will hard-code the broker's IP and the WiFi SSID/password as compile-time constants — when the network changes, the firmware is recompiled and reflashed. This is acceptable for a single deployment but worth recording so it's not forgotten as a deployment-time chore.

**Lessons worth keeping.** Enterprise and institutional networks are hostile to IoT projects by default. Captive portals and client isolation are common, and both produce silent failures from the device side — there is no error message saying "this network does not allow device-to-device traffic." Verify both before committing an architecture to any given network. Also: a single mis-flashed credentials file (the initial Pi image had no WiFi credentials written despite the Imager UI claiming otherwise) can look like a network problem for hours. Always confirm the customization landed on the SD card before debugging anything downstream.

**Alternatives considered.** Continue troubleshooting on campus that night (rejected — diagnostic momentum was already lost and the home network is available, productive). Order a separate access point and bypass the campus network entirely (deferred — premature without IT input; might be the right answer but worth checking other paths first).

**Addendum (2026-06-01) — campus network testing.** Returned to campus and tested the deployment-network question empirically with the Pi.

*ARP visibility on JSU_DEVICE.* From the Mac connected to JSU_DEVICE, `arp -a` listed approximately 200 devices spanning the 10.6.0.0/16 subnet. A strictly client-isolated network would not produce that breadth — isolation typically restricts visibility to the gateway and a small number of devices the Mac has actively talked to. This is positive evidence that JSU_DEVICE is *not* aggressively isolated at the link layer, contrary to the original suspicion.

*Two Pi re-flash attempts.* The first re-flash with Raspberry Pi Imager customization for JSU_DEVICE failed: the Pi never appeared in the Mac's ARP table even after a full first-boot interval, and no Pi-prefix MAC was discoverable. This was indistinguishable from client isolation at first glance. The second re-flash succeeded — `ping planthub.local` from the Mac returned `64 bytes from 10.6.19.139` with sub-30 ms latency, the Pi was reachable via SSH on the campus network, and `mosquitto` was re-installed without incident.

*Concluded diagnosis.* The first re-flash's failure was almost certainly a password typo during Imager customization. The Imager UI shows the WiFi password as dots and does not validate it before writing, so a wrong character produces a Pi that boots, attempts WiFi association, fails authentication silently, and stays off the network with no error visible to the operator. The second re-flash, with the same target SSID but a freshly-typed password, joined immediately.

*Status of the four DL-028 criteria after today.*
1. Shared Layer 2 broadcast domain — **satisfied.** Mac and Pi can ARP each other directly on JSU_DEVICE (Mac sees 10.6.19.139 in its ARP table and can ping it).
2. No captive portal — **satisfied.** Pi authenticated and reached outbound internet (apt update + install ran cleanly during the re-install of Mosquitto on JSU_DEVICE) without any browser interaction.
3. WPA2-Personal — **satisfied** (verified during initial network selection).
4. Outbound internet — **satisfied** (apt-get reached Debian repos and downloaded packages successfully on JSU_DEVICE).

*Updated decision.* JSU_DEVICE is now considered viable for the project's deployment, pending one remaining test: device-to-device communication between the Pi and the eventual ESP32 nodes / Shelly smart plug (i.e. can other clients reach the Mosquitto broker on the Pi over JSU_DEVICE?). This requires Pi-side broker LAN configuration and is the immediate next step.

*Backup option retained.* JSU IT also provided an alternate WiFi credential set on 2026-06-01. The credentials remain on file as a fallback if the JSU_DEVICE viability conclusion turns out to be premature (e.g., if device-to-device traffic on JSU_DEVICE turns out to be filtered even though direct Mac-to-Pi ping works). The backup network has not yet been characterized.

*Lessons added to the project's bench-test discipline.*
- Imager customization fails silently on password typos. When the symptom is "Pi doesn't appear on the network and there's no obvious reason why," **re-flash with extra attention to the password before debugging the network**. The cost of re-flashing is ~5 minutes; the cost of misdiagnosing as a network issue can be hours.
- ARP table breadth is a useful low-effort signal for client-isolation diagnosis. A network where you can see ~200 other devices is structurally not strictly isolated, regardless of what symptoms a single failed device might produce.

---

<a id="dl-029"></a>
### DL-029 — Mosquitto broker verified via loopback pub/sub

**Date:** 2026-05-31 · **Status:** Active

**Context.** Mosquitto was installed on the Pi in DL-027, but installation alone does not prove the broker actually routes messages between clients. The loopback pub/sub test exercises the broker's core function — accept a connection from a publisher, accept a connection from a subscriber, deliver published messages to subscribed clients — on the most controlled possible setup, two clients on the same host as the broker.

**Decision.** Mosquitto broker verified operational on the Pi for loopback traffic. The broker is approved for use as the project's MQTT broker. LAN-accessible and authenticated configurations are deferred to subsequent entries.

**Rationale.** Test methodology and result documented in `hub/02-mosquitto-install/README.md`. Three test messages were published from one SSH session and received instantly by a subscriber running in a second SSH session, both on the Pi. The test confirms the broker is actively routing — installation succeeded, the systemd service is healthy, the default configuration is sufficient for local-loopback operation, and no firewall or service-level misconfiguration blocks pub/sub.

**Why two SSH sessions, not one.** The pub/sub model is fundamentally between separate clients — a publisher and a subscriber that may not be aware of each other's existence. Testing both roles from a single shell would not exercise the broker's actual routing behavior in any meaningful way; it would only prove the binary executes. Two independent client connections to the same broker is the minimum honest test.

**What this verifies in concrete terms.**
- Mosquitto's daemon accepts client connections on `localhost:1883` (the default).
- The default configuration (no custom `mosquitto.conf` yet) permits publish, subscribe, and message routing.
- The broker exhibits expected near-zero latency between publish and delivery (the messages appeared in the subscriber's terminal instantly upon publish from the other session).

**What this does not verify.**
- LAN client reachability. The broker has not been bound to the Pi's LAN interface or `0.0.0.0`, nor has any non-Pi device attempted a connection. The next step is to add an explicit listener for the LAN interface, then verify with a third client running on the Mac.
- Authentication. The default configuration is open — any client that can reach the broker can publish and subscribe to any topic. For LAN-only development this is acceptable; before any external exposure (Cloudflare Tunnel, Tailscale, port forward), the broker must require authentication.
- Persistence across reboots. Whether `mosquitto.service` is enabled in systemd has not been confirmed. A power cycle test is the appropriate next verification.
- Topic-level access control. The default permits any client to subscribe to `#` (all topics), which has security implications when more devices join. Not relevant for the loopback test but worth noting.

**Implications for the next steps.**
- Before the Shelly Plug US Gen4 can be told to use this broker, the broker must be reachable from the LAN. That requires configuring `mosquitto.conf` to bind a listener to the appropriate interface.
- Before the broker is exposed beyond the LAN, authentication must be enabled.
- A separate decision will record the topic structure the project uses (`plant/sensors/...`, `plant/state`, `plant/commands/...`, etc.) when the first ESP32 client publishes real data. The existing topic plan from the project's earlier design discussions is still a draft until it's exercised by real firmware.

**Alternatives considered.** None — this is a verification outcome, not a design choice.

---

<a id="dl-030"></a>
### DL-030 — Mosquitto broker configured for LAN access with authentication

**Date:** 2026-06-02 · **Status:** Active

**Context.** DL-029 validated the broker for loopback traffic only. For the project's actual architecture — Shelly smart plug, ESP32 nodes, and the eventual Streamlit dashboard all connecting to the broker over the LAN — the broker must accept connections on its LAN interface, not just on `localhost`. Authentication is required because the LAN in question is the shared campus network (JSU_DEVICE) with hundreds of other devices.

**Decision.** Mosquitto broker configured to listen on `0.0.0.0:1883` with username/password authentication required. The broker is approved as the Phase 3 telemetry hub.

**Rationale — listener interface.** `0.0.0.0` (listen on all interfaces) was chosen over binding to a specific IP. The Pi receives its IP via DHCP and the IP may change across reboots or lease renewals on a network this size. `0.0.0.0` keeps the broker reachable regardless of which IP the Pi currently holds. Other devices find the Pi either by mDNS (`planthub.local`, which is flaky on JSU_DEVICE) or by the current IP. A static DHCP reservation will be requested from campus IT in a future conversation to make `10.6.19.139` (the current address) permanent; until then, the IP is treated as discoverable rather than hardcoded.

**Rationale — authentication.** `allow_anonymous false` enforced from the start, before any client connects. The broker is on a shared campus network with ~200 other devices, MQTT port 1883 is widely scanned, and the cost of adding auth later (after firmware has been written, after the Shelly has been paired, after the dashboard has been built) is substantially higher than the cost of doing it now (one extra config line, one extra command-line flag in client invocations). The initial MQTT username chosen was `basilpi` (mirroring the Pi user account name for simplicity); subsequently renamed to `basilmqtt` during DL-032 to remove naming collision with the Linux user, since the two identities serve different purposes and conflating them in firmware code is a likely source of confusion.

**Verification — three tests in increasing scope.**
1. **Anonymous rejected.** `mosquitto_sub` without credentials → immediate `Connection Refused: not authorised`. Confirms auth is enforced rather than bypassed.
2. **Authenticated loopback.** `mosquitto_sub`/`mosquitto_pub` with credentials, both on the Pi → messages flow correctly. Confirms the credential check accepts valid logins.
3. **External client.** `mosquitto_sub` on the Mac to the Pi's IP with credentials, `mosquitto_pub` on the Pi → messages flow across the LAN. **This is the architecturally meaningful test** — it proves the broker is reachable, authenticated, and operational from a device that is not the Pi.

All three tests passed.

**On the password file ownership puzzle.** During initial setup, the broker repeatedly failed to start with `status=13` (EACCES). Investigation revealed that `mosquitto_passwd -c` creates the file owned by `root:root`, but the broker daemon runs as the `mosquitto` user and needs read access. The naive fix (`chown mosquitto:mosquitto`) makes the broker happy but produces a deprecation warning from `mosquitto_passwd` saying future versions will refuse to load files not owned by root. The correct configuration is **owner `root`, group `mosquitto`, permissions `640`** — root retains write access, the broker reads via group membership, and no one else has access at all. Recorded in `hub/03-broker-config/README.md` so this isn't re-diagnosed next time.

**On the duplicate-key error.** First config attempt re-declared `persistence_location`, which is already set in the default `mosquitto.conf`. Mosquitto refuses to load configurations with duplicate keys and the broker fails to start. Recorded similarly. **General principle:** override settings in `conf.d/` only when the override is actually different from the default. Defaults are not problems to be solved by re-stating.

**On the rotated password.** During the verification session, the MQTT password was inadvertently captured in plain text in chat logs while pasting command output. Out of professional habit, the password was rotated to a fresh value after testing completed. This is recorded not because the exposure was high-risk (the broker is LAN-only, the chat is private, no exploitable surface was opened), but because the pattern is the one to internalize for systems where the stakes are real: when a secret might have leaked, rotate it.

**Implications for the next steps.**
- The Shelly Plug US Gen4 can now be configured to connect to `10.6.19.139:1883` with the `basilpi` username and the current password. The Shelly's MQTT support is built in; this is a configuration step in its web UI, not new code.
- ESP32 firmware can begin to integrate MQTT publishing for sensor data. The broker is ready to receive.
- The MQTT password used by both Shelly and ESP32 firmware must be stored as a secret — gitignored secrets file in firmware, never committed. The pattern: a `secrets.h` (or similar) per sketch, present locally, never tracked.

**What this work does not yet verify.**
- Reboot persistence. The broker is `enabled` in systemd but a full power-cycle test has not been done. Quick verification scheduled before the Shelly integration.
- Multi-client load. Only one external client (Mac) has connected at a time. Confidence that the broker handles multiple simultaneous connections is based on Mosquitto's general behavior, not direct test.
- Topic-level access control. Currently any authenticated client can publish or subscribe to any topic. Acceptable for a single-tenant LAN broker but worth tightening later if multiple users ever share the broker.
- TLS encryption. The broker speaks plain MQTT. Acceptable for LAN-only; required before any external exposure.

**Alternatives considered.**
- Bind only to the Pi's current LAN IP instead of `0.0.0.0`. Rejected — DHCP makes the IP a moving target.
- Allow anonymous connections for development, add auth later. Rejected — the cost of retrofitting auth after clients exist is meaningfully higher than configuring it correctly from the start.
- Use mTLS (mutual TLS) instead of username/password. Rejected for Phase 3 — substantial complexity for marginal gain on a LAN-only broker. May revisit at deployment hardening.

---

<a id="dl-031"></a>
### DL-031 — Shelly Plug US Gen4 paired and joined JSU_DEVICE

**Date:** 2026-06-02 · **Status:** Active. MQTT configuration is the next step (separate DL entry).

**Context.** The Shelly Plug US Gen4 is the project's grow-light controller per DL-010. It is the project's first commercial, off-the-shelf networked client of the Mosquitto broker. The project's two ESP32 nodes are still on the bench and not yet networked, so the Shelly is the first opportunity to validate the broker's authenticated LAN access path (DL-030) with a real third-party MQTT client rather than command-line test tools.

**Decision.** Shelly Plug US Gen4 successfully paired, joined JSU_DEVICE WiFi, and named "basilplug." Current IP on JSU_DEVICE: `10.6.17.32`. The plug is approved as the project's grow-light controller and is ready for MQTT configuration.

**Pairing process and what was learned.**

The initial pairing attempt failed at the Shelly Smart Control app's "Add Device" step despite the app being able to discover the plug. Two factors were involved, both worth documenting:

- **Provisioning window expiry.** Shelly firmware 1.7.5+ (which this unit ships with) only accepts new pairing requests during a 15-minute window after power-on. The window had likely expired between unboxing the plug, downloading the mobile app, and signing in to a Shelly cloud account. Resolved by unplugging the plug and re-applying power to restart the window.
- **Prior HomeKit auto-pairing.** On first power-up before any app was installed, the plug auto-paired to the developer's iPhone via Apple Home (HomeKit). HomeKit broadcasts a setup code by default on first boot; an iPhone signed into iCloud and on the same local network discovers and adds it automatically. This is convenient for the consumer use case but conflicts with re-pairing via a different app: the Shelly Smart Control app treats a plug that already has a WiFi association as "already provisioned" and refuses to complete its own setup flow. The Apple Home control continued to work because HomeKit's local-network protocol is independent of WiFi credentials in the way the Shelly Smart Control app expects.
- **Resolution.** Factory reset via the standard "hold button for ~10 seconds" procedure. After reset, the LED flashed blue (provisioning mode), and re-pairing via the Shelly Smart Control app succeeded immediately. Manual typing of the WiFi password (no autofill, no paste) was used per Shelly's documented advice, though it is unclear whether that step was necessary or just well-advised hygiene.

**On the HomeKit-vs-MQTT relationship.** Configuring MQTT on the Shelly will not disable HomeKit; the two protocols coexist on the device. After the next DL entry covers MQTT setup, the plug will be controllable through three independent paths: the Shelly app (cloud or LAN), HomeKit (if re-added to Apple Home post-reset), and MQTT (our broker). For this project's automation logic, only the MQTT path matters; the others are conveniences available to a human operator.

**Network observations.**
- JSU_DEVICE supports 2.4 GHz WiFi. The Shelly's 2.4-GHz-only radio joined without issue, ruling out the band-mismatch concern raised in DL-028's criteria check.
- The plug received a DHCP-assigned IP (`10.6.17.32`) in a different subnet octet than the Pi (`10.6.19.139`), confirming that JSU_DEVICE assigns IPs from a large pool. Devices may not always be in the same /24, but the /16 subnet still puts them in the same broadcast domain, which is what matters for MQTT discovery.
- This is the third device (after the Mac and the Pi) to successfully use JSU_DEVICE for project-relevant traffic, fully resolving DL-028's deferral.

**What this entry does not yet record.**
- MQTT configuration on the Shelly (broker IP, credentials, topic prefix). That is the next DL entry, after the Shelly's web UI configuration is done and verified end-to-end.
- The grow-light's actual electrical load. The Shelly is currently plugged into a power strip with no load attached to it; the grow light will be plugged into the Shelly only after MQTT control is confirmed working.
- Static DHCP reservation. Both the Pi and the Shelly are currently on DHCP-assigned IPs; if either reboots, the IP may change. Worth requesting from campus IT eventually; not blocking today.

**Lessons worth keeping.**
- Consumer IoT devices often auto-pair to platform-specific ecosystems on first power-up. This is usually harmless but can interfere with re-pairing through a different application, with no clear error message indicating why. Factory reset is the standard recourse.
- Firmware-imposed provisioning windows are a real failure mode that looks identical to network or app issues. When pairing fails inexplicably, check the device's firmware behavior documentation for time-bound provisioning states before blaming the network.

**Alternatives considered.** None — the Shelly is already chosen per DL-010, and the pairing process is dictated by the device's firmware.

---

<a id="dl-032"></a>
### DL-032 — Shelly Plug US Gen4 validated as MQTT client; MQTT username renamed to `basilmqtt`

**Date:** 2026-06-02 · **Status:** Active

**Context.** Following the broker LAN configuration in DL-030 and the Shelly device pairing in DL-031, this entry covers the actual MQTT integration: configuring the Shelly to publish to and subscribe from the project's Mosquitto broker, validating bidirectional control over the LAN, and refining the username scheme based on practical experience. The Shelly is the project's first commercial MQTT client and proves the broker is usable by real devices, not just command-line test tools.

**Decision.** Shelly Plug US Gen4 is fully integrated with the project's MQTT broker. The plug publishes its status and event stream to topics under `plant/grow-light/` and responds to control commands sent to its command topics. The integration is approved for use; the next-step ESP32 firmware can model its broker-client behavior on this same pattern.

**Rationale — MQTT integration choices.**

- **Topic prefix `plant/grow-light/`.** Hierarchical and human-readable. The trailing slash convention lets us subscribe to `plant/grow-light/#` for everything the plug emits, or to specific sub-topics like `plant/grow-light/status/switch:0` when only the relay state matters. Picking the prefix at the device boundary (configured on the Shelly itself) means the broker stays prefix-agnostic; future devices can have their own prefixes (`plant/sensors/`, `plant/state/`, `plant/commands/`) without any broker-side changes.
- **Connection type: No TLS.** Plaintext MQTT on port 1883. Acceptable because the broker is LAN-only and JSU_DEVICE is not the public internet. If the broker is ever exposed externally (Cloudflare Tunnel, port forward, etc.), TLS becomes mandatory.
- **Enable 'MQTT Control', RPC over MQTT, RPC status notifications, generic status updates** — all enabled. These expose the Shelly's full RPC interface over MQTT, which lets the eventual Phase 2 firmware do more than just toggle the relay: it can read live electrical readings (voltage, current, power, frequency), query the device's system status, schedule on/off via the Shelly's own scheduler, and receive event notifications when anything changes. Over-broad for what the project strictly needs today, but the marginal cost of enabling them now is zero and the optionality is valuable.
- **Cloud connection left enabled.** The Shelly also maintains its own connection to Shelly Cloud, which is unrelated to our broker. Disabling it would require explicitly turning off cloud control in the Shelly settings; the marginal benefit (slightly less network chatter, slight privacy improvement) does not justify the loss of the Shelly mobile app's remote-control feature, which is a useful operator convenience. Cloud control coexists with MQTT control without interfering.

**Verification — bidirectional control.**

The integration was validated end-to-end with two tests, both run from the developer Mac (not the Pi), simulating how the eventual ESP32 firmware will interact with the plug:

- **Receive (Shelly → broker → external client).** Subscribed to `plant/grow-light/#` from the Mac. Within seconds of the Shelly's reboot, observed `plant/grow-light/online true`, `plant/grow-light/status/mqtt {"connected":true}`, `plant/grow-light/status/switch:0 {...}` with full electrical readings, and a continuous stream of `plant/grow-light/events/rpc` notifications. Confirms the plug publishes its complete state and event stream as configured.
- **Send (external client → broker → Shelly).** Published `'off'` to `plant/grow-light/command/switch:0` from the Mac. Observed the Shelly's relay physically toggle off (LED change, web UI state update), and a corresponding `status/switch:0` message reflecting `"output":false`. Repeated with `'on'`. Confirms the plug receives commands and acts on them.

Both tests were also repeated after physically moving the Shelly from the developer area to its intended location near the plant, confirming WiFi coverage and broker reachability at the deployment location.

**Username rename: `basilpi` → `basilmqtt`.**

The initial MQTT username chosen in DL-030 was `basilpi`, mirroring the Pi's Linux user account name. In practice, having the same name for two unrelated identities — the Linux user (used for SSH, sudo, file ownership) and the MQTT credential (used by MQTT clients) — proved cognitively heavy. The two are completely independent: they have different passwords, are used in different contexts, and have no functional relationship beyond convention. Conflating them in firmware code would also be a likely source of confusion: a developer reading "basilpi" in an ESP32 sketch might reasonably assume it refers to the Linux user, when in fact it refers to the MQTT credential.

Renamed via:

- `sudo mosquitto_passwd /etc/mosquitto/passwd basilmqtt` (add new user with new password)
- `sudo mosquitto_passwd -D /etc/mosquitto/passwd basilpi` (delete old user)
- Updated the Shelly's MQTT username field in its web UI from `basilpi` to `basilmqtt`

After both ends were updated and the Shelly rebooted, the integration resumed normally. Verified by subscribing to `plant/grow-light/online` from the Mac using the new credentials and observing `true` within ~30 seconds.

**On the rotations.** Four password rotations occurred during the integration session — each triggered by a different visible exposure (screenshot, terminal paste, command-line argument). The cumulative cost was minimal (~3 minutes per rotation), but the recurrence revealed a workflow problem: passing `-P 'password'` on the command line means the password ends up in shell history, terminal output, and anything pasted from that terminal. The disciplined response is not just rotation but eliminating the exposure surface.

**Adopted workflow — credentials in a sourced environment file.** Created `~/.mqtt/plant-broker.conf` on the developer Mac with file permissions `600`. The file contains two lines:

```text
export MQTT_USER=basilmqtt
export MQTT_PASS='current-password'
```

Sourced manually at the start of each session via `source ~/.mqtt/plant-broker.conf`, then referenced in commands as `-u "$MQTT_USER" -P "$MQTT_PASS"`. Pasted commands now show literal variable names (`$MQTT_USER`, `$MQTT_PASS`) rather than the actual values, eliminating the most common exposure vector.

The file is deliberately **not** added to `~/.zshrc` for automatic loading. Auto-loading would put the credentials in the environment of every program run on the machine, which is a broader exposure than the project requires; the trivial cost of typing `source ~/.mqtt/plant-broker.conf` once per session is worth the security boundary. For frequent use, a `mqtt-load` alias in `~/.zshrc` is acceptable since the alias itself does not contain credentials.

`~/.mqtt/plant-broker.conf` lives only on the developer Mac. It is not committed to the repo and is not on the Pi. On the Pi, the broker reads credentials from `/etc/mosquitto/passwd` (root-owned, mosquitto-group-readable, 640) — that file is also not committed and is regenerated locally per the procedure in `hub/03-broker-config/README.md`. The pattern for Phase 2 ESP32 firmware will be analogous: a `secrets.h` file present locally per sketch, listed in `.gitignore`, never committed.

**Implications for the next steps.**

- The ESP32 firmware to be developed in Phase 2 will use the same broker (`10.6.19.139:1883`), the same authentication mechanism (`basilmqtt` + current password), and a topic structure parallel to the Shelly's. Suggested ESP32-side prefixes: `plant/sensors/` for sensor publishes, `plant/state/` for the firmware's state-machine state, `plant/commands/` for inbound commands. Final topic structure will be locked in a future DL when the firmware is actually being written.
- A dashboard or data-logger on the Pi (Python service, Streamlit app) will subscribe to `plant/#` to receive everything from all devices. Subscribe-only consumers do not require a separate MQTT user; they can use `basilmqtt` until the project ever needs role-based topic ACLs.
- The Shelly's full RPC stream is now consumable by any Phase 2 component that wants live electrical readings — useful both for monitoring (energy use of the grow light over time) and for closed-loop verification (firmware can confirm the grow light actually drew power after issuing an ON command).

**What this entry does not yet record.**

- Plugging the actual grow light into the Shelly. The plug has been controlled empty so far. Once the grow light is physically connected, a quick verification that the relay actually switches the load (and that power readings reflect the load) will close out the deployment readiness for this subsystem.
- Topic ACLs. Currently any authenticated client can publish or subscribe to any topic. Acceptable for a single-tenant LAN broker; revisit if the broker ever serves multiple uses.
- Static DHCP reservation for either the Pi or the Shelly. Both currently use DHCP-assigned IPs; if either reboots and gets a new IP, the broker connection still works (because the Shelly initiates outbound to the Pi's IP), but the Mac's web access to the Shelly's UI would need the new IP. Worth requesting from campus IT eventually.

**Alternatives considered.**

- Use the Shelly's cloud relay instead of a direct MQTT integration. Rejected — the project's whole premise is local operation independent of any cloud service, and cloud relays add latency, dependency, and a layer of trust that is not justified for a local automation.
- Configure the Shelly via the mobile app rather than the web UI. The mobile app does expose MQTT settings but with less detail; the web UI was strictly better for this kind of integration work.
- Disable HomeKit on the Shelly to avoid dual-control surfaces. Rejected — HomeKit costs nothing to leave running and provides a useful operator-convenience path that doesn't interfere with MQTT in any observable way.

---

<a id="dl-033"></a>
### DL-033 — Pi power architecture: dedicated USB-C supply for permanent independent operation

**Date:** 2026-06-03 · **Status:** Active

**Context.** Throughout the hub bring-up (DL-027 through DL-032), the Raspberry Pi was powered from the developer's Mac via USB-C. This is convenient during initial setup but architecturally untenable: the Pi is the project's MQTT broker, the broker must be available 24/7 for the Shelly and the eventual ESP32 nodes to reach it, and the developer's Mac is portable and frequently away from the lab. Cutting Mac power means cutting the broker. The "Pi as broker" decision (DL-027) is meaningless without a power architecture that lets the Pi run independently.

**Decision.** The Pi is powered by a dedicated **CanaKit DCAR-RSP-3A5C** wall adapter: 5.1V at 3.5A output over a captive USB-C cable. The Pi now runs continuously, independent of the developer's Mac. This is the project's first deployment-ready hardware decision — the Pi is no longer a portable component.

**Rationale.**

- **The 5.1V output is intentional.** USB-C cables drop a measurable amount of voltage across their length under current load. A supply rated 5.0V at the wall may deliver only 4.7–4.8V at the Pi's input under sustained load, which trips the Pi's under-voltage warning and triggers conservative throttling. Pi-specific supplies output 5.1V at the wall to compensate, landing closer to 5.0V at the board. This is one of the most common silent failure modes for Pi installations — a generic 5V/3A supply often produces "works fine, sometimes throttles for no reason" behavior that is mistakenly attributed to software.
- **3.5A is comfortably above the Pi 4's 3A minimum** rating. Headroom matters because the Pi's instantaneous current draw spikes during boot, USB peripheral attachment, and high-CPU operations. A supply running near its limit ages faster and is more prone to under-voltage events during transients.
- **Captive cable** removes one variable (a flaky third-party USB-C cable could otherwise be the difference between stable and unstable). Means no separate cable purchase and no ambiguity about whether the cable is rated for the load.
- **CanaKit is the same designer/spec as Raspberry Pi's official PSU.** Both target the same 5.1V/3A Pi 4 spec. CanaKit's offering came with the Pi kit; no premium for switching to "official."

**Alternative supply rejected.** A second adapter was available — an Onn brand 2.1A wall charger (5V/2.1A). Rejected because the Pi 4 requires a 3A minimum supply. Using a 2.1A supply would have produced the silent under-voltage symptoms above. Recording the rejection here because "is this charger good enough?" is a recurring question worth a definitive answer: **no charger below 3A at 5V should ever be used with a Pi 4, regardless of the device claims about USB Power Delivery or fast-charging capability.**

**Deployment readiness implications.**

- **The Pi is now treated as a permanent fixture.** It stays plugged in, runs the broker continuously, survives developer travel and Mac unavailability. This was the unstated assumption behind every earlier hub-related DL but was not actually true until this point.
- **The broker is now able to maintain persistent connections** to the Shelly Plug US Gen4 and the eventual ESP32 nodes without periodic interruption. The Shelly's `online/offline` last-will signaling is now meaningful — going offline now indicates the *Shelly* lost connection, not the broker.
- **Overnight uptime test.** The Pi was left running overnight on the new power supply. Confirmed reachable the next morning (`ping -c 2 10.6.19.139` returned cleanly), broker still active. Single overnight is not a long-term stability test, but it establishes the baseline.

**What this entry does not yet record.**

- **Battery backup / UPS.** Campus power is not guaranteed stable. A brief outage will cause the Pi to reboot, briefly disconnecting the broker. Acceptable for a research/portfolio project; a real deployment would want a small UPS (or a Pi UPS HAT) to ride through outages and shut down cleanly during extended ones. Worth budgeting for, not blocking.
- **Power monitoring.** The system does not currently know whether *the Pi itself* is being powered correctly — it can only know it is currently running. Under-voltage events are logged by the kernel and visible via `vcgencmd get_throttled`, but no alerting is set up. If the supply ever degrades, the first symptom will be unexplained reboots; the diagnosis path would be checking the throttled counter and inspecting recent kernel logs.
- **Surge / lightning protection.** The Pi is plugged into a Belkin surge-protected power strip (visible in earlier deployment photos), which provides basic surge protection. Beyond that, the project is on whatever the building's electrical infrastructure provides.

**Alternatives considered.**

- **PoE HAT** (Power over Ethernet). Cleaner cable management — a single Cat5/6 cable delivers both network and power. Rejected for now because the project uses WiFi, not Ethernet; introducing PoE would require either an unmanaged switch with PoE injection or a PoE injector module, all for a problem that doesn't currently exist. Worth revisiting if the project ever moves to a wired-network configuration.
- **Continue Mac-powered.** Rejected because incompatible with autonomous operation, which is the entire point of the broker.
- **Battery / power bank.** Rejected for primary operation because Pi 4 power draw (2–5W typical, more under load) exceeds what's practical for indefinite operation on consumer power banks. Acceptable as an emergency fallback during brief moves.

---

<a id="dl-034"></a>
### DL-034 — ESP32-CAM bench validation deferred pending hardware replacement

**Date:** 2026-06-03 · **Status:** Active. Camera node deferred until known-good hardware is acquired and validated.

**Context.** The ESP32-CAM is the project's vision node per the original architecture — a separate camera-equipped MCU intended to capture periodic images of the plant for monitoring purposes. It is the only remaining unvalidated Phase 1 component after the user-feedback subsystem (DL-025), the leak sensor (DL-026), and the broker integrations (DL-029 through DL-032) all completed successfully. A bench-validation session was attempted to close out Phase 1.

**Decision.** ESP32-CAM bench validation is **explicitly deferred**, not abandoned, pending acquisition of known-good replacement hardware. The remaining Phase 1 inventory is closed at **11 of 12 components validated** with the camera node tracked separately.

**Rationale — what was tried.**

The session attempted standard ESP32-CAM bench bring-up with a USB-to-TTL programmer driving the bare ESP32-CAM module. Wiring followed the well-documented pattern:

- FTDI VCC (5V) → ESP32-CAM 5V
- FTDI GND → ESP32-CAM GND
- FTDI TX → ESP32-CAM U0R (RX)
- FTDI RX → ESP32-CAM U0T (TX)
- Jumper from ESP32-CAM IO0 to GND (flashing mode)

Two USB-to-TTL programmers were tested: a generic red breakout board (initial attempt) and an FT232-based blue programmer (second attempt). Both were correctly enumerated by macOS (`/dev/cu.usbserial-A5069RR4` and `/dev/cu.usbserial-B0046FJF` respectively). The platformio.ini was correctly configured for the AI-Thinker ESP32-CAM target, and the project compiled cleanly to a valid binary (`firmware.bin`, 11.2% flash used) on every attempt.

The upload step consistently failed with `Failed to connect to ESP32: No serial data received` after esptool exhausted its sync retry attempts. This indicates the chip was silent on its TX line — either not running, or running but not transmitting bootloader handshake responses.

**Diagnostics performed (all failed to identify a single cause).**

- **Wiring continuity** verified with multimeter — both 5V to 5V and IO0-to-GND connections measured continuous, no opens or shorts.
- **TX/RX swap test** — wires intentionally swapped, then restored. Same failure mode both ways, ruling out an obvious crossover error.
- **Upload speed reduction** — `upload_speed` dropped from 460800 to 115200 to rule out timing issues with the slower FTDI. No change.
- **PlatformIO reset-flag adjustments** considered (`--before=no_reset`, `--after=hard_reset`) per online troubleshooting guides, but not all permutations were exhausted.
- **Spare ESP32-CAM swapped in**, kept identical wiring. **Same failure on both boards** — the strongest signal that the issue is not the individual board but something in the common setup.
- **Multimeter measurement of the 3.3V rail** while the FT232 was powering the board read **3.9V**. The ESP32 chip is rated to 3.6V absolute maximum. If this reading was accurate and sustained, both chips may have been damaged during the diagnostic sessions today. (The reading was taken once and not repeated under controlled conditions, so it is one data point, not a confirmed diagnosis.)

**Honest assessment.** The combination of:
- Two boards failing identically with two different programmers
- An anomalous 3.9V reading on the 3.3V rail
- A pattern of "compile succeeds, flash fails at sync"

…does not point to a single mechanical fault we can fix. It points to either (a) both ESP32-CAM units were marginal or defective from the start (plausible — they came from the same lot, and one was unused stock), (b) today's 3.9V exposure damaged them during testing, (c) something subtler in the FTDI-to-board interaction we did not isolate, or (d) some combination. Without a known-good ESP32-CAM as a reference, we cannot distinguish among these explanations.

**Path forward.**

Order replacement hardware before resuming. Specifically considering:

1. **ESP32-CAM + ESP32-CAM-MB programmer combo** from a reputable Amazon seller (HiLetgo, AITRIP, DIYables). The MB programmer is a snap-on USB dock with built-in CH340 USB-to-serial, auto-reset, and auto-flash buttons. It eliminates the wiring and timing failure modes that consumed today's session.
2. **Adafruit ESP32-CAM** as a known-quality alternative — more expensive but zero ambiguity about authenticity.
3. **Seeed Studio XIAO ESP32-S3 Sense** as a platform alternative — built-in camera, native USB-C programming (no FTDI required at all), modern successor to the ESP32-CAM. Slightly different software libraries; some non-trivial pin and config differences from the AI-Thinker, but eliminates an entire class of failure modes by design.

Decision on which to order is deferred to a separate session focused on the purchase. Until the replacement arrives and validates cleanly, the camera node is treated as a known gap in the project's bench-validation inventory.

**What is committed despite the failure.**

- `firmware/test-sketches/11-esp32-cam/platformio.ini` — the working PlatformIO configuration for the AI-Thinker ESP32-CAM target. Valid configuration; the build succeeded. Kept in the repo so the next attempt has a starting point.
- `firmware/test-sketches/11-esp32-cam/src/main.cpp` — the minimal bench-test sketch (camera initialization + frame capture, no WiFi, no MQTT). Valid code; compiled cleanly. Did not run because the upload never succeeded, so the sketch is *unvalidated by execution* — important caveat.
- `docs/images/esp32-cam-ftdi-wiring.png` — photo of the wiring used during the session. Documents the setup that did not work, which is useful diagnostic context for the next attempt.

These artifacts are committed because they represent real, valid engineering work that should not be lost. The DL entry above makes clear they did not result in validation.

**What this entry does not commit to.**

- A specific replacement purchase.
- A timeline for resuming ESP32-CAM work.
- Whether the camera node will ultimately use AI-Thinker hardware or a different platform (XIAO ESP32-S3 Sense, etc.). That decision is part of the next session.

**Lessons worth keeping.**

- **A 3.6V-rated chip is unforgiving.** When voltage measurements are out of spec, stop immediately and re-check before applying more power. Repeated power-on attempts at out-of-spec voltage can cumulatively damage the chip. Continuing to debug "why won't this respond" without first confirming the supply is in spec wastes both time and components.
- **Two boards failing identically is a setup problem, not a board problem.** When the second board behaved identically to the first, it should have prompted an earlier pivot to questioning the common variables (FTDI current capacity, wiring, supply quality) rather than continued attempts on the same path.
- **Compile success is not flash success.** A valid binary that never gets uploaded is functionally equivalent to no work. Reading the actual terminal output (not just "PlatformIO ran") matters.
- **Bench-validation discipline scales to "could not validate."** This entry is materially the same shape as the successful DL entries — context, what was tried, what was learned, what remains — because the work is the same kind of work. Failure cases are part of engineering, not anti-engineering.

---

<a id="dl-035"></a>
### DL-035 — Phase 3 hub services kickoff: Python listener, SQLite, dashboard

**Date:** 2026-06-03 · **Status:** Active. Kickoff entry — implementation work begins this session.

**Context.** With the broker fully validated (DL-030) and a real MQTT client publishing telemetry (DL-032), the data flowing through the broker is currently *unobserved* — nothing on the Pi reads, persists, or visualizes the Shelly's status stream. The Phase 3 hub services close this gap: a Python listener subscribes to project topics and writes them to SQLite, and a Streamlit dashboard reads from SQLite to present live system state in a browser. Together they make the project observable.

**Decision.** Begin Phase 3 hub services this session with the Python listener + SQLite layer. Streamlit dashboard follows once the listener is collecting data. Each layer gets its own commit; nothing is done as one monolithic change.

**Rationale — architectural choices.**

- **Python on the Pi**, not on the developer Mac. The hub services need to run continuously alongside the broker, so they belong on the Pi. The developer Mac is portable and frequently away from the bench.
- **SQLite**, not a heavier database (PostgreSQL, InfluxDB, etc.). Single-file storage, zero administration, plenty fast for one-Hz-ish sensor telemetry from a handful of devices. A real production deployment with hundreds of nodes would warrant a time-series database; this project is one plant.
- **Streamlit**, not a custom Flask app or a heavy framework. Streamlit is purpose-built for read-only dashboards backed by Python data sources. It produces a working web app from short scripts, which is the right tool for this scale of project.
- **Subscribe-only consumer pattern.** The listener publishes nothing back to the broker. It only reads. This keeps the data flow direction unambiguous: devices → broker → listener → SQLite → dashboard. The firmware-side decision-making (state machine, fault handling) stays on the WROVER; the Pi is purely an observer until later integration work requires otherwise.

**Topic structure plan (subject to refinement during implementation).**

| Topic prefix | Purpose | Source |
|---|---|---|
| `plant/grow-light/#` | Shelly Plug US Gen4 telemetry | already publishing (DL-032) |
| `plant/sensors/#` | ESP32 WROVER sensor publishes | future Phase 2 firmware |
| `plant/state/#` | WROVER state-machine state | future Phase 2 firmware |
| `plant/commands/#` | inbound commands to WROVER | future Phase 2 firmware |
| `plant/camera/#` | image metadata / triggers | future ESP32-CAM firmware (deferred per DL-034) |

The listener subscribes to `plant/#` and routes incoming messages by topic prefix into appropriate SQLite tables.

**Implementation order.**

1. Python venv on the Pi for hub service dependencies (paho-mqtt, sqlite3 from stdlib, streamlit).
2. SQLite schema for the topic categories above.
3. Listener script that subscribes, parses, writes. Tested initially against the Shelly's existing publishing — that's a live data source we already have.
4. Listener as a systemd service so it survives reboots like the broker does.
5. Streamlit dashboard reading from SQLite. Initial scope: grow-light status, recent power readings, system uptime.
6. Streamlit as a second systemd service.

Each step gets a commit. Each step has its own README under `hub/04-listener/`, `hub/05-dashboard/`, etc.

**What this entry does not commit to.**

- The exact SQLite schema. That gets locked in when the schema is actually written, with whatever pragmatic adjustments emerge during implementation.
- Specific dashboard layout. That gets iterated based on what the data actually looks like.
- Authentication for the dashboard. The Streamlit app will initially be LAN-accessible without authentication, same security model as the broker. Adding auth is a future hardening step.
- Remote access. Cloudflare Tunnel or Tailscale (per the original project plan) is deferred until the LAN-side dashboard is working and the question "is this even useful enough to expose externally?" can be answered honestly.

**Alternatives considered.**

- **No persistent storage, dashboard reads live from MQTT.** Rejected — loses all history, can't show trends, can't survive page reload.
- **InfluxDB + Grafana** instead of SQLite + Streamlit. Rejected — substantially more setup and operational overhead for a project of this scale; useful at the "many nodes, long history, multi-user dashboarding" tier but premature here.
- **Skip the listener, just have Streamlit subscribe directly.** Rejected — the listener-as-persistence separation is exactly what makes the dashboard restart-safe and history-aware. Conflating the two would create reliability problems on the first browser refresh.

**Implementation status as of 2026-06-03.**

The listener and SQLite schema described above were implemented and validated end-to-end this session. Specifically:

- Python virtual environment created at `~/plant-hub/venv` on the Pi with `paho-mqtt` installed
- Six-table schema written to `~/plant-hub/schema.sql` and applied via `sqlite3 plant.db < schema.sql` — all tables created with the indexes and foreign keys as designed (foreign keys enforced per-connection via `PRAGMA foreign_keys = ON` in the listener)
- Listener written to `~/plant-hub/listener.py` (~270 lines), subscribed to `plant/#` and ran for ~10 minutes against the live Shelly publishing
- Real data captured into the database: continuous voltage/current/power/frequency/temperature/cumulative-energy readings in `sensor_readings`; grow-light state changes (init/on/off) in `actuator_events`; online/offline status in `system_status`; raw archive of every message in `mqtt_messages`
- Operator commands (mosquitto_pub to turn the grow light on/off) round-tripped correctly: command → broker → Shelly → relay closes → status published → listener observes → row written to `actuator_events` with `source="mqtt"`
- Graceful shutdown (SIGINT/SIGTERM) updates `runs.ended_ts` correctly, verified across multiple runs

**Friction worth recording.**

- A typo in the MQTT password during environment-variable setup caused ~20 minutes of false-trail debugging (initially attributed to paho-mqtt vs mosquitto_sub protocol differences, MQTT 5 vs 3.1.1, broker ACLs, etc.). Root cause was a single-character typo introduced via `read -s` silent input. Fix in this session: switched to an alphanumeric password that can be re-typed accurately under silent-input conditions. Long-term fix: credentials will live in gitignored config files, not be typed at the shell, once the listener becomes a systemd service.
- The Shelly's UI hides stored passwords on page reload — even with the show-password eye icon — for security. There is no way to re-verify a stored Shelly password by inspection; only by testing whether authentication succeeds. Worth remembering for future credential rotations.
- The `mosquitto_passwd` command emits a warning about the password file group ownership ("group is not root. Future versions will refuse to load this file"). The current ownership (`root:mosquitto 640`) is intentional per DL-030 — the broker process needs group-read access to validate credentials. The warning may eventually become an error in newer mosquitto versions, which will require a different ownership scheme; not a blocker today.

**Committed in this session.**

- `hub/04-listener/schema.sql` — the six-table schema, idempotent
- `hub/04-listener/listener.py` — the Python service
- `hub/04-listener/README.md` — setup procedure, run-identifier rules, example queries

**Still pending — next session(s).**

- Convert the listener into a systemd service so it survives reboots like the broker does
- Streamlit dashboard reading from the SQLite database
- Then a separate DL noting "Phase 3 hub services complete"

---

<a id="dl-036"></a>
### DL-036 — Listener promoted to systemd service with EnvironmentFile credentials

**Date:** 2026-06-04 · **Status:** Active. Listener now runs continuously as a system service.

**Context.** DL-035 implemented the Python listener as a manually-launched script. That was correct for development — you can run it under your shell, watch logs scroll, Ctrl+C when done. But it makes the listener exactly as available as a developer happens to be: closing the SSH session also closes the listener, every Pi reboot loses the listener, and there is no automatic recovery if the listener crashes. The hub's data-collection role is supposed to be 24/7, the same way the broker is 24/7. The listener needs to be promoted from "script the developer runs" to "service the operating system runs."

**Decision.** The listener now runs as a systemd service named `plant-listener.service`. It starts at boot after `mosquitto.service` and the network are ready, restarts itself on crash with a 10-second backoff, runs as the `basilpi` user (not root), and loads MQTT credentials from a root-only file at `/etc/plant-hub/credentials`. The service unit is committed to the repo at `hub/05-listener-service/plant-listener.service` alongside the procedure for installing it on a fresh Pi.

**Rationale — service unit design.**

- **`After=network-online.target mosquitto.service` + `Requires=mosquitto.service`.** The listener cannot do its job without the broker; making the dependency explicit means systemd will not start the listener until mosquitto is up, and will fail loudly if mosquitto disappears, rather than silently looping reconnect attempts. `network-online.target` covers the JSU_DEVICE WiFi being available; without this, the listener would race the WiFi association at boot.
- **`User=basilpi`, not root.** The listener does nothing that needs root privilege. It reads from the broker, writes to a SQLite file in `~basilpi/plant-hub/`, and reads its credentials from a root-readable env file. Running as a non-privileged user limits the blast radius if the Python code is ever compromised — a credential leak doesn't become a root-shell leak.
- **`Restart=on-failure` with `RestartSec=10`.** Crashes (paho-mqtt protocol error, OOM, transient SQLite lock) get an automatic restart after a 10-second backoff. The 10 seconds is deliberately long enough to (a) avoid hammering a broken broker with reconnect attempts during a real outage, and (b) leave time for an operator to notice and intervene before a hot-loop restart cycle hides the underlying problem. Not `Restart=always` — clean exits (e.g., the listener choosing to terminate) should stay terminated, not be force-revived.
- **`EnvironmentFile=/etc/plant-hub/credentials`.** Credentials live in a file owned by `root:root` with permissions `600`. systemd reads the file at service-start time, exports the variables into the listener's environment, and the listener picks them up via `os.environ` exactly as in the manual-run workflow. The credentials file is *not* committed to the repo (`/etc/` is outside the repo entirely); the repo only commits the unit file that *references* the path.
- **`StandardOutput=journal` + `StandardError=journal`.** Listener log output goes to the systemd journal, queryable via `journalctl -u plant-listener`. This replaces the previous workflow of "watch the listener's stdout in a terminal" with a structured, time-ordered, size-capped log store that the OS manages automatically. Existing Python `logging` calls work unchanged — they write to stdout/stderr, which systemd intercepts.
- **`SyslogIdentifier=plant-listener`.** Makes the journal entries readable: each line is prefixed with `plant-listener[PID]:` so the source is unambiguous when multiple services are logging concurrently.

**Rationale — credentials in `/etc/plant-hub/credentials`.**

The DL-035 development workflow had the operator set `MQTT_USER` and `MQTT_PASS` in the shell before running `python listener.py`. That was acceptable for ad-hoc bench work, but for a permanent service it has problems: the credentials would have to be set in the listener's parent process at startup, which means either a shell wrapper, hard-coded values in the service file, or an EnvironmentFile.

EnvironmentFile is the standard pattern and the one chosen here. A few specific properties of `/etc/plant-hub/credentials`:

- **Path under `/etc/` rather than `/home/basilpi/`.** `/etc/` is the conventional location for system-level configuration; using it signals that this file belongs to the system, not to any one user. It also keeps the credentials out of any user's home directory backup.
- **Directory mode `700`, file mode `600`, owned by `root:root`.** Only root can read the file. systemd reads it at service start because systemd itself runs as root. The listener process — running as `basilpi` — never reads the file directly; it inherits the environment variables systemd exports. So even compromising the listener wouldn't directly expose the file.
- **EnvironmentFile syntax, not shell.** Lines are `KEY=VALUE`, no `export`, no quotes around values, no comments after `#` (systemd is stricter than bash here). This is a small but real footgun — pasting in shell-style `export MQTT_USER="basilmqtt"` would break.
- **Includes `RUN_PHASE=phase3_hub_service`.** This is non-credential but useful: it changes the listener's auto-generated `run_id` prefix from `auto_...` to `phase3_hub_service_...`, so the runs table tells the truth about which kind of run it is. Putting it in the env file means we don't have to remember to set it manually.

**Verification — auto-restart actually works.**

`systemctl status` reporting `Active: active (running)` is a static check — it only confirms the service is currently up. The harder question is whether systemd will recover from an unexpected death. To test:

```text
sudo systemctl show plant-listener.service --property=MainPID
  MainPID=4031
sudo kill -9 4031
# Wait 15 seconds (RestartSec + buffer)
sudo systemctl show plant-listener.service --property=MainPID
  MainPID=4064
```

Different PID confirms systemd noticed the death, observed the 10-second restart delay, and started a new instance. The `runs` table also shows two rows after this exercise — the original (no `ended_ts`, because SIGKILL bypasses the listener's graceful shutdown handler), and the restart (no `ended_ts` either, because it's still running). The crashed run's missing `ended_ts` is preserved as a forensic signal, not papered over.

**Implications and what changes for the project.**

- **The listener is no longer tied to a developer session.** Closing all SSH connections, walking away from the lab, restarting the Pi — none of these stop data collection any more.
- **The runs table is now noisier.** Every Pi reboot starts a fresh run; every service restart (crash or planned) starts a fresh run. This is the right behavior — each run is a distinct continuous-collection window — but it means analyzing data "across all runs since deployment" needs to ignore the run boundaries unless they matter (which they usually don't for telemetry).
- **Credentials are no longer typed at the shell.** This unblocks the password-rotation policy noted at the end of last session: from here on, the MQTT password lives only in `/etc/plant-hub/credentials` and the Shelly's stored configuration. Operators rarely type it. When we rotate, the procedure is: update the broker, edit the env file, restart the service, update the Shelly. Four steps, no shell history exposure.

**What this entry does not commit to.**

- **No log retention policy.** systemd journal does its own size-capped rotation; if the Pi runs out of disk for any reason, the journal is the first thing to get trimmed. For a long-running deployment, we'd want explicit retention rules. Not blocking.
- **No alerting if the service fails.** If the listener enters a crash-loop or fails repeatedly, no one is notified. The dashboard (Streamlit, coming next) will eventually surface "no data in the last N minutes" as a visible signal.
- **No SQLite backup.** Database is on the Pi's SD card. If the card fails, all collected data is lost. Acceptable for a research/portfolio project; a real deployment would back up `plant.db` to external storage periodically.
- **The credentials file is single-user.** When the project grows to multiple service accounts (e.g., a read-only dashboard user vs. the publish-capable listener user), the env-file approach scales to one file per service; we don't need to redesign now.

**Alternatives considered.**

- **Run the listener under `screen` or `tmux`.** Rejected — these are session managers, not service managers. They survive logout but not reboot, do not restart on crash, and have no integration with system logging. They're for "I want to keep my interactive session alive across disconnects," not "this is a permanent system component."
- **Hardcode credentials in the .service file's `Environment=` directives.** Rejected — this means the credentials end up in `/etc/systemd/system/plant-listener.service`, which we commit to the repo. EnvironmentFile keeps the path in the unit file and the actual values out of the repo.
- **Run as root for "simpler" file access.** Rejected categorically — there is no part of the listener's job that needs root. Running services as root is the default mode of every IoT-device security disaster.
- **Use a different service supervisor (supervisord, runit, custom shell loop).** Rejected — systemd is what the Pi already uses for every other service, has the dependency model we need (`After=`, `Requires=`), and is the operating-system-standard pattern. Adding a second supervisor would mean two ways to start/stop things, two log destinations, and two operator mental models.

**Files committed in this session.**

- `hub/05-listener-service/plant-listener.service` — the systemd unit file
- `hub/05-listener-service/README.md` — installation procedure, operational reference, rotation procedure

**Files explicitly not committed.**

- `/etc/plant-hub/credentials` — contains the MQTT password. Lives only on the Pi.
- `/etc/systemd/system/plant-listener.service` — the in-place copy used by systemd. The repo holds the canonical source at `hub/05-listener-service/plant-listener.service`; the Pi's copy is installed from there.

---

<a id="dl-037"></a>
### DL-037 — Streamlit dashboard with UTC-storage / local-time-display convention

**Date:** 2026-06-04 · **Status:** Active. Dashboard is LAN-accessible read-only; further enhancements (systemd service, Tailscale remote access) tracked separately.

**Context.** With the listener writing structured telemetry to SQLite (DL-035) and running autonomously as a systemd service (DL-036), the project has a continuous stream of data but no way to look at it without writing SQL queries by hand. The dashboard closes that gap: a browser-accessible view that any operator (developer or otherwise) can read at a glance, on a phone or laptop, on the same LAN as the broker. The dashboard is the visible product — until it exists, the hub services are difficult to demonstrate.

**Decision.** A read-only Streamlit dashboard runs on the Pi, binds to `0.0.0.0:8501`, and is reachable from any device on JSU_DEVICE WiFi at `http://10.6.19.139:8501`. The dashboard refreshes every 10 seconds via `streamlit-autorefresh`. It reads the SQLite database in read-only mode (`file:...?mode=ro&uri=true`) so it cannot interfere with the listener's writes. The visual design follows a light cream botanical theme with green as the primary color and semantic status colors (green / amber / red / gray) for state communication.

**Rationale — Streamlit instead of a custom web framework.**

The mockup that informed the visual design (ChatGPT-generated reference) is genuinely well-composed and could be replicated more precisely with a Flask or FastAPI backend serving custom HTML/CSS. That was considered and rejected for this phase. Streamlit gets to roughly 80% of the mockup's polish in roughly 5% of the implementation time. The remaining 20% of polish (pixel-perfect sidebar, decorative botanical elements, custom-styled tables) is not load-bearing for the project's portfolio or demonstration value. The honest trade-off: Streamlit imposes layout constraints that a custom frontend would not, but at this phase of the project the time savings are worth more than the design control. Phase 4 or later could revisit if needed.

**Rationale — read-only v1.**

The dashboard could include controls (toggle grow light, send pump command, acknowledge fault). Those are deliberately excluded from v1. Reasons:

- **Safety surface area.** A dashboard with controls is a security and access-control problem. Anyone who can reach the URL can turn things on and off. LAN-only access partially mitigates this, but adding controls would push us to "we need auth before this is acceptable," which is a meaningful additional scope.
- **The system is still being validated.** A read-only dashboard is a passive observer of the system; it cannot make the system worse. Controls would make the dashboard part of the system's safety-critical path, which raises the bar for testing.
- **Existing control paths work.** Operator control already works via `mosquitto_pub` from the command line, the Shelly mobile app, and HomeKit. The dashboard doesn't need to be the third control surface today.

Controls are tracked as a future enhancement and will be added after the system is more mature and an authentication story exists.

**Rationale — light cream theme rather than dark.**

For a project-presentation context (portfolio review, demo to a non-technical audience), light themes read more professional and more like a polished consumer product. They photograph better in screenshots. They project credibility — "this is a real thing someone built" — more strongly than dark themes, which read as developer tools. Dark mode is a reasonable later enhancement once the dashboard is live, but it's not the first impression we want today.

Green primary follows from the project's identity. The color choice is not arbitrary — it's thematically appropriate, conveys "living systems," and reads well against the cream background. Semantic status colors layered on top (amber for warning, red for fault, gray for unknown) follow universal operator-dashboard conventions and were not optional — without them, every state reads the same, which makes the dashboard useless during incidents.

**Rationale — store UTC in the database, display America/Chicago in the UI.**

This is the single most important non-aesthetic decision in this entry and worth recording carefully because it applies to every timestamp the project will ever generate, including future ESP32 publishes, sensor data, and event logs.

**Why UTC in storage.**

- **Daylight saving creates ambiguous local timestamps.** When CDT falls back to CST in November, the hour from 1:00 AM to 2:00 AM local repeats. A row written at "2026-11-01 01:30:00" local time could refer to either pass through that hour; there is no way to tell from the local timestamp alone. UTC has no daylight saving, so every UTC instant maps to exactly one moment in time. The database can answer "what happened between time A and time B" with no ambiguity.
- **Devices in different timezones can all write to the same database without coordination.** The Shelly publishes UTC. The Pi runs UTC internally. The eventual ESP32 nodes will publish UTC. If they each wrote local time, comparing their timestamps would require knowing what timezone each device was in at the time of writing — which the database would not record.
- **Moving the deployment doesn't corrupt historical data.** If the Pi ever moves to a different timezone (lab relocation, travel, daylight saving transition), UTC timestamps in past rows remain correct. Local-time storage would make every historical row mean something different.
- **It is the universal industry convention.** Every cloud telemetry platform (AWS CloudWatch, Datadog, InfluxDB, Grafana) follows this pattern. The systemd journal stores UTC. Mosquitto logs are UTC. Storing UTC keeps the project consistent with the rest of the ecosystem and makes future integrations straightforward.

**Why America/Chicago in display.**

- The Pi is physically deployed in Jackson, Mississippi, which is Central Time. Operators looking at the dashboard expect to see times in the timezone where the events actually happened locally.
- Hardcoding to `America/Chicago` (not `CST` or `CDT` as fixed offsets) lets Python's `zoneinfo` library handle daylight saving transitions automatically. The dashboard displays CDT in summer and CST in winter without any code changes or operator action.
- Hardcoding the timezone rather than auto-detecting from the viewer's browser is the right choice for this project's scope. Auto-detection adds JavaScript complexity and makes the dashboard "mean different things to different viewers," which is confusing when troubleshooting. "All times shown are Central, where the system lives" is mentally simpler.

**Implementation: a single helper function in the dashboard.**

```text
LOCAL_TZ = ZoneInfo("America/Chicago")

def format_local(ts_str: str) -> str:
    ts = pd.to_datetime(ts_str, utc=True)
    return ts.tz_convert(LOCAL_TZ).strftime("%Y-%m-%d %H:%M:%S %Z")
```

Every timestamp the dashboard shows passes through this function or its pandas equivalent (`pd.to_datetime(..., utc=True).dt.tz_convert(LOCAL_TZ)` for chart axes). The database is untouched; storage stays UTC; display becomes local.

**The Pi's system clock.** The Pi itself runs UTC at the OS level (verifiable with `timedatectl`). This was not changed for this entry. Keeping the Pi on UTC means everything — kernel log timestamps, systemd journal entries, mosquitto logs, the listener's `datetime.now(timezone.utc)` — agrees on the same time reference. Operators occasionally SSH into the Pi and need to read these logs; "all logs are UTC" is the disciplined convention. Local-time display is purely a dashboard rendering concern.

**Mobile-friendly layout.**

The dashboard was designed with a mobile-first sensibility: single-column-friendly card layouts, large tap targets, font sizes that remain legible on iPhone Safari without zoom. Streamlit's wide layout reflows reasonably on narrow viewports; custom CSS in the dashboard tightens the mobile case further (smaller card padding on screens below 768px). Validated visually on an iPhone via Safari.

**LAN-only for now; Tailscale planned.**

The dashboard binds to `0.0.0.0`, meaning it accepts connections on any network interface. On JSU_DEVICE this means any device on the same WiFi network can reach `http://10.6.19.139:8501`. This is acceptable because the same network already has unauthenticated access to mosquitto on port 1883, and the dashboard exposes strictly less attack surface than direct broker access (read-only SQLite queries vs. the broker's full pub/sub capability).

Remote access from outside JSU_DEVICE (e.g., from home, from travel) is **not** addressed by this entry and is deferred to a future session. The planned approach is **Tailscale** — a zero-trust VPN that gives each device a private address reachable only by other devices on the same tailnet, with no public-internet exposure of the Pi. Cloudflare Tunnel was also considered but rejected for this project's scope; we don't need a public URL, just personal access.

**What this entry does not yet commit to.**

- Auto-start of the dashboard at boot. Currently the dashboard is manually launched. The next step is a `plant-dashboard.service` systemd unit following the same pattern as `plant-listener.service` (DL-036).
- Tailscale setup. Deferred to a separate session.
- Authentication. Not present; not needed for LAN read-only.
- Dark mode. Mentioned as a future polish item; not in scope here.
- Sidebar navigation. The mockup shows a sidebar with multiple pages (Overview, Environment, Events, Alerts, Settings); the v1 dashboard is single-page. Sidebar comes later if and when more pages exist.

**Alternatives considered.**

- **Custom Flask/FastAPI backend with hand-written HTML/CSS.** Rejected for this phase — substantially more implementation work, separate deployment story, and the gains (pixel-perfect design control) are not load-bearing for the project's value.
- **Grafana fronting an InfluxDB time-series database.** Rejected — both Grafana and InfluxDB are excellent at this category of work, but introducing them now would require migrating data out of SQLite, learning two new systems, and managing their lifecycles. SQLite + Streamlit gives 80% of the experience at 10% of the operational complexity for our scale.
- **Node-RED or Home Assistant.** Both could be made to work for this use case. Both are heavier than this project needs, and both impose their own opinionated data models that the project would have to adapt to.
- **Auto-detect viewer's local timezone via JavaScript.** Rejected per the rationale above — adds complexity, makes the dashboard mean different things to different viewers, and isn't worth it for a single-deployment-location project.

**Files committed.**

- `hub/06-dashboard/dashboard.py` — the Streamlit app (~340 lines)
- `hub/06-dashboard/.streamlit/config.toml` — Streamlit theme configuration
- `hub/06-dashboard/README.md` — setup, operational reference, visual examples
- `docs/images/dashboard-desktop-{1,2,3}.png` — desktop browser screenshots
- `docs/images/dashboard-mobile-{1,2}.png` — iPhone Safari screenshots

**Lesson worth keeping.**

The "store UTC, display local" pattern is a foundational design decision that scales across every part of the system. Recording it now, in this entry, means it stays consistent across future ESP32 publishes, sensor data, log files, and any future dashboard panels. Inconsistency in timestamp handling is one of the most common silent bugs in telemetry systems; making the convention explicit and documented keeps the project on the right side of it.

---

<a id="dl-038"></a>
### DL-038 — Tailscale for remote dashboard access; tailnet IP as canonical URL

**Date:** 2026-06-04 · **Status:** Active. Remote access working end-to-end; Phase 3's stated remote-access goal achieved.

**Context.** With the broker, listener, dashboard, and their respective systemd services all running on the Pi (DL-027 through DL-037), the LAN-side of Phase 3 was complete. But one of the project's original goals was that the system remain observable while the operator is away from the lab — travel, home, anywhere with internet. LAN-only access doesn't satisfy that. This entry adds remote access via Tailscale and records the network architecture and operational implications.

**Decision.** Tailscale is installed on the Pi, the developer Mac, and the developer iPhone. All three are on the same tailnet, authenticated via Google SSO. The Pi has a stable tailnet IP (`100.79.225.18`) that resolves to the Pi from any device in the tailnet, regardless of which physical network either end is on. **The tailnet IP is now the canonical URL for the dashboard** (`http://100.79.225.18:8501`); the LAN IP remains valid as a fallback but is no longer the recommended access point.

**Rationale — why Tailscale specifically.**

Several remote-access patterns were considered. The shortlist:

- **Tailscale** — chosen. WireGuard-based mesh VPN. Each device gets a private address in the `100.64.0.0/10` range, reachable only by other devices on the same tailnet. The Pi never has a port open to the public internet. The iOS app is well-built and matters because the operator's primary mobile device is iPhone. Free tier supports 100 devices, far beyond what we'll ever need.
- **Cloudflare Tunnel** — rejected for this project's scope. Would have given the dashboard a public-facing URL (e.g. `dashboard.example.com`), which we don't need; we don't want to share the dashboard with anyone, just access it ourselves. Public URL also raises the bar for authentication — anyone who guesses the URL would otherwise reach it. Tailscale's "only my devices can reach this" model is closer to what we actually want.
- **ZeroTier** — similar idea to Tailscale, slightly older. Comparable security model, slightly worse iOS UX. Tailscale won the comparison on polish.
- **Self-hosted WireGuard** — full control, but substantially more setup (running a WireGuard server somewhere with a public IP, managing keys manually). Not justified for this project's scale; Tailscale gives us the same WireGuard transport with managed key distribution and a friendly UI.
- **SSH tunnel** — works only from one device at a time, doesn't work easily on mobile, not really a remote-access solution at scale.
- **Ngrok / similar** — public URLs with random subdomains, free tier has time limits and unpredictable URLs. Suitable for sharing a dev preview, not for permanent operational access.

The deciding factors for Tailscale were:
1. **It punches through NAT and firewalls automatically.** This matters specifically because the Pi is on JSU_DEVICE — a university network the operator does not control. No port forwarding is possible. Tailscale's automatic NAT traversal solves this without any router/firewall changes.
2. **The Pi is never exposed to the public internet.** Tailscale's connections are end-to-end encrypted and reachable only by authenticated devices on the same tailnet. There is no `dashboard.somewhere.com` URL for an attacker to even find.
3. **It survives the Pi's IP changing.** The tailnet IP `100.79.225.18` is permanent (until the device is removed from the tailnet). If JSU's DHCP ever reassigns the Pi's LAN IP, the tailnet IP is unaffected.

**Setup procedure (for the record).**

On the Pi:

```text
curl -fsSL https://tailscale.com/install.sh | sh
sudo tailscale up
# URL printed to terminal -> open in browser -> Authorize -> Pi appears in admin console
```

On the Mac and iPhone:

- Install Tailscale from the Mac App Store / iOS App Store
- Sign in with the same SSO account that owns the tailnet
- Tailscale automatically joins the existing tailnet

No router configuration, no port forwarding, no Pi-side firewall changes. The Pi's tailnet identity is persistent across reboots because the `tailscaled` daemon runs as a system service that auto-starts.

**Verification — the actual remote-access milestone.**

The deciding test was performed by:
1. Connecting to the dashboard at `http://100.79.225.18:8501` from the Mac on JSU_DEVICE WiFi — worked.
2. Connecting from the iPhone on JSU_DEVICE WiFi — worked.
3. Turning WiFi off on the iPhone, switching to cellular data — Tailscale stayed connected — refreshing the same URL — **dashboard loaded over cellular.** This is the actual proof: the operator is no longer tied to JSU_DEVICE to see the system.

**On the LAN IP behavior with Tailscale installed.**

After Tailscale was installed on the Mac, the LAN IP (`http://10.6.19.139:8501`) became unreliable from some browsers on the Mac. Chrome consistently failed with `ERR_ADDRESS_UNREACHABLE`; Safari was intermittent. The Pi itself remained reachable on the LAN — the listener and dashboard processes are unchanged, Streamlit binds to `0.0.0.0` and listens on every interface — but the Mac's routing decisions for `10.6.19.139` are affected by Tailscale's installed network routes in ways that are browser-dependent and not consistently reproducible.

This is a known interaction pattern with Tailscale on macOS: the OS's routing table is altered, browser network sandboxes cache routing decisions, and the combination produces "the LAN IP sometimes doesn't work from this specific machine" until the cache is cleared or the system network state is refreshed.

The honest assessment: this is a client-side quirk on the Mac, not a server-side problem. The Pi continues to serve `10.6.19.139:8501` correctly to any other LAN client (the iPhone, a fresh-install browser, a different Mac without Tailscale running). It is also not a project-functionality problem: the tailnet IP works from every device on the tailnet, from every network, every time.

**Decision: the tailnet IP becomes the canonical URL.** The LAN IP is no longer the recommended access point; it remains valid as a fallback and is still used by the Shelly to reach the broker, which is unaffected. This change matters in two places:

- The `hub/06-dashboard/README.md` should recommend `http://100.79.225.18:8501` first, with the LAN IP as a footnote.
- The `docs/explainers/phase3-hub.md` should mention that the building's "front door" is now accessible from anywhere, not just from inside JSU_DEVICE.

**Security posture, honestly.**

Adding Tailscale to a project is not a free pass on security; it shifts the threat model rather than removing it.

- **The dashboard still has no authentication.** Anyone on the tailnet can reach it. Currently the tailnet has three members: the Pi, the Mac, and the iPhone, all owned by the same person. If a future fourth device joined (e.g. for sharing with a collaborator), they would have read access to all current plant telemetry. Acceptable for the current single-operator state; revisit before adding more tailnet members.
- **The broker still has no TLS.** MQTT traffic between the Shelly and the Pi is plaintext on JSU_DEVICE WiFi. Tailscale only encrypts the dashboard access, not the broker's LAN-side traffic. Adding TLS to mosquitto is tracked as a future hardening step.
- **The Pi's other services are not exposed via Tailscale by default.** Only services bound to `0.0.0.0` (or to the tailnet interface explicitly) are reachable from the tailnet. SSH is bound to all interfaces and is therefore tailnet-reachable, which is convenient for remote administration but means an attacker who compromised the operator's Google SSO account could SSH into the Pi. This is currently the worst-case scenario; mitigations would be SSH key-only login (already enabled) and Tailscale ACLs (deferred).

**What this entry does not yet commit to.**

- **Tailscale ACLs.** Tailscale supports per-device, per-port access rules. Currently every device on the tailnet can reach every service on every other device. For the current three-device tailnet this is acceptable. Adding ACLs makes sense when more devices join or when collaborators are added.
- **MagicDNS / friendly hostnames.** Tailscale offers `planthub.tail<random>.ts.net`-style hostnames so you don't have to remember the IP. Useful, but not enabled in this entry; the IP is fine for now.
- **Cloudflare Tunnel or other public exposure.** Rejected for this project; not needed.
- **Authentication on the dashboard.** Deferred per the security-posture note above.

**Alternatives considered, rejected.**

- **VPN into JSU's network.** University VPN access is per-user and might not allow the operator to reach LAN devices on JSU_DEVICE. Tailscale sidesteps this entirely by not relying on JSU's network infrastructure.
- **Port forwarding through a home router** (if the project were at home instead of JSU). Would have required exposing the Pi to the public internet, which categorically increases attack surface. Tailscale's "no public exposure" property is the architectural improvement.

**Phase 3 close-out.**

This entry completes the original Phase 3 plan:
- Broker + Shelly integration (DL-027, DL-029, DL-030, DL-031, DL-032)
- Pi power and autonomous operation (DL-033)
- Listener and SQLite schema (DL-035)
- Listener as a system service (DL-036)
- Dashboard with UTC-storage / local-time-display (DL-037)
- Remote access via Tailscale (this entry)

Phase 3's deliverable — *"a Pi-based hub that runs autonomously, collects telemetry from a real device, persists it queryably, presents it visually, and is observable from anywhere"* — is genuinely done.

---

<a id="dl-039"></a>
### DL-039 — Shelly unexpected reboot diagnosed from telemetry; "Restore last state" mitigation applied

**Date:** 2026-06-05 · **Status:** Active. Mitigation deployed; root cause undetermined but observable if it recurs.

**Context.** While reviewing the dashboard the day after the Phase 3 close-out, an unexplained gap was observed in the power-draw chart: the grow light had been ON, drew ~15W for several hours, then dropped to 0W for over twelve hours overnight, and came back ON the following morning. The Recent Activity log showed a corresponding row at 10:12 CDT with `source: init`. This was unexpected — the grow light should have stayed on. The system's own telemetry was the diagnostic tool.

**What the telemetry showed.**

Querying `system_status` for the surrounding window:

```text
sqlite3 plant.db "SELECT ts, status, metric, value FROM system_status
                  WHERE device='grow-light'
                  AND ts BETWEEN '2026-06-05T14:50:00Z' AND '2026-06-05T15:30:00Z'
                  ORDER BY ts;"
```

Returned (UTC times):

| ts | status | metric | value |
|---|---|---|---|
| 15:11:07 | offline | — | — |
| 15:11:07 | online | — | — |
| 15:11:07 | online | broker_connected | 1.0 |
| 15:11:07 | online | cloud_connected | 1.0 |
| 15:11:08 | online | uptime | 6.0 |
| 15:11:08 | online | ram_free | 174832.0 |

The story these rows tell: at 15:11:07 UTC (10:11 CDT) the Shelly's MQTT last-will fired (`offline`), followed almost immediately by a fresh `online` status. One second later, the Shelly was publishing system status with `uptime: 6.0`. A six-second uptime conclusively means the Shelly had just completed a power-on cycle — this was a full reboot, not a network blip. When a Shelly reconnects from a network-only outage, its uptime continues from where it was; only a hard restart resets the counter.

Roughly one minute later, the Shelly published its `status/switch:0` message with `output: false, source: init`, which the listener captured into `actuator_events`. The `init` source explicitly indicates the relay state at boot, distinct from operator-driven (`mqtt`, `HTTP_in`, `SHC`) state changes.

**Why the relay was off after the reboot.**

By default, Shelly relays initialize to the OFF position when their firmware boots, regardless of the relay's state before the reboot. This is a configurable setting in the Shelly's per-output configuration — typically labeled "Default mode" or "Power-on default" — and is controllable from the device's own web UI. The default value is "Always off," which is the safe choice from the Shelly's perspective (a power-cycled device shouldn't surprise the operator by drawing load) but the wrong choice for a project that expects the grow light to stay on across unexpected reboots.

**Mitigation applied.**

Changed the Shelly's output default-state setting from "Always off" to **"Restore last state"** (equivalent labels across firmware versions: "Match last state," "Last known state"). With this change, the Shelly's relay state is preserved across reboots — if the grow light was on before a reboot, it comes back on automatically after the reboot.

This is the right setting for any output that participates in an autonomous control loop. The "Always off" default makes sense for a smart plug controlling a single user-facing appliance (a lamp, a fan) where the user wants explicit control; it does not make sense for an output that is part of a longer-running automation that should be self-healing.

**Root cause — honest assessment.**

The telemetry tells us **that** the Shelly rebooted but not **why**. Plausible causes ranked by likelihood:

1. **Brief power glitch at the wall outlet.** JSU's mains is not guaranteed clean. A sub-second voltage sag could trigger the Shelly's internal under-voltage protection and force a reboot. Not investigable after the fact. The Shelly is plugged into a surge-protected power strip but surge protection ≠ UPS.
2. **Internal firmware watchdog.** Shelly devices include a watchdog timer that reboots the device if the firmware becomes unresponsive (memory leak, deadlock, internal fault). This is a self-recovery mechanism, not a malfunction. The 6-second clean boot is consistent with a watchdog reboot.
3. **WiFi-related watchdog.** If WiFi association is lost for an extended period, some Shelly firmware versions will reboot to attempt re-connection. The MQTT last-will fired at the same second as the new online status, which doesn't fit a long WiFi outage but doesn't rule out a brief one followed by a reboot.
4. **Firmware auto-update.** Eliminated. Auto-update is confirmed disabled in the Shelly's settings, and the firmware version was unchanged before and after the event.
5. **Manual reboot via the app.** Eliminated. No deliberate reboot occurred.

The root cause is undetermined and may remain so unless the event recurs frequently enough to correlate with another observable factor (time of day, weather, building-wide power events).

**What this entry establishes for future operations.**

- **Telemetry-driven diagnosis works.** The listener captured exactly what was needed to understand the event — last-will timing, uptime reset, init-source state change — without anyone needing to be present when the event happened. This is the actual payoff of the Phase 3 hub: events that would otherwise have been mysteries are observable in retrospect.
- **The `init` source value in `actuator_events` is meaningful.** Until this entry, "init" was just one of several possible values for the `source` column. Now it's clear: `init` means "the Shelly published its state because it just booted, not because anyone or anything asked it to change state." Future analysis should treat `init` rows as reboot markers, not as user actions.
- **A small subset of `system_status` rows are reboot indicators.** Specifically: an `online` status with a small `uptime` value (less than ~30 seconds) following a recent `offline` row is a strong reboot signature. This is queryable.
- **Mitigation does not equal explanation.** "Restore last state" makes the system robust to future reboots but does not prevent them. If the reboots become frequent, that's a separate problem requiring further investigation.

**A reusable query pattern for "did the Shelly reboot recently?"**

```text
sqlite3 plant.db "SELECT ts, value AS uptime_seconds
                  FROM system_status
                  WHERE device='grow-light' AND metric='uptime' AND value < 60
                  ORDER BY ts DESC LIMIT 10;"
```

Returns the most recent ten short-uptime samples, each of which is likely a reboot. Useful for trend analysis if reboots become frequent.

**What this entry does not yet commit to.**

- **No UPS or battery backup for the Shelly.** A small in-line UPS at the wall outlet would absorb brief power glitches and likely eliminate the most likely root cause. Not justified for a research/portfolio project; revisit if reboots become frequent.
- **No automatic alerting on reboot detection.** Currently a reboot is detectable only by manual query. A future enhancement could publish a fault_event when an `init`-source actuator event arrives, or when an uptime row resets, so the dashboard's faults panel surfaces it.
- **No corresponding firmware-side action.** When Phase 2 firmware is being designed, its state machine should not assume the grow light's relay state is preserved across its own restarts; it should query the current state from the broker on startup. The "Restore last state" setting is helpful but not a substitute for firmware that handles the case correctly.

**Alternatives considered, rejected.**

- **Leave the default "Always off" and let the firmware re-enable the relay.** Rejected — the firmware doesn't exist yet, and even when it does, relying on a separate process to recover is more failure-prone than letting the Shelly handle it natively.
- **Add a periodic "ping" from the Pi that re-asserts the desired relay state.** Rejected — adds complexity, doesn't address other reboot scenarios, and creates a polling loop on top of an already-reactive system.
- **Investigate firmware-side instrumentation in the Shelly to determine reboot cause.** Rejected for this entry — the Shelly is closed-source; we can read what it publishes but cannot get a kernel-level reboot reason. Worth revisiting only if reboots become a chronic issue.

**Rejected: inferring actuator events from power readings.**

A proposal was raised to synthesize rows into `actuator_events` from power-reading transitions (low→high = inferred ON, high→low = inferred OFF, tagged `source = inferred_power`). Rejected because it conflates *commanded state* with *measured electrical behavior* — two semantically different things the current schema correctly separates. It would also double-count real toggles and hide physical anomalies under what looks like a normal state transition.

The real underlying need — detecting when reality and intent disagree — belongs in `fault_events`, not `actuator_events`, and requires a notion of *intent* that doesn't exist yet. That comes in Phase 2 when the WROVER state machine asserts desired state. Revisit then.

**Files touched.** None this session — the change was a setting on the Shelly's own configuration interface, not project code. The decision log entry is the durable record.

---

<a id="dl-040"></a>
### DL-040 — Phase 2 WROVER integrated firmware: architectural principles

**Date:** 2026-06-05 · **Status:** Active. Phase 2 begins; this entry establishes the principles the firmware will be built around, before any code is committed.

**Context.** Phase 1 validated 11 of 12 hardware components individually on the WROVER bench (DL-015 through DL-026). Phase 3 brought the Pi-side infrastructure online: broker, listener, dashboard, all autonomous (DL-027 through DL-038). The hub already expects messages from devices; the Shelly is the only one publishing today. Phase 2 produces the firmware that turns the WROVER from a collection of validated bench components into an actual plant-care system that reads sensors, makes decisions, controls actuators, publishes telemetry, and operates autonomously for weeks at a time.

The project is in an unusual position — Phase 3 was built before Phase 2. This means the firmware is being designed into a *running* system, not into a vacuum. The broker is up, the listener is waiting, the dashboard's "Plant environment" panels are sitting empty waiting to populate. That changes the design space: the firmware doesn't have to invent everything from scratch, but it does have to honor the conventions Phase 3 established.

**Decision.** Phase 2 firmware is built around the principles below. Specific implementation choices (state count, exact module boundaries, sensor read intervals, watering algorithm) will emerge as code is written; this entry captures the *principles* that should remain stable across the implementation. The firmware lives at `firmware/integrated/` as a single PlatformIO project.

**Principle 1 — Non-blocking design.**

The firmware must never call `delay()` in the main loop. All timing is millis()-based: each periodic task tracks its own "next due" timestamp and runs when due. The loop body checks each scheduled task, runs whatever's ready, and returns immediately.

This matters because the firmware has many concurrent responsibilities — read sensors at one rate, blink status LEDs at another, check buttons constantly, publish MQTT periodically, update the OLED, respond to watering decisions, handle faults. A blocking `delay()` in any of these would stall everything else. A single `delay(1000)` while waiting for a sensor would mean the STOP button has up to a one-second response time, which is unacceptable for a safety control. The cost of getting this wrong is high and the cost of retrofitting it later is even higher, so we lock it in from the start.

**Principle 2 — Module decomposition.**

The firmware is not a single `main.cpp`. It is structured as a set of modules with clear responsibilities:

- **Sensors** — one logical interface per sensor (BME280, BH1750, soil moisture, float switch, leak sensor). Each returns a struct with the reading and a validity flag.
- **Actuators** — pump, status LEDs, buzzer, OLED. Each exposes simple operations (start/stop, on/off, set display).
- **State machine** — the control logic. What the firmware should be doing right now lives here, separate from how to do it.
- **Telemetry** — MQTT connect, publish, subscribe. Sole owner of the broker connection.
- **Config** — pin assignments, thresholds, timing constants, calibration values. Tuning happens in one file.
- **Secrets** — WiFi credentials, MQTT credentials. Gitignored. An example template (`secrets.h.example`) is committed.

The exact file layout will be informed by what makes sense in PlatformIO — likely `src/main.cpp` plus headers/implementations in `src/` or `lib/` depending on whether we want PlatformIO's library finder to manage them. The principle is that the firmware is decomposed; the exact decomposition is implementation detail.

**Principle 3 — Sensors return readings with validity flags.**

Every sensor read returns a structured result: the value, the unit, and a boolean indicating whether the reading is trustworthy. A failed I²C read, an out-of-range ADC value, an obviously-broken sensor (e.g. soil moisture reading 0 ADC counts forever) — all set the validity flag to false. The reading itself may still be present, but downstream code is required to check validity before acting on it.

This is what makes graceful degradation possible. Without per-sensor validity, the firmware would have to guess whether a value is real, or worse, treat clearly broken readings as truth and water the plant based on a soil sensor that just disconnected. With validity flags, the state machine has the information it needs to refuse to act on bad data.

**Principle 4 — State machine for control flow.**

The firmware's behavior at any instant is captured by a finite state machine. "What should we be doing right now" is encoded as a state; transitions between states have explicit conditions; the loop runs the current state's logic each tick.

The specific states will emerge as the implementation comes together. Likely candidates include Initializing, Monitoring (normal sensor-reading operation), Watering (pump active), Settling (post-water grace period before next read is trusted), Fault (unrecoverable problem requiring operator ACK), and possibly others. DL-040 does not commit to a specific state count; it commits to the FSM *pattern* as the right structure for the control logic.

The implementation should make the FSM debuggable: state transitions should be loggable to serial, the current state should be visible on the OLED and publishable as telemetry. A future operator looking at the dashboard should be able to see "the firmware is in Monitoring" or "the firmware faulted because the leak sensor tripped."

**Principle 5 — Graceful degradation: what is fatal and what is not.**

This is the most operationally important principle in the document, because it determines whether the plant survives unattended failures.

**Sensor invalidity is fatal to watering**, but not to the firmware overall. If the soil moisture sensor returns invalid for sustained reads, watering is halted. The firmware continues to run, continues to read other sensors, continues to publish telemetry, continues to respond to operator commands — but it does not water until the sensor is valid again or the fault is explicitly cleared. The reasoning: watering is the only path that can physically harm the plant (overwatering, root rot, flooding the bench). Without trustworthy moisture data, watering becomes guessing, which is unsafe.

**WiFi and MQTT loss are non-fatal.** If the broker disappears or WiFi drops, the firmware keeps running. The control loop continues. Sensors are still read. Watering decisions are still made. The plant continues to be cared for. Telemetry that would have been published is either dropped or queued (decision deferred to implementation); when connectivity returns, telemetry resumes from that point. The firmware is the authority on what the plant needs; the broker is just where the firmware announces what it's doing.

**Hard faults — leak detected, reservoir empty for too long, sensor stuck-broken for hours — halt all actuation and require operator ACK.** These are conditions where continuing automatic operation would likely cause harm. The firmware lights the red LED, posts a fault to the broker, and waits for the operator to press the physical ACK button before resuming.

**Principle 6 — Centralized configuration.**

Pin assignments, sensor read intervals, soil moisture thresholds for watering decisions, pump dose volumes, calibration constants, timing values — all live in one `config.h`. Tuning the system means editing one file, not hunting through code for magic numbers. This also means the file becomes a readable summary of the system's tunable behavior, useful for review and for future-you who has forgotten what the values mean.

**Principle 7 — Credentials never committed.**

A gitignored `secrets.h` holds WiFi SSID, WiFi password, MQTT username, MQTT password. A committed `secrets.h.example` shows the structure with placeholder values. Same pattern as the Pi-side `/etc/plant-hub/credentials` (DL-036): real values stay on the developer machine and the deployed device, the repo never sees them.

**On the broker-side conventions the firmware must honor.**

Phase 3 established a loose topic namespace plan: `plant/sensors/...`, `plant/state/...`, `plant/commands/...`. The exact JSON shapes and topic structure under these prefixes are *not* fixed by Phase 3 — the listener parses by topic prefix and writes to the raw archive regardless of message shape, and the projection logic for ESP32 publishes hasn't been written yet. So the firmware is free to propose specific shapes; the listener will be updated to project them into the structured tables.

This means message-shape design becomes part of the firmware work, not a constraint from Phase 3. When the firmware is ready to publish, we design the topic structure and JSON shapes together and update both ends.

**On the directory choice — `firmware/integrated/` rather than numbered subdirectories.**

Phase 1's `firmware/test-sketches/01-bme280/` through `firmware/test-sketches/10-leak-sensor/` were independent test sketches, each its own PlatformIO project, each validating one component in isolation. Phase 3's `hub/01-pi-setup/` through `hub/07-dashboard-service/` were distinct logical components (broker, listener, dashboard) that happen to be sequenced.

Phase 2 is different in kind. It is *one* firmware that evolves over many commits. Numbering subdirectories would create the illusion of separate firmwares; a single PlatformIO project at `firmware/integrated/` matches the actual nature of the work and follows standard PlatformIO conventions. The directory contains `platformio.ini`, `src/`, and possibly `include/` and `lib/` as the firmware grows.

**On commit sequencing.**

The firmware is not built according to a pre-planned three-commit (or N-commit) sequence. Each commit is whatever natural unit of working code emerges next: project skeleton; WiFi connect; one sensor integrated; state machine scaffold; telemetry publishing; pump path; etc. Some will be small; some will be substantial. The discipline is "real progress per commit," not "stick to a plan."

The one ordering constraint worth recording: **the watering path is the last major piece to land.** The pump is the only actuator that can physically harm the plant (overwatering, flooding). Watering depends on calibration work (dose volume → milliliters) that hasn't been done yet. It also depends on the state machine and the moisture-sensor logic being trustworthy. Adding watering before these foundations are solid would be putting the dangerous capability into the system before its safety guards are real.

**Verification approach.**

The firmware is verifiable at several layers:

- **Serial output.** Every state transition, every sensor read, every decision logged to serial. The first sanity check at every commit.
- **OLED display.** Shows current state + most recent readings, allowing visual verification without a serial console.
- **MQTT telemetry.** Once published, the dashboard's currently-empty "Plant environment" panels start populating. Visual confirmation in the browser.
- **Database queries.** The same kind of telemetry-driven diagnostic that revealed the Shelly reboot in DL-039 will work for the WROVER firmware. If something goes wrong, the database will show what happened.

**What this entry does not commit to.**

- The number of states in the FSM.
- The exact module/file layout under `firmware/integrated/src/`.
- The specific JSON message shapes for telemetry.
- The watering decision algorithm (threshold-based? hysteresis? proportional dose?).
- The dose calibration values (will be empirically measured in a future commit).
- Specific sensor read intervals.
- The handling of MQTT telemetry during disconnects (drop vs. queue, queue size if queued).
- The OLED layout and what gets displayed in each state.
- Whether sensors run in their own task on the ESP32's second core or all in the main loop.

These are all implementation decisions that will be made as code is written, recorded in subsequent DL entries when they are non-obvious or constitute reversible-but-costly choices.

**Alternatives considered.**

- **One giant `main.cpp` with no modules.** Faster to start writing, much harder to maintain or reason about beyond a few hundred lines. Rejected — even a one-person project benefits from decomposition, and this project is portfolio-visible.
- **`delay()`-based timing for "simplicity."** Common in Arduino-style sketches. Rejected — incompatible with the concurrent responsibilities the firmware has. The "simplicity" of `delay()` evaporates the moment you need two things to happen at different intervals.
- **Skip the FSM, use ad-hoc conditionals.** Workable for very simple control flow; rapidly becomes unreadable as states multiply. The FSM pattern was already validated as the right structure during Phase 1 work (DL-025, the user-feedback subsystem's four-state IDLE/ACTION/FAULT/CRITICAL FSM). Continuing that pattern is the natural choice.
- **WiFi/MQTT as fatal to operation.** Would simplify the firmware (no need to handle disconnect gracefully) but would mean the plant dies any time the broker has a hiccup. Categorically wrong given the project's "weeks unattended" goal.
- **Watering as the first major piece to land.** Sometimes recommended in "get the dangerous thing working first" school of thought. Rejected here because the dangerous thing is what you need to be most sure of, which means it should land *after* the supporting safety infrastructure (FSM, valid-sensor checks, fault handling) is in place.

**Files committed in this DL.** None — this is an architecture entry. Code follows in subsequent commits.

---

<a id="dl-041"></a>
### DL-041 — WROVER telemetry convention

**Date:** 2026-06-06 · **Status:** Active. Proven end-to-end with the first sensor (BME280).

**Context.** DL-035 built the hub but left the WROVER's topic structure and JSON shapes undefined, to be designed in Phase 2. With WiFi, MQTT, and BME280 now publishing, that convention is settled and recorded here so every later sensor follows it.

**Decision.**
- Topics: `plant/sensors/<device>` for readings, `plant/status/wrover` for presence. `plant/commands/...` and `plant/state/...` reserved for later.
- Presence: retained `{"online":true,"uptime_s","rssi","heartbeat"}` on the heartbeat cadence, plus an MQTT Last Will (retained `{"online":false}`) so the broker marks the node offline if it drops uncleanly.
- Payload: one JSON blob per sensor device (e.g. `plant/sensors/bme280` = `{"temperature_c","humidity_pct","pressure_hpa"}`), not retained.
- Projection: the listener fans each blob into one EAV `sensor_readings` row per metric. The `device` column holds the sensor-component identity (`bme280`, later `bh1750`/soil/leak/float), paralleling the existing `grow-light` device.
- Cadence: read at 2 s for control freshness, publish at 30 s to keep the archive lean; invalid readings are withheld, not published.

**Rationale.** A per-sensor blob is one atomic publish whose metrics share a timestamp and fan cleanly into the EAV table DL-035 built. Retained presence + Last Will gives a truthful online/offline signal for an unattended system. `device`=component reuses the existing schema pattern and keeps dashboard queries uniform. Read/publish decoupling avoids ~43k rows/day/metric for slow-moving air values.

**Alternatives considered.** Per-metric topics (more messages, no atomicity — rejected). Minimal ping without Last Will (no truthful offline signal — rejected). `device`=node with a 4-part topic (more scalable but unneeded for one node; noted as the extension path — briefly mis-wired as `wrover` and corrected to `bme280`). Publishing at read cadence (DB bloat — rejected).

**Files.** Firmware: `config.h`, `net_mqtt.{h,cpp}`, `main.cpp`. Hub: `listener.py`, `dashboard.py`.

---

<a id="dl-042"></a>
### DL-042 — Soil moisture: percentage mapping, sensor count, and placement

**Date:** 2026-06-06 · **Status:** Active. Sensor integrated and publishing; watering thresholds tuned later on the live plant.

**Context.** Bringing the capacitive soil probe (GPIO34) online required deciding how to report it, how many to use, and where to place it. Calibration data is the three DL-020 conditions: air ~2854, dry soil ~2523, wet soil ~1953 ADC (lower = wetter), each fluctuating ~10–16 counts.

**Decision.**
- Report both `soil_raw` (ground truth for the watering logic) and `moisture_pct` (human-readable). Percent maps dry anchor (2523) = 0% to wet anchor (1953) = 100%, clamped; in-air clamps to 0%.
- Average 16 samples per read to tame ADC jitter. Plausibility band 800–3200; outside it the probe is treated as disconnected.
- Use one sensor for the 5–6" pot, placed on the far side from the water inflow.
- Watering is closed-loop on moisture (drive soil to a setpoint, then stop), not a fixed dose.

**Rationale.** The 3 conditions already give a full dry→wet scale; "healthy" is a chosen setpoint on that line (the DL-020 trigger/stop pair), not a fourth measurement. The wet anchor was non-waterlogged, so it is conservative: readings wetter than it simply clamp to 100% rather than driving the soil to saturation — the safe direction. One sensor suffices in a small uniform pot; a second doubles failure surface for little gain. Placing it away from the inflow means it reads "wet enough" only once moisture has migrated across the root zone, not when a slug of water hits the inlet — avoiding early pump cutoff. Closed-loop control means a growing plant is handled automatically: it dries out faster and is watered more often, but each watering returns the soil to the same setpoint, so growth changes frequency, not dose.

**Alternatives considered.** Raw-only reporting (less readable — rejected; we publish both). Provisional percent flagged as untrustworthy (unnecessary — the dry/wet anchors are solid measurements). A second probe (deferred to larger/multi-plant setups). Open-loop timed dosing (rejected: fixed volume drifts wrong as the plant grows).

**What this entry does not commit to.** Exact trigger/stop values and pulse-then-wait pump behaviour — finalized on the live plant with the state machine (water wicks to the probe with a lag, so pumping must pulse-and-settle, not run to threshold in one shot). A future vision layer may nudge the setpoint, never drive the pump directly.

**Files.** Firmware: `soil.{h,cpp}`, `config.h`, `net_mqtt.{h,cpp}`, `main.cpp`. Hub: `listener.py`, `dashboard.py`.

---

<a id="dl-043"></a>
### DL-043 — Float switch and leak sensor: report-only, faults deferred to FSM

**Date:** 2026-06-06 · **Status:** Active. Both integrated, publishing, and physically verified.

**Context.** The reservoir float (GPIO27, digital) and leak sensor (GPIO39, analog) complete the sensing layer. Unlike the continuous sensors, both are effectively stateful/safety signals, which raised where they belong in the DL-035 schema.

**Decision.**
- Both are treated as plain sensors: they publish on `plant/sensors/float` and `plant/sensors/leak` and project into `sensor_readings` (booleans stored as 0/1), same path as every other sensor.
- The float reports `reservoir_empty`; polarity is set by `FLOAT_EMPTY_WHEN_CLOSED` in config.h (INPUT_PULLUP: HIGH=open, LOW=closed), made flippable because the empty↔closed mapping depends on the physical switch. Verified by lift/drop test.
- The leak module averages 16 samples and applies `LEAK_THRESHOLD` (200, DL-026); higher raw = wetter. It publishes both `leak_raw` and a `leak_detected` flag so the threshold stays authoritative in firmware config.
- Fault interpretation (leak detected → critical; reservoir empty → block the pump) is NOT done here. The sensor layer only reports; the state machine consumes these and is what will write `fault_events`.

**Rationale.** Keeping the sensor layer pure (report, don't decide) matches the separation held throughout Phase 2 and keeps each module independently testable. `fault_events` is reserved and rightly written by the decision-making layer, not by a sensor. Publishing `leak_detected` from firmware keeps the single source of truth for the threshold in config.h rather than duplicating it on the dashboard. The flippable float polarity avoids hard-coding an assumption that depends on physical mounting.

**Alternatives considered.** Routing leak to `fault_events` / float to `system_status` directly from the listener (rejected: that puts decision logic in the ingest layer before the FSM exists, and a raw "wet pad" reading is not yet a declared fault). Publishing only `leak_raw` and thresholding on the dashboard (rejected: splits the threshold's source of truth).

**Files.** Firmware: `float_switch.{h,cpp}`, `leak.{h,cpp}`, `config.h`, `net_mqtt.{h,cpp}`, `main.cpp`. Hub: `listener.py`, `dashboard.py`.

---

<a id="dl-044"></a>
### DL-044 — Third status LED for traffic-light state indication

**Date:** 2026-06-06 · **Status:** Active.

**Context.** The state machine (DL-045) drives the on-board LEDs as a glanceable state indicator. Two LEDs (validated in Phase 1 sketches 07-feedback-io / 08-buttons) force encoding 6+ states via blink patterns, which is hard to read and conflates recoverable-blocked states with latched faults.

**Decision.** Add a third LED so the board shows three colors, wired and physically arranged as a vertical traffic light: red GPIO23 (top), yellow GPIO19 (middle), green GPIO18 (bottom). Map the three semantic tiers to color: green = normal / watering, yellow = blocked-but-recoverable (reservoir empty, daily limit), red = fault-latched (leak, emergency stop). This mirrors the dashboard's color tiers.

**Rationale.** Colour-per-tier reads at a glance without decoding blink patterns, and matches the dashboard so board and screen tell the same story. GPIO23 is the newly-wired pin (red moved there, yellow took red's old GPIO19) because GPIO23 has no strapping role; GPIO5 was rejected as a strapping pin that pulses at reset (LED flicker on boot). GPIO16/17 are unavailable on the WROVER (internal PSRAM). Physical top-to-bottom red/yellow/green arrangement makes the traffic-light metaphor literal.

**Alternatives considered.** Two LEDs + blink patterns (rejected: ambiguous, especially blocked-vs-fault on one red LED). OLED alone for state (it is additive detail; a glanceable colour signal is still wanted). GPIO5 (rejected: strapping-pin boot flicker).

**Files.** `config.h` (pins). The FSM (DL-045) drives it.

---

<a id="dl-045"></a>
### DL-045 — Traffic-light status LEDs bench-validated

**Date:** 2026-06-06 · **Status:** Active.

**Context.** DL-044 added a third LED and rewired the set (green GPIO18, yellow GPIO19, red GPIO23) into a vertical traffic light. The rewire — a new GPIO23 and a red↔yellow move — was unproven, and the state machine (DL-046) will depend on these pins driving the right LEDs.

**Decision.** Validated with a dedicated bench sketch (`firmware/test-sketches/12-traffic-light-leds`) before integration: each LED lit alone in physical top-to-bottom order (red, yellow, green) with serial labels, then all three blinked together. Confirmed each GPIO drives its intended LED in the correct position, no shorts/swaps, and GPIO23 (the new wire) works.

**Rationale.** Consistent with the project's phase-gated discipline — bench-validate each subsystem in isolation before integrating, so a wiring fault is caught on its own rather than masked as a logic bug inside the FSM. The sketch is committed (not throwaway) alongside the other Phase 1 component tests.

**Result.** Pass — all three LEDs correct in position and individually addressable.

**Files.** `firmware/test-sketches/12-traffic-light-leds/{platformio.ini, src/main.cpp}`.

---

<a id="dl-046"></a>
### DL-046 — Watering state machine

**Date:** 2026-06-06 · **Status:** Active. Built, flashed, and bench-validated with the pump stubbed.

**Context.** With all six sensors reporting (DL-042/043) and the LEDs validated (DL-045), the system needed the decision layer that turns telemetry into autonomous watering, safely and unattended.

**Decision.** A seven-state machine in `fsm.{h,cpp}`, ticked every loop with the latest soil/float/leak readings:
- States: monitoring, watering, manual, reservoir_empty, daily_limit, leak_fault, stopped.
- Safety-first evaluation order every tick, overriding all states: a debounced leak (must persist `LEAK_DEBOUNCE_MS` = 3s) → leak_fault; STOP button → stopped. Both latch and clear only on ACK (leak_fault also requires the leak to have cleared).
- Recoverable gating below safety: reservoir empty → blocked (auto-clears on refill); daily pump-time cap reached → blocked (auto-clears on window reset).
- Core loop: soil dries past `SOIL_THRESHOLD_TRIGGER` → watering; pump runs in pulses (`WATER_PULSE_MS` on, `WATER_SETTLE_MS` settle) so water wicks to the probe between reads (no overshoot) until soil re-wets to `SOIL_THRESHOLD_STOP` → monitoring. MANUAL button forces a watering cycle by hand, subject to the same gates.
- LEDs (DL-044/045) mirror state: green steady = monitoring, green blink = watering/manual, yellow steady = reservoir_empty, yellow blink = daily_limit, red steady = leak_fault, red blink = stopped.
- Buttons debounced (`BUTTON_DEBOUNCE_MS`, active-LOW edge): STOP GPIO32, ACK GPIO33, MANUAL GPIO26.
- State published retained to `plant/state/wrover` on change and every 30s: `{state, pump, daily_pump_ms}`.

**Pump deliberately stubbed.** `pump.{h,cpp}` logs `[PUMP] ON/OFF (stub)` and tracks state for daily accounting but does NOT drive GPIO25. The pump is the only actuator that can harm the plant, so it stays stubbed until the logic is validated and the pump is calibrated. "Pump lands last."

**Daily cap as run-time, not volume.** Implemented as cumulative pump-on milliseconds over a rolling 24h window (`MAX_DAILY_PUMP_MS`, placeholder 60s), not a calendar-midnight mL budget. Rationale: the failsafe (a single fault can't drain the reservoir into the pot) works immediately without pump calibration or NTP. Relabel to mL after calibration; true-midnight reset via NTP is a deferred refinement.

**Validation (pump stubbed, no water moved).** Confirmed on the bench: monitoring (green steady); auto-watering on a dry soil reading with the pulse cycle visible in serial; manual via button; reservoir_empty on float-down and auto-recovery on refill; leak_fault after sustained wet pad (and a sub-3s splash correctly ignored); stopped via STOP; ACK clearing both faults to monitoring. daily_limit not exercised live (structurally identical to the other gated states; needs a temporary low cap to trigger).

**Alternatives considered.** Build with the real pump from the start (rejected: unsafe before calibration and logic validation). NTP + mL budget now (rejected: more moving parts before the logic was proven). Safety as ordinary states rather than a first-evaluated override (rejected: a leak mid-watering must cut the pump immediately, not wait for a transition).

**Files.** `fsm.{h,cpp}`, `pump.{h,cpp}`, `config.h`, `net_mqtt.{h,cpp}`, `main.cpp`.

---

<a id="dl-047"></a>
### DL-047 — Buzzer alarm and OLED status display

**Date:** 2026-06-06 · **Status:** Active. Both bench-validated.

**Context.** The FSM (DL-046) drove the LEDs and stubbed pump; the buzzer (GPIO4) and OLED (SSD1306, I2C 0x3C) were the remaining feedback devices from Phase 1 (sketches 09-buzzer, 06-oled) still to integrate.

**Decision.**
- Buzzer (`buzzer.{h,cpp}`): active buzzer driven HIGH = sound (no PWM). Sounds an intermittent beep (`BUZZER_ON_MS`/`BUZZER_OFF_MS`) only in `leak_fault`; silent in every other state. The FSM calls `buzzer_update(state == leak_fault, now)` each tick; non-blocking.
- OLED (`oled.{h,cpp}`): a status screen refreshed every `OLED_REFRESH_MS` (500 ms) showing the current state plus pump, soil (% and raw), reservoir, leak, air (temp/humidity), and the daily pump-time budget. Composed in main.cpp from the FSM state getter and the sensor caches. Non-fatal: if the display is absent, `oled_render` is a no-op.
- FSM exposes `fsm_state_name()` and `fsm_daily_pump_ms()` so the display layer reads state without owning it.

**Rationale.** The buzzer is reserved for the one autonomous emergency that demands immediate attention while unattended (a leak / water pooling); STOP is user-initiated and reservoir-empty / daily-limit are non-urgent (yellow LED suffices), so sounding for them would only train the alarm to be ignored. Keeping OLED composition in main (which holds all caches) preserves separation: the FSM decides state, the display only renders it. Non-fatal init matches the project's non-blocking ethos — a missing screen never stalls control.

**Validation.** Buzzer beeps on a sustained wet leak pad and silences on ACK. OLED shows the live status screen and tracks state transitions and readings.

**Files.** `buzzer.{h,cpp}`, `oled.{h,cpp}`, `fsm.{h,cpp}`, `main.cpp`, `config.h`, `platformio.ini`.

---

<a id="dl-048"></a>
### DL-048 — Pump flow calibration and daily water cap

**Date:** 2026-06-06 · **Status:** Active.

**Context.** The daily cap (DL-046) was implemented as a pump-run-time budget with a placeholder value, pending the pump's measured flow rate. Enabling the real pump also needs a known mL/s.

**Method.** Standalone bench sketch (`firmware/test-sketches/13-pump-calibration`) drove the real pump (GPIO25) for fixed timed dispenses into a measuring cup. Tube primed to a steady stream first (peristaltic pump holds prime; occasional air bubbles from the inline barb connectors were judged negligible at this volume). Cumulative readings taken at eye level on the oz scale to avoid parallax (oz lines were the clearest graduations):

| Elapsed | Reading | Volume | Rate |
|--------|---------|--------|------|
| 90 s   | 3.0 oz  | 88.7 mL  | 0.99 mL/s |
| 180 s  | 6.0 oz  | 177.4 mL | 0.99 mL/s |
| 270 s  | 9.5 oz  | 280.9 mL | 1.04 mL/s |

**Result.** Flow rate ≈ **1.0 mL/s**. The first two points are identical; the third is ~5% higher, within reading tolerance on a coarse cup (the half-oz increment is at the resolution limit) — treated as measurement noise, not a real change in rate. Overall slope (280.9 mL / 270 s) = 1.04 mL/s; tight two-point figure = 0.99 mL/s. Recorded as 1.0 mL/s.

**Decision.** Daily water cap set to **200 mL/day** → `MAX_DAILY_PUMP_MS = 200000` (200 s at 1.0 mL/s). Conservative for the first autonomous run given a small basil plant in ~4" soil depth; chosen below a "drain the reservoir into the pot" catastrophe and above one normal watering. Revisit upward (250–300 mL) if the soil dries too quickly in testing. The cap remains stored as run-time; mL is the human-facing interpretation via the calibrated rate.

**Alternatives considered.** 250 mL (leaning candidate, deferred as slightly less conservative for a first run); 300/500 mL (more headroom, rejected as too loose for an unattended debut). True mL accounting + NTP midnight reset still deferred (DL-046).

**Files.** `firmware/test-sketches/13-pump-calibration/{platformio.ini, src/main.cpp}`, `config.h` (cap value).

---

<a id="dl-049"></a>
### DL-049 — Real pump enabled and watering dosing tuned

**Date:** 2026-06-06 · **Status:** Active. Full autonomous watering loop validated on the bench.

**Context.** With the FSM and all safety guards validated (DL-046/047) and the pump calibrated at ~1.0 mL/s (DL-048), the final step was to flip the pump from stub to real GPIO25 output and set the watering dosing.

**Decision.**
- `pump.cpp` now drives the MOSFET gate: `pump_begin()` sets GPIO25 OUTPUT and LOW; `pump_on/off` `digitalWrite` HIGH/LOW. The stub (log-only, GPIO untouched) is retired now that the logic is proven and the pump is calibrated — the deliberate "pump lands last" sequencing.
- Dosing: `WATER_PULSE_MS` = 5000 (~5 mL per pulse at 1.0 mL/s), `WATER_SETTLE_MS` = 10000 (10 s). One pulse-cycle ≈ 15 s delivering ~5 mL; the pump runs only a third of each cycle.

**Rationale.** Small pulses with a generous settle let water spread and wick to the off-center soil probe before re-reading, avoiding overshoot (the closed-loop lag the user flagged). 5 mL (vs an initial 2 mL) reaches a real watering volume in fewer cycles while staying small enough that the 200 mL daily cap (DL-048) backstops any over-pumping. Settle raised from 5 s to 10 s for the same spreading-lag reason. Underwatering a cycle is recoverable; overwatering a small basil in ~4" soil is not — so the conservative dosing is intentional for the first autonomous run.

**Validation (real water under FSM control).** First live run with the outlet into a cup: soil probe lifted to air (dry) → FSM `monitoring -> watering`, pump physically pulsed ON ~5 s / OFF ~10 s; probe returned to moist → pump stopped cleanly and FSM returned to monitoring. LEDs tracked state throughout. Pump stops reliably on OFF; STOP button available as kill switch.

**Follow-ups (tune on the real plant).** Confirm `WATER_SETTLE_MS` is long enough for water to reach the probe in real soil (lengthen if it over-pumps); verify probe-to-outlet spacing; position outlet over the root zone, not at the stem. Raise daily cap toward 250–300 mL only if the soil dries too fast.

**Files.** `pump.cpp`, `config.h`.

---

<a id="dl-050"></a>
### DL-050 — Float switch mounting: rigid rod through the lid

**Date:** 2026-06-06 · **Status:** Active. Validated in the final mounted configuration.

**Context.** The reservoir float needs to read a repeatable water level. First attempt rested the float hanging from its wire (`docs/images/float-mount-1.jpg`), which sat slanted and swung freely — a float switch only reads a consistent threshold when its stem is held in a fixed orientation, so a free-hanging/tilting float gives unreliable, slosh-sensitive readings and an unpredictable empty point.

**Decision.** Route the float's wires through a rigid carbon-fiber rod and bond the rod to the float's threaded collar as one stiff unit (`float-mount-2.jpg`, `float-mount-3.jpg`), then anchor the rod through a hole drilled in the reservoir lid, fixing the assembly vertical and centered (`float-mount-4.jpg`). Bonded with waterproof cyanoacrylate gel (aquarium-rated). The mounting depth sets the empty threshold; depth chosen to trip EMPTY with usable reserve still in the jar (avoids the pump drawing air before it trips).

**Rationale.** A rigid lid-anchored rod holds the float vertical with repeatable travel, and the only reservoir penetration is in the lid — above the waterline, so no leak risk (unlike a side-wall bulkhead, which adds a sealed hole below the waterline). Center mounting keeps the float off the wall and clear of the pump inlet. Glue applied only to the stem/collar and rod-to-lid joints, never the sliding float, so the float remains free (a glued/stuck float would mask an empty reservoir — the dangerous failure direction noted below).

**Validation.** In the final mount with a full reservoir the switch reads `reservoir ok`; drawing the level down past the float flips it to `EMPTY`. Both directions confirmed on the dashboard. `FLOAT_EMPTY_WHEN_CLOSED` polarity correct as-is.

**Known limitation (for the observability backlog).** A disconnected float reads "not empty" (→ ok) due to INPUT_PULLUP, which would let the FSM run the pump dry — the highest-priority item for the planned device-presence/fault-detection work. (The soil probe has the opposite, safer failure: disconnection reads dry, only causing a benign watering attempt.)

**Alternatives considered.** Free-hang from wire (rejected: slanted, slosh-sensitive, unreliable level). Side-wall bulkhead mount (rejected: sealed hole below the waterline = leak risk). Pendulum from lid (rejected: swings, triggers on tilt/slosh).

**Files / images.** `docs/images/float-mount-1.jpg` (failed first mount), `-2.jpg` (float held), `-3.jpg` (rod+float assembly), `-4.jpg` (final, in reservoir).

---

<a id="dl-051"></a>
### DL-051 — Pot tube routing: drilled inlet for gentle delivery

**Date:** 2026-06-06 · **Status:** Active.

**Context.** The outlet tube initially hung over the pot rim, dropping water from height. Water falling from height channels and splashes rather than soaking evenly, and an unsecured tube shifts, changing the outlet-to-probe geometry that watering behavior depends on.

**Decision.** Drilled a hole in the pot side to route the outlet tube so it delivers water at/near the soil surface, calmly, into the root zone — positioned offset from the soil probe (not at the stem, not adjacent to the probe), above the soil/drainage line so it is a tube inlet, not a drainage leak.

**Rationale.** Surface-level delivery soaks the root zone evenly instead of channeling straight down and out the drainage holes. A fixed routing keeps the outlet-to-probe spacing stable, so the closed-loop watering behavior stays consistent run to run. Offset-from-probe placement (per the soil-probe siting decision) lets the probe read general spread, not the inflow point.

**Follow-up.** Confirm on the real plant that water reaches the probe within the settle window (`WATER_SETTLE_MS`, 10 s) and that spacing neither stops watering too early nor overwaters; tune from observed behavior.

**Files.** Physical change to the pot; no firmware change.

---

<a id="dl-052"></a>
### DL-052 — Dashboard watering-system state banner

**Date:** 2026-06-06 · **Status:** Active. Validated end-to-end.

**Context.** The FSM publishes its state to `plant/state/wrover` (retained), but nothing consumed it — the dashboard showed sensors and grow-light status, not what the watering system was actually doing.

**Decision.** Route `plant/state/<device>` in the listener into `system_status` (with `metric` set to `fsm_state` / `pump`, so it does not collide with the `metric IS NULL` online-status query), and render a prominent banner at the top of the dashboard showing the current FSM state, color-coded to match the LED tiers (green = monitoring/watering, amber = reservoir_empty/daily_limit, red = leak_fault/stopped), plus pump status, daily watering seconds used, and last-updated time.

**Rationale.** Reuses existing plumbing (`system_status` table, the status palette already in the dashboard) rather than adding a new table. Storing state with a metric keeps it cleanly separable from device-online rows. The banner makes the system's behavior legible at a glance and remotely (via Tailscale), and mirrors the physical board so screen and bench tell the same story.

**Validation.** Pressing STOP on the board flipped the banner to red "Emergency stop" within a refresh, confirming the full path FSM → MQTT → listener → SQLite → dashboard.

**Files.** `hub/04-listener/listener.py`, `hub/06-dashboard/dashboard.py`.

---

<a id="dl-053"></a>
### DL-053 — Watering-effectiveness watchdog

**Date:** 2026-06-06 · **Status:** Active. Bench-validated; real-plant watering confirmed (soil rose to ~66%).

**Context.** A disconnected or failed float reads "not empty" (INPUT_PULLUP → HIGH), so the reservoir interlock can't catch a dead float — the system could pump a dry reservoir. Hub-side presence detection can't catch this either: the WROVER stays online and keeps reporting `reservoir ok`. The gap (flagged in DL-050) needs a firmware cross-check.

**Decision.** Add a watering-effectiveness watchdog to the FSM. While watering, each completed pulse+settle cycle checks whether the soil actually responded: if `soil_raw` dropped by at least `WATER_RESPONSE_MARGIN` (30 counts) the streak resets; otherwise a no-progress counter increments. After `WATER_WATCHDOG_PULSES` (8) consecutive no-progress cycles the FSM concludes it is acting without effect and trips to a new latched state, `watering_fault` (pump off, clears only on ACK). LED: steady red + yellow together (a unique combo). The dashboard banner shows it in red.

**Rationale.** A closed-loop system should detect when it acts but the world doesn't respond — this catches a dead/disconnected float, an empty reservoir despite a stuck float, a dead pump, a clog, or a kinked tube, all with one feedback check rather than per-sensor diagnostics. Dedicated latched fault (not a silent auto-clearing block) because an ineffective-watering condition means the plant isn't getting water and warrants a human looking at it. Thresholds chosen conservatively (8 cycles ≈ 2 min, ~40 mL, well under the 200 mL cap; small response margin) so a slow-but-working real-soil response does not false-trip; to be tuned with real-plant behavior.

**Validation.** Bench: probe held in air (watering triggered, no soil response) tripped to `watering_fault` after ~8 cycles — red+yellow LEDs, pump off, banner red; ACK cleared it. Progress (wetting the probe mid-watering) correctly reset the streak and prevented the fault. Real plant: a normal watering cycle raised soil moisture to ~66%, confirming water reaches the off-center probe within the settle window (10 s settle adequate for this soil/spacing).

**Known limitation.** Catches dead-float only indirectly (via ineffective watering), not at the moment of disconnection; device-silence (WROVER/Shelly offline) is a separate hub-side concern (next slice).

**Alternatives considered.** Auto-clearing block like daily_limit (rejected: ineffective watering needs human attention, not silent retry). Hub-side presence detection for the float (rejected: can't see a dead float while the WROVER is online). Hardware float-disconnect detection (deferred: more wiring; the feedback watchdog covers more failure modes).

**Files.** `firmware/integrated/src/fsm.cpp`, `config.h`, `hub/06-dashboard/dashboard.py`.

---

<a id="dl-054"></a>
### DL-054 — Grow-light daily photoperiod via Shelly scheduler

**Date:** 2026-06-06 · **Status:** Active.

**Context.** The grow light needed to come on by itself daily so the plant gets consistent light without manual intervention. This is the "schedule-based" path from the deferred lighting decision (vs. closed-loop control on the BH1750), which suits basil — it needs a steady photoperiod, not reactive dimming.

**Decision.** Run a fixed daily photoperiod, 07:00 ON → 19:00 OFF (12h light / 12h dark), on the **Shelly's own built-in scheduler**, configured via its RPC API (`Schedule.Create`) from a committed script (`hub/08-grow-light/set-schedule.sh`). The BH1750 stays report-only, verifying actual light.

**Rationale.** Device-side scheduling is autonomous and robust — the light keeps its schedule even if the Pi, WROVER, or network is down, with no runtime dependency. Setting it via RPC (not hand-tapping the app) keeps the schedule reproducible and documented in the repo. A full photoperiod (on AND off) gives the required dark period; 12h is a sensible, slightly conservative window given supplementary ambient lab light. Lighting stays architecturally separate from the watering FSM (independent concerns).

**Gotcha recorded.** Shelly schedules fire in the device's local time, so the Shelly's timezone/location must be set (America/Chicago) or "07:00" fires at the wrong hour.

**Alternatives considered.** Pi-side cron sending commands (rejected: adds a Pi/network dependency for a fixed schedule, no benefit). Closed-loop control off BH1750 lux (deferred: needs lux→meaning calibration; unnecessary for a fixed photoperiod). On-time only without an off-time (rejected: no dark period; stresses the plant).

**Device note.** Unit confirmed via `Shelly.GetDeviceInfo` as a Shelly Plug US **Gen4** (model S4PL-00116US, app PlugUSG4), not the "Plus Plug US" named in earlier entries — the BOM should be corrected. RPC auth is disabled (`auth_en:false`), so the schedule calls need no credentials. IP `10.6.17.32` (DHCP; verify before re-running the script).

**Files.** `hub/08-grow-light/set-schedule.sh`.

---

<a id="dl-055"></a>
### DL-055 — Device-silence detection (WROVER presence)

**Date:** 2026-06-06 · **Status:** Active. Validated by power-cutting the WROVER.

**Context.** The WROVER published a retained presence message on `plant/status/wrover` (`{"online":true,...}`) and registered a Last-Will (`{"online":false}`) the broker emits on ungraceful disconnect — but the listener never routed that topic, so a WROVER power loss left no recorded trace and the dashboard kept showing its last state as if live (the same blind spot first noticed with the Shelly power-cut).

**Decision.** Route `plant/status/<device>` in the listener into `system_status` (online/offline, metric NULL, so `device_online_status()` reads it). Make the dashboard offline-aware: when the WROVER is offline, the state banner turns gray ("WROVER offline", showing the last known state and its timestamp rather than a stale live-looking state), and the header status pill shows "WROVER offline" in red. Also folds in the `watering_fault` banner mapping that was missed in DL-053.

**Rationale.** The MQTT Last-Will is the native, push-based mechanism for presence — the broker reports the device gone on power loss/crash with no polling, which is exactly the failure mode that matters. Surfacing it on the banner+pill stops the dashboard from implying the system is live when its brain is down. The Shelly's equivalent presence (`plant/grow-light/online`) was already ingested, so this brings the WROVER to parity.

**Validation.** Unplugged the WROVER: within the broker keepalive window the will fired, the listener logged `offline`, and on refresh the banner went gray "WROVER offline" with the last state/time, and the pill went red. Repowering republished `online:true` and the dashboard recovered to live state.

**Known gap / next.** While the WROVER is offline, the environment cards still show the last-published readings without a staleness indicator (they look live). Next tidy-up: dim/flag WROVER-sourced cards as stale when offline. A timeout-watchdog backstop (for a hung-but-still-connected device, which the will misses) is a deferred enhancement.

**Files.** `hub/04-listener/listener.py`, `hub/06-dashboard/dashboard.py`.

---

<a id="dl-056"></a>
### DL-056 — Stale environment cards when the WROVER is offline

**Date:** 2026-06-08 · **Status:** Active. Validated by power-cutting the WROVER.

**Context.** DL-055 made the dashboard banner and header pill offline-aware, but the seven WROVER-sourced environment cards (temp, humidity, pressure, light, soil, reservoir, leak) still showed their last-published readings in normal live styling. A glance could read "offline… but soil 40%, all green," when those values are frozen and possibly hours old — the same staleness blind spot the banner had, left on the cards.

**Decision.** When `device_online_status("wrover") == "offline"`, render those seven cards greyed (status `unknown`) and append "· stale (as of <local time>)" to each card's meta, where the time is the most recent reading timestamp among the WROVER sensors. Cards return to live styling automatically when the WROVER republishes.

**Rationale.** Completes the honesty story started in DL-052/DL-055: every WROVER-derived surface (banner, pill, cards) now visibly stops implying live data when the device is down. Showing the "as of" time lets the operator judge how stale the frozen readings are, and doubles as an indicator of roughly when the device went quiet. Reuses the existing presence signal and `render_card`'s `unknown` styling, so no new mechanism or schema.

**Validation.** Unplugged the WROVER: banner went gray (DL-055) and the seven environment cards greyed with "stale (as of HH:MM)" showing the last-reading time; repowering restored live cards on the next refresh.

**Files.** `hub/06-dashboard/dashboard.py`.

---

<a id="dl-057"></a>
### DL-057 — Soil-moisture trend with watering-episode overlay

**Date:** 2026-06-08 · **Status:** Active. Validated on live data.

**Context.** The dashboard showed soil only as a current card; there was no history and no visible record of when the system watered. The goal was a view that tells the autonomy story — sense dryness, act, verify the soil rises.

**Decision.** Added a "Soil moisture & watering" section (24h / 7-day tabs): a soil-moisture trend line with watering episodes shaded as blue bands, plus a table of episodes (time, duration, approximate mL, Auto/Manual). Dashboard-only — episodes are derived from the existing `fsm_state` history (a span in `watering`/`manual`), with volume estimated from the `daily_pump_ms` delta across each span (~1.0 mL/s, DL-048). No firmware or schema change.

**Rationale.** Reuses data already captured rather than adding new telemetry. Episodes (not individual 5 s pulses) are the meaningful unit and are reliably reconstructable from publish-on-change state transitions. The volume is labeled approximate because it samples cumulative pump time at state transitions, not a flow meter.

**Validation.** Live dashboard shows the soil trend with watering bands and a matching episode table over the 7-day window.

**Files.** `hub/06-dashboard/dashboard.py`.

---

<a id="dl-058"></a>
### DL-058 — mL daily cap and NTP calendar-midnight reset

**Date:** 2026-06-09 · **Status:** Active. NTP sync confirmed on hardware.

**Context.** DL-046/048 left two placeholders: the daily water cap was expressed as pump run-time (`MAX_DAILY_PUMP_MS`) rather than mL, and "daily" was a rolling 24h window measured from boot, so the reset drifted relative to the calendar.

**Decision.** Express the cap in mL: `PUMP_ML_PER_SEC = 1.0` (DL-048) and `MAX_DAILY_PUMP_ML = 200.0`; the cap check converts accumulated pump-on time to mL. Reset the daily counter at **local calendar midnight** using NTP time (`configTzTime` with POSIX TZ `CST6CDT,M3.2.0,M11.1.0` for America/Chicago, DST-aware), detected by a change in `tm_yday`. The rolling-24h window is retained as a **fallback** used only until NTP has synced, so the cap still works if WiFi/NTP is unavailable (consistent with the non-fatal-connectivity principle, DL-040). Accumulation stays internal in milliseconds (integer, precise); the published value and DB schema are unchanged, so the dashboard's history and episode derivation are unaffected. Dashboard banner relabeled from seconds to mL.

**Rationale.** mL is the meaningful unit and the calibration-aware constant keeps the cap correct if the flow rate is ever re-measured. Calendar-midnight reset matches how a daily budget is naturally understood. Keeping the wire format in ms avoids a mixed-unit history in the database for no numeric gain at 1.0 mL/s.

**Validation.** On hardware, NTP synced a few seconds after WiFi connect: `[FSM] NTP time synced: 2026-06-09 13:29 local` — correct Central time (CDT), confirming the TZ/DST string. The mL cap check is numerically identical to the prior ms check at 1.0 mL/s. Midnight reset relies on the verified time and the `tm_yday` comparison; not exercised live (awaits midnight).

**Files.** `firmware/integrated/src/config.h`, `fsm.cpp`, `net_wifi.cpp`, `main.cpp`, `hub/06-dashboard/dashboard.py`.

---

<a id="dl-059"></a>
### DL-059 — Device-presence timeout watchdog (backstop)

**Date:** 2026-06-10 · **Status:** Active. Logic unit-tested; integration smoke-tested in production.

**Context.** DL-055 added presence detection via the MQTT Last-Will, which the broker emits when a device loses power or its TCP link. It does not cover a device that hangs while *still connected* — the socket stays up, the will never fires, but the device stops publishing. That gap was explicitly deferred in DL-055.

**Decision.** Add a hub-side timeout watchdog in the listener. It tracks the last-seen time per watched device (`wrover`), and if one goes silent past `WATCHDOG_TIMEOUT_S` (90 s) it writes an `offline` row to `system_status` (metric NULL), and an `online` row when the device resumes publishing. The check runs every `WATCHDOG_INTERVAL_S` (30 s) on a time-driven tick — not message-driven, since total silence would otherwise stop the trigger from ever running. The listener moved from `client.loop_forever()` to `client.loop_start()` (background network thread, retaining auto-reconnect) plus a watchdog loop on the main thread; the watchdog uses its own SQLite connection, and both connections set `busy_timeout` to tolerate the second writer.

**Rationale.** Reuses the existing presence representation (`system_status`, metric NULL), so the dashboard's offline-awareness (DL-055/056) reacts to watchdog-driven offline exactly as it does to the Last-Will — one unified presence story. Scoped to the WROVER (a known, regular publish cadence) to avoid false positives on the more sporadic grow-light, which keeps its Last-Will coverage. The timeout (90 s) sits well beyond the WROVER's normal publish gaps to avoid false offlines.

**Validation.** Watchdog logic unit-tested: marks offline only after real silence, idempotent (no duplicate rows), recovers on resume, never flags an unseen or fresh device. In production the restructured listener reconnected and ingested normally with no false watchdog warnings and a live dashboard. The genuine hung-but-connected case is hard to induce on demand; the timeout path can be exercised by cutting the WROVER's network while leaving it powered (silence trips the watchdog before the keepalive-driven will).

**Known limitation.** Watches only the WROVER; the grow-light relies on its Last-Will. Timeout is fixed, not adaptive.

**Files.** `hub/04-listener/listener.py`.

---

<a id="dl-060"></a>
### DL-060 — Reboot detection (Piece A of reboot alerting)

**Date:** 2026-06-10 · **Status:** Active. Validated on hardware (two consecutive resets detected).

**Context.** An unexpected WROVER reboot (brownout, flaky supply, pump-induced sag, firmware crash) is a symptom worth knowing about. It was inferable from an offline→online presence blip (DL-055), but never recorded as a first-class event. This is Piece A (detect + record + show); push notification is Piece B (next).

**Decision.** The WROVER already publishes `uptime_s` in its retained status message (on connect and each heartbeat). The listener tracks the last `uptime_s` per device; when it jumps backwards, the device rebooted, and a `metric='reboot'` row is written to `system_status` with `value` = the uptime reached before the reboot. The dashboard shows a caption under the state banner ("↻ Last WROVER reboot: <time> (was up <duration> before)"), escalating to an amber "check power stability" warning at ≥ 2 reboots in 24h (flapping indicator).

**Rationale.** Reuses an existing field (`uptime_s`) — no firmware change. Recorded in `system_status` rather than `fault_events` to avoid ACK semantics (a past reboot is informational, not an active fault); `metric='reboot'` keeps it clear of the presence rows (which filter `metric IS NULL`). `_last_uptime` is touched only from `on_message` (single background thread), so it needs no lock, unlike the watchdog state. First-seen and the retained status on listener restart establish a baseline without false-flagging.

**Validation.** Logic unit-tested (no false flag on first sight or monotonic growth; flags only on a backwards jump). On hardware, two consecutive EN/RST resets were both detected and logged (`uptime 1s < previous 68666s`, then `< previous 51s`), and the dashboard caption rendered correctly.

**Known limitation.** A reboot that occurs entirely while the listener is down is not detected (the listener re-baselines from the retained status); the presence path still records the offline/online transition. Watches the WROVER (only device publishing `uptime_s`).

**Files.** `hub/04-listener/listener.py`, `hub/06-dashboard/dashboard.py`.

---

<a id="dl-061"></a>
### DL-061 — Push notification alerting layer (ntfy)

**Date:** 2026-06-10 · **Status:** Active. All alert branches validated on hardware.

**Context.** The dashboard surfaces problems only when someone is looking at it. The original brief (a self-sufficient plant you can leave alone) wants out-of-band notification — knowing something is wrong without watching. This is Piece B of the alerting arc (Piece A, reboot detection, was DL-060); it also generalises beyond reboots to cover faults and presence.

**Decision.** A new `alerter.py` module imported by the listener, evaluated every ~30 s from the existing watchdog loop. It polls the state already recorded in `system_status` (FSM state, presence, reboot markers) and pushes via [ntfy](https://ntfy.sh) — Pi → ntfy.sh → APNs → phone, so delivery works anywhere the phone has internet, independent of the lab network. Alerting is deliberately selective: notify only on genuine, actionable problems — leak fault and watering fault (high priority), reservoir empty and prolonged offline (default), and flapping reboots ≥ 2/24h (high) — each with a recovery ("Resolved") ping, plus a low-priority daily heartbeat summary at 09:00 local. Normal operation, single reboots, and the daily-limit cap stay dashboard-only. Alerts are edge-triggered and debounced via in-memory state (one alert per transition, never repeated while a condition persists); the offline alert has a 5-min grace so reboots and blips don't page.

**Rationale.** Lives inside the listener (no second service) because the listener already records every transition and has a timer loop. Polling rather than per-message hooks is simpler, naturally debounced, and robust to the firmware re-publishing the same state every 30 s; since the alert-worthy faults latch, a 30 s poll never misses them and ~30 s latency is fine. `notify()` fires on a short-timeout daemon thread so a slow network call never stalls ingestion, and is a silent no-op when `NTFY_TOPIC` is unset, so the listener behaves identically whether or not alerting is configured. The topic is a shared secret, so it lives in the systemd `EnvironmentFile` (`/etc/plant-hub/credentials`), never in the public repo. Standard library only (`urllib`, `zoneinfo`) — no new dependency.

**Validation.** End-to-end on hardware: on restart with two reboots in 24h, the flapping-reboot alert and the daily heartbeat both reached the phone in ~30 s (`ntfy sent:` logged for each). A probe-in-air manual watering latched `watering_fault` and pushed the high-priority alert; clearing it delivered the "Resolved" recovery ping. Outbound HTTPS to ntfy.sh confirmed working through the campus network.

**Known limitations.** Public ntfy.sh is best-effort (fine for a personal project, not life-safety); the topic name is effectively a bearer secret (mitigated by length, self-hostable later). In-memory alert state resets on listener restart, so an ongoing fault may re-alert once on restart. Watches the WROVER; the grow-light relies on its own Last-Will.

**Files.** `hub/04-listener/alerter.py` (new), `hub/04-listener/listener.py`, `hub/05-listener-service/README.md`.

---

<a id="dl-062"></a>
### DL-062 — ESP32-CAM bring-up: root-causing the "dead boards," validating sketch 11

**Date:** 2026-06-11 · **Status:** Active. Validated on hardware (sketch 11 captures frames continuously).

**Context.** Two ESP32-CAM modules had previously failed to flash, which motivated moving the planned vision node to the Seeed XIAO ESP32-S3 Sense (DL-034). Two new ESP32-CAMs plus the XIAO are now in hand. Before committing to the XIAO arc, the original "dead board" failures were re-investigated to settle whether the fault was the boards, the rig, or the toolchain — a question that would otherwise resurface every time a CAM is picked up.

**Finding (root cause).** The failures were never the boards. Three independent issues were stacked. (1) **Toolchain:** Arduino ESP32 core 3.3.9 ships a `platform.txt` that references `tools/flasher.py`, but the file is missing from the released package, so *every* IDE upload failed identically regardless of hardware — a known upstream packaging bug, fixed by fetching `flasher.py` from master, or rolling the core back, or flashing from PlatformIO. (2) **Wiring:** the FTDI ground had been landed on the signal-side `GND/R` pin next to `U0R` rather than the power-return `GND` beside `5V`, leaving the bootloader under-referenced ("Failed to connect: no serial data received"). (3) **Power under load:** the stock CameraWebServer example boot-looped (silent reset at `entry 0x400805b4`, before `setup()` printed anything), consistent with a WiFi current spike browning out a marginal supply — the no-WiFi sketch 11 runs rock-solid on the identical rig.

**Decision.** The two original CAMs (and the two new ones) are confirmed functional and retained as **spares**. **DL-034 stands unchanged — the XIAO ESP32-S3 Sense remains the vision node.** This episode reinforces that choice rather than reopening it: the CAM's manual GPIO0/RST bootloader entry, external-FTDI power dependence, and brownout sensitivity are exactly the friction the XIAO's native USB-C (auto-reset, single-cable power) removes, and the XIAO's S3 + 8 MB PSRAM is where the deferred ML path would live.

**Validation.** Sketch 11 (`firmware/test-sketches/11-esp32-cam/`) was flashed via PlatformIO and ran continuously: PSRAM detected, `esp_camera_init` succeeded, and VGA (640x480) JPEG frames captured steadily at ~14 KB each with a monotonically incrementing counter and no resets. This moves sketch 11 from "committed but unexecuted" to **execution-validated**. Live WiFi streaming was not exercised on the campus network — client isolation (DL-028) blocks browser-to-device — so an actual image is best viewed over a hotspot/home WiFi or a serial-capture path.

**Known limitation.** Validation covers camera init and frame capture only — not WiFi streaming, image quality (focus/exposure/colour), or the eventual image transport. The committed `platformio.ini` hardcodes an FTDI port (`/dev/cu.usbserial-A5069RR4`) that differs per adapter; the live run used a `--upload-port` override rather than editing the committed file.

**Files.** `firmware/test-sketches/11-esp32-cam/` (validated; no code change).

---

<a id="dl-063"></a>
### DL-063 — Grow-light photoperiod verification (lux vs schedule)

**Date:** 2026-06-12 · **Status:** Active — deployed; threshold in a deliberate data-collection phase (see below).

**Context.** The grow-light photoperiod runs *on the Shelly plug itself* (DL-054) so it survives a hub or network outage — but that resilience means nothing on the hub was confirming the light actually came on. A bulb failure, a dropped Shelly, a lost schedule, or an unplugged cord would go silent until the plant suffered. This is the same commanded-vs-measured gap the watering watchdog (DL-053) and presence/reboot detection (DL-059/060) close, now applied to lighting: don't trust that the command worked — verify the physical effect with an independent sensor. (That independent-verification principle is the same discipline safety-critical autonomy, e.g. self-driving, relies on.)

**Decision.** A hub-side check in `alerter.py` (polled from the existing evaluate loop) compares measured BH1750 lux against the expected photoperiod state. During the ON window lux must stay above a threshold; during the OFF window, below it. A mismatch sustained past a grace window raises a default-priority alert ("Grow light may be off" / "still on"), with a recovery ping when it clears. Threshold **30 lux**, sustain **15 min**, all env-overridable.

**Rationale.** Lives hub-side, not in firmware, because lighting and watering are independent concerns (the firmware doesn't control the grow light — the Shelly does) and the lux already flows to the hub. Absolute-threshold (not transition) detection chosen because the measured separation is clean. The 15-min sustain absorbs the 07:00/19:00 switch moments and transient shadows; the check stands down when lux is stale (e.g. controller offline) so a missing reading can't masquerade as a dark light. Note: the light is a blurple (red/blue) panel, and lux is photopic, so it under-reads the spectrum — ~45 lux is ample for the plant and is used here only as an on/off detection signal, not as a plant-light (DLI) proxy.

**Threshold derivation & data-collection phase.** Thresholds were set from measured data, not generic references (DL-021 noted this environment's ambient is far below textbook indoor values). In the current geometry: room-lights-max ≈ 18 lux vs grow light ≈ 44–47 lux at the sensor → a 30 lux line splits the gap with ~12 lux margin each side. Because the rig's geometry drifts as people adjust the light, pot, and breadboard, the threshold is being **validated over several days of real-handling data** — watching that the min-ON and max-OFF populations stay cleanly separated. The value is env-overridable (`GROW_LUX_THRESHOLD` in the credentials file), so retuning needs no code change. **A follow-up DL will record the validated or retuned threshold and link back to this entry.**

**Validation.** Logic unit-tested (lit/dark, grace, recovery, stale stand-down). Deployed and active; the scheduled OFF transition was observed alerting silent (matches expectation).

**Files.** `hub/04-listener/alerter.py`.

---

<a id="dl-064"></a>
### DL-064 — External (manual) watering detection

**Date:** 2026-06-12 · **Status:** Active — built, validated, deployed.

**Context.** If someone waters the plant by hand (or any moisture rise occurs that the system didn't cause), the closed loop already *responds* correctly — soil reads wet, so no watering triggers — but nothing ever *reported* it. That's an observability gap: the system handled the event silently. Where the grow-light check (DL-063) verifies a commanded action produced its effect, this is the complement — detecting when the world changed *without* the system causing it. (Both are the kind of model-vs-reality divergence check that safety-critical autonomy, e.g. self-driving, depends on.)

**Decision.** A hub-side check in `alerter.py` flags a soil-moisture rise of ≥ `SOIL_RISE_THRESHOLD` (15%) over a `SOIL_LOOKBACK_MIN` (30 min) window, **provided the pump did not run** within the lookback plus a settling buffer. Default priority, single debounced alert ("Unexplained watering — did someone water the plant?"). All parameters env-overridable.

**Rationale.**
- *Suppression keyed to the direct pump signal.* The check asks whether the pump was actually commanded on (`metric='pump'`, `status='on'`), not whether the FSM was in a watering mode. The actuator's real dispensation is the truest "did the system add water," and this is correct in the edge case where the controller enters `watering` but aborts before the pump ever runs (e.g. reservoir empty) — that must *not* suppress a genuine external rise. This is the project's commanded-vs-measured principle applied to the suppressor.
- *Settling buffer (30 min beyond the lookback).* Soil keeps climbing for many minutes after the pump stops as water diffuses around the probe. Without a buffer, the system's own post-watering settling would look identical to an external pour and self-trigger. The buffer ensures detection only resumes once even the *baseline* endpoint is past the settling climb.
- *Conservative threshold.* The quiet-hour soil swing (probe noise floor) measured ~2–5%; 15% is ~3× that, so only real pours trigger and routine jitter never does. Endpoints are short averages, not single readings, to reject probe glitches.
- *Correct time windowing.* Timestamps are stored as UTC ISO (`...Z`); the queries normalise them (`julianday(replace(replace(ts,'T',' '),'Z',''))`) so the short windows compare reliably rather than via a brittle string compare.
- *Hub-side, not firmware.* The firmware already responds correctly to external watering; only detect-and-notify was missing, which is an observability concern.

**Threshold derivation.** Δ and the noise floor were read off the logged soil history via read-only hub queries (hourly min/avg/max/swing), separating the ~2–5% quiet-period noise from a real rise — the same instrument-then-tune method used for the lux threshold (DL-063).

**Validation.** Logic unit-tested: pump-run suppression, the 15% bar (a +12% rise stays silent), debounce, re-arm once the baseline catches up, and graceful no-data handling. Deployed and active; the next automatic watering serves as a live negative test (pump-run suppression should keep it silent).

**Files.** `hub/04-listener/alerter.py`.

---

<a id="dl-065"></a>
### DL-065 — Correct timestamp windowing in hub time-range queries

**Date:** 2026-06-12 · **Status:** Active — fixed, validated, deployed.

**Context.** Several hub queries filter "the last N hours/minutes" with `ts >= datetime('now','-N …')`. But the database stores UTC ISO timestamps with a `T` separator and `Z` suffix (`2026-06-12T13:45:00Z`, from `utc_now_iso`), while SQLite's `datetime('now', …)` returns a space-separated string with no `Z`. The comparison is therefore a *string* compare, and at the separator position `T` (0x54) sorts after a space (0x20) — so any row sharing the threshold's calendar date is included regardless of its actual time. A "last 24h" filter could pull in rows up to ~24h older than intended.

**Impact.** `_reboots_24h` (alerter) and `reboots_recent` (dashboard) could over-count reboots, making the flapping-reboot alert slightly eager and inflating the dashboard's reboot count near a date boundary. The chart/history queries (`soil_history`, `power_history`, `watering_episodes`) could show more than the requested window.

**Decision.** Normalise the stored timestamp before comparison and compare numerically: `julianday(replace(replace(ts,'T',' '),'Z','')) >= julianday('now', …)`. Applied to `_reboots_24h` and the four affected dashboard queries. (DL-064's soil queries already used this correct form; this brings the older queries in line.)

**Discovery.** Found while writing DL-064's soil-window queries — the correct pattern there made the naive pattern in the pre-existing reboot/chart queries obvious.

**Validation.** Demonstrated on an in-memory SQLite DB: a reboot 30h ago that shares the calendar date with the −24h threshold was counted by the old query (total 2) and correctly excluded by the fixed query (total 1). Both files compile; deployed and restarted.

**Files.** `hub/04-listener/alerter.py`, `hub/06-dashboard/dashboard.py`.

---

<a id="dl-066"></a>
### DL-066 — Stop listener crash-loop and dashboard DB-locks under concurrency

**Date:** 2026-06-14 · **Status:** Active — fixed, deployed, verified.

**Context.** After ~3 days unattended, the dashboard intermittently failed with `database is locked` and the listener was crash-restarting (PID churn, clustered `sqlite3.OperationalError` tracebacks, multiple restart-heartbeats in one day). Root cause: the hub database ran in rollback journal mode (`journal_mode=delete`); the listener's two writer connections plus the dashboard reader (which had no `busy_timeout`) contended for the database lock, and as the DB grew (159 MB / 301k rows) collisions became frequent. Critically, a `database is locked` error in `alerter.evaluate()` was uncaught by the watchdog loop (which caught only `KeyboardInterrupt`/`SystemExit`), so it crashed the whole process; systemd restarted it and it re-crashed — flapping the entire watchdog/alerting layer. Consequence: a real grow-light fault (the Shelly rebooting to ON past its 19:00 off) went unalerted because the alerter wasn't running.

**Decision.** Three changes:
1. **WAL journal mode** on the listener's main connection — readers and one writer coexist without blocking (the standard fix for multi-process SQLite). Persists at the database-file level.
2. **Dashboard connection** gains `busy_timeout=5000` and `query_only=ON` — a read-write handle is required for WAL shared memory, but writes stay forbidden.
3. **Hardened watchdog/alerter loop** — each iteration is wrapped in `try/except` so a transient DB error logs and continues instead of crashing the process. The alerting layer must survive transient faults; it is the safety net.

**Rationale.** WAL is the canonical fix for SQLite read/write concurrency across processes. The loop-hardening is defense-in-depth — losing the entire alerting layer to one transient exception is far worse than the exception itself, and this incident proved it (the grow-light alert that should have caught the stuck light never fired because the alerter had crashed).

**Validation.** After deploy: `PRAGMA journal_mode` returns `wal`, the `-wal` file is present, the listener runs on a single stable PID with no further lock tracebacks, and the dashboard loads cleanly.

**Related — Shelly.** The grow-light plug was rebooting (~35 min uptime) and booting to ON, overriding the schedule's 19:00 off (the schedule itself was intact). Set the switch `initial_state` to `restore_last` so a reboot keeps the scheduled state, and switched it off. Why the plug keeps rebooting (power/WiFi) is still to be investigated.

**Known follow-up.** The database is 159 MB / 301k rows and growing fast (per-minute Shelly power telemetry + 30s WROVER sensors). WAL fixes concurrency but not query cost or file growth; indexes on `sensor_readings(sensor, ts)` and `system_status(device, metric, ts)` plus a retention/downsampling policy are the next slice.

**Files.** `hub/04-listener/listener.py`, `hub/06-dashboard/dashboard.py`.

---

<a id="dl-067"></a>
### DL-067 — Make windowed queries sargable so they use the existing time indexes

**Date:** 2026-06-14 · **Status:** Active — fixed, validated, deployed.

**Context.** DL-066 stopped the listener crash-loop (WAL + loop hardening), but the *driver* of the lock contention was slow queries holding the database too long. Investigation showed the time indexes already exist (`idx_sensor_readings_sensor_ts` on `(sensor, ts)`, `idx_system_status_device_ts`, etc.) — they were simply not being used. DL-065's correctness fix wrapped the column in a function: `julianday(replace(replace(ts,'T',' '),'Z','')) >= julianday('now', ?)`. Wrapping `ts` in a function makes the predicate **non-sargable**, so SQLite used only the `(sensor=?)` prefix of the index and then scanned every row of that sensor, applying the function to each. For high-frequency sensors (moisture, lux) with months of data that is tens of thousands of rows per call; as the table grew to 301k rows these scans lengthened the lock windows that DL-066 was mopping up after.

**Decision.** Normalise the **threshold**, not the column: `ts >= strftime('%Y-%m-%dT%H:%M:%SZ', 'now', ?)`. Both sides are now identical fixed-width UTC-ISO strings, so the comparison is still correct (lexicographic order = chronological order for this format), and because it is a plain `ts >= <constant>`, the `(sensor, ts)` / `(device, ts)` indexes range-scan it. Applied to all seven windowed queries: three in `alerter.py` (`_reboots_24h`, `_pump_ran_recently`, `_soil_avg` ×2) and four in `dashboard.py` (power history, recent reboots, soil history, watering episodes).

**Rationale.** This keeps DL-065's correctness (the bug it fixed — same-calendar-date rows wrongly included — does not return) while restoring index usage. It supersedes DL-065's *implementation*: same result, far cheaper. General principle: compare timestamps sargably — build the cutoff in the stored format and compare the raw column, never wrap the column in a function inside a WHERE clause.

**Validation.** Live `EXPLAIN QUERY PLAN` on the Pi: the old form planned `USING INDEX idx_sensor_readings_sensor_ts (sensor=?)` (scan within sensor); the new form plans `(sensor=? AND ts>?)` (index range seek). In-memory test confirmed the new queries return identical results to the old form (recent-window avg and lagged-baseline avg both unchanged) while using the index range.

**Files.** `hub/04-listener/alerter.py`, `hub/06-dashboard/dashboard.py`.

---

<a id="dl-068"></a>
### DL-068 — Nightly database retention to bound table growth

**Date:** 2026-06-14 · **Status:** Active — built, validated, deployed.

**Context.** `plant.db` grows without bound: per-minute Shelly power telemetry, ~30s WROVER sensor pushes, and every MQTT message archived. It reached 159 MB / ~826k rows in 10 days (`mqtt_messages` 334k, `sensor_readings` 306k, `system_status` 186k; `actuator_events` 48, `fault_events` 0). DL-067 bounded query *speed* (indexed range scans are independent of table size), but not file or SD-card growth. The dashboard's longest view is 7 days, so no rollup/downsampling is needed — a rolling-window delete suffices.

**Decision.** A nightly `systemd` timer (`plant-retention.timer` → `plant-retention.service` → `retention.py`) prunes the high-frequency tables to per-table windows, since they differ sharply in value:
- `mqtt_messages` — 7 days (raw archive, never queried historically; the biggest table).
- `system_status` — 14 days (alerter/dashboard only look back 24h).
- `sensor_readings` — 30 days (dashboard needs 7; the dominant table — lower to 14 to ~halve steady-state size).
- `runs`, `actuator_events`, `fault_events` — kept forever (sparse, valuable).

All windows are env-overridable (`RETENTION_*_DAYS`) so they tune without a redeploy.

**Rationale / safety.** Deletes are **sargable** (`ts < <cutoff>`, cutoff built in the stored ISO format) so they ride the per-table `ts` index (EXPLAIN: covering-index range scan). They are **batched** with a commit per batch and a brief yield between batches, so a large first-run backlog can't hold a long write lock or balloon the WAL against the live listener — applying the concurrency lessons from DL-066/067. **WAL + busy_timeout** means it waits for the listener instead of erroring and never blocks its reads. The job ends with `wal_checkpoint(TRUNCATE)`. The DB file plateaus via free-page reuse (no VACUUM in steady state); VACUUM is left as an optional manual off-hours step.

**Validation.** In-memory test: prunes only out-of-window rows, in batches, keeping recent rows, with the delete riding `COVERING INDEX idx_sensor_readings_ts (ts<?)`. Live first run removed ~N `mqtt_messages` rows; `sensor_readings`/`system_status` were no-ops (still inside their windows); listener unaffected.

**Files.** `hub/10-maintenance/retention.py`, `hub/10-maintenance/plant-retention.{service,timer}`, `hub/10-maintenance/README.md`.

---

<a id="dl-069"></a>
### DL-069 — Grow-light lux threshold validated against logged data

**Date:** 2026-06-15 · **Status:** Active — confirmed, no change.

**Context.** DL-063 set the grow-light verification threshold at 30 lux with a 15-minute sustain, flagged as data-collection-phase pending validation. ~10 days of logged lux are now available.

**Decision.** Keep 30 lux. The by-local-hour profile shows clean separation: scheduled-OFF hours (deep night) sit at ~0 lux with an ambient ceiling near 15 (excluding the 19:00 transition and the DL-066 stuck-on incident, both legitimate light-on); scheduled-ON hours average ~40–47 lux when the light is on. 30 is ~2× above the off-ceiling and ~30% below the on-level, and the 15-minute sustain filters transients. The threshold stays env-overridable (`GROW_LUX_THRESHOLD`).

**Notes.** Low per-hour minimums during ON hours are real light-off episodes (Shelly rebooting/stuck during the incident window), i.e. the alert correctly catching the plug's unreliability, not threshold error. Mid-morning max spikes (up to ~15k lux) are direct-sun/reflection artifacts and are harmless — they never cause a false "light off" alarm, and the OFF-window ceiling (06:00 max 2.5) confirms sun never triggers a false "light on" alarm.

**Files.** None (configuration/validation only).

---

<a id="dl-070"></a>
### DL-070 — Instrument Shelly uptime/RSSI to separate reboots from WiFi dropouts

**Date:** 2026-06-15 · **Status:** Active — built, validated, deployed.

**Context.** DL-066 found the grow-light Shelly rebooting to ON. Investigation: firmware is current (`1.7.99`; only a `2.0.0-beta1` is offered — not for a depended-on node); uptime at check time was ~2.2 h (not a tight reboot loop); `reset_reason: 4` indicates a fault-triggered restart, not a clean mains power-on; RAM is healthy (`ram_min_free` never hit zero); RSSI is a weak **−72 dBm**; and the telemetry gaps are irregular across all hours. That profile points to mostly **WiFi dropouts** on the flaky campus network (DL-028) with occasional fault reboots — but a telemetry gap alone cannot distinguish a reboot from a dropout: a reboot resets the device's uptime counter, a dropout does not.

**Decision.** Add a hub-side poller (`plant-shelly-monitor.timer` → `plant-shelly-monitor.service` → `shelly_monitor.py`) that samples the Shelly's own `uptime` + `rssi` once a minute via one `Shelly.GetStatus` RPC call, logging both to `sensor_readings` (device=`shelly`) and writing a `metric='reboot'` marker to `system_status` when uptime goes backwards (mirroring the WROVER reboot detection, DL-060). This makes reboot-vs-dropout unambiguous after the fact and yields an RSSI time-series to correlate with the dropout timing — direct evidence for the campus-network case (DL-028). Shelly reboots are recorded but deliberately **not** wired into the alerter: the plug's WiFi is known-flaky, and the grow-light verification alert (DL-063) already pages on real functional impact.

**Rationale.** This is independent measurement of device truth rather than inference from telemetry gaps — the same commanded-vs-measured / independent-verification discipline applied elsewhere. The poller is a stateless timer (previous uptime read from the DB, so detection survives restarts), consistent with the retention timer (DL-068); it uses WAL + busy_timeout like every hub writer, and its rows fall under the 30-day `sensor_readings` retention window so they stay bounded.

**Validation.** In-memory test: climbing uptime logs no reboot; an uptime reset logs exactly one reboot marker carrying the pre-reboot uptime; the uptime+rssi series rows are written. Live first sample logged `uptime=Ns rssi=NdBm` and two `shelly` rows.

**Files.** `hub/11-shelly-monitor/shelly_monitor.py`, `hub/11-shelly-monitor/plant-shelly-monitor.{service,timer}`, `hub/11-shelly-monitor/README.md`.

---

<a id="dl-071"></a>
### DL-071 — Power-chart gridlines + land the DL-067 sargable code

**Date:** 2026-06-15 · **Status:** Active — deployed.

**Context.** Two things. (1) The power-draw chart's x-axis had no vertical gridlines (`showgrid=False`) and sparse ~3-hour ticks, making a point hard to place in time. (2) Investigating that, git history showed DL-067's *code* was never committed — commit `5d717e6` contained only the decision-log entry, so `alerter.py` and `dashboard.py` on `origin/main` still used the non-sargable `julianday(...)` form. (The sargable files were deployed to the Pi at DL-067 time but never staged; a later working-tree copy then overwrote them.)

**Decision.** (1) Power chart: vertical gridlines + fixed ticks — 2-hour spacing on the 24-hour view, 10-minute on the 1-hour view, `HH:MM` labels (`plot_power` now takes the window length to choose the interval). Soil chart left unchanged (its 24h/7d tabs have different tick needs). (2) Land DL-067 for real: all seven windowed queries (three in `alerter.py`, four in `dashboard.py`) now use `ts >= strftime('%Y-%m-%dT%H:%M:%SZ','now', ?)`, restoring index range-scans.

**Validation.** Both files compile; zero `julianday(...)` predicates remain. Sargable plan reconfirmed live (`(sensor=? AND ts>?)`). Dashboard renders the new gridlines.

**Note.** This is the commit that actually lands DL-067's code; the DL-067 entry was accurate in intent and is unchanged.

**Files.** `hub/06-dashboard/dashboard.py`, `hub/04-listener/alerter.py`.

---

<a id="dl-072"></a>
### DL-072 — Housekeeping: unify Shelly device label, dedup import, gitignore handoff

**Date:** 2026-06-15 · **Status:** Active — deployed.

**Context.** A consistency audit after DL-071 found three cosmetic issues, none functional. (1) The DL-070 Shelly monitor logged `device='shelly'` for uptime/rssi/reboot, while the rest of the project labels that same physical plug `device='grow-light'` (power, voltage, online status, actuator) — a split data model. Verified harmless first: the "Shelly online" card reads `system_status … metric IS NULL` (so `reboot` markers are excluded), `latest_sensor` is sensor-scoped (so uptime/rssi rows don't leak into power/voltage), and the flapping alert is `device='wrover'`-scoped. (2) A duplicate `from pathlib import Path` in `dashboard.py`. (3) `HANDOFF-cam-arc.md` sitting untracked in the repo root.

**Decision.** Unify the monitor onto `device='grow-light'` (code + README) and migrate the existing `shelly` rows in `sensor_readings`/`system_status`; remove the duplicate import; gitignore `HANDOFF-*.md`. The service/file/log names stay `shelly-monitor` — they describe the hardware; only the device *data label* follows the project convention. Supersedes the `device='shelly'` choice in DL-070.

**Validation.** Both files compile; zero `device='shelly'` references remain in code or docs; the live migration left 0 `shelly` rows.

**Files.** `hub/11-shelly-monitor/shelly_monitor.py`, `hub/11-shelly-monitor/README.md`, `hub/06-dashboard/dashboard.py`, `.gitignore`.

---

<a id="dl-073"></a>
### DL-073 — Lower soil watering trigger to ~30%

**Date:** 2026-06-15 · **Status:** Active — firmware change flashed 2026-06-19; watering-cycle validation pending next dry-down.

**Context.** The soil looked dry between waterings, and reaching the old trigger took close to a week. Ten days of logged moisture confirm it: a clean, near-linear dry-down of ~4 %/day, so from a ~47% post-water level to the old 21.6% trigger is ~6 days. Basil prefers consistent moisture. (Caveat noted: the capacitive probe reads at root depth, so surface drying ≠ root-zone dry; watering earlier suits basil, with overwatering/root-rot the risk to watch if drainage is slow.)

**Decision.** Lower `SOIL_THRESHOLD_TRIGGER` from 2400 to **2352** in `config.h`; leave `SOIL_THRESHOLD_STOP` at 2200. Percent via the linear calibration (`DRY=2523` → 0%, `WET=1953` → 100%): `raw = 2523 − 0.30×570 = 2352` ≈ **30%** (old 2400 ≈ 21.6%; stop 2200 ≈ 57%). Effect: waters at ~30% instead of ~21.6% — roughly every ~4 days in smaller, more frequent top-ups rather than ~weekly. The hysteresis band is 152 raw counts (~27 points), an order of magnitude above the ~10–16-count sensor noise (DL-020), so no toggling. The daily mL cap (DL-058) still backstops volume.

**Validation.** Threshold lowering is data-driven from the 10-day dry-down curve (~4 %/day). Flashed to the WROVER on 2026-06-19 and verified running clean — heartbeats, all sensors valid, FSM in `monitoring`. At flash time the soil read raw **2034 (~85%)** — wetter than the auto-stop (2200, ~57%) and well below the new trigger, consistent with a recent manual top-up — so watering correctly did **not** fire. The 2352 (~30%) trigger therefore awaits the next natural dry-down; the full cycle (`monitoring` → `watering`, pump fires, soil rises toward ~57%, clean stop, no immediate re-trigger) is to be confirmed then.

**Files.** `firmware/integrated/src/config.h`.

---

<a id="dl-074"></a>
### DL-074 — Hub-side photoperiod enforcement (self-heal the Shelly)

**Date:** 2026-06-16 · **Status:** Active — deployed.

**Context.** The grow light didn't come on at 07:00 (had to be turned on by hand). Diagnosis via the DL-070 monitor: the onboard schedule was intact and enabled and the Shelly's clock was NTP-synced — but the plug is rebooting every ~90 min (9 reboots in 10 h) on weak WiFi (RSSI avg −74.5, worst −82 dBm, DL-028). A reboot around the 07:00 trigger made the onboard scheduler miss it, and `restore_last` kept the (overnight-OFF) state. The DL-063 alert *did* fire (08:15 "may be off" → +30 s "back to normal" — the reboot flap), proving detection works but that there was nothing to correct it automatically. The onboard schedule (DL-054) inherits all of the plug's instability.

**Decision.** Add hub-side enforcement: `photoperiod.py`, run every 2 min by `plant-photoperiod.timer`, asserts the desired state from the Pi's NTP-correct clock over HTTP RPC — symmetric (ON inside 07:00–19:00, hard-OFF outside), idempotent (reads `Switch.GetStatus`, calls `Switch.Set` only when wrong), and quiet (logs only corrections/errors, so the journal records how often the plug was found wrong). The Shelly's onboard schedule is kept as a fast-path fallback; the hub is the enforcer.

**Rationale.** The Pi is always-on, NTP-correct, and reaches the plug over HTTP even while the plug's MQTT/WiFi flaps. Re-asserting every 2 min means any reboot-induced wrong state self-heals within one tick (worst-case ~2 min of darkness, trivial for DLI), so a 07:00 reboot can no longer cost the day — closing the loop from detection (DL-063) to correction. Supersedes DL-054 as the authoritative control path.

**Validation.** `desired_on` unit-tested (ON 07:00–18:59, OFF otherwise). Live: forced the plug ON at night, ran the service, it corrected to OFF and logged the correction.

**Note.** This *masks* but does not cure the reboot/WiFi problem (−82 dBm); plug placement / extender / outlet still to be addressed. Monitoring the plug fit and link.

**Files.** `hub/08-grow-light/photoperiod.py`, `hub/08-grow-light/plant-photoperiod.{service,timer}`, `hub/08-grow-light/README.md`.

---

<a id="dl-075"></a>
### DL-075 — Shelly reboot cause: investigated, not curable in software; masked by the hub

**Date:** 2026-06-17 · **Status:** Active — accepted/monitoring; no code change.

**Context.** The grow-light Shelly Plug reboots chronically (~8–12×/day; 8 between midnight and 10:24 on 06-17), which is what caused the 06-16 missed 07:00 trigger. With the DL-070 monitor's uptime/RSSI/reboot data now accumulated, the cause was investigated rather than guessed.

**Findings (all from logged data + live RPC).**
- **Not WiFi.** RSSI before each reboot was a tight −73 to −75.7 (day avg −75.3), i.e. ordinary middling signal — reboots do **not** cluster at the −82 lows. Reboots are uncorrelated with signal strength, so the weak link is not the trigger. (Signal is still mediocre and worth improving for telemetry reliability, but it is not the cause.)
- **Not memory.** `ram_min_free` ~148 KB, never near zero — no leak.
- **Not an obvious brownout (snapshot).** Live electrical reading nominal: 119.1 V, 60.0 Hz, 15.7 W, 45 °C. A momentary sag wouldn't show in a one-shot reading, but nothing points to it.
- **Consistent fault reset.** `reset_reason: 4` (fault-class, not a clean power-on) on every restart.
- Reseating the plug in the extension box did not reduce the reboot rate.

**Conclusion.** Healthy RAM + nominal power + uncorrelated WiFi + a regular fault-reset every ~1–2 h points to a **flaky unit or firmware bug on this specific hardware** — a replacement/RMA candidate, not something fixable by reseating, relocating, or an extender. Not worth further chasing now.

**Decision.** Accept the reboots and let the **hub photoperiod enforcer (DL-074) mask them** — which it does: the plant had a flawless light day on 06-17 (continuous ON from 07:00, eyewitness-confirmed) through ~10 reboots, with zero hub corrections needed because `restore_last` happened to match the window on each reboot. Keep monitoring via DL-070; revisit (RMA / swap unit) if the rate worsens or if a reboot ever lands the light in a wrong state the hub can't cover.

**Note — telemetry reading lesson.** Power-telemetry gaps during reboots (e.g. the 06-17 "07:11 first-on" and 08:57–09:08 gap) are **MQTT dropouts, not the light turning off** — the light was continuously on by direct observation. With this plug, absence of power data ≠ absence of light.

**Files.** None (investigation/decision only).

---

<a id="dl-076"></a>
### DL-076 — Camera vision arc, slice 1: the Pi image receiver

**Date:** 2026-06-19 · **Status:** Active. Validated on the Pi (curl round-trip, file + DB row written).

**Context.** Opening the camera vision arc. The XIAO ESP32-S3 Sense (vision node per DL-034, bring-up rig cleared in DL-062) will capture periodic JPEGs of the basil and upload them to the hub for a greenness/leaf-area trend. Per the project definition, scope is deliberately bounded: capture → transmit → Pi stores → simple colour metric → dashboard trend. ML classification, disease ID, predictive models, and multi-plant are explicitly post-v1. This entry covers **only the Pi-side receiver**; XIAO wiring and firmware are a later slice with their own DL.

**Decision — transport (option B).** Image bytes travel over **HTTP**; the lightweight capture event and node presence travel over **MQTT** (listener side, added later). Reasoning: images are too large for clean MQTT payloads (the handoff's own warning), so the broker stays reserved for small telemetry/presence while HTTP carries the blob with native large-body support and simple retry. This keeps the XIAO a first-class networked node alongside the WROVER, rather than tethering it (USB-serial was the considered fallback if campus WiFi blocked HTTP — it did not).

**Decision — greenness by Excess-Green, not OpenCV.** Greenness = fraction of pixels whose Excess-Green index (`ExG = 2g − r − b`, normalized RGB) exceeds `GREEN_EXG_THRESHOLD` (0.10), computed with numpy + Pillow. ExG is a standard vegetation index, brightness-robust, and the metric tracks foliage area in frame rather than health stress. OpenCV was deliberately **not** adopted: greenness is trivial colour maths and cv2 is a heavy Pi dependency unjustified until real CV/ML work needs it. This is a conscious deviation from the earlier "OpenCV planned" note.

**Implementation.** `hub/09-camera/image_receiver.py` — a small always-on threaded `http.server`: `POST /image` (raw JPEG) stores the file as `cam-YYYYMMDD-HHMMSS-ffffff.jpg` (microsecond suffix so rapid captures never collide), computes greenness, and inserts `(ts, path, greenness)` into a new `camera_readings` table opened **WAL + busy_timeout** (the DL-066 multi-reader rule) so the dashboard can read while the receiver writes; `GET /health` for liveness. Config via the `/etc/plant-hub/credentials` EnvironmentFile (port, image dir, DB path, threshold). Deployed Pi-local at `/home/basilpi/plant-hub/image_receiver.py`; numpy and Pillow already present in the hub venv.

**Validation.** Deployed and run manually on the Pi; POSTed the colour-swatch fixture from the Mac over the **main LAN address** (`10.6.19.139:8080`, no Tailscale needed — campus isolation did not block Mac↔Pi HTTP). Receiver decoded 1448×1086, stored the file, returned JSON, and wrote the row: `greenness = 0.4817`, matching the chart's roughly-half-green composition — confirming the ExG maths end-to-end. The fixture is retained as `hub/09-camera/test-fixtures/greenness-reference-chart.jpg`, a regression reference for the metric.

**Not yet (later slices).** The systemd service is written (`plant-image-receiver.service`) but not yet enabled. The MQTT capture-event / presence wiring (joining the DL-059 watchdog set), the dashboard latest-image panel and greenness trend, the rolling image-retention window, and all XIAO wiring/firmware are out of scope here and tracked separately.

**Files.** `hub/09-camera/image_receiver.py`, `hub/09-camera/plant-image-receiver.service`, `hub/09-camera/README.md`, `hub/09-camera/test-fixtures/greenness-reference-chart.jpg`.

---

<a id="dl-077"></a>
### DL-077 — XIAO ESP32-S3 Sense vision-node bring-up

**Date:** 2026-06-19 · **Status:** Active — validated on hardware.

**Context.** Opening the firmware side of the camera vision arc. Before any capture/transport logic, the XIAO ESP32-S3 Sense (the vision node, DL-034; rig lessons from DL-062) was brought up in isolation — board + camera only, no WiFi/SD/HTTP — so a failure here points at hardware, not networking. Mirrors the slice discipline that cleared the ESP32-CAM.

**Validation.** Bring-up sketch `firmware/test-sketches/14-xiao-cam/` flashed over a single USB-C data cable and ran clean: **PSRAM 8 MB found**, **camera init OK**, **sensor PID 0x3660 (OV3660)**, and steady SVGA (800×600) JPEG frames at ~16 KB with a monotonic counter and no resets. The XIAO auto-resets into the bootloader over native USB — no FTDI, no GPIO0 jumper, no boot-button dance — exactly the friction the ESP32-CAM imposed and the reason DL-034 chose this board.

**Sensor note.** This unit ships the **OV3660** (3 MP), not the OV2640 named in older docs — newer Seeed Sense boards transitioned to it. The `esp_camera` driver auto-detects the sensor, so firmware is unaffected; greenness (foliage-area colour maths) is resolution-agnostic.

**Cable lesson.** The board would not enumerate on the first USB-C cable — a **power-only cable** carries power but no data, so no serial port appears (`ls /dev/cu.*` showed no `usbmodem`). A data cable fixed it immediately. The power-only cable is not useless: it is the **deployment** power cable (XIAO on the tripod → wall adapter, talking to the Pi over WiFi); it simply cannot program the board. Corollary: a deployed XIAO on a power-only cable has no serial — debugging is then over WiFi/MQTT, not USB.

**Not yet (next slice).** WiFi association and the campus-network path, U.FL antenna seating, the HTTP-POST transport to the Pi receiver (`hub/09-camera`), capture cadence, and top-down mounting — the capture-and-POST slice that follows.

**Files.** `firmware/test-sketches/14-xiao-cam/` (sketch + platformio.ini + README).

---

<a id="dl-078"></a>
### DL-078 — Camera node v1: capture and POST to the Pi receiver

**Date:** 2026-06-20 · **Status:** Active — validated end-to-end on hardware.

**Context.** With the Pi receiver (DL-076) and the XIAO bring-up (DL-077) each proven in isolation, this slice connects them — the first real vision-node firmware. Scope deliberately bounded to the new risk (WiFi + capture + HTTP POST); the MQTT capture event/presence, deployment cadence, and mounting are deferred to later slices.

**Decision.** New production firmware project `firmware/camera-node/` (sibling to `firmware/integrated/` — one firmware per node, not a test-sketch, since this code is permanent and accumulates). Modular like the WROVER: `net_wifi` (bounded boot connect + non-blocking reconnect; WiFi loss non-fatal), `camera` (XIAO `CAMERA_MODEL_XIAO_ESP32S3` pin map, SVGA JPEG in PSRAM), `poster` (`HTTPClient` POST of the raw bytes), `config.h` (endpoint, cadence, timeouts), and a gitignored `secrets.h` (template committed) mirroring the WROVER's credentials pattern. Transport is option B (DL-076): bytes over HTTP to `IMAGE_POST_URL`.

**Validation.** Flashed to the XIAO (U.FL antenna seated). Serial showed camera init OK, WiFi associated to JSU_DEVICE (IP 10.6.17.106), SVGA frames captured and POSTed; the receiver returned `POST 200` with a greenness value, and the Pi independently logged matching `stored cam-*.jpg … greenness=…` rows — both sides observed. The **main LAN address worked** (`10.6.19.139:8080`); campus isolation (DL-028) did not block XIAO→Pi HTTP, so no Tailscale fallback was needed. Greenness tracked scene content (≈ 0.001 on a non-plant scene, rising to ~0.10–0.15 as something green entered frame), confirming the ExG metric responds correctly; real plant values await top-down mounting.

**Notes.** WiFi RSSI was −79 dBm — weak-ish (the same mediocre-signal neighborhood as the Shelly, DL-075); fine here, but the first suspect if deployed-spot POSTs turn flaky. Capture cadence is a short TEST value (20 s) in `config.h`; the deployment cadence (hourly, photoperiod-gated) is a later slice. A protective film over the lens (peeled after this test) can soften images.

**Not yet (later slices).** MQTT capture event + presence (DL-059 watchdog), hourly/photoperiod-gated cadence, top-down tripod mounting, dashboard latest-image panel + greenness trend, rolling image retention.

**Files.** `firmware/camera-node/` (platformio.ini, README, src/{main,net_wifi,camera,poster}.{h,cpp}, config.h, secrets.h.example).

---

<a id="dl-079"></a>
### DL-079 — Receiver plant isolation: greenness on the largest green blob

**Date:** 2026-06-21 · **Status:** Active — validated on the live plant.

**Context.** Full-frame greenness (DL-076) has two weaknesses once the camera is mounted over the real plant: it counts any green in frame (a contaminant risk), and it implicitly assumes the plant stays centered. The pot can realistically be bumped — by cleaning, by people, by knocking the grow-light stand — and the drift would not be noticed until hours of corrupted data later. The metric should locate the plant itself.

**Decision.** Measure greenness on the **largest connected green blob** in the ExG mask (the plant is the dominant contiguous green mass), keeping the full image saved. This is self-locating (survives the pot shifting within frame) and ignores small stray green specks (a breadboard status LED, a leaf highlight) — it is not object tracking, which would be overkill for a stationary plant; "find the green" *is* the tracking here. Three values are recorded: `greenness` (full-frame ExG ratio, unchanged — kept for continuity and the regression fixture); `green_area` (largest blob as a **fraction of the frame**, "how much plant" — a fraction, so resolution-independent and comparable across a capture-size change; the growth signal); and `green_ratio` (green fraction within that blob's bounding box, "how green the plant region is"). Connected components via `scipy.ndimage`; if scipy is absent the code falls back to the full-frame ratio. The `camera_readings` schema gains `green_area`/`green_ratio`, added with `ALTER TABLE` guards so an existing table migrates in place. The one non-plant green source in frame (sticky notes) was removed physically rather than filtered.

**Validation.** Deployed to the Pi (scipy installed in the hub venv) and run against the live mounted basil. The regression fixture still yields **greenness ≈ 0.4817** (full-frame metric untouched). On the plant, `green_ratio` (~0.62) sits well above full-frame `greenness` (~0.20), confirming the blob isolates the plant region rather than the whole beige frame; `green_area` (~0.03) and `green_ratio` were **stable frame-to-frame and held across SVGA/UXGA/QXGA** captures (area ~0.029→0.026, ratio ~0.62→0.56), confirming the fraction-based metrics are resolution-independent. The largest-blob selection correctly tracked the basil, not the breadboard LED.

**Notes.** scipy installs on the Pi 4 from the piwheels aarch64 wheel (scipy 1.18.0, no source build). Full-frame `greenness` falls at higher resolution as finer leaf-gap and soil pixels resolve out of the green mask — expected, and the reason `green_ratio`/`green_area` (measured on the isolated blob) are the durable metrics across a resolution change.

**Files.** `hub/09-camera/image_receiver.py`, `hub/09-camera/README.md`.

---

<a id="dl-080"></a>
### DL-080 — Deployment capture resolution: UXGA

**Date:** 2026-06-21 · **Status:** Active — decided from on-hardware comparison.

**Context.** The OV3660 supports SVGA through QXGA. The deployment resolution trades image detail (useful for a future ML plant-health classifier, which would train on the real captured archive) against payload size over a weak WiFi link (RSSI ≈ −79 dBm) and long-term storage. Decided empirically by capturing the same mounted, lit plant at each size and comparing.

**Evidence.** Three captures (`jpeg_quality = 10`) kept under `hub/09-camera/test-fixtures/resolution-comparison/`: SVGA 800×600 (~33 KB), UXGA 1600×1200 (~110 KB), QXGA 2048×1536 (~170 KB). **SVGA → UXGA is a dramatic detail jump** (SVGA blurs leaf veins/edges; UXGA resolves them — the detail a classifier needs). **UXGA → QXGA is marginal** (small sensor + indoor light limit real detail beyond ~2 MP) while the file is ~55% larger.

**Decision.** **UXGA** (`FRAMESIZE_UXGA`). It captures the bulk of the usable detail; QXGA's extra detail is barely visible and not worth ~55% larger files on a marginal link and in long-term storage. Both UXGA and QXGA posted at 100% over the (good-cable) link, but UXGA leaves more headroom on the weak signal. The Pi-side `green_area`/`green_ratio` metrics are fractions and held steady across all three sizes (DL-079), so the resolution choice does not disturb the greenness trend — it is purely an image-quality-vs-cost call. The `FRAMESIZE_UXGA` change itself lands with the deployment firmware (a later slice); this entry records the decision and its evidence.

**Aside (USB flashing).** Repeated `Write timeout` / lost-connection failures while flashing this series were root-caused to a **marginal USB-C data cable**, not the board or QXGA payload (the failures were on the USB upload, not the WiFi POST). Replacing the cable fixed it. The flaky cable is still usable as a power-only deployment cable. Keep the known-good data cable for reflashing the mounted node.

**Files.** `hub/09-camera/test-fixtures/resolution-comparison/` (svga-800x600.jpg, uxga-1600x1200.jpg, qxga-2048x1536.jpg, README.md).

---

<a id="dl-081"></a>
### DL-081 — Deployment firmware: UXGA, hourly cadence

**Date:** 2026-06-21 · **Status:** Active — firmware edited; flashed at go-live.

**Context.** Moving the camera node from bench-test settings to deployment settings, ahead of an unattended multi-day run. Three changes to `firmware/camera-node/`, none of them new logic — they implement decisions already made.

**Changes.** (1) `FRAMESIZE_UXGA` 1600×1200, implementing the resolution decision of DL-080. (2) `jpeg_quality` 12 → 10 (less compression, more detail for the future training archive). (3) `CAPTURE_INTERVAL_MS` 20 s → 3600000 (hourly).

**Photoperiod gating stays off the node.** The node carries no clock and captures every hour, day or night; whether to *keep* a capture is decided Pi-side by the receiver against the shared grow-light window (DL-082). Rationale (DL): the Pi is the always-on, NTP-correct photoperiod authority (it already runs the enforcer, DL-074), so the window is defined once; the XIAO stays dumb, with no NTP/timezone code to fail on a node that is hard to debug once mounted. The cost is a few discarded dark frames per night — trivial.

**Validation.** UXGA capture + POST already validated on the live plant at 100% over the link (DL-080 evidence run). The cadence and quality values are config constants observed individually during that run; the hourly interval is verified in situ at go-live (first hourly capture lands).

**Files.** `firmware/camera-node/src/camera.cpp`, `firmware/camera-node/src/config.h`, `firmware/camera-node/README.md`.

---

<a id="dl-082"></a>
### DL-082 — Receiver photoperiod gating + run as a service

**Date:** 2026-06-21 · **Status:** Active — validated running on the Pi.

**Context.** Two things were needed to make the camera node fit for an unattended multi-day run: keep the dataset to lit daytime frames, and stop depending on a hand-run receiver in a terminal.

**Photoperiod gating.** The receiver discards any capture POSTed outside the grow-light window — no file, no row, no log (silent). It reads the **same** `GROW_ON_HOUR`/`GROW_OFF_HOUR`/`LOCAL_TZ` environment as the grow-light enforcer (DL-074, `hub/08-grow-light/photoperiod.py`), from `/etc/plant-hub/credentials`, and mirrors its `desired_on()` window logic (including the overnight-wrap case), so the window is defined once and the two cannot drift. Gating is on **time**, not image brightness: a *dark* image arriving *during* the window is still kept, so a grow-light failure surfaces as anomalously low daytime greenness rather than being silently dropped.

**Service.** The drafted `plant-image-receiver.service` (DL-076) was installed and enabled: `active (running)`, `enabled` (auto-starts on boot), `Restart=on-failure`, runs from the hub venv, loads the shared `EnvironmentFile`. It now survives Pi reboots and crashes without a terminal — the property an unattended deployment requires.

**Validation.** Gating unit- and integration-tested (in-window keep / out-of-window `{skipped}` with zero files and zero rows; normal and overnight-wrap windows). On the Pi the service came up `active (running)`, bound `:8080`, and correctly gated night-time posts (it is 23:xx local, outside 07:00–19:00) — the XIAO's POSTs return `{"skipped": "outside photoperiod"}` and nothing is written. The keep-path resumes automatically in daylight.

**Files.** `hub/09-camera/image_receiver.py` (gating); `hub/09-camera/plant-image-receiver.service` installed to `/etc/systemd/system/` (operational, file already in repo from DL-076).

---

<a id="dl-083"></a>
### DL-083 — Camera metrics interpretation guide

**Date:** 2026-06-21 · **Status:** Active.

**Context.** The three recorded values (`greenness`, `green_area`, `green_ratio`) were uncalibrated raw numbers — reasonable to the people who built them, opaque to anyone else (and to future-self). Before an unattended baseline run, the metrics needed a written interpretation so the data is meaningful.

**What the doc says.** `hub/09-camera/METRICS.md` defines each metric in plain terms (`green_area` = plant size as a frame fraction, the growth signal; `green_ratio` = density/lushness within the plant region; `greenness` = full-frame, kept for continuity only), gives the reference readings measured so far, and explains how to read a *trend* (e.g. `green_ratio` falling while `green_area` holds = early yellowing/thinning). It states the honest scope: the camera measures aggregate vigour and growth, not specific defects (holes, localised browning, leaf-vs-soil brown) — those are the later ML phase, for which the hourly archive is the training set.

**Calibration is deferred, deliberately.** Absolute health thresholds require a baseline of *this* plant under *this* light, which the first multi-day run produces. Until then the doc directs reading relative change against the plant's own recent history, not fixed cutoffs; it is to be revised with concrete normal ranges and alert thresholds once a healthy baseline band exists. This entry records that decision so the absence of thresholds is intentional, not an oversight.

**Files.** `hub/09-camera/METRICS.md` (new), `hub/09-camera/README.md` (pointer).

---

<a id="dl-084"></a>
### DL-084 — Camera receiver: store timestamps in UTC

**Date:** 2026-06-21 · **Status:** Active — validated.

**Context.** Surfaced while checking whether the lab's timezone (Jackson, MS = Central) was handled correctly. The Pi's *system* clock was set to America/New_York (Eastern), but the photoperiod gate and grow-light enforcer both compute in America/Chicago (correct for Jackson), so the **gate was already right** and the light was on schedule. The real defect was elsewhere: the camera receiver stamped `camera_readings.ts` with `datetime.now()` — **naive local time** — while the entire rest of the hub stores **UTC** (`listener.utc_now_iso()` = `...strftime('%Y-%m-%dT%H:%M:%SZ')`) and the dashboard reads every `ts` as UTC (`pd.to_datetime(ts, utc=True)`) before converting to the America/Chicago display zone. A naive-local camera ts would be misread as UTC by the dashboard and shifted by the UTC offset.

**Fix.** The receiver now stamps `ts` (and the image filename instant) with `datetime.now(timezone.utc)` formatted `%Y-%m-%dT%H:%M:%S.%fZ` — UTC with a trailing `Z`, consistent with the hub standard. The photoperiod gate is unchanged: it still evaluates `datetime.now(LOCAL_TZ)` in Central, independent of how the row is stored.

**Consequence.** With the receiver storing UTC and the gate using an explicit zone, the **Pi's system timezone no longer affects any stored data or gating** — it is purely cosmetic (journald/`timedatectl` display). No Pi clock change is required for correctness; setting it to America/Chicago is an optional nicety so logs read in local time.

**Validation.** Posted to the patched receiver: stored `ts` ends in `Z` and equals UTC now; the dashboard's own parse (`to_datetime(utc=True).tz_convert('America/Chicago')`) renders it as the correct Jackson local time. The legacy naive-local rows from bring-up are irrelevant — all camera test data is wiped at go-live, so the table starts clean in UTC.

**Files.** `hub/09-camera/image_receiver.py`.

---

<a id="dl-085"></a>
### DL-085 — Shelly self-recovery after an unattended WiFi drop

**Date:** 2026-06-24 · **Status:** Active — installed and running; field recovery pending a real outage.

**Incident.** Returned from a multi-day trip to a photoperiod-fault alert: the grow light had been **off all day**. Root-caused from the logs without changing state first. The Pi enforcer and the independent Shelly monitor both failed every 2-minute tick with `[Errno 113] No route to host` — the Pi had no network path to the Shelly. The Shelly's own clock/schedules were intact and its `uptime` was ~23.5 h (it had **not** rebooted or lost power), so the device was alive but **off WiFi and not auto-reconnecting** — a documented Shelly firmware behaviour (Gen4, fw 1.7.99), not a signal problem (RSSI was -72). Pressing the physical button restored the relay locally; network connectivity returned around the same time. Diagnosis confirmed: WiFi-drop-without-reconnect, unattended.

**Key realisation.** Software on the Pi cannot recover this, because the Pi's only channel to the Shelly *is* the network that is down — you cannot send a "toggle" to an unreachable device. The button worked precisely because it is physical/local. So the recovery must run **on the device itself**, independent of the network. (Ruled out along the way: IP change — the enforcer later succeeded at the same hardcoded IP; and "louder/repeated alerts" — an alert you cannot act on from afar does not restore the light. The fix had to be autonomous on-device recovery.)

**Three-layer fix (all on the Shelly).**
1. **`initial_state = restore_last`** (already set) — a reboot returns the switch to its prior state, so a daytime reboot does not leave the light dark; the Pi enforcer re-asserts within ~2 min regardless.
2. **Daily 02:00 `Shelly.Reboot` schedule** — a blind nightly reboot (light already off, zero plant impact) that clears any half-open WiFi state the watchdog's own check might not detect.
3. **On-device WiFi watchdog script** (`wifi-watchdog.js`) — checks WiFi every 60 s and, after ~5 min of sustained disconnection, calls `Shelly.Reboot()` on itself; auto-starts on boot (so it survives its own reboots). Conservative: only a sustained outage triggers a reboot, and the counter resets the instant WiFi returns, so brief blips do not cause reboot loops.

**Install.** `install_wifi_watchdog.py` pushes the script via the Shelly's local RPC from the Pi — which works under campus client isolation (DL-028), since the Pi can reach the Shelly even when a browser cannot. Idempotent (re-running updates the script in place).

**Lessons.** (a) Recovery for a network-unreachable device must be **on the device**, not commanded over the network. (b) Shelly `Script.PutCode` **rejects non-ASCII** (a UTF-8 em-dash in a comment returned `bad argument 'code'`); the source is ASCII-only and the installer scrubs to ASCII before upload. (c) `PutCode` also caps code length per call — upload in <=512-byte chunks. (d) The Shelly's own onboard schedule was already known unreliable (DL-074); this is a second strike, so if the watchdog does not hold up in the field, the next escalation is an upstream power-cycle plug or replacing the unit.

**Data note.** 2026-06-24 camera captures happened with the light off (dim ambient), so that day's greenness reads low (avg green_ratio ~0.50 vs ~0.53–0.55 on lit days) and is **excluded from the healthy baseline**. 2026-06-22 and 06-23 are clean lit baseline days. The baseline run resumes once the Shelly fix is trusted.

**Files.** `hub/08-grow-light/wifi-watchdog.js`, `hub/08-grow-light/install_wifi_watchdog.py`. Shelly-side (not in repo): daily 02:00 reboot schedule (job id 3); `initial_state` already `restore_last`.

**Field validation (2026-06-29).** Held over a multi-day absence. Across 2026-06-25 to 06-29 the grow light stayed healthy every day (12 lit captures/day, `green_ratio` ~0.49–0.53) and the photoperiod enforcer logged **zero** `No route to host` ticks — the Shelly never went unreachable. Its uptime confirmed the **02:00 daily reboot is firing nightly** (uptime resets each morning), and the watchdog was still `running=True` after several of those reboots, proving auto-start-on-boot survives. Net: the **preventive layer (daily reboot) is validated and the watchdog is armed and reboot-persistent**, but the **reactive WiFi-loss recovery remains untested by a real outage** (nothing dropped — plausibly because the nightly reboot clears accumulated state before it degrades into a drop). Status stays Active pending a real drop to exercise the watchdog.

---

<a id="dl-086"></a>
### DL-086 — Repo audit fixes (CHANGELOG reference, alerter wrap, schema.sql)

**Date:** 2026-06-29 · **Status:** Active.

**Context.** A deep sweep of the repo (decision-log parity, CHANGELOG references, service compilation) came back clean except for three minor pre-existing inconsistencies from an earlier remote audit. None affected the running system; all three are corrected here as a single cleanup slice.

**Fixes.**
1. **Dangling doc reference.** The CHANGELOG claimed `docs/explainers/phase3-hub.md` *and* `docs/hub-setup.md` were added, but the latter was never created. Corrected the line to reference only the explainer that exists; no other broken `docs/*.md` references remain.
2. **Alerter photoperiod wrap.** `_check_grow_light` in `hub/04-listener/alerter.py` computed `expected_on` with the naive `ON <= hour < OFF`, which is wrong for an overnight window (ON > OFF) and was inconsistent with `photoperiod.py` and `image_receiver.py`. Replaced with the wrap-aware form they use. Verified the normal 07–19 window is **identical** to the old formula (zero behaviour change today); the fix only matters if the window is ever set to wrap past midnight.
3. **camera_readings in schema.sql.** Six of the seven tables were defined in `hub/04-listener/schema.sql`; `camera_readings` was created lazily in `image_receiver.py` instead. Added it to `schema.sql` (no `message_id`/`run_id`, since the receiver writes it directly; `ts` is UTC ISO per DL-084). Verified the schema-file columns match the receiver-created table **exactly**, so a database built from `schema.sql` is identical to one created lazily — no drift. The receiver's idempotent `CREATE TABLE IF NOT EXISTS` is left in place as a harmless safety net.

**Validation.** `alerter.py` compiles; wrap logic checked for both window orientations and confirmed identical to the old formula for 07–19; `schema.sql` parses in SQLite and `camera_readings` column types/constraints match the receiver; no dangling `docs/*.md` references remain.

**Files.** `CHANGELOG.md`, `hub/04-listener/alerter.py`, `hub/04-listener/schema.sql`.

---

<a id="dl-087"></a>
### DL-087 — Camera baseline ranges documented in METRICS.md

**Date:** 2026-06-29 · **Status:** Active.

**Context.** The first multi-day camera run produced a clean 7-day baseline (2026-06-22 to 06-29, 84 captures at 12/day; 2026-06-24 excluded as a grow-light-off day, DL-085). The framing is now final (top-down, fixed height — deliberately not lowered, to leave growth headroom and keep leaves clear of grow-light heat), so these ranges are the stable reference for this placement.

**What was documented.** Added an *Observed baseline* section to `hub/09-camera/METRICS.md`: per-day averages for all three metrics, aggregate ranges (median, p10–p90 typical, min–max, stdev) over the 84 included captures, and the run's findings — `green_ratio` stable at a measured ~0.53 (refining the earlier rough ~0.60 figure), `green_area` recording the single prune (~June 25–26) as a mild dip to ~0.019 around June 27–28, and `greenness` confirmed as a noisy continuity-only value. Updated *Calibration status* to note the baseline band now exists.

**Deliberately not done.** No alert thresholds. The metric has only been observed healthy, never under stress, so any "below X = distressed" cutoff would be a guess; thresholds wait for a known-unhealthy reference (the user's call to document ranges only for now).

**Files.** `hub/09-camera/METRICS.md`.

---

<a id="dl-088"></a>
### DL-088 — Silent-camera alert (no image during the lit window)

**Date:** 2026-06-30 · **Status:** Active — deployed and validated live (positive path covered by unit tests; awaiting a real daytime outage for field confirmation).

**Problem.** Every other failure the system catches is "loud" — a fault state, a lux/schedule disagreement, a moisture anomaly. A dead camera is **silent**: the node simply stops POSTing and no `camera_readings` row appears. Nothing watched for that absence, so an unattended camera failure (node power/WiFi loss, or the image-receiver service down) would go unnoticed for as long as the user was away — the same blind spot the grow-light incident (DL-085) exposed, but for the imaging pipeline.

**Approach.** Added `_check_camera()` to `alerter.py` (which already runs inside `plant-listener` with ntfy + dedup). It is an **end-to-end liveness check**: it watches the pipeline's *output* (rows in `camera_readings`), so it fires regardless of which link broke — node, WiFi, POST, or receiver. Logic:
- **Lit window only.** Reuses the wrap-aware `GROW_ON_HOUR`/`GROW_OFF_HOUR` window; outside it the camera is meant to be silent, so the check stands down and re-arms.
- **Dawn hold-off.** On entering the window (or after a listener restart) it starts a monotonic clock and waits one full `CAMERA_STALE_S` before judging, so daybreak — when the newest row is still the previous evening's — does not false-alarm.
- **Staleness.** After the hold-off, if the newest `camera_readings` row is older than `CAMERA_STALE_S` (or there are none), it sends one "Camera may be down" push pointing at both suspects (node and receiver), then a "Camera back" recovery push when rows resume. Edge-triggered/debounced like the other checks.

**Threshold.** `CAMERA_STALE_S` defaults to **7200 s (2 h)** — tolerates one missed hourly capture (the node's RSSI is weak, ~-79 to -83, so an occasional dropped POST is expected) before alerting. Env-overridable.

**Validation.** Seven deterministic scenario tests pass (out-of-window stand-down, dawn hold-off, no-rows alert, stale-row alert, fresh-row quiet, recovery notification, dedup). Deployed to the Pi via diff-before-overwrite + `plant-listener` restart; the listener re-imported `alerter` cleanly (no traceback) and the check correctly stayed silent (deployed at night, outside the window). The positive fire path is unit-proven; a real daytime camera outage will be the field confirmation.

**Files.** `hub/04-listener/alerter.py`.

---

<a id="dl-089"></a>
### DL-089 — FSM maintenance mode (intentional, persisted watering pause)

**Date:** 2026-06-30 · **Status:** Active — compiled, flashed, and validated on-device.

**Problem.** There was no clean way to *intentionally* stop watering. A dry-down for pest control (letting the surface dry to discourage fungus gnats) meant removing the delivery tube, which — correctly — tripped the DL-053 watering-effectiveness watchdog into `ST_WATERING_FAULT` and left the system sitting in an error state all day. That conflates "deliberately paused" with "broken": it looks like a fault, it can mask a *real* fault, and it clears straight back to watering. An intentional pause deserves to be a first-class state.

**Design.** Added `ST_MAINTENANCE` to the FSM:
- **Blocks watering, but is not a fault.** Safety (leak, stop button) is still evaluated first every tick and overrides maintenance, so nothing about pausing disables protection. The pump is held off while paused.
- **Distinct, calm signalling.** Steady green+yellow LEDs (no red, no buzzer) and a `maintenance` state published on the retained state topic. Because `maintenance` is not in the alerter's `FAULT_ALERTS` and there is no low-moisture alert (the only soil alert watches for *rises*), the drying-out triggers no false notifications.
- **Toggled by a long-press of the MANUAL button** (≥ `BTN_LONGPRESS_MS` = 2 s). Button handling gained release-edge and long-press-edge detection; a *short* press still does a manual watering pulse (moved to the release edge), a *long* press enters/leaves maintenance. STOP and ACK are untouched.
- **Persisted in NVS** (`Preferences`, namespace `plant`, key `maint`) so an intentional pause survives a reboot/power blip — essential for a multi-day dry-down. Restored on boot in `fsm_begin()`.

**Validation (on-device).** Compiled clean (Preferences linked; flash 63.5%). On the WROVER: a long-press entered maintenance directly from the watering state (`[PUMP] OFF`, `-> maintenance`); the system then held for many ticks with soil at 27–29 % (above the ~30 % trigger) and **did not water**, confirming the pause overrides the dry-soil trigger; a reboot came back `init -> maintenance (restored from NVS)`, confirming persistence. Known cosmetic: on the *first-ever* boot of this firmware a single `nvs_open failed: NOT_FOUND` [E] line prints before the `plant` namespace has been written; `getBool` returns the default and it self-resolves after the first pause is set (the reboot showed no such error). Not yet exercised (left paused for the dry-down): exiting via long-press and the release-edge manual-water tap — both symmetric to what was tested; to be verified on resume.

**Deferred.** A *remote* maintenance toggle (from the dashboard/Pi) would require adding the WROVER's first MQTT command-subscribe channel — a separate, larger slice. This slice is the local (button) mechanism.

**Files.** `firmware/integrated/src/config.h`, `firmware/integrated/src/fsm.h`, `firmware/integrated/src/fsm.cpp`.

---

<a id="dl-090"></a>
### DL-090 — Dashboard camera panel (+ maintenance state display)

**Date:** 2026-06-30 · **Status:** Active.

**Context.** The camera data (`camera_readings`) existed in the DB and `METRICS.md` but was not visible in the Streamlit dashboard. Added a "Plant camera" section so the plant can be watched at a glance — useful right now during the gnat dry-down.

**What was added.**
- **Latest capture** — the newest image with its local timestamp, plus `green_ratio` and `green_area` as cards beside it. `green_ratio` is colour-coded against the baseline band (ok/warn). Guarded for "no captures yet" and "file missing on disk."
- **Greenness trend** — a plotly chart with 24h / 7d tabs (matching the soil section): `green_ratio` on the left axis (primary foliage metric), `green_area` on a right axis (~25x smaller scale), with the **DL-087 baseline band** shaded as the normal reference and the baseline median as a dotted line. Full-frame `greenness` is omitted as noise.
- **Baseline as named constants** (`GREEN_RATIO_BASELINE_LOW/HIGH/MEDIAN`) near the top of the dashboard, with a comment to update them if the baseline is re-established — so revising the band later is a one-line edit rather than a hunt through plot code.
- **Maintenance state display.** DL-089 added the `maintenance` FSM state, but the dashboard's `STATE_DISPLAY` didn't know it, so the banner rendered a bare grey "maintenance". Added the entry so it shows as an amber "Maintenance — Watering paused intentionally; long-press MANUAL to resume."

**Validation.** Rendered on-device (confirmed in-browser): the panel shows the latest image, the metric cards, and the trend with the baseline band; the banner correctly reads "Maintenance." Real-device testing then surfaced performance issues on Safari/mobile (image not loading, page not scrolling) driven by the 10 s full-page rerun against a now-heavier page — addressed in DL-091.

**Files.** `hub/06-dashboard/dashboard.py`.

---

<a id="dl-091"></a>
### DL-091 — Dashboard performance pass (refresh cadence + image)

**Date:** 2026-06-30 · **Status:** Active.

**Problem.** Real-device testing of DL-090 showed the page failing on slower browsers: on Safari and mobile the plant image would not appear and the page would not scroll to the bottom; everything felt sluggish. Root cause: Streamlit re-runs the *entire* script on every refresh, and the refresh was every 10 s against a page that had just grown to six plotly charts plus a full-size (UXGA, ~110 KB) image. On slower browsers each rerun outlasted the gap between them, so it cancelled the in-flight image download and blocked scrolling. Fast machines (Windows/Chrome) had enough headroom to hide it.

**Fix.**
- **Refresh 10 s -> 30 s.** The vital numbers don't change second to second; a 3x slower cadence gives the page time to finish rendering (and load the image) between reruns, and makes the full-page "rerun" overlay far less intrusive.
- **Downscale + cache the image.** A cached loader (`st.cache_data`, keyed on the capture path) resizes the image to 800 px wide once per new hourly capture instead of re-serving the full UXGA file every rerun; falls back to the raw path if resizing fails. Pillow was already in the venv (the receiver uses it).

**Validation (on-device).** After deploy: the full page renders top-to-bottom on Mac Chrome + Safari and on mobile, the Safari image loads, and scrolling works. Mobile is still somewhat heavy — expected, since the page still runs all six charts every rerun.

**Deferred (the real structural fix).** `st.tabs` would not help (Streamlit runs every tab's code each rerun). The proper improvement is a **multipage app** (a lean overview page plus separate Camera / Watering / Power pages that only load when visited), optionally with `st.fragment` so only the status banner refreshes on the fast cadence. Deferred as a possible dashboard restructure after Phase 5.

**Files.** `hub/06-dashboard/dashboard.py`.

---

<a id="dl-092"></a>
### DL-092 — Rolling camera-image retention

**Date:** 2026-06-30 · **Status:** Active.

**Context.** The hourly camera captures (~110 KB each, ~1.3 MB/day) accumulate on the Pi's SD card with no bound — roughly 0.5 GB/year. The DB side was already trimmed nightly by the retention job (DL earlier), but that job only pruned rows; the image files were never touched. This closes that gap.

**Decision — prune files, keep rows.** The `camera_readings` metric rows (`green_ratio`, `green_area`, `greenness`) are tiny and are the long-term growth signal, so they are kept; only the large JPEG **files** are pruned on a rolling window. Old rows will point at deleted files, which is harmless: the dashboard guards a missing file and only ever displays the newest capture (never old enough to be pruned). This decouples cheap, valuable metric history from expensive image storage.

**Implementation.** Added `prune_images(image_dir, days)` to the existing nightly `retention.py` (no new service). It scans `IMAGE_DIR` and deletes `*.jpg` files whose mtime is older than `IMAGE_RETENTION_DAYS`, logging the count and MB freed. mtime equals capture/write time in normal operation and is timezone-agnostic (an absolute epoch compare), avoiding the UTC-vs-local ambiguity of parsing filenames. A **filesystem scan** (rather than driving off the DB) was chosen so it also sweeps any orphan files and needs no DB writes — fully decoupled from the metric history. It runs after the DB connection is closed, and guards a disabled window (`days <= 0`) and a missing directory. Both `IMAGE_DIR` (default `/home/basilpi/plant-hub/images`) and `IMAGE_RETENTION_DAYS` are env-overridable.

**Window.** 90 days (~120 MB) — chosen for more visual history; still modest on the SD card. Metrics are retained regardless.

**Validation.** A unit test covered old/recent/non-JPEG/uppercase-`.JPG` files plus the disabled and missing-directory guards (only files older than the window deleted, correct count). On the Pi, a by-hand run reported `images: removed 0 files older than 90d` — correct, since the oldest capture is only ~9 days old — and the `done:` line now reports both rows and image files.

**Files.** `hub/10-maintenance/retention.py`.

---

<a id="dl-093"></a>
### DL-093 — Remote maintenance command (slice 1: WROVER subscribe + act)

**Date:** 2026-07-01 · **Status:** Active.

**Context.** Maintenance mode (DL-089) could only be toggled by a physical MANUAL long-press. With the device parked in maintenance for the gnat dry-down, that meant walking to the board to change anything. This adds a remote path — and it is the WROVER's **first inbound MQTT command**; until now the device only published.

**Design — tightly scoped.** The WROVER subscribes to exactly one topic, `plant/cmd/maintenance`, payload `on` or `off` (non-retained, QoS 0). Subscribing to a single, specific topic — not a wildcard — is the safety scoping: the only action the command channel can cause is toggling the intentional pause, never running the pump. Watering stays gated behind physical presence and the FSM's own safety logic.

**Flow.** The MQTT callback parses the payload and calls `fsm_request_maintenance(bool)`, which sets a pending flag. `fsm_tick()` consumes the flag **once per tick** (cleared unconditionally, so an inapplicable request is dropped) and applies it through the *same* safety-ordered branch as the button: leak/stop/faults still override, entering pauses the pump, exiting returns to monitoring. The main loop already runs `mqtt_tick()` before `fsm_tick()`, so a command lands the same iteration. The remote path is idempotent (`on` while paused is a no-op) and logs a `via remote` variant to distinguish it from the button. The subscription is re-established on every reconnect, since subscriptions do not survive a broker reconnect.

**Validation (on-device).** Flashed; on boot the FSM restored maintenance from NVS and the monitor showed `MQTT: subscribed to cmd/maintenance`. Publishing `on` from the Pi (`mosquitto_pub`) produced `MQTT: remote maintenance ON` with the FSM staying in maintenance, pump off, no watering — the full broker -> device -> callback -> FSM path, confirmed safe and idempotent. The enter guard was also implicitly confirmed: soil sat at raw ~2380 (past the 2352 trigger) yet did not water, because maintenance suppresses it.

**Not yet exercised.** The `off` / exit transition was deliberately not tested: exiting to monitoring with soil past the trigger would immediately water and end the dry-down. It is correct by construction (mirrors the validated button exit) and will get its first real run when the dry-down ends — which is also its first genuine use.

**Next.** Slice 2 — a dashboard button that publishes the same command, so the toggle is available from the UI, not just the CLI.

**Files.** `firmware/integrated/src/config.h`, `firmware/integrated/src/fsm.h`, `firmware/integrated/src/fsm.cpp`, `firmware/integrated/src/net_mqtt.cpp`.

---

<a id="dl-094"></a>
### DL-094 — Remote maintenance command (slice 2: dashboard button)

**Date:** 2026-07-01 · **Status:** Active.

**Context.** DL-093 added the remote command channel; the CLI could toggle maintenance over Tailscale but the dashboard could not. This adds the button — the **dashboard's first action control**. Until now it was a pure read-only view.

**Design.** A single state-aware button sits under the status banner. It reads the current FSM state and offers only the opposite action: "Pause watering (maintenance)" (publishes `on`) when running, "Resume watering" (publishes `off`) when paused. It is hidden during fault states (leak/stopped/watering_fault), where a maintenance toggle would not apply. On click it publishes to `plant/cmd/maintenance` via a paho one-shot (`mqtt.publish.single`) and shows a sent notice; it never assumes success — the WROVER is the source of truth, and the banner reflects the real state on the next 30 s refresh. The click is the only trigger (Streamlit's `st.button` returns True only on the click rerun), so auto-refresh reruns cannot re-fire it.

**Scope / safety.** The button publishes only maintenance on/off — same tight scope as the firmware subscription (DL-093); no pump control. Database access stays read-only (`query_only=ON`); the control acts purely by publishing MQTT, never by writing the DB, so the read-only guarantee on the data is preserved.

**Infra.** The dashboard service previously had no `EnvironmentFile`, so it lacked broker credentials. Added `EnvironmentFile=/etc/plant-hub/credentials` to `plant-dashboard.service` (matching the other hub services) so it can read `MQTT_USER`/`MQTT_PASS`. systemd reads the root-only file as root before dropping to the `basilpi` user, so no file-permission change was needed.

**Validation.** Deployed; the button renders under the banner and correctly showed "Resume watering" — confirming it read the live maintenance state. The publish/click path was not exercised end-to-end here: with the device mid dry-down, clicking Resume would publish `off`, exit to monitoring, and immediately water (soil is past the trigger). It gets its first real run when the dry-down ends — alongside the DL-093 exit-path check already parked for that time. The command channel itself was re-confirmed via the CLI `on` publish.

**Files.** `hub/06-dashboard/dashboard.py`, `hub/07-dashboard-service/plant-dashboard.service`.

---

<a id="dl-095"></a>
### DL-095 — Dashboard multipage restructure

**Date:** 2026-07-02 · **Status:** Active.

**Context.** The dashboard was a single ~885-line script. Streamlit re-executes the whole script every rerun (30 s auto-refresh), so all six Plotly charts plus the camera image rendered every cycle — usable everywhere after DL-091 but still heavy on mobile. `st.tabs` does not help (every tab's code runs each rerun). Multipage — where only the visited page's code runs — is the real fix.

**Design.** Split by current-value vs history, not by topic. A lean **Overview** carries the vital glance — status banner, faults, current-state cards, latest capture with its green_ratio/green_area values, and the plant-environment cards — all single-row reads, no charts. The trend charts move to their own pages: **Camera** (green trend), **Watering** (soil + episodes), **Power** (power draw + listener-run status), **Controls** (the DL-094 maintenance toggle). Nav uses `st.navigation`/`st.Page` (Streamlit 1.58 on the Pi venv). Shared constants and helpers live in `dash_common.py`, imported by every page; page-specific query/plot helpers stay in their own page file. The move is behavior-preserving — every render block and helper is byte-identical to the pre-split file (AST/verbatim extraction), so no query, chart, or control logic changed.

**Consequences.** `initial_sidebar_state` flips `collapsed`→`expanded` because the sidebar now hosts the page nav (mobile still auto-collapses to a hamburger). The entry keeps the name `dashboard.py`, so `plant-dashboard.service` (ExecStart, `EnvironmentFile`) is untouched. The 30 s auto-refresh stays global (one `st_autorefresh` in the entry); per-page cadence and `st.fragment` are deferred to DL-096. The latest-capture block appears on both Overview (glance) and Camera (full view) — the one intentional duplication; same helpers, same output.

**Deploy.** Pi tree is now `dashboard.py` + `dash_common.py` + `dash_pages/{overview,camera,watering,power,controls}.py` under `/home/basilpi/plant-hub/`. No new dependencies (`streamlit_autorefresh`, Pillow already present). DB path unchanged (`dash_common.py` sits in `plant-hub/`, so `Path(__file__).parent / "plant.db"` resolves the same).

**Validation.** Deployed to the Pi as `dashboard.py` + `dash_common.py` + `dash_pages/{overview,camera,watering,power,controls}.py`. The first restart failed with `ModuleNotFoundError: No module named 'dash_common'` because that file had not been copied to the Pi; after copying it, the service restarted clean — no journal errors, and the dashboard serves HTTP 200. All five pages load and the maintenance toggle renders on Controls. Confirmed on desktop and phone.

**Files.** `hub/06-dashboard/dashboard.py`, `hub/06-dashboard/dash_common.py`, `hub/06-dashboard/dash_pages/overview.py`, `hub/06-dashboard/dash_pages/camera.py`, `hub/06-dashboard/dash_pages/watering.py`, `hub/06-dashboard/dash_pages/power.py`, `hub/06-dashboard/dash_pages/controls.py`.

---

<a id="dl-096"></a>
### DL-096 — Overview recomposition

**Date:** 2026-07-02 · **Status:** Active — deployed.

**Context.** Reviewing the live DL-095 Overview on desktop and phone surfaced three composition issues: active faults sat mid-page rather than with the other system-status signals; the listener-run panel had been parked on the Power page though it describes the whole hub, not power; and the latest-capture block repeated the `green_ratio`/`green_area` cards that already appear on the Camera page.

**Decision.** Recompose the Overview top-to-bottom as: status banner, ESP32 reboot review, active faults, listener-run, current state, latest capture (image only), recent activity, plant environment. Faults and listener-run now form one system-status cluster directly under the reboot review. The listener-run panel moves off the Power page (its now-unused `current_run`/`format_local` imports are dropped there). The Overview's latest capture keeps the image but drops the two green-metric cards, which remain on the Camera page's trend. No query or helper logic changed — only which page renders each block, plus removal of the redundant cards.

**Validation.** Patch applied on the Mac; `overview.py` and `power.py` redeployed to the Pi; service restarted clean (no journal errors, HTTP 200). Overview renders in the new order with the image-only capture; Power no longer shows listener-run. Confirmed on desktop and phone.

**Files.** `hub/06-dashboard/dash_pages/overview.py`, `hub/06-dashboard/dash_pages/power.py`.

---

<a id="dl-097"></a>
### DL-097 — Grow light page (Power renamed) + Overview slim

**Date:** 2026-07-02 · **Status:** Active — deployed.

**Context.** After DL-096, "Power" was a thin page (a lone power-draw trend), and the recent-activity table — grow-light on/off events — sat on the Overview. Both describe the grow light, so they belong together; and recent activity is not vital-glance material for the Overview. A System page was considered for the operational panels but dropped: listener-run, the ESP32 reboot review, and device-online are things worth monitoring on time, so they stay on the Overview.

**Decision.** Rename the Power page to **Grow light** (`power.py` -> `growlight.py`; nav title "Grow light", bulb icon) and move the recent-activity table onto it, since those on/off events are grow-light events. Remove recent activity from the Overview, which stays the vital glance: status banner, active faults, ESP32 reboot review, listener-run, current-state cards, latest capture, and environment cards. Set the sidebar order to Overview · Watering · Camera · Grow light · Controls, and switch the Controls icon to a gear. No query or helper logic changed — only page composition, the file rename, and nav metadata.

**Validation.** Patch applied on the Mac with the rename tracked (76% similarity); `dashboard.py`, `growlight.py`, and `overview.py` redeployed and the stale `power.py` removed from the Pi; service restarted clean — no journal errors, dashboard serves HTTP 200. The Power tab is gone, Grow light carries the draw trend plus the on/off table, and the Overview no longer lists recent activity.

**Files.** `hub/06-dashboard/dashboard.py`, `hub/06-dashboard/dash_pages/growlight.py` (renamed from `power.py`), `hub/06-dashboard/dash_pages/overview.py`.

---

<a id="dl-098"></a>
### DL-098 — Dashboard README rewrite + screenshot refresh

**Date:** 2026-07-02 · **Status:** Active.

**Context.** The `hub/06-dashboard/README.md` had drifted badly from reality after DL-090/094/095/097: it called the app read-only and single-file, listed only `dashboard.py` + `config.toml`, described the old one-page layout with environment *placeholders*, and its `pip install` line omitted `pillow` and `paho-mqtt` — both now imported, so following it would break the camera image and the maintenance publish. The committed screenshots still showed the pre-multipage UI.

**Decision.** Rewrite the README to match the deployed system: the multipage tree (`dashboard.py` router, `dash_common.py`, and the five `dash_pages/` files), a per-page description, the live plant-environment cards, and the accurate framing — read-only over the data with one scoped control (the maintenance toggle publishes MQTT, never writes the DB). Correct the dependency list (`streamlit pandas plotly streamlit-autorefresh pillow paho-mqtt`) and note the control needs `MQTT_USER`/`MQTT_PASS` via the service `EnvironmentFile`. Replace the desktop screenshots with four current captures (Overview, Watering, Camera, Grow light) under descriptive names; drop the stale mobile shots. The decision log is left as historical record — only current-state docs are corrected.

**Files.** `hub/06-dashboard/README.md`, `docs/images/dashboard-{overview,watering,camera,growlight}.png` (added), `docs/images/dashboard-desktop-3.png` + `docs/images/dashboard-mobile-{1,2}.png` (removed).

---

<a id="dl-099"></a>
### DL-099 — Top + service README corrections

**Date:** 2026-07-02 · **Status:** Active.

**Context.** With the dashboard README rewritten (DL-098), two docs still described an older reality. The top-level README called the dashboard "read-only" (it has had the scoped maintenance control since DL-094) and pointed at the now-removed `dashboard-desktop-1/-2.png`. The dashboard-service README claimed the service needs no MQTT credentials and listed remote access as "LAN only, Tailscale comes next" — both false since DL-094 (`EnvironmentFile`) and DL-038 (Tailscale).

**Decision.** Correct the top README's dashboard summary — read-only over the data, with one scoped MQTT-publishing control — and repoint its two images to `dashboard-overview.png` and `dashboard-watering.png`, removing the orphaned `dashboard-desktop-1/-2.png`. Fix the service README: the dashboard now loads MQTT credentials via its `EnvironmentFile` (DL-094) for the maintenance publish, and remote access over Tailscale (DL-038) is in place, leaving only HTTPS-on-the-app and dashboard auth as not-yet-handled. This closes the documentation truth-up; the three older audit findings (the CHANGELOG reference, the `alerter.py` photoperiod wrap, and `camera_readings` in `schema.sql`) were already resolved in DL-086.

**Files.** `README.md`, `hub/07-dashboard-service/README.md`, `docs/images/dashboard-desktop-{1,2}.png` (removed).

---

<a id="dl-100"></a>
### DL-100 — Per-page refresh cadence

**Date:** 2026-07-03 · **Status:** Active — deployed.

**Context.** The dashboard refreshed on one global clock: a single `st_autorefresh` in the entry reran the whole current page every 30 s. That is far faster than most pages' data actually changes — the camera captures hourly (`CAPTURE_INTERVAL_MS = 3600000`) and Shelly power is sampled once a minute — so the Camera page, for example, redrew its Plotly trend ~120 times between new data points. The multipage split (DL-095) already removed cross-page work; this sizes each page's own refresh to its data rate.

**Decision.** Remove the global `st_autorefresh` from `dashboard.py` and give each page its own, keyed and tuned: Overview and Controls 30 s (status and the maintenance banner should feel live), Watering and Grow light 60 s (soil moves slowly; power is sampled minutely), and Camera 5 min (captures are hourly, so 5 min still surfaces a new frame quickly with ~10x fewer redraws). `st.fragment` was considered for the Overview banner but rejected — post-DL-095 the Overview carries no charts, so its 30 s rerun is already cheap and a fragment would add complexity for a negligible gain.

**Follow-up (same DL).** The Overview's "Last refreshed … · auto-refresh every 30s" caption became misleading once cadence varied per page, so the trailing clause was dropped; the caption now shows only the last-refresh time, which is correct on every page.

**Validation.** Deployed; service restarted clean (no journal errors, HTTP 200). The Camera page no longer flashes every 30 s while the Overview still ticks at 30 s.

**Files.** `hub/06-dashboard/dashboard.py`, `hub/06-dashboard/dash_pages/{overview,watering,camera,growlight,controls}.py`.

---

<a id="dl-101"></a>
### DL-101 — Clear the use_container_width deprecation warnings

**Date:** 2026-07-03 · **Status:** Active — deployed.

**Context.** Streamlit 1.58 on the Pi deprecated `use_container_width`; every refresh logged "Please replace `use_container_width` with `width` … removed after 2025-12-31" for each chart, dataframe, and image (confirmed firing in the service journal). Purely log noise — the widgets still rendered — but it cluttered the journal, and the service README already flagged it as noise to clean up.

**Decision.** Replace all 11 `use_container_width=True` calls with `width="stretch"` — Streamlit's own recommended replacement — across `camera.py`, `growlight.py`, `overview.py`, and `watering.py`. `st.plotly_chart` was the risk: it has a separate `**kwargs`->`config` deprecation and a known upstream regression where passing `width=` can itself warn. On redeploy the journal was checked and is free of both the `use_container_width` warning and any `plotly_chart` kwargs warning. The now-obsolete "Known noise in the logs" section was removed from the dashboard-service README.

**Files.** `hub/06-dashboard/dash_pages/{camera,growlight,overview,watering}.py`, `hub/07-dashboard-service/README.md`.

---

<a id="dl-102"></a>
### DL-102 — Documentation currency audit

**Date:** 2026-07-09 · **Status:** Active — complete (all five sections landed).

**Context.** A doc-only sweep after the DL-095–101 dashboard restructure found the deep component docs current (the dashboard README, DL-098; the grow-light README's Pi-enforcer writeup, DL-074) but several front-of-repo and index documents lagging the system: the root README still cited a 57-entry log, framed the deployed vision node (DL-076–090) as roadmap, and described the grow light as plug-scheduled rather than Pi-enforced (DL-074); the CHANGELOG stopped at DL-094; the explainers index omitted `tuning-from-data.md` and used pre-existence framing; and two component READMEs (`hub/08-grow-light`, `hub/09-camera`) lagged their own files. The decision-log index/anchor parity and all image references were clean. None of this affects the running system — it is documentation drift only — so it is corrected as a single audit, applied one document per commit for reviewability.

**Fixes.** Applied in per-document sections; each lands as its own commit and appends a Validation line here as it deploys.
1. **Root `README.md`.** Corrected the decision-log count (57 → 101, both mentions); moved the camera vision node from "Next/Roadmap" to a completed Phase 4 (matching the deployed `firmware/camera-node/` and `hub/09-camera` service) and reframed the roadmap bullet to the growth/health analysis that actually remains; corrected the grow-light description in the Action layer, the "what it does now" bullet, and the Hardware table to Pi-side enforcement with the plug schedule as fallback (DL-074); and refreshed the repository-layout tree (sketches 01–14, `firmware/camera-node/` added, hub range to `11-shelly-monitor`, 101 entries). The IRLB8721 MOSFET (DL-009) and Shelly Plug US Gen4 (DL-031) references were verified correct and left unchanged.
2. **`CHANGELOG.md`.** The changelog stopped at DL-094, omitting the entire DL-095–101 dashboard arc. Added those seven entries in the existing Keep-a-Changelog grouping, newest-first: DL-095–100 (multipage restructure, Overview recomposition, Grow light page + nav order, dashboard/top/service README rewrites, per-page refresh cadence) under **Changed**, and DL-101 (clearing the `use_container_width` deprecation warnings) under **Fixed**.
3. **`docs/explainers/README.md`.** The index omitted the existing `tuning-from-data.md` and framed the firmware and dashboard explainers as awaiting parts that did not yet exist ("once it exists" / "once the Streamlit app exists"), though both have shipped. Added the `tuning-from-data.md` entry and reworded the "what's not here yet" section to reflect that the code exists and only the narrative write-up is pending.
4. **`hub/08-grow-light/README.md`.** The README described only two layers (Shelly onboard schedule, Pi enforcement) but the directory also ships the DL-085 on-device WiFi self-recovery — `wifi-watchdog.js` and its `install_wifi_watchdog.py` installer — which went undocumented. Added a third section covering the on-device watchdog (60 s check, ~5 min sustained-loss reboot, boot-persistent, restore-last), the daily 02:00 reboot backstop, and the RPC install path with its ASCII/chunking quirks; corrected the intro from "Two layers" to "Three layers".
5. **`hub/09-camera/README.md`.** The top-of-file `POST /image` bullet still listed the pre-DL-079/082 response `{ts, path, bytes, width, height, greenness}` and an insert of `(ts, path, greenness)`, out of step with the receiver (and with the README's own later sections, which document the two blob metrics). Corrected the response and insert tuple to include `green_area`/`green_ratio` and noted the `{skipped}` out-of-window case (DL-082).

**Validation.**
- Section 1 (root README): landed `0c76d5d`; origin re-clone confirms 101-entry count, camera as Phase 4, three DL-074 grow-light refs, refreshed layout tree, and no `57` remnants.
- Section 2 (CHANGELOG): landed `b180200`; origin re-clone confirms all of DL-095–101 present in the changelog.
- Section 3 (explainers index): landed `3275f29`; origin re-clone confirms `tuning-from-data.md` listed and no "once it exists" framing remains.
- Section 4 (grow-light README): landed `2536fec`; origin re-clone confirms the "Three layers" intro and the on-device WiFi self-recovery section.
- Section 5 (camera README): landed `32b57f5`; origin re-clone confirms the `POST /image` response lists `green_area`/`green_ratio` and the `{skipped}` out-of-window case.

All five sections are on origin and re-clone-verified; the deep component docs (dashboard README DL-098, grow-light enforcer writeup DL-074) were already current, and the decision-log index/anchor parity and image references were clean throughout, so the audit is complete.

**Files.** `README.md` (§1), `CHANGELOG.md` (§2), `docs/explainers/README.md` (§3), `hub/08-grow-light/README.md` (§4), `hub/09-camera/README.md` (§5).

---

<a id="dl-103"></a>
### DL-103 — Pi-vs-repo deployment reconciliation

**Date:** 2026-07-10 · **Status:** Active.

**Context.** The hub runs as a flat (non-git) deploy at `/home/basilpi/plant-hub/`, so "the repo is current" does not by itself prove the running box is. After the DL-095–101 dashboard restructure and the DL-102 doc audit, the deployed tree was reconciled against origin `1145641` by hashing each tracked file (basenames are unique, so the repo's `hub/NN-*/` layout maps cleanly onto the flat deploy).

**Findings.** 15 of 17 tracked files were byte-identical to origin, including the entire multipage dashboard (`dashboard.py` router, `dash_common.py`, all five `dash_pages/`), confirming the box runs the current restructured code (the old monolith survives only as `dashboard.py.bak`). The timer-driven services (`photoperiod`, `retention`, `shelly-monitor`) correctly show `inactive dead` with their `.timer` units active and firing; `mosquitto`, `plant-listener`, `plant-dashboard`, and `plant-image-receiver` are active. There is no `plant-alerter` unit by design — `listener.py` imports `alerter` and calls `alerter.evaluate()` in-process (DL-061). Two files differed, both non-runtime and both simply behind origin (no local edits ahead of the repo): `schema.sql` was pre-DL-086 (missing the `camera_readings` DDL; bootstrap-only, irrelevant to the long-established live DB), and `install_wifi_watchdog.py` predated the ASCII-scrub fix (a one-shot manual installer; the `wifi-watchdog.js` it deploys was already identical to origin and running).

**Decision.** Refresh the two stale files in place from origin (`curl` from `raw.githubusercontent.com`); no service restart, since neither is read by a running service. Left the `*.bak` local backups as-is (harmless, untracked).

**Validation.** After the refresh, both files re-hashed to origin (`schema.sql` → `f940b65f…`, `install_wifi_watchdog.py` → `91f03c1d…`); the deploy is now byte-identical to origin `1145641` on every tracked file. Closes the Pi-vs-repo reconciliation item carried since the dashboard restructure.

**Files.** None in-repo — deployment-side reconciliation; recorded here for the log.

---

<a id="dl-104"></a>
### DL-104 — Bottom-watering calibration session (Phase 5, part 1)

**Date:** 2026-07-15 · **Status:** Active — findings recorded; probe recalibration and watering-FSM rework deferred (see below).

**Context.** "Phase 5" (root/bottom watering + soil-sensor placement) had been a planning label only, not a committed spec; pump flow was already characterized (1.0 mL/s, DL-048). The integrated firmware's watering algorithm is built for top-watering — 5 mL pulses, 10 s settle, an 8-pulse no-progress watchdog (DL-049/053) — which faults at ~40 mL against a slow-wicking bottom fill, so it cannot dispense a tray dose. A standalone guarded-manual harness (`firmware/bottom-water-calibration/`, committed `65e479c`) was built to run supervised sessions: fixed doses at 1.0 mL/s, soil telemetry on the normal MQTT topics (dashboard + SQLite), leak/abort/reservoir guards, per-dose (200 mL) and session (300 mL) caps, and a 30-min uptake lock. The plant had drought-drooped and fungus-gnat activity had dropped after the earlier maintenance dry-down.

**What happened.** Two doses into a bone-dry pot (raw ~2580, past the 2523 dry anchor): 150 mL, then a 60 mL supplement ~8 h later (session 210 mL). Bottom-fill fit the tray with no overflow; leak/reservoir stayed clear throughout. The probe (embedded ~half-depth, mid-column) read a flat ~0% for hours after the first dose even though the tray fully absorbed — first contact only registered after the second dose. Over the following ~3 days the reading climbed and settled: raw fell from a 2582 dry peak to a ~2432–2470 plateau with a daily evapotranspiration cycle, currently ~2460 (~11%), drying slowly. The plant recovered to healthy; gnat activity further declined.

**Findings.**
1. **Dose→probe lag is hours, not minutes.** The 30-min uptake lock is a valid re-dose interlock but useless as an "absorbed enough?" judge; autonomous logic needs a multi-hour, trend-based evaluation horizon.
2. **A mid-column probe under-reports a bottom fill** for hours — it reads a gradient slice while the lower root zone (where the water and roots are) is wetter. Not a placement defect: mid-depth is correct; the reading simply lags.
3. **The moisture scale is mis-anchored.** Observed range over 7 days of logging: driest ~2585 (thirsty/drooping), wettest ~2421 (post-fill peak). The live anchors are dry 2523 / wet 1953. So real dry sits *below* the 0% anchor (everything 2523–2585 clamps to 0%, the cause of the flat-0% confusion), and the wet anchor is far wetter than a healthy pot ever reaches — a thriving plant reads only ~11%. The 1953 wet anchor came from a 30-min post-*top-water* saturation spike (DL-020), so the scale calls a normal target "nearly dry," which historically invited over-watering — consistent with the over-watering suspicion this session raised.

**Decision — deferred, deliberately.** No firmware or calibration change committed now. A provisional remap (dry ~2585 / wet ~2420, derived from this plant's observed extremes) is recorded as the *direction*, but a coarse horticultural/silica **sand topdressing** (fungus-gnat barrier) ships this week and will shift what the probe sees at the surface. Per the standing rule against calibrating a config that is about to change, the physical setup must be frozen (sand installed, probe depth final) before anchors are set. The transient-derived anchors are also not calibration-grade — the final pass should establish controlled dry/wet endpoints, not reuse drought/fill transients. Meanwhile the plant is left to dry naturally (healthy, drawing down from ~2460); a deeper dry-down before the sand arrives would usefully supply a genuine dry endpoint, and any stress it causes is to be logged as data.

**Validation.** Session telemetry captured in `sensor_readings` (device `soil`, sensors `moisture`/`soil_raw`), 7-day trend reviewed: dose response, plateau, and the anchor mismatch all confirmed from the logged distribution rather than spot readings. Harness behaved to spec — doses delivered at 1.0 mL/s, caps and guards held, no overflow.

**Follow-ups (Phase 5, part 2, post-sand).** Freeze the physical config with sand installed; set final dry/wet anchors from controlled endpoints; port the harness's dose→settle→evaluate loop into the integrated firmware with a multi-hour trend-based re-dose decision (not a 30-min read) and a larger supplement than 60 mL; revisit `MAX_DAILY_PUMP_ML` for the bottom-water regime.

**Files.** None in-repo — session findings and deferral; the harness itself landed in `65e479c`.

---

<a id="dl-105"></a>
### DL-105 — Fungus-gnat barrier and monitoring: sand topdressing + sticky traps

**Date:** 2026-07-16 · **Status:** Active.

**Context.** Fungus gnats lay eggs in the moist top layer of the potting mix; larvae develop there. The integrated pest strategy (from the earlier maintenance dry-down + research) is: keep the surface dry (bottom watering, DL-104), physically block egg-laying with a coarse mineral topdressing, knock down larvae with Bti, and monitor adults with sticky traps. This entry covers the physical barrier and the sticky-trap monitoring; Bti is held in reserve (see below). Extension guidance: a coarse sand / grit layer at least ~0.5" thick discourages adults from reaching the mix and helps the surface dry, and it is a *preventive* barrier (stops new egg-laying) rather than a cure for existing larvae.

**What was done.** Removed as much of the existing wood-bark topdressing from the surface as practical, then laid a coarse horticultural/silica sand layer (~0.5"+), edge to edge to the pot rim. During bark removal the soil probe had worked loose, so it was **reseated firmly into soil contact and confirmed at root-zone depth before sanding** — a loose probe was the prime risk to every subsequent reading, so it was fixed while the surface was still open. The sand was kept clear of the probe's shaft so it sits as a surface layer, not packed against the sensing length.

**Finding.** The moisture baseline was essentially **unchanged across the sand addition**: before-sand raw 2493 (5.3%), immediately after raw 2491 (5.6%) — a 2-count delta, within sensor jitter. This is the desired and expected result: the probe's sensing length sits in the original soil, and dry sand laid *above* that zone (kept off the shaft) is outside the probe's field, so the barrier does not corrupt the moisture reading. Practically, the anti-gnat surface layer is **decoupled from the moisture sensing** — which also means the deferred recalibration (DL-104) is not complicated by the sand, since the anchors are unaffected by a surface layer that the probe cannot see.

**Bearing on DL-104.** DL-104 deferred probe recalibration and the watering-FSM rework "until the sand is installed." That precondition is now met, and the sand is confirmed not to shift the reading. Recalibration therefore still turns only on the remaining requirement from DL-104 — establishing *controlled* dry/wet endpoints (a genuine dry-down and a known-good fill) rather than reusing drought/fill transients — not on the sand. It remains open on that basis.

**Monitoring — sticky traps.** Two yellow sticky traps were installed at the pot, set low near the sand surface (adult fungus gnats are weak fliers that hover at the mix, so low placement catches far more than trap height in the foliage), kept off the leaves. They serve double duty: catching egg-laying adults (control) and, more importantly here, acting as the **feedback signal** for whether the whole strategy is working — a declining catch rate over the coming days is the evidence the dry-down + barrier are holding; a rising one is the trigger to deploy the reserved Bti. This manual catch-count is also the conceptual precursor to the longer-term camera-based gnat detection (a trap in-frame, counted by the existing greenness-blob CV).

**Bti held in reserve (decision).** Mosquito Bits (Bti) are on hand but deliberately **not** applied now. Bti is a larvicide that needs moist soil to distribute and reach larvae, which is in direct tension with the dry surface this barrier maintains; and the earlier maintenance dry-down already crushed the population, so there is no urgent knockdown needed. Rather than fight that tension, the timing is deferred: apply Bti later, once the watering regime is recalibrated and the soil carries enough moisture for it to operate — or sooner if trap counts climb. Applying on a fixed schedule into a dry surface would waste it and re-wet the exact layer we are keeping dry.

**Validation.** Pre/post readings captured live from `plant/sensors/soil` (2493→2491); plant healthy, surface now dry sand, two traps up. Effectiveness against gnats is a forward observation (trap counts over the coming days), not yet measured.

**Files / images.** `docs/images/sand-barrier-before.jpg` (bark-chip surface, pre-sand), `docs/images/sand-barrier-after.jpg` (coarse sand laid, post-reseat), `docs/images/sticky-traps.jpg` (two traps installed).

---

<a id="dl-106"></a>
### DL-106 — Soil-probe recalibration for the bottom-watering regime

**Date:** 2026-07-18 · **Status:** Active.

**Context.** DL-104 found the moisture scale mis-anchored: the live anchors (dry 2523 / wet 1953, DL-020) came from *top*-watering — the wet anchor being a ~30-min post-water saturation spike. On that scale a thriving, well-watered plant read only ~11%, so "healthy" looked nearly dry, which historically invited over-watering (and the resulting sogginess favored the fungus gnats). DL-104/105 deferred recalibration until the sand config was frozen (now done, DL-105, and the sand is confirmed decoupled from the probe). This entry sets new anchors from the plant's own logged behavior rather than waiting on a fresh controlled dry-down.

**Data.** From ~2 weeks of `soil_raw` history (device `soil`): driest sustained reading while visibly drooping/thirsty ≈ **2585** (a lone 2624 spike on 07-11 discarded as a single sample); wettest reading ever recorded ≈ **2401** (07-17, during healthy equilibration, surface still dry — not a soggy state). The plant's healthy plateau sat ~2445–2465. So real dry is well *below* the old 2523 anchor (everything 2523–2585 had been clamping to 0%), and the soil never approached the old 1953 wet anchor.

**Decision.** New anchors: **dry / 0% = 2585**, **wet / 100% = 2250**. The dry anchor is the observed drought floor. The wet anchor is a deliberated compromise (operator preferred more headroom than the observed 2401; assistant preferred anchoring nearer observation): 2250 sits ~150 counts wetter than anything recorded, giving room without a saturation-era number. Consequence to read the scale by: healthy plateau (~2450) now reads ~40%, today's 2508 ~23%, wettest-ever 2401 ~55% — so on this scale "well-watered and healthy" lives around **40–55%**, not 80–90%, and watering targets must be set in that frame (this is intentional headroom, not under-reporting). Explicitly provisional: if the plant responds differently than the numbers imply, re-anchor from new data.

**Implementation.** `SOIL_RAW_DRY 2523→2585`, `SOIL_RAW_WET 1953→2250` in **both** places that compute the map: `firmware/integrated/src/config.h` (production) and `firmware/bottom-water-calibration/src/main.cpp` (the live harness). The hub does not recompute — `listener.py` stores the firmware's `moisture_pct` verbatim — so no Pi-side change. The raw-unit watering thresholds in `config.h` (trigger/stop) are *not* touched here; they belong to the top-water FSM being replaced and will be reset in the watering-logic rework.

**Validation.** _Pending flash._ Takes effect on the running board only after rebuild+upload; the calibration harness (currently flashed) reflects it on reflash, the integrated firmware on its next flash. Confirm post-flash that a known raw maps as expected (e.g. 2508 → ~23%).

**Files.** `firmware/integrated/src/config.h`, `firmware/bottom-water-calibration/src/main.cpp`.

---

<a id="dl-107"></a>
### DL-107 — Autonomous bottom-watering control loop (design, implementation, logic validation)

**Date:** 2026-07-18 · **Status:** Active — logic validated; real-timings supervised cycle pending soil dry-down.

**Context.** The bottom-watering work (informally "Phase 5") needed a real control loop to replace the top-water pulse FSM. Pump flow is characterized (1.0 mL/s, DL-048); the probe is recalibrated for the regime (2585/2250, DL-106); the sand barrier is decoupled from sensing (DL-105). The key constraint learned in DL-104: a bottom fill registers at the mid-column probe over *hours*, so the loop must wait a long settle and judge on the *trend*, never an early reading.

**Design (signed off before code).** Parameters: trigger 20%, target 85%, dose 1 = 200 mL, supplement = 100 mL, absorption bar = 7% rise, settle = 3 h minimum then wait-for-plateau, grace = 1.5 h (one-time), session cap = 400 mL. Core idea: the probe doubles as an indirect tray-level sensor — a dose that does not raise moisture after a long settle means the tray is still holding water, so supplements fire *only* after a confirmed ≥7% rise. That absorption gate is the overflow protection; the session cap is the runaway backstop; leak/abort/reservoir are hard guards. Stall handling is a two-strike rule: <7% rise → alert + one 1.5 h grace re-check; recovered (≥7% vs the stall reading) → resume, else end + alert. Full spec captured out-of-repo and mirrored in the harness README.

**Implementation.** `firmware/bottom-water-calibration/` rewritten from the guarded-manual harness into the autonomous loop (states monitor / dosing / settle / grace / stopped / leak / reservoir; EMA-smoothed decision variable; publishes on the normal topics so the dashboard and SQLite log everything). Committed `27ecaa7`; host syntax-checked and builds clean on the ESP32 toolchain. This remains a prototype; the validated loop ports into the integrated firmware later as the production watering FSM.

**Logic validation (fast-timings bench test).** A throwaway build (settle 2 min, plateau 30 s, grace 1 min, doses 15/10 mL, uncommitted) exercised the machine in minutes with the pump directed into a bottle (not the pot) and the probe left in the soil (not disturbed, to preserve contact). Proven: monitor → dose → settle → plateau → evaluate; the stall → grace → failed path (probe flat because water went to the bottle); a hand-pour into the pot driving a real ≥7% rise; dose accounting, caps, and EMA smoothing (±15-count raw jitter smoothed to a steady decision value).

**Bug found and fixed.** The hand-pour run exposed a real flaw: the target check lived only *inside* `evaluate()`, which runs only after a plateau — so a reading climbing past 85% while still rising never stopped (it drifted to ~99% before declaring done). On the real plant that is the over-water trap. Fix: make the target a **hard interrupt** at the top of both SETTLE and GRACE — the instant `moist_ema ≥ 85%`, evaluate and finish, without waiting for a plateau. Committed `26902cd`; re-verified on saturated soil (a session at 100% jumps straight to DONE on entering settle, no plateau wait).

**Validation.** Logic paths validated as above (fast-timings). Also confirms DL-106: post-recalibration flash, raw ~2508 mapped to ~22% as predicted. **Still pending:** one real-timings supervised watering cycle on the plant — which additionally validates the plateau constants (`PLATEAU_WINDOW`/`SLOPE`) against real wick physics. It is gated on the soil drying back below 20%; the pot is currently ~100% from test hand-watering, so a natural multi-day gap precedes that run.

**Open / follow-ups.** (1) Plateau-constant tuning — risk of a premature supplement if a slow real wick flattens briefly below target; the real cycle tests it. (2) Port the loop into the integrated firmware as the production FSM (replacing the top-water pulse logic). (3) Maintenance-mode alert suppression (the "moisture rose" false positive during recal) — separate integrated-alerter task, deferred. (4) Holding state: the harness auto-triggers at ≤20%, so between now and the supervised cycle the board should not be left free-running unsupervised.

**Files.** `firmware/bottom-water-calibration/src/main.cpp`, `firmware/bottom-water-calibration/README.md` (implementation `27ecaa7`, fix `26902cd`).

---

<a id="dl-108"></a>
### DL-108 — AI-use transparency disclosure

**Date:** 2026-07-18 · **Status:** Active.

**Context.** This project is developed with AI assistance (Anthropic's Claude). Prompted by the "diligence / transparency" idea from Anthropic's AI-fluency course, the project should state that assistance openly so the repository gives an honest picture of how it was made — appropriate for a portfolio piece, where being upfront about AI's role builds credibility rather than undermining it.

**Decision.** Added a dedicated `docs/ai-use.md`, written in the author's first-person voice (a disclosure should read as the author's own statement), plus a short pointer section in the README. Kept it focused and honest rather than mapping every dimension of the course framework onto a solo student project (no organizational policy or industry code of conduct applies here). It records: what the AI was used for (watering-architecture pair-design, firmware drafting, the doc audit, decision-log authoring, debugging support); what the author did (all hardware and physical work, every real-world decision, and the judgment — approving designs, reviewing every patch, catching AI errors, and deciding the disagreements); the working model (consult-before-implement, human decides / AI executes, patches reviewed before applying, honest pushback expected); and traceability — the decision log from DL-102 onward is timestamped and attributable, so the assistance is auditable in the repo's own history rather than merely asserted.

**Rationale.** Transparency about AI involvement is itself a diligence practice. Tying the disclosure to the decision log makes it concrete and verifiable instead of a vague statement. Scoping it to what genuinely applies keeps it credible.

**Validation.** `docs/ai-use.md` present and linked from the README; content reviewed and corrected by the author (the same human-in-the-loop review the document describes).

**Files.** `docs/ai-use.md`, `README.md`.

---

<a id="dl-109"></a>
### DL-109 — ntfy push alerts for the bottom-watering loop

**Date:** 2026-07-18 · **Status:** Active.

**Context.** The bottom-watering harness (DL-107) surfaced session outcomes only on serial and the dashboard state — no phone push. For the eventual multi-hour supervised (and later unattended) cycles, the operator wants a notification when a session needs attention or completes.

**Decision.** Event-driven, reusing the existing ntfy plumbing (`alerter.notify`, safe no-op when `NTFY_TOPIC` is unset, DL-061). The harness publishes `plant/state/wrover` with a `reason` field; the listener already handles that topic, so it now hands `(state, reason)` to a new `alerter.on_watering_state()`. That fires one push per *new* alert-worthy reason (edge-triggered via `_st["water_last_reason"]`, to absorb retained/repeated messages), keyed on the exact reason strings the firmware emits. Alert-worthy: `stalled`, `failed: not absorbing`, `capped: target not reached`, `reservoir empty`, `leak` (urgent), and `target reached` (the done milestone). Routine states carry no reason and are ignored; user-initiated `abort` is intentionally silent. The integrated firmware sends no `reason`, so it can never trigger these — clean separation, no risk of double-alerting.

**Why event-driven, not polling.** The other alerter checks poll the DB on a timer, but watering outcomes are discrete transitions; keying off the live message is lower-latency and needs no schema change (reason is not persisted, only alerted on).

**Validation.** Deployed to the Pi (listener + alerter, `plant-listener` restarted clean). A synthetic `plant/state/wrover` publish with `reason:"target reached"` produced a "Watering complete" push on the operator's phone — full path (listener parse → alerter → ntfy) confirmed live.

**Observed / deferred.** Heavy firmware flashing during development trips the existing reboot-flap alert ("rebooted N times in 24h"), because it can't distinguish a developer flash-reset from a genuine brownout. Benign and self-inflicted during flash-heavy sessions; noted alongside the maintenance-mode alert-suppression item as a known false-positive to address later, not now.

**Files.** `hub/04-listener/alerter.py`, `hub/04-listener/listener.py`.

---

<a id="dl-110"></a>
### DL-110 — Dashboard Start/Abort watering buttons

**Date:** 2026-07-18 · **Status:** Active.

**Context.** The bottom-watering harness (DL-107) accepts a dual trigger — a physical button and an MQTT `start`/`abort` on `plant/cmd/dose` — but the MQTT half previously had to be driven from a terminal (`mosquitto_pub`). This adds the UI half so a session can be started or aborted from the dashboard (e.g. from a phone during a supervised run).

**Decision.** Added a `send_dose_cmd(value)` helper in `dash_common.py` that mirrors `send_maintenance_cmd` exactly — publishes to `DOSE_CMD_TOPIC` (`plant/cmd/dose`) via `paho ... single` to localhost with the dashboard's MQTT credentials, with the same error handling. The Controls page gains a "Bottom-watering session" section with **Start session** and **Abort watering** buttons. The caption is deliberately honest: it commands the harness, has no effect unless the harness firmware is running, and **Start** forces a full session immediately (a real dose), so it is for supervised use. No new command surface on the firmware side — the harness already subscribes to this topic; the integrated firmware does not, so the buttons are inert (safe) while production firmware runs.

**Validation.** Deployed (`dash_common.py` + `dash_pages/controls.py`, `plant-dashboard` restarted). The Controls page renders the new section and buttons; clicking **Start** returned the success confirmation ("Sent 'start'"), so the publish path (dashboard → `plant/cmd/dose`) works. No pump action, as expected — the board is on integrated firmware (which ignores the topic); full end-to-end will prove out at the first real cycle with the harness flashed.

**Files.** `hub/06-dashboard/dash_common.py`, `hub/06-dashboard/dash_pages/controls.py`.

---

<a id="dl-111"></a>
### DL-111 — README currency: Phase 5 and the watering rework

**Date:** 2026-07-18 · **Status:** Active.

**Context.** The README still framed the system as "operational and watering autonomously" and its phase table stopped at Phase 4, with the roadmap listing only vision / lighting / security — none of which reflected the bottom-watering work of DL-104–110. With the top-water FSM parked in maintenance and the bottom-water loop a validated prototype (not yet production), the front-of-repo overstated the current watering state.

**Decision.** Three currency edits: (1) softened the status line to "operational" with sensing/telemetry/dashboard/camera/lighting live and autonomous watering noted as under rework (prototype validated, production port pending); (2) added a **Phase 5 — in progress** row (root/bottom watering: recalibration, the autonomous control loop, alerts, dashboard control); (3) added a bottom-watering roadmap entry stating what remains — one real supervised cycle to tune plateau timing, then porting the loop into the integrated firmware as the production FSM. No behavior change; documentation only.

**Files.** `README.md`.

---

<a id="dl-112"></a>
### DL-112 — Considered and rejected: suppressing alerts during maintenance mode

**Date:** 2026-07-18 · **Status:** Active (decision to *not* implement).

**Context.** The DL-106 recalibration caused a one-off false "Unexplained watering" alert (`_check_external_watering`, DL-064): changing the soil anchors made the reported moisture jump ~2.6% → 22% with no pump, which reads as an unexplained rise. That prompted the idea of suppressing such value-drift alerts while the FSM is in maintenance mode (the alerter can see `maintenance` via `_latest_fsm`).

**Decision — do not suppress.** The value of these alerts is catching the *unexpected*. Maintenance mode does not make the plant immune to a genuine leak, a real unexplained moisture change, or the device dropping offline — and because maintenance usually means someone is physically handling the setup, those events are *more* likely then, not less. Muting the alert channel precisely when hands are on the hardware is backwards: a handful of predictable, explainable false positives during a calibration session is a cheap price, whereas a missed real leak because the channel was silenced is not. Safety/presence alerts (leak, fault, offline) must never be conditionally muted.

**Scope.** No code change. Leak/fault/offline/external-watering/grow-light alerts all remain active during maintenance. The recal-induced false positive is accepted as expected, self-explanatory noise.

**Files.** None — decision recorded only.

---

<a id="dl-113"></a>
### DL-113 — Fix: maintenance-mode NVS/runtime state divergence

**Date:** 2026-07-18 · **Status:** Active.

**Context.** Maintenance is persisted to NVS (`maint_persist(true/false)`) and restored at boot (`maint_load`). But the safety-first block lets a leak/stop fault preempt *any* state — including maintenance — flipping the runtime `state` to a fault without touching NVS. The fault-ACK handlers then cleared to `ST_MONITORING`, also without touching NVS. Net result after a fault that interrupted maintenance: runtime = monitoring, NVS = `maint=true`. The two disagreed, and a reboot silently restored maintenance — surprising the operator, who believed they were back in monitoring.

**Decision (Fix B — preserve the pause).** On fault-ACK, return to `ST_MAINTENANCE` if that is where the fault interrupted, otherwise `ST_MONITORING`. Rationale over the alternative ("a fault ends the maintenance session, resume monitoring"): maintenance is a *deliberate* pause, often with hands on the hardware, so a transient fault should not silently un-pause watering — after clearing the fault the operator stays paused and resumes explicitly. This also makes the reboot behavior correct rather than surprising: the board was still intentionally in maintenance.

**Implementation.** Added a cached `s_maint` bool updated *only* inside `maint_persist()` (and seeded from `maint_load()` at init), so the runtime view and NVS cannot drift. All three fault-ACK sites (`ST_LEAK_FAULT`, `ST_STOPPED`, `ST_WATERING_FAULT`) now resolve to `s_maint ? ST_MAINTENANCE : ST_MONITORING`. Non-maintenance faults behave exactly as before (s_maint false → monitoring).

**Validation.** Built clean, flashed; booted `[FSM] init -> maintenance (restored from NVS)`. Behavioral test on hardware: with the board in maintenance, a leak fault was triggered, then ACKed after the pad dried — the FSM returned to **maintenance** (not monitoring), and a subsequent reboot came up still in maintenance. Runtime and NVS confirmed consistent; the divergence is resolved.

**Files.** `firmware/integrated/src/fsm.cpp`.

---

<a id="dl-114"></a>
### DL-114 — Repo audit: firmware comment and safety-annotation fixes

**Date:** 2026-07-18 · **Status:** Active.

**Context.** A full-repo consistency scan (decision-log parity, calibration/topic/credential consistency, artifacts, links) came back mostly clean but surfaced three stale/misleading firmware comments, one of them with a real latent hazard.

**Fixes.**
1. **`pump.h` header was false.** It described the pump as "STUBBED … do NOT drive the GPIO" (a DL-046 dry-validation leftover), but `pump.cpp` drives GPIO25 and real watering has run since flow was characterized (DL-048). Corrected the header to state the pump is live, with the stub history noted.
2. **Legacy top-water thresholds are miscalibrated under the new anchors (the one with teeth).** `SOIL_THRESHOLD_TRIGGER = 2352` was commented "~30%," true under the old 2523/1953 calibration; under the current 2585/2250 anchors (DL-106) raw 2352 is ~70% and the stop threshold (2200) is >100% (unreachable). If the retiring top-water pulse FSM were ever re-enabled (reachable only outside maintenance) it would water at ~70% and never stop — continuous over-watering. Added a prominent warning at the thresholds flagging them legacy/stale and to re-tune or remove before that FSM is re-enabled; corrected the percentage annotations. No values changed (the FSM is being replaced, and the board sits in maintenance).
3. **Camera-node header comment stale.** It called the capture cadence "a short TEST value" and hourly/photoperiod gating "a later slice," but `config.h` is hourly (`CAPTURE_INTERVAL_MS = 3600000`) and photoperiod gating is live (DL-082, confirmed in the camera data). Refreshed to reflect reality.

**Scan result (clean, for the record).** Decision-log parity 114/114 with no ID gaps and all cross-refs valid; soil anchors identical across both firmwares; MQTT topics consistent firmware↔hub; `MQTT_USER`/`MQTT_PASS` consistent across services; README links resolve; no stray build artifacts; fast-timings test edits never committed.

**Files.** `firmware/integrated/src/pump.h`, `firmware/integrated/src/config.h`, `firmware/camera-node/src/main.cpp`.

---

<a id="dl-115"></a>
### DL-115 — CHANGELOG currency (DL-101 → DL-114)

**Date:** 2026-07-18 · **Status:** Active.

**Context.** The audit (DL-114) found the root `CHANGELOG.md` `[Unreleased]` section stopped at DL-101 — 13 decision-log entries behind. The changelog's stated purpose is tracking repository-level (file / structure / tooling) changes, and much of the recent work added or changed tracked files, so the gap was a real currency lapse.

**Decision.** Brought `[Unreleased]` current, adding entries in the existing grouped Keep-a-Changelog format (newest first), each citing its `DL-NNN`:
- **Added** — the bottom-watering harness / autonomous loop firmware (DL-104/107), `docs/ai-use.md` (DL-108), ntfy watering alerts (DL-109), dashboard Start/Abort buttons (DL-110), and the gnat-control images (DL-105).
- **Changed** — the soil recalibration to 2585/2250 (DL-106) and the README Phase-5 currency (DL-111).
- **Fixed** — the maintenance NVS/runtime divergence (DL-113), the audit comment/safety fixes (DL-114), and the earlier documentation audit (DL-102).

Decision-only or deployment-only entries with no repo file change (DL-103, DL-112) were intentionally omitted, consistent with the changelog's file-level scope.

**Files.** `CHANGELOG.md`.

---

<a id="dl-116"></a>
### DL-116 — Soil-probe integrity incident: loose seating in the sand layer

**Date:** 2026-07-24 · **Status:** Resolved.

**Trigger.** An "Unexplained watering" push (DL-064: moisture rose with no pump activity) brought the operator to the lab. Soil moisture was swinging wildly — ~60% → ~46% within 20 minutes, later 48% → 18% → 0% — swings that are physically impossible for real soil water at the probe's depth (a bottom fill takes *hours* to register, DL-104), so the reading itself was suspect from the outset.

**Elimination (all from logged data + physical checks).** The system was cleanly exonerated: pump logged `off` on every 30 s sample for 24 h; leak flat 0.0; reservoir not empty; the pump outlet tube was routed into a bottle (no physical path to the soil); no WROVER reboot (steady 12 heartbeats/min through the event); grow-light power/current 0.0 (no switching transient); and the leak channel — shared ADC1 with soil — stayed flat, so the disturbance was isolated to the soil channel. Physically: dry leaves and surroundings, dry top soil (checked against a deliberately wetted reference patch), unchanged bottle — no sign anyone watered it. The minute-level data showed a sharp ~140-count step at 04:07 UTC (local midnight), not a ramp, plus intermittent excursions after — the signature of a contact change, not soil.

**Diagnosis.** Air test: probe held in open air read a steady ~2848 against the 2854 air reference (config.h) — electronics sound. Wiggling the cable *in air* produced no change (wiring/connector sound), but disturbing the probe *in the soil* swung the reading across the whole scale. Conclusion: **loose mechanical seating**, not a failed probe or wiring. Contributing cause: the coarse sand topdressing (DL-105) does not grip like potting mix, so a probe whose sensing length sat partly in sand was free to shift; at local midnight it settled into a different contact state, stepping the reading.

**Fix.** Reseated the probe a few cm from the old hole (which had widened and back-filled with loose sand), pushed **through** the sand so the sensing length sits in packed potting mix at the original depth, and firmed the mix around it. Immediately post-reseat it read ~2695 (poor contact / air gaps), then equilibrated over minutes toward the mid-2500s.

**Validation.** 18 h of readings held smooth and flat — hourly range 7–24 counts (normal band) at a steady ~2547–2550, with none of the fault's stepping. A wet-response check (a small top-water pour right at the probe) drove raw 2545 → 2420 (11.9% → 49.3%) promptly and cleanly, confirming proper moisture response in the new position and that the provisional **2585/2250** anchors (DL-106) still hold — so no recalibration was needed (verified rather than assumed; the eventual real watering run will still supply a proper settled wet anchor to refine against).

**Takeaways.** (1) A capacitive probe's sensing length must sit in packed mix, **not** in the loose sand barrier, or it will drift between contact states — seat it through the sand. (2) The monitoring worked exactly as designed end-to-end: the alert fired on a real anomaly, maintenance mode kept the pump off throughout, and the logged data let every system cause be ruled out before touching hardware — a sensor-integrity failure caught with zero false actuation.

**Files.** None — operational incident; recorded for the log.

---

<a id="dl-117"></a>
### DL-117 — First real bottom-watering cycle: the loop works, but the sensor lag makes it over-dose

**Date:** 2026-07-26 · **Status:** Active — loop validated as functional; redesign pending.

**Setup.** With the probe reseated and verified (DL-116) and the soil dried past the 20% trigger, the harness (real timings: dose1 200 mL, supplement 100 mL, target 85%, settle 3 h, grace 1.5 h, cap 400 mL) was flashed for the first genuine supervised cycle. Pump outlet into the tray, reservoir filled. Auto-triggered on boot at ~12–14%.

**What happened (timeline, Pi/UTC).** Two pump events, both accounted for, nothing after the abort:
- **21:33** — dose #1, 200 mL (auto), soil ~12%.
- Soil sat ~flat ~2.5 h (tray→probe transit + dry-soil resistance), then climbed slowly. The settle ran **~7 h**, not the 3 h minimum, because the slow continuous wick never satisfied the plateau detector (≤1% / 30 min), which kept re-arming.
- **04:37** — supplement, +100 mL (session 300, dose_count 2), fired when the probe read ~36%.
- ~03:22 local the operator **manually aborted** at ~79% (raw ~2325), judging another supplement would overshoot. Abort latched the session to emergency-stop / pump-off cleanly.
- **Pump off from 04:37 onward, yet the soil kept wicking upward for ~10 more hours** — ~39% (04:00) → ~81% (08:00) → 100%-ceiling (12:00) → past it (raw 2219, 15:00).

**Findings.**
1. **The loop physically works end-to-end.** Auto-trigger, dose, settle, plateau-gated evaluate, supplement, guards, abort, and the ntfy alerts all functioned as designed. This is the core milestone: the autonomous bottom-watering loop runs on real hardware.
2. **Priming / hydrophobia asymmetry is real and measured.** Dose #1 into dried soil climbed at ~2.2 raw-counts/h (including a long flat transit/wetting dead-time); the supplement onto already-damp, primed soil climbed at ~9.5 counts/h — **~4×** faster. The first dose pays a large latency penalty breaking the dry/hydrophobic barrier; every dose after moves faster on the open wicking path.
3. **The sensor-vs-actuator lag is ~10 h — far longer than the ~3 h the loop assumes — and it is the core design flaw.** The mid-column probe kept rising for ~10 h *after the pump stopped*. So the loop evaluates and supplements on a badly lagging reading: at 04:37 the probe showed ~36%, but the first 200 mL was already destined for ~80%+ on its own. The supplement was therefore an overshoot the system could not have seen coming. **An iterate-and-re-dose loop structurally over-doses when the sensor lags the actuator by hours.**
4. **300 mL over-shot the target band.** It took a 12% pot up past the 100% calibration ceiling (raw ≤2250). Note the wet anchor (2250) was set with deliberate headroom below physical saturation (DL-106; wettest previously observed ~2401), so "past 100%" means past our intended healthy-wet ceiling — not physically waterlogged — but still wetter than we want to target.
5. **Earlier "~55% ceiling" was wrong.** That came from old under-watered, hydrophobic-soil data; on primed soil the target is easily reachable. 85% is not the problem — over-dosing past it is.
6. **Published `moist_pct` is stale during settle** (frozen at settle-entry), a display lag only; the firmware's internal decision value is live.

**Decision — redesign toward a single metered dose by volume.** The dose→settle→re-dose architecture cannot work against a ~10 h lag; it will always over-water. Replace it with one volume-calibrated dose followed by a long passive equilibration, using the transfer function this run anchors:
- 200 mL → ~80% eventual (on primed soil)
- 300 mL → past the 100% ceiling
- ⇒ a healthy ~65–70% target for this pot needs roughly **~150–180 mL, dosed once, no iteration**, then ~10 h to equilibrate.
Timing should also account for the priming asymmetry (a first dose from dry is slower than a top-up) and, ideally, time-since-last-watering.

**Status / guardrails.** Loop proved *functional* but not yet *safely self-terminating* (it was manually aborted, not observed to stop on its own). Therefore it stays in **maintenance mode** — not autonomous. Leaving maintenance would also reactivate the integrated firmware's legacy top-water FSM (miscalibrated under the new anchors, DL-114), which is not the tested logic. Soil is now at the wet ceiling and will take several days to dry back, so there is no time pressure. Next: implement the volume-based dose, then one more supervised run that is allowed to **terminate on its own** before any unattended operation.

**Files.** None — operational/experimental cycle; findings recorded for the redesign.

---

<a id="dl-118"></a>
### DL-118 — README currency pass

**Date:** 2026-07-26 · **Status:** Active.

**Context.** DL-111 refreshed the README's status table and roadmap for Phase 5 but left several other spots stale, surfaced in a content (not just link) review of the README. Four fixes, documentation only:

1. **Status badge** still read "Operational · autonomous watering live," contradicting the corrected status section (watering is in rework, board in maintenance). Changed to "Operational · watering rework in progress."
2. **"What it does now"** led with the old top-water autonomous watering as if current. Reframed the watering bullet to state the top-water logic is paused (maintenance) pending the bottom-water rework, noting the loop has been prototyped and validated on hardware but its first live cycle exposed the sensor lag now driving a move to volume-metered dosing (DL-104–117).
3. **Hardcoded decision-log count** ("101-entry" / "(101 entries)") appeared twice and had gone stale repeatedly. De-brittled to non-numeric phrasing so it no longer needs chasing each time the log grows.
4. **Repository layout** omitted `firmware/bottom-water-calibration/` (the Phase 5 harness, DL-104/107); added it to the tree.

**Files.** `README.md`.

---

<a id="dl-119"></a>
### DL-119 — Campus network/power episode: cascade, recovery, and the "unreachable ≠ dead" lesson

**Date:** 2026-07-30 · **Status:** Resolved (with follow-ups).

**Trigger.** Arrived to find the grow light **off** during lit hours (window 07:00–19:00 Central); pressing the Shelly's physical button restored it. Investigation turned into a whole-hub incident.

**What happened (one cascading infrastructure event, not three faults).**
- **Grow light off:** the `plant-photoperiod` enforcer (oneshot + 2-min timer; `inactive` between runs is *normal*, not a crash) can only assert the plug's state when it can *reach* the plug. During the network disruption it couldn't, so the light sat in whatever state it was left in. It logs only on correction/error, so the journal was silent — an observability gap.
- **Pi offline:** mid-session, SSH dropped and the Pi became unreachable on **both** the campus LAN (`10.6.19.139`, `No route to host`) **and** Tailscale (`100.79.225.18`, timed out), though its power LED was on. With no monitor or USB-serial adapter on hand (HDMI into a laptop/desktop is output-only and cannot display the Pi), recovery was a **power-cycle**. WAL-mode SQLite plus an idle (maintenance) system made that low-risk; **`PRAGMA integrity_check` returned `ok`** afterward — no corruption.
- **WROVER unheard:** after the Pi returned, the dashboard showed "WROVER offline" (MQTT Last-Will `online:false`) with only stale retained `state`/`status` messages and no live heartbeats for 20+ min, despite the WROVER's power LED being on the whole time (it was never unplugged; the reboot banner still read July 25). Its WiFi/MQTT had wedged during the network event. An **EN/RST reset** cleared it — it reconnected immediately, sensors live, "All systems nominal."

**Findings.**
1. **"X offline" always means "the Pi couldn't reach X," never necessarily that X is dead.** This same ambiguity appeared three ways tonight — grow light, the "WROVER offline > 5 min" push (fired because the *Pi* lost power, not the WROVER), and the WROVER dashboard state. Alerts and UI should be read as *reachability from the hub*, not device health.
2. **A reset brings the harness back armed, not parked.** The WROVER had been intentionally left in latched **emergency-stop** after the watering run (DL-117). The reset returned it to a fresh `monitor` (session cleared) — i.e. **re-armed to auto-water at ≤20%**. Safe only because the soil is at ~100% (days from the trigger). This is the concrete argument for parking in the **integrated firmware + maintenance mode**, which is reboot-safe via NVS (DL-113); the harness has no persistent safe state and re-arms on every reboot/brownout.
3. **The campus network/power is the dominant reliability risk** (consistent with DL-028 flaky WiFi, DL-070 reboots) — tonight it hit every networked device at once. The WROVER firmware is independent and kept the plant safe (pump off) throughout, which is the right property.

**Context (not a fault).** The system is intentionally monitoring the post-watering dry-down from ~100% (DL-117), which feeds the calibration / dose→moisture transfer-function work. Tonight's episode is separate from that; it just happened to leave the WROVER in `monitor` rather than the parked state.

**Follow-ups.**
- **Re-park properly:** reflash integrated firmware + maintenance mode (reboot-safe) next bench session — no urgency at ~100% soil.
- **Device-unreachable alert:** page when the Pi can't reach the Shelly (and/or when heartbeats stop) for N ticks, so the next occurrence is a notification rather than an in-person discovery.
- **Photoperiod observability:** consider logging each enforcement decision (or at least periodic "reachable/ok") so a silent journal is distinguishable from a healthy one.
- **Out-of-band access:** keep a USB-serial adapter (3.3 V) or a small HDMI monitor with the rig for headless recovery without a blind power-cycle.

**Files.** None — operational incident; recorded for the log.

---

<a id="dl-120"></a>
### DL-120 — Post-watering dry-down: probe healthy, wet anchor is too dry (clips the top of the range)

**Date:** 2026-08-03 · **Status:** Active — findings for recalibration + volume-dose redesign.

**Context.** The dashboard had shown soil at a flat 100% for ~7 days after the DL-117 watering cycle. To rule out a stuck sensor (cf. the DL-116 probe fault) versus a genuine-but-clipped reading, pulled the 10-day **raw** ADC trace.

**Findings.**
1. **The probe is healthy — not stuck.** Every recent day shows a smooth, monotonic trend with a normal ~40–50-count hourly/daily range. A frozen sensor would show ~0 range; this is a live probe tracking real moisture. So the flat 100% was *display clipping*, not a fault.
2. **The soil over-saturated far past the wet anchor.** After the 300 mL cycle the reading kept wicking down (wetter) well below the 2250 wet anchor, bottoming around **raw ~1620–1780 on 2026-07-27**. Everything below 2250 maps to 100%, so the pot sat "at 100%" while actually ranging hundreds of counts wetter than our defined ceiling.
3. **It is drying back cleanly.** From the ~1700 low it has risen (dried) monotonically at ~25 counts/day: ~1988 (Jul 28) → 2159 (Aug 3). It still reads 100% because 2159 is still below the 2250 anchor; it will leave 100% on the display only once raw climbs back above 2250 (a few more days).

**Two moves this sets up.**
- **Re-base the wet anchor.** 2250 (set with conservative headroom, DL-106) is too dry: it puts true saturation ~500 counts past "100%," making the entire top of the moisture range invisible — exactly where over-watering shows. Recalibrate the wet anchor to the observed saturation (~1700–1780) so the scale spans the real range. (Dry anchor 2585 still looks valid; confirm against a real dry-down.)
- **Shrink the dose further.** DL-117 read the over-dose as "past the 100% ceiling"; the raw shows it actually drove the soil to ~1700 — a much larger overshoot. This strengthens the single-metered-dose plan: the one-shot volume must be well under 300 mL (revised target ~120–150 mL, to be confirmed against the re-based scale and the transfer function).

**Status.** No fault, no action needed on the hardware; plant is drying normally. These feed the recalibration and the volume-based watering redesign (successor to the DL-117 iterate-and-re-dose loop). Board remains as left after DL-119 (harness, `monitor`); the re-park to integrated+maintenance is still an open follow-up.

**Files.** None — analysis/finding recorded for the log.

---

<a id="dl-121"></a>
### DL-121 — Wet-anchor recalibration (pass 1 of 2)

**Date:** 2026-08-10 · **Status:** Active — pass 1 (wet anchor); pass 2 (dry anchor + thresholds) deferred.

**Context.** DL-120 established that the soil over-saturated to raw ~1620–1700 after the DL-117 watering, far below the 2250 wet anchor, so the entire sub-2250 region collapsed to a flat "100%." The consequence was operational, not cosmetic: for ~2 weeks the readings showed 100% while the raw ADC clearly recorded the soil steadily drying (1700 → 2335). A moisture scale that is blind across the top of its range cannot drive watering intelligently — it cannot tell "just watered" from "drying for a week." Recalibration is the fix, and there is now enough data to do the wet end precisely.

**Data.** The 16-day raw trace shows the saturation floor at raw **~1620 (min) / ~1976 (daily avg) on 2026-07-27**, and a clean subsequent dry-down at **~+25 counts/day** that, as of 2026-08-10 (raw ~2336), is **still climbing — not yet plateaued**. So the wet endpoint is confirmed, but a fresh dry endpoint is not yet available.

**Decision — split the recalibration into two passes.**
- **Pass 1 (now):** set `SOIL_RAW_WET` **2250 → 1700** in both `firmware/integrated/src/config.h` and the harness. This reflects observed saturation and un-clips the scale immediately — today's raw 2336 now reads ~28% (dry 2585 / wet 1700, span 885) instead of a clipped ~74%, and the 2-week dry-down becomes visible (~69% → ~28%). The dry anchor **2585 is kept as an explicit interim** (a real historical drought value, DL-104), flagged in-code for re-confirmation.
- **Pass 2 (deferred, ~1–2 weeks):** once `delta_per_day` flattens toward zero, read the true dry floor, finalize `SOIL_RAW_DRY`, and only then set the watering **trigger** and **target** thresholds — because those percentages depend on both anchors being correct. Provisional intent (to confirm in pass 2): trigger ~30% (raw ~2320), target ~70% (raw ~2000, avoiding the DL-117 waterlogging).

**Pump safety during the chase.** Re-basing the wet anchor shifts every percentage, leaving today's soil (~28%) just above the old 20% trigger — i.e. close to triggering as it dries. To keep pass 1 a pure "make the readings honest" change with no watering-behavior side effects, the board is **parked in the integrated firmware under maintenance mode** (which disables watering entirely and is reboot-safe via NVS, DL-113). This simultaneously discharges the still-open DL-119 re-park follow-up: flash integrated (with the corrected wet anchor) + set maintenance in one bench session. The harness is deliberately **not** run during the dry-down chase (it would auto-trigger at the shifted threshold).

**Validation (to fill on deploy).** After flashing integrated + maintenance: confirm a known raw maps as expected on the new scale (raw ~2336 → ~28%), and confirm the dashboard shows maintenance with the pump disabled.

**Files.** `firmware/integrated/src/config.h`, `firmware/bottom-water-calibration/src/main.cpp`.

---

<a id="dl-122"></a>
### DL-122 — Grow-light "can't verify" alert (closes the DL-119 lux blind spot)

**Date:** 2026-08-10 · **Status:** Active.

**Context.** The grow-light verification alert (`_check_grow_light`, DL-063) works by comparing measured **lux** (BH1750, read via the WROVER) against the photoperiod window — a good design, because it checks the light's physical *effect* rather than trusting the Shelly. But its stale-input branch read:
```
# No fresh lux (e.g. controller offline) -> can't verify; stand down quietly.
if lux is None or age is None or age > GROW_LUX_STALE_S: return
```
So whenever lux went stale — exactly what happens when the WROVER goes offline — the check **silently returned**. During the DL-119 episode the WROVER was down, the light was off during lit hours, and this check said nothing: its own eyes (the lux sensor) were gone, and "can't verify" was treated as "nothing to report." A verification that blinds itself precisely when the monitored thing is most likely wrong.

**Decision.** Make sustained self-blindness alert-worthy. In the stale-lux branch, if we are in the lit photoperiod window and lux has been stale for longer than a new `GROW_LUX_UNVERIFIABLE_S` (default **1800 s / 30 min**, well above the 5-min `GROW_LUX_STALE_S` blip cutoff), fire a one-shot push: *"Can't verify grow light — no light-sensor data for 30+ min during the daytime photoperiod; the WROVER may be offline."* When fresh lux returns, send a recovery notice. Outside lit hours, missing lux is not actionable (light is meant to be off), so the timer resets and nothing fires. Edge-triggered via new `_st["gl_stale_since"]` / `_st["gl_unverifiable_alerted"]`.

**Why this over a Shelly-unreachable alert.** `shelly_monitor.py` already records plug reboots/dropouts but *deliberately* does not alert (the plug's WiFi is known-flaky, DL-028; alerting on every blip would spam). The real gap from DL-119 was not "the plug dropped" but "we lost the ability to confirm the plant was lit and never said so." This fix targets that directly, reuses the existing lux check, and the 30-min lit-hours-only gate preserves the anti-spam intent. Scope kept tight: no broad device-offline alerting added (WROVER-offline already pushes; Shelly-unreachable intentionally stays quiet).

**Validation (to fill on deploy).** Deploy `alerter.py`, restart `plant-listener`; verify the listener starts clean. Functional check: during lit hours, simulate stale lux (WROVER off / no recent BH1750 rows) for >30 min → expect one "Can't verify grow light" push; restore lux → expect the recovery notice.

**Also this session.** Buzzer that failed to sound on the leak test was a **loose seating/connection**, not firmware or a dead part — re-seated on the board, now works (LEDs + ntfy + buzzer all fire on the leak path).

**Files.** `hub/04-listener/alerter.py`.

---

<a id="dl-123"></a>
### DL-123 — `plantctl` diagnostics CLI (v1: `health`)

**Date:** 2026-08-11 · **Status:** Active — v1 (`health`); more commands incremental.

**Context.** Recurring incidents (probe faults DL-116, network cascade DL-119, watering behaviour DL-117, light schedule) were each diagnosed by hand-typing the same battery of SQL and applying the same reasoning — including the corrections that repeatedly bit us (DB stores UTC; soil % needs the firmware anchors). That runbook is automatable. Chosen approach (over an autonomous LLM/shell agent): a **read-only CLI** that encodes the checks. It is the safe, high-value 90%, and the right foundation if an LLM layer is ever wrapped around it later — an agent is only as good as the vetted tools it can call.

**Decision / scope.** New module `hub/12-plantctl/` with `plantctl.py`. Strictly read-only: queries the DB over a `mode=ro` connection with `PRAGMA query_only`, inspects `systemctl is-active`, and (only where noted, in future commands) a single HTTP GET to the Shelly. It never writes, never actuates the pump, never touches firmware/services. Built **incrementally**, not one giant patch: v1 ships `health`; `soil`, `light`, `watering`, `incident` follow.

**`health` checks.** Services active (listener/dashboard/photoperiod.timer/shelly-monitor.timer); WROVER heartbeat freshness (>5 min stale ⇒ offline/unheard) + latest FSM state; soil `soil_raw` → raw + % on the current anchors with trigger-proximity warning; grow light: latest lux vs the photoperiod window (stale lux ⇒ "can't verify", mirroring DL-122); pump mode (maintenance ⇒ watering disabled) + last pump-on; DB row count + newest-reading age. Output is per-line ✓ / ⚠ / ✗.

**Design principles baked in.** (1) **UTC discipline** — all age math is done against UTC (`...Z`) timestamps; only *display* converts to `LOCAL_TZ`. This is the guardrail against the timezone errors that recurred this project (incl. the grow-light "on 21h" false alarm, which was a UTC-vs-local misread). (2) **Anchor parity** — soil % uses `SOIL_RAW_DRY`/`SOIL_RAW_WET` matching firmware config; env-overridable, with an in-file constant block that MUST be updated on each recalibration. A shared-config single-source-of-truth (so recalibration updates one place) is **deferred to the pass-2 recalibration** (DL-121), where anchors/thresholds are being finalized anyway.

**Validation.** Compiles; smoke-tested against a synthetic DB — computed raw 2336 → 28% on the new anchors (consistent with the live dashboard ~25% today), read maintenance mode, aged heartbeats correctly in UTC, and rendered the report. Live run on the Pi to confirm against real data is the deploy step.

**Also.** **DL-121 validated** on deploy: dashboard soil now reads ~25% (honest, was clipped 100%) and shows maintenance / pump disabled.

**Files.** `hub/12-plantctl/plantctl.py`, `hub/12-plantctl/README.md`.

---

<a id="dl-124"></a>
### DL-124 — Pass-2 calibration + single metered dose (the DL-117 volume-dose redesign)

**Date:** 2026-08-14 · **Status:** Active — for a supervised bottom-water rescue run.

**Context.** The dry-down never reached a flat plateau — the daily raw delta *accelerated* (≈21→56 counts/day over the week) — but the plant reached genuine drought stress: photos show clear wilting/loss of turgor with an otherwise healthy green canopy, at raw ~2527–2540 (~5–6% on the DL-121 scale). Rather than keep drying toward a plateau while the plant suffers, we finalize calibration from the **observed suffering point** (a more operationally meaningful reference than an arbitrary dry floor) and water the plant *through the system*.

**Calibration decisions.**
- **Dry anchor: keep 2585 (0%).** The plant wilts at raw ~2530 ≈ 6%, so 2585 as "bone-dry" is well-placed — suffering begins just above it. No change.
- **Trigger: 20% → 30% (raw ~2320).** Water *before* the stress zone. Keeps a comfortable margin above the ~6% wilt point.
- **Target: 85% → 70% (raw ~1965).** DL-117/120 showed 300 mL saturated the pot and even 200 mL headed to ~80%; 70% is healthily moist without the waterlogging that stressed roots and favored gnats.

**Single metered dose (implements the DL-117 redesign).** The iterate-and-re-dose loop structurally over-doses against the ~10 h sensor lag. Replaced with one volume-metered dose, achieved *without* an FSM rewrite by making a supplement structurally impossible: `DOSE1_ML = 150`, `SESSION_CAP_ML = 150` (equal), plus `SUPPLEMENT_ML = 0` and `MAX_DOSE_ML = 150`. After the single 150 mL dose, `session_ml == cap`, so the evaluate path takes `stop_session("capped")` instead of supplementing (triple-guarded: cap check, zero supplement, and zero begin-dose budget). Uses the proven harness code (DL-117 validated the mechanics), minimizing risk on a rescue run.

**Dose sizing / caveat.** 150 mL is deliberately conservative. The plant is starting very dry (~5%) and the soil is hydrophobic after ~3 weeks, so the priming penalty (DL-117's ~4× first-dose latency) may leave it **short of 70%** on this cycle. That is the safe failure direction: undershoot is recoverable with a measured top-up; overshoot re-creates the saturation problem. The run doubles as the **dry-start transfer-function point** (150 mL from ~5% → settles at what %?).

**Science note — accelerating draw vs. the "thirsty rush" hypothesis.** Working hypothesis was that water draw becomes *aggressive* as the plant gets thirsty (like a deprived human rushing to drink). The plant-physiology literature contradicts the mechanism: under water stress plants **close stomata to conserve**, and transpiration typically *drops*; stomatal closure tracks soil moisture and is driven by root chemical signals (ABA) as the soil dries. Transpiration under progressive drying stays ~constant until a threshold fraction of transpirable soil water, then declines — partly because soil–plant hydraulic conductance falls as the rhizosphere dries. So our observed accelerating raw-change is better explained by canopy/bench demand + the sensor's non-linear dry-end response + a shrinking reserve (constant draw = larger *fraction* per day), not the plant pulling harder. Usefully, this *reinforces* the calibration: there is a critical-dryness threshold past which the plant shuts down, and the trigger belongs safely above it — exactly the 30% choice.

**Validation (to fill on deploy).** Flash harness; supervised bottom-water run. Expect: auto-trigger (soil <30%), one 150 mL dose, no supplement, then settle/stop; plant regains turgor within hours; record where raw settles over ~10 h (the transfer-function point). True unattended autonomy still wants a self-terminating run observed end-to-end; this supervised run is evidence toward it, not a blank-cheque "walk away."

**Files.** `firmware/bottom-water-calibration/src/main.cpp`.

---

<a id="dl-125"></a>
### DL-125 — Probe is blind to bottom-watering; calibration goes empirical; 100 mL study dose

**Date:** 2026-08-16 · **Status:** Active — study/finding; firmware is a temporary study-dose value.

**Finding.** The DL-124 **150 mL** dose was clearly absorbed and used — the tray drew down within ~3 h (observed) and the plant put on new canopy growth — yet over the following ~2 days the soil probe never rose above ~6% (raw held ~2533–2557, essentially flat). Three independent signals (tray drained, new growth, plant recovered) say the water reached the roots; the probe says it didn't. When physical reality and the sensor disagree this starkly, the sensor is what's wrong: **this probe does not register a tray-fed (bottom) dose that wicks to the root zone.** Most likely the water channels up through the root zone (lower) while the probe's sensing length sits in a drier mid/upper pocket — consistent with the probe being intentionally placed high enough that its electronics stay out of the soil (correct for the hardware, but it under-reports bottom-watering). The probe is *not* moved: it is correctly placed for its electronics, and no single point represents an unevenly-wetted bottom-watered column. It still reads sharply for *top*-watering (not how this system waters).

**Why the DL-124 run emergency-stopped (mechanism).** `evaluate()` decides via `rise = moist_ema - dose_before`, a probe measure. With the probe blind, `rise` stays ~0, so the loop can never take the "absorbed" or "target reached" branch and always falls through to stall → grace → **fail → emergency stop** (exactly the ntfy trail seen). The single-dose *delivery* worked; the probe-gated *evaluation* cannot.

**Consequences for calibration (decided).**
1. **Keep the wide 2585 / 1700 mapping** — do not compress it to the 0–10% range the probe shows after bottom-watering (that would encode the sensor's blind spot as truth).
2. **Define the healthy band empirically** — treat "what the probe reads when the plant is verifiably thriving (tray drawn down + new growth + camera health)" as the operational reference, rather than assuming textbook percentages apply at this probe position.
3. **The probe alone cannot drive autonomy** — it reads ~4–6% both when bone-dry-and-wilting *and* when freshly-watered-and-thriving, so it cannot distinguish "needs water" from "just watered." A safe autonomous trigger needs a **second signal**: watering-event memory (don't re-water what was just watered) and/or the **camera** as a health cross-check. Tray-drawdown (absorption) is a more reliable "did watering work" signal than the probe.

**Direction (longer arc).** Build the system's own hydraulics model from labeled per-dose data — Δmoisture with respect to *time* and *volume dispensed* — so watering becomes predictive (dose→response known) rather than threshold-reactive; eventually an ML layer could predict need and manage watering/light. Each isolated, measured dose is a data point toward that.

**Action / firmware.** Temporary single **100 mL** study dose (`DOSE1_ML = MAX_DOSE_ML = SESSION_CAP_ML = 100`, `SUPPLEMENT_ML = 0`) — the second tray-safe increment after the DL-124 150 mL (tray holds ~150 mL max, so more total water must be split across fills, gated by tray drainage, never by the blind probe). Supervised: expect the 100 mL to dispense on boot (soil ~4% < 30% trigger), then — because the probe stays flat — the same stall→fail→emergency-stop tail ~4.5 h later, which is **harmless** here (water already delivered; emergency-stop is a safe latched rest). The study is the moisture/tray/plant response over ~10 h, not the FSM outcome. `TRIGGER_PCT` 30% is **not** finalized — kept as a working value pending what these doses teach.

**Validation (filled 2026-08-17).** 100 mL dosed 2026-08-16 22:30 CDT from raw 2543 (5.4%); serial confirmed `[DOSE] #1: 100 mL | session -> 100/100`, single dose, no supplement. **Tray drew down in <10 min** — vs ~3 h for the DL-124 150 mL — because the soil was already *primed* (still damp from the 150 mL two days prior), a clear priming/absorption-rate effect. Probe stayed flat ~5% through the settle, then the expected probe-blind stall→fail→**emergency-stop** latch at 03:32 CDT (harmless; water already delivered). **Refines the DL-125 finding: the probe is not fully blind, but severely lagged + attenuated** — by ~16 h later (2026-08-17 14:42) it had risen to raw 2459 / 14%, so the bottom-dose *does* reach the probe, just very late and muted (14%, far below the root-zone's true hydration). Transfer-function points so far: 150 mL from dry/unprimed → ~3 h drawdown; 100 mL from primed → <10 min drawdown, probe +~9 pts over ~16 h.

**Post-dose safety note (per DL-126 audit).** At 14% the soil sits *below* the trigger, so the board is safe **only because it is latched in `stopped`** — a re-arm (ACK or reboot→monitor) would immediately re-dose with no memory of the 250 mL already given. This is the live instance of audit findings P0-1/P0-3; keep the board parked until the reboot-safe transaction lands.

**Files.** `firmware/bottom-water-calibration/src/main.cpp`.

---

<a id="dl-126"></a>
### DL-126 — External safety audit: triage, verdicts, and the reliability-sprint plan

**Date:** 2026-08-17 · **Status:** Active — plan of record; each fix lands as its own later DL.

**Context.** An external technical safety audit (produced by ChatGPT under Temmy's direction) reviewed the repo at baseline `37f4bbc` / HEAD `e012704`, raising 15 numbered findings across three priority gates: **P0 (1–5)** required before unattended autonomous watering, **P1 (6–12)** integration/data/security, **P2 (13–15)** engineering maturity. This entry records the review and the agreed order of work. The audit correctly corrected an earlier reviewer inference: HEAD *does* carry trigger 30 / target 70 / dose 100 / cap 100 / wet anchor 1700 — the stale `20%/85%` boot banner is a compiled string that lagged the constants, not proof of a mismatched build (that is finding 9, not a code defect).

**Verdicts (condensed).**
- **P0-1 Reboot loses the watering transaction — AGREE (top priority).** Harness state/`session_ml`/`dose_count` are RAM-only; boot returns to `ST_MONITOR` zeroed. `DOSE1_ML == SESSION_CAP_ML` bounds one dose *per in-memory session only*; it does **not** survive a reset. With DL-125's lagged/attenuated probe reading low for hours, a mid-settle reboot re-doses — and this is a *live* scenario (see DL-125 post-dose note). Fix: persist session to NVS, boot into pump-off `RECOVERY_HOLD`, assume dose delivered if uncertain, require explicit clear. Fix risk: low (reduces hazard); watch NVS wear (write on phase transitions).
- **P0-2 Network serviced before safety — AGREE.** `loop()` runs `mqtt_tick()` (synchronous reconnect) before ABORT/leak/reservoir/pump-deadline. Fix: evaluate cutoff/ABORT/leak/reservoir at loop top; independent hard pump-on deadline; bounded net timeouts. Fix risk: low (safety-first ordering).
- **P0-3 Stale EMA can trigger a dose — AGREE.** `moist_ema` holds its last value when `last_soil.valid` is false; auto-trigger has no freshness gate. Fix: track `last_valid_soil_ms`, require N consecutive valid samples to arm, add `ST_SENSOR_FAULT`, cut off + latch on invalid data mid-dose. Fix risk: low (gates watering).
- **P0-4 millis() rollover unsafe — AGREE (low probability).** `now >= next_ms` comparisons break at ~49.7 d; board reboots far more often, so unlikely to reach it, but trivial to fix: `(uint32_t)(now - last) >= INTERVAL`, plus a near-`UINT32_MAX` test. Fix risk: low *if* the pump-deadline refactor is unit-tested.
- **P0-5 Float/leak not fail-safe on disconnect — AGREE.** Both read as always-valid; an open float can read "reservoir OK", a disconnected leak sensor "dry" — failures masquerade as safe. Fix: debounce, sensor-health states, startup diagnostics, block autonomy until safety inputs validate. Fix risk: low; over-twitchy checks fail *closed* (safe).
- **P1-6 Hub drops water-volume fields — AGREE (already biting us: "~0 mL watered" summaries).** `listener.py` extracts only `daily_pump_ms`. Fix: versioned payload end-to-end. Greenlight (also our own observability).
- **P1-7 Dashboard lacks Phase-5 states — AGREE.** Pairs with 6. Defer.
- **P1-8 Two firmwares diverged — AGREE (already flagged DL-114).** Port bottom-water FSM into the modular integrated firmware, compile-disable top-water, centralize config. High effort; defer until P0s land.
- **P1-9 Runtime/docs contradict code (stale banner) — AGREE.** Caused the earlier false deploy inference. Fix: print compiled constants + build SHA at boot/MQTT; CI consistency check. Cheap; greenlight.
- **P1-10 Retention breaks provenance — AGREE (minor).** Defer.
- **P1-11 MQTT no per-client ACL — AGREE.** Shared creds can publish `plant/cmd/dose`. Harden before unattended; defer.
- **P1-12 Camera accepts unauth uploads — AGREE.** Bundle with camera phase; defer.
- **P2-13/14/15 — AGREE** (no CI/tests; unpinned builds overstate the README's reproducibility claim; camera greenness needs exposure/WB/geometry controls + reference patch, no ML until repeatable). Defer to maturity phase.

**Greenlight order (reliability sprint, before any unattended autonomy).** (1) reboot-safe watering transaction + recovery hold [P0-1]; (2) safety loop independent of network [P0-2]; (3) sensor freshness + fault states [P0-3]; (4) rollover-safe scheduling [P0-4]; (5) fail-safe float/leak [P0-5]; then cheap wins (9) build-SHA/runtime banner and (6) versioned payload; then (8) production firmware port, (13) CI/fault-injection tests, (14/10) pinning + DB integrity, (11/12) MQTT ACL + camera auth, (15) vision calibration.

**Operational rule (effective now).** The board is safe **only while parked/latched** (currently `stopped` at 14% soil, below trigger). Every P0 hazard activates on re-arm, so keep it in integrated+maintenance (reboot-safe, DL-113) or latched between supervised runs until at least P0-1/P0-3 land. The open I²C fault (BME280+BH1750 dead) is a live example of the P0-3/P0-5 question — resolve within the same sprint.

**Files.** None — audit record and plan. Each fix is a separate future DL + commit.

---

<a id="dl-127"></a>
### DL-127 — Audit P0-1: reboot-safe watering transaction (`RECOVERY_HOLD`)

**Date:** 2026-08-17 · **Status:** Active — first fix of the DL-126 reliability sprint.

**Problem (audit P0-1).** The harness kept `state`, `session_ml`, `dose_count`, and phase timing in RAM only. A reset during `dosing`/`settle`/`grace` returned the controller to `ST_MONITOR` zeroed; with the probe reading low for hours after a bottom-dose (DL-125), the auto-trigger (`moist_ema <= TRIGGER_PCT`) would then start a *fresh* dose with no memory of the water already delivered. `DOSE1_ML == SESSION_CAP_ML` only bounds one dose *per in-memory session* — it does not survive a reset. This was a *live* risk (board latched at 14% soil, below trigger).

**Fix.** Persist a tiny transaction to NVS (`Preferences`, namespace `water`): `state`, `session_ml`, `dose_count`, and a `dosing` in-flight flag. Written on **every state transition** (one central point) and — critically — **inside `begin_dose` before `pump_on()`**, so NVS records "dosing" before a single drop flows (closes the mid-dose reset race). On boot, if NVS shows an interrupted session (`dosing` true, or saved state ∈ {dosing, settle, grace}), the controller does **not** resume: it boots pump-off into a new **`ST_RECOVERY_HOLD`** state, carries the delivered volume forward for visibility, and waits. Conservative assumption: treat the in-flight/last dose as fully delivered — never double-dose.

**Clearing.** `RECOVERY_HOLD` holds the pump off and blocks all autonomy; an operator **ACK** clears it to the latched `STOPPED` state, and a **second ACK** re-arms to `MONITOR`. Two deliberate actions to resume — appropriate for a safety recovery.

**Safety verification (does the fix itself risk unsafe watering? — no).** `RECOVERY_HOLD` is handled inside the loop's safety-first if/else chain, *before* the `switch` that contains every `start_session`/`begin_dose` path, and is not a `switch` case — so a recovered board **physically cannot auto-dose**. `pump_off()` runs at boot and every tick while held. The change only *adds* gates; it removes no existing safety (leak/abort/reservoir still preempt). Brace/paren balanced; logic traced. Not compile-tested in the authoring environment (no Arduino toolchain) — compiled + flashed + reboot-tested on the Mac/board as the deploy step.

**Test plan (to validate on deploy).** (1) Start a session, **reset mid-dose** → expect boot into `recovery_hold`, pump off, no re-dose. (2) Reset **mid-settle** → same. (3) ACK once → `stopped`; ACK again → `monitor`. (4) Normal completed session then reset → boots to `monitor` (no false hold). (5) Confirm `plantctl`/dashboard show the `recovery_hold` state.

**Deferred (noted, not in this commit).** The audit's "persist a rolling daily water allowance" needs a wall-clock reset window; deferred to its own change to avoid a no-reset lockout. This entry covers the interrupted-transaction core only.

**Files.** `firmware/bottom-water-calibration/src/main.cpp`.

---

<a id="dl-128"></a>
### DL-128 — Maintenance / safe-resting-state for the harness

**Date:** 2026-08-17 · **Status:** Active.

**Context.** The bottom-watering harness had no safe resting state: on any boot or any return to `MONITOR`, if soil was below the trigger it *immediately* auto-dosed. This bit us repeatedly during P0-1 testing — flashes and reboots fired the pump (redirected to a bottle), and the two-ACK recovery clear landed in `MONITOR` and surprise-dosed. It also meant sprint testing writes real dose events into the production DB, against the goal of clean data. The integrated firmware already has a maintenance mode (DL-093/113); the harness (a separate firmware, audit P1-8) did not.

**Decision (Q1-a / Q2-manual / Q3-MQTT / Q4-harness).** Add a `maintenance` flag to the harness:
- **Blocks auto-triggering** (`!maintenance` guards the `moist_ema <= TRIGGER_PCT` path) but **allows manual doses** (DOSE button / MQTT `start`) so controlled test doses are still possible.
- **Toggled over MQTT** via a new `plant/cmd/maintenance` topic (`on` = maintenance, `off` = arm), mirroring the integrated firmware's mechanism so it can be driven from the Pi.
- **Boots into maintenance every time** — re-asserted in `setup()` regardless of prior state, so a flash/reboot can never fire the pump. Watering is armed by an explicit `off` command when the operator is ready.
- **Surfaced** as `"maintenance":0|1` in the retained state payload (for the dashboard / `plantctl`).
- Entering maintenance while a session is active aborts it to `STOPPED` (pump off) first.

**Safety.** The change only *adds* a gate; it removes nothing (leak/abort/reservoir/recovery still preempt). Two useful emergent properties: (1) with boot-default maintenance, the DL-127 post-recovery return to `MONITOR` no longer auto-doses — the board rests safely; (2) all further sprint testing can run without firing the pump into production data (arm only for deliberate real-watering tests). Brace/paren balanced; not compile-tested in-authoring (no toolchain) — `pio run` + flash on the Mac is the deploy step.

**Test plan.** Flash → banner shows `[MAINT] boot default: maintenance ON`; at low soil it should **not** auto-dose. `plant/cmd/maintenance off` → `[MAINT] armed`; now at low soil it auto-doses. `plant/cmd/maintenance on` mid-session → aborts to STOPPED. Confirm `"maintenance"` appears in the state payload.

**Note.** Persisted-flag faithfulness across reboots is intentionally overridden by the always-boot-into-maintenance rule (safety over convenience); a future production port (audit P1-8) can unify this with the integrated firmware's NVS-persisted maintenance if desired.

**Files.** `firmware/bottom-water-calibration/src/main.cpp`.

---

<a id="dl-129"></a>
### DL-129 — Audit P0-2: physical safety independent of the network

**Date:** 2026-08-17 · **Status:** Active — second P0 of the DL-126 sprint.

**Problem (audit P0-2).** `loop()` called `mqtt_tick()` first, and `PubSubClient`'s reconnect is synchronous — a down broker could block for the socket timeout (default ~15 s) before the pump dose-cutoff (buried in the FSM `switch`, after the network call) was evaluated, extending physical pump runtime. Physical safety must not depend on network timing.

**Fix.** Three changes:
1. **Independent hard pump ceiling.** New `MAX_PUMP_ON_MS` (165 s — above the largest legit dose of ~150 s). A `pump_on_ms` timestamp is set in `pump_on()` itself (tied to the *physical* pump, not the FSM). At the **very top of `loop()`, before any network work**, if the pump has been on ≥ ceiling → `pump_off()` and latch `STOPPED` with reason "pump max-runtime exceeded". Rollover-safe comparison `(uint32_t)(now - pump_on_ms)`.
2. **Network last.** `mqtt_tick()` moved from the top of `loop()` to the **end** — all safety, FSM, and telemetry run every loop before any (potentially blocking) reconnect. Incoming commands (abort/start/maintenance) set flags consumed at the next loop top (≤ one loop latency).
3. **Bounded block.** `mqtt.setSocketTimeout(2)` caps a blocked reconnect at ~2 s instead of ~15 s.

**Safety analysis (can the fix itself cause unsafe watering? — no).** The new deadline block can *only ever turn the pump off* — it never starts a dose. It is a pure physical backstop, independent of the FSM, so it holds even if the normal dose-cutoff logic fails. Worst-case overrun is now bounded: the top-of-loop check runs before the network, so a block can extend the pump by at most one blocked reconnect (~2 s ≈ a few mL) before the next loop-top catch — versus an unbounded default-timeout block before. No existing safety removed. Brace/paren balanced; not compile-tested in-authoring (no toolchain) — `pio run` + flash on the Mac.

**Deferred (noted).** The audit also suggested moving MQTT to a separate FreeRTOS task/core for true non-blocking operation. That is a larger restructuring; deferred — the top-of-loop backstop + short timeout bound the hazard adequately for now.

**Test plan.** Arm (`maintenance off`), trigger a dose to a bottle, confirm normal cutoff at the dose target (well under 165 s). Separately, to exercise the backstop, temporarily lower `MAX_PUMP_ON_MS` and confirm `[SAFETY] pump max-runtime exceeded` fires and latches STOPPED. Optionally kill the broker mid-dose and confirm the pump still cuts off on time (bounded overrun).

**Files.** `firmware/bottom-water-calibration/src/main.cpp`.

---

<a id="dl-130"></a>
### DL-130 — Audit P0-3: sensor freshness + `ST_SENSOR_FAULT`

**Date:** 2026-08-17 · **Status:** Active — third P0 of the DL-126 sprint.

**Problem (audit P0-3).** `soil_read()` already flags out-of-range readings as invalid, but the EMA update was simply *skipped* on an invalid read — so `moist_ema` kept its last good value indefinitely, with no freshness timestamp. A probe that disconnected while reading, say, 28% would freeze the EMA at 28%, and the auto-trigger (`moist_ema <= TRIGGER_PCT`) would evaluate that stale value forever — potentially starting a dose off a dead sensor.

**Fix.**
- **Freshness timestamp.** `last_valid_soil_ms` is set on every valid reading. `soil_stale` = no valid reading within `SOIL_STALE_MS` (30 s, generous vs the 2 s cadence) *or* the EMA is still NaN (fresh boot, no reading yet).
- **Block all starts when stale.** Both the auto-trigger *and* manual (button/MQTT) starts are gated on `!soil_stale` — a dose can't begin without fresh soil data. (Manual doses remain allowed in maintenance when the probe is healthy, per DL-128; only a genuinely stale probe blocks them.)
- **Fault on stale-during-session.** If soil goes stale while `active` (dosing/settle/grace), the pump is cut and the board latches the new **`ST_SENSOR_FAULT`**. It clears on ACK, but only once fresh valid data has returned (mirrors the leak-fault "clear once dry" pattern). RED LED + `sensor_fault` in telemetry.
- **Fresh-boot safety.** Because `isnan(moist_ema)` counts as stale, the board cannot act until it has taken at least one real reading — reinforcing DL-128's "don't act on an unconfirmed boot."

**Safety analysis (can the fix cause unsafe watering? — no).** `soil_stale` is only ever a *negative* guard: it blocks starts and cuts the pump; it can never initiate a dose. SENSOR_FAULT re-arm requires ACK *and* fresh data, so a flickering probe can't silently resume autonomy. Leak/abort still preempt. Brace/paren balanced; not compile-tested in-authoring — `pio run` + flash is the deploy step.

**Note / deferred.** A stale probe while *idle* in MONITOR blocks watering but does not (in this change) latch a fault — it fails safe (won't dose) but isn't loudly surfaced. Hub-side alerting on soil staleness (analogous to the DL-122 lux "can't verify" alert) is the natural place to surface a dead probe during idle; noted as a follow-up, not P0-3 firmware scope.

**Test plan.** Arm; unplug the soil probe (or force out-of-range) and confirm: (1) idle → auto/manual starts rejected with `[SENSOR] ... rejected — soil stale`; (2) unplug mid-dose → `[SENSOR] soil stale during session` , pump off, `sensor_fault`; (3) reconnect + ACK → clears to monitor. Confirm normal operation with a healthy probe is unchanged.

**Files.** `firmware/bottom-water-calibration/src/main.cpp`.

---

<a id="dl-131"></a>
### DL-131 — Audit P0-4: rollover-safe periodic timing

**Date:** 2026-08-17 · **Status:** Active — fourth P0 of the DL-126 sprint.

**Problem (audit P0-4).** Four periodic timers stored an absolute future deadline and compared `now >= next_ms`: sensor read, telemetry publish, heartbeat, and the MQTT reconnect retry. At the ESP32's ~49.7-day `millis()` rollover, a deadline computed just before the wrap becomes unreachable by the post-wrap `now`, so that periodic task could stall (or fire in a burst) until values re-aligned.

**Fix.** Convert those four to the rollover-safe elapsed idiom — store the *last* fire time and compare `(uint32_t)(now - last_ms) >= interval`, which is correct across the wrap because unsigned subtraction wraps consistently. Renamed `*_next_ms` → `*_last_ms` for the four; behaviour (cadence) is unchanged in normal operation.

**Already safe, left untouched.** The pump-safety-critical timers were *already* written in the elapsed idiom and are correct across rollover: dose cutoff (`now - dose_start_ms >= dose_target_ms`), settle (`now - settle_start_ms >= SETTLE_MIN_MS`), grace (`now - grace_start_ms >= GRACE_MS`), leak debounce, WiFi boot timeout, and the P0-2 hard pump deadline (already `(uint32_t)(now - pump_on_ms)`). So the safety path never had the rollover bug; only cadence timers did.

**Severity.** Low, as the audit notes: this board reboots far more often than every 49 days (campus power/network cycling, DL-119), so it is unlikely to *reach* the rollover — but the fix is trivial and removes the latent bug. No behaviour change short of the wrap.

**Safety.** Purely a timing-correctness change to cadence timers; touches no pump logic and cannot initiate a dose. Brace/paren balanced; not compile-tested in-authoring — `pio run` + flash. A simulated near-`UINT32_MAX` rollover test is noted as a TODO for the P2-13 CI/test phase.

**Files.** `firmware/bottom-water-calibration/src/main.cpp`.

---

<a id="dl-132"></a>
### DL-132 — I2C diagnostic: scanner sketch (are BME280/BH1750 actually dead?)

**Date:** 2026-08-17 · **Status:** Active — diagnostic.

**Context.** The hub had been alerting "can't verify grow light" (DL-122) for ~3 days: `bh1750` (lux) and `bme280` (temp/humidity/pressure) both last reported at exactly `2026-08-14 21:17:44Z`, while the analog sensors (soil/leak/float) stayed live. That looked like the shared-I2C hardware fault suspected earlier. But two facts reframe it: (1) the currently-flashed **watering harness reads no I2C at all** (no `Wire`, no BME280/BH1750 code — it only handles soil/leak/float/pump); (2) the stale timestamp (`21:17:44Z` = `16:17 CDT`) coincides with the Aug-14 reflash from the integrated firmware to the harness, and the DL-122 "can't verify" push fired ~35 min later (consistent with the 30-min stale-lux threshold). So the environmental sensors most likely went "silent" simply because the running firmware stopped reading them — not because they failed.

**Action.** Rather than reflash the integrated firmware (which carries the pre-sprint watering logic) just to test two sensors, added a **side-effect-free I2C scanner** at `firmware/test-sketches/15-i2c-scanner/` — it probes the shared bus (SDA=21/SCL=22) and prints PASS/FAIL for BME280 (0x76/0x77) and BH1750 (0x23). No pump, WiFi, MQTT, or watering; it only touches the bus. Consistent with the existing per-component `test-sketches/` convention.

**Interpreting (to fill on run).** BME280 + BH1750 **PRESENT** → sensors electrically alive; the 3-day "fault" was just the harness not reading them (no hardware work needed; the integrated firmware, or the eventual unified port, will restore telemetry). One/both **MISSING** → genuine hardware fault; isolate (remove one device, re-scan, see if the other returns) and pursue wiring/sensor replacement.

**Result (2026-08-17).** Scanner reports every second: `0x23 <- BH1750`, `0x77 <- BME280`, and `0x3C` (the OLED) — `SUMMARY: BME280 PRESENT | BH1750 PRESENT`. **No hardware fault.** All three I2C devices are electrically alive and always were; the environmental sensors only went silent because the running harness reads no I2C. Telemetry returns as soon as I2C-reading firmware runs (integrated, or the unified port). Lesson: "sensor offline in telemetry" ≠ "sensor broken" — confirm on the bus before assuming a hardware failure.

**Files.** `firmware/test-sketches/15-i2c-scanner/{platformio.ini,src/main.cpp,README.md}`.

---

<a id="dl-133"></a>
### DL-133 — Dashboard Phase-5 awareness (audit P1-7)

**Date:** 2026-08-17 · **Status:** Active.

**Context.** After flashing the harness, the board correctly reported `{"state":"monitor","maintenance":1}` (parked safe), but the dashboard showed a raw "monitor" and never indicated maintenance. Two causes: (1) the listener stored only the `state` value into `system_status` and **dropped the `maintenance` flag** entirely; (2) `STATE_DISPLAY` only knew the *integrated* firmware's names (`monitoring`, `watering`, …) — the harness publishes different ones (`monitor`, `dosing`, `settle`, `grace`, `recovery_hold`, `sensor_fault`), so `monitor` fell through to the raw string, and maintenance (a separate boolean field, not a state) was never surfaced. This is audit finding P1-7.

**Fix.**
- **Listener** (`hub/04-listener/listener.py`): also persist the `maintenance` flag from the state payload as its own `system_status` metric (`metric='maintenance'`, `on/off` + 1.0/0.0), mirroring how `pump` is stored. Absent for the integrated firmware (harmless — nothing stored).
- **Dashboard** (`hub/06-dashboard/dash_common.py`): add the harness state names to `STATE_DISPLAY` (monitor→Monitoring, dosing, settle, grace, and the new safety states recovery_hold/sensor_fault as faults); add `latest_maintenance()`; in `render_state_banner`, when maintenance is on *and* the underlying state is monitor/monitoring, show "Maintenance" — the operationally important fact. Real faults (recovery_hold, sensor_fault, leak, stopped) are **not** masked by the flag.

**Validation.** Both files `py_compile` clean. Logic checked: `monitor`+maint→"Maintenance"; `monitor`+armed→"Monitoring"; `recovery_hold`+maint→"Recovery hold" (fault not masked). Deploy: copy both files, restart `plant-listener` and `plant-dashboard`; the harness's retained state re-publishes on connect so the maintenance metric populates. (Historic rows before this change have no maintenance metric; the banner falls back to the plain state until the next publish.)

**Note.** This is the dashboard half of the firmware/dashboard divergence (audit P1-8). The eventual unified firmware will settle the state vocabulary; until then the dashboard understands both.

**Files.** `hub/04-listener/listener.py`, `hub/06-dashboard/dash_common.py`.

---

<a id="dl-134"></a>
### DL-134 — Audit P1-9: runtime/build identity (no more lying banner)

**Date:** 2026-08-17 · **Status:** Active.

**Context.** The harness boot banner hardcoded `Autonomous: triggers at <=20%, target 85%`. The real constants have been `TRIGGER_PCT=30`, `TARGET_PCT=70` since DL-124 — so the banner was simply a stale string that lagged the code. This directly caused a **false deploy diagnosis** during the P0 audit review: seeing "20%/85%" on serial was misread as "the flashed build has old constants," when in fact HEAD was correct and only the printed banner was wrong. And there was no way to confirm *which* build was actually running — repo state can't prove the deployed binary.

**Fix.**
- **Banner prints the actual compiled constants.** `Serial.printf(... TRIGGER_PCT, TARGET_PCT)` instead of the hardcoded literals, so the banner can never drift from the code again. (The `Params:` line already printed live dose/cap values; this extends the same principle to trigger/target.)
- **Build stamp.** `platformio.ini` injects `FW_GIT_SHA` (short hash, `-dirty` if uncommitted) and `FW_BUILD_TIME` (UTC) via `!echo` build flags; the banner prints `Build: <sha> @ <time>`. `#ifndef` fallbacks keep it compiling (as `"unknown"`) if the shell injection doesn't expand.
- **Machine-readable over MQTT.** The retained status payload gains a `"build":"<sha>"` field, so the hub / `plantctl` / a dashboard query can confirm exactly what firmware is live — the deploy identity is no longer un-provable.

**Safety.** Diagnostic/observability only — no pump or control-flow change. Brace/paren balanced; not compile-tested in-authoring (no toolchain) — `pio run` is the deploy step, and it will also reveal whether the `!echo` SHA injection expands on this shell (falls back to "unknown" if not).

**Files.** `firmware/bottom-water-calibration/platformio.ini`, `firmware/bottom-water-calibration/src/main.cpp`.

**Fix-up (same day).** The initial `platformio.ini` injected a build *time* via `date -u +%Y-...`; the bare `%` broke PlatformIO's config parser (`InvalidProjectConfError`) before the shell ran. Dropped the build-time line entirely (the git SHA is the identifier that matters) — banner now prints just `Build: <sha>`. The SHA injection (no `%`) is unaffected.

---

<a id="dl-135"></a>
### DL-135 — Audit P1-6 (partial): hub captures harness water-volume telemetry

**Date:** 2026-08-17 · **Status:** Active.

**Context.** The daily ntfy summary and the dashboard both reported "~0 mL watered today" even after real doses. Root cause: the bottom-water harness reports delivered water by **volume** — its state payload carries `session_ml` and `dose_count` — but the hub pipeline was built around the *integrated* firmware's `daily_pump_ms` (pump run-time in ms). The listener only extracted `daily_pump_ms` (never sent by the harness), stored NULL in `fsm_state.value`, and every consumer read that NULL as zero. So the harness *was* reporting how much it watered; the hub was discarding it.

**Fix (hub-side; no firmware change).**
- **Listener** (`hub/04-listener/listener.py`): also persist `session_ml` and `dose_count` from the state payload as their own `system_status` metrics.
- **Daily total** (`alerter._daily_ml` and new `dash_common.daily_ml_delivered`): compute the 24 h delivered volume by summing the *positive increments* of `session_ml` over the window — each dose bumps `session_ml` by its delivered mL, and a session reset drops it to 0, so summing positive deltas yields the true total across multiple sessions. Falls back to the integrated firmware's `daily_pump_ms` when no `session_ml` is present, so both firmwares report correctly.

**Validation.** All three files `py_compile` clean. Delta-sum logic unit-checked on a synthetic sawtooth series (two 100 mL sessions → 200 mL, not 0 or 100). Deploy: copy `listener.py`, `alerter.py`, `dash_common.py`; restart `plant-listener` + `plant-dashboard`. The volume metrics populate as the harness publishes state; historic rows predating this change have no `session_ml` metric, so the 24 h total reflects only doses observed after deploy.

**Why "partial" P1-6.** The audit's fuller P1-6 asks for a *versioned* payload (`schema_version`, `firmware`, `build_sha`, `boot_id`, `sequence`, …) with producer and consumers updated together. This change captures the missing water-volume fields (the immediate, user-visible bug) without the full schema-versioning envelope; the `build_sha` half already landed in DL-134. Full payload versioning remains a follow-up, best done with the P1-8 firmware unification.

**Files.** `hub/04-listener/listener.py`, `hub/04-listener/alerter.py`, `hub/06-dashboard/dash_common.py`.

---

<a id="dl-136"></a>
### DL-136 — plantctl maintenance-detection fix

**Date:** 2026-08-17 · **Status:** Active.

**Context.** `plantctl health` (DL-123) predates the harness maintenance flag (DL-128) and the listener change that stores it (DL-133). Its `_check_pump` computed `maint = (fsm == "maintenance")` — expecting the *state string* to be "maintenance". But the harness reports `state="monitor"` with maintenance as a **separate** boolean, now stored as `metric='maintenance'`. So plantctl never saw maintenance: with the board parked (monitor + maintenance), it printed "mode: monitor" and implied auto-watering was enabled — a diagnostic giving the wrong safety-relevant answer.

**Fix.** `_check_pump` now reads the latest `metric='maintenance'` value and reports "maintenance — auto-watering disabled (state: <fsm>)" when set, or "armed (state: <fsm>)" otherwise — bringing plantctl in line with the firmware truth and the dashboard banner (DL-133).

**Validation.** `py_compile` clean; run against a synthetic DB with `state=monitor` + `maintenance=1` prints "maintenance — auto-watering disabled (state: monitor)". Read-only tool (mode=ro, PRAGMA query_only) — no writes, no actuation. Deploy is just copying `plantctl.py` to the Pi (already symlinked on PATH).

**Note.** plantctl's other queries (soil `soil_raw`/`soil`, pump `metric='pump'`, lux `sensor='lux'`) were confirmed correct against the live schema. The anchor/trigger constants remain an in-file block pending the deferred shared-config single-source-of-truth.

**Files.** `hub/12-plantctl/plantctl.py`.

---

<a id="dl-137"></a>
### DL-137 — plantctl grow-light false-alarm fix (harness reads no I2C)

**Date:** 2026-08-17 · **Status:** Active.

**Context.** While the bottom-water harness is flashed, `plantctl health` showed the grow-light line as `⚠ lux stale — can't verify light (WROVER offline?)`. That is misleading: the WROVER is up and healthy (soil/leak/float streaming), it simply reads no I2C, so lux is expected to be absent (same root as DL-132). A diagnostic that cries "fault/offline" about an expected condition trains the operator to ignore it.

**Fix (evidence-based, no firmware detection needed).** In `_check_light`, when lux is stale, also check the soil freshness: if soil is fresh (≤ `SENSOR_STALE_S`) the board is clearly alive, so report a calm INFO — "not reported by current firmware (harness reads no light sensor)". Only if soil is *also* stale (board genuinely unreachable) keep the `⚠` "can't verify — WROVER may be offline". This distinguishes "this firmware doesn't read lux" from "the board is down" using data plantctl already has, so it stays honest under both the harness and the integrated firmware (where fresh lux resumes and the normal lit/dark check applies).

**Validation.** `py_compile` clean; both cases verified against synthetic DBs — (soil fresh, lux 3 d stale) → calm INFO; (soil and lux both stale) → WARN. Read-only tool, no writes/actuation. Deploy: copy `plantctl.py` to the Pi.

**Note.** Like DL-136, this is interim: the P1-8 firmware unification will make one firmware read every sensor, dissolving the "which firmware reads what" ambiguity entirely.

**Files.** `hub/12-plantctl/plantctl.py`.

---

<a id="dl-138"></a>
### DL-138 — Reboot-alert fatigue fix (dev flashes vs genuine reboots)

**Date:** 2026-08-17 · **Status:** Active.

**Context.** Every firmware flash/reset during development produced an uptime reset, which the reboot detector (DL-060) recorded, and ≥2 in 24 h fired the high-priority "controller rebooting repeatedly" push. During an active sprint that meant the *serious* reboot alert fired constantly on expected churn — the classic desensitization the operator flagged: "per-reboot alerts are serious notifications, we don't want to be psychologically accustomed to them."

**Design (Option A — maintenance suppresses the alert).** The distinguishing signal is the maintenance state *before* the reboot: a developer flashes while parked (maintenance on); a genuine field reboot happens while armed. Since DL-128 makes the board always **boot into maintenance**, the post-reboot state can't distinguish them — but the *pre-reboot* state can. The listener publishes status (uptime) before state (maintenance) on reconnect, so at reboot-detection time the in-memory last-known maintenance flag still holds the pre-reboot value.

**Implementation.**
- **Listener:** track `_last_maint[device]` from state payloads; at reboot detection, tag the marker `status='reboot_maint'` if the device was in maintenance, else `status='reboot'`. Both are still recorded (forensics + summary).
- **Alerter:** `_reboots_24h` now counts only `status='reboot'` (armed) — the flap alert fires only on genuine reboots. New `_dev_reboots_24h` counts the maintenance ones; the low-priority **daily summary** appends "(N dev flash(es) in maintenance.)" so developer activity is still visible as a changelog without alarming.

**Validation.** Both files `py_compile` clean. Verified: 5 dev flashes + 0 real → armed count 0 → flap alert does **not** fire; 2 real reboots while armed → fires. Dev flashes counted separately for the summary.

**Caveat.** Relies on status-before-state publish ordering on reconnect to capture the pre-reboot flag; if a retained state arrived first, a real reboot could be mis-tagged as dev (missing one alert). Acceptable given the ordering holds for the harness, and repeated *real* reboots would still surface via the daily summary. The P1-8 unification and a future explicit "dev mode" could make this crisper.

**Files.** `hub/04-listener/listener.py`, `hub/04-listener/alerter.py`.

---

<a id="dl-139"></a>
### DL-139 — Grow-light "can't verify / offline" false alarm (alerter)

**Date:** 2026-08-18 · **Status:** Active.

**Context.** A "🔍 Can't verify grow light — … the plant controller (WROVER) may be offline" push fired at 07:30, just after the photoperiod window opened. The operator suspected a timezone regression from the prior day's work. Checked and ruled out: the Pi is still `America/New_York` (EDT), and the DB showed soil **0 min** old while lux was **~4 days** old (stale since `2026-08-14 21:17:44Z`, the harness-flash instant from DL-132). So the board is alive and simply not reading lux — the harness reads no I2C — the identical false positive DL-137 removed from `plantctl`, but in the *alerter's* `_check_grow_light`, which DL-137 didn't touch.

**Fix.** Add `_soil_age_s()` as a board-liveness signal and gate the blind-lux branch on it: when lux is stale during lit hours, only raise the "may be offline" alert if soil is **also** stale (`board_alive` false). If soil is fresh, the WROVER is demonstrably up and just isn't reporting light — reset the timer and stay quiet. Mirrors DL-137 so the health readout and the push alerter reason identically; a genuine outage (board unreachable → soil stale too) still alerts, and the real light mismatch checks (dark-during-on / lit-during-off, which require fresh lux) are unaffected.

**Validation.** `py_compile` clean. Verified: (soil 30 s, lux stale) → board alive → suppressed; (soil 2 d, lux stale) → board down → alert fires.

**Note.** Interim, like DL-137/138: once P1-8 unifies the firmware so one build reads every sensor, lux is present again and this liveness gate becomes moot.

**Files.** `hub/04-listener/alerter.py`.

---

<a id="dl-140"></a>
### DL-140 — Audit P0-5 (leak half): fail-safe leak sensor on disconnect

**Date:** 2026-08-18 · **Status:** Active — leak half of the last P0.

**Problem (audit P0-5).** The leak sensor (DIYables comb, GPIO39, ADC1 input-only) read ~0 when dry and higher when wet (threshold 200, DL-026). But GPIO39 has no internal pull, so a **disconnected** sensor (cut wire / unplugged module) floated to an arbitrary value — most likely near 0 = "no leak" — silently disabling leak protection in the dangerous direction: a real leak with a broken wire would go undetected.

**Fix (hardware + firmware).**
- **Hardware:** a 100 kΩ pull-up from GPIO39 to 3.3V. A connected sensor still pulls the pin to its dry 0 (the module wins over the weak pull-up); a disconnected pin floats up to full-scale.
- **Firmware:** `leak_read()` now classifies three cases — dry (`< LEAK_THRESHOLD`), leak (`LEAK_THRESHOLD..LEAK_DISCONNECT_RAW`), and **disconnected** (`≥ LEAK_DISCONNECT_RAW`, 3500). A disconnect is treated as a fault, folded into the same debounce → `ST_LEAK_FAULT` path as a real leak (so protection can never be silently lost), with a distinct reason "leak sensor disconnected". The fault **won't ACK-clear until the sensor reads dry AND connected**, so a still-broken sensor can't be dismissed back into service.

**Bench validation.** With the pull-up installed, live `plant/sensors/leak`: connected+dry → `leak_raw 0`; pin removed → `leak_raw 4095`. The 3500 threshold sits safely between the sensor's ~2067 fully-submerged ceiling (DL-026 — a real reading can never reach 3500) and the 4095 disconnect. Brace/paren balanced; not compile-tested in-authoring — `pio run` + flash on the Mac.

**Note.** This is the **leak half** of P0-5. The **float** (GPIO27, switch-to-GND + INPUT_PULLUP) has a harder problem: an open switch and a cut wire are electrically identical (both open circuits pulled HIGH), so a disconnected float is indistinguishable from "reservoir has water" — unfixable by a pull alone. A supervised resistor-divider rewire (three distinct voltage levels for closed / open / cut) is the proper fix and is deferred to a follow-up DL.

**Files.** `firmware/bottom-water-calibration/src/main.cpp`.

---

<a id="dl-141"></a>
### DL-141 — Audit P0-5 (float half): supervised disconnect evaluated, deferred; pinMode bug fixed

**Date:** 2026-08-18 · **Status:** Active — closes P0-5 with the float half consciously deferred.

**Goal.** Make a disconnected reservoir float fail *safe*. The float (GPIO27, switch-to-GND, `INPUT_PULLUP`) has a fundamental limitation: an *open* switch (reservoir has water) and a *cut* wire are both open circuits pulled HIGH — electrically identical — so a disconnected float is indistinguishable from "full" and could let the pump run dry. A pull-up alone can't fix this (unlike the leak sensor, whose healthy state actively drives the pin low, making disconnect distinguishable — DL-140).

**What was designed and bench-tested.** A **supervised resistor divider** to force three distinct levels: R1 = 10k pull-up (3.3V→ADC pin), R2 = 10k across the switch, read on GPIO35 (ADC1, WiFi-safe; GPIO27 is ADC2 and can't analog-read with WiFi up; GPIO32 is `BTN_ABORT`). Predicted/observed: empty (closed) → ~0; water (open) → ~1868 (steady); cut → ~4095. Empty and water were bench-validated **rock-steady** on GPIO35.

**Why deferred.** The cut→4095 level only works if **R2 is mounted out at the float** (in parallel with the switch), so a break removes R2 *with* the switch. On the breadboard, R2 survives a disconnect and "cut" collides with "water" (both ~1868) — confirmed live. Mounting R2 at the float needs a permanent, reliable connection (solder / screw-terminal / secured twist); a flaky one would cause *false* disconnect faults, arguably worse. Given the hazard is **low and bounded** — a disconnected float only risks a dry-run, already capped by P0-2's `MAX_PUMP_ON_MS` hard pump ceiling, volume-metered doses, maintenance-by-default, and the fully-working leak sensor — the added permanent complexity was judged not worth it now. The divider design and readings are recorded here so it can be revisited without re-deriving.

**What shipped instead.** Float stays on **GPIO27 digital** (unchanged logic). Fixed a **real latent bug found during this work: `pinMode(FLOAT_PIN, INPUT_PULLUP)` was never called** — the float was being `digitalRead` without its internal pull-up, so an open switch floated instead of reading a clean HIGH (intermittent/unreliable empty-vs-water). Now set alongside the button pull-ups.

**Net P0-5 outcome.** Leak: fully fail-safe on disconnect (DL-140). Float: disconnect-supervision deferred with rationale; the pre-existing pull-up bug fixed so the float itself now reads reliably.

**Files.** `firmware/bottom-water-calibration/src/main.cpp`. (Diagnostic sketch `test-sketches/16-float-divider` was a throwaway bench tool, not committed.)

---

<a id="dl-142"></a>
### DL-142 — Watering strategy settled: plateau-gated volume dosing on a 20–40% band

**Date:** 2026-08-18 · **Status:** Active — design decision; implemented as part of the P1-8 port.

**Why now.** Watering had been a pile of hard-won lessons (DL-104→125) without a committed forward strategy. This entry settles it so P1-8 has a stable target and the plant is protected from thirsting again.

**The core constraint (from DL-125).** The mid-column probe is **blind to the filling direction** — a tray-fed dose reaches the roots hours before (or without) the probe registering it. So watering **cannot** be closed-loop "pump until the probe reads 40%"; that would over-dose (the DL-117 failure). The probe reads reliably when *dry/settled* and tracks *drying* cleanly (DL-120), so it is trustworthy for the **trigger** and for **post-dose plateau evaluation**, just not as a live fill gauge.

**The settled strategy — plateau-gated volume dosing:**
- **Band 20–40%.** Trigger a cycle when the probe drifts **below 20%**; target **≥ 40%**. The wide, always-moist band (a) prevents the soil from returning to the bone-dry hydrophobic state that caused the DL-117 lag, and (b) makes the moisture gap itself the anti-re-dose guard.
- **First dose 150 mL**, then evaluate. `40%` is the *equilibrated outcome* of delivered volume, confirmed after settle — not a pump cutoff.
- **Plateau gate (reuses existing FSM logic).** After a dose, wait `SETTLE_MIN_MS` (~2–3 h, so a supplement can't fire inside the probe lag), then use the existing PLATEAU detector (`PLATEAU_SLOPE_PCT` over `PLATEAU_WINDOW_MS`) to detect the probe has *stopped changing* — the plateau value is the true post-dose level. "Significant settle" = plateau, not a big rise (the rise is small/slow even when healthy, DL-125).
- **Supplement 100 mL** (smaller than the first dose, for finer approach to 40%) if the plateau is < 40%; re-plateau; repeat until ≥ 40%.
- **Per-dose hard cap ≤ 150 mL** — the tray absorbs each dose before the next, so it never holds standing water (overflow-proof by construction; multi-dose, never one big dose). Re-enables supplements (`SESSION_CAP > DOSE1`, reversing the DL-124 `SESSION_CAP == DOSE1` single-dose interim).
- **Dataset.** Each cycle's **40%→20% descent time** is logged; over weeks it reveals the plant's water-use rhythm and whether it drifts with growth/environment — the honest, data-driven foundation for future predictive dosing (not "the plant signals thirst"; plants don't — DL-124).

**Deferred (noted, not built):** a hydrophobia-adaptive branch (switch logic if a dose shows an abnormally long probe-response latency) — the always-moist band should prevent hydrophobia, so build the simple version first and add this only if it recurs. Also: absolute saturation-finding (needs a supervised in-lab "dose until the tray holds standing water" session) is an optional future refinement, not required for this strategy.

**Note.** The healthy-band %'s here ride on the DL-121 2585/1700 mapping; the current reading (~17%) is contaminated by a stray test dose during DL-129 stop-testing, so the first *clean* cycle under this strategy establishes the real draw-down baseline.

**Files.** Design only — no code in this entry. Implemented in the P1-8 integrated-firmware port (trigger/target/dose/supplement/plateau constants + re-enabled supplement path).

---

<a id="dl-143"></a>
### DL-143 — P1-8 port step 1: leak-disconnect flag into integrated firmware

**Date:** 2026-08-19 · **Status:** Active — first step of the P1-8 firmware unification.

**P1-8 context.** The hardened watering logic lives in the monolithic bottom-water harness; the integrated firmware (modular, reads all sensors incl. BME280/BH1750/OLED) still has the old top-water FSM. P1-8 unifies them: port the harness's hardened logic into integrated's modular structure so there is one production firmware that reads everything. Doing it **one change per commit**, each validated, with the risky pump-path FSM port isolated to its own later step. (Recon: integrated's `soil` module is already byte-for-byte equivalent to the harness — no change needed there; soil *freshness* is FSM-layer and ports with the FSM.)

**This step.** Port the DL-140 P0-5 leak fail-safe into integrated's `leak` module:
- `config.h`: add `LEAK_DISCONNECT_RAW = 3500`.
- `leak.h`: add `LeakReading.disconnected` (raw ≥ 3500 = unplugged/cut).
- `leak.cpp`: three-way classify — dry / leak (`THRESHOLD..DISCONNECT`) / disconnected (`≥ DISCONNECT`).
- `main.cpp`: widen the `last_leak` initializer to 4 fields.

**Behavior-preserving.** The old FSM still consumes `.detected` exactly as before; a disconnect now yields `detected=false` (unchanged from prior behavior), so this commit changes no runtime behavior — it only *adds* the `disconnected` capability for the FSM port to consume in a later step. Brace-balanced; not compile-tested in-authoring (no toolchain) — `pio run` on the Mac.

**Files.** `firmware/integrated/src/{config.h,leak.h,leak.cpp,main.cpp}`.

---

<a id="dl-144"></a>
### DL-144 — P1-8 port step 2: DL-142 watering constants into integrated config

**Date:** 2026-08-19 · **Status:** Active — second step of the P1-8 unification.

**This step.** Stage the settled watering strategy's constants (DL-142) plus the P0 safety constants in integrated's `config.h`, so the FSM port has them ready and they land in one reviewable commit:
- **Watering (DL-142):** `TRIGGER_PCT` 20, `TARGET_PCT` 40, `DOSE1_ML` 150, `SUPPLEMENT_ML` 100, `MAX_DOSE_ML` 150 (per-dose overflow cap), `SESSION_CAP_ML` 600 (cycle total ceiling; `> DOSE1` re-enables supplements), `SETTLE_MIN_MS` ~3 h, `PLATEAU_WINDOW_MS`/`PLATEAU_SLOPE_PCT`, `GRACE_MS`.
- **Safety (P0-2/P0-3):** `MAX_PUMP_ON_MS` 165 s, `SOIL_STALE_MS` 30 s, `MOIST_EMA_ALPHA` 0.1.

**Behavior-neutral.** Nothing references these yet — the old raw-threshold pulse FSM still runs on its legacy constants (`SOIL_THRESHOLD_TRIGGER/STOP`, `WATER_PULSE_MS`, `WATER_WATCHDOG_PULSES`, `WATER_RESPONSE_MARGIN`), which are left in place and **retire together with that FSM in the FSM-port step** (removing them now would break the still-present old `fsm.cpp`). Verified: each new name defined exactly once (no redefinition), integrated compiles clean.

**Note.** `%` values ride on the DL-121 2585/1700 mapping; `TARGET_PCT` is an equilibrated outcome of metered volume, not a live pump cutoff (DL-125).

**Files.** `firmware/integrated/src/config.h`.

---

<a id="dl-145"></a>
### DL-145 — P1-8 port step 3: build identity into integrated

**Date:** 2026-08-19 · **Status:** Active — third step of the P1-8 unification.

**This step.** Port the DL-134 build-identity mechanism (which integrated lacked entirely) so the unified firmware can self-report its commit:
- `platformio.ini`: inject `FW_GIT_SHA` (short hash, `-dirty` if uncommitted) via the `%`-free `!echo` build flag — the corrected idiom from the DL-134 fixup (a `date +%…` breaks PlatformIO's config parser; SHA only).
- `net_mqtt.cpp`: `#ifndef FW_GIT_SHA` fallback, and a `"build":"<sha>"` field in the retained `mqtt_publish_status` payload — matching the harness so the hub / `plantctl` can confirm which firmware is live.

**Scope decision.** The other hub-expected fields (`session_ml`, `dose_count`, and full `plant/state/wrover` reconciliation) are **deferred to the FSM-port step**, because those values are produced by the harness's volume-dosing FSM, which hasn't been ported — publishing placeholder zeros now would be misleading and rewired anyway. Integrated already handles the `plant/cmd/maintenance` command (DL-089), so no command-path work is needed here.

**Verification.** Only the ini *comment* contains `%` (harmless); the `build_flags` value is `%`-free. `net_mqtt.cpp` brace-balanced. Compiles clean; the `!echo` SHA injection is the same one validated live on this shell in DL-134.

**Files.** `firmware/integrated/platformio.ini`, `firmware/integrated/src/net_mqtt.cpp`.

---

<a id="dl-146"></a>
### DL-146 — P1-8 port step 5a: FSM structure (states, names, LEDs)

**Date:** 2026-08-19 · **Status:** Active — first sub-step of the FSM port (step 5 of P1-8).

**The FSM port, and why it's sub-divided.** Replacing integrated's old top-water *pulse* FSM with the harness's hardened *plateau-gated volume-dosing* FSM (DL-142 + P0-1..P0-5) is the highest-stakes change in P1-8 — it is the pump path. It's split into compilable sub-steps so no single commit is a giant pump-path diff: **5a** structure (this) · 5b safety-first chain · 5c dosing/settle/plateau/supplement core · 5d P0-1 NVS recovery + P0-2 pump ceiling + P0-3 freshness · 5e state payload (`session_ml`/`dose_count`/`maintenance`). Infrastructure kept from integrated's FSM: the `fsm_begin`/`fsm_tick`/`fsm_request_maintenance` interface, `Button` debounce, LED driver, and NVS maintenance persistence (cleaner than the harness's). Reconciliation decisions signed off: keep integrated pin names (STOP/ACK/MANUAL ↔ harness ABORT/ACK/DOSE; MANUAL long-press = maintenance toggle, short-press = manual dose); adopt the harness **boot-default-ON maintenance** (DL-128) so a flash never auto-waters.

**This sub-step (5a).** Added `ST_DOSING`, `ST_SETTLE`, `ST_GRACE`, `ST_RECOVERY_HOLD`, `ST_SENSOR_FAULT` to the enum, `state_name` (strings match the harness/dashboard vocabulary, DL-133), and `drive_leds` (dosing=green blink, settle=green, grace=yellow blink, recovery_hold=red, sensor_fault=red+yellow). **Behavior-neutral:** the new states are defined but unreached — verified they appear only in the enum/name/LED declarations, not in any tick logic. The old pulse FSM (ST_WATERING/MANUAL/DAILY_LIMIT/WATERING_FAULT) still runs unchanged and its states are retained until 5c/5d swap the logic. Both switches cover all enum values (no -Wswitch gaps); compiles clean.

**Safety.** No runtime change — the board still runs the harness in production regardless; this only builds up the integrated firmware in the repo. Nothing waters until integrated is flashed, boots into maintenance, is bench-tested to a bottle, and is explicitly armed.

**Files.** `firmware/integrated/src/fsm.cpp`.

---

<a id="dl-147"></a>
### DL-147 — P1-8 port step 5b: the FSM watering brain

**Date:** 2026-08-19 · **Status:** Active — the core of the FSM port. **Awaiting bench flash-test.**

**What changed.** Integrated's old top-water *pulse* FSM is gone; in its place is the harness's hardened *plateau-gated volume-dosing* FSM. Removed: `run_pulse`, `enter_watering`, the effectiveness watchdog, and states `ST_WATERING`/`ST_MANUAL`/`ST_DAILY_LIMIT`/`ST_WATERING_FAULT`. Added the full DL-142 loop — `ST_MONITOR → ST_DOSING → ST_SETTLE →` (plateau) `→ evaluate →` supplement or `ST_GRACE` or done — with the audit fail-safes:
- **P0-1** reboot-safe transaction: session state mirrored to NVS on every transition; boot into `ST_RECOVERY_HOLD` (pump off, wait for ACK) if a dose was interrupted mid-flight, so a reset never blind re-doses.
- **P0-2** independent hard pump ceiling (`MAX_PUMP_ON_MS`) checked at the very top of `fsm_tick`, before anything else — a pure backstop that can only turn the pump off.
- **P0-3** soil freshness: `last_valid_soil_ms`; a stale probe blocks starts and cuts an active dose into `ST_SENSOR_FAULT`.
- **P0-5** leak-disconnect: consumes the `LeakReading.disconnected` flag (DL-143) — a disconnected sensor latches `ST_LEAK_FAULT` like a real leak, clears on ACK only when dry **and** connected.
- **DL-128** maintenance boot-default-ON: a flash/reboot never auto-waters; arm via MQTT (`plant/cmd/maintenance off`) or the MANUAL long-press toggle. Manual doses (MANUAL short-press) allowed even in maintenance, but never on a stale probe.

**Architecture — re-expressed, not transplanted.** The harness was a monolith that read sensors in `loop()`. Integrated's contract has `main.cpp` read the sensors and pass them into `fsm_tick(soil, flt, leak)`. So the FSM was rewritten as a module that *receives* `SoilReading`/`FloatReading`/`LeakReading` and owns only the decision state, pump, NVS transaction, LEDs, buttons, and the state publish — no direct sensor/WiFi/telemetry (main.cpp keeps those). Pump-on time is tracked inside the FSM (`pump_on_since_ms`) since integrated's `pump.h` doesn't expose it. Buttons map STOP↔abort, ACK↔ack, MANUAL↔dose (short = manual dose, long = maintenance toggle). The `fsm.h` interface is unchanged, so `main.cpp`/`oled.cpp` need no edits.

**Also.** Added `ABSORB_RISE_PCT = 7.0` to `config.h` (the absorb/stall threshold `evaluate()` needs — missed in the DL-144 constant batch). The legacy raw-threshold constants (`SOIL_THRESHOLD_*`, `WATER_PULSE_MS`, `WATER_WATCHDOG_PULSES`, `WATER_RESPONSE_MARGIN`, `DAILY_WINDOW_MS`) are now unused except `MAX_DAILY_PUMP_ML`, still read by the OLED daily-limit display — so retiring them is a **separate follow-up cleanup** (touches the OLED signature), kept out of this commit to stay focused and compilable.

**Verification.** Brace/paren balanced; every referenced config constant and every pump/buzzer/mqtt call and every soil/leak/float field confirmed to exist in integrated's headers; no leftover harness-isms (no `soil_read`/`analogRead`/`publish_soil`/`WIFI_*`). Not compile-tested in authoring (no toolchain). **This is the pump-path core — it must be flash-tested at the bench (boot-safe maintenance, dose-to-a-bottle, plateau, supplement, all faults) BEFORE it is ever the production firmware.** Nothing waters until integrated is flashed, boots into maintenance, is bench-tested to a bottle, and is explicitly armed.

**Files.** `firmware/integrated/src/fsm.cpp` (full rewrite), `firmware/integrated/src/config.h` (+`ABSORB_RISE_PCT`).

---

<a id="dl-148"></a>
### DL-148 — P1-8 port step 6: state payload (watering fields)

**Date:** 2026-08-19 · **Status:** Active — sixth step of the P1-8 unification.

**This step.** Integrated's `mqtt_publish_state` previously sent only `state`/`pump`/`daily_pump_ms`. Widened it to the harness's field set so the ported FSM's session data reaches the hub: `session_ml`, `dose_count`, `moist_pct`, `maintenance`, `reason`. The FSM's `publish_state_now()` now passes its real module statics (moisture as `-1` when the EMA is still NaN, matching the harness convention). This closes the reconciliation deferred in DL-145.

**Zero hub changes.** The listener, dashboard, and `plantctl` already parse exactly these field names (built for the harness, DL-133/135), so integrated matching the harness payload shape means the hub needs no edits — the dashboard's watering page and plantctl's session readout will work against the unified firmware unchanged. (One stale hub comment — `listener.py` calls `maintenance` "harness only … absent for integrated" — is now untrue and can be cleaned up in a later hub commit; purely cosmetic.)

**Verification.** Signature/definition/call-site all consistent (only the new 7-arg form exists); `daily_pump_ms` retained for the OLED accessor; brace/paren balanced. Compiles clean.

**Files.** `firmware/integrated/src/net_mqtt.h`, `firmware/integrated/src/net_mqtt.cpp`, `firmware/integrated/src/fsm.cpp`.

---

<a id="dl-149"></a>
### DL-149 — P1-8 port step 7: bench flash-test PASSED

**Date:** 2026-08-19 · **Status:** Active — live validation of the ported FSM (DL-147/148).

**Setup.** Flashed the unified integrated firmware to the WROVER; pump outlet tube into an **empty bottle** (never the plant); reservoir filled, all three sensors (soil/float/leak) live, the DL-140 100 kΩ leak pull-up in place. Serial monitor + phone (ntfy) observed.

**Results — all passed:**
- **Safe boot.** Banner + `[MAINT] boot default: maintenance ON`. Critically, soil read **19.9 % (raw 2409) — below the 20 % trigger — and the pump stayed OFF**: boot-default-ON maintenance (DL-128) correctly blocked auto-watering. This is the key safety property, validated live.
- **Environmental sensors restored.** `BME280 23.1 C / 49.4 %RH / 1006 hPa @0x77`, `BH1750 5.0 lux`. The I²C sensors the bottom-water harness could not read are back — the central payoff of P1-8; the harness-lux false-alarm workarounds (DL-137/139) are now moot.
- **Manual dose.** MANUAL short-press → `dosing`, `[PUMP] ON` into the bottle (allowed in maintenance for controlled tests).
- **STOP / abort.** → pump off, latched `stopped`.
- **ACK / clear.** → back to `monitor` (session counters reset).
- **P0-5 leak-disconnect.** Pulled the leak signal off GPIO39 → after debounce, `leak_fault` with reason **"leak sensor disconnected"**, buzzer beeped, **phone push received** (firmware → MQTT → listener → alerter → ntfy chain end-to-end). ACK **refused** while still disconnected; reconnecting (dry) then ACK **cleared** to monitor — the exact DL-140 fail-safe behavior.

**Not hand-tested.** Soil-stale (P0-3): the probe was left undisturbed to avoid disturbing the settled soil; it shares the same debounce/latch/ACK machinery exercised by the leak path, so confidence transfers. P0-1 reboot recovery and P0-2 pump ceiling were verified in the harness (DL-127/129) and ported unchanged; not re-exercised here.

**Outcome.** The ported watering brain works on real hardware. DL-147's "awaiting bench flash-test" is now satisfied. Remaining before the harness is retired: minor legacy-constant/OLED cleanup, then integrated becomes the production firmware.

**Files.** None (validation entry).

---

<a id="dl-150"></a>
### DL-150 — P1-8 port step 8: dead-constant cleanup

**Date:** 2026-08-19 · **Status:** Active — tidy-up after the FSM port.

**This step.** With the old top-water pulse FSM replaced (DL-147), seven of its constants were dead (defined in `config.h`, referenced nowhere): `SOIL_THRESHOLD_TRIGGER`, `SOIL_THRESHOLD_STOP`, `WATER_PULSE_MS`, `WATER_SETTLE_MS`, `WATER_WATCHDOG_PULSES`, `WATER_RESPONSE_MARGIN`, `DAILY_WINDOW_MS`. Removed them and their stale DL-114 "legacy/stale threshold" warning comment; fixed the DL-142 block comment that referenced them. Verified zero remaining references in `src/`.

**Deliberately kept.** `MAX_DAILY_PUMP_ML` — still passed by `main.cpp` into `oled_render` for the OLED's daily pump-budget row. The new dosing FSM has no daily-limit concept, so that row now shows a cosmetically-stale `0 / N`. Refreshing it (e.g. to show `session_ml`/`dose_count` instead) means an `oled_render` signature change across three files — a small display-design task kept **separate** (Option B, deferred) rather than bundled into this constant sweep. `LED_BLINK_MS` also kept (still used by the FSM tick).

**Files.** `firmware/integrated/src/config.h`.

---

<a id="dl-151"></a>
### DL-151 — P1-8 COMPLETE: system armed, autonomous watering live

**Date:** 2026-08-19 · **Status:** Active — the milestone.

**What happened.** With the ported firmware flash-validated (DL-149) and tidied (DL-150), the tube was moved from the flash-test bottle back to the plant tray, the reservoir filled, sensors confirmed connected, and the system armed with `plant/cmd/maintenance off` (`[MAINT] armed (auto-watering enabled)`). The first autonomous cycle ran as designed — trigger below 20% → dose → settle — watering the real plant unattended per the DL-142 strategy.

**Significance.** The integrated firmware is now the production firmware and the two-firmware split is resolved. One firmware reads every sensor (BME280 temp/RH/pressure + BH1750 lux restored — the harness could read none of these), runs the hardened plateau-gated volume-dosing loop, and enforces all audit P0 fail-safes (P0-1 reboot-safe transaction, P0-2 pump ceiling, P0-3 soil freshness, P0-5 leak-disconnect). The harness-lux false-alarm workarounds (DL-137/139) are now moot. **Closed-loop autonomous watering is achieved** — the core goal of the testbed.

**Baseline note.** This first cycle establishes the true draw-down baseline; the prior ~17 % reading was contaminated by a stray test dose during DL-129 stop-testing, so the 40 %→20 % descent tracked from here is the first clean water-use dataset for the plant.

**Follow-ups (none blocking).** Deprecate the old harness in its README; optional OLED daily-row refresh (DL-150); then the project's next arc — the vision/greenness phase, P2 hardening (CI/tests first), and the predictive-dosing model built on the accumulating draw-down data.

**Files.** None (milestone/validation entry).

---

<a id="dl-152"></a>
### DL-152 — P2-13 step 1: host-test harness + first module (retention)

**Date:** 2026-08-19 · **Status:** Active — first step of P2-13 (CI / automated tests).

**Why.** Everything to date has been verified by hand (firmware on-device, hub by inspection). For a portfolio testbed, automated host-tests are the highest-value maturity add: they catch regressions in the Python/SQL logic on every change without hardware. Scope A (agreed): seed the harness with a focused, high-value first module, then add the CI runner, then grow coverage incrementally — one module per commit.

**This step.** pytest scaffolding at the repo root:
- `pytest.ini` — `testpaths = tests`, quiet output.
- `tests/conftest.py` — puts the numbered hub dirs (not Python packages) on `sys.path` so tests can import the real modules; documents that tests use synthetic state only.
- `tests/test_retention.py` — 9 tests for `hub/10-maintenance/retention.py`: `prune()` (removes only rows older than the cutoff, keeps recent, empty-table no-op, strict-`<` boundary, multi-batch looping with a monkeypatched small `BATCH`) and `prune_images()` (mtime pruning, ignores non-JPG, disabled at days=0, missing-dir safe). All run against in-memory SQLite / tmp dirs — no plant.db, Pi, or hardware.

**Quality check.** Beyond 9/9 green, a mutation check (temporarily breaking `prune`'s `WHERE ts < ?` to delete everything) correctly failed 3 tests, confirming the tests actually constrain behavior rather than passing vacuously.

**Run locally.** `pip install pytest` then `pytest` from the repo root.

**Files.** `pytest.ini`, `tests/conftest.py`, `tests/test_retention.py`. (No hub code changed — tests import it unmodified.)

---

<a id="dl-153"></a>
### DL-153 — P2-13 step 2: CI runner (GitHub Actions)

**Date:** 2026-08-19 · **Status:** Active — second step of P2-13.

**This step.** `.github/workflows/tests.yml` runs the host-test suite automatically: on every push and PR to `main`, it checks out the repo, sets up Python 3.12, installs pytest, and runs `pytest`. This turns the DL-152 tests from "run them by hand" into continuous verification — a regression in the hub's Python/SQL logic now fails CI visibly on GitHub rather than reaching the Pi unnoticed. (Firmware is still validated on-device separately; CI covers the host code.)

**Dependency scope.** The currently-tested module (`retention.py`) is standard-library only, so CI installs just pytest — fast and honest about what's covered. When coverage grows to modules with third-party imports (streamlit dashboard, paho-mqtt listener), a `requirements-dev.txt` will be added and installed here.

**Validation.** Workflow YAML parses; the exact CI command (`pytest` from the repo root) is 9/9 green locally. The first push will show the run under the repo's Actions tab and a status check on the commit.

**Files.** `.github/workflows/tests.yml`.

---

<a id="dl-154"></a>
### DL-154 — Dose-size tune + first-cycle calibration data

**Date:** 2026-08-20 · **Status:** Active.

**The data.** The first autonomous cycle (DL-151) produced a clean draw-down curve (30h sparse query + dashboard):
- **Baseline** ~17–20% flat for a day (the contaminated-but-stable start).
- **Auto-trigger** fired ~03:00 Aug 20 when soil crossed below 20% — the FSM starting a cycle unattended, as designed.
- **Climb** ~03:30→~15:00: a smooth ~12-hour rise, 20% → 40% (+3h) → 50% (+8h) → 66% (+12h).
- **Plateau** ~16:00 onward: flat at **~66–70%**, settled (last 6h barely move).

**Key finding.** A 150 mL dose equilibrates **slowly (~12h) to ~70%** — well past the 40% target. Two consequences: (1) 150 mL overshoots, so the first dose should be smaller; (2) the settle is far slower than the dose, so at the +3h `SETTLE_MIN_MS` mark the probe read only ~40% and was *still climbing* — a fixed "wait then check" would misread it, which is exactly why supplements are gated on **plateau detection**, not elapsed time. The curve validates the DL-142 design.

**Change.** `DOSE1_ML` 150 → 100, `SUPPLEMENT_ML` 100 → 50 (finer approach to 40%). `MAX_DOSE_ML` stays 150 (independent tray-overflow ceiling). Constants remain coherent: both doses ≤ MAX_DOSE; `SESSION_CAP_ML` 600 > DOSE1 keeps supplements enabled.

**Honest caveats.** This is **one** cycle; the mL→% relationship will shift as the plant grows and transpires more, so 100 mL is a reasoned adjustment, not a final calibration. The value of the accumulating 70%→20% descents is as the dataset for a future consumption model (start with regression / curve-fit against temp + plant age; "ML" only once many varied cycles exist). Requires a **live reflash + re-arm**; logged data on the Pi is unaffected by the reflash (only a ~10 s reading gap while the ESP32 reboots).

**Files.** `firmware/integrated/src/config.h`.

---

<a id="dl-155"></a>
### DL-155 — P2-13 step 3: alerter host-tests

**Date:** 2026-08-20 · **Status:** Active — third step of P2-13 (host-tests).

**This step.** A second test module (`tests/test_alerter.py`, 15 tests) for `hub/04-listener/alerter.py`'s DB-query helpers — chosen because they encode the board-liveness and reboot-classification logic that had real bugs (DL-137/138/139), so regression coverage here is high-value:
- `_soil_age_s` — the DL-139 board-liveness signal (None when empty, small for recent, large for old, requires soil device + `soil_raw` sensor, and a direct check reproducing the "board_alive = soil fresh" gate).
- `_latest_lux` / `_soil_pct` — latest value + age, most-recent-wins.
- `_reboots_24h` / `_dev_reboots_24h` — the DL-138 split: armed reboots (`status='reboot'`) counted, maintenance/dev flashes (`reboot_maint`) excluded from the alerting count and vice-versa; 24h window respected.
- `_presence` — latest status, "unknown" when empty.

**Host-clean.** `alerter.py` imports with stdlib only (urllib, not requests/paho; env reads have defaults), so it needs no dependencies in CI. Added `hub/04-listener` to `conftest.py`'s path.

**Teeth.** Mutation check: making `_reboots_24h` also count `reboot_maint` (i.e. reintroducing the DL-138 reboot-fatigue bug) correctly fails `test_reboots_24h_counts_only_armed`.

**Suite.** 24/24 green (9 retention + 15 alerter). No hub code changed.

**Files.** `tests/test_alerter.py`, `tests/conftest.py`.

---

<a id="dl-156"></a>
### DL-156 — P2-13 step 4: Direction A complete (photoperiod + plantctl)

**Date:** 2026-08-20 · **Status:** Active — completes the stdlib-only ("Direction A") host-test coverage.

**This step.** Test modules for the last two stdlib-only hub modules with meaningful pure logic:
- `test_photoperiod.py` (14) — `desired_on(hour)`: the normal daytime window (inclusive ON / exclusive OFF), the **overnight-wrap** branch (ON > OFF, spanning midnight — the subtle case), and full-day hour-set checks for both. Window patched per-test so it doesn't depend on the deployed 07:00–19:00 schedule.
- `test_plantctl.py` (14) — `_soil_pct` (raw→% on the DL-121 2585/1700 anchors, incl. clamping past 0/100), `_age_s` (both stored ts formats + unparseable/empty), `_fmt_age` (the s/m/h/d bucket boundaries at 90 s, 5400 s, 172800 s).

**Teeth.** Mutation-checked: flipping `desired_on`'s overnight `or`→`and` fails 5 tests; removing `_soil_pct`'s clamp fails 2.

**Coverage state.** Suite now **52/52** across retention, alerter, photoperiod, plantctl. This is the complete stdlib-only hub logic — the "easy, no-dependency" Direction A. `shelly_monitor` was skipped (its functions are poll/record I/O, no pure logic worth isolating). Two frontiers remain, both bigger: (a) modules needing third-party deps in CI (listener→paho, dashboard→streamlit/pandas); (b) **Direction B — firmware decision-logic tests**, the higher-value gap, which needs the FSM's pure logic refactored to be host-testable.

**Files.** `tests/test_photoperiod.py`, `tests/test_plantctl.py`, `tests/conftest.py`.

---

<a id="dl-157"></a>
### DL-157 — P1-8 housekeeping: harness deprecation + stale listener comments

**Date:** 2026-08-20 · **Status:** Active — closes two loose ends from the port.

**Two doc-level fixes:**
1. **Harness deprecation banner.** `firmware/bottom-water-calibration/README.md` gets a "SUPERSEDED (DL-147–151)" notice at the top: its plateau-gated dosing loop graduated into the production `firmware/integrated/` build, which additionally reads I²C (BME280 + BH1750). Integrated was flash-validated (DL-149) and armed (DL-151), so it is what the board runs. The harness stays for history / isolated bench calibration, with a **do-not-flash-to-production** warning (it reads no lux/temp, which would re-trigger the DL-137/139 workarounds).
2. **Stale listener comments.** `hub/04-listener/listener.py` described `maintenance`/`session_ml` as "harness only … absent for integrated" — untrue since DL-148 gave integrated the same state payload. Comments corrected to note both firmwares report them.

**Verification.** Doc/comment-only, no logic change; `listener.py` compiles, host-test suite 52/52.

**Files.** `firmware/bottom-water-calibration/README.md`, `hub/04-listener/listener.py`.

---

<a id="dl-158"></a>
### DL-158 — OLED daily-row refresh (last P1-8 small bit)

**Date:** 2026-08-20 · **Status:** Active — closes the OLED loose end left by DL-150.

**Problem.** After the FSM port (DL-147) removed the daily-limit model, the OLED's row 6 still rendered `Daily: <daily_pump_ms/1000>/<cap_ms/1000>s` — which showed a meaningless `0/200s` since `fsm_daily_pump_ms()` always returned 0 and `cap_ms` derived from the retired `MAX_DAILY_PUMP_ML`.

**Change.** Row 6 now shows the live watering session: `Session: <ml>mL/<n>d` (delivered volume + dose count of the current/last cycle). Coordinated across five files:
- `fsm.cpp`/`fsm.h`: added `fsm_session_ml()` and `fsm_dose_count()`, retired the dead `fsm_daily_pump_ms()` and its unused `daily_pump_ms` static.
- `oled.h`/`oled.cpp`: `oled_render` now takes `int session_ml, int dose_count` instead of the two daily/cap args; row 6 rewritten.
- `main.cpp`: call site passes `fsm_session_ml()`, `fsm_dose_count()`.
- `config.h`: removed `MAX_DAILY_PUMP_ML` — now fully unreferenced, completing the constant cleanup DL-150 had to defer because the OLED still used it.

**Verification.** `oled_render` signature matches across header/impl/call-site; FSM accessor decls match defs; no dangling `daily_pump_ms`/`cap_ms`/`MAX_DAILY_PUMP_ML` anywhere; braces balanced. Needs a **reflash** to change the display; behavior otherwise unchanged.

**Files.** `firmware/integrated/src/{fsm.cpp,fsm.h,oled.cpp,oled.h,main.cpp,config.h}`.

---

<a id="dl-159"></a>
### DL-159 — P2-13 Direction B step 1: extract pure watering logic

**Date:** 2026-08-20 · **Status:** Active — first of three steps giving the pump-path decision logic host-tests.

**Motivation.** CI covers the hub Python (52 tests), but the firmware's *watering decision logic* — the thing that could actually mis-dose — has no automated tests; its only net is manual bench validation (DL-149). Direction B closes that by separating the decision *policy* (pure, testable) from the *mechanism* (timers, pump, NVS, MQTT — hardware-bound).

**This step.** New `firmware/integrated/src/water_logic.h` holds the DL-142 decisions as free functions of plain values — no Arduino types, no globals, no side effects, only `<math.h>`:
- `is_soil_stale(has_reading, age_ms, stale_ms)` — P0-3 freshness.
- `should_trigger(moist, maintenance, soil_stale, trigger_pct)` — MONITOR auto-start.
- `target_reached(moist, target_pct)`.
- `is_plateau(cur, ref, elapsed_ms, window_ms, slope_pct)` — SETTLE plateau.
- `clamp_dose(requested, session_ml, max_dose, session_cap)` — begin_dose budget clamp (returns 0 when none may flow).
- `evaluate_decision(...) -> Decision{DONE,SUPPLEMENT,STOP_CAPPED,GRACE,STOP_FAILED}` — the post-settle outcome, mirroring `evaluate()`.

**Behavior-neutral.** Purely additive — no `.cpp` includes it yet, so the firmware is byte-identical and still compiles. Proven host-compilable/runnable with `g++ -std=c++11 -Wall -Wextra` (Arduino-free), which is the whole point: this logic can now be unit-tested off-target.

**Next.** Step 2: refactor `fsm.cpp` to *call* these (identical behavior — a "relocate the math" change — then reflash + spot-check). Step 3: a host C++ test harness for `water_logic.h`, wired into CI alongside pytest.

**Files.** `firmware/integrated/src/water_logic.h`.

---

<a id="dl-160"></a>
### DL-160 — P2-13 Direction B step 2: host C++ tests for watering logic + CI

**Date:** 2026-08-20 · **Status:** Active — the pump-path decision logic now has automated coverage.

**This step.** `tests/firmware/test_water_logic.cpp` — 31 assertions over every function in `water_logic.h`, written in plain C++ with a tiny `CHECK` macro (no gtest, so CI needs only g++):
- `is_soil_stale` — no-reading, in-window, at-boundary, past-window.
- `should_trigger` — armed+fresh+dry yes, at-boundary yes, above no, maintenance no, stale no.
- `target_reached` — inclusive boundary.
- `is_plateau` — window-not-elapsed, flat-within-slope, still-climbing, at-slope-bound, downward drift.
- `clamp_dose` — normal, over-cap, near-budget, cap-reached (0), over-both (min wins), non-positive, never-negative.
- `evaluate_decision` — DONE / SUPPLEMENT / STOP_CAPPED / GRACE / STOP_FAILED + target-precedence + absorb boundary.

**CI.** New `firmware-logic` job in `.github/workflows/tests.yml` compiles and runs it (`g++ -std=c++11 -Wall -Wextra`), alongside the existing `pytest` job — two independent status checks. The test binary returns non-zero on any failure, failing the job.

**Teeth.** Mutation check: flipping `should_trigger`'s `<=`→`<` fails the boundary assertion and exits 1.

**Coverage.** 31 C++ checks + 52 Python tests. The firmware's watering *decision* math is now covered by CI — the highest-value gap identified for Direction B. (The remaining hardware-bound parts — timers, pump GPIO, NVS, MQTT — stay covered by on-device flash-tests.)

**Next.** Step 3/3: refactor `fsm.cpp` to call `water_logic::` instead of inlining the math (behavior-identical relocate), then reflash + bench spot-check — so the tested functions are the ones actually running.

**Files.** `tests/firmware/test_water_logic.cpp`, `.github/workflows/tests.yml`.

---

<a id="dl-161"></a>
### DL-161 — P2-13 Direction B step 3: wire fsm.cpp to the tested logic

**Date:** 2026-08-20 · **Status:** Active — closes Direction B. **Validated on hardware 2026-08-20** (reflashed; OLED "Session:" row confirmed; re-armed to `monitor` with no spurious dose at ~70%).

**This step.** `fsm.cpp` now `#include`s `water_logic.h` and calls its functions everywhere it previously inlined the decision math — 12 call sites across `begin_dose` (`clamp_dose`), `evaluate` (`evaluate_decision`), the freshness computation (`is_soil_stale`), the MONITOR trigger (`should_trigger`), the SETTLE/GRACE target checks (`target_reached`), and the SETTLE plateau (`is_plateau`). Verified no inline decision math remains.

**Why it matters.** After DL-159/160 the logic was *extracted and tested*, but `fsm.cpp` still ran its own parallel inline copies — so the tests and the firmware could silently drift. This step makes the firmware **call** the tested functions, so the code under test is the code that runs.

**Behavior-identical.** Each replacement was checked for exact equivalence:
- `begin_dose` — `clamp_dose` returns 0 for both "budget exhausted" and "non-positive request"; the wrapper reproduces the original's split (capped→STOPPED only when `session_ml >= SESSION_CAP_ML`, else silent return).
- plateau — `is_plateau` folds the window+slope test; the "window elapsed but not flat → re-arm reference" branch is preserved as an explicit `else if`.
- freshness — `(unsigned long)(now - last_valid_soil_ms)` keeps the 32-bit rollover-safe arithmetic (DL-131) on-target.
- `evaluate` — the `Decision` enum maps 1:1 to the original if/else arms.

**Verification.** Brace/paren balanced; `water_logic.h` untouched so its C++ tests stay 31/31 green; `isnan` still resolves (math.h via the header). Not compile-tested in authoring — `pio run` on the Mac. **This is the pump path**, so: compile, reflash, re-arm, and spot-check that watering still triggers/doses/plateaus/evaluates as before.

**Files.** `firmware/integrated/src/fsm.cpp`.

---

<a id="dl-162"></a>
### DL-162 — Dashboard maintenance toggle fixed for the integrated firmware

**Date:** 2026-08-20 · **Status:** Active.

**Context.** Wanting to arm/disarm from the dashboard rather than the CLI. The controls page already had a maintenance toggle (DL-095), but it was written for the harness era: it decided "in maintenance?" from `latest_fsm_state()["state"] == "maintenance"`. Under the integrated firmware that's wrong — maintenance is a **flag**, and the FSM reports state `monitor` (not `"maintenance"`) while the flag is on, so the button would show the wrong label and toggle the wrong way.

**Fix.** Drive the button from `latest_maintenance()` — the authoritative `maintenance` metric that integrated now publishes (DL-148) and the listener records. The control now shows an explicit indicator (🌱 Armed / 🛠️ In maintenance), toggles in the correct direction, and guards the not-yet-reported (`None`) and fault-state cases. Also corrected `latest_maintenance()`'s docstring, which wrongly said the integrated firmware doesn't publish the flag.

**Mechanism (unchanged).** The button calls `send_maintenance_cmd("off"|"on")` → publishes to `plant/cmd/maintenance`, the same topic the CLI re-arm and the MANUAL long-press use; the firmware already handles it (DL-089 + port).

**Verification.** `dash_common.py` and `controls.py` py_compile. Deploys on the next dashboard restart. (Note: `controls.py` also carries the older "Start session / Abort" dose buttons on `plant/cmd/dose`, which the integrated firmware does not subscribe to — DL-145 deferred `cmd/dose`; those remain no-ops under integrated and can be revisited with the dashboard renovation.)

**Files.** `hub/06-dashboard/dash_pages/controls.py`, `hub/06-dashboard/dash_common.py`.

---

<a id="dl-163"></a>
### DL-163 — Audit fix F1: stop_session() never set last_reason

**Date:** 2026-08-20 · **Status:** Active — first fix from the post-P1-8 bug audits. **Validated on hardware 2026-08-20** (reflashed in the F1/#2/#5 batch; live).

**The bug (confirmed at HEAD).** `stop_session(reason)` in `fsm.cpp` called `publish_state_now()` **without** first assigning `last_reason = reason`. Since `publish_state_now()` sends `last_reason`, every stop shipped the *stale* previous value (normally `""` from `start_session()`), and the `reason` argument reached only the serial log. `finish_done()` twelve lines above does it correctly (`last_reason = "target reached"` before publish) — `stop_session` was the one exit path that forgot.

**Impact.** The three watering-failure outcomes routed through `stop_session` — `"capped: target not reached"`, `"failed: not absorbing"` (grace-exhausted, two call sites), `"reservoir empty"` — are all real keys in the alerter's `_WATERING_ALERTS` (each a high-priority push). Because the reason never got published, all three **halted the pump silently, with no phone notification**. A session that stalls, hits the 600 mL cap, or finds the reservoir empty mid-dose would stop and say nothing.

**Fix.** One line: `last_reason = reason;` before `publish_state_now()`. Behavior otherwise unchanged.

**Provenance.** Introduced in the DL-147 FSM port; missed by the incremental review and by DL-149's bench test (which exercised leak/abort/manual, not the absorb-stall / cap / mid-dose-reservoir paths). Caught by the post-P1-8 audits (Claude Code F1; corroborated by the general "reason path is inert" comments both audits flagged).

**Verification.** Brace-balanced; `water_logic.h` untouched so its 31 C++ tests still pass. **Pump path → compile, reflash, and confirm each stop outcome now publishes its reason** (and thus fires its alert). A hub-side table-driven test asserting every alert key matches a firmware reason string (audit F15) is the durable guard and is queued.

**Files.** `firmware/integrated/src/fsm.cpp`.

---

<a id="dl-164"></a>
### DL-164 — Audit fix #2: hard-ceiling cutoff lost dose accounting + persistence

**Date:** 2026-08-20 · **Status:** Active — second audit fix (ChatGPT #2). **Batched reflash with DL-163/166.**

**The bug (confirmed at HEAD).** The P0-2 pump ceiling runs at the top of `fsm_tick` and sets `state = ST_STOPPED`. But `prev_state` was assigned *after* it, mid-tick — so when the ceiling fired it captured the already-changed `ST_STOPPED`, not the `ST_DOSING` the tick entered in. Two end-of-tick checks then misfire:
- **Accounting** `if (prev_state == ST_DOSING && state != ST_DOSING) session_ml += dose_delivered_ml();` — false, so up to ~165 s of delivered water is **never added to `session_ml`**.
- **Persist/publish** `if (state != prev_state) { nvs_save_txn(...); publish_state_now(); }` — false (both `ST_STOPPED`), so the STOPPED transition is **neither persisted nor published**. NVS keeps `dosing=true`; on the next reboot P0-1 recovery wrongly thinks a dose was interrupted, and the dashboard never hears about the cutoff.

So the ceiling correctly stopped the pump but corrupted the session total and the persisted/published state — the accounting/persistence "escape" the audit named.

**Fix.** Move `prev_state = state;` to the **first line of `fsm_tick`**, before the ceiling can mutate `state`; removed the now-redundant mid-tick assignment. Verified there are no reads of `prev_state` between the old and new assignment points, so the only behavior that changes is the ceiling-fires case (the bug); every other path is identical.

**Provenance / risk.** Introduced in the DL-147 port. Fix is structural but tiny; it cannot start the pump (only affects bookkeeping/persistence timing). `water_logic.h` untouched → 31 C++ tests still green.

**Verification.** Compile + reflash (batched). Ideally fault-inject the ceiling on the bench (force a dose past `MAX_PUMP_ON_MS`) and confirm: pump off, `session_ml` includes the delivered volume, state publishes `stopped` with reason `pump max-runtime exceeded`, and NVS no longer shows `dosing=true`. Alert coverage for that reason string is handled in DL-166 (audit F2).

**Files.** `firmware/integrated/src/fsm.cpp`.

---

<a id="dl-165"></a>
### DL-165 — Audit fix #5: ACK no longer bypasses the settle/plateau gate

**Date:** 2026-08-20 · **Status:** Active — third audit firmware fix (ChatGPT #5). **Batched reflash with DL-163/164.**

**The issue.** In `ST_SETTLE`, `btn_ack.pressed_edge` called `evaluate()` immediately — skipping both `SETTLE_MIN_MS` (3h) and the plateau confirmation. If the early EMA rise was ≥ `ABSORB_RISE_PCT` (7%) while moisture was still < `TARGET_PCT` (40%), `evaluate_decision` returns `SUPPLEMENT`, so **a single button press could add another dose before the probe had caught up** — defeating the core safety rationale of bottom watering (wait for the soil to equilibrate before adding more). ACK in `ST_GRACE` likewise force-ended the recovery wait. This was a deliberate *bench-calibration accelerator* in the deprecated harness, ported into production verbatim.

**Decision (Option A).** Production ACK should only clear latched faults. Removed the force-advance branch from both `ST_SETTLE` and `ST_GRACE`: settle now always progresses via target-reached / min-time → plateau, and grace runs its full `GRACE_MS` (90 min) timeout. Considered and rejected Option B (gate the accelerator behind maintenance mode) — the accelerator isn't needed now the system runs autonomously, and removal is simpler and safer.

**Untouched.** ACK's four legitimate fault-clears remain exactly as before: `ST_LEAK_FAULT` (clears when dry+connected), `ST_SENSOR_FAULT` (clears when fresh), `ST_STOPPED` (clears + resets session), `ST_RECOVERY_HOLD` (→ stopped). Verified no remaining `btn_ack.pressed_edge` site calls `evaluate()`.

**Verification.** Brace-balanced; `water_logic.h` untouched → 31 C++ tests still green. Pump path → part of the batched reflash. Bench note: after this, you can no longer hurry a settle/grace with ACK — that's intended.

**Files.** `firmware/integrated/src/fsm.cpp`.

---

<a id="dl-166"></a>
### DL-166 — Audit fixes F3 + F6: dashboard fault-guard + plantctl trigger

**Date:** 2026-08-20 · **Status:** Active — hub-only audit fixes (no reflash). Same harness-vs-integrated stale-value class as DL-162.

**F3 — arm button offered during a latched fault.** `dash_common._FAULT_STATES` was the hardcoded harness-era set `{leak_fault, stopped, watering_fault}`. It missed the integrated firmware's two new fault states (`sensor_fault`, `recovery_hold`) and carried the dead `watering_fault`. `controls.py` uses `_FAULT_STATES` to suppress the arm toggle during a fault — so in `sensor_fault`/`recovery_hold` the dashboard offered "Resume watering (arm)" and would publish `maintenance off`. The firmware's safety chain still holds the pump and demands an ACK (so no pump starts), but it silently flips the arm flag — the opposite of the guard's purpose. Fixed by **deriving `_FAULT_STATES` from `STATE_DISPLAY`'s `"fault"` tier**, so it always matches the display's own classification and can't drift again.

**F6 — plantctl trigger mismatch.** `plantctl.TRIGGER_PCT` defaulted to 30 while the firmware triggers at 20 (`config.h`). plantctl warned "at/below 30% — would water" across the 20–30% band, which under DL-142 is the normal working range — crying wolf on the most operationally-loaded number it prints. Set default to 20 to match. (This is the third copy of the constant — firmware/alerter/plantctl; a shared source-of-truth remains the durable fix, deferred.)

**Verification.** Both files py_compile; the derived `_FAULT_STATES` confirmed to include `sensor_fault`+`recovery_hold` and exclude normal states. Deploy: scp both to the Pi, restart the dashboard; plantctl picks up the change on its next invocation.

**Files.** `hub/06-dashboard/dash_common.py`, `hub/12-plantctl/plantctl.py`.

---

<a id="dl-167"></a>
### DL-167 — Audit fixes F2 + F5: restore missing fault alerts, fix leak-disconnect copy

**Date:** 2026-08-20 · **Status:** Active — alerter-only audit fixes (no reflash).

**F2 — three fail-safes fired silently.** The alerter has two alert dictionaries: `FAULT_ALERTS` (keyed on FSM *state*, polled) and `_WATERING_ALERTS` (keyed on session *reason*, event-driven via `on_watering_state`). Three P0 fail-safes from the reliability sprint had no entry in either, so they latched the pump off with no push:
- `sensor_fault` (P0-3 soil-stale) — added to `FAULT_ALERTS`.
- `recovery_hold` (P0-1 reboot-mid-session) — added to `FAULT_ALERTS`.
- `"pump max-runtime exceeded"` (P0-2 hard ceiling, a reason on `stopped`) — added to `_WATERING_ALERTS`.
Also dropped the dead `watering_fault` key (no firmware emits it).

**F5 — disconnected leak sensor alerted as "water detected."** Both a real leak (`reason="leak"`) and a disconnected sensor (`reason="leak sensor disconnected"`) latch `ST_LEAK_FAULT`, so the state-keyed alert fired the same "Water detected" body — wrong for a disconnect (which needs "check the connector," not "mop the spill"). Because `reason` is **not persisted** to the DB (it only reaches the alerter through the event-driven `on_watering_state`), the fix works with that path: added a distinct `"leak sensor disconnected"` entry to `_WATERING_ALERTS` (wiring-issue copy), and made the reason-blind polled `FAULT_ALERTS["leak_fault"]` body neutral ("water detected **or** sensor disconnected — check sensor and tray") so it can't assert the wrong cause. The precise instruction now always arrives via the reason-aware path.

**Coverage now complete.** Every firmware fault state has an alert; every stop reason except the intentionally-silent user `abort` has one; leak vs. disconnect are distinguished.

**Verification.** `alerter.py` py_compiles; the 15 alerter host-tests still pass. A table-driven alert-key↔firmware-string contract test (audit F15) is the durable guard and is queued. Deploy: scp `alerter.py` to the Pi, `sudo systemctl restart plant-listener`.

**Files.** `hub/04-listener/alerter.py`.

---

<a id="dl-168"></a>
### DL-168 — Audit fix F4: remove the dead/lying dose buttons

**Date:** 2026-08-20 · **Status:** Active — dashboard-only audit fix (no reflash). Interim fix; real remote dose/abort is the planned Option 2 follow-up.

**The hazard.** The controls page had "Start session" and "Abort watering" buttons that called `send_dose_cmd("start"|"abort")`, publishing to `plant/cmd/dose`. The integrated production firmware **does not subscribe to that topic** (DL-145 deferred `cmd/dose`), so the publish succeeded, `send_dose_cmd` returned True, and the UI confirmed — "Abort" even reported *"the pump will stop and the session will end."* An operator trying to stop a runaway dose would trust a button that does nothing. A false safety affordance is worse than no button.

**Fix (interim).** Removed both buttons; replaced with an honest note: remote dose/abort isn't available yet; to pause watering remotely use the maintenance toggle (which works), and to force a dose use the MANUAL button at the plant. Dropped the now-unused `send_dose_cmd` import; the helper stays in `dash_common.py` for the real implementation.

**Follow-up (Option 2, planned).** Actually implement remote dose/abort: subscribe the integrated firmware to `plant/cmd/dose` (`start` → manual session, `abort` → stop like the STOP button), then restore truthful dashboard buttons. That's a firmware feature (FSM + reflash + bench test of remote start *and* abort), tracked separately.

**Verification.** `controls.py` py_compiles; no `send_dose_cmd` call or "pump will stop" copy remains. Deploy: scp `controls.py`, restart the dashboard.

**Files.** `hub/06-dashboard/dash_pages/controls.py`.

---

<a id="dl-169"></a>
### DL-169 — Option 2a: remote abort (firmware)

**Date:** 2026-08-20 · **Status:** Active — first half of the real remote dose/abort feature (the truthful replacement for the DL-168 buttons). **Validated on hardware 2026-08-20** (reflashed; remote `abort` stopped a live dose → `stopped`).

**What.** The integrated firmware now subscribes to `plant/cmd/dose` and acts on payload `"abort"`: it calls `fsm_request_abort()`, a latching one-shot (mirroring `fsm_request_maintenance`) consumed once per tick and ORed into the existing `req_abort` signal — the exact path the physical STOP button uses. Effect: pump off, state `stopped`, reason `"abort"`, needs ACK to clear. Identical to a bench STOP press, now triggerable remotely.

**Safe by construction.** Remote abort can only *stop* a session; it can never start the pump. Payload `"start"` is explicitly **not** handled (logged and ignored) — remote start is the riskier half, deferred to a later, deliberate step. So this commit adds a safety capability with no new way to energise the pump.

**Pieces.** `fsm_request_abort()` decl (`fsm.h`) + def/consume (`fsm.cpp`); `MQTT_TOPIC_CMD_DOSE` (`config.h`); the two-topic message handler + `cmd/dose` subscribe (`net_mqtt.cpp`). `fsm.h` already included in `net_mqtt.cpp`.

**Verification.** Braces/parens balanced across changed files; symbol declared/defined/consumed/called; `water_logic.h` untouched → 31 C++ tests green. **Reflash, then verify:** start a manual dose (bottle), publish `mosquitto_pub -t plant/cmd/dose -m abort`, confirm the pump stops and state → `stopped`/`abort`. The dashboard Abort button is restored in the follow-up (DL-170) once this is confirmed on hardware.

**Files.** `firmware/integrated/src/{fsm.cpp,fsm.h,config.h,net_mqtt.cpp}`.

---

<a id="dl-170"></a>
### DL-170 — Option 2a: truthful dashboard Abort button

**Date:** 2026-08-20 · **Status:** Active — completes the F4 → remote-abort arc.

**What.** Remote abort was verified on hardware (DL-169: `mosquitto_pub -t plant/cmd/dose -m abort` stopped a live dose). So the dashboard Abort button is restored — now truthful, because the firmware genuinely handles it. The button is shown **only while a watering session is active** (`state ∈ {dosing, settle, grace}`); at other times an honest caption explains there's nothing to abort. On click it publishes `abort` to `plant/cmd/dose` and reports that the state will move to `stopped` once the device confirms.

**Not restored: remote start.** The "Start session" button stays gone — remote start is the deferred, riskier half (energises the pump unattended). A dose is still initiated at the plant via the MANUAL button. Also fixed the `send_dose_cmd` docstring (was "harness only / no effect").

**F4 arc, complete.** DL-168 removed the lying buttons (interim safety) → DL-169 built the real firmware capability → DL-170 exposes it truthfully. The dashboard now offers exactly the remote controls that actually work: maintenance toggle (arm/pause) and, during a session, abort.

**Verification.** Both files py_compile. Deploy: scp `controls.py` + `dash_common.py` to the Pi, restart the dashboard. To see the button live, it must be viewed while a session is active (e.g. during a manual dose).

**Files.** `hub/06-dashboard/dash_pages/controls.py`, `hub/06-dashboard/dash_common.py`.

---

<a id="dl-171"></a>
### DL-171 — Audit fix F15: alert-contract test

**Date:** 2026-08-20 · **Status:** Active — the durable guard for the F1/F2/F5 bug class.

**Why.** F1 (stop reasons never published), F2 (fault states with no alert), and F5 (wrong leak copy) were all one shape: a firmware string with no matching — or the wrong — alerter key, so a real fault latched the pump silently. Fixing the instances (DL-163/167) doesn't stop the *next* one. A contract test does.

**What.** `tests/test_alert_contract.py` (7 tests) parses the real strings out of `firmware/integrated/src/fsm.cpp` — `state_name()` returns and every `last_reason =` assignment incl. the leak ternary — so it tracks the actual firmware rather than a hand-copied list, then checks them against the alerter's `FAULT_ALERTS` (state-keyed) and `_WATERING_ALERTS` (reason-keyed):
1. every firmware fault state (`leak_fault`, `sensor_fault`, `recovery_hold`, `reservoir_empty`) has a `FAULT_ALERTS` entry;
2. every stop/fault reason is in `_WATERING_ALERTS`, or covered by its state alert, or on an explicit intentional-silence allowlist (`abort`, `maintenance`, `recovery cleared`, `target reached`, `soil sensor stale`);
3. no `FAULT_ALERTS` key references a state the firmware never emits (catches dead keys like the old `watering_fault`);
4. the allowlist itself only names reasons the firmware still emits (so it can't hide a real gap);
5. explicit guards for the four P0 reasons and the F5 leak-vs-disconnect distinction.

**Teeth.** Mutation-verified: re-removing `sensor_fault` fails rule 1; re-removing the pump-max-runtime reason fails rules 2 and 5. So a reintroduced F1/F2/F5-class bug fails CI immediately.

**Suite.** 59 Python (52 + 7) + 31 C++. No code changed — additive test only.

**Files.** `tests/test_alert_contract.py`.

---

<a id="dl-172"></a>
### DL-172 — Audit fix F11: store moist_pct (the FSM decision variable)

**Date:** 2026-08-20 · **Status:** Active — hub-only; recovers a data stream that was being silently discarded.

**The bug.** Since DL-148 the integrated firmware publishes `moist_pct` in the state payload — the **smoothed EMA** that the watering FSM actually keys its decisions on (`should_trigger`, plateau, evaluate). But the listener's state handler read `state`/`pump`/`daily`/`maintenance`/`session_ml`/`dose_count` and never `moist_pct`, so it was parsed-adjacent and dropped. The single most decision-relevant number in the system was not being stored — and unlike raw telemetry, once a cycle passes it can't be recovered. This directly starves the future consumption/dosing model (the whole point of collecting draw-down cycles).

**Fix.** Store `moist_pct` in `system_status` under metric `moist_ema`, alongside the other state fields. Deliberately named to distinguish it from the raw probe values in `sensor_readings` (`soil_raw` adc, `moisture` %): those are the instantaneous sensor; `moist_ema` is what the FSM *believed and acted on*. The firmware sends `-1` when its EMA is still NaN (pre-first-reading); those sentinels are skipped so the series holds only real values.

**Why it matters now.** Every armed cycle that passes without this is decision-variable data lost for good — so it's the most time-sensitive of the remaining audit items.

**Verification.** `listener.py` py_compiles. Deploy: scp to the Pi, `sudo systemctl restart plant-listener`. A `listener.route_message` unit test (audit F15's other half) needs paho-mqtt in CI (a `requirements-dev.txt` step), deferred to its own change.

**Files.** `hub/04-listener/listener.py`.

---

<a id="dl-173"></a>
### DL-173 — Audit fix F7: lux carve-out no longer masks a dead BH1750

**Date:** 2026-08-20 · **Status:** Active — hub-only. Another harness-era assumption now wrong under integrated.

**The bug.** The grow-light verifier's "no fresh lux" branch used a board-liveness gate (DL-137/139): if soil is fresh the WROVER is up, so "no lux" was assumed to be the harness (which reads no I²C) and treated as benign — the `else` branch just reset the timer and stayed silent. Integrated *does* read lux, so under it, "board alive but no lux for 30+ min during daytime" means the **BH1750 has died/disconnected** (or the lux path broke) — a real fault that was being silently masked by the very carve-out meant to suppress a harness false alarm.

**Fix.** Added `_lux_ever_seen(conn)` — has this deployment ever recorded a lux reading? Split the carve-out three ways:
- board **not** alive + lit hours → existing "controller may be offline" alert (unchanged).
- board alive + no lux + lit hours + **has ever seen lux** → **new** "Light sensor not reporting" alert (dead/disconnected BH1750), 30-min sustained, edge-triggered with a recovery notice.
- board alive + no lux but **never** seen lux (a genuinely lux-less firmware), or outside lit hours → silent, as before.
Added `lux_dead_since` / `lux_dead_alerted` state trackers and a "Light sensor recovered" notice when lux returns.

**Why the "ever seen lux" signal.** It cleanly separates a lux-capable board whose sensor failed (alert) from one that structurally never reports lux (stay quiet), without hardcoding a firmware assumption — and it's robust to the harness being retired.

**Verification.** py_compile; alerter + contract suites green; +3 `_lux_ever_seen` tests, mutation-verified (forcing it True fails the never-seen cases). Hub-only; deploy = scp `alerter.py`, restart `plant-listener`.

**Files.** `hub/04-listener/alerter.py`, `tests/test_alerter.py`.

---

<a id="dl-174"></a>
### DL-174 — Audit fix #1: network-independent pump safety (fsm_safety_tick)

**Date:** 2026-08-20 · **Status:** Active — last substantive firmware robustness item. **Validated on hardware 2026-08-22.**

**The concern.** The P0-2 hard pump ceiling lived inside `fsm_tick`, and `loop()` calls `wifi_tick()` → `mqtt_tick()` → `fsm_tick()`. `PubSubClient` can block during a reconnect (socket timeout, ~2 s), so in principle the ceiling — and thus cutting a runaway pump — could be delayed behind a network call. Bounded in practice (~2 s overrun on a 165 s ceiling, ~1%), but the architecture violated the principle that a physical safety action must never depend on I/O completing.

**Fix.** Split the ceiling into two halves:
- `fsm_safety_tick()` — new, called **first in `loop()`** before any network tick. Does only the physical safety act: if `pump_is_on()` and the run has exceeded `MAX_PUMP_ON_MS`, `pump_off()` and set `safety_ceiling_tripped`. Reads only `millis()` + pump state; can only turn the pump *off*.
- `fsm_tick()` — later the same loop, observes the flag and does the bookkeeping half (latch `ST_STOPPED`, reason, and — because `prev_state` is still captured at entry — the DL-164 delivered-water accounting + NVS persist + publish).

So the pump-off is now guaranteed every loop regardless of network state, while the accounting/persistence fix from DL-164 is fully preserved (verified by tracing: safety_tick offs the pump → fsm_tick captures prev_state=DOSING → sees flag → STOPPED → accounting fires → NVS/publish fires).

**Verification.** `fsm_safety_tick` declared/defined/called; flag set-and-consumed; ceiling still keyed on `pump_on_since_ms`; braces balanced across the 3 files; `water_logic.h` untouched → 31 C++ tests green. **Reflash; verify safe boot + arm (no spurious dose at ~64%).** The ceiling path itself is hard to bench-trigger, but the split is logic-traced and low-risk (safety_tick can only stop the pump).

**Validated (2026-08-22).** Reflashed in the DL-174/179/180 batch. Clean safe boot (maintenance ON, both cmd subscriptions, sensors reading), armed with no spurious dose at ~63% — safety-tick ordering confirmed healthy in normal operation.

**Files.** `firmware/integrated/src/fsm.cpp`, `firmware/integrated/src/fsm.h`, `firmware/integrated/src/main.cpp`.

---

<a id="dl-175"></a>
### DL-175 — Audit fix F9: remove fabricated daily-mL fallback

**Date:** 2026-08-20 · **Status:** Active — hub-only.

**The bug.** `_daily_ml` (alerter) and `daily_ml_delivered` (dashboard) both compute 24h delivered volume by summing the positive deltas of `session_ml` — which is correct and works with integrated (it publishes session_ml, DL-148, now stored). But both had a fallback: if that sum was 0, read the latest `fsm_state.value` and divide by 1000 as "mL." That `value` used to hold `daily_pump_ms`, a concept retired with the daily-limit model (DL-150/158) and no longer sent by integrated — so the column is null and the fallback produced a meaningless number (the audit's "fabricated mL"; in practice `(null)/1000 → 0`, but it's dead, misleading code referencing a removed feature).

**Fix.** Removed the fallback from both functions; the session_ml positive-delta sum is the sole source, returning 0.0 when there's no session data (the honest answer). No behavior change in the normal case (the primary path already dominated); the dead branch is simply gone.

**Deferred coupling.** `latest_fsm_state()` still returns the null `value` under the key `"daily_pump_ms"`; its only remaining reader is the dead watering-page episode overlay (audit F8). That key rename + the F8 overlay are handled together in the F8 fix, to keep this commit scoped.

**Verification.** Both files py_compile; full suite (62 Python + 31 C++) green. Deploy: scp `alerter.py` + `dash_common.py`, restart `plant-listener` and the dashboard.

**Files.** `hub/04-listener/alerter.py`, `hub/06-dashboard/dash_common.py`.

---

<a id="dl-176"></a>
### DL-176 — Audit fix F8: revive the watering-page episode overlay

**Date:** 2026-08-20 · **Status:** Active — dashboard-only. Completes the F9 coupling.

**The bug.** The watering page shades "watering episodes" on the soil-moisture chart and tables their volume. `watering_episodes()` detected an episode as a span in state `"watering"` or `"manual"` and computed mL from the `daily_pump_ms` delta — both retired: integrated's active states are `dosing`/`settle`/`grace`, and `daily_pump_ms` is gone (DL-150/158). So under the production firmware it found zero episodes: the overlay was always empty and the table always "no episodes," silently.

**Fix.** Rewrote `watering_episodes()` to use integrated data. It now reads both `fsm_state` and `session_ml` rows in the window; an episode is a contiguous span in an active state (`dosing`/`settle`/`grace`), and its delivered volume is the **peak `session_ml`** observed during the span (session_ml rises through the doses then resets to 0 at session end, so the peak is the total delivered). Duration from the span endpoints; trigger labeled "Auto" (the integrated state history doesn't record whether a session was button- or auto-started).

**Coupling cleanup.** With F8 no longer reading it, retired the misleading `"daily_pump_ms"` key that `latest_fsm_state()` still returned (the null `fsm_state.value`) — renamed to `"value"`. Confirmed no remaining consumers of the old key. This finishes what DL-175 (F9) deferred.

**Verification.** `watering.py` + `dash_common.py` py_compile; full suite (62 Python + 31 C++) green. Deploy: scp `watering.py` + `dash_common.py`, restart the dashboard. The overlay populates once a real session's state/session_ml rows are in the window (e.g. after the next dose).

**Files.** `hub/06-dashboard/dash_pages/watering.py`, `hub/06-dashboard/dash_common.py`.

---

<a id="dl-177"></a>
### DL-177 — Audit fixes F12 + F13: query correctness across the hub

**Date:** 2026-08-20 · **Status:** Active — hub-only; the SQL-correctness pair.

**F12 — same-second tie ordering.** `ts` is stored as 1-second-resolution ISO text, so multiple rows routinely share a `ts`. `ORDER BY ts DESC LIMIT 1` then returns an arbitrary member of the tie, not necessarily the newest — so "latest reading" helpers could silently return a stale row when two arrive in the same second (common during a dose). Fixed by ordering on `id` (SQLite's unique monotonic rowid) instead: converted plantctl's `_latest` helper and its 4 inline `ORDER BY ts DESC LIMIT 1` queries, plus the dash_common `camera_readings` latest query. All "latest single row" reads in the hub now use `ORDER BY id DESC`.

**F13 — missing device predicates.** Several EAV queries filtered only on `sensor=`/`metric=` without a `device=`. Because each sensor publishes on its own topic (`plant/sensors/<device>` → lux=`bh1750`, moisture/soil_raw=`soil`, air=`bme280`; state/pump=`wrover`), a sensor name is currently unique to one device, so nothing is broken today — but an added device with an overlapping name would silently pollute the result. Pinned each to its verified device: plantctl pump-on query (`device='wrover'`), alerter `_latest_lux` and `_lux_ever_seen` (`device='bh1750'`), alerter external-water pump-count (`device='wrover'`), alerter `_soil_avg` (`device='soil'`). The DL-173 `_lux_ever_seen` helper is pinned here too, and its 3 F7 tests updated to insert lux under `device='bh1750'`.

**Verification.** No `ORDER BY ts DESC LIMIT 1` remains in `hub/`; device predicates confirmed; full suite (62 Python + 31 C++) green including plantctl. Deploy: scp `plantctl.py`, `alerter.py`, `dash_common.py`; restart `plant-listener` + dashboard (plantctl picks up on next run).

**Files.** `hub/12-plantctl/plantctl.py`, `hub/04-listener/alerter.py`, `hub/06-dashboard/dash_common.py`, `tests/test_alerter.py`.

---

<a id="dl-178"></a>
### DL-178 — Audit fix F14: stale-comment sweep

**Date:** 2026-08-20 · **Status:** Active — documentation only, no behavior change. Closes the last Claude Code audit finding.

**Why.** The P1-8 unification changed what the firmware publishes, but several hub comments still described the pre-port world — actively contradicting the code they annotate, which is worse than no comment (they'd mislead the next reader, including a future me).

**Fixed.**
- `alerter.py` (`_WATERING_ALERTS` header) and `listener.py` (the `on_watering_state` call site): both claimed the integrated firmware sends no `reason` and these alerts were "harness only / no-op for integrated." False since the port — integrated publishes reasons, F1 (DL-163) restored the stop ones, and the alerts are load-bearing (guarded by the DL-171 contract test). Rewritten to say both firmwares publish reasons.
- `dash_common.py` `DOSE_CMD_TOPIC` comment: "bottom-watering harness: start | abort" → integrated handles `abort` (DL-169), `start` deferred. (Code unchanged; comment only.)
- `plantctl.py` lux-stale comment: dropped the "this firmware doesn't read lux (harness reads no I2C)" framing; integrated does read lux, so sustained stale lux can indicate a dead BH1750 (which the alerter escalates, DL-173) — plantctl reports INFO as a point-in-time check.

Accurate historical notes (e.g. "reported by both firmwares (harness DL-128, integrated DL-148)", fsm.cpp's "replaces the old harness") were left as-is.

**Verification.** Diff confirmed comments-only (the one flagged code line was an unchanged assignment with a changed trailing comment); all four files py_compile; full suite (62 Python + 31 C++) green. Deploy with the next hub push; no restart strictly required for comments, but scp on next convenient deploy.

**Files.** `hub/04-listener/alerter.py`, `hub/04-listener/listener.py`, `hub/06-dashboard/dash_common.py`, `hub/12-plantctl/plantctl.py`.

---

<a id="dl-179"></a>
### DL-179 — Audit fix #6: last rollover-unsafe timer

**Date:** 2026-08-20 · **Status:** Active — firmware; batches with #3 for the final reflash.

**Context.** DL-131 (reliability sprint) converted the FSM cadence timers from absolute-deadline (`now >= next_ms`) to elapsed-since (`(uint32_t)(now - last_ms) >= interval`), which is correct across the ~49.7-day `millis()` wrap. A full re-inventory of `fsm.cpp` for the audit found every time comparison already in the safe form — buttons, dose/settle/grace/plateau, pump ceiling, soil freshness, leak debounce, LED blink — **except one**: the periodic retained-state publish still used `if (now >= state_pub_next_ms)`.

**Impact.** At the millis rollover that single check misfires: `now` wraps to near 0 while `state_pub_next_ms` is still large, so `now >= next` is false for a long stretch (or fires once spuriously), disturbing the retained-state refresh cadence for one wrap window every ~49.7 days of uptime. Minor and self-correcting, but it's the same defect class DL-131 fixed everywhere else.

**Fix.** Converted to the elapsed-since form (`state_pub_next_ms` → `state_pub_last_ms`; `(uint32_t)(now - state_pub_last_ms) >= MQTT_PUBLISH_INTERVAL_MS`), matching the neighbouring `blink_last_ms` timer. Telemetry cadence only — no pump-path effect.

**Verification.** No `state_pub_next_ms` or absolute `now >=` deadline remains in `fsm.cpp`; braces balanced; 31 C++ tests green. Reflash (batched with #3). Not bench-observable without a 49.7-day uptime; logic-verified.

**Validated (2026-08-22).** Reflashed in the batch; normal state-publish cadence confirmed flowing post-reflash (telemetry uninterrupted). The rollover itself is a 49.7-day-uptime edge case, so it remains logic-verified rather than bench-triggered — as expected.

**Files.** `firmware/integrated/src/fsm.cpp`.

---

<a id="dl-180"></a>
### DL-180 — Audit fix #3: reboot-safe dose reservation (reserve-then-reconcile)

**Date:** 2026-08-20 · **Status:** Active — last substantive firmware fix. **Validated on hardware 2026-08-22.**

**The gap.** `begin_dose` persisted `session_ml` to NVS *before* starting the pump, but `session_ml` was only incremented by the delivered volume *after* the dose finished (the accounting step on leaving DOSING). So the NVS snapshot during a dose held the *pre-dose* total. A reboot mid-dose therefore recovered a `session_ml` that omitted the water already delivered in the interrupted dose — up to one full dose (≤150 mL) uncounted. On resume, the `SESSION_CAP_ML` (600 mL) budget is computed against that undercount, so a session spanning a reboot could deliver more than the cap intends. Bounded (narrow mid-dose reboot window; per-dose 150 mL cap and leak sensor still active) but a real flaw in the transaction model.

**Fix — Option A (reserve-then-reconcile), chosen over periodic-save (flash wear) and accept-and-document.**
- `begin_dose`: after clamping the dose against the current `session_ml`, **reserve** the full intended dose (`session_ml += ml`) and persist via `nvs_save_txn(true)` *before* the pump starts. NVS now reflects the full dose as if delivered.
- Leaving DOSING (accounting step): **reconcile** — return the portion not actually delivered (`unused = dose_ml_target − dose_delivered_ml()`, subtract if positive, floor at 0). A clean full dose corrects by ~0; an aborted/fault-cut dose returns the unused remainder, so normal accounting stays precise.
- A mid-dose **reboot** never reaches the reconcile, so the reserved (conservative) total stands in NVS → the cap can only ever be over-counted, never under — errs toward *less* water. Exactly the safe direction.

**Correctness trace.** `clamp_dose` runs on `session_ml` *before* the reserve (no double-count); multi-dose sessions clamp each dose against the reconciled running total; the ceiling case caps `dose_delivered_ml()` at target so unused=0 (keeps the reserve, fine for a fault path). Verified against all DOSING-exit paths (normal→settle, abort→stopped, fault, ceiling).

**Verification.** Braces balanced; `water_logic.h` untouched → 31 C++ tests green. **Reflash; verify a normal dose still accounts correctly (session_ml tracks delivered) and a mid-dose abort leaves the actual delivered amount.** The reboot path is logic-verified (hard to bench without cutting power mid-dose).

**Validated (2026-08-22).** A full manual dose reported `[SESSION] DONE ... | 100 mL over 1 dose(s)` — the reserve (full 100 at dose start) reconciled to exactly 100 on clean completion. A live dose was also aborted mid-flight (via remote abort) and stopped correctly; the reserve-reconcile returned the unused remainder. The mid-dose *reboot* path (power-cut mid-dose) remains logic-verified only, as expected.

**Files.** `firmware/integrated/src/fsm.cpp`.

---

<a id="dl-181"></a>
### DL-181 — CI dev-deps + listener.route_message tests

**Date:** 2026-08-20 · **Status:** Active — closes the last audit test-infra gap (the half of F15 deferred at DL-171).

**Why.** `route_message` is the single writer that turns an inbound MQTT message into DB rows, and it sat at the centre of several audit bugs (F11 dropped `moist_pct`, F9 daily-mL, F5 leak reasons) — yet had no direct test. The alerter/plantctl suites test the *readers*. The blocker was CI: `listener.py` imports `paho.mqtt.client` at module top, and the pytest job installed only `pytest`, so any test importing listener would fail to collect.

**Changes.**
- **`requirements-dev.txt`** — declares the host-test deps (`pytest`, `paho-mqtt<3.0`). The CI pytest job now `pip install -r requirements-dev.txt` instead of bare `pytest`, so listener-importing tests can run. Runtime Pi deps stay managed on-device; this file is test-only.
- **`tests/test_listener.py`** (10 tests) — drives `route_message` against the real `schema.sql` on an in-memory SQLite DB. No hardware, no network (alerter is a silent no-op without `NTFY_TOPIC`, which the test also clears). Coverage: sensor fan-out to `sensor_readings` with correct per-device rows; lux under `device='bh1750'`; null fields skipped; non-JSON payloads ignored; and the state-message path the audits touched — **F11 `moist_ema` stored and the `-1` sentinel skipped**, `session_ml`/`dose_count`, `maintenance`, `pump`.

**Teeth.** Mutation-verified: forcing the `moist_ema` guard false fails `test_state_stores_moist_ema_f11`; breaking the moisture fan-out fails `test_sensor_payload_fans_out_to_rows`.

**Suite.** 72 Python (62 + 10) + 31 C++. Deploy: none — CI + test-only; takes effect on next push.

**Files.** `requirements-dev.txt` (new), `.github/workflows/tests.yml`, `tests/test_listener.py` (new).

---

<a id="dl-182"></a>
### DL-182 — Option 2b: remote start (firmware)

**Date:** 2026-08-20 · **Status:** Active — completes the remote-control pair (abort DL-169 + start). **Validated on hardware 2026-08-22.**

**What.** Integrated now acts on `plant/cmd/dose` payload `"start"`: `fsm_request_start()` sets a latching one-shot (mirroring `fsm_request_abort`) that is ORed into the existing `req_start` signal — the exact path the MANUAL short-press uses. So remote start triggers the normal plateau-gated session (`start_session` → `DOSE1_ML` then supplements toward target) and **inherits every existing gate** with no new bypass:
- acts only from `ST_MONITOR` (can't interrupt a dose/settle/grace/fault),
- rejected when soil is stale,
- overridden by the leak/abort/soil-fault/reservoir-empty safety chain (which runs before the normal-op switch),
- dose volume clamped by `SESSION_CAP_ML`.

**Respects maintenance (the key design choice).** Unlike the MANUAL button — a physical-presence override that doses even in maintenance — remote start is consumed but only fires when **armed** (`!maintenance`). In maintenance it logs "ignored — arm first" and does nothing. Rationale: a remote, unattended command must not override a deliberate pause; to remote-dose you first arm (remote `maintenance off`), then `start`. The button's behavior is unchanged.

**Telemetry.** Sessions now log their origin: `[SESSION] start (remote)` vs `(button)` vs `(auto)` (serial only; not a published field).

**Verification.** `fsm_request_start` declared/defined/consumed/called; maintenance gate confirmed; braces balanced across `fsm.cpp`/`net_mqtt.cpp`; `water_logic.h` untouched → 31 C++ tests green. **Reflash, then verify: (1) armed + monitor → remote `start` begins a session; (2) in maintenance → remote `start` is ignored (serial logs it, no pump); (3) remote `abort` still stops it.** Dashboard "Start session" button is the DL-183 follow-up once this is confirmed on hardware.

**Validated (2026-08-22).** All three checks passed on hardware: (1) armed + monitor → remote `start` began a session (`[SESSION] start (remote)`, pump on); (2) in maintenance → remote `start` logged "ignored — arm first" with no pump — the conservative gate holds; (3) remote `abort` stopped a live session. Clears the way for the DL-183 dashboard Start button.

**Files.** `firmware/integrated/src/fsm.cpp`, `firmware/integrated/src/fsm.h`, `firmware/integrated/src/net_mqtt.cpp`.

---

<a id="dl-183"></a>
### DL-183 — Option 2b UI: dashboard Start button (remote-control feature complete)

**Date:** 2026-08-20 · **Status:** Active — completes the remote-control arc.

**What.** Remote start is verified on hardware (DL-182), so the controls page now offers a truthful "Start watering session" button. The session-control area was rewritten to map every FSM state to exactly one honest control, so no button ever implies capability the firmware lacks (the F4 lesson):
- active session (`dosing`/`settle`/`grace`) → **Abort**
- armed + `monitor` (idle, ready) → **Start**
- maintenance → caption "arm first" (no Start — mirrors the firmware's maintenance gate)
- fault state → caption "clear the fault"
- otherwise → neutral caption

Start publishes `start` to `plant/cmd/dose` via `send_dose_cmd`; the firmware then applies its own gates (fresh soil, reservoir, cap), so the UI and firmware agree at both layers.

**Verification.** `controls.py` py_compiles; `_fsm`/`_maint`/`_FAULT_STATES` confirmed in scope; the branch logic simulated across all state×maintenance combinations for mutual exclusivity and full coverage (Start appears only in monitor+armed; Abort only during active sessions; faults/maintenance never offer Start). Deploy: scp `controls.py`, restart the dashboard; to see Start, view the page while armed + idle.

**Arc complete.** Remote control end-to-end: DL-168 removed the lying dose buttons → DL-169/170 built + exposed remote abort → DL-182/183 built + exposed remote start (maintenance-respecting). The dashboard now offers exactly the remote controls that work: maintenance toggle, Start (when idle+armed), Abort (during a session).

**Files.** `hub/06-dashboard/dash_pages/controls.py`.

---

<a id="dl-184"></a>
### DL-184 — Pin CI test dependencies for reproducible builds

**Date:** 2026-08-20 · **Status:** Active — P2 hygiene (the one P2 item worth doing regardless of threat model).

**Why.** `requirements-dev.txt` declared `pytest>=8.0` / `paho-mqtt>=1.6,<3.0`. Ranges mean a future CI run (or a fresh local `pip install`) could resolve a newer version whose behaviour differs from what the tests were written and validated against — a silent-drift source that turns "CI was green last month" into a non-reproducible claim.

**Change.** Pinned to the exact versions the suite is known-good on: `pytest==9.1.1`, `paho-mqtt==2.1.0`. Version bumps are now a deliberate edit (re-run the suite, then commit the new pin) rather than passive drift. The GitHub Actions themselves were already pinned appropriately (`actions/checkout@v4`, `actions/setup-python@v5`, `python-version: "3.12"`).

**Scope note.** This is test/CI reproducibility only; it does not touch the Pi runtime deps (managed on-device).

**Verification.** `pip install -r requirements-dev.txt` resolves to the pinned versions; full suite (72 Python + 31 C++) green under them.

**Files.** `requirements-dev.txt`.

---

<a id="dl-185"></a>
### DL-185 — SECURITY.md: threat model + deliberate hardening deferrals

**Date:** 2026-08-20 · **Status:** Active — documentation; closes the P2 "security hardening" roadmap item as a reasoned decision.

**Why.** After evaluating the P2 hardening tier, the honest conclusion was that the heavy items (MQTT ACLs, camera auth) defend against threats this deployment doesn't have — the broker and dashboard are reachable only over a private Tailscale tailnet, by the operator's own devices, with no internet exposure. Rather than add controls for their own sake (or silently skip them), the decision and its reasoning are documented, which is both more honest and better portfolio evidence (it shows security was *evaluated*, not cargo-culted).

**What SECURITY.md covers.**
- The system + threat model: single-operator, single-plant, private-tailnet, no public exposure; the safety that actually matters (preventing unintended watering) lives in the firmware fail-safes, not the network layer.
- Network exposure and credential handling (authenticated MQTT, git-ignored `secrets.h`, on-device `EnvironmentFile`, no secrets in logs/telemetry).
- **Deliberately deferred**, with reasoning + revisit conditions: MQTT per-topic ACLs (defends against a broker-reachable-but-limited party the model doesn't have; documents the intended `wrover`/`hub`/`operator` role split for if the deployment broadens) and camera-node auth (fold into the vision phase).

**Also.** Updated the README roadmap's "Security hardening" line to link SECURITY.md and scope future work (dashboard auth, MQTT-over-TLS) to a broadened deployment.

**Files.** `SECURITY.md` (new), `README.md`.

---

<a id="dl-186"></a>
### DL-186 — Audit R1: remote abort no longer strands the system from idle

**Date:** 2026-08-20 · **Status:** Active — safety regression fix from the post-remote-control audit. **Validated on hardware 2026-08-22.**

**The regression.** DL-169 wired remote abort into the *unconditional* `req_abort` signal — the same path the physical STOP button uses (`req_abort = btn_stop.pressed_edge || remote_abort`). That is correct for the physical button (the operator is standing at the ACK button to clear the resulting `ST_STOPPED`). But for a *remote* abort it created a real hazard: the dashboard gates its Abort button on a session-state row refreshed only every 30 s, so the button can remain visible for up to ~30 s after a session has already ended. A click in that window sends `abort` while the FSM is in `ST_MONITOR`, and the unconditional path latches `ST_STOPPED` — which clears **only** via the physical ACK button. Auto-watering is then dead until someone is physically at the bench, directly defeating the project's unattended-operation premise. Not reachable before DL-169 (the physical STOP had the same semantics, but you were always next to ACK when using it).

**Fix.** Gate `remote_abort` on the existing `active` predicate (`ST_DOSING || ST_SETTLE || ST_GRACE`): the one-shot is always consumed, but only becomes an abort when a session is actually running; from an idle state it logs "remote abort ignored — no active session" and does nothing. The **physical STOP button remains unconditional** — it is the emergency stop and must always work, with the operator present to ACK. No remote ACK was added: keeping fault-acknowledgement physical is a deliberate safety property (a human clears a latched fault in person).

**Why not also add remote ACK.** It would "solve" stranding by letting a remote clear `ST_STOPPED`, but at the cost of the safety property that a latched fault requires physical presence to release. Gating the abort is the correct fix; remote ACK is explicitly declined.

**Verification.** `btn_stop.pressed_edge` still unconditional in `req_abort`; `remote_abort` now `active`-gated; braces balanced; `water_logic.h` untouched → 31 C++ tests green. **Reflash, then verify: remote abort during a session stops it (unchanged); remote abort from `monitor` is ignored (serial logs it, state stays monitor, auto-watering continues); physical STOP still stops from any state.**

**Validated (2026-08-22).** Reflashed and confirmed on hardware: (A) remote abort from idle `monitor` → "remote abort ignored — no active session", state stayed monitor, auto-watering not stranded (the R1 fix); (B) remote abort during a live dose → stopped it (unchanged); (C) physical STOP from idle → still latches stopped (unconditional emergency stop). The idle-remote-abort vs idle-physical-STOP contrast confirms the gating.

**Files.** `firmware/integrated/src/fsm.cpp`.

---

<a id="dl-187"></a>
### DL-187 — Audit F10: plantctl presence agrees with the rest of the hub

**Date:** 2026-08-20 · **Status:** Active — hub-only; the one prior-audit item that was never actually addressed (mistakenly folded into F6 earlier).

**Two bugs in `plantctl._check_wrover`.**
1. **Ignored a newer `offline` row.** It found the most recent `status='online'` row and aged it, never asking whether a *newer* `offline` row (written by the firmware Last-Will or the listener watchdog) had superseded it. So after the device went down, the last `online` row could still be recent enough that `plantctl health` printed "✓ heartbeat online" while the dashboard, alerter, and watchdog all correctly reported offline.
2. **Threshold mismatch.** plantctl used 300 s; the listener watchdog marks offline at 90 s (`WATCHDOG_TIMEOUT_S`). Even without bug 1, the two disagreed for anything in the 90–300 s window.

**Fix (mirrors `alerter._presence`).** Read the **latest presence row** (`metric IS NULL`, which holds `online`/`offline`) and report offline if that's what it says. Otherwise age the **freshest telemetry from any wrover signal** — sensors publish ~every 2 s, state every 30 s — which is the same "any publish" liveness the watchdog tracks, rather than the sparse `fsm_state` alone. Replaced `WROVER_HEARTBEAT_STALE_S=300` with `WROVER_SILENCE_S=120`, aligned with the watchdog's 90 s plus margin for the 30 s state cadence and DB-write lag, so plantctl and the watchdog now agree on "offline."

**Bonus.** Removed the dead `row = _latest(...)` assignment (the F10-minor finding) that was computed and never used.

**Verification.** py_compile; full suite (72 Python + 31 C++) green. `_check_wrover` is a console-printing function (uses `_c()`), so — consistent with the existing plantctl test design — it has no direct unit test; the pure helpers it relies on (`_age_s`, `_fmt_age`) are tested. Deploy: scp `plantctl.py`; picks up on next run (no restart).

**Files.** `hub/12-plantctl/plantctl.py`.

---

<a id="dl-188"></a>
### DL-188 — Drop the retention-bound `_lux_ever_seen` guard (F7 hardening)

**Date:** 2026-08-20 · **Status:** Active — hub-only; closes the audit's `_lux_ever_seen` finding.

**The hole.** The DL-173 F7 fix added `_lux_ever_seen` to tell a genuinely lux-less firmware (the old calibration harness — no I²C, stay quiet) from a lux-capable board whose BH1750 has since died (a real, alertable fault). But the helper answered "ever seen lux?" by scanning `sensor_readings`, which retention prunes at 30 days. So if the BH1750 died and stayed dead beyond the window, its last lux row aged out, `_lux_ever_seen` returned False, and F7's masking quietly came back — a dead sensor silently stopped alerting. (All three DB tables are pruned — `mqtt_messages` 7 d, `system_status` 14 d, `sensor_readings` 30 d — so there was no existing longer-lived table to lean on either.)

**Fix — Option 2 (remove the guard), chosen over Option 1 (add a durable `device_capabilities` marker table).** The guard only ever existed to distinguish the harness from integrated, and the harness is retired (DL-157, do-not-flash) — the only board flashed to the plant is the lux-capable integrated firmware. And a BH1750 that *never* worked is itself a fault worth surfacing, not something to stay quiet about. So the guard now protects against a device that doesn't exist while introducing a retention bug. Removed it: F7 alerts whenever the board is demonstrably alive (fresh soil) and no lux has arrived for 30 min during lit hours — no history dependency, no retention hole. Deleted the `_lux_ever_seen` helper and its three tests; updated the branch comment to explain the removal.

**Future note.** If a genuinely lux-less node is ever added (e.g. a new bench harness), it would be re-gated at that point — harnesses remain disposable bench tools that can be built anytime; this only removes an obsolete carve-out for one that's retired.

**Verification.** No `_lux_ever_seen` references remain in code or tests; the F7 `if/elif/else` chain is structurally intact (board-alive vs not-alive during lit hours still partition cleanly); py_compile; suite 69 Python + 31 C++ green. Deploy: scp `alerter.py`, restart `plant-listener`.

**Files.** `hub/04-listener/alerter.py`, `tests/test_alerter.py`.

---

<a id="dl-189"></a>
### DL-189 — Post-audit cleanup sweep (hub + docs)

**Date:** 2026-08-20 · **Status:** Active — the audit's minor-cleanup tier, plus doc currency. Hub + docs only.

**Changes.**
1. **Retained-message guard (real, small).** `send_maintenance_cmd` and `send_dose_cmd` in `dash_common.py` published via `mqtt_publish.single` relying on paho's *default* `retain=False`. A command must never be retained — a retained `cmd/dose start` would be replayed to the WROVER on every reconnect and re-dose each time. Set `retain=False` explicitly on both, with a comment, so the invariant is enforced in code rather than by default (the audit's suggested mitigation; the firmware subscriber can't read the retain flag via PubSubClient, so the guarantee belongs on the publisher side).
2. **Stale comments (DL-182/183 regressions).** The `DOSE_CMD_TOPIC` inline comment and the `send_dose_cmd` docstring both still said `"start"` was deferred/not handled — false since remote start landed (DL-182). Corrected both to state abort (DL-169) + start (DL-182).
3. **listener state-payload cleanup.** The comment claimed the WROVER publishes `{state, pump, daily_pump_ms}`; the integrated firmware's payload is `{state, pump, session_ml, dose_count, moist_pct, maintenance, reason}` and no longer includes `daily_pump_ms`. Removed the `daily = data.get("daily_pump_ms")` read (permanently `None` since the port) and write the `fsm_state` row's numeric `value` as explicit `None` — behaviour-preserving, since `float(daily) if daily is not None else None` already always yielded `None`; the state string lives in the `status` column. Comment rewritten to match.
4. **DL-186 validation record.** Filled in the 2026-08-22 hardware test result (idle remote-abort ignored, mid-session abort works, physical STOP unconditional).

**Verification.** No `daily` references remain; py_compile clean; full suite 69 Python + 31 C++ green, including the `route_message` state-payload tests (confirming the NULL-value change didn't alter parsing). Deploy: scp `dash_common.py` + `listener.py`; restart `plant-dashboard` + `plant-listener`.

**Files.** `hub/06-dashboard/dash_common.py`, `hub/04-listener/listener.py`, `docs/decision-log.md`.

---

<a id="dl-190"></a>
### DL-190 — README currency pass

**Date:** 2026-08-20 · **Status:** Active — documentation only; brings the README in line with the post-audit, post-remote-control reality.

**Why.** The README's watering narrative still described the world before the P1-8 port: bottom-watering as a standalone prototype harness, the rework "in progress," the top-water logic "paused." In fact the bottom-watering loop is now the production integrated firmware — volume-metered, reboot-safe (DL-180), hardware-validated (the reflash serial showed a full `[SESSION] DONE … 100 mL over 1 dose(s)` cycle through settle→plateau→DONE), and controllable remotely (start DL-182 / abort DL-186) as well as at the plant.

**Edits.**
- Status badge: "watering rework in progress" → "autonomous watering live".
- Status intro: reframed to "sensing, telemetry, dashboard, camera, lighting, and autonomous watering all live," rework described as done.
- Phase 5 row: 🚧 In progress → ✅ Complete, description updated to volume-metered loop ported + validated + remote/dashboard control.
- "Next" row: was "Adaptive lighting, security hardening" → "Vision analysis, adaptive lighting" (security hardening is now a settled, documented decision in SECURITY.md, not pending work).
- "Autonomous watering" bullet: rewritten from paused/prototype framing to the production FSM, with an honest boundary — auto-triggering on a natural dry-down is implemented and unit-tested; the loop itself has run end-to-end on hardware (a fully autonomous soil-triggered cycle awaits a natural dry-down, not an engineering gap).
- Repo layout: `bottom-water-calibration/` noted as the retired prototype harness (DL-157, do-not-flash), kept for history.
- Roadmap: the "autonomous bottom watering" item (now shipped) reframed to "watering refinement" — the remaining work is the data-driven consumption model + more plateau-timing tuning, not core build.
- Safety-states bullet: stale "daily-limit handling" → "per-session volume-cap handling" (the bottom-watering regime caps per session; there is no daily-limit state in the current FSM).

**Not overclaimed.** The narrative deliberately stops short of "fully autonomous soil-triggered cycle observed in production" — that awaits a natural dry-down to ~20%. Everything stated is validated.

**Follow-up noted (not in this commit).** Two stale *firmware* doc-comments remain (`fsm.h:6` and `fsm.cpp:15` still list the old `DAILY_LIMIT`/top-water states) — comment-only, no runtime effect; a candidate for a tiny future firmware-comment sweep.

**Files.** `README.md`.

---

<a id="dl-191"></a>
### DL-191 — Commit the supervised float-divider bench sketch + record the float-sensing decision

**Date:** 2026-08-20 · **Status:** Active — repo hygiene + a captured design decision. No build/test/behavior change.

**What it is.** `firmware/test-sketches/16-float-divider/` was a complete but untracked PlatformIO diagnostic in the working tree. It reads a resistor-divider float sensor on GPIO35 and resolves **three** states — empty (~0), water (~2048), and wire-cut/disconnected (~4095) — to test giving the reservoir float the same supervised disconnect-detection the leak sensor received under P0-5 (DL-140, the 100k pull-up on GPIO39).

**The decision it records.** The production integrated firmware kept the **two-state digital float** (`FLOAT_PIN=27`, `INPUT_PULLUP`, closed = empty), not this three-state divider. Supervised-disconnect sensing was retained only where it earns its complexity — the leak sensor, where a floating disconnected input is the dangerous failure. A disconnected float is instead caught by the closed-loop watering watchdog (pump runs, moisture doesn't rise → `watering_fault`), so a third electrical state wasn't needed. This sketch is the bench evidence for that "measured and set aside" call — exactly the kind of considered-alternative the log exists to preserve.

**Why commit it.** By the repo's own convention every `test-sketches/` entry (01–16) is tracked with a README; leaving a finished, informative sketch untracked was the only inconsistency. Nothing depended on it (no correctness impact), but committing it turns a loose end into documented engineering judgment — more valuable for a portfolio than a repo that shows only the paths taken.

**Fixes applied while committing.** The `platformio.ini` header comment said GPIO32 while `main.cpp` uses GPIO35 (32 is `BTN_ABORT`); corrected the comment to match the code. Added a `README.md` in the 01–15 house style that frames the sketch honestly as explored-not-adopted. Bumped the top-level README repo-layout sketch range from 01–14 to 01–16. `.pio/` build artifacts stay out (already git-ignored). Numbering is contiguous — 15 is the i2c-scanner added during the I²C-fault diagnosis.

**Files.** `firmware/test-sketches/16-float-divider/platformio.ini` (new), `firmware/test-sketches/16-float-divider/src/main.cpp` (new), `firmware/test-sketches/16-float-divider/README.md` (new), `README.md`.

---

<a id="dl-192"></a>
### DL-192 — Fix the stale `fsm.h` states-list comment

**Date:** 2026-08-20 · **Status:** Active — the DL-190 follow-up; closes the last known stale comment. Comment-only, no reflash.

**What was wrong.** `fsm.h`'s header docstring still described the FSM from the original DL-046 top-water design: it listed states `monitoring, watering, manual, reservoir_empty, daily_limit, leak_fault, stopped, watering_fault, maintenance` — several of which (`monitoring`/`watering`/`manual`/`daily_limit`/`watering_fault`) no longer exist after the P1-8 bottom-watering port (DL-147) — and referred to the pump as `(stubbed)`, which it no longer is. A reader of the header would have been actively misled about the module's states.

**Fix.** Rewrote the docstring to the actual current states, verified line-by-line against the enum and the `state_name()` published strings: `monitor, dosing, settle, grace, reservoir_empty, recovery_hold, sensor_fault, leak_fault, stopped, maintenance`. Updated the accompanying notes — safety (leak, disconnect, stop, the hard pump-on ceiling) evaluated first and overriding; faults latch until ACK; reservoir-empty and recovery_hold as recoverable blocks; maintenance boot-default-ON (DL-128), toggled by MANUAL long-press (DL-089) or remotely (DL-182) — and corrected "(stubbed) pump" to the real pump.

**Deliberately left alone.** The other comment flagged in the DL-190 follow-up, `fsm.cpp:15`, is **not** stale on re-reading: it names the old `ST_WATERING/MANUAL/DAILY_LIMIT/WATERING_FAULT` states as precisely what the P1-8 port *replaced* — correct migration history, not a stale claim. Rewriting it would have erased useful context.

**Verification.** No `monitoring`/`daily_limit`/`ST_WATERING`/`stubbed` references remain in `fsm.h`; braces balanced; the change is comments-only, so the compiled firmware is byte-identical (no reflash). `git diff` touches `fsm.h` only.

**Files.** `firmware/integrated/src/fsm.h`.

---

<a id="dl-193"></a>
### DL-193 — Docs polish sweep (portfolio pass)

**Date:** 2026-08-20 · **Status:** Active — documentation only; no code, tests, or behavior touched.

**Goal.** A desk-cleanup pass to make the repo read as clean, human, and consistent for a portfolio audience — free of LLM-slop tells (em-dash overload, filler words), typos, and terminology inconsistencies.

**Scan result (reassuring).** The portfolio-facing prose was already in good shape: zero filler words (no "comprehensive / robust / seamless / leverage / delve / crucial / testament / …") across `README.md`, `SECURITY.md`, `docs/ai-use.md`, and the sketch READMEs; no typos or doubled words; and the README's em-dashes are overwhelmingly the legitimate `**Term** — definition` bullet convention rather than a stylistic tic.

**Fixes applied.**
- Standardized `grow light` → `grow-light` (chosen house style): `README.md` ×3, `firmware/test-sketches/14-xiao-cam/README.md` ×1.
- Hyphenated the one stray `bottom watering` → `bottom-watering` (README Phase 5 row) to match usage elsewhere.
- Tightened one genuinely convoluted sentence (README "Device-presence awareness"): the nested `— … —` aside became a parenthetical, so the main clause reads in one pass. Meaning and voice preserved.

**Deliberately not done (and why).**
- **The decision log's ~1,436 em-dashes were left untouched.** It is the append-only permanent record, and em-dashes there serve too many grammatical roles to bulk-replace safely — even at high accuracy, a blanket pass would inject dozens of grammatical errors into history for a surface reviewers don't scrutinize for prose style. Agreed path: leave the historical entries, write future entries with lighter, more varied punctuation.
- `WiFi` left as-is (internally consistent; not a real inconsistency).
- The dense-but-well-structured README watering paragraph left alone — over-editing correct prose sands off an authentic voice, which works against "reads like a person wrote it."

**Files.** `README.md`, `firmware/test-sketches/14-xiao-cam/README.md`.

---

<a id="dl-194"></a>
### DL-194 — Fix camera-page crash (regression from DL-177)

**Date:** 2026-08-23 · **Status:** Active — hub-only bugfix; fixable remotely (no lab visit).

**Symptom.** The dashboard's Plant-camera panel raised `sqlite3.OperationalError: no such column: id`, traceback ending at `dash_common.latest_camera()` → `... FROM camera_readings ORDER BY id DESC LIMIT 1`.

**Cause — a self-inflicted regression.** DL-177's F12 fix converted "latest single row" queries from `ORDER BY ts DESC` to `ORDER BY id DESC`, to avoid arbitrary selection among same-second `ts` ties. That is correct for `sensor_readings` and `system_status`, which both have `id INTEGER PRIMARY KEY AUTOINCREMENT`. But the same change was wrongly applied to the `camera_readings` query — and `camera_readings` has **no `id` column**; its primary key is `ts TEXT PRIMARY KEY`. So the query referenced a non-existent column and crashed the camera page from the DL-177 deploy onward. The camera query had no unit test and this table's schema differs from the others, so it slipped through.

**Fix.** Reverted the camera query to `ORDER BY ts DESC`. For this table that is not a compromise but the correct ordering: `ts` is the unique PRIMARY KEY, so there are no same-second ties to worry about — the exact concern F12 addressed cannot arise here.

**Blast-radius audit.** Checked every `ORDER BY id DESC` query in `hub/`: all others target `sensor_readings` or `system_status` (both id-bearing), so this was the only broken one. No other table lacks the column.

**Lesson.** A cross-table "consistency" change must be checked against each table's actual schema, not assumed uniform — `camera_readings` was intentionally keyed on `ts` (DL-era camera work), unlike the EAV tables.

**Verification.** py_compile; full suite (69 Python + 31 C++) green. Deploy: scp `dash_common.py`, restart `plant-dashboard`.

**Files.** `hub/06-dashboard/dash_common.py`.

---

<a id="dl-195"></a>
### DL-195 — Regression test for the camera query

**Date:** 2026-08-23 · **Status:** Active — test-only; closes the coverage gap that let DL-194 ship. No deploy.

**Why.** DL-194 (the `no such column: id` camera crash) reached the live dashboard because `latest_camera()` had no test and `camera_readings`' schema (`ts TEXT PRIMARY KEY`, no `id`) differs from the EAV tables the F12 change assumed. A test that runs the query against the real schema would have caught it in CI.

**What.** `tests/test_dashboard.py`, 4 tests:
- **runs against real schema** — the DL-194 guard: executes the camera query against `schema.sql`, so any column the schema lacks (e.g. `ORDER BY id`) raises `OperationalError` in CI, not on the page;
- **newest-by-ts ordering** — three rows, asserts the latest `ts` comes back;
- **None when empty** — the panel must handle an empty table, not error;
- **five-column shape** — `ts, path, greenness, green_area, green_ratio` in order.

**Design choice — extract the SQL, don't import the module.** `dash_common` imports `streamlit`, `pandas`, and `PIL` at module top; importing it in tests would force those heavy deps into CI (which installs only pytest + paho) to exercise one SQL string. Instead the test reads the camera query *out of the `dash_common.py` source at runtime* and runs it directly. This keeps CI lean (no new deps), and because the query is pulled from source it cannot silently drift from what the app actually runs. Trade-off: it tests the query, not the thin function wrapper — acceptable, since the regression was in the SQL and the wrapper is a trivial `execute(...).fetchone()`.

**Teeth.** Mutation-verified: reverting the source to `ORDER BY id DESC` fails all four tests with the exact production error (`sqlite3.OperationalError: no such column: id`); restoring passes them.

**Verification.** Added `hub/06-dashboard` to `conftest.py` import paths. Full suite 73 Python (69 + 4) + 31 C++ green. No new CI dependencies.

**Files.** `tests/test_dashboard.py` (new), `tests/conftest.py`.

---

<a id="dl-196"></a>
### DL-196 — Vision phase, Piece 1: Pi-triggered capture over MQTT (camera node)

**Date:** 2026-08-24 · **Status:** Active — firmware; first piece of the top-down-camera vision phase. **Validated on hardware 2026-08-24.**

**Context — the phase.** The top-down XIAO's green metric drifted after the grow-light was lowered closer to the plant: the brighter, closer light throws specular highlights on the leaves that read as near-white (ExG ≈ 0), shrinking the measured green area/ratio even on a healthy plant. The fix is to capture under the grow-light OFF. Design (agreed): 5 short grow-light-OFF **measurement** windows/day (07:58–08:03, 09:58–10:03, 11:58–12:03, 13:58–14:03, 15:58–16:03) whose frames feed the calibrated metric, plus a **30-min lit time-lapse** kept as a visual/portfolio record only. All Pi-orchestrated, because only the Pi knows the wall clock and owns the grow-light plug.

**This piece — the capture trigger.** The camera node was self-timed (a free-running `millis()` interval, no clock, no inbound path) and had no MQTT. To hit precise clock windows coordinated with the light, capture is now **Pi-triggered** (Option a): a single authority on the Pi drives "light off → capture → light on" with no cross-clock drift (the same single-authority lesson as moving photoperiod enforcement to the Pi).

**Firmware changes.**
- New `net_mqtt.{h,cpp}` mirroring the WROVER: connects to the broker (`10.6.19.139:1883`) as client id `camera`, retained presence on `plant/status/camera` + Last-Will `{"online":false}`, subscribes to `plant/cmd/capture`.
- The inbound callback **only latches** a one-shot request + copies the payload as the capture *context* (`dark`/`lit`); the blocking capture+POST runs in the main loop, never inside the PubSubClient callback (which would starve keepalive) — the same pattern as the WROVER's remote start/abort one-shots.
- `poster_post_jpeg` gained a `context` arg, sent as the `X-Capture-Context` header so the receiver can tag frames (Piece 2 will read it).
- `main.cpp` refactored: a `do_capture(context)` helper shared by the MQTT trigger (primary) and the fallback timer.
- **Fallback (D2):** the self-timer is kept but slowed to 2 h and its frames are tagged `fallback`, so if the Pi orchestrator dies the node still captures occasionally but those uncoordinated frames never feed the calibrated metric.
- `platformio.ini`: added `knolleary/PubSubClient@^2.8` (matches the WROVER); `secrets.h.example` gained `MQTT_USER`/`MQTT_PASSWORD`.

**Verification.** Braces/parens balanced across all six files; `poster_post_jpeg`'s new signature consistent at its definition and sole call site; every config symbol `net_mqtt.cpp` references is defined in `config.h`; include graph resolves; PubSubClient version matches the WROVER. Cannot host-compile ESP32 firmware — **reflash the XIAO** (copy `secrets.h.example`→`secrets.h` with the real WiFi+MQTT creds first), then verify: on `mosquitto_pub -t plant/cmd/capture -m dark` the node logs `capture requested [dark]` → captures → `POST 200 [dark]`; presence appears retained on `plant/status/camera`; the 2 h fallback still fires if left idle.

**Files.** `firmware/camera-node/src/{main.cpp,net_mqtt.h,net_mqtt.cpp,poster.h,poster.cpp,config.h,secrets.h.example}`, `firmware/camera-node/platformio.ini`.

**Validated (2026-08-24).** Compiled clean (PubSubClient 2.8.0; RAM 15.2%, Flash 27.5% — MQTT added negligible footprint) and flashed to the XIAO. Boot confirmed: camera init OK, WiFi up, `MQTT: connecting ... connected.`, `MQTT: subscribed to cmd/capture`. Primary path verified end-to-end — `mosquitto_pub -t plant/cmd/capture -m dark` produced `MQTT: capture requested [dark]` → `captured 1600x1200 145388 bytes [dark] -> POST` → `POST 200 [dark]`. Fallback path also observed firing at boot with context `fallback`. (Test run was after 19:00, so the receiver replied `{"skipped": "outside photoperiod"}` — the existing DL-082 nighttime gate correctly declining to *store* the frame; the trigger→capture→POST path itself is proven. Daytime triggered captures will be stored.)

---

<a id="dl-197"></a>
### DL-197 — Vision phase, Piece 2a: receiver context-tagging

**Date:** 2026-08-24 · **Status:** Active — hub (image receiver). Deploy: scp + restart.

**Why.** DL-196 made the node send `X-Capture-Context` (`dark`|`lit`|`fallback`). The receiver has to persist it so the metric/analysis step can keep only the grow-light-OFF `dark` frames (the glare-free measurement set) and treat `lit` as the time-lapse record.

**Changes (`hub/09-camera/image_receiver.py`).**
- **Schema:** added `context TEXT` to `camera_readings` through the existing idempotent `ALTER TABLE ... ADD COLUMN` loop (the DL-079 pattern that added `green_area`/`green_ratio`), so the live DB upgrades in place on the next `init_db()` with no manual migration.
- **POST handler:** reads `X-Capture-Context`, defaulting an absent/blank header to `"unknown"` — so a frame from old firmware or a manual `curl` is never silently treated as calibration-grade `dark` data. Passes it to `record()`, and echoes it in both the JSON response and the serial log.
- **`record()`:** now stores the context column.
- **Storage policy (D2):** all in-window captures are stored regardless of context; filtering to `dark` is deferred to the metric/analysis step (Step 3). The photoperiod gate (DL-082) is unchanged — it still drops out-of-window captures, and dark-window captures are inside daytime so they pass.

**Backward compatibility.** Every reader of `camera_readings` selects explicit columns — the DL-194 dashboard query (`ts, path, greenness, green_area, green_ratio`), `camera.py` (`ts, green_ratio, green_area`), and `alerter.py` (`MAX(ts)`) — none use `SELECT *`, so the new trailing column shifts no positional unpack. The DL-195 regression tests (which extract the dashboard query) still pass.

**Docs.** Updated `hub/09-camera/README.md`: the `POST /image` description now documents the `X-Capture-Context` header, the `context` field in the response, and the stored column.

**Verification.** `py_compile` clean; full suite 73 Python + 31 C++ green. Deploy: `scp image_receiver.py` to the Pi, restart `plant-image-receiver`; the `context` column auto-migrates on startup.

**Files.** `hub/09-camera/image_receiver.py`, `hub/09-camera/README.md`.

**Validated (2026-08-27).** A full autonomous day of captures landed in `camera_readings` correctly tagged: `dark` rows at the five window centers and `lit` rows at the intervening :00/:30 slots (timestamps in UTC; e.g. a 21:00Z row = 16:00 CDT dark window). The tagging pipeline (node header -> receiver column) works end-to-end. Notably the `lit` frames are bimodal in greenness (a normal cluster plus a high `green_area~0.093`/`green_ratio~0.578` cluster) -- the specular-glare corruption we moved measurement to dark windows to avoid, now visible in the data; the `dark` frames are the stable set.

---

<a id="dl-198"></a>
### DL-198 — Vision phase, Piece 2b: camera-node firmware doc-banner cleanup

**Date:** 2026-08-24 · **Status:** Active — firmware docs/comments only. **No reflash** (binary byte-identical).

**Why.** DL-196 changed the camera node from a self-timed capturer to a Pi-triggered one, but the file-level banners still described the old model — a reader of the firmware would have been misled. This is the paired doc cleanup for that code change (the split-out "2b" agreed with the "2a" receiver work in DL-197).

**Stale claims corrected.** Across `src/main.cpp`, `platformio.ini`, and `README.md` (two spots): "on a timer" / "cadence hourly" / "node carries no clock" (capture is now Pi-triggered — the Pi owns the clock), and "the MQTT capture event / presence is a later slice" (MQTT arrived in DL-196). Rewrote all four to the current model: Pi-published `plant/cmd/capture` trigger, per-frame context tagging, the self-timer kept only as a resilience fallback, presence over MQTT. Preserved the still-accurate context — DL references, WiFi-loss-non-fatal, Pi-side photoperiod gating (DL-082) — and the genuinely-still-future DL-059 watchdog slice (noting it needs a cadence-aware timeout because triggered captures are irregular).

**Verification.** `grep` confirms no old-model language remains (only the legitimate "watchdog is a later slice" and the "Not yet" section survive). The `.cpp` and `.ini` diffs contain **zero non-comment lines**, so the compiled firmware is byte-identical — no reflash. Test suite (73 Python + 31 C++) unaffected; no hub/Python touched.

**Files.** `firmware/camera-node/src/main.cpp`, `firmware/camera-node/platformio.ini`, `firmware/camera-node/README.md`.

---

<a id="dl-199"></a>
### DL-199 — Vision phase, Piece 3: photoperiod dark-window integration

**Date:** 2026-08-24 · **Status:** Active — hub (grow-light enforcer + a receiver comment). **Validated on hardware 2026-08-26.**

**Why.** The measurement captures must be taken with the grow-light OFF (the close light throws specular highlights that read near-white, ExG ≈ 0, corrupting the green metric). The Pi photoperiod enforcer runs every ~2 min and *wants the light ON* all day, so it would fight any attempt to go dark. This piece makes the 5 dark windows part of what the enforcer considers *correct*, so it holds the light off during them instead of "correcting" it back on.

**Design.**
- **Shared config, single source of truth (D1).** `DARK_WINDOW_CENTERS` (default `08:00,10:00,12:00,14:00,16:00`) + `DARK_WINDOW_LEAD_MIN` (2) + `DARK_WINDOW_TAIL_MIN` (3), read from the environment like the rest of the enforcer config. The Piece-4 orchestrator will read the same centers and fire its capture at the center; defining the windows once means the enforcer and orchestrator cannot drift.
- **`desired_on(hour)` unchanged.** The base photoperiod stays exactly as it was (all its existing tests pass untouched). The dark window is layered as a separate concern: new `in_dark_window(now)` (minute-precise; a window is `[center-LEAD, center+TAIL]` inclusive; centers parsed lazily so `log()` exists for malformed-entry warnings) and `grow_light_should_be_on(now) = desired_on(now.hour) and not in_dark_window(now)`.
- **`main()`** now decides via `grow_light_should_be_on` and logs a dark-window hold distinctly ("dark capture window ... holding grow-light OFF") from a genuine correction, so the journal doesn't misread an intentional dark hold as the plug misbehaving.

**Receiver docstring corrected.** `image_receiver.within_photoperiod` said it "mirrors the enforcer's desired_on() exactly" — now false. It intentionally stays hour-based (07:00-19:00) and does NOT track dark windows, because a dark-window frame is taken during the day and must be *stored* (it is the measurement set). The two functions now answer different questions; the docstring says so. (No behavior change in the receiver — dark-window captures are in daytime and already pass its gate.)

**Timing note for Piece 4.** With a 2-min timer and a 5-min window the enforcer reliably ticks inside each window, but exact tick phase can vary, so the orchestrator (Piece 4) should confirm the plug is actually OFF (read-only query — not a control action, so it does not violate the enforcer being sole plug *setter*) before capturing, or skip that window, rather than assuming the light is off at the center instant.

**Verification.** `py_compile` clean. 8 new tests (window centers, inclusive boundaries, between-window gaps, day+window combination, night, malformed-center tolerance), mutation-verified (nulling `in_dark_window` fails them). Full suite 81 Python (73 + 8) + 31 C++ green. Deploy: scp `photoperiod.py` and `image_receiver.py`, restart `plant-photoperiod` (picks up on the next timer tick) and `plant-image-receiver`.

**Files.** `hub/08-grow-light/photoperiod.py`, `hub/09-camera/image_receiver.py`, `tests/test_photoperiod.py`.

**Validated (2026-08-26).** Deployed while away; the enforcer's journal for the day shows all five dark windows firing as clean hold-OFF → restore-ON pairs: OFF at 07:58/09:58/11:58/13:58/15:58 (each logged "dark capture window ... holding grow-light OFF (was ON) -> set OFF") and back ON at 08:04/10:04/12:04/14:04/16:04, plus the normal 19:00 end-of-day shutoff. "(was ON)" on each hold confirms the enforcer actively turned a genuinely-on light off (not a no-op), and the distinct log lines read clearly separate from real corrections. Live behavior matches the design: ~2.5-3 min of glare-free dark per window, centered on the :00 capture instant.

---

<a id="dl-200"></a>
### DL-200 — Vision phase, Piece 4: the capture orchestrator

**Date:** 2026-08-26 · **Status:** Active — new hub service. Deploy: install + enable timer.

**What.** `hub/13-capture-scheduler/` completes the vision-phase capture pipeline. A `oneshot` service, run every minute by `plant-capture-scheduler.timer` (`OnCalendar=*:0/1`), publishes `plant/cmd/capture` with the context the node echoes and the receiver tags:
- **`dark`** at each dark-window center (08:00/10:00/12:00/14:00/16:00) — the glare-free measurement frames that feed the calibrated metric;
- **`lit`** every 30 min (`:00`/`:30`) through the lit day — the time-lapse/visual record, not fed to the metric;
- **nothing** outside the lit day — the node's own 2 h fallback covers liveness.

**Single authority, pure trigger (D1).** The orchestrator never sets the plug — the photoperiod enforcer (DL-199) is the sole setter. Before a `dark` capture it *reads* the plug (a read-only `Switch.GetStatus` RPC) and triggers only if the light is confirmed OFF; if the enforcer hasn't caught up (tick-phase variance against the 5-min window) it **skips the window and logs** rather than capturing a lit frame mislabelled `dark`. Missing an occasional dark capture is harmless (five windows/day, the metric tolerates gaps); making the orchestrator a second plug-controller would reintroduce the dual-authority fragility the project avoids. This is the robustness approach flagged in DL-199.

**No drift.** The dark centers are read from the same `DARK_WINDOW_CENTERS` env as the enforcer — one source of truth for both services. A dark center takes precedence over the coincident `:00` lit slot.

**Design.** `decide(now, centers) -> "dark"|"lit"|None` is a pure function (no I/O), which is what the tests exercise; `light_is_off()` (read-only plug query) and `publish()` are the I/O around it. `publish()` mirrors the dashboard's `mqtt_publish.single(topic, ctx, hostname=..., auth=..., retain=False)` — `retain=False` is essential, since a retained capture command would be replayed to the node on every broker reconnect.

**Verification.** `py_compile` clean. 8 tests: dark centers, dark-wins-over-lit precedence, lit `:00`/`:30` cadence, a lit capture on the half-hour inside a dark-window *hour*, non-slot minutes / inside-window-but-not-center = nothing, night = nothing, day boundaries (ON inclusive / OFF exclusive), malformed-center tolerance. Mutation-verified (swapping the dark/lit precedence fails the right tests). Full suite 89 Python (81 + 8) + 31 C++ green. (A stale `.pyc` from the in-place mutation test briefly masked the restore — cleared `__pycache__`; the source was correct throughout. Lesson: clear bytecode caches after mutating source in place.)

**Files.** `hub/13-capture-scheduler/capture_scheduler.py`, `hub/13-capture-scheduler/plant-capture-scheduler.service`, `hub/13-capture-scheduler/plant-capture-scheduler.timer`, `hub/13-capture-scheduler/README.md`, `tests/test_capture_scheduler.py`, `tests/conftest.py`.

**Validated (2026-08-27).** A full day's orchestrator journal shows a clean schedule: `triggered capture [dark]` at all five centers (08:00/10:00/12:00/14:00/16:00) and `[lit]` at every intervening :00/:30, with **zero skips and zero errors** across the day. The plug-state gate never had to skip a window -- the enforcer's dark hold (07:58 start) was always in place by the :00 center. Matching `dark`/`lit` rows are in the DB, so trigger -> capture -> store is proven end-to-end.

---

<a id="dl-201"></a>
### DL-201 — Fix DL-200 orchestrator crash: wrong Python interpreter

**Date:** 2026-08-26 · **Status:** Active — one-line service fix. Deploy: re-copy unit + restart.

**Symptom.** `plant-capture-scheduler.service` failed on every timer tick with `ModuleNotFoundError: No module named 'paho'` (traceback at `import paho.mqtt.publish`).

**Cause.** The service's `ExecStart` used `/usr/bin/python3`, copied from the `plant-photoperiod` / `plant-retention` service files. But those two are **stdlib-only** (`urllib`, `json`, `datetime`) so system Python is fine for them; the orchestrator imports **`paho`**, which is installed in the project virtualenv (`/home/basilpi/plant-hub/venv/`), the same interpreter the dashboard and listener use. So system Python couldn't import it and the service crashed before doing anything.

**Fix.** Point `ExecStart` at `/home/basilpi/plant-hub/venv/bin/python`. Documented the rule in `hub/13-capture-scheduler/README.md`: stdlib-only services use system `python3`; anything importing `paho` (or other venv deps) must use the venv interpreter. The hub's service interpreter is not uniform, and copying a stdlib-only service as a template is the trap.

**Caught early.** The post-deploy `journalctl` check surfaced it the same night. It was harmless overnight (outside the lit day the orchestrator publishes nothing), but unfixed it would have meant zero dark/lit captures the next day — the whole point of the pipeline. No repo bug in the Python itself; purely the unit-file interpreter.

**Deploy.** Re-copy `plant-capture-scheduler.service` to `/etc/systemd/system/`, `sudo systemctl daemon-reload`, `sudo systemctl restart plant-capture-scheduler.timer` (or just let the next tick pick it up after daemon-reload). Verify a tick runs clean.

**Files.** `hub/13-capture-scheduler/plant-capture-scheduler.service`, `hub/13-capture-scheduler/README.md`.

**Validated (2026-08-27).** The fix held: a full day of every-minute ticks ran with no `ModuleNotFoundError` and the orchestrator published all its dark/lit triggers (see DL-200). The venv interpreter resolves `paho` correctly in production.

---

<a id="dl-202"></a>
### DL-202 — 9pm end-of-day summary with the day's net soil change

**Date:** 2026-08-26 · **Status:** Active — hub (alerter). Deploy: scp + restart.

**What.** A second daily push summary at `EVENING_HOUR` (default 21:00), bookending the existing 9am heartbeat. It shares the morning brief's core — soil %, FSM state, mL watered, reboot count — but is framed as an end-of-day wrap-up and adds the **net soil change over the day**: soil now minus soil at local midnight, shown as `+N%`/`-N%`. Read together with the mL-watered figure, it tells the day's water story (e.g. "~40 mL watered · -7% today" = it dried faster than watering compensated). Distinct title ("Evening plant summary") and a moon tag so it's visually separate from the morning one.

**Helpers added.**
- `_soil_at_day_start(conn, now_local=None)` — the earliest moisture reading at or after **local** midnight. The DB stores UTC (`...Z`), so local midnight is converted to its UTC instant and compared against the indexed `ts` (`ts >= ?`), keeping the query sargable (a `strftime` on `now` would break the index — the DL-134 lesson). Returns None if no reading yet today.
- `_soil_net_change_today(conn, now_local=None)` — `_soil_pct(now) - _soil_at_day_start`; None if either endpoint is missing.

**Scheduling.** New `last_evening_date` state key gives the evening summary its own once-a-day gate, independent of the morning `last_heartbeat_date`. Same "fire on the first poll at/after the hour, then mark the date" mechanism.

**Definitions chosen (with Temmy).** Evening summary is an end-of-day *variant* (not a copy of the morning brief); "moisture difference" = net change (start-of-day vs now), not range; "day" = local midnight to now (aligns with the intuitive "today").

**Verification.** `py_compile` clean; existing 15 alerter tests still pass. 6 new tests: earliest-today selection, ignores-yesterday, none-when-no-reading-today, negative-when-dried, positive-when-watered-up, none-without-start. Mutation-verified (flipping the `now - start` sign fails the direction tests). Full suite 95 Python (89 + 6) + 31 C++ green. Deploy: scp `alerter.py`, restart `plant-alerter`.

**Files.** `hub/04-listener/alerter.py`, `tests/test_alerter.py`.

**Validated (2026-08-26/27).** The evening summary fired at 21:00 and delivered the end-of-day push including the net soil-change line. Confirmed on hardware.

---

<a id="dl-203"></a>
### DL-203 — Raise the watering band 20-40% -> 60-80%

**Date:** 2026-09-02 · **Status:** Active — firmware (thresholds). **Awaiting reflash of the WROVER.** Flashed — confirmed running (build `6f459c3`), see DL-208.

**Why.** The plant was chronically under-watered. Two weeks of `sensor_readings` told a clear story: a watering on Aug 20 took soil to ~71%, then a remarkably linear ~2.5%/day dry-down over **13 straight days** with no re-watering — 68.7 -> 63 -> 58 -> ... -> 34 -> **28.7% today** — because it never fell to the old 20% `TRIGGER_PCT` floor. Physical inspection confirmed water stress: browning leaf edges, dried leaves, and curled-but-green leaves (a water-need sign). The old band was simply too dry for this plant at its current size.

**What the data also settled.** The Aug-20 ~71% was drawn down healthily over two weeks with no waterlogging or rot, so the plant clearly tolerates and prefers the higher range — which removed the earlier worry that an 80% target risked waterlogging. The plant visibly thrived in the 50s-60s and showed stress only approaching ~30%.

**Change.** `TRIGGER_PCT` 20 -> 60, `TARGET_PCT` 40 -> 80 (chosen with Temmy: a 60% trigger keeps it up in the range it thrives in, with a 20-point band above a 100mL first dose). `config.h` only; dosing constants (DOSE1 100, SUPPLEMENT 50, SESSION_CAP 600, MAX_DOSE 150) unchanged. Updated the band comment (was "20-40% band") and the EQUILIBRATED-OUTCOME note to reference `TARGET_PCT` generically.

**Immediate effect.** At 28% the plant is far below the new 60% trigger, so it starts a watering cycle on the first FSM tick after flashing — relieving the overdue drink.

**Watch the first cycle(s) — genuinely unknown behavior.** The only equilibration data we have (100mL -> ~70%, DL-154) was measured against the *old* 40% target. With an 80% target the supplement loop will keep dosing 50mL until the plateau reaches 80%, and delayed wicking could push the final equilibrium past 80% (into the mid-80s). That is not dangerous (the plant handled ~71% fine) but it is unmeasured, so the first cycle or two on the new target should be observed to see where it actually settles before deciding whether DOSE1/SUPPLEMENT need tuning. Don't pre-tune blind — change thresholds, observe, adjust if warranted.

**Verification.** `git diff` confirms only the two thresholds and their comments changed (no logic); `water_logic.h` takes thresholds as parameters (no hardcoded values), so the pure logic is unaffected; braces/parens balanced; the 31 C++ `water_logic` host checks pass. Cannot compile ESP32 firmware here — **reflash the WROVER** (`pio run -t upload`), then confirm the FSM triggers a cycle (soil 28% < 60%) and watch where it equilibrates.

**Files.** `firmware/integrated/src/config.h`.

---

<a id="dl-204"></a>
### DL-204 — Fix premature watering fault on drought recovery (ABSORB_RISE_PCT 7->2)

**Date:** 2026-09-03 · **Status:** Active — firmware (one threshold + tests). **Awaiting reflash of the WROVER.** Flashed — confirmed running (build `6f459c3`), see DL-208.

**Symptom.** After DL-203 raised the band to 60/80, the first watering of the drought-stressed plant faulted after a single 100mL dose. Telemetry at the fault: `dose_count 1`, `session_ml 100`, `moist_ema 30.7`, state `stopped` — i.e. it dosed once, moisture rose ~28->31 (~3%), and it gave up instead of supplementing toward 80%.

**Root cause.** `evaluate_decision` classifies a dose as "absorbed" only if the rise >= `ABSORB_RISE_PCT` (was 7%); a smaller rise is treated as a stall -> GRACE -> STOP_FAILED (the dead-pump / empty-reservoir signature). But a 100mL dose into **bone-dry media** moved the probe only ~3% — real absorption that fell under the 7% bar, so a genuinely-thirsty-but-working plant was misread as a hardware failure. The 7% figure was over-fit to the normal moisture range; the probe swings less per mL when the media is very dry (and, symmetrically, near saturation).

**Corroborating data.** A later cycle in the normal range dosed 100mL, rose >=7%, correctly took the SUPPLEMENT path, and reached ~80% in **2 doses / 150mL** with no fault. So the supplement logic itself is sound — only the low-end threshold was wrong. The bug bites specifically in drought recovery, which recurs (outages, missed waterings), so it is worth fixing rather than treating as a one-off.

**Fix.** `ABSORB_RISE_PCT` 7 -> 2. Any real positive rise (>=2%) now counts as absorption and supplements toward target; only a near-zero rise (~0%, the true failure signature) still stalls -> GRACE -> STOP_FAILED. The `DONE`-on-target check runs first, so the near-saturation case (small rise because the pot is nearly full) still stops correctly on reaching 80%, not as a stall. **Number chosen for asymmetric cost:** a false stall strands a thirsty plant and needs manual intervention (what happened here); a false "absorbed" adds a single 50mL supplement bounded by `SESSION_CAP_ML`. Erring toward watering is the safe direction.

**Tests.** Kept the existing logic tests (which parametrize the threshold). Added a DL-204 block exercising the *production* 2.0 threshold with the real numbers: 3% dry-recovery rise -> SUPPLEMENT (the exact bug), 2.5% marginal -> SUPPLEMENT, 8% normal -> SUPPLEMENT, ~0.5% failure -> GRACE then STOP_FAILED, near-target small rise -> DONE. Mutation-verified: reverting the test threshold to 7.0 fails the 3% and 2.5% cases, so a future re-raise cannot pass silently. 37 C++ checks + 95 Python green; `config.h` braces balanced.

**Files.** `firmware/integrated/src/config.h`, `tests/firmware/test_water_logic.cpp`.


<a id="dl-205"></a>
### DL-205 — Fix "dark" captures coming back lit (stale camera frame buffer)

**Date:** 2026-09-03 · **Status:** Active — camera-node firmware. **Validated on hardware 2026-09-03.**

**Symptom.** Every grow-light-OFF ("dark") capture showed the grow-light ON, even after the timezone fix aligned the schedule. On 2026-09-03 all five dark windows fired on time and the enforcer logged holding the light off (15:58 "holding grow-light OFF" -> 16:04 "corrected ... ON"), with the capture at 16:00 squarely inside that OFF span -- yet the stored frame was lit.

**Isolating it.** An on-demand test removed every variable: manually switched the plug off (`{"was_on":true}` -> off, and physically watched the grow-light go dark), triggered a capture, switched it back on. The plant was visibly dark, but the captured frame was still lit. Physical-dark + image-lit means the image did not reflect the moment of capture -- the node returned a **stale frame** buffered before the light went off. This also retroactively explains every earlier "dark" frame looking lit; scheduling, clock, enforcer and plug were not the cause (the timezone issue fixed earlier today was a separate, real bug).

**Root cause.** `camera.cpp` initialised the sensor with `grab_mode = CAMERA_GRAB_WHEN_EMPTY` and `fb_count = 2` (PSRAM). In that mode `esp_camera_fb_get()` returns the oldest *queued* frame rather than capturing the current scene, and `camera_capture()` did a single `fb_get()` with no flush. With the camera continuously filling both buffers while the light was on, a capture taken just after the light went off handed back a queued *lit* frame.

**Fix.** `grab_mode = CAMERA_GRAB_LATEST` (bias `fb_get()` toward the newest frame and drop stale ones), and `camera_capture()` now **drains the queued buffers before the returned grab**: it grabs and immediately releases `fb_count` frames, with a 120 ms delay between them so the sensor's auto-exposure/gain re-adapts to the darker scene, then grabs the fresh frame it returns. The explicit flush makes freshness deterministic rather than relying on grab_mode alone. Framebuffer ownership is unchanged -- each flushed frame is returned, and the final frame is released by the caller in `main.cpp`.

**Cost.** ~240 ms + exposure settle per capture (two throwaway frames). Negligible for the 5-dark + 30-min-lit cadence, and it runs in the loop's `do_capture()` path, not the MQTT callback, so it never starves keepalive.

**Verification.** Braces/parens balanced; only `camera.cpp` changed; no framebuffer leak. Cannot host-compile ESP32 firmware -- **reflash the XIAO**, then repeat the on-demand test: light off (watched) -> `mosquitto_pub .../capture` -> the pulled frame must now be genuinely dark.

**Files.** `firmware/camera-node/src/camera.cpp`.

**Validated (2026-09-03).** Reflashed the XIAO and repeated the on-demand test: switched the grow-light off (watched it go dark), waited a few seconds, triggered a capture, switched it back on. The pulled frame (`darktest2`, cam-20260903-224931) was **genuinely dark — grow-light off** — the first dark-window frame the system has produced that actually reflects the lights-off scene. Confirms the stale frame buffer was the cause and the flush is the fix.

<a id="dl-206"></a>
### DL-206 — Purge corrupted/test camera rows from plant.db

**Date:** 2026-09-03 · **Status:** Active — live-database hygiene op (no code/repo change).

**Why.** DL-205 fixed the stale frame-buffer bug, but the `camera_readings` table still held the data that bug produced. Since the dark-frame set is destined for metric calibration (and later possibly ML), leaving corrupted frames in it risks silently training/calibrating on garbage -- a `WHERE` filter is one forgotten clause away from contamination. Cleaner to delete the known-bad rows outright.

**Deleted (44 rows + their JPEG files).**
- **33 `dark` rows** (2026-08-27 → 09-03): every pre-DL-205 "dark" capture was actually a stale buffered *lit* frame (see DL-205). None are real dark measurements, so all were removed.
- **`darktest` + `darktest2`** (2 rows): the manual on-demand test captures used to diagnose DL-205.
- **9 `fallback` rows**: node self-timer captures under uncontrolled lighting -- never valid for the calibrated metric.

**Kept (deliberately).**
- **126 `lit` rows**: the 30-min time-lapse record (grow-light on) -- legitimate visual/portfolio data.
- **948 empty-context rows** (2026-06-22 → 08-25): the pre-tagging growth baseline from the original hourly-capture design. Two months of continuous history -- valuable as a growth record, and the empty context cleanly distinguishes them from any dark-frame query, so they can never contaminate a `context='dark'` calibration filter. (Empty context is itself the honest label: these predate the dark/lit distinction, so their lighting condition is simply unknown and was never backfilled.)

**How (safe, staged).** SELECT-confirmed the exact 44 targets before deleting; wrote their paths to a file and removed the image files first (44 deleted, 0 missing); then `DELETE ... WHERE context IN ('dark','darktest','darktest2','fallback')` with `SELECT changes()` = 44; verified after-state = only `lit`(126) + empty(948).

**Net effect.** From the DL-205 fix onward, `context='dark'` contains only genuinely-dark frames. Anyone doing calibration/ML on the dark set can trust every row without a date filter; the pre-Sep-4 absence of dark frames is explained here.

**Files.** None (live `plant.db` on the Pi; no repository change).

<a id="dl-207"></a>
### DL-207 — README currency pass (vision phase + watering changes)

**Date:** 2026-09-03 · **Status:** Active — documentation only (top-level README).

**Why.** The README still described the pre-vision-phase system and the old watering band. With the dark-window capture pipeline built and validated (DL-196–205) and the band raised (DL-203/204), the showcase doc had drifted from reality.

**Changes (scope agreed first).**
- **"Next" roadmap row** — reworded from "Vision analysis ..." to reflect that the grow-light-off measurement-capture pipeline is *built + hardware-validated*, and what actually remains is greenness-metric **calibration** on those frames, then growth/health analysis and adaptive lighting.
- **Autonomous-watering bullet** — states the current 60→80% band and why it was raised (two weeks of dry-down data showed chronic under-watering, DL-203); DL range refreshed 104–188 → 104–204.
- **Grow-light bullet** — adds that the enforcer also holds the light **off** during five short daily measurement windows so the top-down camera captures free of specular glare (DL-199).
- **Repo layout** — hub range `01…11-shelly-monitor` → `01…13-capture-scheduler`, and the description now lists the capture orchestrator.
- **Push-alerting bullet** — adds the 9 pm end-of-day summary reporting the day's net soil-moisture change (DL-202) alongside the morning heartbeat.

**Deliberately not done.** Left the Phase 4 table row unchanged — it accurately describes the original camera bring-up, which *was* complete; the dark-window rework is reflected in the "Next" row and the grow-light/layout updates rather than by rewriting history. Framed the capture architecture as done and the calibration/analysis as upcoming — honest, since the clean pipeline is one day old and multi-day collection has not yet run. No terminology regressions (grow-light hyphenation held).

**Files.** `README.md`.

---

<a id="dl-208"></a>
### DL-208 — Project close-out: postmortem, curated dataset, v1.0

**Date:** 2026-12-26 · **Status:** Active — documentation, data and analysis (no firmware or hub change).

**Why.** The plant stopped improving during an unattended stretch (Sep 3 – Oct 30), and Temmy chose to end the run and give the plant away rather than nurse it. The repo still described a live, operating system, and the run's data existed only as a 616 MB database on the Pi.

**What the data showed** (export taken 2026-10-30; full write-up in [`docs/postmortem.md`](postmortem.md)):
- Soil raw ADC ran 1530–1712 from at least Sep 30 to Oct 9, beyond `SOIL_RAW_WET = 1700` (DL-121's "true saturation"). DL-203 had flagged that an 80 % target might overshoot into the mid-80s and judged it harmless; in practice the root zone sat saturated for 10+ days.
- Air fell to 15–17 °C from Oct 9 to 19, while the soil was still wet.
- Between Oct 21 and 22 the WROVER rebooted three times (first after 45 days of uptime) and restored maintenance from NVS. Runtime had shown maintenance off for the preceding five days, so the cause is undetermined; DL-113 was meant to make this impossible. Watering stayed paused until the end; soil crossed the 60 % trigger on Oct 26 untouched.
- The grow-light "flicker" Temmy saw was the five daily dark-capture windows (DL-199/200), not a fault. The photoperiod held 12 h/day. The Shelly plug rebooted about 240 times between Oct 16 and 30, all recovered by the enforcer.
- Glare-free camera frames show about a 15–20 % dip in green area after late September. Under-light frames show about 70 %, which the glare-free set contradicts, so it's probably an imaging artifact of the uncalibrated metric.
- Running build hash `6f459c3` confirms DL-203 and DL-204 were flashed.

**Conclusion.** Most likely root-zone stress from saturation plus cold, on top of the late-August drought stress (DL-203). The roots weren't inspected, so this is inferred from telemetry. "Outgrew the pot" isn't supported by the data but isn't ruled out.

**Changes.**
- `docs/images/`: stripped EXIF (eight iPhone photos carried GPS coordinates), rotated upright, resized; 26.7 MB → 6.1 MB.
- `data/` plus `data/README.md`: curated hourly and event CSVs and a daily summary, with a data dictionary and coverage caveats. Retention (DL-068) had already pruned sensor rows older than 30 days.
- `analysis/`: `export_summary.py` (snapshot → summaries), `build_dataset.py` (→ `data/`), `make_figures.py` (→ `docs/images/results/`).
- `docs/postmortem.md`; README status moved to Concluded with a Results section; CHANGELOG released as 1.0.0.
- `AGENTS.md`: the operating guide for agent-run work, replacing the copy-paste-commands workflow.

**Lessons carried forward** (if there is a run 2): alert on hours past the wet anchor and cap supplements when saturated; escalate maintenance pauses longer than about 24 h and boots that restore maintenance; roll rows up into an unpruned daily table before retention deletes them; calibrate greenness on the glare-free frames and mount the BH1750 at canopy height; alert on cold air and on the plug's reboot rate; keep a weekly biology log.

**Files.** `docs/postmortem.md`, `data/`, `analysis/`, `docs/images/`, `README.md`, `CHANGELOG.md`, `AGENTS.md`, `docs/ai-use.md`, `.gitignore`, `requirements-dev.txt`.

---

## Maintaining this log

When a new decision is made:

1. Pick the next free `DL-NNN` ID
2. Add it to the index table near the top
3. Append a full entry at the bottom (chronological — newer at the end)
4. If it modifies an earlier entry, update that earlier entry's **Status** line to reference the new one (e.g. "Refined by DL-024"), but never rewrite its content

Old entries stay as they were originally written. The history is the value.

# Postmortem — the first (and only) basil run

**Status:** Concluded 2026-12 · **Author:** Temiloluwa Adesola · **Scope:** one basil plant, June–October 2026 · **Data:** [`data/`](../data/README.md), figures in [`docs/images/results/`](images/results/)

## Summary

The testbed ran unattended from early September to late October. Over that time the plant stopped improving even though every subsystem stayed up. The system did what it was configured to do. The configuration and the failure-detection coverage were the problems.

- **Watering.** The soil was waterlogged from at least Sep 30 to Oct 9: the probe read wetter than its calibrated "wet" point. It then dried out with no watering at all.
- **Cold.** A cold spell (15–17 °C, Oct 9–19) hit while the root zone was still wet.
- **Watering disabled.** From Oct 21 the controller sat in maintenance mode after a reboot, so it couldn't have watered even once the soil fell below the trigger.
- **No alerts.** None of these conditions raised an alert, because none of them was defined as a fault.

**Most likely cause: root-zone stress from prolonged saturation, made worse by cold.** It came on top of drought stress from late August (DL-203). The roots were never inspected, so this is an inference from telemetry, not a confirmed diagnosis. The alternative hypothesis, that the plant outgrew its pot, isn't supported by the data, but it also isn't ruled out.

## Timeline (America/Chicago)

| When | What happened | Source |
|---|---|---|
| Jun 4 | Hub telemetry starts | `listener_runs.csv` |
| Aug 20 – Sep 2 | One watering to ~71 %, then 13 days of dry-down to 28 % because the old 20 % trigger was never reached. Leaves browning | DL-203 |
| Sep 2–3 | Watering band raised 20–40 % → 60–80 % (DL-203); `ABSORB_RISE_PCT` fix (DL-204); both flashed (build `6f459c3` seen in telemetry) | decision log, `plant/status/wrover` |
| Sep 3 | Last commit and last hands-on session before the project went idle | git log |
| ~Sep 24–27 | Glare-free green area peaks | `camera_greenness.csv` |
| ≤ Sep 30 – Oct 9 | Soil probe beyond its 100 % anchor (raw ADC 1530–1712, wetter than the calibrated wet point) | `soil_hourly.csv` |
| Sep 28 – Oct 15 | Under-light green area falls about 70 %, mostly in a step around Sep 29; glare-free green area falls about 15–20 % and then holds | `camera_greenness.csv` |
| Oct 9–19 | Room cold: daily means 16–18 °C, lows of 15 °C | `environment_hourly.csv` |
| Oct 21 ~21:00 – Oct 22 | WROVER reboots after 45 days of uptime, then twice more. It comes back with maintenance (watering pause) on. The Pi also restarts (its journal begins Oct 22 12:10). Pattern suggests power interruptions | `controller_status_hourly.csv`, journal |
| Oct 26 | Soil falls through the 60 % trigger; no watering, because maintenance is on | `soil_hourly.csv` |
| Oct 30 | Export taken; soil at 51 %. Project closed; plant given away | this document |

## What the data shows

### Soil: saturated, then unwatered

![Soil moisture](images/results/soil-moisture.png)

For at least the first ten days of the window, the capacitive probe read wetter than the "wet" anchor it was calibrated against. Earlier rows had already been pruned by retention, so the start of the saturation, and whatever watering caused it, can't be seen. DL-203 anticipated this when it raised the target to 80 %: "delayed wicking could push the final equilibrium past 80 %… that is not dangerous." That judgment rested on a single prior cycle that peaked at 71 %. The result was a root zone at or past field saturation for days.

After Oct 9 the soil dried at about 2.2 %/day with no watering. Once the controller came back in maintenance on Oct 21, no watering was possible.

### Temperature: cold on top of wet

![Air temperature](images/results/air-temperature.png)

Cold and waterlogged roots together are the textbook conditions for root rot. The heating came on around Oct 19–20, after both conditions had overlapped for about a week.

### Camera: two frame types disagree

![Camera green area](images/results/camera-green-area.png)

The two capture contexts tell different stories.
- **Glare-free frames** (grow light held off, DL-199) show green area rising to a late-September peak, dropping about 20 % in early October, then holding flat.
- **Under-light frames** fall about 70 % between late September and mid-October, with most of the drop in one step around Sep 29.

If the plant had really lost two-thirds of its leaf area, the glare-free frames would show it too. That collapse is more likely an imaging artifact (exposure or white balance under the grow light, or leaves paling enough to fall under the Excess-Green threshold) than lost foliage. The metric was never calibrated (that was the next roadmap item). So the camera supports only "some decline after late September," not a size estimate.

### Grow light: the "flicker" was by design

![Grow light](images/results/grow-light.png)

The on/off cycling that looked like a fault was the capture scheduler holding the light off for five 6-minute windows a day, so the camera could take glare-free frames (DL-199/200). The photoperiod held at 12 h every day. One real problem did turn up: the Shelly plug rebooted 11–22 times a day from Oct 17 to 29, with intermittent cloud dropouts. The Pi-side enforcer re-asserted state within one tick every time, so no light hours were lost. Plug reboots were sampled but never alerted on.

## Root-cause assessment

| Hypothesis | Evidence for | Evidence against | Verdict |
|---|---|---|---|
| **Waterlogged root zone (with cold)** | 10+ days beyond the wet anchor; cold spell overlapping it; decline starts during it; brown roots reported | No root inspection; saturation onset not visible | **Most likely** |
| Drought stress | Browning documented late Aug at 28 % (DL-203); no watering Oct 9–30 | Soil never got dry in the observed window (51 % at the end) | Earlier contributor, not the October cause |
| Outgrew the pot | The plant had grown through summer | Roots described as sparse, not circling; no telemetry signature | Not supported, not ruled out |
| Insufficient light | BH1750 peak only ~50–60 lux | Sensor isn't at the canopy; 15 W at 12 h is modest but constant all run | Unknown; probably a growth limiter rather than a cause of decline |
| Grow-light fault | User-observed flicker | Flicker was the designed camera schedule; 12 h/day held | Ruled out |

## What went well

- **Uptime.** Every service stayed up through the idle period: 45 days of WROVER uptime, and zero failed systemd units at the Oct 30 export.
- **Recovery.** The Pi-side photoperiod enforcer absorbed about 240 plug reboots (Oct 16–30) without losing a lit hour.
- **Diagnosis.** The data was good enough to diagnose this after the fact, and to overturn the first guess (that the plant outgrew its pot).
- **Fault logic.** The watering logic did exactly what its thresholds told it to, and was unit-tested to do so.

## What didn't

- **No "too wet" guard.** The system was built to catch watering that didn't work: a dry pot, a dead pump. Nothing flagged soil that stayed saturated, and nothing alerted on hours past the wet anchor.
- **A one-point decision.** The 60–80 % band was set from one dose cycle. Its known overshoot risk was waved through instead of capped.
- **A silent watering pause.** After the reboots, the controller came back in maintenance and stayed there for 9 days. Maintenance is an intentional pause, so it raised no alert. Nobody was watching the dashboard.
- **Retention erased the evidence.** Sensor history older than 30 days was pruned before the investigation, including the September watering that caused the saturation.
- **Unvalidated camera.** The greenness metric never reached a calibrated, trustworthy state, so the system's only direct view of plant health couldn't be relied on.

## If there is a run 2

1. **Treat saturation as a fault:** alert after N hours beyond the wet anchor, and lower the target or cap supplements when the probe saturates.
2. **Alert on long maintenance:** escalate any maintenance pause longer than about 24 h, and any boot that restores maintenance.
3. **Archive, don't delete:** before retention prunes rows, roll them up into daily aggregates in a table that's never pruned.
4. **Calibrate the camera before relying on it,** using the glare-free frames, and put the light sensor at canopy height.
5. **Add environment alerts:** air below 18 °C, and an alert on the plug's reboot rate.
6. **Keep a biology log:** a weekly photo plus a line of notes, so the next diagnosis isn't telemetry-only.

## Corrections to the October 30 assessment

The quick read on Oct 30 made two claims this analysis doesn't support:
- **"About two-thirds of the canopy was lost."** That came from under-light frames only. Glare-free frames show about a 20 % dip.
- **"The maintenance state was the known NVS divergence bug."** That bug was fixed in DL-113 (July). The Oct 21–22 restore into maintenance happened during a series of reboots, and its cause is undetermined.

## Open items

- **Raw data on the Pi.** The raw `plant.db` and the camera JPEGs exist only on the Pi, if it hasn't been wiped. Archive them before the Pi is repurposed.
- **Pot size untested.** The root-bound hypothesis can only be tested on a future plant, by inspecting the roots at the end of the run.
